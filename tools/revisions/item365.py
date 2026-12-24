"""Item 365 · Surveillance d’un malade sous plâtre ou résine."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

SOFCOT = ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr")
SFAR = ("SFAR 2011 · Prévention de la maladie thromboembolique veineuse périopératoire et immobilisation du membre inférieur", "https://sfar.org")

LOT = Lot(items=[365], theme={365: "rhumato"}, icone={365: "joint"}, etiquette={365: "Plâtre et résine"})
C = LOT.cartes.append

C(Carte("plat-principes", "365-01", "prises-en-charge", "Réalisation d’une contention plâtrée", "multi", 1,
    "Quels principes respecter lors de la confection d’un plâtre ?",
    ["Prendre les articulations sus et sous-jacentes, matelasser, position de fonction, ne pas serrer"],
    ["Étendue de l’immobilisation", "Points d’appui"],
    "Principes",
    "Une contention plâtrée ou en résine immobilise l’articulation sus et sous-jacente au foyer, en position de fonction (sauf impératif de réduction), sur un jersey et un matelassage protégeant les saillies osseuses, sans compression circulaire. Sur un membre traumatisé récent ou œdématié, on préfère une attelle ou un plâtre fendu. On vérifie la vascularisation et la sensibilité en aval après la pose, et on contrôle la réduction par radiographie.",
    SOFCOT, saisie=multiple("+Immobiliser les articulations sus et sous-jacentes", "+Matelasser les saillies osseuses", "+Position de fonction", "+Plâtre fendu si œdème important", "Plâtre circulaire serré", "Immobiliser en hyperextension")))
C(Carte("plat-douleur", "365-02", "etiologies", "Causes de douleur sous plâtre", "multi", 1,
    "Quelles causes évoquer devant une douleur sous plâtre ?",
    ["Syndrome des loges, compression, ischémie, thrombose, déplacement, infection"],
    ["Toute douleur", "Urgence"],
    "Douleurs sous plâtre",
    "Toute douleur sous plâtre est une complication jusqu’à preuve du contraire : plâtre trop serré sur un œdème, syndrome des loges, ischémie artérielle, compression nerveuse ou point d’appui (escarre), thrombose veineuse profonde, déplacement secondaire de la fracture, infection (plaie ou matériel), syndrome douloureux régional complexe. Une douleur ne doit jamais être simplement calmée par des antalgiques sans examen.",
    SOFCOT, saisie=multiple("+Syndrome des loges", "+Compression par un plâtre trop serré", "+Thrombose veineuse profonde", "+Escarre sur un point d’appui", "+Déplacement secondaire", "Consolidation normale de la fracture")))
C(Carte("plat-prevention", "365-03", "prises-en-charge", "Prévention des complications", "truefalse", 1,
    "Prévention des complications à la pose d’une contention : vrai ou faux ?",
    ["Surélévation, mobilisation des extrémités, thromboprophylaxie selon le risque"],
    ["HBPM", "Surélévation"],
    "Prévention",
    "Prévention : pose sans compression, plâtre fendu ou attelle sur membre œdématié, matelassage des saillies, surélévation du membre, mobilisation active des doigts ou des orteils, contrôle clinique à 24-48 heures, information écrite du patient. Pour une immobilisation du membre inférieur, une thromboprophylaxie par HBPM est indiquée selon les facteurs de risque (âge, antécédent thromboembolique, cancer, obésité, contraception œstroprogestative, immobilisation prolongée).",
    SFAR, saisie=vrai_faux("V Le membre est surélevé | Le membre est maintenu en déclive", "V Le patient mobilise activement ses doigts ou orteils | Le patient garde ses doigts ou orteils immobiles", "V Une HBPM se discute sous plâtre du membre inférieur | Une HBPM est contre-indiquée sous plâtre", "F La thromboprophylaxie est inutile sous plâtre cruropédieux | La thromboprophylaxie se discute sous plâtre cruropédieux", "F Un contrôle n’est nécessaire qu’à l’ablation du plâtre | Un contrôle précoce du plâtre est nécessaire")))
C(Carte("plat-noms", "365-04", "prises-en-charge", "Dénominations des contentions", "match", 2,
    "Associe chaque contention à son étendue.",
    ["BABP : bras à main ; manchette : avant-bras à main ; botte : jambe et pied ; cruropédieux : cuisse à pied"],
    ["BABP", "Botte"],
    "Dénominations",
    "Plâtre brachio-antébrachio-palmaire (BABP) : du bras à la paume, coude inclus. Manchette (antébrachio-palmaire) : de l’avant-bras à la paume. Botte (jambe-pied) : sous le genou jusqu’aux orteils. Plâtre cruropédieux : de la cuisse au pied. Genouillère (cruro-malléolaire) : de la cuisse aux chevilles, genou immobilisé. S’y ajoutent les attelles, minerves et corsets.",
    SOFCOT, saisie=appariement(("Plâtre BABP", "Du bras à la paume"), ("Manchette", "De l’avant-bras à la paume"), ("Botte", "De sous le genou au pied"), ("Plâtre cruropédieux", "De la cuisse au pied"))))
C(Carte("plat-conseils", "365-05", "prises-en-charge", "Conseils au porteur d’un plâtre", "multi", 1,
    "Quels signes doivent faire consulter en urgence un patient plâtré ?",
    ["Douleur croissante, fourmillements, froideur, doigts bleus ou gonflés, fièvre"],
    ["Fiche de surveillance", "Ne pas attendre"],
    "Conseils",
    "On remet une fiche de surveillance : surélever le membre, bouger les doigts ou les orteils, ne pas mouiller le plâtre, ne rien glisser dessous, ne pas conduire ; consulter en urgence en cas de douleur croissante ou non calmée, de fourmillements, d’engourdissement, de faiblesse des doigts, de froideur, de pâleur ou de cyanose, d’œdème des extrémités, de plâtre trop serré, de fièvre, d’écoulement ou d’odeur, de douleur du mollet ou d’essoufflement.",
    SOFCOT, saisie=multiple("+Douleur croissante", "+Fourmillements des doigts", "+Doigts froids et bleutés", "+Douleur du mollet", "Démangeaisons modérées sous le plâtre", "Légère humidité du bord")))
C(Carte("plat-depistage", "365-06", "signes", "Dépister une complication sous plâtre", "multi", 1,
    "Comment examiner un patient plâtré qui consulte pour douleur ?",
    ["Coloration, chaleur, pouls capillaire, sensibilité, motricité, étirement passif des extrémités"],
    ["Syndrome des loges", "Vascularisation"],
    "Dépistage",
    "Examen des extrémités : coloration, chaleur, œdème, temps de recoloration capillaire, sensibilité et motricité des doigts ou orteils, douleur à l’étirement passif (syndrome des loges), pouls si accessibles ; recherche d’un point douloureux localisé (escarre), d’une odeur ou d’un écoulement (infection), d’une douleur ou d’un œdème du mollet (thrombose), d’une dyspnée (embolie). En cas de doute, on fend ou on retire le plâtre pour examiner, et on fait une radiographie de contrôle.",
    SOFCOT, saisie=multiple("+Temps de recoloration capillaire", "+Douleur à l’étirement passif des doigts", "+Sensibilité des extrémités", "+Recherche d’une douleur du mollet", "Attendre la consultation programmée", "Ablation du plâtre par le patient")))
C(Carte("plat-urgence", "365-07", "prises-en-charge", "Conduite en urgence", "order", 1,
    "Classe les gestes devant une douleur sous plâtre avec troubles sensitifs.",
    ["Fendre le plâtre jusqu’à la peau, réexaminer, imagerie ou chirurgie si persistance"],
    ["Fendre", "Jusqu’à la peau"],
    "Grands principes",
    "Devant une complication suspectée : fendre immédiatement le plâtre sur toute sa longueur, y compris jersey et coton jusqu’à la peau (bivalve), ou le retirer ; positionner le membre à hauteur du cœur ; réexaminer après quelques minutes ; si les signes persistent, bilan urgent (Doppler, mesure des pressions des loges, radiographie) et avis chirurgical (aponévrotomie, revascularisation). Le délai conditionne le pronostic.",
    SOFCOT, saisie=ordre("Fendre le plâtre jusqu’à la peau", "Placer le membre à hauteur du cœur", "Réexaminer le membre", "Examens et avis chirurgical urgent si persistance")))
C(Carte("plat-ischemie", "365-08", "prises-en-charge", "Ischémie de membre sous contention", "single", 2,
    "Main froide et pâle, pouls radial absent sous BABP : premier geste ?",
    ["Ouvrir immédiatement le plâtre"],
    ["Revascularisation", "Délai"],
    "Ischémie",
    "Une ischémie sous contention impose l’ouverture immédiate du plâtre (fente jusqu’à la peau) et la vérification d’une recoloration. En l’absence de récupération rapide : bilan vasculaire en urgence (Doppler, angioscanner, sans retarder la chirurgie) et revascularisation chirurgicale ; réduction d’un éventuel déplacement fracturaire comprimant l’artère (supracondylienne de l’enfant). Le pronostic dépend du délai d’ischémie (lésions irréversibles après 6 heures).",
    SOFCOT, saisie=unique("+Ouvrir immédiatement le plâtre", "Prescrire un antalgique et surveiller", "Demander une radiographie d’abord", "Surélever fortement le membre")))
C(Carte("plat-loges", "365-09", "prises-en-charge", "Syndrome des loges sous plâtre", "truefalse", 2,
    "Syndrome des loges sous plâtre : vrai ou faux ?",
    ["Douleur à l’étirement passif, pouls conservés, aponévrotomie urgente"],
    ["Pouls présents", "Aponévrotomie"],
    "Syndrome des loges",
    "Le syndrome des loges associe une douleur intense, disproportionnée, majorée à l’étirement passif des muscles de la loge, une tension de la loge, puis des paresthésies et un déficit moteur ; les pouls restent longtemps présents. Le diagnostic est clinique, aidé si besoin par la mesure des pressions intramusculaires. Traitement : ablation du plâtre, membre à hauteur du cœur (pas de surélévation excessive), puis aponévrotomie de décharge en urgence si les signes persistent.",
    SOFCOT, saisie=vrai_faux("V La douleur augmente à l’étirement passif | La douleur diminue à l’étirement passif", "V Les pouls peuvent rester présents | Les pouls sont abolis par définition", "V Le traitement est une aponévrotomie urgente | Le traitement est une surveillance simple", "F La présence des pouls élimine le diagnostic | La présence des pouls n’élimine pas le diagnostic", "F Il faut surélever fortement le membre | Il ne faut pas surélever fortement le membre")))
C(Carte("plat-tvp", "365-10", "prises-en-charge", "Thrombose veineuse sous contention", "single", 2,
    "Douleur du mollet sous botte plâtrée avec fébricule : conduite ?",
    ["Écho-Doppler veineux et anticoagulation curative si thrombose"],
    ["Fenêtre", "Traitement anticoagulant"],
    "Complication de l’immobilisation",
    "Une thrombose veineuse profonde sous plâtre se manifeste par une douleur du mollet, un œdème des orteils, une fébricule ou une tachycardie, parfois une embolie pulmonaire révélatrice. On réalise un écho-Doppler veineux (après ouverture ou fenêtrage du plâtre) et, si la thrombose est confirmée, une anticoagulation curative ; la contention est adaptée (plâtre refait ou remplacé). Toute dyspnée sous plâtre doit faire évoquer une embolie pulmonaire.",
    SFAR, saisie=unique("+Écho-Doppler, anticoagulation si TVP", "Antalgique et contrôle au plâtrier dans 1 semaine", "Ablation définitive de l’immobilisation", "D-dimères sans imagerie")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "plat-douleur": "edn-365-02-v58",
    "plat-principes": "lot-365-01",
    "plat-prevention": "lot-365-03",
    "plat-noms": "lot-365-04",
    "plat-conseils": "lot-365-05",
    "plat-depistage": "lot-365-06",
    "plat-urgence": "lot-365-07",
    "plat-ischemie": "lot-365-08",
    "plat-loges": "lot-365-09",
    "plat-tvp": "lot-365-10"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("plat-v-loges", "365-06", "complications", "Complication sous plâtre", "single", 6,
    "Plâtre de jambe, douleur croissante à l’étirement passif des orteils. Évoquer ?",
    ["Syndrome des loges"],
    ["Aponévrose", "Ischémie", "Fasciotomie"],
    "Urgence absolue",
    "Dépistage d’une complication sous plâtre : douleur croissante, coloration, chaleur, pouls capillaire, sensibilité et motricité des extrémités. Une douleur à l’étirement passif des muscles évoque un syndrome des loges : fendre le plâtre, mesurer les pressions, aponévrotomie en urgence.",
    SOFCOT, saisie=unique("+Syndrome des loges", "Déplacement", "Escarre talonnière", "Phlébite surale")))
C(Carte("plat-v-princ", "365-01", "prises-en-charge", "Principes d’une contention", "truefalse", 6,
    "Confection d’une contention plâtrée ou résine : vrai ou faux ?",
    ["Articulations voisines, matelassage, position"],
    ["Au-dessus", "Coton", "Fonction"],
    "Règles",
    "Principes : immobiliser les articulations sus- et sous-jacentes, matelasser les reliefs osseux, position de fonction (ou position de réduction), contention ni trop serrée ni trop lâche, extrémités visibles, consignes écrites au patient et contrôle à 24-48 h.",
    SOFCOT, saisie=vrai_faux("V On immobilise les articulations sus- et sous-jacentes | On laisse libres les articulations voisines",
                             "V Les reliefs osseux sont matelassés | Les reliefs osseux sont laissés nus",
                             "F Un plâtre serré prévient le déplacement | Un plâtre serré expose à la compression")))
C(Carte("plat-v-hbpm", "365-03", "medicaments", "Prévention sous contention", "single", 6,
    "Plâtre du membre inférieur, appui interdit, facteurs de risque. Prévention à prescrire ?",
    ["HBPM préventive"],
    ["Thrombose", "Immobilisation", "Sous-cutané"],
    "Selon le risque",
    "Prévention des complications à la pose : surélévation du membre, mobilisation des extrémités, consignes de surveillance (douleur, couleur, sensibilité), prévention thromboembolique par anticoagulant (HBPM) en cas d’immobilisation du membre inférieur sans appui selon les facteurs de risque.",
    SFAR, saisie=unique("+HBPM préventive", "Aspirine à dose antalgique", "Antibiotique prophylactique", "AINS à titre préventif")))
C(Carte("plat-v-urg", "365-07", "prises-en-charge", "Urgence sous plâtre", "single", 6,
    "Douleur et troubles sensitifs sous un plâtre. Premier geste ?",
    ["Fendre le plâtre"],
    ["Jusqu’à la peau", "Libérer", "Bivalve"],
    "Avant tout examen",
    "Douleur sous plâtre avec troubles sensitifs ou circulatoires : fendre le plâtre et le matelassage jusqu’à la peau sur toute la longueur, réexaminer, radiographie de contrôle, recherche d’un syndrome des loges ou d’une thrombose ; ne jamais se contenter d’antalgiques.",
    SOFCOT, saisie=unique("+Fendre le plâtre", "Antalgiques et surveillance", "Radiographie de contrôle", "Surélévation simple")))
C(Carte("plat-v-cause", "365-02", "etiologies", "Douleurs sous plâtre", "truefalse", 6,
    "Causes de douleur sous plâtre : vrai ou faux ?",
    ["Loges, compression, thrombose, déplacement"],
    ["Pression", "Veine", "Foyer"],
    "Étiologies",
    "Douleurs sous plâtre : syndrome des loges, compression ou plâtre trop serré, ischémie, thrombose veineuse profonde, déplacement secondaire de la fracture, escarre, infection (plaie, matériel), syndrome douloureux régional complexe.",
    SOFCOT, saisie=vrai_faux("V Un déplacement secondaire peut causer une douleur | Un déplacement secondaire est indolore",
                             "V Une thrombose veineuse peut se révéler par une douleur | Une thrombose veineuse se révèle sans douleur",
                             "F Une escarre sous plâtre ne fait pas mal | Une escarre sous plâtre peut faire mal")))
C(Carte("plat-w-sdl", "365-06", "complications", "Complication sous plâtre", "single", 6,
    "Douleur croissante sous plâtre, aggravée à l’étirement passif des doigts : diagnostic ?",
    ["Syndrome des loges"],
    ["Pression", "Muscles", "Urgence"],
    "Ischémie musculaire",
    "Une douleur intense, croissante, non calmée, aggravée par l’étirement passif, avec troubles sensitifs, évoque un syndrome des loges : ouverture du plâtre en urgence, aponévrotomie si besoin.",
    SOFCOT, saisie=unique("+Syndrome des loges", "Algodystrophie", "Escarre", "Allergie cutanée")))
C(Carte("plat-w-principes", "365-01", "methodologie", "Contention plâtrée", "single", 6,
    "Règle d’immobilisation d’une fracture diaphysaire par plâtre ?",
    ["Articulations sus- et sous-jacentes"],
    ["Immobilisation", "Prise", "Stabilité"],
    "Prise de part et d’autre du foyer",
    "Une contention efficace immobilise les articulations sus- et sous-jacentes au foyer, en position de fonction, avec un rembourrage des saillies osseuses, sans compression.",
    SOFCOT, saisie=unique("+Articulations sus- et sous-jacentes", "Foyer de fracture isolé", "Articulation sous-jacente", "Membre entier")))
C(Carte("plat-w-prev-tvp", "365-03", "medicaments", "Prévention des complications", "single", 6,
    "Plâtre du membre inférieur avec appui interdit chez l’adulte : prévention à discuter ?",
    ["Anticoagulation préventive"],
    ["Thrombose", "Immobilisation", "HBPM"],
    "Maladie thromboembolique",
    "L’immobilisation plâtrée du membre inférieur expose à la thrombose veineuse : une anticoagulation préventive (HBPM) est discutée selon les facteurs de risque et l’absence d’appui.",
    SFAR, saisie=unique("+Anticoagulation préventive", "Antibiothérapie prophylactique", "Corticothérapie", "Aspirine à forte dose pendant trois mois")))
C(Carte("plat-w-urg", "365-07", "prises-en-charge", "Complication sous plâtre en urgence", "single", 6,
    "Plâtre trop serré avec doigts froids et bleus : premier geste ?",
    ["L’ouvrir sur toute sa longueur"],
    ["Bivalve", "Décompression", "Circulation"],
    "Libérer la compression",
    "Devant une compression sous plâtre (doigts froids, cyanosés, douloureux), le plâtre est fendu sur toute sa longueur jusqu’à la peau, puis réévaluation ; chirurgie si syndrome des loges.",
    SOFCOT, saisie=unique("+L’ouvrir sur toute sa longueur", "Antalgiques et surveillance", "Surélever et attendre", "Prescrire un AINS et revoir à 48 heures")))
C(Carte("plat-w-etio", "365-02", "etiologies", "Douleurs sous plâtre", "single", 6,
    "Douleur localisée sous plâtre en regard d’une saillie osseuse après 5 jours : cause ?",
    ["Escarre"],
    ["Talon", "Malléole", "Appui"],
    "Point de compression",
    "Causes de douleur sous plâtre : syndrome des loges, compression, escarre (saillies osseuses), thrombose veineuse, déplacement secondaire, infection, algodystrophie.",
    SOFCOT, saisie=unique("+Escarre", "Syndrome des loges", "Fracture de fatigue", "Phlébite superficielle du membre opposé")))
C(Carte("plat-w-conseils", "365-05", "prises-en-charge", "Conseils au porteur d’un plâtre", "single", 6,
    "Conseil à donner au porteur d’un plâtre du membre supérieur ?",
    ["Surélever le membre"],
    ["Œdème", "Doigts", "Mobiliser"],
    "Prévention de l’œdème",
    "Conseils : surélever le membre, mobiliser les doigts ou orteils, ne pas mouiller ni glisser d’objet, consulter en urgence en cas de douleur croissante, doigts froids, bleus ou insensibles.",
    SOFCOT, saisie=unique("+Surélever le membre", "Mouiller le plâtre", "Glisser un objet dessous", "Garder le membre pendant")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("plat-s-urg1", "365-07", "prises-en-charge", "Après ouverture", "single", 5,
    "Douleur sous plâtre persistant après ouverture complète : suspicion ?",
    ["Syndrome des loges"],
    ["Pressions", "Aponévrotomie", "Ischémie"],
    "Urgence",
    "Complication sous plâtre : fendre le plâtre et les bandes jusqu’à la peau, réexaminer après quelques minutes ; si la douleur persiste, suspecter un syndrome des loges (mesure des pressions des loges, aponévrotomie en urgence) ; le délai conditionne le pronostic.",
    SOFCOT, saisie=unique("+Syndrome des loges", "Douleur psychogène", "Allergie au plâtre", "Cal vicieux")))
C(Carte("plat-s-urg2", "365-07", "complications", "Thrombose", "single", 5,
    "Plâtre de jambe, mollet douloureux sous l’immobilisation : complication à rechercher ?",
    ["Thrombose veineuse profonde"],
    ["Écho-doppler", "Immobilisation", "Anticoagulation"],
    "Complication",
    "Complications sous plâtre : compression (fendre), syndrome des loges, thrombose veineuse profonde (immobilisation du membre inférieur : prévention selon le risque), escarre, déplacement secondaire.",
    SFAR, saisie=unique("+Thrombose veineuse profonde", "Crampe banale", "Entorse associée", "Arthrite septique")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("plat-j-dep1", "365-06", "complications", "Plâtre : conduite si doute", "single", 5,
    "Douleur sous plâtre avec doute sur une compression : premier geste ?",
    ["Fendre ou retirer le plâtre"],
    ["Ischémie", "Examen"],
    "Urgence",
    "Toute douleur sous plâtre est une complication jusqu’à preuve du contraire : examen des extrémités (coloration, chaleur, pouls, sensibilité, motricité), recherche d’un point douloureux localisé (escarre), et au moindre doute on fend ou retire le plâtre pour examiner.",
    SOFCOT, saisie=unique("+Fendre ou retirer le plâtre", "Antalgique et contrôle à 48 h", "Surélever le membre et attendre", "Radiographie avant de toucher au plâtre")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("plat-d-dl1", "365-02", "complications", "Douleur sous plâtre", "single", 4,
    "Douleur sous plâtre : attitude ?",
    ["Complication jusqu’à preuve du contraire"],
    ["Examen", "Antalgiques"],
    "Principe",
    "Toute douleur sous plâtre est une complication jusqu’à preuve du contraire ; une douleur ne doit pas être simplement calmée par des antalgiques sans examen. Causes : plâtre trop serré, syndrome des loges, thrombose veineuse, compression sur saillies osseuses (escarre), déplacement secondaire, infection sur matériel, syndrome douloureux régional complexe (algodystrophie).",
    SOFCOT, saisie=unique("+Complication jusqu’à preuve du contraire", "Douleur banale de consolidation", "Effet normal du plâtre neuf", "Anxiété à rassurer par téléphone")))
C(Carte("plat-d-dl2", "365-02", "complications", "Escarre sous plâtre", "single", 5,
    "Douleur localisée sous plâtre en regard d’une malléole : cause ?",
    ["Compression d’une saillie"],
    ["Escarre", "Fenêtre"],
    "Cause",
    "Douleur localisée en regard d’une saillie osseuse : escarre débutante ; fenêtre ou réfection du plâtre.",
    SOFCOT, saisie=unique("+Compression d’une saillie", "Syndrome des loges diffus", "Thrombose veineuse distale", "Algodystrophie tardive")))
C(Carte("plat-d-cons1", "365-05", "prises-en-charge", "Conseils au porteur de plâtre", "multi", 4,
    "Plâtre : consignes au patient ?",
    ["Surélever, mobiliser les orteils, ne pas mouiller, consulter si douleur"],
    ["Fiche", "Surveillance"],
    "Consignes",
    "On remet une fiche de surveillance : surélever le membre, mobiliser les extrémités, ne pas mouiller le plâtre, ne rien glisser dessous ; consulter en urgence en cas de douleur, de signes de plâtre trop serré (doigts froids, bleus, fourmillements), d’œdème des extrémités, de fièvre, d’odeur ou d’écoulement.",
    SOFCOT, saisie=multiple("+Surélever le membre", "+Ne pas mouiller le plâtre", "+Consulter si fourmillements", "Glisser une aiguille pour se gratter", "Marcher en appui dès le premier jour")))
C(Carte("plat-d-cons2", "365-05", "complications", "Plâtre trop serré", "multi", 5,
    "Signes de plâtre trop serré ?",
    ["Doigts froids, bleus, fourmillements, œdème"],
    ["Ischémie", "Compression"],
    "Alerte",
    "Extrémités froides, cyanosées, œdématiées, fourmillements, douleur croissante : fendre le plâtre en urgence.",
    SOFCOT, saisie=multiple("+Doigts froids", "+Fourmillements", "+Œdème des extrémités", "Démangeaisons légères", "Plâtre sec au toucher")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("plat-m-tvp1", "365-10", "prises-en-charge", "Thrombose sous plâtre", "truefalse", 5,
    "Thrombose veineuse sous plâtre : vrai ou faux ?",
    ["Évaluer"],
    ["Dyspnée", "Écho-doppler"],
    "Urgence",
    "Signes : douleur, œdème des orteils, parfois embolie pulmonaire révélatrice ; une dyspnée sous plâtre doit faire évoquer une embolie pulmonaire ; écho-doppler après ouverture ou fenêtrage du plâtre ; anticoagulation curative ; la contention est adaptée.",
    SOFCOT, saisie=vrai_faux("V Dyspnée sous plâtre : évoquer une embolie | Dyspnée sous plâtre : évoquer une anxiété", "V Œdème des orteils évocateur | Œdème des orteils rassurant", "V Écho-doppler après fenêtrage | Écho-doppler à travers le plâtre fermé")))
C(Carte("plat-m-isc1", "365-08", "prises-en-charge", "Ischémie sous plâtre", "order", 5,
    "Ischémie sous contention : ordonner la conduite",
    ["Ordonner"],
    ["Délai", "Pouls"],
    "Urgence",
    "Ouverture immédiate du plâtre sur toute sa longueur ; réévaluation des pouls ; réduction d’un éventuel déplacement fracturaire comprimant l’artère ; en l’absence de récupération rapide : bilan vasculaire en urgence ; lésions irréversibles après 6 heures.",
    SOFCOT, saisie=ordre("Ouvrir le plâtre", "Réévaluer les pouls", "Réduire la fracture", "Bilan vasculaire")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("plat-t-pose1", "365-01", "prises-en-charge", "Réalisation d’une contention", "truefalse", 3,
    "Plâtre : articulations prises, plâtre fendu, contrôle ?",
    ["Évaluer"],
    ["Articulations", "Radiographie"],
    "Principes",
    "Prendre les articulations sus- et sous-jacentes, contention ni trop serrée ni trop lâche, en position de fonction sauf impératif de réduction, matelassage ; sur un membre traumatisé récent, attelle ou plâtre fendu ; on vérifie la coloration, la chaleur, la mobilité et la sensibilité en aval après la pose et on contrôle la réduction par radiographie ; contrôle à 24-48 h.",
    SOFCOT, saisie=vrai_faux("V Articulations sus- et sous-jacentes incluses | Articulations adjacentes libres", "V Plâtre fendu sur membre traumatisé récent | Plâtre circulaire serré d’emblée", "V Radiographie de contrôle | Pas de radiographie après réduction")))
C(Carte("plat-t-comp1", "365-03", "prises-en-charge", "Prévention des complications du plâtre", "multiple", 3,
    "Prévention des complications d’un plâtre ?",
    ["Matelassage des saillies", "Contrôle à 24-48 heures", "Information écrite du patient", "Surélévation du membre"],
    ["Compression", "Œdème"],
    "Prévention",
    "Prévention des complications à la pose : pose sans compression, matelassage des saillies osseuses, attelle sur membre œdématié, surélévation, contrôle clinique à 24-48 heures, information écrite du patient sur les signes d’alerte (douleur, œdème, troubles de sensibilité), anticoagulation préventive selon le risque.",
    SOFCOT, saisie=multiple("+Matelassage des saillies", "+Contrôle à 24-48 heures", "+Information écrite du patient", "+Surélévation du membre", "Plâtre circulaire serré", "Membre déclive")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("plat-o-log1", "365-09", "prises-en-charge", "Syndrome des loges : conduite", "order", 3,
    "Syndrome des loges suspecté sous plâtre : étapes ?",
    ["Ouvrir le plâtre", "Réévaluer la clinique", "Mesurer les pressions si doute", "Aponévrotomie en urgence"],
    ["Ischémie", "Fasciotomie"],
    "Conduite",
    "Signes : douleur intense majorée à l’étirement passif des muscles de la loge, tension de la loge, puis paresthésies, puis déficit moteur ; pouls conservé. Conduite : ouvrir le plâtre ou les pansements, réévaluer, aidé si besoin par la mesure des pressions intramusculaires, puis aponévrotomie de décharge en urgence si les signes persistent.",
    SOFCOT, saisie=ordre("Ouvrir le plâtre", "Réévaluer la clinique", "Mesurer les pressions si doute", "Aponévrotomie en urgence")))
C(Carte("plat-o-log2", "365-09", "signes", "Syndrome des loges : signe précoce", "unique", 3,
    "Syndrome des loges : signe le plus précoce ?",
    ["Douleur à l’étirement passif"],
    ["Loge", "Pression"],
    "Précoce",
    "La douleur intense, majorée à l’étirement passif des muscles de la loge, est le signe le plus précoce ; viennent ensuite la tension de la loge, les paresthésies puis le déficit moteur ; l’abolition du pouls est tardive et inconstante.",
    SFAR, saisie=unique("+Douleur à l’étirement passif", "Abolition du pouls distal en aval de la loge", "Déficit moteur complet", "Nécrose cutanée")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("plat-l-den1", "365-04", "prises-en-charge", "Dénominations des contentions", "match", 3,
    "Contention et segment immobilisé : appariez.",
    ["Appariement"],
    ["Plâtre", "Immobilisation"],
    "Dénominations",
    "Plâtre brachio-antébrachio-palmaire : bras, avant-bras et main, coude inclus. Manchette (antébrachio-palmaire) : avant-bras et poignet, coude libre. Botte : jambe et pied. Cruro-malléolaire (genouillère plâtrée) : cuisse à la cheville. S’y ajoutent les attelles, les colliers et minerves.",
    SOFCOT, saisie=appariement(("Brachio-antébrachio-palmaire", "Coude inclus"), ("Manchette antébrachio-palmaire", "Coude libre"), ("Cruro-malléolaire", "Cuisse à la cheville"), ("Botte", "Jambe et pied"))))

# --- couverture 2026-12 (vague 23) ---
C(Carte("plat-p-dep1", "365-06", "complications", "Douleur sous plâtre", "truefalse", 3,
    "Complication sous plâtre : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Immobilisation", "Douleur"],
    "Dépistage",
    "Toute douleur sous plâtre est une complication jusqu’à preuve du contraire : examen des extrémités, recherche d’un point douloureux localisé (escarre) ; au moindre doute on fend le plâtre jusqu’à la peau et on fait une radiographie de contrôle.",
    SOFCOT, saisie=vrai_faux("V Douleur : complication jusqu’à preuve du contraire | Douleur : normale les premiers jours", "V Au moindre doute on fend | Au moindre doute antalgiques et attente", "V Radiographie de contrôle | Pas de radiographie après ouverture")))
C(Carte("plat-p-urg1", "365-07", "prises-en-charge", "Syndrome des loges sous plâtre", "order", 4,
    "Syndrome des loges suspecté sous plâtre : ordonnez la conduite.",
    ["Fendre le plâtre et le matelassage", "Réexaminer après quelques minutes", "Mesure des pressions des loges", "Aponévrotomie si confirmé"],
    ["Immobilisation", "Urgence"],
    "Urgence",
    "Devant une complication suspectée : fendre le plâtre et le matelassage jusqu’à la peau sur toute la longueur, réexaminer après quelques minutes, mesure des pressions des loges si doute, aponévrotomie en urgence ; le délai conditionne le pronostic.",
    SOFCOT, saisie=ordre("Fendre le plâtre et le matelassage", "Réexaminer après quelques minutes", "Mesure des pressions des loges", "Aponévrotomie si confirmé")))
C(Carte("plat-p-urg2", "365-07", "medicaments", "Thromboprophylaxie sous plâtre", "unique", 3,
    "Immobilisation plâtrée du membre inférieur : prévention à discuter ?",
    ["Anticoagulation"],
    ["Immobilisation", "Veines"],
    "Prévention",
    "Une immobilisation du membre inférieur expose à la thrombose veineuse : anticoagulation préventive selon le risque (HBPM), mobilisation des orteils.",
    SFAR, saisie=unique("+Anticoagulation", "Aspirine à forte dose", "Antibioprophylaxie", "Corticothérapie courte")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("plat-w2-isc1", "365-08", "prises-en-charge", "Ischémie sous plâtre", "order", 2,
    "Ischémie de membre sous plâtre : ordonner la prise en charge.",
    ["Ordre"],
    ["Plâtre", "Compression"],
    "Séquence",
    "Ischémie sous contention : fendre le plâtre jusqu’à la peau (bandes comprises), vérifier la recoloration, réduire un éventuel déplacement fracturaire comprimant l’artère ; en l’absence de récupération rapide, imagerie artérielle ou exploration chirurgicale. Lésions irréversibles après 6 heures.",
    SOFCOT, saisie=ordre("Fendre le plâtre jusqu’à la peau", "Contrôler la recoloration", "Imagerie artérielle si échec")))
C(Carte("plat-w2-isc2", "365-08", "seuils", "Délai de l’ischémie de membre", "unique", 2,
    "Ischémie aiguë de membre : délai des lésions irréversibles ?",
    ["Environ 6 heures"],
    ["Membre", "Artère"],
    "Pronostic",
    "Le pronostic dépend du délai d’ischémie : lésions musculaires et nerveuses irréversibles après environ 6 heures, d’où l’urgence de la revascularisation.",
    SOFCOT, saisie=unique("+Environ 6 heures", "Environ 30 minutes", "Environ 48 heures", "Environ 2 semaines")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("plat-d3-isch1", "365-08", "prises-en-charge", "Ischémie sous plâtre", "order", 2,
    "Ischémie de membre sous plâtre : conduite dans l’ordre ?",
    ["Ordre"],
    ["Plâtre", "Ischémie"],
    "Ordre",
    "Ischémie de membre sous contention (main froide, pâle, pouls absent, douleur, paresthésies) : ouvrir immédiatement et entièrement le plâtre (fendre sur toute la longueur, ouvrir le jersey), réévaluer la vascularisation, puis si persistance : avis chirurgical urgent et imagerie vasculaire, aponévrotomie si syndrome des loges ; lésions irréversibles en ≈ 6 heures.",
    SOFCOT, saisie=ordre("Fendre entièrement le plâtre", "Réévaluer la vascularisation", "Avis chirurgical urgent", "Revascularisation ou aponévrotomie")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("plat-f3-comp1", "365-07", "complications", "Plâtre : syndrome des loges", "multiple", 2,
    "Sous plâtre : signes faisant craindre un syndrome des loges ?",
    ["Douleur croissante malgré antalgiques", "Douleur à l’étirement passif", "Paresthésies"],
    ["Plâtre", "Urgence"],
    "Loges",
    "Complications sous plâtre : compression (douleur croissante, résistante aux antalgiques, augmentée à l’étirement passif des muscles, paresthésies, œdème des extrémités) : fendre le plâtre en urgence ; syndrome des loges : aponévrotomie ; escarres, thrombose veineuse, raideur.",
    SOFCOT, saisie=multiple("+Douleur croissante malgré antalgiques", "+Douleur à l’étirement passif", "+Paresthésies", "Prurit isolé", "Doigts chauds et mobiles")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("plat-m3-urg1", "365-07", "prises-en-charge", "Complication sous plâtre", "order", 2,
    "Complication suspectée sous plâtre : remettre la conduite dans l’ordre",
    ["Ordre"],
    ["Plâtre", "Douleur"],
    "Urgence",
    "Devant une complication suspectée sous plâtre (douleur, doigts froids, cyanosés, paresthésies) : fendre le plâtre sur toute sa longueur, y compris jersey et coton, puis réexaminer après quelques minutes, puis radiographie de contrôle et réévaluation ; si les signes persistent : syndrome des loges à évoquer, avis chirurgical urgent ; le délai conditionne le pronostic ; une immobilisation du membre inférieur expose à la thrombose veineuse.",
    SOFCOT, saisie=ordre("Fendre le plâtre et le jersey", "Réexaminer après quelques minutes", "Radiographie de contrôle", "Avis chirurgical si persistance")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-365-01", "365-01", "prises-en-charge", "Contention plâtrée", "unique", 4,
    "Plâtre circulaire : à quelle température de l’eau mouiller les bandes ?",
    ["Tiède"],
    ["Brûlure", "Prise exothermique"],
    "Prise en charge",
    "Eau trop chaude : prise rapide et brûlure.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Tiède", "Bouillante", "Glacée", "À 60 °C")))
C(Carte("v70-365-02", "365-01", "prises-en-charge", "Contention plâtrée", "unique", 4,
    "Fracture récente avec œdème : quel plâtre au début ?",
    ["Fendu ou attelle postérieure"],
    ["Gonflement", "Fermeture secondaire"],
    "Prise en charge",
    "Attelle ou plâtre fendu jusqu’à la fonte de l’œdème.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Fendu ou attelle postérieure", "Circulaire fermé serré", "Corset plâtré thoracique", "Résine double couche")))
C(Carte("v70-365-03", "365-02", "complications", "Contention plâtrée", "unique", 4,
    "Fourmillements du 5e orteil sous plâtre de jambe : quelle zone est comprimée ?",
    ["Col de la fibula"],
    ["Nerf superficiel", "Steppage"],
    "Complication",
    "Compression du nerf fibulaire commun au col de la fibula.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Col de la fibula", "Malléole médiale", "Tubérosité tibiale", "Creux poplité")))
C(Carte("v70-365-04", "365-03", "prises-en-charge", "Contention plâtrée", "unique", 4,
    "Consigne à la sortie avec un plâtre : quel signe fait revenir en urgence ?",
    ["Doigts bleus ou froids"],
    ["Douleur", "Fiche écrite"],
    "Prise en charge",
    "Douleur croissante, doigts bleus, froids, gonflés, insensibles.",
    ("SFAR 2011 · Prévention de la maladie thromboembolique veineuse périopératoire et immobilisation du membre inférieur", "https://sfar.org"), saisie=unique("+Doigts bleus ou froids", "Plâtre un peu lourd", "Poussière de plâtre", "Démangeaison légère sous la résine")))
C(Carte("v70-365-05", "365-03", "prises-en-charge", "Contention plâtrée", "unique", 4,
    "Plâtre du bras : comment garder la main les premiers jours ?",
    ["Au-dessus du cœur"],
    ["Écharpe", "Œdème"],
    "Prise en charge",
    "Surélévation et mobilisation des doigts pour drainer l’œdème.",
    ("SFAR 2011 · Prévention de la maladie thromboembolique veineuse périopératoire et immobilisation du membre inférieur", "https://sfar.org"), saisie=unique("+Au-dessus du cœur", "Pendante", "Dans la poche", "Sous l’oreiller")))
C(Carte("v70-365-06", "365-06", "complications", "Contention plâtrée", "unique", 5,
    "Déplacement secondaire sous plâtre : quand faire les contrôles radiographiques ?",
    ["J7 et J15"],
    ["Fonte de l’œdème", "Fracture réduite"],
    "Complication",
    "Contrôles à J2, J7, J15, J21 puis J45.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+J7 et J15", "Une fois à 6 mois", "Jamais", "Chaque jour")))
C(Carte("v70-365-07", "365-06", "complications", "Contention plâtrée", "unique", 5,
    "Main douloureuse, moite et œdématiée après un plâtre du poignet : quel syndrome ?",
    ["Algodystrophie"],
    ["SDRC", "Critères de Budapest"],
    "Complication",
    "Syndrome douloureux régional complexe : diagnostic clinique.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Algodystrophie", "Syndrome des loges", "Goutte", "Lymphangite")))
C(Carte("v70-365-08", "365-10", "complications", "Contention plâtrée", "unique", 4,
    "Dyspnée brutale sous botte plâtrée : que suspecter ?",
    ["Embolie pulmonaire"],
    ["Angioscanner", "Anticoagulation immédiate"],
    "Complication",
    "TVP sous plâtre compliquée d’embolie.",
    ("SFAR 2011 · Prévention de la maladie thromboembolique veineuse périopératoire et immobilisation du membre inférieur", "https://sfar.org"), saisie=unique("+Embolie pulmonaire", "Anxiété", "Allergie au plâtre", "Asthme")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-365-09", "365-01", "medicaments", "Immobilisation", "unique", 4,
    "Résine plutôt que plâtre : quel avantage ?",
    ["Plus légère"],
    ["Solide", "Séchage rapide"],
    "Traitement",
    "Le plâtre reste préférable en urgence, plus malléable.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Plus légère", "Plus facile à mouler", "Moins chère", "Fendue au couteau")))
C(Carte("v70-365-10", "365-02", "complications", "Immobilisation", "unique", 8,
    "Corset plâtré et vomissements : quel vaisseau comprime le duodénum ?",
    ["Artère mésentérique supérieure"],
    ["Pince vasculaire", "Position sur le dos"],
    "Complication",
    "Traitement : ouvrir le corset, décubitus ventral.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Artère mésentérique supérieure", "Veine porte", "Artère splénique", "Artère rénale")))
C(Carte("v70-365-11", "365-03", "complications", "Immobilisation", "unique", 5,
    "Ablation du plâtre à la scie : quel risque cutané ?",
    ["Brûlure"],
    ["Lame qui chauffe", "Mouvements répétés"],
    "Complication",
    "Poser la lame par points, sans la faire glisser.",
    ("SFAR 2011 · Prévention de la maladie thromboembolique veineuse périopératoire et immobilisation du membre inférieur", "https://sfar.org"), saisie=unique("+Brûlure", "Psoriasis", "Gale", "Mycose")))
C(Carte("v70-365-12", "365-05", "prises-en-charge", "Immobilisation", "unique", 3,
    "Démangeaison sous le plâtre : que ne faut-il pas faire ?",
    ["Glisser un objet dessous"],
    ["Plaie invisible", "Infection"],
    "Prise en charge",
    "Une aiguille à tricoter blesse la peau cachée.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Glisser un objet dessous", "Souffler de l’air froid", "Surélever le membre", "Bouger les doigts")))
C(Carte("v70-365-13", "365-05", "seuils", "Immobilisation", "unique", 5,
    "Plâtre classique : combien de temps avant l’appui ?",
    ["48 heures"],
    ["Séchage complet", "Ne pas le mouiller"],
    "Délai",
    "La résine permet l’appui après environ une heure.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+48 heures", "10 minutes", "1 heure", "10 jours")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-365-14", "365-06", "signes", "Complications sous plâtre", "unique", 6,
    "Membre plâtré gonflé : quel est le premier geste au domicile ?",
    ["Le surélever"],
    ["Mobiliser les doigts", "Avis si douleur"],
    "Sémiologie",
    "Si la douleur persiste, retour immédiat aux urgences.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Le surélever", "Le mouiller", "Le serrer davantage", "Le couvrir")))
C(Carte("v70-365-15", "365-06", "complications", "Complications sous plâtre", "unique", 7,
    "Plâtre de jambe : quelle prévention thromboembolique discuter ?",
    ["HBPM"],
    ["Absence d’appui", "Facteurs de risque"],
    "Complication",
    "Jusqu’à la reprise de l’appui.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+HBPM", "Aspirine faible dose", "Aucune jamais", "AVK à vie")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-365-16", "365-01", "prises-en-charge", "Immobilisation", "unique", 5,
    "Plâtre de cheville : quelle position du pied ?",
    ["À angle droit"],
    ["Éviter l’équin", "Tendon d’Achille"],
    "Geste",
    "Exception : rupture d’Achille, immobilisée en équin.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+À angle droit", "En pointe", "En dedans", "En rotation externe")))
C(Carte("v70-365-17", "365-03", "prises-en-charge", "Immobilisation", "unique", 5,
    "Avant de plâtrer un poignet : que retirer ?",
    ["Bagues"],
    ["Œdème à venir", "Garrot du doigt"],
    "Prise en charge",
    "Si besoin, les couper à la pince.",
    ("SFAR 2011 · Prévention de la maladie thromboembolique veineuse périopératoire et immobilisation du membre inférieur", "https://sfar.org"), saisie=unique("+Bagues", "Lunettes", "Vernis des orteils", "Collier")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-365-18", "365-04", "signes", "Contentions", "unique", 7,
    "Plâtre circulaire : quand revoir le patient en contrôle systématique ?",
    ["Le lendemain"],
    ["Doigts mobiles, chauds", "Consignes écrites"],
    "Sémiologie",
    "Radio à J2, J8, J15, J21 si réduction.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Le lendemain", "À la fin du mois", "Après 6 semaines", "Aucun contrôle")))
C(Carte("v71-365-01", "365-02", "complications", "Sous la fenêtre", "unique", 1,
    "Fenêtre ouverte dans un plâtre douloureux : quelle lésion de peau cherche-t-on ?",
    ["Escarre"],
    ["Talon et malléoles", "Odeur ou tache suspecte"],
    "Lésion",
    "Une odeur ou une tache doit y faire penser.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Escarre", "Érysipèle de jambe", "Eczéma", "Mycose")))
C(Carte("v71-365-02", "365-02", "prises-en-charge", "Au bout du fil", "unique", 1,
    "Plaintes répétées d’un patient plâtré : comment les considérer d’emblée ?",
    ["Complication jusqu’à preuve du contraire"],
    ["Consultation le jour même", "Plâtre à fendre"],
    "Attitude",
    "Le doute conduit à fendre ou à retirer l’appareil.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Complication jusqu’à preuve du contraire", "Gêne banale à calmer par un antalgique", "Anxiété", "Adaptation des premiers jours")))
C(Carte("v71-365-03", "365-02", "prises-en-charge", "Du coton au bon endroit", "unique", 2,
    "Avant de plâtrer, pourquoi matelasser talon et malléoles ?",
    ["Éviter la compression d’une saillie osseuse"],
    ["Jersey puis coton", "Aucune marque de doigt"],
    "But",
    "On évite aussi d’y laisser l’empreinte des doigts.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Éviter la compression d’une saillie osseuse", "Maintenir la réduction de la fracture", "Hâter le séchage", "Limiter la sueur")))
C(Carte("v71-365-04", "365-02", "mecanismes", "Pris en tenaille", "unique", 3,
    "Syndrome du corset plâtré : entre l’aorte et quel vaisseau le duodénum est-il pincé ?",
    ["Artère mésentérique supérieure"],
    ["Lordose imposée", "Vomissements postprandiaux"],
    "Vaisseau",
    "Se coucher sur le ventre soulage le patient.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Artère mésentérique supérieure", "Veine cave inférieure sous-rénale", "Tronc cœliaque", "Veine porte")))
C(Carte("v71-365-05", "365-02", "complications", "Un pied qui tombe", "unique", 2,
    "Steppage au retrait d’un plâtre cruropédieux : quelle zone a été comprimée ?",
    ["Col de la fibula"],
    ["Nerf SPE lésé", "Releveurs déficitaires"],
    "Zone",
    "Le nerf y est directement contre l’os.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Col de la fibula", "Malléole interne et son sillon", "Tête du fémur", "Creux poplité")))
C(Carte("v71-365-06", "365-06", "imagerie", "Deux rendez-vous de cliché", "unique", 2,
    "Fracture réduite et plâtrée : à quelles dates vérifier que rien n’a bougé ?",
    ["J7 et J15"],
    ["Œdème qui fond", "Déplacement encore rattrapable"],
    "Dates",
    "Un déplacement se rattrape encore à ce stade.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+J7 et J15", "J1 et J2", "J60 et J90", "Six mois puis un an")))
C(Carte("v71-365-07", "365-06", "prises-en-charge", "Le bras en l’air", "unique", 1,
    "Doigts boudinés au retour des urgences, sensibilité normale : quelle consigne pour le bras plâtré ?",
    ["Le surélever"],
    ["Mobiliser les doigts", "Reconsulter si la douleur augmente"],
    "Consigne",
    "On conseille aussi de bouger les doigts.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Le surélever", "Le laisser pendre", "Le chauffer", "Le plonger dans l’eau")))
C(Carte("v71-365-08", "365-06", "medicaments", "Une piqûre par jour", "unique", 1,
    "Botte plâtrée sans appui chez une obèse de 50 ans : quel médicament préventif envisager ?",
    ["HBPM"],
    ["Triceps sural immobile", "Selon les facteurs de risque"],
    "Prévention",
    "On la décide selon les facteurs de risque.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+HBPM", "Aspirine à dose antalgique", "Vitamine K", "Antibiotique")))
C(Carte("v71-365-09", "365-05", "prises-en-charge", "Le cintre interdit", "unique", 1,
    "Consignes de sortie après un plâtre : quel geste contre les démangeaisons faut-il bannir ?",
    ["Glisser un objet dessous"],
    ["Plaie infectée invisible", "Consulter si odeur ou douleur"],
    "Interdit",
    "Une plaie cachée peut s’infecter.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Glisser un objet dessous", "Souffler de l’air froid", "Surélever le bras", "Bouger les doigts")))
C(Carte("v71-365-10", "365-05", "seuils", "Laisser sécher", "unique", 2,
    "Plâtre de Paris posé ce matin : quand autoriser la marche dessus ?",
    ["48 heures"],
    ["Séchage complet", "Résine : moins d’une heure"],
    "Délai",
    "La résine, elle, durcit en moins d’une heure.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+48 heures", "5 minutes", "3 semaines", "2 mois")))
C(Carte("v71-365-11", "365-06", "prises-en-charge", "Ne pas attendre la radio", "unique", 1,
    "Jambe immobilisée, douleur croissante, orteils insensibles : que faire dans la minute ?",
    ["Fendre ou retirer le plâtre"],
    ["Syndrome des loges", "Mesure des pressions ensuite"],
    "Geste",
    "On recherche ensuite un syndrome des loges.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Fendre ou retirer le plâtre", "Doubler les antalgiques", "Programmer un écho-Doppler", "Poser de la glace")))
C(Carte("v71-365-12", "365-06", "maladies", "La main après la résine", "unique", 2,
    "Résine retirée, main chaude, sudation excessive, douleur au frôlement : quel nom français ancien ?",
    ["Algodystrophie"],
    ["Vitamine C discutée en prévention", "Rééducation sans douleur"],
    "Syndrome",
    "On l’appelle aujourd’hui SDRC de type 1.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Algodystrophie", "Ostéomyélite", "Neuropathie ulnaire", "Arthrose post-traumatique")))
C(Carte("v71-365-13", "365-03", "prises-en-charge", "Contre l’œdème", "unique", 1,
    "Poignet immobilisé depuis une heure : où tenir la main les deux premiers jours ?",
    ["Au-dessus du cœur"],
    ["Écharpe, coussin la nuit", "Moins d’œdème"],
    "Position",
    "Cela diminue l’œdème.",
    ("SFAR 2011 · Prévention de la maladie thromboembolique veineuse périopératoire et immobilisation du membre inférieur", "https://sfar.org"), saisie=unique("+Au-dessus du cœur", "Le long du corps", "Sous l’oreiller, bras pendant", "Dans l’eau froide")))
C(Carte("v71-365-14", "365-03", "complications", "Une lame qui chauffe", "unique", 3,
    "Scie oscillante sur un plâtre épais : quelle lésion de la peau peut-elle causer ?",
    ["Brûlure"],
    ["Échauffement", "Mouvements de va-et-vient brefs"],
    "Lésion",
    "La lame s’échauffe si on la fait glisser.",
    ("SFAR 2011 · Prévention de la maladie thromboembolique veineuse périopératoire et immobilisation du membre inférieur", "https://sfar.org"), saisie=unique("+Brûlure", "Engelure", "Tatouage", "Urticaire")))
C(Carte("v71-365-15", "365-03", "prises-en-charge", "Un anneau dangereux", "unique", 1,
    "Main qui va gonfler sous une immobilisation : quel objet enlever d’abord ?",
    ["Bagues"],
    ["Risque de garrot", "Savon ou coupe-anneau"],
    "Objet",
    "Elles feraient garrot.",
    ("SFAR 2011 · Prévention de la maladie thromboembolique veineuse périopératoire et immobilisation du membre inférieur", "https://sfar.org"), saisie=unique("+Bagues", "Montre à l’autre bras", "Lunettes", "Boucles d’oreilles")))
C(Carte("v71-365-16", "365-03", "signes", "Le plâtre qui serre", "unique", 1,
    "Avant-bras plâtré ce matin, sortie des urgences : quel aspect doit faire revenir tout de suite ?",
    ["Doigts bleus ou froids"],
    ["Syndrome de loges", "Fendre le plâtre"],
    "Signe",
    "Il faut alors fendre le plâtre.",
    ("SFAR 2011 · Prévention de la maladie thromboembolique veineuse périopératoire et immobilisation du membre inférieur", "https://sfar.org"), saisie=unique("+Doigts bleus ou froids", "Doigts qui bougent bien", "Peau sèche", "Plâtre tiède au séchage")))
C(Carte("v71-365-17", "365-01", "prises-en-charge", "Protéger avant de poser", "unique", 2,
    "Confection d’une contention plâtrée ou résine : comment éviter une plaie d’appui ?",
    ["Les reliefs osseux sont matelassés"],
    ["Malléoles", "Coton"],
    "Précaution",
    "Un plâtre trop serré expose au syndrome des loges.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Les reliefs osseux sont matelassés", "La peau est huilée", "Le plâtre est percé", "Le membre est rasé")))
C(Carte("v71-365-18", "365-04", "seuils", "Un plâtre de la veille", "unique", 7,
    "Avant-bras plâtré aux urgences : quel jour fixer le premier contrôle ?",
    ["Le lendemain"],
    ["Doigts chauds et mobiles", "Compression"],
    "Échéance",
    "La surveillance porte sur la douleur et la sensibilité.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Le lendemain", "Au dixième jour", "À trois semaines", "À six semaines")))
C(Carte("v71-365-19", "365-10", "complications", "Un plâtre et un souffle court", "unique", 4,
    "Jambe immobilisée depuis dix jours : quelle complication thoracique redouter ?",
    ["Embolie pulmonaire"],
    ["HBPM oubliée", "Angioscanner"],
    "Complication",
    "Le risque dépend du terrain et de l’appui.",
    ("SFAR 2011 · Prévention de la maladie thromboembolique veineuse périopératoire et immobilisation du membre inférieur", "https://sfar.org"), saisie=unique("+Embolie pulmonaire", "Pneumothorax", "Pleurésie purulente", "Péricardite")))
C(Carte("v71-365-20", "365-10", "imagerie", "Voir la jambe cachée", "unique", 5,
    "Thrombose veineuse suspectée sous plâtre : quel examen, et comment ?",
    ["Écho-doppler après fenêtrage"],
    ["Scie à plâtre", "Compression de la veine"],
    "Examen",
    "On retire le plâtre si la fenêtre ne suffit pas.",
    ("SFAR 2011 · Prévention de la maladie thromboembolique veineuse périopératoire et immobilisation du membre inférieur", "https://sfar.org"), saisie=unique("+Écho-doppler après fenêtrage", "Phlébographie sans ablation", "Angioscanner du mollet", "Pléthysmographie des orteils")))
C(Carte("v71-365-21", "365-01", "prises-en-charge", "Pas trop chaud, le seau", "unique", 4,
    "Confection d’un plâtre : quelle eau évite la brûlure sans trop ralentir la prise ?",
    ["Une eau tiède"],
    ["La prise dégage de la chaleur", "Bandes essorées"],
    "Eau",
    "L’eau chaude accélère aussi la prise.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Une eau tiède", "Une eau bouillante", "Une eau glacée", "Une eau savonneuse")))
C(Carte("v71-365-22", "365-01", "prises-en-charge", "Laisser de la place", "unique", 4,
    "Jambe cassée ce matin et déjà gonflée : quelle contention poser d’abord ?",
    ["Une attelle plâtrée postérieure"],
    ["Premières 48 heures", "Surélever le membre"],
    "Contention",
    "Le plâtre circulaire fermé attend la fonte du gonflement.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Une attelle plâtrée postérieure", "Une résine circulaire", "Un plâtre circulaire fermé", "Une botte de marche")))
C(Carte("v71-365-23", "365-07", "complications", "La jambe trop serrée", "unique", 5,
    "Plâtre bivalvé, douleur intense qui persiste : quel diagnostic ?",
    ["Un syndrome des loges"],
    ["Étirement passif douloureux", "Aponévrotomie"],
    "Diagnostic",
    "Les pouls peuvent rester présents.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Un syndrome des loges", "Une algodystrophie", "Un cal vicieux", "Une allergie")))
C(Carte("v71-365-24", "365-07", "complications", "Un mollet sous la coque", "unique", 5,
    "Immobilisation plâtrée d’un membre inférieur : quelle complication veineuse prévenir ?",
    ["Une thrombose profonde"],
    ["Écho-Doppler au moindre doute", "HBPM selon risque"],
    "Complication",
    "Un essoufflement ferait craindre une embolie pulmonaire.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Une thrombose profonde", "Une varice essentielle", "Une fistule artérioveineuse", "Un lymphœdème")))
C(Carte("v71-365-25", "365-09", "prises-en-charge", "Mesurer s’il ne peut parler", "unique", 3,
    "Loge tendue chez un patient dans le coma : quel examen confirme l’hyperpression ?",
    ["Mesurer les pressions"],
    ["Seuil proche de 30 mmHg", "Clinique d’abord si conscient"],
    "Examen",
    "Aucun examen ne doit retarder l’aponévrotomie si la clinique est nette.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+Mesurer les pressions", "Doser la CRP", "Faire un Doppler", "Faire une IRM")))
C(Carte("v71-365-26", "365-07", "prises-en-charge", "Le plâtre doit céder", "unique", 6,
    "Doigts bleus et insensibles sous un plâtre : que faire avant tout appel ?",
    ["L’ouvrir sur toute sa longueur"],
    ["Jusqu’à la peau, jersey compris", "Réévaluer aussitôt"],
    "Geste",
    "Une douleur qui persiste après ouverture fait craindre un syndrome des loges.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 365", "https://www.sofcot.fr"), saisie=unique("+L’ouvrir sur toute sa longueur", "Le refroidir à la glace", "Donner un antalgique et attendre", "Surélever la nuit")))
