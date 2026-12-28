"""Item 137 · Douleur chez l’enfant : évaluation et traitements antalgiques."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

HAS = ("HAS · Prise en charge médicamenteuse de la douleur chez l’enfant : alternatives à la codéine (2016)", "https://www.has-sante.fr")
PED = ("Pediadol · Collège national des pédiatres universitaires, item 137 Douleur de l’enfant", "https://pediadol.org")
ANSM = ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr")

LOT = Lot(items=[137], theme={137: "ped"}, icone={137: "child"}, etiquette={137: "Douleur de l’enfant"})
C = LOT.cartes.append

C(Carte("dlre-types", "137-01", "mecanismes", "Définition et types de douleur", "match", 2,
    "Associez chaque type de douleur de l’enfant à son exemple.",
    ["Neuropathique → brûlures après lésion nerveuse"],
    ["Mécanisme", "Soins"],
    "Types",
    "La douleur de l’enfant répond à la même définition que chez l’adulte (expérience sensorielle et émotionnelle désagréable), y compris chez le nouveau-né et le prématuré, qui ressentent la douleur. Types : nociceptive (lésion tissulaire : fracture, otite), neuropathique (lésion du système nerveux : brûlures, décharges), nociplastique ou dysfonctionnelle (céphalées de tension, douleurs abdominales fonctionnelles), douleurs liées aux soins, aiguës ou chroniques (> 3 mois). Une douleur non traitée laisse une mémoire et majore les douleurs ultérieures.",
    PED, saisie=appariement(("Nociceptive", "Fracture de l’avant-bras"), ("Neuropathique", "Brûlures après lésion nerveuse"), ("Nociplastique", "Douleurs abdominales fonctionnelles"), ("Liée aux soins", "Ponction veineuse"))))
C(Carte("dlre-reperer", "137-02", "signes", "Manifestations douloureuses chez l’enfant", "multi", 1,
    "Manifestations de douleur chez le nourrisson ?",
    ["Cris, grimace, agitation ou atonie"],
    ["Faciès", "Prolongée"],
    "Repérage",
    "Douleur aiguë : cris, pleurs, grimace (froncement des sourcils, yeux serrés, sillon nasogénien creusé, bouche ouverte), agitation, posture antalgique, tachycardie. Douleur prolongée : atonie psychomotrice (enfant immobile, triste, peu réactif, « trop sage »), retrait, troubles du sommeil et de l’alimentation : un calme apparent ne signifie pas absence de douleur. Chez le grand enfant : plainte verbale, limitation des mouvements, protection de la zone douloureuse.",
    PED, saisie=multiple("+Froncement des sourcils", "+Cris inconsolables", "Sommeil calme prolongé", "+Refus de s’alimenter", "Un enfant calme n’a pas mal", "Sourire social conservé")))
C(Carte("dlre-evaluation", "137-03", "scores", "Évaluation de la douleur", "match", 2,
    "Associez chaque situation à l’outil d’évaluation adapté.",
    ["Enfant de 2 ans aux urgences → EVENDOL"],
    ["Autoévaluation", "Hétéroévaluation"],
    "Évaluation",
    "Autoévaluation dès qu’elle est possible : échelle des visages (FPS-R) dès 4 ans, échelle visuelle analogique verticale dès 6 ans, échelle numérique dès 8 ans. Hétéroévaluation avant 4 ans ou chez l’enfant non communicant : EVENDOL (0 à 7 ans, urgences, seuil de traitement 4/15), FLACC (douleur des soins et postopératoire), DAN (douleur aiguë du nouveau-né), EDIN (douleur prolongée du nouveau-né), GED-DI ou San Salvadour (enfant polyhandicapé). Seuil de traitement en autoévaluation : ≥ 3/10. Toujours réévaluer après traitement.",
    PED, saisie=appariement(("Enfant de 2 ans aux urgences", "EVENDOL"), ("Enfant de 7 ans communicant", "Échelle visuelle analogique"), ("Enfant de 5 ans communicant", "Échelle des visages"), ("Nouveau-né lors d’un soin", "Échelle DAN"))))
C(Carte("dlre-paliers", "137-04", "medicaments", "Antalgiques et paliers OMS", "sort", 2,
    "Antalgique de palier 1 ou de palier 2-3 chez l’enfant ?",
    ["Tramadol : palier 2"],
    ["Classification OMS", "Âge"],
    "Paliers",
    "Palier 1 : paracétamol (15 mg/kg toutes les 6 h, 60 mg/kg/j), ibuprofène (dès 3 mois, 10 mg/kg toutes les 8 h). Palier 2 : tramadol (dès 3 ans), nalbuphine (injectable). Palier 3 : morphine orale (0,2 mg/kg toutes les 4 h) ou titration intraveineuse en cas de douleur intense. La codéine est contre-indiquée avant 12 ans (ANSM 2013 : décès chez des métaboliseurs ultrarapides) et après amygdalectomie avant 18 ans. MEOPA pour les douleurs aiguës brèves.",
    HAS, saisie=tri("Palier 1", "Palier 2 ou 3", a=["Paracétamol", "Ibuprofène"], b=["Tramadol", "Nalbuphine", "Morphine orale"])))
C(Carte("dlre-codeine-ancien", "137-04", "medicaments", "Antalgiques et paliers OMS", "sort", 3,
    "Pratique ancienne ou actuelle chez l’enfant ?",
    ["Codéine avant 12 ans : ancienne"],
    ["ANSM 2013", "HAS 2016"],
    "Ancien ou actuel",
    "Avant 2013, la codéine était l’antalgique de palier 2 de référence chez l’enfant dès 1 an. Depuis 2013 (ANSM, EMA), elle est contre-indiquée avant 12 ans, après amygdalectomie ou adénoïdectomie avant 18 ans, et chez la femme allaitante, en raison de décès par dépression respiratoire chez des métaboliseurs CYP2D6 ultrarapides. La HAS (2016) recommande en alternative l’ibuprofène, le tramadol (dès 3 ans) ou la morphine orale selon l’intensité.",
    ANSM, saisie=tri("Ancienne", "Actuelle", a=["Codéine dès 1 an", "Codéine après amygdalectomie"], b=["Tramadol dès 3 ans", "Morphine orale si douleur intense", "Ibuprofène dès 3 mois"])))
C(Carte("dlre-modalites", "137-05", "prises-en-charge", "Modalités de prise en charge", "multi", 1,
    "Principes de prise en charge de la douleur de l’enfant ?",
    ["Évaluer, traiter à horaires fixes, réévaluer"],
    ["Éviter les piqûres", "Non médicamenteux"],
    "Prise en charge",
    "Évaluer systématiquement avec un outil adapté à l’âge, traiter selon l’intensité, en privilégiant la voie orale (jamais intramusculaire), administrer les antalgiques à horaires fixes et non « à la demande » pour une douleur prévisible, associer les moyens non médicamenteux (présence des parents, distraction, hypnose, installation confortable, immobilisation d’une fracture), traiter la cause, réévaluer l’efficacité et les effets indésirables, impliquer les parents.",
    PED, saisie=multiple("+Antalgiques à horaires fixes", "Voie intramusculaire privilégiée", "+Réévaluation après traitement", "+Présence des parents", "Injection intramusculaire", "Attendre le diagnostic pour soulager")))
C(Carte("dlre-soins", "137-06", "prises-en-charge", "Prévention des douleurs liées aux soins", "multi", 1,
    "Moyens de prévenir la douleur d’un soin chez l’enfant ?",
    ["MEOPA, crème anesthésiante, solution sucrée"],
    ["Âge", "Méthodes non médicamenteuses"],
    "Soins",
    "Prévention : anticiper et regrouper les soins, crème anesthésiante lidocaïne-prilocaïne appliquée 60 à 90 minutes avant une ponction, MEOPA (mélange équimolaire oxygène-protoxyde d’azote) pour les soins brefs (sutures, ponctions lombaires), solution sucrée (saccharose ou glucose 30 %) avec succion non nutritive chez le nouveau-né et le nourrisson de moins de 4 mois, allaitement pendant le soin, peau à peau, distraction, hypnose, présence des parents, contention douce plutôt que force.",
    PED, saisie=multiple("+Crème lidocaïne-prilocaïne avant ponction", "+MEOPA", "Solution salée chez le nouveau-né", "+Distraction", "Contention forcée sans explication", "Éloigner les parents")))

# --- variantes 2026-12 ---
C(Carte("dlre-w-pec", "137-05", "medicaments", "Prise en charge de la douleur de l’enfant", "single", 6,
    "Enfant de {4-11} ans, douleur modérée après amygdalectomie : opioïde contre-indiqué ?",
    ["Codéine"],
    ["Métaboliseurs ultrarapides", "ANSM 2013", "Avant 12 ans"],
    "Antalgique de palier 2",
    "La codéine est contre-indiquée avant 12 ans et après amygdalectomie (décès par métaboliseurs ultrarapides). Alternatives : paracétamol, ibuprofène, tramadol dès 3 ans, morphine orale.",
    ANSM, saisie=unique("+Codéine", "Paracétamol", "Ibuprofène", "Morphine orale à dose adaptée au poids de l’enfant")))
C(Carte("dlre-w-soin", "137-06", "prises-en-charge", "Prévenir les douleurs liées au soin", "single", 6,
    "Nouveau-né, prise de sang au talon : moyen antalgique non médicamenteux ?",
    ["Solution sucrée orale"],
    ["Saccharose", "Succion", "2 minutes avant"],
    "Goût sucré",
    "Nouveau-né et nourrisson < 4 mois : solution sucrée (saccharose 24 % ou glucose 30 %) 2 min avant le geste, succion non nutritive, peau à peau, allaitement. Plus grand : MEOPA, crème EMLA, distraction.",
    PED, saisie=unique("+Solution sucrée orale", "Morphine intraveineuse", "Codéine", "Anesthésie générale courte au masque facial")))
C(Carte("dlre-w-rep", "137-02", "signes", "Repérer la douleur de l’enfant", "single", 6,
    "Enfant immobile, prostré, ne joue plus : sémiologie évoquée ?",
    ["Atonie psychomotrice"],
    ["Douleur prolongée", "Repli", "Silence"],
    "Retrait du jeu",
    "Douleur aiguë : pleurs, cris, agitation, protection de la zone. Douleur prolongée : atonie psychomotrice (immobilité, désintérêt, repli), souvent méconnue car l’enfant paraît calme.",
    PED, saisie=unique("+Atonie psychomotrice", "Sommeil réparateur", "Bon développement", "Opposition")))
C(Carte("dlre-w-eval", "137-03", "signes", "Évaluer la douleur de l’enfant", "single", 6,
    "Enfant de {6-10} ans : outil d’autoévaluation de la douleur adapté ?",
    ["Échelle des visages (FPS-R)"],
    ["Six dessins", "Après 4 ans", "Autoévaluation"],
    "Images",
    "Autoévaluation dès 4-6 ans : échelle des visages FPS-R, puis EVA et échelle numérique vers 8-10 ans. Hétéroévaluation avant 4 ans ou si impossible : EVENDOL, FLACC, EDIN chez le nouveau-né.",
    PED, saisie=unique("+Échelle des visages (FPS-R)", "Score de Glasgow pédiatrique", "Score d’Apgar", "Échelle EDIN réservée au nouveau-né prématuré")))
C(Carte("dlre-w-def", "137-01", "mecanismes", "Types de douleurs de l’enfant", "single", 6,
    "Douleur en décharges électriques, brûlures, fourmillements : mécanisme ?",
    ["Neuropathique"],
    ["Lésion nerveuse", "DN4", "Allodynie"],
    "Système nerveux",
    "Types de douleur : nociceptive (lésion tissulaire), neuropathique (lésion du système nerveux : brûlures, décharges, paresthésies, allodynie), nociplastique, psychogène. Le nouveau-né ressent la douleur.",
    PED, saisie=unique("+Neuropathique", "Nociceptive", "Inflammatoire", "Psychogène")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("dlre-h-eva1", "137-03", "scores", "EVENDOL : seuil", "single", 5,
    "EVENDOL : seuil de traitement antalgique ?",
    ["4/15"],
    ["Urgences", "Hétéroévaluation"],
    "Seuil",
    "Hétéroévaluation : EVENDOL (0-7 ans, seuil de traitement 4/15), FLACC (post-opératoire). Autoévaluation : échelle des visages dès 4 ans, échelle numérique vers 8-10 ans (seuil 3/10).",
    PED, saisie=unique("+4/15", "7/15", "10/15", "1/15")))
C(Carte("dlre-h-pec1", "137-05", "medicaments", "Douleur de l’enfant : horaires fixes", "truefalse", 5,
    "Soulager la douleur d’un enfant : vrai ou faux ?",
    ["Horaires fixes si douleur prévisible"],
    ["MEOPA", "Codéine"],
    "Principes",
    "Évaluer systématiquement avec un outil adapté à l’âge, traiter à horaires fixes et non « à la demande » pour une douleur prévisible, réévaluer ; moyens non médicamenteux, MEOPA et anesthésiques locaux pour les soins ; codéine contre-indiquée avant 12 ans et après amygdalectomie.",
    ANSM, saisie=vrai_faux("V Le MEOPA aide pour les soins douloureux | Le MEOPA est réservé à l’adulte",
                          "V La codéine est contre-indiquée avant 12 ans | La codéine est recommandée avant 12 ans",
                          "F Les antalgiques se donnent à la demande après chirurgie | Les antalgiques se donnent à horaires fixes après chirurgie")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("dlre-g-soi1", "137-06", "medicaments", "MEOPA : définition", "single", 4,
    "MEOPA : composition ?",
    ["Oxygène et protoxyde d’azote 50/50"],
    ["Inhalation", "Soin"],
    "Prévention",
    "Prévention des douleurs liées aux soins : MEOPA (mélange équimolaire oxygène-protoxyde d’azote), crème anesthésiante (lidocaïne-prilocaïne), solution sucrée orale et succion chez le nouveau-né, distraction, présence des parents, contention douce plutôt que force.",
    HAS, saisie=unique("+Oxygène et protoxyde d’azote 50/50", "Oxygène et azote en proportion 80/20", "Protoxyde d’azote pur", "Hélium et oxygène en proportion 70/30")))
C(Carte("dlre-g-rep1", "137-02", "signes", "Atonie psychomotrice", "truefalse", 5,
    "Repérer la douleur d’un enfant : vrai ou faux ?",
    ["Calme apparent possible malgré la douleur"],
    ["Prostration", "Jeu"],
    "Repérage",
    "Douleur aiguë : cris, pleurs, grimace, agitation. Douleur prolongée : atonie psychomotrice (enfant immobile, prostré, qui ne joue plus), souvent méconnue car l’enfant paraît calme. Utiliser une échelle adaptée à l’âge.",
    PED, saisie=vrai_faux("V Un enfant prostré peut avoir mal | Un enfant prostré n’a pas mal",
                          "V L’enfant qui ne joue plus peut souffrir | L’enfant qui ne joue plus est seulement fatigué",
                          "F L’atonie s’observe surtout dans la douleur aiguë brève | L’atonie s’observe surtout dans la douleur prolongée")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("dlre-d-ped1", "137-04", "prises-en-charge", "Paracétamol de l’enfant", "single", 4,
    "Paracétamol chez l’enfant : posologie ?",
    ["15 mg/kg, 4 prises par jour"],
    ["60 mg/kg/j", "Poids"],
    "Dose",
    "Antalgiques de l’enfant : palier 1 paracétamol 15 mg/kg toutes les 6 h, ibuprofène ; codéine contre-indiquée avant 12 ans (décès par dépression respiratoire chez des métaboliseurs CYP2D6 ultrarapides) : on recommande en alternative l’ibuprofène ou le tramadol ; palier 3 morphine orale 0,2 mg/kg toutes les 4 h ; MEOPA pour les douleurs aiguës brèves liées aux soins.",
    ANSM, saisie=unique("+15 mg/kg, 4 prises par jour", "50 mg/kg, 2 prises par jour", "1 g, 6 prises par jour", "5 mg/kg, 1 prise par jour")))
C(Carte("dlre-d-ped2", "137-04", "prises-en-charge", "Codéine chez l’enfant", "single", 5,
    "Codéine contre-indiquée avant 12 ans : raison ?",
    ["Métaboliseurs CYP2D6 ultrarapides"],
    ["Dépression respiratoire", "Génétique"],
    "Pharmacogénétique",
    "Chez les métaboliseurs CYP2D6 ultrarapides, la codéine est convertie massivement en morphine : décès par dépression respiratoire rapportés.",
    ANSM, saisie=unique("+Métaboliseurs CYP2D6 ultrarapides", "Toxicité hépatique dose-dépendante", "Risque de syndrome de Reye", "Allergie croisée avec le paracétamol")))
C(Carte("dlre-d-ped3", "137-04", "prises-en-charge", "Morphine orale de l’enfant", "single", 6,
    "Morphine orale à libération immédiate chez l’enfant : dose initiale ?",
    ["0,2 mg/kg, 6 prises par jour"],
    ["Palier 3", "Titration"],
    "Dose",
    "Morphine orale : 0,2 mg/kg toutes les 4 h, puis titration selon la douleur et la tolérance.",
    ANSM, saisie=unique("+0,2 mg/kg, 6 prises par jour", "2 mg/kg, 6 prises par jour", "0,02 mg/kg, 1 prise par jour", "1 mg/kg, 2 prises par jour")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("dlre-b-def1", "137-01", "signes", "Douleur du nouveau-né", "truefalse", 4,
    "Douleur de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["IASP", "Mémoire"],
    "Définition",
    "La douleur de l’enfant répond à la même définition que chez l’adulte (expérience sensorielle et émotionnelle désagréable). Le nouveau-né ressent la douleur ; une douleur non traitée laisse une mémoire et majore les douleurs ultérieures.",
    PED, saisie=vrai_faux("V Le nouveau-né ressent la douleur | Le nouveau-né ne ressent pas encore la douleur", "V Une douleur non traitée majore les douleurs ultérieures | Une douleur non traitée est sans conséquence ultérieure", "V La définition est la même que chez l’adulte | La définition diffère de celle de l’adulte", "V C’est une expérience sensorielle et émotionnelle | C’est une expérience seulement sensorielle")))
C(Carte("dlre-b-def2", "137-01", "complications", "Mémoire de la douleur", "single", 5,
    "Douleur non traitée chez l’enfant : conséquence ultérieure ?",
    ["Douleurs ultérieures majorées"],
    ["Mémoire", "Sensibilisation"],
    "Conséquence",
    "Une douleur non traitée laisse une mémoire : sensibilisation, anxiété anticipatoire et majoration des douleurs lors des soins ultérieurs.",
    PED, saisie=unique("+Douleurs ultérieures majorées", "Meilleure tolérance aux soins ultérieurs", "Oubli complet en quelques jours", "Douleur rapidement oubliée")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("dlre-q2-ech1", "137-03", "scores", "Échelles de douleur de l’enfant", "match", 2,
    "Âge de l’enfant et échelle de douleur : appariez.",
    ["Appariement"],
    ["Enfant", "Outil"],
    "Évaluation",
    "Autoévaluation dès 4-6 ans : échelle des visages (FPS-R), EVA ; échelle numérique vers 8-10 ans. Hétéroévaluation avant 4 ans : EVENDOL (0-7 ans), DAN pour la douleur aiguë du nouveau-né. Seuil de traitement 3/10 ; réévaluer après traitement.",
    PED, saisie=appariement(("Nouveau-né", "DAN"), ("3 ans", "EVENDOL"), ("6 ans", "Échelle des visages"), ("12 ans", "Échelle numérique"))))

# --- couverture 2026-12 (vague 26) ---
C(Carte("dlre-r2-nn1", "137-06", "prises-en-charge", "Douleur des soins chez le nourrisson", "multiple", 2,
    "Nourrisson : moyens non médicamenteux contre la douleur d’un soin ?",
    ["Succion non nutritive", "Solution sucrée", "Allaitement pendant le soin", "Regroupement des soins"],
    ["Bébé", "Geste"],
    "Prévention",
    "Prévention des douleurs liées aux soins : solution sucrée avec succion non nutritive (nouveau-né et nourrisson de moins de 4 mois), allaitement pendant le soin, peau à peau, regrouper les soins, contention douce plutôt que force, distraction, crème anesthésiante (lidocaïne-prilocaïne), MEOPA chez l’enfant plus grand.",
    PED, saisie=multiple("+Succion non nutritive", "+Solution sucrée", "+Allaitement pendant le soin", "+Regroupement des soins", "Contention ferme par deux adultes", "Morphine orale préventive")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("dlre-u2-pal1", "137-04", "medicaments", "Antalgiques de l’enfant", "truefalse", 3,
    "Antalgiques chez l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Palier"],
    "Pédiatrie",
    "Palier 1 : paracétamol 15 mg/kg toutes les 6 h, ibuprofène 10 mg/kg toutes les 8 h. Codéine contre-indiquée avant 12 ans et après amygdalectomie (ANSM 2013 : décès par dépression respiratoire chez des métaboliseurs ultrarapides) ; l’ANSM recommande en alternative l’ibuprofène, le tramadol après 3 ans, ou la morphine orale puis titration selon la douleur. MEOPA pour les douleurs aiguës brèves liées aux soins.",
    ANSM, saisie=vrai_faux("V Codéine contre-indiquée avant 12 ans | Codéine en palier 2 dès 1 an", "V Ibuprofène 10 mg/kg par prise, 3 fois par jour | Ibuprofène 30 mg/kg par prise, 3 fois par jour", "V MEOPA pour les soins brefs | MEOPA pour la douleur chronique")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("dlre-b3-seuil1", "137-03", "seuils", "Échelle visuelle analogique de l’enfant : seuil", "unique", 2,
    "Enfant en autoévaluation (EVA) : seuil de traitement antalgique ?",
    ["3/10"],
    ["Douleur", "Enfant"],
    "Seuil",
    "Évaluation de la douleur de l’enfant : autoévaluation dès qu’elle est possible (échelle des visages dès 4 ans, EVA dès 6 ans ; seuil de traitement 3/10), hétéroévaluation sinon (EVENDOL de 0 à 7 ans, seuil 4/15 ; FLACC post-opératoire) ; douleur des soins ; toujours réévaluer après traitement.",
    PED, saisie=unique("+3/10", "1/10", "5/10", "7/10")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("dlre-c3-codeine1", "137-05", "medicaments", "Codéine chez l’enfant", "unique", 2,
    "Codéine chez l’enfant : raison de la contre-indication après amygdalectomie ?",
    ["Décès chez les métaboliseurs ultrarapides"],
    ["Enfant", "Opioïde"],
    "Codéine",
    "Douleur de l’enfant : évaluer systématiquement avec un outil adapté à l’âge, traiter à horaires fixes si douleur prévisible, en privilégiant la voie orale, associer les moyens non médicamenteux (installation confortable, distraction) et anesthésiques locaux pour les soins ; codéine contre-indiquée avant 12 ans et après amygdalectomie (décès par métaboliseurs ultrarapides du CYP2D6).",
    ANSM, saisie=unique("+Décès chez les métaboliseurs ultrarapides", "Inefficacité", "Allergie fréquente", "Hépatotoxicité aiguë grave chez le petit enfant")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("dlre-d3-nn1", "137-06", "prises-en-charge", "Nouveau-né : antalgie du soin", "multiple", 1,
    "Nouveau-né, prélèvement au talon : moyens antalgiques ?",
    ["Solution sucrée orale", "Succion non nutritive", "Allaitement pendant le soin"],
    ["Nouveau-né", "Antalgie"],
    "Moyens",
    "Prévention de la douleur des soins chez l’enfant : moyens non médicamenteux (solution sucrée orale de saccharose 24 % 2 min avant le geste chez le nourrisson de moins de 4 mois, succion non nutritive, peau à peau, allaitement pendant le soin, présence des parents, distraction, contention douce plutôt que force) et médicamenteux (crème anesthésiante EMLA, MEOPA).",
    PED, saisie=multiple("+Solution sucrée orale", "+Succion non nutritive", "+Allaitement pendant le soin", "Paracétamol IV avant le geste", "Morphine IV")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("dlre-e3-man1", "137-02", "signes", "Douleur de l’enfant : expression", "multiple", 2,
    "Douleur de l’enfant : manifestations ?",
    ["Atonie psychomotrice", "Position antalgique", "Grimace"],
    ["Enfant", "Douleur"],
    "Manifestations",
    "Manifestations douloureuses chez l’enfant : douleur aiguë : cris, pleurs, grimace, agitation, position antalgique ; douleur prolongée : atonie psychomotrice (enfant immobile, prostré, ne joue plus, peu expressif), calme apparent trompeur ; échelles : EVENDOL (0-7 ans), FLACC, EVA dès 6 ans ; croire l’enfant.",
    PED, saisie=multiple("+Atonie psychomotrice", "+Position antalgique", "+Grimace", "Enfant qui joue normalement", "Rire spontané")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("dlre-h3-pec1", "137-05", "prises-en-charge", "Douleur de l’enfant : principes", "multiple", 2,
    "Douleur de l’enfant : principes de prise en charge ?",
    ["Outil d’évaluation adapté à l’âge", "Privilégier la voie orale", "Anesthésiques locaux pour les soins"],
    ["Enfant", "Douleur"],
    "Principes",
    "Douleur de l’enfant : évaluer systématiquement avec un outil adapté à l’âge ; traiter selon l’intensité en privilégiant la voie orale ; associer les moyens non médicamenteux (installation confortable, distraction, immobilisation d’une fracture) ; anesthésiques locaux pour les soins ; codéine contre-indiquée avant 12 ans (décès par métaboliseurs ultrarapides du CYP2D6).",
    HAS, saisie=multiple("+Outil d’évaluation adapté à l’âge", "+Privilégier la voie orale", "+Anesthésiques locaux pour les soins", "Codéine dès 2 ans", "Injections intramusculaires répétées")))
C(Carte("dlre-h3-ech1", "137-03", "scores", "Douleur de l’enfant : échelles", "match", 2,
    "Associer chaque échelle de douleur pédiatrique à son usage",
    ["Appariement"],
    ["Enfant", "Pédiatrie"],
    "Échelles",
    "Autoévaluation dès qu’elle est possible : EVA verticale dès 6 ans (seuil de traitement 3/10), échelle des visages (FPS-R) dès 4 ans ; hétéroévaluation sinon : EVENDOL (seuil de traitement 4/15), FLACC post-opératoire, DAN pour la douleur des soins chez le nouveau-né ; toujours réévaluer après traitement.",
    HAS, saisie=appariement(("EVA verticale", "Autoévaluation dès 6 ans"), ("EVENDOL", "Hétéroévaluation, seuil 4/15"), ("FLACC", "Douleur post-opératoire"), ("Échelle des visages", "Autoévaluation dès 4 ans"))))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-137-01", "137-02", "scores", "Douleur de l’enfant", "unique", 5,
    "Échelle EVENDOL : jusqu’à quel âge l’utiliser ?",
    ["7 ans"],
    ["Urgences pédiatriques", "Hétéroévaluation"],
    "Repère",
    "De la naissance à 7 ans, seuil de traitement à 4/15.",
    ("Pediadol · Collège national des pédiatres universitaires, item 137 Douleur de l’enfant", "https://pediadol.org"), saisie=unique("+7 ans", "1 mois", "12 ans", "18 ans")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-137-02", "137-05", "medicaments", "Douleur de l’enfant", "unique", 7,
    "Fracture déplacée sans perfusion : quel opioïde intranasal chez l’enfant ?",
    ["Fentanyl"],
    ["Effet en 5 à 10 minutes", "Atomiseur"],
    "Traitement",
    "Le sufentanil est l’autre option intranasale.",
    ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+Fentanyl", "Codéine", "Naloxone", "Kétorolac")))
C(Carte("v70-137-03", "137-06", "medicaments", "Douleur des soins", "unique", 7,
    "MEOPA : quelle durée maximale en une séance ?",
    ["60 minutes"],
    ["Attendre 3 minutes avant le geste", "Inhalation"],
    "Repère",
    "Au-delà de quinze jours de suite, surveiller la vitamine B12.",
    ("Pediadol · Collège national des pédiatres universitaires, item 137 Douleur de l’enfant", "https://pediadol.org"), saisie=unique("+60 minutes", "5 minutes", "15 secondes", "24 heures")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-137-04", "137-02", "signes", "Douleur de l’enfant", "unique", 7,
    "Échelle FLACC : quel âge ?",
    ["2 mois à 7 ans"],
    ["Visage, jambes, activité, cris, consolabilité", "Hétéroévaluation"],
    "Repère",
    "Aussi pour enfant handicapé.",
    ("Pediadol · Collège national des pédiatres universitaires, item 137 Douleur de l’enfant", "https://pediadol.org"), saisie=unique("+2 mois à 7 ans", "Adulte seul", "Plus de 65 ans", "12 à 18 ans")))
C(Carte("v70-137-05", "137-02", "signes", "Douleur de l’enfant", "unique", 7,
    "Dès quel âge un enfant s’autoévalue-t-il avec des visages ?",
    ["4 ans"],
    ["Échelle des visages FPS-R", "Compréhension nécessaire"],
    "Repère",
    "EVA à partir de 6 ans.",
    ("Pediadol · Collège national des pédiatres universitaires, item 137 Douleur de l’enfant", "https://pediadol.org"), saisie=unique("+4 ans", "2 ans", "1 an", "12 ans")))
C(Carte("v70-137-06", "137-02", "signes", "Douleur de l’enfant", "unique", 7,
    "Membre douloureux : quel comportement un petit enfant adopte-t-il au contact ?",
    ["Protection de la zone"],
    ["Ne laisse pas toucher", "Position inhabituelle"],
    "Sémiologie",
    "Signe direct de la douleur.",
    ("Pediadol · Collège national des pédiatres universitaires, item 137 Douleur de l’enfant", "https://pediadol.org"), saisie=unique("+Protection de la zone", "Sourire", "Endormissement", "Regard fuyant")))
C(Carte("v71-137-01", "137-04", "medicaments", "Ibuprofène de l’enfant", "unique", 5,
    "Ibuprofène de l’enfant : quelle dose quotidienne ?",
    ["20 à 30 mg/kg"],
    ["Trois ou quatre prises", "Hydratation"],
    "Dose",
    "20 à 30 mg/kg par jour en 3 ou 4 prises, dès 3 mois. À éviter en cas de varicelle, de déshydratation ou d’infection sévère.",
    ("Base publique des médicaments, 2024", "https://base-donnees-publique.medicaments.gouv.fr/"), saisie=unique("+20 à 30 mg/kg", "2 à 3 mg/kg", "60 mg/kg", "100 mg/kg")))
C(Carte("v71-137-02", "137-05", "medicaments", "Codéine et enfant", "unique", 7,
    "Métaboliseurs ultrarapides du CYP2D6 : quel antalgique a tué des enfants ?",
    ["Codéine"],
    ["Transformée en morphine", "Amygdalectomie"],
    "Antalgique",
    "Elle est contre-indiquée avant 12 ans et après une amygdalectomie jusqu’à 18 ans.",
    ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+Codéine", "Paracétamol", "Ibuprofène", "Nalbuphine")))
C(Carte("v71-137-03", "137-05", "medicaments", "Codéine et enfant", "unique", 7,
    "Codéine transformée trop vite en morphine : quel accident chez l’enfant ?",
    ["Dépression respiratoire mortelle"],
    ["CYP2D6", "Amygdales"],
    "Accident",
    "Des enfants apnéiques sont morts la nuit suivant l’opération. D’où l’interdiction avant 12 ans.",
    ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+Dépression respiratoire mortelle", "Convulsion fébrile", "Hépatite fulminante", "Occlusion")))
C(Carte("v71-137-04", "137-05", "medicaments", "Voie nasale", "unique", 7,
    "Avant-bras déformé, enfant qui hurle, pas de voie veineuse : quel antalgique dans le nez ?",
    ["Fentanyl"],
    ["1,5 µg/kg", "Action en 5 minutes"],
    "Antalgique",
    "Il agit en quelques minutes et laisse le temps de poser la perfusion sous MEOPA.",
    ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+Fentanyl", "Paracétamol", "Ibuprofène", "Lidocaïne")))
C(Carte("v71-137-05", "137-05", "mecanismes", "Codéine et enfant", "unique", 7,
    "Chez quels enfants la codéine peut-elle tuer après une amygdalectomie ?",
    ["Métaboliseurs ultrarapides"],
    ["CYP2D6", "Interdite avant 12 ans"],
    "Enfants",
    "Leur foie en fait de la morphine trop vite. Le tramadol passe par la même enzyme.",
    ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+Métaboliseurs ultrarapides", "Métaboliseurs lents", "Asthmatiques", "Obèses")))
C(Carte("v71-137-06", "137-05", "complications", "Trop de morphine", "unique", 4,
    "Quel accident mortel menace un enfant qui reçoit de la codéine ?",
    ["Dépression respiratoire"],
    ["Transformation en morphine", "Naloxone"],
    "Accident",
    "Somnolence et pupilles serrées précèdent l’arrêt de la respiration.",
    ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+Dépression respiratoire", "Hépatite", "Hémorragie digestive", "Rhabdomyolyse")))
C(Carte("v71-137-07", "137-04", "medicaments", "Codéine et enfant", "unique", 5,
    "Sous quel âge la codéine est-elle interdite ?",
    ["12 ans"],
    ["Métaboliseurs ultrarapides", "Dépression respiratoire"],
    "Âge",
    "Interdite aussi après amygdalectomie jusqu’à 18 ans et pendant l’allaitement.",
    ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+12 ans", "3 ans", "6 ans", "25 ans")))
C(Carte("v71-137-08", "137-04", "medicaments", "Sirop de morphine", "unique", 7,
    "Combien de morphine par prise chez un enfant de 5 ans très douloureux ?",
    ["0,2 mg/kg"],
    ["Toutes les quatre heures", "Libération immédiate"],
    "Dose",
    "Chez le nourrisson de moins d’un an, on réduit de moitié.",
    ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+0,2 mg/kg", "0,002 mg/kg", "2 mg/kg", "5 mg/kg")))
C(Carte("v71-137-09", "137-04", "medicaments", "Paracétamol au kilo", "unique", 2,
    "Quelle dose de paracétamol par prise chez l’enfant ?",
    ["15 mg/kg"],
    ["Quatre fois par jour", "60 par 24 heures"],
    "Dose",
    "La pipette graduée en poids évite les calculs.",
    ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+15 mg/kg", "1,5 mg/kg", "50 mg/kg", "100 mg/kg")))
C(Carte("v71-137-10", "137-04", "medicaments", "Ibuprofène au kilo", "unique", 5,
    "Quelle maladie fait éviter l’ibuprofène chez l’enfant ?",
    ["Varicelle"],
    ["Infection des tissus mous", "20 à 30 mg/kg par jour"],
    "Maladie",
    "Déshydratation et insuffisance rénale l’interdisent aussi.",
    ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+Varicelle", "Eczéma", "Otite séreuse", "Migraine")))
C(Carte("v71-137-11", "137-04", "mecanismes", "Trop vite en morphine", "unique", 4,
    "Quelle particularité génétique transforme trop de codéine en morphine ?",
    ["Métaboliseurs CYP2D6 ultrarapides"],
    ["Morphine en excès", "Dépression respiratoire"],
    "Mécanisme",
    "Environ 1 à 10 % des sujets européens sont concernés.",
    ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+Métaboliseurs CYP2D6 ultrarapides", "Allergie croisée à la pénicilline", "Accumulation par immaturité rénale", "Hypoglycémie sévère")))
C(Carte("v71-137-12", "137-04", "medicaments", "Le flacon à pipette", "unique", 3,
    "Anti-inflammatoire de l’enfant : quelle posologie journalière d’ibuprofène ?",
    ["20 à 30 mg/kg"],
    ["Trois à quatre prises", "Durée courte"],
    "Posologie",
    "On l’évite avant 3 mois et en cas de varicelle.",
    ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+20 à 30 mg/kg", "2 à 3 mg/kg", "60 à 90 mg/kg", "100 à 150 mg/kg")))
C(Carte("v71-137-13", "137-04", "complications", "Des vésicules et de la fièvre", "unique", 2,
    "AINS et risque de fasciite : dans quelle maladie éruptive les éviter ?",
    ["Varicelle"],
    ["Surinfection à streptocoque A", "Paracétamol"],
    "Maladie",
    "Le paracétamol est l’antalgique de choix.",
    ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+Varicelle", "Roséole", "Mégalérythème", "Scarlatine")))
C(Carte("v71-137-14", "137-04", "seuils", "L’âge de la codéine", "unique", 2,
    "Sirop codéiné : à partir de quel âge peut-on l’envisager ?",
    ["12 ans"],
    ["Dépression respiratoire", "Alerte européenne de 2013"],
    "Âge",
    "Entre 12 et 18 ans, prudence si apnées du sommeil.",
    ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+12 ans", "3 ans", "6 ans", "18 mois")))
C(Carte("v71-137-15", "137-03", "scores", "Une réglette pour l’écolier", "unique", 3,
    "Écolière de 9 ans qui déplace le curseur : à partir de quelle note soulager ?",
    ["3/10"],
    ["Autoévaluation", "Réévaluer après une heure"],
    "Seuil",
    "On réévalue après chaque antalgique.",
    ("Pediadol · Collège national des pédiatres universitaires, item 137 Douleur de l’enfant", "https://pediadol.org"), saisie=unique("+3/10", "1/10", "5/10", "8/10")))
C(Carte("v71-137-16", "137-03", "scores", "Une échelle aux urgences", "unique", 4,
    "Enfant de 3 ans, score comportemental à 6 sur 15 : quel seuil est franchi ?",
    ["4/15"],
    ["Évendol", "Avant 7 ans"],
    "Seuil",
    "L’échelle EVENDOL s’utilise de 0 à 7 ans.",
    ("Pediadol · Collège national des pédiatres universitaires, item 137 Douleur de l’enfant", "https://pediadol.org"), saisie=unique("+4/15", "2/15", "8/15", "10/15")))
C(Carte("v71-137-17", "137-06", "medicaments", "Le gaz des petits gestes", "unique", 1,
    "Quel mélange inhalé apaise un enfant avant une ponction lombaire ?",
    ["Oxygène et protoxyde d’azote 50/50"],
    ["Effet en trois minutes", "Conscience gardée"],
    "Mélange",
    "Son effet disparaît en cinq minutes.",
    ("Pediadol · Collège national des pédiatres universitaires, item 137 Douleur de l’enfant", "https://pediadol.org"), saisie=unique("+Oxygène et protoxyde d’azote 50/50", "Oxygène et hélium 20/80", "Oxygène et monoxyde de carbone", "Oxygène et sévoflurane 90/10")))
C(Carte("v71-137-18", "137-06", "seuils", "Quand retirer le masque", "unique", 2,
    "Gaz analgésique équimolaire : au bout de combien de temps interrompre l’inhalation ?",
    ["60 minutes"],
    ["Pas plus de 15 jours de suite", "Pièce ventilée"],
    "Limite",
    "Au-delà, le risque de nausées augmente.",
    ("Pediadol · Collège national des pédiatres universitaires, item 137 Douleur de l’enfant", "https://pediadol.org"), saisie=unique("+60 minutes", "5 minutes", "4 heures", "24 heures")))
C(Carte("v71-137-19", "137-02", "signes", "Il garde son bras contre lui", "unique", 1,
    "Deux ans, coude blessé, s’approcher le fait se raidir : quel comportement décrit-on ?",
    ["Protection de la zone"],
    ["Attitude antalgique", "Item de l’échelle EVENDOL ou FLACC"],
    "Comportement",
    "Ce signe compte dans les échelles d’hétéroévaluation.",
    ("Pediadol · Collège national des pédiatres universitaires, item 137 Douleur de l’enfant", "https://pediadol.org"), saisie=unique("+Protection de la zone", "Recherche du contact", "Indifférence complète", "Agitation des quatre membres")))
C(Carte("v71-137-20", "137-02", "seuils", "Six visages dessinés", "unique", 1,
    "Échelle FPS-R des six visages : à partir de quel âge l’enfant la comprend-il ?",
    ["4 ans"],
    ["Hétéroévaluation avant", "EVA vers 6 ans"],
    "Âge",
    "L’EVA vient un peu plus tard, vers 6 ans.",
    ("Pediadol · Collège national des pédiatres universitaires, item 137 Douleur de l’enfant", "https://pediadol.org"), saisie=unique("+4 ans", "1 an", "2 ans", "10 ans")))
C(Carte("v71-137-21", "137-05", "prises-en-charge", "Avant que ça fasse mal", "unique", 2,
    "Antalgiques après une opération chez l’enfant : comment les donner ?",
    ["À horaires fixes"],
    ["Prévention", "Réévaluation"],
    "Mode",
    "La présence des parents aide aussi.",
    ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+À horaires fixes", "À la demande des parents", "Au coucher seulement", "Après chaque pleur")))
C(Carte("v71-137-22", "137-05", "medicaments", "Le masque qui fait rire", "unique", 1,
    "Soulager la douleur d’un enfant : quel gaz pour les soins ?",
    ["Le MEOPA"],
    ["Protoxyde d’azote", "Trois minutes"],
    "Gaz",
    "On l’associe à la distraction et aux anesthésiques locaux.",
    ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+Le MEOPA", "Le CO2", "L’hélium", "Le sévoflurane au lit")))
C(Carte("v71-137-23", "137-05", "medicaments", "Une crème une heure avant", "unique", 1,
    "Ponction veineuse chez l’enfant : quel antalgique appliquer sur la peau ?",
    ["Un anesthésique local"],
    ["Lidocaïne-prilocaïne", "Pansement occlusif"],
    "Produit",
    "Le saccharose aide aussi le nouveau-né.",
    ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+Un anesthésique local", "Un dermocorticoïde", "Un antiseptique iodé", "Un émollient")))
C(Carte("v71-137-24", "137-05", "medicaments", "Avant qu’il ne pleure", "unique", 2,
    "Douleur postopératoire de l’enfant : quel rythme d’antalgique ?",
    ["Systématique, à heures fixes"],
    ["48 premières heures", "Paracétamol"],
    "Rythme",
    "Attendre la plainte laisse la douleur s’installer.",
    ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+Systématique, à heures fixes", "À la demande des parents", "Une fois par jour", "Le soir seulement")))
C(Carte("v71-137-25", "137-05", "prises-en-charge", "Avant l’aiguille", "unique", 1,
    "Douleur de l’enfant : quelle précaution avant une prise de sang ?",
    ["Des anesthésiques locaux"],
    ["Patch", "Une heure avant"],
    "Précaution",
    "La distraction s’y associe.",
    ("ANSM · Codéine chez l’enfant : contre-indication avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+Des anesthésiques locaux", "Un jeûne de six heures", "Une contention ferme", "Un sirop de codéine")))
C(Carte("v71-137-26", "137-01", "mecanismes", "Quatre sur dix", "unique", 6,
    "DN4 supérieur ou égal à 4 : quel mécanisme de douleur ?",
    ["Neuropathique"],
    ["Brosse", "Hypoesthésie"],
    "Mécanisme",
    "Les antalgiques usuels y sont peu efficaces.",
    ("Pediadol · Collège national des pédiatres universitaires, item 137 Douleur de l’enfant", "https://pediadol.org"), saisie=unique("+Neuropathique", "Nociceptif", "Inflammatoire", "Nociplastique")))
C(Carte("v71-137-27", "137-01", "complications", "Une piqûre qui laisse une trace", "unique", 5,
    "Nouveau-né piqué à répétition sans antalgie : que craindre aux soins suivants ?",
    ["Des douleurs majorées"],
    ["Hyperalgésie", "Saccharose et succion"],
    "Conséquence",
    "Le nouveau-né ressent la douleur dès la naissance.",
    ("Pediadol · Collège national des pédiatres universitaires, item 137 Douleur de l’enfant", "https://pediadol.org"), saisie=unique("+Des douleurs majorées", "Des douleurs atténuées", "Une insensibilité", "Une épilepsie")))
