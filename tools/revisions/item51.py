"""Item 51 · Troubles de la miction chez l’enfant."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNPU = ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 51 Troubles de la miction", "https://www.sfpediatrie.com")
ICCS = ("ICCS · Standardisation de la terminologie des troubles du bas appareil urinaire de l’enfant (Austin 2016), doi:10.1002/nau.22751", "https://doi.org/10.1002/nau.22751")

LOT = Lot(items=[51], theme={51: "ped"}, icone={51: "child"}, etiquette={51: "Troubles mictionnels de l’enfant"})
C = LOT.cartes.append

C(Carte("mict-clinique", "51-01", "signes", "Enquête clinique d’un trouble mictionnel", "multi", 2,
    "Éléments de l’enquête clinique devant un trouble mictionnel de l’enfant ?",
    ["Calendrier mictionnel"],
    ["Transit", "Rachis"],
    "Recueil",
    "Enquête clinique : âge d’acquisition de la propreté, caractère primaire ou secondaire, diurne ou nocturne, fréquence et volume des mictions (calendrier mictionnel sur plusieurs jours), urgenturie, manœuvres de retenue, jet, fuites, apports hydriques, transit (constipation, encoprésie), infections urinaires, retentissement psychologique, contexte familial. Examen : organes génitaux externes, méat, abdomen (globe, fécalome), région lombo-sacrée (fossette, touffe de poils, angiome : dysraphisme occulte), examen neurologique des membres inférieurs, pression artérielle, croissance.",
    CNPU, saisie=multiple("+Calendrier mictionnel", "+Recherche d’une constipation", "+Examen de la région lombo-sacrée", "+Examen neurologique des membres inférieurs", "Toucher rectal", "Cystoscopie d’emblée")))
C(Carte("mict-examens", "51-02", "biologie", "Examens paracliniques", "truefalse", 2,
    "Vrai ou faux sur les examens devant un trouble mictionnel de l’enfant ?",
    ["Bandelette urinaire en première intention"],
    ["Échographie", "Débitmétrie"],
    "Bandelette",
    "Première intention : bandelette urinaire (glycosurie d’un diabète, leucocytes et nitrites d’une infection, densité basse d’une polyurie). Selon le contexte : ECBU, échographie de l’appareil urinaire avec mesure du résidu post-mictionnel et de l’épaisseur vésicale, débitmétrie (aspect du jet). En deuxième intention : bilan urodynamique, cystographie rétrograde (infections fébriles), IRM médullaire (signes neurologiques ou cutanés lombo-sacrés). L’énurésie isolée ne nécessite aucun examen en dehors de la bandelette.",
    CNPU, saisie=vrai_faux("V La bandelette urinaire est l’examen de première intention | Le bilan urodynamique est l’examen de première intention", "V L’IRM médullaire se discute devant des signes neurologiques | L’IRM médullaire est inutile même avec des signes neurologiques", "F Un bilan urodynamique est systématique | Un bilan urodynamique n’est pas systématique", "F L’énurésie isolée impose une échographie rénale | L’énurésie isolée ne nécessite pas d’échographie rénale")))
C(Carte("mict-orientation", "51-03", "etiologies", "Orientation diagnostique", "match", 2,
    "Associez chaque tableau à son orientation diagnostique.",
    ["Fuites nocturnes isolées → énurésie"],
    ["Diurne", "Neurologique"],
    "Orienter",
    "Orientation : énurésie (mictions nocturnes complètes involontaires après 5 ans, sans trouble diurne : monosymptomatique) ; hyperactivité vésicale ou instabilité vésicale (urgenturie, pollakiurie, fuites diurnes, manœuvres de retenue) ; dysfonctionnement vésico-sphinctérien (dyssynergie, mictions en plusieurs temps, infections, constipation) ; vessie neurologique (spina bifida, dysraphisme, rétention, dribble permanent) ; uropathie (valves de l’urètre postérieur chez le garçon : jet faible, globe) ; polyurie (diabète sucré ou insipide, potomanie) ; abouchement ectopique de l’uretère chez la fille (fuites permanentes avec mictions normales).",
    CNPU, saisie=appariement(("Fuites nocturnes isolées après 5 ans", "Énurésie"), ("Urgenturie et manœuvres de retenue", "Hyperactivité vésicale"), ("Fille, fuites permanentes, mictions normales", "Uretère ectopique"), ("Garçon, jet faible et globe", "Valves de l’urètre postérieur"))))
C(Carte("mict-associes", "51-04", "complications", "Troubles associés", "multi", 2,
    "Troubles fréquemment associés aux troubles mictionnels de l’enfant ?",
    ["Constipation"],
    ["Complications infectieuses", "Troubles neurodéveloppementaux"],
    "Cause digestive",
    "Troubles associés : constipation et encoprésie (dysfonctionnement vésico-intestinal, à traiter en premier), infections urinaires récidivantes, reflux vésico-urétéral, troubles du sommeil et apnées obstructives (énurésie), trouble du déficit de l’attention avec hyperactivité, troubles anxieux, retentissement sur l’estime de soi et la vie sociale. Rechercher une maltraitance ou un abus sexuel devant une énurésie secondaire brutale.",
    CNPU, saisie=multiple("+Constipation", "+Infections urinaires récidivantes", "+TDAH", "+Apnées du sommeil", "Hypothyroïdie", "Myopie")))
C(Carte("mict-instabilite", "51-05", "signes", "Diagnostic d’une hyperactivité vésicale", "single", 2,
    "Signe évocateur d’une instabilité vésicale chez l’enfant ?",
    ["Accroupissement avec talon sur le périnée"],
    ["Urgenturie", "Manœuvre de retenue"],
    "Manœuvres de retenue",
    "Instabilité (hyperactivité) vésicale : urgenturies, pollakiurie, fuites diurnes de petit volume, manœuvres de retenue (accroupissement avec le talon sur le périnée, croisement des jambes, signe de la révérence de Vincent), souvent chez la fille de 5 à 9 ans. Diagnostic clinique, aidé du calendrier mictionnel ; échographie (épaississement vésical, résidu) et bilan urodynamique seulement si résistance au traitement. Traitement : urothérapie (mictions régulières, posture, hydratation), traitement de la constipation, anticholinergique (oxybutynine) en cas d’échec.",
    ICCS, saisie=unique("+Talon sur le périnée", "Fuites nocturnes isolées", "Jet faible avec globe vésical", "Fuites permanentes sans besoin")))
C(Carte("mict-enuresie", "51-06", "maladies", "Énurésie primaire", "truefalse", 1,
    "Vrai ou faux sur l’énurésie primaire de l’enfant ?",
    ["Diagnostic retenu après 5 ans"],
    ["Monosymptomatique", "Alarme"],
    "5 ans",
    "Énurésie : miction involontaire et inconsciente pendant le sommeil chez un enfant de plus de 5 ans, au moins une fois par mois (sévère si plusieurs fois par semaine). Primaire si l’enfant n’a jamais été propre la nuit plus de 6 mois ; secondaire sinon (rechercher un événement de vie, une infection, un diabète). Monosymptomatique si aucun trouble diurne. Fréquente (environ 10 % à 5 ans, guérison spontanée de 15 % par an), prédominance masculine, caractère familial. Mécanismes : polyurie nocturne (défaut de sécrétion nocturne d’ADH), faible capacité vésicale nocturne, trouble de l’éveil. Traitement après 6-7 ans si gêne : règles hygiéno-diététiques, alarme, desmopressine.",
    CNPU, saisie=vrai_faux("V Le diagnostic est retenu après 5 ans | Le diagnostic est retenu dès 2 ans", "V L’alarme et la desmopressine sont des traitements possibles | L’alarme et la desmopressine sont contre-indiquées", "F Elle impose une échographie rénale systématique | Elle ne nécessite pas d’échographie rénale systématique", "F Elle est plus fréquente chez la fille | Elle est plus fréquente chez le garçon")))

# --- variantes 2026-12 ---
C(Carte("mict-w-clin", "51-01", "signes", "Enquête clinique", "single", 6,
    "Trouble mictionnel de l’enfant : outil clé de l’enquête clinique ?",
    ["Calendrier mictionnel"],
    ["Fréquence", "Volumes", "Plusieurs jours"],
    "Recueil à domicile",
    "Enquête : calendrier mictionnel (fréquence, volumes, fuites, boissons), recherche de constipation, examen du rachis et des organes génitaux, examen neurologique des membres inférieurs, BU.",
    CNPU, saisie=unique("+Calendrier mictionnel", "Cystographie mictionnelle", "Scintigraphie rénale", "Bilan urodynamique invasif en première intention")))
C(Carte("mict-w-enu", "51-06", "signes", "Énurésie primaire", "single", 6,
    "Enfant de {6-10} ans, mouille son lit la nuit, jamais sec, journées normales : diagnostic ?",
    ["Énurésie primaire isolée"],
    ["Nocturne", "Pas de trouble diurne", "Absence de période sèche"],
    "Monosymptomatique",
    "Énurésie : mictions involontaires pendant le sommeil après 5 ans ; primaire si l’enfant n’a jamais été propre la nuit 6 mois ; isolée si pas de trouble diurne. Bilan : interrogatoire, examen, BU.",
    ICCS, saisie=unique("+Énurésie primaire isolée", "Énurésie secondaire", "Vessie neurologique", "Instabilité vésicale avec fuites diurnes")))
C(Carte("mict-w-orient", "51-03", "signes", "Orientation diagnostique", "single", 6,
    "Fuites urinaires de l’enfant avec anomalie du pli interfessier : orientation ?",
    ["Dysraphie spinale"],
    ["Rachis", "IRM médullaire", "Fossette sacrée"],
    "Cause neurologique",
    "Signes d’alerte : anomalie cutanée lombo-sacrée (fossette, touffe de poils, angiome), troubles neurologiques des membres inférieurs, jet faible chez le garçon, infections urinaires fébriles.",
    CNPU, saisie=unique("+Dysraphie spinale", "Énurésie isolée", "Constipation simple", "Mictions retenues par anxiété scolaire")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("mict-j-cl1", "051-01", "signes", "Trouble mictionnel : examen", "multi", 5,
    "Trouble mictionnel de l’enfant : éléments de l’examen clinique ?",
    ["Organes génitaux externes", "Région lombo-sacrée", "Examen neurologique des membres inférieurs"],
    ["Fossette", "Méat"],
    "Examen",
    "L’enquête clinique associe interrogatoire (calendrier mictionnel, constipation, fuites), examen des organes génitaux externes, de la région lombo-sacrée (fossette, touffe de poils : dysraphisme) et examen neurologique des membres inférieurs.",
    CNPU, saisie=multiple("+Organes génitaux externes", "+Région lombo-sacrée", "+Examen neurologique des membres inférieurs", "Fond d’œil dilaté", "Auscultation cardiaque prolongée")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("mict-g-or1", "051-03", "etiologies", "Trouble mictionnel : dysurie", "single", 5,
    "Homme, jet faible, poussée abdominale, gouttes retardataires : orientation ?",
    ["Obstruction sous-vésicale"],
    ["Vidange", "Prostate"],
    "Orientation",
    "Démarche devant un trouble mictionnel : distinguer symptômes de remplissage (pollakiurie, urgenturie), de vidange (dysurie, jet faible) et post-mictionnels ; dysurie de l’homme âgé : obstruction (HBP, sténose) ; calendrier mictionnel, ECBU, débitmétrie, résidu.",
    CNPU, saisie=unique("+Obstruction sous-vésicale", "Hyperactivité vésicale isolée", "Incontinence d’effort pure", "Polyurie osmotique")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("mict-f-enu1", "051-06", "methodologie", "Énurésie : traitement", "single", 5,
    "Énurésie primaire isolée : âge à partir duquel un traitement est proposé si gêne ?",
    ["6-7 ans"],
    ["Motivation", "Âge"],
    "Prise en charge",
    "Énurésie : mictions involontaires et inconscientes pendant le sommeil chez un enfant de plus de 5 ans ; primaire si jamais sec 6 mois ; isolée si pas de symptômes diurnes ; règles hygiéno-diététiques, calendrier, traitement (alarme, desmopressine) après 6-7 ans si gêne.",
    ICCS, saisie=unique("+6-7 ans", "2 ans", "12 ans", "3 ans")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("mict-t-inst1", "051-05", "signes", "Instabilité vésicale de l’enfant", "multiple", 4,
    "Hyperactivité vésicale de l’enfant : signes ?",
    ["Urgenturies", "Manœuvres de retenue", "Fuites diurnes de petit volume"],
    ["Fille", "Calendrier"],
    "Diagnostic",
    "Souvent chez la fille de 5 à 9 ans : urgenturies, pollakiurie, fuites diurnes de petit volume, manœuvres de retenue (croisement des jambes, accroupissement) ; diagnostic clinique aidé du calendrier mictionnel ; bilan urodynamique seulement si résistance au traitement.",
    ICCS, saisie=multiple("+Urgenturies", "+Manœuvres de retenue", "+Fuites diurnes de petit volume", "Jet faible et continu", "Fièvre")))
C(Carte("mict-t-inst2", "051-05", "imagerie", "Bilan de l’instabilité vésicale", "truefalse", 4,
    "Instabilité vésicale de l’enfant : vrai ou faux ?",
    ["Évaluer"],
    ["Clinique", "Résistance"],
    "Examens",
    "Diagnostic clinique, aidé du calendrier mictionnel ; ECBU ou bandelette ; bilan urodynamique seulement si résistance au traitement.",
    ICCS, saisie=vrai_faux("V Calendrier mictionnel utile | Calendrier mictionnel sans intérêt", "V Urodynamique si échec du traitement | Urodynamique en première intention", "V Bandelette urinaire réalisée | Analyse d’urine inutile")))
C(Carte("mict-t-inst3", "051-05", "signes", "Manœuvres de retenue", "single", 4,
    "Fillette qui croise les jambes : évoquer ?",
    ["Hyperactivité vésicale"],
    ["Fuites", "Urgence"],
    "Diagnostic",
    "Le croisement des jambes, l’accroupissement (signe de Vincent) sont des manœuvres de retenue typiques de l’hyperactivité vésicale.",
    ICCS, saisie=unique("+Hyperactivité vésicale", "Valves de l’urètre", "Énurésie nocturne isolée", "Reflux vésico-urétéral")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("mict-o-con1", "051-04", "prises-en-charge", "Constipation et énurésie", "unique", 3,
    "Énurésie et constipation associées : quoi traiter d’abord ?",
    ["Le transit"],
    ["Rectum", "Vessie"],
    "Priorité",
    "La constipation (rectum distendu comprimant la vessie) entretient les troubles mictionnels : elle est traitée en premier (macrogol, règles hygiéno-diététiques), puis on réévalue l’énurésie.",
    CNPU, saisie=unique("+Le transit", "L’énurésie par desmopressine", "L’énurésie par alarme", "Les deux par oxybutynine")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("mict-a-exa1", "051-02", "biologie", "Bandelette et trouble mictionnel", "match", 3,
    "Résultat de bandelette et orientation : appariez.",
    ["Appariement"],
    ["Urine", "Enfant"],
    "Bandelette",
    "Bandelette urinaire : glycosurie d’un diabète, nitrites d’une infection, densité basse d’une polyurie (diabète insipide). Échographie de l’appareil urinaire avec mesure du résidu post-mictionnel et de l’épaisseur vésicale ; examen des signes cutanés lombo-sacrés (dysraphisme).",
    CNPU, saisie=appariement(("Glycosurie", "Diabète"), ("Nitrites", "Infection urinaire"), ("Densité basse", "Polyurie"))))

# --- couverture 2026-12 (vague 24) ---
C(Carte("mict-n2-enu1", "051-06", "maladies", "Énurésie primaire", "truefalse", 3,
    "Énurésie : définitions et âge, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Nuit"],
    "Définition",
    "Énurésie : mictions involontaires et inconscientes pendant le sommeil après 5 ans ; sévère si plusieurs fois par semaine ; monosymptomatique si aucun trouble diurne ; mécanismes : polyurie nocturne, faible capacité vésicale nocturne, trouble de l’éveil ; guérison spontanée de 15 % par an.",
    ICCS, saisie=vrai_faux("V Après 5 ans | Après 2 ans", "V Monosymptomatique sans trouble diurne | Monosymptomatique avec fuites diurnes", "V Guérison spontanée ≈ 15 % par an | Guérison spontanée exceptionnelle")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("mict-q2-enq1", "051-01", "signes", "Trouble mictionnel de l’enfant : interrogatoire", "multiple", 2,
    "Trouble mictionnel de l’enfant : éléments d’interrogatoire ?",
    ["Âge d’acquisition de la propreté", "Manœuvres de retenue", "Apports hydriques", "Constipation"],
    ["Vessie", "Enfant"],
    "Interrogatoire",
    "Enquête clinique : âge d’acquisition de la propreté, caractère primaire ou secondaire, calendrier mictionnel, manœuvres de retenue, apports hydriques, constipation, infections urinaires, contexte psychologique ; examen lombo-sacré et neurologique.",
    CNPU, saisie=multiple("+Âge d’acquisition de la propreté", "+Manœuvres de retenue", "+Apports hydriques", "+Constipation", "Groupe sanguin", "Vaccination BCG")))
C(Carte("mict-q2-ori1", "051-03", "etiologies", "Trouble mictionnel organique", "multiple", 3,
    "Trouble mictionnel de l’enfant : signes d’une cause organique ?",
    ["Anomalie cutanée lombo-sacrée", "Troubles neurologiques des membres inférieurs", "Mictions en plusieurs temps", "Infections urinaires fébriles"],
    ["Vessie", "Moelle"],
    "Organique",
    "Évoquer une cause neurologique (dysraphisme) ou malformative (valves de l’urètre postérieur) : anomalie cutanée lombo-sacrée, troubles neurologiques des membres inférieurs, jet faible, mictions en plusieurs temps, fuites permanentes, infections urinaires fébriles. Sinon : dysfonctionnement vésico-sphinctérien fonctionnel.",
    CNPU, saisie=multiple("+Anomalie cutanée lombo-sacrée", "+Troubles neurologiques des membres inférieurs", "+Mictions en plusieurs temps", "+Infections urinaires fébriles", "Énurésie nocturne isolée", "Fuites lors des fous rires")))

# --- couverture 2026-12 (vague 30) ---

# --- couverture 2026-12 (vague 34) ---
C(Carte("mict-b3-enq1", "051-01", "signes", "Trouble mictionnel de l’enfant : examen", "multiple", 2,
    "Trouble mictionnel de l’enfant : zones à examiner ?",
    ["Région lombosacrée", "Organes génitaux externes", "Examen neurologique"],
    ["Vessie", "Enfant"],
    "Zones",
    "L’enquête clinique associe interrogatoire (âge d’acquisition de la propreté, caractère primaire ou secondaire, infections urinaires, constipation, contexte familial, retentissement psychologique), calendrier mictionnel et examen (organes génitaux externes, région lombosacrée : fossette, touffe de poils, examen neurologique des membres inférieurs).",
    CNPU, saisie=multiple("+Région lombosacrée", "+Organes génitaux externes", "+Examen neurologique", "Fond d’œil", "Auscultation cardiaque")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("mict-c3-enu1", "051-06", "mecanismes", "Énurésie : mécanismes", "multiple", 2,
    "Énurésie primaire isolée : mécanismes ?",
    ["Défaut d’ADH nocturne", "Capacité vésicale nocturne faible", "Trouble de l’éveil"],
    ["Enfant", "Nuit"],
    "Mécanismes",
    "Énurésie : mictions involontaires inconscientes pendant le sommeil chez un enfant de plus de 5 ans ; sévère si plusieurs fois par semaine ; mécanismes : polyurie nocturne par défaut de sécrétion nocturne d’ADH, faible capacité vésicale nocturne, trouble de l’éveil ; traitement : règles hygiéno-diététiques, alarme, desmopressine.",
    ICCS, saisie=multiple("+Défaut d’ADH nocturne", "+Capacité vésicale nocturne faible", "+Trouble de l’éveil", "Infection urinaire chronique", "Malformation vésicale constante")))
C(Carte("mict-c3-or1", "051-03", "etiologies", "Trouble mictionnel : causes organiques", "multiple", 2,
    "Trouble mictionnel de l’enfant : causes organiques à rechercher ?",
    ["Diabète sucré", "Dysraphie spinale", "Uretère ectopique"],
    ["Vessie", "Enfant"],
    "Organique",
    "Démarche : distinguer symptômes de remplissage et de vidange ; énurésie isolée, dysfonctionnement vésico-sphinctérien fonctionnel ; causes organiques : dysraphie (touffe de poils, fossette lombosacrée), valves de l’urètre, uretère ectopique, diabète sucré (polyurie) ; dysurie de l’homme âgé : obstacle prostatique.",
    CNPU, saisie=multiple("+Diabète sucré", "+Dysraphie spinale", "+Uretère ectopique", "Constipation isolée", "Myopie")))

# --- couverture 2026-12 (vague 37) ---

# --- couverture 2026-12 (vague 41) ---
C(Carte("mict-i3-int1", "051-01", "signes", "Trouble mictionnel de l’enfant : interrogatoire", "multiple", 2,
    "Enfant qui mouille sa culotte : questions et examen à faire ?",
    ["Âge d’acquisition de la propreté", "Manœuvres de retenue", "Touffe de poils lombosacrée"],
    ["Enfant", "Vessie"],
    "Enquête",
    "Enquête clinique : âge d’acquisition de la propreté, caractère primaire ou secondaire, manœuvres de retenue, constipation, infections urinaires, contexte familial, retentissement psychologique ; examen : fosse lombaire, organes génitaux, rachis (touffe de poils, fossette : dysraphisme), examen neurologique des membres inférieurs.",
    ICCS, saisie=multiple("+Âge d’acquisition de la propreté", "+Manœuvres de retenue", "+Touffe de poils lombosacrée", "Groupe sanguin", "Rang dans la fratrie")))
C(Carte("mict-i3-orient1", "051-03", "maladies", "Trouble mictionnel : orientation", "match", 2,
    "Associer chaque situation à son orientation",
    ["Appariement"],
    ["Enfant", "Vessie"],
    "Orientation",
    "Énurésie : mictions nocturnes complètes involontaires après 5 ans ; dysfonctionnement vésico-sphinctérien fonctionnel : urgenturies, manœuvres de retenue ; causes organiques : valves de l’urètre postérieur chez le garçon (jet faible), spina bifida occulta (touffe de poils), uretère ectopique chez la fille (fuites permanentes).",
    ICCS, saisie=appariement(("Mictions nocturnes complètes après 5 ans", "Énurésie"), ("Jet faible du garçon", "Valves de l’urètre postérieur"), ("Fuites permanentes de la fille", "Uretère ectopique"), ("Touffe de poils lombaire", "Dysraphisme spinal"))))

# --- couverture 2026-12 (vague 42) ---
C(Carte("mict-j3-ass1", "051-04", "maladies", "Troubles mictionnels : troubles associés", "multiple", 3,
    "Troubles mictionnels de l’enfant : troubles associés à rechercher ?",
    ["Constipation", "Infections urinaires récidivantes", "TDAH"],
    ["Vessie", "Enfant"],
    "Associés",
    "Troubles associés : constipation (rectum distendu comprimant la vessie, dysfonctionnement vésico-intestinal qui entretient les troubles mictionnels), infections urinaires récidivantes, reflux vésico-urétéral, trouble du déficit de l’attention avec hyperactivité, troubles du sommeil ; évoquer un abus sexuel devant une énurésie secondaire brutale.",
    ICCS, saisie=multiple("+Constipation", "+Infections urinaires récidivantes", "+TDAH", "Hypothyroïdie congénitale", "Myopie")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("mict-n3-enq1", "051-01", "signes", "Trouble mictionnel de l’enfant : enquête", "multiple", 2,
    "Trouble mictionnel de l’enfant : éléments d’enquête clinique ?",
    ["Calendrier mictionnel", "Recherche de constipation", "Examen de la région lombosacrée", "Bandelette urinaire"],
    ["Vessie", "Enfant"],
    "Enquête",
    "L’enquête clinique associe interrogatoire (caractère primaire ou secondaire, calendrier mictionnel, apports hydriques, constipation, infections urinaires, contexte familial, retentissement psychologique) et examen (organes génitaux, fosse lombosacrée à la recherche d’un dysraphisme occulte : touffe de poils, fossette, angiome) avec bandelette urinaire.",
    CNPU, saisie=multiple("+Calendrier mictionnel", "+Recherche de constipation", "+Examen de la région lombosacrée", "+Bandelette urinaire", "Cystographie rétrograde", "Bilan urodynamique")))
C(Carte("mict-n3-ass1", "051-04", "complications", "Troubles mictionnels de l’enfant : associations", "match", 2,
    "Associer chaque trouble associé à son lien avec les troubles mictionnels",
    ["Appariement"],
    ["Miction", "Enfant"],
    "Associations",
    "Troubles associés : constipation (rectum distendu comprimant la vessie, dysfonctionnement vésico-intestinal qui entretient les troubles mictionnels), infections urinaires récidivantes et reflux vésico-urétéral, trouble du déficit de l’attention avec hyperactivité, troubles du sommeil et apnées obstructives (énurésie) ; évoquer un abus sexuel devant une énurésie secondaire brutale ; règles hygiéno-diététiques.",
    ICCS, saisie=appariement(("Constipation", "Rectum distendu comprimant la vessie"), ("Ronflements et pauses respiratoires", "Apnées obstructives"), ("Énurésie secondaire brutale", "Abus sexuel à évoquer"), ("Pyélonéphrites récidivantes", "Reflux vésico-urétéral"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("mict-o3-enu1", "051-01", "maladies", "Énurésie primaire ou secondaire", "match", 2,
    "Associer chaque situation mictionnelle à sa signification",
    ["Appariement"],
    ["Énurésie", "Enfant"],
    "Énurésie",
    "Énurésie : miction involontaire pendant le sommeil après 5 ans ; primaire si l’enfant n’a jamais été propre plus de 6 mois, secondaire après une période de propreté (rechercher un facteur déclenchant psychologique, un diabète, une infection) ; monosymptomatique si pas de symptôme diurne ; troubles diurnes associés : dysfonction vésicale (urgenturie, manœuvres de retenue).",
    ICCS, saisie=appariement(("Jamais propre la nuit à 7 ans", "Énurésie primaire"), ("Fuites nocturnes après 1 an de propreté", "Énurésie secondaire"), ("Urgenturie et accroupissement de Vincent", "Hyperactivité vésicale"), ("Énurésie récente avec polyurie et soif", "Diabète à éliminer"))))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-051-01", "051-06", "signes", "Énurésie", "unique", 6,
    "Énurésie : quel recueil faire remplir par les parents ?",
    ["Calendrier mictionnel"],
    ["Boissons, volumes, nuits mouillées", "48 h au moins"],
    "Sémiologie",
    "Il distingue une énurésie isolée de troubles diurnes.",
    ("ICCS · Standardisation de la terminologie des troubles du bas appareil urinaire de l’enfant (Austin 2016), doi:10.1002/nau.22751", "https://doi.org/10.1002/nau.22751"), saisie=unique("+Calendrier mictionnel", "Courbe de poids", "Journal alimentaire seul", "Carnet de sommeil")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-051-02", "051-03", "signes", "Troubles mictionnels", "unique", 7,
    "Enfant : quel signe cutané lombaire oriente vers une vessie neurologique ?",
    ["Touffe de poils"],
    ["Fossette, angiome, lipome", "IRM médullaire"],
    "Sémiologie",
    "Dysraphisme fermé.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 51 Troubles de la miction", "https://www.sfpediatrie.com"), saisie=unique("+Touffe de poils", "Tache café-au-lait", "Vergeture", "Verrue")))
C(Carte("v70-051-03", "051-03", "medicaments", "Troubles mictionnels", "unique", 7,
    "Hyperactivité vésicale de l’enfant : quelle mesure avant les anticholinergiques ?",
    ["Mictions à heures fixes"],
    ["Boisson régulière", "Traiter la constipation"],
    "Traitement",
    "Oxybutynine en cas d’échec.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 51 Troubles de la miction", "https://www.sfpediatrie.com"), saisie=unique("+Mictions à heures fixes", "Restriction hydrique totale", "Sondage quotidien", "Desmopressine")))
C(Carte("v70-051-04", "051-06", "medicaments", "Énurésie", "unique", 7,
    "Énurésie primaire isolée avec polyurie nocturne : quel médicament ?",
    ["Desmopressine"],
    ["Restriction hydrique du soir", "Hyponatrémie"],
    "Traitement",
    "Alarme si petite capacité vésicale.",
    ("ICCS · Standardisation de la terminologie des troubles du bas appareil urinaire de l’enfant (Austin 2016), doi:10.1002/nau.22751", "https://doi.org/10.1002/nau.22751"), saisie=unique("+Desmopressine", "Oxybutynine", "Furosémide", "Imipramine en premier")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-051-05", "051-04", "signes", "Troubles mictionnels", "unique", 7,
    "Énurésie secondaire et amaigrissement récent : quel test immédiat ?",
    ["Glycémie capillaire"],
    ["Polyurie, soif", "Diabète"],
    "Exploration",
    "Acidocétose à éviter.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 51 Troubles de la miction", "https://www.sfpediatrie.com"), saisie=unique("+Glycémie capillaire", "Échographie", "Cystographie", "Audiogramme")))
C(Carte("v70-051-06", "051-05", "medicaments", "Énurésie et instabilité", "unique", 7,
    "Hyperactivité vésicale de l’enfant : quel anticholinergique ?",
    ["Oxybutynine"],
    ["Après éducation mictionnelle", "Constipation à traiter"],
    "Traitement",
    "Dès 5 ans.",
    ("ICCS · Standardisation de la terminologie des troubles du bas appareil urinaire de l’enfant (Austin 2016), doi:10.1002/nau.22751", "https://doi.org/10.1002/nau.22751"), saisie=unique("+Oxybutynine", "Desmopressine", "Alfuzosine", "Mirabégron")))
C(Carte("v71-051-01", "051-06", "medicaments", "Desmopressine et eau", "unique", 6,
    "Énurésie traitée par desmopressine : quel conseil pour éviter un accident grave ?",
    ["Limiter les boissons du soir"],
    ["Hyponatrémie", "Comprimé lyophilisé"],
    "Sécurité",
    "Boire le moins possible de 1 h avant à 8 h après la prise : risque d’hyponatrémie et de convulsion.",
    ("ANSM, 2024", "https://base-donnees-publique.medicaments.gouv.fr/"), saisie=unique("+Limiter les boissons du soir", "Boire un litre au coucher", "Saler davantage le dîner", "Sauter le petit déjeuner")))
C(Carte("v71-051-02", "051-06", "medicaments", "Alarme de l’énurésie", "unique", 6,
    "Énurésie primaire isolée : quel traitement donne le moins de rechutes ?",
    ["Alarme nocturne"],
    ["Famille motivée", "Deux à trois mois"],
    "Traitement",
    "L’alarme conditionne le réveil : efficace chez 60 à 70 % des enfants, avec moins de rechutes, mais demande une famille motivée.",
    ("ICCS · Standardisation de la terminologie des troubles du bas appareil urinaire de l’enfant (Austin 2016), doi:10.1002/nau.22751", "https://doi.org/10.1002/nau.22751"), saisie=unique("+Alarme nocturne", "Desmopressine", "Oxybutynine", "Imipramine")))
C(Carte("v71-051-03", "051-06", "medicaments", "Desmopressine : délai", "unique", 7,
    "Desmopressine dans l’énurésie : au bout de combien de temps faire une pause pour réévaluer ?",
    ["3 mois"],
    ["Fenêtre thérapeutique", "Polyurie nocturne"],
    "Durée",
    "Traitement par périodes de 3 mois, puis arrêt d’au moins une semaine pour vérifier s’il reste utile.",
    ("ICCS · Standardisation de la terminologie des troubles du bas appareil urinaire de l’enfant (Austin 2016), doi:10.1002/nau.22751", "https://doi.org/10.1002/nau.22751"), saisie=unique("+3 mois", "1 semaine", "2 ans", "5 ans")))
C(Carte("v71-051-04", "051-05", "medicaments", "Anticholinergique de l’enfant", "unique", 6,
    "Oxybutynine chez l’enfant : quel effet indésirable digestif surveiller ?",
    ["Constipation"],
    ["Bouche sèche", "Résidu mictionnel"],
    "Effet indésirable",
    "La constipation aggrave les troubles mictionnels : la traiter avant, puis la surveiller sous anticholinergique.",
    ("ICCS · Standardisation de la terminologie des troubles du bas appareil urinaire de l’enfant (Austin 2016), doi:10.1002/nau.22751", "https://doi.org/10.1002/nau.22751"), saisie=unique("+Constipation", "Diarrhée", "Hémorragie digestive", "Vomissements")))
C(Carte("v71-051-05", "051-02", "imagerie", "Échographie et miction", "unique", 7,
    "Enfant qui se retient, infections urinaires fébriles : que chercher à l’échographie ?",
    ["Résidu et paroi vésicale épaissie"],
    ["Dyssynergie", "Vessie de lutte"],
    "Imagerie",
    "Une paroi épaissie et un résidu après miction traduisent une vessie de lutte ; compléter par une débitmétrie.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 51 Troubles de la miction", "https://www.sfpediatrie.com"), saisie=unique("+Résidu et paroi vésicale épaissie", "Calculs coralliformes", "Rein unique ectopique", "Kystes corticaux multiples")))
C(Carte("v71-051-06", "051-03", "maladies", "Uretère ectopique", "unique", 7,
    "Fillette toujours mouillée malgré des mictions normales : quelle malformation ?",
    ["Uretère ectopique"],
    ["Écoulement permanent", "Duplication rénale"],
    "Étiologie",
    "L’uretère s’abouche sous le sphincter : fuites continues goutte à goutte entre des mictions normales. Uro-IRM.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 51 Troubles de la miction", "https://www.sfpediatrie.com"), saisie=unique("+Uretère ectopique", "Valves urétrales", "Rein pelvien", "Diverticule vésical")))
C(Carte("v71-051-07", "051-06", "maladies", "Des draps mouillés depuis toujours", "unique", 1,
    "Garçon de 7 ans, jamais sec la nuit, aucun trouble le jour : quel diagnostic ?",
    ["Énurésie primaire isolée"],
    ["Antécédents familiaux fréquents", "Pas de bilan"],
    "Diagnostic",
    "Un des parents a souvent eu la même chose.",
    ("ICCS · Standardisation de la terminologie des troubles du bas appareil urinaire de l’enfant (Austin 2016), doi:10.1002/nau.22751", "https://doi.org/10.1002/nau.22751"), saisie=unique("+Énurésie primaire isolée", "Vessie neurologique", "Diabète insipide", "Encoprésie")))
C(Carte("v71-051-08", "051-06", "seuils", "Ni trop tôt ni trop tard", "unique", 2,
    "Pipi au lit gênant l’enfant : à partir de quel âge envisager alarme ou médicament ?",
    ["6-7 ans"],
    ["Mesures simples avant", "Motivation de l’enfant"],
    "Âge",
    "L’enfant doit être motivé.",
    ("ICCS · Standardisation de la terminologie des troubles du bas appareil urinaire de l’enfant (Austin 2016), doi:10.1002/nau.22751", "https://doi.org/10.1002/nau.22751"), saisie=unique("+6-7 ans", "2-3 ans", "4-5 ans", "13-14 ans")))
C(Carte("v71-051-09", "051-06", "prises-en-charge", "Tout noter pendant deux jours", "unique", 1,
    "Enfant qui mouille son lit : quel document apporter à la consultation ?",
    ["Calendrier mictionnel"],
    ["Volumes, horaires, boissons", "Dépiste une atteinte diurne"],
    "Recueil",
    "Il note volumes, horaires et boissons.",
    ("ICCS · Standardisation de la terminologie des troubles du bas appareil urinaire de l’enfant (Austin 2016), doi:10.1002/nau.22751", "https://doi.org/10.1002/nau.22751"), saisie=unique("+Calendrier mictionnel", "Courbe de température", "Carnet alimentaire", "Agenda du sommeil")))
C(Carte("v71-051-10", "051-06", "medicaments", "Une hormone pour le soir", "unique", 2,
    "Colonie dans huit jours, urines nocturnes abondantes : quel comprimé fondant ?",
    ["Desmopressine"],
    ["Analogue de l’ADH", "Prise au coucher"],
    "Médicament",
    "C’est un analogue de l’ADH.",
    ("ICCS · Standardisation de la terminologie des troubles du bas appareil urinaire de l’enfant (Austin 2016), doi:10.1002/nau.22751", "https://doi.org/10.1002/nau.22751"), saisie=unique("+Desmopressine", "Oxybutynine", "Imipramine", "Furosémide")))
C(Carte("v71-051-11", "051-06", "prises-en-charge", "Réveillé par la première goutte", "unique", 2,
    "Pipi au lit : quelle méthode de conditionnement a l’effet le plus durable ?",
    ["Alarme nocturne"],
    ["Trois mois environ", "Famille motivée"],
    "Traitement",
    "Elle demande environ trois mois et une famille motivée.",
    ("ICCS · Standardisation de la terminologie des troubles du bas appareil urinaire de l’enfant (Austin 2016), doi:10.1002/nau.22751", "https://doi.org/10.1002/nau.22751"), saisie=unique("+Alarme nocturne", "Restriction totale de boissons", "Réveil par les parents", "Couches culottes")))
C(Carte("v71-051-12", "051-06", "prises-en-charge", "Un verre de trop", "unique", 2,
    "Minirin et pyjama-party à grandes bouteilles d’eau : quelle consigne prévient l’hyponatrémie ?",
    ["Limiter les boissons du soir"],
    ["Intoxication à l’eau", "Convulsions possibles"],
    "Conseil",
    "Une intoxication à l’eau peut faire convulser.",
    ("ICCS · Standardisation de la terminologie des troubles du bas appareil urinaire de l’enfant (Austin 2016), doi:10.1002/nau.22751", "https://doi.org/10.1002/nau.22751"), saisie=unique("+Limiter les boissons du soir", "Saler davantage le dîner", "Doubler la dose", "Prendre un diurétique")))
C(Carte("v71-051-13", "051-05", "signes", "Le petit rat qui se fige", "unique", 2,
    "Fillette accroupie d’un coup pour retenir ses urines : quelle posture décrit-on ?",
    ["Talon sur le périnée"],
    ["Signe de Vincent", "Urgences diurnes"],
    "Posture",
    "C’est le signe de Vincent.",
    ("ICCS · Standardisation de la terminologie des troubles du bas appareil urinaire de l’enfant (Austin 2016), doi:10.1002/nau.22751", "https://doi.org/10.1002/nau.22751"), saisie=unique("+Talon sur le périnée", "Main sur la nuque", "Marche sur les pointes", "Genou contre le thorax")))
C(Carte("v71-051-14", "051-05", "maladies", "Des envies qui n’attendent pas", "unique", 1,
    "Écolier qui court aux toilettes dix fois par jour : quel trouble mictionnel ?",
    ["Hyperactivité vésicale"],
    ["Constipation à chercher", "Calendrier mictionnel"],
    "Trouble",
    "On traite d’abord la constipation associée.",
    ("ICCS · Standardisation de la terminologie des troubles du bas appareil urinaire de l’enfant (Austin 2016), doi:10.1002/nau.22751", "https://doi.org/10.1002/nau.22751"), saisie=unique("+Hyperactivité vésicale", "Énurésie nocturne isolée", "Vessie paresseuse", "Phimosis")))
C(Carte("v71-051-15", "051-05", "medicaments", "Calmer le détrusor", "unique", 2,
    "Urgenturie de l’enfant malgré les règles d’hygiène : quel médicament ?",
    ["Oxybutynine"],
    ["Dès cinq ans", "Bouche sèche et joues rouges"],
    "Médicament",
    "Il s’emploie après échec des mesures comportementales.",
    ("ICCS · Standardisation de la terminologie des troubles du bas appareil urinaire de l’enfant (Austin 2016), doi:10.1002/nau.22751", "https://doi.org/10.1002/nau.22751"), saisie=unique("+Oxybutynine", "Desmopressine", "Tamsulosine", "Alfuzosine")))
C(Carte("v71-051-16", "051-05", "medicaments", "Un remède qui ralentit tout", "unique", 2,
    "Anticholinergique vésical chez l’enfant : quel effet digestif entretient le trouble urinaire ?",
    ["Constipation"],
    ["Macrogol associé", "Rectum plein contre la vessie"],
    "Effet",
    "Un rectum plein aggrave l’instabilité vésicale.",
    ("ICCS · Standardisation de la terminologie des troubles du bas appareil urinaire de l’enfant (Austin 2016), doi:10.1002/nau.22751", "https://doi.org/10.1002/nau.22751"), saisie=unique("+Constipation", "Diarrhée", "Hématémèse", "Hypersialorrhée")))
C(Carte("v71-051-17", "051-03", "signes", "Il pousse pour uriner", "unique", 1,
    "Attente devant la cuvette, jet mou, gouttes après coup : quelle orientation ?",
    ["Obstruction sous-vésicale"],
    ["Débitmètre aplati", "Résidu"],
    "Orientation",
    "Prostate, sténose de l’urètre et maladie du col sont à chercher.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 51 Troubles de la miction", "https://www.sfpediatrie.com"), saisie=unique("+Obstruction sous-vésicale", "Hyperactivité vésicale", "Incontinence d’effort", "Polyurie")))
C(Carte("v71-051-18", "051-03", "signes", "Au bas du dos de l’enfant", "unique", 2,
    "Fuites permanentes chez un enfant : quel indice lombaire trahit une anomalie médullaire ?",
    ["Touffe de poils"],
    ["Fossette, angiome aussi", "IRM médullaire"],
    "Indice",
    "On examine aussi les pieds et la marche.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 51 Troubles de la miction", "https://www.sfpediatrie.com"), saisie=unique("+Touffe de poils", "Tache café au lait isolée", "Vergeture", "Eczéma")))
C(Carte("v71-051-19", "051-03", "prises-en-charge", "Une montre pour la vessie", "unique", 1,
    "Écolier qui court aux toilettes et se croise les jambes : quelle première mesure ?",
    ["Mictions à heures fixes"],
    ["Traiter la constipation", "Calendrier rempli par les parents"],
    "Mesure",
    "L’oxybutynine ne vient qu’en cas d’échec.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 51 Troubles de la miction", "https://www.sfpediatrie.com"), saisie=unique("+Mictions à heures fixes", "Restriction hydrique sévère", "Sondage quotidien", "Couches de jour")))
C(Carte("v71-051-20", "051-02", "imagerie", "Il se tortille et se retient", "unique", 7,
    "Troubles mictionnels de l’enfant : que mesurer après passage aux toilettes ?",
    ["Résidu et paroi vésicale épaissie"],
    ["Vessie de lutte", "Constipation associée"],
    "Mesure",
    "Un calendrier mictionnel est la base du traitement.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 51 Troubles de la miction", "https://www.sfpediatrie.com"), saisie=unique("+Résidu et paroi vésicale épaissie", "Taille des surrénales", "Débit rénal", "Volume vésical augmenté")))
