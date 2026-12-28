"""Item 275 · Splénomégalie."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SFH = ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net")
HCSP = ("HCSP · Vaccinations des personnes immunodéprimées ou aspléniques (2014)", "https://www.hcsp.fr")

LOT = Lot(items=[275], theme={275: "hemato"}, icone={275: "droplet"}, etiquette={275: "Splénomégalie"})
C = LOT.cartes.append

C(Carte("splm-definition", "275-01", "signes", "Définition de la splénomégalie", "single", 1,
    "Définition clinique de la splénomégalie chez l’adulte ?",
    ["Rate palpable"],
    ["Palpation", "13 cm"],
    "Examen clinique",
    "Chez l’adulte, la rate normale n’est pas palpable : toute rate palpable est pathologique (splénomégalie), sauf rares cas (sujet longiligne, ptose). En imagerie, splénomégalie si flèche splénique supérieure à 13 cm environ. Chez l’enfant, une rate perçue à la pointe peut être normale.",
    SFH, saisie=unique("+Rate palpable", "Rate de plus de 8 cm à l’échographie", "Rate douloureuse", "Matité de l’espace de Traube")))
C(Carte("splm-clinique", "275-02", "signes", "Palpation de la rate", "truefalse", 2,
    "Vrai ou faux sur l’examen clinique d’une splénomégalie ?",
    ["Pôle inférieur mobile à l’inspiration"],
    ["Respiration", "Crénelé"],
    "Inspiration",
    "Palpation en décubitus dorsal puis latéral droit, de la fosse iliaque gauche vers l’hypochondre gauche, en inspiration profonde. Caractéristiques : masse de l’hypochondre gauche superficielle, à bord antérieur crénelé (encoches), pôle inférieur mobile avec la respiration, mate à la percussion, sans contact lombaire (contrairement au rein). Mesure du débord costal. Diagnostic différentiel : gros rein gauche, hépatomégalie gauche, tumeur colique ou pancréatique.",
    SFH, saisie=vrai_faux("V Le bord antérieur est crénelé | Le bord antérieur est lisse", "V Elle s’abaisse à l’inspiration | Elle remonte à l’inspiration", "F Elle donne un contact lombaire | Elle ne donne pas de contact lombaire", "F Elle est tympanique à la percussion | Elle est mate à la percussion")))
C(Carte("splm-hepatopathie", "275-03", "signes", "Signes d’hépatopathie chronique", "multi", 1,
    "Signes évocateurs d’une hépatopathie chronique devant une splénomégalie ?",
    ["Angiomes stellaires"],
    ["Hypertension portale", "Insuffisance hépatocellulaire"],
    "Cirrhose",
    "Une splénomégalie avec signes d’hépatopathie évoque une hypertension portale (cirrhose surtout). Signes d’insuffisance hépatocellulaire : angiomes stellaires, érythrose palmaire, ictère, astérixis, ongles blancs, hippocratisme, gynécomastie. Signes d’hypertension portale : circulation veineuse collatérale abdominale, ascite, hémorragie digestive sur varices. Foie dur à bord inférieur tranchant. Biologie : thrombopénie (hypersplénisme), TP bas.",
    SFH, saisie=multiple("+Angiomes stellaires", "+Circulation veineuse collatérale", "+Ascite", "+Érythrose palmaire", "Adénopathies cervicales", "Hypertrophie parotidienne isolée")))
C(Carte("splm-infarctus", "275-04", "complications", "Infarctus splénique", "single", 2,
    "Douleur brutale de l’hypochondre gauche irradiant à l’épaule gauche, splénomégalie : diagnostic ?",
    ["Infarctus splénique"],
    ["Épaule gauche", "Frottement"],
    "Douleur brutale",
    "Infarctus splénique : douleur brutale de l’hypochondre gauche, irradiant à l’épaule gauche, parfois fièvre, frottement splénique, épanchement pleural gauche réactionnel. Terrain : splénomégalie volumineuse (myélofibrose, leucémie myéloïde chronique), drépanocytose, embolie (endocardite, fibrillation atriale). Diagnostic : scanner injecté (zone triangulaire hypodense non rehaussée). Diagnostic différentiel : rupture splénique (choc hémorragique), qui impose une prise en charge urgente.",
    SFH, saisie=unique("+Infarctus splénique", "Colique néphrétique gauche", "Pancréatite aiguë", "Pyélonéphrite gauche")))
C(Carte("splm-biologie", "275-05", "biologie", "Bilan biologique de première intention", "multi", 1,
    "Examens biologiques de première intention devant une splénomégalie ?",
    ["NFS avec réticulocytes et frottis"],
    ["Cytologie", "Hémolyse"],
    "Hématologie",
    "Première intention : hémogramme avec réticulocytes et frottis sanguin (cytopénie d’hypersplénisme, hyperlymphocytose, blastes, myélémie, polyglobulie), bilan d’hémolyse (haptoglobine, LDH, bilirubine libre), bilan hépatique (transaminases, GGT, PAL, bilirubine, TP, albumine), CRP, électrophorèse des protéines sériques. Selon le contexte : frottis-goutte épaisse (paludisme), sérologies (VIH, VHB, VHC, EBV, CMV), hémocultures.",
    SFH, saisie=multiple("+Hémogramme avec frottis", "+Réticulocytes", "+Bilan hépatique", "+Haptoglobine et LDH", "Ponction splénique", "Biopsie hépatique")))
C(Carte("splm-orientation", "275-06", "imagerie", "Examens d’orientation étiologique", "truefalse", 3,
    "Vrai ou faux sur les examens d’orientation devant une splénomégalie ?",
    ["Échographie abdominale avec Doppler"],
    ["Doppler", "Ponction proscrite"],
    "Échographie",
    "Échographie abdominale avec Doppler : confirme et mesure la splénomégalie, recherche des signes d’hypertension portale (thrombose porte, dysmorphie hépatique), des lésions focales, des adénopathies profondes. Scanner thoraco-abdomino-pelvien : adénopathies profondes, lésions spléniques. Puis selon l’orientation : myélogramme, biopsie ostéomédullaire, immunophénotypage lymphocytaire, recherche de JAK2 ou BCR-ABL, biopsie ganglionnaire. Ponction-biopsie splénique : non réalisée (risque hémorragique) ; splénectomie diagnostique en dernier recours.",
    SFH, saisie=vrai_faux("V L’échographie Doppler recherche une hypertension portale | L’échographie Doppler est inutile pour l’hypertension portale", "V Le scanner recherche des adénopathies profondes | Le scanner ne voit pas les adénopathies profondes", "F La ponction splénique est l’examen de première intention | La ponction splénique n’est pas un examen de première intention", "F L’imagerie est inutile si la rate est palpable | L’imagerie est utile même si la rate est palpable")))
C(Carte("splm-scanner", "275-07", "imagerie", "Splénomégalie au scanner", "single", 2,
    "Scanner : rate dépassant le pôle inférieur du rein gauche. Interprétation ?",
    ["Splénomégalie"],
    ["Pôle inférieur", "Flèche"],
    "Pôle rénal",
    "Au scanner abdominal, une rate qui descend sous le pôle inférieur du rein gauche, dépasse la ligne médiane ou mesure plus de 13 cm de flèche est une splénomégalie. Rechercher : homogénéité (infarctus = zones hypodenses triangulaires, lésions focales), signes d’hypertension portale (foie dysmorphique, varices, ascite, perméabilité de la veine porte), adénopathies profondes.",
    SFH, saisie=unique("+Splénomégalie", "Rate accessoire", "Rate normale", "Hématome sous-capsulaire")))
C(Carte("splm-causes", "275-08", "etiologies", "Grandes causes de splénomégalie", "match", 2,
    "Associez chaque mécanisme de splénomégalie à son exemple.",
    ["Hypertension portale → cirrhose"],
    ["Hémolyse", "Infection"],
    "Mécanismes",
    "Causes : hypertension portale (cirrhose, thrombose porte ou sus-hépatique) ; infections (mononucléose et autres viroses, paludisme, endocardite, typhoïde, leishmaniose viscérale, tuberculose, brucellose) ; hémolyses chroniques (sphérocytose héréditaire, thalassémie, anémie hémolytique auto-immune) ; hémopathies malignes ; maladies inflammatoires (lupus, Felty, sarcoïdose) ; surcharges (Gaucher, amylose). En pays d’endémie, toujours penser au paludisme.",
    SFH, saisie=appariement(("Hypertension portale", "Cirrhose"), ("Infection", "Paludisme"), ("Hémolyse chronique", "Sphérocytose héréditaire"), ("Surcharge", "Maladie de Gaucher"))))
C(Carte("splm-hemopathies", "275-09", "etiologies", "Hémopathies avec splénomégalie", "multi", 2,
    "Hémopathies donnant classiquement une splénomégalie ?",
    ["Leucémie myéloïde chronique"],
    ["Myéloprolifératif", "Lymphoprolifératif"],
    "LMC",
    "Syndromes myéloprolifératifs : leucémie myéloïde chronique (splénomégalie volumineuse, hyperleucocytose avec myélémie), myélofibrose primitive (splénomégalie souvent énorme, dacryocytes), maladie de Vaquez. Syndromes lymphoprolifératifs : leucémie lymphoïde chronique, lymphomes (lymphome de la zone marginale splénique, lymphome de Hodgkin), leucémie à tricholeucocytes (splénomégalie et pancytopénie). Leucémies aiguës : splénomégalie modérée. Le myélome ne donne habituellement pas de splénomégalie.",
    SFH, saisie=multiple("+Leucémie myéloïde chronique", "+Myélofibrose primitive", "+Leucémie lymphoïde chronique", "+Leucémie à tricholeucocytes", "Myélome multiple", "Thrombopénie immunologique")))
C(Carte("splm-splenectomie", "275-10", "prises-en-charge", "Prophylaxie avant splénectomie", "multi", 2,
    "Mesures avant une splénectomie programmée ?",
    ["Vaccination pneumocoque au moins 2 semaines avant"],
    ["Bactéries", "Prévention"],
    "Germes encapsulés",
    "L’asplénie expose aux infections fulminantes à germes encapsulés (pneumocoque surtout, méningocoque, Haemophilus influenzae b) et au paludisme grave. Avant splénectomie programmée (au moins 2 semaines avant) : vaccins pneumococciques (conjugué puis polyosidique, ou conjugué à valence étendue selon le calendrier en vigueur), méningococciques ACYW et B, Haemophilus b, grippe annuelle. Antibioprophylaxie par pénicilline V (ou amoxicilline) pendant au moins 2 ans chez l’adulte, éducation (fièvre = urgence), carte d’asplénique.",
    HCSP, saisie=multiple("+Vaccination antipneumococcique", "+Vaccination antiméningococcique", "+Vaccination anti-Haemophilus b", "+Antibioprophylaxie par pénicilline V", "Vaccin BCG", "Arrêt de toute vaccination")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "splm-definition": "edn-275-01-v58",
    "splm-causes": "edn-275-08-v58",
    "splm-clinique": "lot-275-02",
    "splm-hepatopathie": "lot-275-03",
    "splm-infarctus": "lot-275-04",
    "splm-biologie": "lot-275-05",
    "splm-orientation": "lot-275-06",
    "splm-hemopathies": "lot-275-09",
    "splm-splenectomie": "lot-275-10"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("splm-w-infarc", "275-04", "signes", "Infarctus splénique", "single", 6,
    "Drépanocytaire ou endocardite, douleur brutale de l’hypocondre gauche : diagnostic ?",
    ["Infarctus splénique"],
    ["Embolie", "Scanner injecté", "Hypodensité triangulaire"],
    "Ischémie d’organe",
    "Infarctus splénique : douleur brutale de l’hypocondre gauche, parfois fièvre et frottement ; terrain emboligène (endocardite, FA) ou drépanocytose, hémopathie. Scanner injecté : hypodensité triangulaire.",
    SFH, saisie=unique("+Infarctus splénique", "Colique néphrétique", "Pancréatite aiguë nécrosante", "Pneumopathie basale gauche à pneumocoque")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("splm-b-hep1", "275-03", "signes", "Splénomégalie et hypertension portale", "multiple", 4,
    "Splénomégalie : signes orientant vers une hépatopathie ?",
    ["Angiomes stellaires", "Circulation collatérale", "Foie dur à bord tranchant", "Ongles blancs"],
    ["Cirrhose", "Portale"],
    "Sémiologie",
    "Une splénomégalie avec signes d’hépatopathie évoque une hypertension portale (cirrhose surtout) : foie dur à bord inférieur tranchant, circulation veineuse collatérale, ascite, hémorragie digestive sur varices ; signes d’insuffisance hépatocellulaire : angiomes stellaires, érythrose palmaire, ongles blancs, ictère.",
    SFH, saisie=multiple("+Angiomes stellaires", "+Circulation collatérale", "+Foie dur à bord tranchant", "+Ongles blancs", "Adénopathies axillaires", "Purpura vasculaire")))
C(Carte("splm-b-hep2", "275-03", "complications", "Complication de l’hypertension portale", "single", 4,
    "Splénomégalie sur cirrhose : complication hémorragique ?",
    ["Rupture de varices"],
    ["Œsophage", "Endoscopie"],
    "Complication",
    "L’hypertension portale expose à l’hémorragie digestive par rupture de varices œsophagiennes ou gastriques ; dépistage endoscopique.",
    SFH, saisie=unique("+Rupture de varices", "Ulcère duodénal", "Angiodysplasie colique", "Diverticulose")))
C(Carte("splm-b-inf2", "275-04", "imagerie", "Scanner de l’infarctus splénique", "single", 5,
    "Infarctus splénique : aspect au scanner ?",
    ["Triangle hypodense non rehaussé"],
    ["Base périphérique", "Injection"],
    "Imagerie",
    "Au scanner injecté : zone triangulaire hypodense à base périphérique, non rehaussée.",
    SFH, saisie=unique("+Triangle hypodense non rehaussé", "Masse hyperdense calcifiée", "Collection gazeuse", "Hyperdensité spontanée diffuse")))
C(Carte("splm-b-inf3", "275-04", "etiologies", "Causes d’infarctus splénique", "multiple", 4,
    "Causes d’infarctus splénique ?",
    ["Endocardite", "Fibrillation atriale", "Leucémie myéloïde chronique", "Drépanocytose"],
    ["Embolie", "Splénomégalie"],
    "Causes",
    "Causes : embolies (FA, endocardite), splénomégalie volumineuse (LMC, myélofibrose), drépanocytose, thrombophilie.",
    SFH, saisie=multiple("+Endocardite", "+Fibrillation atriale", "+Leucémie myéloïde chronique", "+Drépanocytose", "Hépatite A", "Asthme")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("splm-m-hem1", "275-09", "etiologies", "Splénomégalie et hémopathies", "match", 5,
    "Associer hémopathie et splénomégalie",
    ["Associer"],
    ["Rate", "Frottis"],
    "Hémopathies",
    "Leucémie myéloïde chronique : splénomégalie souvent énorme, hyperleucocytose avec myélémie ; myélofibrose primitive : splénomégalie volumineuse, dacryocytes ; lymphome de la zone marginale splénique : lymphocytes villeux ; leucémie lymphoïde chronique : hyperlymphocytose. Le myélome ne donne habituellement pas de splénomégalie.",
    SFH, saisie=appariement(("LMC", "Myélémie"), ("Myélofibrose", "Dacryocytes"), ("Zone marginale splénique", "Lymphocytes villeux"), ("LLC", "Hyperlymphocytose"))))

# --- couverture 2026-12 (vague 16) ---
C(Carte("splm-r-cli1", "275-02", "signes", "Palper la rate", "multiple", 4,
    "Splénomégalie : technique de palpation ?",
    ["Décubitus dorsal puis latéral droit", "De la fosse iliaque gauche vers l’hypochondre", "Mesure du débord costal"],
    ["Inspiration", "Rein"],
    "Examen",
    "Palpation en décubitus dorsal puis latéral droit, de la fosse iliaque gauche vers l’hypochondre gauche, en inspiration profonde ; masse de l’hypochondre gauche superficielle, mobile à la respiration, bord antérieur crénelé ; mesure du débord costal ; diagnostic différentiel : gros rein gauche (contact lombaire).",
    SFH, saisie=multiple("+Décubitus dorsal puis latéral droit", "+De la fosse iliaque gauche vers l’hypochondre", "+Mesure du débord costal", "Décubitus latéral gauche", "De l’hypochondre vers la fosse iliaque")))
C(Carte("splm-r-eti1", "275-08", "etiologies", "Causes de splénomégalie", "match", 4,
    "Associer contexte et cause de splénomégalie",
    ["Associer"],
    ["Endémie", "Hémolyse"],
    "Étiologies",
    "Infections (MNI, endocardite, typhoïde ; en pays d’endémie : paludisme, leishmaniose viscérale), hémopathies malignes, hypertension portale (cirrhose, thrombose porte ou sus-hépatique), hémolyse (anémie hémolytique auto-immune, sphérocytose), maladies de surcharge, maladies systémiques.",
    SFH, saisie=appariement(("Fièvre au retour de zone d’endémie", "Paludisme"), ("Cirrhose", "Hypertension portale"), ("Coombs positif", "Anémie hémolytique auto-immune"), ("Pancytopénie au retour du bassin méditerranéen", "Leishmaniose viscérale"))))
C(Carte("splm-r-def1", "275-01", "seuils", "Définition de la splénomégalie", "single", 4,
    "Flèche splénique définissant une splénomégalie en imagerie ?",
    ["> 13 cm"],
    ["Échographie", "Longiligne"],
    "Définition",
    "Cliniquement, toute rate palpable est suspecte, mais une rate perçue à la pointe peut être normale (sujet longiligne) ; en imagerie, splénomégalie si flèche splénique supérieure à 13 cm environ.",
    SFH, saisie=unique("+> 13 cm", "> 5 cm", "> 25 cm", "> 8 cm")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("splm-l-pro1", "275-10", "prises-en-charge", "Avant splénectomie", "multiple", 3,
    "Asplénie programmée : vaccins et antibiotique ?",
    ["Vaccination antipneumococcique", "Vaccination antiméningococcique", "Antibioprophylaxie par pénicilline V"],
    ["Rate", "Encapsulés"],
    "Mesures",
    "L’asplénie expose aux infections fulminantes à germes encapsulés (pneumocoque, méningocoque, Haemophilus) et au paludisme grave. Avant splénectomie programmée (au moins 2 semaines) : vaccins pneumococcique (conjugué à valence étendue selon le calendrier en vigueur), méningococciques ACWY et B, Haemophilus b, grippe annuelle ; antibioprophylaxie par pénicilline V pendant au moins 2 ans chez l’adulte ; éducation et carte.",
    HCSP, saisie=multiple("+Vaccination antipneumococcique", "+Vaccination antiméningococcique", "+Antibioprophylaxie par pénicilline V", "Vaccin BCG", "Anticoagulation préventive au long cours")))
C(Carte("splm-l-pro2", "275-10", "prises-en-charge", "Antibioprophylaxie après splénectomie", "unique", 3,
    "Adulte splénectomisé : durée minimale de pénicilline V ?",
    ["2 ans"],
    ["Rate", "Encapsulés"],
    "Durée",
    "Antibioprophylaxie par pénicilline V pendant au moins 2 ans chez l’adulte (au moins 5 ans chez l’enfant), associée aux vaccinations et à l’éducation : toute fièvre est une urgence.",
    SFH, saisie=unique("+2 ans", "7 jours", "1 mois", "10 ans")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("splm-a-tdm1", "275-07", "imagerie", "Splénomégalie au scanner", "truefalse", 3,
    "Splénomégalie au scanner : vrai ou faux ?",
    ["Évaluer"],
    ["Rate", "Flèche"],
    "Imagerie",
    "Au scanner abdominal, une rate qui mesure plus de 13 cm de flèche est une splénomégalie ; une rate qui descend sous le pôle inférieur du rein gauche ou dépasse la ligne médiane est volumineuse. On recherche des infarctus (zones hypodenses triangulaires), et on vérifie la perméabilité de la veine porte.",
    SFH, saisie=vrai_faux("V Flèche supérieure à 13 cm | Flèche supérieure à 30 cm", "V Infarctus hypodenses triangulaires | Infarctus hyperdenses arrondis", "V Vérifier la perméabilité porte | Veine porte sans intérêt")))
C(Carte("splm-a-tdm2", "275-07", "imagerie", "Infarctus splénique", "unique", 3,
    "Scanner : zone hypodense triangulaire à base capsulaire dans la rate ?",
    ["Infarctus splénique"],
    ["Ischémie", "Rate"],
    "Imagerie",
    "L’infarctus splénique apparaît comme une zone hypodense triangulaire à base capsulaire, non rehaussée ; il complique les grosses splénomégalies (myélofibrose, LMC) ou les embolies.",
    SFH, saisie=unique("+Infarctus splénique", "Kyste hydatique", "Abcès splénique", "Rate accessoire")))
C(Carte("splm-a-exa1", "275-06", "imagerie", "Bilan d’une splénomégalie", "multiple", 3,
    "Splénomégalie : apports de l’échographie-doppler abdominale ?",
    ["Mesure de la rate", "Thrombose porte", "Dysmorphie hépatique"],
    ["Hypertension portale", "Doppler"],
    "Examens",
    "Échographie-doppler : mesure la splénomégalie, recherche des lésions focales, une dysmorphie hépatique et des signes d’hypertension portale (thrombose porte, voies de dérivation). Puis selon l’orientation : NFS, frottis, scanner, myélogramme ; splénectomie diagnostique en dernier recours.",
    SFH, saisie=multiple("+Mesure de la rate", "+Thrombose porte", "+Dysmorphie hépatique", "Caryotype médullaire", "Électrophorèse des protéines")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("splm-w2-inf1", "275-04", "signes", "Infarctus splénique", "truefalse", 3,
    "Infarctus splénique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rate", "Hypochondre"],
    "Urgence",
    "Infarctus splénique : douleur brutale de l’hypochondre gauche irradiant à l’épaule gauche, fièvre, épanchement pleural gauche réactionnel ; sur splénomégalie volumineuse (hémopathie) ou embolie (endocardite, FA). Scanner : zone triangulaire hypodense à base périphérique. Complications (abcès, rupture) qui impose une prise en charge urgente.",
    SFH, saisie=vrai_faux("V Zone triangulaire à base périphérique | Zone ronde centrale hyperdense", "V Irradiation à l’épaule gauche | Irradiation à l’épaule droite", "V Rechercher une endocardite | Embolie exclue d’emblée")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("splm-x2-def1", "275-01", "signes", "Définition clinique de la splénomégalie", "truefalse", 2,
    "Splénomégalie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rate", "Palpation"],
    "Palpation",
    "Splénomégalie : rate palpable (normalement non palpable) ou > 13 cm en échographie. Une rate perçue à la pointe en inspiration profonde chez un sujet longiligne peut être normale. Mat à la percussion, mobile à l’inspiration, bord crénelé.",
    SFH, saisie=vrai_faux("V Rate normalement non palpable | Rate normalement palpable", "V Pointe palpable possible chez le longiligne | Pointe palpable : pathologique chez le longiligne", "V Mobile à l’inspiration | Fixe à l’inspiration")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("splm-c3-htp1", "275-03", "signes", "Splénomégalie et hépatopathie", "multiple", 2,
    "Splénomégalie : signes associés évocateurs d’hypertension portale ?",
    ["Circulation veineuse collatérale", "Ascite", "Angiomes stellaires"],
    ["Rate", "Foie"],
    "Signes",
    "Une splénomégalie avec signes d’hépatopathie évoque une hypertension portale (cirrhose surtout) : circulation veineuse collatérale abdominale, ascite ; signes d’insuffisance hépatocellulaire (angiomes stellaires, érythrose palmaire, ictère, astérixis) ; l’hypertension portale expose à l’hémorragie digestive par rupture de varices œsophagiennes : dépistage endoscopique.",
    SFH, saisie=multiple("+Circulation veineuse collatérale", "+Ascite", "+Angiomes stellaires", "Adénopathies sus-claviculaires", "Purpura vasculaire")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("splm-h3-bio1", "275-05", "biologie", "Splénomégalie : bilan biologique", "multiple", 2,
    "Splénomégalie : examens biologiques de première intention ?",
    ["Hémogramme avec réticulocytes", "Frottis sanguin", "Électrophorèse des protéines sériques"],
    ["Rate", "Sang"],
    "Bilan",
    "Splénomégalie : hémogramme avec réticulocytes (cytopénie d’hypersplénisme, hyperlymphocytose), frottis sanguin, frottis-goutte épaisse si retour de zone d’endémie, bilan hépatique, bilan d’hémolyse (bilirubine libre, LDH, haptoglobine), électrophorèse des protéines sériques, CRP.",
    SFH, saisie=multiple("+Hémogramme avec réticulocytes", "+Frottis sanguin", "+Électrophorèse des protéines sériques", "Dosage de la troponine", "Lipasémie")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("splm-i3-hep1", "275-03", "signes", "Hépatopathie : signes cliniques", "multiple", 2,
    "Splénomégalie : signes évoquant une hépatopathie ?",
    ["Foie dur à bord inférieur tranchant", "Angiomes stellaires", "Astérixis"],
    ["Cirrhose", "Rate"],
    "Hépatopathie",
    "Signes d’hépatopathie : foie dur à bord inférieur tranchant (cirrhose surtout), signes d’insuffisance hépatocellulaire (angiomes stellaires, érythrose palmaire, ictère, astérixis), signes d’hypertension portale (ascite, circulation collatérale) ; l’HTP expose à l’hémorragie digestive sur varices œsophagiennes : dépistage endoscopique.",
    SFH, saisie=multiple("+Foie dur à bord inférieur tranchant", "+Angiomes stellaires", "+Astérixis", "Adénopathies axillaires", "Purpura vasculaire")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("splm-n3-bio1", "275-05", "biologie", "Splénomégalie : biologie de 1re intention", "multiple", 2,
    "Grosse rate : premier bilan sanguin à demander ?",
    ["Hémogramme avec frottis", "Bilan d’hémolyse", "Électrophorèse des protéines sériques", "Bilan hépatique"],
    ["Rate", "Sang"],
    "Première intention",
    "Première intention devant une splénomégalie : hémogramme avec frottis (cytopénie d’hypersplénisme, hyperlymphocytose, myélémie, blastes), réticulocytes, bilan d’hémolyse (bilirubine libre, LDH, haptoglobine), bilan hépatique, CRP, électrophorèse des protéines sériques, frottis-goutte épaisse si retour de zone d’endémie palustre, sérologies selon le contexte.",
    SFH, saisie=multiple("+Hémogramme avec frottis", "+Bilan d’hémolyse", "+Électrophorèse des protéines sériques", "+Bilan hépatique", "Myélogramme d’emblée", "Ponction splénique")))
C(Carte("splm-n3-hep1", "275-03", "signes", "Splénomégalie et hépatopathie", "multiple", 2,
    "Splénomégalie : signes évocateurs d’hépatopathie associée ?",
    ["Angiomes stellaires", "Érythrose palmaire", "Circulation veineuse collatérale abdominale", "Ascite"],
    ["Foie", "Rate"],
    "Hépatopathie",
    "Une splénomégalie avec signes d’hépatopathie évoque une hypertension portale (cirrhose surtout) : signes d’insuffisance hépatocellulaire (angiomes stellaires, érythrose palmaire, ictère, hippocratisme, astérixis) et d’hypertension portale (ascite, circulation veineuse collatérale) ; l’hypertension portale expose à l’hémorragie digestive par rupture de varices œsophagiennes : dépistage endoscopique.",
    SFH, saisie=multiple("+Angiomes stellaires", "+Érythrose palmaire", "+Circulation veineuse collatérale abdominale", "+Ascite", "Adénopathies cervicales", "Purpura vasculaire")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("splm-p3-ihc1", "275-03", "signes", "Hépatopathie : signes cutanés et unguéaux", "multiple", 2,
    "Insuffisance hépatocellulaire : signes cutanés et des ongles ?",
    ["Angiomes stellaires", "Érythrose palmaire", "Ongles blancs", "Hippocratisme digital"],
    ["Foie", "Peau"],
    "Signes",
    "Signes évocateurs d’hépatopathie chronique (cirrhose surtout) : signes d’insuffisance hépatocellulaire (angiomes stellaires, érythrose palmaire, ongles blancs, hippocratisme digital, ictère, gynécomastie) et d’hypertension portale (splénomégalie, circulation veineuse collatérale, ascite) ; l’hypertension portale expose à l’hémorragie digestive par rupture de varices œsophagiennes, d’où un dépistage endoscopique.",
    SFH, saisie=multiple("+Angiomes stellaires", "+Érythrose palmaire", "+Ongles blancs", "+Hippocratisme digital", "Vitiligo", "Psoriasis unguéal")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("splm-q3-htp1", "275-03", "mecanismes", "Splénomégalie et hépatopathie", "unique", 2,
    "Splénomégalie avec signes d’hépatopathie : mécanisme évoqué ?",
    ["Hypertension portale"],
    ["Rate", "Foie"],
    "Mécanisme",
    "Une splénomégalie avec signes d’hépatopathie (angiomes stellaires, érythrose palmaire, ictère, circulation veineuse collatérale, ascite) évoque une hypertension portale, cirrhose surtout ; l’hypertension portale expose à l’hémorragie digestive par rupture de varices œsophagiennes, d’où un dépistage endoscopique.",
    SFH, saisie=unique("+Hypertension portale", "Infiltration tumorale", "Hémolyse chronique", "Infection bactérienne")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-275-01", "275-02", "signes", "Splénomégalie", "unique", 4,
    "Quel examen confirme une rate augmentée en cas de doute à la palpation ?",
    ["Échographie"],
    ["Flèche > 13 cm", "Abdomen"],
    "Exploration",
    "L’échographie mesure la flèche splénique (normale < 12-13 cm).",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Échographie", "Ponction-biopsie", "Coloscopie", "Ponction splénique")))
C(Carte("v70-275-02", "275-08", "etiologies", "Splénomégalie", "unique", 4,
    "Splénomégalie de l’adolescent avec angine et adénopathies : quelle cause ?",
    ["Mononucléose infectieuse"],
    ["EBV", "Sports de contact à éviter"],
    "Étiologie",
    "Primo-infection à EBV ; risque de rupture splénique.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Mononucléose infectieuse", "Leishmaniose viscérale", "Maladie de Gaucher", "Thrombose porte")))
C(Carte("v70-275-03", "275-09", "etiologies", "Splénomégalie", "unique", 5,
    "Leucémie à tricholeucocytes : quelle anomalie de la formule est évocatrice ?",
    ["Monocytopénie"],
    ["Grosse rate", "Pancytopénie"],
    "Étiologie",
    "Leucémie à tricholeucocytes : pancytopénie, monocytopénie, mutation BRAF V600E.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Monocytopénie", "Myélémie", "Polyglobulie", "Hyperéosinophilie")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-275-04", "275-02", "signes", "Splénomégalie", "unique", 6,
    "Masse de l’hypochondre gauche : quel signe oriente vers le rein ?",
    ["Contact lombaire"],
    ["Palpation à deux mains", "Tympanisme possible"],
    "Sémiologie",
    "La rate, elle, est superficielle et crénelée.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Contact lombaire", "Bord crénelé", "Mobilité respiratoire", "Débord costal")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-275-05", "275-05", "biologie", "Ictère", "unique", 7,
    "Suspicion d’hémolyse auto-immune : quel test direct ?",
    ["Coombs"],
    ["Anticorps sur l’hématie", "Test à l’antiglobuline"],
    "Exploration",
    "IgG, complément ou les deux.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Coombs", "Kleihauer", "Guthrie", "Mantoux")))
C(Carte("v70-275-06", "275-05", "biologie", "Ictère", "unique", 7,
    "Hémolyse : que devient l’haptoglobine ?",
    ["Elle s’effondre"],
    ["Fixe l’hémoglobine libre", "LDH élevées"],
    "Biologie",
    "Haute dans l’inflammation.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Elle s’effondre", "Elle augmente", "Elle reste stable", "Elle s’oxyde")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-275-07", "275-04", "etiologies", "Splénomégalie", "unique", 7,
    "Rupture spontanée de rate : quelle infection y expose ?",
    ["Mononucléose infectieuse"],
    ["Sport de contact interdit un mois", "Deuxième à troisième semaine"],
    "Étiologie",
    "EBV.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Mononucléose infectieuse", "Varicelle", "Rougeole", "Infection à parvovirus B19")))
C(Carte("v70-275-08", "275-05", "biologie", "Splénomégalie", "unique", 7,
    "Rate géante, myélémie, globules rouges en larme : quel diagnostic ?",
    ["Myélofibrose primitive"],
    ["Dacryocytes", "JAK2, CALR"],
    "Biologie",
    "Biopsie ostéomédullaire.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Myélofibrose primitive", "Leucémie à tricholeucocytes", "Sphérocytose", "Paludisme")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-275-09", "275-10", "sante-publique", "Splénectomie", "unique", 7,
    "Patient sans rate et fièvre : que doit-il faire ?",
    ["Antibiotique immédiat et urgences"],
    ["Carte d’asplénique", "Amoxicilline à domicile"],
    "Santé publique",
    "Risque à vie.",
    ("HCSP · Vaccinations des personnes immunodéprimées ou aspléniques (2014)", "https://www.hcsp.fr"), saisie=unique("+Antibiotique immédiat et urgences", "Attendre 48 heures", "Paracétamol seul", "Vaccin le jour même")))
C(Carte("v71-275-01", "275-09", "maladies", "Rate et hémolyse", "unique", 5,
    "Anémie, ictère, grosse rate, lithiase pigmentaire familiale : quelle maladie du globule rouge ?",
    ["Sphérocytose héréditaire"],
    ["CCMH élevée", "Test EMA"],
    "Étiologie",
    "Hémolyse chronique par anomalie de membrane, transmission souvent dominante. Splénectomie réservée aux formes graves, si possible après 6 ans.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Sphérocytose héréditaire", "Thalassémie mineure", "Carence martiale", "Drépanocytose hétérozygote")))
C(Carte("v71-275-02", "275-08", "etiologies", "Splénomégalie et thrombose", "unique", 7,
    "Splénomégalie avec varices œsophagiennes, foie normal : quel obstacle chercher ?",
    ["Thrombose porte"],
    ["Doppler", "Cavernome"],
    "Étiologie",
    "Bloc préhépatique : thrombose porte ou splénique. Chercher syndrome myéloprolifératif (JAK2), thrombophilie, foyer infectieux.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Thrombose porte", "Thrombose rénale", "Embolie pulmonaire", "Sténose aortique")))
C(Carte("v71-275-03", "275-10", "germes", "Asplénie", "unique", 5,
    "Patient sans rate et septicémie foudroyante : quel germe redouter d’abord ?",
    ["Pneumocoque"],
    ["Bactérie encapsulée", "Risque à vie"],
    "Germe",
    "Pneumocoque, méningocoque et Haemophilus b sont des bactéries encapsulées. Le pneumocoque cause la majorité des infections fulminantes.",
    ("HCSP · Vaccinations des personnes immunodéprimées ou aspléniques (2014)", "https://www.hcsp.fr"), saisie=unique("+Pneumocoque", "Staphylocoque blanc", "Pseudomonas", "Entérocoque")))
C(Carte("v71-275-04", "275-10", "germes", "Morsure et asplénie", "unique", 8,
    "Morsure de chien chez un patient splénectomisé : quelle bactérie redouter ?",
    ["Capnocytophaga canimorsus"],
    ["Purpura fulminans", "Amoxicilline-acide clavulanique"],
    "Bactérie",
    "Ce bacille de la salive du chien donne un sepsis fulminant chez l’asplénique et le cirrhotique.",
    ("HCSP · Vaccinations des personnes immunodéprimées ou aspléniques (2014)", "https://www.hcsp.fr"), saisie=unique("+Capnocytophaga canimorsus", "Bartonella henselae", "Eikenella corrodens", "Clostridium tetani")))
C(Carte("v71-275-05", "275-08", "maladies", "Maladie de Gaucher", "unique", 8,
    "Splénomégalie, thrombopénie et douleurs osseuses, sans hémopathie : quelle maladie de surcharge ?",
    ["Maladie de Gaucher"],
    ["Glucocérébrosidase", "Traitement substitutif"],
    "Maladie",
    "Déficit en glucocérébrosidase. Dosage enzymatique sur sang, puis enzymothérapie substitutive.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Maladie de Gaucher", "Maladie de Fabry", "Mucoviscidose", "Glycogénose de type 1")))
C(Carte("v71-275-06", "275-01", "signes", "Palpation de la rate", "unique", 4,
    "Rate palpée : comment bouge-t-elle à l’inspiration ?",
    ["Elle descend"],
    ["Mobilité respiratoire", "Hypochondre gauche"],
    "Mobilité",
    "La rate suit le diaphragme : elle descend vers les doigts à l’inspiration profonde. Un rein reste presque immobile.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Elle descend", "Elle remonte", "Elle reste fixe", "Elle recule")))
C(Carte("v71-275-07", "275-01", "signes", "Palpation de la rate", "unique", 6,
    "Rate mal perçue sur le dos : quelle position essayer ?",
    ["Décubitus latéral droit"],
    ["Examen clinique", "Hypochondre gauche"],
    "Position",
    "Couché sur le côté droit, genoux fléchis, la rate bascule en avant et vers le bas.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Décubitus latéral droit", "Décubitus latéral gauche", "Décubitus ventral", "Position debout")))
C(Carte("v71-275-08", "275-01", "seuils", "Rate normale", "unique", 8,
    "Rate d’un adulte : quel poids normal ?",
    ["Environ 150 g"],
    ["Organe non palpable", "Imagerie"],
    "Poids",
    "Une rate normale pèse 100 à 200 g et mesure moins de 13 cm. Elle dépasse plusieurs kilos dans la myélofibrose.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Environ 150 g", "Environ 20 g", "Environ 600 g", "Environ 1,5 kg")))
C(Carte("v71-275-09", "275-01", "maladies", "Hypersplénisme", "unique", 5,
    "Grosse rate et cytopénies par séquestration : quel terme ?",
    ["Hypersplénisme"],
    ["Hypertension portale", "Moelle riche"],
    "Terme",
    "La rate retient plaquettes, leucocytes et hématies. Les cytopénies sont modérées et la moelle est normale.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Hypersplénisme", "Asplénie", "Hémolyse intravasculaire", "Myélophtisie")))
C(Carte("v71-275-10", "275-01", "signes", "Palper la rate", "unique", 5,
    "Masse de l’hypochondre gauche, bord crénelé : quel mouvement à l’inspiration ?",
    ["Elle descend"],
    ["Rate", "Contact diaphragmatique"],
    "Mouvement",
    "Mobile avec la respiration, mate et superficielle, elle s’oppose au gros rein, profond avec contact lombaire.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Elle descend", "Elle remonte", "Elle reste fixe", "Elle pivote vers le dos")))
C(Carte("v71-275-11", "275-01", "signes", "Palper la rate", "unique", 6,
    "Rate juste débordante : dans quelle position la palpation est-elle plus sensible ?",
    ["Décubitus latéral droit"],
    ["Hanche gauche fléchie", "Fin d’inspiration"],
    "Position",
    "La pesanteur amène la rate vers l’avant et sous la main de l’examinateur.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Décubitus latéral droit", "Décubitus latéral gauche", "Procubitus", "Assis penché")))
C(Carte("v71-275-12", "275-01", "biologie", "Séquestration", "unique", 5,
    "Rate énorme de cirrhose, plaquettes à 70 G/L : quel mécanisme ?",
    ["Hypersplénisme"],
    ["Séquestration", "Moelle riche"],
    "Mécanisme",
    "Les plaquettes sont piégées dans la rate. Une baisse sous 50 G/L fait chercher une autre cause.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Hypersplénisme", "Coagulation disséminée", "Carence vitaminique", "Aplasie")))
C(Carte("v71-275-13", "275-01", "imagerie", "Taille de la rate", "unique", 4,
    "À partir de quelle longueur parle-t-on de grosse rate en échographie ?",
    ["13 cm"],
    ["Grand axe", "Palpable sous les côtes"],
    "Longueur",
    "Une rate palpable est en principe augmentée de volume.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+13 cm", "8 cm", "10 cm", "20 cm")))
C(Carte("v71-275-14", "275-01", "mecanismes", "Rate normale", "unique", 5,
    "Combien pèse la rate d’un adulte en bonne santé ?",
    ["150 g environ"],
    ["Comme un petit poing", "Non palpable"],
    "Poids",
    "Le foie en pèse dix fois plus. Une rate de myélofibrose dépasse parfois 3 kg.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+150 g environ", "20 g environ", "700 g environ", "1,5 kg environ")))
C(Carte("v71-275-15", "275-04", "imagerie", "Une rate triangulaire", "unique", 3,
    "Douleur du flanc gauche, endocardite : quel aspect de la rate au scanner injecté ?",
    ["Triangle hypodense non rehaussé"],
    ["Base périphérique", "Embolie"],
    "Aspect",
    "Sa base est tournée vers la capsule.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Triangle hypodense non rehaussé", "Masse ronde calcifiée", "Collection avec niveau liquide", "Rate globalement hyperdense")))
C(Carte("v71-275-16", "275-04", "etiologies", "Un choc sans traumatisme", "unique", 3,
    "19 ans, angine récente, douleur de l’épaule gauche et collapsus : quelle infection en cause ?",
    ["Mononucléose infectieuse"],
    ["Hémopéritoine", "EBV"],
    "Infection",
    "Le sport de contact est arrêté un mois.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Mononucléose infectieuse", "Rubéole", "Infection à toxoplasme", "Angine à streptocoque")))
C(Carte("v71-275-17", "275-03", "complications", "La rate et l’œsophage", "unique", 1,
    "Grosse rate et étoiles vasculaires : quelle hémorragie craindre ?",
    ["Rupture de varices"],
    ["Endoscopie", "Bêtabloquant préventif"],
    "Complication",
    "L’endoscopie de dépistage guide la prévention.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Rupture de varices", "Hémothorax spontané", "Hématome musculaire", "Hémobilie")))
C(Carte("v71-275-18", "275-03", "mecanismes", "Le sang fait demi-tour", "unique", 1,
    "Circulation collatérale et grosse rate : quel mécanisme ?",
    ["Hypertension portale"],
    ["Flux inversé", "Cirrhose"],
    "Mécanisme",
    "La cirrhose en est la première cause en France.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Hypertension portale", "Hyperhémolyse chronique", "Infiltration tumorale", "Surcharge lysosomale")))
C(Carte("v71-275-19", "275-10", "complications", "La période la plus dangereuse", "unique", 2,
    "Pendant combien de temps le risque infectieux est-il maximal après splénectomie ?",
    ["2 ans"],
    ["Prophylaxie quotidienne", "Risque ensuite réduit, persistant"],
    "Durée",
    "Le risque persiste ensuite, à un niveau moindre.",
    ("HCSP · Vaccinations des personnes immunodéprimées ou aspléniques (2014)", "https://www.hcsp.fr"), saisie=unique("+2 ans", "2 semaines", "15 jours", "20 ans")))
C(Carte("v71-275-20", "275-10", "prises-en-charge", "La consigne de la carte", "unique", 1,
    "Quelle consigne écrite remettre à un patient sans rate en cas de frissons ?",
    ["Antibiotique immédiat et urgences"],
    ["Carte d’asplénique", "Comprimés gardés sur soi"],
    "Consigne",
    "Le sepsis peut tuer en quelques heures.",
    ("HCSP · Vaccinations des personnes immunodéprimées ou aspléniques (2014)", "https://www.hcsp.fr"), saisie=unique("+Antibiotique immédiat et urgences", "Paracétamol et repos au lit", "Hémocultures en ville sous trois jours", "Consultation sous 72 heures")))
C(Carte("v71-275-21", "275-10", "germes", "Une capsule redoutable", "unique", 1,
    "Quelle bactérie cause plus de la moitié des sepsis foudroyants sans rate ?",
    ["Pneumocoque"],
    ["Capsule polysaccharidique", "Vaccination répétée"],
    "Bactérie",
    "Vaccination et pénicilline orale visent d’abord cette bactérie.",
    ("HCSP · Vaccinations des personnes immunodéprimées ou aspléniques (2014)", "https://www.hcsp.fr"), saisie=unique("+Pneumocoque", "Méningocoque", "Escherichia coli", "Staphylocoque doré")))
C(Carte("v71-275-22", "275-10", "germes", "Dans la gueule du chien", "unique", 3,
    "Quel bacille de la salive du chien menace surtout aspléniques et alcooliques ?",
    ["Capnocytophaga canimorsus"],
    ["Sepsis et purpura", "Quelques jours après la morsure"],
    "Bacille",
    "Purpura, choc et gangrène des extrémités peuvent suivre une simple morsure.",
    ("HCSP · Vaccinations des personnes immunodéprimées ou aspléniques (2014)", "https://www.hcsp.fr"), saisie=unique("+Capnocytophaga canimorsus", "Pasteurella multocida", "Bartonella henselae", "Eikenella corrodens")))
C(Carte("v71-275-23", "275-02", "signes", "Deux mains pour un organe", "unique", 6,
    "Gros rein ou grosse rate : quel signe palpatoire oriente vers le rein ?",
    ["Contact lombaire"],
    ["Palpation bimanuelle", "Ballottement"],
    "Signe",
    "La rate, plus superficielle, ne le donne pas.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Contact lombaire", "Bord crénelé", "Matité jusqu’au thorax", "Mobilité oblique vers l’ombilic")))
C(Carte("v71-275-24", "275-08", "etiologies", "Barrage sans cirrhose", "unique", 7,
    "HTP avec foie sain chez un jeune adulte : quel obstacle chercher ?",
    ["Thrombose porte"],
    ["Cavernome", "Syndrome myéloprolifératif"],
    "Obstacle",
    "On cherche JAK2 et une thrombophilie.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Thrombose porte", "Thrombose cave inférieure", "Sténose artérielle hépatique", "Lithiase cholédocienne")))
C(Carte("v71-275-25", "275-05", "biologie", "Une protéine qui capte", "unique", 7,
    "Schizocytes et LDH élevées : que devient l’haptoglobine ?",
    ["Elle s’effondre"],
    ["Hémoglobine libre", "Bilirubine non conjuguée"],
    "Variation",
    "Une inflammation associée peut masquer cette baisse.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Elle s’effondre", "Elle double", "Elle reste fixe", "Elle triple")))
C(Carte("v71-275-26", "275-05", "maladies", "Une moelle qu’on n’aspire pas", "unique", 7,
    "Biopsie médullaire riche en réticuline, dacryocytes : quelle hémopathie ?",
    ["Myélofibrose primitive"],
    ["Splénomégalie", "Ponction blanche"],
    "Hémopathie",
    "JAK2, CALR ou MPL sont mutés dans neuf cas sur dix.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Myélofibrose primitive", "Leucémie à tricholeucocytes", "Maladie de Vaquez", "Myélome indolent")))
C(Carte("v71-275-27", "275-05", "biologie", "Des globules qui s’agglutinent", "unique", 7,
    "Anémie régénérative du lupus : quel test sur les hématies ?",
    ["Coombs"],
    ["IgG ou C3d", "Antiglobuline"],
    "Test",
    "Il doit précéder toute corticothérapie.",
    ("Société française d’hématologie · Référentiel, item 275 Splénomégalie", "https://sfh.hematologie.net"), saisie=unique("+Coombs", "Guthrie", "Kleihauer", "Schilling")))
