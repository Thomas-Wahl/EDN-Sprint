"""Item 31 · Accouchement, délivrance et suites de couches normales."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNGOF = ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr")
HPP = ("CNGOF · Hémorragie du post-partum, recommandations pour la pratique clinique (2014)", "https://www.cngof.fr")
HAS = ("HAS · Contraception chez la femme en post-partum (fiche mémo 2013, actualisée 2019)", "https://www.has-sante.fr")

LOT = Lot(items=[31], theme={31: "gyn"}, icone={31: "uterus"}, etiquette={31: "Accouchement"})
C = LOT.cartes.append

C(Carte("acch-bassin", "31-01", "mecanismes", "Bassin maternel", "match", 2,
    "Associez chaque élément du bassin à sa composition.",
    ["Détroit supérieur → promontoire et lignes innominées"],
    ["Détroits", "Diamètres"],
    "Bassin",
    "Le petit bassin (bassin obstétrical) comporte trois étages : détroit supérieur (promontoire, lignes innominées, bord supérieur de la symphyse ; diamètre promonto-rétro-pubien ≈ 10,5-11 cm), excavation pelvienne avec le détroit moyen (épines sciatiques ; diamètre bi-sciatique ≈ 10-11 cm), détroit inférieur (bord inférieur de la symphyse, branches ischio-pubiennes, ischions, coccyx). Le diamètre transverse médian du détroit supérieur mesure ≈ 12,5-13 cm.",
    CNGOF, saisie=appariement(("Détroit supérieur", "Promontoire et lignes innominées"), ("Détroit moyen", "Épines sciatiques"), ("Détroit inférieur", "Ischions et coccyx"))))
C(Carte("acch-mobile", "31-02", "mecanismes", "Repères du mobile fœtal", "match", 2,
    "Associez chaque présentation à son repère.",
    ["Sommet → occiput"],
    ["Fontanelle", "Repère"],
    "Mobile fœtal",
    "Présentations : céphalique (≈ 95 %, sommet bien fléchi, repère : occiput ; face, repère : menton ; front), siège (≈ 3-5 %, repère : sacrum), transverse (épaule). Repères du crâne fœtal : grande fontanelle (bregma, en losange, à l’avant), petite fontanelle (lambda, triangulaire, au niveau de l’occiput), suture sagittale. Diamètres : sous-occipito-bregmatique ≈ 9,5 cm (tête fléchie), bipariétal ≈ 9,5 cm.",
    CNGOF, saisie=appariement(("Présentation du sommet", "Occiput"), ("Présentation du siège", "Sacrum"), ("Présentation de la face", "Menton"), ("Petite fontanelle", "Lambda triangulaire"))))
C(Carte("acch-uterus", "31-03", "mecanismes", "Modifications de l’utérus", "truefalse", 2,
    "Modifications de l’utérus gravide : vrai ou faux ?",
    ["L’isthme forme le segment inférieur"],
    ["Col", "Segment inférieur"],
    "Utérus",
    "Pendant la grossesse, l’utérus passe d’environ 50 g à 1 kg (hypertrophie et hyperplasie des fibres musculaires), sa vascularisation augmente fortement. L’isthme se déplie pour former le segment inférieur au 3e trimestre (zone fine, peu contractile, site de l’incision des césariennes). Le col se modifie pendant le travail : effacement puis dilatation, sous l’effet des contractions utérines.",
    CNGOF, saisie=vrai_faux("V L’isthme devient le segment inférieur | Le col devient le segment inférieur", "V Le col s’efface puis se dilate", "V Le segment inférieur est le site de la césarienne | Le fond utérin est le site habituel de la césarienne", "F Le segment inférieur est très contractile | Le segment inférieur est peu contractile", "F Le col se dilate avant de s’effacer")))
C(Carte("acch-contractions", "31-04", "mecanismes", "Contractions utérines", "multi", 1,
    "Contractions utérines du travail : vrais énoncés ?",
    ["Effacent et dilatent le col, font progresser le fœtus"],
    ["Enregistrement", "Fréquence excessive"],
    "Contractions",
    "Les contractions utérines du travail sont involontaires, douloureuses, rythmées, de fréquence et d’intensité croissantes ; elles effacent et dilatent le col et font progresser le mobile fœtal. Surveillance : palpation et tocographie externe (fréquence, durée), capteur de pression intra-utérine si besoin. Fréquence normale en phase active : 3 à 5 contractions par 10 minutes. Une hypercinésie de fréquence (> 5/10 min) ou une hypertonie exposent à l’hypoxie fœtale.",
    CNGOF, saisie=multiple("+Elles dilatent le col", "+Elles font progresser le fœtus", "+Surveillance par tocographie externe", "+Plus de 5 par 10 minutes : hypercinésie", "Elles sont volontaires", "Une hypertonie est rassurante")))
C(Carte("acch-types", "31-05", "maladies", "Types d’accouchement", "match", 1,
    "Types d’accouchement : associez chaque terme à sa définition.",
    ["Accouchement eutocique → spontané sans difficulté"],
    ["Terme", "Voie"],
    "Définitions",
    "Accouchement eutocique : se déroulant spontanément et normalement ; dystocique : difficile (dystocie dynamique ou mécanique). Accouchement à terme : 37 à 41 SA + 6 jours ; prématuré : avant 37 SA ; post-terme : à partir de 42 SA. Voies : voie basse spontanée, voie basse instrumentale (ventouse, forceps, spatules), césarienne (programmée ou en cours de travail).",
    CNGOF, saisie=appariement(("Accouchement eutocique", "Spontané et sans difficulté"), ("Accouchement dystocique", "Difficile, mécanique ou dynamique"), ("Accouchement à terme", "Entre 37 et 42 SA"), ("Accouchement instrumental", "Ventouse ou forceps"))))
C(Carte("acch-etapes", "31-06", "mecanismes", "Étapes de l’accouchement", "order", 1,
    "Ordonnez les étapes de l’accouchement.",
    ["Travail, expulsion, délivrance"],
    ["Dilatation", "Placenta"],
    "Étapes",
    "Trois étapes : 1) le travail (effacement et dilatation du col : phase de latence puis phase active à partir de 5-6 cm), 2) l’expulsion (de la dilatation complète à la naissance : engagement, descente et rotation, dégagement), 3) la délivrance (expulsion du placenta et des membranes, normalement dans les 30 minutes).",
    CNGOF, saisie=ordre("Phase de latence", "Phase active du travail", "Dilatation complète", "Expulsion du fœtus", "Délivrance du placenta")))
C(Carte("acch-parametres", "31-07", "seuils", "Paramètres du travail", "truefalse", 3,
    "Paramètres du travail normal : vrai ou faux ?",
    ["Phase active à partir de 5-6 cm"],
    ["Vitesse", "Latence"],
    "Paramètres",
    "Phase de latence : des premières contractions régulières jusqu’à 5-6 cm, de durée variable (jusqu’à 20 h chez la nullipare sans être pathologique). Phase active : à partir de 5-6 cm, dilatation ≥ 0,5 à 1 cm/h ; on parle de stagnation au-delà de 2 h sans progression (membranes rompues, contractions efficaces). Phase d’expulsion : descente passive puis efforts expulsifs, habituellement de 30 à 45 minutes au maximum. Divergence : les anciennes courbes de Friedman (phase active dès 3-4 cm, 1 cm/h minimum) ont été abandonnées au profit des données de Zhang (OMS 2018, CNGOF 2020).",
    CNGOF, saisie=vrai_faux("V La phase active débute vers 5-6 cm", "V La phase de latence peut être longue | La phase de latence est brève", "V La stagnation se juge après 2 h sans progression | La stagnation se juge après 15 minutes sans progression", "F La phase active débute à 2 cm", "F Les efforts expulsifs durent normalement 3 h")))
C(Carte("acch-surveillance", "31-08", "prises-en-charge", "Surveillance clinique du travail", "multi", 1,
    "Éléments de surveillance d’un accouchement normal ?",
    ["RCF, contractions, dilatation, liquide, constantes"],
    ["Partogramme", "Fœtus"],
    "Surveillance",
    "Surveillance maternelle : pouls, pression artérielle, température, diurèse, douleur et analgésie. Surveillance obstétricale : contractions, toucher vaginal régulier (dilatation, présentation, hauteur et orientation, état de la poche des eaux), aspect du liquide amniotique (clair, teinté, méconial), report sur le partogramme. Surveillance fœtale : rythme cardiaque fœtal (enregistrement continu ou auscultation intermittente selon le niveau de risque).",
    CNGOF, saisie=multiple("+Rythme cardiaque fœtal", "+Aspect du liquide amniotique", "+Dilatation du col au toucher vaginal", "+Température maternelle", "Glycémie capillaire répétée", "Échographie toutes les heures")))
C(Carte("acch-engagement", "31-09", "signes", "Engagement de la tête fœtale", "single", 2,
    "Signe clinique d’une tête fœtale engagée au toucher vaginal ?",
    ["Signe de Farabeuf"],
    ["Bipariétal", "Doigts"],
    "Engagement",
    "L’engagement est le franchissement du détroit supérieur par le plus grand diamètre de la présentation (bipariétal pour la tête). Au toucher vaginal, signe de Farabeuf : seuls deux doigts peuvent être placés entre la présentation et la concavité sacrée ; le niveau de la présentation est repéré par rapport aux épines sciatiques (niveau 0 de De Lee).",
    CNGOF, saisie=unique("+Signe de Farabeuf", "Signe de Noble", "Signe de Hegar", "Signe de Chadwick", "Signe de Murphy")))
C(Carte("acch-orientation", "31-10", "signes", "Orientation de la tête fœtale", "single", 2,
    "Orientation la plus fréquente de la tête fœtale à l’engagement ?",
    ["Occipito-iliaque gauche antérieure"],
    ["Fontanelle", "Rotation"],
    "Orientation",
    "L’orientation est la position du repère (occiput) par rapport au bassin maternel, repérée au toucher vaginal par la petite fontanelle. La plus fréquente est l’occipito-iliaque gauche antérieure (OIGA, plus de la moitié des cas). La tête effectue ensuite une rotation interne pour se dégager en occipito-pubien ; les variétés postérieures (OIDP, OIGP) allongent le travail.",
    CNGOF, saisie=unique("+Occipito-iliaque gauche antérieure", "Occipito-iliaque droite", "Occipito-sacrée", "Mento-iliaque droite antérieure")))
C(Carte("acch-perinee", "31-11", "mecanismes", "Dégagement et périnée", "truefalse", 3,
    "Dégagement de la tête et périnée : vrai ou faux ?",
    ["La tête se défléchit sous la symphyse"],
    ["Pivot", "Épisiotomie"],
    "Dégagement",
    "Au dégagement, la tête orientée en occipito-pubien pivote sous la symphyse pubienne (point d’appui sous-occipital) et se défléchit progressivement, distendant le périnée postérieur puis antérieur (ampliation périnéale), au risque de déchirure. L’épisiotomie n’est pas systématique (CNGOF 2005, 2018) : elle n’a pas fait la preuve d’une protection périnéale ; elle se discute au cas par cas.",
    CNGOF, saisie=vrai_faux("V La tête pivote sous la symphyse", "V La tête se défléchit au dégagement", "V Le périnée subit une ampliation | Le périnée reste immobile pendant le dégagement", "F L’épisiotomie est systématique chez la primipare | L’épisiotomie n’est pas systématique chez la primipare", "F La tête se dégage en flexion maximale")))
C(Carte("acch-poussee", "31-12", "prises-en-charge", "Techniques de poussée et de dégagement", "multi", 3,
    "Techniques de poussée et de dégagement : vrais énoncés ?",
    ["Poussée à dilatation complète, dégagement contrôlé"],
    ["Respiration", "Dégagement"],
    "Poussée",
    "Les efforts expulsifs débutent à dilatation complète, quand la présentation est suffisamment descendue (une phase de descente passive est possible, surtout sous péridurale). Deux techniques : poussée en inspiration bloquée (glotte fermée) ou en expiration freinée (glotte ouverte), sans supériorité démontrée. La sage-femme ou le médecin contrôle le dégagement lent de la tête, puis dégage l’épaule antérieure puis postérieure. Position libre selon le choix de la patiente.",
    CNGOF, saisie=multiple("+Poussée à dilatation complète", "+Poussée glotte ouverte possible", "+Dégagement lent de la tête", "+Épaule antérieure dégagée en premier", "Poussée dès 4 cm de dilatation", "Expression utérine")))
C(Carte("acch-delivrance", "31-13", "mecanismes", "Temps de la délivrance", "order", 2,
    "Ordonnez les temps de la délivrance.",
    ["Décollement, expulsion, hémostase"],
    ["Rétraction", "Globe"],
    "Délivrance",
    "Délivrance : décollement du placenta (contraction et rétraction utérines), expulsion (le placenta descend dans le vagin et est expulsé), hémostase par rétraction utérine (« ligatures vivantes » des fibres musculaires, globe utérin de sécurité) et coagulation. Délivrance dirigée par oxytocine (5 à 10 UI) au dégagement de l’épaule antérieure pour prévenir l’hémorragie du post-partum ; délivrance artificielle si non délivrée à 30 minutes ; examen systématique du placenta.",
    HPP, saisie=ordre("Décollement du placenta", "Expulsion du placenta", "Hémostase par rétraction utérine", "Examen du placenta")))
C(Carte("acch-suites", "31-14", "mecanismes", "Suites de couches normales", "multi", 2,
    "Suites de couches normales : vrais énoncés ?",
    ["Involution utérine, lochies, montée laiteuse"],
    ["Écoulements", "Retour de couches"],
    "Suites de couches",
    "Involution utérine : le fond utérin est à l’ombilic après l’accouchement puis redevient pelvien en 10 à 15 jours ; tranchées (contractions douloureuses, surtout chez la multipare et lors des tétées). Lochies : sanglantes les premiers jours puis séro-sanglantes, durant 3 à 6 semaines (« petit retour de couches » vers J12-J21). Montée laiteuse vers J2-J3. Retour de couches (premières règles) vers 6 à 8 semaines en l’absence d’allaitement ; ovulation possible dès J25. Baby blues fréquent (J3-J5), transitoire. Toute fièvre doit être explorée.",
    CNGOF, saisie=multiple("+Utérus pelvien en 10 à 15 jours", "+Montée laiteuse vers J3", "+Lochies pendant plusieurs semaines", "+Baby blues transitoire", "Fièvre normale en post-partum", "Retour de couches à J5")))
C(Carte("acch-post-partum", "31-15", "prises-en-charge", "Post-partum immédiat", "multi", 1,
    "Surveillance d’une accouchée dans les deux heures suivant la naissance ?",
    ["Saignements, globe utérin, pouls, pression artérielle"],
    ["Hémorragie", "Allo-immunisation"],
    "Post-partum immédiat",
    "Surveillance en salle de naissance pendant 2 heures : quantification des saignements (hémorragie du post-partum ≥ 500 mL), qualité du globe utérin, pouls, pression artérielle, conscience, température, diurèse, périnée. Vérifier l’intégrité du placenta. Prévention de l’allo-immunisation anti-D dans les 72 h si mère rhésus négatif et enfant rhésus positif. Peau à peau et première tétée précoces, analgésie, lever précoce, prévention thromboembolique selon les facteurs de risque.",
    HPP, saisie=multiple("+Quantifier les saignements", "+Palper le globe utérin", "+Injection anti-D si mère rhésus négatif et enfant positif", "+Pouls et pression artérielle", "Sortie de salle de naissance à 15 minutes", "Alitement strict 48 h")))
C(Carte("acch-contraception", "31-16", "medicaments", "Contraception du post-partum", "sort", 2,
    "Contraception possible ou à éviter dans les 6 semaines du post-partum ?",
    ["Œstroprogestatif : à éviter"],
    ["Thrombose", "Allaitement"],
    "Contraception",
    "Post-partum : risque thromboembolique élevé, donc œstroprogestatifs à éviter avant 6 semaines (non avant 21 jours en l’absence de facteur de risque et sans allaitement ; à éviter avant 6 mois en cas d’allaitement selon l’OMS). Possibles dès l’accouchement : progestatifs seuls (microprogestatif, implant), préservatif. DIU : dans les 48 h ou à partir de 4 semaines. MAMA (allaitement exclusif, aménorrhée, moins de 6 mois) efficace si toutes les conditions sont réunies. Contraception à débuter dès J21 sans allaitement (ovulation possible dès J25).",
    HAS, saisie=tri("Possible", "À éviter", a=["Microprogestatif", "Implant à l’étonogestrel", "Préservatif"], b=["Pilule œstroprogestative à J10", "Anneau vaginal œstroprogestatif à J15", "Patch œstroprogestatif à J7"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "acch-contractions": "edn-031-04-v58",
    "acch-bassin": "lot-031-01",
    "acch-mobile": "lot-031-02",
    "acch-uterus": "lot-031-03",
    "acch-types": "lot-031-05",
    "acch-etapes": "lot-031-06",
    "acch-parametres": "lot-031-07",
    "acch-surveillance": "lot-031-08",
    "acch-engagement": "lot-031-09",
    "acch-orientation": "lot-031-10",
    "acch-perinee": "lot-031-11",
    "acch-delivrance": "lot-031-13",
    "acch-suites": "lot-031-14",
    "acch-post-partum": "lot-031-15",
    "acch-poussee": "lot-031-12",
    "acch-contraception": "lot-031-16"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 13) ---
C(Carte("acch-b-ppi1", "031-15", "prises-en-charge", "Post-partum immédiat", "single", 4,
    "Post-partum immédiat : durée de surveillance en salle de naissance ?",
    ["2 heures"],
    ["Hémorragie", "Globe utérin"],
    "Durée",
    "Post-partum immédiat : surveillance en salle de naissance pendant 2 heures (pouls, PA, globe utérin, saignements, hémorragie du post-partum ≥ 500 mL) ; vérifier l’intégrité du placenta ; peau à peau et première tétée précoces ; lever précoce ; prévention thromboembolique selon les facteurs de risque ; anti-D si Rh négatif et enfant Rh positif.",
    CNGOF, saisie=unique("+2 heures", "15 minutes", "24 heures", "6 heures")))
C(Carte("acch-b-ppi2", "031-15", "prises-en-charge", "Délivrance", "single", 5,
    "Après la délivrance : vérification indispensable ?",
    ["Intégrité du placenta"],
    ["Rétention", "Révision"],
    "Contrôle",
    "Vérifier l’intégrité du placenta et des membranes ; incomplet : révision utérine (risque d’hémorragie).",
    CNGOF, saisie=unique("+Intégrité du placenta", "Groupe sanguin du nouveau-né", "Glycémie maternelle", "Température du nouveau-né")))
C(Carte("acch-b-ppi3", "031-15", "scores", "Hémorragie du post-partum", "single", 5,
    "Hémorragie du post-partum : seuil ?",
    ["≥ 500 mL"],
    ["24 heures", "Pertes"],
    "Définition",
    "HPP : pertes ≥ 500 mL dans les 24 h suivant l’accouchement ; sévère ≥ 1 000 mL.",
    HPP, saisie=unique("+≥ 500 mL", "≥ 100 mL", "≥ 2 000 mL", "≥ 250 mL")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("acch-n-sur1", "031-08", "signes", "Surveillance du travail", "multiple", 4,
    "Surveillance obstétricale du travail ?",
    ["Dilatation cervicale", "Poche des eaux", "Contractions", "Pression artérielle"],
    ["Partogramme", "Rythme fœtal"],
    "Surveillance",
    "Surveillance maternelle (pouls, pression artérielle, température), obstétricale (contractions, dilatation cervicale, descente de la présentation, état de la poche des eaux et du liquide) et fœtale (rythme cardiaque fœtal, continu ou en auscultation intermittente selon le niveau de risque), avec report sur le partogramme.",
    CNGOF, saisie=multiple("+Dilatation cervicale", "+Poche des eaux", "+Contractions", "+Pression artérielle", "Glycémie horaire", "Échographie à chaque contraction")))
C(Carte("acch-n-sur2", "031-08", "signes", "Partogramme", "single", 4,
    "Accouchement : outil de report de la surveillance ?",
    ["Partogramme"],
    ["Graphique", "Dilatation"],
    "Outil",
    "Le partogramme reporte graphiquement la dilatation, la descente, les contractions, l’état de la poche et la surveillance maternelle et fœtale.",
    HAS, saisie=unique("+Partogramme", "Cardiotocogramme", "Courbe de Friedman", "Score de Bishop")))
C(Carte("acch-n-sur3", "031-08", "signes", "Auscultation intermittente", "single", 5,
    "Travail à bas risque : surveillance fœtale possible ?",
    ["Auscultation intermittente"],
    ["Niveau de risque", "Continu"],
    "Fœtus",
    "Chez la femme à bas risque, le rythme cardiaque fœtal peut être surveillé par auscultation intermittente ; enregistrement continu selon le niveau de risque.",
    CNGOF, saisie=unique("+Auscultation intermittente", "pH au scalp", "Échographie continue au lit de travail", "Doppler ombilical horaire")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("acch-r-bas1", "031-01", "seuils", "Diamètres du bassin", "match", 5,
    "Associer diamètre du bassin et valeur",
    ["Associer"],
    ["Détroit", "Étages"],
    "Bassin",
    "Bassin à trois étages (détroits supérieur, moyen, inférieur). Diamètre promonto-rétro-pubien ≈ 10,5-11 cm ; transverse médian du détroit supérieur ≈ 12,5-13 cm ; bi-sciatique ≈ 10-11 cm.",
    CNGOF, saisie=appariement(("Promonto-rétro-pubien", "≈ 10,5-11 cm"), ("Transverse médian", "≈ 12,5-13 cm"), ("Bi-sciatique", "≈ 10-11 cm"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("acch-t-mob1", "031-02", "mecanismes", "Diamètres du crâne fœtal", "single", 4,
    "Tête bien fléchie : diamètre présenté ?",
    ["Sous-occipito-bregmatique"],
    ["9,5 cm", "Sommet"],
    "Mobile fœtal",
    "Présentation du sommet bien fléchie : diamètre sous-occipito-bregmatique ≈ 9,5 cm ; diamètre bipariétal ≈ 9,5 cm ; repères du crâne : fontanelles et suture sagittale ; présentation du siège ≈ 3-5 %.",
    CNGOF, saisie=unique("+Sous-occipito-bregmatique", "Occipito-frontal", "Occipito-mentonnier", "Sus-occipito-mentonnier")))
C(Carte("acch-t-cu1", "031-04", "signes", "Contractions du travail", "multiple", 3,
    "Contractions utérines du travail : caractéristiques ?",
    ["Involontaires", "Douloureuses", "Intensité croissante"],
    ["Tocographie", "Hypertonie"],
    "Surveillance",
    "Contractions du travail : involontaires, douloureuses, régulières, d’intensité et de fréquence croissantes ; surveillance par tocographie externe ou capteur de pression intra-utérine si besoin ; une hypercinésie ou une hypertonie exposent à l’hypoxie fœtale.",
    CNGOF, saisie=multiple("+Involontaires", "+Douloureuses", "+Intensité croissante", "Irrégulières et espacées", "Indolores")))
C(Carte("acch-t-etp1", "031-06", "mecanismes", "Étapes de l’accouchement", "order", 3,
    "Accouchement : ordre des étapes ?",
    ["Dilatation", "Expulsion", "Délivrance"],
    ["Trois", "Placenta"],
    "Travail",
    "Trois étapes : dilatation (effacement puis dilatation, phase active à partir de 5-6 cm), expulsion (engagement, descente, dégagement), délivrance (normalement dans les 30 minutes).",
    CNGOF, saisie=ordre("Dilatation", "Expulsion", "Délivrance")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("acch-i-ut1", "031-03", "mecanismes", "Utérus gravide", "truefalse", 3,
    "Utérus pendant la grossesse : vrai ou faux ?",
    ["Évaluer"],
    ["Myomètre", "Col"],
    "Modifications",
    "Pendant la grossesse, l’utérus passe d’environ 50 g à 1 kg par hypertrophie et hyperplasie des fibres musculaires ; sa vascularisation augmente fortement ; le segment inférieur se forme (zone fine) au 3e trimestre ; le col se modifie pendant le travail (effacement, dilatation).",
    CNGOF, saisie=vrai_faux("V Passe de 50 g à environ 1 kg | Passe de 50 g à environ 10 kg", "V Hypertrophie et hyperplasie musculaires | Atrophie des fibres musculaires", "V Segment inférieur fin | Segment inférieur épaissi")))
C(Carte("acch-i-ut2", "031-03", "seuils", "Poids de l’utérus à terme", "unique", 3,
    "Poids de l’utérus à terme ?",
    ["≈ 1 kg"],
    ["Hypertrophie", "Myomètre"],
    "Poids",
    "L’utérus passe d’environ 50 g hors grossesse à environ 1 kg à terme (hypertrophie et hyperplasie des fibres musculaires).",
    CNGOF, saisie=unique("+≈ 1 kg", "≈ 100 g", "≈ 300 g", "≈ 5 kg")))
C(Carte("acch-i-def1", "031-05", "seuils", "Accouchement à terme", "unique", 3,
    "Accouchement à terme : bornes ?",
    ["37 SA à 41 SA + 6 jours"],
    ["Prématuré", "Dépassement"],
    "Terme",
    "Accouchement à terme : de 37 SA à 41 SA + 6 jours ; prématuré avant 37 SA ; terme dépassé à partir de 42 SA. Accouchement normal : voie basse spontanée ; instrumental (ventouse, forceps, spatules) ; césarienne programmée ou en cours de travail.",
    CNGOF, saisie=unique("+37 SA à 41 SA + 6 jours", "34 SA à 38 SA", "39 SA à 44 SA", "32 SA à 40 SA")))
C(Carte("acch-i-pou1", "031-12", "prises-en-charge", "Efforts expulsifs", "truefalse", 3,
    "Poussée pendant l’accouchement : vrai ou faux ?",
    ["Évaluer"],
    ["Dilatation complète", "Descente passive"],
    "Poussée",
    "Les efforts expulsifs débutent à dilatation complète, quand la présentation est suffisamment descendue (une phase de descente passive est possible) ; deux techniques : poussée en inspiration bloquée ou en expiration freinée ; position libre selon le choix de la patiente.",
    CNGOF, saisie=vrai_faux("V Début à dilatation complète | Début à 5 cm de dilatation", "V Descente passive possible | Poussée immédiate imposée", "V Position libre au choix | Position gynécologique imposée")))
C(Carte("acch-i-pou2", "031-12", "prises-en-charge", "Techniques de poussée", "multiple", 3,
    "Techniques de poussée ?",
    ["Inspiration bloquée", "Expiration freinée"],
    ["Expulsion", "Respiration"],
    "Techniques",
    "Deux techniques de poussée : en inspiration bloquée (glotte fermée) ou en expiration freinée (expiration lente et contrôlée).",
    CNGOF, saisie=multiple("+Inspiration bloquée", "+Expiration freinée", "Apnée prolongée de 2 minutes", "Hyperventilation rapide")))
C(Carte("acch-i-sdc1", "031-14", "signes", "Suites de couches normales", "truefalse", 3,
    "Suites de couches normales : vrai ou faux ?",
    ["Évaluer"],
    ["Involution", "Lochies"],
    "Post-partum",
    "Fond utérin à l’ombilic après l’accouchement puis involution ; tranchées (contractions douloureuses, surtout pendant les tétées) ; lochies durant 3 à 6 semaines avec « petit retour de couches » vers J12-J21 ; retour de couches vers 6 à 8 semaines en l’absence d’allaitement. Toute fièvre doit être explorée.",
    CNGOF, saisie=vrai_faux("V Fond utérin à l’ombilic après l’accouchement | Fond utérin au pubis après l’accouchement", "V Lochies durant 3 à 6 semaines | Lochies durant 3 à 6 jours", "V Retour de couches vers 6-8 semaines sans allaitement | Retour de couches à J3")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("acch-l-ctr1", "031-16", "prises-en-charge", "Contraception du post-partum", "match", 3,
    "Méthode et délai après l’accouchement : appariez.",
    ["Appariement"],
    ["Accouchement", "Reprise"],
    "Délais",
    "Post-partum sans allaitement : progestatif seul dès J21 ; estroprogestatif non avant 21 jours en l’absence de facteur de risque (6 semaines si risque thromboembolique élevé) ; DIU à partir de 4 semaines ; MAMA efficace si toutes les conditions sont réunies (allaitement exclusif, aménorrhée, < 6 mois).",
    HAS, saisie=appariement(("Microprogestatif", "Dès J21"), ("Dispositif intra-utérin", "À partir de 4 semaines"), ("Estroprogestatif à risque thrombotique", "À partir de 6 semaines"))))
C(Carte("acch-l-ctr2", "031-16", "prises-en-charge", "MAMA", "multiple", 3,
    "Méthode de l’allaitement maternel et de l’aménorrhée : conditions ?",
    ["Allaitement exclusif", "Aménorrhée persistante", "Moins de 6 mois post-partum"],
    ["Lactation", "Efficacité"],
    "Conditions",
    "La MAMA est efficace (≈ 98 %) si toutes les conditions sont réunies : allaitement exclusif jour et nuit, tétées fréquentes, aménorrhée persistante, moins de 6 mois après l’accouchement.",
    HAS, saisie=multiple("+Allaitement exclusif", "+Aménorrhée persistante", "+Moins de 6 mois post-partum", "Biberon de complément la nuit", "Retour de couches survenu")))
C(Carte("acch-l-eng1", "031-09", "signes", "Engagement de la tête", "truefalse", 3,
    "Engagement de la présentation : vrai ou faux ?",
    ["Évaluer"],
    ["Bassin", "Toucher vaginal"],
    "Engagement",
    "L’engagement est le franchissement du détroit supérieur par le plus grand diamètre de la présentation (bipariétal pour la tête). Au toucher vaginal, signe de Farabeuf : seuls deux doigts peuvent être placés entre la présentation et la concavité sacrée. Le niveau de la présentation est repéré par rapport aux épines sciatiques (niveau 0).",
    CNGOF, saisie=vrai_faux("V Diamètre bipariétal pour la tête | Diamètre occipito-frontal pour la tête", "V Repère : épines sciatiques | Repère : promontoire", "V Franchissement du détroit supérieur | Franchissement du détroit inférieur")))
C(Carte("acch-l-eng2", "031-09", "signes", "Signe de Farabeuf", "unique", 4,
    "Signe de Farabeuf : définition ?",
    ["Deux doigts entre tête et sacrum"],
    ["Toucher vaginal", "Concavité"],
    "Signe",
    "Signe de Farabeuf : au toucher vaginal, la tête est engagée si l’on ne peut placer que deux doigts entre la présentation et la concavité sacrée (les deux doigts butent sur la tête).",
    CNGOF, saisie=unique("+Deux doigts entre tête et sacrum", "Promontoire atteint facilement par le doigt", "Fontanelle antérieure palpée", "Col effacé à 100 %")))
C(Carte("acch-l-ori1", "031-10", "signes", "Orientation de la tête", "truefalse", 3,
    "Orientation de la tête fœtale : vrai ou faux ?",
    ["Évaluer"],
    ["Toucher vaginal", "Bassin"],
    "Orientation",
    "L’orientation (variété de position) est la position du repère de la présentation (occiput, repéré au toucher vaginal par la petite fontanelle) par rapport au bassin maternel. La tête effectue une rotation interne pour se dégager en occipito-pubien ; les variétés postérieures allongent le travail.",
    CNGOF, saisie=vrai_faux("V Repère : petite fontanelle | Repère : grande fontanelle", "V Dégagement en occipito-pubien | Dégagement en occipito-sacré habituel", "V Variétés postérieures allongent le travail | Variétés postérieures raccourcissent le travail")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("acch-a-del1", "031-13", "mecanismes", "Temps de la délivrance", "order", 3,
    "Délivrance physiologique : étapes ?",
    ["Décollement placentaire", "Expulsion dans le vagin", "Hémostase utérine"],
    ["Placenta", "Utérus"],
    "Délivrance",
    "Décollement du placenta par rétraction utérine, migration et expulsion (le placenta descend dans le vagin), puis hémostase par rétraction utérine (« ligatures vivantes » des fibres musculaires) formant le globe utérin de sécurité.",
    CNGOF, saisie=ordre("Décollement placentaire", "Expulsion dans le vagin", "Hémostase utérine")))
C(Carte("acch-a-del2", "031-13", "prises-en-charge", "Délivrance dirigée", "unique", 2,
    "Délivrance dirigée : moment de l’oxytocine ?",
    ["Dégagement de l’épaule antérieure"],
    ["Hémorragie", "Prévention"],
    "Prévention",
    "L’administration d’oxytocine au dégagement de l’épaule antérieure (ou juste après la naissance) prévient l’hémorragie du post-partum. Une délivrance artificielle est faite si le placenta n’est pas délivré à 30 minutes.",
    HPP, saisie=unique("+Dégagement de l’épaule antérieure", "Début du travail", "Rupture des membranes", "Une heure après la naissance de l’enfant")))
C(Carte("acch-a-del3", "031-13", "seuils", "Délivrance artificielle", "unique", 3,
    "Placenta non délivré : délai avant délivrance artificielle ?",
    ["30 minutes"],
    ["Rétention", "Post-partum"],
    "Délai",
    "En l’absence de délivrance 30 minutes après la naissance, on réalise une délivrance artificielle ; une hémorragie impose de la faire sans attendre.",
    HPP, saisie=unique("+30 minutes", "5 minutes", "2 heures", "6 heures")))
C(Carte("acch-a-tra1", "031-07", "seuils", "Phase de latence", "truefalse", 3,
    "Travail obstétrical : vrai ou faux ?",
    ["Évaluer"],
    ["Zhang", "Dilatation"],
    "Paramètres",
    "La phase de latence va des premières contractions régulières jusqu’à 5-6 cm et peut durer jusqu’à 20 h chez la nullipare sans être pathologique. En phase active, la dilatation progresse d’au moins 0,5 à 1 cm/h. Les courbes de Friedman ont été abandonnées au profit des données de Zhang.",
    CNGOF, saisie=vrai_faux("V Phase de latence jusqu’à 5-6 cm | Phase de latence jusqu’à 2 cm", "V Latence de 20 h possible chez la nullipare | Latence de plus de 6 h pathologique", "V Données de Zhang utilisées | Courbes de Friedman en vigueur")))
C(Carte("acch-a-per1", "031-11", "mecanismes", "Dégagement de la tête", "truefalse", 3,
    "Expulsion : mouvements de la tête, vrai ou faux ?",
    ["Évaluer"],
    ["Périnée", "Déflexion"],
    "Mécanisme",
    "La tête se dégage par déflexion autour d’un point d’appui sous-occipital sous la symphyse, en distendant le périnée postérieur au risque de déchirure. L’épisiotomie systématique n’a pas fait la preuve d’une protection périnéale (CNGOF 2005).",
    CNGOF, saisie=vrai_faux("V Appui sous-occipital sous la symphyse | Appui sur le coccyx", "V Distension du périnée postérieur | Distension du périnée antérieur", "V Épisiotomie de routine non protectrice | Épisiotomie de routine protectrice")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("acch-w2-ppi1", "031-15", "prises-en-charge", "Post-partum immédiat", "multiple", 2,
    "Surveillance et soins du post-partum immédiat ?",
    ["Surveillance du globe utérin et des pertes", "Pouls et pression artérielle", "Mise au sein et première tétée précoces", "Prévention thromboembolique selon les facteurs de risque"],
    ["Accouchement", "Salle de naissance"],
    "Deux heures",
    "Post-partum immédiat (2 h en salle de naissance) : surveillance du globe utérin, des pertes sanguines (hémorragie du post-partum : pertes ≥ 500 mL dans les 24 h suivant l’accouchement, sévère ≥ 1 000 mL), pouls, PA, température, diurèse ; peau à peau et première tétée précoces ; lever précoce, prévention thromboembolique selon les facteurs de risque.",
    CNGOF, saisie=multiple("+Surveillance du globe utérin et des pertes", "+Pouls et pression artérielle", "+Mise au sein et première tétée précoces", "+Prévention thromboembolique selon les facteurs de risque", "Alitement strict 48 heures", "Bain chaud précoce")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("acch-x2-cra1", "031-02", "signes", "Repères du crâne fœtal", "match", 2,
    "Associer chaque repère du crâne fœtal à sa description.",
    ["Appariement"],
    ["Accouchement", "Tête"],
    "Repères",
    "Crâne fœtal : suture sagittale entre les pariétaux, grande fontanelle (bregma) losangique en avant, petite fontanelle (lambda) triangulaire en arrière, diamètre bipariétal ≈ 9,5 cm. Présentation céphalique ≈ 95 %, tête fléchie.",
    CNGOF, saisie=appariement(("Grande fontanelle", "Losange antérieur"), ("Petite fontanelle", "Triangle postérieur"), ("Suture sagittale", "Entre les pariétaux"), ("Bipariétal", "Environ 9,5 cm"))))
C(Carte("acch-x2-cu1", "031-04", "signes", "Surveillance des contractions", "truefalse", 2,
    "Contractions utérines pendant le travail : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Accouchement", "Utérus"],
    "Monitorage",
    "Contractions efficaces : régulières, rythmées, de plus en plus intenses, 3 à 5 par 10 min en phase active. Surveillance par palpation et tocographie externe, capteur de pression intra-utérine si besoin. Une hypercinésie ou une hypertonie exposent à l’hypoxie fœtale.",
    CNGOF, saisie=vrai_faux("V Hypertonie : risque d’hypoxie fœtale | Hypertonie : sans retentissement fœtal", "V 3 à 5 contractions par 10 min | 10 contractions par 10 min", "V Capteur intra-utérin si besoin | Capteur intra-utérin de principe")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("acch-e3-bas1", "031-01", "signes", "Bassin obstétrical", "match", 2,
    "Partie du bassin et repère : appariez.",
    ["Appariement"],
    ["Bassin", "Accouchement"],
    "Repères",
    "Bassin maternel : détroit supérieur (promontoire, lignes innominées, bord supérieur de la symphyse : engagement), excavation pelvienne (rotation), détroit inférieur (pointe du coccyx, ischions, bord inférieur de la symphyse : dégagement) ; diamètre promonto-rétropubien ≈ 10,5 cm, transverse médian ≈ 12,5 cm.",
    CNGOF, saisie=appariement(("Détroit supérieur", "Engagement"), ("Excavation pelvienne", "Rotation"), ("Détroit inférieur", "Dégagement"))))
C(Carte("acch-e3-type1", "031-05", "maladies", "Types d’accouchement", "match", 1,
    "Terme d’accouchement et définition : appariez.",
    ["Appariement"],
    ["Accouchement", "Terme"],
    "Définitions",
    "Accouchement : eutocique (spontané, sans difficulté), dystocique (difficulté mécanique ou dynamique), instrumental (forceps, ventouse, spatules), par césarienne ; à terme de 37 SA à 41 SA + 6 jours, prématuré avant 37 SA, post-terme à partir de 42 SA.",
    CNGOF, saisie=appariement(("Eutocique", "Spontané sans difficulté"), ("Dystocique", "Difficulté mécanique ou dynamique"), ("Instrumental", "Forceps ou ventouse"), ("Prématuré", "Avant 37 SA"))))

# --- couverture 2026-12 (vague 42) ---
C(Carte("acch-j3-surv1", "031-08", "prises-en-charge", "Accouchement normal : surveillance", "match", 2,
    "Associer chaque élément à la surveillance dont il relève",
    ["Appariement"],
    ["Travail", "Naissance"],
    "Monitorage",
    "Surveillance obstétricale : contractions, dilatation et descente de la présentation reportées sur le partogramme ; surveillance fœtale : rythme cardiaque fœtal, auscultation intermittente chez la femme à bas risque ou enregistrement continu selon le niveau de risque ; surveillance maternelle : pouls, PA, température, analgésie.",
    CNGOF, saisie=appariement(("Partogramme", "Dilatation du col"), ("Rythme cardiaque fœtal", "Surveillance fœtale"), ("Température et pression artérielle", "Surveillance maternelle"))))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-031-01", "031-06", "seuils", "Accouchement", "unique", 3,
    "Délivrance spontanée : durée maximale admise après la naissance ?",
    ["30 minutes"],
    ["Expulsion du placenta", "Risque hémorragique"],
    "Délai",
    "Passé 30 minutes, même sans saignement, délivrance artificielle et révision utérine.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+30 minutes", "5 minutes", "10 minutes", "6 heures")))
C(Carte("v70-031-02", "031-06", "mecanismes", "Accouchement", "unique", 5,
    "Engagement du fœtus : quel repère osseux est franchi ?",
    ["Détroit supérieur"],
    ["Plus grand diamètre", "Bassin maternel"],
    "Mécanisme",
    "Le plus grand diamètre de la présentation passe le détroit supérieur ; descente et dégagement suivent.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+Détroit supérieur", "Détroit moyen", "Détroit inférieur", "Symphyse pubienne")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-031-03", "031-01", "signes", "Bassin maternel", "unique", 7,
    "Diamètre promonto-rétropubien : quelle valeur normale ?",
    ["≈ 10,5 à 11 cm"],
    ["Détroit supérieur", "Conjugué obstétrical"],
    "Sémiologie",
    "Bassin rétréci : < 10,5.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+≈ 10,5 à 11 cm", "≈ 5 cm", "≈ 7 cm", "≈ 18 cm")))
C(Carte("v70-031-04", "031-02", "signes", "Mobile fœtal", "unique", 7,
    "Sommet mal fléchi, orbite palpée au centre : quelle présentation ?",
    ["Front"],
    ["Pas d’accouchement par voie basse", "Diamètre maximal"],
    "Sémiologie",
    "Face : menton palpé.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+Front", "Face", "Occiput postérieur", "Siège")))
C(Carte("v70-031-05", "031-04", "signes", "Travail obstétrical", "unique", 7,
    "Contractions : au-delà de combien par 10 minutes parle-t-on d’hypercinésie ?",
    ["5"],
    ["Ocytocine à diminuer", "Rythme cardiaque fœtal"],
    "Nombre",
    "Norme : 3 à 5.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+5", "1", "2", "12")))
C(Carte("v70-031-06", "031-06", "signes", "Travail obstétrical", "unique", 7,
    "Décollement placentaire : quel signe quand on repousse l’utérus vers le haut ?",
    ["Le cordon ne remonte pas"],
    ["Globe utérin", "Main sus-pubienne"],
    "Sémiologie",
    "Puis efforts expulsifs.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+Le cordon ne remonte pas", "Le cordon remonte", "Le col se ferme", "L’utérus devient mou")))
C(Carte("v70-031-07", "031-08", "signes", "Accouchement", "unique", 7,
    "Travail : quelle dilatation marque l’entrée en phase active ?",
    ["5 à 6 cm"],
    ["Recommandation 2017", "Vitesse variable avant"],
    "Seuil",
    "Pas d’ocytocine avant sans raison.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+5 à 6 cm", "1 cm", "2 cm", "10 cm")))
C(Carte("v70-031-08", "031-12", "prises-en-charge", "Accouchement", "unique", 7,
    "Dystocie des épaules : quelle première manœuvre ?",
    ["Mac Roberts"],
    ["Hyperflexion des cuisses", "Pression sus-pubienne"],
    "Geste",
    "Puis Wood ou Jacquemier.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+Mac Roberts", "Forceps", "Ventouse", "Expression utérine")))
C(Carte("v70-031-09", "031-12", "sante-publique", "Accouchement", "unique", 7,
    "Efforts expulsifs chez la primipare : quelle durée au-delà de laquelle s’inquiéter ?",
    ["30 minutes"],
    ["Rythme fœtal surveillé", "Extraction instrumentale possible"],
    "Repère",
    "Descente passive : jusqu’à 2-3 h.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+30 minutes", "5 minutes", "3 heures", "12 heures")))
C(Carte("v70-031-10", "031-14", "signes", "Suites de couches", "unique", 7,
    "Tranchées après l’accouchement : quelle définition ?",
    ["Contractions utérines douloureuses"],
    ["Surtout la multipare, pendant la tétée", "48 heures"],
    "Sémiologie",
    "Paracétamol, ibuprofène possibles.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+Contractions utérines douloureuses", "Crevasses du sein", "Saignements abondants", "Douleurs du périnée")))
C(Carte("v70-031-11", "031-14", "signes", "Suites de couches", "unique", 7,
    "Après l’accouchement : quand débuter la rééducation du périnée ?",
    ["6 à 8 semaines"],
    ["Visite postnatale", "Avant les abdominaux"],
    "Délai",
    "Dix séances prises en charge.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+6 à 8 semaines", "6 mois", "3 jours", "2 ans")))
C(Carte("v70-031-12", "031-15", "medicaments", "Accouchement", "unique", 7,
    "Prévention de l’hémorragie de la délivrance : quel médicament ?",
    ["Ocytocine"],
    ["5 ou 10 UI", "Dégagement des épaules"],
    "Traitement",
    "Injection lente, IV ou IM.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+Ocytocine", "Acide folique", "Bétaméthasone", "Nifédipine")))
C(Carte("v70-031-13", "031-15", "sante-publique", "Accouchement", "unique", 7,
    "Accouchée RhD négatif, enfant positif : quel délai pour les anti-D ?",
    ["72 heures"],
    ["Kleihauer pour la dose", "Même si dose à 28 SA"],
    "Échéance",
    "Prévient la maladie hémolytique suivante.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+72 heures", "6 semaines", "1 mois", "10 jours")))
C(Carte("v70-031-14", "031-16", "medicaments", "Contraception du post-partum", "unique", 7,
    "Après un accouchement sans allaitement : quand la première ovulation est-elle possible ?",
    ["Dès le 21e jour"],
    ["Retour de couches vers 6-8 semaines", "Contraception avant"],
    "Délai",
    "Donc prescrire avant la sortie.",
    ("HAS · Contraception chez la femme en post-partum (fiche mémo 2013, actualisée 2019)", "https://www.has-sante.fr"), saisie=unique("+Dès le 21e jour", "Dès le 3e jour", "Après 6 mois", "Dès le 60e jour")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-031-15", "031-07", "signes", "Accouchement", "unique", 7,
    "Score de Bishop : quel élément l’examine en plus du col ?",
    ["Hauteur de la présentation"],
    ["Cinq items", "≥ 6 : favorable"],
    "Évaluation",
    "Dilatation, effacement, consistance, position.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+Hauteur de la présentation", "Rythme cardiaque", "Poids fœtal", "Couleur du liquide")))
C(Carte("v70-031-16", "031-10", "signes", "Accouchement", "unique", 7,
    "Variété postérieure : quelle conséquence sur le travail ?",
    ["Travail plus long, douleurs lombaires"],
    ["Fontanelle postérieure en arrière", "Rotation fréquente"],
    "Sémiologie",
    "Extraction plus fréquente.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+Travail plus long, douleurs lombaires", "Travail plus court", "Saignement constant", "Aucune")))
C(Carte("v70-031-17", "031-11", "complications", "Accouchement", "unique", 7,
    "Déchirure périnéale du 3e degré : quelle structure est atteinte ?",
    ["Sphincter anal"],
    ["LOSA", "Suture au bloc"],
    "Anatomie",
    "4e degré : muqueuse rectale.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+Sphincter anal", "Peau seule", "Vessie", "Muqueuse rectale")))
C(Carte("v70-031-18", "031-13", "signes", "Délivrance", "unique", 7,
    "Placenta sorti : quel examen ne pas oublier ?",
    ["Vérifier son intégrité"],
    ["Cotylédons, membranes", "Rétention : révision utérine"],
    "Exploration",
    "Et inspection du périnée.",
    ("CNGOF · Hémorragie du post-partum, recommandations pour la pratique clinique (2014)", "https://www.cngof.fr"), saisie=unique("+Vérifier son intégrité", "Le peser seulement", "Groupe sanguin du placenta", "Le congeler")))
C(Carte("v71-031-01", "031-04", "seuils", "Trop, c’est trop", "unique", 3,
    "Tocographie sous ocytocine : quel nombre de contractions en dix minutes ne pas dépasser ?",
    ["5"],
    ["Hypercinésie de fréquence", "Baisser l’ocytocine"],
    "Nombre",
    "On réduit ou on arrête l’ocytocine.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+5", "10", "15", "2")))
C(Carte("v71-031-02", "031-14", "seuils", "Le rendez-vous d’après", "unique", 1,
    "Visite postnatale obligatoire : à quelle échéance après la naissance ?",
    ["6 à 8 semaines"],
    ["Contraception", "Examen du périnée"],
    "Échéance",
    "On y aborde contraception, périnée et moral.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+6 à 8 semaines", "2 à 3 semaines", "4 à 5 mois", "9 à 10 jours")))
C(Carte("v71-031-03", "031-02", "signes", "Le menton contre le sternum", "unique", 2,
    "Présentation du sommet bien fléchie : quel diamètre franchit le détroit supérieur ?",
    ["Sous-occipito-bregmatique"],
    ["Environ 9,5 cm", "Repère : petite fontanelle"],
    "Diamètre",
    "Il mesure environ 9,5 cm, le plus petit.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+Sous-occipito-bregmatique", "Occipito-mentonnier maximal", "Fronto-occipital", "Bipariétal seul")))
C(Carte("v71-031-04", "031-02", "signes", "Celle qui ne passe pas", "unique", 2,
    "Racine du nez au centre du toucher vaginal : quelle présentation dystocique ?",
    ["Front"],
    ["Césarienne", "Diamètre de 13 cm"],
    "Présentation",
    "Elle impose une césarienne.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+Front", "Sommet", "Siège décomplété", "Face mento-antérieure")))
C(Carte("v71-031-05", "031-09", "signes", "Deux doigts, pas trois", "unique", 2,
    "Dilatation complète : quel signe au toucher affirme que la présentation a franchi le détroit supérieur ?",
    ["Signe de Farabeuf"],
    ["Espace réduit devant le sacrum", "Repère des épines sciatiques"],
    "Signe",
    "La tête occupe alors la concavité sacrée.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+Signe de Farabeuf", "Signe de Homans", "Signe de Chvostek", "Signe de Murphy")))
C(Carte("v71-031-06", "031-10", "signes", "Le dos du bébé à gauche", "unique", 2,
    "Présentation du sommet au détroit supérieur : quelle variété est la plus courante ?",
    ["Occipito-iliaque gauche antérieure"],
    ["Plus de la moitié des cas", "Rotation courte vers le pubis"],
    "Variété",
    "La rotation vers le pubis est alors courte.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+Occipito-iliaque gauche antérieure", "Occipito-iliaque droite antérieure", "Mento-iliaque gauche antérieure", "Sacro-iliaque gauche postérieure")))
C(Carte("v71-031-07", "031-10", "complications", "Mal au dos à chaque contraction", "unique", 2,
    "Fœtus regardant vers le pubis, péridurale non posée : que craindre pour la suite de l’accouchement ?",
    ["Travail plus long, douleurs lombaires"],
    ["Grande rotation nécessaire", "Extraction instrumentale plus fréquente"],
    "Conséquence",
    "Une extraction instrumentale est plus souvent nécessaire.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+Travail plus long, douleurs lombaires", "Expulsion en quelques minutes", "Hémorragie avant la naissance", "Rupture prématurée des membranes")))
C(Carte("v71-031-08", "031-16", "mecanismes", "Fertile avant de le savoir", "unique", 2,
    "Mère qui n’allaite pas : à partir de quel moment peut-elle ovuler de nouveau ?",
    ["Dès le 21e jour"],
    ["Avant le retour de couches", "Contraception à prévoir"],
    "Moment",
    "L’ovulation précède le retour de couches.",
    ("HAS · Contraception chez la femme en post-partum (fiche mémo 2013, actualisée 2019)", "https://www.has-sante.fr"), saisie=unique("+Dès le 21e jour", "Dès le 3e jour", "Après 3 mois", "Après 6 mois")))
C(Carte("v71-031-09", "031-15", "seuils", "Avant de rejoindre la chambre", "unique", 1,
    "Combien de temps l’accouchée reste-t-elle surveillée en salle de naissance ?",
    ["2 heures"],
    ["Globe utérin vérifié", "Pertes mesurées"],
    "Durée",
    "La plupart des hémorragies surviennent pendant ce temps.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+2 heures", "20 minutes", "6 heures", "12 heures")))
C(Carte("v71-031-10", "031-15", "prises-en-charge", "Le gâteau est-il entier ?", "unique", 1,
    "Délivrance faite : que contrôle la sage-femme sur la table ?",
    ["Intégrité du placenta"],
    ["Cotylédons un par un", "Sinon, révision utérine"],
    "Contrôle",
    "Un fragment retenu empêche l’utérus de se contracter.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+Intégrité du placenta", "Groupe sanguin du cordon", "Volume du liquide amniotique", "Poids des membranes")))
C(Carte("v71-031-11", "031-15", "seuils", "Lire la poche de recueil", "unique", 1,
    "Sac de recueil après l’accouchement : quelle perte fait parler d’hémorragie ?",
    ["≥ 500 mL"],
    ["Dans les 24 heures", "Quelle que soit la voie"],
    "Volume",
    "La forme sévère commence au double de ce volume.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+≥ 500 mL", "≥ 100 mL", "≥ 250 mL", "≥ 2 000 mL")))
C(Carte("v71-031-12", "031-15", "medicaments", "La seringue des épaules", "unique", 1,
    "Quelle injection au dégagement des épaules prévient l’hémorragie ?",
    ["Ocytocine"],
    ["5 ou 10 UI", "Intraveineuse lente ou intramusculaire"],
    "Médicament",
    "Elle renforce la rétraction de l’utérus après la naissance.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+Ocytocine", "Vitamine K", "Sulfate de magnésium", "Héparine")))
C(Carte("v71-031-13", "031-15", "seuils", "Avant de quitter la maternité", "unique", 1,
    "Kleihauer fait, enfant Rhésus positif : dans quel délai injecter la mère ?",
    ["72 heures"],
    ["Dose guidée par le Kleihauer", "Prévient l’immunisation"],
    "Délai",
    "Une injection plus tardive garde un intérêt jusqu’à 30 jours.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+72 heures", "6 heures", "7 jours", "28 jours")))
C(Carte("v71-031-14", "031-08", "seuils", "Quand le col s’ouvre plus vite", "unique", 7,
    "À partir de quelle ouverture du col la dilatation s’accélère-t-elle ?",
    ["5 à 6 cm"],
    ["Phase de latence terminée", "Partogramme"],
    "Ouverture",
    "Avant ce stade, une progression lente est normale.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+5 à 6 cm", "1 à 2 cm", "3 à 4 cm", "8 à 9 cm")))
C(Carte("v71-031-15", "031-06", "signes", "Juste avant le placenta", "unique", 7,
    "Délivrance : quel test montre que le placenta est décollé ?",
    ["Le cordon ne remonte pas"],
    ["Main au-dessus du pubis", "Fond utérin refoulé"],
    "Signe",
    "On ne tire jamais avant ce signe.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 31 Accouchement, délivrance et suites de couches ; RPC prévention de la protraction du travail (2020)", "https://www.cngof.fr"), saisie=unique("+Le cordon ne remonte pas", "Le cordon change de couleur", "Le cordon bat encore", "Le cordon se raccourcit")))
