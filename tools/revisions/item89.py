"""Item 89 · Altération de la fonction auditive."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

ORL = ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org")
HAS = ("HAS · Surdité de l’enfant, accompagnement des familles et suivi (2009)", "https://www.has-sante.fr")

LOT = Lot(items=[89], theme={89: "orl"}, icone={89: "ear"}, etiquette={89: "Surdités"})
C = LOT.cartes.append

C(Carte("surd-tonal", "89-01", "methodologie", "Test auditif tonal", "single", 2,
    "Que mesure l’audiométrie tonale liminaire ?",
    ["Seuil d’audition par fréquence"],
    ["Conduction aérienne", "Conduction osseuse"],
    "Intensité minimale",
    "Un test auditif tonal (audiométrie tonale liminaire) mesure, pour chaque oreille et chaque fréquence (125 à 8 000 Hz), le seuil d’audition le plus faible perçu, en décibels (dB HL), en conduction aérienne (casque, chaîne tympano-ossiculaire et cochlée) et en conduction osseuse (vibrateur mastoïdien, cochlée seule). Audition normale : seuils entre 0 et 20 dB. Le résultat est un audiogramme.",
    ORL, saisie=unique("+Seuil auditif par fréquence", "Compréhension des mots", "Compliance du tympan", "Réflexe stapédien")))
C(Carte("surd-types", "89-02", "maladies", "Grands types de surdité", "match", 1,
    "Associez chaque type de surdité au site de l’atteinte.",
    ["Transmission → oreille externe ou moyenne"],
    ["Cochlée", "Nerf auditif"],
    "Site",
    "Surdité de transmission : atteinte de l’oreille externe ou moyenne (conduit, tympan, osselets), conduction osseuse normale, écart entre conduction aérienne et osseuse (Rinne audiométrique). Surdité de perception : atteinte de l’oreille interne (endocochléaire) ou du nerf auditif et des voies centrales (rétrocochléaire), conductions aérienne et osseuse abaissées de façon identique. Surdité mixte : association des deux. Sévérité : légère (21-40 dB), moyenne (41-70), sévère (71-90), profonde (plus de 90).",
    ORL, saisie=appariement(("Transmission", "Oreille externe ou moyenne"), ("Perception endocochléaire", "Cochlée"), ("Perception rétrocochléaire", "Nerf auditif"))))
C(Carte("surd-acoumetrie", "89-03", "signes", "Acoumétrie au diapason", "sort", 2,
    "Résultat évocateur d’une surdité de transmission ou de perception ?",
    ["Weber latéralisé du côté sourd : transmission"],
    ["Weber", "Rinne"],
    "Weber et Rinne",
    "Acoumétrie au diapason (512 Hz). Weber (diapason sur le front) : latéralisé vers l’oreille sourde dans une surdité de transmission, vers l’oreille saine dans une surdité de perception. Rinne : compare conduction aérienne et osseuse ; positif (aérienne meilleure) chez le normo-entendant et dans la surdité de perception, négatif (osseuse meilleure) dans la surdité de transmission. Voix chuchotée et voix haute complètent l’examen.",
    ORL, saisie=tri("Transmission", "Perception", a=["Weber latéralisé du côté sourd", "Rinne négatif"], b=["Weber latéralisé du côté sain", "Rinne positif avec audition diminuée"])))
C(Carte("surd-audiometrie", "89-04", "methodologie", "Audiométrie tonale et vocale", "truefalse", 3,
    "Vrai ou faux sur l’audiométrie tonale et vocale ?",
    ["La vocale teste l’intelligibilité de mots"],
    ["Cabine", "Intelligibilité"],
    "Vocale",
    "Audiométrie subjective, réalisée en cabine insonorisée, nécessitant la coopération du patient. Tonale : seuils aux sons purs en conduction aérienne et osseuse, avec masquage de l’oreille controlatérale si besoin. Vocale : liste de mots (listes de Fournier, Lafon) à intensité croissante, courbe d’intelligibilité ; seuil d’intelligibilité (50 % de mots répétés) proche de la moyenne tonale ; une discordance (intelligibilité inférieure à l’attendu, distorsion) évoque une atteinte rétrocochléaire.",
    ORL, saisie=vrai_faux("V L’audiométrie vocale mesure l’intelligibilité | L’audiométrie vocale mesure la conduction osseuse", "V Elle nécessite la coopération du patient | Elle ne nécessite pas la coopération du patient", "F L’audiométrie tonale est un test objectif | L’audiométrie tonale est un test subjectif", "F La vocale utilise des sons purs | La vocale utilise des mots")))
C(Carte("surd-impedance", "89-05", "methodologie", "Principes de l’impédancemétrie", "single", 3,
    "Que mesure l’impédancemétrie ?",
    ["Compliance du système tympano-ossiculaire"],
    ["Tympanogramme", "Réflexe stapédien"],
    "Objective",
    "L’impédancemétrie est un examen objectif qui comprend la tympanométrie (mesure de la compliance, c’est-à-dire de la mobilité du système tympano-ossiculaire, en faisant varier la pression dans le conduit) et l’étude du réflexe stapédien (contraction du muscle de l’étrier à un son fort, réflexe bilatéral). Elle explore l’oreille moyenne et la voie du réflexe (nerf cochléaire, tronc cérébral, nerf facial).",
    ORL, saisie=unique("+Compliance tympano-ossiculaire", "Seuil auditif tonal", "Activité du nerf vestibulaire", "Otoémissions acoustiques")))
C(Carte("surd-pea", "89-06", "methodologie", "Potentiels évoqués auditifs", "truefalse", 3,
    "Vrai ou faux sur les potentiels évoqués auditifs ?",
    ["Examen objectif sans coopération"],
    ["Nouveau-né", "Rétrocochléaire"],
    "Objectif",
    "Les potentiels évoqués auditifs du tronc cérébral (PEA) enregistrent par électrodes de surface l’activité électrique des voies auditives (ondes I à V) en réponse à des clics. Examen objectif, ne nécessitant pas la coopération : estimation du seuil auditif chez le nourrisson ou le patient non coopérant, dépistage néonatal (PEA automatisés), et recherche d’une atteinte rétrocochléaire (allongement des latences, par exemple neurinome de l’acoustique, dont l’IRM est l’examen de référence). Les otoémissions acoustiques, autre test objectif, explorent les cellules ciliées externes.",
    ORL, saisie=vrai_faux("V Ils sont utilisés chez le nouveau-né | Ils sont inutilisables chez le nouveau-né", "V Ils explorent les voies auditives jusqu’au tronc cérébral | Ils explorent le cortex auditif sans le tronc cérébral", "F Ils nécessitent la coopération du patient | Ils ne nécessitent pas la coopération du patient", "F Ils remplacent l’IRM pour le neurinome | Ils ne remplacent pas l’IRM pour le neurinome")))
C(Carte("surd-transmission", "89-07", "signes", "Caractéristiques de la surdité de transmission", "truefalse", 2,
    "Vrai ou faux sur la surdité de transmission ?",
    ["Conduction osseuse normale"],
    ["Rinne négatif", "60 dB"],
    "Osseuse normale",
    "Surdité de transmission : conduction osseuse normale, conduction aérienne abaissée, écart aéro-osseux ; perte maximale d’environ 60 dB (l’oreille interne est intacte) ; Weber latéralisé du côté sourd, Rinne négatif ; intelligibilité normale lorsque l’intensité augmente ; pas de distorsion sonore. Souvent accessible à un traitement médical ou chirurgical.",
    ORL, saisie=vrai_faux("V La conduction osseuse est normale | La conduction osseuse est abaissée", "V La perte ne dépasse pas environ 60 dB | La perte dépasse souvent 90 dB", "F Le Weber est latéralisé du côté sain | Le Weber est latéralisé du côté atteint", "F Elle s’accompagne d’une distorsion des sons | Elle ne déforme pas les sons")))
C(Carte("surd-imagerie-st", "89-08", "imagerie", "Imagerie d’une surdité de transmission", "single", 3,
    "Examen d’imagerie de référence d’une surdité de transmission à tympan normal ?",
    ["Scanner des rochers"],
    ["Osselets", "Coupes fines"],
    "Imagerie osseuse",
    "Devant une surdité de transmission, l’imagerie n’est pas systématique si l’otoscopie explique la surdité (bouchon, otite séreuse). Le scanner des rochers (coupes fines) est indiqué en cas de tympan normal (otospongiose, malformation ou luxation ossiculaire), de cholestéatome (bilan d’extension, préopératoire) ou de traumatisme. L’IRM complète en cas de suspicion de cholestéatome récidivant (séquences de diffusion).",
    ORL, saisie=unique("+Scanner des rochers", "IRM des conduits auditifs internes", "Radiographie de Schüller", "Échographie cervicale")))
C(Carte("surd-tympanometrie", "89-09", "methodologie", "Tympanométrie et surdité de transmission", "match", 3,
    "Associez chaque tympanogramme à l’affection évocatrice.",
    ["Courbe plate → otite séromuqueuse"],
    ["Plate", "Réflexe stapédien"],
    "Type de courbe",
    "Tympanogramme normal : pic centré sur la pression 0 (type A). Courbe plate (type B) : épanchement rétrotympanique (otite séromuqueuse) ou perforation (volume élevé). Pic décalé vers les pressions négatives (type C) : dysfonction tubaire. Courbe normale avec réflexe stapédien aboli : otospongiose (blocage de l’étrier). Pic très ample : lyse ou disjonction ossiculaire.",
    ORL, saisie=appariement(("Courbe plate", "Otite séromuqueuse"), ("Pic en pressions négatives", "Dysfonction tubaire"), ("Courbe normale, réflexe aboli", "Otospongiose"))))
C(Carte("surd-st-causes", "89-10", "etiologies", "Causes de surdité de transmission", "multi", 1,
    "Causes de surdité de transmission ?",
    ["Otite séromuqueuse"],
    ["Étrier", "Otorrhée chronique"],
    "Oreille moyenne",
    "Causes : oreille externe (bouchon de cérumen, corps étranger, otite externe, malformation) ; tympan (perforation) ; oreille moyenne (otite moyenne aiguë, otite séromuqueuse, première cause chez l’enfant, otite chronique, cholestéatome, otospongiose chez l’adulte jeune, souvent la femme, bilatérale, aggravée par la grossesse, traumatisme avec luxation ossiculaire). Toute otite séromuqueuse unilatérale de l’adulte impose un examen du cavum (cancer).",
    ORL, saisie=multiple("+Otite séromuqueuse", "+Otospongiose", "+Cholestéatome", "+Bouchon de cérumen", "Presbyacousie", "Traumatisme sonore")))
C(Carte("surd-perception", "89-11", "signes", "Caractéristiques de la surdité de perception", "truefalse", 2,
    "Vrai ou faux sur la surdité de perception ?",
    ["Conductions aérienne et osseuse abaissées"],
    ["Recrutement", "Distorsion"],
    "Les deux abaissées",
    "Surdité de perception : conductions aérienne et osseuse abaissées de façon superposée (pas d’écart aéro-osseux), Weber latéralisé du côté sain, Rinne positif. Peut être profonde. Atteinte endocochléaire : recrutement (gêne aux sons forts), distorsion, acouphènes, intelligibilité diminuée. Atteinte rétrocochléaire : intelligibilité très altérée par rapport aux seuils tonaux, réflexe stapédien aboli ou fatigable, PEA anormaux.",
    ORL, saisie=vrai_faux("V Les conductions aérienne et osseuse sont abaissées | La conduction aérienne est abaissée, la conduction osseuse normale", "V Elle peut être profonde | Elle est légère par nature", "F Il existe un écart aéro-osseux | Il n’existe pas d’écart aéro-osseux", "F Le Rinne est négatif | Le Rinne est positif")))
C(Carte("surd-imagerie-sp", "89-12", "imagerie", "Imagerie d’une surdité de perception", "single", 1,
    "Surdité de perception unilatérale de l’adulte : imagerie à demander ?",
    ["IRM des conduits auditifs internes"],
    ["Asymétrique", "Neurinome"],
    "IRM",
    "Toute surdité de perception unilatérale ou asymétrique de l’adulte, ou associée à des acouphènes unilatéraux ou à des vertiges, impose une IRM des angles ponto-cérébelleux et des conduits auditifs internes avec injection de gadolinium, pour rechercher un schwannome vestibulaire (neurinome de l’acoustique). La presbyacousie bilatérale et symétrique ne nécessite pas d’imagerie. Scanner des rochers si traumatisme ou malformation de l’oreille interne.",
    ORL, saisie=unique("+IRM des conduits auditifs internes", "Scanner cérébral sans injection", "Radiographie des rochers", "Pas d’imagerie")))
C(Carte("surd-imagerie-enfant", "89-13", "imagerie", "Imagerie de la surdité de perception de l’enfant", "truefalse", 3,
    "Vrai ou faux sur l’imagerie d’une surdité de perception de l’enfant ?",
    ["Scanner et IRM avant implant cochléaire"],
    ["Malformation", "Implant"],
    "Bilan préimplantatoire",
    "Chez l’enfant, une surdité de perception sévère à profonde fait réaliser un scanner des rochers et une IRM de l’oreille interne et des voies auditives, à la recherche d’une malformation (dilatation de l’aqueduc du vestibule, malformation de Mondini, agénésie du nerf cochléaire), d’une ossification cochléaire (après méningite, urgence d’implantation) et en bilan préimplantatoire. L’IRM cérébrale recherche aussi des lésions associées (CMV).",
    HAS, saisie=vrai_faux("V L’imagerie précède l’implant cochléaire | L’implant cochléaire se pose sans imagerie préalable", "V Elle recherche une malformation de l’oreille interne | Elle ne recherche pas de malformation de l’oreille interne", "F L’imagerie est inutile chez l’enfant", "F Une radiographie standard suffit | Scanner et IRM sont les examens utiles")))
C(Carte("surd-sp-causes", "89-14", "etiologies", "Causes de surdité de perception", "match", 2,
    "Associez chaque surdité de perception à sa cause typique.",
    ["Presbyacousie → vieillissement cochléaire"],
    ["Aminosides", "Bruit"],
    "Causes",
    "Causes de surdité de perception de l’adulte : presbyacousie (bilatérale, symétrique, prédominant sur les aigus), traumatisme sonore (scotome sur 4 000 Hz), ototoxiques (aminosides, cisplatine, diurétiques de l’anse), surdité brusque (urgence relative, corticothérapie), maladie de Ménière (surdité fluctuante sur les graves, vertiges, acouphènes, plénitude), schwannome vestibulaire, méningite, labyrinthite, causes génétiques. Chez l’enfant : génétique (connexine 26), CMV congénital, méningite, prématurité.",
    ORL, saisie=appariement(("Presbyacousie", "Vieillissement cochléaire"), ("Traumatisme sonore", "Scotome sur 4 000 Hz"), ("Ototoxicité", "Aminosides"), ("Maladie de Ménière", "Hydrops endolymphatique"))))
C(Carte("surd-enfant", "89-15", "signes", "Surdité de perception de l’enfant", "truefalse", 2,
    "Vrai ou faux sur la surdité de perception de l’enfant ?",
    ["Dépistage néonatal systématique"],
    ["Langage", "Génétique"],
    "Dépistage",
    "Surdité permanente bilatérale de l’enfant : environ 1 pour 1 000 naissances, majoritairement génétique (connexine 26), puis CMV congénital (première cause non génétique). Dépistage néonatal systématique depuis 2012 (otoémissions acoustiques ou PEA automatisés). Enjeu : le développement du langage oral, qui dépend d’une prise en charge précoce (appareillage dès quelques mois, implant cochléaire dès 12 mois si surdité profonde). Toute inquiétude parentale sur l’audition ou tout retard de langage impose un bilan auditif.",
    HAS, saisie=vrai_faux("V Le dépistage néonatal est systématique en France | Le dépistage néonatal n’existe pas en France", "V Le CMV congénital est la première cause non génétique | La toxoplasmose est la première cause non génétique", "F L’appareillage attend l’âge de 6 ans | L’appareillage est précoce, dès les premiers mois", "F La plupart des surdités de l’enfant sont dues aux otites | La plupart des surdités de perception de l’enfant sont génétiques")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "surd-tonal": "edn-089-01-v58",
    "surd-types": "lot-089-02",
    "surd-acoumetrie": "lot-089-03",
    "surd-audiometrie": "lot-089-04",
    "surd-impedance": "lot-089-05",
    "surd-pea": "lot-089-06",
    "surd-transmission": "lot-089-07",
    "surd-imagerie-st": "lot-089-08",
    "surd-tympanometrie": "lot-089-09",
    "surd-st-causes": "lot-089-10",
    "surd-perception": "lot-089-11",
    "surd-imagerie-sp": "lot-089-12",
    "surd-imagerie-enfant": "lot-089-13",
    "surd-sp-causes": "lot-089-14",
    "surd-enfant": "lot-089-15"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 16) ---
C(Carte("surd-r-sp1", "089-14", "etiologies", "Surdités de perception de l’adulte", "match", 4,
    "Associer contexte et surdité de perception",
    ["Associer"],
    ["Fréquences", "Audiogramme"],
    "Étiologies",
    "Presbyacousie : bilatérale symétrique prédominant sur les aigus ; traumatisme sonore : encoche à 4 000 Hz ; Ménière : surdité fluctuante sur les graves, vertiges, acouphènes ; ototoxiques : aminosides, diurétiques de l’anse, cisplatine ; surdité brusque : urgence relative ; schwannome vestibulaire : unilatérale progressive.",
    ORL, saisie=appariement(("Presbyacousie", "Aigus bilatéraux"), ("Ménière", "Graves fluctuants"), ("Traumatisme sonore", "Encoche 4 000 Hz"), ("Aminosides", "Ototoxicité"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("surd-t-tr1", "089-10", "etiologies", "Surdités de transmission", "match", 3,
    "Surdité de transmission : cause typique ?",
    ["Appariement"],
    ["Âge", "Oreille moyenne"],
    "Étiologies",
    "Oreille externe : bouchon de cérumen, otite externe. Oreille moyenne : otite séromuqueuse (première cause chez l’enfant), otite moyenne aiguë, otite chronique, cholestéatome, otospongiose chez l’adulte jeune, traumatisme avec luxation ossiculaire. Toute otite séromuqueuse unilatérale de l’adulte impose un examen du cavum.",
    ORL, saisie=appariement(("Enfant", "Otite séromuqueuse"), ("Femme jeune, tympan normal", "Otospongiose"), ("Traumatisme", "Luxation ossiculaire"))))
C(Carte("surd-t-tr2", "089-10", "etiologies", "Otite séromuqueuse de l’adulte", "single", 4,
    "Otite séromuqueuse unilatérale de l’adulte : examen obligatoire ?",
    ["Examen du cavum"],
    ["Nasofibroscopie", "Tumeur"],
    "Étiologies",
    "Toute otite séromuqueuse unilatérale de l’adulte impose un examen du cavum (nasofibroscopie) pour éliminer un cancer du nasopharynx.",
    ORL, saisie=unique("+Examen du cavum", "IRM cérébrale", "Audiogramme tonal et vocal", "Scanner thoracique")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("surd-o-ton1", "089-01", "methodologie", "Audiométrie tonale liminaire", "truefalse", 3,
    "Audiométrie tonale liminaire : vrai ou faux ?",
    ["Évaluer"],
    ["Seuils", "Fréquences"],
    "Audiogramme",
    "Test auditif tonal : audiométrie tonale liminaire, mesure des seuils d’audition pour des sons purs de 125 à 8 000 Hz, en conduction aérienne (casque : explore chaîne tympano-ossiculaire et oreille interne) et osseuse (vibrateur : oreille interne).",
    ORL, saisie=vrai_faux("V Sons purs de 125 à 8 000 Hz | Sons purs de 20 à 200 Hz", "V Conduction aérienne et osseuse | Conduction aérienne exclusive", "V Conduction osseuse explore l’oreille interne | Conduction osseuse explore le tympan")))
C(Carte("surd-o-ton2", "089-01", "mecanismes", "Conduction aérienne et osseuse", "match", 3,
    "Mode de conduction et structures explorées : appariez.",
    ["Appariement"],
    ["Casque", "Vibrateur"],
    "Principe",
    "Conduction aérienne (casque) : explore l’ensemble chaîne tympano-ossiculaire et oreille interne. Conduction osseuse (vibrateur mastoïdien) : court-circuite l’oreille moyenne et explore l’oreille interne. Audiométrie vocale : intelligibilité.",
    ORL, saisie=appariement(("Conduction aérienne", "Oreille moyenne et interne"), ("Conduction osseuse", "Oreille interne"), ("Audiométrie vocale", "Intelligibilité"))))
C(Carte("surd-o-typ1", "089-02", "signes", "Types de surdité à l’audiogramme", "match", 4,
    "Audiogramme et type de surdité : appariez.",
    ["Appariement"],
    ["Écart", "Conduction"],
    "Audiogramme",
    "Transmission : conduction osseuse normale, aérienne abaissée (écart aéro-osseux, Rinne audiométrique). Perception : aérienne et osseuse abaissées de façon identique. Mixte : osseuse abaissée avec écart aéro-osseux. Surdité centrale : atteinte des voies centrales.",
    ORL, saisie=appariement(("Osseuse normale, aérienne abaissée", "Transmission"), ("Aérienne et osseuse abaissées pareil", "Perception"), ("Osseuse abaissée avec écart", "Mixte"))))
C(Carte("surd-o-st1", "089-07", "signes", "Surdité de transmission : caractéristiques", "multiple", 3,
    "Surdité de transmission : caractéristiques ?",
    ["Écart aéro-osseux", "Rinne négatif", "Weber du côté atteint", "Intelligibilité normale à forte intensité"],
    ["Oreille moyenne", "Diapason"],
    "Transmission",
    "Surdité de transmission : oreille interne intacte, écart aéro-osseux, Rinne négatif, Weber latéralisé du côté atteint, intelligibilité normale lorsque l’intensité augmente, perte ≤ 60 dB ; souvent accessible à un traitement médical ou chirurgical.",
    ORL, saisie=multiple("+Écart aéro-osseux", "+Rinne négatif", "+Weber du côté atteint", "+Intelligibilité normale à forte intensité", "Réflexe stapédien aboli par recrutement", "Distorsions sonores")))
C(Carte("surd-o-sp1", "089-11", "signes", "Surdité de perception : caractéristiques", "multiple", 3,
    "Surdité de perception endocochléaire : caractéristiques ?",
    ["Weber latéralisé côté sain", "Intelligibilité très altérée", "Gêne aux sons forts"],
    ["Cochlée", "Recrutement"],
    "Perception",
    "Surdité de perception : conductions aérienne et osseuse abaissées de façon identique, Rinne positif, Weber latéralisé du côté sain, intelligibilité très altérée par rapport aux seuils tonaux ; atteinte endocochléaire : recrutement (gêne aux sons forts) ; rétrocochléaire : réflexe stapédien aboli.",
    ORL, saisie=multiple("+Weber latéralisé côté sain", "+Intelligibilité très altérée", "+Gêne aux sons forts", "Écart aéro-osseux", "Rinne négatif")))
C(Carte("surd-o-sp2", "089-11", "signes", "Weber et type de surdité", "unique", 3,
    "Surdité gauche, Weber latéralisé à droite : type ?",
    ["Perception gauche"],
    ["Diapason", "Vertex"],
    "Acoumétrie",
    "Weber latéralisé du côté sain : surdité de perception ; du côté atteint : surdité de transmission. Rinne positif dans la perception, négatif dans la transmission.",
    ORL, saisie=unique("+Perception gauche", "Transmission gauche", "Perception droite", "Transmission droite")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("surd-l-acou1", "089-03", "signes", "Acoumétrie au diapason", "match", 3,
    "Surdité et résultat du Weber : appariez.",
    ["Appariement"],
    ["Diapason", "Oreille"],
    "Weber",
    "Acoumétrie au diapason : Weber (diapason sur le front) latéralisé vers l’oreille atteinte en cas de surdité de transmission, vers l’oreille saine en cas de surdité de perception, indifférent chez le normo-entendant. Rinne : compare conduction aérienne et osseuse (aérienne meilleure = Rinne positif). Voix chuchotée et voix haute complètent l’examen.",
    ORL, saisie=appariement(("Surdité de transmission droite", "Latéralisé à droite"), ("Surdité de perception droite", "Latéralisé à gauche"), ("Normo-entendant", "Indifférent"))))
C(Carte("surd-l-acou2", "089-03", "signes", "Test de Rinne", "truefalse", 3,
    "Test de Rinne : vrai ou faux ?",
    ["Évaluer"],
    ["Diapason", "Oreille"],
    "Rinne",
    "Le Rinne compare conduction aérienne et osseuse : chez le normo-entendant et dans la surdité de perception, la conduction aérienne est meilleure (Rinne positif) ; dans la surdité de transmission, l’osseuse est meilleure (Rinne négatif).",
    ORL, saisie=vrai_faux("V Aérienne meilleure chez le normo-entendant | Osseuse meilleure chez le normo-entendant", "V Négatif dans la surdité de transmission | Positif dans la surdité de transmission", "V Diapason sur la mastoïde puis devant l’oreille | Diapason sur le front")))
C(Carte("surd-l-imp1", "089-05", "imagerie", "Impédancemétrie", "truefalse", 3,
    "Impédancemétrie : vrai ou faux ?",
    ["Évaluer"],
    ["Tympan", "Pression"],
    "Principes",
    "L’impédancemétrie est un examen objectif qui comprend la tympanométrie (compliance du tympan en faisant varier la pression dans le conduit : courbe plate dans l’otite séreuse) et l’étude du réflexe stapédien (contraction du muscle de l’étrier à un son fort, réflexe bilatéral). Elle explore l’oreille moyenne.",
    ORL, saisie=vrai_faux("V Examen objectif | Examen subjectif", "V Explore l’oreille moyenne | Explore surtout le nerf auditif", "V Réflexe stapédien bilatéral | Réflexe stapédien du côté stimulé, pas en controlatéral")))
C(Carte("surd-l-imp2", "089-05", "imagerie", "Tympanogramme", "unique", 3,
    "Otite séromuqueuse : tympanogramme ?",
    ["Courbe plate"],
    ["Tympan", "Pression"],
    "Interprétation",
    "Tympanométrie : courbe centrée (type A) normale ; courbe plate (type B) en cas d’épanchement rétrotympanique (otite séromuqueuse) ; courbe décalée vers les pressions négatives (type C) en cas de dysfonction tubaire.",
    ORL, saisie=unique("+Courbe plate", "Courbe centrée normale", "Pic très ample", "Pic décalé vers les pressions positives")))
C(Carte("surd-l-img1", "089-08", "imagerie", "Imagerie de la surdité de transmission", "truefalse", 4,
    "Surdité de transmission : imagerie, vrai ou faux ?",
    ["Évaluer"],
    ["Rocher", "Otoscopie"],
    "Indications",
    "Devant une surdité de transmission, l’imagerie n’est pas systématique si l’otoscopie explique la surdité (otite séreuse, bouchon) ; le scanner des rochers en coupes fines est indiqué en cas de tympan normal (otospongiose, malformation) ou d’otite chronique ; l’IRM complète en cas de suspicion de cholestéatome récidivant (séquences de diffusion).",
    ORL, saisie=vrai_faux("V Scanner si tympan normal | Pas d’imagerie si tympan normal", "V IRM si cholestéatome récidivant suspecté | Radiographie standard si cholestéatome récidivant", "V Pas d’imagerie pour un bouchon | Scanner pour un bouchon de cérumen")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("surd-a-tym1", "089-09", "biologie", "Tympanométrie", "match", 3,
    "Courbe de tympanométrie et cause : appariez.",
    ["Appariement"],
    ["Transmission", "Pression"],
    "Tympanométrie",
    "Pic centré sur la pression 0 : normal (ou otospongiose avec blocage de l’étrier : pic aplati). Courbe plate : épanchement rétrotympanique (otite séromuqueuse) ; plate avec volume élevé : perforation ou aérateur. Pic très ample : disjonction ossiculaire.",
    ORL, saisie=appariement(("Courbe plate", "Épanchement rétrotympanique"), ("Pic très ample", "Disjonction ossiculaire"), ("Plate à volume élevé", "Perforation tympanique"))))
C(Carte("surd-a-tym2", "089-09", "biologie", "Tympanométrie normale", "unique", 3,
    "Surdité de transmission avec tympanogramme normal centré : évoque ?",
    ["Otospongiose"],
    ["Étrier", "Tympan"],
    "Tympanométrie",
    "Dans l’otospongiose, le tympan est normal et le tympanogramme centré sur 0 (parfois aplati par blocage de l’étrier) ; le réflexe stapédien est aboli.",
    ORL, saisie=unique("+Otospongiose", "Otite séromuqueuse", "Perforation tympanique", "Bouchon de cérumen")))
C(Carte("surd-a-enf1", "089-15", "signes", "Surdité de l’enfant", "truefalse", 3,
    "Enfant sourd : diagnostic et appareillage, vrai ou faux ?",
    ["Évaluer"],
    ["Langage", "Dépistage"],
    "Enfant",
    "Environ 1 pour 1 000 naissances. Toute inquiétude parentale sur l’audition et tout retard de langage imposent un bilan auditif. Le développement du langage oral dépend d’une prise en charge précoce : appareillage, implant cochléaire dès 12 mois si surdité profonde bilatérale.",
    HAS, saisie=vrai_faux("V Retard de langage : bilan auditif | Retard de langage : attendre 6 ans", "V Implant possible dès 12 mois | Implant interdit avant 10 ans", "V Environ 1 naissance sur 1 000 | Environ 1 naissance sur 10")))
C(Carte("surd-a-aud1", "089-04", "biologie", "Audiométrie tonale et vocale", "truefalse", 3,
    "Examen auditif tonal et vocal : vrai ou faux ?",
    ["Évaluer"],
    ["Cabine", "Intelligibilité"],
    "Audiométrie",
    "Réalisée en cabine insonorisée, avec masquage de l’oreille controlatérale si besoin. L’audiométrie tonale mesure les seuils en voie aérienne et osseuse. L’audiométrie vocale mesure le seuil d’intelligibilité (50 % de mots répétés), proche de la moyenne tonale ; une intelligibilité inférieure à l’attendu évoque une atteinte rétrocochléaire.",
    ORL, saisie=vrai_faux("V Seuil d’intelligibilité à 50 % de mots | Seuil d’intelligibilité à 100 % de mots", "V Masquage controlatéral si besoin | Masquage interdit", "V Intelligibilité basse : rétrocochléaire | Intelligibilité basse : transmission")))
C(Carte("surd-a-pea1", "089-06", "biologie", "PEA", "match", 3,
    "Examen objectif et principe : appariez.",
    ["Appariement"],
    ["Objectif", "Nourrisson"],
    "Tests objectifs",
    "Potentiels évoqués auditifs : électrodes de surface enregistrant l’activité électrique des voies auditives en réponse à des clics ; estimation du seuil chez le nourrisson et recherche d’une atteinte rétrocochléaire (neurinome de l’acoustique). Otoémissions acoustiques : explorent les cellules ciliées externes.",
    ORL, saisie=appariement(("Potentiels évoqués auditifs", "Activité des voies auditives"), ("Otoémissions acoustiques", "Cellules ciliées externes"), ("Tympanométrie", "Compliance tympanique"))))
C(Carte("surd-a-img1", "089-13", "imagerie", "Imagerie de la surdité de l’enfant", "multiple", 3,
    "Surdité de perception sévère de l’enfant : anomalies recherchées en imagerie ?",
    ["Dilatation de l’aqueduc du vestibule", "Agénésie du nerf cochléaire", "Ossification après méningite"],
    ["Scanner", "IRM"],
    "Imagerie",
    "Une surdité de perception sévère à profonde fait réaliser un scanner des rochers et une IRM : malformations (dilatation de l’aqueduc du vestibule), agénésie du nerf cochléaire, ossification cochléaire après méningite ; l’IRM recherche aussi des lésions associées des voies auditives et cérébrales. Indispensable avant implant.",
    ORL, saisie=multiple("+Dilatation de l’aqueduc du vestibule", "+Agénésie du nerf cochléaire", "+Ossification après méningite", "Bouchon de cérumen", "Perforation tympanique")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("surd-x2-irm1", "089-12", "imagerie", "Surdité de perception unilatérale", "unique", 2,
    "Surdité de perception unilatérale inexpliquée : imagerie ?",
    ["IRM des angles ponto-cérébelleux"],
    ["Oreille", "Audition"],
    "Schwannome",
    "Toute surdité de perception unilatérale ou asymétrique, ou associée à des acouphènes unilatéraux, impose une IRM des angles ponto-cérébelleux pour rechercher un schwannome vestibulaire. Une presbyacousie symétrique ne nécessite pas d’imagerie. Scanner des rochers si traumatisme ou malformation.",
    ORL, saisie=unique("+IRM des angles ponto-cérébelleux", "Scanner cérébral sans injection de produit", "Radiographie de Schüller", "Échographie cervicale")))
C(Carte("surd-x2-irm2", "089-12", "imagerie", "Indications d’imagerie d’une surdité", "truefalse", 2,
    "Surdité de perception et imagerie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Oreille", "Audition"],
    "Indications",
    "IRM des angles ponto-cérébelleux devant une surdité de perception unilatérale ou des acouphènes unilatéraux ; pas d’imagerie pour une presbyacousie symétrique ; scanner des rochers en cas de traumatisme.",
    ORL, saisie=vrai_faux("V Presbyacousie symétrique : pas d’imagerie | Presbyacousie symétrique : IRM de principe", "V Acouphène unilatéral : IRM | Acouphène unilatéral : surveillance", "V Traumatisme : scanner des rochers | Traumatisme : IRM en première intention")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("surd-e3-tra1", "089-10", "etiologies", "Surdité de transmission : causes", "match", 2,
    "Contexte et cause de surdité de transmission : appariez.",
    ["Appariement"],
    ["Oreille", "Audition"],
    "Causes",
    "Étiologies des surdités de transmission : bouchon de cérumen, otite séromuqueuse (enfant ; adulte unilatérale : examen du cavum), otite chronique (perforation, cholestéatome), otospongiose (femme jeune, tympan normal, aggravée par la grossesse), traumatisme (luxation ossiculaire), malformation.",
    ORL, saisie=appariement(("Femme jeune, tympan normal", "Otospongiose"), ("Otorrhée fétide chronique", "Cholestéatome"), ("Adulte, otite séromuqueuse unilatérale", "Cancer du cavum à éliminer"), ("Enfant après rhinopharyngites", "Otite séromuqueuse"))))
C(Carte("surd-e3-img1", "089-08", "imagerie", "Surdité de transmission : scanner", "truefalse", 2,
    "Surdité de transmission : place du scanner des rochers, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Oreille", "Scanner"],
    "Imagerie",
    "Imagerie d’une surdité de transmission : scanner des rochers (os temporal) en coupes fines, examen de référence si tympan normal (otospongiose, malformation, lyse ossiculaire) ou cholestéatome (extension, bilan préopératoire) ; IRM réservée aux surdités de perception ou à la recherche de récidive de cholestéatome (séquences de diffusion).",
    ORL, saisie=vrai_faux("V Scanner des rochers de référence | IRM de référence", "V Indiqué si tympan normal | Inutile si tympan normal", "F Radiographie standard suffisante | Radiographie standard insuffisante")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("surd-ov1-aud", "089-04", "imagerie", "Surdité brutale : examen de base", "unique", 3,
    "Surdité brutale unilatérale : examen confirmant le type et le degré de surdité ?",
    ["Audiogramme"],
    ["Conduction osseuse", "Rinne"],
    "Perception ou transmission",
    "Surdité brusque : urgence ORL ; l’audiométrie tonale (conduction aérienne et osseuse) et vocale, avec tympanométrie, confirme une surdité de perception et la quantifie ; IRM des conduits auditifs internes ensuite à la recherche d’un schwannome vestibulaire ; corticothérapie précoce.",
    ORL, saisie=unique("+Audiogramme", "IRM des conduits auditifs internes", "Scanner des rochers", "Potentiels évoqués auditifs")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-089-01", "089-07", "signes", "Surdité de transmission", "unique", 5,
    "Entendre sa propre voix résonner dans l’oreille bouchée : quel terme ?",
    ["Autophonie"],
    ["Otite séreuse", "Bouchon de cérumen"],
    "Sémiologie",
    "Signe de surdité de transmission, avec une voix qui n’est pas élevée.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Autophonie", "Acouphène", "Hyperacousie", "Diplacousie")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-089-02", "089-01", "signes", "Audiométrie", "unique", 7,
    "Audition normale : quelle perte moyenne ne pas dépasser ?",
    ["20 dB"],
    ["Moyenne 500, 1 000, 2 000, 4 000 Hz", "BIAP"],
    "Seuil",
    "Légère : 21 à 40.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+20 dB", "60 dB", "90 dB", "45 dB")))
C(Carte("v70-089-03", "089-07", "signes", "Surdités", "unique", 7,
    "Surdité de transmission : quelle perte maximale en décibels ?",
    ["60 dB"],
    ["Rinne négatif", "Au-delà : mixte"],
    "Seuil",
    "Conduction osseuse conservée.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+60 dB", "10 dB", "20 dB", "120 dB")))
C(Carte("v70-089-04", "089-10", "signes", "Surdités de transmission", "unique", 7,
    "Otite séromuqueuse : quel aspect du tympanogramme ?",
    ["Plat"],
    ["Type B", "Liquide derrière le tympan"],
    "Sémiologie",
    "Aérateurs si > 3 mois.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Plat", "Pic centré", "Pic très ample", "Pic en cloche à 0")))
C(Carte("v70-089-05", "089-11", "signes", "Surdités", "unique", 7,
    "Traumatisme sonore : sur quelle fréquence l’encoche débute-t-elle ?",
    ["4 000 Hz"],
    ["Bilatérale chez l’ouvrier", "Acouphènes"],
    "Seuil",
    "Puis extension aux aigus.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+4 000 Hz", "125 Hz", "500 Hz", "20 000 Hz")))
C(Carte("v70-089-06", "089-14", "etiologies", "Surdités de perception", "unique", 7,
    "Surdité brusque unilatérale : quel traitement et sous quel délai général ?",
    ["Corticoïdes sous 7 jours"],
    ["Urgence fonctionnelle", "IRM à distance"],
    "Étiologie",
    "Audiogramme immédiat.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Corticoïdes sous 7 jours", "Antibiotique sous 1 mois", "Aciclovir sous 1 an", "Diurétique au long cours")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-089-07", "089-03", "signes", "Surdités", "unique", 7,
    "Weber latéralisé à l’oreille sourde : quelle surdité ?",
    ["Transmission"],
    ["Rinne négatif", "Diapason au front"],
    "Sémiologie",
    "Perception : côté sain.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Transmission", "Perception", "Presbyacousie", "Simulation")))
C(Carte("v70-089-08", "089-05", "imagerie", "Surdités", "unique", 7,
    "Tympanogramme décalé vers les pressions négatives : quel dysfonctionnement ?",
    ["Trompe d’Eustache"],
    ["Type C", "Tympan rétracté"],
    "Imagerie",
    "Type B : plat.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Trompe d’Eustache", "Canal semi-circulaire", "Nerf auditif", "Vestibule")))
C(Carte("v70-089-09", "089-06", "sante-publique", "Surdités", "unique", 7,
    "Dépistage néonatal positif aux deux oreilles : dans quel délai confirmer ?",
    ["Avant 3 mois"],
    ["PEA diagnostiques", "Appareillage avant 6 mois"],
    "Échéance",
    "Puis implant à discuter.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Avant 3 mois", "À 24 heures", "À 2 ans", "À l’école")))
C(Carte("v71-089-01", "089-03", "signes", "Épreuve de Weber", "unique", 6,
    "Surdité de perception unilatérale : vers quelle oreille le Weber est-il latéralisé ?",
    ["Oreille saine"],
    ["Diapason sur le front", "Rinne positif"],
    "Côté",
    "Dans la surdité de transmission, le son est au contraire mieux perçu du côté atteint, avec un Rinne négatif.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Oreille saine", "Oreille sourde", "Aucune des deux", "Oreille droite dans tous les cas")))
C(Carte("v71-089-02", "089-15", "mecanismes", "Surdité congénitale", "unique", 7,
    "Surdité congénitale isolée de l’enfant : quel gène est le plus souvent en cause ?",
    ["GJB2"],
    ["Connexine 26", "Transmission récessive"],
    "Gène",
    "Les mutations du gène de la connexine 26 expliquent une grande part des surdités génétiques non syndromiques.",
    ("HAS · Surdité de l’enfant, accompagnement des familles et suivi (2009)", "https://www.has-sante.fr"), saisie=unique("+GJB2", "CFTR", "FMR1", "PAX3")))
C(Carte("v71-089-03", "089-14", "medicaments", "Ototoxicité", "unique", 5,
    "Aminoside prolongé : quelle fonction sensorielle faut-il surveiller ?",
    ["Audition"],
    ["Cochlée et vestibule", "Irréversible"],
    "Fonction",
    "Les aminosides détruisent les cellules ciliées. La toxicité augmente avec la durée, l’insuffisance rénale et le furosémide.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Audition", "Goût", "Odorat", "Vision des couleurs")))
C(Carte("v71-089-04", "089-14", "medicaments", "Cisplatine", "unique", 6,
    "Chimiothérapie donnant une surdité bilatérale des aigus : quelle molécule ?",
    ["Cisplatine"],
    ["Audiogramme avant traitement", "Néphrotoxique aussi"],
    "Molécule",
    "Le cisplatine est ototoxique, néphrotoxique et neurotoxique. La surdité est définitive et dépend de la dose cumulée.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Cisplatine", "Doxorubicine", "Vincristine", "5-fluorouracile")))
C(Carte("v71-089-05", "089-15", "etiologies", "Surdité et CMV", "unique", 6,
    "Surdité congénitale non génétique : quelle infection fœtale est la première cause ?",
    ["Cytomégalovirus"],
    ["PCR urinaire avant 3 semaines", "Parfois retardée"],
    "Infection",
    "Le CMV peut donner une surdité à la naissance ou plus tard. La PCR salivaire ou urinaire n’est concluante qu’avant 21 jours de vie.",
    ("HAS · Surdité de l’enfant, accompagnement des familles et suivi (2009)", "https://www.has-sante.fr"), saisie=unique("+Cytomégalovirus", "Varicelle", "Parvovirus B19", "Hépatite B")))
C(Carte("v71-089-06", "089-10", "medicaments", "Otospongiose", "unique", 6,
    "Otospongiose gênante : quelle intervention restaure l’audition ?",
    ["Stapédotomie"],
    ["Étrier bloqué", "Prothèse en piston"],
    "Opération",
    "On remplace l’étrier fixé par un piston. L’aide auditive est l’alternative.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Stapédotomie", "Tympanoplastie", "Mastoïdectomie", "Implant cochléaire")))
C(Carte("v71-089-07", "089-09", "imagerie", "Tympanométrie", "unique", 9,
    "Tympanogramme plat avec grand volume du conduit : quelle cause ?",
    ["Perforation"],
    ["Volume mesuré", "Otoscopie"],
    "Cause",
    "L’appareil mesure aussi la caisse et la mastoïde. Avec un volume normal, une courbe plate évoque un épanchement.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Perforation", "Otospongiose", "Épanchement", "Bouchon de cérumen")))
C(Carte("v71-089-08", "089-09", "imagerie", "Tympanométrie", "unique", 5,
    "Tympanométrie : que mesure-t-elle ?",
    ["Compliance de l’oreille moyenne"],
    ["Variation de pression", "Sans participation du patient"],
    "Grandeur",
    "Elle suit le mouvement du système tympan-osselets quand la pression varie. Elle ne remplace pas l’audiométrie.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Compliance de l’oreille moyenne", "Seuil auditif", "Vitesse du nerf auditif", "Diamètre du conduit")))
C(Carte("v71-089-09", "089-09", "imagerie", "Otospongiose", "unique", 7,
    "Otospongiose : que devient le réflexe stapédien ?",
    ["Il disparaît"],
    ["Étrier fixé", "Surdité de transmission"],
    "Réflexe",
    "L’étrier bloqué ne bouge plus quand son muscle se contracte. Le tympanogramme reste centré.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Il disparaît", "Il s’amplifie", "Il s’inverse", "Il reste normal")))
C(Carte("v71-089-10", "089-09", "maladies", "Surdité à tympan normal", "unique", 6,
    "Quelle maladie bloque l’étrier dans la fenêtre ovale ?",
    ["Otospongiose"],
    ["Étrier bloqué", "Femme jeune"],
    "Maladie",
    "La grossesse peut l’aggraver. Chirurgie de l’étrier ou appareil.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Otospongiose", "Otite séromuqueuse", "Presbyacousie", "Cholestéatome")))
C(Carte("v71-089-11", "089-09", "imagerie", "Ce que mesure l’appareil", "unique", 6,
    "Quelle propriété de l’oreille étudie la tympanométrie ?",
    ["Compliance"],
    ["Souplesse du tympan", "Pression"],
    "Propriété",
    "Courbe plate : liquide ou perforation. Pic décalé : trompe d’Eustache bouchée.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Compliance", "Seuil auditif", "Équilibre", "Température")))
C(Carte("v71-089-12", "089-09", "imagerie", "Réflexe de l’étrier", "unique", 7,
    "Quel réflexe acoustique est aboli quand l’étrier est bloqué ?",
    ["Il disparaît"],
    ["Étrier fixé", "Impédancemétrie"],
    "Évolution",
    "Il manque aussi dans la paralysie faciale située au-dessus de sa branche.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Il disparaît", "Il s’amplifie", "Il se prolonge", "Il devient douloureux")))
C(Carte("v71-089-13", "089-09", "imagerie", "Tracé plat, grand volume", "unique", 7,
    "Courbe plate et grand volume du conduit : que montre le tympan ?",
    ["Perforation"],
    ["L’air passe dans la caisse", "Aérateur aussi"],
    "Anomalie",
    "Avec un volume normal, la même courbe évoque une otite séromuqueuse.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Perforation", "Liquide derrière", "Bouchon", "Rétraction")))
C(Carte("v71-089-14", "089-05", "imagerie", "Un plat pays", "unique", 1,
    "Épanchement derrière le tympan : quelle forme prend le tympanogramme ?",
    ["Courbe plate"],
    ["Type B de Jerger", "Glue"],
    "Forme",
    "Une perforation donne la même forme, avec un grand volume.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Courbe plate", "Pic centré à zéro", "Pic décalé vers la droite", "Pic très ample")))
C(Carte("v71-089-15", "089-05", "imagerie", "L’oreille qui aspire son tympan", "unique", 2,
    "Pic de tympanogramme à -250 daPa : quelle structure fonctionne mal ?",
    ["Trompe d’Eustache"],
    ["Type C", "Dépression de la caisse"],
    "Structure",
    "La caisse se met en dépression quand l’air ne se renouvelle plus.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Trompe d’Eustache", "Articulation stapédienne", "Cochlée", "Muscle de l’étrier")))
C(Carte("v71-089-16", "089-05", "imagerie", "Pas seulement le tympan", "unique", 2,
    "Surdité de transmission, otoscopie normale : que teste l’impédancemétrie ?",
    ["Compliance tympano-ossiculaire"],
    ["Réflexe stapédien", "Examen objectif"],
    "Mesure",
    "L’abolition du réflexe stapédien oriente vers une otospongiose.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Compliance tympano-ossiculaire", "Seuil auditif du nerf cochléaire", "Discrimination vocale", "Équilibre")))
C(Carte("v71-089-17", "089-11", "signes", "Diapason et côté malade", "unique", 2,
    "Rinne positif bilatéral, Weber entendu à droite : comment classer la surdité ?",
    ["Perception gauche"],
    ["Son vers l’oreille saine", "Tympans normaux"],
    "Type",
    "Dans une surdité de transmission, le Weber irait vers l’oreille malade.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Perception gauche", "Transmission droite", "Perception droite", "Transmission gauche")))
C(Carte("v71-089-18", "089-11", "seuils", "Une encoche précoce", "unique", 1,
    "Bruit au travail : quelle fréquence de l’audiogramme se creuse la première ?",
    ["4 000 Hz"],
    ["Atteinte bilatérale", "Zones conversationnelles plus tard"],
    "Fréquence",
    "Les fréquences de la parole sont touchées ensuite.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+4 000 Hz", "250 Hz", "1 000 Hz", "500 Hz")))
C(Carte("v71-089-19", "089-06", "seuils", "Une date butoir pour l’audition", "unique", 1,
    "Test auditif de maternité non validé, retest identique : quand obtenir un bilan ORL ?",
    ["Avant 3 mois"],
    ["PEA diagnostiques", "Appareillage avant 6 mois si confirmé"],
    "Délai",
    "Un appareillage est visé avant 6 mois.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Avant 3 mois", "Avant 3 ans", "Avant l’entrée au CP", "Avant 18 mois")))
C(Carte("v71-089-20", "089-14", "medicaments", "Une semaine pour agir", "unique", 2,
    "Oreille éteinte au réveil, audiogramme de perception : quel traitement, avant quand ?",
    ["Corticoïdes sous 7 jours"],
    ["Trente décibels sur trois fréquences", "IRM à distance"],
    "Traitement",
    "Le pronostic baisse au fil des jours.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Corticoïdes sous 7 jours", "Antibiotiques sous 3 semaines", "Appareillage sous 6 mois", "Aspirine sous 2 mois")))
C(Carte("v71-089-21", "089-14", "complications", "L’ouïe et l’équilibre en danger", "unique", 2,
    "Amikacine prolongée chez un insuffisant rénal : quelle fonction contrôler en plus du rein ?",
    ["Audition"],
    ["Taux résiduel surveillé", "Lésion cochléaire définitive"],
    "Fonction",
    "La perte est définitive et débute par les aigus.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Audition", "Olfaction", "Vision des couleurs", "Déglutition")))
C(Carte("v71-089-22", "089-14", "medicaments", "Il n’entend plus les oiseaux", "unique", 2,
    "Tumeur germinale guérie, acouphènes et perte des fréquences aiguës : quel anticancéreux en cause ?",
    ["Cisplatine"],
    ["Sel de platine", "Hyperhydratation rénale"],
    "Anticancéreux",
    "Il est aussi toxique pour le rein.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Cisplatine", "Bléomycine", "Vincristine", "Doxorubicine")))
C(Carte("v71-089-23", "089-10", "prises-en-charge", "Un tympan mat, un seul côté", "unique", 2,
    "Fumeur, oreille bouchée d’un seul côté : quelle région inspecter au fibroscope ?",
    ["Le cavum"],
    ["Fossette de Rosenmüller", "Tumeur à éliminer"],
    "Région",
    "Une masse peut obstruer l’orifice de la trompe d’Eustache.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Le cavum", "Le sinus piriforme", "La corde vocale", "Le frein lingual")))
C(Carte("v71-089-24", "089-10", "imagerie", "Une courbe sans relief", "unique", 1,
    "Tympan immobile, type B : quelle allure du tympanogramme ?",
    ["Plate"],
    ["Tympan immobile", "Type B"],
    "Allure",
    "Le tympan ne vibre plus malgré la pression.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Plate", "En pic centré", "En pic très ample", "En double pic")))
C(Carte("v71-089-25", "089-10", "prises-en-charge", "Un petit piston dans l’oreille", "unique", 2,
    "Étrier bloqué dans la fenêtre ovale : quelle opération le remplace ?",
    ["Stapédotomie"],
    ["Piston", "Rinne négatif avant"],
    "Opération",
    "L’appareil auditif est une alternative.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+Stapédotomie", "Myringoplastie", "Mastoïdectomie", "Pose de drains")))
C(Carte("v71-089-26", "089-07", "seuils", "L’écart entre deux courbes", "unique", 7,
    "Audiogramme : quel écart maximal sépare conduction osseuse et conduction aérienne ?",
    ["60 dB"],
    ["Rinne audiométrique", "Oreille moyenne"],
    "Écart",
    "Au-delà, l’oreille interne participe à la perte.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 89 Altération de la fonction auditive", "https://www.orlfrance.org"), saisie=unique("+60 dB", "20 dB", "35 dB", "110 dB")))
