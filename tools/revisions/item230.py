"""Item 230 · Douleur thoracique aiguë."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

CNEC = ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie")
ESC_SCA = ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191")
ESC_EP = ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405")
ESC_AO = ("ESC 2024 · Maladies de l’aorte", "https://doi.org/10.1093/eurheartj/ehae179")

LOT = Lot(items=[230], theme={230: "cardio"}, icone={230: "heart"}, etiquette={230: "Douleur thoracique"})
C = LOT.cartes.append

C(Carte("dthx-def", "230-01", "maladies", "Douleur thoracique aiguë", "truefalse", 1,
    "Douleur thoracique aiguë : vrai ou faux ?",
    ["Douleur récente entre cou et diaphragme ; motif fréquent ; urgence possible"],
    ["ECG en 10 minutes", "Causes multiples"],
    "Urgence possible",
    "La douleur thoracique aiguë est une douleur récente (quelques minutes à quelques jours) siégeant entre la base du cou et l’ombilic ou le diaphragme. Motif fréquent de recours aux urgences, elle impose d’éliminer rapidement les urgences vitales, surtout cardiovasculaires, avec un ECG dans les 10 minutes.",
    CNEC, saisie=vrai_faux("V Un ECG est fait dans les 10 minutes | Un ECG est fait dans les 2 heures", "V C’est un motif fréquent aux urgences | C’est un motif rare aux urgences", "F Elle est presque toujours d’origine cardiaque | Elle n’est pas toujours d’origine cardiaque", "V Une urgence vitale doit être éliminée d’abord | Une urgence vitale est éliminée en dernier")))
C(Carte("dthx-detresse", "230-02", "signes", "Détresse vitale devant une douleur thoracique", "multi", 1,
    "Signes de détresse vitale à rechercher d’emblée ?",
    ["Choc, détresse respiratoire, troubles de conscience, arrêt cardiaque"],
    ["Pression artérielle aux deux bras", "SpO2"],
    "ABC",
    "Rechercher d’emblée une détresse vitale : état de choc (hypotension, marbrures, extrémités froides, oligurie), détresse respiratoire (polypnée, cyanose, désaturation, signes de lutte), troubles de conscience, arrêt cardio-respiratoire. Mesurer la pression artérielle aux deux bras, la fréquence cardiaque, la SpO2 et réaliser un ECG.",
    CNEC, saisie=multiple("+Hypotension avec marbrures", "+Polypnée avec désaturation", "+Confusion", "Toux productive", "Douleur à la palpation costale", "Toux sèche isolée")))
C(Carte("dthx-gravite", "230-03", "signes", "Signes imposant une décision immédiate", "match", 2,
    "Associe chaque signe à la décision thérapeutique immédiate.",
    ["Sus-décalage ST, choc et EP, tamponnade, pneumothorax compressif"],
    ["Reperfusion", "Drainage"],
    "Décision immédiate",
    "Décisions immédiates : sus-décalage persistant du ST, reperfusion coronaire en urgence ; EP avec état de choc, thrombolyse ; tamponnade, ponction ou drainage péricardique ; dissection aortique de type A, chirurgie urgente ; pneumothorax compressif, exsufflation ou drainage.",
    CNEC, saisie=appariement(("Sus-décalage persistant du ST", "Reperfusion coronaire"), ("Embolie pulmonaire avec choc", "Thrombolyse"), ("Tamponnade", "Drainage péricardique"), ("Dissection de type A", "Chirurgie en urgence"))))
C(Carte("dthx-quatre", "230-04", "maladies", "Les quatre urgences cardiovasculaires", "multi", 1,
    "Les quatre urgences cardiovasculaires devant une douleur thoracique ?",
    ["SCA, embolie pulmonaire, dissection aortique, péricardite avec tamponnade"],
    ["À éliminer en premier", "Pneumothorax : urgence pleurale"],
    "Quatre urgences",
    "Les quatre urgences cardiovasculaires à évoquer systématiquement : syndrome coronarien aigu, embolie pulmonaire, dissection aortique, péricardite (avec risque de tamponnade). Le pneumothorax est l’urgence pleuropulmonaire à évoquer conjointement.",
    CNEC, saisie=multiple("+Syndrome coronarien aigu", "+Embolie pulmonaire", "+Dissection aortique", "Pneumopathie franche", "Reflux gastro-œsophagien", "Syndrome de Tietze")))
C(Carte("dthx-dissection", "230-05", "signes", "Sémiologie de la dissection aortique", "multi", 2,
    "Signes évocateurs de dissection aortique ?",
    ["Douleur brutale déchirante migratrice, asymétrie tensionnelle, souffle d’IA, déficit"],
    ["Terrain hypertendu", "Marfan"],
    "Migratrice",
    "Dissection aortique : douleur thoracique brutale, très intense, d’emblée maximale, déchirante, irradiant dans le dos et migrant vers les lombes ; asymétrie tensionnelle (plus de 20 mmHg) ou abolition d’un pouls, souffle d’insuffisance aortique, déficit neurologique, ischémie d’un membre ou digestive, syncope. Terrain : HTA, Marfan et maladies du tissu conjonctif, bicuspidie, cocaïne, grossesse.",
    ESC_AO, saisie=multiple("+Douleur déchirante migrant dans le dos", "Pression artérielle symétrique", "+Souffle d’insuffisance aortique", "+Déficit neurologique", "Douleur augmentée à l’inspiration et soulagée penché en avant", "Douleur reproduite à la palpation")))
C(Carte("dthx-demarche", "230-06", "prises-en-charge", "Démarche diagnostique des quatre urgences", "match", 2,
    "Associe chaque urgence à l’examen qui la confirme le plus souvent.",
    ["SCA : ECG et troponine ; EP : angioscanner ; dissection : angioscanner aortique ; péricardite : ECG, ETT"],
    ["Probabilité clinique", "Stabilité hémodynamique"],
    "Confirmation",
    "SCA : ECG (sus-décalage) et troponine ultrasensible à H0 et H1 ou H3. EP : probabilité clinique (Wells, Genève), D-dimères si probabilité non forte, angioscanner thoracique. Dissection : angioscanner de l’aorte (ETO si instable). Péricardite : clinique, ECG, ETT (épanchement, tamponnade).",
    CNEC, saisie=appariement(("Syndrome coronarien aigu", "ECG et troponine"), ("Embolie pulmonaire", "Angioscanner pulmonaire"), ("Dissection aortique", "Angioscanner aortique"), ("Péricardite", "ECG et échocardiographie"))))
C(Carte("dthx-ecg", "230-07", "signes", "ECG des quatre urgences", "match", 2,
    "Associe chaque aspect ECG à l’urgence évoquée.",
    ["ST+ systématisé avec miroir, S1Q3, ST+ diffus concave, alternance électrique"],
    ["Sous-décalage de PQ", "ECG normal possible"],
    "ECG",
    "SCA ST+ : sus-décalage convexe systématisé à un territoire avec image en miroir. EP : tachycardie sinusale, S1Q3, bloc de branche droit, ondes T négatives de V1 à V3 (souvent normal). Péricardite : sus-décalage diffus concave sans miroir, sous-décalage de PQ. Tamponnade : microvoltage, alternance électrique. Dissection : ECG normal ou ischémie si atteinte coronaire.",
    CNEC, saisie=appariement(("Sus-décalage systématisé avec miroir", "Infarctus"), ("Aspect S1Q3", "Embolie pulmonaire"), ("Sus-décalage diffus concave et PQ sous-décalé", "Péricardite"), ("Alternance électrique", "Tamponnade"))))
C(Carte("dthx-radio", "230-08", "imagerie", "Radiographie thoracique des urgences", "match", 2,
    "Associe chaque radiographie thoracique à l’urgence évoquée.",
    ["Médiastin élargi, cœur en carafe, radiographie souvent normale dans l’EP"],
    ["Pneumothorax", "Place limitée"],
    "Radiographie",
    "La radiographie thoracique a une place limitée mais utile : élargissement du médiastin supérieur (dissection), cardiomégalie en carafe (épanchement péricardique abondant), radiographie souvent normale ou peu spécifique dans l’EP (atélectasie en bande, épanchement, ascension de coupole), pneumothorax, pneumonie ; souvent normale dans le SCA (recherche d’œdème pulmonaire).",
    CNEC, saisie=appariement(("Élargissement du médiastin", "Dissection aortique"), ("Cœur en carafe", "Épanchement péricardique abondant"), ("Hyperclarté sans trame périphérique", "Pneumothorax"), ("Radiographie normale et hypoxémie", "Embolie pulmonaire"))))
C(Carte("dthx-bio", "230-09", "biologie", "Biologie devant une douleur thoracique", "match", 2,
    "Associe chaque examen biologique à son intérêt.",
    ["Troponine, D-dimères, gaz du sang, BNP"],
    ["Cinétique", "Valeur prédictive négative"],
    "Biologie",
    "Troponine ultrasensible : nécrose myocardique, interprétée sur sa cinétique (H0-H1 ou H0-H3) ; élevée aussi dans l’EP grave, la myocardite, l’insuffisance rénale. D-dimères : excellente valeur prédictive négative pour l’EP si probabilité non forte (seuil ajusté à l’âge après 50 ans). Gaz du sang : effet shunt (hypoxie-hypocapnie) dans l’EP. BNP : retentissement ventriculaire. Lactates : choc.",
    CNEC, saisie=appariement(("Troponine ultrasensible", "Nécrose myocardique"), ("D-dimères", "Exclure une embolie pulmonaire"), ("Gaz du sang", "Hypoxie-hypocapnie"), ("BNP", "Dysfonction ventriculaire"))))
C(Carte("dthx-ddim-age", "230-09", "seuils", "Seuil des D-dimères ajusté à l’âge", "range", 2,
    "Seuil de D-dimères ajusté chez un patient de 80 ans ?",
    ["800 µg/L"],
    ["Âge × 10 après 50 ans", "Probabilité non forte"],
    "Âge × 10",
    "Après 50 ans, le seuil de positivité des D-dimères est ajusté à l’âge : âge × 10 µg/L (800 µg/L à 80 ans), ce qui augmente la spécificité sans perte de sensibilité. Les D-dimères ne s’utilisent pas si la probabilité clinique est forte.",
    ESC_EP, saisie=curseur("Seuil", 800, 300, 1500, 50, "µg/L")))
C(Carte("dthx-coro", "230-10", "imagerie", "Coronarographie dans le SCA", "truefalse", 2,
    "Coronarographie dans le SCA : vrai ou faux ?",
    ["Diagnostique et thérapeutique ; urgente si ST+ ; délai selon risque si ST−"],
    ["Angioplastie primaire", "Moins de 120 minutes"],
    "Délai",
    "La coronarographie confirme les lésions et permet l’angioplastie. SCA ST+ : angioplastie primaire dans les 120 minutes suivant le diagnostic (sinon thrombolyse). SCA sans sus-décalage : immédiate (moins de 2 h) si très haut risque (instabilité, choc, arythmie), dans les 24 h si haut risque (troponine élevée, modifications dynamiques).",
    ESC_SCA, saisie=vrai_faux("V Elle permet l’angioplastie | Elle ne permet pas de geste thérapeutique", "V Un ST+ impose une reperfusion urgente | Un ST+ permet une reperfusion différée", "F Elle est différée de 48 h en cas de ST+ | Elle n’est pas différée en cas de ST+", "V Un choc impose une coronarographie immédiate | Un choc permet de différer la coronarographie")))
C(Carte("dthx-imagerie", "230-11", "imagerie", "Échographie et scanner dans la douleur thoracique", "match", 3,
    "Associe chaque examen à son apport principal.",
    ["ETT : épanchement, VD, cinétique ; ETO : dissection instable ; angioscanner : aorte, artères pulmonaires"],
    ["Au lit du patient", "Patient instable"],
    "Imagerie",
    "ETT au lit : épanchement et tamponnade, dilatation du ventricule droit (EP grave), troubles de la cinétique segmentaire (SCA), insuffisance aortique. ETO : dissection chez un patient instable intransportable. Angioscanner thoracique : dissection (voile intimal, extension) et embolie pulmonaire. Coroscanner : exclusion d’une coronaropathie à risque faible.",
    CNEC, saisie=appariement(("Échocardiographie transthoracique", "Épanchement péricardique"), ("Échographie transœsophagienne", "Dissection chez un patient instable"), ("Angioscanner thoracique", "Embolie pulmonaire"), ("Coroscanner", "Exclure une coronaropathie"))))
C(Carte("dthx-angor-fonctionnel", "230-12", "etiologies", "Causes d’angor fonctionnel", "multi", 2,
    "Causes d’angor fonctionnel, sans sténose coronaire ?",
    ["Anémie, rétrécissement aortique, cardiomyopathie hypertrophique, tachycardie, hyperthyroïdie"],
    ["Déséquilibre apports-besoins", "Hypoxémie"],
    "Fonctionnel",
    "Angor fonctionnel : déséquilibre entre besoins et apports en oxygène sans sténose coronaire significative. Causes : anémie, rétrécissement aortique serré, cardiomyopathie hypertrophique obstructive, tachycardies, hyperthyroïdie, insuffisance aortique sévère, hypoxémie, HTA sévère. L’angor par spasme ou atteinte microvasculaire est à distinguer.",
    CNEC, saisie=multiple("+Anémie", "+Rétrécissement aortique", "+Cardiomyopathie hypertrophique", "Hypertension artérielle", "Hypothyroïdie", "Bradycardie sinusale")))
C(Carte("dthx-causes-thoraciques", "230-13", "etiologies", "Autres causes thoraciques", "match", 2,
    "Associe chaque tableau de douleur thoracique à sa cause.",
    ["Pneumothorax, pneumonie, Boerhaave, Tietze, zona"],
    ["Pleurale, œsophagienne, pariétale", "Examen clinique"],
    "Thoracique non cardiovasculaire",
    "Causes pleuropulmonaires : pneumothorax, pneumonie, pleurésie. Œsophagiennes : reflux, spasme, rupture (syndrome de Boerhaave après vomissements, emphysème sous-cutané, médiastinite). Pariétales : syndrome de Tietze, fracture de côte, douleurs musculaires (reproduites à la palpation), zona (douleur en hémiceinture précédant l’éruption).",
    CNEC, saisie=appariement(("Douleur brutale du grand longiligne avec abolition du murmure", "Pneumothorax"), ("Douleur après vomissements avec emphysème cervical", "Syndrome de Boerhaave"), ("Douleur reproduite à la palpation chondrocostale", "Syndrome de Tietze"), ("Brûlure en hémiceinture avant éruption", "Zona"))))
C(Carte("dthx-extra", "230-14", "etiologies", "Causes extrathoraciques", "multi", 2,
    "Causes extrathoraciques de douleur thoracique ?",
    ["Cholécystite, pancréatite, ulcère, attaque de panique, rachis"],
    ["Examen abdominal", "Diagnostic d’élimination"],
    "Extrathoracique",
    "Causes extrathoraciques : abdominales (cholécystite, colique hépatique, pancréatite, ulcère gastroduodénal, perforation), rachidiennes (névralgie intercostale d’origine dorsale), psychogènes (attaque de panique : diagnostic d’élimination). L’infarctus inférieur peut au contraire simuler une douleur épigastrique.",
    CNEC, saisie=multiple("+Pancréatite aiguë", "+Cholécystite", "+Attaque de panique", "Pneumothorax", "Otite moyenne", "Gonarthrose")))
C(Carte("dthx-pericardite", "230-04", "signes", "Douleur de péricardite", "single", 2,
    "Douleur augmentée en décubitus et à l’inspiration, soulagée penché en avant : diagnostic ?",
    ["Péricardite aiguë"],
    ["Frottement péricardique", "Contexte viral"],
    "Position",
    "La douleur de péricardite aiguë est rétrosternale, prolongée, majorée par l’inspiration profonde, la toux et le décubitus dorsal, soulagée en position penchée en avant ; frottement péricardique à l’auscultation, souvent après un épisode viral.",
    CNEC, saisie=unique("+Péricardite aiguë", "Infarctus inférieur", "Dissection aortique", "Embolie pulmonaire")))
C(Carte("dthx-ep-clinique", "230-04", "signes", "Douleur et embolie pulmonaire", "multi", 2,
    "Arguments cliniques pour une embolie pulmonaire ?",
    ["Douleur pleurale, dyspnée brutale, tachycardie, signes de TVP, contexte à risque"],
    ["Score de Wells", "Hémoptysie"],
    "Contexte",
    "L’EP associe dyspnée d’apparition brutale, douleur thoracique de type pleural (infarctus pulmonaire), tachycardie, parfois hémoptysie, syncope, signes de TVP, dans un contexte favorisant (chirurgie, immobilisation, cancer, antécédent de MTEV, contraception œstroprogestative). La probabilité clinique (Wells, Genève révisé) guide les examens.",
    ESC_EP, saisie=multiple("+Dyspnée brutale", "+Signes de thrombose veineuse profonde", "Long voyage il y a 2 ans", "+Tachycardie", "Fièvre élevée avec frissons", "Douleur soulagée penché en avant")))

# Reprise de l’historique des anciennes cartes de l’item (retirées avant la révision).
HISTORIQUE = {
    "dthx-def": "edn-230-01-v58",
    "dthx-demarche": "edn-230-06-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("dthx-v-detresse-vf", "230-02", "signes", "Détresse vitale et douleur thoracique", "truefalse", 5,
    "Douleur thoracique, premières minutes : vrai ou faux ?",
    ["Rechercher d’abord une détresse vitale"],
    ["Hémodynamique", "Respiration", "Conscience"],
    "Avant le diagnostic",
    "Devant une douleur thoracique aiguë, rechercher d’emblée une détresse vitale : état de choc (hypotension, marbrures, tachycardie), détresse respiratoire, troubles de conscience, arrêt cardiaque. ECG dans les 10 minutes. Les quatre urgences à éliminer : SCA, embolie pulmonaire, dissection aortique, tamponnade (et pneumothorax compressif).",
    CNEC, saisie=vrai_faux("V L’ECG est fait dans les 10 minutes | L’ECG peut attendre plusieurs heures",
                           "V Des marbrures signent une détresse circulatoire | Des marbrures sont sans valeur",
                           "F Le diagnostic précède l’évaluation de la gravité | L’évaluation de la gravité précède le diagnostic")))
C(Carte("dthx-v-gravite", "230-03", "prises-en-charge", "Décisions immédiates", "single", 6,
    "Douleur thoracique, choc, turgescence jugulaire, abolition unilatérale du murmure, tympanisme. Geste ?",
    ["Exsufflation à l’aiguille"],
    ["Pneumothorax compressif", "Plèvre", "Sans radiographie"],
    "Décompression",
    "Signes imposant une décision immédiate : sus-décalage ST (reperfusion), EP avec choc (thrombolyse), tamponnade (ponction péricardique), pneumothorax compressif (exsufflation sans attendre l’imagerie), dissection de type A (chirurgie).",
    CNEC, saisie=unique("+Exsufflation à l’aiguille", "Thrombolyse intraveineuse", "Ponction péricardique", "Coronarographie en urgence")))
C(Carte("dthx-v-dissection", "230-05", "signes", "Dissection aortique", "truefalse", 6,
    "Dissection aortique : vrai ou faux ?",
    ["Douleur déchirante, asymétrie tensionnelle"],
    ["Pouls", "Souffle diastolique", "Migration"],
    "Terrain hypertendu",
    "Dissection aortique : douleur thoracique brutale, intense, déchirante, dorsale ou migratrice, chez un hypertendu ou un patient porteur d’un Marfan. Signes : asymétrie tensionnelle ou des pouls, souffle d’insuffisance aortique, déficit neurologique, ischémie de membre. Thrombolyse et anticoagulants sont dangereux. Angioscanner aortique ou ETO.",
    CNEC, saisie=vrai_faux("V Un syndrome de Marfan est un terrain favorisant | Un syndrome de Marfan protège de la dissection",
                           "V Un déficit neurologique est possible | Un déficit neurologique écarte la dissection",
                           "F Une thrombolyse est indiquée | La thrombolyse est dangereuse")))
C(Carte("dthx-v-demarche", "230-06", "imagerie", "Démarche diagnostique des 4 urgences", "truefalse", 6,
    "Démarche diagnostique des urgences cardiovasculaires thoraciques : vrai ou faux ?",
    ["ECG, troponine, échographie, angioscanner selon l’hypothèse"],
    ["Écho au lit", "Aorte", "D-dimères"],
    "Hiérarchie",
    "SCA : ECG et troponine hypersensible (cinétique). EP : score de probabilité, D-dimères si probabilité non forte, angioscanner thoracique. Dissection : angioscanner aortique (ETO si instable). Tamponnade : échocardiographie. L’échographie cardiaque au lit oriente rapidement chez un patient instable.",
    CNEC, saisie=vrai_faux("V L’échocardiographie confirme une tamponnade | L’angioscanner est l’examen clé de la tamponnade",
                           "V Une ETO est possible si le patient est instable | Une ETO est contre-indiquée si instable",
                           "F La D-dimérie sert au diagnostic de dissection | L’angioscanner sert au diagnostic de dissection")))
C(Carte("dthx-v-ecg", "230-07", "signes", "ECG des urgences thoraciques", "single", 6,
    "Sus-décalage ST diffus, concave, sans miroir, sous-décalage de PQ. Diagnostic ?",
    ["Péricardite aiguë"],
    ["Diffus", "PR", "Inflammation"],
    "Pas de territoire",
    "Péricardite aiguë : sus-décalage ST diffus, concave vers le haut, sans image en miroir ni onde Q, sous-décalage de PQ ; évolution en 4 stades. SCA ST+ : sus-décalage systématisé convexe avec miroir. EP : tachycardie, S1Q3, bloc de branche droit, ondes T négatives droites. Tamponnade : microvoltage, alternance électrique.",
    CNEC, saisie=unique("+Péricardite aiguë", "Infarctus antérieur", "Embolie pulmonaire", "Dissection aortique")))
C(Carte("dthx-v-radio", "230-08", "imagerie", "Radiographie et urgences thoraciques", "truefalse", 5,
    "Radiographie thoracique et douleur thoracique : vrai ou faux ?",
    ["Souvent normale ; élimine d’autres causes"],
    ["Médiastin", "Carafe", "Plèvre"],
    "Place limitée",
    "La radiographie thoracique est souvent normale dans le SCA et l’EP ; elle oriente vers un pneumothorax, une pneumonie, un élargissement médiastinal (dissection, non spécifique), un cœur en carafe (épanchement péricardique abondant). Elle ne doit pas retarder la reperfusion d’un SCA ST+.",
    CNEC, saisie=vrai_faux("V Un médiastin élargi peut évoquer une dissection | Un médiastin élargi écarte une dissection",
                           "V Elle aide à reconnaître un pneumothorax | Elle ne montre pas un pneumothorax",
                           "F Elle doit précéder la reperfusion d’un SCA ST+ | Elle ne doit pas retarder la reperfusion")))
C(Carte("dthx-v-boerhaave", "230-13", "maladies", "Causes thoraciques non cardiovasculaires", "single", 6,
    "Vomissements violents puis douleur thoracique, emphysème sous-cutané cervical. Diagnostic ?",
    ["Syndrome de Boerhaave"],
    ["Œsophage", "Médiastinite", "Crépitation"],
    "Rupture",
    "Le syndrome de Boerhaave est une rupture spontanée de l’œsophage après des efforts de vomissement : douleur thoracique intense, emphysème sous-cutané, pneumomédiastin, épanchement pleural gauche, médiastinite. Urgence chirurgicale ; diagnostic au scanner avec opacification.",
    CNEC, saisie=unique("+Syndrome de Boerhaave", "Syndrome de Tietze", "Zona thoracique", "Reflux gastro-œsophagien")))
C(Carte("dthx-v-extra", "230-14", "etiologies", "Causes extrathoraciques", "match", 5,
    "Associe chaque douleur thoracique à sa cause extrathoracique.",
    ["Post-prandiale, Murphy : cholécystite ; ulcère : épigastre"],
    ["Abdomen", "Anxiété", "Rachis"],
    "Hors thorax",
    "Causes extrathoraciques : biliaires (cholécystite, colique hépatique), pancréatite aiguë, ulcère gastroduodénal (et sa perforation), reflux gastro-œsophagien, attaque de panique (diagnostic d’élimination), douleurs rachidiennes ou pariétales. Un SCA inférieur peut se présenter par une douleur épigastrique.",
    CNEC, saisie=appariement(("Douleur de l’hypocondre droit et signe de Murphy", "Cholécystite"), ("Douleur transfixiante et lipase élevée", "Pancréatite aiguë"), ("Peur de mourir et paresthésies", "Attaque de panique"))))
C(Carte("dthx-w-detresse", "230-02", "signes", "Détresse vitale et douleur thoracique", "single", 6,
    "Douleur thoracique : premier temps de la prise en charge ?",
    ["Rechercher une détresse vitale"],
    ["Constantes", "Choc", "Conscience"],
    "Avant le diagnostic",
    "Devant toute douleur thoracique, rechercher d’abord une détresse vitale (choc, détresse respiratoire, troubles de conscience) et réaliser un ECG dans les 10 minutes, avant la démarche diagnostique.",
    CNEC, saisie=unique("+Rechercher une détresse vitale", "Doser les D-dimères", "Programmer une épreuve d’effort", "Prescrire un antalgique et revoir le patient")))
C(Carte("dthx-w-grav-tamp", "230-03", "prises-en-charge", "Gravité d’une douleur thoracique", "single", 6,
    "Douleur thoracique, choc, turgescence jugulaire, pouls paradoxal : geste urgent ?",
    ["Drainage péricardique"],
    ["Tamponnade", "Échographie", "Ponction"],
    "Compression cardiaque",
    "Une tamponnade (choc, turgescence jugulaire, pouls paradoxal, bruits assourdis) impose une échocardiographie et un drainage péricardique en urgence. Le remplissage est un traitement d’attente.",
    CNEC, saisie=unique("+Drainage péricardique", "Thrombolyse intraveineuse", "Diurétique de l’anse IV", "Dérivés nitrés IV")))
C(Carte("dthx-w-dissection", "230-05", "signes", "Dissection aortique", "single", 6,
    "Douleur thoracique déchirante dorsale, asymétrie tensionnelle de 30 mmHg : diagnostic ?",
    ["Dissection aortique"],
    ["Aorte", "Bras", "Migratrice"],
    "Urgence chirurgicale",
    "La dissection aortique associe une douleur brutale, déchirante, migratrice vers le dos, une asymétrie tensionnelle ou des pouls, un souffle d’insuffisance aortique. Angioscanner aortique en urgence ; type A : chirurgie.",
    ESC_AO, saisie=unique("+Dissection aortique", "Péricardite aiguë", "Pneumothorax", "Syndrome de Tietze chondrocostal")))
C(Carte("dthx-w-demarche", "230-06", "imagerie", "Démarche diagnostique", "single", 6,
    "Douleur thoracique avec suspicion de dissection, patient instable : examen au lit ?",
    ["Échocardiographie"],
    ["Transthoracique", "Péricarde", "Aorte"],
    "Lit du malade",
    "Chez un patient instable, l’échocardiographie au lit (transthoracique puis transœsophagienne) recherche une dissection, une tamponnade, une dilatation du VD (EP) ou une complication d’infarctus.",
    CNEC, saisie=unique("+Échocardiographie", "IRM thoracique", "Scintigraphie pulmonaire", "Épreuve d’effort sur tapis roulant")))
C(Carte("dthx-w-ecg-ep", "230-07", "imagerie", "ECG des urgences cardiovasculaires", "single", 6,
    "ECG le plus fréquent dans l’embolie pulmonaire ?",
    ["Tachycardie sinusale"],
    ["Fréquence", "Sinus", "Non spécifique"],
    "Signe banal",
    "L’ECG de l’EP montre le plus souvent une tachycardie sinusale ; les signes de cœur droit (S1Q3, bloc de branche droit, ondes T négatives en V1-V3) sont plus rares. Un ECG normal n’élimine pas l’EP.",
    ESC_EP, saisie=unique("+Tachycardie sinusale", "Sus-décalage du segment ST antérieur", "Bloc auriculoventriculaire complet", "Ondes T amples et pointues")))
C(Carte("dthx-w-radio-pno", "230-08", "imagerie", "Radiographie et douleur thoracique", "single", 6,
    "Radiographie : élargissement du médiastin supérieur chez un patient douloureux. Urgence évoquée ?",
    ["Dissection aortique"],
    ["Médiastin", "Aorte", "Contour"],
    "Signe indirect",
    "Un élargissement médiastinal évoque une dissection aortique (confirmation par angioscanner). Cœur « en carafe » : épanchement péricardique abondant. La radiographie est souvent normale dans le SCA et l’EP.",
    CNEC, saisie=unique("+Dissection aortique", "Embolie pulmonaire", "Syndrome coronarien aigu", "Péricardite sèche")))
C(Carte("dthx-w-causes-pno", "230-13", "etiologies", "Causes thoraciques non cardiovasculaires", "single", 5,
    "Jeune homme longiligne, douleur thoracique brutale, dyspnée, tympanisme : diagnostic ?",
    ["Pneumothorax"],
    ["Plèvre", "Air", "Percussion"],
    "Murmure aboli",
    "Le pneumothorax spontané primaire touche l’homme jeune, longiligne, fumeur : douleur brutale latéro-thoracique, dyspnée, tympanisme, abolition du murmure vésiculaire. Radiographie thoracique.",
    CNEC, saisie=unique("+Pneumothorax", "Pneumonie franche lobaire aiguë", "Péricardite aiguë", "Embolie pulmonaire")))
C(Carte("dthx-w-extra-panique", "230-14", "etiologies", "Causes extrathoraciques", "truefalse", 6,
    "Douleur thoracique d’origine extrathoracique : vrai ou faux ?",
    ["Diagnostic retenu après élimination des urgences"],
    ["Anxiété", "Digestif", "Exclusion"],
    "Prudence",
    "Les causes extrathoraciques (reflux, ulcère, cholécystite, pancréatite, attaque de panique, rachis) ne sont retenues qu’après avoir éliminé les urgences cardiovasculaires (ECG, troponine selon le contexte).",
    CNEC, saisie=vrai_faux("V L’attaque de panique est un diagnostic d’élimination | L’attaque de panique dispense de l’ECG",
                           "V Une pancréatite peut donner une douleur thoracique | Une pancréatite ne donne pas de douleur thoracique",
                           "V Un reflux peut mimer un angor | Un reflux ne mime pas un angor")))
C(Carte("dthx-w-def", "230-01", "maladies", "Définition de la douleur thoracique aiguë", "single", 5,
    "Douleur thoracique aiguë : examen à réaliser dans les 10 minutes ?",
    ["ECG"],
    ["Électrocardiogramme", "Délai", "Dix minutes"],
    "Premier examen",
    "Toute douleur thoracique aiguë impose un ECG 12 dérivations dans les 10 minutes suivant le premier contact médical, pour repérer un SCA avec sus-décalage du ST.",
    ESC_SCA, saisie=unique("+ECG", "Radiographie thoracique", "Dosage des D-dimères", "Échographie abdominale")))
C(Carte("dthx-w-bio-tropo", "230-09", "biologie", "Biologie des urgences cardiovasculaires", "single", 6,
    "Suspicion de SCA sans sus-décalage : stratégie de dosage de la troponine ultrasensible ?",
    ["Dosage à H0 et H1"],
    ["Cinétique", "Algorithme", "Variation"],
    "Algorithme rapide",
    "La troponine ultrasensible est dosée à H0 et H1 (ou H2) selon les algorithmes de l’ESC : une valeur très basse ou stable exclut l’infarctus ; une élévation significative le confirme.",
    ESC_SCA, saisie=unique("+Dosage à H0 et H1", "Dosage unique à H24", "Dosage à J3", "Pas de dosage")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("dthx-u-tamp", "230-03", "signes", "Tamponnade", "multi", 5,
    "Douleur thoracique : signes de tamponnade ?",
    ["Turgescence jugulaire", "Pouls paradoxal", "Hypotension"],
    ["Péricarde", "Remplissage", "Drainage"],
    "Gravité",
    "Tamponnade : turgescence jugulaire, pouls paradoxal, hypotension, assourdissement des bruits du cœur ; le remplissage est un traitement d’attente avant le drainage péricardique en urgence.",
    CNEC, saisie=multiple("+Turgescence jugulaire", "+Pouls paradoxal", "+Hypotension", "Bradycardie sinusale", "Hypertension artérielle")))
C(Carte("dthx-u-tamp2", "230-03", "prises-en-charge", "Tamponnade", "single", 5,
    "Tamponnade en attente du drainage péricardique : mesure d’attente ?",
    ["Remplissage vasculaire"],
    ["Précharge", "Ventricule droit", "Attente"],
    "Traitement d’attente",
    "Dans la tamponnade, le remplissage est un traitement d’attente ; les diurétiques et vasodilatateurs sont proscrits ; le traitement est le drainage péricardique en urgence.",
    CNEC, saisie=unique("+Remplissage vasculaire", "Furosémide IV", "Dérivés nitrés IV", "Ventilation en pression positive")))
C(Carte("dthx-u-peri", "230-04", "signes", "Péricardite aiguë", "single", 5,
    "Douleur thoracique péricarditique : signe auscultatoire spécifique ?",
    ["Frottement systolo-diastolique"],
    ["Systole-diastole", "Mobile", "Fugace"],
    "Auscultation",
    "La péricardite aiguë donne une douleur majorée par l’inspiration profonde et le décubitus, soulagée en position penchée en avant, avec frottement péricardique ; les quatre urgences cardiovasculaires à évoquer sont SCA, dissection aortique, embolie pulmonaire et tamponnade, avec le pneumothorax.",
    CNEC, saisie=unique("+Frottement systolo-diastolique", "Souffle diastolique aortique", "Galop protodiastolique B3", "Crépitants des bases")))
C(Carte("dthx-u-quatre", "230-04", "maladies", "Urgences cardiovasculaires", "multi", 5,
    "Douleur thoracique : urgences cardiovasculaires à évoquer ?",
    ["Syndrome coronarien aigu", "Dissection aortique", "Embolie pulmonaire", "Tamponnade"],
    ["Vital", "Systématique", "Cœur et vaisseaux"],
    "Quatre urgences",
    "Les quatre urgences cardiovasculaires à évoquer systématiquement devant une douleur thoracique : SCA, dissection aortique, embolie pulmonaire, péricardite avec tamponnade ; le pneumothorax est l’urgence pleuropulmonaire à évoquer conjointement.",
    CNEC, saisie=multiple("+Syndrome coronarien aigu", "+Dissection aortique", "+Embolie pulmonaire", "Pneumopathie franche", "Reflux gastro-œsophagien", "Syndrome de Tietze")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("dthx-s-bio1", "230-09", "biologie", "D-dimères et probabilité forte", "single", 5,
    "Suspicion d’EP à probabilité clinique forte : place des D-dimères ?",
    ["Inutiles : angioscanner d’emblée"],
    ["Probabilité", "Valeur prédictive", "Imagerie"],
    "Stratégie",
    "Les D-dimères ont une excellente valeur prédictive négative pour l’EP si la probabilité clinique n’est pas forte ; ils ne s’utilisent pas si la probabilité est forte (angioscanner d’emblée) ; seuil ajusté à l’âge après 50 ans (âge × 10 µg/L), ce qui augmente la spécificité sans perte de sensibilité.",
    ESC_EP, saisie=unique("+Inutiles : angioscanner d’emblée", "Indispensables avant l’imagerie", "À répéter chaque jour", "Suffisants pour conclure sans imagerie")))
C(Carte("dthx-s-bio2", "230-09", "biologie", "Troponine très basse", "single", 6,
    "Douleur thoracique depuis plus de 3 h, troponine ultrasensible très basse à H0 : conclusion ?",
    ["Infarctus éliminé"],
    ["Algorithme", "Exclusion", "Valeur prédictive"],
    "Stratégie",
    "Avec la troponine ultrasensible, une valeur très basse à H0 chez un patient vu plus de 3 h après le début de la douleur permet d’exclure un infarctus ; sinon dosage à H0 et H1 (ou H2).",
    ESC_SCA, saisie=unique("+Infarctus éliminé", "Infarctus confirmé", "Dosage à J7", "Coronarographie urgente")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("dthx-j-ecg1", "230-07", "signes", "Tamponnade : ECG", "single", 6,
    "Tamponnade : signe ECG évocateur ?",
    ["Alternance électrique"],
    ["Balancement", "Épanchement", "QRS"],
    "ECG",
    "ECG des urgences thoraciques : SCA ST+ (sus-décalage systématisé avec miroir), EP (tachycardie sinusale surtout, S1Q3, bloc de branche droit), péricardite (ST+ diffus concave sans miroir, sous-décalage de PQ), tamponnade (microvoltage, alternance électrique), dissection aortique (souvent normal, ischémie si atteinte coronaire).",
    CNEC, saisie=unique("+Alternance électrique", "Onde delta", "Bloc de branche droit", "Onde epsilon en précordiales droites")))
C(Carte("dthx-j-ecg2", "230-07", "signes", "Dissection : ECG", "single", 5,
    "Dissection aortique : aspect habituel de l’ECG ?",
    ["Souvent normal"],
    ["Coronaire", "Piège", "Aorte"],
    "ECG",
    "L’ECG de la dissection aortique est souvent normal ; un sus-décalage peut apparaître si la dissection atteint une coronaire, piège avant une thrombolyse.",
    ESC_AO, saisie=unique("+Souvent normal", "Sus-décalage diffus", "Onde Q en DIII", "Bloc de branche gauche")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("dthx-h-cau1", "230-13", "etiologies", "Douleur thoracique : zona", "single", 5,
    "Douleur thoracique en hémiceinture à type de brûlure, éruption 2 jours après : diagnostic ?",
    ["Zona thoracique"],
    ["Dermatome", "Vésicules"],
    "Étiologie",
    "Hors des quatre urgences (SCA, dissection, EP, tamponnade) : pneumothorax, pneumonie, pleurésie, Boerhaave (épanchement pleural gauche, diagnostic au scanner avec opacification), RGO, syndrome de Tietze, zona (douleur radiculaire précédant l’éruption).",
    CNEC, saisie=unique("+Zona thoracique", "Fracture vertébrale thoracique", "Péricardite aiguë", "Pneumothorax")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("dthx-e-bras1", "230-02", "signes", "Pression aux deux bras", "single", 4,
    "Douleur thoracique aiguë : mesure orientant vers une dissection aortique ?",
    ["Asymétrie tensionnelle"],
    ["Deux bras", "Pouls", "Aorte"],
    "Mesure",
    "Devant une douleur thoracique aiguë, mesurer la pression artérielle aux deux bras (asymétrie > 20 mmHg évocatrice de dissection). Les quatre urgences à éliminer : SCA, dissection aortique, embolie pulmonaire, pneumothorax compressif (et tamponnade).",
    ESC_AO, saisie=unique("+Asymétrie tensionnelle", "Hypotension orthostatique", "Pression pulsée élevée", "Pouls paradoxal")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("dthx-d-dis1", "230-05", "signes", "Douleur de dissection", "single", 4,
    "Dissection aortique : caractère de la douleur ?",
    ["Très intense, d’emblée maximale, migratrice"],
    ["Déchirure", "Dos"],
    "Début",
    "Dissection aortique : douleur thoracique très intense, d’emblée maximale, à type de déchirure, irradiant dans le dos, migratrice ; asymétrie tensionnelle de plus de 20 mmHg ou abolition d’un pouls, souffle d’insuffisance aortique, signes neurologiques ; terrain : HTA, maladies du tissu conjonctif (Marfan). Angioscanner aortique en urgence (ETO si instable).",
    ESC_AO, saisie=unique("+Très intense, d’emblée maximale, migratrice", "Progressive, rythmée par l’effort", "Modifiée par la respiration", "Calmée par la trinitrine")))
C(Carte("dthx-d-dis2", "230-05", "signes", "Asymétrie tensionnelle", "single", 5,
    "Dissection aortique : asymétrie tensionnelle significative ?",
    ["Plus de 20 mmHg"],
    ["Bras", "Membres supérieurs"],
    "Seuil",
    "Une différence de PA systolique > 20 mmHg entre les bras ou l’abolition d’un pouls évoque une dissection.",
    ESC_AO, saisie=unique("+Plus de 20 mmHg", "Plus de 2 mmHg", "Plus de 80 mmHg", "Moins de 5 mmHg")))
C(Carte("dthx-d-4u1", "230-06", "imagerie", "Patient instable", "single", 4,
    "Douleur thoracique avec choc : examen d’orientation au lit ?",
    ["Échographie cardiaque"],
    ["Tamponnade", "Cœur droit"],
    "Instable",
    "Démarche devant les quatre urgences (SCA, embolie pulmonaire, dissection, péricardite/tamponnade) : ECG en moins de 10 min, troponine ; embolie : score de probabilité clinique, D-dimères si probabilité non forte, angioscanner ; dissection : angioscanner ou échographie transœsophagienne ; l’échographie cardiaque au lit oriente rapidement chez un patient instable (tamponnade, cœur droit dilaté, ou une complication d’infarctus).",
    CNEC, saisie=unique("+Échographie cardiaque", "IRM cardiaque", "Coronarographie", "Scintigraphie")))
C(Carte("dthx-d-4u2", "230-06", "biologie", "D-dimères", "single", 5,
    "Embolie pulmonaire suspectée : D-dimères utiles si probabilité ?",
    ["Non forte"],
    ["Exclusion", "Valeur prédictive négative"],
    "Probabilité",
    "D-dimères si probabilité clinique faible ou intermédiaire (non forte) : négatifs, ils excluent l’EP ; probabilité forte : angioscanner d’emblée.",
    CNEC, saisie=unique("+Non forte", "Forte", "Choc", "Grossesse")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("dthx-b-rx1", "230-08", "imagerie", "Radiographie et EP", "multiple", 4,
    "Embolie pulmonaire : anomalies radiographiques possibles ?",
    ["Atélectasie en bande", "Ascension de coupole", "Épanchement pleural"],
    ["Peu spécifique", "Angioscanner"],
    "Radiographie",
    "La radiographie thoracique a une place limitée mais utile : peu spécifique dans l’EP (atélectasie en bande, ascension de coupole, épanchement, souvent normale), avec confirmation par angioscanner ; recherche d’œdème pulmonaire (SCA compliqué), élargissement médiastinal (dissection), cardiomégalie en carafe (tamponnade) ; elle élimine un pneumothorax.",
    ESC_EP, saisie=multiple("+Atélectasie en bande", "+Ascension de coupole", "+Épanchement pleural", "Pneumopéritoine", "Cardiomégalie en carafe")))
C(Carte("dthx-b-rx2", "230-08", "imagerie", "Radiographie et dissection", "single", 4,
    "Dissection aortique : signe radiographique ?",
    ["Élargissement médiastinal"],
    ["Aorte", "Angioscanner"],
    "Signe",
    "Dans la dissection aortique, la radiographie peut montrer un élargissement médiastinal ; elle ne l’élimine pas et l’angioscanner confirme.",
    ESC_AO, saisie=unique("+Élargissement médiastinal", "Atélectasie en bande", "Lignes de Kerley B", "Croissant gazeux sous-diaphragmatique")))
C(Carte("dthx-b-rx3", "230-08", "imagerie", "Radiographie et SCA", "single", 5,
    "SCA : intérêt de la radiographie thoracique ?",
    ["Rechercher un œdème pulmonaire"],
    ["Killip", "Complication"],
    "Rôle",
    "Dans le SCA, la radiographie recherche un œdème pulmonaire (insuffisance cardiaque) et un diagnostic différentiel ; elle ne retarde pas la coronarographie.",
    ESC_SCA, saisie=unique("+Rechercher un œdème pulmonaire", "Faire le diagnostic de SCA", "Localiser l’artère occluse", "Mesurer la FEVG")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("dthx-n-ext2", "230-14", "signes", "Douleur épigastrique trompeuse", "single", 5,
    "Douleur épigastrique et sueurs chez un diabétique : examen ?",
    ["ECG"],
    ["Inférieur", "Piège"],
    "Examen",
    "L’infarctus inférieur peut simuler une douleur épigastrique : ECG systématique devant une douleur épigastrique atypique.",
    ESC_SCA, saisie=unique("+ECG", "Échographie abdominale", "Lipasémie isolée", "Fibroscopie")))
C(Carte("dthx-n-def1", "230-01", "seuils", "ECG et douleur thoracique", "single", 4,
    "Douleur thoracique aiguë : délai de l’ECG ?",
    ["10 minutes"],
    ["Premier contact", "Sus-décalage"],
    "Délai",
    "Douleur thoracique aiguë : douleur entre la base du cou et l’ombilic ; ECG 12 dérivations dans les 10 minutes suivant le premier contact médical pour repérer un SCA avec sus-décalage du ST ; causes surtout cardiovasculaires à éliminer en premier.",
    ESC_SCA, saisie=unique("+10 minutes", "1 heure", "3 heures", "30 minutes")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("dthx-m-af2", "230-12", "mecanismes", "Angor de repos nocturne", "single", 4,
    "Angor de repos nocturne avec sus-décalage ST transitoire ?",
    ["Spasme"],
    ["Prinzmetal", "Tabac"],
    "Mécanisme",
    "Angor de Prinzmetal : spasme coronaire, angor de repos, souvent nocturne, sus-décalage ST transitoire ; inhibiteurs calciques ; éviter les bêtabloquants seuls.",
    CNEC, saisie=unique("+Spasme", "Rétrécissement aortique", "Anémie", "Embolie pulmonaire")))
C(Carte("dthx-m-eto1", "230-11", "imagerie", "Dissection : apport de l’ETT", "multiple", 5,
    "Dissection aortique : signes recherchés à l’ETT ?",
    ["Voile intimal", "Insuffisance aortique", "Tamponnade", "Troubles de cinétique"],
    ["Flap", "Péricarde"],
    "Échographie",
    "ETT : voile intimal (flap) dans l’aorte ascendante, dilatation aortique, insuffisance aortique, épanchement péricardique ou tamponnade, troubles de cinétique segmentaire (extension coronaire). L’angioscanner est l’examen de référence ; ETO si instable au bloc.",
    ESC_AO, saisie=multiple("+Voile intimal", "+Insuffisance aortique", "+Tamponnade", "+Troubles de cinétique", "Végétation mitrale", "Thrombus de l’auricule")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("dthx-r-cor1", "230-10", "prises-en-charge", "SCA : délais de coronarographie", "match", 5,
    "Associer situation de SCA et stratégie",
    ["Associer"],
    ["Minutes", "Reperfusion"],
    "Stratégie invasive",
    "SCA ST+ : angioplastie primaire dans les 120 minutes suivant le diagnostic, sinon thrombolyse ; SCA non ST : coronarographie immédiate (< 2 h) si très haut risque (instabilité, choc, douleur réfractaire), précoce (< 24 h) si haut risque (troponine élevée, modifications dynamiques du ST). La coronarographie confirme les lésions et guide la revascularisation.",
    ESC_SCA, saisie=appariement(("ST+ avec angioplastie possible < 120 min", "Angioplastie primaire"), ("ST+ sans angioplastie possible", "Thrombolyse"), ("Non ST et choc", "Coronarographie < 2 h"), ("Non ST et troponine élevée", "Coronarographie < 24 h"))))

# --- couverture 2026-12 (vague 22) ---
C(Carte("dthx-c-bio1", "230-09", "biologie", "D-dimères et probabilité clinique", "truefalse", 3,
    "D-dimères et embolie pulmonaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Probabilité", "Exclusion"],
    "Interprétation",
    "Les D-dimères ont une excellente valeur prédictive négative pour l’EP si la probabilité clinique n’est pas forte ; ils ne s’utilisent pas si la probabilité clinique est forte ; seuil ajusté à l’âge après 50 ans (âge × 10 µg/L), ce qui augmente la spécificité sans perte de sensibilité.",
    ESC_EP, saisie=vrai_faux("V Inutiles si probabilité forte | Indispensables si probabilité forte", "V Seuil ajusté à l’âge après 50 ans | Seuil fixe à tout âge", "V Excellente valeur prédictive négative | Excellente valeur prédictive positive")))
C(Carte("dthx-c-bio2", "230-09", "biologie", "Troponine hypersensible", "match", 3,
    "Cinétique de troponine hypersensible et conclusion : appariez.",
    ["Appariement"],
    ["Algorithme", "Douleur thoracique"],
    "Algorithme 0h/1h",
    "Algorithme ESC 0h/1h : une valeur très basse ou stable exclut l’infarctus ; une élévation significative le confirme ; zone intermédiaire : observation.",
    ESC_SCA, saisie=appariement(("Très basse et stable", "Infarctus exclu"), ("Élévation significative", "Infarctus confirmé"), ("Zone intermédiaire", "Nouveau dosage"))))
C(Carte("dthx-c-bio3", "230-09", "seuils", "Seuil de D-dimères ajusté", "unique", 3,
    "Patient de 70 ans : seuil de D-dimères ajusté ?",
    ["700 µg/L"],
    ["Âge", "Embolie"],
    "Calcul",
    "Après 50 ans, le seuil est âge × 10 µg/L : 700 µg/L à 70 ans.",
    ESC_EP, saisie=unique("+700 µg/L", "500 µg/L", "7 000 µg/L", "70 µg/L")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("dthx-p-gra1", "230-03", "prises-en-charge", "Douleur thoracique : décisions immédiates", "match", 4,
    "Tableau et décision immédiate : appariez.",
    ["Appariement"],
    ["Thorax", "Urgence"],
    "Décision",
    "Pneumothorax compressif : exsufflation sans attendre l’imagerie. Tamponnade (bruits assourdis, turgescence jugulaire) : échocardiographie puis drainage ; vasodilatateurs et diurétiques proscrits. SCA ST+ : reperfusion. Dissection aortique de type A : chirurgie urgente.",
    CNEC, saisie=appariement(("Pneumothorax compressif", "Exsufflation"), ("Tamponnade", "Drainage péricardique"), ("Sus-décalage du ST", "Reperfusion coronaire"), ("Dissection de l’aorte ascendante", "Chirurgie urgente"))))
C(Carte("dthx-p-gra2", "230-03", "medicaments", "Tamponnade : à éviter", "unique", 4,
    "Tamponnade : traitements proscrits ?",
    ["Vasodilatateurs et diurétiques"],
    ["Thorax", "Péricarde"],
    "Piège",
    "Dans la tamponnade, vasodilatateurs et diurétiques sont proscrits (ils effondrent la précharge) ; remplissage prudent et drainage péricardique en urgence.",
    CNEC, saisie=unique("+Vasodilatateurs et diurétiques", "Remplissage vasculaire prudent", "Oxygénothérapie", "Antalgiques de palier 1")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("dthx-r2-ecg1", "230-07", "signes", "ECG des urgences thoraciques", "match", 3,
    "Associer chaque urgence à son aspect ECG évocateur.",
    ["Appariement"],
    ["Thorax", "Tracé"],
    "ECG",
    "SCA ST+ : sus-décalage systématisé avec image en miroir. Péricardite : sus-décalage diffus concave sans image en miroir ni onde Q, sous-décalage de PR, évolution en 4 stades. Embolie pulmonaire : tachycardie, S1Q3, bloc de branche droit, ondes T négatives droites. Dissection aortique : ECG souvent normal, ischémie si atteinte coronaire.",
    CNEC, saisie=appariement(("SCA ST+", "Image en miroir"), ("Péricardite", "Sous-décalage de PR"), ("Embolie pulmonaire", "Aspect S1Q3"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("dthx-s2-aut1", "230-13", "etiologies", "Douleur thoracique : autres causes", "match", 3,
    "Associer chaque contexte de douleur thoracique à sa cause.",
    ["Appariement"],
    ["Thorax", "Orientation"],
    "Hors urgences cardiovasculaires",
    "Hors des quatre urgences cardiovasculaires : causes pleuropulmonaires (pneumothorax, pneumonie, pleurésie), pariétales (fracture de côte, syndrome de Tietze), digestives (reflux, spasme œsophagien ; rupture de l’œsophage après vomissements avec épanchement pleural gauche : urgence chirurgicale, diagnostic au scanner avec opacification), psychogènes.",
    CNEC, saisie=appariement(("Vomissements puis douleur et pleurésie gauche", "Rupture de l’œsophage"), ("Douleur à la palpation après chute", "Fracture de côte"), ("Douleur brutale du grand mince fumeur", "Pneumothorax"))))

# --- couverture 2026-12 (vague 29) ---

# --- couverture 2026-12 (vague 30) ---
C(Carte("dthx-x2-cor1", "230-10", "imagerie", "Coronarographie dans le SCA sans sus-décalage", "match", 3,
    "SCA sans sus-ST : associer chaque risque au délai de coronarographie.",
    ["Appariement"],
    ["Coronaire", "Douleur thoracique"],
    "Délai",
    "SCA sans sus-décalage : coronarographie immédiate (< 2 h) si très haut risque (instabilité hémodynamique, douleur réfractaire, arythmie grave, insuffisance cardiaque aiguë), précoce (< 24 h) si haut risque (NSTEMI, modifications dynamiques du ST, GRACE > 140), sélective si risque faible. Elle confirme les lésions et guide la revascularisation.",
    ESC_SCA, saisie=appariement(("Douleur réfractaire", "Moins de 2 heures"), ("NSTEMI stable", "Moins de 24 heures"), ("Risque faible", "Stratégie sélective"))))
C(Carte("dthx-x2-eco1", "230-11", "imagerie", "Imagerie de la douleur thoracique", "match", 2,
    "Associer chaque examen à son apport dans la douleur thoracique.",
    ["Appariement"],
    ["Thorax", "Urgence"],
    "Examens",
    "Échocardiographie : troubles de cinétique, épanchement péricardique, dilatation du ventricule droit (embolie). ETO : dissection aortique si scanner impossible. Angioscanner thoracique : dissection, embolie pulmonaire. Coroscanner : exclusion d’une coronaropathie à risque faible.",
    ESC_AO, saisie=appariement(("Coroscanner", "Exclure une coronaropathie"), ("Échocardiographie transthoracique", "Épanchement péricardique"), ("Angioscanner thoracique", "Dissection aortique"))))

# --- couverture 2026-12 (vague 34) ---
C(Carte("dthx-b3-ptx1", "230-04", "maladies", "Douleur thoracique : pneumothorax", "unique", 2,
    "Douleur thoracique : urgence pleuropulmonaire à évoquer avec les quatre urgences cardiovasculaires ?",
    ["Pneumothorax"],
    ["Thorax", "Urgence"],
    "Plèvre",
    "Les quatre urgences cardiovasculaires à évoquer systématiquement devant une douleur thoracique : syndrome coronarien aigu, embolie pulmonaire, dissection aortique, péricardite (tamponnade) ; le pneumothorax est l’urgence pleuropulmonaire à évoquer conjointement. Péricardite : douleur majorée par l’inspiration profonde et le décubitus dorsal, soulagée en position penchée en avant, souvent après un épisode viral.",
    CNEC, saisie=unique("+Pneumothorax", "Pleurésie", "Pneumopathie franche", "Cancer bronchique")))
C(Carte("dthx-b3-dis1", "230-04", "signes", "Dissection aortique : signes", "multiple", 2,
    "Dissection aortique : signes cliniques évocateurs ?",
    ["Asymétrie tensionnelle", "Douleur migratrice dans le dos", "Souffle d’insuffisance aortique"],
    ["Aorte", "Urgence"],
    "Dissection",
    "Dissection aortique : douleur thoracique brutale, intense, transfixiante, migratrice vers le dos, asymétrie tensionnelle ou des pouls, souffle d’insuffisance aortique, signes neurologiques ; terrain hypertendu ou maladie du tissu élastique.",
    ESC_AO, saisie=multiple("+Asymétrie tensionnelle", "+Douleur migratrice dans le dos", "+Souffle d’insuffisance aortique", "Frottement pleural", "Fièvre élevée inaugurale")))
C(Carte("dthx-b3-ett1", "230-06", "imagerie", "Dissection : patient instable", "unique", 3,
    "Suspicion de dissection aortique, patient instable : examen au bloc ou au lit ?",
    ["Échographie transœsophagienne"],
    ["Aorte", "Imagerie"],
    "Instable",
    "Démarche devant les quatre urgences : ECG et troponine (SCA) ; score de probabilité clinique et D-dimères si probabilité clinique faible ou intermédiaire, angioscanner (EP) ; angioscanner aortique ou échographie transœsophagienne si instable (dissection) ; échographie cardiaque (péricardite, tamponnade, cœur droit dilaté de l’EP grave, ou une complication d’infarctus).",
    CNEC, saisie=unique("+Échographie transœsophagienne", "IRM aortique", "Scintigraphie pulmonaire", "Coronarographie diagnostique en urgence")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("dthx-c3-bras1", "230-02", "signes", "Douleur thoracique : PA aux deux bras", "unique", 2,
    "Douleur thoracique aiguë : asymétrie tensionnelle évocatrice de dissection ?",
    ["Plus de 20 mmHg"],
    ["Aorte", "Pression"],
    "Seuil",
    "Devant une douleur thoracique aiguë : rechercher d’emblée une détresse vitale (choc : PA basse, extrémités froides, marbrures ; détresse respiratoire ; troubles de conscience) ; mesurer la pression artérielle aux deux bras (asymétrie > 20 mmHg évocatrice de dissection) ; les quatre urgences à éliminer : SCA, dissection aortique, embolie pulmonaire, tamponnade.",
    ESC_AO, saisie=unique("+Plus de 20 mmHg", "Plus de 2 mmHg", "Plus de 5 mmHg seulement en diastolique", "Moins de 10 mmHg")))
C(Carte("dthx-c3-4urg1", "230-02", "maladies", "Douleur thoracique : 4 urgences", "multiple", 1,
    "Douleur thoracique aiguë : quatre urgences cardiovasculaires à éliminer ?",
    ["Syndrome coronarien aigu", "Dissection aortique", "Embolie pulmonaire"],
    ["Thorax", "Urgence"],
    "Urgences",
    "Les quatre urgences à éliminer devant une douleur thoracique aiguë : syndrome coronarien aigu, dissection aortique, embolie pulmonaire, tamponnade (péricardite compliquée) ; s’y ajoutent le pneumothorax compressif et le syndrome de Boerhaave.",
    CNEC, saisie=multiple("+Syndrome coronarien aigu", "+Dissection aortique", "+Embolie pulmonaire", "Reflux gastro-œsophagien", "Douleur pariétale")))
C(Carte("dthx-c3-ext1", "230-14", "etiologies", "Douleur thoracique pariétale", "multiple", 2,
    "Douleur thoracique : causes extrathoraciques ou pariétales ?",
    ["Névralgie intercostale", "Colique hépatique", "Pancréatite aiguë"],
    ["Thorax", "Digestif"],
    "Causes",
    "Causes extrathoraciques : digestives (reflux gastro-œsophagien, ulcère, colique hépatique, cholécystite, pancréatite), rachidiennes (névralgie intercostale d’origine dorsale), pariétales (Tietze), attaque de panique ; diagnostic retenu après élimination des urgences cardiovasculaires (ECG, troponine selon le contexte) ; l’infarctus inférieur peut au contraire simuler une douleur épigastrique.",
    CNEC, saisie=multiple("+Névralgie intercostale", "+Colique hépatique", "+Pancréatite aiguë", "Péricardite aiguë", "Embolie pulmonaire")))
C(Carte("dthx-c3-def1", "230-01", "signes", "Douleur thoracique : siège", "unique", 1,
    "Douleur thoracique aiguë : limites anatomiques ?",
    ["Entre la base du cou et le diaphragme"],
    ["Thorax", "Définition"],
    "Limites",
    "Douleur thoracique aiguë : douleur récente siégeant entre la base du cou et le diaphragme, motif fréquent aux urgences, avec causes surtout cardiovasculaires à éliminer en premier ; toute douleur thoracique aiguë impose un ECG 12 dérivations dans les 10 minutes suivant le premier contact médical, pour repérer un SCA avec sus-décalage du ST.",
    CNEC, saisie=unique("+Entre la base du cou et le diaphragme", "Entre le nombril et le pubis", "Limitée au côté gauche du thorax", "De l’épaule gauche jusqu’au poignet du même côté")))
C(Carte("dthx-c3-boer1", "230-13", "maladies", "Syndrome de Boerhaave", "multiple", 3,
    "Syndrome de Boerhaave : caractéristiques ?",
    ["Épanchement pleural gauche", "Emphysème sous-cutané", "Urgence chirurgicale"],
    ["Œsophage", "Vomissements"],
    "Caractéristiques",
    "Hors des quatre urgences cardiovasculaires : causes pleuropulmonaires (pneumothorax, pneumonie, pleurésie), œsophagiennes (syndrome de Boerhaave : rupture après vomissements violents, emphysème sous-cutané, épanchement pleural gauche, médiastinite ; urgence chirurgicale ; diagnostic au scanner avec opacification), pariétales, zona.",
    CNEC, saisie=multiple("+Épanchement pleural gauche", "+Emphysème sous-cutané", "+Urgence chirurgicale", "Douleur soulagée par la trinitrine", "Soulagement par les repas")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("dthx-f3-dis1", "230-04", "signes", "Dissection aortique : douleur", "multiple", 2,
    "Dissection aortique : caractéristiques de la douleur ?",
    ["Début brutal maximal d’emblée", "Irradiation dorsale migratrice", "Asymétrie tensionnelle"],
    ["Aorte", "Douleur"],
    "Douleur",
    "Douleur thoracique : quatre urgences cardiovasculaires : syndrome coronarien aigu, embolie pulmonaire, dissection aortique, péricardite avec tamponnade (+ pneumothorax compressif) ; dissection : douleur brutale, intense d’emblée, déchirante, migratrice (dos, lombes), asymétrie tensionnelle, souffle d’insuffisance aortique, déficit neurologique ou ischémie de membre ; terrain : HTA, Marfan.",
    ESC_AO, saisie=multiple("+Début brutal maximal d’emblée", "+Irradiation dorsale migratrice", "+Asymétrie tensionnelle", "Reproduction à la palpation", "Soulagement par la trinitrine")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("dthx-h3-ext1", "230-14", "etiologies", "Douleur thoracique : causes extrathoraciques", "multiple", 2,
    "Douleur thoracique : causes extrathoraciques ?",
    ["Pancréatite aiguë", "Cholécystite", "Névralgie intercostale"],
    ["Thorax", "Abdomen"],
    "Causes",
    "Causes extrathoraciques de douleur thoracique : abdominales (pancréatite, cholécystite, ulcère et perforation, reflux gastro-œsophagien), pariétales et rachidiennes (névralgie intercostale d’origine dorsale, zona) ; l’infarctus inférieur peut au contraire simuler une douleur épigastrique : ECG systématique, troponine selon le contexte.",
    CNEC, saisie=multiple("+Pancréatite aiguë", "+Cholécystite", "+Névralgie intercostale", "Pneumothorax", "Péricardite")))
C(Carte("dthx-ov2-ecg1", "230-01", "signes", "Douleur thoracique : premier examen", "unique", 1,
    "Douleur thoracique depuis 30 minutes, à l’accueil : premier examen ?",
    ["ECG 12 dérivations"],
    ["Cœur", "Urgence"],
    "Premier",
    "Toute douleur thoracique aiguë impose un ECG 12 dérivations interprété dans les 10 minutes suivant le premier contact médical, avant même la troponine, pour repérer un sus-décalage du ST ; on élimine d’abord les urgences vitales (SCA, dissection aortique, embolie pulmonaire, pneumothorax compressif, tamponnade).",
    ESC_SCA, saisie=unique("+ECG 12 dérivations", "Troponine", "Radio de thorax", "Échocardiographie")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("dthx-i3-fonc1", "230-12", "etiologies", "Angor fonctionnel : causes", "multiple", 3,
    "Angor sans sténose coronaire : causes fonctionnelles ?",
    ["Rétrécissement aortique serré", "Cardiomyopathie hypertrophique obstructive", "Anémie profonde"],
    ["Thorax", "Effort"],
    "Angor fonctionnel",
    "Angor fonctionnel : déséquilibre entre besoins et apports en oxygène sans sténose coronaire significative : rétrécissement aortique serré, cardiomyopathie hypertrophique obstructive (éviter les vasodilatateurs ; bêtabloquants), insuffisance aortique sévère, anémie, tachycardie, hyperthyroïdie ; l’atteinte microvasculaire est à distinguer.",
    ESC_SCA, saisie=multiple("+Rétrécissement aortique serré", "+Cardiomyopathie hypertrophique obstructive", "+Anémie profonde", "Péricardite aiguë", "Pneumothorax")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("dthx-m3-urg1", "230-04", "etiologies", "Douleur thoracique : quatre urgences", "match", 2,
    "Associer chaque urgence cardiovasculaire à son trait",
    ["Appariement"],
    ["Thorax", "Urgence"],
    "Quatre urgences",
    "Les quatre urgences cardiovasculaires à évoquer systématiquement devant une douleur thoracique : syndrome coronarien aigu (douleur constrictive rétrosternale), dissection aortique (douleur transfixiante migratrice, HTA, asymétrie tensionnelle, maladie du tissu élastique), embolie pulmonaire (dyspnée, contexte thromboembolique), péricardite avec tamponnade (douleur majorée par l’inspiration profonde, soulagée en position penchée en avant, souvent après un épisode viral) ; le pneumothorax est l’urgence pleuropulmonaire à évoquer conjointement.",
    CNEC, saisie=appariement(("Dissection aortique", "Asymétrie tensionnelle"), ("Péricardite", "Soulagée penché en avant"), ("Embolie pulmonaire", "Contexte thromboembolique"), ("Syndrome coronarien aigu", "Douleur constrictive"))))
C(Carte("dthx-m3-ext1", "230-14", "etiologies", "Douleur thoracique : causes extra-thoraciques", "multiple", 2,
    "Douleur thoracique : causes extra-thoraciques ?",
    ["Reflux gastro-œsophagien", "Pancréatite aiguë", "Cholécystite"],
    ["Thorax", "Abdomen"],
    "Extra-thoraciques",
    "Causes extra-thoraciques de douleur thoracique : digestives (reflux gastro-œsophagien, spasme œsophagien, ulcère, perforation, pancréatite, cholécystite), pariétales, psychogènes ; à l’inverse un SCA inférieur peut se présenter par une douleur épigastrique : ECG systématique devant une douleur épigastrique atypique, troponine selon le contexte.",
    CNEC, saisie=multiple("+Reflux gastro-œsophagien", "+Pancréatite aiguë", "+Cholécystite", "Pneumothorax", "Embolie pulmonaire")))
C(Carte("dthx-m3-def1", "230-01", "prises-en-charge", "Douleur thoracique aiguë : priorité", "single", 2,
    "Douleur thoracique aiguë : causes à éliminer en premier ?",
    ["Causes cardiovasculaires"],
    ["Thorax", "ECG"],
    "ECG",
    "Toute douleur thoracique aiguë impose un ECG 12 dérivations dans les 10 minutes suivant le premier contact médical pour repérer un SCA avec sus-décalage du ST ; causes surtout cardiovasculaires à éliminer en premier.",
    CNEC, saisie=unique("+Causes cardiovasculaires", "Causes pariétales costales", "Causes digestives hautes", "Causes psychogènes anxieuses")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("dthx-n3-fct1", "230-12", "etiologies", "Angor fonctionnel", "multiple", 2,
    "Angor d’effort sans sténose coronaire : causes fonctionnelles ?",
    ["Rétrécissement aortique serré", "Anémie sévère", "Cardiomyopathie hypertrophique", "Hyperthyroïdie"],
    ["Angor", "Oxygène"],
    "Fonctionnel",
    "Angor fonctionnel : déséquilibre entre besoins et apports en oxygène sans sténose coronaire significative : rétrécissement aortique serré, insuffisance aortique sévère, cardiomyopathie hypertrophique, anémie sévère, tachycardie, hyperthyroïdie ; l’angor par spasme coronaire (repos, nuit ; éviter les bêtabloquants seuls) et l’atteinte microvasculaire sont à distinguer.",
    CNEC, saisie=multiple("+Rétrécissement aortique serré", "+Anémie sévère", "+Cardiomyopathie hypertrophique", "+Hyperthyroïdie", "Péricardite aiguë", "Hypothyroïdie sévère")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("dthx-p3-fon1", "230-12", "etiologies", "Angor fonctionnel : causes", "match", 2,
    "Angor sans sténose coronaire : relier chaque tableau à sa cause",
    ["Appariement"],
    ["Thorax", "Effort"],
    "Causes",
    "Angor fonctionnel : déséquilibre entre besoins et apports en oxygène sans sténose coronaire significative : anémie, rétrécissement aortique serré, insuffisance aortique sévère, cardiomyopathie hypertrophique, tachycardie, hyperthyroïdie ; angor de Prinzmetal par spasme coronaire (douleur de repos nocturne, sus-décalage ST transitoire ; éviter les bêtabloquants seuls) ; l’atteinte microvasculaire est à distinguer.",
    ESC_SCA, saisie=appariement(("Hémoglobine à 6 g/dL", "Anémie"), ("Souffle systolique éjectionnel, syncope d’effort", "Rétrécissement aortique"), ("Douleur nocturne de repos, sus-décalage ST transitoire", "Spasme coronaire"), ("Souffle diastolique, pression diastolique basse", "Insuffisance aortique sévère"))))

# --- couverture 2026-12 (vague 51) ---
C(Carte("dthx-s3-exs1", "230-03", "prises-en-charge", "Pneumothorax compressif : décision", "unique", 2,
    "Douleur thoracique, choc, murmure aboli d’un côté, tympanisme : conduite ?",
    ["Exsufflation sans attendre l’imagerie"],
    ["Thorax", "Choc"],
    "Conduite",
    "Signes imposant une décision immédiate : pneumothorax compressif (exsufflation sans attendre l’imagerie), tamponnade (bruits assourdis, turgescence jugulaire, pouls paradoxal : impose une échocardiographie puis un drainage), syndrome coronarien avec sus-décalage (reperfusion), dissection aortique, embolie pulmonaire à haut risque.",
    CNEC, saisie=unique("+Exsufflation sans attendre l’imagerie", "Scanner thoracique injecté avant tout geste", "Thrombolyse intraveineuse immédiate", "Coronarographie en urgence absolue")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("dthx-t3-cho1", "230-02", "signes", "Douleur thoracique : choc", "multiple", 2,
    "Douleur thoracique aiguë : signes de choc à rechercher ?",
    ["Extrémités froides", "Marbrures", "Pression artérielle basse"],
    ["Thorax", "Choc"],
    "Choc",
    "Recherche d’une détresse vitale : signes de choc (pression artérielle basse, extrémités froides, marbrures, oligurie, troubles de conscience), détresse respiratoire ; mesurer la pression artérielle aux deux bras ; les quatre urgences à éliminer : SCA, dissection aortique, embolie pulmonaire, tamponnade, s’y ajoutent le pneumothorax compressif.",
    CNEC, saisie=multiple("+Extrémités froides", "+Marbrures", "+Pression artérielle basse", "Bradypnée", "Hypertension artérielle")))
C(Carte("dthx-t3-per1", "230-04", "maladies", "Douleur positionnelle post-virale", "unique", 2,
    "Douleur thoracique majorée à l’inspiration, soulagée penché en avant, après une virose : diagnostic ?",
    ["Péricardite aiguë"],
    ["Thorax", "Virus"],
    "Diagnostic",
    "Quatre urgences cardiovasculaires à évoquer systématiquement devant une douleur thoracique : SCA, dissection aortique (terrain : HTA, maladie du tissu élastique), embolie pulmonaire, péricardite (douleur majorée par l’inspiration profonde, soulagée penché en avant, souvent après un épisode viral) avec risque de tamponnade.",
    CNEC, saisie=unique("+Péricardite aiguë", "Infarctus du myocarde", "Dissection aortique", "Embolie pulmonaire")))
C(Carte("dthx-t3-ao1", "230-05", "imagerie", "Dissection : confirmation", "unique", 2,
    "Dissection aortique suspectée, patient stable : examen de confirmation ?",
    ["Angioscanner thoracique"],
    ["Aorte", "Imagerie"],
    "Examen",
    "Dissection aortique : douleur thoracique déchirante, migratrice, dorsale ; une différence de PA systolique > 20 mmHg entre les bras, l’abolition d’un pouls évoque une dissection ; terrain : HTA, maladies du tissu conjonctif ; angioscanner aortique en urgence (ETO au bloc si patient instable).",
    ESC_AO, saisie=unique("+Angioscanner thoracique", "Coronarographie", "D-dimères seuls", "Aortographie par cathéter")))
C(Carte("dthx-t3-vd1", "230-06", "imagerie", "Choc et cœur droit dilaté", "unique", 2,
    "Douleur thoracique avec choc, échocardiographie : cœur droit dilaté, orientation ?",
    ["Embolie pulmonaire grave"],
    ["Choc", "Échocardiographie"],
    "Orientation",
    "Démarche devant les quatre urgences : ECG, score de probabilité clinique, D-dimères si probabilité clinique faible (EP) ; échocardiographie au lit chez le patient instable : épanchement (tamponnade), cœur droit dilaté de l’EP grave, insuffisance aortique ou flap (dissection), trouble de cinétique (SCA).",
    ESC_EP, saisie=unique("+Embolie pulmonaire grave", "Tamponnade", "Dissection aortique", "Infarctus antérieur étendu")))
C(Carte("dthx-t3-per2", "230-07", "signes", "Péricardite : ECG", "unique", 2,
    "Péricardite aiguë : évolution de l’ECG ?",
    ["En 4 stades successifs"],
    ["Péricarde", "ECG"],
    "Évolution",
    "Anomalies ECG des quatre urgences : SCA (sus-décalage ST systématisé avec miroir, ischémie si atteinte coronaire), embolie pulmonaire (tachycardie, S1Q3, bloc de branche droit), dissection (souvent normal, un sus-décalage peut apparaître si la dissection atteint une coronaire), péricardite (sus-décalage diffus concave, sous-décalage de PQ, évolution en 4 stades).",
    CNEC, saisie=unique("+En 4 stades successifs", "Constamment normal", "Onde Q de nécrose", "Bloc auriculoventriculaire complet")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("dthx-ov1-trop", "230-09", "biologie", "Douleur angineuse : biologie décisive", "unique", 3,
    "Douleur thoracique angineuse, ECG sans sus-décalage : examen biologique décisif ?",
    ["Dosage de la troponine"],
    ["0 h / 1 h", "Ultrasensible"],
    "SCA non ST+",
    "Douleur thoracique suspecte de SCA sans sus-décalage persistant du ST : dosage de la troponine ultrasensible à l’admission puis à 1 h (ou 2 h) selon l’algorithme ESC ; une élévation avec cinétique significative signe la nécrose myocardique ; la myoglobine n’a plus d’intérêt ; un ECG normal n’élimine pas le diagnostic.",
    ESC_SCA, saisie=unique("+Dosage de la troponine", "Dosage des D-dimères", "Dosage de la myoglobine", "Dosage des peptides natriurétiques")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-230-01", "230-05", "signes", "Dissection aortique", "unique", 5,
    "Dissection aortique type A : que concerne-t-elle ?",
    ["L’aorte ascendante"],
    ["Stanford", "Chirurgie urgente"],
    "Sémiologie",
    "Type A : ascendante, opérer ; type B : non, traitement médical d’abord.",
    ("ESC 2024 · Maladies de l’aorte", "https://doi.org/10.1093/eurheartj/ehae179"), saisie=unique("+L’aorte ascendante", "L’aorte abdominale seule", "L’isthme seul", "Les iliaques")))
C(Carte("v70-230-02", "230-08", "imagerie", "Douleur thoracique", "unique", 5,
    "Radio de thorax : signe évoquant une embolie avec infarctus ?",
    ["Opacité périphérique triangulaire"],
    ["Base pleurale", "Bosse de Hampton"],
    "Imagerie",
    "Bosse de Hampton : opacité à base pleurale ; coupole surélevée, atélectasie en bande.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Opacité périphérique triangulaire", "Médiastin large", "Calcification ronde", "Hyperclarté complète d’un poumon")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-230-03", "230-03", "signes", "Tamponnade", "unique", 5,
    "Tamponnade : quelle triade de Beck ?",
    ["Hypotension, jugulaires, bruits sourds"],
    ["Épanchement péricardique", "Pouls paradoxal"],
    "Sémiologie",
    "Triade complète dans une minorité de cas.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Hypotension, jugulaires, bruits sourds", "Fièvre, toux, dyspnée", "HTA, bradycardie, céphalée", "Pâleur, polypnée, sueurs")))
C(Carte("v70-230-04", "230-05", "mecanismes", "Dissection aortique", "unique", 5,
    "Dissection aortique : quelle couche artérielle se déchire en premier ?",
    ["Intima"],
    ["Porte d’entrée", "Faux chenal"],
    "Mécanisme",
    "Le sang clive ensuite la média.",
    ("ESC 2024 · Maladies de l’aorte", "https://doi.org/10.1093/eurheartj/ehae179"), saisie=unique("+Intima", "Adventice", "Média externe", "Vasa vasorum")))
C(Carte("v70-230-05", "230-05", "prises-en-charge", "Dissection aortique", "unique", 6,
    "Dissection aortique : quelle cible de pression systolique en urgence ?",
    ["100 à 120 mmHg"],
    ["Bêtabloquant IV en premier", "Morphine"],
    "Seuil",
    "Fréquence cardiaque visée < 60/min.",
    ("ESC 2024 · Maladies de l’aorte", "https://doi.org/10.1093/eurheartj/ehae179"), saisie=unique("+100 à 120 mmHg", "60 à 80 mmHg", "140 à 160 mmHg", "160 à 180 mmHg")))
C(Carte("v70-230-06", "230-05", "prises-en-charge", "Dissection aortique", "unique", 5,
    "Dissection de type B non compliquée : quel traitement ?",
    ["Médical"],
    ["Aorte descendante", "Contrôle tensionnel"],
    "Prise en charge",
    "Endoprothèse si malperfusion, rupture ou douleur réfractaire.",
    ("ESC 2024 · Maladies de l’aorte", "https://doi.org/10.1093/eurheartj/ehae179"), saisie=unique("+Médical", "Remplacement valvulaire", "Chirurgie ouverte immédiate", "Thrombolyse")))
C(Carte("v70-230-07", "230-07", "imagerie", "Péricardite", "unique", 6,
    "Péricardite aiguë : quel segment est décalé en plus du ST ?",
    ["PQ"],
    ["Sous-décalage", "Signe précoce"],
    "Anatomie",
    "Il est spécifique mais inconstant, au stade 1.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+PQ", "QT", "QRS", "Onde U")))
C(Carte("v70-230-08", "230-13", "etiologies", "Douleur thoracique", "unique", 4,
    "Douleur thoracique reproduite par la pression d’un cartilage costal : quelle cause ?",
    ["Syndrome de Tietze"],
    ["Chondrite", "Tuméfaction locale"],
    "Étiologie",
    "Bénin : antalgiques ; ne dispense pas d’un ECG chez un sujet à risque.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Syndrome de Tietze", "Angor", "Pneumothorax", "Embolie pulmonaire")))
C(Carte("v70-230-09", "230-13", "signes", "Rupture de l’œsophage", "unique", 6,
    "Vomissements, douleur thoracique et crépitation du cou : que signe-t-elle ?",
    ["Air sous la peau"],
    ["Emphysème sous-cutané", "Triade de Mackler"],
    "Sémiologie",
    "Scanner en urgence puis chirurgie ; mortalité élevée après 24 heures.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Air sous la peau", "Sang dans la plèvre", "Fracture costale", "Œdème")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-230-10", "230-06", "imagerie", "Urgences cardiovasculaires", "unique", 7,
    "Embolie pulmonaire : quel aspect ECG est évocateur ?",
    ["S1Q3"],
    ["Tachycardie sinusale plus fréquente", "T négatives V1-V4"],
    "Imagerie",
    "Bloc de branche droit récent également.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+S1Q3", "Sus-décalage diffus", "Microvoltage", "Alternance électrique")))
C(Carte("v70-230-11", "230-06", "biologie", "Urgences cardiovasculaires", "unique", 7,
    "Troponine normale à 1 h du début de la douleur : que faire ?",
    ["Répéter le dosage"],
    ["Cinétique à 1 ou 2 h", "Ultrasensible"],
    "Biologie",
    "Une troponine trop précoce peut être faussement rassurante.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Répéter le dosage", "Renvoyer le malade", "Doser la CRP", "Conclure à un reflux")))
C(Carte("v70-230-12", "230-08", "imagerie", "Radiographie des urgences", "unique", 6,
    "Péricardite : que montre le plus souvent la radiographie thoracique ?",
    ["Rien d’anormal"],
    ["Silhouette normale", "Épanchement < 300 mL"],
    "Imagerie",
    "Le cœur ne s’élargit que si l’épanchement est abondant.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Rien d’anormal", "Médiastin élargi", "Opacité triangulaire", "Pneumopéricarde")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-230-13", "230-01", "sante-publique", "Douleur thoracique", "unique", 6,
    "Douleur thoracique vue en ville : quelle origine domine ?",
    ["Pariétale"],
    ["Reproduite à la palpation", "Bénigne"],
    "Santé publique",
    "Ce constat ne dispense jamais de l’ECG.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Pariétale", "Coronaire", "Aortique", "Embolique")))
C(Carte("v70-230-14", "230-02", "signes", "Douleur thoracique", "unique", 6,
    "Douleur thoracique : quel temps de recoloration est anormal ?",
    ["Plus de 3 secondes"],
    ["Pression du doigt", "Hypoperfusion"],
    "Durée",
    "Avec marbrures et extrémités froides : choc.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Plus de 3 secondes", "Plus de 1 seconde", "Plus de 20 secondes", "Plus de 1 minute")))
C(Carte("v70-230-15", "230-02", "prises-en-charge", "Douleur thoracique", "unique", 5,
    "Douleur thoracique avec choc : où installer le patient ?",
    ["Salle de déchocage"],
    ["Scope, deux voies veineuses", "Équipe immédiate"],
    "Prise en charge",
    "L’imagerie n’est faite qu’avec un patient surveillé.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Salle de déchocage", "Salle d’attente", "Box de suture", "Service de radiologie")))
C(Carte("v70-230-16", "230-02", "signes", "Douleur thoracique", "unique", 6,
    "Douleur thoracique, choc : quel signe du cou évoque le cœur droit ?",
    ["Turgescence jugulaire"],
    ["EP, tamponnade ou infarctus droit", "Position à 45 degrés"],
    "Sémiologie",
    "Des veines plates orientent vers une hypovolémie.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Turgescence jugulaire", "Goitre", "Adénopathie", "Souffle carotidien")))
C(Carte("v70-230-17", "230-03", "medicaments", "Douleur thoracique", "unique", 7,
    "Dissection aortique suspectée : quel traitement réflexe est dangereux ?",
    ["Anticoagulant"],
    ["Hémopéricarde", "Confusion avec l’infarctus"],
    "Repère",
    "Thrombolyse : même danger.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Anticoagulant", "Morphine", "Sérum physiologique", "Bêtabloquant")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-230-18", "230-07", "imagerie", "Douleur thoracique", "unique", 7,
    "SCA : que cherche-t-on en V7, V8, V9 ?",
    ["Infarctus postérieur"],
    ["Sous-décalage V1-V3 en miroir", "Artère circonflexe"],
    "Imagerie",
    "Un sus-décalage de 0,5 mm y suffit.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Infarctus postérieur", "Péricardite", "Hypertrophie auriculaire", "Bloc droit")))
C(Carte("v70-230-19", "230-08", "imagerie", "Douleur thoracique", "unique", 6,
    "Dissection aortique : que montre souvent un épanchement pleural gauche ?",
    ["Hémothorax"],
    ["Rupture", "Médiastin large"],
    "Imagerie",
    "Signe de gravité extrême : bloc immédiat.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Hémothorax", "Chylothorax", "Pyothorax", "Urinothorax")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-230-20", "230-14", "etiologies", "Douleur thoracique", "unique", 7,
    "Brûlure rétrosternale montante après les repas : quelle cause ?",
    ["Reflux gastro-œsophagien"],
    ["Signe du lacet", "Position penchée"],
    "Étiologie",
    "Après élimination d’un syndrome coronarien.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Reflux gastro-œsophagien", "Angor", "Péricardite", "Fracture sternale")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-230-21", "230-11", "imagerie", "Douleur thoracique", "unique", 7,
    "Échocardiographie d’une embolie grave : quel signe ?",
    ["Dilatation du ventricule droit"],
    ["Septum paradoxal", "TAPSE abaissé"],
    "Imagerie",
    "Signe de McConnell.",
    ("ESC 2024 · Maladies de l’aorte", "https://doi.org/10.1093/eurheartj/ehae179"), saisie=unique("+Dilatation du ventricule droit", "Akinésie apicale", "Végétation", "Épanchement gauche")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-230-22", "230-02", "signes", "Douleur thoracique", "unique", 7,
    "Douleur thoracique : que faut-il palper aux deux bras et aux deux aines ?",
    ["Pouls"],
    ["Asymétrie : dissection", "Comparatif"],
    "Sémiologie",
    "Prendre aussi la pression aux deux bras.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Pouls", "Ganglions", "Thyroïde", "Nerfs")))
C(Carte("v70-230-23", "230-03", "signes", "Douleur thoracique", "unique", 7,
    "Emphysème sous-cutané du cou après des vomissements : quel diagnostic ?",
    ["Rupture de l’œsophage"],
    ["Syndrome de Boerhaave", "Médiastinite"],
    "Sémiologie",
    "Scanner avec opacification.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Rupture de l’œsophage", "Angine de Ludwig", "Ulcère gastrique", "Goitre plongeant")))
C(Carte("v71-230-01", "230-07", "imagerie", "Tracé diffus", "unique", 5,
    "Douleur calmée penché en avant, sus-ST dans toutes les dérivations : diagnostic ?",
    ["Péricardite aiguë"],
    ["Concave", "PQ abaissé"],
    "Diagnostic",
    "Pas de miroir ni d’onde Q. Un frottement confirme, mais il est fugace.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Péricardite aiguë", "Infarctus antérieur", "Embolie pulmonaire", "Pneumothorax")))
C(Carte("v71-230-02", "230-07", "imagerie", "ECG et embolie", "unique", 5,
    "Suspicion d’embolie pulmonaire : quelle anomalie ECG est la plus banale ?",
    ["Tachycardie sinusale"],
    ["Peu spécifique", "Tracé souvent normal"],
    "Anomalie",
    "Le S1Q3 et le bloc droit traduisent un cœur droit surchargé et manquent souvent.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Tachycardie sinusale", "S1Q3", "Bloc de branche gauche", "Onde Q latérale")))
C(Carte("v71-230-03", "230-07", "imagerie", "Cœur qui balance", "unique", 7,
    "QRS tantôt grands, tantôt petits, tension basse : quel signe ECG ?",
    ["Alternance électrique"],
    ["Tamponnade", "Cœur mobile dans le liquide"],
    "Signe",
    "Le cœur se balance dans l’épanchement. On draine en urgence.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Alternance électrique", "Onde delta", "Onde epsilon", "Pré-excitation")))
C(Carte("v71-230-04", "230-07", "imagerie", "Tracé et dissection", "unique", 5,
    "Douleur migratrice, asymétrie tensionnelle : quel ECG attend-on le plus souvent ?",
    ["Normal"],
    ["Discordance avec la douleur", "Angioscanner"],
    "Tracé",
    "Un tracé rassurant devant une douleur violente doit faire penser à l’aorte.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Normal", "Sus-ST diffus", "Bloc de branche gauche", "Onde T géante")))
C(Carte("v71-230-05", "230-07", "imagerie", "Dérivations postérieures", "unique", 6,
    "Sous-décalage de ST en V1-V3 et onde R ample : quel infarctus ?",
    ["Infarctus postérieur"],
    ["V7 à V9", "Circonflexe"],
    "Infarctus",
    "C’est un miroir : on place les électrodes dans le dos et on appelle pour une coronarographie.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Infarctus postérieur", "Infarctus antérieur", "Infarctus apical", "Infarctus septal")))
C(Carte("v71-230-06", "230-07", "imagerie", "Segment abaissé", "unique", 6,
    "Quel segment est abaissé tôt à l’ECG dans la péricardite ?",
    ["PQ"],
    ["Plus spécifique", "ST concave vers le haut"],
    "Segment",
    "Il est au contraire élevé en aVR.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+PQ", "QT", "TP", "RR")))
C(Carte("v71-230-07", "230-07", "imagerie", "Quatre stades", "unique", 6,
    "Quel est le premier stade ECG d’une péricardite aiguë ?",
    ["Sus-ST diffus concave"],
    ["Pas de miroir", "Premier jour"],
    "Stade",
    "Puis retour à la ligne, ondes T négatives, et normalisation.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Sus-ST diffus concave", "T négatives", "Onde Q", "Bloc de branche")))
C(Carte("v71-230-08", "230-07", "imagerie", "Stades de la péricardite", "unique", 6,
    "En combien d’étapes l’ECG d’une péricardite évolue-t-il ?",
    ["En 4 stades successifs"],
    ["Du sus-ST au retour normal", "Plusieurs semaines"],
    "Nombre",
    "Les quatre stades au complet ne se voient qu’une fois sur deux.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+En 4 stades successifs", "En 2 stades", "En 6 stades", "En un seul temps")))
C(Carte("v71-230-09", "230-09", "biologie", "D-dimères et âge", "unique", 5,
    "Quelle règle ajuste les D-dimères au patient âgé ?",
    ["Âge × 10 µg/L"],
    ["700 à 70 ans", "Probabilité faible ou moyenne"],
    "Calcul",
    "Avant 50 ans, le seuil reste de 500 µg/L.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+Âge × 10 µg/L", "Âge × 2 µg/L", "Âge × 100 µg/L", "Âge + 1 000 µg/L")))
C(Carte("v71-230-10", "230-09", "biologie", "Troponine une fois", "unique", 7,
    "Quand une seule troponine ultrasensible suffit-elle à écarter un infarctus ?",
    ["Douleur depuis plus de 3 h"],
    ["Taux très bas", "ECG normal"],
    "Condition",
    "Sinon, un second dosage se fait à une ou deux heures.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+Douleur depuis plus de 3 h", "Douleur depuis 30 min", "Douleur disparue", "Patient sans facteur de risque")))
C(Carte("v71-230-11", "230-09", "biologie", "Second dosage", "unique", 5,
    "Combien de temps sépare les deux dosages de troponine ultrasensible ?",
    ["1 heure"],
    ["H0 et H1", "Variation recherchée"],
    "Délai",
    "Un protocole à deux heures existe aussi.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+1 heure", "10 minutes", "12 heures", "24 heures")))
C(Carte("v71-230-12", "230-13", "maladies", "Œsophage rompu", "unique", 6,
    "Quel syndrome est la rupture spontanée de l’œsophage ?",
    ["Syndrome de Boerhaave"],
    ["Vomissements forcés", "Emphysème du cou"],
    "Syndrome",
    "La triade de Mackler réunit vomissement, douleur et crépitation.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Syndrome de Boerhaave", "Syndrome de Mallory-Weiss", "Syndrome de Mendelson", "Syndrome de Plummer-Vinson")))
C(Carte("v71-230-13", "230-13", "maladies", "Bosse d’un cartilage", "unique", 6,
    "Quel syndrome gonfle une jonction entre côte et sternum ?",
    ["Syndrome de Tietze"],
    ["Douleur à la pression", "Bénin"],
    "Syndrome",
    "Sans gonflement, on parle de costochondrite.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Syndrome de Tietze", "Syndrome de Cyriax", "Syndrome de Pancoast", "Syndrome de Boerhaave")))
C(Carte("v71-230-14", "230-13", "maladies", "Bande de vésicules", "unique", 3,
    "Quelle douleur en ceinture précède des vésicules d’un seul côté ?",
    ["Zona thoracique"],
    ["Brûlure", "Deux à trois jours"],
    "Cause",
    "Antiviral dans les 72 heures après 50 ans.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Zona thoracique", "Fracture de côte", "Pleurésie", "Lumbago")))
C(Carte("v71-230-15", "230-01", "imagerie", "Première machine", "unique", 2,
    "Quel examen fait-on avant tout interrogatoire long d’une douleur thoracique ?",
    ["ECG 12 dérivations"],
    ["Dix minutes", "Infarctus"],
    "Examen",
    "On ajoute V7 à V9 et les dérivations droites si besoin.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+ECG 12 dérivations", "Radiographie", "Échographie", "Gaz du sang")))
C(Carte("v71-230-16", "230-01", "sante-publique", "Cabinet du généraliste", "unique", 5,
    "Quelle est la première cause de douleur thoracique en médecine générale ?",
    ["Pariétale"],
    ["Muscles, côtes", "Reproduite à la palpation"],
    "Origine",
    "Aux urgences, la part des causes cardiaques est plus grande.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Pariétale", "Coronarienne", "Aortique", "Embolique")))
C(Carte("v71-230-17", "230-06", "imagerie", "Trois ondes", "unique", 5,
    "Quel signe de cœur pulmonaire aigu lit-on en DI et DIII ?",
    ["S1Q3"],
    ["Tachycardie sinusale plus fréquente", "Bloc droit"],
    "Aspect",
    "Il manque dans plus de la moitié des cas.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+S1Q3", "Onde J", "PR court", "Onde epsilon")))
C(Carte("v71-230-18", "230-06", "imagerie", "Sonde au lit", "unique", 4,
    "Quel examen fait-on au lit d’un choc avec douleur thoracique ?",
    ["Échocardiographie"],
    ["Ventricule droit, péricarde", "Pas de transport"],
    "Examen",
    "Une ETT normale n’exclut pas la dissection.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Échocardiographie", "Scintigraphie", "IRM cardiaque", "Coroscanner")))
C(Carte("v71-230-19", "230-06", "imagerie", "Ventricule droit énorme", "unique", 5,
    "Choc et ventricule droit dilaté : quel diagnostic d’abord ?",
    ["Embolie pulmonaire grave"],
    ["Thrombolyse", "Échographie au lit"],
    "Diagnostic",
    "Un infarctus du ventricule droit donne une image proche.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Embolie pulmonaire grave", "Choc hémorragique", "Choc septique", "Tamponnade")))
C(Carte("v71-230-20", "230-05", "signes", "Deux bras, deux tensions", "unique", 4,
    "Quelle différence de tension entre les bras évoque une dissection ?",
    ["Plus de 20 mmHg"],
    ["Mesure aux deux bras", "Pouls absent"],
    "Différence",
    "Elle manque dans la majorité des dissections.",
    ("ESC 2024 · Maladies de l’aorte", "https://doi.org/10.1093/eurheartj/ehae179"), saisie=unique("+Plus de 20 mmHg", "Moins de 5 mmHg", "8 mmHg", "10 mmHg")))
C(Carte("v71-230-21", "230-05", "mecanismes", "Première couche", "unique", 5,
    "Quelle tunique cède au début d’une dissection de l’aorte ?",
    ["Intima"],
    ["Porte d’entrée", "Faux chenal"],
    "Tunique",
    "Le sang décolle ensuite la média sur toute sa longueur.",
    ("ESC 2024 · Maladies de l’aorte", "https://doi.org/10.1093/eurheartj/ehae179"), saisie=unique("+Intima", "Adventice", "Média externe", "Endocarde")))
C(Carte("v71-230-22", "230-05", "medicaments", "Type B simple", "unique", 5,
    "Que propose-t-on si la dissection épargne l’aorte ascendante et les organes ?",
    ["Traitement médical"],
    ["Aorte descendante", "Contrôle tensionnel"],
    "Traitement",
    "Malperfusion ou rupture : on pose alors une endoprothèse.",
    ("ESC 2024 · Maladies de l’aorte", "https://doi.org/10.1093/eurheartj/ehae179"), saisie=unique("+Traitement médical", "Chirurgie en urgence", "Traitement endovasculaire d’emblée", "Thrombolyse")))
C(Carte("v71-230-23", "230-05", "sante-publique", "A comme ascendante", "unique", 4,
    "Quel segment touche la dissection de type A de Stanford ?",
    ["Aorte ascendante"],
    ["Chirurgie en urgence", "Tamponnade"],
    "Segment",
    "La mortalité augmente d’environ 1 % par heure au début.",
    ("ESC 2024 · Maladies de l’aorte", "https://doi.org/10.1093/eurheartj/ehae179"), saisie=unique("+Aorte ascendante", "Aorte abdominale seule", "Aorte iliaque", "Aorte sous-rénale")))
C(Carte("v71-230-24", "230-05", "signes", "Déchirure qui voyage", "unique", 3,
    "Quelle maladie donne une douleur thoracique déchirante qui descend dans le dos ?",
    ["Dissection aortique"],
    ["Maximale d’emblée", "HTA, Marfan"],
    "Maladie",
    "Anticoaguler par erreur peut tuer le patient.",
    ("ESC 2024 · Maladies de l’aorte", "https://doi.org/10.1093/eurheartj/ehae179"), saisie=unique("+Dissection aortique", "Péricardite", "Pneumothorax", "Reflux")))
C(Carte("v71-230-25", "230-09", "biologie", "Nécrose du myocarde", "unique", 2,
    "Quel dosage affirme la nécrose myocardique ?",
    ["Dosage de la troponine"],
    ["Cinétique", "Valeur au-dessus du 99e percentile"],
    "Dosage",
    "Une insuffisance rénale peut l’élever sans infarctus.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+Dosage de la troponine", "Dosage du BNP", "Dosage des D-dimères", "Dosage de la CRP")))
C(Carte("v71-230-26", "230-04", "maladies", "Poumon décollé", "unique", 2,
    "Douleur thoracique brutale d’un sujet mince : quelle urgence pleurale ?",
    ["Pneumothorax"],
    ["Murmure aboli d’un côté", "Tympanisme"],
    "Urgence",
    "Une radiographie en inspiration suffit.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Pneumothorax", "Pleurésie purulente", "Hémothorax", "Mésothéliome")))
C(Carte("v71-230-27", "230-04", "signes", "Bruit de cuir", "unique", 3,
    "Douleur thoracique calmée penché en avant : quel bruit d’auscultation la confirme ?",
    ["Frottement péricardique"],
    ["Fugace", "Persiste en apnée"],
    "Bruit",
    "Son absence n’élimine rien.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Frottement péricardique", "Souffle continu", "Galop", "Claquement d’ouverture")))
C(Carte("v71-230-28", "230-06", "imagerie", "Sonde au lit du malade", "unique", 3,
    "Mal dans la poitrine et collapsus : quel examen sans déplacer le patient ?",
    ["Échographie cardiaque"],
    ["Ventricule droit, péricarde", "En quelques minutes"],
    "Examen",
    "Elle oriente entre tamponnade, embolie et infarctus.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Échographie cardiaque", "Coronarographie", "Scintigraphie myocardique", "IRM cardiaque")))
C(Carte("v71-230-29", "230-06", "biologie", "Ne pas doser à tout va", "unique", 4,
    "Pour quelle probabilité clinique un dosage de D-dimères a-t-il un sens ?",
    ["Non forte"],
    ["Score de Wells ou Genève", "Scanner d’emblée sinon"],
    "Niveau",
    "Leur valeur est surtout négative.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Non forte", "Forte", "Certaine", "Très forte")))
C(Carte("v71-230-30", "230-06", "imagerie", "Trop instable pour le scanner", "unique", 4,
    "Collapsus et suspicion de dissection : quelle échographie faire au bloc ?",
    ["Échographie transœsophagienne"],
    ["Voile intimal", "Sous sédation"],
    "Examen",
    "Le patient stable va au scanner.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Échographie transœsophagienne", "Échographie des carotides", "Échographie abdominale", "Échographie pleurale")))
C(Carte("v71-230-31", "230-06", "biologie", "Un résultat trop précoce", "unique", 3,
    "Premier dosage de troponine négatif, douleur très récente : quelle suite ?",
    ["Recontrôler à H1 ou H3"],
    ["Une à trois heures plus tard", "ECG refait"],
    "Suite",
    "Un ECG avec sus-décalage dispense d’attendre.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Recontrôler à H1 ou H3", "Rassurer et faire sortir", "Demander des D-dimères", "Attendre la semaine suivante")))
C(Carte("v71-230-32", "230-05", "signes", "Un coup de poignard qui descend", "unique", 2,
    "Aorte qui se déchire : comment décrire le mal ressenti ?",
    ["Très intense, d’emblée maximale, migratrice"],
    ["Dorsale puis lombaire", "Agitation"],
    "Description",
    "Elle peut gagner le dos puis les lombes.",
    ("ESC 2024 · Maladies de l’aorte", "https://doi.org/10.1093/eurheartj/ehae179"), saisie=unique("+Très intense, d’emblée maximale, migratrice", "Modérée, à l’effort, calmée au repos", "Brûlure après le repas, matinale", "Pincement bref, reproduit au doigt")))
C(Carte("v71-230-33", "230-05", "imagerie", "De la crosse aux iliaques", "unique", 1,
    "Suspicion de déchirure de l’aorte, tension correcte : quelle imagerie en urgence ?",
    ["Angioscanner aortique"],
    ["Faux chenal", "Sans attendre les D-dimères"],
    "Imagerie",
    "Chez le patient instable, l’échographie se fait au bloc.",
    ("ESC 2024 · Maladies de l’aorte", "https://doi.org/10.1093/eurheartj/ehae179"), saisie=unique("+Angioscanner aortique", "Radiographie du thorax seule", "Scintigraphie myocardique", "Doppler des jambes")))
C(Carte("v71-230-34", "230-05", "seuils", "Faire retomber la pression", "unique", 3,
    "Aorte déchirée à 200/110 : à combien ramener la systolique ?",
    ["100 à 120 mmHg"],
    ["Labétalol ou esmolol IV", "Fréquence sous 60"],
    "Objectif",
    "Un bêtabloquant IV est donné en premier.",
    ("ESC 2024 · Maladies de l’aorte", "https://doi.org/10.1093/eurheartj/ehae179"), saisie=unique("+100 à 120 mmHg", "160 à 180 mmHg", "60 à 70 mmHg", "140 à 150 mmHg")))
C(Carte("v71-230-35", "230-11", "imagerie", "Le cœur droit sous pression", "unique", 2,
    "Sonde sur le cœur d’un choc obstructif embolique : que voit-on ?",
    ["Dilatation du ventricule droit"],
    ["Septum paradoxal", "Veine cave non compliante"],
    "Signe",
    "Ce signe suffit à traiter un malade en choc intransportable.",
    ("ESC 2024 · Maladies de l’aorte", "https://doi.org/10.1093/eurheartj/ehae179"), saisie=unique("+Dilatation du ventricule droit", "Hypertrophie du septum", "Végétation aortique", "Thrombus de l’apex gauche")))
C(Carte("v71-230-36", "230-12", "mecanismes", "Angor de Prinzmetal", "unique", 1,
    "Quel mécanisme coronarien les inhibiteurs calciques lèvent-ils ?",
    ["Spasme"],
    ["Artère coronaire", "Test au méthergin"],
    "Mécanisme",
    "Les inhibiteurs calciques sont le traitement.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Spasme", "Embolie", "Dissection", "Sténose fixe serrée")))
C(Carte("v71-230-37", "230-02", "prises-en-charge", "Avant toute question", "unique", 1,
    "Douleur thoracique à l’accueil : que fait-on avant même l’interrogatoire ?",
    ["Rechercher une détresse vitale"],
    ["Pouls, tension, SpO2", "Scope"],
    "Priorité",
    "Le scope est posé en même temps.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Rechercher une détresse vitale", "Prescrire une radiographie standard", "Doser les D-dimères", "Rassurer")))
C(Carte("v71-230-38", "230-02", "seuils", "Un écart qui compte", "unique", 2,
    "Tension inégale d’un bras à l’autre : quel écart alerte sur l’aorte ?",
    ["Plus de 20 mmHg"],
    ["Mesure répétée", "Douleur migratrice"],
    "Écart",
    "La mesure se refait pour confirmer l’écart.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Plus de 20 mmHg", "Plus de 2 mmHg", "Plus de 5 mmHg", "Plus de 80 mmHg")))
C(Carte("v71-230-39", "230-02", "seuils", "Presser l’ongle", "unique", 1,
    "Appui sur l’ongle : quel retour de couleur traduit une mauvaise perfusion ?",
    ["Plus de 3 secondes"],
    ["Marbrures des genoux", "Extrémités froides"],
    "Durée",
    "Des marbrures des genoux l’accompagnent souvent.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Plus de 3 secondes", "Moins de 1 seconde", "Plus de 1 seconde", "Plus de 30 secondes")))
C(Carte("v71-230-40", "230-02", "prises-en-charge", "Le bon endroit", "unique", 1,
    "Douleur thoracique et marbrures aux urgences : vers quel lieu l’orienter ?",
    ["Salle de déchocage"],
    ["Médecin senior", "Défibrillateur prêt"],
    "Lieu",
    "Un défibrillateur y est à portée de main.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Salle de déchocage", "Salle d’attente surveillée", "Box de consultation", "Radiologie")))
C(Carte("v71-230-41", "230-02", "signes", "Demi-assis, tête tournée", "unique", 2,
    "Tamponnade ou embolie grave : que voit-on au cou du patient demi-assis ?",
    ["Turgescence jugulaire"],
    ["Pression droite élevée", "Reflux hépatojugulaire"],
    "Signe",
    "Elle traduit une pression droite élevée.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Turgescence jugulaire", "Contracture du trapèze", "Goitre plongeant", "Battement carotidien ample")))
C(Carte("v71-230-42", "230-02", "signes", "Quatre points à palper", "unique", 1,
    "Suspicion de dissection : que compare-t-on des doigts aux quatre membres ?",
    ["Pouls"],
    ["Radial et fémoral", "Abolition d’un côté"],
    "Élément",
    "L’abolition d’un seul côté est évocatrice.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Pouls", "Température cutanée", "Force musculaire", "Sensibilité")))
C(Carte("v71-230-43", "230-02", "signes", "Un brassard de chaque côté", "unique", 1,
    "Douleur thoracique : que cherche-t-on en plaçant le brassard à chaque bras ?",
    ["Asymétrie tensionnelle"],
    ["Aorte disséquée", "Scanner en urgence"],
    "Signe",
    "Un angioscanner de l’aorte suit sans délai.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Asymétrie tensionnelle", "Hypotension orthostatique", "Effet blouse blanche", "HTA masquée")))
C(Carte("v71-230-44", "230-13", "signes", "De la neige sous les doigts", "unique", 2,
    "Cou qui crépite après des vomissements violents : que contient le tissu ?",
    ["Air sous la peau"],
    ["Rupture de l’œsophage", "Urgence"],
    "Contenu",
    "L’œsophage s’est rompu, c’est un syndrome de Boerhaave.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Air sous la peau", "Pus", "Sang coagulé", "Lymphe")))
C(Carte("v71-230-45", "230-13", "complications", "Un poumon qui lâche", "unique", 1,
    "Sujet longiligne, douleur brutale et silence d’un côté : quel diagnostic ?",
    ["Pneumothorax"],
    ["Tympanisme", "Bulles apicales"],
    "Diagnostic",
    "La percussion est tympanique du même côté.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Pneumothorax", "Péricardite", "Dissection aortique", "Spasme de l’œsophage")))
C(Carte("v71-230-46", "230-03", "prises-en-charge", "Vider le sac qui étrangle", "unique", 1,
    "Hypotension, veines du cou pleines, cœur entouré de liquide : quel geste sauve ?",
    ["Drainage péricardique"],
    ["Échoguidé", "Chirurgical si caillots"],
    "Geste",
    "Il est guidé par échographie ou chirurgical.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Drainage péricardique", "Diurétique IV", "Ventilation à forte pression", "Dobutamine seule")))
C(Carte("v71-230-47", "230-03", "medicaments", "Tenir jusqu’au geste", "unique", 2,
    "Tamponnade, bloc prêt dans dix minutes : que perfuser en attendant ?",
    ["Remplissage vasculaire"],
    ["Maintenir la précharge", "Position demi-assise"],
    "Mesure",
    "Elle maintient la précharge du cœur droit.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Remplissage vasculaire", "Furosémide", "Dérivé nitré", "Bêtabloquant")))
C(Carte("v71-230-48", "230-03", "signes", "Trois signes au chevet", "unique", 2,
    "Compression aiguë du cœur : quels trois signes composent la triade de Beck ?",
    ["Hypotension, jugulaires, bruits sourds"],
    ["Souvent incomplète", "Pouls paradoxal en plus"],
    "Triade",
    "Elle est souvent incomplète.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Hypotension, jugulaires, bruits sourds", "Fièvre, frottement, toux", "Hypertension, bradycardie, coma", "Dyspnée, hémoptysie, phlébite")))
C(Carte("v71-230-49", "230-03", "maladies", "De l’air sous la peau", "unique", 2,
    "Vomissements violents, puis douleur thoracique et crépitation du cou : quel diagnostic ?",
    ["Rupture de l’œsophage"],
    ["Pneumomédiastin", "Scanner avec opacification"],
    "Diagnostic",
    "Un scanner avec opacification la confirme.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Rupture de l’œsophage", "Mallory-Weiss", "Pneumonie franche", "Ulcère perforé bouché")))
C(Carte("v71-230-50", "230-03", "medicaments", "Ce qui ferait chuter la pression", "unique", 2,
    "Épanchement péricardique compressif : quelles classes aggraveraient le collapsus ?",
    ["Vasodilatateurs et diurétiques"],
    ["Baisse du retour veineux", "Drainer sans délai"],
    "Classes",
    "Elles réduisent le retour veineux.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Vasodilatateurs et diurétiques", "Cristalloïdes et colloïdes", "Antalgiques et oxygène", "Amines et bicarbonate")))
C(Carte("v71-230-51", "230-03", "medicaments", "Le mauvais réflexe", "unique", 2,
    "Douleur déchirante, asymétrie tensionnelle, ECG peu parlant : quel traitement ne pas injecter ?",
    ["Anticoagulant"],
    ["Angioscanner d’abord", "Risque de rupture ou d’hémopéricarde"],
    "Traitement",
    "L’angioscanner passe avant.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Anticoagulant", "Antalgique morphinique", "Bêtabloquant IV", "Oxygène")))
C(Carte("v71-230-52", "230-01", "sante-publique", "Pas toujours le cœur", "unique", 1,
    "Douleur thoracique aiguë : quelle première étape du raisonnement ?",
    ["Éliminer une urgence vitale"],
    ["PIED", "ECG"],
    "Étape",
    "Les causes pariétales et anxieuses sont fréquentes, mais viennent après.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Éliminer une urgence vitale", "Rassurer sur l’anxiété", "Prescrire un antalgique", "Programmer une épreuve d’effort")))
C(Carte("v71-230-53", "230-09", "biologie", "L’air et le sang", "unique", 2,
    "Embolie pulmonaire et gaz du sang : quel profil ?",
    ["Une hypoxie-hypocapnie"],
    ["Effet espace mort", "Hyperventilation"],
    "Profil",
    "Des gaz normaux n’éliminent pas le diagnostic.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+Une hypoxie-hypocapnie", "Une acidose hypercapnique", "Une hyperoxie", "Une alcalose métabolique")))
C(Carte("v71-230-54", "230-09", "biologie", "Le test qui ferme la porte", "unique", 1,
    "D-dimères et embolie pulmonaire : quelle qualité fait leur intérêt ?",
    ["Une excellente valeur prédictive négative"],
    ["Probabilité faible", "Exclusion"],
    "Qualité",
    "Ils sont inutiles si la probabilité clinique est forte.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+Une excellente valeur prédictive négative", "Une excellente spécificité", "Un seuil universel", "Une lecture instantanée")))
C(Carte("v71-230-55", "230-01", "prises-en-charge", "Avant de chercher la cause banale", "unique", 1,
    "Douleur thoracique aiguë : qu’est-ce qui doit être éliminé d’abord ?",
    ["Une urgence vitale"],
    ["ECG en 10 minutes", "PIED"],
    "Priorité",
    "Péricardite, infarctus, embolie et dissection sont à passer en revue.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Une urgence vitale", "Une anxiété", "Une fracture de côte", "Un reflux")))
C(Carte("v71-230-56", "230-08", "imagerie", "Un cliché décevant", "unique", 6,
    "Infarctus sans insuffisance cardiaque : que montre la radiographie de thorax ?",
    ["Rien d’anormal"],
    ["Cliché au lit", "Ne retarde pas"],
    "Résultat",
    "Elle sert surtout à écarter un autre diagnostic.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Rien d’anormal", "Épanchement bilatéral", "Élargissement du médiastin", "Pneumopéritoine")))
C(Carte("v71-230-57", "230-08", "imagerie", "Un bouton qui déborde", "unique", 6,
    "Médiastin élargi, douleur migratrice : quel diagnostic redouter ?",
    ["Dissection aortique"],
    ["Asymétrie tensionnelle", "Double contour"],
    "Diagnostic",
    "Un cliché normal ne l’élimine pas.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Dissection aortique", "Péricardite virale", "Embolie pulmonaire", "Angor stable")))
C(Carte("v71-230-58", "230-08", "complications", "Du sang du mauvais côté", "unique", 6,
    "Dissection aortique, matité de la base gauche : quel épanchement ?",
    ["Hémothorax"],
    ["Rupture", "Choc"],
    "Épanchement",
    "Il annonce une rupture dans la plèvre.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Hémothorax", "Chylothorax", "Pyothorax", "Pneumothorax")))
C(Carte("v71-230-59", "230-09", "seuils", "Une seule prise de sang", "unique", 7,
    "Troponine unique très basse : quelle condition de temps pour exclure un infarctus ?",
    ["Douleur depuis plus de 3 h"],
    ["Dosage ultrasensible", "ECG normal"],
    "Condition",
    "Sinon, on répète à 1 ou 2 heures.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+Douleur depuis plus de 3 h", "Douleur depuis moins de 1 h", "Douleur finie depuis un mois", "Douleur sans horaire connu")))
C(Carte("v71-230-60", "230-10", "prises-en-charge", "Loin de la salle de cathétérisme", "unique", 5,
    "SCA ST+, salle de cathétérisme à 40 min : quelle stratégie ?",
    ["Angioplastie primaire"],
    ["Salle prévenue", "Voie radiale"],
    "Stratégie",
    "Au-delà de ce délai, on thrombolyse puis on transfère.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Angioplastie primaire", "Thrombolyse d’emblée", "Coronarographie à 24 heures", "Pontage immédiat")))
C(Carte("v71-230-61", "230-04", "signes", "Un bruit de cuir neuf", "unique", 5,
    "Douleur calmée penché en avant : quel bruit surajouté chercher ?",
    ["Frottement systolo-diastolique"],
    ["Fugace, bord gauche du sternum", "Persiste en apnée"],
    "Bruit",
    "Son absence n’élimine pas la péricardite.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Frottement systolo-diastolique", "Roulement diastolique", "Clic mésosystolique", "Galop présystolique")))
C(Carte("v71-230-62", "230-06", "biologie", "Un dosage ne suffit pas", "unique", 7,
    "Douleur depuis 45 minutes, troponine normale, ECG normal : quelle conduite biologique ?",
    ["Répéter le dosage"],
    ["À 1, 2 ou 3 heures selon la technique", "Élévation retardée"],
    "Conduite",
    "L’ECG est lui aussi répété.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+Répéter le dosage", "Doser les CPK", "Doser le BNP", "Faire sortir le patient")))
C(Carte("v71-230-63", "230-06", "imagerie", "Le cœur au large", "unique", 6,
    "Hypotension, turgescence jugulaire, douleur : quel examen confirme une tamponnade ?",
    ["L’échocardiographie"],
    ["Au lit du patient", "Collapsus des cavités droites"],
    "Examen",
    "Elle guide aussi le drainage péricardique.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr/page/referentiel-cardiologie"), saisie=unique("+L’échocardiographie", "La coronarographie", "L’épreuve d’effort", "La scintigraphie")))
