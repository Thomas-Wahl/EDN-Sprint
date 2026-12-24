"""Item 302 · Tumeurs cutanées, épithéliales et mélaniques."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

CEDEF = ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org")
INCA = ("INCa · Mélanome cutané, épidémiologie et prévention", "https://www.e-cancer.fr")
HASM = ("HAS · Stratégie de diagnostic précoce du mélanome, 2006", "https://www.has-sante.fr")
SFD = ("SFD · Recommandations carcinome épidermoïde cutané, 2009, et carcinome basocellulaire, 2004", "https://www.sfdermato.org")
AJCC = ("AJCC Cancer Staging Manual, 8e édition · Mélanome", "https://doi.org/10.3322/caac.21409")

LOT = Lot(items=[302], theme={302: "derm"}, icone={302: "skin"}, etiquette={302: "Tumeurs cutanées"})
C = LOT.cartes.append

C(Carte("tcut-classif", "302-01", "maladies", "Tumeurs cutanées bénignes ou malignes", "sort", 1,
    "Tumeur cutanée bénigne ou maligne ?",
    ["Bénignes : nævus, kératose séborrhéique, verrue ; malignes : CBC, CE, mélanome"],
    ["Précancéreuse : kératose actinique", "Épithéliales et mélaniques"],
    "Nature",
    "Tumeurs épithéliales bénignes : verrues (HPV), kératoses séborrhéiques, molluscum contagiosum ; tumeurs mélanocytaires bénignes : nævus. Lésion précancéreuse : kératose actinique. Tumeurs malignes : carcinome basocellulaire, carcinome épidermoïde (spinocellulaire), mélanome.",
    CEDEF, saisie=tri("Bénigne", "Maligne", a=["Nævus", "Kératose séborrhéique", "Verrue vulgaire"], b=["Carcinome basocellulaire", "Carcinome épidermoïde", "Mélanome"])))
C(Carte("tcut-verrues", "302-02", "maladies", "Verrues à HPV", "match", 2,
    "Associe chaque lésion à HPV à sa présentation.",
    ["Vulgaire : kératosique des mains ; myrmécie : plantaire douloureuse ; plane : visage ; condylome : génital"],
    ["Points noirs", "Dermatoglyphes interrompus"],
    "HPV",
    "Verrue vulgaire : papule kératosique à surface irrégulière, mains et doigts. Verrue plantaire myrmécie (HPV1) : endophytique, douloureuse à la pression, interrompant les dermatoglyphes, avec points noirs (capillaires thrombosés). Verrue en mosaïque : plaque kératosique peu douloureuse. Verrues planes (HPV3) : petites papules chamois du visage et du dos des mains. Condylomes (HPV6 et 11) : lésions anogénitales exophytiques.",
    CEDEF, saisie=appariement(("Papule kératosique des doigts", "Verrue vulgaire"), ("Lésion plantaire douloureuse avec points noirs", "Myrmécie"), ("Petites papules chamois du visage", "Verrues planes"), ("Lésions exophytiques anogénitales", "Condylomes"))))
C(Carte("tcut-verrue-durillon", "302-02", "signes", "Verrue plantaire ou durillon", "sort", 2,
    "Argument pour une verrue plantaire ou pour un durillon ?",
    ["Verrue : dermatoglyphes interrompus, points noirs ; durillon : dermatoglyphes conservés, zone d’appui"],
    ["Pression", "Râpage"],
    "Dermatoglyphes",
    "La verrue plantaire interrompt les dermatoglyphes, montre des points noirs (capillaires thrombosés) après décapage et est douloureuse à la pression latérale. Le durillon (hyperkératose mécanique) siège sur une zone d’appui, conserve les dermatoglyphes et est douloureux à la pression verticale.",
    CEDEF, saisie=tri("Verrue plantaire", "Durillon", a=["Dermatoglyphes interrompus", "Points noirs après décapage", "Douleur au pincement latéral"], b=["Dermatoglyphes conservés", "Siège sur une zone d’appui", "Douleur à la pression verticale"])))
C(Carte("tcut-epid", "302-03", "sante-publique", "Épidémiologie des cancers cutanés", "match", 2,
    "Associe chaque cancer cutané à sa part approximative.",
    ["CBC 70 %, CE 20 %, mélanome 10 %"],
    ["Incidence croissante", "Premier cancer humain"],
    "Fréquence",
    "Les carcinomes cutanés sont les cancers les plus fréquents chez l’humain. Parmi les cancers cutanés : carcinome basocellulaire environ 70 %, carcinome épidermoïde environ 20 %, mélanome environ 10 % (près de 18 000 nouveaux cas par an en France, incidence en augmentation, environ 2 000 décès annuels). Principal facteur : exposition aux UV.",
    INCA, saisie=appariement(("Carcinome basocellulaire", "70 %"), ("Carcinome épidermoïde", "20 %"), ("Mélanome", "10 %"))))
C(Carte("tcut-pec", "302-04", "prises-en-charge", "Principes de prise en charge", "multi", 2,
    "Principes de la prise en charge d’une tumeur cutanée suspecte ?",
    ["Exérèse ou biopsie avec histologie, examen cutané complet, RCP, photoprotection, surveillance"],
    ["Histologie indispensable", "Autosurveillance"],
    "Histologie",
    "Toute lésion suspecte de malignité doit avoir une confirmation histologique (exérèse complète, ou biopsie si lésion étendue ou siège difficile ; exérèse complète d’emblée si suspicion de mélanome). Examen cutané complet et des aires ganglionnaires, décision en réunion de concertation pluridisciplinaire pour les formes à risque, éducation à l’autosurveillance et à la photoprotection, surveillance dermatologique prolongée.",
    CEDEF, saisie=multiple("+Examen histologique", "+Examen cutané complet", "+Photoprotection", "+Surveillance dermatologique", "Biopsie partielle d’un mélanome suspect", "Destruction par cryothérapie sans histologie d’une lésion suspecte")))
C(Carte("tcut-cbc", "302-05", "signes", "Carcinome basocellulaire", "multi", 1,
    "Caractéristiques du carcinome basocellulaire ?",
    ["Perle translucide télangiectasique, zones photoexposées, jamais sur les muqueuses"],
    ["Pas de précurseur", "Invasion locale"],
    "Bordure caractéristique",
    "Le carcinome basocellulaire survient après 50 ans, surtout sur le visage et les zones photoexposées, jamais sur les muqueuses, sans lésion précancéreuse. Lésion élémentaire : la perle, papule translucide, rosée, parcourue de télangiectasies. Formes : nodulaire, superficielle (plaque érythémateuse du tronc à bordure perlée), sclérodermiforme (mal limitée, de pronostic péjoratif), ulcérée, pigmentée.",
    CEDEF, saisie=multiple("+Perle translucide", "+Télangiectasies", "+Visage", "+Pas de lésion précancéreuse", "Atteinte des muqueuses", "Métastases ganglionnaires fréquentes")))
C(Carte("tcut-ce", "302-05", "signes", "Carcinome épidermoïde", "multi", 2,
    "Caractéristiques du carcinome épidermoïde cutané ?",
    ["Lésion ulcéro-bourgeonnante indurée, souvent sur kératose actinique, peau et muqueuses, adénopathies"],
    ["Lèvre inférieure", "Immunodéprimé"],
    "Induration",
    "Le carcinome épidermoïde naît souvent sur une lésion précancéreuse (kératose actinique, leucoplasie, cicatrice de brûlure, ulcère chronique, lichen scléreux) : tumeur ulcéro-bourgeonnante ou croûteuse, infiltrée et indurée à la palpation, des zones photoexposées (visage, lèvre inférieure, dos des mains) ou des muqueuses. Il peut métastaser, surtout par voie lymphatique : palper les aires ganglionnaires. Diagnostic histologique.",
    CEDEF, saisie=multiple("+Base indurée", "+Kératose actinique préalable", "+Possibles métastases ganglionnaires", "+Atteinte possible des muqueuses", "Perle translucide", "Pas de risque métastatique")))
C(Carte("tcut-cbc-ce", "302-05", "maladies", "Basocellulaire ou épidermoïde", "sort", 2,
    "Carcinome basocellulaire ou épidermoïde ?",
    ["CBC : perle, pas de métastase ; CE : précurseur, muqueuses, métastases"],
    ["Pronostic", "Muqueuses"],
    "Différences",
    "Carcinome basocellulaire : pas de lésion précurseur, perle, jamais muqueux, malignité locale (pas de métastase sauf exception). Carcinome épidermoïde : sur lésion précancéreuse, peau et muqueuses, lésion indurée, évolution rapide, risque de métastases ganglionnaires et viscérales, très fréquent chez le transplanté.",
    SFD, saisie=tri("Basocellulaire", "Épidermoïde", a=["Perle translucide", "Absence de métastase", "Forme sclérodermiforme"], b=["Sur kératose actinique", "Lèvre inférieure", "Métastases ganglionnaires possibles"])))
C(Carte("tcut-pronostic", "302-06", "complications", "Pronostic des carcinomes", "truefalse", 2,
    "Pronostic des carcinomes cutanés : vrai ou faux ?",
    ["CBC : récidive locale, pas de métastase ; CE : métastases dans quelques %"],
    ["Facteurs de risque", "Transplantés"],
    "Pronostic",
    "Le carcinome basocellulaire est de bon pronostic vital mais peut être délabrant localement (formes négligées, sclérodermiformes, zones à haut risque de récidive comme le nez et les oreilles). Le carcinome épidermoïde métastase dans quelques % des cas, davantage pour les tumeurs de plus de 2 cm, épaisses, peu différenciées, avec engainement nerveux, de la lèvre ou de l’oreille, et chez l’immunodéprimé.",
    SFD, saisie=vrai_faux("V Le basocellulaire peut être délabrant localement | Le basocellulaire n’est pas délabrant", "F Le basocellulaire métastase fréquemment | Le basocellulaire métastase exceptionnellement", "V L’immunodépression aggrave le pronostic de l’épidermoïde | L’immunodépression améliore le pronostic de l’épidermoïde", "V La localisation labiale est à haut risque | La localisation labiale est à faible risque")))
C(Carte("tcut-prevention", "302-07", "prises-en-charge", "Prévention des carcinomes", "multi", 2,
    "Mesures de prévention des carcinomes cutanés ?",
    ["Photoprotection vestimentaire et solaire, éviction 12-16 h, traitement des kératoses actiniques, suivi des transplantés"],
    ["UV cumulés", "Cabines UV"],
    "UV",
    "Prévention : photoprotection (éviter l’exposition entre 12 et 16 h, vêtements, chapeau, lunettes, crème solaire d’indice élevé en complément), proscrire les cabines de bronzage, traiter les kératoses actiniques (cryothérapie, topiques, photothérapie dynamique), suivi dermatologique annuel des transplantés et immunodéprimés, surveillance des cicatrices et plaies chroniques.",
    CEDEF, saisie=multiple("+Éviter le soleil entre 12 et 16 h", "+Vêtements couvrants", "+Traitement des kératoses actiniques", "+Suivi des transplantés", "Crème solaire suffisante", "Séances d’UV préparatoires")))
C(Carte("tcut-naevus-def", "302-08", "maladies", "Nævus", "multi", 2,
    "Nævus : vrai pour quels éléments ?",
    ["Tumeur bénigne mélanocytaire ; nombre favorisé par les UV dans l’enfance et le phototype clair"],
    ["Congénital ou acquis", "Nombre élevé"],
    "Cellules pigmentaires",
    "Le nævus est une tumeur bénigne (hamartome) des mélanocytes, congénital ou acquis. Le nombre de nævus acquis dépend de facteurs génétiques (phototype clair, antécédents familiaux) et de l’exposition solaire dans l’enfance. Un grand nombre de nævus (plus de 50), des nævus atypiques ou un nævus congénital géant sont des marqueurs de risque de mélanome. La plupart des mélanomes naissent de novo.",
    CEDEF, saisie=multiple("+Prolifération bénigne de mélanocytes", "+Favorisé par les UV dans l’enfance", "+Plus fréquent chez le phototype clair", "+Marqueur de risque de mélanome si nombreux", "La plupart des mélanomes naissent sur un nævus", "Exérèse préventive")))
C(Carte("tcut-naevus-diff", "302-09", "maladies", "Diagnostics différentiels des nævus", "match", 2,
    "Associe chaque lésion pigmentée à sa caractéristique.",
    ["Kératose séborrhéique : posée, kératosique ; histiocytofibrome : fossette au pincement"],
    ["Dermoscopie", "Mélanome"],
    "Différentiel",
    "Diagnostics différentiels : kératose séborrhéique (lésion brune « posée » sur la peau, verruqueuse, avec grains cornés, du sujet âgé), histiocytofibrome (nodule dur enchâssé, signe de la fossette au pincement), angiome thrombosé (noir bleuté, d’apparition brutale), carcinome basocellulaire pigmenté (perles pigmentées), lentigo solaire (macule brune des zones exposées), et surtout le mélanome.",
    CEDEF, saisie=appariement(("Lésion brune posée, verruqueuse, du sujet âgé", "Kératose séborrhéique"), ("Nodule dur avec signe de la fossette", "Histiocytofibrome"), ("Lésion noir bleuté apparue brutalement", "Angiome thrombosé"), ("Macule brune des mains chez un sujet âgé", "Lentigo solaire"))))
C(Carte("tcut-naevus-physio", "302-10", "mecanismes", "Physiopathologie des nævus", "truefalse", 3,
    "Physiopathologie des nævus : vrai ou faux ?",
    ["Prolifération de mélanocytes en thèques, jonctionnel puis composé puis dermique, mutation BRAF"],
    ["Sénescence", "Évolution avec l’âge"],
    "Thèques",
    "Les nævus résultent d’une prolifération de mélanocytes regroupés en thèques, d’abord à la jonction dermo-épidermique (nævus jonctionnel, plan pigmenté), puis à la jonction et dans le derme (composé), puis uniquement dermique (nævus dermique, en relief, peu pigmenté), avec régression possible chez le sujet âgé. Les nævus acquis portent souvent une mutation activatrice de BRAF, les congénitaux de NRAS ; la prolifération s’arrête par sénescence.",
    CEDEF, saisie=vrai_faux("V Les mélanocytes se regroupent en thèques | Les mélanocytes restent isolés", "V Le nævus dermique est en relief et peu pigmenté | Le nævus dermique est plan et très pigmenté", "F Une mutation de BRAF signe un mélanome | Une mutation de BRAF est fréquente dans les nævus", "V Les nævus peuvent régresser avec l’âge | Les nævus ne régressent pas")))
C(Carte("tcut-abcde", "302-11", "signes", "Règle ABCDE", "match", 1,
    "Associe chaque lettre de la règle ABCDE au critère de mélanome.",
    ["Asymétrie, Bords, Couleur, Diamètre, Évolution"],
    ["Vilain petit canard", "Évolution le plus important"],
    "ABCDE",
    "Règle ABCDE : Asymétrie, Bords irréguliers, Couleur inhomogène (plusieurs teintes), Diamètre supérieur à 6 mm, Évolution (taille, forme, couleur, relief), critère le plus important. Le signe du « vilain petit canard » (lésion différente des autres nævus du patient) complète la règle. Toute lésion suspecte justifie une exérèse complète avec histologie.",
    HASM, saisie=appariement(("A", "Asymétrie"), ("B", "Bords irréguliers"), ("C", "Couleur inhomogène"), ("D", "Diamètre supérieur à 6 mm"), ("E", "Évolution"))))
C(Carte("tcut-formes", "302-11", "maladies", "Formes cliniques du mélanome", "match", 2,
    "Associe chaque forme de mélanome à sa présentation.",
    ["SSM : fréquent ; nodulaire : rapide ; Dubreuilh : visage âgé ; acral : paume, plante, ongle"],
    ["Mélanonychie", "Signe de Hutchinson"],
    "Forme",
    "Mélanome superficiel extensif (60 à 70 %) : macule pigmentée s’étendant horizontalement avant de devenir invasive. Mélanome nodulaire : nodule noir ou achromique d’évolution rapide, de mauvais pronostic. Mélanome de Dubreuilh (lentigo malin) : visage du sujet âgé, lente extension. Mélanome acral lentigineux : paumes, plantes, ongles (bande pigmentée longitudinale élargie avec pigmentation du repli, signe de Hutchinson), plus fréquent chez les sujets à peau noire ou asiatiques.",
    CEDEF, saisie=appariement(("Macule pigmentée à extension horizontale", "Mélanome superficiel extensif"), ("Nodule d’apparition rapide", "Mélanome nodulaire"), ("Macule pigmentée du visage d’un sujet de 80 ans", "Mélanome de Dubreuilh"), ("Bande pigmentée unguéale élargie", "Mélanome acral lentigineux"))))
C(Carte("tcut-breslow", "302-12", "scores", "Indice de Breslow", "truefalse", 2,
    "Pronostic du mélanome : vrai ou faux ?",
    ["Breslow principal facteur, ulcération, ganglion sentinelle si > 0,8 mm"],
    ["Épaisseur en mm", "Stade AJCC"],
    "Breslow",
    "Le principal facteur pronostique du mélanome localisé est l’indice de Breslow (épaisseur tumorale en mm), associé à l’ulcération et à l’index mitotique. La biopsie du ganglion sentinelle est proposée si Breslow supérieur à 0,8 mm ou ulcération. Survie supérieure à 90 % pour les mélanomes fins (moins de 1 mm). Métastases : ganglionnaires, cutanées en transit, puis viscérales (poumon, foie, cerveau). Traitements des formes avancées : immunothérapie (anti-PD-1), thérapies ciblées si mutation BRAF.",
    AJCC, saisie=vrai_faux("V L’indice de Breslow est le principal facteur pronostique | L’indice de Breslow a peu de valeur pronostique", "V L’ulcération aggrave le pronostic | L’ulcération améliore le pronostic", "F Le niveau de Clark est le critère principal actuel | L’indice de Breslow a remplacé le niveau de Clark", "V Une mutation BRAF permet une thérapie ciblée | Une mutation BRAF contre-indique la thérapie ciblée")))
C(Carte("tcut-marges", "302-12", "seuils", "Marges d’exérèse du mélanome", "match", 3,
    "Associe l’épaisseur du mélanome à la marge d’exérèse recommandée.",
    ["In situ 0,5 cm ; ≤ 1 mm : 1 cm ; 1 à 2 mm : 1 à 2 cm ; > 2 mm : 2 cm"],
    ["Reprise chirurgicale", "Selon Breslow"],
    "Marge",
    "Après exérèse diagnostique, une reprise chirurgicale est réalisée avec des marges selon l’indice de Breslow : mélanome in situ 0,5 cm ; Breslow inférieur ou égal à 1 mm, 1 cm ; de 1,01 à 2 mm, 1 à 2 cm ; supérieur à 2 mm, 2 cm.",
    INCA, saisie=appariement(("Mélanome in situ", "0,5 cm"), ("Breslow de 0,6 mm", "1 cm"), ("Breslow de 1,5 mm", "1 à 2 cm"), ("Breslow de 3 mm", "2 cm"))))
C(Carte("tcut-prev-melanome", "302-13", "prises-en-charge", "Prévention du mélanome", "multi", 2,
    "Mesures de prévention du mélanome ?",
    ["Éviter les coups de soleil dans l’enfance, interdire les cabines UV, dépistage des sujets à risque, autoexamen"],
    ["Primaire et secondaire", "Phototype"],
    "Prévention",
    "Prévention primaire : éviter les expositions intenses et les coups de soleil, surtout dans l’enfance, photoprotection vestimentaire, crème solaire en complément, pas de cabines de bronzage (interdites aux mineurs). Prévention secondaire : examen cutané régulier des sujets à risque (phototype clair, nombreux nævus ou nævus atypiques, antécédents personnels ou familiaux de mélanome, immunodépression), autoexamen, consultation devant toute lésion qui change.",
    HASM, saisie=multiple("+Éviter les coups de soleil de l’enfant", "+Proscrire les cabines UV", "+Suivi des sujets à risque", "+Autoexamen cutané", "Exérèse préventive des nævus", "Dépistage par dosage sanguin")))
C(Carte("tcut-photo-ka", "302-14", "signes", "Photographie d’une kératose actinique", "single", 2,
    "Photo : lésions rugueuses squameuses du front chauve d’un agriculteur. Diagnostic ?",
    ["Kératose actinique"],
    ["Précancéreuse", "Mieux palpée que vue"],
    "Rugueuse",
    "Les kératoses actiniques sont des lésions précancéreuses des zones photoexposées (front, cuir chevelu dégarni, visage, dos des mains) : petites plaques érythémateuses, rugueuses, squameuses, souvent multiples, mieux perçues à la palpation qu’à la vue. Elles peuvent évoluer vers un carcinome épidermoïde (induration, croissance) et se traitent par cryothérapie ou topiques.",
    CEDEF, saisie=unique("+Kératose actinique", "Kératose séborrhéique", "Psoriasis", "Carcinome basocellulaire superficiel")))
C(Carte("tcut-photo-cbc", "302-15", "signes", "Photographie d’un carcinome basocellulaire", "single", 2,
    "Photo : papule translucide perlée de l’aile du nez avec télangiectasies. Diagnostic ?",
    ["Carcinome basocellulaire nodulaire"],
    ["Aspect translucide", "Exérèse"],
    "Perle",
    "Une papule ou un nodule translucide, rosé, perlé, parcouru de télangiectasies, parfois ombiliqué ou ulcéré au centre, sur le visage d’un sujet de plus de 50 ans, évoque un carcinome basocellulaire nodulaire. Traitement : exérèse chirurgicale avec marges adaptées et examen histologique.",
    CEDEF, saisie=unique("+Carcinome basocellulaire", "Kératoacanthome", "Molluscum contagiosum", "Nævus dermique")))
C(Carte("tcut-photo-ce", "302-16", "signes", "Photographie d’un carcinome épidermoïde", "single", 2,
    "Photo : lésion croûteuse ulcérée et indurée de la lèvre inférieure d’un fumeur. Diagnostic ?",
    ["Carcinome épidermoïde"],
    ["Leucoplasie", "Palper les ganglions"],
    "Lèvre",
    "Une lésion ulcéro-bourgeonnante, croûteuse, infiltrée et indurée de la lèvre inférieure (sur leucoplasie ou chéilite actinique), chez un fumeur exposé au soleil, évoque un carcinome épidermoïde, à risque élevé de métastases ganglionnaires : biopsie, palpation des aires cervicales, bilan d’extension selon le risque.",
    CEDEF, saisie=unique("+Carcinome épidermoïde", "Herpès labial", "Aphte géant", "Carcinome basocellulaire")))
C(Carte("tcut-photo-melanome", "302-17", "signes", "Photographie d’un mélanome", "single", 1,
    "Photo : lésion pigmentée asymétrique, bords irréguliers, plusieurs couleurs, 9 mm. Conduite ?",
    ["Exérèse complète avec histologie"],
    ["ABCDE", "Marges"],
    "Pas de biopsie partielle",
    "Une lésion pigmentée asymétrique, à bords irréguliers, polychrome (brun, noir, rouge, bleu, blanc), de plus de 6 mm, en évolution, évoque un mélanome. Conduite : exérèse complète avec une marge de 2 mm et examen histologique (indice de Breslow), puis reprise chirurgicale selon l’épaisseur. Pas de biopsie partielle sauf lésion très étendue.",
    HASM, saisie=unique("+Exérèse complète", "Surveillance à 6 mois", "Cryothérapie", "Biopsie au punch partielle")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "tcut-pec": "edn-302-04-v58",
    "tcut-classif": "lot-302-01",
    "tcut-verrues": "lot-302-02",
    "tcut-epid": "lot-302-03",
    "tcut-cbc": "lot-302-05",
    "tcut-pronostic": "lot-302-06",
    "tcut-prevention": "lot-302-07",
    "tcut-naevus-def": "lot-302-08",
    "tcut-naevus-diff": "lot-302-09",
    "tcut-naevus-physio": "lot-302-10",
    "tcut-abcde": "lot-302-11",
    "tcut-breslow": "lot-302-12",
    "tcut-prev-melanome": "lot-302-13"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("tcut-v-pec", "302-04", "prises-en-charge", "Prise en charge d’une tumeur cutanée", "single", 6,
    "Lésion pigmentée suspecte de mélanome : premier geste ?",
    ["Exérèse complète"],
    ["Marges", "Histologie", "Breslow"],
    "Diagnostic et traitement",
    "Prise en charge d’une tumeur cutanée suspecte : exérèse complète (ou biopsie si lésion étendue) avec examen histologique, examen de tout le revêtement cutané et des aires ganglionnaires, RCP, reprise avec marges adaptées (mélanome selon l’indice de Breslow), surveillance et photoprotection.",
    CEDEF, saisie=unique("+Exérèse complète", "Biopsie partielle au punch", "Surveillance photographique", "Cryothérapie")))
C(Carte("tcut-v-prev-carc", "302-07", "prises-en-charge", "Prévention des carcinomes cutanés", "truefalse", 6,
    "Prévention des carcinomes cutanés : vrai ou faux ?",
    ["Photoprotection, surveillance, kératoses"],
    ["Soleil", "Immunosuppression", "Habits"],
    "Cumul",
    "Carcinomes épidermoïdes et basocellulaires : exposition solaire cumulée (épidermoïde) ou intermittente intense (basocellulaire), immunosuppression (greffés). Prévention : photoprotection vestimentaire en priorité puis crème, éviction 12-16 h, traitement des kératoses actiniques, surveillance des greffés.",
    SFD, saisie=vrai_faux("V L’exposition solaire cumulée favorise le carcinome épidermoïde | L’exposition solaire cumulée protège du carcinome épidermoïde",
                          "V Les greffés d’organe nécessitent une surveillance cutanée | Les greffés d’organe ont un risque cutané diminué",
                          "F La crème solaire remplace les vêtements | Les vêtements priment sur la crème solaire")))
C(Carte("tcut-v-prev-mel", "302-13", "etiologies", "Prévention du mélanome", "single", 6,
    "Exposition à éviter en priorité chez l’enfant pour prévenir le mélanome ?",
    ["Coups de soleil"],
    ["Brûlure", "Enfance", "UV"],
    "Intermittent intense",
    "Prévention du mélanome : éviter les coups de soleil (surtout dans l’enfance), interdire les cabines UV aux mineurs, photoprotection, autoexamen et surveillance des sujets à risque (nombreux nævus, phototype clair, antécédents familiaux, nævus atypiques).",
    INCA, saisie=unique("+Coups de soleil", "Bains de mer", "Lumière bleue des écrans", "Carence en vitamine D")))
C(Carte("tcut-w-pec", "302-04", "prises-en-charge", "Prise en charge globale", "single", 6,
    "Tumeur cutanée suspecte : examen indispensable avant traitement définitif ?",
    ["Examen histologique"],
    ["Exérèse", "Biopsie", "Anatomopathologie"],
    "Preuve",
    "Tumeur cutanée suspecte : preuve histologique (exérèse complète ou biopsie), puis décision en réunion de concertation pluridisciplinaire pour les tumeurs malignes, information du patient, surveillance et prévention.",
    CEDEF, saisie=unique("+Examen histologique", "Cryothérapie d’emblée", "Laser", "Surveillance photographique à six mois")))
C(Carte("tcut-w-prev-car", "302-07", "sante-publique", "Prévention des carcinomes", "single", 6,
    "Carcinomes cutanés : principal facteur de risque à réduire ?",
    ["Exposition solaire cumulée"],
    ["UV", "Photoprotection", "Travail en extérieur"],
    "Facteur évitable",
    "Prévention des carcinomes : photoprotection (vêtements, chapeau, ombre, écran solaire), dépistage chez les sujets à risque (immunodéprimés, transplantés), traitement des kératoses actiniques, éviction des carcinogènes (arsenic, goudrons).",
    SFD, saisie=unique("+Exposition solaire cumulée", "Consommation de café", "Alimentation riche en fibres", "Exposition aux pollens printaniers")))
C(Carte("tcut-w-prev-mel", "302-13", "sante-publique", "Prévention du mélanome", "single", 6,
    "Prévention du mélanome : pratique à proscrire ?",
    ["Cabines de bronzage"],
    ["UV artificiels", "Cancérogène", "Mineurs"],
    "Exposition artificielle",
    "Prévention du mélanome : éviter les coups de soleil (surtout dans l’enfance), les UV artificiels (cabines interdites aux mineurs, cancérogènes certains), photoprotection, autosurveillance et examen cutané des sujets à risque (phototype clair, nævus nombreux, antécédents).",
    INCA, saisie=unique("+Cabines de bronzage", "Crème solaire", "Port d’un chapeau", "Exposition à l’ombre aux heures chaudes")))
C(Carte("tcut-w-princ", "302-01", "maladies", "Principales tumeurs cutanées", "single", 6,
    "Cancer cutané le plus fréquent ?",
    ["Carcinome basocellulaire"],
    ["Fréquence", "Peu métastatique", "Visage"],
    "Épidémiologie",
    "Tumeurs cutanées malignes : carcinome basocellulaire (le plus fréquent, envahissement local, quasi jamais métastatique), carcinome épidermoïde (peut métastaser), mélanome (le plus grave). Bénignes : nævus, kératoses séborrhéiques, verrues.",
    CEDEF, saisie=unique("+Carcinome basocellulaire", "Mélanome", "Carcinome épidermoïde", "Carcinome neuroendocrine de Merkel")))
C(Carte("tcut-w-naev", "302-08", "etiologies", "Nævus", "single", 6,
    "Nævus : facteur qui augmente leur nombre ?",
    ["Exposition solaire dans l’enfance"],
    ["UV", "Génétique", "Acquis"],
    "Facteur environnemental",
    "Nævus : tumeur bénigne mélanocytaire, congénitale ou acquise. Facteurs du nombre : génétique, phototype, exposition solaire dans l’enfance, immunodépression. Un grand nombre de nævus (> 50) est un facteur de risque de mélanome.",
    CEDEF, saisie=unique("+Exposition solaire dans l’enfance", "Régime alimentaire", "Âge avancé", "Prise d’une contraception orale œstroprogestative")))
C(Carte("tcut-w-mel-photo", "302-17", "signes", "Photographie d’un mélanome", "single", 6,
    "Mélanome : critère E de la règle ABCDE ?",
    ["Évolution"],
    ["Changement", "Taille", "Couleur"],
    "Dernier critère",
    "Règle ABCDE : Asymétrie, Bords irréguliers, Couleur inhomogène, Diamètre > 6 mm, Évolution (changement de taille, forme, couleur, épaisseur). Signe du vilain petit canard : lésion différente des autres nævus du patient.",
    HASM, saisie=unique("+Évolution", "Érythème", "Élevure", "Excoriation")))
C(Carte("tcut-w-verrue", "302-02", "signes", "Tumeur épithéliale à HPV", "single", 6,
    "Verrue plantaire : signe distinctif après décapage ?",
    ["Points noirs"],
    ["Capillaires thrombosés", "Lignes interrompues", "Pression latérale"],
    "Signe clinique",
    "Verrue plantaire (HPV) : interrompt les dermatoglyphes, points noirs (capillaires thrombosés) après décapage, douloureuse à la pression latérale. Durillon : dermatoglyphes conservés, douleur à la pression verticale.",
    CEDEF, saisie=unique("+Points noirs", "Dermatoglyphes conservés", "Pigmentation brune", "Couleur jaune translucide homogène")))
C(Carte("tcut-w-mel-sig", "302-11", "signes", "Signes du mélanome", "single", 6,
    "Mélanome : forme d’emblée invasive, nodulaire, à croissance rapide ?",
    ["Mélanome nodulaire"],
    ["Pas de phase horizontale", "Épaisseur", "Pronostic"],
    "Forme clinique",
    "Formes cliniques : superficiel extensif (le plus fréquent, phase horizontale puis verticale), nodulaire (invasif d’emblée, pronostic défavorable), de Dubreuilh (visage du sujet âgé), acrolentigineux (paumes, plantes, ongles). Pronostic : indice de Breslow.",
    AJCC, saisie=unique("+Mélanome nodulaire", "Mélanome de Dubreuilh", "Mélanome superficiel extensif", "Lentigo solaire du dos de la main")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("tcut-z-me1", "302-11", "signes", "Vilain petit canard", "truefalse", 5,
    "Signes cliniques du mélanome : vrai ou faux ?",
    ["Vrai"],
    ["Différent", "Changement", "Histologie"],
    "Clinique",
    "Le signe du « vilain petit canard » (lésion différente des autres nævus du patient) complète la règle ABCDE, dont l’évolution est le critère le plus important ; toute lésion suspecte justifie une exérèse complète avec histologie. Le mélanome acral lentigineux est plus fréquent chez les sujets à peau noire.",
    HASM, saisie=vrai_faux("V Une lésion différente des autres nævus est suspecte | Une lésion différente des autres nævus est rassurante",
                           "V L’évolution est le critère le plus important | L’évolution est le critère le moins important",
                           "V Le mélanome acral est plus fréquent sur peau noire | Le mélanome acral est inconnu sur peau noire")))
C(Carte("tcut-z-me2", "302-11", "prises-en-charge", "Lésion suspecte", "single", 4,
    "Lésion pigmentée suspecte de mélanome : conduite ?",
    ["Exérèse complète avec histologie"],
    ["Marges", "Anatomopathologie", "Totale"],
    "Diagnostic",
    "Toute lésion suspecte de mélanome justifie une exérèse complète (pas de biopsie partielle) avec examen histologique, qui donne l’indice de Breslow.",
    INCA, saisie=unique("+Exérèse complète avec histologie", "Cryothérapie sans analyse", "Surveillance photographique à 2 ans", "Laser dépigmentant")))
C(Carte("tcut-z-pv1", "302-13", "sante-publique", "Niveaux de prévention", "sort", 5,
    "Mélanome : prévention primaire ou secondaire ?",
    ["Primaire : photoprotection, pas de cabine ; secondaire : autosurveillance, consultation si lésion qui change"],
    ["Soleil", "Dépistage", "Peau"],
    "Prévention",
    "Prévention primaire : éviter les expositions intenses et les coups de soleil (surtout dans l’enfance), photoprotection vestimentaire, crème solaire en complément, interdire les cabines de bronzage. Prévention secondaire : autosurveillance, examen cutané des sujets à risque, consultation devant toute lésion qui change.",
    INCA, saisie=tri("Prévention primaire", "Prévention secondaire",
                     a=("Photoprotection vestimentaire", "Éviter les coups de soleil de l’enfant", "Renoncer aux cabines de bronzage"),
                     b=("Autosurveillance de la peau", "Examen cutané des sujets à risque", "Consulter devant une lésion qui change"))))
C(Carte("tcut-z-pv2", "302-13", "sante-publique", "Crème solaire", "truefalse", 5,
    "Photoprotection : vrai ou faux ?",
    ["Vrai"],
    ["Vêtements", "Complément", "Midi"],
    "Photoprotection",
    "La photoprotection repose d’abord sur l’évitement des heures d’ensoleillement maximal et les vêtements ; la crème solaire est un complément et ne doit pas servir à prolonger l’exposition.",
    SFD, saisie=vrai_faux("V La crème solaire est un complément | La crème solaire remplace les vêtements",
                          "V Elle ne doit pas prolonger l’exposition | Elle permet de s’exposer plus longtemps sans risque",
                          "V On évite les heures d’ensoleillement maximal | On privilégie l’exposition de midi")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("tcut-q-pec1", "302-04", "methodologie", "RCP", "single", 4,
    "Mélanome confirmé : étape de décision thérapeutique ?",
    ["Réunion de concertation pluridisciplinaire"],
    ["Collégiale", "Équipe", "Dossier"],
    "Décision",
    "Toute lésion suspecte de malignité doit avoir une confirmation histologique (exérèse complète, ou biopsie si lésion étendue), puis décision en réunion de concertation pluridisciplinaire pour les tumeurs malignes ; examen cutané complet, photoprotection, surveillance, éducation à l’autoexamen.",
    INCA, saisie=unique("+Réunion de concertation pluridisciplinaire", "Décision isolée du dermatologue opérateur", "Avis du médecin traitant", "Choix du patient sans avis médical préalable")))
C(Carte("tcut-q-pec2", "302-04", "methodologie", "Biopsie si étendue", "single", 5,
    "Tumeur cutanée suspecte très étendue du visage : geste initial ?",
    ["Biopsie"],
    ["Prélèvement partiel", "Histologie", "Taille"],
    "Geste",
    "Quand l’exérèse complète d’emblée n’est pas réalisable (lésion étendue, zone fonctionnelle), une biopsie confirme le diagnostic avant le traitement.",
    SFD, saisie=unique("+Biopsie", "Cryothérapie", "Laser", "Abstention")))
C(Carte("tcut-q-pec3", "302-04", "methodologie", "Autoexamen", "truefalse", 4,
    "Suivi d’une tumeur cutanée maligne : vrai ou faux ?",
    ["Éducation et surveillance"],
    ["Patient", "Soleil"],
    "Suivi",
    "Le suivi comprend l’examen cutané complet, la photoprotection et l’éducation à l’autoexamen.",
    HASM, saisie=vrai_faux("V L’autoexamen cutané est enseigné au patient | L’autoexamen cutané est déconseillé",
                           "V La photoprotection est recommandée | La photoprotection est inutile après exérèse",
                           "F L’examen se limite à la cicatrice | L’examen porte sur l’ensemble du revêtement cutané")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("tcut-j-cbc1", "302-05", "signes", "CBC superficiel", "single", 5,
    "Plaque érythémateuse du tronc à bordure perlée : diagnostic ?",
    ["Carcinome basocellulaire superficiel"],
    ["Perle", "Tronc", "Sujet âgé"],
    "Forme",
    "Le carcinome basocellulaire survient après 50 ans sur les zones photoexposées, jamais sur les muqueuses, sans métastase ; formes nodulaire (perle translucide télangiectasique), superficielle (plaque érythémateuse du tronc à bordure perlée), sclérodermiforme ; le carcinome épidermoïde naît souvent sur une kératose actinique, peut toucher les muqueuses et métastaser.",
    CEDEF, saisie=unique("+Carcinome basocellulaire superficiel", "Psoriasis", "Eczéma nummulaire", "Mélanome nodulaire achromique du tronc")))
C(Carte("tcut-j-ce1", "302-05", "signes", "Kératose actinique", "single", 5,
    "Lésion précancéreuse du carcinome épidermoïde cutané ?",
    ["Kératose actinique"],
    ["Rugueuse", "Soleil", "Précurseur"],
    "Précurseur",
    "Le carcinome épidermoïde cutané naît souvent sur une kératose actinique (lésion rugueuse des zones photoexposées) ; c’est une lésion ulcéro-bourgeonnante indurée, à risque de métastases ganglionnaires.",
    CEDEF, saisie=unique("+Kératose actinique", "Kératose séborrhéique", "Nævus", "Lentigo solaire")))
C(Carte("tcut-j-nv1", "302-08", "etiologies", "Nævus : déterminants", "multi", 5,
    "Facteurs augmentant le nombre de nævus acquis ?",
    ["Génétique", "Exposition solaire dans l’enfance", "Phototype clair"],
    ["UV", "Hérédité", "Jeune âge"],
    "Facteurs",
    "Le nombre de nævus acquis dépend de facteurs génétiques, du phototype et de l’exposition solaire dans l’enfance ; un nombre élevé (> 50) est un facteur de risque de mélanome ; la plupart des mélanomes naissent de novo.",
    SFD, saisie=multiple("+Génétique", "+Exposition solaire dans l’enfance", "+Phototype clair", "Régime riche en graisses", "Tabagisme")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("tcut-h-mel1", "302-17", "methodologie", "Mélanome : exérèse", "truefalse", 5,
    "Lésion pigmentée suspecte de mélanome : vrai ou faux ?",
    ["Exérèse complète d’emblée"],
    ["Breslow", "Marges"],
    "Conduite",
    "Exérèse complète avec marges de quelques millimètres pour analyse histologique (indice de Breslow), puis reprise chirurgicale selon l’épaisseur. Pas de biopsie partielle sauf lésion très étendue (lentigo malin du visage).",
    HASM, saisie=vrai_faux("V La reprise des marges dépend de l’épaisseur | La reprise des marges est identique quelle que soit l’épaisseur",
                          "V Une biopsie partielle se discute pour une très grande lésion | Une biopsie partielle se fait pour une petite lésion suspecte",
                          "F On surveille 3 mois avant de retirer | On retire sans attendre")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("tcut-f-pre1", "302-01", "maladies", "Kératose actinique", "single", 5,
    "Lésion squameuse rugueuse du visage chez un sujet âgé exposé au soleil : nature ?",
    ["Lésion précancéreuse"],
    ["Évolution", "Photo-exposition"],
    "Classification",
    "Tumeurs cutanées : bénignes (nævus, kératose séborrhéique, verrue, molluscum contagiosum), précancéreuses (kératose actinique, pouvant évoluer en carcinome épidermoïde), malignes (carcinome basocellulaire à envahissement local, carcinome épidermoïde, mélanome).",
    CEDEF, saisie=unique("+Lésion précancéreuse", "Tumeur bénigne sans risque", "Mélanome", "Carcinome basocellulaire")))

# --- couverture 2026-12 (vague 16) ---

# --- couverture 2026-12 (vague 17) ---
C(Carte("tcut-t-nev1", "302-09", "maladies", "Diagnostics différentiels du nævus", "match", 4,
    "Lésion pigmentée : indice ?",
    ["Appariement"],
    ["Dermoscopie", "Différentiel"],
    "Diagnostic",
    "Diagnostics différentiels : kératose séborrhéique (aspect verruqueux avec grains cornés), carcinome basocellulaire pigmenté (bordure perlée, perles pigmentées), angiome thrombosé, dermatofibrome, et surtout le mélanome.",
    CEDEF, saisie=appariement(("Grains cornés", "Kératose séborrhéique"), ("Perles pigmentées", "Basocellulaire pigmenté"), ("Lacs rouge-noir", "Angiome thrombosé"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("tcut-o-ka1", "302-14", "signes", "Kératoses actiniques", "multiple", 3,
    "Kératoses actiniques : caractéristiques ?",
    ["Petites plaques érythémateuses rugueuses", "Mieux perçues à la palpation", "Zones photo-exposées"],
    ["Précancéreuse", "Cuir chevelu"],
    "Clinique",
    "Kératoses actiniques : petites plaques érythémateuses rugueuses, squameuses, mieux perçues à la palpation qu’à la vue, sur les zones photo-exposées (cuir chevelu dégarni, visage, dos des mains) ; elles peuvent évoluer vers un carcinome épidermoïde et se traitent par cryothérapie ou traitements topiques.",
    CEDEF, saisie=multiple("+Petites plaques érythémateuses rugueuses", "+Mieux perçues à la palpation", "+Zones photo-exposées", "Nodule pigmenté régulier", "Plaque translucide perlée")))
C(Carte("tcut-o-ka2", "302-14", "prises-en-charge", "Kératose actinique : traitement", "unique", 3,
    "Kératose actinique isolée : traitement de référence ?",
    ["Cryothérapie"],
    ["Azote liquide", "Précancéreuse"],
    "Traitement",
    "Kératose actinique isolée : cryothérapie à l’azote liquide ; lésions multiples (champ de cancérisation) : 5-fluorouracile topique, imiquimod, photothérapie dynamique ; biopsie si infiltration (carcinome épidermoïde).",
    SFD, saisie=unique("+Cryothérapie", "Radiothérapie", "Exérèse large avec ganglion sentinelle", "Abstention et surveillance annuelle")))
C(Carte("tcut-o-cbc1", "302-15", "signes", "Carcinome basocellulaire nodulaire", "multiple", 3,
    "Carcinome basocellulaire nodulaire : aspect ?",
    ["Nodule translucide", "Télangiectasies", "Ulcération centrale possible"],
    ["Perlé", "Visage"],
    "Aspect",
    "Typiquement sur le visage d’un sujet de plus de 50 ans : nodule translucide perlé parcouru de télangiectasies, parfois ulcéré au centre ; pas de métastase ; diagnostic par examen histologique ; exérèse chirurgicale avec marges adaptées.",
    CEDEF, saisie=multiple("+Nodule translucide", "+Télangiectasies", "+Ulcération centrale possible", "Adénopathie satellite fréquente", "Bordure noire irrégulière")))
C(Carte("tcut-o-cbc2", "302-15", "prises-en-charge", "Carcinome basocellulaire : traitement", "unique", 3,
    "Carcinome basocellulaire nodulaire : traitement de référence ?",
    ["Exérèse avec marges adaptées"],
    ["Chirurgie", "Histologie"],
    "Traitement",
    "Traitement de référence : exérèse chirurgicale avec marges adaptées (≈ 4 mm pour les formes de bon pronostic) et examen histologique ; radiothérapie si chirurgie impossible.",
    HASM, saisie=unique("+Exérèse avec marges adaptées", "Chimiothérapie systémique", "Curage ganglionnaire", "Surveillance annuelle isolée")))
C(Carte("tcut-o-cec1", "302-16", "maladies", "Carcinome épidermoïde de la lèvre", "multiple", 4,
    "Lésion ulcéro-bourgeonnante indurée de la lèvre inférieure : conduite ?",
    ["Biopsie", "Palpation des aires cervicales", "Bilan d’extension selon le risque"],
    ["Fumeur", "Soleil"],
    "Lèvre",
    "Lésion ulcéro-bourgeonnante indurée de la lèvre inférieure chez un fumeur exposé au soleil : carcinome épidermoïde, à risque élevé de métastases ganglionnaires ; biopsie, palpation des aires cervicales, bilan d’extension selon le risque, exérèse avec marges.",
    INCA, saisie=multiple("+Biopsie", "+Palpation des aires cervicales", "+Bilan d’extension selon le risque", "Cryothérapie d’emblée sans biopsie", "Antibiotique local")))
C(Carte("tcut-o-cec2", "302-16", "signes", "Carcinome épidermoïde et métastases", "unique", 3,
    "Carcinome cutané à risque de métastases ganglionnaires ?",
    ["Épidermoïde"],
    ["Ganglions", "Agressif"],
    "Pronostic",
    "Le carcinome épidermoïde cutané peut métastaser (surtout ganglionnaire), notamment sur la lèvre, l’oreille, chez l’immunodéprimé ; le carcinome basocellulaire ne métastase quasiment pas.",
    CEDEF, saisie=unique("+Épidermoïde", "Basocellulaire nodulaire", "Basocellulaire superficiel", "Kératose séborrhéique")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("tcut-i-pro1", "302-06", "complications", "Carcinome épidermoïde : facteurs de risque", "multiple", 5,
    "Carcinome épidermoïde cutané : facteurs de mauvais pronostic ?",
    ["Taille > 2 cm", "Tumeur épaisse", "Engainement nerveux", "Localisation aux oreilles ou aux lèvres"],
    ["Métastase", "Immunodépression"],
    "Pronostic",
    "Carcinome épidermoïde : risque de récidive et de métastase ganglionnaire, davantage pour les tumeurs de plus de 2 cm, épaisses (> 6 mm), peu différenciées, avec engainement nerveux, sur les oreilles, les lèvres ou sur cicatrice, chez l’immunodéprimé. Carcinome basocellulaire : pas de métastase, mais destruction locale des formes négligées et sclérodermiformes.",
    INCA, saisie=multiple("+Taille > 2 cm", "+Tumeur épaisse", "+Engainement nerveux", "+Localisation aux oreilles ou aux lèvres", "Tumeur du dos de 5 mm", "Forme bien différenciée de 1 cm")))
C(Carte("tcut-i-pro2", "302-06", "complications", "Basocellulaire : pronostic", "match", 4,
    "Carcinome et pronostic : appariez.",
    ["Appariement"],
    ["Peau", "Local"],
    "Pronostic",
    "Carcinome basocellulaire : malignité locale, quasi jamais métastatique ; formes sclérodermiformes et négligées destructrices. Carcinome épidermoïde : risque de métastase ganglionnaire, surtout > 2 cm, engainement nerveux, oreilles, lèvres.",
    INCA, saisie=appariement(("Basocellulaire", "Malignité locale"), ("Épidermoïde", "Métastase ganglionnaire possible"), ("Basocellulaire sclérodermiforme", "Récidive locale"))))

# --- couverture 2026-12 (vague 20) ---
C(Carte("tcut-l-epi1", "302-03", "seuils", "Épidémiologie des cancers cutanés", "truefalse", 3,
    "Cancers cutanés : épidémiologie, vrai ou faux ?",
    ["Évaluer"],
    ["Peau", "Soleil"],
    "Épidémiologie",
    "Parmi les cancers cutanés, les carcinomes (basocellulaires surtout) sont les plus fréquents. Mélanome : près de 18 000 nouveaux cas par an en France, environ 2 000 décès annuels, incidence en augmentation. Principal facteur : exposition aux UV (expositions intermittentes et coups de soleil dans l’enfance pour le mélanome).",
    INCA, saisie=vrai_faux("V Mélanome ≈ 18 000 cas par an | Mélanome ≈ 1 800 cas par an", "V Incidence en augmentation | Incidence en baisse", "V Carcinome basocellulaire le plus fréquent | Mélanome le plus fréquent")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("tcut-a-nae1", "302-10", "mecanismes", "Mutations des nævus", "match", 4,
    "Type de nævus et mutation : appariez.",
    ["Appariement"],
    ["Mélanocytes", "Génétique"],
    "Oncogènes",
    "Les nævus acquis portent souvent une mutation activatrice de BRAF, les congénitaux de NRAS ; la prolifération démarre à la jonction dermo-épidermique puis s’arrête par sénescence, avec régression possible chez le sujet âgé.",
    INCA, saisie=appariement(("Nævus acquis", "BRAF"), ("Nævus congénital", "NRAS"), ("Arrêt de croissance", "Sénescence oncogène"))))
C(Carte("tcut-a-nae2", "302-10", "mecanismes", "Histoire naturelle du nævus", "truefalse", 3,
    "Vie d’un nævus : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Mélanocytes", "Évolution"],
    "Histoire naturelle",
    "Prolifération d’abord à la jonction dermo-épidermique (jonctionnel), puis composée et dermique ; arrêt par sénescence ; régression possible chez le sujet âgé.",
    INCA, saisie=vrai_faux("V Début à la jonction dermo-épidermique | Début dans l’hypoderme", "V Régression possible chez l’âgé | Multiplication habituelle chez l’âgé", "V Arrêt par sénescence | Arrêt par apoptose immunitaire")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("tcut-r2-cbc1", "302-05", "signes", "CBC et CEC : présentation", "truefalse", 3,
    "Carcinomes basocellulaire et épidermoïde : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Tumeur"],
    "Carcinomes",
    "Carcinome basocellulaire : le plus fréquent, bordure perlée (nodulaire, plan cicatriciel, superficiel : plaque érythémateuse du tronc à bordure perlée), pas de métastase sauf exception. Carcinome épidermoïde : sur kératose actinique, cicatrice de brûlure ou ulcère chronique, très fréquent chez le transplanté, métastases ganglionnaires possibles (palper les aires ganglionnaires), lèvre de pronostic péjoratif.",
    CEDEF, saisie=vrai_faux("V CBC : bordure perlée | CBC : bordure kératosique", "V CEC : fréquent chez le greffé | CEC : rare chez le greffé", "V CEC : palper les ganglions | CEC : ganglions sans intérêt")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("tcut-s2-nae1", "302-08", "etiologies", "Nævus : définition et risque", "truefalse", 2,
    "Nævus et risque de mélanome : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Mélanocytes"],
    "Nævus",
    "Nævus : tumeur bénigne mélanocytaire (hamartome). Facteurs de risque de mélanome liés aux nævus : nombre élevé (plus de 50), nævus atypiques, nævus congénital géant ; s’y ajoutent phototype clair, antécédents familiaux, expositions solaires intenses dans l’enfance, immunodépression. La plupart des mélanomes naissent de novo.",
    CEDEF, saisie=vrai_faux("V Mélanome surtout de novo | Mélanome surtout sur nævus", "V Plus de 50 nævus : risque | Plus de 50 nævus : protecteur", "V Nævus : tumeur bénigne | Nævus : lésion maligne")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("tcut-u2-mel1", "302-11", "signes", "Signes cliniques du mélanome", "truefalse", 2,
    "Mélanome : naissance et formes graves, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pigmentation", "Nævus"],
    "Sémiologie",
    "Règle ABCDE : asymétrie, bords irréguliers, couleur non homogène (plusieurs teintes), diamètre > 6 mm, évolution. Le signe du « vilain petit canard » (lésion différente des autres nævus du patient) complète la règle ABCDE. 60 à 70 % des mélanomes naissent de novo. Le mélanome nodulaire, d’emblée épais, est de mauvais pronostic. L’exérèse donne l’indice de Breslow.",
    CEDEF, saisie=vrai_faux("V La plupart naissent de novo | La plupart naissent sur un nævus préexistant", "V Vilain petit canard évocateur | Lésion identique aux autres nævus évocatrice", "V Nodulaire de mauvais pronostic | Nodulaire de meilleur pronostic")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("tcut-w2-bas2", "302-15", "maladies", "Carcinome basocellulaire", "truefalse", 2,
    "Carcinome basocellulaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Soleil"],
    "Aspect",
    "Carcinome basocellulaire : typiquement au visage après 50 ans ; perle translucide à bordure perlée avec télangiectasies, ulcéré au centre dans la forme ulcéreuse. Malignité locale, métastases exceptionnelles. Diagnostic confirmé par histologie.",
    INCA, saisie=vrai_faux("V Métastases exceptionnelles | Métastases ganglionnaires fréquentes", "V Confirmation par histologie | Confirmation par dermoscopie", "V Bordure perlée avec télangiectasies | Bordure pigmentée irrégulière en flammèches")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("tcut-x2-kac1", "302-14", "maladies", "Kératoses actiniques", "truefalse", 2,
    "Kératoses actiniques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Soleil"],
    "Précancéreuse",
    "Kératoses actiniques : lésions précancéreuses rugueuses, croûteuses, des zones photoexposées (visage, cuir chevelu dégarni, dos des mains), souvent multiples. Elles peuvent évoluer vers un carcinome épidermoïde. Traitement : cryothérapie à l’azote liquide, traitements topiques (5-fluorouracile topique, imiquimod), photothérapie dynamique.",
    CEDEF, saisie=vrai_faux("V Évolution possible vers un épidermoïde | Évolution possible vers un basocellulaire", "V Cryothérapie à l’azote liquide | Exérèse large de principe", "V Souvent multiples | Isolées en règle")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("tcut-a3-bcc1", "302-01", "maladies", "Carcinome basocellulaire : métastases", "unique", 2,
    "Carcinome basocellulaire : risque métastatique ?",
    ["Quasi nul, extension locale"],
    ["Peau", "Soleil"],
    "Risque",
    "Tumeurs bénignes : nævus, kératose séborrhéique, verrue, molluscum contagiosum. Malignes : carcinome basocellulaire (le plus fréquent, quasi jamais métastatique, extension locale), spinocellulaire (métastases ganglionnaires possibles), mélanome.",
    CEDEF, saisie=unique("+Quasi nul, extension locale", "Élevé, surtout ganglionnaire", "Élevé, surtout pulmonaire", "Comparable au mélanome")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("tcut-b3-ce1", "302-05", "etiologies", "Carcinome épidermoïde : terrain", "multiple", 2,
    "Carcinome épidermoïde cutané : terrains favorisants ?",
    ["Transplantation d’organe", "Cicatrice de brûlure", "Ulcère chronique"],
    ["Peau", "Cancer"],
    "Terrain",
    "Carcinome épidermoïde cutané : sur kératose actinique, cicatrice de brûlure, ulcère chronique, radiodermite, HPV ; très fréquent chez le transplanté ; lésion ulcéro-bourgeonnante indurée, métastases possibles ; localisation à la lèvre de pronostic péjoratif. Carcinome basocellulaire : perle, pas de métastase sauf exception, forme superficielle du tronc.",
    CEDEF, saisie=multiple("+Transplantation d’organe", "+Cicatrice de brûlure", "+Ulcère chronique", "Naevus congénital géant", "Nævus bleu")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("tcut-c3-vpc1", "302-17", "signes", "Signe du vilain petit canard", "unique", 2,
    "Signe du vilain petit canard : définition ?",
    ["Lésion différente des autres nævus du patient"],
    ["Grain de beauté", "Dermoscopie"],
    "Définition",
    "Mélanome : lésion pigmentée asymétrique à bords irréguliers, plusieurs couleurs, diamètre > 6 mm, évolutive (ABCDE) ; signe du vilain petit canard : lésion différente des autres nævus du patient, qui évoque un mélanome ; formes : extensif superficiel, nodulaire, lentigo malin du visage, acrolentigineux ; exérèse complète avec marges de quelques millimètres pour analyse histologique (indice de Breslow).",
    CEDEF, saisie=unique("+Lésion différente des autres nævus du patient", "Lésion qui saigne au contact", "Lésion de plus de 6 mm", "Lésion pigmentée apparue dans l’enfance et restée stable")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("tcut-e3-ce1", "302-16", "maladies", "Carcinome épidermoïde : précurseurs", "multiple", 2,
    "Carcinome épidermoïde cutané : lésions précurseurs ?",
    ["Kératose actinique", "Maladie de Bowen", "Ulcère chronique"],
    ["Peau", "Soleil"],
    "Précurseurs",
    "Carcinome épidermoïde cutané : lésion croûteuse, ulcérée, indurée, bourgeonnante, en zone photo-exposée (lèvre inférieure, oreille, dos des mains) ; précurseurs : kératoses actiniques, maladie de Bowen (carcinome in situ), leucoplasie, cicatrices et ulcères chroniques ; risque métastatique ganglionnaire ; biopsie puis exérèse.",
    CEDEF, saisie=multiple("+Kératose actinique", "+Maladie de Bowen", "+Ulcère chronique", "Nævus congénital", "Lentigo solaire")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("tcut-f3-mel1", "302-17", "prises-en-charge", "Mélanome : marges", "unique", 3,
    "Mélanome de 0,8 mm (Breslow) : marge d’exérèse ?",
    ["1 cm"],
    ["Peau", "Tumeur"],
    "Marge",
    "Mélanome : règle ABCDE (asymétrie, bords irréguliers, couleur inhomogène, diamètre > 6 mm, évolution), signe du vilain petit canard ; exérèse complète d’emblée pour histologie (indice de Breslow) puis reprise avec marges selon l’épaisseur : in situ 0,5 cm, ≤ 1 mm 1 cm, 1,01-2 mm 1-2 cm, > 2 mm 2 cm ; ganglion sentinelle si > 0,8 mm ou ulcéré.",
    HASM, saisie=unique("+1 cm", "0,1 cm", "5 cm", "Pas de reprise")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("tcut-g3-abcd1", "302-01", "signes", "Mélanome : règle ABCDE", "multiple", 2,
    "Règle ABCDE du mélanome : critères ?",
    ["Asymétrie", "Couleur hétérogène", "Évolution"],
    ["Peau", "Nævus"],
    "ABCDE",
    "Mélanome : règle ABCDE : Asymétrie, Bords irréguliers, Couleur hétérogène, Diamètre > 6 mm, Évolution ; signe du vilain petit canard (lésion différente des autres) ; dermatoscopie ; exérèse complète pour histologie (indice de Breslow) ; autres tumeurs : carcinomes basocellulaire et épidermoïde, kératose actinique (précancéreuse).",
    CEDEF, saisie=multiple("+Asymétrie", "+Couleur hétérogène", "+Évolution", "Lésion présente depuis la naissance stable", "Diamètre inférieur à 2 mm")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("tcut-j3-ce1", "302-16", "signes", "Carcinome épidermoïde cutané", "truefalse", 2,
    "Carcinome épidermoïde cutané : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Soleil"],
    "Épidermoïde",
    "Une lésion ulcéro-bourgeonnante, indurée de la lèvre inférieure chez un fumeur exposé au soleil évoque un carcinome épidermoïde, à risque élevé de métastases ganglionnaires (lèvre, muqueuses) ; palpation des aires cervicales, bilan d’extension selon le risque ; à l’inverse le carcinome basocellulaire ne métastase quasiment pas.",
    CEDEF, saisie=vrai_faux("V Lésion indurée de la lèvre inférieure | Lésion molle de la lèvre supérieure", "V Palper les aires cervicales | Aires ganglionnaires sans intérêt", "F Carcinome épidermoïde sans risque métastatique | Carcinome épidermoïde à risque métastatique")))
C(Carte("tcut-j3-cbc1", "302-15", "signes", "Carcinome basocellulaire", "truefalse", 2,
    "Nodule perlé du visage, diagnostic et marges : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Visage"],
    "Basocellulaire",
    "Typiquement sur le visage d’un sujet de plus de 50 ans : nodule translucide perlé parcouru de télangiectasies, parfois ulcéré au centre, évoque un carcinome basocellulaire nodulaire ; diagnostic par examen histologique ; traitement de référence : exérèse chirurgicale avec marges ≈ 4 mm pour les formes de bon pronostic ; radiothérapie si chirurgie impossible.",
    CEDEF, saisie=vrai_faux("V Nodule perlé avec télangiectasies | Nodule noir à bords irréguliers", "V Marges d’environ 4 mm si bon pronostic | Marges de 2 cm si bon pronostic", "F Diagnostic purement clinique | Diagnostic histologique")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("tcut-l3-mel1", "302-17", "prises-en-charge", "Mélanome : prise en charge", "truefalse", 2,
    "Lésion suspecte de mélanome : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grain", "Peau"],
    "Mélanome",
    "Lésion pigmentée asymétrique à bords irréguliers, polychrome, de diamètre > 6 mm, en évolution, signe du vilain petit canard ; exérèse complète avec marges de quelques millimètres pour analyse histologique (indice de Breslow) ; puis reprise selon Breslow : in situ 0,5 cm, ≤ 1 mm 1 cm, > 2 mm 2 cm ; ganglion sentinelle si Breslow > 0,8 mm ; lentigo malin du visage.",
    CEDEF, saisie=vrai_faux("V Exérèse complète à marges de quelques mm | Biopsie partielle au punch", "V Ganglion sentinelle si Breslow > 0,8 mm | Ganglion sentinelle si Breslow > 4 mm", "F In situ : reprise à 2 cm | In situ : reprise à 0,5 cm")))
C(Carte("tcut-l3-tum1", "302-01", "maladies", "Tumeurs cutanées", "match", 2,
    "Associer chaque tumeur cutanée à son trait",
    ["Appariement"],
    ["Peau", "Tumeur"],
    "Tumeurs",
    "Tumeurs épithéliales bénignes : kératose séborrhéique, molluscum contagiosum ; lésion précancéreuse : kératose actinique pouvant évoluer en carcinome épidermoïde ; carcinome basocellulaire (perle, pas de métastase) ; carcinome épidermoïde (métastases ganglionnaires possibles) ; mélanome : règle ABCDE (asymétrie, bords irréguliers…), signe du vilain petit canard, exérèse complète pour histologie.",
    CEDEF, saisie=appariement(("Kératose actinique", "Précancéreuse"), ("Carcinome basocellulaire", "Perle, sans métastase"), ("Carcinome épidermoïde", "Métastases ganglionnaires"), ("Molluscum contagiosum", "Viral bénin"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("tcut-o3-mel1", "302-17", "signes", "Mélanome : reconnaître", "multiple", 2,
    "Lésion pigmentée : éléments évocateurs de mélanome ?",
    ["Asymétrie", "Couleur inhomogène", "Évolution récente", "Signe du vilain petit canard"],
    ["Naevus", "Pigment"],
    "Photographie",
    "Règle ABCDE : asymétrie, bords irréguliers, couleur inhomogène, diamètre > 6 mm, évolution ; signe du vilain petit canard (lésion différente des autres naevus du patient) ; formes : mélanome superficiel extensif, nodulaire, lentigo malin du visage, acral ; exérèse complète pour examen histologique (indice de Breslow) puis reprise avec marges selon Breslow (1,01-2 mm : 1-2 cm).",
    CEDEF, saisie=multiple("+Asymétrie", "+Couleur inhomogène", "+Évolution récente", "+Signe du vilain petit canard", "Lésion stable depuis l’enfance identique aux autres", "Bords réguliers")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("tcut-s3-bre1", "302-04", "prises-en-charge", "Mélanome : marges de reprise", "unique", 2,
    "Mélanome : critère fixant les marges de la reprise chirurgicale ?",
    ["Indice de Breslow"],
    ["Peau", "Chirurgie"],
    "Critère",
    "Prise en charge globale des tumeurs cutanées : toute lésion suspecte de malignité doit avoir une confirmation histologique (exérèse ou biopsie), une biopsie confirme le diagnostic avant le traitement des lésions étendues ; reprise avec marges adaptées : carcinome selon le risque, mélanome selon l’indice de Breslow ; décision en RCP.",
    INCA, saisie=unique("+Indice de Breslow", "Diamètre clinique de la lésion", "Couleur de la lésion", "Âge du patient au diagnostic")))
C(Carte("tcut-s3-ptd1", "302-07", "medicaments", "Kératoses actiniques : traitement de champ", "unique", 2,
    "Kératoses actiniques multiples : traitement de champ préventif ?",
    ["Photothérapie dynamique"],
    ["Peau", "Soleil"],
    "Champ",
    "Prévention des carcinomes épidermoïdes et basocellulaires : réduire l’exposition solaire (vêtements, ombre), crème solaire d’indice élevé en complément, proscrire les cabines de bronzage ; dépistage chez les sujets à risque (greffés) ; traitement des kératoses actiniques (cryothérapie, photothérapie dynamique, traitements topiques).",
    CEDEF, saisie=unique("+Photothérapie dynamique", "Radiothérapie externe", "Chirurgie d’exérèse large", "Dermocorticoïdes de forte puissance")))

# --- questions nouvelles v69 ---
C(Carte("v69-302-01", "302-02", "germes", "Crêtes de coq", "unique", 4,
    "Condylomes acuminés : quels types de HPV ?",
    ["6 et 11"],
    ["Bas risque de cancer", "Vaccin efficace"],
    "Muqueuse génitale",
    "Les HPV 6 et 11, à bas risque, causent environ 90 % des condylomes ; 16 et 18 sont à haut risque ; 1, 2 et 4 donnent les verrues cutanées.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+6 et 11", "16 et 18", "1 et 2", "31 et 33")))
C(Carte("v69-302-02", "302-02", "signes", "Papules du visage", "unique", 5,
    "Petites papules lisses, beiges, du visage et des mains : quelle lésion à HPV ?",
    ["Verrues planes"],
    ["Enfant ou adulte jeune", "Disposition linéaire possible"],
    "À peine en relief",
    "Les verrues planes (HPV 3 et 10) sont de petites papules peu saillantes du visage et du dos des mains, parfois alignées sur une griffure.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Verrues planes", "Condylomes", "Myrmécies", "Verrues vulgaires")))
C(Carte("v69-302-03", "302-07", "seuils", "Crème solaire", "unique", 3,
    "Crème solaire : à quel rythme en remettre dehors ?",
    ["Toutes les 2 heures"],
    ["Après la baignade aussi", "Indice 50"],
    "Effet qui s’épuise",
    "La crème se renouvelle toutes les deux heures et après chaque baignade ; elle complète les vêtements et l’ombre, elle ne les remplace pas.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Toutes les 2 heures", "Une fois par jour", "Toutes les 6 heures", "Tous les trois jours")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-302-01", "302-02", "signes", "Tumeurs à HPV", "unique", 4,
    "Verrue vulgaire : siège le plus fréquent ?",
    ["Dos des mains et doigts"],
    ["Papule rugueuse", "Enfant"],
    "Anatomie",
    "HPV 2 : papules kératosiques du dos des mains et des doigts.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Dos des mains et doigts", "Cuir chevelu seul", "Creux des coudes", "Muqueuse nasale")))
C(Carte("v70-302-02", "302-02", "signes", "Tumeurs à HPV", "unique", 5,
    "Papules pigmentées de la vulve ou du pénis, HPV 16 : quel diagnostic ?",
    ["Papulose bowénoïde"],
    ["Dysplasie", "Sujet jeune"],
    "Sémiologie",
    "Papulose bowénoïde : néoplasie intraépithéliale de haut grade du sujet jeune.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Papulose bowénoïde", "Molluscum contagiosum", "Lichen scléreux", "Syphilis secondaire")))
C(Carte("v70-302-03", "302-04", "medicaments", "Tumeurs cutanées", "unique", 5,
    "Biopsie d’un mélanome suspect : pourquoi préférer l’exérèse complète ?",
    ["Mesure exacte de l’épaisseur"],
    ["Breslow", "Stadification"],
    "Traitement",
    "Une biopsie partielle peut sous-estimer le Breslow et manquer le diagnostic.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Mesure exacte de l’épaisseur", "Moindre coût du geste", "Cicatrice invisible", "Absence de saignement")))
C(Carte("v70-302-04", "302-07", "etiologies", "Carcinomes cutanés", "unique", 4,
    "Quelle lésion précède souvent un carcinome épidermoïde cutané ?",
    ["Kératose actinique"],
    ["Croûte rugueuse", "Zones exposées"],
    "Étiologie",
    "Rugueuse, sur peau photo-exposée ; environ 1 % par an se transforme.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Kératose actinique", "Nævus congénital", "Verrue séborrhéique", "Angiome")))
C(Carte("v70-302-05", "302-07", "etiologies", "Carcinomes cutanés", "unique", 5,
    "Greffé d’organe : quel cancer de la peau est le plus augmenté ?",
    ["Carcinome épidermoïde"],
    ["Immunosuppresseurs", "HPV"],
    "Étiologie",
    "Risque multiplié par 65 à 100 ; le rapport CBC/CEC s’inverse.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Carcinome épidermoïde", "Dermatofibrosarcome", "Lymphome épidermotrope", "Hidradénome")))
C(Carte("v70-302-06", "302-07", "sante-publique", "Carcinomes cutanés", "unique", 4,
    "Quel phototype risque le plus un carcinome cutané ?",
    ["Phototype I"],
    ["Roux, brûle toujours", "Ne bronze jamais"],
    "Santé publique",
    "Peau très claire, cheveux roux, coups de soleil constants.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Phototype I", "Phototype III", "Phototype IV", "Phototype VI")))
C(Carte("v70-302-07", "302-08", "mecanismes", "Nævus", "unique", 4,
    "Nævus : quelles cellules prolifèrent ?",
    ["Mélanocytes"],
    ["Thèques", "Tumeur bénigne"],
    "Mécanisme",
    "Les cellules næviques se groupent en thèques.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Mélanocytes", "Kératinocytes", "Fibroblastes", "Lymphocytes")))
C(Carte("v70-302-08", "302-08", "signes", "Nævus", "unique", 5,
    "Nævus congénital géant : à partir de quelle taille chez l’adulte ?",
    ["20 cm"],
    ["Risque de mélanome", "Neurologique parfois"],
    "Seuil",
    "Le risque de mélanome est augmenté surtout au-delà de 20 cm.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+20 cm", "10 mm", "5 cm", "8 cm")))
C(Carte("v70-302-09", "302-09", "signes", "Nævus", "unique", 5,
    "Papule ferme qui se déprime quand on la pince : quel diagnostic ?",
    ["Dermatofibrome"],
    ["Signe de la fossette", "Jambe"],
    "Sémiologie",
    "Histiocytofibrome : pastille intradermique, fossette au pincement.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Dermatofibrome", "Kyste épidermoïde", "Molluscum", "Lipome")))
C(Carte("v70-302-10", "302-11", "signes", "Mélanome", "unique", 4,
    "Un grain de beauté différent de tous les autres : quel signe ?",
    ["Vilain petit canard"],
    ["Comparaison", "Patient aux nævus multiples"],
    "Sémiologie",
    "Signe du vilain petit canard.",
    ("HAS · Stratégie de diagnostic précoce du mélanome, 2006", "https://www.has-sante.fr"), saisie=unique("+Vilain petit canard", "Signe du halo", "Signe de Köbner", "Signe de la tache d’huile")))
C(Carte("v70-302-11", "302-13", "sante-publique", "Mélanome", "unique", 4,
    "Photoprotection : première mesure avant la crème ?",
    ["Vêtements et ombre"],
    ["Chapeau, lunettes", "Heures chaudes"],
    "Santé publique",
    "Éviter 12 h-16 h, vêtements couvrants, ombre ; la crème complète.",
    ("INCa · Mélanome cutané, épidémiologie et prévention", "https://www.e-cancer.fr"), saisie=unique("+Vêtements et ombre", "Vitamine D orale", "Bronzage progressif", "Huile solaire")))
C(Carte("v70-302-12", "302-13", "sante-publique", "Mélanome", "unique", 4,
    "Crème solaire de l’enfant : quel indice conseiller ?",
    ["50 ou plus"],
    ["UVA et UVB", "Renouveler"],
    "Seuil",
    "SPF 50 ou 50+, protection UVA, à renouveler toutes les 2 heures.",
    ("INCa · Mélanome cutané, épidémiologie et prévention", "https://www.e-cancer.fr"), saisie=unique("+50 ou plus", "8", "10", "15")))
C(Carte("v70-302-13", "302-13", "sante-publique", "Mélanome", "unique", 5,
    "Autoexamen de la peau : à quelle fréquence le conseiller à un sujet à risque ?",
    ["Tous les 3 mois"],
    ["Miroir, conjoint", "Dermatologue une fois par an"],
    "Durée",
    "Examen trimestriel par le patient, annuel par le dermatologue.",
    ("INCa · Mélanome cutané, épidémiologie et prévention", "https://www.e-cancer.fr"), saisie=unique("+Tous les 3 mois", "Tous les jours", "Tous les 2 ans", "Une fois dans la vie")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-302-14", "302-02", "medicaments", "Verrue", "unique", 4,
    "Verrue vulgaire : quel traitement chimique en premier ?",
    ["Acide salicylique"],
    ["Kératolytique", "Application quotidienne"],
    "Repère",
    "Azote liquide en alternative ; guérison spontanée en 2 ans chez l’enfant.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Acide salicylique", "Dermocorticoïde", "Aciclovir", "Permanganate")))
C(Carte("v70-302-15", "302-05", "signes", "Carcinome épidermoïde", "unique", 6,
    "Tumeur de la lèvre inférieure du fumeur : quel type habituel ?",
    ["Carcinome épidermoïde"],
    ["Croûte indurée", "Risque ganglionnaire"],
    "Sémiologie",
    "Le basocellulaire n’atteint pas les muqueuses.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Carcinome épidermoïde", "Carcinome basocellulaire", "Lymphome cutané", "Carcinome de Merkel")))
C(Carte("v70-302-16", "302-07", "medicaments", "Carcinome épidermoïde", "unique", 6,
    "Carcinome cutané : quelle vitamine PP réduit le nombre de nouvelles lésions ?",
    ["Nicotinamide"],
    ["500 mg deux fois par jour", "Sujet à haut risque"],
    "Nutrition",
    "Effet modeste qui cesse à l’arrêt.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Nicotinamide", "Bêtacarotène", "Vitamine E", "Acide folique")))
C(Carte("v70-302-17", "302-11", "signes", "Mélanome", "unique", 6,
    "Mélanome unguéal : quel signe déborde sur la peau autour de l’ongle ?",
    ["Signe de Hutchinson"],
    ["Bande noire", "Pouce ou gros orteil"],
    "Sémiologie",
    "Biopsie de la matrice ; ne pas attribuer trop vite à un traumatisme.",
    ("HAS · Stratégie de diagnostic précoce du mélanome, 2006", "https://www.has-sante.fr"), saisie=unique("+Signe de Hutchinson", "Signe de Koebner", "Signe de Pastia", "Signe d’Auspitz")))
C(Carte("v70-302-18", "302-11", "signes", "Mélanome", "unique", 5,
    "Mélanome de Dubreuilh : quel siège ?",
    ["Visage"],
    ["Sujet âgé", "Exposition chronique"],
    "Anatomie",
    "Évolution horizontale longue avant l’invasion.",
    ("HAS · Stratégie de diagnostic précoce du mélanome, 2006", "https://www.has-sante.fr"), saisie=unique("+Visage", "Plante du pied", "Dos", "Ongle")))
C(Carte("v70-302-19", "302-13", "sante-publique", "Mélanome", "unique", 5,
    "Adulte : quel nombre de grains de beauté signale un haut risque de mélanome ?",
    ["Plus de 40"],
    ["Diamètre > 2 mm", "Surveillance annuelle"],
    "Quantité",
    "Autres critères SAMScore : antécédent, phototype clair, coups de soleil.",
    ("INCa · Mélanome cutané, épidémiologie et prévention", "https://www.e-cancer.fr"), saisie=unique("+Plus de 40", "Plus de 3", "Plus de 10", "Plus de 15")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-302-20", "302-02", "signes", "Verrues et condylomes", "unique", 6,
    "Verrues plantaires groupées en nappe : quelle forme ?",
    ["Mosaïque"],
    ["Peu douloureuse", "HPV 2"],
    "Sémiologie",
    "La myrmécie, elle, est profonde, unique, douloureuse.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Mosaïque", "Myrmécie", "Verrue filiforme", "Verrue plane")))
C(Carte("v70-302-21", "302-04", "prises-en-charge", "Tumeurs cutanées", "unique", 7,
    "Mélanome de plus de 0,8 mm d’épaisseur : quelle exploration locorégionale proposer ?",
    ["Ganglion sentinelle"],
    ["En même temps que la reprise", "Valeur pronostique"],
    "Prise en charge",
    "Il ouvre la discussion du traitement adjuvant.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Ganglion sentinelle", "Curage systématique", "Radiothérapie", "Aucun geste")))
C(Carte("v70-302-22", "302-05", "prises-en-charge", "Carcinomes cutanés", "unique", 7,
    "Carcinome basocellulaire du nez à limites floues : quelle technique ?",
    ["Chirurgie de Mohs"],
    ["Contrôle des marges en direct", "Zone à haut risque"],
    "Prise en charge",
    "Une chirurgie en deux temps est une alternative.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Chirurgie de Mohs", "Laser vasculaire", "Cryothérapie simple", "Antibiotique local")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-302-23", "302-01", "mecanismes", "Tumeurs cutanées", "unique", 8,
    "Carcinome de Merkel : quel virus est associé ?",
    ["Polyomavirus"],
    ["Nodule violacé rapide", "Sujet âgé"],
    "Microbiologie",
    "Pronostic plus sombre que le mélanome.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Polyomavirus", "HPV 16", "HHV-8", "EBV")))
C(Carte("v70-302-24", "302-08", "mecanismes", "Nævus", "unique", 7,
    "Nævus bleu : pourquoi cette couleur ?",
    ["Pigment profond"],
    ["Mélanocytes du derme", "Effet Tyndall"],
    "Mécanisme",
    "Bénin ; exérèse s’il change.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Pigment profond", "Vaisseaux dilatés", "Dépôt de fer", "Cyanose")))
C(Carte("v70-302-25", "302-09", "signes", "Nævus", "unique", 6,
    "Tache noire sous l’ongle qui avance avec la pousse : quelle cause ?",
    ["Hématome"],
    ["Choc oublié", "Zone claire qui apparaît à la base"],
    "Sémiologie",
    "Une bande qui s’élargit doit être biopsiée.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Hématome", "Psoriasis", "Mycose", "Nævus de la matrice")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-302-26", "302-04", "sante-publique", "Tumeurs cutanées", "unique", 7,
    "Mélanome : quel dépistage proposer à la famille proche ?",
    ["Examen annuel de la peau"],
    ["Parents, frères, enfants", "Risque doublé"],
    "Santé publique",
    "Consultation d’oncogénétique si deux cas ou plus.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Examen annuel de la peau", "Scanner corporel", "Exérèse de tous les nævus", "Test BRAF sanguin")))
C(Carte("v70-302-27", "302-07", "maladies", "Carcinome cutané", "unique", 7,
    "Plaque rouge unique, fixe et squameuse du tronc : quel carcinome in situ ?",
    ["Maladie de Bowen"],
    ["Prise pour un eczéma", "Résiste aux dermocorticoïdes"],
    "Diagnostic",
    "Biopsie, puis exérèse, 5-FU ou photothérapie dynamique.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Maladie de Bowen", "Maladie de Paget", "Kérato-acanthome", "Dermatofibrome")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-302-28", "302-02", "signes", "Verrues", "unique", 7,
    "Verrue plantaire : quel geste réveille surtout la douleur ?",
    ["Pincement latéral"],
    ["Interrompt les dermatoglyphes", "Points noirs"],
    "Exploration",
    "Cor : douleur à la pression.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Pincement latéral", "Percussion du talon", "Contact du froid", "Flexion du pied")))
C(Carte("v70-302-29", "302-02", "etiologies", "Verrues", "unique", 7,
    "Verrues profuses et résistantes de l’adulte : quel terrain chercher ?",
    ["Immunodépression"],
    ["VIH, greffe", "Risque de carcinome"],
    "Risque",
    "Sérologie VIH proposée.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Immunodépression", "Psoriasis", "Atopie seule", "Carence en fer")))
C(Carte("v70-302-30", "302-05", "signes", "Carcinomes cutanés", "unique", 7,
    "Tumeur d’une muqueuse : quel carcinome cutané n’y naît jamais ?",
    ["Basocellulaire"],
    ["Toujours sur peau poilue", "Visage"],
    "Sémiologie",
    "Le carcinome épidermoïde touche les muqueuses.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Basocellulaire", "Épidermoïde", "Verruqueux", "Maladie de Bowen")))
C(Carte("v70-302-31", "302-05", "sante-publique", "Carcinomes cutanés", "unique", 7,
    "Carcinome basocellulaire : quel risque de métastase ?",
    ["Quasi nul"],
    ["Malignité locale", "Récidive"],
    "Santé publique",
    "Extension par contiguïté.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Quasi nul", "Un sur deux", "Un sur dix", "Un sur cinq")))
C(Carte("v70-302-32", "302-11", "signes", "Mélanome", "unique", 7,
    "Mélanome acrolentigineux : quel siège ?",
    ["Paume ou plante"],
    ["Peaux noires surtout", "Retard au diagnostic"],
    "Anatomie",
    "Non lié au soleil.",
    ("HAS · Stratégie de diagnostic précoce du mélanome, 2006", "https://www.has-sante.fr"), saisie=unique("+Paume ou plante", "Joue", "Dos", "Cuir chevelu")))
C(Carte("v70-302-33", "302-11", "signes", "Mélanome", "unique", 7,
    "Mélanome sans couleur : quel nom ?",
    ["Achromique"],
    ["Nodule rose", "Diagnostic tardif"],
    "Sémiologie",
    "Botriomycome : diagnostic différentiel.",
    ("HAS · Stratégie de diagnostic précoce du mélanome, 2006", "https://www.has-sante.fr"), saisie=unique("+Achromique", "Bleu", "Dysplasique", "Spitzoïde")))
C(Carte("v70-302-34", "302-13", "sante-publique", "Mélanome", "unique", 7,
    "Exposition solaire : quelles heures éviter en France ?",
    ["12 h à 16 h"],
    ["Été", "UV maximaux"],
    "Durée",
    "Ombre, vêtements, puis crème.",
    ("INCa · Mélanome cutané, épidémiologie et prévention", "https://www.e-cancer.fr"), saisie=unique("+12 h à 16 h", "8 h à 10 h", "17 h à 19 h", "Avant 9 h")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-302-35", "302-06", "sante-publique", "Carcinomes cutanés", "unique", 7,
    "Carcinome épidermoïde cutané opéré : quelle surveillance ?",
    ["Annuelle, au moins 5 ans"],
    ["Peau et ganglions", "Photoprotection"],
    "Santé publique",
    "Plus serrée si haut risque.",
    ("INCa · Mélanome cutané, épidémiologie et prévention", "https://www.e-cancer.fr"), saisie=unique("+Annuelle, au moins 5 ans", "Aucune", "Une seule visite à un mois", "Scanner mensuel")))
C(Carte("v70-302-36", "302-09", "signes", "Lésions pigmentées", "unique", 7,
    "Placard brun verruqueux « posé » du sujet âgé : quel diagnostic ?",
    ["Kératose séborrhéique"],
    ["Pseudokystes cornés", "Bénin"],
    "Sémiologie",
    "Abstention.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Kératose séborrhéique", "Mélanome", "Carcinome basocellulaire", "Nævus bleu")))
C(Carte("v70-302-37", "302-09", "signes", "Lésions pigmentées", "unique", 7,
    "Dermoscopie : lacunes rouges bien limitées, quel diagnostic ?",
    ["Angiome"],
    ["Vitropression", "Bénin"],
    "Sémiologie",
    "Thrombosé : noir bleuté.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Angiome", "Mélanome", "Lentigo", "Verrue")))
C(Carte("v70-302-38", "302-10", "mecanismes", "Nævus", "unique", 7,
    "Bébé avec un nævus géant congénital : quel risque ?",
    ["Mélanome"],
    ["≥ 20 cm à l’âge adulte", "Atteinte méningée possible"],
    "Mécanisme",
    "Suivi spécialisé.",
    ("INCa · Mélanome cutané, épidémiologie et prévention", "https://www.e-cancer.fr"), saisie=unique("+Mélanome", "Psoriasis", "Vitiligo", "Lymphome")))
C(Carte("v70-302-39", "302-10", "signes", "Nævus", "unique", 7,
    "Nævus entouré d’un halo blanc chez l’ado : quel nom ?",
    ["Nævus de Sutton"],
    ["Bénin", "Disparaît peu à peu"],
    "Sémiologie",
    "Réaction immunitaire.",
    ("INCa · Mélanome cutané, épidémiologie et prévention", "https://www.e-cancer.fr"), saisie=unique("+Nævus de Sutton", "Nævus de Spitz", "Nævus de Becker", "Nævus d’Ota")))
C(Carte("v70-302-40", "302-12", "sante-publique", "Mélanome", "unique", 7,
    "Mélanome : à partir de quel Breslow proposer le ganglion sentinelle ?",
    ["0,8 à 1 mm"],
    ["Ou ulcération", "Même temps que la reprise"],
    "Seuil",
    "Valeur pronostique.",
    ("AJCC Cancer Staging Manual, 8e édition · Mélanome", "https://doi.org/10.3322/caac.21409"), saisie=unique("+0,8 à 1 mm", "0,1 mm", "4 à 4,5 mm", "5 à 6 mm")))
C(Carte("v70-302-41", "302-14", "signes", "Kératose actinique", "unique", 7,
    "Kératose de la lèvre inférieure d’un marin fumeur : quel nom ?",
    ["Chéilite actinique"],
    ["Précancéreuse", "Biopsie si induration"],
    "Sémiologie",
    "Carcinome épidermoïde ensuite.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Chéilite actinique", "Perlèche", "Herpès", "Aphte")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-302-42", "302-03", "sante-publique", "Tumeurs cutanées", "unique", 7,
    "Mélanome : quelle part naît sur peau saine ?",
    ["≈ 70 à 80 %"],
    ["De novo", "Donc exérèse préventive inutile"],
    "Santé publique",
    "Le reste sur nævus.",
    ("INCa · Mélanome cutané, épidémiologie et prévention", "https://www.e-cancer.fr"), saisie=unique("+≈ 70 à 80 %", "≈ 5 %", "≈ 30 %", "100 %")))
C(Carte("v71-302-01", "302-03", "mecanismes", "Naissance du mélanome", "unique", 5,
    "Mélanome : sur quel terrain cutané apparaît-il le plus souvent ?",
    ["Peau saine, 70 à 80 %"],
    ["Tache nouvelle", "Autosurveillance"],
    "Origine",
    "Retirer tous les grains de beauté ne protège donc pas. On surveille l’apparition d’une tache.",
    ("INCa · Mélanome cutané, épidémiologie et prévention", "https://www.e-cancer.fr"), saisie=unique("+Peau saine, 70 à 80 %", "Nævus, 90 %", "Cicatrice, 60 %", "Kératose, 70 %")))
C(Carte("v71-302-02", "302-05", "maladies", "Lèvre du fumeur", "unique", 4,
    "Quel cancer de la peau atteint surtout la lèvre inférieure ?",
    ["Carcinome épidermoïde"],
    ["Soleil et tabac", "Risque ganglionnaire"],
    "Cancer",
    "Le carcinome basocellulaire naît rarement sur une muqueuse.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Carcinome épidermoïde", "Carcinome basocellulaire", "Mélanome", "Lymphome cutané")))
C(Carte("v71-302-03", "302-05", "medicaments", "Marges contrôlées", "unique", 7,
    "Quelle technique opératoire vérifie toutes les marges au microscope, en direct ?",
    ["Chirurgie de Mohs"],
    ["Visage, récidive", "Épargne de peau"],
    "Technique",
    "On retire couche par couche jusqu’à ce que les berges soient saines.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Chirurgie de Mohs", "Curetage", "Cryochirurgie", "Laser CO2")))
C(Carte("v71-302-04", "302-05", "complications", "Cancer sans métastase", "unique", 3,
    "Quel cancer cutané fréquent ne donne presque jamais de métastase ?",
    ["Carcinome basocellulaire"],
    ["Perle translucide", "Extension locale"],
    "Cancer",
    "Il tue peu mais détruit sur place : nez, paupière, oreille.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Carcinome basocellulaire", "Mélanome", "Carcinome de Merkel", "Carcinome épidermoïde")))
C(Carte("v71-302-05", "302-04", "prises-en-charge", "Une tache asymétrique", "unique", 2,
    "Tache noire asymétrique et polychrome du dos : que faire d’emblée ?",
    ["Exérèse complète"],
    ["Marges de 1 à 2 mm", "Analyse de la pièce"],
    "Geste",
    "La reprise chirurgicale dépend ensuite de l’épaisseur.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Exérèse complète", "Cryothérapie", "Laser pigmentaire", "Surveillance photographique annuelle")))
C(Carte("v71-302-06", "302-04", "biologie", "Pas de rayons sans preuve", "unique", 2,
    "Que faut-il obtenir avant d’irradier un carcinome cutané ?",
    ["Examen histologique"],
    ["Biopsie ou pièce opératoire", "Type et sous-type"],
    "Préalable",
    "Le sous-type de carcinome change les marges.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Examen histologique", "Dosage du CA 125", "Scanner thoracique", "Accord du médecin du travail")))
C(Carte("v71-302-07", "302-04", "prises-en-charge", "Décider à plusieurs", "unique", 2,
    "Marges de reprise et traitement adjuvant : quelle instance en décide ?",
    ["Réunion de concertation pluridisciplinaire"],
    ["Dermatologue, chirurgien, oncologue", "Avis tracé au dossier"],
    "Instance",
    "L’avis est noté dans le dossier et le PPS.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Réunion de concertation pluridisciplinaire", "Comité de protection des personnes", "Commission des usagers", "Conseil départemental de l’Ordre")))
C(Carte("v71-302-08", "302-04", "prises-en-charge", "Trop grand pour tout ôter", "unique", 3,
    "Large tache pigmentée de la joue, irrégulière : quel prélèvement partiel est admis ?",
    ["Biopsie"],
    ["Zone la plus suspecte", "Lentigo malin"],
    "Geste",
    "On vise la zone la plus épaisse ou la plus foncée.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Biopsie", "Écouvillonnage", "Grattage superficiel à la lame", "Ponction à l’aiguille fine")))
C(Carte("v71-302-09", "302-04", "scores", "Un nombre en millimètres", "unique", 2,
    "Reprise d’un mélanome à 1 ou 2 cm : quel paramètre tranche ?",
    ["Indice de Breslow"],
    ["Micromètre oculaire", "Ulcération notée à part"],
    "Paramètre",
    "La marge maximale recommandée est de 2 cm.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Indice de Breslow", "Niveau de Clark", "Diamètre de la tache", "Âge du patient au diagnostic")))
C(Carte("v71-302-10", "302-04", "mecanismes", "Pourquoi pas une carotte ?", "unique", 4,
    "Tache noire suspecte : quel avantage a l’ablation complète sur un prélèvement partiel ?",
    ["Mesure exacte de l’épaisseur"],
    ["Indice de Breslow", "Zone hétérogène"],
    "Avantage",
    "Un prélèvement partiel peut sous-évaluer le stade.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Mesure exacte de l’épaisseur", "Cicatrice plus discrète", "Anesthésie plus courte", "Coût d’analyse plus faible")))
C(Carte("v71-302-11", "302-04", "prises-en-charge", "Le premier relais", "unique", 3,
    "Mélanome de 1,5 mm, aires palpées libres : que proposer pour le stade ?",
    ["Ganglion sentinelle"],
    ["Isotope et bleu", "Même temps que la reprise"],
    "Procédure",
    "Un curage complémentaire systématique n’améliore pas la survie.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Ganglion sentinelle", "Curage systématique", "TEP cérébrale", "Biopsie de moelle")))
C(Carte("v71-302-12", "302-04", "sante-publique", "Frères et sœurs", "unique", 3,
    "Que conseiller aux parents au premier degré d’un patient atteint de mélanome ?",
    ["Examen annuel de la peau"],
    ["Autosurveillance", "Protection solaire"],
    "Dépistage",
    "Le risque est multiplié par deux environ.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Examen annuel de la peau", "Scanner annuel du thorax", "Marqueurs sanguins semestriels", "Retrait préventif des nævus")))
C(Carte("v71-302-13", "302-11", "maladies", "Une bosse qui pousse vite", "unique", 1,
    "Bosse noire apparue en deux mois sur peau saine, déjà profonde : quel type de tumeur ?",
    ["Mélanome nodulaire"],
    ["Croissance verticale d’emblée", "Breslow souvent élevé"],
    "Type",
    "La règle ABCDE est souvent prise en défaut.",
    ("HAS · Stratégie de diagnostic précoce du mélanome, 2006", "https://www.has-sante.fr"), saisie=unique("+Mélanome nodulaire", "Mélanome de Dubreuilh", "Carcinome basocellulaire", "Kératose séborrhéique")))
C(Carte("v71-302-14", "302-11", "prises-en-charge", "Pas de demi-mesure", "unique", 1,
    "Naevus qui change de forme et de couleur : quel geste ?",
    ["Exérèse complète avec histologie"],
    ["Marges étroites", "Reprise selon l’épaisseur"],
    "Geste",
    "L’épaisseur mesurée au microscope guide la reprise.",
    ("HAS · Stratégie de diagnostic précoce du mélanome, 2006", "https://www.has-sante.fr"), saisie=unique("+Exérèse complète avec histologie", "Biopsie partielle au centre", "Laser de surface", "Cryothérapie")))
C(Carte("v71-302-15", "302-11", "signes", "Une bande qui déborde", "unique", 2,
    "Bande noire de l’ongle qui colore le repli voisin : quel signe ?",
    ["Signe de Hutchinson"],
    ["Biopsie de la matrice", "Pouce ou gros orteil"],
    "Signe",
    "Il impose une biopsie de la matrice de l’ongle.",
    ("HAS · Stratégie de diagnostic précoce du mélanome, 2006", "https://www.has-sante.fr"), saisie=unique("+Signe de Hutchinson", "Signe de Nikolsky", "Signe de Darier", "Signe d’Auspitz")))
C(Carte("v71-302-16", "302-11", "signes", "Des années de soleil", "unique", 1,
    "Mélanome lentigineux du sujet âgé : où siège-t-il ?",
    ["Visage"],
    ["Zone exposée au soleil", "Extension lente"],
    "Siège",
    "Il s’étend en surface pendant des années avant d’envahir.",
    ("HAS · Stratégie de diagnostic précoce du mélanome, 2006", "https://www.has-sante.fr"), saisie=unique("+Visage", "Plante du pied", "Dos", "Muqueuse génitale")))
C(Carte("v71-302-17", "302-11", "signes", "Loin du soleil", "unique", 1,
    "Mélanome des peaux noires et asiatiques : quel siège habituel ?",
    ["Paume ou plante"],
    ["Zones non exposées", "Diagnostic souvent tardif"],
    "Siège",
    "Le soleil n’y joue pas de rôle démontré.",
    ("HAS · Stratégie de diagnostic précoce du mélanome, 2006", "https://www.has-sante.fr"), saisie=unique("+Paume ou plante", "Visage ou cou", "Dos ou épaules", "Mollet ou cuisse")))
C(Carte("v71-302-18", "302-11", "maladies", "Rosé, donc oublié", "unique", 2,
    "Mélanome pris pour un botriomycome : quelle forme trompeuse ?",
    ["Achromique"],
    ["Nodule rosé", "Biopsie en cas de doute"],
    "Forme",
    "Le retard au diagnostic aggrave le pronostic.",
    ("HAS · Stratégie de diagnostic précoce du mélanome, 2006", "https://www.has-sante.fr"), saisie=unique("+Achromique", "Acrolentigineuse", "Superficielle extensive", "Desmoplastique")))
C(Carte("v71-302-19", "302-17", "prises-en-charge", "Trois couleurs, une décision", "unique", 1,
    "Tache noire de 8 mm à bords en carte de géographie : quelle prise en charge ?",
    ["Exérèse complète"],
    ["Histologie de toute la lésion", "Marges de 1 à 2 mm d’abord"],
    "Conduite",
    "L’histologie de toute la lésion donne l’épaisseur de Breslow.",
    ("HAS · Stratégie de diagnostic précoce du mélanome, 2006", "https://www.has-sante.fr"), saisie=unique("+Exérèse complète", "Surveillance photographique", "Laser pigmentaire", "Azote liquide")))
C(Carte("v71-302-20", "302-17", "signes", "La dernière lettre", "unique", 1,
    "Dernière lettre de la règle des grains de beauté : que désigne-t-elle ?",
    ["Évolution"],
    ["Changement récent", "Le critère le plus parlant"],
    "Critère",
    "Un changement récent compte plus que la taille.",
    ("HAS · Stratégie de diagnostic précoce du mélanome, 2006", "https://www.has-sante.fr"), saisie=unique("+Évolution", "Élévation", "Épaisseur", "Érythème")))
C(Carte("v71-302-21", "302-17", "seuils", "Reprendre la cicatrice", "unique", 2,
    "Breslow à 0,8 mm après exérèse : quelle distance de peau saine reprendre ?",
    ["1 cm"],
    ["2 cm au-delà de 2 mm d’épaisseur", "Reprise chirurgicale"],
    "Marge",
    "La marge monte à 2 cm pour une tumeur épaisse.",
    ("HAS · Stratégie de diagnostic précoce du mélanome, 2006", "https://www.has-sante.fr"), saisie=unique("+1 cm", "1 mm", "5 cm", "8 cm")))
C(Carte("v71-302-22", "302-17", "signes", "L’intrus", "unique", 1,
    "Dans le dépistage du mélanome, que désigne le « vilain petit canard » ?",
    ["Lésion différente des autres nævus"],
    ["Examen de tout le corps", "Comparaison d’ensemble"],
    "Sens",
    "Ce signe se cherche sur un patient entièrement déshabillé.",
    ("HAS · Stratégie de diagnostic précoce du mélanome, 2006", "https://www.has-sante.fr"), saisie=unique("+Lésion différente des autres nævus", "Ombilication au centre d’une papule", "Nævus présent dès la naissance", "Tache qui pâlit après l’été")))
C(Carte("v71-302-23", "302-09", "signes", "La pastille qui s’enfonce", "unique", 2,
    "Petit nodule brun de jambe, dur, signe de la fossette : quel nom ?",
    ["Dermatofibrome"],
    ["Histiocytofibrome", "Après piqûre ou microtraumatisme"],
    "Diagnostic",
    "On l’appelle aussi histiocytofibrome.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Dermatofibrome", "Lipome", "Carcinome basocellulaire", "Molluscum contagiosum")))
C(Carte("v71-302-24", "302-09", "signes", "Des lacs rouges", "unique", 2,
    "Dermoscope posé sur un point rubis du tronc : lagunes rouges nettes. Quelle lésion ?",
    ["Angiome"],
    ["Prolifération vasculaire bénigne", "Vitropression partielle"],
    "Diagnostic",
    "C’est une prolifération vasculaire bénigne.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Angiome", "Nævus", "Mélanome", "Basocellulaire")))
C(Carte("v71-302-25", "302-09", "signes", "Une tache qui déménage", "unique", 1,
    "Ongle noir du gros orteil d’un coureur, base de nouveau claire : quelle cause ?",
    ["Hématome"],
    ["Traumatisme parfois oublié", "Croissance de l’ongle"],
    "Cause",
    "Un mélanome, lui, ne se déplace pas ainsi.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Hématome", "Mélanome acral", "Mycose", "Verrue")))
C(Carte("v71-302-26", "302-09", "maladies", "Comme collée sur la peau", "unique", 1,
    "Lésions brunes, rugueuses, multiples, dos d’un homme de 75 ans : quelle tumeur bénigne ?",
    ["Kératose séborrhéique"],
    ["Pseudokystes cornés", "Surface grasse, mate"],
    "Diagnostic",
    "Le dermoscope montre des pseudokystes cornés.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Kératose séborrhéique", "Mélanome nodulaire", "Kératose actinique", "Nævus bleu")))
C(Carte("v71-302-27", "302-01", "maladies", "Une perle sur la joue", "unique", 1,
    "Lésion perlée télangiectasique de la tempe, lentement progressive : quel cancer, premier en fréquence ?",
    ["Carcinome basocellulaire"],
    ["Soleil", "Métastases exceptionnelles"],
    "Cancer",
    "Il ne métastase presque pas.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Carcinome basocellulaire", "Mélanome", "Carcinome de Merkel", "Lymphome cutané")))
C(Carte("v71-302-28", "302-01", "mecanismes", "Une peau râpeuse au soleil", "unique", 2,
    "Crâne chauve d’un marin, plaques râpeuses adhérentes : quelle est la signification de ces kératoses ?",
    ["Lésion précancéreuse"],
    ["Carcinome épidermoïde possible", "Cryothérapie"],
    "Nature",
    "Elle peut évoluer vers un carcinome épidermoïde.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Lésion précancéreuse", "Infection mycosique", "Cicatrice de brûlure", "Lésion virale contagieuse")))
C(Carte("v71-302-29", "302-01", "sante-publique", "Il ronge mais ne voyage pas", "unique", 2,
    "« Mon carcinome basocellulaire va-t-il aller dans mes poumons ? » : que répondre ?",
    ["Quasi nul, extension locale"],
    ["Destruction de proche en proche", "Récidive possible"],
    "Risque",
    "Il détruit de proche en proche et peut récidiver.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Quasi nul, extension locale", "Un risque sur deux", "Fréquent après 5 ans", "Constant si le nez est touché")))
C(Carte("v71-302-30", "302-01", "germes", "Un virus dans une tumeur rare", "unique", 3,
    "Nodule violacé de la joue, croissance en quelques semaines : quel virus dans la tumeur ?",
    ["Polyomavirus"],
    ["Tumeur neuroendocrine", "Avelumab"],
    "Virus",
    "C’est une tumeur neuroendocrine agressive.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Polyomavirus", "HHV-8", "HTLV-1", "Poxvirus")))
C(Carte("v71-302-31", "302-07", "medicaments", "Une crème puis une lampe", "unique", 2,
    "Crâne chauve couvert de kératoses : quel traitement agit sur toute la zone ?",
    ["Photothérapie dynamique"],
    ["Acide aminolévulinique", "Douleur pendant l’éclairage"],
    "Traitement",
    "Le 5-fluorouracile en crème est une autre option.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Photothérapie dynamique", "Exérèse de chaque lésion", "Laser épilatoire", "Isotrétinoïne orale")))
C(Carte("v71-302-32", "302-07", "prises-en-charge", "Une couche ne suffit pas", "unique", 1,
    "Journée à la plage : à quel intervalle renouveler l’écran solaire ?",
    ["Toutes les 2 heures"],
    ["Et après chaque baignade", "Couche épaisse"],
    "Rythme",
    "On en met en général trois fois trop peu.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Toutes les 2 heures", "Toutes les 6 heures", "Une fois par jour", "Toutes les 10 minutes")))
C(Carte("v71-302-33", "302-07", "sante-publique", "Une peau sous immunosuppresseurs", "unique", 2,
    "Transplanté rénal depuis dix ans : quel cancer cutané redouter le plus ?",
    ["Carcinome épidermoïde"],
    ["Risque multiplié par 65 à 100", "HPV"],
    "Cancer",
    "Il est aussi plus agressif et plus souvent métastatique.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Carcinome épidermoïde", "Mélanome acral", "Lymphome T cutané", "Dermatofibrosarcome")))
C(Carte("v71-302-34", "302-07", "sante-publique", "Celui qui ne bronze jamais", "unique", 1,
    "Roux, taches de rousseur, coups de soleil à chaque sortie : quel phototype ?",
    ["Phototype I"],
    ["Risque maximal de carcinome", "Yeux clairs"],
    "Phototype",
    "La classification de Fitzpatrick compte six classes.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Phototype I", "Phototype III", "Phototype IV", "Phototype VI")))
C(Carte("v71-302-35", "302-07", "medicaments", "Une vitamine pour la peau", "unique", 3,
    "Carcinomes à répétition : quel comprimé vitaminique en réduit le nombre ?",
    ["Nicotinamide"],
    ["500 mg deux fois par jour", "Vitamine B3"],
    "Vitamine",
    "L’effet disparaît à l’arrêt du traitement.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Nicotinamide", "Acide folique", "Vitamine C", "Vitamine K")))
C(Carte("v71-302-36", "302-07", "maladies", "Une plaque qui résiste aux crèmes", "unique", 2,
    "Plaque squameuse bien limitée de la jambe, stable depuis un an : quel carcinome in situ ?",
    ["Maladie de Bowen"],
    ["Biopsie", "Échec des dermocorticoïdes"],
    "Diagnostic",
    "On la confond avec un psoriasis ou un eczéma.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Maladie de Bowen", "Maladie de Paget", "Mélanome de Dubreuilh", "Naevus de Spitz")))
C(Carte("v71-302-37", "302-13", "prises-en-charge", "Le chapeau d’abord", "unique", 1,
    "Se protéger du soleil : quelle mesure passe avant l’écran solaire ?",
    ["Vêtements et ombre"],
    ["Chapeau, lunettes", "Éviter le milieu de journée"],
    "Mesure",
    "La crème ne sert pas à s’exposer plus longtemps.",
    ("INCa · Mélanome cutané, épidémiologie et prévention", "https://www.e-cancer.fr"), saisie=unique("+Vêtements et ombre", "Autobronzant", "Cabine de bronzage", "Compléments en carotène")))
C(Carte("v71-302-38", "302-13", "seuils", "Le bon tube pour l’école", "unique", 1,
    "Écran solaire pour un enfant de 4 ans : quel indice minimal ?",
    ["50 ou plus"],
    ["UVA et UVB", "Couche généreuse"],
    "Indice",
    "Avant 2 ans, on évite toute exposition directe.",
    ("INCa · Mélanome cutané, épidémiologie et prévention", "https://www.e-cancer.fr"), saisie=unique("+50 ou plus", "6 à 10", "15 à 20", "25 à 30")))
C(Carte("v71-302-39", "302-13", "prises-en-charge", "Le miroir et le calendrier", "unique", 2,
    "Se surveiller la peau après un mélanome : tous les combien ?",
    ["Tous les 3 mois"],
    ["Règle ABCDE", "Conjoint pour le dos"],
    "Rythme",
    "Le dermatologue, lui, voit ce patient une ou deux fois par an.",
    ("INCa · Mélanome cutané, épidémiologie et prévention", "https://www.e-cancer.fr"), saisie=unique("+Tous les 3 mois", "Tous les 5 ans", "Tous les jours", "Une fois dans la vie")))
C(Carte("v71-302-40", "302-13", "seuils", "Les compter tous", "unique", 2,
    "Combien de naevus faut-il pour parler de haut risque de mélanome ?",
    ["Plus de 40"],
    ["Naevus atypiques aussi", "Corps entier"],
    "Nombre",
    "Compter ceux d’un bras donne déjà une bonne idée.",
    ("INCa · Mélanome cutané, épidémiologie et prévention", "https://www.e-cancer.fr"), saisie=unique("+Plus de 40", "Plus de 5", "Plus de 10", "Plus de 200")))
C(Carte("v71-302-41", "302-13", "sante-publique", "Quand l’ombre est courte", "unique", 1,
    "En été, quelle tranche horaire fuir au soleil ?",
    ["12 h à 16 h"],
    ["UVB maximaux", "Ombre plus courte que soi"],
    "Horaire",
    "L’altitude, le sable et l’eau augmentent encore la dose.",
    ("INCa · Mélanome cutané, épidémiologie et prévention", "https://www.e-cancer.fr"), saisie=unique("+12 h à 16 h", "7 h à 9 h", "17 h à 19 h", "19 h à 21 h")))
C(Carte("v71-302-42", "302-02", "signes", "Des vaisseaux bouchés", "unique", 1,
    "Lésion plantaire grattée à la curette : quel détail signe la verrue ?",
    ["Points noirs"],
    ["Capillaires thrombosés", "Dermatoglyphes interrompus"],
    "Détail",
    "Un cor garde les lignes de la peau et n’a pas ce détail.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Points noirs", "Peau intacte et lisse", "Noyau blanc translucide", "Pus")))
C(Carte("v71-302-43", "302-02", "germes", "Bénins mais contagieux", "unique", 1,
    "Crêtes de coq génitales : quels HPV en cause ?",
    ["6 et 11"],
    ["Bas risque oncogène", "Vaccin à 9 valences"],
    "Types",
    "Les types à haut risque donnent surtout des dysplasies.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+6 et 11", "16 et 18", "31 et 33", "1 et 2")))
C(Carte("v71-302-44", "302-02", "signes", "En ligne sur une égratignure", "unique", 2,
    "Petites lésions beiges, à peine en relief, du front d’un enfant : quel diagnostic ?",
    ["Verrues planes"],
    ["Phénomène de Koebner", "HPV 3 et 10"],
    "Diagnostic",
    "Elles partent souvent seules : on évite les traitements agressifs.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Verrues planes", "Acné rétentionnelle", "Xanthomes", "Lentigos")))
C(Carte("v71-302-45", "302-02", "signes", "Là où l’on touche", "unique", 1,
    "Verrue commune, rugueuse et grise : où siège-t-elle d’ordinaire ?",
    ["Dos des mains et doigts"],
    ["HPV 2", "Ongles rongés"],
    "Siège",
    "Autour des ongles, elle est difficile à traiter.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Dos des mains et doigts", "Paupières et lèvres", "Dos et ventre", "Aisselles et aines")))
C(Carte("v71-302-46", "302-02", "signes", "Un pavage sous le pied", "unique", 2,
    "Nappe de petites verrues peu douloureuses de l’avant-pied : quelle forme ?",
    ["Mosaïque"],
    ["HPV 2", "Résiste aux traitements"],
    "Forme",
    "La myrmécie est au contraire profonde, unique et douloureuse.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Mosaïque", "Myrmécie", "Filiforme", "Périunguéale")))
C(Carte("v71-302-47", "302-02", "signes", "Serrer plutôt qu’appuyer", "unique", 2,
    "Verrue ou durillon du pied : quel geste fait mal dans la verrue ?",
    ["Pincement latéral"],
    ["Le cor : l’appui direct", "Entre deux doigts"],
    "Geste",
    "La lampe et la loupe montrent en plus les points noirs.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Pincement latéral", "Pression verticale", "Étirement des orteils", "Percussion du talon")))
C(Carte("v71-302-48", "302-02", "etiologies", "Trop de verrues", "unique", 2,
    "Sérologie VIH, lymphocytes : quel terrain derrière des verrues profuses ?",
    ["Immunodépression"],
    ["Sérologie VIH", "Lymphocytes"],
    "Terrain",
    "Une greffe et une hémopathie lymphoïde sont les autres situations.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Immunodépression", "Diabète insipide", "Carence en fer", "Allergie")))
C(Carte("v71-302-49", "302-02", "signes", "Brunes et trompeuses", "unique", 3,
    "Lésions pigmentées veloutées de la vulve à 28 ans, dysplasie sévère : quel nom ?",
    ["Papulose bowénoïde"],
    ["HPV 16", "Sujet jeune"],
    "Diagnostic",
    "Elle régresse parfois seule, mais on dépiste le col de la partenaire.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Papulose bowénoïde", "Lentiginose génitale", "Condylome géant", "Psoriasis inversé")))
C(Carte("v71-302-50", "302-02", "medicaments", "Ramollir la corne", "unique", 1,
    "Verrue de la main : quel produit appliquer chaque soir en premier ?",
    ["Acide salicylique"],
    ["Pommade sous pansement", "Limer entre les poses"],
    "Produit",
    "L’azote liquide vient en complément ou en cas d’échec.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Acide salicylique", "Eau oxygénée", "Corticoïde fort", "Antifongique")))
C(Carte("v71-302-51", "302-05", "signes", "Un petit bord brillant", "unique", 1,
    "Carcinome basocellulaire : quelle lésion élémentaire en fait le diagnostic ?",
    ["Une perle translucide"],
    ["Télangiectasies", "Visage"],
    "Lésion",
    "Il ne survient pas sur une lésion précancéreuse.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Une perle translucide", "Une vésicule claire", "Une pustule", "Une macule bleue")))
C(Carte("v71-302-52", "302-05", "signes", "Toucher le cou aussi", "unique", 2,
    "Carcinomes épidermoïde et basocellulaire : que palper pour le premier ?",
    ["Les ganglions"],
    ["Risque métastatique", "Lèvre, oreille"],
    "Palpation",
    "Le CBC, lui, métastase exceptionnellement.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Les ganglions", "Les pouls", "La thyroïde", "La rate")))
C(Carte("v71-302-53", "302-05", "etiologies", "Le greffé et sa peau", "unique", 2,
    "Carcinome épidermoïde cutané multiple et agressif : quel antécédent chirurgical ?",
    ["Une transplantation d’organe"],
    ["Immunosuppresseurs", "Lésions multiples"],
    "Terrain",
    "Une consultation dermatologique annuelle est prévue.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Une transplantation d’organe", "Une appendicectomie", "Une cataracte", "Une asthénie")))
C(Carte("v71-302-54", "302-05", "etiologies", "Cinquante ans plus tard", "unique", 2,
    "Carcinome épidermoïde cutané : quelle lésion ancienne peut dégénérer ?",
    ["Une cicatrice de brûlure"],
    ["Ulcère de Marjolin", "Latence longue"],
    "Lésion",
    "Un ulcère chronique ou un lichen scléreux aussi.",
    ("CEDEF · Collège des enseignants en dermatologie de France, item 302", "https://www.sfdermato.org"), saisie=unique("+Une cicatrice de brûlure", "Une cicatrice d’appendicectomie", "Une vergeture", "Une tache de naissance")))
