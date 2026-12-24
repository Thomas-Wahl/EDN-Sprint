"""Item 212 · Hémogramme chez l’adulte et l’enfant : indications et interprétation."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

HEMA = ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net")
PED = ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, hémogramme de l’enfant", "https://www.cnpu.fr")
OMS = ("OMS · Haemoglobin concentrations for the diagnosis of anaemia, 2011 ; guideline 2024", "https://www.who.int")

LOT = Lot(items=[212], theme={212: "hemato"}, icone={212: "droplet"}, etiquette={212: "Hémogramme"})
C = LOT.cartes.append

C(Carte("nfs-normes", "212-01", "seuils", "Valeurs normales de l’hémogramme adulte", "match", 1,
    "Associe chaque paramètre de l’hémogramme adulte à sa valeur normale.",
    ["Hb ≥ 13 g/dL (H) ou 12 (F) ; VGM 80-100 fL ; PNN 1,5-7 G/L ; plaquettes 150-400 G/L"],
    ["Anémie", "Thrombopénie"],
    "Normes",
    "Normes adultes : hémoglobine ≥ 13 g/dL chez l’homme, ≥ 12 g/dL chez la femme (≥ 10,5 g/dL au 2e et 3e trimestre de grossesse) ; VGM 80 à 100 fL ; CCMH 32 à 36 g/dL ; réticulocytes 20 à 80 G/L (anémie régénérative au-delà de 120-150 G/L) ; leucocytes 4 à 10 G/L ; PNN 1,5 à 7 G/L ; lymphocytes 1 à 4 G/L ; éosinophiles < 0,5 G/L ; monocytes < 1 G/L ; plaquettes 150 à 400 G/L. Les valeurs absolues comptent, pas les pourcentages.",
    HEMA, saisie=appariement(("Hémoglobine chez l’homme", "Au moins 13 g/dL"), ("Volume globulaire moyen", "80 à 100 fL"), ("Polynucléaires neutrophiles", "1,5 à 7 G/L"), ("Plaquettes", "150 à 400 G/L"))))
C(Carte("nfs-qualitatif", "212-02", "biologie", "Paramètres qualitatifs de l’hémogramme", "match", 2,
    "Associe chaque anomalie morphologique du frottis à sa signification.",
    ["Schizocytes : MAT ; blastes : leucémie aiguë ; corps de Jolly : asplénie"],
    ["Frottis", "Morphologie"],
    "Qualitatif",
    "Les paramètres qualitatifs sont décrits sur le frottis sanguin : anomalies des hématies (schizocytes de microangiopathie thrombotique, sphérocytes, drépanocytes, corps de Howell-Jolly de l’asplénie, hématies en larme de la myélofibrose, rouleaux des dysglobulinémies), des leucocytes (blastes, lymphocytes hyperbasophiles du syndrome mononucléosique, myélémie, neutrophiles hypogranulaires des myélodysplasies) et des plaquettes (agrégats, macroplaquettes), ainsi que les parasites (Plasmodium).",
    HEMA, saisie=appariement(("Schizocytes", "Microangiopathie thrombotique"), ("Blastes circulants", "Leucémie aiguë"), ("Corps de Howell-Jolly", "Asplénie"), ("Lymphocytes hyperbasophiles", "Syndrome mononucléosique"))))
C(Carte("nfs-indications", "212-03", "prises-en-charge", "Indications de l’hémogramme", "multi", 1,
    "Indications d’un hémogramme ?",
    ["Pâleur, fièvre, saignement, purpura, infections répétées, adénopathies, suivi de traitements"],
    ["Signes cliniques", "Surveillance"],
    "Indications",
    "L’hémogramme est prescrit devant des signes d’anémie (pâleur, asthénie, dyspnée, tachycardie), un syndrome hémorragique ou un purpura, une fièvre ou des infections répétées, une altération de l’état général, des adénopathies, une splénomégalie ou une hépatomégalie, des douleurs osseuses ; pour la surveillance de traitements myélotoxiques (chimiothérapie, immunosuppresseurs, antithyroïdiens) ou de l’héparine (plaquettes) ; en bilan préopératoire selon le contexte ; pendant la grossesse.",
    HEMA, saisie=multiple("+Pâleur et dyspnée d’effort", "+Purpura", "+Fièvre sous chimiothérapie", "Arthrose de genou", "Entorse de cheville", "Bilan annuel sans signe")))
C(Carte("nfs-urgence", "212-04", "prises-en-charge", "Hémogramme en urgence", "multi", 1,
    "Situations imposant un hémogramme en urgence ?",
    ["Fièvre sous chimiothérapie, purpura, hémorragie, anémie mal tolérée, suspicion de leucémie aiguë"],
    ["Agranulocytose", "Résultat dans l’heure"],
    "Urgence",
    "Hémogramme urgent : fièvre chez un patient sous chimiothérapie ou sous médicament à risque d’agranulocytose (antithyroïdiens, clozapine, métamizole), purpura ou syndrome hémorragique (thrombopénie profonde), hémorragie aiguë, anémie mal tolérée, suspicion de leucémie aiguë (cytopénies, douleurs osseuses, adénopathies), de microangiopathie thrombotique, sepsis. Le résultat doit être transmis et interprété sans délai.",
    HEMA, saisie=multiple("+Fièvre sous carbimazole", "+Purpura pétéchial extensif", "Fièvre au retour de vacances en Normandie", "+Anémie mal tolérée", "Contrôle annuel d’une hypertension", "Céphalée chronique stable")))
C(Carte("nfs-frottis", "212-05", "biologie", "Indications du frottis sanguin", "multi", 2,
    "Indications d’un frottis sanguin ?",
    ["Cytopénie inexpliquée, hyperleucocytose, suspicion de blastes ou de schizocytes, paludisme"],
    ["Alarme de l’automate", "Biologiste"],
    "Frottis",
    "Le frottis sanguin, examiné au microscope après coloration de May-Grünwald-Giemsa, est fait sur alarme de l’automate ou à la demande : anémie ou autre cytopénie inexpliquée, hyperleucocytose, suspicion de blastes (leucémie), de schizocytes (microangiopathie thrombotique), d’hémolyse, syndrome mononucléosique, recherche de paludisme (frottis mince et goutte épaisse ou test rapide), contrôle d’une fausse thrombopénie (agrégats plaquettaires sur EDTA, à vérifier sur tube citraté).",
    HEMA, saisie=multiple("+Pancytopénie inexpliquée", "+Fièvre au retour du Mali", "+Suspicion de microangiopathie thrombotique", "Hypertriglycéridémie", "Hémogramme normal chez un adulte sain", "Hypercholestérolémie")))
C(Carte("nfs-lignees", "212-06", "etiologies", "Anomalies des lignées et causes", "match", 2,
    "Associe chaque anomalie de l’hémogramme à une cause fréquente.",
    ["Anémie microcytaire : carence martiale ; neutropénie : médicament ; hyperéosinophilie : parasitose ; thrombocytose : carence martiale ou inflammation"],
    ["Valeurs absolues", "Contexte"],
    "Lignées",
    "Anémie microcytaire : carence martiale, inflammation, thalassémie ; macrocytaire : carence en B12 ou folates, alcool, myélodysplasie, régénération. Polyglobulie : primitive (Vaquez) ou secondaire (hypoxie, tumeur à EPO). Neutropénie : médicaments, infections virales, hémopathies, ethnique. Hyperneutrophilie : infection bactérienne, corticoïdes, inflammation, tabac. Hyperlymphocytose : viroses chez l’enfant, LLC chez l’adulte âgé. Hyperéosinophilie : allergie, parasitose, médicaments. Thrombopénie : PTI, médicaments (héparine), CIVD, hypersplénisme. Thrombocytose : carence martiale, inflammation, splénectomie, néoplasie myéloproliférative.",
    HEMA, saisie=appariement(("Anémie microcytaire", "Carence martiale"), ("Neutropénie sous antithyroïdien", "Agranulocytose médicamenteuse"), ("Hyperéosinophilie au retour des tropiques", "Parasitose à helminthes"), ("Hyperlymphocytose B chez un sujet de 75 ans", "Leucémie lymphoïde chronique"))))
C(Carte("nfs-enfant-hb", "212-07", "seuils", "Anémie chez l’enfant selon l’âge", "match", 2,
    "Associe chaque âge au seuil d’anémie de l’enfant.",
    ["Naissance < 14 g/dL ; 6 mois-6 ans < 11 g/dL ; 6-12 ans < 11,5 g/dL"],
    ["Nadir physiologique", "OMS"],
    "Normes pédiatriques",
    "Le taux d’hémoglobine varie avec l’âge : élevé à la naissance (anémie si < 14 g/dL), baisse physiologique avec un nadir vers 2-3 mois (anémie si < 9,5 g/dL environ), puis anémie si < 11 g/dL de 6 mois à 6 ans, < 11,5 g/dL de 6 à 12 ans, puis seuils de l’adulte à l’adolescence (< 12 g/dL, puis < 13 g/dL chez le garçon). Le VGM normal est plus bas chez le jeune enfant (environ 70 à 85 fL).",
    PED, saisie=appariement(("Nouveau-né", "Anémie si Hb < 14 g/dL"), ("Enfant de 6 mois à 6 ans", "Anémie si Hb < 11 g/dL"), ("Enfant de 6 à 12 ans", "Anémie si Hb < 11,5 g/dL"), ("Nourrisson de 2 à 3 mois", "Nadir physiologique de l’hémoglobine"))))
C(Carte("nfs-enfant-lignees", "212-08", "seuils", "Autres lignées chez l’enfant", "truefalse", 3,
    "Hémogramme de l’enfant : vrai ou faux ?",
    ["Lymphocytose physiologique du nourrisson, hyperleucocytose néonatale, plaquettes comme l’adulte"],
    ["Inversion de formule", "Neutropénie ethnique"],
    "Normes pédiatriques",
    "Chez l’enfant : hyperleucocytose physiologique à la naissance (jusqu’à 25-30 G/L), puis prédominance lymphocytaire physiologique chez le nourrisson et le jeune enfant (lymphocytes jusqu’à 8-10 G/L), avec inversion de la formule vers 4-6 ans ; neutropénie si PNN < 1,5 G/L après 1 an (< 1 G/L chez le nourrisson ; neutropénie ethnique bénigne fréquente chez les enfants d’origine africaine) ; plaquettes 150 à 400 G/L comme chez l’adulte.",
    PED, saisie=vrai_faux("V Les lymphocytes prédominent normalement chez le nourrisson | Les neutrophiles prédominent normalement chez le nourrisson", "V Le nouveau-né a une hyperleucocytose physiologique | Le nouveau-né a une leucopénie physiologique", "F Les plaquettes normales sont à 50 G/L chez l’enfant | Les plaquettes normales sont entre 150 et 400 G/L chez l’enfant", "F Une lymphocytose à 7 G/L chez un nourrisson impose un myélogramme | Une lymphocytose à 7 G/L est normale chez le nourrisson")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "nfs-indications": "edn-212-03-v58",
    "nfs-urgence": "edn-212-04-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("nfs-v-urgence", "212-04", "biologie", "Hémogramme en urgence", "truefalse", 5,
    "Hémogramme en urgence : vrai ou faux ?",
    ["Fièvre sous chimiothérapie, purpura, hémorragie"],
    ["Neutropénie", "Plaquettes", "Pâleur"],
    "Délai",
    "Un hémogramme est demandé en urgence devant une fièvre sous chimiothérapie ou sous traitement à risque de neutropénie (agranulocytose), un purpura, une hémorragie, une anémie mal tolérée, une suspicion de leucémie aiguë (cytopénies, blastes), une suspicion de microangiopathie thrombotique ou d’hémolyse aiguë.",
    HEMA, saisie=vrai_faux("V Un purpura justifie un hémogramme en urgence | Un purpura justifie un hémogramme programmé",
                           "V Une fièvre sous chimiothérapie impose un hémogramme urgent | Une fièvre sous chimiothérapie peut attendre",
                           "F Une anémie mal tolérée relève d’un bilan différé | Une anémie mal tolérée impose un hémogramme urgent")))
C(Carte("nfs-v-qualitatif", "212-02", "biologie", "Anomalies du frottis", "single", 6,
    "Frottis sanguin : corps de Howell-Jolly. Situation évoquée ?",
    ["Asplénie"],
    ["Rate", "Inclusions", "Splénectomie"],
    "Fonction splénique",
    "Les corps de Howell-Jolly (inclusions nucléaires dans les hématies) témoignent d’une asplénie anatomique ou fonctionnelle (splénectomie, drépanocytose). Schizocytes : microangiopathie thrombotique. Blastes : leucémie aiguë. Sphérocytes : sphérocytose héréditaire ou hémolyse auto-immune. Hématies en larme : myélofibrose.",
    HEMA, saisie=unique("+Asplénie", "Carence martiale", "Leucémie aiguë", "Microangiopathie thrombotique")))
C(Carte("nfs-v-indications", "212-03", "biologie", "Indications de l’hémogramme", "truefalse", 5,
    "Indications d’un hémogramme : vrai ou faux ?",
    ["Pâleur, infections, saignement, suivi de traitement"],
    ["Clinique", "Surveillance", "Bilan"],
    "Fréquent",
    "Indications de l’hémogramme : signes d’anémie, fièvre ou infections répétées, saignement ou purpura, adénopathies ou splénomégalie, altération de l’état général, bilan préopératoire selon le contexte, surveillance de traitements myélotoxiques (chimiothérapie, méthotrexate, antithyroïdiens) ou d’une héparine (plaquettes).",
    HEMA, saisie=vrai_faux("V Une héparine justifie une surveillance des plaquettes selon le contexte | Une héparine dispense de surveiller les plaquettes",
                           "V Le méthotrexate justifie une surveillance de l’hémogramme | Le méthotrexate est sans effet sur l’hémogramme",
                           "F Une splénomégalie ne justifie pas d’hémogramme | Une splénomégalie justifie un hémogramme")))
C(Carte("nfs-v-frottis", "212-05", "biologie", "Frottis sanguin", "truefalse", 6,
    "Frottis sanguin : vrai ou faux ?",
    ["Demandé si anomalie inexpliquée ou alerte"],
    ["Morphologie", "Schizocytes", "Blastes"],
    "Lecture au microscope",
    "Le frottis sanguin est demandé devant une cytopénie ou une hyperleucocytose inexpliquée, une suspicion de blastes, de schizocytes (MAT), d’hémolyse, de paludisme, ou quand l’automate déclenche une alarme. Il permet aussi de corriger une fausse thrombopénie par agrégation à l’EDTA.",
    HEMA, saisie=vrai_faux("V Il détecte une fausse thrombopénie à l’EDTA | Il ne permet pas de voir une agrégation plaquettaire",
                           "V Il recherche des schizocytes | Il ignore les schizocytes",
                           "F Il est inutile si l’automate signale une alarme | Il est demandé si l’automate signale une alarme")))
C(Carte("nfs-v-lignees", "212-06", "biologie", "Anomalies des lignées", "sort", 5,
    "Classe ces causes selon l’anomalie de l’hémogramme qu’elles donnent.",
    ["Bactérie, corticoïdes ; virus, LLC"],
    ["Lignée blanche", "Diagnostic", "Âge"],
    "Deux lignées",
    "Polynucléose neutrophile : infection bactérienne, corticoïdes, inflammation, tabac, néoplasie, syndrome myéloprolifératif. Lymphocytose : infections virales (mononucléose, coqueluche), leucémie lymphoïde chronique chez l’adulte. Éosinophilie : parasitose, allergie, médicaments. Thrombopénie : médicaments, PTI, CIVD, hypersplénisme.",
    HEMA, saisie=tri("Polynucléose neutrophile", "Lymphocytose", a=["Infection bactérienne", "Corticothérapie"], b=["Coqueluche", "Leucémie lymphoïde chronique", "Mononucléose"])))
C(Carte("nfs-v-normes-vf", "212-01", "seuils", "Normes de l’hémogramme adulte", "truefalse", 5,
    "Normes de l’hémogramme de l’adulte : vrai ou faux ?",
    ["Plaquettes 150-400 G/L ; PNN ≥ 1,5 G/L"],
    ["Seuils", "Neutropénie", "Thrombopénie"],
    "Valeurs",
    "Normes adultes : Hb ≥ 13 g/dL (homme) et ≥ 12 g/dL (femme), VGM 80-100 fL, leucocytes 4-10 G/L, PNN 1,5-7 G/L (neutropénie < 1,5 ; agranulocytose < 0,5), lymphocytes 1-4 G/L, plaquettes 150-400 G/L, réticulocytes 20-120 G/L. Chez les sujets d’ascendance africaine, une neutropénie modérée peut être ethnique.",
    HEMA, saisie=vrai_faux("V L’agranulocytose correspond à des PNN < 0,5 G/L | L’agranulocytose correspond à des PNN < 5 G/L",
                           "V Une neutropénie ethnique existe | La neutropénie ethnique est un mythe",
                           "F Des plaquettes à 120 G/L sont normales | Des plaquettes à 120 G/L définissent une thrombopénie")))
C(Carte("nfs-v-enfant-hb", "212-07", "seuils", "Anémie de l’enfant", "single", 6,
    "Enfant de {2-4} ans : seuil d’hémoglobine définissant l’anémie ?",
    ["11 g/dL"],
    ["Âge", "OMS", "Seuil"],
    "Pédiatrie",
    "Seuils d’anémie selon l’âge (OMS) : nouveau-né < 14 g/dL, nourrisson de 1 mois < 10 g/dL (anémie physiologique vers 2-3 mois), 6 mois à 5 ans < 11 g/dL, 5 à 12 ans < 11,5 g/dL, adolescent : seuils de l’adulte selon le sexe. La carence martiale est la cause la plus fréquente.",
    OMS, saisie=unique("+11 g/dL", "14 g/dL", "9 g/dL", "13 g/dL")))
C(Carte("nfs-v-enfant-lignees", "212-08", "seuils", "Lignées de l’enfant", "match", 6,
    "Associe chaque particularité de l’hémogramme à l’âge correspondant.",
    ["Nouveau-né : hyperleucocytose ; nourrisson : lymphocytose"],
    ["Naissance", "Petite enfance", "Formule"],
    "Physiologie",
    "Particularités de l’enfant : hyperleucocytose néonatale à prédominance de neutrophiles (jusqu’à 25-30 G/L) ; lymphocytose physiologique du nourrisson et du jeune enfant (lymphocytes majoritaires jusqu’à 4-6 ans) ; plaquettes aux normes de l’adulte ; macrocytose néonatale (VGM élevé à la naissance).",
    PED, saisie=appariement(("Nouveau-né", "Hyperleucocytose physiologique"), ("Nourrisson", "Lymphocytose physiologique"), ("Naissance", "VGM élevé"))))
C(Carte("nfs-w-urg-neutro", "212-04", "biologie", "Hémogramme en urgence", "single", 6,
    "Fièvre sous chimiothérapie : examen à demander en urgence ?",
    ["Hémogramme"],
    ["Neutrophiles", "Aplasie", "Infection"],
    "Neutropénie fébrile",
    "Une fièvre sous chimiothérapie impose un hémogramme en urgence à la recherche d’une neutropénie (< 0,5 G/L) : la neutropénie fébrile est une urgence (hémocultures, antibiothérapie probabiliste dans l’heure).",
    HEMA, saisie=unique("+Hémogramme", "Électrophorèse des protides", "Bilan lipidique", "Dosage de la TSH")))
C(Carte("nfs-w-urg-vf", "212-04", "biologie", "Hémogramme en urgence", "truefalse", 6,
    "Demander un hémogramme en urgence : vrai ou faux ?",
    ["Purpura : plaquettes en urgence"],
    ["Thrombopénie", "Saignement", "Muqueuses"],
    "Hémostase",
    "Un purpura, une hémorragie, une anémie mal tolérée, une fièvre sous chimiothérapie ou une suspicion de leucémie aiguë imposent un hémogramme en urgence. Une thrombopénie < 20 G/L avec saignement muqueux est grave.",
    HEMA, saisie=vrai_faux("V Un purpura justifie un hémogramme en urgence | Un purpura justifie un hémogramme à 1 mois",
                           "V Une anémie mal tolérée est une urgence | Une anémie mal tolérée peut attendre",
                           "V Les bulles hémorragiques buccales sont graves | Les bulles hémorragiques buccales sont banales")))
C(Carte("nfs-w-qualit-schizo", "212-02", "biologie", "Paramètres qualitatifs", "single", 6,
    "Frottis : schizocytes et thrombopénie avec insuffisance rénale. Syndrome ?",
    ["Microangiopathie"],
    ["Hématies fragmentées", "Hémolyse", "Urgence"],
    "Hémolyse mécanique",
    "Des schizocytes (hématies fragmentées) avec anémie hémolytique et thrombopénie évoquent une microangiopathie thrombotique (PTT, SHU) : urgence diagnostique et thérapeutique.",
    HEMA, saisie=unique("+Microangiopathie", "Carence martiale", "Thalassémie mineure", "Anémie inflammatoire")))
C(Carte("nfs-w-indic", "212-03", "biologie", "Indications d’un hémogramme", "single", 6,
    "Patient sous carbimazole avec angine fébrile : examen urgent ?",
    ["Hémogramme"],
    ["Antithyroïdien", "Neutrophiles", "Agranulocytose"],
    "Toxicité médicamenteuse",
    "Une fièvre ou une angine sous antithyroïdien de synthèse, clozapine ou métamizole impose un hémogramme en urgence à la recherche d’une agranulocytose (neutrophiles < 0,5 G/L).",
    HEMA, saisie=unique("+Hémogramme", "Dosage de la TSH", "Échographie thyroïdienne", "Prélèvement de gorge pour streptocoque")))
C(Carte("nfs-w-frottis", "212-05", "biologie", "Frottis sanguin", "single", 6,
    "Hyperleucocytose à 50 G/L avec cytopénies : examen indispensable ?",
    ["Frottis sanguin"],
    ["Blastes", "Lame", "Morphologie"],
    "Recherche de cellules anormales",
    "Le frottis sanguin est indiqué devant une hyperleucocytose inexpliquée, des cytopénies, une suspicion de blastes, de schizocytes, d’hémolyse ou d’hémopathie, et quand l’automate signale une alarme.",
    HEMA, saisie=unique("+Frottis sanguin", "Électrophorèse de l’hémoglobine", "Dosage de la vitamine B12", "Ferritinémie")))
C(Carte("nfs-w-lignees", "212-06", "biologie", "Anomalies des lignées", "match", 6,
    "Hémogramme : associe chaque anomalie à une cause fréquente.",
    ["Polynucléose : bactérie ; éosinophilie : parasite ; lymphocytose : virus"],
    ["Germes", "Helminthe", "Lymphocytes"],
    "Lignées blanches",
    "Polynucléose neutrophile : infection bactérienne, corticoïdes, tabac, inflammation. Hyperéosinophilie : parasitose (helminthes), allergie, médicament. Hyperlymphocytose : infection virale, coqueluche, LLC. Monocytose : infection chronique.",
    HEMA, saisie=appariement(("Polynucléose neutrophile", "Infection bactérienne"), ("Hyperéosinophilie", "Helminthose"), ("Hyperlymphocytose", "Coqueluche"))))

# --- couverture 2026-12 (vague 4) ---
C(Carte("nfs-u-frottis1", "212-02", "biologie", "Frottis sanguin", "match", 5,
    "Associe chaque anomalie du frottis à sa cause évocatrice.",
    ["Larmes : myélofibrose ; Jolly : asplénie"],
    ["Morphologie", "Hématies", "Neutrophiles"],
    "Paramètres qualitatifs",
    "Paramètres qualitatifs décrits sur le frottis : hématies en larme (myélofibrose), corps de Howell-Jolly (inclusions nucléaires dans les hématies, asplénie anatomique ou fonctionnelle), schizocytes (microangiopathie thrombotique), neutrophiles hypogranulaires (myélodysplasies).",
    HEMA, saisie=appariement(("Hématies en larme", "Myélofibrose"), ("Corps de Howell-Jolly", "Asplénie"), ("Schizocytes", "Microangiopathie thrombotique"), ("Neutrophiles hypogranulaires", "Myélodysplasie"))))
C(Carte("nfs-u-frottis2", "212-02", "biologie", "Corps de Howell-Jolly", "single", 5,
    "Inclusions nucléaires dans les hématies au frottis : contexte ?",
    ["Asplénie"],
    ["Rate", "Splénectomie", "Drépanocytose"],
    "Frottis",
    "Les corps de Howell-Jolly (inclusions nucléaires dans les hématies) témoignent d’une asplénie anatomique (splénectomie) ou fonctionnelle (drépanocytose).",
    HEMA, saisie=unique("+Asplénie", "Carence martiale", "Thalassémie mineure", "Leucémie lymphoïde chronique")))
C(Carte("nfs-u-frottis3", "212-02", "biologie", "Frottis sanguin", "single", 5,
    "Hémogramme : paramètres qualitatifs, comment sont-ils obtenus ?",
    ["Frottis sanguin"],
    ["Microscope", "Lame", "Morphologie"],
    "Méthode",
    "Les paramètres quantitatifs sont mesurés par l’automate ; les paramètres qualitatifs (morphologie des hématies, leucocytes et plaquettes) sont décrits sur le frottis sanguin au microscope.",
    HEMA, saisie=unique("+Frottis sanguin", "Myélogramme", "Électrophorèse de l’hémoglobine", "Cytométrie de flux")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("nfs-q-urg1", "212-04", "medicaments", "Agranulocytose médicamenteuse", "single", 5,
    "Fièvre et angine sous carbimazole : examen urgent ?",
    ["Hémogramme"],
    ["Neutrophiles", "Antithyroïdien", "Agranulocytose"],
    "Examen",
    "Indications d’un hémogramme en urgence : fièvre sous chimiothérapie ou sous médicament à risque d’agranulocytose (antithyroïdiens, clozapine, métamizole), purpura, hémorragie, anémie mal tolérée, suspicion de leucémie aiguë ; une thrombopénie < 20 G/L avec saignement muqueux est grave ; le résultat doit être transmis sans délai.",
    HEMA, saisie=unique("+Hémogramme", "TSH", "Sérologie EBV", "Prélèvement de gorge")))
C(Carte("nfs-q-urg2", "212-04", "seuils", "Thrombopénie grave", "single", 5,
    "Purpura avec bulles hémorragiques buccales : seuil de plaquettes grave ?",
    ["< 20 G/L"],
    ["Muqueux", "Saignement", "Purpura"],
    "Seuil",
    "Une thrombopénie < 20 G/L avec saignement muqueux (bulles hémorragiques buccales) est grave et impose une prise en charge urgente.",
    HEMA, saisie=unique("+< 20 G/L", "< 150 G/L", "< 100 G/L", "> 400 G/L")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("nfs-g-enf1", "212-07", "seuils", "Anémie du grand enfant", "single", 5,
    "Enfant de {6-11} ans : seuil d’hémoglobine définissant l’anémie ?",
    ["11,5 g/dL"],
    ["Âge", "Carence martiale"],
    "Normes",
    "Seuils d’anémie (OMS) : naissance < 14 g/dL, 6 mois-6 ans < 11 g/dL, 6-12 ans < 11,5 g/dL, puis seuils de l’adulte à l’adolescence. La carence martiale est la cause la plus fréquente.",
    OMS, saisie=unique("+11,5 g/dL", "14 g/dL", "10,5 g/dL", "13 g/dL")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("nfs-d-ind2", "212-03", "biologie", "Agranulocytose", "single", 5,
    "Agranulocytose : seuil de neutrophiles ?",
    ["< 0,5 G/L"],
    ["Polynucléaires", "Infection grave"],
    "Seuil",
    "Agranulocytose : neutrophiles < 0,5 G/L ; urgence infectieuse.",
    HEMA, saisie=unique("+< 0,5 G/L", "< 4 G/L", "< 10 G/L", "< 2 G/L")))
C(Carte("nfs-d-ind3", "212-03", "biologie", "Médicaments à risque", "multi", 5,
    "Fièvre sous traitement : médicaments imposant un hémogramme urgent ?",
    ["Antithyroïdiens de synthèse, clozapine, métamizole"],
    ["Agranulocytose", "Toxicité médullaire"],
    "Iatrogénie",
    "Antithyroïdiens de synthèse, clozapine, métamizole, chimiothérapies : toute fièvre impose un hémogramme en urgence.",
    HEMA, saisie=multiple("+Antithyroïdien de synthèse", "+Clozapine", "+Métamizole", "Paracétamol", "Oméprazole")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("nfs-b-lig1", "212-06", "etiologies", "Polyglobulie primitive", "single", 4,
    "Polyglobulie vraie avec JAK2 muté : diagnostic ?",
    ["Maladie de Vaquez"],
    ["Myéloprolifératif", "Primitive"],
    "Diagnostic",
    "Polyglobulie : maladie de Vaquez (néoplasie myéloproliférative, JAK2) ou secondaire (hypoxie, EPO). Lymphocytose : viroses chez l’enfant, LLC chez l’adulte. Microcytose : carence martiale, thalassémie. Macrocytose : B12/folates, alcool, myélodysplasie. Thrombocytose : carence martiale, inflammation, syndrome myéloprolifératif.",
    HEMA, saisie=unique("+Maladie de Vaquez", "Polyglobulie secondaire à l’hypoxie", "Leucémie lymphoïde chronique", "Thalassémie mineure")))
C(Carte("nfs-b-lig2", "212-06", "etiologies", "Microcytose sans carence", "single", 4,
    "Microcytose, ferritine normale, globules rouges nombreux : cause ?",
    ["Thalassémie"],
    ["Électrophorèse", "Origine"],
    "Cause",
    "Une microcytose avec ferritine normale et nombre de globules rouges élevé évoque un trait thalassémique (électrophorèse de l’hémoglobine).",
    HEMA, saisie=unique("+Thalassémie", "Carence martiale", "Carence en vitamine B12", "Myélodysplasie")))
C(Carte("nfs-b-lig3", "212-06", "etiologies", "Macrocytose du sujet âgé", "single", 5,
    "Sujet âgé, macrocytose et bicytopénie sans carence : piste ?",
    ["Myélodysplasie"],
    ["Myélogramme", "Dysplasie"],
    "Cause",
    "Macrocytose sans carence ni alcool, avec cytopénies, chez le sujet âgé : myélodysplasie (myélogramme).",
    HEMA, saisie=unique("+Myélodysplasie", "Thalassémie", "Carence martiale", "Drépanocytose")))
C(Carte("nfs-b-lig4", "212-06", "etiologies", "Lymphocytose de l’enfant", "single", 4,
    "Hyperlymphocytose de l’enfant : cause la plus fréquente ?",
    ["Virose"],
    ["Coqueluche", "Âge"],
    "Cause",
    "Chez l’enfant, une hyperlymphocytose est le plus souvent liée à une virose (ou coqueluche) ; chez l’adulte de plus de 50 ans, penser LLC.",
    PED, saisie=unique("+Virose", "Leucémie lymphoïde chronique", "Lymphome de Hodgkin", "Corticothérapie")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("nfs-r-fro1", "212-05", "biologie", "Frottis sanguin : indications", "match", 4,
    "Associer anomalie et apport du frottis",
    ["Associer"],
    ["Giemsa", "Microscope"],
    "Frottis",
    "Frottis examiné au microscope après coloration de May-Grünwald-Giemsa : blastes (leucémie), lymphocytes hyperbasophiles (syndrome mononucléosique), schizocytes (microangiopathie thrombotique), agrégats plaquettaires (fausse thrombopénie, à vérifier sur tube citraté) ; paludisme : frottis, goutte épaisse et test rapide.",
    HEMA, saisie=appariement(("Schizocytes", "Microangiopathie thrombotique"), ("Agrégats plaquettaires", "Fausse thrombopénie"), ("Lymphocytes hyperbasophiles", "Syndrome mononucléosique"), ("Blastes", "Leucémie aiguë"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("nfs-t-val1", "212-01", "seuils", "Valeurs normales de l’hémogramme", "match", 3,
    "Hémogramme adulte : valeur normale ?",
    ["Appariement"],
    ["Valeurs absolues", "G/L"],
    "Normes",
    "Leucocytes 4 à 10 G/L ; lymphocytes 1 à 4 G/L ; réticulocytes 20 à 80 G/L (anémie régénérative au-delà de 120-150 G/L) ; CCMH 32 à 36 g/dL ; plaquettes 150 à 400 G/L. Les valeurs absolues comptent, pas les pourcentages.",
    HEMA, saisie=appariement(("Leucocytes", "4 à 10 G/L"), ("Lymphocytes", "1 à 4 G/L"), ("CCMH", "32 à 36 g/dL"), ("Plaquettes", "150 à 400 G/L"))))
C(Carte("nfs-t-val2", "212-01", "seuils", "Anémie régénérative", "single", 4,
    "Anémie régénérative : réticulocytes au-delà de ?",
    ["120-150 G/L"],
    ["Hémolyse", "Saignement"],
    "Normes",
    "Réticulocytes normaux 20 à 80 G/L ; anémie régénérative au-delà de 120-150 G/L (hémolyse, saignement aigu).",
    HEMA, saisie=unique("+120-150 G/L", "20 G/L", "50 G/L", "500 G/L au minimum")))
C(Carte("nfs-t-enf1", "212-08", "seuils", "Hémogramme de l’enfant", "truefalse", 4,
    "Formule leucocytaire de l’enfant : vrai ou faux ?",
    ["Évaluer"],
    ["Âge", "Africaine"],
    "Normes pédiatriques",
    "Leucocytes jusqu’à 25-30 G/L chez le nouveau-né ; lymphocytes majoritaires jusqu’à 4-6 ans (lymphocytes jusqu’à 8-10 G/L), avec inversion de la formule vers 4-6 ans ; neutropénie si PNN < 1,5 G/L après 1 an ; neutropénie ethnique bénigne fréquente chez les enfants d’origine africaine.",
    PED, saisie=vrai_faux("V Lymphocytes majoritaires jusqu’à 4-6 ans | Neutrophiles majoritaires dès 1 an", "V Neutropénie si PNN < 1,5 G/L après 1 an | Neutropénie si PNN < 4 G/L après 1 an", "V Neutropénie ethnique bénigne possible | Neutropénie de l’enfant africain pathologique")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("nfs-c-fro1", "212-02", "biologie", "Frottis sanguin", "match", 3,
    "Anomalie du frottis et cause : appariez.",
    ["Appariement"],
    ["Hématies", "Morphologie"],
    "Frottis",
    "Corps de Howell-Jolly (inclusions nucléaires dans les hématies) : asplénie anatomique ou fonctionnelle. Sphérocytes : sphérocytose héréditaire, hémolyse auto-immune. Schizocytes : microangiopathie thrombotique. Rouleaux : dysglobulinémies (myélome).",
    HEMA, saisie=appariement(("Corps de Howell-Jolly", "Asplénie"), ("Sphérocytes", "Sphérocytose héréditaire"), ("Schizocytes", "Microangiopathie thrombotique"), ("Rouleaux", "Dysglobulinémie"))))
C(Carte("nfs-c-fro2", "212-02", "biologie", "Quantitatif ou qualitatif", "truefalse", 2,
    "Hémogramme : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Automate", "Frottis"],
    "Paramètres",
    "Les paramètres quantitatifs (numérations, VGM, CCMH) sont mesurés par l’automate ; les paramètres qualitatifs (morphologie) sont appréciés sur le frottis au microscope, demandé si anomalie.",
    HEMA, saisie=vrai_faux("V Morphologie au frottis | Morphologie par l’automate sans frottis", "V Numérations par l’automate | Numérations au microscope en routine", "V Frottis demandé si anomalie | Frottis réalisé en routine sans anomalie")))
C(Carte("nfs-c-fro3", "212-02", "biologie", "Corps de Howell-Jolly", "unique", 3,
    "Corps de Howell-Jolly au frottis : signification ?",
    ["Asplénie"],
    ["Rate", "Inclusions"],
    "Interprétation",
    "Les corps de Howell-Jolly sont des inclusions nucléaires dans les hématies, qui témoignent d’une asplénie anatomique ou fonctionnelle (drépanocytose).",
    HEMA, saisie=unique("+Asplénie", "Carence en fer", "Thalassémie mineure", "Leucémie aiguë")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("nfs-n2-urg1", "212-04", "prises-en-charge", "NFS en urgence", "multiple", 3,
    "Situations justifiant une NFS en urgence ?",
    ["Fièvre sous antithyroïdien de synthèse", "Purpura cutanéomuqueux", "Fièvre sous chimiothérapie", "Pâleur avec dyspnée"],
    ["Hémogramme", "Délai"],
    "Urgence",
    "NFS urgente : fièvre sous médicament à risque d’agranulocytose (antithyroïdiens, clozapine, métamizole) ou sous chimiothérapie (neutropénie fébrile), purpura ou saignement muqueux (thrombopénie < 20 G/L grave), anémie mal tolérée, suspicion de microangiopathie thrombotique. Résultat transmis sans délai.",
    HEMA, saisie=multiple("+Fièvre sous antithyroïdien de synthèse", "+Purpura cutanéomuqueux", "+Fièvre sous chimiothérapie", "+Pâleur avec dyspnée", "Bilan annuel d’un sujet sain", "Asthénie depuis 6 mois")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("nfs-r2-lig1", "212-06", "biologie", "Anomalies des lignées", "match", 3,
    "Associer l’anomalie de l’hémogramme à l’orientation principale.",
    ["Appariement"],
    ["Hémogramme", "Orientation"],
    "Lignées",
    "Microcytose avec ferritine basse : carence martiale ; microcytose avec ferritine normale : inflammation ou thalassémie (électrophorèse de l’hémoglobine). Macrocytose sans carence ni alcool chez l’adulte de plus de 50 ans : myélogramme (myélodysplasie). Polyglobulie ou thrombocytose persistante : néoplasie myéloproliférative (JAK2).",
    HEMA, saisie=appariement(("Microcytose avec ferritine normale", "Électrophorèse de l’hémoglobine"), ("Macrocytose inexpliquée après 50 ans", "Myélogramme"), ("Thrombocytose persistante", "Recherche de JAK2"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("nfs-s2-enf1", "212-07", "seuils", "Anémie de l’enfant : seuils", "match", 3,
    "Associer chaque âge au seuil d’anémie.",
    ["Appariement"],
    ["Hémoglobine", "Âge"],
    "Normes",
    "Le taux d’hémoglobine varie avec l’âge (OMS) : anémie si Hb < 11 g/dL de 6 mois à 5 ans, < 11,5 g/dL de 5 à 12 ans, puis seuils de l’adulte à l’adolescence selon le sexe (< 12 g/dL chez la fille, puis < 13 g/dL chez le garçon). Le VGM normal est plus bas chez le jeune enfant. La carence martiale est la cause la plus fréquente.",
    OMS, saisie=appariement(("6 mois à 5 ans", "< 11 g/dL"), ("5 à 12 ans", "< 11,5 g/dL"), ("Garçon pubère", "< 13 g/dL"))))

# --- couverture 2026-12 (vague 33) ---
C(Carte("nfs-a3-agr1", "212-04", "biologie", "NFS en urgence : transmission", "truefalse", 2,
    "NFS urgente sous médicament à risque : vrai ou faux ?",
    ["Vrai/Faux"],
    ["NFS", "Urgence"],
    "Indications",
    "Hémogramme en urgence : fièvre sous chimiothérapie ou sous médicament à risque d’agranulocytose (antithyroïdiens, clozapine), purpura, hémorragie, pâleur mal tolérée, suspicion de microangiopathie thrombotique ; le résultat doit être transmis sans délai. Thrombopénie < 20 G/L avec saignement muqueux = grave ; neutropénie fébrile = urgence.",
    HEMA, saisie=vrai_faux("V Résultat transmis sans délai | Résultat transmis au prochain rendez-vous", "V Suspicion de MAT | Suspicion de carence martiale", "V Fièvre sous clozapine | Fièvre sous paracétamol")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("nfs-b3-tear1", "212-02", "biologie", "Frottis : dacryocytes", "unique", 2,
    "Hématies en larme (dacryocytes) au frottis : contexte évocateur ?",
    ["Myélofibrose"],
    ["Frottis", "Hématies"],
    "Forme",
    "Paramètres qualitatifs de l’hémogramme : frottis sanguin (les paramètres quantitatifs sont mesurés par l’automate) ; schizocytes : microangiopathie thrombotique (urgence diagnostique) ; corps de Howell-Jolly : asplénie anatomique ou fonctionnelle ; sphérocytes : hémolyse auto-immune ou sphérocytose ; dacryocytes : myélofibrose ; blastes : leucémie aiguë.",
    HEMA, saisie=unique("+Myélofibrose", "Asplénie", "Carence martiale", "Microangiopathie thrombotique")))
C(Carte("nfs-b3-sph1", "212-02", "biologie", "Frottis : sphérocytes", "unique", 2,
    "Sphérocytes au frottis avec anémie hémolytique : causes ?",
    ["Auto-anticorps ou défaut de membrane"],
    ["Frottis", "Anémie"],
    "Sphérocytes",
    "Sphérocytes : hémolyse auto-immune (test de Coombs positif) ou sphérocytose héréditaire (Minkowski-Chauffard) ; schizocytes : MAT ; corps de Howell-Jolly : asplénie.",
    HEMA, saisie=unique("+Auto-anticorps ou défaut de membrane", "Asplénie fonctionnelle", "Myélofibrose primitive", "Carence ancienne en vitamine B12 et folates")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("nfs-g3-reti1", "212-02", "biologie", "Réticulocytes : interprétation", "unique", 2,
    "Anémie normocytaire avec réticulocytes à 250 G/L : orientation ?",
    ["Hémolyse ou hémorragie"],
    ["Sang", "Réticulocytes"],
    "Orientation",
    "Réticulocytes : anémie régénérative (> 120-150 G/L) : hémorragie aiguë, hémolyse, phase de réparation ; arégénérative : origine centrale (carence, insuffisance médullaire, inflammation, insuffisance rénale) ; frottis : schizocytes (MAT), sphérocytes (hémolyse), dacryocytes (myélofibrose), Howell-Jolly (asplénie).",
    HEMA, saisie=unique("+Hémolyse ou hémorragie", "Insuffisance médullaire", "Carence en folates", "Anémie inflammatoire")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("nfs-l3-fro1", "212-02", "biologie", "Frottis sanguin", "match", 2,
    "Associer chaque anomalie du frottis à sa signification",
    ["Appariement"],
    ["Frottis", "Sang"],
    "Qualitatif",
    "Les paramètres qualitatifs sont décrits sur le frottis sanguin (les quantitatifs sont mesurés par l’automate) : corps de Howell-Jolly : asplénie anatomique ou fonctionnelle ; schizocytes : microangiopathie thrombotique, urgence diagnostique ; sphérocytes : maladie de Minkowski-Chauffard ou hémolyse auto-immune (test de Coombs positif) ; lymphocytes hyperbasophiles : syndrome mononucléosique ; blastes : leucémie aiguë.",
    HEMA, saisie=appariement(("Corps de Howell-Jolly", "Asplénie"), ("Schizocytes", "Microangiopathie thrombotique"), ("Sphérocytes", "Minkowski-Chauffard"), ("Lymphocytes hyperbasophiles", "Syndrome mononucléosique"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("nfs-o3-qual1", "212-02", "biologie", "Hémogramme : anomalies du frottis", "match", 2,
    "Frottis sanguin : relier chaque anomalie morphologique à ce qu’elle évoque",
    ["Appariement"],
    ["Frottis", "Cellules"],
    "Qualitatif",
    "Les paramètres qualitatifs sont décrits sur le frottis sanguin (les paramètres quantitatifs sont mesurés par l’automate) : schizocytes (hémolyse mécanique, microangiopathie : urgence diagnostique), corps de Jolly (témoignent d’une asplénie anatomique ou fonctionnelle), sphérocytes (sphérocytose, hémolyse auto-immune avec test de Coombs positif), blastes (leucémie aiguë), neutrophiles hypogranulaires des myélodysplasies, hématies en larme (myélofibrose).",
    HEMA, saisie=appariement(("Schizocytes", "Microangiopathie thrombotique"), ("Corps de Jolly", "Asplénie"), ("Hématies en larme", "Myélofibrose"), ("Neutrophiles hypogranulaires", "Myélodysplasie"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("nfs-q3-ret1", "212-02", "biologie", "Hémogramme : automate, frottis, réticulocytes", "truefalse", 2,
    "Hémogramme : automate, frottis et réticulocytes, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sang", "Laboratoire"],
    "Paramètres",
    "Les paramètres quantitatifs de l’hémogramme sont mesurés par l’automate ; les paramètres qualitatifs reposent sur le frottis (schizocytes, blastes : urgence diagnostique ; corps de Howell-Jolly : asplénie anatomique ou fonctionnelle) ; anémie régénérative si réticulocytes > 120-150 G/L.",
    HEMA, saisie=vrai_faux("V Paramètres quantitatifs mesurés par l’automate | Paramètres quantitatifs lus au microscope", "V Régénérative si réticulocytes > 120-150 G/L | Régénérative si réticulocytes < 50 G/L", "V Schizocytes : urgence diagnostique | Schizocytes : découverte sans urgence")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("nfs-s3-mat1", "212-04", "biologie", "Suspicion de MAT : examen associé", "unique", 2,
    "Suspicion de microangiopathie thrombotique : examen à demander avec la NFS ?",
    ["Frottis (schizocytes)"],
    ["Plaquettes", "Hémolyse"],
    "Examen",
    "Indications d’un hémogramme en urgence : syndrome hémorragique ou purpura (une thrombopénie < 20 G/L avec saignement muqueux est grave), fièvre sous traitement à risque de neutropénie (la neutropénie fébrile est une urgence), suspicion de microangiopathie thrombotique (frottis à la recherche de schizocytes), anémie mal tolérée.",
    HEMA, saisie=unique("+Frottis (schizocytes)", "Électrophorèse de l’hémoglobine", "Myélogramme", "Ferritine")))
C(Carte("nfs-s3-ret1", "212-02", "biologie", "Réticulocytes bas : origine", "unique", 2,
    "Anémie normocytaire, réticulocytes à 40 G/L : origine ?",
    ["Centrale (médullaire)"],
    ["Anémie", "Hématies"],
    "Origine",
    "Paramètres qualitatifs de l’hémogramme : réticulocytes (origine centrale si < 120 G/L par insuffisance médullaire, périphérique si élevés en phase de réparation ou d’hémolyse) ; frottis : corps de Howell-Jolly qui témoignent d’une asplénie anatomique ou fonctionnelle, schizocytes, sphérocytes, blastes.",
    HEMA, saisie=unique("+Centrale (médullaire)", "Hémolyse périphérique", "Saignement aigu récent", "Phase de réparation")))
C(Carte("nfs-s3-preop1", "212-03", "biologie", "Hémogramme préopératoire", "unique", 2,
    "Hémogramme préopératoire : prescription ?",
    ["Selon le contexte clinique"],
    ["Chirurgie", "Sang"],
    "Prescription",
    "Indications de l’hémogramme : signes d’anémie, de syndrome hémorragique, infection grave ou altération de l’état général, fièvre sous traitement à risque (carbimazole, métamizole : hémogramme en urgence à la recherche d’une agranulocytose), surveillance de traitements ; en bilan préopératoire selon le contexte, non systématique.",
    HEMA, saisie=unique("+Selon le contexte clinique", "Systématique avant toute chirurgie", "Jamais utile avant une chirurgie", "Seulement après 75 ans")))

# --- questions nouvelles v69 ---
C(Carte("v69-212-01", "212-05", "biologie", "Hématies en cible", "unique", 6,
    "Frottis : hématies en cible. Quelle maladie de l’hémoglobine ?",
    ["Thalassémie"],
    ["Microcytose sans carence", "Drépanocytose aussi"],
    "Électrophorèse à demander",
    "Les cellules cibles s’observent dans la thalassémie, l’hémoglobine C, la drépanocytose et la cholestase : microcytose et ferritine normale orientent.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Thalassémie", "Hémophilie", "Leucémie aiguë", "Maladie de Willebrand")))
C(Carte("v69-212-02", "212-08", "seuils", "Plaquettes de l’enfant", "unique", 3,
    "Plaquettes d’un enfant : quelles valeurs normales ?",
    ["150 à 450 G/L"],
    ["Dès la naissance", "Contrairement aux globules blancs"],
    "Comme l’adulte",
    "La norme des plaquettes est la même à tous les âges : 150 à 450 G/L ; seuls l’hémoglobine, le VGM et la formule changent avec l’âge.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, hémogramme de l’enfant", "https://www.cnpu.fr"), saisie=unique("+150 à 450 G/L", "50 à 100 G/L", "600 à 900 G/L", "20 à 150 G/L")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-212-01", "212-01", "biologie", "Hémogramme", "unique", 5,
    "Volume globulaire moyen : seuil de la macrocytose chez l’adulte ?",
    ["> 100 fL"],
    ["B12, alcool", "Au-delà de la normale"],
    "Repère",
    "Microcytose < 80 fL, macrocytose > 100 fL.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+> 100 fL", "> 80 fL", "> 90 fL", "> 130 fL")))
C(Carte("v70-212-02", "212-01", "biologie", "Hémogramme", "unique", 5,
    "VGM : comment le calcule-t-on ?",
    ["Hématocrite sur nombre d’hématies"],
    ["En femtolitres", "Paramètre dérivé"],
    "Biologie",
    "VGM = Ht/GR ; TCMH = Hb/GR ; CCMH = Hb/Ht.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Hématocrite sur nombre d’hématies", "Hémoglobine sur nombre d’hématies", "Plaquettes sur hématocrite", "Fer sur ferritine")))
C(Carte("v70-212-03", "212-03", "biologie", "Hémogramme", "unique", 5,
    "Avant une première injection d’héparine : quel paramètre de la NFS noter ?",
    ["Plaquettes"],
    ["Valeur de référence", "TIH"],
    "Biologie",
    "Une valeur initiale permet de dépister une thrombopénie induite par l’héparine.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Plaquettes", "Lymphocytes", "VGM", "Éosinophiles")))
C(Carte("v70-212-04", "212-03", "signes", "Hémogramme", "unique", 5,
    "Quel trio de syndromes impose une NFS en urgence ?",
    ["Anémique, infectieux, hémorragique"],
    ["Insuffisance médullaire", "Pâleur, fièvre, purpura"],
    "Sémiologie",
    "Les trois traduisent l’atteinte des trois lignées : leucémie aiguë, aplasie.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Anémique, infectieux, hémorragique", "Digestif, rénal, cutané", "Vestibulaire, moteur, visuel", "Anxieux, dépressif, maniaque")))
C(Carte("v70-212-05", "212-05", "biologie", "Frottis sanguin", "unique", 5,
    "Hématies en rouleaux au frottis : maladie évoquée ?",
    ["Myélome"],
    ["Protéines élevées", "VS accélérée"],
    "Biologie",
    "Les immunoglobulines en excès empilent les hématies.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Myélome", "Thalassémie", "Sphérocytose", "Hémophilie")))
C(Carte("v70-212-06", "212-05", "biologie", "Frottis sanguin", "unique", 5,
    "Polynucléaires hypersegmentés au frottis : quelle cause ?",
    ["Carence en vitamine B12"],
    ["Macrocytose", "Folates aussi"],
    "Biologie",
    "Noyau à plus de 5 lobes : carence en B12 ou en folates.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Carence en vitamine B12", "Carence en vitamine C", "Infection virale", "Hémolyse")))
C(Carte("v70-212-07", "212-07", "biologie", "Hémogramme de l’enfant", "unique", 5,
    "Nourrisson de 2 mois, hémoglobine à 9,8 g/dL, bon état : interprétation ?",
    ["Nadir physiologique"],
    ["Hémoglobine fœtale remplacée", "Pas de traitement"],
    "Biologie",
    "L’hémoglobine baisse vers 2-3 mois (≈ 9,5-10 g/dL) puis remonte.",
    ("OMS · Haemoglobin concentrations for the diagnosis of anaemia, 2011 ; guideline 2024", "https://www.who.int"), saisie=unique("+Nadir physiologique", "Leucémie", "Hémolyse", "Carence profonde")))
C(Carte("v70-212-08", "212-07", "biologie", "Hémogramme de l’enfant", "unique", 5,
    "VGM normal d’un enfant de 2 ans par rapport à l’adulte ?",
    ["Plus bas"],
    ["Taille des hématies", "Premières années de vie"],
    "Biologie",
    "Limite basse ≈ 70 + âge en années avant 10 ans.",
    ("OMS · Haemoglobin concentrations for the diagnosis of anaemia, 2011 ; guideline 2024", "https://www.who.int"), saisie=unique("+Plus bas", "Plus haut", "Variable selon l’heure", "Indosable")))
C(Carte("v70-212-09", "212-08", "biologie", "Hémogramme de l’enfant", "unique", 5,
    "Formule leucocytaire à 2 ans : cellule majoritaire ?",
    ["Lymphocyte"],
    ["Inversion avant 4-6 ans", "Physiologique"],
    "Biologie",
    "Lymphocytose relative physiologique jusqu’à 4-6 ans.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, hémogramme de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Lymphocyte", "Neutrophile", "Éosinophile", "Monocyte")))
C(Carte("v70-212-10", "212-08", "biologie", "Hémogramme de l’enfant", "unique", 6,
    "Nouveau-né : leucocytes à 20 G/L, sans signe d’infection. Interprétation ?",
    ["Normal"],
    ["Jusqu’à 25-30 G/L", "Premiers jours"],
    "Biologie",
    "L’hyperleucocytose néonatale est physiologique à la naissance.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, hémogramme de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Normal", "Leucémie", "Sepsis certain", "Aplasie")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-212-11", "212-05", "biologie", "Frottis sanguin", "unique", 4,
    "Schizocytes au frottis : que subissent les globules rouges ?",
    ["Une fragmentation"],
    ["Microangiopathie", "Urgence"],
    "Biologie",
    "Schizocytes + thrombopénie : microangiopathie thrombotique.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Une fragmentation", "Une carence en fer", "Un défaut de synthèse", "Une phagocytose splénique")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-212-12", "212-05", "biologie", "Frottis sanguin", "unique", 6,
    "Corps de Howell-Jolly au frottis : que signifient-ils ?",
    ["Absence de rate fonctionnelle"],
    ["Restes nucléaires", "Vaccins à prévoir"],
    "Biologie",
    "Physiologiques après splénectomie ; ailleurs, chercher une asplénie.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Absence de rate fonctionnelle", "Insuffisance rénale", "Hémolyse mécanique", "Intoxication au plomb")))
C(Carte("v70-212-13", "212-05", "biologie", "Frottis sanguin", "unique", 5,
    "Ombres de Gumprecht au frottis : quelle hémopathie ?",
    ["Leucémie lymphoïde chronique"],
    ["Noyaux écrasés", "Sujet âgé"],
    "Biologie",
    "Ce sont des lymphocytes fragiles éclatés à l’étalement.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Leucémie lymphoïde chronique", "Leucémie myéloïde chronique", "Myélome", "Maladie de Vaquez")))
C(Carte("v70-212-14", "212-08", "biologie", "Hémogramme", "unique", 5,
    "PNN à 1,2 G/L chez un adulte sain d’ascendance africaine : quelle cause ?",
    ["Variant ethnique bénin"],
    ["Absence d’infections", "Phénotype Duffy négatif"],
    "Biologie",
    "Chiffres stables et anciens : aucun bilan lourd.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, hémogramme de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Variant ethnique bénin", "Leucémie aiguë", "Hypersplénisme", "Carence en cuivre")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-212-15", "212-03", "medicaments", "Hémogramme", "unique", 7,
    "Clozapine : à quel rythme la NFS les premières semaines ?",
    ["Hebdomadaire"],
    ["18 semaines", "Agranulocytose"],
    "Traitement",
    "Puis mensuelle jusqu’à 1 an, toutes les 12 semaines la 2e année, annuelle ensuite (ANSM 2025).",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Hebdomadaire", "Quotidien", "Mensuel", "Bihebdomadaire à vie")))
C(Carte("v70-212-16", "212-04", "biologie", "Hémogramme en urgence", "unique", 6,
    "Leucocytes à 150 G/L, blastes, dyspnée : quelle urgence ?",
    ["Leucostase"],
    ["Poumon et cerveau", "Hydroxyurée"],
    "Biologie",
    "Ne pas transfuser de globules rouges sans avis.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Leucostase", "Coagulopathie de consommation", "Polyglobulie", "Hyperviscosité protéique")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-212-17", "212-01", "seuils", "Hémogramme", "unique", 6,
    "TCMH : quelles valeurs normales ?",
    ["27 à 32 pg"],
    ["Hémoglobine par globule", "Basse si hypochromie"],
    "Seuil",
    "Se calcule par hémoglobine sur nombre d’hématies.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+27 à 32 pg", "10 à 15 pg", "50 à 60 pg", "80 à 100 pg")))
C(Carte("v70-212-18", "212-03", "biologie", "Hémogramme", "unique", 7,
    "Linézolide prolongé : quel examen sanguin chaque semaine ?",
    ["Hémogramme"],
    ["Thrombopénie", "Au-delà de 10 à 14 jours"],
    "Exploration",
    "Neuropathie optique au-delà d’un mois.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Hémogramme", "Ferritine", "Lipase", "Électrophorèse")))
C(Carte("v70-212-19", "212-07", "biologie", "Hémogramme de l’enfant", "unique", 6,
    "Enfant de 2 ans : quelle lignée blanche domine normalement ?",
    ["Lymphocytes"],
    ["Formule inversée", "Jusqu’à 4-6 ans"],
    "Biologie",
    "Ne pas la prendre pour une anomalie.",
    ("OMS · Haemoglobin concentrations for the diagnosis of anaemia, 2011 ; guideline 2024", "https://www.who.int"), saisie=unique("+Lymphocytes", "Neutrophiles", "Éosinophiles", "Basophiles")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-212-20", "212-04", "biologie", "Hémogramme", "unique", 7,
    "Anémie profonde, réticulocytes à 5 G/L : quelle urgence virale évoquer ?",
    ["Érythroblastopénie"],
    ["Parvovirus B19", "Drépanocytose"],
    "Biologie",
    "Transfuser et surveiller ; IgIV si immunodéprimé.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Érythroblastopénie", "Hémolyse aiguë", "Séquestration splénique", "Hémorragie occulte")))
C(Carte("v71-212-01", "212-01", "seuils", "Réticulocytes", "unique", 4,
    "Au-dessus de quelle valeur les réticulocytes prouvent-ils une anémie régénérative ?",
    ["150 G/L"],
    ["Hémolyse, saignement", "Moelle réactive"],
    "Valeur",
    "En dessous, la moelle ne répond pas : carence, inflammation, insuffisance médullaire.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+150 G/L", "15 G/L", "50 G/L", "1 000 G/L")))
C(Carte("v71-212-02", "212-01", "seuils", "Grandes hématies", "unique", 3,
    "À partir de quel volume les hématies d’un adulte sont-elles trop grandes ?",
    ["100 fL"],
    ["Alcool, B12, folates", "Normale dès 80"],
    "Volume",
    "L’enfant a des hématies plus petites, le nouveau-né de plus grandes.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+100 fL", "80 fL", "90 fL", "150 fL")))
C(Carte("v71-212-03", "212-01", "mecanismes", "Calcul du VGM", "unique", 6,
    "Par quoi divise-t-on l’hématocrite pour obtenir le VGM ?",
    ["Nombre d’hématies"],
    ["Résultat en femtolitres", "Moyenne"],
    "Diviseur",
    "L’automate mesure directement ce volume. La CCMH est l’hémoglobine sur l’hématocrite.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Nombre d’hématies", "Taux d’hémoglobine", "Nombre de leucocytes", "Volume plasmatique")))
C(Carte("v71-212-04", "212-01", "seuils", "Charge en hémoglobine", "unique", 5,
    "Dans quelles limites se tient une TCMH normale ?",
    ["27 à 32 pg"],
    ["Hypochromie en dessous", "Fer, thalassémie"],
    "Limites",
    "Elle baisse avec le VGM dans la carence martiale.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+27 à 32 pg", "10 à 15 pg", "50 à 60 pg", "80 à 100 pg")))
C(Carte("v71-212-05", "212-06", "maladies", "Démangeaison sous la douche", "unique", 6,
    "Prurit à l’eau et globules rouges en excès : quelle maladie ?",
    ["Maladie de Vaquez"],
    ["Hématocrite élevé", "Splénomégalie"],
    "Maladie",
    "La mutation JAK2 est trouvée dans plus de neuf cas sur dix.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Maladie de Vaquez", "Maladie de Biermer", "Drépanocytose", "Maladie de Willebrand")))
C(Carte("v71-212-06", "212-06", "maladies", "Chaînes de globine", "unique", 5,
    "Quelle maladie vient d’une synthèse insuffisante des chaînes de globine ?",
    ["Thalassémie"],
    ["Bassin méditerranéen", "Microcytose sans carence"],
    "Maladie",
    "L’électrophorèse de l’hémoglobine montre une HbA2 élevée dans la forme bêta.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Thalassémie", "Drépanocytose", "Sphérocytose", "Déficit en G6PD")))
C(Carte("v71-212-07", "212-06", "maladies", "Moelle qui rate", "unique", 6,
    "Quelle hémopathie du sujet âgé associe moelle riche et cytopénies ?",
    ["Myélodysplasie"],
    ["Avortement des précurseurs", "Risque de leucémie aiguë"],
    "Hémopathie",
    "Les cellules sont fabriquées mais meurent avant d’arriver dans le sang.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Myélodysplasie", "Aplasie médullaire", "Maladie de Hodgkin", "Mononucléose")))
C(Carte("v71-212-08", "212-04", "seuils", "Bouche qui saigne en bulles", "unique", 4,
    "Quel chiffre de plaquettes expose au saignement cérébral spontané ?",
    ["< 20 G/L"],
    ["Fond d’œil", "Bulles buccales"],
    "Seuil",
    "La gravité tient d’abord aux signes hémorragiques.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+< 20 G/L", "< 50 G/L", "< 100 G/L", "< 150 G/L")))
C(Carte("v71-212-09", "212-04", "biologie", "Hémolyse, plaquettes basses", "unique", 4,
    "Anémie mécanique et thrombopénie : que demander au laboratoire en priorité ?",
    ["Frottis (schizocytes)"],
    ["Réponse en une heure", "Avant les échanges plasmatiques"],
    "Examen",
    "On dose aussi ADAMTS13 avant plasma.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Frottis (schizocytes)", "Myélogramme (blastes)", "Test de Coombs (IgG)", "Électrophorèse (HbS)")))
C(Carte("v71-212-10", "212-04", "complications", "Trop de cellules dans le sang", "unique", 5,
    "Hyperleucocytose blastique : quelle complication étouffe le poumon et le cerveau ?",
    ["Leucostase"],
    ["Dyspnée", "Troubles de conscience"],
    "Complication",
    "On évite la transfusion de globules rouges avant la cytoréduction.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Leucostase", "Lyse tumorale", "Agranulocytose", "Hyperviscosité protidique")))
C(Carte("v71-212-11", "212-04", "germes", "Moelle à l’arrêt", "unique", 5,
    "Drépanocytose et parvovirus B19 : quel accident hématologique ?",
    ["Érythroblastopénie"],
    ["Réticulocytes effondrés", "Transfusion souvent nécessaire"],
    "Accident",
    "La guérison survient en une à deux semaines.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Érythroblastopénie", "Myélofibrose", "Hémolyse aiguë", "Agranulocytose")))
C(Carte("v71-212-12", "212-05", "biologie", "Avant toute ponction", "unique", 1,
    "Quel examen de première ligne repère des blastes circulants ?",
    ["Frottis sanguin"],
    ["Lecture au microscope", "Résultat en quelques heures"],
    "Examen",
    "Il se fait sur le même tube que la NFS.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Frottis sanguin", "Myélogramme", "Caryotype médullaire en urgence", "Électrophorèse des protéines")))
C(Carte("v71-212-13", "212-05", "maladies", "Petites et pourtant pas ferriprives", "unique", 2,
    "Microcytose sans manque de fer, origine méditerranéenne : quelle maladie de l’hémoglobine ?",
    ["Thalassémie"],
    ["Ferritine normale", "Électrophorèse utile"],
    "Maladie",
    "Son hémoglobine A2 est augmentée dans la forme bêta.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Thalassémie", "Drépanocytose", "Méthémoglobinémie acquise", "Porphyrie")))
C(Carte("v71-212-14", "212-05", "maladies", "Des piles de pièces", "unique", 2,
    "Quelle hémopathie colle les hématies entre elles par excès d’immunoglobuline monoclonale ?",
    ["Myélome"],
    ["VS très élevée", "Plasmocytes"],
    "Hémopathie",
    "Elle accélère aussi la vitesse de sédimentation.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Myélome", "Leucémie aiguë promyélocytaire", "Lymphome de Hodgkin", "Thrombocytémie")))
C(Carte("v71-212-15", "212-05", "etiologies", "Six lobes au lieu de trois", "unique", 1,
    "VGM à 120 fL et neutrophiles à six lobes : quel déficit ?",
    ["Carence en vitamine B12"],
    ["Mégaloblastes", "Paresthésies possibles"],
    "Déficit",
    "Elle s’accompagne parfois de signes neurologiques.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Carence en vitamine B12", "Carence en fer", "Carence en vitamine C", "Carence en vitamine K")))
C(Carte("v71-212-16", "212-05", "mecanismes", "Le grillage des microthrombi", "unique", 2,
    "Microangiopathie thrombotique : quel sort mécanique subissent les hématies ?",
    ["Une fragmentation"],
    ["LDH hautes", "Haptoglobine basse"],
    "Phénomène",
    "Elles se déchirent sur les filaments de fibrine.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Une fragmentation", "Une agglutination", "Une sphérisation immunologique", "Une invasion parasitaire")))
C(Carte("v71-212-17", "212-05", "etiologies", "À vie sous surveillance", "unique", 2,
    "Qu’est-ce qui expose au pneumocoque et laisse des corps de Howell-Jolly ?",
    ["Absence de rate fonctionnelle"],
    ["Vaccins à jour", "Fièvre : urgence"],
    "Situation",
    "Elle s’observe chez l’adulte drépanocytaire homozygote.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Absence de rate fonctionnelle", "Déficit en complément terminal", "Neutropénie chronique bénigne", "Carence en IgA")))
C(Carte("v71-212-18", "212-05", "maladies", "Des lymphocytes mûrs en trop", "unique", 1,
    "Quelle hémopathie donne une lymphocytose durable de cellules mûres après 65 ans ?",
    ["Leucémie lymphoïde chronique"],
    ["Immunophénotypage sanguin", "Souvent fortuite"],
    "Hémopathie",
    "Le score de Matutes la confirme.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Leucémie lymphoïde chronique", "Maladie de Vaquez", "Leucémie aiguë lymphoblastique", "Mononucléose infectieuse")))
C(Carte("v71-212-19", "212-03", "seuils", "Presque plus de défense", "unique", 1,
    "Angine nécrotique sous carbimazole : au-dessous de quel nombre de neutrophiles parle-t-on d’agranulocytose ?",
    ["< 0,5 G/L"],
    ["Isolement protecteur", "Risque infectieux majeur"],
    "Seuil",
    "Le risque infectieux devient majeur.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+< 0,5 G/L", "< 1,5 G/L", "< 2 G/L", "< 5 G/L")))
C(Carte("v71-212-20", "212-03", "biologie", "Un point de départ à connaître", "unique", 1,
    "Énoxaparine curative débutée ce soir : quel chiffre de l’hémogramme servira de référence ?",
    ["Plaquettes"],
    ["Thrombopénie induite à dépister", "Contrôle en chirurgie"],
    "Paramètre",
    "On dépiste ainsi une thrombopénie induite.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Plaquettes", "Réticulocytes", "Éosinophiles", "VGM")))
C(Carte("v71-212-21", "212-03", "prises-en-charge", "Pas de NFS par habitude", "unique", 2,
    "Hernie inguinale simple, adulte sain : quand demander un hémogramme avant le bloc ?",
    ["Selon le contexte clinique"],
    ["Chirurgie hémorragique ou maladie connue", "Recommandation d’anesthésie"],
    "Règle",
    "Une chirurgie hémorragique ou une maladie connue le justifie.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Selon le contexte clinique", "À chaque patient", "Après 18 ans", "La veille au soir")))
C(Carte("v71-212-22", "212-03", "biologie", "Trois lignées, trois alarmes", "unique", 2,
    "Pâleur, angine ulcérée, purpura : quels syndromes cumulés imposent une NFS dans l’heure ?",
    ["Anémique, infectieux, hémorragique"],
    ["Insuffisance médullaire", "Appel du laboratoire"],
    "Trio",
    "Il traduit une insuffisance médullaire.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Anémique, infectieux, hémorragique", "Méningé, cérébelleux, vestibulaire", "Œdémateux, rénal, hépatique", "Digestif, urinaire, cutané")))
C(Carte("v71-212-23", "212-03", "prises-en-charge", "Un rendez-vous régulier au laboratoire", "unique", 2,
    "Schizophrénie résistante, traitement débuté lundi : à quel rythme surveiller les neutrophiles au départ ?",
    ["Hebdomadaire"],
    ["Dix-huit semaines", "Puis mensuel"],
    "Rythme",
    "Le contrôle devient mensuel après dix-huit semaines.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Hebdomadaire", "Quotidien", "Trimestriel", "Annuel")))
C(Carte("v71-212-24", "212-08", "seuils", "La norme sans âge", "unique", 1,
    "Hémogramme d’un enfant de 5 ans : quel intervalle pour les plaquettes ?",
    ["150 à 450 G/L"],
    ["Identique à celui de l’adulte", "Dès la naissance"],
    "Intervalle",
    "Les globules blancs, eux, varient beaucoup avec l’âge.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, hémogramme de l’enfant", "https://www.cnpu.fr"), saisie=unique("+150 à 450 G/L", "50 à 150 G/L", "450 à 900 G/L", "20 à 80 G/L")))
C(Carte("v71-212-25", "212-08", "biologie", "Des globules blancs en nombre", "unique", 1,
    "Hyperleucocytose modérée du premier jour de vie, sans infection : comment la lire ?",
    ["Normal"],
    ["Jusqu’à 30 G/L", "Décroît en une semaine"],
    "Interprétation",
    "La formule compte alors une majorité de neutrophiles.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, hémogramme de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Normal", "Leucémie congénitale", "Infection bactérienne néonatale", "Erreur d’identité du tube")))
C(Carte("v71-212-26", "212-08", "biologie", "Un chiffre de famille", "unique", 2,
    "Quelle neutropénie modérée ne demande ni bilan ni traitement ?",
    ["Variant ethnique bénin"],
    ["Phénotype Duffy négatif", "Aucune infection"],
    "Neutropénie",
    "Les normes habituelles viennent de populations européennes.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, hémogramme de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Variant ethnique bénin", "Agranulocytose médicamenteuse", "Aplasie débutante", "Neutropénie auto-immune")))
C(Carte("v71-212-27", "212-01", "biologie", "Moins d’un demi-giga", "unique", 2,
    "Normes de l’hémogramme de l’adulte : quel chiffre définit l’agranulocytose ?",
    ["PNN < 0,5 G/L"],
    ["Urgence infectieuse", "Médicament"],
    "Seuil",
    "Une neutropénie débute sous 1,5 G/L.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+PNN < 0,5 G/L", "PNN < 1,5 G/L", "PNN < 4 G/L", "PNN < 5 G/L")))
C(Carte("v71-212-28", "212-01", "biologie", "La taille du globule", "unique", 1,
    "Hémogramme adulte, volume globulaire moyen : quelle valeur normale ?",
    ["80 à 100 fL"],
    ["Macrocytose au-dessus", "Microcytose en dessous"],
    "Valeur",
    "Il guide le diagnostic d’une anémie.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+80 à 100 fL", "60 à 75 fL", "105 à 120 fL", "27 à 32 fL")))
C(Carte("v71-212-29", "212-01", "biologie", "Bas, même sans saigner", "unique", 2,
    "Normes de l’hémogramme de l’adulte : que dire de 120 G/L de plaquettes ?",
    ["Une thrombopénie modérée"],
    ["Moins de 150", "Tube citraté"],
    "Interprétation",
    "On vérifie d’abord l’absence d’amas.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Une thrombopénie modérée", "Une thrombocytose", "Un taux normal", "Une thrombopathie")))
C(Carte("v71-212-30", "212-01", "biologie", "Une norme différente", "unique", 3,
    "PNN à 1,3 G/L chez un sujet sain né au Mali : quelle explication ?",
    ["Une neutropénie ethnique"],
    ["Duffy négatif", "Aucune infection"],
    "Explication",
    "Elle ne demande ni traitement ni myélogramme.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Une neutropénie ethnique", "Une leucémie aiguë", "Une agranulocytose", "Une aplasie médullaire")))
C(Carte("v71-212-31", "212-07", "biologie", "La formule des petits", "unique", 6,
    "NFS d’un bambin de 18 mois : quelle inversion est physiologique ?",
    ["Les lymphocytes dominent"],
    ["Jusqu’à 4-6 ans", "Formule leucocytaire"],
    "Particularité",
    "Les normes de l’adulte ne s’appliquent pas à cet âge.",
    ("OMS · Haemoglobin concentrations for the diagnosis of anaemia, 2011 ; guideline 2024", "https://www.who.int"), saisie=unique("+Les lymphocytes dominent", "Les éosinophiles dominent", "Les monocytes dominent", "Les blastes dominent")))
C(Carte("v71-212-32", "212-02", "maladies", "Des globules cisaillés", "unique", 5,
    "PTT et SHU : sous quel nom réunit-on ces deux syndromes ?",
    ["Microangiopathie thrombotique"],
    ["Schizocytes au frottis", "Plaquettes basses"],
    "Nom",
    "Une activité ADAMTS13 effondrée désigne le PTT.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Microangiopathie thrombotique", "Syndrome d’Evans", "Syndrome des anti-phospholipides", "Myélodysplasie")))
C(Carte("v71-212-33", "212-05", "biologie", "Des plaquettes qui s’agglutinent", "unique", 6,
    "Automate : 40 G/L de plaquettes, aucun saignement. Que cherche-t-on au frottis ?",
    ["Une fausse thrombopénie à l’EDTA"],
    ["Amas de plaquettes", "Contrôle sur tube citraté"],
    "Recherche",
    "Elle est due à une agglutination dans le tube.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Une fausse thrombopénie à l’EDTA", "Une fausse anémie par dilution", "Une leucémie à promyélocytes", "Une carence en fer")))
C(Carte("v71-212-34", "212-05", "biologie", "Des casques et des triangles", "unique", 6,
    "Anémie hémolytique avec thrombopénie : que chercher en urgence sur le frottis ?",
    ["Des schizocytes"],
    ["Hématies fragmentées", "Microangiopathie thrombotique"],
    "Recherche",
    "Leur présence fait doser l’activité d’ADAMTS13.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 212, hémogramme", "https://sfh.hematologie.net"), saisie=unique("+Des schizocytes", "Des plasmocytes", "Des cellules de Sternberg", "Des corps d’Auer")))
