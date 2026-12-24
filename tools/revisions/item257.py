"""Item 257 · Œdèmes des membres inférieurs localisés ou généralisés."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CUEN = ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr")
CEMV = ("Collège des enseignants de médecine vasculaire · Référentiel, item 257", "https://www.vasculaire.com")

LOT = Lot(items=[257], theme={257: "nephro"}, icone={257: "droplet"}, etiquette={257: "Œdèmes"})
C = LOT.cartes.append

C(Carte("oedm-def", "257-01", "maladies", "Définition de l’œdème", "single", 1,
    "Définition d’un œdème ?",
    ["Excès de liquide dans le secteur interstitiel"],
    ["Visible au-delà de quelques litres", "Prise de poids"],
    "Secteur",
    "Un œdème est une augmentation du volume du liquide interstitiel. Il devient cliniquement visible au-delà d’une rétention d’environ 2 à 3 litres, avec une prise de poids. Il peut être localisé ou généralisé ; l’anasarque associe œdèmes diffus et épanchements des séreuses.",
    CUEN, saisie=unique("+Excès de liquide dans le secteur interstitiel", "Excès de liquide dans le secteur vasculaire", "Excès de liquide intracellulaire", "Accumulation de graisse sous-cutanée")))
C(Carte("oedm-starling", "257-02", "mecanismes", "Mécanismes des œdèmes localisés", "match", 2,
    "Associe chaque œdème localisé à son mécanisme.",
    ["TVP : pression veineuse ; lymphœdème : défaut de drainage ; érysipèle : perméabilité capillaire"],
    ["Loi de Starling", "Localisé"],
    "Mécanisme",
    "Selon l’équilibre de Starling, l’œdème localisé résulte d’une hausse de la pression hydrostatique capillaire (obstacle veineux : thrombose veineuse profonde, insuffisance veineuse, compression), d’un défaut de drainage lymphatique (lymphœdème), ou d’une hausse de la perméabilité capillaire (inflammation, infection, allergie, angio-œdème).",
    CEMV, saisie=appariement(("Thrombose veineuse profonde", "Hausse de la pression hydrostatique"), ("Lymphœdème après curage", "Défaut de drainage lymphatique"), ("Érysipèle", "Hausse de la perméabilité capillaire"))))
C(Carte("oedm-generalise", "257-03", "mecanismes", "Mécanismes des œdèmes généralisés", "match", 3,
    "Associe chaque cause d’œdèmes généralisés à son mécanisme principal.",
    ["Insuffisance cardiaque : baisse du débit, système rénine-angiotensine ; néphrotique : hypoalbuminémie et rétention ; cirrhose : vasodilatation splanchnique"],
    ["Rétention hydrosodée", "Pression oncotique"],
    "Mécanisme",
    "Les œdèmes généralisés traduisent une rétention rénale de sodium et d’eau. Insuffisance cardiaque : baisse du volume efficace, activation du système rénine-angiotensine-aldostérone et sympathique. Cirrhose : vasodilatation splanchnique, hypovolémie efficace, hypoalbuminémie. Syndrome néphrotique : baisse de la pression oncotique et rétention sodée primitive du néphron distal. Insuffisance rénale : défaut d’excrétion sodée. Hyperperméabilité capillaire (sepsis, fuite capillaire) ou dénutrition sévère.",
    CUEN, saisie=appariement(("Insuffisance cardiaque", "Activation rénine-angiotensine par bas débit"), ("Cirrhose", "Vasodilatation splanchnique"), ("Syndrome néphrotique", "Hypoalbuminémie et rétention sodée"), ("Insuffisance rénale aiguë oligurique", "Défaut d’excrétion du sodium"))))
C(Carte("oedm-godet", "257-04", "signes", "Œdème de rétention hydrosodée", "multi", 1,
    "Aspect d’un œdème de rétention hydrosodée ?",
    ["Blanc, mou, indolore, prenant le godet, déclive, bilatéral"],
    ["Photographie", "Pression du pouce"],
    "Empreinte",
    "L’œdème de rétention hydrosodée est blanc, mou, indolore, bilatéral et symétrique, déclive (chevilles et jambes en position debout, lombes et sacrum chez le patient alité), et garde l’empreinte du doigt après une pression de quelques secondes : signe du godet. Il s’accompagne d’une prise de poids.",
    CUEN, saisie=multiple("+Blanc et mou", "+Indolore", "+Prend le godet", "+Déclive", "Dur et cartonné", "Rouge et chaud")))
C(Carte("oedm-clinique", "257-05", "signes", "Manifestations de la rétention hydrosodée", "multi", 1,
    "Manifestations cliniques d’une rétention hydrosodée ?",
    ["Œdèmes déclives, prise de poids, épanchements des séreuses, anasarque"],
    ["Pesée", "Zones déclives"],
    "Rétention",
    "La rétention hydrosodée se manifeste par une prise de poids, des œdèmes déclives bilatéraux prenant le godet, puis des épanchements des séreuses (ascite, épanchement pleural, péricardique) jusqu’à l’anasarque. Chez l’alité, les œdèmes siègent aux lombes et au sacrum. Rechercher les signes de la cause (turgescence jugulaire, hépatomégalie, ictère, urines mousseuses).",
    CUEN, saisie=multiple("+Prise de poids", "+Œdèmes des chevilles", "+Ascite", "+Œdème sacré chez l’alité", "Perte de poids", "Déshydratation extracellulaire")))
C(Carte("oedm-orientation", "257-05", "signes", "Orientation clinique", "match", 2,
    "Associe chaque signe associé aux œdèmes à la cause évoquée.",
    ["Turgescence jugulaire : cardiaque ; urines mousseuses : néphrotique ; angiomes stellaires : cirrhose"],
    ["Examen clinique", "Cause"],
    "Orientation",
    "Turgescence jugulaire, reflux hépatojugulaire, crépitants, dyspnée : insuffisance cardiaque. Urines mousseuses, œdèmes du visage le matin : syndrome néphrotique. Angiomes stellaires, érythrose palmaire, ascite, ictère : cirrhose. Œdèmes des chevilles apparus sous amlodipine : effet médicamenteux. Infiltration du visage, bradycardie, frilosité : hypothyroïdie.",
    CUEN, saisie=appariement(("Turgescence jugulaire et reflux hépatojugulaire", "Insuffisance cardiaque droite"), ("Urines mousseuses et bouffissure matinale", "Syndrome néphrotique"), ("Angiomes stellaires et ascite", "Cirrhose"), ("Œdèmes des chevilles sous amlodipine", "Cause médicamenteuse"))))
C(Carte("oedm-bio", "257-06", "biologie", "Bilan biologique des œdèmes", "multi", 1,
    "Examens biologiques devant des œdèmes généralisés ?",
    ["Créatinine, ionogramme, albumine, protéinurie, NT-proBNP, bilan hépatique"],
    ["Première intention", "Bandelette urinaire"],
    "Biologie",
    "Bilan de première intention : créatinine et ionogramme (natrémie, kaliémie), protidémie et albuminémie, bandelette urinaire puis rapport protéinurie/créatininurie, NT-proBNP ou BNP, bilan hépatique (transaminases, bilirubine, TP), hémogramme, TSH selon le contexte. Devant un œdème unilatéral : D-dimères et écho-doppler veineux selon la probabilité clinique.",
    CUEN, saisie=multiple("+Créatinine", "+Albuminémie", "+Protéinurie", "+NT-proBNP", "+Bilan hépatique", "Hémocultures systématiques", "Sérologie de Lyme")))
C(Carte("oedm-nephrotique", "257-06", "biologie", "Syndrome néphrotique", "single", 2,
    "Critères biologiques du syndrome néphrotique chez l’adulte ?",
    ["Protéinurie > 3 g/j et albuminémie < 30 g/L"],
    ["Œdèmes", "Rapport protéinurie/créatininurie"],
    "Néphrotique",
    "Syndrome néphrotique de l’adulte : protéinurie supérieure à 3 g par 24 heures (ou rapport protéinurie/créatininurie supérieur à 300 mg/mmol) et albuminémie inférieure à 30 g/L. Il est dit pur sans hématurie, HTA ni insuffisance rénale. Complications : thromboses, infections, hyperlipidémie.",
    CUEN, saisie=unique("+Protéinurie > 3 g/j et albuminémie < 30 g/L", "Protéinurie > 0,5 g/j et albuminémie < 40 g/L", "Hématurie et HTA", "Créatinine élevée isolée")))
C(Carte("oedm-unilateral", "257-07", "etiologies", "Œdème unilatéral", "multi", 1,
    "Causes d’œdème unilatéral d’un membre inférieur ?",
    ["TVP, érysipèle, kyste poplité rompu, lymphœdème, traumatisme"],
    ["Écho-doppler", "D-dimères"],
    "Unilatéral",
    "Œdème unilatéral : thrombose veineuse profonde (à éliminer en premier), dermohypodermite bactérienne (érysipèle), rupture de kyste poplité, hématome ou déchirure musculaire, lymphœdème secondaire (cancer, curage, radiothérapie), compression veineuse (tumeur pelvienne, syndrome de Cockett), syndrome post-thrombotique.",
    CEMV, saisie=multiple("+Thrombose veineuse profonde", "+Érysipèle", "+Rupture de kyste poplité", "+Lymphœdème après curage", "Insuffisance cardiaque", "Syndrome néphrotique")))
C(Carte("oedm-localise-generalise", "257-07", "etiologies", "Localisé ou généralisé", "sort", 2,
    "Cause d’œdème localisé ou généralisé ?",
    ["Localisé : veineux, lymphatique, inflammatoire ; généralisé : cardiaque, hépatique, rénal, nutritionnel"],
    ["Bilatéral ne veut pas dire généralisé", "Rétention hydrosodée"],
    "Distribution",
    "Œdèmes localisés : thrombose veineuse, insuffisance veineuse chronique, lymphœdème, dermohypodermite, traumatisme, inhibiteurs calciques (œdèmes bilatéraux des chevilles sans rétention sodée). Œdèmes généralisés par rétention hydrosodée : insuffisance cardiaque, cirrhose, syndrome néphrotique, insuffisance rénale, dénutrition, hypothyroïdie sévère, hyperperméabilité capillaire.",
    CUEN, saisie=tri("Localisé", "Généralisé", a=["Thrombose veineuse profonde", "Lymphœdème", "Insuffisance veineuse chronique", "Œdème sous amlodipine"], b=["Insuffisance cardiaque", "Cirrhose", "Syndrome néphrotique", "Dénutrition sévère"])))
C(Carte("oedm-lymph", "257-07", "signes", "Lymphœdème", "multi", 2,
    "Caractéristiques d’un lymphœdème ?",
    ["Dur, ne prend pas le godet, signe de Stemmer, dos du pied"],
    ["Primaire ou secondaire", "Pas de diurétique"],
    "Lymphœdème",
    "Lymphœdème : œdème ferme, élastique puis dur, prenant peu ou pas le godet, indolore, touchant le dos du pied et les orteils (orteils boudinés), avec signe de Stemmer (impossibilité de pincer la peau à la base du 2e orteil). Primaire (malformation lymphatique, femme jeune) ou secondaire (cancer, curage ganglionnaire, radiothérapie, érysipèles récidivants, filariose). Complication : érysipèle.",
    CEMV, saisie=multiple("+Signe de Stemmer", "+Atteinte du dos du pied", "+Prend peu le godet", "+Après curage ganglionnaire", "Rouge et douloureux", "Efficacité des diurétiques")))
C(Carte("oedm-veineux", "257-07", "maladies", "Œdème veineux chronique", "single", 2,
    "Œdème vespéral des chevilles, varices, dermite ocre : cause ?",
    ["Insuffisance veineuse chronique"],
    ["Contention", "Surélévation"],
    "Veineux",
    "L’œdème de l’insuffisance veineuse chronique est vespéral, majoré par la station debout et la chaleur, amélioré par le décubitus, associé à des varices, une dermite ocre, une hypodermite scléreuse ou un ulcère. Traitement : contention élastique, surélévation, activité physique ; pas de diurétique.",
    CEMV, saisie=unique("+Insuffisance veineuse chronique", "Insuffisance cardiaque", "Lymphœdème primaire", "Syndrome néphrotique impur de l’adulte")))
C(Carte("oedm-medicaments", "257-07", "medicaments", "Œdèmes médicamenteux", "multi", 2,
    "Médicaments pouvant causer des œdèmes des membres inférieurs ?",
    ["Inhibiteurs calciques, AINS, corticoïdes, glitazones, œstrogènes, minoxidil"],
    ["Inhibiteurs calciques", "Rétention sodée ou vasodilatation"],
    "Médicament",
    "Œdèmes médicamenteux : inhibiteurs calciques dihydropyridiniques (amlodipine : vasodilatation précapillaire, sans rétention sodée, insensibles aux diurétiques), AINS et corticoïdes (rétention sodée), glitazones, œstrogènes, minoxidil, prégabaline. Ne pas ajouter un diurétique à un œdème d’inhibiteur calcique : réduire la dose ou changer de classe.",
    CUEN, saisie=multiple("+Amlodipine", "+AINS", "+Corticoïdes", "+Prégabaline", "Furosémide", "Paracétamol")))
C(Carte("oedm-ttt", "257-08", "prises-en-charge", "Traitement symptomatique des œdèmes", "multi", 1,
    "Principes du traitement symptomatique des œdèmes de rétention hydrosodée ?",
    ["Régime peu salé, diurétiques, traitement de la cause, surveillance poids, kaliémie, créatinine"],
    ["Natriurèse", "Spironolactone dans la cirrhose"],
    "Traitement",
    "Œdèmes de rétention hydrosodée : traitement de la cause, régime pauvre en sel (environ 4 à 6 g de NaCl par jour), diurétiques (diurétique de l’anse dans l’insuffisance cardiaque et rénale et le syndrome néphrotique ; spironolactone en première intention dans la cirrhose, avec furosémide si besoin), restriction hydrique seulement en cas d’hyponatrémie. Surveillance : poids quotidien, pression artérielle, kaliémie, natrémie, créatinine.",
    CUEN, saisie=multiple("+Régime pauvre en sel", "+Diurétique de l’anse", "+Surveillance de la kaliémie", "+Pesée régulière", "Restriction hydrique", "Perfusion de sérum salé")))
C(Carte("oedm-diuretiques", "257-08", "medicaments", "Diurétique selon la cause", "sort", 2,
    "Diurétique indiqué ou non pour cet œdème ?",
    ["Indiqué : rétention hydrosodée ; non : veineux, lymphatique, inhibiteur calcique"],
    ["Contention", "Drainage lymphatique"],
    "Diurétique",
    "Les diurétiques ne traitent que la rétention hydrosodée (insuffisance cardiaque, syndrome néphrotique, cirrhose, insuffisance rénale). Ils sont inefficaces et dangereux (déshydratation, hypokaliémie, insuffisance rénale) dans les œdèmes veineux (contention, surélévation), le lymphœdème (drainage lymphatique manuel, bandages, contention) et les œdèmes des inhibiteurs calciques.",
    CUEN, saisie=tri("Diurétique indiqué", "Diurétique non indiqué", a=["Insuffisance cardiaque congestive", "Syndrome néphrotique avec anasarque", "Ascite cirrhotique"], b=["Lymphœdème après curage", "Insuffisance veineuse chronique", "Œdème sous amlodipine"])))
C(Carte("oedm-contention", "257-08", "prises-en-charge", "Contention et lymphœdème", "truefalse", 2,
    "Traitement des œdèmes localisés : vrai ou faux ?",
    ["Contention si IPS > 0,6 ; drainage et bandages pour lymphœdème ; prévention des érysipèles"],
    ["Mesurer l’IPS", "Physiothérapie décongestive"],
    "Contention",
    "Œdème veineux : contention élastique (après vérification de l’absence d’artériopathie sévère : IPS supérieur à 0,6 au moins), surélévation des jambes, marche. Lymphœdème : physiothérapie décongestive complète (drainage lymphatique manuel, bandages peu élastiques, puis contention), soins de peau et prévention des érysipèles. Pas de diurétique.",
    CEMV, saisie=vrai_faux("V L’IPS est vérifié avant une contention | L’IPS est inutile avant une contention", "V Le lymphœdème relève de bandages et de drainage | Le lymphœdème relève d’un diurétique", "F Un diurétique traite le lymphœdème | Un diurétique ne traite pas le lymphœdème", "V La prévention des érysipèles fait partie du traitement | Les érysipèles ne sont pas une préoccupation")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "oedm-def": "edn-257-01-v58",
    "oedm-clinique": "edn-257-05-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("oedm-v-def", "257-01", "mecanismes", "Définition de l’œdème", "single", 6,
    "Excès de liquide dans le secteur interstitiel ?",
    ["Œdème"],
    ["Interstitium", "Extracellulaire", "Tissus"],
    "Définition",
    "Œdème : accumulation excessive de liquide dans le secteur interstitiel (extracellulaire, extravasculaire). Mécanismes : rétention hydrosodée, hypoalbuminémie, hyperpression veineuse, hyperperméabilité capillaire, obstacle lymphatique.",
    CUEN, saisie=unique("+Œdème", "Ascite", "Hypervolémie", "Lymphangite")))
C(Carte("oedm-v-godet", "257-04", "signes", "Aspect des œdèmes", "single", 6,
    "Œdèmes blancs, mous, indolores, prenant le godet, des deux côtés ?",
    ["Rétention hydrosodée"],
    ["Sodium", "Déclive", "Pression du doigt"],
    "Signe du godet",
    "Œdème de rétention hydrosodée : blanc, mou, indolore, prenant le godet, déclive (chevilles, lombes chez l’alité), bilatéral et symétrique. Lymphœdème : dur, ne prenant pas le godet, signe de Stemmer. Œdème inflammatoire : rouge, chaud, douloureux, localisé.",
    CEMV, saisie=unique("+Rétention hydrosodée", "Lymphœdème", "Œdème inflammatoire local", "Myxœdème")))
C(Carte("oedm-v-clin", "257-05", "signes", "Manifestations de la rétention hydrosodée", "truefalse", 6,
    "Rétention hydrosodée : vrai ou faux ?",
    ["Œdèmes déclives, prise de poids, épanchements"],
    ["Balance", "Gravité", "Plèvre"],
    "Inflation hydrosodée",
    "Rétention hydrosodée : prise de poids (précède les œdèmes visibles, plusieurs litres), œdèmes déclives, épanchements des séreuses (plèvre, péritoine, péricarde), anasarque. Signes associés selon la cause : turgescence jugulaire (cardiaque), urines mousseuses (néphrotique), ascite (cirrhose).",
    CUEN, saisie=vrai_faux("V La prise de poids précède les œdèmes visibles | Les œdèmes visibles précèdent la prise de poids",
                           "V Les œdèmes sont déclives | Les œdèmes prédominent aux mains",
                           "F Une rétention hydrosodée épargne les séreuses | Une rétention hydrosodée peut toucher les séreuses")))
C(Carte("oedm-w-def", "257-01", "maladies", "Définition", "single", 6,
    "Œdème : prise de poids hydrosodée avant visibilité clinique ?",
    ["≈ 3 à 5 kg"],
    ["Liquide interstitiel", "Inapparent", "Pesée"],
    "Seuil de détection",
    "Œdème : excès de liquide dans le secteur interstitiel. Les œdèmes de rétention hydrosodée deviennent cliniquement visibles après une rétention de plusieurs litres (≈ 3 à 5 kg) : la pesée quotidienne les dépiste plus tôt.",
    CUEN, saisie=unique("+≈ 3 à 5 kg", "≈ 200 g", "≈ 15 kg", "Moins de cinq cents grammes")))
C(Carte("oedm-w-godet", "257-04", "signes", "Signe du godet", "single", 6,
    "Photographie : dépression persistante après pression du doigt. Signe ?",
    ["Godet"],
    ["Prétibial", "Pression", "Empreinte"],
    "Signe clinique",
    "Œdème de rétention hydrosodée : blanc, mou, indolore, symétrique, déclive (chevilles, jambes, lombes si alité), prenant le godet. Lymphœdème : dur, ne prenant pas le godet, signe de Stemmer.",
    CUEN, saisie=unique("+Godet", "Signe de Stemmer", "Signe de Homans", "Signe du glaçon")))
C(Carte("oedm-w-man1", "257-05", "signes", "Manifestations cliniques", "single", 6,
    "Patient alité : localisation des œdèmes de rétention hydrosodée ?",
    ["Lombes et sacrum"],
    ["Déclive", "Position", "Pesanteur"],
    "Topographie",
    "Les œdèmes de rétention hydrosodée sont déclives : chevilles et jambes chez le patient debout, région lombaire et sacrée chez le patient alité. Formes diffuses : anasarque avec épanchements des séreuses.",
    CUEN, saisie=unique("+Lombes et sacrum", "Visage", "Mains", "Face antérieure du thorax")))
C(Carte("oedm-w-man2", "257-05", "signes", "Manifestations cliniques", "single", 6,
    "Œdèmes généralisés avec épanchement pleural et ascite : terme ?",
    ["Anasarque"],
    ["Séreuses", "Diffus", "Rétention massive"],
    "Forme extrême",
    "Anasarque : œdèmes généralisés avec épanchements des séreuses (plèvre, péritoine, péricarde) ; observée dans le syndrome néphrotique, la cirrhose décompensée, l’insuffisance cardiaque globale.",
    CUEN, saisie=unique("+Anasarque", "Lymphœdème", "Myxœdème", "Œdème de Quincke")))
C(Carte("oedm-w-bio1", "257-06", "biologie", "Signes biologiques", "single", 6,
    "Œdèmes généralisés : examen urinaire de première intention ?",
    ["Protéinurie"],
    ["Bandelette", "Rein", "Glomérule"],
    "Orientation rénale",
    "Œdèmes généralisés : protéinurie (bandelette puis dosage), albuminémie, créatininémie, ionogramme, bilan hépatique, NT-proBNP ; orientent vers une cause rénale, hépatique ou cardiaque.",
    CUEN, saisie=unique("+Protéinurie", "Glycosurie", "Cétonurie", "Bilirubinurie isolée")))
C(Carte("oedm-w-bio2", "257-06", "biologie", "Signes biologiques", "single", 6,
    "Œdèmes, NT-proBNP très élevé : cause orientée ?",
    ["Insuffisance cardiaque"],
    ["Peptide natriurétique", "Cœur", "Distension"],
    "Pompe défaillante",
    "Un NT-proBNP élevé oriente vers une insuffisance cardiaque ; une hypoalbuminémie avec protéinurie massive vers un syndrome néphrotique ; un TP bas et une hypoalbuminémie sans protéinurie vers une insuffisance hépatocellulaire.",
    CUEN, saisie=unique("+Insuffisance cardiaque", "Syndrome néphrotique", "Cirrhose", "Insuffisance veineuse chronique")))
C(Carte("oedm-w-ttt1", "257-08", "prises-en-charge", "Traitement symptomatique", "single", 6,
    "Œdèmes de rétention hydrosodée : mesure diététique ?",
    ["Régime pauvre en sel"],
    ["Sodium", "Restriction", "Bilan entrées-sorties"],
    "Mesure de base",
    "Traitement symptomatique : restriction sodée (≈ 2-4 g de sel par jour), diurétiques de l’anse (furosémide) ± thiazidiques ou antialdostérone (cirrhose), surveillance du poids, de la kaliémie et de la créatinine ; traiter la cause.",
    CUEN, saisie=unique("+Régime pauvre en sel", "Régime hyperprotidique", "Apport hydrique abondant", "Supplémentation potassique de principe")))
C(Carte("oedm-w-ttt2", "257-08", "medicaments", "Traitement symptomatique", "single", 6,
    "Ascite cirrhotique : diurétique de première intention ?",
    ["Spironolactone"],
    ["Hyperaldostéronisme", "Antialdostérone", "Potassium"],
    "Diurétique adapté",
    "Cirrhose avec ascite : spironolactone (hyperaldostéronisme secondaire) ± furosémide, régime peu salé ; surveiller kaliémie, natrémie, créatinine. Syndrome néphrotique et insuffisance cardiaque : diurétiques de l’anse en première intention.",
    CUEN, saisie=unique("+Spironolactone", "Mannitol", "Acétazolamide", "Furosémide à forte dose en monothérapie")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("oedm-x-nep1", "257-06", "seuils", "Syndrome néphrotique", "truefalse", 4,
    "Syndrome néphrotique de l’adulte : vrai ou faux ?",
    ["Vrai"],
    ["Urines", "Albumine", "Rapport"],
    "Définition",
    "Syndrome néphrotique de l’adulte : protéinurie > 3 g/24 h (ou rapport protéinurie/créatininurie > 300 mg/mmol) et albuminémie < 30 g/L.",
    CUEN, saisie=vrai_faux("V La protéinurie dépasse 3 g par 24 heures | La protéinurie dépasse 0,5 g par 24 heures",
                          "V L’albuminémie est inférieure à 30 g/L | L’albuminémie est inférieure à 40 g/L",
                          "V Le rapport protéinurie/créatininurie dépasse 300 mg/mmol | Le rapport protéinurie/créatininurie dépasse 30 mg/mmol")))
C(Carte("oedm-x-nep2", "257-06", "seuils", "Rapport protéinurie/créatininurie", "range", 5,
    "Rapport protéinurie/créatininurie du syndrome néphrotique (mg/mmol) ?",
    ["300"],
    ["Échantillon", "Néphrotique", "Urines"],
    "Seuil",
    "Syndrome néphrotique : rapport protéinurie/créatininurie supérieur à 300 mg/mmol, équivalent d’une protéinurie supérieure à 3 g/24 h.",
    CUEN, saisie=curseur("Rapport (mg/mmol)", 300, 50, 600, 50, "mg/mmol")))
C(Carte("oedm-x-bu", "257-06", "biologie", "Bandelette urinaire", "single", 4,
    "Œdèmes généralisés au cabinet : premier examen simple ?",
    ["Bandelette urinaire"],
    ["Protéines", "Sang", "Immédiat"],
    "Rein",
    "Devant des œdèmes généralisés, la bandelette urinaire (protéinurie, hématurie) oriente d’emblée vers une cause rénale, à confirmer par protéinurie quantifiée et créatinine.",
    CUEN, saisie=unique("+Bandelette urinaire", "Scanner abdominal", "Échographie cardiaque", "Électromyogramme des membres")))
C(Carte("oedm-x-iono", "257-06", "biologie", "Bilan des œdèmes", "multi", 5,
    "Œdèmes généralisés : examens sanguins de première intention ?",
    ["Créatinine", "Natrémie", "Kaliémie", "Albuminémie", "NT-proBNP"],
    ["Rein", "Cœur", "Foie"],
    "Bilan",
    "Bilan de première intention des œdèmes généralisés : ionogramme (natrémie, kaliémie), créatinine, albuminémie, protides, NT-proBNP, bilan hépatique et TP, bandelette urinaire et protéinurie.",
    CUEN, saisie=multiple("+Créatinine", "+Natrémie", "+Kaliémie", "+Albuminémie", "+NT-proBNP", "Lipase", "Procalcitonine")))
C(Carte("oedm-x-uni", "257-06", "imagerie", "Œdème unilatéral", "single", 4,
    "Œdème unilatéral du membre inférieur : examen à discuter selon la probabilité clinique ?",
    ["Écho-doppler veineux"],
    ["Thrombose", "Wells", "D-dimères"],
    "Unilatéral",
    "Devant un œdème unilatéral, la thrombose veineuse profonde est à éliminer : D-dimères ou écho-doppler veineux selon la probabilité clinique.",
    CEMV, saisie=unique("+Écho-doppler veineux", "Dosage de l’albuminémie", "Échocardiographie transthoracique", "Lymphoscintigraphie en urgence")))
C(Carte("oedm-x-or", "257-06", "biologie", "Orientation des œdèmes", "match", 5,
    "Associez l’anomalie biologique à la cause des œdèmes.",
    ["Protéinurie massive : rein", "NT-proBNP élevé : cœur", "TP bas : foie"],
    ["Organe", "Bilan", "Orientation"],
    "Orientation",
    "Protéinurie massive et hypoalbuminémie : syndrome néphrotique. NT-proBNP élevé : insuffisance cardiaque. TP bas et hypoalbuminémie sans protéinurie : insuffisance hépatocellulaire (cirrhose).",
    CUEN, saisie=appariement(("Protéinurie massive", "Syndrome néphrotique"), ("NT-proBNP élevé", "Insuffisance cardiaque"), ("TP bas sans protéinurie", "Cirrhose"))))

# --- couverture 2026-12 (vague 3) ---
C(Carte("oedm-z-et1", "257-07", "signes", "Lymphœdème", "single", 5,
    "Impossibilité de pincer la peau à la base du 2e orteil : signe ?",
    ["Signe de Stemmer"],
    ["Lymphe", "Pli", "Orteil"],
    "Sémiologie",
    "Le signe de Stemmer (impossibilité de pincer la peau à la base du 2e orteil) est caractéristique du lymphœdème : œdème dur, ne prenant pas le godet, atteignant le dos du pied.",
    CEMV, saisie=unique("+Signe de Stemmer", "Signe de Homans", "Signe de Blumberg", "Signe de Lasègue")))
C(Carte("oedm-z-et2", "257-07", "etiologies", "Inhibiteurs calciques", "truefalse", 5,
    "Œdèmes et causes générales : vrai ou faux ?",
    ["Vrai"],
    ["Rein", "Debout", "Médicament"],
    "Mécanismes",
    "Les inhibiteurs calciques (dihydropyridines) donnent des œdèmes bilatéraux des chevilles sans rétention sodée (vasodilatation artériolaire) ; les œdèmes généralisés par rétention hydrosodée relèvent de l’insuffisance cardiaque, rénale, hépatique ou d’un syndrome néphrotique ; l’œdème veineux est majoré par la station debout.",
    CUEN, saisie=vrai_faux("V L’amlodipine peut donner des œdèmes des chevilles | L’amlodipine traite les œdèmes des chevilles",
                           "V Ces œdèmes ne sont pas dus à une rétention sodée | Ces œdèmes sont dus à une rétention sodée majeure",
                           "V L’œdème veineux est majoré par la station debout | L’œdème veineux est majoré par le décubitus")))
C(Carte("oedm-z-et3", "257-07", "etiologies", "Œdème unilatéral", "single", 4,
    "Œdème unilatéral récent du mollet : diagnostic à éliminer en premier ?",
    ["Thrombose veineuse profonde"],
    ["Veine", "Doppler", "Urgence"],
    "Priorité",
    "Devant un œdème unilatéral d’un membre inférieur, la thrombose veineuse profonde est à éliminer en premier (écho-doppler) ; autres causes : érysipèle (dermohypodermite bactérienne), kyste poplité rompu, lymphœdème, hématome.",
    CEMV, saisie=unique("+Thrombose veineuse profonde", "Insuffisance cardiaque droite", "Syndrome néphrotique", "Hypothyroïdie")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("oedm-s-def1", "257-01", "maladies", "Anasarque", "single", 5,
    "Œdèmes diffus associés à des épanchements des séreuses : terme ?",
    ["Anasarque"],
    ["Généralisé", "Plèvre", "Ascite"],
    "Définition",
    "L’œdème est un excès de liquide dans le secteur interstitiel ; il devient cliniquement visible au-delà d’une rétention d’environ 2 à 3 litres ; l’anasarque associe œdèmes diffus et épanchements des séreuses (plèvre, péritoine, péricarde).",
    CUEN, saisie=unique("+Anasarque", "Lymphœdème", "Myxœdème", "Lipœdème")))
C(Carte("oedm-s-def2", "257-01", "signes", "Godet", "single", 5,
    "Œdème de rétention hydrosodée : signe à la pression du doigt ?",
    ["Signe du godet"],
    ["Pression", "Empreinte", "Déclive"],
    "Clinique",
    "L’œdème de rétention hydrosodée est blanc, mou, indolore, déclive, prenant le godet ; le lymphœdème est dur et ne prend pas le godet.",
    CUEN, saisie=unique("+Signe du godet", "Signe de Homans", "Signe de Stemmer", "Signe de Nikolsky")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("oedm-j-god1", "257-04", "signes", "Œdème : lymphœdème", "single", 5,
    "Œdème dur, ne prenant pas le godet, signe de Stemmer : nature ?",
    ["Lymphœdème"],
    ["Peau épaissie", "Orteils"],
    "Différentiel",
    "L’œdème de rétention hydrosodée est blanc, mou, indolore, déclive, bilatéral et garde l’empreinte du doigt (godet). Un œdème dur, sans godet, avec signe de Stemmer (pli cutané du 2e orteil impossible à pincer) évoque un lymphœdème.",
    CEMV, saisie=unique("+Lymphœdème", "Rétention hydrosodée", "Insuffisance veineuse", "Myxœdème")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("oedm-f-cli1", "257-05", "signes", "Œdème rénal : visage", "single", 5,
    "Syndrome néphrotique de l’enfant : localisation des œdèmes au réveil ?",
    ["Visage et paupières"],
    ["Matin", "Décubitus"],
    "Topographie",
    "Rétention hydrosodée : œdèmes blancs, mous, indolores, déclives, bilatéraux, prenant le godet, prise de poids, épanchements (anasarque) ; œdèmes du visage le matin dans le syndrome néphrotique ; lombes et sacrum chez l’alité.",
    CUEN, saisie=unique("+Visage et paupières", "Chevilles", "Mains", "Abdomen")))

# --- couverture 2026-12 (vague 17) ---

# --- couverture 2026-12 (vague 19) ---
C(Carte("oedm-i-phy1", "257-03", "mecanismes", "Œdèmes généralisés : mécanismes", "match", 4,
    "Cause d’œdèmes et mécanisme : appariez.",
    ["Appariement"],
    ["Starling", "Sodium"],
    "Mécanismes",
    "Insuffisance cardiaque et cirrhose : baisse du volume efficace (hypovolémie efficace) avec rétention hydrosodée. Syndrome néphrotique et dénutrition sévère : baisse de la pression oncotique. Sepsis : hyperperméabilité capillaire (fuite capillaire).",
    CUEN, saisie=appariement(("Insuffisance cardiaque", "Baisse du volume efficace"), ("Syndrome néphrotique", "Baisse de la pression oncotique"), ("Sepsis", "Hyperperméabilité capillaire"), ("Dénutrition sévère", "Hypoalbuminémie"))))
C(Carte("oedm-i-phy2", "257-03", "mecanismes", "Œdèmes : rétention sodée", "vrai_faux", 4,
    "Œdèmes généralisés : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Volume"],
    "Physiopathologie",
    "Les œdèmes généralisés traduisent une rétention rénale de sodium et d’eau ; dans l’insuffisance cardiaque et la cirrhose, la baisse du volume efficace active le SRAA ; dans le sepsis, une fuite capillaire.",
    CUEN, saisie=vrai_faux("V Rétention rénale de sodium | Perte rénale de sodium", "V Activation du système rénine-angiotensine | Inhibition du système rénine-angiotensine", "V Fuite capillaire dans le sepsis | Étanchéité capillaire accrue dans le sepsis")))
C(Carte("oedm-i-phy3", "257-03", "mecanismes", "Cirrhose : volume efficace", "unique", 4,
    "Cirrhose avec ascite : volume circulant efficace ?",
    ["Diminué"],
    ["Vasodilatation", "Splanchnique"],
    "Cirrhose",
    "Dans la cirrhose, la vasodilatation splanchnique diminue le volume circulant efficace : activation du SRAA, rétention hydrosodée, ascite et œdèmes, malgré un secteur extracellulaire augmenté.",
    CUEN, saisie=unique("+Diminué", "Augmenté", "Normal", "Variable sans effet")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("oedm-c-def1", "257-01", "signes", "Œdème de rétention hydrosodée", "truefalse", 3,
    "Œdème de rétention hydrosodée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Godet", "Poids"],
    "Définition",
    "Blanc, mou, indolore, prenant le godet, déclive ; cliniquement visible au-delà d’une rétention d’environ 2 à 3 litres, avec une prise de poids ; la pesée quotidienne le dépiste plus tôt ; il peut être localisé ou généralisé.",
    CUEN, saisie=vrai_faux("V Visible après 2 à 3 litres | Visible dès 200 mL", "V Blanc et indolore | Rouge et douloureux", "V Pesée quotidienne le dépiste tôt | Pesée inutile")))
C(Carte("oedm-c-def2", "257-01", "seuils", "Seuil de visibilité d’un œdème", "unique", 3,
    "Rétention hydrosodée : volume avant œdème visible ?",
    ["≈ 2 à 3 litres"],
    ["Godet", "Rétention"],
    "Seuil",
    "L’œdème devient cliniquement visible au-delà d’une rétention d’environ 2 à 3 litres ; la pesée quotidienne le dépiste plus tôt.",
    CUEN, saisie=unique("+≈ 2 à 3 litres", "≈ 200 mL", "≈ 20 litres", "≈ 500 mL")))
C(Carte("oedm-c-def3", "257-01", "signes", "Types d’œdème", "match", 3,
    "Type d’œdème et aspect : appariez.",
    ["Appariement"],
    ["Peau", "Examen"],
    "Sémiologie",
    "Rétention hydrosodée : blanc, mou, prenant le godet. Lymphœdème : ferme, ne prenant pas le godet, signe de Stemmer. Inflammatoire : rouge, chaud, douloureux. Angio-œdème : brutal, visage.",
    CEMV, saisie=appariement(("Rétention hydrosodée", "Godet blanc et mou"), ("Lymphœdème", "Signe de Stemmer"), ("Inflammatoire", "Rouge et chaud"))))

# --- couverture 2026-12 (vague 23) ---
C(Carte("oedm-p-god1", "257-04", "signes", "Signe du godet", "truefalse", 3,
    "Œdème par rétention de sel et d’eau : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Sodium"],
    "Sémiologie",
    "L’œdème de rétention hydrosodée est blanc, mou, indolore, déclive (jambes en position debout, sacrum chez le patient alité), et garde l’empreinte du doigt après une pression de quelques secondes ; il s’accompagne d’une prise de poids.",
    CUEN, saisie=vrai_faux("V Empreinte du doigt persistante | Empreinte du doigt absente", "V Sacrum chez le patient alité | Visage chez le patient alité surtout", "V Prise de poids associée | Perte de poids associée")))
C(Carte("oedm-p-god2", "257-04", "signes", "Lymphœdème", "unique", 4,
    "Pli cutané du 2e orteil impossible à pincer : diagnostic ?",
    ["Lymphœdème"],
    ["Peau", "Membre"],
    "Diagnostic différentiel",
    "Le signe de Stemmer (pli cutané du 2e orteil impossible à pincer) signe un lymphœdème, dur et ne prenant pas le godet, à distinguer de l’œdème de rétention hydrosodée.",
    CEMV, saisie=unique("+Lymphœdème", "Œdème cardiaque", "Myxœdème", "Lipœdème")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("oedm-r2-loc1", "257-07", "etiologies", "Œdème localisé : causes", "match", 3,
    "Associer chaque œdème localisé à sa cause probable.",
    ["Appariement"],
    ["Membre", "Gonflement"],
    "Étiologies",
    "Œdèmes localisés : TVP (unilatéral, douloureux), dermohypodermite bactérienne (rouge, chaud, fébrile), déchirure musculaire, compression (tumeur pelvienne), lymphœdème (dur, signe de Stemmer : impossibilité de pincer la peau à la base du 2e orteil, orteils boudinés). Généralisés : cardiaque, rénal, hépatique, hyperperméabilité capillaire.",
    CUEN, saisie=appariement(("Signe de Stemmer", "Lymphœdème"), ("Jambe rouge chaude fébrile", "Dermohypodermite"), ("Douleur brutale du mollet au sport", "Déchirure musculaire"))))

# --- couverture 2026-12 (vague 30) ---

# --- couverture 2026-12 (vague 34) ---
C(Carte("oedm-b3-uni1", "257-06", "imagerie", "Œdème unilatéral", "unique", 1,
    "Œdème unilatéral récent du membre inférieur : diagnostic à éliminer ?",
    ["Thrombose veineuse profonde"],
    ["Jambe", "Veine"],
    "Unilatéral",
    "Œdèmes généralisés : bandelette urinaire (une protéinurie massive oriente d’emblée vers une cause rénale, à confirmer par protéinurie quantifiée), créatinine, ionogramme, albumine, transaminases, NT-proBNP, TSH. Devant un œdème unilatéral, la thrombose veineuse profonde est à éliminer (écho-doppler selon la probabilité clinique).",
    CEMV, saisie=unique("+Thrombose veineuse profonde", "Syndrome néphrotique", "Insuffisance hépatique", "Hypothyroïdie profonde non traitée")))
C(Carte("oedm-b3-hep1", "257-06", "biologie", "Œdèmes : origine hépatique", "multiple", 2,
    "Œdèmes généralisés : examens orientant vers une cause hépatique ?",
    ["Taux de prothrombine", "Albuminémie", "Transaminases"],
    ["Foie", "Œdèmes"],
    "Foie",
    "Œdèmes généralisés : cause rénale (protéinurie, créatinine), cardiaque (NT-proBNP), hépatique (albumine basse, TP bas, transaminases, bilirubine), dénutrition (albumine) ; une protéinurie massive oriente d’emblée vers une cause rénale.",
    CUEN, saisie=multiple("+Taux de prothrombine", "+Albuminémie", "+Transaminases", "Troponine", "Lipasémie")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("oedm-c3-lym1", "257-07", "etiologies", "Lymphœdème : causes", "multiple", 2,
    "Lymphœdème secondaire du membre inférieur : causes ?",
    ["Curage ganglionnaire", "Radiothérapie pelvienne", "Tumeur pelvienne"],
    ["Lymphe", "Jambe"],
    "Causes",
    "Œdèmes localisés : veineux (TVP, insuffisance veineuse chronique associée à des varices), lymphatiques (lymphœdème : dur, ne prend pas le godet, orteils boudinés, signe de Stemmer : impossibilité de pincer la peau à la base du 2e orteil ; primaire ou secondaire : curage ganglionnaire, radiothérapie, tumeur pelvienne, filariose), inflammatoires (érysipèle), angio-œdème ; œdèmes généralisés : hyperperméabilité capillaire, cardiaque, rénal, hépatique.",
    CEMV, saisie=multiple("+Curage ganglionnaire", "+Radiothérapie pelvienne", "+Tumeur pelvienne", "Insuffisance cardiaque droite", "Hypothyroïdie")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("oedm-e3-lym1", "257-02", "mecanismes", "Lymphœdème : signe", "unique", 2,
    "Lymphœdème : signe d’impossibilité de plisser la peau du 2e orteil ?",
    ["Signe de Stemmer"],
    ["Œdème", "Lymphe"],
    "Signe",
    "Œdèmes localisés : veineux (TVP, insuffisance veineuse : hausse de pression hydrostatique), lymphatique (défaut de drainage : œdème dur, ne prenant pas le godet, signe de Stemmer), inflammatoire (perméabilité capillaire : érysipèle), angio-œdème (bradykinine ou histamine).",
    CEMV, saisie=unique("+Signe de Stemmer", "Signe de Homans", "Signe du godet", "Signe de Lasègue")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("oedm-j3-loc1", "257-02", "mecanismes", "Œdèmes localisés : mécanismes", "match", 2,
    "Associer chaque œdème localisé à son mécanisme",
    ["Appariement"],
    ["Jambe", "Starling"],
    "Starling",
    "Selon l’équilibre de Starling, l’œdème localisé résulte d’une hausse de la pression hydrostatique capillaire (thrombose veineuse profonde, compression), d’une hyperperméabilité capillaire (inflammation, infection, allergie) ou d’un défaut de drainage lymphatique (lymphœdème dur ne prenant pas le godet).",
    CEMV, saisie=appariement(("Thrombose veineuse profonde", "Hausse de pression hydrostatique"), ("Érysipèle", "Hyperperméabilité capillaire"), ("Lymphœdème", "Défaut de drainage lymphatique"))))

# --- couverture 2026-12 (vague 51) ---
C(Carte("oedm-s3-mec1", "257-01", "mecanismes", "Œdème : mécanismes", "multiple", 2,
    "Œdème : mécanismes de formation ?",
    ["Hyperpression veineuse", "Baisse de la pression oncotique", "Hyperperméabilité capillaire"],
    ["Liquide", "Interstitium"],
    "Mécanismes",
    "Œdème : accumulation de liquide dans le secteur interstitiel, avec prise de poids ; il peut être localisé ou généralisé (anasarque avec épanchements des séreuses) ; mécanismes : hyperpression veineuse, baisse de la pression oncotique (hypoalbuminémie), hyperperméabilité capillaire, obstacle lymphatique.",
    CUEN, saisie=multiple("+Hyperpression veineuse", "+Baisse de la pression oncotique", "+Hyperperméabilité capillaire", "Hypertension artérielle", "Hyperkaliémie")))
C(Carte("oedm-s3-dec1", "257-04", "signes", "Œdème hydrosodé : topographie", "unique", 2,
    "Œdème de rétention hydrosodée chez un patient debout : topographie ?",
    ["Membres inférieurs, déclives"],
    ["Œdème", "Position"],
    "Topographie",
    "Œdème de rétention hydrosodée : blanc, mou, indolore, symétrique, déclive (jambes en position debout, lombes chez le patient alité), il prend le godet et garde l’empreinte du doigt après une pression de quelques secondes ; un pli cutané du 2e orteil impossible à pincer (signe de Stemmer) évoque un lymphœdème.",
    CUEN, saisie=unique("+Membres inférieurs, déclives", "Visage et paupières uniquement", "Membres supérieurs uniquement", "Région lombaire et sacrée")))

# --- questions nouvelles v69 ---
C(Carte("v69-257-01", "257-05", "signes", "Moment de la journée", "unique", 2,
    "Œdèmes des chevilles par rétention de sel : à quel moment sont-ils maximaux ?",
    ["Le soir"],
    ["Station debout", "Traces de chaussettes"],
    "Gravité",
    "Debout, l’eau descend vers les chevilles et l’œdème culmine en fin de journée ; la nuit, il se déplace vers le dos et provoque une nycturie.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Le soir", "Au réveil", "À midi", "Avant le lever")))
C(Carte("v69-257-02", "257-08", "medicaments", "Œdèmes résistants", "unique", 6,
    "Œdèmes résistants au furosémide : quelle classe de diurétique ajouter ?",
    ["Thiazidique"],
    ["Blocage séquentiel", "Risque de kaliémie basse"],
    "Tube distal",
    "Associer un thiazidique au diurétique de l’anse bloque deux segments du néphron ; la surveillance de la kaliémie et de la natrémie est rapprochée.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Thiazidique", "Osmotique", "Antagoniste de la vasopressine", "Aucune association possible")))
C(Carte("v69-257-03", "257-08", "seuils", "Vitesse de perte", "unique", 7,
    "Cirrhose, ascite sans œdème des jambes : quelle perte de poids maximale par jour ?",
    ["500 g"],
    ["Sous diurétiques", "Protéger le rein"],
    "Moitié moins qu’avec œdèmes",
    "Sans œdèmes périphériques, on ne dépasse pas 500 g par jour (1 kg avec œdèmes) : au-delà, risque d’insuffisance rénale et d’encéphalopathie.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+500 g", "50 g", "2 kg", "5 kg")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-257-01", "257-04", "signes", "Œdèmes", "unique", 4,
    "Signe du godet : où appuyer chez un patient debout ?",
    ["Face interne du tibia"],
    ["Contre un plan osseux", "Dix secondes"],
    "Sémiologie",
    "La pression se fait contre un plan osseux : crête tibiale ou malléole ; sacrum si alité.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Face interne du tibia", "Pulpe des orteils", "Creux poplité", "Face postérieure du mollet")))
C(Carte("v70-257-02", "257-05", "signes", "Œdèmes", "unique", 4,
    "Rétention de sel : poids gagné avant que les œdèmes soient visibles ?",
    ["3 à 5 kg"],
    ["Pesée", "Secteur interstitiel"],
    "Seuil",
    "Les œdèmes n’apparaissent qu’après 3 à 5 kg de rétention : la pesée est plus précoce.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+3 à 5 kg", "200 à 500 g", "10 à 15 kg", "Plus de 20 kg")))
C(Carte("v70-257-03", "257-05", "signes", "Œdèmes", "unique", 5,
    "Œdèmes d’origine cardiaque : quel signe les distingue de la cirrhose ?",
    ["Turgescence jugulaire"],
    ["Pression veineuse haute", "Décubitus à 45°"],
    "Sémiologie",
    "La pression veineuse centrale est haute dans l’insuffisance cardiaque, normale ou basse dans la cirrhose.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Turgescence jugulaire", "Angiomes stellaires", "Ascite isolée", "Protéinurie massive")))
C(Carte("v70-257-04", "257-05", "signes", "Œdèmes", "unique", 4,
    "Œdème d’une seule jambe : quel mécanisme n’est pas en cause ?",
    ["Rétention rénale de sel"],
    ["Asymétrie", "Atteinte générale exclue"],
    "Sémiologie",
    "Une cause générale donne des œdèmes bilatéraux ; un œdème unilatéral est local.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Rétention rénale de sel", "Compression iliaque", "Obstacle lymphatique", "Inflammation locale")))
C(Carte("v70-257-05", "257-08", "medicaments", "Œdèmes", "unique", 4,
    "Restriction de sel dans les œdèmes : quel apport quotidien viser ?",
    ["Moins de 6 g"],
    ["Diététique", "Pain et charcuterie"],
    "Dose",
    "2 à 6 g de NaCl par jour selon la gravité ; pas de restriction hydrique sans hyponatrémie.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Moins de 6 g", "Moins de 12 g", "Aucun grain", "Moins de 15 g")))
C(Carte("v70-257-06", "257-08", "medicaments", "Œdèmes", "unique", 5,
    "Œdèmes massifs : pourquoi préférer le furosémide IV au comprimé ?",
    ["Absorption intestinale réduite"],
    ["Muqueuse digestive œdématiée", "Efficacité"],
    "Traitement",
    "L’œdème de la muqueuse digestive diminue l’absorption orale.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Absorption intestinale réduite", "Destruction par le sel", "Allergie aux comprimés", "Demi-vie orale trop longue")))
C(Carte("v70-257-07", "257-08", "medicaments", "Œdèmes", "unique", 4,
    "Surveillance d’un traitement diurétique : quel examen sanguin ?",
    ["Ionogramme et créatinine"],
    ["Kaliémie", "Déshydratation"],
    "Exploration",
    "Risque d’hypokaliémie, d’hyponatrémie et d’insuffisance rénale fonctionnelle.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Ionogramme et créatinine", "Bilan hépatique complet", "Hémostase et groupe", "CRP et fibrinogène")))
C(Carte("v70-257-08", "257-08", "medicaments", "Œdèmes", "unique", 5,
    "Œdèmes avec hyponatrémie : quelle mesure ajouter au régime sans sel ?",
    ["Restriction hydrique"],
    ["Excès d’eau libre", "Natrémie < 130"],
    "Nutrition",
    "Hyponatrémie avec œdèmes : inflation hydrosodée, l’eau est restreinte en plus du sel.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Restriction hydrique", "Hydratation abondante", "Eau riche en sodium", "Perfusion de glucosé")))
C(Carte("v70-257-09", "257-08", "medicaments", "Œdèmes", "unique", 4,
    "Œdèmes dus à un inhibiteur calcique : quelle conduite ?",
    ["Changer de médicament"],
    ["Amlodipine", "Diurétique peu efficace"],
    "Traitement",
    "Œdème par vasodilatation : le diurétique est inefficace, il faut réduire ou remplacer.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Changer de médicament", "Ajouter du furosémide", "Supprimer le sel seulement", "Mettre un plâtre")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-257-10", "257-05", "etiologies", "Œdèmes", "unique", 5,
    "Œdème bilatéral des jambes chez un cirrhotique : quel mécanisme principal ?",
    ["Hypoalbuminémie"],
    ["Rétention de sodium", "Hyperaldostéronisme secondaire"],
    "Étiologie",
    "L’insuffisance de synthèse hépatique abaisse la pression oncotique.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Hypoalbuminémie", "Obstruction lymphatique", "Phlébite bilatérale", "Hyperkaliémie")))
C(Carte("v70-257-11", "257-05", "etiologies", "Œdèmes", "unique", 5,
    "Œdèmes bilatéraux récents du sujet âgé : quelle classe antalgique suspecter ?",
    ["AINS"],
    ["Rétention de sel", "HTA aggravée"],
    "Étiologie",
    "Aussi : inhibiteurs calciques, corticoïdes, gabapentinoïdes.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+AINS", "Paracétamol", "Opioïde", "Triptan")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-257-12", "257-01", "mecanismes", "Œdèmes", "unique", 7,
    "Syndrome néphrotique : quelle pression chute et favorise l’œdème ?",
    ["Oncotique"],
    ["Albumine basse", "Loi de Starling"],
    "Mécanisme",
    "La rétention primaire de sel joue aussi un rôle majeur.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Oncotique", "Hydrostatique", "Artérielle systolique", "Intracrânienne")))
C(Carte("v70-257-13", "257-04", "signes", "Signe du godet", "unique", 6,
    "Signe du godet : combien de temps appuyer ?",
    ["10 secondes ou plus"],
    ["Pouce sur un plan osseux", "Empreinte"],
    "Durée",
    "La profondeur de l’empreinte cote la sévérité.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+10 secondes ou plus", "1 seconde", "2 minutes", "10 minutes")))
C(Carte("v70-257-14", "257-04", "signes", "Signe du godet", "unique", 7,
    "Œdème en regard des malléoles mais pas des pieds, hanches épaisses : quoi ?",
    ["Lipœdème"],
    ["Femme", "Douleur au pincement"],
    "Sémiologie",
    "Le pied épargné le distingue du lymphœdème.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Lipœdème", "Lymphœdème", "Phlébite", "Rétention sodée")))
C(Carte("v70-257-15", "257-05", "signes", "Œdèmes", "unique", 7,
    "Œdèmes : quel signe tensionnel oriente vers une cause rénale ?",
    ["HTA"],
    ["Hématurie, protéinurie", "Glomérule"],
    "Sémiologie",
    "Le cirrhotique, lui, a une pression plutôt basse.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+HTA", "Hypotension", "Asymétrie", "Pression pincée")))
C(Carte("v70-257-16", "257-07", "etiologies", "Œdèmes localisés", "unique", 7,
    "Lymphœdème primitif du sujet jeune : quel siège habituel ?",
    ["Membres inférieurs"],
    ["Avant 35 ans", "Dysgénésie des vaisseaux lymphatiques"],
    "Anatomie",
    "Celui du bras suit souvent un curage axillaire.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 257", "https://www.vasculaire.com"), saisie=unique("+Membres inférieurs", "Visage", "Tronc", "Une seule main")))
C(Carte("v70-257-17", "257-07", "etiologies", "Œdèmes localisés", "unique", 6,
    "Bras gonflé douloureux après une chimiothérapie sur chambre implantable : cause ?",
    ["Thrombose veineuse"],
    ["Circulation collatérale", "Doppler"],
    "Étiologie",
    "Anticoagulation ; cathéter laissé s’il fonctionne.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 257", "https://www.vasculaire.com"), saisie=unique("+Thrombose veineuse", "Lymphœdème", "Goutte", "Algodystrophie")))
C(Carte("v70-257-18", "257-08", "complications", "Traitement des œdèmes", "unique", 6,
    "Spironolactone et insuffisance rénale : quel danger ?",
    ["Hyperkaliémie"],
    ["Épargne le potassium", "Majoré par IEC"],
    "Complication",
    "Arrêt en cas de DFG < 30 mL/min.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Hyperkaliémie", "Hypokaliémie", "Hypercalcémie", "Alcalose")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-257-19", "257-06", "biologie", "Œdèmes", "unique", 7,
    "Œdèmes sans protéinurie ni insuffisance d’organe : quel dosage hormonal ?",
    ["TSH"],
    ["Myxœdème", "Sans godet"],
    "Biologie",
    "Peau sèche et épaissie.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+TSH", "Prolactine", "Testostérone", "Calcitonine")))
C(Carte("v70-257-20", "257-08", "prises-en-charge", "Œdèmes", "unique", 7,
    "Œdème veineux chronique : quel traitement est contre-indiqué si l’IPS est < 0,6 ?",
    ["Compression forte"],
    ["Artériopathie sévère", "Risque de nécrose"],
    "Prise en charge",
    "IPS à mesurer avant toute contention.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Compression forte", "Surélévation", "Drainage postural", "Soins de peau")))
C(Carte("v70-257-21", "257-08", "medicaments", "Œdèmes", "unique", 7,
    "Perfusion d’albumine au cours du syndrome néphrotique : quelle indication ?",
    ["Hypovolémie symptomatique"],
    ["Hypotension, douleurs abdominales", "Effet transitoire"],
    "Traitement",
    "Risque de surcharge pulmonaire.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Hypovolémie symptomatique", "Tout œdème des chevilles", "Protéinurie isolée", "HTA")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-257-22", "257-01", "mecanismes", "Œdèmes", "unique", 7,
    "Œdème sous inhibiteur calcique : quel mécanisme ?",
    ["Vasodilatation artériolaire"],
    ["Chevilles, le soir", "Diurétiques inefficaces"],
    "Repère",
    "IEC associé : diminue l’œdème.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Vasodilatation artériolaire", "Rétention hydrosodée", "Fuite lymphatique", "Hypoalbuminémie")))
C(Carte("v70-257-23", "257-01", "mecanismes", "Œdèmes", "unique", 7,
    "Œdème angioneurotique : quel mécanisme ?",
    ["Hyperperméabilité capillaire"],
    ["Bradykinine ou histamine", "Fugace, asymétrique"],
    "Repère",
    "Pas de godet.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Hyperperméabilité capillaire", "Hypoalbuminémie", "Obstacle lymphatique", "Rétention de sel")))
C(Carte("v70-257-24", "257-04", "signes", "Œdèmes", "unique", 7,
    "Œdème bilatéral dur, sans godet, chez un hypothyroïdien : quel nom ?",
    ["Myxœdème"],
    ["Peau infiltrée, sèche", "Mucopolysaccharides"],
    "Sémiologie",
    "Régresse sous lévothyroxine.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Myxœdème", "Anasarque", "Lipœdème", "Érysipèle")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-257-25", "257-02", "signes", "Œdèmes", "unique", 7,
    "Gros membre indolore, froid, dos du pied bombé, sans godet : quel œdème ?",
    ["Lymphœdème"],
    ["Orteils carrés", "Drainage, bandage"],
    "Sémiologie",
    "Secondaire : curage, filariose.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 257", "https://www.vasculaire.com"), saisie=unique("+Lymphœdème", "Thrombose", "Érysipèle", "Œdème cardiaque")))
C(Carte("v70-257-26", "257-03", "signes", "Œdèmes", "unique", 7,
    "Œdème matinal des paupières, mou et blanc : quelle origine ?",
    ["Rénale"],
    ["Bandelette urinaire", "Prise de poids"],
    "Sémiologie",
    "Syndrome néphrotique.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Rénale", "Cardiaque", "Hépatique", "Veineuse")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-257-27", "257-05", "signes", "Œdèmes", "unique", 7,
    "Œdème rénal ou cardiaque : quel signe manque dans le syndrome néphrotique pur ?",
    ["Orthopnée"],
    ["Pas de surcharge pulmonaire", "Pression jugulaire normale"],
    "Sémiologie",
    "L’œdème pulmonaire y est exceptionnel.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Orthopnée", "Godet", "Œdème palpébral", "Anasarque")))
C(Carte("v70-257-28", "257-06", "biologie", "Œdèmes", "unique", 7,
    "Œdèmes d’une cirrhose : quel profil protéique sanguin ?",
    ["Albumine basse, bloc bêta-gamma"],
    ["TP abaissé", "Pas de protéinurie"],
    "Biologie",
    "IgA augmentées si alcool.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Albumine basse, bloc bêta-gamma", "Albumine haute, gamma nulles", "Pic monoclonal étroit", "Alpha-2 très élevées")))
C(Carte("v71-257-01", "257-04", "signes", "Appuyer sur l’os", "unique", 3,
    "Pour chercher le godet, sur quelle surface osseuse presse-t-on ?",
    ["Face interne du tibia"],
    ["Peau contre l’os", "Au sacrum si alité"],
    "Zone",
    "Chez un malade alité, on presse le sacrum, plus bas que les jambes.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Face interne du tibia", "Face antérieure du fémur", "Malléole externe", "Creux poplité")))
C(Carte("v71-257-02", "257-04", "signes", "Durée d’appui", "unique", 4,
    "Combien de temps presser la peau avant de conclure à l’absence de godet ?",
    ["10 secondes"],
    ["Pression ferme du pouce", "Dépression persistante"],
    "Durée",
    "Un appui trop bref fait manquer un œdème discret.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+10 secondes", "1 seconde", "1 minute", "5 minutes")))
C(Carte("v71-257-03", "257-04", "signes", "Nom du creux", "unique", 2,
    "Comment appelle-t-on le creux laissé par le doigt dans un œdème ?",
    ["Godet"],
    ["Eau et sel retenus", "Mou et indolore"],
    "Nom",
    "Il manque dans le lymphœdème ancien et le myxœdème.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Godet", "Cupule", "Sillon", "Pli")))
C(Carte("v71-257-04", "257-04", "mecanismes", "Sel retenu", "unique", 3,
    "Œdèmes bilatéraux mous et blancs : quel mécanisme général ?",
    ["Rétention hydrosodée"],
    ["Cœur, foie, rein", "Prise de poids"],
    "Mécanisme",
    "Cœur, foie et rein aboutissent tous à garder l’eau et le sel.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Rétention hydrosodée", "Obstacle lymphatique", "Inflammation locale", "Thrombose veineuse")))
C(Carte("v71-257-05", "257-05", "signes", "Œdème de l’alité", "unique", 2,
    "Où chercher l’œdème d’un patient qui reste couché ?",
    ["Lombes et sacrum"],
    ["Déclivité", "Godet au bas du dos"],
    "Zone",
    "Le liquide descend au point le plus bas : retourner le patient pour voir.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Lombes et sacrum", "Chevilles", "Paupières seules", "Mains")))
C(Carte("v71-257-06", "257-05", "signes", "Œdème du matin", "unique", 3,
    "Où gonfle un enfant néphrotique à son réveil ?",
    ["Visage et paupières"],
    ["Tissu lâche", "Bandelette urinaire"],
    "Zone",
    "On croit souvent à une allergie : la bandelette corrige l’erreur.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Visage et paupières", "Chevilles", "Dos de la main", "Ventre seul")))
C(Carte("v71-257-07", "257-05", "signes", "Œdème du soir", "unique", 2,
    "À quelle heure de la journée les chevilles du cardiaque gonflent-elles le plus ?",
    ["Le soir"],
    ["Station debout", "Chaussures serrées"],
    "Moment",
    "La nuit, le liquide remonte : d’où les levers pour uriner.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Le soir", "Au réveil", "À midi", "Au milieu de la nuit")))
C(Carte("v71-257-08", "257-05", "seuils", "Poids avant œdème", "unique", 5,
    "Combien de kilos prend-on avant que l’œdème se voie ?",
    ["3 à 5 kg"],
    ["Pesée quotidienne", "Alerte précoce"],
    "Kilos",
    "Deux kilos en trois jours suffisent à appeler son cardiologue.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+3 à 5 kg", "0,2 à 0,5 kg", "10 à 15 kg", "20 kg")))
C(Carte("v71-257-09", "257-05", "signes", "Cou et chevilles", "unique", 4,
    "Quel signe du cou trahit une cause cardiaque aux œdèmes ?",
    ["Turgescence jugulaire"],
    ["Reflux hépatojugulaire", "Demi-assis à 45°"],
    "Signe",
    "Elle manque dans la cirrhose et dans le syndrome néphrotique.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Turgescence jugulaire", "Goitre", "Ganglion", "Raideur de nuque")))
C(Carte("v71-257-10", "257-05", "etiologies", "Antalgique et œdème", "unique", 4,
    "Quel antidouleur fait gonfler les jambes d’un sujet âgé ?",
    ["AINS"],
    ["Sel retenu", "HTA, rein"],
    "Classe",
    "Amlodipine, corticoïdes et gabapentinoïdes donnent aussi des œdèmes.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+AINS", "Paracétamol", "Tramadol", "Néfopam")))
C(Carte("v71-257-11", "257-05", "mecanismes", "Albumine et œdème", "unique", 5,
    "Quelle protéine manquante explique en partie les œdèmes du cirrhotique ?",
    ["Albumine"],
    ["Pression oncotique", "Foie, rein, dénutrition"],
    "Protéine",
    "L’hypertension portale et l’aldostérone y participent.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Albumine", "Fibrinogène", "Transferrine", "Haptoglobine")))
C(Carte("v71-257-12", "257-07", "etiologies", "Botte de peau dure", "unique", 5,
    "Quelle affection explique une lipodermatosclérose de la jambe ?",
    ["Insuffisance veineuse chronique"],
    ["Dermite ocre", "Œdème du soir"],
    "Affection",
    "La compression ralentit l’évolution vers l’ulcère.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 257", "https://www.vasculaire.com"), saisie=unique("+Insuffisance veineuse chronique", "Artériopathie oblitérante", "Insuffisance cardiaque", "Hypothyroïdie")))
C(Carte("v71-257-13", "257-07", "signes", "Lipœdème ou lymphœdème", "unique", 6,
    "Quel signe présent au pied distingue un lymphœdème d’un lipœdème ?",
    ["Signe de Stemmer"],
    ["2e orteil", "Peau épaissie"],
    "Signe",
    "Dans le lipœdème, le pied est épargné.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 257", "https://www.vasculaire.com"), saisie=unique("+Signe de Stemmer", "Signe de Homans", "Signe de Lasègue", "Signe de Babinski")))
C(Carte("v71-257-14", "257-05", "signes", "Stade extrême", "unique", 3,
    "Comment nomme-t-on le stade extrême de la rétention hydrosodée ?",
    ["Anasarque"],
    ["Plèvre et péritoine touchés", "Prise de poids majeure"],
    "Terme",
    "Une plèvre et un péritoine pleins l’accompagnent.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Anasarque", "Lymphœdème", "Myxœdème", "Angiœdème")))
C(Carte("v71-257-15", "257-05", "mecanismes", "Eau hors des vaisseaux", "unique", 4,
    "Quelle anomalie sanguine laisse l’eau quitter les capillaires ?",
    ["Hypoalbuminémie"],
    ["Pression oncotique basse", "Cirrhose ou dénutrition"],
    "Anomalie",
    "Elle explique les œdèmes blancs et mous.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Hypoalbuminémie", "Hyperkaliémie", "Polyglobulie", "Hypernatrémie")))
C(Carte("v71-257-16", "257-05", "signes", "Œdème cardiaque ou non", "unique", 4,
    "Quel symptôme oriente un œdème bilatéral vers une origine cardiaque ?",
    ["Orthopnée"],
    ["Oreillers ajoutés", "Turgescence jugulaire"],
    "Symptôme",
    "Elle manque dans un syndrome néphrotique pur.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Orthopnée", "Prurit", "Hématurie", "Diarrhée")))
C(Carte("v71-257-17", "257-05", "mecanismes", "Deux jambes du cardiaque", "unique", 4,
    "Pourquoi un insuffisant cardiaque gonfle-t-il des deux jambes ?",
    ["Rétention rénale de sel"],
    ["Système rénine activé", "Bas débit"],
    "Mécanisme",
    "D’où l’effet des diurétiques et du régime.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Rétention rénale de sel", "Obstruction lymphatique", "Inflammation locale", "Rupture musculaire")))
C(Carte("v71-257-18", "257-08", "medicaments", "Ventre plein d’eau", "unique", 3,
    "Quel diurétique s’oppose à l’aldostérone du cirrhotique ?",
    ["Spironolactone"],
    ["Hyperaldostéronisme", "Kaliémie à suivre"],
    "Molécule",
    "On ajoute le furosémide si besoin.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Spironolactone", "Hydrochlorothiazide", "Mannitol", "Acétazolamide")))
C(Carte("v71-257-19", "257-08", "medicaments", "Œdème qui résiste", "unique", 5,
    "Furosémide à forte dose insuffisant : quelle classe ajouter pour bloquer le tube distal ?",
    ["Thiazidiques"],
    ["Blocage séquentiel", "Kaliémie et natrémie à suivre"],
    "Classe",
    "L’effet peut être brutal : on contrôle le ionogramme.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Thiazidiques", "Inhibiteurs calciques", "Bêtabloquants", "Digitaliques")))
C(Carte("v71-257-20", "257-08", "medicaments", "Tube digestif gonflé", "unique", 5,
    "Anasarque : pourquoi le furosémide avalé agit-il mal ?",
    ["Absorption intestinale réduite"],
    ["Paroi digestive œdémateuse", "Voie veineuse préférée"],
    "Raison",
    "Le relais oral se fait une fois l’œdème digestif parti.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Absorption intestinale réduite", "Élimination trop rapide", "Allergie croisée", "Fixation sur l’os")))
C(Carte("v71-257-21", "257-08", "prises-en-charge", "Sodium bas et œdèmes", "unique", 4,
    "Œdèmes et natrémie à 126 : quelle mesure en plus du régime ?",
    ["Restriction hydrique"],
    ["Excès d’eau supérieur à l’excès de sel", "500 à 1 000 mL"],
    "Mesure",
    "Donner du sel aggraverait les œdèmes.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Restriction hydrique", "Apport de sel", "Perfusion de glucosé", "Boissons abondantes")))
C(Carte("v71-257-22", "257-08", "medicaments", "Chevilles et amlodipine", "unique", 3,
    "Chevilles gonflées sous amlodipine : quelle conduite ?",
    ["Changer de médicament"],
    ["Vasodilatation, pas de rétention", "Diurétique inutile"],
    "Conduite",
    "Associer un IEC réduit aussi ce gonflement.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Changer de médicament", "Ajouter un diurétique", "Doubler la dose", "Faire un écho-doppler annuel")))
C(Carte("v71-257-23", "257-06", "biologie", "Avant toute prise de sang", "unique", 1,
    "Paupières et chevilles gonflées : quel test au bout du couloir ?",
    ["Bandelette urinaire"],
    ["Protéines", "Sang"],
    "Test",
    "Trois croix de protéines orientent vers le rein.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Bandelette urinaire", "Glycémie capillaire", "Oxymétrie", "Test de grossesse")))
C(Carte("v71-257-24", "257-06", "imagerie", "Un mollet plus gros que l’autre", "unique", 1,
    "Score de Wells élevé pour une grosse jambe : quel examen d’emblée ?",
    ["Écho-doppler veineux"],
    ["Compression des veines", "Sans injection"],
    "Examen",
    "Une veine non compressible signe le caillot.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Écho-doppler veineux", "D-dimères seuls", "Radiographie du tibia", "Artériographie")))
C(Carte("v71-257-25", "257-06", "maladies", "Une seule jambe", "unique", 1,
    "Grosse jambe rouge et douloureuse d’apparition brutale : quelle urgence écarter ?",
    ["Thrombose veineuse profonde"],
    ["Score de Wells", "Risque embolique"],
    "Urgence",
    "Son risque immédiat est l’embolie pulmonaire.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Thrombose veineuse profonde", "Lymphœdème congénital précoce", "Insuffisance rénale", "Lipœdème")))
C(Carte("v71-257-26", "257-06", "biologie", "Deux bosses qui fusionnent", "unique", 3,
    "Électrophorèse d’un foie cirrhotique avec ascite : quel tracé ?",
    ["Albumine basse, bloc bêta-gamma"],
    ["IgA élevées", "Pression oncotique"],
    "Tracé",
    "Le bloc est dû à l’élévation des IgA.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Albumine basse, bloc bêta-gamma", "Pic étroit des gamma isolé", "Alpha-2 élevées et gamma basses", "Tracé normal")))
C(Carte("v71-257-27", "257-01", "signes", "Du visage aux séreuses", "unique", 2,
    "Syndrome néphrotique majeur : quel mot pour œdèmes, ascite et épanchement pleural ?",
    ["Anasarque"],
    ["Poids en forte hausse", "Séreuses remplies"],
    "Terme",
    "Il traduit une rétention sodée massive.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Anasarque", "Lymphœdème", "Myxœdème", "Lipœdème")))
C(Carte("v71-257-28", "257-01", "mecanismes", "Rougeurs et chevilles gonflées", "unique", 2,
    "Flushs et chevilles gonflées sous amlodipine : quel mécanisme ?",
    ["Vasodilatation artériolaire"],
    ["Diurétiques peu efficaces", "Dose-dépendant"],
    "Mécanisme",
    "Un IEC associé réduit cet effet.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Vasodilatation artériolaire", "Rétention sodée rénale", "Hypoalbuminémie", "Obstruction lymphatique")))
C(Carte("v71-257-29", "257-05", "mecanismes", "La protéine qui retient l’eau", "unique", 1,
    "Baisse de la pression oncotique : quelle protéine plasmatique fait défaut ?",
    ["Albumine"],
    ["Synthèse hépatique", "Œdèmes mous et symétriques"],
    "Protéine",
    "Cirrhose, dénutrition et néphrose l’abaissent.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Albumine", "Fibrinogène", "Transferrine", "Haptoglobine")))
C(Carte("v71-257-30", "257-08", "seuils", "Un demi-litre au plus", "unique", 2,
    "Ascite isolée : quelle perte de poids quotidienne sous diurétiques ne pas dépasser ?",
    ["500 g"],
    ["Résorption lente", "Risque rénal"],
    "Limite",
    "Avec des œdèmes des jambes, on tolère un kilogramme.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+500 g", "50 g", "2 kg", "5 kg")))
C(Carte("v71-257-31", "257-08", "prises-en-charge", "Moins salé, pas sans sel", "unique", 1,
    "Syndrome œdémateux : combien de sel par jour au plus ?",
    ["Moins de 6 g"],
    ["Dénutrition à éviter", "Plats préparés et pain"],
    "Quantité",
    "Un régime plus strict fait perdre l’appétit.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Moins de 6 g", "Moins de 1 g", "Moins de 12 g", "Moins de 20 g")))
C(Carte("v71-257-32", "257-08", "prises-en-charge", "Le sang sous furosémide", "unique", 1,
    "Furosémide au long cours : quel bilan sanguin répéter ?",
    ["Ionogramme et créatinine"],
    ["Potassium, sodium", "Volémie"],
    "Bilan",
    "Kaliémie, natrémie et volémie se dérèglent d’abord.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Ionogramme et créatinine", "NFS et CRP", "TSH et calcitonine", "Bilirubine et lipase")))
C(Carte("v71-257-33", "257-08", "complications", "Un ion qui s’accumule", "unique", 1,
    "Anti-aldostérone : quelle anomalie ionique redouter quand le rein faiblit ?",
    ["Hyperkaliémie"],
    ["Association aux IEC", "ECG"],
    "Anomalie",
    "L’association à un IEC ou au triméthoprime aggrave le risque.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Hyperkaliémie", "Hypokaliémie", "Hypercalcémie", "Hypernatrémie")))
C(Carte("v71-257-34", "257-08", "prises-en-charge", "Des artères trop fines", "unique", 2,
    "Artérite sévère et jambes gonflées : quel traitement veineux proscrire ?",
    ["Compression forte"],
    ["IPS avant la prescription", "Risque de nécrose"],
    "Traitement",
    "Elle peut provoquer une nécrose cutanée.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Compression forte", "Marche quotidienne", "Surélévation modérée", "Hydratation cutanée")))
C(Carte("v71-257-35", "257-08", "medicaments", "Pas pour l’œdème seul", "unique", 3,
    "Néphrose de l’enfant : quand perfuser de l’albumine ?",
    ["Hypovolémie symptomatique"],
    ["Douleurs abdominales, tachycardie", "Effet transitoire"],
    "Indication",
    "L’albumine perfusée fuit en quelques heures dans les urines.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Hypovolémie symptomatique", "Œdèmes discrets", "Protéinurie isolée", "Cholestérol élevé")))
C(Carte("v71-257-36", "257-02", "maladies", "Un membre qui ne prend pas le godet", "unique", 2,
    "Bras gonflé un an après un curage axillaire, indolore, peau froide : quel œdème ?",
    ["Lymphœdème"],
    ["Signe de Stemmer", "Bandages, drainage"],
    "Diagnostic",
    "On le traite par bandages et drainage.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 257", "https://www.vasculaire.com"), saisie=unique("+Lymphœdème", "Thrombose veineuse", "Érysipèle", "Œdème cardiaque")))
C(Carte("v71-257-37", "257-02", "signes", "Un pli impossible", "unique", 1,
    "Jambe gonflée depuis un curage inguinal : quel signe cherche-t-on au deuxième orteil ?",
    ["Signe de Stemmer"],
    ["Peau impossible à pincer", "Œdème lymphatique"],
    "Signe",
    "La peau ne se laisse plus pincer.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 257", "https://www.vasculaire.com"), saisie=unique("+Signe de Stemmer", "Signe de Homans", "Signe de Babinski", "Signe de Trendelenburg")))
C(Carte("v71-257-38", "257-03", "mecanismes", "Trop d’eau, mais mal placée", "unique", 2,
    "Insuffisance cardiaque congestive : que devient le volume circulant efficace ?",
    ["Diminué"],
    ["Rénine et aldostérone activées", "Rétention de sodium"],
    "Évolution",
    "Le rein perçoit une hypovolémie malgré les œdèmes.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Diminué", "Augmenté", "Inchangé", "Doublé")))
C(Carte("v71-257-39", "257-03", "signes", "La taie d’oreiller imprimée", "unique", 1,
    "Œdèmes blancs, mous, avec protéines aux urines : quelle origine ?",
    ["Rénale"],
    ["Prédominance au visage le matin", "Bandelette fortement positive"],
    "Origine",
    "Dans l’insuffisance cardiaque, les jugulaires sont turgescentes.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Rénale", "Cardiaque", "Hépatique", "Thyroïdienne")))
C(Carte("v71-257-40", "257-04", "signes", "La marque reste", "unique", 1,
    "Œdème par rétention sodée : que laisse la pression prolongée ?",
    ["Une empreinte du doigt"],
    ["Blanc, mou, indolore", "Déclive"],
    "Trace",
    "Le lymphœdème ancien, lui, ne prend pas le godet.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 257", "https://cuen.fr"), saisie=unique("+Une empreinte du doigt", "Une bulle claire", "Une ecchymose", "Une douleur vive")))
C(Carte("v71-257-41", "257-07", "medicaments", "L’antidouleur qui gonfle", "unique", 2,
    "Œdèmes des membres inférieurs : quel médicament des douleurs neuropathiques peut les causer ?",
    ["La prégabaline"],
    ["Gabapentinoïde", "Prise de poids"],
    "Médicament",
    "L’amlodipine et les corticoïdes en causent aussi.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 257", "https://www.vasculaire.com"), saisie=unique("+La prégabaline", "L’amitriptyline", "La lidocaïne en emplâtre", "La duloxétine")))
C(Carte("v71-257-42", "257-07", "signes", "Le soir, c’est pire", "unique", 1,
    "Œdème veineux : quelle posture le majore ?",
    ["La station debout"],
    ["Fin de journée", "Chaleur"],
    "Posture",
    "La contention et la marche le soulagent.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 257", "https://www.vasculaire.com"), saisie=unique("+La station debout", "La position allongée", "Les jambes surélevées", "La natation")))
C(Carte("v71-257-43", "257-07", "etiologies", "Un claquement au mollet", "unique", 1,
    "Œdème localisé du mollet après un sprint douloureux : quelle cause ?",
    ["Une déchirure musculaire"],
    ["Ecchymose", "Pas de fièvre"],
    "Cause",
    "L’échographie élimine une thrombose veineuse.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 257", "https://www.vasculaire.com"), saisie=unique("+Une déchirure musculaire", "Un lymphœdème", "Une dermohypodermite", "Un syndrome néphrotique")))
