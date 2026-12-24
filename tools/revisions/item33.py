"""Item 33 · Allaitement maternel."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNGOF = ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr")
CRAT = ("CRAT · Centre de référence sur les agents tératogènes, médicaments et allaitement", "https://www.lecrat.fr")
SPF = ("Santé publique France · Enquête Épifane et Enquête nationale périnatale 2021, allaitement", "https://www.santepubliquefrance.fr")

LOT = Lot(items=[33], theme={33: "gyn"}, icone={33: "child"}, etiquette={33: "Allaitement"})
C = LOT.cartes.append

C(Carte("allm-benefices", "33-01", "sante-publique", "Bénéfices de l’allaitement", "sort", 1,
    "Classez chaque bénéfice démontré : pour l’enfant ou pour la mère ?",
    ["Moins de cancer du sein → mère"],
    ["Infections", "Cancer"],
    "Bénéfices",
    "Pour l’enfant : diminution des infections digestives, ORL (otites) et respiratoires, du risque de mort inattendue du nourrisson, et probablement de l’obésité et du diabète ultérieurs ; bénéfice relationnel. Pour la mère : diminution du risque de cancer du sein et de l’ovaire, de diabète de type 2, meilleure involution utérine, perte de poids facilitée. L’OMS recommande un allaitement exclusif jusqu’à 6 mois, puis poursuivi avec la diversification. Bénéfice économique et environnemental.",
    CNGOF, saisie=tri("Pour l’enfant", "Pour la mère",
        a=["Moins de gastro-entérites", "Moins d’otites", "Moins de morts inattendues du nourrisson"],
        b=["Moins de cancers du sein", "Moins de cancers de l’ovaire", "Moins de diabète de type 2"])))
C(Carte("allm-prevalence", "33-02", "sante-publique", "Prévalence et facteurs de l’allaitement", "multi", 2,
    "Quels facteurs sont associés à un allaitement plus fréquent et plus long ?",
    ["Niveau d’études élevé, soutien, peau à peau"],
    ["Prévalence", "Arrêt"],
    "Prévalence et facteurs",
    "En France, environ deux tiers des mères allaitent à la maternité, mais la durée est courte (environ 40 % à 3 mois et 25 % à 6 mois, dont peu en exclusif), parmi les taux les plus bas d’Europe. Facteurs favorables : niveau d’études élevé, mère plus âgée, née à l’étranger, expérience antérieure positive, soutien du conjoint et des professionnels, peau à peau et tétée précoces, congé de maternité long. Facteurs défavorables : tabagisme, obésité, jeune âge, précarité, césarienne, prématurité, séparation mère-enfant, reprise du travail, compléments en maternité.",
    SPF, saisie=multiple("+Niveau d’études élevé", "+Soutien du conjoint", "+Peau à peau précoce", "+Mère née à l’étranger", "Tabagisme maternel", "Naissance prématurée par césarienne")))
C(Carte("allm-pratique", "33-03", "prises-en-charge", "Modalités pratiques de l’allaitement", "multi", 1,
    "Quels conseils donner pour un allaitement efficace ?",
    ["Tétée précoce, à la demande, bonne position"],
    ["Rythme du nouveau-né", "Signes d’efficacité"],
    "Modalités pratiques",
    "Conseils : mise au sein dans l’heure suivant la naissance (peau à peau), tétées à la demande, de jour comme de nuit (8 à 12 par 24 heures au début), bonne position (enfant face à la mère, bouche grande ouverte, lèvres retroussées englobant une grande partie de l’aréole, menton contre le sein), alterner les seins, éviter les compléments et tétines les premières semaines. Signes d’efficacité : déglutitions audibles, au moins 5-6 couches mouillées et des selles quotidiennes, reprise du poids de naissance vers 10-15 jours. Supplémentation de l’enfant en vitamines K et D.",
    CNGOF, saisie=multiple("+Première tétée dans l’heure", "+Tétées à la demande", "+Bouche grande ouverte englobant l’aréole", "+Supplémentation en vitamines K et D", "Tétées strictement toutes les 4 heures", "Biberon de complément systématique les premiers jours")))
C(Carte("allm-complications", "33-04", "complications", "Complications de l’allaitement", "match", 1,
    "Associez chaque complication de l’allaitement à son tableau.",
    ["Lymphangite → placard rouge unilatéral, fièvre"],
    ["Sein", "Mamelon"],
    "Complications",
    "Crevasses : fissures douloureuses du mamelon, liées à une mauvaise position. Engorgement : seins tendus, douloureux, bilatéraux, vers J3-J5, fébricule. Lymphangite (mastite inflammatoire) : placard rouge, chaud, douloureux, unilatéral, fièvre élevée brutale, syndrome grippal. Abcès du sein : masse fluctuante douloureuse après une lymphangite mal traitée (échographie, ponction ou drainage). Candidose du mamelon : douleur en brûlure persistante, mamelon rose brillant, muguet chez l’enfant. Insuffisance de lait (souvent apparente) : prise de poids insuffisante de l’enfant.",
    CNGOF, saisie=appariement(("Crevasses", "Fissures douloureuses du mamelon"), ("Engorgement", "Seins tendus bilatéraux vers J3"), ("Lymphangite", "Placard rouge unilatéral avec fièvre"), ("Abcès du sein", "Masse fluctuante après une lymphangite"), ("Candidose du mamelon", "Brûlure et muguet chez l’enfant"))))
C(Carte("allm-mecanismes", "33-05", "mecanismes", "Mécanismes des complications", "multi", 2,
    "Quels facteurs favorisent engorgement et lymphangite ?",
    ["Vidange insuffisante, tétées espacées, mauvaise succion"],
    ["Stase lactée", "Stase"],
    "Mécanismes et facteurs favorisants",
    "La plupart des complications viennent d’une mauvaise mise au sein et d’une vidange insuffisante : position ou succion inadaptée (crevasses, frein de langue), tétées espacées ou limitées en durée, compléments, sevrage brutal, compression du sein (soutien-gorge serré), fatigue et stress. La stase lactée provoque l’engorgement puis l’inflammation (lymphangite) ; une surinfection, souvent à Staphylococcus aureus favorisée par les crevasses, peut conduire à l’abcès. Prévention : bonne position, tétées fréquentes à la demande, vidange complète.",
    CNGOF, saisie=multiple("+Vidange insuffisante du sein", "+Tétées espacées", "+Mauvaise position de l’enfant", "+Crevasses comme porte d’entrée", "Tétées trop fréquentes", "Vidange complète et régulière du sein")))
C(Carte("allm-contre-indications", "33-06", "prises-en-charge", "Allaitement, médicaments, infections et toxiques", "sort", 2,
    "Classez chaque situation : allaitement possible ou contre-indiqué ?",
    ["Hépatite B avec enfant sérovacciné → possible"],
    ["CRAT", "VIH"],
    "Médicaments, infections et toxiques",
    "La plupart des médicaments sont compatibles avec l’allaitement : vérifier sur le CRAT plutôt que dans le RCP (souvent trop restrictif). Contre-indications : chimiothérapies anticancéreuses, iode radioactif, certains immunosuppresseurs, drogues (cocaïne, héroïne), infection par le HTLV-1 et, en France, l’infection par le VIH (divergence : un avis d’experts de 2024 admet l’allaitement chez une mère sous traitement avec charge virale indétectable durable, après information et suivi rapproché). Compatibles : hépatite B (enfant sérovacciné à la naissance), hépatite C (sauf crevasses saignantes), CMV chez l’enfant à terme. Tabac et alcool sont déconseillés.",
    CRAT, saisie=tri("Allaitement possible", "Contre-indiqué",
        a=["Hépatite B, enfant sérovacciné", "Hépatite C sans crevasse saignante", "Traitement par amoxicilline"],
        b=["Chimiothérapie anticancéreuse", "Iode 131 thérapeutique", "Infection par le HTLV-1"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "allm-complications": "edn-033-04-v57"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("allm-v-ben", "033-01", "prises-en-charge", "Bénéfices de l’allaitement", "truefalse", 6,
    "Bénéfices de l’allaitement maternel : vrai ou faux ?",
    ["Moins d’infections, moins de cancer du sein"],
    ["Enfant", "Mère", "Durée"],
    "Démontrés",
    "Bénéfices démontrés : pour l’enfant, moins d’infections digestives, ORL et respiratoires, moins de mort inattendue du nourrisson ; pour la mère, moins de cancer du sein et de l’ovaire, moins de diabète de type 2. Allaitement exclusif recommandé jusqu’à 6 mois.",
    CNGOF, saisie=vrai_faux("V L’allaitement réduit les infections du nourrisson | L’allaitement augmente les infections du nourrisson",
                            "V L’allaitement réduit le risque maternel de cancer du sein | L’allaitement augmente le risque maternel de cancer du sein",
                            "F L’OMS recommande un allaitement exclusif de 2 mois | L’OMS recommande un allaitement exclusif de 6 mois")))
C(Carte("allm-v-prat", "033-03", "prises-en-charge", "Pratique de l’allaitement", "single", 6,
    "Rythme des tétées recommandé chez le nouveau-né allaité ?",
    ["À la demande"],
    ["Éveil", "Signes", "Fréquence"],
    "Sans horaire fixe",
    "Modalités pratiques : première tétée précoce (dans l’heure), tétées à la demande (8 à 12 par 24 h), bonne position et prise du sein (bouche grande ouverte, aréole prise), peau à peau, pas de complément non justifié, surveillance du poids et des selles.",
    CNGOF, saisie=unique("+À la demande", "Horaires fixes de 4 heures", "Trois fois par jour", "La nuit de préférence")))
C(Carte("allm-v-compl", "033-04", "complications", "Complications de l’allaitement", "single", 6,
    "Allaitement, placard rouge du sein, fièvre brutale, lait sans pus. Diagnostic ?",
    ["Lymphangite"],
    ["Engorgement", "Repos", "Vidange"],
    "Poursuivre l’allaitement",
    "Complications : crevasses (position), engorgement (bilatéral, tétées fréquentes), lymphangite (placard inflammatoire unilatéral, fièvre élevée, poursuivre l’allaitement, anti-inflammatoires, vidange), galactophorite (pus dans le lait, antibiotiques), abcès (drainage).",
    CNGOF, saisie=unique("+Lymphangite", "Abcès du sein", "Galactophorite", "Engorgement")))
C(Carte("allm-w-ben1", "033-01", "sante-publique", "Bénéfices de l’allaitement", "single", 6,
    "Allaitement maternel : bénéfice démontré pour l’enfant ?",
    ["Moins d’infections digestives"],
    ["Anticorps", "Diarrhées", "Protection"],
    "Bénéfice infectieux",
    "Bénéfices pour l’enfant : moins d’infections digestives, ORL et respiratoires, moindre risque de mort inattendue du nourrisson et d’obésité. Pour la mère : moindre risque de cancer du sein et de l’ovaire, involution utérine.",
    CNGOF, saisie=unique("+Moins d’infections digestives", "Moins de caries", "Croissance plus rapide", "Moins d’allergies plus tard")))
C(Carte("allm-w-ben2", "033-01", "sante-publique", "Bénéfices de l’allaitement", "single", 6,
    "Allaitement maternel : bénéfice démontré pour la mère ?",
    ["Moins de cancer du sein"],
    ["Long terme", "Hormones", "Durée"],
    "Bénéfice maternel",
    "Bénéfices maternels de l’allaitement : diminution du risque de cancer du sein (proportionnelle à la durée cumulée) et de l’ovaire, diabète de type 2, involution utérine plus rapide.",
    CNGOF, saisie=unique("+Moins de cancer du sein", "Moins de migraine", "Contraception fiable", "Perte de poids")))
C(Carte("allm-w-prat1", "033-03", "methodologie", "Modalités pratiques", "single", 6,
    "Allaitement : signe d’une prise du sein efficace ?",
    ["Bouche grande ouverte sur l’aréole"],
    ["Position", "Lèvres retroussées", "Succion"],
    "Bonne position",
    "Prise du sein efficace : bouche grande ouverte, lèvres retroussées, menton contre le sein, aréole largement en bouche, déglutitions audibles, pas de douleur. Tétées à la demande, 8 à 12 par 24 h au début.",
    CNGOF, saisie=unique("+Bouche grande ouverte sur l’aréole", "Mamelon sans l’aréole en bouche", "Douleur à chaque tétée", "Joues creusées")))
C(Carte("allm-w-prat2", "033-03", "seuils", "Modalités pratiques", "single", 6,
    "Nouveau-né allaité : nombre de tétées par 24 h au début ?",
    ["8 à 12"],
    ["À la demande", "Éveil", "Rythme"],
    "Fréquence",
    "Allaitement à la demande, 8 à 12 tétées par 24 heures les premières semaines, sans limiter la durée, avec surveillance de la courbe de poids, des selles et des couches mouillées.",
    CNGOF, saisie=unique("+8 à 12", "3 à 4", "20 à 25", "Une tétée par intervalle de six heures")))
C(Carte("allm-w-comp", "033-04", "complications", "Complications", "single", 6,
    "Allaitement : seins tendus, douloureux bilatéraux à J3, sans fièvre ?",
    ["Engorgement mammaire"],
    ["Montée de lait", "Bilatéral", "Tétées fréquentes"],
    "Complication précoce",
    "Complications : crevasses (mauvaise position), engorgement (bilatéral, J3-J5, tétées fréquentes), lymphangite (placard rouge, fièvre brutale, lait sans pus, poursuivre l’allaitement), abcès (collection, drainage), candidose.",
    CNGOF, saisie=unique("+Engorgement mammaire", "Abcès du sein", "Mastite infectieuse", "Cancer du sein")))
C(Carte("allm-w-medic", "033-06", "medicaments", "Médicaments et infections", "single", 6,
    "Infection maternelle contre-indiquant l’allaitement en France ?",
    ["VIH à charge virale détectable"],
    ["Transmission", "Lait", "Alternative disponible"],
    "Contre-indication",
    "Contre-indications à l’allaitement en France : VIH non contrôlé, HTLV-1, certains médicaments (chimiothérapies, iode radioactif) ; avis du CRAT pour les médicaments. Hépatite B : allaitement possible après sérovaccination du nouveau-né. VIH : allaitement formellement déconseillé si la charge virale est détectable ; possible sous conditions strictes si elle est < 50 copies/mL depuis au moins 6 mois, traitement pris tôt, suivi mensuel, 6 mois au plus (HAS-CNS-ANRS 2024).",
    CRAT, saisie=unique("+VIH à charge virale détectable", "Hépatite B", "Rhume banal de la mère allaitante", "Gastroentérite virale de la mère")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("allm-y-co1", "033-04", "complications", "Crevasses", "truefalse", 4,
    "Crevasses du mamelon : vrai ou faux ?",
    ["Vrai"],
    ["Position", "Prévention", "Tétée"],
    "Crevasses",
    "Les crevasses sont le plus souvent liées à une mauvaise position du bébé au sein : corriger la prise du sein, poursuivre l’allaitement.",
    CNGOF, saisie=vrai_faux("V Elles sont liées à une mauvaise position | Elles sont liées à un excès de lait",
                         "V L’allaitement est poursuivi | L’allaitement est arrêté",
                         "V Corriger la prise du sein les prévient | Espacer les tétées les prévient")))
C(Carte("allm-y-co2", "033-04", "complications", "Candidose du mamelon", "single", 5,
    "Allaitement : douleur en brûlure persistante, mamelon rose brillant : diagnostic ?",
    ["Candidose mammaire"],
    ["Muguet", "Levure", "Enfant"],
    "Infection",
    "Candidose du mamelon : douleur en brûlure persistante entre les tétées, mamelon rose brillant ; traiter la mère et l’enfant (muguet).",
    CNGOF, saisie=unique("+Candidose mammaire", "Engorgement mammaire", "Abcès du sein", "Maladie de Paget du mamelon")))
C(Carte("allm-y-co3", "033-04", "complications", "Mastite inflammatoire", "multi", 5,
    "Mastite inflammatoire de l’allaitement : caractéristiques ?",
    ["Fièvre élevée brutale", "Syndrome grippal", "Placard rouge unilatéral", "Poursuite des tétées"],
    ["Sein", "Brutal", "Allaitement"],
    "Lymphangite",
    "Mastite inflammatoire (lymphangite) : fièvre élevée brutale, syndrome grippal, placard rouge douloureux unilatéral ; repos, antalgiques, tétées fréquentes, poursuite de l’allaitement.",
    CNGOF, saisie=multiple("+Fièvre élevée brutale", "+Syndrome grippal", "+Placard rouge unilatéral", "+Poursuite des tétées", "Arrêt définitif de l’allaitement", "Écoulement de pus par le mamelon")))
C(Carte("allm-y-co4", "033-04", "complications", "Insuffisance de lait", "single", 5,
    "Signe objectif d’une insuffisance de lait maternel ?",
    ["Courbe de poids trop plate"],
    ["Bébé", "Courbe", "Pesée"],
    "Lactation",
    "L’insuffisance de lait se juge sur la prise de poids insuffisante de l’enfant ; tétées fréquentes et correction de la position.",
    CNGOF, saisie=unique("+Courbe de poids trop plate", "Pleurs du soir", "Seins souples", "Tétées très longues")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("allm-b-med1", "033-06", "prises-en-charge", "Médicaments et allaitement", "single", 4,
    "Médicament chez une femme qui allaite : source à consulter ?",
    ["CRAT"],
    ["RCP", "Restrictif"],
    "Référence",
    "La plupart des médicaments sont compatibles avec l’allaitement ; vérifier sur le CRAT plutôt que dans le RCP, souvent trop restrictif. VIH : allaitement classiquement déconseillé en France, discutable si charge virale indétectable ; un avis d’experts de 2024 admet l’allaitement chez une mère sous traitement avec charge virale indétectable durable, avec suivi rapproché.",
    CRAT, saisie=unique("+CRAT", "Notice du médicament", "Forum de parents", "Publicité du laboratoire")))
C(Carte("allm-b-vih1", "033-06", "prises-en-charge", "VIH et allaitement", "single", 5,
    "Mère VIH sous traitement, charge virale indétectable durable : allaitement (2024) ?",
    ["Possible avec suivi rapproché"],
    ["Avis d’experts", "Charge virale"],
    "Position",
    "Un avis d’experts de 2024 admet l’allaitement chez une mère traitée à charge virale indétectable durable, avec suivi rapproché ; sinon allaitement artificiel.",
    CNGOF, saisie=unique("+Possible avec suivi rapproché", "Interdit quel que soit le contexte", "Recommandé sans précaution", "Possible après 6 mois")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("allm-o-epi1", "033-02", "sante-publique", "Allaitement en France", "order", 3,
    "Taux d’allaitement en France : du plus élevé au plus bas ?",
    ["À la maternité", "À 3 mois", "À 6 mois"],
    ["Épidémiologie", "Durée"],
    "Allaitement",
    "En France, environ 2/3 des nouveau-nés sont allaités à la maternité, ≈ 40 % à 3 mois et ≈ 25 % à 6 mois ; l’OMS recommande un allaitement exclusif jusqu’à 6 mois.",
    SPF, saisie=ordre("À la maternité", "À 3 mois", "À 6 mois")))
C(Carte("allm-o-epi2", "033-02", "seuils", "Allaitement à la maternité", "unique", 3,
    "Part des nouveau-nés allaités à la maternité en France ?",
    ["≈ 2/3"],
    ["Naissance", "Épidémiologie"],
    "Initiation",
    "Environ 2/3 des nouveau-nés sont allaités à la maternité, ≈ 40 % à 3 mois et ≈ 25 % à 6 mois ; la durée française reste parmi les plus courtes d’Europe.",
    SPF, saisie=unique("+≈ 2/3", "≈ 1/4", "≈ 1/3", "Plus de 95 % des nouveau-nés")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("allm-i-cpl1", "033-05", "etiologies", "Complications de l’allaitement : facteurs", "multiple", 3,
    "Complications de l’allaitement : facteurs favorisants ?",
    ["Mauvaise mise au sein", "Tétées limitées en durée", "Soutien-gorge serré", "Frein de langue court"],
    ["Stase", "Engorgement"],
    "Facteurs",
    "La plupart des complications (crevasses, engorgement, mastite) viennent d’une mauvaise mise au sein ; la stase lactée provoque l’engorgement : tétées espacées ou limitées en durée, soutien-gorge serré, frein de langue court ; prévention par des tétées fréquentes à la demande.",
    CNGOF, saisie=multiple("+Mauvaise mise au sein", "+Tétées limitées en durée", "+Soutien-gorge serré", "+Frein de langue court", "Tétées fréquentes à la demande", "Peau à peau précoce")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("allm-p-pra1", "033-03", "prises-en-charge", "Bonne position d’allaitement", "multiple", 3,
    "Allaitement : signes d’une bonne prise du sein ?",
    ["Enfant face à la mère", "Menton contre le sein", "Bouche grande ouverte"],
    ["Tétée", "Position"],
    "Pratique",
    "Enfant face à la mère, ventre contre ventre, bouche grande ouverte, menton contre le sein, aréole largement prise ; mise au sein dans l’heure suivant la naissance ; éviter tétines les premières semaines.",
    CNGOF, saisie=multiple("+Enfant face à la mère", "+Menton contre le sein", "+Bouche grande ouverte", "Mamelon pincé entre les lèvres", "Tétines dès J1")))
C(Carte("allm-p-pra2", "033-03", "signes", "Allaitement efficace", "truefalse", 3,
    "Signes d’un allaitement efficace : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nourrisson", "Poids"],
    "Surveillance",
    "Au moins 5-6 couches mouillées par jour, selles régulières, reprise du poids de naissance vers 10-15 jours ; mise au sein dans l’heure suivant la naissance.",
    CNGOF, saisie=vrai_faux("V Au moins 5-6 couches mouillées | Au moins 1 couche mouillée", "V Poids de naissance repris vers 10-15 jours | Poids de naissance repris vers 2 mois", "V Mise au sein dans l’heure | Mise au sein après 24 heures")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("allm-q2-ben1", "033-01", "prises-en-charge", "Bénéfices maternels de l’allaitement", "multiple", 2,
    "Bénéfices de l’allaitement pour la mère ?",
    ["Meilleure involution utérine", "Moins de cancer du sein", "Perte de poids facilitée"],
    ["Mère", "Lait"],
    "Mère",
    "Mère : meilleure involution utérine, perte de poids facilitée, baisse du risque de cancer du sein (proportionnelle à la durée cumulée) et de l’ovaire, bénéfice relationnel. Enfant : moins d’infections digestives, ORL, respiratoires, probablement moins d’obésité. Exclusif 6 mois puis poursuivi avec la diversification (OMS).",
    SPF, saisie=multiple("+Meilleure involution utérine", "+Moins de cancer du sein", "+Perte de poids facilitée", "Contraception fiable sans condition", "Prévention de l’ostéoporose démontrée")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("allm-u2-med1", "033-06", "medicaments", "Allaitement et médicaments", "truefalse", 3,
    "Allaitement, médicaments et infections maternelles : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Lait", "Mère"],
    "Compatibilité",
    "La plupart des médicaments sont compatibles avec l’allaitement : vérifier sur le CRAT (référence pratique) plutôt que dans le RCP, souvent trop restrictif. VIH : allaitement classiquement déconseillé en France ; un avis d’experts de 2024 l’admet chez une mère sous traitement avec charge virale indétectable durable, sinon allaitement artificiel. Hépatite B : allaitement possible après sérovaccination du nouveau-né.",
    CRAT, saisie=vrai_faux("V Vérifier sur le CRAT | Le RCP est la référence la plus pratique", "V La plupart des médicaments sont compatibles | La plupart des médicaments imposent l’arrêt", "V VIH : discutable si charge virale indétectable | VIH : allaitement encouragé quel que soit le contrôle viral")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("allm-y2-epi1", "033-02", "sante-publique", "Épidémiologie de l’allaitement", "truefalse", 2,
    "Allaitement en France : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Lait", "Nourrisson"],
    "Prévalence",
    "Environ deux tiers des mères allaitent à la maternité, parmi les taux les plus bas d’Europe, et la durée française reste parmi les plus courtes. Favorisent : expérience antérieure positive, soutien, congé de maternité long. Défavorisent : séparation mère-enfant, reprise du travail, tabac.",
    SPF, saisie=vrai_faux("V Deux tiers allaitent à la maternité | Plus de 95 % allaitent à la maternité", "V Durée parmi les plus courtes d’Europe | Durée parmi les plus longues d’Europe", "V Séparation mère-enfant défavorable | Séparation mère-enfant favorable")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("allm-a3-dur1", "033-01", "prises-en-charge", "Allaitement : durée recommandée", "unique", 2,
    "OMS : allaitement exclusif recommandé jusqu’à quel âge ?",
    ["6 mois"],
    ["Sein", "Nourrisson"],
    "Durée",
    "Allaitement exclusif recommandé jusqu’à 6 mois puis poursuivi avec la diversification ; bénéfices proportionnels à la durée cumulée : moins d’infections, probablement moins d’obésité ; pour la mère moins de cancer du sein ; bénéfices relationnel et économique.",
    SPF, saisie=unique("+6 mois", "3 mois", "12 mois sans diversification", "Jusqu’à la sortie de maternité")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("allm-g3-ci1", "033-01", "prises-en-charge", "Allaitement : contre-indications", "multiple", 3,
    "Contre-indications de l’allaitement maternel en France ?",
    ["VIH maternel à charge virale détectable", "Galactosémie de l’enfant"],
    ["Allaitement", "Mère"],
    "Contre-indications",
    "Allaitement maternel : bénéfices pour l’enfant (infections, allergies, obésité) et la mère (cancer du sein et de l’ovaire, diabète, involution utérine) ; contre-indications en France : VIH maternel non contrôlé, HTLV, galactosémie congénitale de l’enfant, certains médicaments (chimiothérapie, lithium selon avis) ; hépatite B : allaitement possible après sérovaccination. VIH : allaitement formellement déconseillé si la charge virale est détectable ; possible sous conditions strictes si elle est < 50 copies/mL depuis au moins 6 mois, traitement pris tôt, suivi mensuel, 6 mois au plus (HAS-CNS-ANRS 2024).",
    CRAT, saisie=multiple("+VIH maternel à charge virale détectable", "+Galactosémie de l’enfant", "Hépatite B maternelle avec sérovaccination", "Mastite non abcédée")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("allm-m3-ben1", "033-01", "sante-publique", "Allaitement : bénéfices", "multiple", 2,
    "Bénéfices de l’allaitement maternel ?",
    ["Moins d’infections digestives", "Moindre risque de mort inattendue du nourrisson", "Moins de cancers du sein chez la mère"],
    ["Allaitement", "Lait"],
    "Bénéfices",
    "Bénéfices pour l’enfant : diminution des infections digestives, ORL et respiratoires, moindre risque de mort inattendue du nourrisson, et probablement de l’obésité ; pour la mère : réduction du risque de cancer du sein et de l’ovaire, bénéfices proportionnels à la durée cumulée ; bénéfice relationnel ; allaitement exclusif recommandé jusqu’à 6 mois puis poursuivi avec la diversification ; contre-indications en France : VIH, certains médicaments ; hépatite B : allaitement possible après sérovaccination.",
    CNGOF, saisie=multiple("+Moins d’infections digestives", "+Moindre risque de mort inattendue du nourrisson", "+Moins de cancers du sein chez la mère", "Moins d’ictère néonatal", "Prise de poids maternelle")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("allm-o3-ben1", "033-01", "sante-publique", "Allaitement : bénéfices", "match", 2,
    "Associer chaque bénéfice de l’allaitement maternel à son bénéficiaire",
    ["Appariement"],
    ["Lait", "Bénéfices"],
    "Bénéfices",
    "Bénéfices de l’allaitement maternel, proportionnels à la durée cumulée : pour l’enfant, moins d’infections digestives, ORL et respiratoires, moindre risque de mort inattendue du nourrisson, et probablement de l’obésité ; pour la mère, meilleure involution utérine, moindre risque de cancer du sein et de l’ovaire, de diabète de type 2 ; bénéfice relationnel ; exclusif jusqu’à 6 mois puis poursuivi avec la diversification ; contre-indications en France : VIH, galactosémie.",
    SPF, saisie=appariement(("Moins de gastro-entérites", "Enfant"), ("Moins de cancers du sein", "Mère"), ("Involution utérine", "Suites de couches"), ("Moins de mort inattendue", "Nourrisson"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("allm-q3-vhb1", "033-01", "sante-publique", "Allaitement : durée, hépatite B, diversification", "truefalse", 2,
    "Allaitement maternel : durée, hépatite B maternelle et diversification, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nourrisson", "Mère"],
    "Allaitement",
    "Allaitement maternel : allaitement exclusif recommandé jusqu’à 6 mois puis poursuivi avec la diversification ; bénéfices pour l’enfant (infections digestives, ORL, respiratoires) et la mère (cancer du sein, de l’ovaire, diabète), proportionnels à la durée cumulée ; mère porteuse de l’AgHBs : allaitement possible après sérovaccination du nouveau-né.",
    CNGOF, saisie=vrai_faux("V Bénéfices liés à la durée cumulée | Bénéfices indépendants de la durée", "V Possible si mère AgHBs+ après sérovaccination | Interdit si mère AgHBs+", "V Poursuite possible pendant la diversification | Arrêt nécessaire à la diversification")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("allm-s3-mas1", "033-04", "prises-en-charge", "Mastite de l’allaitement : conduite", "truefalse", 2,
    "Mastite inflammatoire de l’allaitement : conduite, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sein", "Allaitement"],
    "Conduite",
    "Complications de l’allaitement : crevasses, candidose du mamelon (douleur en brûlure persistante entre les tétées, mamelon rose brillant), engorgement, mastite inflammatoire : poursuite de l’allaitement avec drainage efficace du sein, repos, antalgiques et anti-inflammatoires ; antibiothérapie si pas d’amélioration en 24 à 48 h ; abcès à drainer.",
    CNGOF, saisie=vrai_faux("V Poursuivre l’allaitement | Arrêter l’allaitement", "V Anti-inflammatoires possibles | Anti-inflammatoires contre-indiqués", "V Antibiotique si persistance après 24-48 h | Antibiotique dès le premier jour")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("allm-ov1-exc", "033-01", "sante-publique", "Alimentation exclusive jusqu’à 6 mois", "unique", 3,
    "Alimentation exclusive recommandée par l’OMS jusqu’à 6 mois ?",
    ["Allaitement maternel"],
    ["OMS", "Colostrum"],
    "Bénéfices",
    "L’OMS recommande un allaitement maternel exclusif jusqu’à 6 mois, puis poursuivi avec la diversification ; bénéfices pour l’enfant (moins d’infections digestives, ORL et respiratoires, moins de morts inattendues du nourrisson) et pour la mère (moins de cancers du sein et de l’ovaire) ; en France, la diversification débute entre 4 et 6 mois.",
    CNGOF, saisie=unique("+Allaitement maternel", "Préparation pour nourrissons", "Lait de suite", "Lait de croissance")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-033-01", "033-03", "prises-en-charge", "Allaitement", "unique", 4,
    "Lait maternel tiré : durée de conservation au réfrigérateur à 4 °C ?",
    ["48 heures"],
    ["Flacon propre", "Pas dans la porte"],
    "Repère",
    "Le lait se garde 48 h à 4 °C, 4 h à température ambiante et 4 mois au congélateur à −18 °C.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+48 heures", "6 heures", "7 jours", "2 semaines")))
C(Carte("v70-033-02", "033-03", "medicaments", "Allaitement", "unique", 5,
    "Faut-il arrêter d’allaiter devant une mastite infectieuse simple ?",
    ["Non, vider le sein"],
    ["Antibiotique compatible", "Stase aggravante"],
    "Principe",
    "La vidange régulière du sein est le premier traitement ; un antibiotique antistaphylococcique compatible est ajouté si besoin.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+Non, vider le sein", "Oui, définitivement", "Oui, une semaine", "Non, mais bander le sein")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-033-03", "033-03", "prises-en-charge", "Allaitement", "unique", 4,
    "Engorgement mammaire : quelle mesure aide le plus ?",
    ["Tétées fréquentes"],
    ["Drainage du sein", "Froid après le bébé"],
    "Prise en charge",
    "Drainer : tétées rapprochées, expression manuelle.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+Tétées fréquentes", "Arrêt de l’allaitement", "Bandage serré", "Restriction hydrique")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-033-04", "033-03", "seuils", "Allaitement", "unique", 5,
    "Lait maternel congelé à -18 °C : durée de conservation ?",
    ["4 mois"],
    ["Congélateur", "Ne pas recongeler"],
    "Repère",
    "48 heures au réfrigérateur à 4 °C, 4 mois au congélateur.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+4 mois", "48 heures", "2 semaines", "12 mois")))
C(Carte("v70-033-05", "033-04", "signes", "Galactophorite", "unique", 6,
    "Allaitement : pus qui tache la compresse à la pression du sein : quel signe ?",
    ["Signe de Budin"],
    ["Fièvre", "Sein douloureux"],
    "Sémiologie",
    "Le lait est absorbé, le pus reste en tache jaune : galactophorite.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+Signe de Budin", "Signe de Courvoisier", "Signe de Kehr", "Signe de Chadwick")))
C(Carte("v70-033-06", "033-04", "germes", "Abcès du sein", "unique", 4,
    "Abcès du sein pendant l’allaitement : germe habituel ?",
    ["Staphylococcus aureus"],
    ["Crevasse", "Porte d’entrée cutanée"],
    "Microbiologie",
    "Le germe de la peau pénètre par les crevasses ; drainage puis antibiotique.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+Staphylococcus aureus", "Escherichia coli", "Streptococcus pneumoniae", "Candida albicans")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-033-07", "033-03", "prises-en-charge", "Allaitement", "unique", 5,
    "Lait maternel décongelé : combien de temps le garder au réfrigérateur ?",
    ["24 heures"],
    ["Ne pas recongeler", "Dater le flacon"],
    "Durée",
    "Frais, il se garde 48 heures entre 0 et 4 °C.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+24 heures", "10 minutes", "72 heures", "1 mois")))
C(Carte("v70-033-08", "033-04", "signes", "Allaitement", "unique", 7,
    "Mamelon qui blanchit puis bleuit après la tétée : quelle cause ?",
    ["Vasospasme"],
    ["Froid", "Phénomène de Raynaud"],
    "Sémiologie",
    "Chaleur locale, correction de la prise du sein, nifédipine si échec.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+Vasospasme", "Crevasse", "Mycose", "Engorgement")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-033-09", "033-01", "sante-publique", "Allaitement", "unique", 7,
    "Allaitement prolongé : quel cancer gynécologique est moins fréquent ?",
    ["Ovaire"],
    ["Ovulations suspendues", "Aussi le sein"],
    "Santé publique",
    "Protection liée à la durée.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+Ovaire", "Vulve", "Vagin", "Trompe seule")))
C(Carte("v70-033-10", "033-03", "complications", "Allaitement", "unique", 7,
    "Crevasse du mamelon : quelle cause la plus fréquente ?",
    ["Mauvaise prise du sein"],
    ["Douleur dès le début de tétée", "Position à corriger"],
    "Complication",
    "Allaitement poursuivi.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+Mauvaise prise du sein", "Lait trop gras", "Tétées de nuit", "Biberons d’eau")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-033-11", "033-05", "signes", "Allaitement", "unique", 7,
    "Sein tendu et douloureux des deux côtés à J4, 38 °C : quel diagnostic ?",
    ["Engorgement"],
    ["Tétées plus fréquentes", "Guérit en 48 heures"],
    "Sémiologie",
    "Lymphangite : placard unilatéral.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+Engorgement", "Abcès", "Cancer inflammatoire", "Galactocèle")))
C(Carte("v70-033-12", "033-06", "sante-publique", "Allaitement", "unique", 7,
    "Allaitement et alcool : que conseiller après un verre ?",
    ["Attendre 2 heures"],
    ["Passage dans le lait identique au sang", "Un verre standard"],
    "Santé publique",
    "Tirer son lait n’accélère pas l’élimination.",
    ("CRAT · Centre de référence sur les agents tératogènes, médicaments et allaitement", "https://www.lecrat.fr"), saisie=unique("+Attendre 2 heures", "Sevrer", "Tirer et donner aussitôt", "Attendre 2 jours")))
C(Carte("v71-033-01", "033-01", "seuils", "La première cuillère", "unique", 1,
    "À quel âge l’OMS conseille-t-elle d’ajouter des aliments au lait de mère ?",
    ["6 mois"],
    ["Fer alimentaire à couvrir", "Poursuite du sein jusqu’à deux ans"],
    "Âge",
    "L’OMS conseille de poursuivre le sein jusqu’à deux ans ou plus.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+6 mois", "2 mois", "9 mois", "12 mois")))
C(Carte("v71-033-02", "033-01", "sante-publique", "Un bénéfice pour la mère", "unique", 2,
    "Moins de cycles grâce aux tétées : quel organe pelvien risque moins un cancer ?",
    ["Ovaire"],
    ["Moins d’ovulations", "Effet croissant avec la durée"],
    "Organe",
    "Le sein est l’autre organe mieux protégé.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+Ovaire", "Vessie", "Col utérin", "Rectum")))
C(Carte("v71-033-03", "033-03", "etiologies", "Un angle à corriger", "unique", 6,
    "Mamelon fissuré à J4 de l’allaitement : que corriger d’abord ?",
    ["La prise du sein"],
    ["Bouche grande ouverte", "Position"],
    "Correction",
    "Lèvres retroussées, menton contre la peau, aréole largement en bouche.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+La prise du sein", "L’alimentation maternelle", "La fréquence des tétées", "La marque du savon")))
C(Carte("v71-033-04", "033-04", "maladies", "Blanc, bleu, rouge", "unique", 6,
    "Douleur du mamelon après chaque tétée, déclenchée par le froid : quel phénomène ?",
    ["Un vasospasme"],
    ["Raynaud", "Chaleur sèche"],
    "Phénomène",
    "La chaleur sèche et la correction de la prise du sein aident.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+Un vasospasme", "Une candidose", "Un canal bouché", "Un eczéma")))
C(Carte("v71-033-05", "033-03", "sante-publique", "Le bébé tient l’horaire", "unique", 6,
    "Quel rythme de tétées favorise le mieux la montée de lait ?",
    ["À la demande"],
    ["Éveil calme", "Jour et nuit"],
    "Rythme",
    "Le bébé ouvre la bouche et bouge avant de pleurer.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+À la demande", "Toutes les 4 heures", "Toutes les 6 heures", "Le jour seulement")))
C(Carte("v71-033-06", "033-03", "seuils", "Relancer la lactation", "unique", 6,
    "Baisse de lait supposée : quel nombre de tétées par jour relance la production ?",
    ["8 à 12"],
    ["Stimulation fréquente", "Premières semaines"],
    "Nombre",
    "La production s’adapte au nombre de vidanges du sein.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+8 à 12", "2 à 3", "5 à 6", "18 à 20")))
C(Carte("v71-033-07", "033-04", "maladies", "Rouge le matin, guérie après-demain", "unique", 6,
    "Quelle complication du sein allaitant guérit en deux jours sans antibiotique ?",
    ["Lymphangite"],
    ["Fièvre brutale", "Vider le sein"],
    "Complication",
    "L’allaitement continue des deux côtés.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+Lymphangite", "Galactophorite", "Abcès", "Mycose du mamelon")))
C(Carte("v71-033-08", "033-04", "maladies", "Trop de lait d’un coup", "unique", 6,
    "Montée de lait mal drainée : quelle complication touche les deux côtés ?",
    ["Engorgement mammaire"],
    ["Entre J3 et J6", "Peu de fièvre"],
    "Complication",
    "Des mises au sein fréquentes la préviennent.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+Engorgement mammaire", "Abcès du sein", "Galactophorite", "Lymphangite")))
C(Carte("v71-033-09", "033-04", "signes", "La goutte sur le coton", "unique", 6,
    "Galactophorite : quel signe au coton la distingue d’une lymphangite ?",
    ["Signe de Budin"],
    ["Taches jaunes", "Pression du mamelon"],
    "Signe",
    "Le lait est absorbé, le pus reste en surface.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+Signe de Budin", "Signe de Homans", "Signe de Chadwick", "Signe de Noble")))
C(Carte("v71-033-10", "033-05", "prises-en-charge", "Froid et tétées fréquentes", "unique", 7,
    "Quelle complication du sein se traite par drainage fréquent et compresses froides ?",
    ["Engorgement"],
    ["Bilatéral", "Peu fébrile"],
    "Complication",
    "Aucun antibiotique n’est utile.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+Engorgement", "Abcès", "Mycose", "Phlébite du bras")))
C(Carte("v71-033-11", "033-06", "seuils", "Le temps d’éliminer un verre", "unique", 7,
    "Combien de temps l’alcool d’un verre met-il à quitter le lait maternel ?",
    ["Environ 2 heures"],
    ["Taux égal au sang", "Boire après la tétée"],
    "Durée",
    "Tirer son lait n’accélère pas l’élimination.",
    ("CRAT · Centre de référence sur les agents tératogènes, médicaments et allaitement", "https://www.lecrat.fr"), saisie=unique("+Environ 2 heures", "Environ 10 minutes", "Environ 12 heures", "Environ 48 heures")))
C(Carte("v71-033-12", "033-03", "prises-en-charge", "Vider pour soulager", "unique", 4,
    "Seins tendus et douloureux au troisième jour de l’allaitement : quel premier conseil ?",
    ["Des tétées fréquentes"],
    ["Engorgement", "Chaleur avant, froid après"],
    "Conseil",
    "Une fièvre avec un placard rouge évoque une mastite.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+Des tétées fréquentes", "Un arrêt de 48 heures", "Un bandage serré", "Un antibiotique")))
C(Carte("v71-033-13", "033-03", "medicaments", "Rouge, chaud, fébrile", "unique", 5,
    "Mastite infectieuse : que faire du sein atteint pendant le traitement ?",
    ["Continuer à le vider"],
    ["Antibiotique antistaphylococcique", "Lait non dangereux"],
    "Conduite",
    "Un abcès impose un drainage.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+Continuer à le vider", "Le bander", "Le laisser au repos", "Le ponctionner")))
C(Carte("v71-033-14", "033-03", "seuils", "Une réserve au froid", "unique", 5,
    "Lait maternel au réfrigérateur à 4 °C : combien de temps le garder ?",
    ["48 heures"],
    ["Au fond, pas dans la porte", "Congelé, quatre mois"],
    "Durée",
    "Un lait réchauffé se consomme dans l’heure ou se jette.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+48 heures", "1 heure", "8 jours", "15 jours")))
C(Carte("v71-033-15", "033-04", "etiologies", "Le bébé tète le bout", "unique", 4,
    "Mamelon fissuré et douloureux chez une allaitante : quelle cause principale ?",
    ["Une mauvaise position"],
    ["Prise du sein à corriger", "Allaitement poursuivi"],
    "Cause",
    "Un muguet se cherche si la douleur persiste.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+Une mauvaise position", "Une carence en vitamine A", "Un lait trop gras", "Une allergie au bébé")))
C(Carte("v71-033-16", "033-04", "germes", "Une boule qui fluctue", "unique", 4,
    "Collection purulente du sein chez une allaitante : quel germe ?",
    ["Staphylococcus aureus"],
    ["Drainage ou ponction", "Allaitement poursuivi de l’autre côté"],
    "Germe",
    "L’échographie confirme la collection.",
    ("CNGOF · RPC Allaitement maternel : bénéfices, conduite et complications (2015)", "https://cngof.fr"), saisie=unique("+Staphylococcus aureus", "Escherichia coli", "Candida albicans", "Streptocoque B")))
