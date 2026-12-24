"""Item 207 · Opacités et masses intrathoraciques chez l’enfant et chez l’adulte."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

CEP = ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr")
CERF = ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org")
PED = ("Société francophone d’imagerie pédiatrique et prénatale · Radiographie thoracique de l’enfant", "https://www.sfip-radiopediatrie.org")

LOT = Lot(items=[207], theme={207: "pneumo"}, icone={207: "lungs"}, etiquette={207: "Opacités thoraciques"})
C = LOT.cartes.append

C(Carte("opth-silhouette", "207-01", "imagerie", "Signe de la silhouette", "single", 1,
    "Opacité effaçant le bord droit du cœur : où siège-t-elle ?",
    ["Lobe moyen"],
    ["Signe de la silhouette", "Contact"],
    "Opacité pulmonaire",
    "Le signe de la silhouette (Felson) : deux opacités de même densité au contact l’une de l’autre effacent leur bord commun. Une opacité qui efface le bord droit du cœur siège au contact de l’oreillette droite, donc dans le lobe moyen (antérieur) ; si le bord du cœur reste visible, elle est postérieure (lobe inférieur). Une opacité qui efface le bord gauche du cœur siège dans la lingula. Devant toute opacité, on précise sa topographie, sa densité, ses contours, son caractère systématisé ou non, et on la compare aux clichés antérieurs ; le scanner thoracique injecté la caractérise.",
    CERF, saisie=unique("+Lobe moyen", "Lobe inférieur droit", "Médiastin postérieur", "Lobe supérieur droit")))
C(Carte("opth-nodule", "207-01", "prises-en-charge", "Démarche devant une opacité pulmonaire", "order", 2,
    "Classe la démarche devant une opacité pulmonaire découverte chez un fumeur.",
    ["Comparer aux anciens clichés, scanner injecté, puis preuve histologique"],
    ["Anciens clichés", "Scanner"],
    "Démarche",
    "Devant une opacité pulmonaire de l’adulte : recherche et comparaison avec les clichés antérieurs (une opacité stable depuis 2 ans est le plus souvent bénigne), scanner thoracique injecté (taille, contours, densité, calcifications, adénopathies), puis selon le contexte TEP-scanner et preuve histologique (fibroscopie bronchique ou ponction transthoracique), avec discussion en RCP. Chez un fumeur, une opacité nouvelle est un cancer jusqu’à preuve du contraire.",
    CEP, saisie=ordre("Comparer aux clichés antérieurs", "Scanner thoracique injecté", "TEP-scanner selon le contexte", "Preuve histologique", "Discussion en RCP")))
C(Carte("opth-cote", "207-02", "imagerie", "Fracture de côte", "truefalse", 2,
    "Fracture de côte : vrai ou faux ?",
    ["Diagnostic clinique, radiographie pour les complications"],
    ["Douleur exquise", "Pneumothorax"],
    "Fracture de côte",
    "Le diagnostic de fracture de côte est clinique (douleur exquise à la palpation, à la compression du thorax, à la toux) ; la radiographie thoracique de face cherche surtout les complications (pneumothorax, hémothorax, contusion) et peut méconnaître la fracture ; l’échographie ou le scanner sont plus sensibles. Le scanner est indiqué en cas de traumatisme à haute énergie ou de fractures multiples (volet costal). Chez le nourrisson, une fracture de côte, surtout postérieure, est très évocatrice de maltraitance.",
    CEP, saisie=vrai_faux("V Le diagnostic de fracture de côte est d’abord clinique | Le diagnostic de fracture de côte repose sur le scanner", "V La radiographie recherche surtout un pneumothorax ou un hémothorax | La radiographie vise surtout à compter les traits de fracture", "V Une fracture costale postérieure du nourrisson évoque une maltraitance | Une fracture costale postérieure du nourrisson est banale", "F Une radiographie normale élimine une fracture de côte | Une radiographie normale n’élimine pas une fracture de côte", "F Le gril costal est systématique | Le gril costal n’est pas systématique")))
C(Carte("opth-pleural-liq", "207-03", "imagerie", "Épanchement pleural liquidien", "multi", 1,
    "Quels signes radiologiques évoquent un épanchement pleural liquidien ?",
    ["Comblement du cul-de-sac, opacité déclive, ligne de Damoiseau"],
    ["Gravité", "Échographie"],
    "Épanchement liquidien",
    "Radiographie debout de face : comblement du cul-de-sac pleural costodiaphragmatique (visible à partir de 200 mL environ, plus tôt sur le profil), opacité dense, homogène, déclive, à limite supérieure concave en haut et en dedans (ligne de Damoiseau), sans bronchogramme aérien, refoulant le médiastin du côté opposé si elle est abondante. Couché : voile diffus de l’hémithorax. L’échographie pleurale est plus sensible et guide la ponction, qui est l’examen clé du diagnostic étiologique.",
    CEP, saisie=multiple("+Comblement du cul-de-sac costodiaphragmatique", "+Opacité dense et déclive", "+Ligne de Damoiseau", "+Refoulement du médiastin vers le côté opposé si abondant", "Bronchogramme aérien", "Image en grelot")))
C(Carte("opth-pneumothorax", "207-04", "imagerie", "Pneumothorax", "multi", 1,
    "Quels signes radiologiques ou échographiques font le diagnostic de pneumothorax ?",
    ["Hyperclarté périphérique avasculaire, ligne pleurale, abolition du glissement"],
    ["Plèvre viscérale", "Inspiration"],
    "Épanchement gazeux",
    "Radiographie de face debout en inspiration : hyperclarté avasculaire périphérique, ligne pleurale viscérale fine visible, rétraction du poumon vers le hile ; le cliché en expiration n’est plus recommandé. Signes de gravité (compression) : déviation du médiastin vers le côté sain, abaissement de la coupole, mais le pneumothorax suffocant est un diagnostic clinique qui n’attend pas la radiographie. Échographie : abolition du glissement pleural, absence de lignes B, point poumon. Scanner si doute ou bilan d’une cause (emphysème, kystes).",
    CEP, saisie=multiple("+Hyperclarté périphérique avasculaire", "+Ligne pleurale viscérale visible", "+Abolition du glissement pleural à l’échographie", "+Point poumon à l’échographie", "Cliché en expiration", "Opacité dense déclive")))
C(Carte("opth-alveolaire", "207-05", "imagerie", "Syndrome alvéolaire", "single", 2,
    "Quel signe radiologique est caractéristique d’un syndrome alvéolaire ?",
    ["Bronchogramme aérien"],
    ["Opacités confluentes", "Contours flous"],
    "Syndrome alvéolaire",
    "Le syndrome alvéolaire traduit le comblement des alvéoles par du liquide (œdème), du pus (pneumonie), du sang ou des cellules : opacités confluentes, mal limitées, à contours flous, de densité hydrique, avec bronchogramme aérien (bronches aérées visibles dans l’opacité), parfois systématisées (lobe, segment). Il est d’évolution rapide. Le scanner montre un verre dépoli ou une condensation.",
    CERF, saisie=unique("+Bronchogramme aérien", "Lignes de Kerley", "Ligne de Damoiseau", "Scissurite")))
C(Carte("opth-interstitiel", "207-06", "imagerie", "Syndrome interstitiel", "sort", 2,
    "Signe de syndrome alvéolaire ou interstitiel ?",
    ["Alvéolaire : confluence, bronchogramme ; interstitiel : réticulations, micronodules, Kerley"],
    ["Réticulations", "Scanner haute résolution"],
    "Syndrome interstitiel",
    "Le syndrome interstitiel traduit l’atteinte du tissu de soutien du poumon : opacités réticulaires (lignes), micronodulaires, réticulonodulaires, lignes de Kerley (septas interlobulaires épaissis), aspect en rayon de miel (fibrose). Il est bien caractérisé par le scanner thoracique haute résolution. Le syndrome alvéolaire, à l’inverse, donne des opacités confluentes à contours flous avec bronchogramme aérien.",
    CERF, saisie=tri("Alvéolaire", "Interstitiel", a=["Bronchogramme aérien", "Opacités confluentes floues", "Condensation systématisée"], b=["Lignes de Kerley", "Micronodules diffus", "Rayon de miel"])))
C(Carte("opth-mediastin", "207-07", "imagerie", "Anomalie médiastinale", "single", 2,
    "Opacité médiastinale à la radiographie : quel examen ensuite ?",
    ["Scanner thoracique injecté"],
    ["Compartiment", "Bord externe net"],
    "Anomalie médiastinale",
    "Une opacité médiastinale est homogène, à bord externe net, convexe vers le poumon, raccordée en pente douce au médiastin, sans bronchogramme ; on la localise par le signe de la silhouette et le cliché de profil (compartiment antérieur, moyen ou postérieur). L’examen suivant est le scanner thoracique injecté, qui précise le siège, la densité (liquide, graisse, calcifications) et les rapports ; l’IRM complète pour les masses postérieures (rapport avec le canal rachidien).",
    CERF, saisie=unique("+Scanner thoracique injecté", "Fibroscopie bronchique", "Échographie cardiaque", "TEP-scanner d’emblée")))
C(Carte("opth-atelectasie", "207-08", "imagerie", "Atélectasie", "multi", 2,
    "Quels signes radiologiques caractérisent une atélectasie lobaire ?",
    ["Opacité rétractile, attraction des scissures, du médiastin et de la coupole"],
    ["Rétraction", "Obstacle bronchique"],
    "Atélectasie",
    "L’atélectasie est un collapsus d’un territoire pulmonaire par obstruction bronchique (tumeur, corps étranger, bouchon muqueux). Elle donne une opacité systématisée, homogène, rétractile : déplacement des scissures vers l’opacité, attraction du médiastin et de la trachée du côté atteint, ascension de la coupole, pincement des espaces intercostaux, sans bronchogramme. La fibroscopie bronchique recherche la cause (chez l’adulte, un cancer jusqu’à preuve du contraire).",
    CEP, saisie=multiple("+Opacité systématisée rétractile", "+Attraction du médiastin vers l’opacité", "+Ascension de la coupole", "+Déplacement des scissures", "Refoulement du médiastin vers le côté sain", "Hyperclarté avec refoulement des scissures")))
C(Carte("opth-rx-urgence", "207-09", "imagerie", "Radiographie thoracique en urgence", "truefalse", 1,
    "Prescription d’une radiographie thoracique en urgence : vrai ou faux ?",
    ["Face, debout, en inspiration ; couché si état instable"],
    ["Face debout", "Incidences adaptées"],
    "Prescription",
    "La radiographie thoracique en urgence se prescrit de face, debout, en inspiration profonde ; chez un patient instable, au lit en décubitus (incidence antéropostérieure, avec ses limites : cœur agrandi, épanchements masqués). Le profil n’est pas systématique. On précise le contexte clinique et la question posée, on vérifie l’absence de grossesse chez la femme en âge de procréer, et on ne retarde pas un geste vital (pneumothorax suffocant) pour l’obtenir.",
    CEP, saisie=vrai_faux("V La radiographie standard est de face, debout, en inspiration | La radiographie standard est de profil, couché, en expiration", "V Un patient instable est radiographié couché au lit | Un patient instable est transporté en radiologie pour un cliché debout", "V La question clinique est précisée sur la demande | La question clinique n’a pas à figurer sur la demande", "F Le profil est systématique | Le profil n’est pas systématique", "F Un pneumothorax suffocant doit être confirmé par la radiographie avant exsufflation | Un pneumothorax suffocant s’exsuffle sans attendre la radiographie")))
C(Carte("opth-thymus", "207-10", "imagerie", "Thymus normal du nourrisson", "multi", 2,
    "Quels caractères évoquent un thymus normal sur la radiographie du nourrisson ?",
    ["Opacité médiastinale antérieure, bords nets, signe de la voile, sans compression"],
    ["Forme typique", "Bénignité"],
    "Thymus",
    "Le thymus normal du nourrisson est volumineux : opacité médiastinale antérieure et supérieure, triangulaire, uni ou bilatérale, à bords nets parfois ondulés par les arcs costaux antérieurs (signe de la vague), en forme de voile de bateau (signe de la voile), de densité homogène, sans déviation ni compression de la trachée, et variant avec la respiration. Une déviation trachéale, des calcifications ou une extension postérieure sont anormales.",
    PED, saisie=multiple("+Opacité médiastinale antérieure et supérieure", "+Aspect en voile de bateau", "+Bords ondulés par les côtes", "+Absence de compression trachéale", "Calcifications", "Refoulement trachéal")))
C(Carte("opth-mediastin-enfant", "207-11", "imagerie", "Masse médiastinale anormale chez l’enfant", "single", 2,
    "Opacité médiastinale avec compression trachéale chez un enfant : examen ?",
    ["Scanner thoracique injecté"],
    ["Compression", "Anesthésie à risque"],
    "Image médiastinale anormale",
    "Sont anormaux chez l’enfant : une opacité médiastinale qui comprime ou dévie la trachée, polylobée, calcifiée, postérieure, ou un élargissement médiastinal après l’âge du thymus visible. Il faut un scanner thoracique injecté (ou IRM pour le médiastin postérieur) et rechercher des signes de compression des voies aériennes : une masse médiastinale antérieure compressive (lymphome) expose à un arrêt respiratoire lors d’une sédation ou en position allongée.",
    PED, saisie=unique("+Scanner thoracique injecté", "Radiographie de contrôle dans 3 mois", "Fibroscopie bronchique sous anesthésie générale", "Échographie abdominale")))
C(Carte("opth-mediastin-topo", "207-12", "etiologies", "Masses médiastinales de l’enfant selon le siège", "match", 2,
    "Associe chaque compartiment médiastinal à sa masse typique chez l’enfant.",
    ["Antérieur : lymphome ; moyen : adénopathies, kyste bronchogénique ; postérieur : neuroblastome"],
    ["Antérieur", "Postérieur"],
    "Topographie",
    "Médiastin antérieur : thymus, lymphome (surtout lymphoblastique T, Hodgkin chez l’adolescent), tumeur germinale (tératome). Médiastin moyen : adénopathies (lymphome, tuberculose), kyste bronchogénique. Médiastin postérieur : tumeurs neurogènes (neuroblastome chez le jeune enfant, ganglioneurome), kyste neuroentérique, duplication digestive.",
    PED, saisie=appariement(("Médiastin antérieur", "Lymphome"), ("Médiastin moyen", "Kyste bronchogénique"), ("Médiastin postérieur", "Neuroblastome"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "opth-silhouette": "edn-207-masse"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("opth-v-echo", "207-03", "imagerie", "Épanchement pleural liquidien", "single", 6,
    "Petit épanchement pleural suspecté chez un patient couché en réanimation. Examen ?",
    ["Échographie pleurale"],
    ["Lit", "Sensible", "Anéchogène"],
    "Au lit",
    "Épanchement liquidien : radiographie de face debout (comblement du cul-de-sac, opacité déclive, ligne de Damoiseau), échographie pleurale (plus sensible, au lit, guide la ponction), scanner pour l’étiologie. En décubitus, la radiographie montre une grisaille diffuse peu sensible.",
    CERF, saisie=unique("+Échographie pleurale", "Radiographie", "Scanner injecté", "IRM thoracique")))
C(Carte("opth-v-pnx", "207-04", "imagerie", "Diagnostic d’un pneumothorax", "truefalse", 6,
    "Imagerie d’un épanchement pleural gazeux : vrai ou faux ?",
    ["Hyperclarté, liseré, glissement aboli"],
    ["Ultrasons", "Bordure", "Inspiration"],
    "Air pleural",
    "Pneumothorax : hyperclarté périphérique avasculaire et liseré pleural sur la radiographie de face en inspiration ; à l’échographie, abolition du glissement pleural et point poumon. Le cliché en expiration n’est pas recommandé ; scanner si doute.",
    CEP, saisie=vrai_faux("V L’abolition du glissement pleural évoque un pneumothorax | La présence du glissement pleural évoque un pneumothorax",
                          "V Un liseré pleural est visible à la radiographie | Le liseré pleural manque dans le pneumothorax",
                          "F Le cliché en expiration est recommandé | Le cliché en expiration n’est pas recommandé")))
C(Carte("opth-v-rx", "207-09", "imagerie", "Radiographie thoracique en urgence", "single", 6,
    "Radiographie thoracique en urgence chez un patient valide : modalités ?",
    ["Face, debout, inspiration"],
    ["Position", "Respiration", "Incidence"],
    "Standard",
    "Radiographie thoracique : de face, debout, en inspiration profonde (profil si besoin). Couché (patient instable) : moins sensible pour les épanchements. Prescription motivée par une question clinique ; protection chez la femme enceinte si possible.",
    CERF, saisie=unique("+Face, debout, inspiration", "Couché en expiration", "Profil couché", "Décubitus dorsal")))
C(Carte("opth-w-liq", "207-03", "imagerie", "Épanchement liquidien", "single", 6,
    "Radiographie de face : limite supérieure d’un épanchement pleural libre ?",
    ["Ligne de Damoiseau"],
    ["Concave", "Ménisque", "Déclive"],
    "Signe radiologique",
    "Épanchement pleural liquidien libre de face (debout) : opacité dense, homogène, déclive, effaçant la coupole, à limite supérieure concave en haut et en dedans (ligne de Damoiseau). Couché : voile diffus de l’hémithorax. L’échographie est plus sensible.",
    CERF, saisie=unique("+Ligne de Damoiseau", "Bronchogramme aérique", "Ligne de Kerley B", "Signe de la silhouette médiastinale")))
C(Carte("opth-w-ptx", "207-04", "imagerie", "Épanchement gazeux", "single", 6,
    "Échographie pleurale : signe éliminant un pneumothorax en regard ?",
    ["Glissement pleural présent"],
    ["Lung sliding", "Ligne pleurale", "Mouvement"],
    "Signe échographique",
    "Pneumothorax : radiographie (ligne pleurale fine, hyperclarté sans trame périphérique) ; échographie : abolition du glissement pleural, absence de lignes B, point poumon (spécifique). Un glissement présent élimine un pneumothorax à cet endroit.",
    CERF, saisie=unique("+Glissement pleural présent", "Lignes A seules", "Point poumon", "Glissement aboli")))
C(Carte("opth-w-urg", "207-09", "methodologie", "Radiographie en urgence", "single", 6,
    "Radiographie thoracique en urgence chez un patient dyspnéique : position privilégiée ?",
    ["Debout de face si possible"],
    ["Postéroantérieur", "Inspiration", "Qualité"],
    "Conditions techniques",
    "Radiographie thoracique : de face, debout, en inspiration profonde, postéroantérieure si possible ; couchée au lit si l’état ne le permet pas (lecture plus difficile : épanchements et pneumothorax moins visibles). Toujours préciser la question clinique.",
    CERF, saisie=unique("+Debout de face si possible", "Couché de profil", "Expiration forcée", "Décubitus latéral")))
C(Carte("opth-w-opac", "207-01", "imagerie", "Opacité pulmonaire", "single", 6,
    "Opacité pulmonaire avec bronchogramme aérique : syndrome ?",
    ["Syndrome alvéolaire"],
    ["Comblement", "Bronches visibles", "Pneumonie"],
    "Sémiologie radiologique",
    "Syndrome alvéolaire : opacités floues, confluentes, systématisées ou non, avec bronchogramme aérique (bronches aérées visibles dans l’opacité). Syndrome interstitiel : opacités réticulaires ou nodulaires. Atélectasie : opacité rétractile avec déplacement des scissures.",
    CERF, saisie=unique("+Syndrome alvéolaire", "Syndrome interstitiel", "Atélectasie", "Épanchement pleural enkysté")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("opth-x-si1", "207-01", "imagerie", "Signe de la silhouette", "match", 5,
    "Associe chaque bord effacé à la localisation de l’opacité.",
    ["Bord gauche du cœur : lingula"],
    ["Contact", "Densité", "Contours"],
    "Topographie",
    "Signe de la silhouette : deux opacités de même densité au contact l’une de l’autre effacent leur bord commun. Une opacité qui efface le bord droit du cœur siège au contact de l’oreillette droite (lobe moyen) ; le bord gauche, dans la lingula ; la coupole, dans un lobe inférieur ; si le bord du cœur reste visible, l’opacité est postérieure.",
    CERF, saisie=appariement(("Bord droit du cœur effacé", "Lobe moyen"), ("Bord gauche du cœur effacé", "Lingula"), ("Bord du cœur visible", "Opacité postérieure"))))
C(Carte("opth-x-si2", "207-01", "imagerie", "Signe de la silhouette", "truefalse", 5,
    "Signe de la silhouette : vrai ou faux ?",
    ["Vrai"],
    ["Contact", "Densité", "Profondeur"],
    "Principe",
    "Deux opacités de même densité au contact l’une de l’autre effacent leur bord commun. Si le bord du cœur reste visible malgré une opacité superposée, celle-ci n’est pas à son contact : elle est postérieure.",
    CERF, saisie=vrai_faux("V Deux opacités au contact effacent leur bord commun | Deux opacités au contact renforcent leur bord commun",
                         "V Un bord du cœur visible signe une opacité postérieure | Un bord du cœur visible signe une opacité antérieure",
                         "V Le principe exige une même densité | Le principe s’applique à des densités différentes")))
C(Carte("opth-x-sy1", "207-01", "imagerie", "Syndromes radiologiques", "match", 5,
    "Associe chaque aspect radiologique à son syndrome.",
    ["Bronchogramme aérique : alvéolaire"],
    ["Bronches", "Volume", "Scissures"],
    "Sémiologie",
    "Syndrome alvéolaire : opacité confluente, systématisée ou non, avec bronches aérées visibles dans l’opacité (bronchogramme aérique). Atélectasie : opacité rétractile avec déplacement des scissures et attraction des structures. Nodule : opacité arrondie < 3 cm ; masse ≥ 3 cm.",
    CERF, saisie=appariement(("Bronchogramme aérique", "Syndrome alvéolaire"), ("Opacité rétractile, scissure déplacée", "Atélectasie"), ("Opacité ronde de 2 cm", "Nodule pulmonaire"))))
C(Carte("opth-x-ev1", "207-01", "imagerie", "Opacité pulmonaire de l’adulte", "truefalse", 5,
    "Opacité pulmonaire chez un fumeur : vrai ou faux ?",
    ["Vrai"],
    ["Ancienneté", "Comparaison", "Cancer"],
    "Démarche",
    "Devant une opacité pulmonaire de l’adulte, on compare aux clichés antérieurs : une opacité stable depuis 2 ans est le plus souvent bénigne, une opacité nouvelle est un cancer jusqu’à preuve du contraire ; on précise sa topographie et son caractère systématisé, puis scanner et fibroscopie bronchique selon le cas.",
    CEP, saisie=vrai_faux("V Une opacité stable depuis 2 ans est souvent bénigne | Une opacité stable depuis 2 ans est souvent maligne",
                         "V Une opacité nouvelle est un cancer jusqu’à preuve du contraire | Une opacité nouvelle est une infection jusqu’à preuve du contraire",
                         "V Comparer aux anciens clichés est la première étape | Comparer aux anciens clichés est inutile")))
C(Carte("opth-x-ev2", "207-01", "imagerie", "Opacité pulmonaire de l’adulte", "single", 5,
    "Opacité pulmonaire centrale chez un fumeur, scanner fait : examen suivant ?",
    ["Fibroscopie bronchique"],
    ["Endoscopie", "Biopsies", "Central"],
    "Preuve",
    "Opacité centrale suspecte : fibroscopie bronchique avec biopsies pour une preuve histologique ; une opacité périphérique relève plutôt d’une ponction transthoracique scanno-guidée.",
    CEP, saisie=unique("+Fibroscopie bronchique", "IRM thoracique", "Échographie thoracique", "Scintigraphie")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("opth-z-vol", "207-03", "seuils", "Seuil de visibilité radiologique", "single", 5,
    "Radiographie debout de face : volume minimal d’épanchement pleural visible ?",
    ["Environ 200 mL"],
    ["Cul-de-sac", "Comblement", "Détection"],
    "Sensibilité",
    "Sur une radiographie debout de face, un épanchement liquidien libre devient visible à partir d’environ 200 mL (comblement du cul-de-sac costodiaphragmatique) ; l’échographie détecte des volumes bien plus faibles.",
    CERF, saisie=unique("+Environ 200 mL", "Environ 20 mL", "Environ 2 L", "Environ 5 mL")))
C(Carte("opth-z-couche", "207-03", "imagerie", "Épanchement en décubitus", "single", 5,
    "Radiographie au lit, patient couché : aspect d’un épanchement pleural ?",
    ["Grisaille diffuse de l’hémithorax"],
    ["Décubitus", "Déclive", "Postérieur"],
    "Position",
    "En décubitus, le liquide se collecte en arrière : la radiographie montre une grisaille diffuse peu sensible de l’hémithorax, sans ligne de Damoiseau ; l’échographie est alors plus fiable.",
    CERF, saisie=unique("+Grisaille diffuse de l’hémithorax", "Ligne de Damoiseau nette et concave", "Clarté avasculaire apicale bordée", "Opacité triangulaire rétrocardiaque")))
C(Carte("opth-z-vf", "207-03", "imagerie", "Diagnostic de l’épanchement liquidien", "truefalse", 5,
    "Épanchement pleural liquidien : vrai ou faux ?",
    ["Échographie sensible, limite concave"],
    ["Ponction", "Repérage", "Opacité"],
    "Diagnostic",
    "Épanchement liquidien libre de face : opacité dense homogène, déclive, à limite supérieure concave en haut et en dedans (ligne de Damoiseau). L’échographie, plus sensible, détecte les petits épanchements et guide la ponction, en particulier chez l’enfant.",
    CEP, saisie=vrai_faux("V L’échographie détecte de petits épanchements | L’échographie est moins sensible que la radiographie",
                          "V La limite supérieure est concave en haut | La limite supérieure est convexe en haut",
                          "V Chez l’enfant, l’échographie guide la ponction | Chez l’enfant, la ponction se fait sans repérage échographique")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("opth-u-pnx1", "207-04", "imagerie", "Pneumothorax compressif", "single", 5,
    "Pneumothorax compressif à la radiographie : position du médiastin ?",
    ["Déviée vers le côté sain"],
    ["Compression", "Pression", "Coupole"],
    "Signes radiologiques",
    "Pneumothorax compressif : déviation du médiastin vers le côté sain, abaissement de la coupole, rétraction du poumon vers le hile ; mais le pneumothorax suffocant est un diagnostic clinique qui n’attend pas la radiographie.",
    CERF, saisie=unique("+Déviée vers le côté sain", "Attirée vers le côté atteint", "En place, sans déplacement", "Élargie par un hématome")))
C(Carte("opth-u-pnx2", "207-04", "imagerie", "Échographie et pneumothorax", "truefalse", 5,
    "Pneumothorax : vrai ou faux ?",
    ["Pas de glissement ni lignes B"],
    ["Sonde", "Plèvre", "Clinique"],
    "Imagerie",
    "À l’échographie, le pneumothorax se traduit par l’abolition du glissement pleural et l’absence de lignes B ; le pneumothorax suffocant est un diagnostic clinique qui n’attend pas l’imagerie.",
    CERF, saisie=vrai_faux("V L’absence de lignes B est compatible | La présence de lignes B est typique",
                           "V Le pneumothorax suffocant n’attend pas la radiographie | Le pneumothorax suffocant impose d’abord un scanner",
                           "V Le poumon se rétracte vers le hile | Le poumon s’étale jusqu’à la paroi")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("opth-n-alv1", "207-05", "imagerie", "Syndrome alvéolaire", "multiple", 5,
    "Syndrome alvéolaire radiographique : signes ?",
    ["Bronchogramme aérien", "Contours flous", "Opacités confluentes"],
    ["Comblement", "Hydrique"],
    "Signes",
    "Syndrome alvéolaire : comblement des alvéoles par du liquide ou des cellules ; opacités de densité hydrique, confluentes, à contours flous, systématisées ou non, avec bronchogramme aérien (bronches aérées visibles dans l’opacité) ; au scanner, verre dépoli ou condensation.",
    CEP, saisie=multiple("+Bronchogramme aérien", "+Contours flous", "+Opacités confluentes", "Lignes de Kerley B", "Rétraction médiastinale")))
C(Carte("opth-n-med1", "207-07", "imagerie", "Opacité médiastinale", "multiple", 5,
    "Opacité médiastinale : caractères radiologiques ?",
    ["Raccord en pente douce", "Bord externe net", "Convexe vers le poumon"],
    ["Homogène", "Plèvre"],
    "Signes",
    "Opacité médiastinale : homogène, à bord externe net, convexe vers le poumon, raccordée en pente douce au médiastin ; scanner injecté ; IRM pour les masses postérieures (rapport avec le canal rachidien).",
    CEP, saisie=multiple("+Raccord en pente douce", "+Bord externe net", "+Convexe vers le poumon", "Bronchogramme aérien", "Angle aigu avec le médiastin")))
C(Carte("opth-n-med2", "207-07", "imagerie", "Masse du médiastin postérieur", "single", 5,
    "Masse médiastinale postérieure : examen complémentaire ?",
    ["IRM"],
    ["Rachis", "Neurogène"],
    "Examen",
    "Les masses du médiastin postérieur (tumeurs neurogènes) justifient une IRM pour préciser les rapports avec le canal rachidien.",
    CEP, saisie=unique("+IRM", "Échographie", "TEP au FDG", "Bronchoscopie")))
C(Carte("opth-n-enf1", "207-11", "complications", "Masse médiastinale de l’enfant", "single", 5,
    "Enfant, masse médiastinale antérieure compressive : risque à la sédation ?",
    ["Arrêt respiratoire"],
    ["Trachée", "Anesthésie"],
    "Risque",
    "Une masse médiastinale antérieure compressive (lymphome, leucémie T) expose à un arrêt respiratoire lors d’une sédation ou d’une anesthésie ; rechercher des signes de compression des voies aériennes ; scanner (ou IRM pour le médiastin postérieur).",
    PED, saisie=unique("+Arrêt respiratoire", "Hypertension intracrânienne", "Hémorragie digestive", "Convulsions fébriles")))
C(Carte("opth-n-enf2", "207-11", "imagerie", "Médiastin de l’enfant", "multiple", 5,
    "Enfant : quand demander un scanner thoracique pour le médiastin ?",
    ["Élargissement après l’âge thymique", "Compression trachéale", "Opacité postérieure"],
    ["Thymus", "Voies aériennes"],
    "Indications",
    "Scanner si élargissement médiastinal après l’âge du thymus visible, opacité qui comprime ou dévie la trachée, opacité postérieure (IRM pour le médiastin postérieur).",
    PED, saisie=multiple("+Élargissement après l’âge thymique", "+Compression trachéale", "+Opacité postérieure", "Thymus en voile chez le nourrisson", "Bronchiolite simple")))
C(Carte("opth-n-int1", "207-06", "imagerie", "Syndrome interstitiel", "single", 5,
    "Syndrome interstitiel : meilleur examen ?",
    ["Scanner haute résolution"],
    ["Septas", "Réticulations"],
    "Examen",
    "Le syndrome interstitiel traduit l’atteinte du tissu de soutien du poumon ; il est bien caractérisé par le scanner thoracique haute résolution (septas interlobulaires épaissis, réticulations, rayon de miel, nodules).",
    CEP, saisie=unique("+Scanner haute résolution", "Radiographie de profil", "Échographie pleurale", "Scintigraphie de ventilation")))
C(Carte("opth-n-ate1", "207-08", "imagerie", "Atélectasie", "multiple", 5,
    "Atélectasie : signes radiologiques ?",
    ["Attraction de la trachée", "Ascension de la coupole", "Pincement intercostal"],
    ["Rétraction", "Collapsus"],
    "Signes",
    "Atélectasie : collapsus d’un territoire par obstruction bronchique ; opacité rétractile avec déviation de la trachée du côté atteint, ascension de la coupole, pincement des espaces intercostaux. Fibroscopie pour la cause : cancer jusqu’à preuve du contraire chez l’adulte, corps étranger chez l’enfant.",
    CEP, saisie=multiple("+Attraction de la trachée", "+Ascension de la coupole", "+Pincement intercostal", "Refoulement du médiastin", "Élargissement intercostal")))
C(Carte("opth-n-ate2", "207-08", "etiologies", "Cause d’atélectasie", "single", 5,
    "Atélectasie lobaire du fumeur : cause à éliminer ?",
    ["Cancer bronchique"],
    ["Fibroscopie", "Obstruction"],
    "Cause",
    "Chez l’adulte, une atélectasie est un cancer jusqu’à preuve du contraire (fibroscopie bronchique) ; chez l’enfant, corps étranger.",
    CEP, saisie=unique("+Cancer bronchique", "Pneumothorax", "Embolie pulmonaire", "Pleurésie")))
C(Carte("opth-n-thy1", "207-10", "imagerie", "Thymus normal du nourrisson", "multiple", 5,
    "Thymus normal du nourrisson : caractères ?",
    ["Triangulaire", "Homogène", "Varie avec la respiration"],
    ["Voile", "Médiastin antérieur"],
    "Aspect",
    "Le thymus normal du nourrisson est volumineux, triangulaire (signe de la voile), bilatéral ou unilatéral, de densité homogène, variant avec la respiration, sans compression ; une compression trachéale ou une extension postérieure sont anormales.",
    PED, saisie=multiple("+Triangulaire", "+Homogène", "+Varie avec la respiration", "Comprime la trachée", "Extension postérieure")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("opth-r-rx1", "207-09", "imagerie", "Radiographie thoracique en urgence", "truefalse", 4,
    "Cliché thoracique au lit en décubitus : vrai ou faux ?",
    ["Évaluer"],
    ["Décubitus", "Grossesse"],
    "Prescription",
    "On précise le contexte clinique, on vérifie l’absence de grossesse chez la femme en âge de procréer (protection chez la femme enceinte si possible) et on ne retarde pas un geste vital ; au lit : incidence antéropostérieure en décubitus, cœur agrandi, épanchements masqués (pneumothorax antérieur, épanchement liquidien postérieur).",
    CERF, saisie=vrai_faux("V Au lit : incidence antéropostérieure | Au lit : incidence postéro-antérieure", "V Décubitus : épanchements masqués | Décubitus : épanchements mieux vus", "V Pas de retard à un geste vital | Attendre le cliché avant un geste vital")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("opth-t-med1", "207-12", "etiologies", "Masse médiastinale de l’enfant", "match", 4,
    "Médiastin de l’enfant : étage ?",
    ["Appariement"],
    ["Topographie", "Compartiment"],
    "Hypothèses",
    "Antérieur : lymphome (Hodgkin chez l’adolescent), LAL T, tératome et tumeur germinale, thymus. Moyen : adénopathies (tuberculose, lymphome), kyste bronchogénique. Postérieur : tumeurs neurogènes (neuroblastome), duplication digestive.",
    CEP, saisie=appariement(("Neuroblastome", "Postérieur"), ("Tératome", "Antérieur"), ("Kyste bronchogénique", "Moyen"))))

# --- couverture 2026-12 (vague 20) ---
C(Carte("opth-l-cot1", "207-02", "imagerie", "Fracture de côte : diagnostic", "truefalse", 3,
    "Côte fracturée : rôle de la radiographie, vrai ou faux ?",
    ["Évaluer"],
    ["Thorax", "Traumatisme"],
    "Diagnostic",
    "Diagnostic clinique : douleur exquise à la palpation et à la compression du thorax. La radiographie thoracique de face cherche surtout les complications (pneumothorax, hémothorax, contusion). Le scanner est indiqué en cas de traumatisme à haute énergie. Chez le nourrisson, une fracture de côte (surtout postérieure) est très évocatrice de maltraitance.",
    CEP, saisie=vrai_faux("V Radiographie : surtout les complications | Radiographie : surtout le trait de fracture", "V Scanner si haute énergie | Scanner pour une contusion isolée", "V Chez le nourrisson évoque la maltraitance | Chez le nourrisson banale")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("opth-u2-alv1", "207-05", "imagerie", "Syndrome alvéolaire", "multiple", 3,
    "Syndrome alvéolaire : caractéristiques radiologiques ?",
    ["Opacités de densité hydrique mal limitées", "Bronchogramme aérique", "Verre dépoli au scanner", "Évolution rapide", "Lignes septales épaissies"],
    ["Poumon", "Comblement"],
    "Alvéoles",
    "Le syndrome alvéolaire traduit le comblement des alvéoles par du liquide (œdème), du pus (pneumonie), du sang ou des cellules : opacités de densité hydrique, mal limitées, confluentes, avec bronchogramme aérique, systématisées ou non. Le scanner montre un verre dépoli ou une condensation. Il est d’évolution rapide. Les lignes septales relèvent du syndrome interstitiel.",
    CEP, saisie=multiple("+Opacités de densité hydrique mal limitées", "+Bronchogramme aérique", "+Verre dépoli au scanner", "+Évolution rapide", "Lignes septales épaissies", "Image de rayon de miel")))
C(Carte("opth-u2-int1", "207-06", "imagerie", "Syndrome interstitiel", "unique", 3,
    "Opacités réticulaires et septas interlobulaires épaissis : quel syndrome radiologique ?",
    ["Syndrome interstitiel"],
    ["Poumon", "Tissu de soutien"],
    "Réticulations",
    "Le syndrome interstitiel traduit l’atteinte du tissu de soutien du poumon : opacités réticulaires, nodulaires ou réticulonodulaires, lignes de Kerley, septas interlobulaires épaissis, rayon de miel au stade de fibrose. Évolution plus lente que le syndrome alvéolaire.",
    CEP, saisie=unique("+Syndrome interstitiel", "Syndrome alvéolaire", "Syndrome bronchique diffus", "Syndrome pleural")))
C(Carte("opth-u2-med1", "207-07", "imagerie", "Masses médiastinales", "match", 3,
    "Associer chaque compartiment médiastinal à sa masse typique.",
    ["Appariement"],
    ["Médiastin", "Profil"],
    "Localisation",
    "Une opacité médiastinale est homogène, à bord externe net, convexe vers le poumon ; on la localise par le signe de la silhouette et le cliché de profil. Compartiment antérieur : thymome, lymphome, tératome, goitre plongeant. Moyen : adénopathies, kyste bronchogénique. Les masses du médiastin postérieur (tumeurs neurogènes) justifient une IRM pour préciser les rapports avec le canal rachidien.",
    CEP, saisie=appariement(("Antérieur", "Thymome"), ("Moyen", "Kyste bronchogénique"), ("Postérieur", "Tumeur neurogène"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("opth-w2-thy1", "207-10", "imagerie", "Thymus normal du nourrisson", "truefalse", 3,
    "Thymus du nourrisson à la radiographie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Médiastin", "Nourrisson"],
    "Image normale",
    "Le thymus normal du nourrisson est volumineux, en « voile de bateau », à bord ondulé (empreinte des côtes), unilatéral ou bilatéral, sans effet de masse sur la trachée. Des calcifications, un refoulement trachéal ou une extension postérieure sont anormales et imposent un scanner.",
    PED, saisie=vrai_faux("V Volumineux chez le nourrisson | Petit et invisible chez le nourrisson", "V Signe de la voile | Signe du sablier", "V Calcifications anormales | Calcifications habituelles")))
C(Carte("opth-w2-enf1", "207-11", "imagerie", "Masse médiastinale de l’enfant", "multiple", 3,
    "Image médiastinale anormale chez l’enfant : critères ?",
    ["Masse polylobée", "Calcifications", "Compression des voies aériennes", "Extension postérieure"],
    ["Médiastin", "Scanner"],
    "Anomalie",
    "Sont anormaux chez l’enfant : masse polylobée, calcifiée, compressive, d’extension postérieure, ou au-delà de l’âge habituel du thymus visible. Scanner thoracique injecté pour caractériser et rechercher des signes de compression des voies aériennes (lymphome, tumeur germinale, neuroblastome). Attention à l’anesthésie en position allongée en cas de masse médiastinale antérieure.",
    CEP, saisie=multiple("+Masse polylobée", "+Calcifications", "+Compression des voies aériennes", "+Extension postérieure", "Thymus volumineux à bord ondulé", "Aspect en voile de bateau")))
C(Carte("opth-w2-ate1", "207-08", "imagerie", "Atélectasie", "truefalse", 3,
    "Atélectasie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Bronche", "Poumon"],
    "Rétraction",
    "L’atélectasie est un collapsus d’un territoire pulmonaire par obstruction bronchique : opacité homogène, systématisée, rétractile avec déviation de la trachée du côté atteint, ascension de la coupole, pincement des côtes. Causes : cancer jusqu’à preuve du contraire chez l’adulte, corps étranger chez l’enfant, bouchon muqueux. Fibroscopie bronchique.",
    CEP, saisie=vrai_faux("V Trachée attirée du côté atteint | Trachée refoulée du côté sain", "V Adulte : cancer à éliminer | Adulte : corps étranger le plus fréquent", "V Opacité homogène rétractile | Opacité hétérogène expansive")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("opth-c3-sil1", "207-07", "imagerie", "Opacité médiastinale : localisation", "unique", 2,
    "Opacité médiastinale : signe localisant sur la radiographie ?",
    ["Signe de la silhouette"],
    ["Médiastin", "Radiographie"],
    "Localisation",
    "Une opacité médiastinale est homogène, à limite externe nette, raccordée en pente douce au médiastin ; on la localise par le signe de la silhouette et le cliché de profil qui précise le siège (antérieur : thymome, goitre plongeant, lymphome, tératome ; moyen : adénopathies, kystes ; postérieur : tumeurs neurogènes) ; scanner injecté ; les masses postérieures justifient une IRM pour préciser les rapports avec le canal rachidien.",
    CEP, saisie=unique("+Signe de la silhouette", "Signe du croissant gazeux", "Ligne de Kerley B", "Signe de Hampton")))
C(Carte("opth-c3-int1", "207-06", "imagerie", "Syndrome interstitiel : aspects", "multiple", 2,
    "Syndrome interstitiel radiologique : aspects ?",
    ["Septas interlobulaires épaissis", "Rayon de miel", "Micronodules"],
    ["Poumon", "Scanner"],
    "Aspects",
    "Le syndrome interstitiel traduit l’atteinte du tissu de soutien du poumon : opacités réticulaires, micronodulaires ou réticulonodulaires, septas interlobulaires épaissis (lignes de Kerley), rayon de miel, verre dépoli ; meilleur examen : scanner thoracique haute résolution ; sans bronchogramme aérique ni confluence (syndrome alvéolaire).",
    CERF, saisie=multiple("+Septas interlobulaires épaissis", "+Rayon de miel", "+Micronodules", "Bronchogramme aérique", "Hyperclarté localisée")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("opth-i3-med1", "207-07", "imagerie", "Opacité médiastinale : démarche", "truefalse", 3,
    "Opacité médiastinale à la radiographie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Médiastin", "Radiographie"],
    "Démarche",
    "Une opacité médiastinale est homogène, à limite externe nette, convexe vers le poumon, raccordée en pente douce au médiastin ; le cliché de profil précise le siège (antérieur, moyen, postérieur) ; l’examen suivant est le scanner thoracique injecté ; les masses postérieures justifient une IRM pour préciser les rapports avec le canal rachidien.",
    CEP, saisie=vrai_faux("V Raccordée en pente douce au médiastin | Raccordée à angle aigu au médiastin", "V IRM si masse postérieure | IRM si masse antérieure", "F Radiographie de face suffisante pour le siège | Profil indispensable pour le siège")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("opth-j3-int1", "207-06", "imagerie", "Syndrome interstitiel", "truefalse", 2,
    "Syndrome interstitiel radiologique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Poumon", "Scanner"],
    "Interstitiel",
    "Le syndrome interstitiel traduit l’atteinte du tissu de soutien du poumon : opacités réticulaires, nodulaires, réticulo-nodulaires, verre dépoli ; il est bien caractérisé par le scanner thoracique haute résolution (meilleur examen) ; à l’inverse le syndrome alvéolaire donne des opacités confluentes à contours flous avec bronchogramme aérien.",
    CEP, saisie=vrai_faux("V Scanner haute résolution : meilleur examen | Radiographie : meilleur examen", "V Opacités réticulo-nodulaires | Opacités confluentes avec bronchogramme", "F Bronchogramme aérien typique de l’interstitiel | Bronchogramme aérien typique de l’alvéolaire")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("opth-t3-cmp1", "207-04", "imagerie", "Pneumothorax compressif : radiographie", "multiple", 2,
    "Pneumothorax compressif : signes radiographiques de compression ?",
    ["Déviation médiastinale controlatérale", "Abaissement de la coupole", "Élargissement des espaces intercostaux"],
    ["Plèvre", "Radiographie"],
    "Compression",
    "Diagnostic d’un épanchement pleural gazeux : radiographie de face (liseré pleural, hyperclarté sans trame) ; signes de compression : déviation médiastinale controlatérale, abaissement de la coupole, élargissement des espaces intercostaux ; échographie (absence de glissement) ; bilan d’une cause (emphysème, maladie spécifique) ; scanner si besoin.",
    CEP, saisie=multiple("+Déviation médiastinale controlatérale", "+Abaissement de la coupole", "+Élargissement des espaces intercostaux", "Ascension de la coupole homolatérale", "Opacité dense de la base")))

# --- questions nouvelles v69 ---
C(Carte("v69-207-01", "207-09", "seuils", "Irradiation d’un cliché", "unique", 5,
    "Radiographie du thorax : à quelle durée d’irradiation naturelle équivaut-elle ?",
    ["Quelques jours"],
    ["Environ 0,02 à 0,1 mSv", "Examen peu irradiant"],
    "Bien moins qu’un scanner",
    "Un cliché de face délivre environ 0,02 à 0,1 mSv, soit quelques jours d’irradiation naturelle (≈ 3 mSv par an en France) ; un scanner thoracique, plusieurs mésieverts.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Quelques jours", "Quelques années", "Un siècle", "Aucune irradiation")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-207-01", "207-02", "maladies", "Fracture de côte", "unique", 5,
    "Fractures de plusieurs côtes sur deux traits : quel danger ?",
    ["Volet costal"],
    ["Respiration paradoxale", "Contusion pulmonaire"],
    "Diagnostic",
    "Au moins 3 côtes consécutives rompues en 2 points : segment mobile paradoxal.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Volet costal", "Emphysème chronique", "Cyphose", "Tumeur osseuse")))
C(Carte("v70-207-02", "207-03", "imagerie", "Épanchement pleural", "unique", 5,
    "Échographie pleurale : aspect d’un épanchement liquidien simple ?",
    ["Anéchogène"],
    ["Au-dessus du diaphragme", "Cloisons si infecté"],
    "Imagerie",
    "Liquide libre noir ; cloisons ou échos internes évoquent pus ou sang.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Anéchogène", "Hyperéchogène", "Brillant avec cône", "Granité gris")))
C(Carte("v70-207-03", "207-04", "imagerie", "Pneumothorax", "unique", 5,
    "Pneumothorax en position couchée : où l’air se collecte-t-il ?",
    ["En avant et en bas"],
    ["Signe du sulcus profond", "Traumatisé"],
    "Imagerie",
    "Couché, l’air monte en avant : cul-de-sac costo-diaphragmatique trop clair et profond.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+En avant et en bas", "À l’apex", "En arrière", "Dans la scissure")))
C(Carte("v70-207-04", "207-09", "imagerie", "Radiographie du thorax", "unique", 5,
    "Cliché thoracique bien inspiré : combien d’arcs costaux postérieurs visibles ?",
    ["10"],
    ["Au-dessus des coupoles", "6 arcs antérieurs"],
    "Nombre",
    "Inspiration correcte : 6 arcs antérieurs ou 9-10 postérieurs au-dessus de la coupole.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+10", "3", "4", "14")))
C(Carte("v70-207-05", "207-09", "imagerie", "Radiographie du thorax", "unique", 5,
    "Radio du thorax de face : comment vérifier l’absence de rotation ?",
    ["Clavicules symétriques"],
    ["Épineuses au milieu", "Critère de qualité"],
    "Imagerie",
    "Extrémités internes des clavicules à égale distance des épineuses.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Clavicules symétriques", "Bronches ouvertes", "Omoplates bien visibles", "Diaphragme plat")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-207-06", "207-04", "imagerie", "Pneumothorax", "unique", 6,
    "Pneumothorax : quel signe échographique permet de l’affirmer ?",
    ["Point poumon"],
    ["Glissement intermittent", "Plus sensible que la radio"],
    "Imagerie",
    "C’est la limite entre poumon décollé et poumon accolé.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Point poumon", "Lignes B diffuses", "Signe du halo", "Bronchogramme aérien")))
C(Carte("v70-207-07", "207-04", "seuils", "Pneumothorax", "unique", 5,
    "Pneumothorax : quel décollement à la radiographie définit un grand volume ?",
    ["≥ 2 cm"],
    ["Au niveau du hile", "Toute la ligne axillaire"],
    "Seuil",
    "Volume et tolérance guident l’évacuation.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+≥ 2 cm", "≥ 2 mm", "≥ 5 mm", "≥ 10 cm")))
C(Carte("v70-207-08", "207-09", "imagerie", "Radiographie thoracique", "unique", 4,
    "Cliché de thorax au lit de face : que semble devenir le cœur ?",
    ["Agrandi"],
    ["Rayon antéropostérieur", "Fausse cardiomégalie"],
    "Imagerie",
    "L’index cardiothoracique n’est pas interprétable couché.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Agrandi", "Rétréci", "Dévié à droite", "Invisible")))
C(Carte("v70-207-09", "207-12", "imagerie", "Médiastin", "unique", 5,
    "Masse du médiastin antérieur : quelle tumeur associée à la myasthénie ?",
    ["Thymome"],
    ["Thymus", "Scanner systématique"],
    "Imagerie",
    "Les « 4 T » antérieurs : thymus, tératome, thyroïde, « terrible » lymphome.",
    ("Société francophone d’imagerie pédiatrique et prénatale · Radiographie thoracique de l’enfant", "https://www.sfip-radiopediatrie.org"), saisie=unique("+Thymome", "Neuroblastome", "Kyste bronchogénique", "Schwannome")))
C(Carte("v70-207-10", "207-12", "imagerie", "Médiastin", "unique", 6,
    "Masse du médiastin postérieur : quelle origine habituelle ?",
    ["Nerveuse"],
    ["Gouttière paravertébrale", "Schwannome"],
    "Imagerie",
    "Neuroblastome chez l’enfant, schwannome chez l’adulte.",
    ("Société francophone d’imagerie pédiatrique et prénatale · Radiographie thoracique de l’enfant", "https://www.sfip-radiopediatrie.org"), saisie=unique("+Nerveuse", "Thymique", "Thyroïdienne", "Germinale")))
C(Carte("v70-207-11", "207-12", "biologie", "Médiastin", "unique", 6,
    "Masse médiastinale antérieure du jeune homme : quels marqueurs doser ?",
    ["AFP et β-hCG"],
    ["Tumeur germinale", "Avant la biopsie"],
    "Biologie",
    "Très élevés, ils permettent de traiter sans biopsie.",
    ("Société francophone d’imagerie pédiatrique et prénatale · Radiographie thoracique de l’enfant", "https://www.sfip-radiopediatrie.org"), saisie=unique("+AFP et β-hCG", "PSA et ACE", "CA 125 et CA 19-9", "Calcitonine et TSH")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-207-12", "207-03", "imagerie", "Épanchement pleural", "unique", 6,
    "Bilan de pleurésie : quand faire idéalement le scanner thoracique ?",
    ["Après évacuation"],
    ["Poumon regonflé", "Injection au temps pleural"],
    "Exploration",
    "Le liquide masque les lésions du parenchyme.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Après évacuation", "Avant toute ponction", "Jamais", "Pendant la toux")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-207-13", "207-03", "imagerie", "Épanchement pleural", "unique", 7,
    "Échographie pleurale : que font craindre des cloisons ?",
    ["Une infection"],
    ["Filaments, poches", "pH abaissé"],
    "Imagerie",
    "Ponctionner et drainer plus tôt.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Une infection", "Une insuffisance cardiaque", "Une hypoalbuminémie", "Un pneumothorax")))
C(Carte("v70-207-14", "207-09", "imagerie", "Radiographie du thorax", "unique", 7,
    "Quelle suspicion justifie un cliché en expiration ?",
    ["Corps étranger bronchique"],
    ["Piégeage d’air", "Enfant"],
    "Imagerie",
    "Le poumon obstrué reste clair et gonflé.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Corps étranger bronchique", "Fracture de côte", "Insuffisance cardiaque", "Sarcoïdose")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-207-15", "207-01", "imagerie", "Opacité pulmonaire", "unique", 7,
    "Radiographie du thorax : quel signe place une opacité dans le médiastin ?",
    ["Raccordement en pente douce"],
    ["Limite externe nette", "Limite interne invisible"],
    "Imagerie",
    "Angle obtus avec le bord du médiastin ; aigu si elle est pulmonaire.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Raccordement en pente douce", "Bronchogramme aérien", "Bords spiculés", "Niveau liquide")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-207-16", "207-02", "signes", "Fracture de côte", "unique", 7,
    "Fracture de côte : quel signe à la palpation ?",
    ["Douleur exquise"],
    ["Reproduite en inspiration profonde", "Compression antéropostérieure"],
    "Sémiologie",
    "Diagnostic souvent clinique.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Douleur exquise", "Crépitation du poumon opposé", "Anesthésie", "Frémissement")))
C(Carte("v70-207-17", "207-02", "imagerie", "Fracture de côte", "unique", 7,
    "Fracture des dernières côtes à gauche : quel organe vérifier ?",
    ["Rate"],
    ["FAST échographie", "Rein gauche aussi"],
    "Anatomie",
    "À droite : le foie.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Rate", "Vessie", "Estomac distal", "Pancréas")))
C(Carte("v70-207-18", "207-02", "medicaments", "Fracture de côte", "unique", 7,
    "Fracture simple de côte : quelle est la base du traitement ?",
    ["Antalgiques efficaces"],
    ["Kinésithérapie respiratoire", "Pas de contention"],
    "Repère",
    "Prévenir l’atélectasie.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Antalgiques efficaces", "Bandage serré", "Anticoagulant curatif", "Corticoïdes")))
C(Carte("v70-207-19", "207-05", "imagerie", "Syndrome alvéolaire", "unique", 7,
    "Opacités alvéolaires en ailes de papillon : quelle cause ?",
    ["Œdème pulmonaire"],
    ["Bilatérales, péri-hilaires", "Cœur gros"],
    "Imagerie",
    "Régresse en heures sous diurétiques.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Œdème pulmonaire", "Pneumothorax", "Tuberculose", "Mésothéliome")))
C(Carte("v70-207-20", "207-05", "etiologies", "Syndrome alvéolaire", "unique", 7,
    "Opacités diffuses et anémie aiguë sans crachat : quelle cause ?",
    ["Hémorragie intra-alvéolaire"],
    ["Lavage de plus en plus rouge", "Vascularite à ANCA"],
    "Étiologie",
    "Sidérophages au lavage.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Hémorragie intra-alvéolaire", "Pneumonie", "Atélectasie", "Emphysème")))
C(Carte("v70-207-21", "207-05", "imagerie", "Syndrome alvéolaire", "unique", 7,
    "Opacité systématisée avec bronchogramme et sans rétraction : quelle lésion ?",
    ["Condensation"],
    ["Volume conservé", "Pneumonie lobaire"],
    "Imagerie",
    "L’atélectasie attire le médiastin.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Condensation", "Atélectasie", "Pleurésie", "Paralysie diaphragmatique")))
C(Carte("v70-207-22", "207-10", "imagerie", "Thymus", "unique", 7,
    "Thymus normal : jusqu’à quel âge le voit-on sur le cliché ?",
    ["2 à 3 ans"],
    ["Involution progressive", "Voile médiastinal"],
    "Repère",
    "Au-delà : suspecter une masse.",
    ("Société francophone d’imagerie pédiatrique et prénatale · Radiographie thoracique de l’enfant", "https://www.sfip-radiopediatrie.org"), saisie=unique("+2 à 3 ans", "5 semaines", "10 ans", "18 ans")))
C(Carte("v70-207-23", "207-10", "imagerie", "Thymus", "unique", 7,
    "Thymus normal : que devient la trachée ?",
    ["Non déviée"],
    ["Tissu mou", "Pas d’effet de masse"],
    "Principe",
    "Déviation : scanner ou échographie.",
    ("Société francophone d’imagerie pédiatrique et prénatale · Radiographie thoracique de l’enfant", "https://www.sfip-radiopediatrie.org"), saisie=unique("+Non déviée", "Comprimée", "Refoulée à droite", "Élargie")))
C(Carte("v70-207-24", "207-10", "imagerie", "Thymus", "unique", 7,
    "Doute sur un thymus du nourrisson : quel examen complémentaire ?",
    ["Échographie"],
    ["Non irradiante", "Aspect homogène, vaisseaux linéaires"],
    "Exploration",
    "IRM si doute persistant.",
    ("Société francophone d’imagerie pédiatrique et prénatale · Radiographie thoracique de l’enfant", "https://www.sfip-radiopediatrie.org"), saisie=unique("+Échographie", "Scintigraphie", "Scanner injecté", "TEP")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-207-25", "207-08", "imagerie", "Atélectasie", "unique", 7,
    "Atélectasie du lobe supérieur droit : quelle structure est attirée ?",
    ["Petite scissure vers le haut"],
    ["Signe de Golden si tumeur hilaire", "Trachée déviée"],
    "Anatomie",
    "S inversé.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Petite scissure vers le haut", "Coupole gauche", "Grande scissure gauche", "Bouton aortique")))
C(Carte("v70-207-26", "207-11", "maladies", "Masse médiastinale", "unique", 7,
    "Nourrisson : quelle image médiastinale normale ressemble à une voile ?",
    ["Thymus"],
    ["Bord ondulé", "Régresse après 3 ans"],
    "Diagnostic",
    "Pas d’effet de masse.",
    ("Société francophone d’imagerie pédiatrique et prénatale · Radiographie thoracique de l’enfant", "https://www.sfip-radiopediatrie.org"), saisie=unique("+Thymus", "Œsophage", "Cœur dilaté", "Hernie")))
C(Carte("v71-207-01", "207-11", "complications", "Endormir un enfant comprimé", "unique", 7,
    "Que risque l’enfant au médiastin volumineux si on l’endort ?",
    ["Arrêt respiratoire"],
    ["Trachée écrasée couché", "Biopsie sous anesthésie locale"],
    "Risque",
    "Le tonus musculaire maintient la trachée ouverte : on évite sédation et décubitus.",
    ("Société francophone d’imagerie pédiatrique et prénatale · Radiographie thoracique de l’enfant", "https://www.sfip-radiopediatrie.org"), saisie=unique("+Arrêt respiratoire", "Convulsion", "Hypoglycémie", "Hémorragie")))
C(Carte("v71-207-02", "207-11", "imagerie", "Voile sur la radio", "unique", 4,
    "Quel organe donne une image en voile de bateau chez le bébé ?",
    ["Thymus"],
    ["Normal jusqu’à 2 ou 3 ans", "Pas de compression"],
    "Organe",
    "Il fond lors d’un stress ou sous corticoïdes, puis regrossit.",
    ("Société francophone d’imagerie pédiatrique et prénatale · Radiographie thoracique de l’enfant", "https://www.sfip-radiopediatrie.org"), saisie=unique("+Thymus", "Cœur", "Thyroïde", "Œsophage")))
C(Carte("v71-207-03", "207-11", "imagerie", "Masse entre les poumons", "unique", 4,
    "Quel examen précise les rapports d’une masse du médiastin avec les vaisseaux ?",
    ["Scanner thoracique injecté"],
    ["Avant toute biopsie", "Loge antérieure, moyenne ou postérieure"],
    "Examen",
    "Il situe la masse et oriente vers son origine.",
    ("Société francophone d’imagerie pédiatrique et prénatale · Radiographie thoracique de l’enfant", "https://www.sfip-radiopediatrie.org"), saisie=unique("+Scanner thoracique injecté", "Radiographie de profil", "Échographie cervicale", "Fibroscopie")))
C(Carte("v71-207-04", "207-01", "imagerie", "Aller voir dans la bronche", "unique", 2,
    "Masse hilaire de 4 cm d’un fumeur : comment obtenir la preuve ?",
    ["Fibroscopie bronchique"],
    ["Biopsies", "Lésion proximale"],
    "Examen",
    "Une lésion périphérique se ponctionne plutôt sous scanner.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Fibroscopie bronchique", "Radiographie de contrôle", "Ponction lombaire", "Marqueurs tumoraux seuls")))
C(Carte("v71-207-05", "207-01", "imagerie", "Une colline, pas une falaise", "unique", 4,
    "Opacité extrapulmonaire du médiastin : quel aspect du bord avec le poumon ?",
    ["Raccordement en pente douce"],
    ["Limite externe nette", "Limite interne invisible"],
    "Aspect",
    "La limite interne se confond avec le cœur ou les vaisseaux.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Raccordement en pente douce", "Bord spiculé", "Angle aigu avec la plèvre", "Contour polylobé à cavité")))
C(Carte("v71-207-06", "207-05", "imagerie", "Lignes de Kerley", "unique", 1,
    "Lignes de Kerley et épanchements bilatéraux : quelle cause ?",
    ["Œdème pulmonaire"],
    ["Redistribution vers les sommets", "Cœur gros"],
    "Cause",
    "Les lignes de Kerley traduisent l’œdème des septa.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Œdème pulmonaire", "Emphysème", "Pneumothorax", "Sarcoïdose ganglionnaire")))
C(Carte("v71-207-07", "207-05", "imagerie", "Des bronches noires dans du blanc", "unique", 1,
    "Bronchogramme aérien : que traduit-il ?",
    ["Condensation"],
    ["Alvéoles pleines", "Bronches perméables"],
    "Lésion",
    "Les alvéoles pleines font ressortir les bronches.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Condensation", "Hyperinflation", "Pneumothorax", "Bulle d’emphysème")))
C(Carte("v71-207-08", "207-05", "maladies", "Rein et poumon", "unique", 2,
    "Syndrome de Goodpasture : quelle atteinte pulmonaire ?",
    ["Hémorragie intra-alvéolaire"],
    ["Anti-membrane basale", "Hémoglobine en chute"],
    "Atteinte",
    "Le lavage ramène un liquide qui rosit au fil des tubes.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Hémorragie intra-alvéolaire", "Fibrose des sommets", "Pneumothorax récidivant", "Abcès excavé")))
C(Carte("v71-207-09", "207-09", "sante-publique", "Une dose à relativiser", "unique", 1,
    "Cliché du thorax : combien de temps de rayonnement naturel cela représente-t-il ?",
    ["Quelques jours"],
    ["Environ 0,02 mSv", "Scanner bien plus irradiant"],
    "Durée",
    "Un scanner irradie cent fois plus environ.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Quelques jours", "Quelques minutes", "Quelques années", "Un siècle")))
C(Carte("v71-207-10", "207-09", "imagerie", "Compter les arcs", "unique", 1,
    "Radio du thorax : quel nombre d’arcs postérieurs visibles signe une bonne inspiration ?",
    ["10"],
    ["Au-dessus de la coupole", "Six arcs antérieurs"],
    "Nombre",
    "En avant, on en compte six.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+10", "5", "7", "14")))
C(Carte("v71-207-11", "207-09", "imagerie", "Un repère osseux", "unique", 1,
    "Trachée qui semble déviée : quel repère vérifie que le patient est bien de face ?",
    ["Clavicules symétriques"],
    ["Par rapport aux épineuses", "Rotation"],
    "Repère",
    "On mesure leur distance aux épineuses.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Clavicules symétriques", "Coupoles à la même hauteur", "Omoplates dégagées", "Bulle gastrique visible")))
C(Carte("v71-207-12", "207-09", "imagerie", "Un effet de distance", "unique", 2,
    "Incidence antéropostérieure au lit : quel aspect trompeur prend le cœur ?",
    ["Agrandi"],
    ["Rayon proche", "Index non interprétable"],
    "Aspect",
    "L’index cardiothoracique n’est plus interprétable.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Agrandi", "Rétréci et vertical", "Dévié à droite", "Flou")))
C(Carte("v71-207-13", "207-09", "complications", "Un côté trop clair", "unique", 2,
    "Enfant : hémithorax clair piégeant l’air en fin d’expiration : quelle cause ?",
    ["Corps étranger bronchique"],
    ["Cacahuète", "Médiastin refoulé"],
    "Cause",
    "Une bronchoscopie rigide l’enlève.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Corps étranger bronchique", "Pneumonie franche lobaire aiguë", "Pleurésie", "Fracture de côte")))
C(Carte("v71-207-14", "207-10", "imagerie", "Une voile sur le cliché", "unique", 1,
    "Élargissement médiastinal antérieur en voile de bateau : jusqu’à quel âge est-ce banal ?",
    ["2 à 3 ans"],
    ["Bord ondulé par les côtes", "Involution ensuite"],
    "Âge",
    "Il involue ensuite progressivement.",
    ("Société francophone d’imagerie pédiatrique et prénatale · Radiographie thoracique de l’enfant", "https://www.sfip-radiopediatrie.org"), saisie=unique("+2 à 3 ans", "2 à 3 jours", "10 à 12 ans", "15 à 18 ans")))
C(Carte("v71-207-15", "207-10", "imagerie", "Sans rayons", "unique", 1,
    "Ombre médiastinale douteuse à 6 mois : quel examen non irradiant demander ?",
    ["Échographie"],
    ["Aspect en ciel étoilé", "Sonde sus-sternale"],
    "Examen",
    "Le thymus y a un aspect en ciel étoilé.",
    ("Société francophone d’imagerie pédiatrique et prénatale · Radiographie thoracique de l’enfant", "https://www.sfip-radiopediatrie.org"), saisie=unique("+Échographie", "Scanner injecté", "TEP", "Tomographie")))
C(Carte("v71-207-16", "207-10", "imagerie", "Il ne pousse personne", "unique", 2,
    "Médiastin large chez un nourrisson bien portant : quelle position garde la trachée ?",
    ["Non déviée"],
    ["Organe souple", "Vaisseaux visibles au travers"],
    "Position",
    "C’est un organe souple, qui ne comprime rien.",
    ("Société francophone d’imagerie pédiatrique et prénatale · Radiographie thoracique de l’enfant", "https://www.sfip-radiopediatrie.org"), saisie=unique("+Non déviée", "Déviée à droite", "Déviée à gauche", "Écrasée d’avant en arrière")))
C(Carte("v71-207-17", "207-02", "complications", "Un morceau de thorax qui flotte", "unique", 2,
    "Portion de paroi thoracique qui s’enfonce à l’inspiration : quel nom ?",
    ["Volet costal"],
    ["Trois côtes voisines, deux foyers", "Respiration paradoxale"],
    "Lésion",
    "La contusion pulmonaire sous-jacente fait la gravité.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Volet costal", "Thorax en entonnoir", "Emphysème médiastinal", "Pneumothorax ouvert")))
C(Carte("v71-207-18", "207-02", "complications", "Ce que cachent les côtes 9 à 11", "unique", 2,
    "Traits sur la 10e et la 11e côte gauches, douleur de l’épaule : quel viscère explorer ?",
    ["Rate"],
    ["Échographie en urgence", "Signe de Kehr"],
    "Organe",
    "Une rupture peut se révéler en deux temps.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Rate", "Rein droit", "Vésicule", "Appendice")))
C(Carte("v71-207-19", "207-02", "medicaments", "Pour qu’il ose tousser", "unique", 1,
    "Deux côtes cassées sans complication : que doit-on assurer pour éviter l’encombrement ?",
    ["Antalgiques efficaces"],
    ["Paliers, puis bloc si besoin", "Kinésithérapie"],
    "Traitement",
    "Un bandage serré gêne la ventilation.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Antalgiques efficaces", "Bandage thoracique serré", "Alitement strict", "Antibiotique préventif")))
C(Carte("v71-207-20", "207-02", "signes", "Un point précis sous le doigt", "unique", 1,
    "Thorax heurté sur une marche : quel signe de palpation évoque la côte cassée ?",
    ["Douleur exquise"],
    ["Point localisé", "Radiographie souvent normale"],
    "Signe",
    "La radiographie simple passe à côté d’une fracture sur deux.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Douleur exquise", "Matité franche", "Souffle continu", "Frémissement vibratoire")))
C(Carte("v71-207-21", "207-03", "imagerie", "Une courbe concave", "unique", 2,
    "Pleurésie libre, cliché debout : comment nomme-t-on son bord supérieur ?",
    ["Ligne de Damoiseau"],
    ["Concave en haut et en dedans", "Cul-de-sac comblé"],
    "Nom",
    "Un niveau horizontal fait évoquer un hydropneumothorax.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Ligne de Damoiseau", "Ligne de Kerley", "Ligne de Shenton", "Ligne de Beau")))
C(Carte("v71-207-22", "207-03", "imagerie", "Le cul-de-sac s’émousse", "unique", 2,
    "Pleurésie sur une radiographie debout : à partir de quelle quantité la voit-on ?",
    ["Environ 200 mL"],
    ["Cul-de-sac latéral émoussé", "Moins de profil"],
    "Volume",
    "L’échographie détecte dès quelques dizaines de millilitres.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Environ 200 mL", "Environ 5 mL", "Environ 1 500 mL", "Environ 3 000 mL")))
C(Carte("v71-207-23", "207-03", "imagerie", "Un voile gris", "unique", 2,
    "Pleurésie chez un patient allongé sur le dos : quel aspect radiologique ?",
    ["Grisaille diffuse de l’hémithorax"],
    ["Liquide étalé derrière le poumon", "Vaisseaux encore visibles"],
    "Aspect",
    "On peut le prendre pour un poumon simplement moins aéré.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Grisaille diffuse de l’hémithorax", "Niveau hydroaérique net", "Opacité ronde", "Hyperclarté du sommet")))
C(Carte("v71-207-24", "207-03", "imagerie", "Noir à l’écran", "unique", 1,
    "Transsudat vu à l’échographie : quel aspect a le liquide ?",
    ["Anéchogène"],
    ["Noir homogène", "Pas de cloison"],
    "Aspect",
    "Des échos mobiles font craindre du sang ou du pus.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Anéchogène", "Hyperéchogène", "Cloisonné", "Calcifié")))
C(Carte("v71-207-25", "207-03", "imagerie", "D’abord vider", "unique", 2,
    "Pleurésie abondante sans cause : à quel moment le scanner sera-t-il le plus utile ?",
    ["Après évacuation"],
    ["Poumon et plèvre visibles", "Injection"],
    "Moment",
    "Le liquide comprime le poumon et cache une tumeur.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Après évacuation", "Avant toute ponction", "Un an plus tard", "Pendant la ponction")))
C(Carte("v71-207-26", "207-03", "etiologies", "Des toiles d’araignée", "unique", 2,
    "Pleurésie fébrile, travées à l’échographie : que suspecter ?",
    ["Une infection"],
    ["pH bas", "Drainage nécessaire"],
    "Cause",
    "Des fibrinolytiques intrapleuraux peuvent aider.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Une infection", "Une insuffisance cardiaque", "Une hypoalbuminémie", "Une cirrhose")))
C(Carte("v71-207-27", "207-03", "imagerie", "Au lit du malade", "unique", 1,
    "Patient intubé, base grise : quel examen confirme un peu de liquide ?",
    ["Échographie pleurale"],
    ["Sans déplacement", "Guide la ponction"],
    "Examen",
    "Elle est plus sensible que la radiographie couchée.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Échographie pleurale", "Radiographie de profil debout", "Scintigraphie", "IRM thoracique")))
C(Carte("v71-207-28", "207-11", "imagerie", "Des bosses dans le médiastin", "unique", 2,
    "Image médiastinale, thymus ou tumeur : quel contour inquiète ?",
    ["Une masse polylobée"],
    ["Compression des voies aériennes", "Calcifications"],
    "Contour",
    "Le thymus normal est souple et ne comprime rien.",
    ("Société francophone d’imagerie pédiatrique et prénatale · Radiographie thoracique de l’enfant", "https://www.sfip-radiopediatrie.org"), saisie=unique("+Une masse polylobée", "Un bord ondulé", "Une forme en voile", "Un bord lisse et souple")))
C(Carte("v71-207-29", "207-04", "imagerie", "La frontière mobile", "unique", 7,
    "Endroit où le glissement réapparaît à chaque inspiration : quel est ce signe ?",
    ["Le point poumon"],
    ["Spécificité 100 %", "Limite du décollement"],
    "Signe",
    "Il aide aussi à estimer l’étendue du décollement.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Le point poumon", "La ligne A", "La ligne B", "Le signe du rideau")))
C(Carte("v71-207-30", "207-04", "imagerie", "Un écran immobile", "unique", 6,
    "Échographie d’un hémithorax sans murmure : quel signe évoque un pneumothorax ?",
    ["L’abolition du glissement pleural"],
    ["Mode TM en code-barres", "Point poumon"],
    "Signe",
    "Une intubation sélective ou une symphyse donnent le même aspect.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+L’abolition du glissement pleural", "Des lignes B diffuses", "Une hépatisation", "Un épanchement anéchogène")))
C(Carte("v71-207-31", "207-04", "imagerie", "Ça bouge, donc ça va", "unique", 6,
    "Pneumothorax éliminé sous la sonde : quel signe l’a permis ?",
    ["Un glissement pleural présent"],
    ["Aspect de bord de mer", "Contact des feuillets"],
    "Signe",
    "La conclusion ne vaut que sous la sonde.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Un glissement pleural présent", "Une ligne A isolée", "Un point poumon", "Un code-barres")))
C(Carte("v71-207-32", "207-08", "imagerie", "Le S de Golden", "unique", 7,
    "Signe du S de Golden : quelle ligne se déplace ?",
    ["Petite scissure vers le haut"],
    ["Tumeur hilaire", "Lobe rétracté"],
    "Déplacement",
    "La convexité inférieure correspond à la tumeur.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Petite scissure vers le haut", "Grande scissure vers l’avant", "Coupole vers le bas", "Trachée vers la gauche")))
C(Carte("v71-207-33", "207-01", "imagerie", "Un bord qui s’efface", "unique", 5,
    "Bord droit du cœur invisible sur le cliché : que conclure selon la silhouette ?",
    ["Deux opacités au contact"],
    ["Lobe moyen", "Même densité"],
    "Conclusion",
    "Si le bord reste visible, l’opacité est postérieure.",
    ("Collège des enseignants de radiologie de France (CERF) · Imagerie thoracique", "https://www.sfrnet.org"), saisie=unique("+Deux opacités au contact", "Deux opacités à distance", "Un cœur trop petit", "Un cliché surexposé")))
C(Carte("v71-207-34", "207-04", "imagerie", "L’air monte, même couché", "unique", 5,
    "Pneumothorax en position couchée : où poser la sonde d’échographie pour trouver l’air ?",
    ["En avant du thorax"],
    ["Air collecté au point haut", "Cliché de face trompeur"],
    "Site",
    "L’échographie ou le scanner est plus sensible.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+En avant du thorax", "Dans le dos", "Au creux sus-claviculaire", "Sous l’omoplate")))
C(Carte("v71-207-35", "207-04", "imagerie", "Un médiastin poussé", "unique", 5,
    "Pneumothorax compressif à la radiographie : que devient la trachée ?",
    ["Refoulée du côté sain"],
    ["Coupole abaissée", "Exsufflation sans attendre"],
    "Déviation",
    "Une atélectasie attire, elle, le médiastin vers la lésion.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 207 Opacités et masses intrathoraciques", "https://www.splf.fr"), saisie=unique("+Refoulée du côté sain", "Attirée vers le poumon décollé", "Toujours médiane", "Élargie en entonnoir")))
