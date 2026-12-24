"""Item 91 · Déficit neurologique récent."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

CEN = ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr")
HAS = ("HAS · AVC : prise en charge précoce, 2009, et thrombectomie, 2018", "https://www.has-sante.fr")
FND = ("Stone et al. · Functional neurological disorder, Lancet Neurol 2020", "https://doi.org/10.1016/S1474-4422(20)30145-8")

LOT = Lot(items=[91], theme={91: "neuro"}, icone={91: "brain"}, etiquette={91: "Déficit neurologique"})
C = LOT.cartes.append

C(Carte("defn-focal", "91-01", "signes", "Focal ou diffus", "sort", 1,
    "Signe de déficit focal ou de trouble cérébral diffus ?",
    ["Focal : hémiparésie, aphasie, HLH ; diffus : confusion, trouble de vigilance"],
    ["Territoire", "Systématisé"],
    "Focal",
    "Un déficit neurologique focal traduit l’atteinte d’une région précise du système nerveux et se systématise (hémiparésie, aphasie, hémianopsie latérale homonyme, paralysie d’un nerf). Un trouble cérébral diffus se manifeste par une confusion, des troubles de la vigilance ou un coma, des crises généralisées, sans signe de localisation ; il oriente vers une cause métabolique, toxique, infectieuse ou une souffrance cérébrale globale.",
    CEN, saisie=tri("Déficit focal", "Trouble diffus", a=["Hémiparésie droite", "Aphasie", "Hémianopsie latérale homonyme"], b=["Confusion", "Somnolence", "Désorientation temporo-spatiale"])))
C(Carte("defn-non-neuro", "91-02", "etiologies", "Faux déficits", "multi", 2,
    "Causes non neurologiques d’un déficit récent d’un membre ?",
    ["Ischémie aiguë de membre, rupture tendineuse, arthrite, fracture, hypokaliémie"],
    ["Impotence fonctionnelle", "Douleur"],
    "Non neurologique",
    "Un déficit apparent peut être non neurologique : impotence fonctionnelle douloureuse (fracture, arthrite, rupture tendineuse comme la coiffe des rotateurs ou le tendon d’Achille), ischémie aiguë de membre (douleur, pâleur, froideur, abolition des pouls), causes métaboliques (paralysie hypokaliémique), faiblesse générale (anémie, déshydratation). Une hypoglycémie peut au contraire donner un authentique déficit focal.",
    CEN, saisie=multiple("+Ischémie aiguë de membre", "+Rupture de la coiffe des rotateurs", "+Arthrite aiguë", "+Fracture méconnue", "Migraine sans aura", "Vertige positionnel")))
C(Carte("defn-hypoglycemie", "91-02", "biologie", "Glycémie et déficit", "single", 1,
    "Premier examen devant tout déficit neurologique brutal ?",
    ["Glycémie capillaire"],
    ["Hypoglycémie", "Avant l’imagerie"],
    "Geste simple au lit",
    "Une hypoglycémie peut mimer un AVC avec déficit focal (hémiparésie) : la glycémie capillaire est réalisée immédiatement devant tout déficit neurologique brutal, avant l’imagerie, et une hypoglycémie est corrigée sans délai.",
    HAS, saisie=unique("+Glycémie capillaire", "Ionogramme sanguin", "EEG", "Ponction lombaire")))
C(Carte("defn-fonctionnel", "91-03", "signes", "Déficit fonctionnel", "multi", 3,
    "Arguments positifs pour un déficit moteur fonctionnel ?",
    ["Signe de Hoover, inconstance, lâchage brusque, non systématisé, examen neurologique normal"],
    ["Diagnostic positif", "Pas d’exclusion seule"],
    "Signes positifs",
    "Le trouble neurologique fonctionnel (ex-conversion) se diagnostique sur des signes positifs : signe de Hoover (extension de la hanche déficitaire présente lors de la flexion contre résistance de la hanche controlatérale), inconstance entre examen et observation, lâchage brusque (« give-way »), déficit ne respectant pas une systématisation anatomique, épreuve de Barré sans pronation, réflexes normaux sans signe de Babinski. Il coexiste parfois avec une maladie neurologique et n’est pas une simulation.",
    FND, saisie=multiple("+Signe de Hoover", "+Lâchage brusque à l’effort", "+Inconstance entre deux examens", "+Absence de signe de Babinski", "Abolition des réflexes", "Amyotrophie")))
C(Carte("defn-central-periph", "91-04", "signes", "Central ou périphérique", "sort", 1,
    "Argument pour un déficit central ou périphérique ?",
    ["Central : ROT vifs, Babinski ; périphérique : ROT abolis, amyotrophie, fasciculations"],
    ["Phase aiguë", "Choc spinal"],
    "Pyramidal",
    "Atteinte centrale (motoneurone supérieur, syndrome pyramidal) : réflexes vifs, diffusés, signe de Babinski, spasticité (secondaire), déficit systématisé (hémicorps, paraplégie), pas d’amyotrophie précoce. Atteinte périphérique : réflexes diminués ou abolis, amyotrophie, fasciculations, hypotonie, déficit dans un territoire tronculaire, radiculaire ou longueur-dépendant. À la phase aiguë d’une lésion centrale massive (choc spinal), les réflexes peuvent être abolis.",
    CEN, saisie=tri("Central", "Périphérique", a=["Réflexes vifs et diffusés", "Signe de Babinski", "Hémiparésie face comprise"], b=["Réflexes abolis", "Fasciculations", "Amyotrophie"])))
C(Carte("defn-topographie", "91-05", "signes", "Localisation lésionnelle", "match", 2,
    "Associe chaque tableau à la localisation de la lésion.",
    ["Proportionnelle : capsule ; alterne : tronc ; niveau sensitif : moelle"],
    ["Démarche topographique", "Face"],
    "Topographie",
    "Hémiplégie proportionnelle (face, membre supérieur et inférieur également touchés) : capsule interne. Hémiplégie à prédominance brachio-faciale avec aphasie : cortex sylvien. Syndrome alterne (atteinte d’un nerf crânien d’un côté, hémiplégie controlatérale) : tronc cérébral. Paraplégie avec niveau sensitif et troubles sphinctériens : moelle. Déficit d’un territoire radiculaire avec douleur : racine. Déficit distal symétrique avec aréflexie : polyneuropathie.",
    CEN, saisie=appariement(("Hémiplégie proportionnelle pure", "Capsule interne"), ("Paralysie faciale gauche et hémiplégie droite", "Tronc cérébral"), ("Paraplégie avec niveau sensitif", "Moelle"), ("Hémiparésie brachio-faciale avec aphasie", "Cortex"))))
C(Carte("defn-demarche", "91-05", "methodologie", "Démarche diagnostique", "order", 2,
    "Ordonne la démarche devant un déficit neurologique récent.",
    ["Confirmer, syndrome, topographie, mode d’installation, étiologie"],
    ["Brutal : vasculaire", "Progressif : tumoral"],
    "Démarche",
    "Démarche : confirmer le caractère neurologique du déficit, identifier le syndrome (moteur, sensitif, cérébelleux, visuel), localiser la lésion (central ou périphérique, puis niveau précis), analyser le mode d’installation (brutal en secondes : vasculaire ; en heures ou jours : inflammatoire, infectieux ; en semaines : tumoral ou dégénératif ; transitoire et récidivant) et le terrain, puis rechercher l’étiologie par les examens adaptés.",
    CEN, saisie=ordre("Confirmer le déficit neurologique", "Identifier le syndrome", "Localiser la lésion", "Analyser le mode d’installation", "Rechercher la cause")))
C(Carte("defn-installation", "91-05", "etiologies", "Mode d’installation", "match", 2,
    "Associe chaque mode d’installation à la cause la plus probable.",
    ["Brutal : vasculaire ; heures-jours : inflammatoire ; semaines : tumoral"],
    ["Profil temporel", "Fièvre"],
    "Temps",
    "Installation brutale, maximale d’emblée : vasculaire (AVC). Installation en heures ou jours : inflammatoire (poussée de SEP, Guillain-Barré), infectieuse (abcès, encéphalite). Installation progressive sur semaines ou mois : tumorale, dégénérative ou compressive lente. Déficit transitoire : AIT, migraine avec aura, crise épileptique, hypoglycémie.",
    CEN, saisie=appariement(("Installation en quelques secondes", "AVC"), ("Aggravation sur quelques jours", "Poussée de sclérose en plaques"), ("Aggravation sur trois mois", "Tumeur cérébrale"), ("Épisode de 10 minutes résolutif", "Accident ischémique transitoire"))))
C(Carte("defn-imagerie", "91-06", "imagerie", "Imagerie en urgence", "match", 2,
    "Associe chaque situation à l’imagerie à réaliser en urgence.",
    ["Déficit central brutal : IRM cérébrale ; paraplégie : IRM médullaire"],
    ["Scanner si IRM indisponible", "ENMG pour le périphérique"],
    "Imagerie",
    "Déficit central brutal : IRM cérébrale en urgence (diffusion, FLAIR, T2*, angiographie), ou scanner cérébral sans injection avec angioscanner si l’IRM n’est pas accessible sans délai. Paraplégie ou déficit médullaire : IRM médullaire en urgence (compression). Déficit périphérique : électroneuromyogramme plutôt qu’imagerie, IRM rachidienne en cas de syndrome radiculaire déficitaire ou de queue de cheval.",
    HAS, saisie=appariement(("Hémiparésie brutale depuis 1 heure", "IRM cérébrale"), ("Paraplégie avec niveau sensitif", "IRM médullaire"), ("Syndrome de la queue de cheval", "IRM lombaire"), ("Déficit distal symétrique des quatre membres", "Électroneuromyogramme"))))
C(Carte("defn-causes-centrales", "91-07", "etiologies", "Causes centrales", "multi", 1,
    "Causes de déficit neurologique récent central ?",
    ["AVC, tumeur, SEP, abcès, hématome sous-dural, thrombose veineuse, compression médullaire"],
    ["Encéphale ou moelle", "Vasculaire en premier"],
    "Central",
    "Causes centrales : AVC ischémique (le plus fréquent) ou hémorragique, thrombose veineuse cérébrale, hématome sous-dural, tumeur cérébrale (primitive ou métastase), poussée de sclérose en plaques, abcès cérébral, encéphalite, compression médullaire (métastase, épidurite), myélite, déficit post-critique (paralysie de Todd).",
    CEN, saisie=multiple("+AVC ischémique", "+Hématome sous-dural", "+Poussée de sclérose en plaques", "+Compression médullaire", "Syndrome de Guillain-Barré", "Myasthénie")))
C(Carte("defn-causes-periph", "91-08", "etiologies", "Causes périphériques", "multi", 2,
    "Causes de déficit neurologique récent périphérique ?",
    ["Guillain-Barré, compression tronculaire, hernie discale, queue de cheval, mononévrite multiple"],
    ["Système nerveux périphérique", "Vascularite"],
    "Périphérique",
    "Causes périphériques : polyradiculonévrite aiguë (Guillain-Barré), radiculopathie par hernie discale, syndrome de la queue de cheval, plexopathie (traumatique, néoplasique, névralgie amyotrophique), mononeuropathie compressive (nerf radial, fibulaire commun), mononévrite multiple (vascularite, diabète), paralysie faciale périphérique.",
    CEN, saisie=multiple("+Syndrome de Guillain-Barré", "+Hernie discale déficitaire", "+Paralysie du nerf fibulaire commun", "+Mononévrite multiple", "Lacune capsulaire", "Hématome sous-dural")))
C(Carte("defn-gbs", "91-08", "maladies", "Syndrome de Guillain-Barré", "single", 2,
    "Déficit ascendant symétrique, aréflexie, après une diarrhée : diagnostic ?",
    ["Syndrome de Guillain-Barré"],
    ["Dissociation albumino-cytologique", "Capacité vitale"],
    "Ascendant",
    "Le syndrome de Guillain-Barré associe, quelques jours à semaines après une infection (Campylobacter jejuni, virus), un déficit moteur ascendant, bilatéral et symétrique, une aréflexie, des paresthésies distales, parfois une atteinte faciale, respiratoire et dysautonomique. Ponction lombaire : dissociation albumino-cytologique. ENMG : démyélinisation. Surveillance de la capacité vitale et de la déglutition ; immunoglobulines IV ou échanges plasmatiques.",
    CEN, saisie=unique("+Syndrome de Guillain-Barré", "Myasthénie", "Compression médullaire", "Myopathie inflammatoire")))
C(Carte("defn-jonction-muscle", "91-09", "signes", "Jonction ou muscle", "sort", 2,
    "Argument pour une atteinte de la jonction neuromusculaire ou du muscle ?",
    ["Jonction : fatigabilité, ptosis, diplopie ; muscle : proximal, CK élevées, myalgies"],
    ["Pas de trouble sensitif", "Réflexes conservés"],
    "Sans sensibilité",
    "Dans les deux cas, déficit moteur pur sans trouble sensitif, réflexes longtemps conservés. Jonction neuromusculaire (myasthénie) : fatigabilité à l’effort, fluctuations, atteinte oculaire (ptosis, diplopie), bulbaire (dysphagie, dysphonie), améliorée au repos. Muscle (myopathie) : déficit proximal et symétrique des ceintures, myalgies, CK élevées en cas de myosite ou de rhabdomyolyse.",
    CEN, saisie=tri("Jonction neuromusculaire", "Muscle", a=["Ptosis fluctuant", "Diplopie à la fatigue", "Aggravation en fin de journée"], b=["CK très élevées", "Myalgies", "Déficit proximal permanent"])))
C(Carte("defn-myasthenie-crise", "91-09", "complications", "Crise myasthénique", "multi", 3,
    "Signes de gravité d’une myasthénie ?",
    ["Troubles de déglutition, dyspnée, toux inefficace, chute de la capacité vitale"],
    ["Réanimation", "Médicaments contre-indiqués"],
    "Bulbaire",
    "Signes de gravité : troubles de déglutition (fausses routes), voix nasonnée, dyspnée, toux inefficace, encombrement, baisse de la capacité vitale. La crise myasthénique impose une hospitalisation en réanimation, des immunoglobulines IV ou des échanges plasmatiques. Rechercher un facteur déclenchant (infection, médicaments contre-indiqués comme les aminosides, les fluoroquinolones, les bêtabloquants).",
    CEN, saisie=multiple("+Troubles de déglutition", "+Dyspnée", "+Toux inefficace", "+Baisse de la capacité vitale", "Ptosis isolé", "Diplopie isolée")))
C(Carte("defn-bio", "91-10", "biologie", "Examens non radiologiques", "match", 2,
    "Associe chaque examen à la situation où il est prioritaire.",
    ["Glycémie : tout déficit ; PL : Guillain-Barré ; ENMG : périphérique ; CK : muscle"],
    ["Hiérarchiser", "ECG et Holter"],
    "Examen",
    "Hiérarchie : glycémie capillaire immédiate devant tout déficit ; ionogramme (kaliémie, natrémie, calcémie), NFS, hémostase, ECG en urgence pour un AVC ; ponction lombaire (Guillain-Barré, méningo-encéphalite, SEP) ; électroneuromyogramme (neuropathie, myasthénie, myopathie) ; CK (muscle) ; anticorps anti-récepteur de l’acétylcholine (myasthénie) ; EEG (crise, déficit post-critique) ; Holter ECG et échographie cardiaque (bilan étiologique d’un infarctus cérébral).",
    CEN, saisie=appariement(("Tout déficit brutal", "Glycémie capillaire"), ("Suspicion de Guillain-Barré", "Ponction lombaire"), ("Suspicion de myosite", "CK"), ("Suspicion de myasthénie", "Anticorps anti-récepteur de l’acétylcholine"))))
C(Carte("defn-urgence", "91-11", "prises-en-charge", "Urgences et AVC", "multi", 1,
    "Conduite devant une hémiparésie brutale apparue il y a 1 heure ?",
    ["Appel du 15, glycémie, IRM en urgence, thrombolyse ou thrombectomie selon délai"],
    ["Alerte thrombolyse", "Unité neurovasculaire"],
    "Temps",
    "Un déficit neurologique brutal est un AVC jusqu’à preuve du contraire : appel du 15, filière neurovasculaire (alerte thrombolyse), heure de début précise (ou dernière fois vu normal), glycémie capillaire, IRM ou scanner cérébral en urgence. Thrombolyse IV jusqu’à 4 h 30 après le début ; thrombectomie mécanique en cas d’occlusion proximale jusqu’à 6 h, voire 24 h selon l’imagerie. Hospitalisation en unité neurovasculaire.",
    HAS, saisie=multiple("+Appel du 15", "+Heure de début des symptômes", "+Imagerie cérébrale en urgence", "+Glycémie capillaire", "Aspirine avant l’imagerie", "Baisse de la pression artérielle")))
C(Carte("defn-urgences-autres", "91-11", "prises-en-charge", "Autres urgences", "match", 2,
    "Associe chaque urgence neurologique à son geste prioritaire.",
    ["Compression médullaire : IRM et chirurgie ; Guillain-Barré : capacité vitale ; hypoglycémie : resucrage"],
    ["Pronostic fonctionnel", "Pronostic vital"],
    "Urgence",
    "Compression médullaire ou queue de cheval : IRM en urgence et avis neurochirurgical (décompression). Guillain-Barré : surveillance de la capacité vitale, de la déglutition et de la dysautonomie, hospitalisation en unité de soins continus. Crise myasthénique : réanimation. Hypoglycémie : resucrage immédiat. AVC : alerte thrombolyse.",
    CEN, saisie=appariement(("Paraplégie avec rétention urinaire", "IRM et décompression chirurgicale"), ("Guillain-Barré en aggravation", "Surveillance de la capacité vitale"), ("Hémiparésie et glycémie à 0,3 g/L", "Resucrage immédiat"), ("Aphasie brutale depuis 2 heures", "Alerte thrombolyse"))))
C(Carte("defn-transitoire", "91-12", "etiologies", "Déficits transitoires", "match", 2,
    "Associe chaque déficit transitoire à sa cause.",
    ["AIT : négatif brutal ; aura : positif avec marche ; Todd : après une crise"],
    ["Signes positifs ou négatifs", "Durée"],
    "Transitoire",
    "Déficits transitoires : AIT (symptômes négatifs, brutaux, maximaux d’emblée, régressifs en moins d’une heure, sans lésion en IRM), aura migraineuse (symptômes positifs, scintillements ou paresthésies, s’étendant progressivement en quelques minutes, suivis de céphalées), paralysie de Todd (déficit post-critique après une crise focale), hypoglycémie, sclérose en plaques (phénomène d’Uhthoff), compression nerveuse transitoire.",
    CEN, saisie=appariement(("Faiblesse brutale du bras, 15 minutes", "Accident ischémique transitoire"), ("Paresthésies s’étendant de la main au visage en 20 minutes", "Aura migraineuse"), ("Déficit après une crise convulsive", "Paralysie de Todd"), ("Déficit chez un diabétique sous insuline", "Hypoglycémie"))))
C(Carte("defn-ait-aura", "91-12", "signes", "AIT ou aura migraineuse", "sort", 2,
    "Argument pour un AIT ou pour une aura migraineuse ?",
    ["AIT : négatif, brutal ; aura : positif, marche migraineuse, céphalée"],
    ["Âge", "Antécédents"],
    "Marche",
    "AIT : début brutal, symptômes négatifs (perte de force, de sensibilité, de vision), maximaux d’emblée, sujet âgé à risque vasculaire. Aura migraineuse : symptômes positifs (scintillements, scotome scintillant, fourmillements), extension progressive (marche migraineuse) sur 5 à 30 minutes, succession des symptômes, céphalée secondaire, sujet jeune avec antécédents similaires.",
    CEN, saisie=tri("AIT", "Aura migraineuse", a=["Symptômes négatifs", "Début brutal maximal d’emblée", "Terrain vasculaire"], b=["Scotome scintillant", "Extension progressive", "Céphalée secondaire"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "defn-imagerie": "edn-091-06-v58",
    "defn-causes-centrales": "edn-091-07-v58",
    "defn-focal": "lot-091-01",
    "defn-non-neuro": "lot-091-02",
    "defn-fonctionnel": "lot-091-03",
    "defn-central-periph": "lot-091-04",
    "defn-topographie": "lot-091-05",
    "defn-causes-periph": "lot-091-08",
    "defn-jonction-muscle": "lot-091-09",
    "defn-bio": "lot-091-10",
    "defn-urgence": "lot-091-11",
    "defn-transitoire": "lot-091-12"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("defn-v-periph", "091-04", "signes", "Déficit central ou périphérique", "single", 6,
    "Déficit moteur avec réflexes abolis, amyotrophie, fasciculations ?",
    ["Atteinte périphérique"],
    ["Motoneurone", "Nerf", "Muscle fondu"],
    "Pas de Babinski",
    "Déficit central : ROT vifs, signe de Babinski, hypertonie spastique (tardive), topographie hémicorporelle. Déficit périphérique : ROT abolis, amyotrophie, fasciculations, hypotonie, topographie radiculaire, tronculaire ou polyneuropathique.",
    CEN, saisie=unique("+Atteinte périphérique", "Atteinte centrale", "Trouble fonctionnel", "Atteinte cérébelleuse")))
C(Carte("defn-v-moelle", "091-06", "imagerie", "Imagerie d’une paraplégie aiguë", "single", 6,
    "Paraplégie aiguë avec niveau sensitif. Examen urgent ?",
    ["IRM médullaire"],
    ["Compression", "Rachis", "Moelle"],
    "Urgence neurochirurgicale",
    "Imagerie en urgence : déficit central brutal (IRM cérébrale, sinon scanner) ; paraplégie ou tétraplégie avec niveau sensitif (IRM médullaire : compression, myélite, hématome) ; déficit périphérique (ENMG, imagerie selon la topographie).",
    CEN, saisie=unique("+IRM médullaire", "IRM cérébrale", "Électromyogramme", "Ponction lombaire")))
C(Carte("defn-v-glyc", "091-10", "biologie", "Examens non radiologiques d’un déficit", "single", 5,
    "Déficit neurologique brutal : examen biologique immédiat ?",
    ["Glycémie capillaire"],
    ["Au doigt", "Hypo", "Mimique d’AVC"],
    "Avant l’imagerie",
    "Hiérarchie : glycémie capillaire devant tout déficit (hypoglycémie), puis selon la situation : ECG, hémostase, ponction lombaire (Guillain-Barré, méningite), ENMG (atteinte périphérique), EEG (crise, déficit postcritique).",
    HAS, saisie=unique("+Glycémie capillaire", "Ionogramme sanguin complet", "CRP", "Dosage de la troponine")))
C(Carte("defn-v-central", "091-07", "etiologies", "Causes de déficit central récent", "truefalse", 6,
    "Causes de déficit neurologique central récent : vrai ou faux ?",
    ["AVC, tumeur, SEP, hématome, abcès"],
    ["Vaisseau", "Masse", "Démyélinisation"],
    "Pas que l’AVC",
    "Causes de déficit central récent : AVC (ischémique, hémorragique), tumeur, sclérose en plaques, abcès, hématome sous-dural, thrombose veineuse cérébrale, compression médullaire, déficit postcritique, hypoglycémie, migraine avec aura, trouble fonctionnel.",
    CEN, saisie=vrai_faux("V Une sclérose en plaques peut révéler un déficit central | Une sclérose en plaques ne donne pas de déficit central",
                          "V Une hypoglycémie peut mimer un AVC | Une hypoglycémie ne mime pas un AVC",
                          "F Un déficit central récent est vasculaire par définition | Un déficit central récent a aussi des causes non vasculaires")))
C(Carte("defn-w-centr", "091-04", "signes", "Central ou périphérique", "single", 6,
    "Déficit moteur avec réflexes vifs et signe de Babinski : origine ?",
    ["Centrale"],
    ["Pyramidal", "Neurone moteur", "Hyperréflexie"],
    "Syndrome pyramidal",
    "Atteinte centrale : syndrome pyramidal (réflexes vifs, Babinski, hypertonie spastique tardive), déficit à topographie hémicorporelle. Atteinte périphérique : réflexes abolis, amyotrophie, fasciculations, topographie radiculaire, tronculaire ou longueur-dépendante.",
    CEN, saisie=unique("+Centrale", "Périphérique", "Musculaire", "Jonction neuromusculaire")))
C(Carte("defn-w-imag", "091-06", "imagerie", "Imagerie d’un déficit récent", "single", 6,
    "Déficit brutal évoquant un AVC : imagerie de première intention ?",
    ["IRM cérébrale"],
    ["Diffusion", "Urgence", "Ischémie"],
    "Examen de référence",
    "Déficit neurologique brutal : IRM cérébrale en urgence (diffusion, FLAIR, T2*, ARM) ; à défaut scanner cérébral avec angioscanner. Compression médullaire : IRM médullaire urgente.",
    HAS, saisie=unique("+IRM cérébrale", "Électroencéphalogramme", "Radiographie du crâne", "Échographie des troncs supra-aortiques isolée")))
C(Carte("defn-w-bio", "091-10", "biologie", "Examens non radiologiques", "single", 6,
    "Déficit neurologique brutal : glycémie capillaire, pourquoi ?",
    ["Éliminer une hypoglycémie"],
    ["Bout du doigt", "Simulateur", "Immédiat"],
    "Diagnostic différentiel",
    "Devant tout déficit neurologique brutal : glycémie capillaire immédiate (l’hypoglycémie peut mimer un AVC). Puis selon le contexte : NFS, hémostase, ionogramme, ECG, ponction lombaire si suspicion de méningite ou d’hémorragie méningée.",
    CEN, saisie=unique("+Éliminer une hypoglycémie", "Dépister un diabète", "Rechercher une acidocétose", "Calculer la dose d’insuline nécessaire")))
C(Carte("defn-w-focal", "091-01", "signes", "Focal ou diffus", "single", 6,
    "Confusion sans signe de localisation : type d’atteinte ?",
    ["Trouble cérébral diffus"],
    ["Global", "Encéphalopathie", "Métabolique"],
    "Pas de systématisation",
    "Déficit focal : perte d’une fonction systématisée (motricité, sensibilité, langage, vision) traduisant une lésion localisée. Trouble diffus : confusion, troubles de vigilance, sans systématisation (cause métabolique, toxique, infectieuse).",
    CEN, saisie=unique("+Trouble cérébral diffus", "Déficit focal", "Atteinte médullaire", "Atteinte radiculaire")))
C(Carte("defn-w-urg", "091-11", "prises-en-charge", "Urgence", "single", 6,
    "Suspicion d’AVC à domicile : premier appel ?",
    ["15"],
    ["Régulation", "Filière", "Unité neurovasculaire"],
    "Alerte",
    "Suspicion d’AVC : appel du 15 pour orientation directe vers une unité neurovasculaire, noter l’heure de début, imagerie en urgence pour thrombolyse (≤ 4 h 30) ou thrombectomie (≤ 6 h, jusqu’à 24 h sélectionné).",
    HAS, saisie=unique("+15", "Médecin traitant", "Neurologue de ville", "Rendez-vous d’IRM en ambulatoire")))
C(Carte("defn-w-nonneuro", "091-02", "etiologies", "Causes non neurologiques", "single", 6,
    "Impotence d’un membre sans déficit neurologique objectif : cause à évoquer ?",
    ["Cause ostéoarticulaire"],
    ["Douleur", "Fracture", "Pseudo-paralysie"],
    "Diagnostic différentiel",
    "Déficit apparent de cause non neurologique : pathologie ostéoarticulaire (fracture, rupture de coiffe), ischémie aiguë de membre, douleur limitant le mouvement, trouble fonctionnel.",
    CEN, saisie=unique("+Cause ostéoarticulaire", "AVC lacunaire", "Sclérose en plaques", "Corne antérieure")))
C(Carte("defn-w-jnm", "091-09", "signes", "Jonction neuromusculaire", "single", 6,
    "Ptosis et diplopie fluctuants, aggravés à l’effort : diagnostic ?",
    ["Myasthénie"],
    ["Fatigabilité", "Acétylcholine", "Fin de journée"],
    "Atteinte jonctionnelle",
    "Atteinte de la jonction neuromusculaire (myasthénie) : faiblesse fluctuante, fatigable, oculaire (ptosis, diplopie) puis bulbaire et des membres, réflexes conservés, pas de trouble sensitif. Myopathie : déficit proximal symétrique, CPK élevées.",
    CEN, saisie=unique("+Myasthénie", "Sclérose en plaques", "AVC du tronc cérébral", "Paralysie du nerf oculomoteur par anévrisme")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("defn-y-jm1", "091-09", "signes", "Myasthénie", "truefalse", 4,
    "Myasthénie : vrai ou faux ?",
    ["Vrai"],
    ["Effort", "Yeux", "Sensibilité"],
    "Fatigabilité",
    "Myasthénie : déficit moteur pur sans trouble sensitif, fatigable, aggravé à l’effort et amélioré au repos, avec atteinte oculaire fréquente (ptosis, diplopie) ; réflexes conservés.",
    CEN, saisie=vrai_faux("V Le déficit est amélioré au repos | Le déficit est aggravé au repos",
                        "V Il n’y a pas de trouble sensitif | Des troubles sensitifs sont la règle",
                        "V L’atteinte oculaire est fréquente | L’atteinte oculaire est exceptionnelle")))
C(Carte("defn-y-jm2", "091-09", "signes", "Atteinte myogène", "multi", 5,
    "Atteinte musculaire (myopathie) : signes ?",
    ["Déficit symétrique des ceintures", "Réflexes longtemps conservés", "Pas de trouble sensitif"],
    ["Proximal", "CPK", "Sensibilité"],
    "Myogène",
    "Atteinte myogène : déficit moteur pur symétrique des ceintures, réflexes longtemps conservés, pas de trouble sensitif, parfois myalgies et CPK élevées.",
    CEN, saisie=multiple("+Déficit symétrique des ceintures", "+Réflexes longtemps conservés", "+Pas de trouble sensitif", "Déficit distal avec hypoesthésie en chaussettes", "Signe de Babinski")))
C(Carte("defn-y-jm3", "091-09", "prises-en-charge", "Crise myasthénique", "multi", 5,
    "Crise myasthénique : conduite ?",
    ["Hospitalisation en réanimation", "Recherche d’un facteur déclenchant", "Arrêt des médicaments contre-indiqués"],
    ["Ventilation", "Infection", "Aminosides"],
    "Urgence",
    "La crise myasthénique (troubles de déglutition, fausses routes, voix nasonnée, dyspnée, toux inefficace) impose une hospitalisation en réanimation ; rechercher un facteur déclenchant (infection, médicaments contre-indiqués comme les aminosides) ; immunoglobulines IV ou échanges plasmatiques.",
    HAS, saisie=multiple("+Hospitalisation en réanimation", "+Recherche d’un facteur déclenchant", "+Arrêt des médicaments contre-indiqués", "Aminosides en urgence", "Retour à domicile sous surveillance")))
C(Carte("defn-y-jm4", "091-09", "signes", "Atteinte bulbaire myasthénique", "single", 5,
    "Myasthénique avec voix nasonnée et fausses routes : niveau de gravité ?",
    ["Crise menaçante"],
    ["Déglutition", "Bulbaire", "Réanimation"],
    "Gravité",
    "Les troubles bulbaires (voix nasonnée, fausses routes, troubles de déglutition) et respiratoires annoncent une crise myasthénique : hospitalisation en réanimation.",
    CEN, saisie=unique("+Crise menaçante", "Forme oculaire", "Forme bénigne", "Rémission")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("defn-z-pe1", "091-08", "maladies", "Guillain-Barré", "truefalse", 5,
    "Syndrome de Guillain-Barré : vrai ou faux ?",
    ["Vrai"],
    ["Infection", "LCS", "Respiration"],
    "Clinique",
    "Polyradiculonévrite aiguë survenant quelques jours à semaines après une infection : déficit moteur ascendant symétrique, aréflexie ; LCS : dissociation albumino-cytologique ; surveillance de la capacité vitale et des troubles de déglutition.",
    CEN, saisie=vrai_faux("V Il survient souvent après une infection | Il survient après une vaccination dans la majorité des cas",
                          "V Le LCS montre une dissociation albumino-cytologique | Le LCS montre une méningite purulente",
                          "V On surveille la capacité vitale | La fonction respiratoire n’est pas menacée")))
C(Carte("defn-z-pe2", "091-08", "etiologies", "Causes périphériques", "match", 5,
    "Associez le tableau à la cause de déficit périphérique récent.",
    ["Pied tombant après jambes croisées : fibulaire", "Sciatique déficitaire : hernie discale", "Déficit ascendant aréflexique : Guillain-Barré"],
    ["Tronc nerveux", "Disque", "Polyradiculonévrite"],
    "Orientation",
    "Causes périphériques : compression tronculaire (nerf fibulaire au col de la fibula, radial), atteinte radiculaire (hernie discale), plexite, polyradiculonévrite aiguë (Guillain-Barré), mononévrite multiple de vascularite.",
    HAS, saisie=appariement(("Pied tombant après jambes croisées", "Compression du nerf fibulaire"), ("Lombosciatique avec déficit", "Hernie discale"), ("Déficit ascendant et aréflexie", "Guillain-Barré"), ("Mononévrites successives et fièvre", "Vascularite"))))
C(Carte("defn-z-pe3", "091-08", "signes", "Central ou périphérique", "sort", 5,
    "Déficit moteur récent : argument pour une atteinte centrale ou périphérique ?",
    ["Central : réflexes vifs, Babinski ; périphérique : aréflexie, amyotrophie, fasciculations"],
    ["Ostéotendineux", "Muscle", "Topographie"],
    "Localisation",
    "Atteinte centrale : réflexes vifs, signe de Babinski, hypertonie spastique, déficit systématisé à un territoire central. Atteinte périphérique : aréflexie, hypotonie, amyotrophie, fasciculations, déficit dans un territoire tronculaire ou radiculaire.",
    CEN, saisie=tri("Atteinte centrale", "Atteinte périphérique",
                    a=("Réflexes ostéotendineux vifs", "Signe de Babinski", "Hypertonie spastique"),
                    b=("Aréflexie", "Fasciculations", "Déficit dans un territoire tronculaire"))))

# --- couverture 2026-12 (vague 4) ---
C(Carte("defn-u-hypo", "091-02", "maladies", "Hypoglycémie et déficit", "truefalse", 5,
    "Déficit récent et diagnostic différentiel : vrai ou faux ?",
    ["Glycémie d’abord, douleur à analyser"],
    ["Pseudo-déficit", "Sucre", "Mouvement"],
    "Différentiel",
    "Un déficit apparent peut être non neurologique (impotence fonctionnelle douloureuse, rupture du tendon d’Achille, ischémie de membre) ; une hypoglycémie peut donner un authentique déficit focal et se corrige sans délai.",
    CEN, saisie=vrai_faux("V Une hypoglycémie peut donner un authentique déficit focal | Une hypoglycémie donne des signes diffus sans localisation",
                          "V Une douleur limitant le mouvement peut simuler un déficit | Une douleur ne peut pas simuler un déficit",
                          "V Une rupture du tendon d’Achille peut simuler un déficit | Une rupture du tendon d’Achille donne une aréflexie diffuse")))
C(Carte("defn-u-isch", "091-02", "maladies", "Ischémie aiguë de membre", "single", 5,
    "Membre inférieur froid, pâle, douloureux, pouls absents, impotence : diagnostic ?",
    ["Ischémie aiguë de membre"],
    ["Pouls", "Embolie", "Urgence vasculaire"],
    "Pseudo-déficit",
    "L’ischémie aiguë de membre peut se présenter comme un déficit moteur brutal : membre froid, pâle, douloureux, pouls absents ; urgence vasculaire.",
    CEN, saisie=unique("+Ischémie aiguë de membre", "Infarctus cérébral sylvien", "Syndrome de la queue de cheval", "Polyradiculonévrite aiguë")))
C(Carte("defn-u-ecg", "091-10", "biologie", "Bilan d’un infarctus cérébral", "multi", 5,
    "Infarctus cérébral : examens non radiologiques du bilan étiologique ?",
    ["ECG", "Holter ECG", "Échographie cardiaque"],
    ["Rythme", "Embolie", "Cœur"],
    "Recherche d’une source embolique",
    "Bilan étiologique d’un infarctus cérébral : ECG en urgence, Holter ECG (FA paroxystique), échographie cardiaque (transthoracique puis transœsophagienne), bilan biologique ; EEG si déficit post-critique suspecté, PL si méningo-encéphalite.",
    HAS, saisie=multiple("+ECG", "+Holter ECG", "+Échographie cardiaque", "Électromyogramme", "Potentiels évoqués auditifs")))
C(Carte("defn-u-eeg", "091-10", "imagerie", "Déficit post-critique", "single", 5,
    "Déficit régressif après une crise convulsive : examen orientant ?",
    ["EEG"],
    ["Todd", "Crise", "Activité électrique"],
    "Déficit post-critique",
    "Un déficit post-critique (paralysie de Todd) régresse en quelques heures ; l’EEG oriente, après l’imagerie cérébrale qui écarte un AVC.",
    CEN, saisie=unique("+EEG", "Électromyogramme", "Holter ECG", "Ponction lombaire")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("defn-s-top1", "091-05", "signes", "Polyneuropathie", "single", 5,
    "Déficit distal symétrique avec aréflexie : topographie ?",
    ["Polyneuropathie"],
    ["Longueur", "Nerfs", "Chaussettes"],
    "Topographie",
    "Démarche : confirmer le déficit, préciser le syndrome et la topographie (déficit proportionnel : capsule ; alterne avec atteinte d’un nerf crânien d’un côté : tronc ; niveau sensitif : moelle ; territoire radiculaire avec douleur : racine ; déficit distal symétrique avec aréflexie : polyneuropathie), le mode d’installation, puis rechercher l’étiologie.",
    CEN, saisie=unique("+Polyneuropathie", "Lésion capsulaire", "Lésion du tronc cérébral", "Mononeuropathie")))
C(Carte("defn-s-top2", "091-05", "signes", "Radiculopathie", "single", 5,
    "Déficit dans un territoire radiculaire avec douleur : localisation ?",
    ["Racine nerveuse"],
    ["Dermatome", "Disque", "Myotome"],
    "Topographie",
    "Un déficit limité à un territoire radiculaire avec douleur de même topographie oriente vers une radiculopathie (hernie discale, compression).",
    CEN, saisie=unique("+Racine nerveuse", "Cortex cérébral", "Jonction neuromusculaire", "Muscle")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("defn-q-urg1", "091-11", "methodologie", "Orientation UNV", "single", 4,
    "Déficit neurologique brutal : orientation du patient par le 15 ?",
    ["Unité neurovasculaire"],
    ["Filière", "Admission directe", "Thrombolyse"],
    "Orientation",
    "Un déficit neurologique brutal est un AVC jusqu’à preuve du contraire : appel du 15 pour orientation directe vers une unité neurovasculaire, glycémie capillaire, IRM en urgence ; thrombolyse IV jusqu’à 4 h 30 après le début, thrombectomie si occlusion proximale.",
    HAS, saisie=unique("+Unité neurovasculaire", "Cabinet du médecin traitant", "Consultation de neurologie à J7", "Service de médecine polyvalente")))
C(Carte("defn-q-urg2", "091-11", "biologie", "Glycémie capillaire", "single", 4,
    "Déficit brutal : examen au lit éliminant un diagnostic différentiel ?",
    ["Glycémie capillaire"],
    ["Hypoglycémie", "Simulateur", "Bedside"],
    "Examen",
    "L’hypoglycémie peut mimer un AVC : la glycémie capillaire est réalisée immédiatement devant tout déficit neurologique brutal.",
    HAS, saisie=unique("+Glycémie capillaire", "Bandelette urinaire", "Électroencéphalogramme", "Dosage de la troponine")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("defn-j-cp1", "091-04", "signes", "Déficit central : phase aiguë", "truefalse", 5,
    "Déficit neurologique récent central ou périphérique : vrai ou faux ?",
    ["Réflexes parfois abolis en phase aiguë centrale"],
    ["Choc spinal", "Hypotonie"],
    "Piège",
    "Central : ROT vifs, Babinski, déficit pyramidal systématisé. Périphérique : ROT abolis, amyotrophie, fasciculations, déficit dans un territoire radiculaire ou tronculaire. À la phase aiguë d’une lésion centrale massive (choc spinal, AVC étendu), les réflexes peuvent être abolis.",
    CEN, saisie=vrai_faux("V Un déficit tronculaire oriente vers une atteinte périphérique | Un déficit tronculaire oriente vers une atteinte centrale",
                          "V Des fasciculations orientent vers une atteinte périphérique | Des fasciculations orientent vers une atteinte centrale",
                          "F Des réflexes abolis excluent une lésion centrale récente | Des réflexes abolis restent possibles dans une lésion centrale récente")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("defn-g-foc1", "091-01", "signes", "Déficit focal : exemple", "single", 5,
    "Signe traduisant un déficit neurologique focal ?",
    ["Hémianopsie latérale homonyme"],
    ["Localisation", "Systématisé"],
    "Focal",
    "Déficit focal : atteinte d’une région précise (hémiparésie, aphasie, hémianopsie latérale homonyme, ataxie) orientant vers une lésion structurelle ; trouble cérébral diffus : confusion, trouble de vigilance, crise généralisée, orientant vers une cause métabolique ou toxique.",
    CEN, saisie=unique("+Hémianopsie latérale homonyme", "Confusion fluctuante", "Somnolence progressive", "Désorientation")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("defn-b-fnd1", "091-03", "signes", "Signe de Hoover", "single", 4,
    "Déficit fonctionnel d’un membre inférieur : signe positif classique ?",
    ["Signe de Hoover"],
    ["Hanche controlatérale", "Extension"],
    "Signe",
    "Déficit d’origine somatomorphe (trouble neurologique fonctionnel, ex-conversion) : il se diagnostique sur des signes positifs : signe de Hoover (extension de la hanche déficitaire présente lors de la flexion contre résistance de la hanche controlatérale), épreuve de Barré sans pronation, réflexes normaux sans signe de Babinski, incohérences, lâchage. Il coexiste parfois avec une maladie neurologique.",
    FND, saisie=unique("+Signe de Hoover", "Signe de Babinski", "Signe de Lasègue", "Signe de Romberg")))
C(Carte("defn-b-fnd2", "091-03", "maladies", "Trouble fonctionnel : diagnostic", "single", 5,
    "Trouble neurologique fonctionnel : base du diagnostic ?",
    ["Signes positifs"],
    ["Élimination", "Incohérence"],
    "Principe",
    "Le diagnostic repose sur des signes positifs, pas sur l’élimination seule ; il peut coexister avec une maladie neurologique.",
    FND, saisie=unique("+Signes positifs", "IRM normale", "Antécédent psychiatrique", "Bénéfice secondaire")))
C(Carte("defn-b-fnd3", "091-03", "signes", "Barré sans pronation", "single", 5,
    "Épreuve de Barré du membre supérieur dans un déficit fonctionnel ?",
    ["Chute sans pronation"],
    ["Pyramidal", "Rotation"],
    "Aspect",
    "Dans un déficit pyramidal, le bras chute en pronation ; dans un déficit fonctionnel, sans pronation.",
    FND, saisie=unique("+Chute sans pronation", "Chute en pronation", "Tenue parfaite", "Élévation involontaire du bras")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("defn-n-cau1", "091-07", "etiologies", "Paralysie de Todd", "single", 4,
    "Hémiparésie transitoire après une crise d’épilepsie : nom ?",
    ["Paralysie de Todd"],
    ["Post-critique", "Régressif"],
    "Nom",
    "Causes de déficit neurologique central récent : AVC (le plus fréquent), ischémique ou hémorragique ; déficit post-critique (paralysie de Todd), migraine avec aura, tumeur, hypoglycémie, poussée de SEP, abcès, trouble fonctionnel.",
    CEN, saisie=unique("+Paralysie de Todd", "AIT", "Migraine hémiplégique", "Syndrome de Wallenberg")))
C(Carte("defn-n-cau2", "091-07", "etiologies", "Simulateur d’AVC", "single", 5,
    "Déficit focal aigu : cause métabolique à éliminer d’emblée ?",
    ["Hypoglycémie"],
    ["Glycémie capillaire", "Réversible"],
    "Cause",
    "L’hypoglycémie peut mimer un AVC : glycémie capillaire systématique devant tout déficit focal aigu.",
    HAS, saisie=unique("+Hypoglycémie", "Hypercalcémie", "Hyperkaliémie", "Hypomagnésémie")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("defn-r-tr1", "091-12", "etiologies", "Déficit transitoire : orientation", "match", 5,
    "Associer présentation et cause de déficit transitoire",
    ["Associer"],
    ["Marche", "Minutes"],
    "Étiologies",
    "AIT : sujet âgé à risque vasculaire, déficit brutal régressif en moins d’une heure, sans lésion en IRM ; aura migraineuse : marche progressive sur 5 à 30 minutes, sujet jeune avec antécédents similaires ; crise épileptique (déficit post-critique) ; hypoglycémie ; compression nerveuse transitoire.",
    CEN, saisie=appariement(("Déficit brutal chez un vasculaire", "AIT"), ("Marche sur 20 minutes", "Aura migraineuse"), ("Déficit après une crise", "Paralysie de Todd"), ("Diabétique sous insuline", "Hypoglycémie"))))

# --- couverture 2026-12 (vague 22) ---
C(Carte("defn-c-exa1", "091-10", "biologie", "Bilan biologique d’un déficit aigu", "multiple", 3,
    "Déficit neurologique récent : examens biologiques immédiats ?",
    ["Glycémie capillaire", "NFS et plaquettes", "Hémostase"],
    ["Urgence", "Thrombolyse"],
    "Bilan",
    "Glycémie capillaire immédiate (hypoglycémie), NFS, plaquettes, hémostase (avant thrombolyse), ionogramme, créatinine ; ECG ; puis selon la situation : ponction lombaire si méningo-encéphalite, EEG si déficit post-critique suspecté, bilan étiologique d’un infarctus cérébral (ECG, Holter, échocardiographie).",
    HAS, saisie=multiple("+Glycémie capillaire", "+NFS et plaquettes", "+Hémostase", "Sérologie de Lyme d’emblée", "Électromyogramme")))
C(Carte("defn-c-exa2", "091-10", "biologie", "EEG et déficit post-critique", "unique", 3,
    "Déficit après une crise, imagerie normale : examen utile ?",
    ["EEG"],
    ["Crise", "Paralysie de Todd"],
    "Indication",
    "Un EEG est indiqué si un déficit post-critique (paralysie de Todd) est suspecté, après l’imagerie cérébrale qui écarte un AVC ; le déficit régresse en quelques heures.",
    CEN, saisie=unique("+EEG", "Électromyogramme", "Potentiels évoqués visuels", "Doppler veineux")))
C(Carte("defn-c-exa3", "091-10", "biologie", "Ponction lombaire et déficit focal", "unique", 3,
    "Déficit focal fébrile avec confusion : examen après l’imagerie ?",
    ["Ponction lombaire"],
    ["Fièvre", "Encéphalite"],
    "Indication",
    "Devant un déficit avec fièvre et confusion, suspicion de méningo-encéphalite : ponction lombaire après l’imagerie cérébrale ; aciclovir sans attendre.",
    CEN, saisie=unique("+Ponction lombaire", "EEG de sommeil", "Électromyogramme", "Holter ECG")))
C(Carte("defn-c-top1", "091-05", "signes", "Topographie d’un déficit", "match", 3,
    "Déficit et localisation : appariez.",
    ["Appariement"],
    ["Topographie", "Neurologie"],
    "Localisation",
    "Déficit distal symétrique avec aréflexie : polyneuropathie. Territoire radiculaire avec douleur de même topographie : radiculopathie. Nerf crânien d’un côté et membres de l’autre (alterne) : tronc cérébral. Membres inférieurs avec niveau sensitif : moelle.",
    CEN, saisie=appariement(("Distal symétrique aréflexique", "Polyneuropathie"), ("Douleur et déficit radiculaires", "Radiculopathie"), ("Syndrome alterne", "Tronc cérébral"), ("Niveau sensitif", "Moelle"))))
C(Carte("defn-c-top2", "091-05", "signes", "Démarche devant un déficit", "order", 3,
    "Déficit neurologique : ordre du raisonnement clinique ?",
    ["Syndrome", "Topographie", "Étiologie"],
    ["Raisonnement", "Neurologie"],
    "Étapes",
    "Identifier le syndrome (central, périphérique), préciser la topographie (hémisphère, tronc, moelle avec niveau précis, racine, nerf), puis rechercher l’étiologie par les examens adaptés.",
    CEN, saisie=ordre("Syndrome", "Topographie", "Étiologie")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("defn-q2-avc1", "091-11", "prises-en-charge", "Déficit neurologique brutal", "truefalse", 3,
    "Déficit neurologique brutal : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cerveau", "Délai"],
    "Alerte",
    "Un déficit neurologique brutal est un AVC jusqu’à preuve du contraire : appel du 15, heure de début (ou dernière fois vu normal), IRM ou scanner en urgence. Thrombolyse IV jusqu’à 4 h 30 ; thrombectomie mécanique en cas d’occlusion proximale jusqu’à 6 h, voire 24 h selon l’imagerie ; unité neurovasculaire.",
    HAS, saisie=vrai_faux("V Thrombolyse jusqu’à 4 h 30 | Thrombolyse jusqu’à 12 h", "V Heure du dernier moment vu normal | Heure du réveil prise comme début", "V Thrombectomie possible jusqu’à 24 h | Thrombectomie limitée à 3 h")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("defn-r2-foc1", "091-01", "signes", "Déficit focal ou trouble diffus", "match", 2,
    "Présentation neurologique et orientation : appariez.",
    ["Appariement"],
    ["Cerveau", "Topographie"],
    "Focal ou diffus",
    "Un déficit neurologique focal traduit l’atteinte d’une région précise du système nerveux (perte d’une fonction systématisée : hémiplégie, aphasie) et oriente vers une lésion (AVC, tumeur). Un trouble cérébral diffus (confusion, coma sans signe de localisation) traduit une souffrance cérébrale globale et oriente vers une cause métabolique ou toxique.",
    CEN, saisie=appariement(("Aphasie brutale", "Lésion focale"), ("Confusion sans signe de localisation", "Cause métabolique"), ("Hémianopsie latérale homonyme", "Lésion rétrochiasmatique"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("defn-u2-hoo1", "091-03", "signes", "Déficit fonctionnel : signes positifs", "multiple", 3,
    "Arguments en faveur d’un déficit moteur fonctionnel (somatomorphe) ?",
    ["Signe de Hoover", "Réflexes normaux sans Babinski", "Lâchage brusque à l’effort"],
    ["Hanche", "Contraction"],
    "Signes positifs",
    "Déficit d’origine somatomorphe : signes positifs, dont le signe de Hoover (extension de la hanche déficitaire présente lors de la flexion contre résistance de la hanche controlatérale), lâchage brusque (« give way »), réflexes normaux sans signe de Babinski, incohérence entre examens. Il coexiste parfois avec une maladie neurologique. Dans un déficit pyramidal : Babinski, réflexes vifs.",
    FND, saisie=multiple("+Signe de Hoover", "+Réflexes normaux sans Babinski", "+Lâchage brusque à l’effort", "Amyotrophie précoce", "Signe de Babinski")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("defn-z2-ex1", "091-10", "biologie", "Bilan biologique d’un déficit neurologique", "multiple", 2,
    "Déficit neurologique récent : bilan biologique de première ligne ?",
    ["NFS-plaquettes", "Hémostase", "ECG"],
    ["Déficit", "Urgence"],
    "Biologie",
    "Devant un déficit neurologique récent : glycémie capillaire immédiate, puis NFS-plaquettes, ionogramme, hémostase, créatinine, troponine et ECG (bilan étiologique d’un infarctus cérébral) ; puis selon le contexte : PL si suspicion de méningo-encéphalite, EEG si déficit post-critique suspecté.",
    CEN, saisie=multiple("+NFS-plaquettes", "+Hémostase", "+ECG", "Électromyogramme", "Dosage de la ferritine")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("defn-b3-diff1", "091-01", "signes", "Trouble cérébral diffus", "multiple", 2,
    "Signes d’un trouble cérébral diffus ?",
    ["Confusion", "Troubles de la vigilance", "Crises généralisées"],
    ["Cerveau", "Global"],
    "Diffus",
    "Un déficit neurologique focal traduit l’atteinte d’une région précise du système nerveux (perte d’une fonction systématisée : hémiparésie, aphasie, hémianopsie, paralysie d’un nerf). Un trouble cérébral diffus traduit une souffrance cérébrale globale : confusion, troubles de vigilance, coma, des crises généralisées.",
    CEN, saisie=multiple("+Confusion", "+Troubles de la vigilance", "+Crises généralisées", "Hémianopsie latérale homonyme", "Aphasie isolée")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("defn-c3-isch1", "091-02", "maladies", "Déficit et ischémie de membre", "multiple", 2,
    "Ischémie aiguë de membre : signes trompant pour un déficit neurologique ?",
    ["Abolition des pouls", "Membre froid et pâle", "Douleur intense"],
    ["Membre", "Ischémie"],
    "Ischémie",
    "Un déficit apparent peut être non neurologique : ischémie aiguë de membre (douleur, pâleur, froideur, abolition des pouls, impotence), cause ostéo-articulaire (impotence fonctionnelle douloureuse), causes métaboliques (hypoglycémie, hypokaliémie), faiblesse générale ; glycémie capillaire en premier et une hypoglycémie est corrigée sans délai.",
    CEN, saisie=multiple("+Abolition des pouls", "+Membre froid et pâle", "+Douleur intense", "Signe de Babinski", "Aphasie")))
C(Carte("defn-c3-irm1", "091-06", "imagerie", "Déficit : imagerie selon topographie", "match", 2,
    "Déficit récent et imagerie urgente : appariez.",
    ["Appariement"],
    ["Déficit", "Imagerie"],
    "Topographie",
    "Imagerie en urgence : déficit central brutal (suspicion d’AVC) : IRM cérébrale, à défaut scanner cérébral sans injection avec angioscanner si l’IRM n’est pas accessible sans délai ; paraplégie avec niveau sensitif : IRM médullaire ; déficit périphérique : imagerie selon la topographie, ENMG.",
    HAS, saisie=appariement(("Suspicion d’AVC", "IRM cérébrale"), ("Niveau sensitif", "IRM médullaire"), ("IRM indisponible", "Scanner et angioscanner"))))

# --- couverture 2026-12 (vague 36) ---
C(Carte("defn-d3-hoov1", "091-03", "signes", "Signe de Hoover", "unique", 3,
    "Signe de Hoover : définition ?",
    ["Extension involontaire de la hanche déficitaire"],
    ["Fonctionnel", "Membre inférieur"],
    "Définition",
    "Déficit d’origine somatomorphe (ex-conversion) : diagnostic sur des signes positifs ; signe de Hoover : extension de la hanche déficitaire présente lors de la flexion contre résistance de la hanche controlatérale ; dans un déficit pyramidal, chute avec pronation à l’épreuve de Barré ; dans un déficit fonctionnel, chute sans pronation ; il coexiste parfois avec une maladie neurologique.",
    FND, saisie=unique("+Extension involontaire de la hanche déficitaire", "Signe de Babinski unilatéral", "Abolition du réflexe achilléen", "Chute du membre en pronation lors de la manœuvre de Barré")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("defn-f3-bio1", "091-10", "biologie", "Déficit neurologique : bilan d’hémostase", "multiple", 2,
    "Déficit neurologique aigu avant thrombolyse : examens non radiologiques ?",
    ["Glycémie capillaire", "Plaquettes", "INR si traitement par AVK"],
    ["Cerveau", "Urgence"],
    "Bilan",
    "Devant un déficit neurologique brutal : glycémie capillaire immédiate (hypoglycémie), puis bilan avant thrombolyse : NFS-plaquettes, TP/TCA (INR si AVK), ionogramme, créatinine, troponine, ECG (fibrillation atriale), groupe ; selon le contexte : ponction lombaire (fièvre, Guillain-Barré), EEG (déficit post-critique), Holter ECG, échocardiographie.",
    HAS, saisie=multiple("+Glycémie capillaire", "+Plaquettes", "+INR si traitement par AVK", "EEG en première intention", "Ponction lombaire systématique")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("defn-i3-foc1", "091-01", "signes", "Déficit focal ou trouble diffus", "truefalse", 2,
    "Déficit neurologique focal : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cerveau", "Déficit"],
    "Définition",
    "Un déficit neurologique focal traduit l’atteinte d’une région précise du système nerveux (perte d’une fonction systématisée : motricité, sensibilité, langage, paralysie d’un nerf), traduisant une lésion localisée (vasculaire, tumorale, infectieuse) ; un trouble cérébral diffus (confusion, coma sans signe de localisation) oriente vers une cause métabolique ou toxique.",
    CEN, saisie=vrai_faux("V Focal : lésion localisée | Focal : souffrance cérébrale globale", "V Diffus : cause métabolique ou toxique | Diffus : cause tumorale focale", "F Une paralysie d’un nerf est un trouble diffus | Une paralysie d’un nerf est un déficit focal")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("defn-j3-fnd1", "091-03", "signes", "Déficit fonctionnel : arguments", "multiple", 3,
    "Déficit moteur fonctionnel : signes positifs ?",
    ["Signe de Hoover", "Déficit sans systématisation anatomique", "Chute sans pronation au Barré"],
    ["Paralysie", "Examen"],
    "Fonctionnel",
    "Déficit d’origine somatomorphe (ex-conversion, trouble neurologique fonctionnel) : signe de Hoover (extension de la hanche déficitaire présente lors de la flexion contre résistance de la hanche controlatérale), déficit ne respectant pas une systématisation anatomique, chute sans pronation à l’épreuve de Barré, incohérences à l’observation ; il n’est pas une simulation ; il coexiste parfois avec une maladie neurologique.",
    FND, saisie=multiple("+Signe de Hoover", "+Déficit sans systématisation anatomique", "+Chute sans pronation au Barré", "Babinski", "Abolition des réflexes")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("defn-k3-cen1", "091-07", "etiologies", "Déficits neurologiques centraux : causes", "multiple", 2,
    "Déficit neurologique central récent : causes ?",
    ["Thrombose veineuse cérébrale", "Migraine avec aura", "Hypoglycémie"],
    ["Cerveau", "Paralysie"],
    "Causes",
    "Causes : AVC ischémique (le plus fréquent) ou hémorragique, thrombose veineuse cérébrale, tumeur primitive ou métastase, abcès, sclérose en plaques, déficit post-critique, migraine avec aura, hypoglycémie (glycémie capillaire systématique devant tout déficit focal aigu), trouble fonctionnel.",
    CEN, saisie=multiple("+Thrombose veineuse cérébrale", "+Migraine avec aura", "+Hypoglycémie", "Syndrome du canal carpien", "Méralgie paresthésique")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("defn-l3-pl1", "091-10", "biologie", "Déficit récent : examens non radiologiques", "single", 2,
    "Déficit neurologique récent fébrile, suspicion de méningo-encéphalite : examen après l’imagerie ?",
    ["Ponction lombaire"],
    ["Fièvre", "Déficit"],
    "LCS",
    "Déficit neurologique récent : glycémie capillaire immédiate, puis bilan avant thrombolyse (NFS, plaquettes, hémostase, ionogramme), puis selon la situation ; suspicion de méningo-encéphalite : ponction lombaire après l’imagerie cérébrale ; EEG si déficit post-critique suspecté ; anticorps anti-récepteur de l’acétylcholine si myasthénie ; bilan étiologique d’un infarctus cérébral (ECG, Holter, échocardiographie).",
    CEN, saisie=unique("+Ponction lombaire", "Électroencéphalogramme", "Anticorps anti-récepteur de l’acétylcholine", "Électroneuromyogramme")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("defn-o3-bio1", "091-10", "biologie", "Déficit neurologique récent : examens non radiologiques", "order", 2,
    "Déficit neurologique brutal : hiérarchiser les examens non radiologiques",
    ["Ordre"],
    ["Déficit", "Urgence"],
    "Hiérarchie",
    "Devant tout déficit neurologique brutal : glycémie capillaire immédiate (hypoglycémie), puis bilan avant thrombolyse (plaquettes, hémostase, ionogramme), puis selon la situation : ECG et monitorage (FA), bilan étiologique d’un infarctus cérébral, ponction lombaire si suspicion de méningo-encéphalite, EEG si déficit post-critique suspecté, anticorps anti-récepteur de l’acétylcholine si myasthénie.",
    CEN, saisie=ordre("Glycémie capillaire", "Plaquettes et hémostase", "ECG", "Bilan étiologique complet")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("defn-q3-eeg1", "091-10", "prises-en-charge", "Déficit récent : EEG et ponction lombaire", "truefalse", 2,
    "Déficit neurologique récent : place de l’EEG et de la PL, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cerveau", "Urgence"],
    "Examens",
    "Déficit neurologique récent : glycémie capillaire immédiate, puis bilan avant thrombolyse (NFS-plaquettes, hémostase, ECG) ; EEG si déficit post-critique suspecté (déficit qui régresse en quelques heures après une crise) ; ponction lombaire si suspicion d’hémorragie méningée à scanner normal ou de méningo-encéphalite ; puis selon le contexte.",
    CEN, saisie=vrai_faux("V EEG si déficit post-critique suspecté | EEG systématique avant l’imagerie", "V PL si hémorragie méningée suspectée, scanner normal | PL avant toute imagerie", "F Déficit post-critique persistant plusieurs jours | Déficit post-critique régressif en quelques heures")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("defn-r3-eto1", "091-10", "imagerie", "AVC du jeune : ETO", "unique", 2,
    "AVC ischémique du sujet jeune sans cause évidente : examen cardiaque à discuter ?",
    ["Échographie transœsophagienne"],
    ["Cerveau", "Cœur"],
    "ETO",
    "Hiérarchie des examens non radiologiques devant un déficit neurologique récent : glycémie capillaire, puis bilan avant thrombolyse (NFS, hémostase, ECG), puis selon la situation : Holter ECG, échocardiographie transthoracique puis transœsophagienne (foramen ovale perméable, sujet jeune), bilan de thrombophilie ; puis selon le contexte : EEG, ponction lombaire.",
    CEN, saisie=unique("+Échographie transœsophagienne", "Épreuve d’effort", "Coronarographie", "Scintigraphie myocardique de perfusion")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("defn-t3-ost1", "091-02", "etiologies", "Pseudo-déficit douloureux", "unique", 2,
    "Impotence d’un membre, douleur à la mobilisation, réflexes et sensibilité normaux : orientation ?",
    ["Cause ostéo-articulaire"],
    ["Membre", "Douleur"],
    "Orientation",
    "Un déficit apparent peut être non neurologique : impotence fonctionnelle douloureuse de cause ostéo-articulaire (fracture, arthrite), ischémie aiguë de membre, trouble fonctionnel ; la glycémie capillaire est systématique et une hypoglycémie est corrigée sans délai.",
    CEN, saisie=unique("+Cause ostéo-articulaire", "Accident vasculaire cérébral ischémique", "Syndrome de Guillain-Barré", "Sclérose en plaques")))
C(Carte("defn-t3-ton1", "091-04", "signes", "Déficit central : tonus initial", "unique", 2,
    "Déficit central aigu : tonus à la phase initiale ?",
    ["Souvent flasque au début"],
    ["Tonus", "Pyramidal"],
    "Tonus",
    "Déficit central (motoneurone supérieur) : déficit pyramidal systématisé, à topographie hémicorporelle, réflexes vifs, signe de Babinski, tonus souvent flasque au début puis hypertonie spastique tardive ; déficit périphérique : aréflexie, amyotrophie, fasciculations, topographie radiculaire ou tronculaire.",
    CEN, saisie=unique("+Souvent flasque au début", "Spasticité d’emblée maximale, dès la 1re heure", "Rigidité plastique en tuyau de plomb", "Hypertonie extrapyramidale")))
C(Carte("defn-t3-alt1", "091-05", "signes", "Syndrome alterne", "unique", 2,
    "Atteinte d’un nerf crânien d’un côté, hémiplégie de l’autre : localisation ?",
    ["Tronc cérébral"],
    ["Nerf crânien", "Hémiplégie"],
    "Localisation",
    "Démarche devant un déficit neurologique : syndrome puis topographie : hémisphère (hémicorporel, face et membre supérieur également touchés ou non), tronc cérébral (syndrome alterne : atteinte d’un nerf crânien d’un côté alterne avec un déficit controlatéral), moelle (niveau), racine (territoire radiculaire avec douleur), nerf, puis rechercher l’étiologie par les examens adaptés.",
    CEN, saisie=unique("+Tronc cérébral", "Moelle cervicale", "Cortex frontal", "Nerf périphérique")))

# --- questions nouvelles v69 ---
C(Carte("v69-091-01", "091-12", "maladies", "Secousses debout", "unique", 8,
    "Secousses brèves d’un bras à chaque lever, carotide très serrée : quelle cause ?",
    ["AIT hémodynamique"],
    ["Bas débit", "Confondu avec l’épilepsie"],
    "Limb shaking",
    "Une sténose carotidienne serrée peut donner des secousses d’un membre au lever, par baisse de débit : elles cèdent couché et imposent l’imagerie des artères.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+AIT hémodynamique", "Tremblement essentiel", "Tétanie", "Maladie de Parkinson")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-091-01", "091-04", "signes", "Déficit récent", "unique", 5,
    "Déficit moteur sans aucun trouble sensitif, réflexes conservés, fluctuant à l’effort : siège ?",
    ["Jonction neuromusculaire"],
    ["Ptosis", "Fatigabilité"],
    "Anatomie",
    "Un déficit purement moteur et fluctuant évoque une myasthénie ; les réflexes y sont le plus souvent conservés.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Jonction neuromusculaire", "Cortex", "Moelle", "Racine")))
C(Carte("v70-091-02", "091-04", "signes", "Déficit récent", "unique", 5,
    "Déficit d’un seul myotome et d’un seul dermatome, réflexe aboli : siège ?",
    ["Racine"],
    ["Douleur traçante", "Toux impulsive"],
    "Anatomie",
    "Une radiculopathie associe douleur traçante, déficit d’un myotome, hypoesthésie d’un dermatome et abolition d’un réflexe.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Racine", "Nerf optique", "Cortex", "Tronc cérébral")))
C(Carte("v70-091-03", "091-06", "imagerie", "Déficit récent", "unique", 5,
    "Hémiparésie brutale à 2 h du début, IRM non disponible : quel examen ?",
    ["Scanner avec angioscanner"],
    ["Hémorragie à exclure", "Thrombolyse"],
    "Exploration",
    "Le scanner élimine l’hémorragie, l’angioscanner cherche une occlusion proximale.",
    ("HAS · AVC : prise en charge précoce, 2009, et thrombectomie, 2018", "https://www.has-sante.fr"), saisie=unique("+Scanner avec angioscanner", "EEG", "Doppler seul", "Ponction lombaire")))
C(Carte("v70-091-04", "091-06", "imagerie", "Déficit récent", "unique", 5,
    "Monoparésie d’un membre supérieur avec douleur du cou : quelle imagerie ?",
    ["IRM cervicale"],
    ["Myélopathie ou radicule", "Hernie"],
    "Repère",
    "Une atteinte radiculaire ou médullaire cervicale déficitaire relève d’une IRM cervicale rapide.",
    ("HAS · AVC : prise en charge précoce, 2009, et thrombectomie, 2018", "https://www.has-sante.fr"), saisie=unique("+IRM cervicale", "Scanner lombaire", "Échographie de l’épaule", "IRM du genou")))
C(Carte("v70-091-05", "091-06", "imagerie", "Déficit récent", "unique", 5,
    "Mononeuropathie compressive typique : quel examen confirme le siège ?",
    ["Électromyogramme"],
    ["Bloc de conduction", "Trois semaines d’attente"],
    "Exploration",
    "L’ENMG localise la compression et évalue la perte axonale, surtout après 3 semaines.",
    ("HAS · AVC : prise en charge précoce, 2009, et thrombectomie, 2018", "https://www.has-sante.fr"), saisie=unique("+Électromyogramme", "IRM cérébrale", "EEG", "Ponction lombaire")))
C(Carte("v70-091-06", "091-07", "etiologies", "Déficit récent", "unique", 5,
    "Déficit focal progressif avec fièvre et céphalées : cause à éliminer vite ?",
    ["Abcès cérébral"],
    ["Image en cocarde", "Porte d’entrée ORL ou dentaire"],
    "Étiologie",
    "Triade fièvre, céphalées et déficit focal : imagerie injectée avant ponction lombaire.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Abcès cérébral", "AVC ischémique", "Migraine", "Paralysie de Bell")))
C(Carte("v70-091-07", "091-08", "etiologies", "Déficit récent", "unique", 5,
    "Main tombante au réveil après une ivresse : quel nerf comprimé ?",
    ["Radial"],
    ["Gouttière humérale", "Réflexe tricipital conservé"],
    "Anatomie",
    "La compression du radial dans la gouttière humérale épargne le triceps ; récupération en semaines.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Radial", "Médian", "Ulnaire", "Musculocutané")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-091-08", "091-11", "signes", "Déficit neurologique récent", "unique", 4,
    "Déficit neurologique : quelle heure exacte faut-il connaître ?",
    ["Heure du dernier état normal"],
    ["AVC au réveil", "Thrombolyse"],
    "Sémiologie",
    "L’heure de dernière normalité fixe la fenêtre de thrombolyse.",
    ("HAS · AVC : prise en charge précoce, 2009, et thrombectomie, 2018", "https://www.has-sante.fr"), saisie=unique("+Heure du dernier état normal", "Heure d’appel des secours", "Heure d’arrivée à l’hôpital", "Heure du dernier repas")))
C(Carte("v70-091-09", "091-11", "prises-en-charge", "Déficit neurologique récent", "unique", 4,
    "Déficit moteur ascendant avec gêne à avaler : quel danger ?",
    ["Détresse respiratoire"],
    ["Guillain-Barré", "Capacité vitale"],
    "Prise en charge",
    "Fausses routes et baisse de la capacité vitale : réanimation.",
    ("HAS · AVC : prise en charge précoce, 2009, et thrombectomie, 2018", "https://www.has-sante.fr"), saisie=unique("+Détresse respiratoire", "Ischémie aiguë de jambe", "Cécité bilatérale", "Rupture de rate")))
C(Carte("v70-091-10", "091-12", "etiologies", "Déficit neurologique transitoire", "unique", 4,
    "Déficit bref avec marche migraineuse : comment s’étend une aura ?",
    ["Progressivement, en minutes"],
    ["Scotome scintillant", "Durée < 60 min"],
    "Étiologie",
    "Aura : installation ≥ 5 min, succession des symptômes ; AIT : brutal.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Progressivement, en minutes", "D’un coup, en une seconde", "Sur plusieurs jours", "Seulement la nuit")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-091-11", "091-02", "signes", "Déficit fonctionnel", "unique", 7,
    "Jambe faible, mais le talon appuie quand on lève l’autre : quel signe ?",
    ["Signe de Hoover"],
    ["Trouble neurologique fonctionnel", "Force retrouvée"],
    "Sémiologie",
    "L’extension automatique de hanche est conservée : argument positif pour un trouble fonctionnel.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Signe de Hoover", "Signe de Lhermitte", "Signe de Hoffmann", "Signe de Romberg")))
C(Carte("v70-091-12", "091-07", "maladies", "Déficit central", "unique", 6,
    "Déficits qui changent de côté, céphalées et crises en post-partum : quelle cause ?",
    ["Thrombose veineuse cérébrale"],
    ["Lésions bilatérales", "Territoires non artériels"],
    "Étiologie",
    "Un déficit à bascule avec crises d’épilepsie doit faire demander une angio-IRM veineuse.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Thrombose veineuse cérébrale", "Migraine avec aura", "Sclérose en plaques", "Infarctus sylvien")))
C(Carte("v70-091-13", "091-08", "maladies", "Déficit périphérique", "unique", 7,
    "Déficit moteur aigu, douleurs abdominales, urines rouges à la lumière : quelle maladie ?",
    ["Porphyrie aiguë intermittente"],
    ["Médicament déclenchant", "Femme jeune"],
    "Diagnostic",
    "Neuropathie motrice, douleurs et troubles psychiques ; doser le porphobilinogène urinaire.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Porphyrie aiguë intermittente", "Saturnisme", "Maladie de Crohn", "Colique néphrétique")))
C(Carte("v70-091-14", "091-09", "mecanismes", "Paralysie périodique", "unique", 7,
    "Tétraparésie flasque au réveil après un repas très sucré : quel ion doser ?",
    ["Potassium"],
    ["Récupération en heures", "Antécédents familiaux"],
    "Mécanisme",
    "Paralysie périodique hypokaliémique, familiale ou liée à une thyrotoxicose.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Potassium", "Sodium", "Magnésium", "Phosphore")))
C(Carte("v70-091-15", "091-12", "maladies", "Déficit transitoire", "unique", 8,
    "Fourmillements brefs et répétés du sujet âgé, hémosidérose corticale : quelle cause ?",
    ["Angiopathie amyloïde"],
    ["IRM en écho de gradient", "Anticoagulant risqué"],
    "Diagnostic",
    "Les épisodes neurologiques focaux miment un AIT : les antithrombotiques exposent au saignement.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Angiopathie amyloïde", "Embolie cardiaque", "Sténose carotidienne", "Migraine avec aura")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-091-16", "091-04", "signes", "Déficit neurologique", "unique", 5,
    "Quel signe du pied affirme une atteinte centrale ?",
    ["Babinski"],
    ["Voie pyramidale", "Extension lente du gros orteil"],
    "Sémiologie",
    "Il peut manquer à la phase aiguë.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Babinski", "Lasègue", "Pied tombant", "Fasciculations")))
C(Carte("v70-091-17", "091-06", "imagerie", "Déficit neurologique", "unique", 6,
    "Tétraparésie ascendante sans réflexes : quel examen de liquide ?",
    ["Ponction lombaire"],
    ["Dissociation albuminocytologique", "Peut être normale au début"],
    "Exploration",
    "L’ENMG confirme et classe la forme.",
    ("HAS · AVC : prise en charge précoce, 2009, et thrombectomie, 2018", "https://www.has-sante.fr"), saisie=unique("+Ponction lombaire", "Myélographie", "Ponction articulaire", "Ponction pleurale")))
C(Carte("v70-091-18", "091-12", "etiologies", "Déficit neurologique transitoire", "unique", 6,
    "Déficit après une crise convulsive : quel nom ?",
    ["Paralysie de Todd"],
    ["Moins de 24 heures", "Épuisement du foyer"],
    "Étiologie",
    "Elle indique le côté du foyer épileptique.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Paralysie de Todd", "Paralysie de Bell", "Syndrome de Brown-Séquard", "Drop attack")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-091-19", "091-02", "maladies", "Déficit récent", "unique", 7,
    "Faiblesse douloureuse des ceintures chez un sujet de 72 ans : quelle maladie ?",
    ["Pseudopolyarthrite rhizomélique"],
    ["Raideur matinale", "VS très élevée"],
    "Diagnostic",
    "Le test musculaire est limité par la douleur, sans vrai déficit.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Pseudopolyarthrite rhizomélique", "Sclérose latérale", "Myasthénie", "Méningiome")))
C(Carte("v70-091-20", "091-04", "signes", "Déficit récent", "unique", 7,
    "Paralysie périphérique installée : quel signe musculaire apparaît en semaines ?",
    ["Amyotrophie"],
    ["Dénervation", "Fasciculations"],
    "Sémiologie",
    "Le déficit central, lui, garde un muscle volumineux.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Amyotrophie", "Spasticité", "Babinski", "Tremblement")))
C(Carte("v70-091-21", "091-05", "signes", "Déficit récent", "unique", 7,
    "Déficit d’un hémicorps et hémianopsie, sans aphasie : quel côté du cerveau ?",
    ["Hémisphère droit"],
    ["Droitier", "Négligence possible"],
    "Anatomie",
    "Chez le droitier, le langage siège à gauche.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Hémisphère droit", "Hémisphère gauche", "Tronc cérébral", "Moelle dorsale")))
C(Carte("v70-091-22", "091-11", "signes", "Déficit récent", "unique", 6,
    "Déficit régressif en 15 minutes : que faire malgré la guérison ?",
    ["Prise en charge en urgence"],
    ["Accident ischémique transitoire", "Risque maximal à 48 h"],
    "Sémiologie",
    "Imagerie, Holter et aspirine le jour même.",
    ("HAS · AVC : prise en charge précoce, 2009, et thrombectomie, 2018", "https://www.has-sante.fr"), saisie=unique("+Prise en charge en urgence", "Rendez-vous à 1 mois", "Rien", "Rééducation")))
C(Carte("v70-091-23", "091-11", "medicaments", "Déficit récent", "unique", 6,
    "Déficit brutal découvert au réveil : quelle imagerie ?",
    ["IRM de diffusion et FLAIR"],
    ["Heure inconnue", "Mismatch"],
    "Repère",
    "Le mismatch DWI-FLAIR permet parfois la thrombolyse.",
    ("HAS · AVC : prise en charge précoce, 2009, et thrombectomie, 2018", "https://www.has-sante.fr"), saisie=unique("+IRM de diffusion et FLAIR", "Doppler des jambes", "Ponction lombaire", "Scanner abdominal")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-091-24", "091-01", "signes", "Déficit neurologique", "unique", 7,
    "Déficit moteur sans lésion, incohérent, distrait à l’examen : quelle origine ?",
    ["Fonctionnelle"],
    ["Signe de Hoover", "Diagnostic positif"],
    "Exploration",
    "Ce n’est pas une simulation.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Fonctionnelle", "Ischémique", "Démyélinisante", "Tumorale")))
C(Carte("v70-091-25", "091-09", "signes", "Déficit neurologique", "unique", 6,
    "Déficit musculaire : quel réflexe reste normal dans la myasthénie ?",
    ["Réflexe ostéotendineux"],
    ["Jonction neuromusculaire", "Pas d’amyotrophie"],
    "Sémiologie",
    "Dans le botulisme, les pupilles sont en plus dilatées.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Réflexe ostéotendineux", "Réflexe de Babinski", "Réflexe palmo-mentonnier", "Signe de Hoffmann")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-091-26", "091-06", "imagerie", "Déficit neurologique", "unique", 7,
    "Déficit brutal résolutif en 10 minutes : quel délai pour l’imagerie ?",
    ["Sans délai"],
    ["AIT", "Risque d’AVC dans les 48 heures"],
    "Repère",
    "IRM avec séquence de diffusion.",
    ("HAS · AVC : prise en charge précoce, 2009, et thrombectomie, 2018", "https://www.has-sante.fr"), saisie=unique("+Sans délai", "Dans le mois", "Sous 3 mois", "Sur rendez-vous lointain")))
C(Carte("v70-091-27", "091-07", "signes", "Déficit neurologique", "unique", 7,
    "Hémiplégie touchant autant face, bras et jambe : quel siège ?",
    ["Capsule interne"],
    ["Déficit proportionnel", "Moteur pur"],
    "Anatomie",
    "Infarctus lacunaire fréquent.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Capsule interne", "Queue de cheval", "Moelle cervicale", "Plexus brachial")))
C(Carte("v70-091-28", "091-08", "signes", "Déficit neurologique", "unique", 7,
    "Douleur violente de l’épaule puis paralysie du bras : quel syndrome ?",
    ["Parsonage-Turner"],
    ["Après une infection ou un vaccin", "Scapula décollée"],
    "Sémiologie",
    "Névralgie amyotrophiante.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Parsonage-Turner", "Brown-Séquard", "Lambert-Eaton", "Horner")))
C(Carte("v70-091-29", "091-08", "signes", "Déficit neurologique", "unique", 7,
    "Paralysie descendante avec diplopie et mydriase : quelle intoxication ?",
    ["Botulisme"],
    ["Bouche sèche", "Conserves maison"],
    "Sémiologie",
    "Guillain-Barré : plutôt ascendante.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Botulisme", "Tétanos", "Plomb", "Organophosphorés")))
C(Carte("v70-091-30", "091-12", "etiologies", "Déficit neurologique", "unique", 7,
    "Paralysie des membres au réveil après un repas sucré : quel trouble ionique ?",
    ["Hypokaliémie"],
    ["Accès répétés", "Hyperthyroïdie possible"],
    "Étiologie",
    "Paralysie périodique.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Hypokaliémie", "Hyponatrémie", "Hypercalcémie", "Hypophosphorémie seule")))
C(Carte("v71-091-01", "091-12", "mecanismes", "AIT de bas débit", "unique", 9,
    "Déficit transitoire à chaque baisse de tension, carotide presque occluse : quel mécanisme ?",
    ["Hémodynamique"],
    ["Lever, repas, douche chaude", "Répétitif"],
    "Mécanisme",
    "Le débit cérébral dépend de la pression. Il ne faut pas trop baisser la tension avant de traiter la sténose.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Hémodynamique", "Embolique", "Migraineux", "Épileptique")))
C(Carte("v71-091-02", "091-12", "maladies", "Microsaignements", "unique", 8,
    "Microsaignements lobaires multiples à l’IRM du sujet âgé : quelle maladie des petits vaisseaux ?",
    ["Angiopathie amyloïde"],
    ["Hémosidérose corticale", "Hématomes lobaires"],
    "Maladie",
    "Les anticoagulants y sont dangereux. Les épisodes sensitifs brefs miment des AIT.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Angiopathie amyloïde", "Vascularite à ANCA", "CADASIL", "Moyamoya")))
C(Carte("v71-091-03", "091-12", "biologie", "Paralysie périodique", "unique", 10,
    "Thyrotoxicose et paralysies transitoires des membres : quel trouble ionique ?",
    ["Hypokaliémie"],
    ["Homme d’origine asiatique", "Repos après effort"],
    "Trouble",
    "Le potassium entre brutalement dans les cellules. La supplémentation est prudente, à cause d’un rebond.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Hypokaliémie", "Hyponatrémie", "Hypocalcémie", "Hyperkaliémie")))
C(Carte("v71-091-04", "091-08", "signes", "Main du samedi soir", "unique", 3,
    "Main tombante après un sommeil trop lourd : quel nerf ?",
    ["Radial"],
    ["Gouttière de l’humérus", "Triceps intact"],
    "Nerf",
    "La récupération est complète en quelques semaines.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Radial", "Médian", "Ulnaire", "Axillaire")))
C(Carte("v71-091-05", "091-08", "maladies", "Ventre, urines et nerfs", "unique", 8,
    "Douleur du ventre, urines porto, faiblesse des membres : quelle maladie ?",
    ["Porphyrie aiguë"],
    ["Médicaments déclenchants", "Hémine"],
    "Maladie",
    "On dose porphobilinogène et ALA sur des urines à l’abri de la lumière.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Porphyrie aiguë", "Saturnisme", "Botulisme", "Maladie de Crohn")))
C(Carte("v71-091-06", "091-08", "maladies", "Épaule puis bras", "unique", 7,
    "Quelle névralgie du plexus brachial suit parfois un vaccin ou un virus ?",
    ["Parsonage-Turner"],
    ["Névralgie amyotrophiante", "Omoplate décollée"],
    "Syndrome",
    "La douleur dure deux semaines, l’amyotrophie des mois. Pas de chirurgie.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Parsonage-Turner", "Pancoast-Tobias", "Guillain-Barré", "Brown-Séquard")))
C(Carte("v71-091-07", "091-08", "maladies", "Paralysie qui descend", "unique", 6,
    "Diplopie, bouche sèche, mydriase, puis bras faibles : quelle intoxication ?",
    ["Botulisme"],
    ["Conserves maison", "Conscience normale"],
    "Intoxication",
    "La toxine bloque l’acétylcholine. Antitoxine et réanimation.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Botulisme", "Tétanos", "Organophosphorés", "Saturnisme")))
C(Carte("v71-091-08", "091-08", "maladies", "Paralysie qui monte", "unique", 3,
    "Faiblesse qui monte des pieds aux bras, sans réflexes : quel diagnostic ?",
    ["Guillain-Barré"],
    ["Diarrhée récente", "Surveiller la respiration"],
    "Diagnostic",
    "Mesurer la capacité vitale : réanimation si elle chute.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Guillain-Barré", "Myasthénie", "Sclérose en plaques", "Poliomyélite")))
C(Carte("v71-091-09", "091-01", "signes", "Signe de Hoover positif", "unique", 4,
    "Faiblesse qui varie avec l’attention, signe de Hoover : quelle origine ?",
    ["Fonctionnelle"],
    ["Signes positifs, non simulation", "Kinésithérapie"],
    "Origine",
    "On explique le diagnostic au patient avec ses signes.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Fonctionnelle", "Vasculaire", "Médullaire", "Musculaire")))
C(Carte("v71-091-10", "091-01", "signes", "Rien de focal", "unique", 3,
    "Vigilance fluctuante sans déficit focal : de quel type est l’atteinte ?",
    ["Trouble cérébral diffus"],
    ["Cause métabolique ou toxique", "EEG ralenti"],
    "Type",
    "Un signe focal impose l’imagerie.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Trouble cérébral diffus", "Lésion focale de l’hémisphère", "Atteinte du nerf périphérique", "Section médullaire")))
C(Carte("v71-091-11", "091-04", "signes", "Muscles fondus, réflexes muets", "unique", 2,
    "Fasciculations et amyotrophie : quel étage du système nerveux ?",
    ["Atteinte périphérique"],
    ["Motoneurone, racine ou nerf", "Hypotonie"],
    "Étage",
    "L’ENMG précise le niveau exact.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Atteinte périphérique", "Atteinte pyramidale", "Atteinte cérébelleuse", "Atteinte extrapyramidale")))
C(Carte("v71-091-12", "091-04", "signes", "Le gros orteil se lève", "unique", 2,
    "Déficit prédominant aux extenseurs du bras avec trépidation : quelle origine ?",
    ["Centrale"],
    ["Voie pyramidale", "Spasticité"],
    "Origine",
    "Au membre inférieur, il prédomine sur les fléchisseurs.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Centrale", "Périphérique", "Musculaire", "Jonctionnelle")))
C(Carte("v71-091-13", "091-04", "signes", "Un seul territoire", "unique", 3,
    "Déficit en L5 avec douleur en bandelette : quel siège ?",
    ["Racine"],
    ["Hernie discale", "Trajet dans un dermatome"],
    "Siège",
    "Une hernie discale en est la cause la plus fréquente.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Racine", "Moelle", "Nerf sciatique entier", "Cortex moteur gauche")))
C(Carte("v71-091-14", "091-04", "signes", "Frotter la plante", "unique", 1,
    "Quel signe affirme une lésion pyramidale chez l’adulte ?",
    ["Babinski"],
    ["Extension lente du gros orteil", "Réflexes vifs"],
    "Signe",
    "Il est normal chez le nourrisson.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Babinski", "Lasègue", "Tinel", "Romberg labyrinthique")))
C(Carte("v71-091-15", "091-04", "signes", "Fatigué le soir", "unique", 3,
    "Ptosis et diplopie variables dans la journée : quel site est atteint ?",
    ["Jonction neuromusculaire"],
    ["Anticorps anti-RACh", "Test au glaçon"],
    "Site",
    "La stimulation répétitive montre un décrément.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Jonction neuromusculaire", "Corne antérieure", "Plexus brachial", "Capsule interne")))
C(Carte("v71-091-16", "091-04", "signes", "Un membre qui tombe comme un chiffon", "unique", 4,
    "Infarctus sylvien à la première heure : comment est le tonus du côté atteint ?",
    ["Souvent flasque au début"],
    ["Réflexes parfois abolis", "Spasticité secondaire"],
    "Tonus",
    "La spasticité s’installe en quelques semaines.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Souvent flasque au début", "Spastique d’emblée", "Raide en tuyau de plomb", "Variable selon la position")))
C(Carte("v71-091-17", "091-04", "signes", "La jambe a maigri", "unique", 2,
    "Dénervation d’un muscle : quel signe visible après quelques semaines ?",
    ["Amyotrophie"],
    ["Fasciculations", "Hypotonie"],
    "Signe",
    "Elle commence deux à trois semaines après la lésion.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Amyotrophie", "Pseudohypertrophie", "Contracture", "Myotonie")))
C(Carte("v71-091-18", "091-02", "biologie", "Le piège métabolique", "unique", 1,
    "Hémiplégie brutale : quel examen immédiat évite de traiter à tort un AVC ?",
    ["Glycémie capillaire"],
    ["Une goutte de sang", "Resucrage si besoin"],
    "Examen",
    "Une valeur basse mime tous les déficits.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Glycémie capillaire", "Dosage de la troponine", "Électroencéphalogramme", "Fond d’œil")))
C(Carte("v71-091-19", "091-02", "etiologies", "Il refuse d’appuyer", "unique", 3,
    "Membre qui ne bouge plus par douleur, force conservée : vers quelle origine s’orienter ?",
    ["Cause ostéoarticulaire"],
    ["Radiographie", "Réflexes présents"],
    "Origine",
    "Fracture, arthrite ou rupture tendineuse limitent le mouvement.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Cause ostéoarticulaire", "Atteinte d’une racine nerveuse", "Trouble de conversion", "Lésion du faisceau pyramidal")))
C(Carte("v71-091-20", "091-02", "maladies", "Une jambe de marbre", "unique", 2,
    "Impotence, jambe pâle et insensible depuis deux heures, fibrillation atriale : quel diagnostic ?",
    ["Ischémie aiguë de membre"],
    ["Pouls absents", "Six heures pour agir"],
    "Diagnostic",
    "La sensibilité perdue impose la revascularisation en urgence.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Ischémie aiguë de membre", "Thrombose veineuse profonde", "Sciatique paralysante", "Syndrome de la queue de cheval")))
C(Carte("v71-091-21", "091-02", "signes", "Un déficit qui ne colle pas", "unique", 4,
    "Faiblesse fonctionnelle d’une jambe : quel signe utilise l’extension involontaire de la hanche ?",
    ["Signe de Hoover"],
    ["Main sous le talon", "Trouble fonctionnel"],
    "Signe",
    "La force revient quand l’autre jambe se lève.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Signe de Hoover", "Signe de Babinski", "Signe de Lasègue", "Manœuvre de Barré")))
C(Carte("v71-091-22", "091-02", "maladies", "Ne plus lever les bras", "unique", 3,
    "70 ans, réveil raide des épaules, VS à 80, force normale : quelle maladie ?",
    ["Pseudopolyarthrite rhizomélique"],
    ["Dérouillage matinal", "Prednisone 15 mg"],
    "Maladie",
    "Une faible dose de prednisone soulage en deux jours.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Pseudopolyarthrite rhizomélique", "Myopathie cortisonique", "Syndrome de Guillain-Barré", "Polymyosite")))
C(Carte("v71-091-23", "091-05", "signes", "En chaussettes puis en gants", "unique", 2,
    "Hypoesthésie des deux pieds montant aux genoux, achilléens absents : quelle topographie ?",
    ["Polyneuropathie"],
    ["Longueur-dépendante", "Diabète, alcool"],
    "Topographie",
    "Les fibres les plus longues souffrent en premier.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Polyneuropathie", "Mononeuropathie multiple", "Syndrome médullaire", "Radiculopathie L5")))
C(Carte("v71-091-24", "091-05", "signes", "Suivre le trajet", "unique", 2,
    "Douleur de la fesse au gros orteil, releveur faible : quelle structure souffre ?",
    ["Racine nerveuse"],
    ["Impulsive à la toux", "L5"],
    "Structure",
    "La toux et la défécation l’aggravent.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Racine nerveuse", "Muscle fessier", "Cordon postérieur", "Nerf cutané du pied")))
C(Carte("v71-091-25", "091-05", "signes", "Visage à gauche, corps à droite", "unique", 3,
    "Paralysie du III gauche et déficit droit : quel étage du névraxe ?",
    ["Tronc cérébral"],
    ["Syndrome alterne", "Mésencéphale, pont, bulbe"],
    "Étage",
    "On parle de syndrome alterne.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Tronc cérébral", "Cortex frontal", "Moelle cervicale", "Capsule interne")))
C(Carte("v71-091-26", "091-05", "signes", "Il ignore sa gauche", "unique", 2,
    "Négligence spatiale gauche et déficit du bras gauche : quel hémisphère est atteint ?",
    ["Hémisphère droit"],
    ["Héminégligence", "Langage préservé"],
    "Hémisphère",
    "Le langage siège à gauche chez la plupart des droitiers.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Hémisphère droit", "Hémisphère gauche", "Hémisphères cérébelleux", "Les deux hémisphères")))
C(Carte("v71-091-27", "091-02", "etiologies", "Un faux déficit", "unique", 2,
    "Faux déficit moteur : quelle origine si la douleur bloque le mouvement ?",
    ["Cause ostéo-articulaire"],
    ["Réflexes symétriques", "Mobilisation passive pénible"],
    "Origine",
    "Une fracture ou une arthrite peut mimer une paralysie.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Cause ostéo-articulaire", "Cause centrale", "Cause radiculaire", "Cause musculaire primitive")))
C(Carte("v71-091-28", "091-03", "mecanismes", "Un diagnostic qui s’affirme", "unique", 2,
    "Tremblement qui cesse quand on compte à rebours : sur quoi fonde-t-on un trouble neurologique fonctionnel ?",
    ["Signes positifs"],
    ["Distractibilité, Hoover", "Annonce explicite au patient"],
    "Base",
    "La distractibilité et le Hoover en font partie.",
    ("Stone et al. · Functional neurological disorder, Lancet Neurol 2020", "https://doi.org/10.1016/S1474-4422(20)30145-8"), saisie=unique("+Signes positifs", "Exclusion de toute lésion", "IRM anormale", "Profil psychologique")))
C(Carte("v71-091-29", "091-03", "signes", "La jambe morte pousse quand même", "unique", 3,
    "Jambe dite paralysée : que sent la main sous le talon quand l’autre jambe se lève ?",
    ["Extension involontaire de la hanche déficitaire"],
    ["Force absente sur ordre, présente par réflexe", "Trouble fonctionnel"],
    "Définition",
    "La force est absente sur ordre, présente sans y penser.",
    ("Stone et al. · Functional neurological disorder, Lancet Neurol 2020", "https://doi.org/10.1016/S1474-4422(20)30145-8"), saisie=unique("+Extension involontaire de la hanche déficitaire", "Flexion du gros orteil sain", "Tremblement du mollet", "Rotation du bassin")))
C(Carte("v71-091-30", "091-11", "prises-en-charge", "Trois chiffres, deux chiffres", "unique", 1,
    "Visage asymétrique et bras lourd à domicile : quel numéro composer ?",
    ["15"],
    ["Heure du dernier moment normal", "Régulation médicale"],
    "Numéro",
    "Le médecin régulateur oriente vers le bon hôpital.",
    ("HAS · AVC : prise en charge précoce, 2009, et thrombectomie, 2018", "https://www.has-sante.fr"), saisie=unique("+15", "17", "18", "119")))
C(Carte("v71-091-31", "091-11", "prises-en-charge", "Pas les urgences les plus proches", "unique", 1,
    "AVC suspecté par le régulateur : vers quel service diriger le malade ?",
    ["Unité neurovasculaire"],
    ["Imagerie et thrombolyse sur place", "Prénotification"],
    "Destination",
    "Elle est prévenue pendant le transport.",
    ("HAS · AVC : prise en charge précoce, 2009, et thrombectomie, 2018", "https://www.has-sante.fr"), saisie=unique("+Unité neurovasculaire", "Maison médicale de garde", "Service de rééducation", "Clinique de chirurgie")))
C(Carte("v71-091-32", "091-11", "complications", "La faiblesse monte", "unique", 2,
    "Guillain-Barré avec fausses routes : quelle défaillance anticiper ?",
    ["Détresse respiratoire"],
    ["Capacité vitale répétée", "Réanimation proche"],
    "Défaillance",
    "La capacité vitale est mesurée plusieurs fois par jour.",
    ("HAS · AVC : prise en charge précoce, 2009, et thrombectomie, 2018", "https://www.has-sante.fr"), saisie=unique("+Détresse respiratoire", "Insuffisance rénale", "Hémorragie digestive", "Hépatite fulminante")))
C(Carte("v71-091-33", "091-11", "imagerie", "Endormi à 23 heures, paralysé à 7", "unique", 3,
    "AVC du réveil : quelles séquences aident à dater l’infarctus ?",
    ["IRM de diffusion et FLAIR"],
    ["Discordance entre les deux séquences", "Thrombolyse alors possible"],
    "Séquences",
    "Diffusion positive et FLAIR négatif : moins de 4 h 30 environ.",
    ("HAS · AVC : prise en charge précoce, 2009, et thrombectomie, 2018", "https://www.has-sante.fr"), saisie=unique("+IRM de diffusion et FLAIR", "Scanner sans injection seul", "Angiographie et EEG", "Scintigraphie et Doppler")))
C(Carte("v71-091-34", "091-11", "prises-en-charge", "Guéri, vraiment ?", "unique", 1,
    "AIT résolu en un quart d’heure : quelle attitude ?",
    ["Prise en charge en urgence"],
    ["Risque maximal dans les 48 heures", "Imagerie et antiagrégant"],
    "Conduite",
    "Un traitement immédiat réduit fortement le risque d’infarctus.",
    ("HAS · AVC : prise en charge précoce, 2009, et thrombectomie, 2018", "https://www.has-sante.fr"), saisie=unique("+Prise en charge en urgence", "Simple repos au domicile", "Rendez-vous dans trois mois", "Contrôle par téléphone")))
C(Carte("v71-091-35", "091-07", "signes", "Une faiblesse d’emprunt", "unique", 2,
    "Bras faible pendant deux heures après des convulsions : quel nom ?",
    ["Paralysie de Todd"],
    ["Régression complète", "Phase postcritique"],
    "Nom",
    "Si elle persiste, une imagerie cherche une lésion.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Paralysie de Todd", "Paralysie de Bell", "Paralysie périodique", "Paralysie pseudobulbaire")))
C(Carte("v71-091-36", "091-07", "biologie", "Le doigt avant le scanner", "unique", 1,
    "Hémiparésie brutale chez un diabétique : quelle anomalie du sang peut mimer un AVC ?",
    ["Hypoglycémie"],
    ["Glycémie capillaire", "Sueurs"],
    "Anomalie",
    "Le resucrage fait disparaître le déficit en quelques minutes.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Hypoglycémie", "Hyperuricémie", "Hypercholestérolémie", "Hypocalcémie")))
C(Carte("v71-091-37", "091-07", "germes", "La prise de contraste en anneau", "unique", 2,
    "Déficit qui s’aggrave en dix jours avec fièvre et sinusite : que craindre ?",
    ["Abcès cérébral"],
    ["IRM : anneau rehaussé", "Diffusion en hypersignal"],
    "Diagnostic",
    "On évite la ponction lombaire tant que l’imagerie n’est pas faite.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Abcès cérébral", "Migraine avec aura", "AIT", "Sclérose latérale amyotrophique")))
C(Carte("v71-091-38", "091-07", "signes", "Tout un côté, à parts égales", "unique", 2,
    "Visage, bras et jambe droits aussi faibles : où est la lésion ?",
    ["Capsule interne"],
    ["Déficit proportionnel", "Lacune chez l’hypertendu"],
    "Siège",
    "Une atteinte corticale prédomine sur la face et le bras ou sur la jambe.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Capsule interne", "Cortex pariétal", "Cervelet", "Moelle lombaire")))
C(Carte("v71-091-39", "091-10", "biologie", "Un doigt piqué d’abord", "unique", 1,
    "Aphasie brutale : à quoi sert le dextro avant l’imagerie ?",
    ["Éliminer une hypoglycémie"],
    ["Imitateur d’AVC", "Resucrage immédiat"],
    "But",
    "Un déficit focal peut disparaître dès la correction.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Éliminer une hypoglycémie", "Choisir le contraste", "Dater le déficit", "Prévoir une craniotomie")))
C(Carte("v71-091-40", "091-10", "imagerie", "Une cause à chercher dans le cœur", "unique", 3,
    "Infarctus cérébral cryptogénique à 35 ans : quelle imagerie cardiaque discuter ?",
    ["Échographie transœsophagienne"],
    ["Foramen ovale perméable", "Sonde avalée"],
    "Examen",
    "L’épreuve de contraste révèle un passage entre les oreillettes.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Échographie transœsophagienne", "Coronarographie", "Scintigraphie myocardique", "Radiographie de face")))
C(Carte("v71-091-41", "091-12", "signes", "Tout de suite au maximum", "unique", 2,
    "Quel début est un argument pour un AIT, contre une aura migraineuse ?",
    ["Un début brutal maximal d’emblée"],
    ["Terrain vasculaire", "Signes négatifs"],
    "Début",
    "L’aura migraineuse, elle, s’étend de proche en proche.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Un début brutal maximal d’emblée", "Un début progressif sur 20 minutes", "Un début au réveil après cauchemar", "Un début rythmé par les saisons")))
C(Carte("v71-091-42", "091-08", "scores", "Souffler dans l’appareil", "unique", 2,
    "Syndrome de Guillain-Barré : quelle mesure surveille-t-on au lit ?",
    ["La capacité vitale"],
    ["Intubation si < 20 mL/kg", "Déglutition"],
    "Mesure",
    "L’intubation se décide avant l’hypercapnie.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+La capacité vitale", "La diurèse horaire", "La pression oculaire", "La clairance")))
C(Carte("v71-091-43", "091-08", "signes", "Le marteau tranche", "unique", 2,
    "Déficit moteur récent : quel argument plaide pour une atteinte centrale ?",
    ["Des réflexes ostéotendineux vifs"],
    ["Babinski", "Spasticité"],
    "Argument",
    "Au début, l’atteinte centrale peut être flasque.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Des réflexes ostéotendineux vifs", "Une aréflexie", "Des fasciculations", "Un déficit tronculaire")))
C(Carte("v71-091-44", "091-06", "prises-en-charge", "L’horloge tourne déjà", "unique", 6,
    "AIT de ce matin, examen redevenu normal : quand faire l’IRM ?",
    ["Sans délai"],
    ["Filière UNV", "Risque à 48 heures"],
    "Moment",
    "Le risque d’infarctus est maximal les premiers jours.",
    ("HAS · AVC : prise en charge précoce, 2009, et thrombectomie, 2018", "https://www.has-sante.fr"), saisie=unique("+Sans délai", "Sous une semaine", "Au prochain épisode", "À trois mois")))
C(Carte("v71-091-45", "091-09", "biologie", "Paralysé après les pâtes", "unique", 7,
    "Paralysie périodique familiale, accès au réveil : que montre l’ionogramme ?",
    ["Un potassium bas"],
    ["Thyrotoxicose", "Homme jeune"],
    "Anomalie",
    "Un repas riche en glucides stimule l’insuline, qui fait entrer l’ion dans la cellule.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Un potassium bas", "Un sodium haut", "Un chlore bas", "Un magnésium haut")))
C(Carte("v71-091-46", "091-09", "maladies", "Les paupières du soir", "unique", 6,
    "Faiblesse qui s’aggrave au fil de la journée, dysphonie : quelle maladie ?",
    ["Une myasthénie"],
    ["Anti-RAC", "Thymus"],
    "Maladie",
    "Le test au glaçon et la stimulation répétitive aident au diagnostic.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Une myasthénie", "Une sclérose latérale amyotrophique", "Une polyneuropathie", "Une myélite")))
C(Carte("v71-091-47", "091-09", "signes", "Le marteau rassure", "unique", 6,
    "Atteinte de la jonction neuromusculaire post-synaptique : que donne le marteau ?",
    ["Des réflexes ostéotendineux normaux"],
    ["Pas de trouble sensitif", "Fatigabilité"],
    "Résultat",
    "Ils sont en revanche diminués dans le Lambert-Eaton.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Des réflexes ostéotendineux normaux", "Un signe de Babinski", "Un clonus de la rotule", "Une aréflexie complète")))
C(Carte("v71-091-48", "091-06", "imagerie", "Un niveau sur le tronc", "unique", 6,
    "Ne plus sentir sous le nombril et ne plus marcher : quelle imagerie ?",
    ["IRM médullaire"],
    ["Dans les heures", "Sphincters"],
    "Imagerie",
    "Le chirurgien doit être prévenu en parallèle.",
    ("HAS · AVC : prise en charge précoce, 2009, et thrombectomie, 2018", "https://www.has-sante.fr"), saisie=unique("+IRM médullaire", "IRM cérébrale", "Scanner lombaire", "Échographie abdominale")))
C(Carte("v71-091-49", "091-06", "imagerie", "Chaque minute compte", "unique", 6,
    "Alerte thrombolyse : quelle imagerie est préférée en France ?",
    ["IRM cérébrale"],
    ["Diffusion", "Mismatch FLAIR"],
    "Imagerie",
    "Le scanner avec angioscanner convient si elle est indisponible.",
    ("HAS · AVC : prise en charge précoce, 2009, et thrombectomie, 2018", "https://www.has-sante.fr"), saisie=unique("+IRM cérébrale", "EEG", "Radiographie du crâne", "Scintigraphie cérébrale")))
C(Carte("v71-091-50", "091-06", "biologie", "Des protéines sans cellules", "unique", 6,
    "Guillain-Barré suspecté : quel examen cherche une dissociation albuminocytologique ?",
    ["Ponction lombaire"],
    ["Protéinorachie", "Normale la première semaine"],
    "Examen",
    "L’ENMG et la capacité vitale complètent le bilan.",
    ("HAS · AVC : prise en charge précoce, 2009, et thrombectomie, 2018", "https://www.has-sante.fr"), saisie=unique("+Ponction lombaire", "Biopsie musculaire", "Électroencéphalogramme", "Scanner cérébral")))
C(Carte("v71-091-51", "091-07", "etiologies", "Trop jeune pour un AVC", "unique", 6,
    "Déficit central récent à 28 ans, pas d’ischémie à l’IRM : quelle maladie évoquer ?",
    ["Une sclérose en plaques"],
    ["Installation en quelques jours", "Hypersignaux"],
    "Maladie",
    "Une hypoglycémie se vérifie d’abord au doigt.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Une sclérose en plaques", "Une maladie de Parkinson", "Une sclérose latérale", "Une myasthénie")))
C(Carte("v71-091-52", "091-09", "signes", "Une phrase à deux temps", "unique", 5,
    "Myasthénie qui s’aggrave en quelques heures, toux inefficace : quel niveau de gravité ?",
    ["Une crise menaçante"],
    ["Encombrement", "Transfert en réanimation"],
    "Risque",
    "Une dyspnée ou une chute de la tête ont la même gravité.",
    ("Collège des enseignants de neurologie · Référentiel, item 91", "https://www.cen-neurologie.fr"), saisie=unique("+Une crise menaçante", "Une poussée bénigne", "Une rémission", "Un effet placebo")))
