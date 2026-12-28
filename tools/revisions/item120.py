"""Item 120 · Complications de l’immobilité et du décubitus."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNEG = ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 120 Complications de l’immobilité et du décubitus", "https://www.sfgg.org")
NPIAP = ("NPIAP/EPUAP/PPPIA · Prevention and Treatment of Pressure Ulcers/Injuries: International Guideline (2019)", "https://www.internationalguideline.com")

LOT = Lot(items=[120], theme={120: "geriatrie"}, icone={120: "care"}, etiquette={120: "Immobilité et décubitus"})
C = LOT.cartes.append

C(Carte("imob-definition", "120-01", "maladies", "Définition de l’immobilisation", "single", 2,
    "Comment définit-on l’immobilisation ?",
    ["Restriction de mobilité imposée ou subie"],
    ["Alitement", "Contention"],
    "Définition",
    "L’immobilisation est une restriction, imposée ou subie, de la mobilité d’une partie ou de l’ensemble du corps : alitement prolongé (maladie aiguë, chirurgie, coma), immobilisation d’un membre (plâtre, attelle), contention, déficit neurologique, douleur, ou réduction d’activité liée à la peur ou à l’environnement. Ses complications touchent tous les organes, d’autant plus vite que le sujet est âgé et fragile ; elles doivent être prévenues dès le premier jour.",
    CNEG, saisie=unique("+Restriction imposée ou subie de la mobilité", "Repos volontaire de moins de 24 heures", "Paralysie définitive", "Sédation en réanimation")))
C(Carte("imob-desadaptation", "120-02", "signes", "Syndrome de désadaptation psychomotrice", "multi", 1,
    "Quels signes dépistent un syndrome de désadaptation psychomotrice ?",
    ["Rétropulsion, troubles de la marche, peur de tomber"],
    ["Posture", "Akinésie axiale"],
    "Syndrome de désadaptation psychomotrice",
    "Le syndrome de désadaptation psychomotrice (décompensation des fonctions posturales et motrices, souvent après alitement ou chute) associe : rétropulsion en position assise et debout, troubles de la marche (petits pas, élargissement du polygone, appui talonnier, flexion des genoux, absence de déroulement du pas), akinésie axiale, hypertonie d’opposition, perte des réactions d’adaptation posturale et parachutes, et une composante psychocomportementale (peur de tomber, anxiété, bradyphrénie, repli). Il se dépiste en faisant asseoir et lever le patient ; il impose une rééducation précoce.",
    CNEG, saisie=multiple("+Rétropulsion en position assise", "+Marche à petits pas avec appui talonnier", "+Hypertonie d’opposition", "+Peur de tomber", "Hypotonie flasque des quatre membres", "Hyperréflexie avec clonus")))
C(Carte("imob-precoces", "120-03", "complications", "Complications précoces du décubitus", "multi", 1,
    "Quelles complications précoces menacent un patient alité ?",
    ["Escarres, thrombose veineuse, pneumopathie, rétention, fécalome"],
    ["Premiers jours", "Stase veineuse"],
    "Complications précoces",
    "Complications précoces (premiers jours) : escarres (en quelques heures), maladie thromboembolique veineuse, pneumopathie d’inhalation et encombrement bronchique, rétention urinaire et infection urinaire, constipation et fécalome, déshydratation, hypotension orthostatique (désadaptation cardiovasculaire), confusion, syndrome de désadaptation psychomotrice, perte musculaire rapide.",
    CNEG, saisie=multiple("+Escarre", "+Thrombose veineuse profonde", "+Pneumopathie d’inhalation", "+Rétention urinaire", "+Fécalome", "Cataracte")))
C(Carte("imob-tardives", "120-04", "complications", "Autres complications du décubitus", "sort", 2,
    "Classez chaque complication du décubitus : précoce ou tardive ?",
    ["Rétractions tendineuses → tardive"],
    ["Ostéoporose", "Ankylose"],
    "Complications tardives",
    "Précoces (jours) : escarres, thrombose veineuse, pneumopathie, rétention urinaire, fécalome, hypotension orthostatique, confusion. Tardives (semaines) : amyotrophie et perte de force, rétractions tendineuses et attitudes vicieuses (équin, flessum de hanche et de genou), ankyloses, ostéoporose d’immobilisation et hypercalciurie (lithiases), dénutrition, dépression, perte d’autonomie, grabatisation. Chez le sujet âgé, une journée d’alitement peut faire perdre environ 1 à 5 % de la force musculaire.",
    CNEG, saisie=tri("Précoce", "Tardive",
        a=["Escarre du sacrum", "Hypotension orthostatique", "Fécalome"],
        b=["Rétraction en équin", "Ostéoporose d’immobilisation", "Lithiase urinaire calcique", "Ankylose du genou"])))
C(Carte("imob-physio", "120-05", "mecanismes", "Mécanismes des complications du décubitus", "match", 2,
    "Associez chaque complication à son mécanisme principal.",
    ["Escarre → ischémie par compression"],
    ["Stase", "Pression"],
    "Physiopathologie",
    "Escarre : compression prolongée des tissus entre un plan dur et une saillie osseuse, dépassant la pression de perfusion capillaire, avec ischémie puis nécrose, aggravée par les forces de cisaillement, la macération et la dénutrition. Thrombose veineuse : stase (absence de pompe musculaire du mollet), triade de Virchow. Ostéoporose et hypercalciurie : absence de contraintes mécaniques, résorption osseuse. Hypotension orthostatique : baisse du volume plasmatique et perte du baroréflexe. Pneumopathie : diminution de la ventilation des bases, troubles de déglutition, toux inefficace.",
    CNEG, saisie=appariement(("Escarre", "Ischémie par compression tissulaire"), ("Thrombose veineuse profonde", "Stase veineuse"), ("Ostéoporose d’immobilisation", "Absence de contraintes mécaniques"), ("Hypotension orthostatique", "Baisse du volume plasmatique"))))
C(Carte("imob-prevention", "120-06", "prises-en-charge", "Prévenir les complications du décubitus", "multi", 1,
    "Quelles mesures préviennent les complications précoces du décubitus ?",
    ["Mobilisation précoce, supports, HBPM, hydratation"],
    ["Mobilisation", "Points d’appui"],
    "Décubitus",
    "Prévention : limiter l’alitement et verticaliser le plus tôt possible, mobilisation active et passive quotidienne (kinésithérapie), changements de position toutes les 2 à 3 heures, support adapté (matelas à air ou mousse viscoélastique selon le risque), inspection quotidienne de la peau, hygiène et prévention de la macération, apports nutritionnels et hydriques suffisants, prévention thromboembolique (HBPM, contention selon le risque), kinésithérapie respiratoire et position demi-assise pour les repas, surveillance de la diurèse et du transit, maintien du lien social et de l’orientation.",
    CNEG, saisie=multiple("+Verticalisation précoce", "+Changements de position réguliers", "+Matelas adapté au risque d’escarre", "+Prévention thromboembolique selon le risque", "Massages des zones rougies", "Maintien strict au lit")))
C(Carte("imob-stades", "120-07", "signes", "Stades d’escarre", "match", 1,
    "Associez chaque aspect d’escarre à son stade.",
    ["Érythème ne blanchissant pas → stade 1"],
    ["Peau intacte", "Os"],
    "Stades d’escarre",
    "Classification NPIAP/EPUAP : stade 1, érythème persistant ne blanchissant pas à la pression, sur peau intacte ; stade 2, perte partielle de l’épaisseur de la peau (phlyctène, abrasion, ulcération superficielle) ; stade 3, perte de toute l’épaisseur cutanée, hypoderme visible, sans exposition des muscles, tendons ou os ; stade 4, perte tissulaire profonde avec exposition de muscle, tendon ou os. Une escarre recouverte de nécrose ne peut être stadée avant détersion. Le massage des zones à risque est à proscrire.",
    NPIAP, saisie=appariement(("Érythème persistant sur peau intacte", "Stade 1"), ("Phlyctène", "Stade 2"), ("Perte de toute l’épaisseur cutanée sans os visible", "Stade 3"), ("Os exposé", "Stade 4"))))
C(Carte("imob-fdr-escarre", "120-08", "etiologies", "Facteurs de risque d’escarre", "multi", 1,
    "Quels facteurs augmentent le risque d’escarre ?",
    ["Immobilité, dénutrition, incontinence, troubles sensitifs"],
    ["Braden", "Macération"],
    "Facteurs de risque",
    "Facteurs extrinsèques : pression prolongée, cisaillement, frottement, macération (incontinence urinaire et fécale, transpiration). Facteurs intrinsèques : immobilité, troubles de la sensibilité (neuropathie, paraplégie), troubles de la conscience, dénutrition et hypoalbuminémie, déshydratation, âge, hypoperfusion (insuffisance cardiaque, artériopathie, choc), anémie, fièvre. Le risque s’évalue par des échelles (Braden, Norton) dès l’admission, associées au jugement clinique.",
    NPIAP, saisie=multiple("+Immobilité", "+Dénutrition", "+Incontinence", "+Troubles de la sensibilité", "Hypertension artérielle traitée", "Bon état nutritionnel")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "imob-fdr-escarre": "edn-120-08-v56",
    "imob-definition": "edn-120-01-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("imob-v-retro", "120-02", "signes", "Désadaptation psychomotrice", "single", 5,
    "Sujet âgé, ne tient plus debout, tronc projeté en arrière : syndrome ?",
    ["Désadaptation psychomotrice"],
    ["Rétropulsion", "Chute", "Posture"],
    "Sujet âgé",
    "Syndrome de désadaptation psychomotrice : rétropulsion du tronc en position assise et debout, élargissement du polygone de sustentation, marche à petits pas, réactions parachutes absentes, peur de tomber (phobie de la verticalité). Dépister après chute ou alitement ; rééducation précoce.",
    CNEG, saisie=unique("+Désadaptation psychomotrice", "Syndrome cérébelleux statique", "Maladie de Parkinson débutante", "Hydrocéphalie à pression normale")))
C(Carte("imob-v-prev", "120-06", "prises-en-charge", "Prévention des complications du décubitus", "truefalse", 4,
    "Prévention des complications du décubitus : vrai ou faux ?",
    ["Lever précoce, supports, changements de position"],
    ["Escarre", "Thrombose", "Posture"],
    "Mobilisation",
    "Prévenir les complications du décubitus : verticalisation et mobilisation les plus précoces possibles, changements de position toutes les 2 à 4 heures, supports adaptés (matelas à air), hydratation et nutrition, prévention thromboembolique (HBPM) si risque, kinésithérapie respiratoire, surveillance du transit et des urines.",
    NPIAP, saisie=vrai_faux("V Les changements de position se font toutes les 2 à 4 heures | Les changements de position se font une fois par jour",
                            "V La verticalisation doit être la plus précoce possible | La verticalisation doit attendre la fin de l’épisode aigu",
                            "V Un matelas à air réduit le risque d’escarre | Un matelas à air augmente le risque d’escarre")))
C(Carte("imob-w-sdpm", "120-02", "signes", "Désadaptation psychomotrice", "single", 6,
    "Syndrome de désadaptation psychomotrice : anomalie posturale caractéristique ?",
    ["Rétropulsion"],
    ["Tronc en arrière", "Position assise", "Chute"],
    "Posture",
    "Désadaptation psychomotrice : rétropulsion (debout et assis), marche à petits pas, élargissement du polygone, absence de réactions parachutes, peur de tomber, phobie de la verticalité.",
    CNEG, saisie=unique("+Rétropulsion", "Antépulsion", "Tremblement de repos", "Marche fauchante avec spasticité")))
C(Carte("imob-w-stade", "120-07", "scores", "Stades d’escarre", "single", 6,
    "Érythème persistant qui ne blanchit pas à la pression, peau intacte : stade d’escarre ?",
    ["Stade 1"],
    ["Peau intacte", "Vitropression", "Rougeur"],
    "Premier stade",
    "Escarre : stade 1 érythème persistant sans blanchiment, peau intacte ; 2 perte partielle de l’épiderme (phlyctène) ; 3 atteinte du tissu sous-cutané ; 4 atteinte des muscles, tendons, os.",
    NPIAP, saisie=unique("+Stade 1", "Stade 2", "Stade 3", "Stade 4")))
C(Carte("imob-w-fdr", "120-08", "etiologies", "Facteurs de risque d’escarre", "single", 6,
    "Échelle évaluant le risque d’escarre chez un patient alité ?",
    ["Échelle de Braden"],
    ["Prévention", "Score", "Risque"],
    "Outil d’évaluation",
    "Échelles de risque d’escarre : Braden, Norton, Waterlow. Facteurs : immobilité, dénutrition, incontinence (macération), troubles de la sensibilité, cisaillement, âge, hypoperfusion.",
    NPIAP, saisie=unique("+Échelle de Braden", "Score de Glasgow", "Échelle de Borg", "Score de Lawton des activités instrumentales")))
C(Carte("imob-w-def", "120-01", "signes", "Définition de l’immobilisation", "single", 6,
    "Immobilisation : critère de définition retenu ?",
    ["Restriction prolongée de mobilité"],
    ["Alitement", "Fauteuil", "Contrainte"],
    "Notion de durée",
    "Immobilisation : restriction des déplacements et de l’activité (alitement ou fauteuil), contrainte ou subie, prolongée ; elle expose à des complications précoces et tardives sur tous les systèmes.",
    CNEG, saisie=unique("+Restriction prolongée de mobilité", "Fracture d’un membre", "Plâtre posé", "Hospitalisation de plus de quarante-huit heures")))
C(Carte("imob-w-comp", "120-03", "complications", "Complications du décubitus", "single", 6,
    "Complication précoce du décubitus imposant une anticoagulation préventive ?",
    ["Maladie thromboembolique veineuse"],
    ["Stase", "Héparine", "Phlébite"],
    "Complication vasculaire",
    "Complications précoces du décubitus : thrombose veineuse et embolie pulmonaire, escarres, pneumopathie d’inhalation, rétention urinaire, fécalome, confusion, hypotension orthostatique.",
    CNEG, saisie=unique("+Maladie thromboembolique veineuse", "Ostéoporose", "Rétraction tendineuse", "Amyotrophie installée sur plusieurs mois")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("imob-z-assis", "120-02", "signes", "Dépistage de la désadaptation", "multi", 5,
    "Désadaptation psychomotrice : signes à l’examen ?",
    ["Rétropulsion en position assise", "Réactions parachutes absentes", "Polygone de sustentation élargi", "Marche à petits pas"],
    ["Posture", "Équilibre", "Chute"],
    "Examen postural",
    "Le syndrome de désadaptation psychomotrice est une décompensation des fonctions posturales : rétropulsion (se dépiste en faisant asseoir), perte des réactions d’adaptation posturale et parachutes, polygone de sustentation élargi, marche à petits pas, freezing, peur de tomber.",
    CNEG, saisie=multiple("+Rétropulsion en position assise", "+Réactions parachutes absentes", "Polygone de sustentation étroit", "+Marche à petits pas", "Signe de Babinski bilatéral", "Aréflexie ostéotendineuse")))
C(Carte("imob-z-urg", "120-02", "prises-en-charge", "Prise en charge de la désadaptation", "single", 5,
    "Syndrome de désadaptation psychomotrice après une chute : priorité ?",
    ["Rééducation précoce"],
    ["Kinésithérapie", "Verticalisation", "Dépendance"],
    "Urgence gériatrique",
    "Le syndrome de désadaptation psychomotrice est une urgence gériatrique : il impose une rééducation précoce (verticalisation, travail postural) et la recherche de la cause de décompensation, sous peine de grabatisation.",
    CNEG, saisie=unique("+Rééducation précoce", "Alitement strict prolongé pour sécuriser", "Contention au fauteuil la journée", "Benzodiazépine pour calmer la peur")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("imob-s-fdr1", "120-08", "etiologies", "Facteurs extrinsèques", "single", 5,
    "Escarre : facteur extrinsèque majeur ?",
    ["Pression prolongée"],
    ["Appui", "Ischémie", "Durée"],
    "Mécanisme",
    "Facteurs extrinsèques d’escarre : pression prolongée, cisaillement, frottements, macération ; facteurs intrinsèques : immobilité, dénutrition, incontinence, troubles sensitifs et de conscience, âge, hypoperfusion ; échelles (Braden, Norton) associées au jugement clinique.",
    NPIAP, saisie=unique("+Pression prolongée", "Hydratation cutanée", "Mobilisation fréquente", "Matelas à air")))
C(Carte("imob-s-fdr2", "120-08", "etiologies", "Facteurs intrinsèques", "truefalse", 5,
    "Facteurs de risque d’escarre : vrai ou faux ?",
    ["Dénutrition, incontinence, sensibilité réduite"],
    ["Terrain", "Macération", "Neurologie"],
    "Facteurs",
    "Facteurs intrinsèques : immobilité, dénutrition, incontinence (macération), troubles sensitifs, troubles de conscience, hypoperfusion ; l’échelle de Braden s’utilise avec le jugement clinique.",
    NPIAP, saisie=vrai_faux("V L’incontinence augmente le risque | L’incontinence est sans effet",
                            "V La dénutrition augmente le risque | La dénutrition protège la peau",
                            "V L’échelle de Braden complète le jugement clinique | L’échelle de Braden remplace le jugement clinique")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("imob-e-pos1", "120-06", "prises-en-charge", "Décubitus : repas", "single", 3,
    "Patient alité : position pour les repas ?",
    ["Demi-assise"],
    ["Inhalation", "Déglutition", "Pneumopathie"],
    "Position",
    "Prévention des complications du décubitus : lever précoce, position demi-assise pour les repas (inhalation), supports en mousse viscoélastique selon le risque, inspection quotidienne de la peau, HBPM si indiquée.",
    CNEG, saisie=unique("+Demi-assise", "Décubitus dorsal", "Trendelenburg", "Décubitus ventral")))
C(Carte("imob-e-nec1", "120-07", "scores", "Escarre nécrotique : stade", "single", 5,
    "Escarre recouverte de nécrose noire : stade ?",
    ["Stade indéterminable avant détersion"],
    ["NPIAP", "Profondeur", "Plaque"],
    "Stade",
    "Une escarre recouverte de nécrose ne peut être stadée avant détersion (non classable) ; stade 4 : perte tissulaire profonde avec exposition de muscle, tendon ou os. Le massage des zones à risque est à proscrire.",
    NPIAP, saisie=unique("+Stade indéterminable avant détersion", "Stade 1", "Stade 2", "Stade 3")))
C(Carte("imob-e-s4", "120-07", "scores", "Escarre stade 4", "single", 4,
    "Escarre avec exposition de muscle ou d’os : stade ?",
    ["Stade 4"],
    ["Profondeur", "NPIAP", "Perte tissulaire"],
    "Stade",
    "Stade 1 : érythème ne blanchissant pas ; stade 2 : perte partielle du derme (phlyctène) ; stade 3 : perte de toute l’épaisseur cutanée ; stade 4 : exposition de muscle, tendon ou os.",
    NPIAP, saisie=unique("+Stade 4", "Stade 1", "Stade 2", "Stade 3")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("imob-d-prec1", "120-03", "complications", "Décubitus : délai", "single", 4,
    "Décubitus du sujet âgé : délai d’apparition d’une escarre ?",
    ["Quelques heures"],
    ["Pression", "Précoce"],
    "Délai",
    "Complications précoces du décubitus : escarre en quelques heures, thrombose veineuse, encombrement bronchique, pneumopathie d’inhalation, hypotension orthostatique, rétention urinaire, fécalome, perte musculaire rapide, syndrome de désadaptation psychomotrice, confusion.",
    CNEG, saisie=unique("+Quelques heures", "Trois à quatre semaines", "Plusieurs mois", "Au moins un an")))
C(Carte("imob-d-prec2", "120-03", "complications", "Décubitus : cardiovasculaire", "single", 5,
    "Lever après alitement : complication cardiovasculaire précoce ?",
    ["Hypotension orthostatique"],
    ["Verticalisation", "Déconditionnement"],
    "Tension",
    "L’alitement entraîne vite un déconditionnement cardiovasculaire : hypotension orthostatique à la verticalisation, avec risque de chute.",
    CNEG, saisie=unique("+Hypotension orthostatique", "Hypertension artérielle maligne", "Bloc auriculo-ventriculaire complet", "Péricardite aiguë")))
C(Carte("imob-d-def1", "120-01", "maladies", "Immobilisation : définition", "truefalse", 4,
    "Immobilisation : vrai ou faux ?",
    ["Complications précoces, à prévenir d’emblée"],
    ["Alitement", "Sujet âgé"],
    "Prévention",
    "Immobilisation : restriction, imposée ou non, de la mobilité de tout ou partie du corps (alitement, plâtre, ou réduction d’activité liée à la peur) ; ses complications touchent tous les organes, d’autant plus vite que le sujet est âgé ; elles doivent être prévenues dès le premier jour.",
    CNEG, saisie=vrai_faux(
        "V La peur de tomber peut suffire à créer une immobilisation | La peur de tomber ne crée pas d’immobilisation",
        "V Les complications apparaissent plus vite chez le sujet âgé | Les complications apparaissent plus lentement chez le sujet âgé",
        "V La prévention commence dès le premier jour | La prévention commence après la première semaine",
        "V Un plâtre de jambe est une immobilisation partielle | Un plâtre de jambe n’est pas une immobilisation")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("imob-i-dec1", "120-04", "complications", "Décubitus : complications", "multiple", 4,
    "Décubitus prolongé : complications ?",
    ["Thrombose veineuse", "Perte de force musculaire", "Flessum de hanche", "Perte d’autonomie"],
    ["Alitement", "Rétractions"],
    "Immobilisation",
    "Complications précoces : thrombose veineuse, escarres, pneumopathie, rétention, constipation, désadaptation cardiovasculaire (hypotension orthostatique). Tardives : perte de force (1 à 5 % par jour d’alitement), attitudes vicieuses (flessum de hanche, équin), ostéoporose, perte d’autonomie, syndrome de désadaptation.",
    CNEG, saisie=multiple("+Thrombose veineuse", "+Perte de force musculaire", "+Flessum de hanche", "+Perte d’autonomie", "Hypertension orthostatique", "Polyglobulie")))
C(Carte("imob-i-dec2", "120-04", "seuils", "Alitement et force", "unique", 4,
    "Une journée d’alitement : perte de force musculaire ?",
    ["1 à 5 %"],
    ["Amyotrophie", "Sujet âgé"],
    "Force",
    "Une journée d’alitement peut faire perdre environ 1 à 5 % de la force musculaire ; d’où la mobilisation et la verticalisation précoces.",
    CNEG, saisie=unique("+1 à 5 %", "10 à 15 %", "Moins de 0,1 %", "20 à 25 %")))
C(Carte("imob-i-dec3", "120-04", "complications", "Attitudes vicieuses", "unique", 4,
    "Alitement prolongé : attitude vicieuse classique de la hanche ?",
    ["Flessum"],
    ["Rétraction", "Positionnement"],
    "Hanche",
    "Attitudes vicieuses de l’alité : flessum de hanche et de genou, équin du pied ; prévention par positionnement, mobilisation passive et active, verticalisation.",
    CNEG, saisie=unique("+Flessum", "Recurvatum", "Abduction fixée", "Rotation interne fixée")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("imob-l-phy1", "120-05", "mecanismes", "Physiopathologie du décubitus", "match", 3,
    "Alitement prolongé, complication et mécanisme : appariez.",
    ["Appariement"],
    ["Alitement", "Immobilité"],
    "Mécanismes",
    "Escarre : compression prolongée des tissus entre un plan dur et une saillie osseuse, dépassant la pression de perfusion capillaire, aggravée par les forces de cisaillement et la macération. Thrombose veineuse : stase par absence de pompe musculaire du mollet. Complications respiratoires : diminution de la ventilation des bases, encombrement.",
    NPIAP, saisie=appariement(("Escarre", "Pression supérieure à la perfusion capillaire"), ("Thrombose veineuse", "Absence de pompe musculaire"), ("Atélectasie", "Hypoventilation des bases"))))
C(Carte("imob-l-phy2", "120-05", "mecanismes", "Facteurs mécaniques de l’escarre", "multiple", 3,
    "Escarre : facteurs mécaniques ?",
    ["Pression prolongée", "Cisaillement", "Saillie osseuse"],
    ["Alitement", "Perfusion"],
    "Facteurs",
    "L’escarre résulte de la compression prolongée des tissus entre un plan dur et une saillie osseuse (sacrum, talons), au-delà de la pression de perfusion capillaire ; elle est aggravée par les forces de cisaillement (glissement dans le lit), le frottement et la macération.",
    NPIAP, saisie=multiple("+Pression prolongée", "+Cisaillement", "+Saillie osseuse", "Exposition au soleil", "Hypertension artérielle")))

# --- couverture 2026-12 (vague 24) ---

# --- couverture 2026-12 (vague 27) ---
C(Carte("imob-s2-dec1", "120-03", "complications", "Décubitus : complications précoces", "multiple", 2,
    "Complications précoces de l’alitement ?",
    ["Hypotension orthostatique", "Perte musculaire", "Encombrement bronchique", "Thrombose veineuse"],
    ["Lit", "Immobilité"],
    "Précoces",
    "L’alitement entraîne vite un déconditionnement cardiovasculaire (hypotension orthostatique, tachycardie), une perte musculaire rapide, un encombrement bronchique, des thromboses veineuses, des escarres, une rétention urinaire, une constipation et un syndrome de désadaptation psychomotrice chez le sujet âgé.",
    CNEG, saisie=multiple("+Hypotension orthostatique", "+Perte musculaire", "+Encombrement bronchique", "+Thrombose veineuse", "Hypertension artérielle", "Polyglobulie")))
C(Carte("imob-s2-esc1", "120-08", "etiologies", "Escarre : facteurs de risque", "match", 3,
    "Associer chaque facteur de risque d’escarre à sa catégorie.",
    ["Appariement"],
    ["Peau", "Appui"],
    "Facteurs",
    "Facteurs extrinsèques d’escarre : pression, cisaillement, frottement, macération (incontinence). Facteurs intrinsèques : immobilité, dénutrition, âge, troubles de la sensibilité, troubles circulatoires (insuffisance cardiaque, artériopathie), fièvre, déshydratation.",
    NPIAP, saisie=appariement(("Glissement dans le lit", "Cisaillement"), ("Incontinence urinaire", "Macération"), ("Dénutrition", "Intrinsèque"))))

# --- couverture 2026-12 (vague 31) ---
C(Carte("imob-y2-cpl1", "120-04", "complications", "Complications du décubitus", "multiple", 2,
    "Complications de l’alitement prolongé ?",
    ["Hypotension orthostatique", "Rétractions articulaires", "Escarres"],
    ["Alitement", "Gériatrie"],
    "Immobilité",
    "Complications précoces : thrombose veineuse, escarres, pneumopathie, rétention, fécalome, désadaptation cardiovasculaire (hypotension orthostatique). Tardives : amyotrophie, rétractions et attitudes vicieuses de l’alité, ostéoporose, syndrome de désadaptation. Prévention par positionnement, mobilisation et verticalisation précoces.",
    CNEG, saisie=multiple("+Hypotension orthostatique", "+Rétractions articulaires", "+Escarres", "Polyglobulie", "Hypertension intracrânienne")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("imob-z2-dps1", "120-02", "signes", "Dépistage de la désadaptation psychomotrice", "unique", 2,
    "Désadaptation psychomotrice : comment la dépister ?",
    ["En le faisant asseoir et lever"],
    ["Chute", "Âgé"],
    "Examen",
    "Syndrome de désadaptation psychomotrice : perte des réactions d’adaptation posturale, souvent après alitement ou chute. Il se dépiste en faisant asseoir puis lever le patient : rétropulsion, flexion des genoux, appui talonnier, absence de réactions parachutes ; rééducation précoce et recherche de la cause de décompensation.",
    CNEG, saisie=unique("+En le faisant asseoir et lever", "Par un scanner cérébral", "Par un dosage de vitamine D et de calcémie", "Par un électroencéphalogramme")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("imob-c3-prev1", "120-06", "prises-en-charge", "Prévention du décubitus", "multiple", 1,
    "Prévention des complications du décubitus : mesures ?",
    ["Inspection quotidienne de la peau", "Mobilisation passive quotidienne", "Maintien du lien social"],
    ["Alitement", "Prévention"],
    "Mesures",
    "Prévenir les complications du décubitus : limiter l’alitement, lever précoce, mobilisation active ou passive quotidienne, changements de position, supports adaptés, inspection quotidienne de la peau, apports nutritionnels et hydriques, position demi-assise pour les repas, prévention thromboembolique, maintien du lien social.",
    CNEG, saisie=multiple("+Inspection quotidienne de la peau", "+Mobilisation passive quotidienne", "+Maintien du lien social", "Massage des zones rougies", "Alitement strict")))
C(Carte("imob-c3-esc1", "120-08", "etiologies", "Escarre : facteurs extrinsèques", "multiple", 2,
    "Escarre : facteurs de risque extrinsèques ?",
    ["Cisaillement", "Macération", "Frottement"],
    ["Escarre", "Peau"],
    "Extrinsèques",
    "Facteurs extrinsèques d’escarre : pression prolongée, cisaillement, frottement, macération (incontinence, transpiration) ; facteurs intrinsèques : immobilité, dénutrition, déshydratation, troubles de la sensibilité, hypoperfusion (insuffisance cardiaque, artériopathie), âge, fièvre ; échelle de Braden ou Norton.",
    NPIAP, saisie=multiple("+Cisaillement", "+Macération", "+Frottement", "Dénutrition", "Âge")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("imob-d3-def1", "120-01", "maladies", "Immobilisation : causes", "multiple", 2,
    "Immobilisation : situations en cause ?",
    ["Maladie aiguë", "Déficit neurologique", "Peur de chuter"],
    ["Alitement", "Mobilité"],
    "Causes",
    "Immobilisation : restriction prolongée de la mobilité de l’ensemble du corps ou d’un segment, imposée (maladie aiguë, chirurgie, déficit neurologique, fracture, réanimation) ou réduction d’activité liée à la peur (de chuter) ; ses complications touchent tous les organes : elles doivent être prévenues dès le premier jour.",
    CNEG, saisie=multiple("+Maladie aiguë", "+Déficit neurologique", "+Peur de chuter", "Activité physique régulière", "Bonne mobilité")))
C(Carte("imob-d3-esc1", "120-07", "signes", "Escarre : stade 2", "unique", 2,
    "Escarre de stade 2 : aspect ?",
    ["Phlyctène ou ulcération superficielle"],
    ["Escarre", "Peau"],
    "Stade",
    "Classification NPIAP/EPUAP : stade 1 érythème persistant ne blanchissant pas à la pression, peau intacte ; stade 2 perte partielle du derme, ulcération superficielle ou phlyctène ; stade 3 perte de toute l’épaisseur cutanée (graisse visible) ; stade 4 perte tissulaire profonde avec exposition de muscle, tendon ou os ; non classable si nécrose ; le massage des zones à risque est à proscrire.",
    NPIAP, saisie=unique("+Phlyctène ou ulcération superficielle", "Érythème ne blanchissant pas", "Exposition de l’os", "Nécrose noire recouvrant la totalité de la plaie")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("imob-f3-sdp1", "120-02", "prises-en-charge", "Désadaptation psychomotrice : prise en charge", "multiple", 2,
    "Syndrome de désadaptation psychomotrice : prise en charge ?",
    ["Kinésithérapie précoce", "Verticalisation rapide", "Traitement de la cause"],
    ["Sujet âgé", "Posture"],
    "Prise en charge",
    "Syndrome de désadaptation psychomotrice : rétropulsion (assis et debout), troubles de la marche (petits pas, élargissement du polygone), hypertonie d’opposition, réactions parachutes altérées, peur de tomber ; urgence gériatrique : kinésithérapie précoce de verticalisation et de marche, traitement de la cause (chute, hypotension, déshydratation), prise en charge psychologique (phobie de la chute), éviter l’alitement et la contention.",
    CNEG, saisie=multiple("+Kinésithérapie précoce", "+Verticalisation rapide", "+Traitement de la cause", "Alitement prolongé", "Contention au lit")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("imob-g3-esc1", "120-07", "prises-en-charge", "Escarre : prévention", "multiple", 2,
    "Prévention des escarres : mesures efficaces ?",
    ["Changements de position réguliers", "Matelas à air", "Prise en charge nutritionnelle"],
    ["Escarre", "Prévention"],
    "Prévention",
    "Prévention des escarres : évaluation du risque (échelle de Braden, Norton), changements de position réguliers (toutes les 2 à 3 h), supports adaptés (matelas à air), nutrition et hydratation, hygiène et gestion de l’incontinence, éviter les massages des zones à risque.",
    NPIAP, saisie=multiple("+Changements de position réguliers", "+Matelas à air", "+Prise en charge nutritionnelle", "Massage appuyé des talons", "Coussin bouée")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("imob-h3-dec1", "120-03", "complications", "Décubitus : complications précoces", "multiple", 2,
    "Alitement : complications précoces ?",
    ["Escarre en quelques heures", "Hypotension orthostatique", "Embolie pulmonaire"],
    ["Lit", "Âge"],
    "Précoces",
    "Complications précoces du décubitus : désadaptation cardiovasculaire (hypotension orthostatique avec risque de chute), thrombose veineuse et embolie pulmonaire, escarre en quelques heures, perte musculaire rapide, syndrome de désadaptation psychomotrice chez le sujet âgé.",
    CNEG, saisie=multiple("+Escarre en quelques heures", "+Hypotension orthostatique", "+Embolie pulmonaire", "Ostéoporose fracturaire en 48 h", "Polyglobulie")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("imob-l3-dsp1", "120-02", "signes", "Désadaptation psychomotrice : signes", "multiple", 2,
    "Syndrome de désadaptation psychomotrice : signes ?",
    ["Rétropulsion", "Perte des réactions posturales", "Flexion des genoux à la marche"],
    ["Chute", "Âgé"],
    "Posture",
    "Le syndrome de désadaptation psychomotrice est une décompensation des fonctions posturales, souvent après une chute ou un alitement : rétropulsion (position assise et debout), perte des réactions d’adaptation posturale et parachute, marche à petits pas avec flexion des genoux, appui talonnier, phobie de la marche ; urgence gériatrique : kinésithérapie précoce, recherche de la cause de décompensation, prise en charge psychologique.",
    CNEG, saisie=multiple("+Rétropulsion", "+Perte des réactions posturales", "+Flexion des genoux à la marche", "Rigidité en roue dentée", "Hyperréflexie")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("imob-m3-esc1", "120-07", "maladies", "Escarres : stades et prévention", "match", 2,
    "Associer chaque stade d’escarre à sa description",
    ["Appariement"],
    ["Escarre", "Peau"],
    "Stades",
    "Classification NPIAP/EPUAP : stade 1 érythème persistant ne blanchissant pas à la pression ; stade 2 perte cutanée partielle (phlyctène, abrasion) ; stade 3 perte cutanée totale atteignant l’hypoderme ; stade 4 perte tissulaire profonde avec exposition de muscle, tendon ou os ; une escarre recouverte de nécrose ne peut être stadée avant détersion ; prévention : évaluation du risque (échelle de Braden), supports adaptés, changements de position ; le massage des zones à risque est à proscrire.",
    NPIAP, saisie=appariement(("Stade 1", "Érythème ne blanchissant pas"), ("Stade 2", "Phlyctène"), ("Stade 3", "Atteinte de l’hypoderme"), ("Stade 4", "Os ou muscle exposé"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("imob-n3-dec1", "120-03", "complications", "Décubitus : complications précoces", "multiple", 2,
    "Alitement : complications des premiers jours ?",
    ["Hypotension orthostatique", "Thrombose veineuse", "Escarre", "Pneumopathie d’inhalation"],
    ["Alitement", "Sujet âgé"],
    "Précoces",
    "Complications précoces du décubitus (premiers jours) : désadaptation cardiovasculaire (hypotension orthostatique), maladie thromboembolique veineuse, pneumopathie d’inhalation, escarres, rétention urinaire et constipation, perte musculaire rapide, confusion ; un syndrome de désadaptation psychomotrice chez le sujet âgé ; l’alitement entraîne vite un déconditionnement cardiovasculaire.",
    CNEG, saisie=multiple("+Hypotension orthostatique", "+Thrombose veineuse", "+Escarre", "+Pneumopathie d’inhalation", "Ostéoporose fracturaire", "Hypertension intracrânienne")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("imob-o3-dpm1", "120-02", "signes", "Désadaptation psychomotrice", "multiple", 2,
    "Syndrome de désadaptation psychomotrice : signes à dépister ?",
    ["Rétropulsion", "Akinésie axiale", "Absence de déroulement du pas", "Peur de tomber"],
    ["Sujet âgé", "Posture"],
    "Désadaptation",
    "Le syndrome de désadaptation psychomotrice est une urgence gériatrique, souvent après alitement ou chute : rétropulsion (debout et assis), akinésie axiale, marche à petits pas avec absence de déroulement du pas, élargissement du polygone de sustentation, perte des réactions d’adaptation posturale, hypertonie oppositionnelle, peur de tomber ; prise en charge : rééducation précoce, prise en charge psychologique et la recherche de la cause de décompensation.",
    CNEG, saisie=multiple("+Rétropulsion", "+Akinésie axiale", "+Absence de déroulement du pas", "+Peur de tomber", "Signe de Babinski bilatéral", "Paralysie faciale périphérique")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("imob-q3-cir1", "120-02", "signes", "Désadaptation psychomotrice : contexte", "truefalse", 2,
    "Désadaptation psychomotrice : circonstances de dépistage et prise en charge, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sujet âgé", "Marche"],
    "Dépistage",
    "Syndrome de désadaptation psychomotrice : rétropulsion en position assise et debout, marche à petits pas, phobie de la marche ; à dépister après une chute ou un alitement ; prise en charge : kinésithérapie précoce, prise en charge psychologique et recherche de la cause de décompensation.",
    CNEG, saisie=vrai_faux("V Dépistage après une chute | Dépistage inutile après une chute", "V Souvent après un alitement | Sans lien avec l’alitement", "V Prise en charge psychologique associée | Kinésithérapie seule suffisante")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-120-01", "120-06", "imagerie", "Décubitus", "unique", 5,
    "Douleur et raideur de hanche chez un blessé médullaire, os extra-squelettique : diagnostic ?",
    ["Ostéome neurogène"],
    ["Paraostéoarthropathie", "Phosphatases augmentées"],
    "Imagerie",
    "Les paraostéoarthropathies neurogènes surviennent après lésion médullaire ou traumatisme crânien.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 120 Complications de l’immobilité et du décubitus", "https://www.sfgg.org"), saisie=unique("+Ostéome neurogène", "Arthrite septique", "Chondrocalcinose", "Algodystrophie")))
C(Carte("v70-120-02", "120-06", "prises-en-charge", "Décubitus", "unique", 5,
    "Prévenir l’équin du pied chez l’alité : que mettre en place ?",
    ["Attelle à angle droit"],
    ["Rétraction du triceps", "Mobilisation"],
    "Prise en charge",
    "Postures et arceau évitent la rétraction du triceps sural ; coussin sous le genou à éviter (flessum).",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 120 Complications de l’immobilité et du décubitus", "https://www.sfgg.org"), saisie=unique("+Attelle à angle droit", "Semelle compensée", "Arceau de lit seul", "Coussin sous le genou")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-120-03", "120-01", "sante-publique", "Immobilisation", "unique", 7,
    "Sujet âgé alité : quelle part de force musculaire perd-il par semaine ?",
    ["≈ 10 %"],
    ["Quadriceps surtout", "Dès les premiers jours"],
    "Santé publique",
    "La récupération est bien plus lente que la perte.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 120 Complications de l’immobilité et du décubitus", "https://www.sfgg.org"), saisie=unique("+≈ 10 %", "≈ 0,5 %", "≈ 60 %", "≈ 90 %")))
C(Carte("v70-120-04", "120-06", "prises-en-charge", "Décubitus", "unique", 6,
    "Alité : tous les combien changer de position ?",
    ["2 à 3 heures"],
    ["Prévention d’escarre", "Décharge des appuis"],
    "Durée",
    "Le décubitus latéral à 30° protège trochanters et sacrum.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 120 Complications de l’immobilité et du décubitus", "https://www.sfgg.org"), saisie=unique("+2 à 3 heures", "15 minutes", "12 heures", "24 heures")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-120-05", "120-08", "signes", "Escarre", "unique", 6,
    "Patient en fauteuil : sur quel relief se forme l’escarre ?",
    ["Ischion"],
    ["Position assise", "Coussin adapté"],
    "Sémiologie",
    "Au lit, ce sont le sacrum et les talons.",
    ("NPIAP/EPUAP/PPPIA · Prevention and Treatment of Pressure Ulcers/Injuries: International Guideline (2019)", "https://www.internationalguideline.com"), saisie=unique("+Ischion", "Occiput", "Trochanter", "Malléole")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-120-06", "120-01", "complications", "Immobilisation", "unique", 7,
    "Immobilisation prolongée : quelle anomalie du calcium ?",
    ["Hypercalcémie"],
    ["Résorption osseuse", "Lithiase"],
    "Complication",
    "Surtout sujet jeune ou Paget.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 120 Complications de l’immobilité et du décubitus", "https://www.sfgg.org"), saisie=unique("+Hypercalcémie", "Calcémie variable", "Aucune", "Hypocalciurie")))
C(Carte("v70-120-07", "120-01", "complications", "Immobilisation", "unique", 7,
    "Immobilisation : quel appui surveiller en premier contre l’escarre ?",
    ["Talons et sacrum"],
    ["Décubitus dorsal", "Changement toutes les 2 à 3 h"],
    "Complication",
    "Trochanters en décubitus latéral.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 120 Complications de l’immobilité et du décubitus", "https://www.sfgg.org"), saisie=unique("+Talons et sacrum", "Front et nez", "Nombril", "Genoux en avant")))
C(Carte("v71-120-01", "120-03", "complications", "Immobilité et veines", "unique", 3,
    "Quelle complication du lit prévient l’héparine à dose faible ?",
    ["Maladie thromboembolique veineuse"],
    ["HBPM", "Lever précoce"],
    "Complication",
    "Bas de compression et mobilisation des chevilles s’y ajoutent.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 120 Complications de l’immobilité et du décubitus", "https://www.sfgg.org"), saisie=unique("+Maladie thromboembolique veineuse", "Escarre", "Constipation", "Fonte musculaire")))
C(Carte("v71-120-02", "120-01", "complications", "L’os se vide de son minéral", "unique", 3,
    "Adolescent plâtré plusieurs semaines : quel trouble biologique osseux craindre ?",
    ["Hypercalcémie"],
    ["Résorption osseuse", "Lithiase possible"],
    "Trouble",
    "La résorption osseuse libère son minéral dans le sang.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 120 Complications de l’immobilité et du décubitus", "https://www.sfgg.org"), saisie=unique("+Hypercalcémie", "Hyperkaliémie", "Hypophosphatémie", "Hyponatrémie de dilution")))
C(Carte("v71-120-03", "120-01", "signes", "Deux zones en décubitus dorsal", "unique", 1,
    "Malade alité sur le dos : quelles zones protéger de l’escarre en priorité ?",
    ["Talons et sacrum"],
    ["Pression sur l’os", "Rougeur à surveiller"],
    "Zones",
    "La rougeur persistante est le premier stade.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 120 Complications de l’immobilité et du décubitus", "https://www.sfgg.org"), saisie=unique("+Talons et sacrum", "Genoux et coudes", "Trochanters et malléoles", "Oreilles et épaules")))
C(Carte("v71-120-04", "120-01", "seuils", "Le prix du lit", "unique", 2,
    "Alitement d’une semaine après 75 ans : quelle perte de force musculaire ?",
    ["≈ 10 %"],
    ["Lever précoce", "Kinésithérapie"],
    "Perte",
    "Les membres inférieurs fondent les premiers.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 120 Complications de l’immobilité et du décubitus", "https://www.sfgg.org"), saisie=unique("+≈ 10 %", "≈ 1 %", "≈ 50 %", "≈ 70 %")))
C(Carte("v71-120-05", "120-06", "prises-en-charge", "Manger sans fausse route", "unique", 1,
    "Repas d’un patient grabataire : comment l’installer ?",
    ["Demi-assise"],
    ["Menton vers la poitrine", "Maintien après le repas"],
    "Installation",
    "On garde cette installation une demi-heure après le repas.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 120 Complications de l’immobilité et du décubitus", "https://www.sfgg.org"), saisie=unique("+Demi-assise", "Décubitus dorsal strict", "Tête en extension", "Décubitus ventral")))
C(Carte("v71-120-06", "120-06", "complications", "De l’os où il ne faut pas", "unique", 2,
    "Paraplégique, hanche qui s’enraidit et rougit, sans infection : quelle complication ?",
    ["Ostéome neurogène"],
    ["Ossification autour de l’articulation", "Phosphatases alcalines en hausse"],
    "Complication",
    "La scintigraphie est positive avant la radiographie.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 120 Complications de l’immobilité et du décubitus", "https://www.sfgg.org"), saisie=unique("+Ostéome neurogène", "Phlébite iliaque", "Coxarthrose", "Tassement vertébral")))
C(Carte("v71-120-07", "120-06", "prises-en-charge", "Garder le pied droit", "unique", 1,
    "Rétraction du tendon d’Achille au lit : quel dispositif la prévient ?",
    ["Attelle à angle droit"],
    ["Cheville à 90°", "Mobilisation passive"],
    "Dispositif",
    "On l’associe à des mobilisations quotidiennes.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 120 Complications de l’immobilité et du décubitus", "https://www.sfgg.org"), saisie=unique("+Attelle à angle droit", "Bas de contention", "Coussin sous les genoux", "Matelas à air")))
C(Carte("v71-120-08", "120-06", "seuils", "Tourner régulièrement", "unique", 1,
    "Prévention des escarres : quel intervalle entre deux retournements ?",
    ["2 à 3 heures"],
    ["Sacrum et talons", "Matelas adapté en plus"],
    "Intervalle",
    "Un matelas adapté n’en dispense pas.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 120 Complications de l’immobilité et du décubitus", "https://www.sfgg.org"), saisie=unique("+2 à 3 heures", "10 à 12 heures", "24 à 36 heures", "20 à 30 minutes")))
C(Carte("v71-120-09", "120-08", "etiologies", "Deux heures sans bouger", "unique", 1,
    "Talon rouge chez un opéré immobile : quelle contrainte mécanique en est la cause principale ?",
    ["Pression prolongée"],
    ["Supérieure à 32 mmHg", "Changement de position toutes les deux heures"],
    "Facteur",
    "On change de position toutes les deux heures.",
    ("NPIAP/EPUAP/PPPIA · Prevention and Treatment of Pressure Ulcers/Injuries: International Guideline (2019)", "https://www.internationalguideline.com"), saisie=unique("+Pression prolongée", "Chaleur sèche", "Vibration répétée", "Traction du drap")))
C(Carte("v71-120-10", "120-08", "signes", "Assis trop longtemps", "unique", 2,
    "Paraplégique douze heures par jour en fauteuil : quelle saillie osseuse surveiller ?",
    ["Ischion"],
    ["Coussin adapté", "Soulèvements réguliers"],
    "Relief",
    "Un coussin adapté et des soulèvements la protègent.",
    ("NPIAP/EPUAP/PPPIA · Prevention and Treatment of Pressure Ulcers/Injuries: International Guideline (2019)", "https://www.internationalguideline.com"), saisie=unique("+Ischion", "Occiput", "Talon", "Trochanter")))
C(Carte("v71-120-11", "120-07", "seuils", "Impossible à noter pour l’instant", "unique", 2,
    "Talon couvert d’une croûte noire et sèche : quel stade d’escarre inscrire ?",
    ["Stade indéterminable avant détersion"],
    ["Profondeur invisible", "Nécrose à retirer"],
    "Stade",
    "La profondeur est cachée par la nécrose.",
    ("NPIAP/EPUAP/PPPIA · Prevention and Treatment of Pressure Ulcers/Injuries: International Guideline (2019)", "https://www.internationalguideline.com"), saisie=unique("+Stade indéterminable avant détersion", "Stade 1", "Stade 2", "Stade 3")))
C(Carte("v71-120-12", "120-07", "signes", "L’épiderme s’ouvre", "unique", 1,
    "Perte de substance limitée au derme : quel aspect a cette escarre ?",
    ["Phlyctène ou ulcération superficielle"],
    ["Perte partielle du derme", "Pansement hydrocolloïde possible"],
    "Aspect",
    "La perte de substance touche une partie du derme.",
    ("NPIAP/EPUAP/PPPIA · Prevention and Treatment of Pressure Ulcers/Injuries: International Guideline (2019)", "https://www.internationalguideline.com"), saisie=unique("+Phlyctène ou ulcération superficielle", "Rougeur persistante", "Os visible", "Nécrose noire")))
C(Carte("v71-120-13", "120-02", "maladies", "Le tronc qui recule", "unique", 1,
    "Assis au bord du lit, il part en arrière et se raidit : quel syndrome ?",
    ["Syndrome de désadaptation psychomotrice"],
    ["Rétropulsion", "Peur du vide"],
    "Syndrome",
    "Chute, alitement et déshydratation le déclenchent.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 120 Complications de l’immobilité et du décubitus", "https://www.sfgg.org"), saisie=unique("+Syndrome de désadaptation psychomotrice", "Syndrome cérébelleux", "Syndrome vestibulaire", "Syndrome myasthénique")))
C(Carte("v71-120-14", "120-02", "prises-en-charge", "Le lever le plus tôt possible", "unique", 1,
    "Rétropulsion et peur de tomber après une chute : quelle urgence thérapeutique ?",
    ["Rééducation précoce"],
    ["Kinésithérapie quotidienne", "Réassurance"],
    "Priorité",
    "Quelques jours de lit suffisent à aggraver le tableau.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 120 Complications de l’immobilité et du décubitus", "https://www.sfgg.org"), saisie=unique("+Rééducation précoce", "Alitement strict", "Contention au fauteuil", "Neuroleptique")))
C(Carte("v71-120-15", "120-02", "signes", "Bord du lit, puis debout", "unique", 2,
    "Repérer une désadaptation psychomotrice en deux minutes : que faire faire au patient ?",
    ["S’asseoir et se lever"],
    ["Projection en arrière", "Appui sur les talons"],
    "Manœuvre",
    "Le soignant se place devant pour rassurer et retenir.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 120 Complications de l’immobilité et du décubitus", "https://www.sfgg.org"), saisie=unique("+S’asseoir et se lever", "Compter à rebours", "Dessiner une horloge", "Serrer la main")))
C(Carte("v71-120-16", "120-04", "sante-publique", "Le lit fait fondre", "unique", 2,
    "Repos strict au lit d’un octogénaire : quelle force perd-il chaque jour ?",
    ["1 à 5 %"],
    ["Quadriceps surtout", "Récupération longue"],
    "Perte",
    "Trois semaines de lit peuvent coûter l’autonomie.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 120 Complications de l’immobilité et du décubitus", "https://www.sfgg.org"), saisie=unique("+1 à 5 %", "0,01 %", "15 à 20 %", "30 à 50 %")))
