"""Item 86 · Pathologie des paupières."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

COUF = ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr")
CEN = ("Collège des enseignants de neurologie · Paralysies oculomotrices et ptosis", "https://www.cen-neurologie.fr")

LOT = Lot(items=[86], theme={86: "ophtalmo"}, icone={86: "eye"}, etiquette={86: "Paupières"})
C = LOT.cartes.append

C(Carte("paup-ectropion", "86-01", "signes", "Ectropion", "single", 1,
    "Bord libre de la paupière inférieure éversé vers l’extérieur : diagnostic ?",
    ["Ectropion"],
    ["Éversion", "Larmoiement"],
    "Laxité palpébrale",
    "L’ectropion est une éversion du bord libre de la paupière (surtout inférieure) vers l’extérieur, qui expose la conjonctive palpébrale. Causes : sénile (laxité palpébrale, la plus fréquente), paralytique (paralysie faciale périphérique), cicatricielle (brûlure, tumeur, chirurgie). Complications : larmoiement (le point lacrymal n’est plus au contact du globe), conjonctivite chronique, kératite d’exposition. Traitement chirurgical.",
    COUF, saisie=unique("+Ectropion", "Entropion", "Ptosis", "Chalazion")))
C(Carte("paup-entropion", "86-02", "complications", "Entropion et ses complications", "multi", 1,
    "Quelles complications expose un entropion ?",
    ["Frottement des cils sur la cornée, kératite, ulcère cornéen"],
    ["Trichiasis", "Surface oculaire"],
    "Bord libre en dedans",
    "L’entropion est une bascule du bord libre de la paupière vers le globe : les cils frottent la cornée (trichiasis), provoquant irritation, sensation de corps étranger, larmoiement, kératite ponctuée, ulcère cornéen pouvant se surinfecter. Causes : sénile (paupière inférieure), cicatricielle (trachome, brûlures, pemphigoïde des muqueuses). Traitement chirurgical ; en attendant, larmes artificielles et pansement adhésif tirant la paupière.",
    COUF, saisie=multiple("+Kératite", "+Ulcère cornéen", "+Sensation de corps étranger", "+Larmoiement", "Glaucome aigu par fermeture de l’angle", "Rétinopathie")))
C(Carte("paup-ptosis", "86-03", "signes", "Reconnaître un ptosis", "single", 1,
    "Comment définit-on un ptosis ?",
    ["Paupière supérieure abaissée sur la cornée"],
    ["Bord libre", "Pseudo-ptosis"],
    "Ptosis",
    "Le ptosis est une chute de la paupière supérieure : en regard primaire, le bord libre recouvre la cornée de plus de 2 mm (normalement 1 à 2 mm), pouvant masquer l’axe visuel. On mesure la hauteur de la fente palpébrale et la fonction du releveur. Il faut le distinguer d’un pseudo-ptosis : excès cutané (dermatochalasis), énophtalmie, rétraction palpébrale controlatérale.",
    COUF, saisie=unique("+Paupière supérieure abaissée", "Paupière inférieure éversée", "Paupière ne se fermant pas", "Saillie du globe oculaire")))
C(Carte("paup-ptosis-causes", "86-04", "etiologies", "Étiologies du ptosis", "match", 1,
    "Associe chaque tableau de ptosis à son étiologie.",
    ["Sujet âgé, lentilles : aponévrotique ; fluctuant le soir : myasthénie ; myosis : Claude Bernard-Horner"],
    ["Aponévrotique", "Fatigabilité"],
    "Étiologies",
    "Ptosis congénital (dysgénésie du releveur). Ptosis acquis : aponévrotique (désinsertion de l’aponévrose du releveur : sujet âgé, port de lentilles, chirurgie oculaire ; le plus fréquent), neurogène (paralysie du III avec diplopie et parfois mydriase ; syndrome de Claude Bernard-Horner : ptosis modéré, myosis, énophtalmie), myogène (myasthénie : ptosis variable, aggravé par l’effort et le soir ; myopathies mitochondriales, maladie de Steinert), traumatique et mécanique (tumeur palpébrale).",
    CEN, saisie=appariement(("Ptosis du sujet âgé porteur de lentilles", "Ptosis aponévrotique"), ("Ptosis variable aggravé le soir", "Myasthénie"), ("Ptosis modéré avec myosis homolatéral", "Syndrome de Claude Bernard-Horner"), ("Ptosis complet avec diplopie", "Paralysie du III"))))
C(Carte("paup-chalazion", "86-05", "maladies", "Reconnaître un chalazion", "single", 1,
    "Nodule palpébral peu douloureux, à distance du bord libre, depuis 3 semaines : diagnostic ?",
    ["Chalazion"],
    ["Glande de Meibomius", "Lipogranulome"],
    "Inflammation granulomateuse",
    "Le chalazion est un lipogranulome inflammatoire dû à l’obstruction d’une glande de Meibomius (glande sébacée du tarse) : nodule ferme, arrondi, peu ou pas douloureux, situé dans l’épaisseur de la paupière, à distance du bord libre, évoluant sur plusieurs semaines, parfois après une phase inflammatoire aiguë. Il est favorisé par la blépharite et la rosacée.",
    COUF, saisie=unique("+Chalazion", "Orgelet", "Carcinome basocellulaire", "Dacryocystite")))
C(Carte("paup-orgelet", "86-06", "maladies", "Reconnaître un orgelet", "single", 1,
    "Petite tuméfaction rouge douloureuse du bord libre centrée par un cil : diagnostic ?",
    ["Orgelet"],
    ["Staphylocoque", "Furoncle"],
    "Infection du follicule ciliaire",
    "L’orgelet est une infection aiguë, le plus souvent à Staphylococcus aureus, du follicule pilosébacé d’un cil (glande de Zeiss) : furoncle du bord libre, rouge, douloureux, centré par un cil, évoluant vers une pustule qui se vide en quelques jours. Il se distingue du chalazion par son siège sur le bord libre, son caractère aigu et douloureux, et son centre ciliaire.",
    COUF, saisie=unique("+Orgelet", "Chalazion", "Entropion", "Xanthélasma")))
C(Carte("paup-photo-chalazion", "86-07", "signes", "Photographie d’un chalazion", "multi", 1,
    "Que montre typiquement la photographie d’un chalazion ?",
    ["Nodule arrondi dans l’épaisseur de la paupière, à distance du bord libre, peu inflammatoire"],
    ["Tarse", "Éversion"],
    "Photographie",
    "Photographie d’un chalazion : nodule arrondi de quelques millimètres, saillant sous la peau de la paupière, à distance du bord libre et des cils, peau peu ou pas inflammatoire ; à l’éversion de la paupière, aspect rouge ou grisâtre de la face conjonctivale. Pas de pustule centrée par un cil.",
    COUF, saisie=multiple("+Nodule arrondi de la paupière", "+Situé à distance du bord libre", "+Peau peu inflammatoire", "+Aspect rougeâtre à la face conjonctivale", "Pustule centrée par un cil", "Croûte mélicérique")))
C(Carte("paup-photo-orgelet", "86-08", "signes", "Photographie d’un orgelet", "multi", 1,
    "Que montre typiquement la photographie d’un orgelet ?",
    ["Tuméfaction rouge du bord libre avec pustule centrée par un cil"],
    ["Siège", "Pus"],
    "Photographie",
    "Photographie d’un orgelet : tuméfaction rouge et œdémateuse localisée au bord libre de la paupière, centrée par un cil, avec souvent une pustule jaunâtre à son sommet ; œdème palpébral de voisinage possible. Le nodule profond, froid et à distance du bord libre est celui du chalazion.",
    COUF, saisie=multiple("+Tuméfaction du bord libre", "+Pustule à son sommet", "+Centrage par un cil", "+Rougeur et œdème", "Nodule froid au milieu du tarse", "Lésion ulcérée chronique")))
C(Carte("paup-tumeur", "86-09", "signes", "Suspecter une tumeur maligne palpébrale", "multi", 2,
    "Quels signes doivent faire suspecter une tumeur maligne de la paupière ?",
    ["Lésion indurée, ulcérée, perte des cils, télangiectasies, chalazion récidivant"],
    ["Cils", "Basocellulaire"],
    "Tumeurs malignes",
    "Signes d’alerte : lésion persistante, indurée, ulcérée ou saignante, à bord perlé avec télangiectasies, perte localisée des cils (madarose), déformation du bord libre, chalazion récidivant au même endroit (carcinome sébacé). Le carcinome basocellulaire est la tumeur maligne palpébrale la plus fréquente (paupière inférieure, canthus interne) ; viennent ensuite le carcinome épidermoïde, le carcinome sébacé et le mélanome. Toute lésion suspecte impose une biopsie.",
    COUF, saisie=multiple("+Madarose localisée", "+Lésion ulcérée persistante", "+Bord perlé avec télangiectasies", "+Chalazion récidivant au même endroit", "Orgelet guéri en 5 jours", "Lésion apparue en 2 jours puis régressive")))
C(Carte("paup-chalazion-ttt", "86-10", "prises-en-charge", "Traitement du chalazion", "order", 2,
    "Classe l’escalade thérapeutique d’un chalazion.",
    ["Soins chauds et massages, pommade corticoïde-antibiotique, incision-curetage"],
    ["Chaleur", "Curetage"],
    "Traitement",
    "Traitement du chalazion : soins locaux (compresses chaudes et massages de la paupière plusieurs fois par jour, hygiène des paupières), pommade associant corticoïde et antibiotique en phase inflammatoire ; en cas de persistance au-delà de quelques semaines, incision et curetage par voie conjonctivale sous anesthésie locale, ou injection de corticoïde. Traitement d’une blépharite ou d’une rosacée associée. Un chalazion récidivant ou atypique est biopsié.",
    COUF, saisie=ordre("Compresses chaudes et massages", "Pommade corticoïde et antibiotique", "Incision et curetage si persistance", "Biopsie si récidive au même endroit")))
C(Carte("paup-orgelet-ttt", "86-11", "prises-en-charge", "Traitement de l’orgelet", "truefalse", 1,
    "Traitement de l’orgelet : vrai ou faux ?",
    ["Soins locaux et pommade antibiotique ; ne pas presser"],
    ["Ne pas presser", "Cellulite"],
    "Traitement",
    "Traitement de l’orgelet : soins locaux (compresses chaudes, nettoyage), antiseptique ou pommade antibiotique locale quelques jours ; on peut épiler le cil centré pour favoriser le drainage ; ne pas presser la lésion (risque de diffusion, de cellulite et exceptionnellement de thrombophlébite). Une antibiothérapie générale antistaphylococcique est réservée aux formes compliquées (cellulite préseptale) ou récidivantes, et on recherche alors un diabète.",
    COUF, saisie=vrai_faux("V Les soins locaux et une pommade antibiotique suffisent souvent | Une chirurgie est le plus souvent nécessaire", "V Il ne faut pas presser l’orgelet | Il faut presser l’orgelet pour le vider", "V Des orgelets récidivants font rechercher un diabète | Des orgelets récidivants sont banals sans bilan", "F Une antibiothérapie générale est systématique | Une antibiothérapie générale n’est pas systématique", "F L’incision chirurgicale est le traitement de première intention | L’incision n’est pas le traitement de première intention")))
C(Carte("paup-iii", "86-12", "prises-en-charge", "Ptosis douloureux et paralysie du III", "single", 1,
    "Ptosis brutal avec mydriase et céphalée : examen à faire en urgence ?",
    ["Angioscanner ou angio-IRM cérébrale"],
    ["Anévrisme", "Communicante postérieure"],
    "Urgence",
    "Un ptosis complet avec diplopie, œil dévié en dehors et en bas, et mydriase aréactive traduit une paralysie du III. Douloureuse et avec atteinte pupillaire, elle doit faire suspecter un anévrisme de l’artère communicante postérieure menaçant de se rompre : imagerie vasculaire cérébrale en urgence (angioscanner ou angio-IRM), puis artériographie et traitement. Une paralysie du III pupille épargnée chez un diabétique évoque une cause microvasculaire, mais la surveillance reste nécessaire.",
    CEN, saisie=unique("+Angioscanner ou angio-IRM cérébrale", "Test à la glace", "Électromyogramme", "Consultation ophtalmologique dans un mois")))
C(Carte("paup-lacrymal", "86-13", "maladies", "Imperforation lacrymonasale du nourrisson", "truefalse", 2,
    "Imperforation des voies lacrymales du nourrisson : vrai ou faux ?",
    ["Larmoiement clair et sécrétions, guérison spontanée fréquente"],
    ["Massages", "Glaucome congénital"],
    "Voies lacrymales",
    "L’imperforation du canal lacrymonasal (membrane de Hasner) est fréquente chez le nouveau-né : larmoiement clair et sécrétions muqueuses ou purulentes, souvent unilatéraux, dès les premières semaines, conjonctivites récidivantes, sans photophobie. Elle se résout spontanément dans la grande majorité des cas avant 1 an ; massages du sac lacrymal et soins locaux, puis sondage des voies lacrymales si persistance vers 12 mois. Complication : dacryocystite. Un larmoiement avec photophobie et grande cornée doit faire éliminer un glaucome congénital.",
    COUF, saisie=vrai_faux("V Elle donne un larmoiement souvent unilatéral | Elle donne une rougeur oculaire douloureuse", "V Elle guérit le plus souvent spontanément avant 1 an | Elle ne guérit pas spontanément", "V Un sondage est proposé si elle persiste | Un sondage est contre-indiqué", "F Elle s’accompagne d’une photophobie majeure | Elle ne donne pas de photophobie", "F Un sondage est fait dès la première semaine | Un sondage n’est proposé qu’après plusieurs mois")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "paup-ptosis-causes": "edn-086-04-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("paup-w-iii", "86-12", "signes", "Paralysie du III douloureuse", "single", 6,
    "Ptosis douloureux avec mydriase : cause à éliminer en urgence ?",
    ["Anévrisme de la communicante postérieure"],
    ["Angioscanner", "Compression", "Pupille"],
    "Urgence neurovasculaire",
    "Paralysie du III avec mydriase et douleur : anévrisme de l’artère communicante postérieure jusqu’à preuve du contraire (angioscanner ou angio-IRM en urgence). Sans atteinte pupillaire : souvent microangiopathie (diabète).",
    CEN, saisie=unique("+Anévrisme de la communicante postérieure", "Myasthénie", "Ptosis sénile", "Syndrome de Claude Bernard-Horner post-traumatique")))
C(Carte("paup-w-orgelet-tt", "86-11", "medicaments", "Traitement de l’orgelet", "single", 6,
    "Orgelet non compliqué : traitement ?",
    ["Soins locaux chauds et antiseptiques"],
    ["Compresses chaudes", "Hygiène", "Pas de percement"],
    "Traitement local",
    "Orgelet : compresses chaudes, nettoyage du bord libre, antiseptique ou antibiotique local ; ne pas percer ; antibiotique général si cellulite palpébrale.",
    COUF, saisie=unique("+Soins locaux chauds et antiseptiques", "Incision en urgence", "Corticoïdes oraux", "Antibiothérapie intraveineuse d’emblée")))
C(Carte("paup-w-ectro", "86-01", "complications", "Ectropion", "single", 6,
    "Ectropion : complication cornéenne ?",
    ["Kératite d’exposition"],
    ["Inocclusion", "Sécheresse", "Larmoiement"],
    "Atteinte de la surface",
    "Ectropion (bord libre éversé, sénile ou paralytique) : larmoiement, conjonctivite chronique, kératite d’exposition par inocclusion. Traitement chirurgical.",
    COUF, saisie=unique("+Kératite d’exposition", "Glaucome aigu", "Décollement de rétine", "Cataracte sous-capsulaire postérieure")))
C(Carte("paup-w-entro", "86-02", "signes", "Entropion", "single", 6,
    "Entropion : mécanisme des lésions cornéennes ?",
    ["Frottement des cils"],
    ["Trichiasis", "Bord libre", "Ulcère"],
    "Agression mécanique",
    "Entropion : bord libre retourné vers l’œil, les cils frottent la cornée (trichiasis) : irritation, kératite, ulcère cornéen ; traitement chirurgical.",
    COUF, saisie=unique("+Frottement des cils", "Sécheresse par exposition", "Infection virale", "Hypertonie oculaire par blocage pupillaire")))
C(Carte("paup-w-ptosis", "86-03", "signes", "Ptosis", "single", 6,
    "Ptosis : définition ?",
    ["Chute de la paupière supérieure"],
    ["Releveur", "Fente palpébrale", "Recouvrement"],
    "Position palpébrale",
    "Ptosis : abaissement permanent de la paupière supérieure, recouvrant plus de 2 mm de la cornée ; à distinguer du dermatochalasis (excès cutané) et du pseudo-ptosis (énophtalmie, blépharospasme).",
    COUF, saisie=unique("+Chute de la paupière supérieure", "Éversion du bord libre", "Œdème palpébral", "Rétraction de la paupière inférieure")))
C(Carte("paup-w-chal", "86-05", "maladies", "Chalazion", "single", 6,
    "Chalazion : mécanisme ?",
    ["Obstruction d’une glande de Meibomius"],
    ["Granulome", "Tarse", "Lipogranulome"],
    "Glande en cause",
    "Chalazion : lipogranulome inflammatoire par obstruction d’une glande de Meibomius ; nodule du tarse, peu douloureux, à distance du bord libre. Orgelet : infection staphylococcique du follicule ciliaire.",
    COUF, saisie=unique("+Obstruction d’une glande de Meibomius", "Infection du follicule ciliaire", "Tumeur maligne", "Kyste de la glande lacrymale principale")))
C(Carte("paup-w-orgelet", "86-06", "germes", "Orgelet", "single", 6,
    "Orgelet : germe en cause ?",
    ["Staphylococcus aureus"],
    ["Follicule pileux", "Cil", "Pustule"],
    "Bactérie",
    "Orgelet : furoncle du bord libre (follicule d’un cil, glande de Zeis), dû à Staphylococcus aureus ; tuméfaction rouge douloureuse centrée par un cil, évoluant vers la suppuration.",
    COUF, saisie=unique("+Staphylococcus aureus", "Chlamydia trachomatis", "Herpès simplex", "Pseudomonas aeruginosa")))
C(Carte("paup-w-ptos-cause", "86-04", "etiologies", "Étiologies du ptosis", "single", 6,
    "Ptosis variable, aggravé en fin de journée, avec diplopie : cause ?",
    ["Myasthénie"],
    ["Fatigabilité", "Anticorps anti-RACh", "Jonction neuromusculaire"],
    "Cause neuromusculaire",
    "Ptosis : aponévrotique sénile (le plus fréquent), congénital, myogène (myasthénie, myopathies), neurogène (III, Claude Bernard-Horner), traumatique, mécanique (tumeur).",
    CEN, saisie=unique("+Myasthénie", "Paralysie du VI", "Ptosis sénile aponévrotique", "Syndrome de Claude Bernard-Horner")))
C(Carte("paup-w-chal-photo", "86-07", "signes", "Photographie de chalazion", "single", 6,
    "Photographie : nodule ferme du tarse, peau mobile, sans rougeur : diagnostic ?",
    ["Chalazion"],
    ["Meibomius", "Nodule", "Indolore"],
    "Lésion du tarse",
    "Chalazion (photo) : nodule arrondi, ferme, du tarse, à distance du bord libre, peu ou pas inflammatoire en phase chronique ; éversion palpébrale : granulome conjonctival.",
    COUF, saisie=unique("+Chalazion", "Orgelet", "Carcinome basocellulaire", "Xanthélasma de l’angle interne")))
C(Carte("paup-w-org-photo", "86-08", "signes", "Photographie d’orgelet", "single", 6,
    "Photographie : petite pustule jaune au bord libre, centrée par un cil : diagnostic ?",
    ["Orgelet"],
    ["Bord libre", "Suppuration", "Staphylocoque"],
    "Lésion infectieuse",
    "Orgelet (photo) : tuméfaction rouge, douloureuse, du bord libre, centrée par un cil, avec point blanc-jaune de suppuration.",
    COUF, saisie=unique("+Orgelet", "Chalazion", "Molluscum contagiosum", "Kyste sudoral de Moll")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("paup-q-iii1", "086-12", "etiologies", "III pupille épargnée", "single", 6,
    "Diabétique, paralysie du III avec pupille normale : cause probable ?",
    ["Microvasculaire"],
    ["Ischémie", "Diabète", "Fibres centrales"],
    "Mécanisme",
    "Un ptosis douloureux avec mydriase aréactive traduit une paralysie du III et doit faire suspecter un anévrisme de l’artère communicante postérieure menaçant de se rompre (angio-TDM ou angio-IRM en urgence) ; une paralysie du III pupille épargnée chez un diabétique évoque une cause microvasculaire.",
    COUF, saisie=unique("+Microvasculaire", "Anévrisme de la communicante postérieure", "Tumeur hypophysaire", "Myasthénie")))
C(Carte("paup-q-iii2", "086-12", "signes", "III : examen", "multi", 5,
    "Paralysie complète du III : signes attendus ?",
    ["Ptosis", "Mydriase aréactive", "Œil dévié en dehors"],
    ["Oculomoteur", "Releveur", "Pupille"],
    "Sémiologie",
    "La paralysie complète du III associe ptosis, mydriase aréactive, œil dévié en bas et en dehors, diplopie (masquée par le ptosis).",
    CEN, saisie=multiple("+Ptosis", "+Mydriase aréactive", "+Œil dévié en dehors", "Myosis", "Énophtalmie")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("paup-g-en1", "086-02", "mecanismes", "Entropion : sénile", "single", 5,
    "Entropion du sujet âgé : mécanisme principal ?",
    ["Laxité palpébrale"],
    ["Âge", "Bascule"],
    "Cause",
    "Entropion : bascule du bord libre vers le globe ; cause sénile (laxité palpébrale) le plus souvent, ou cicatricielle (trachome, brûlure) ; frottement des cils (trichiasis), kératite, ulcère cornéen ; traitement chirurgical.",
    COUF, saisie=unique("+Laxité palpébrale", "Paralysie faciale", "Exophtalmie thyroïdienne", "Ptosis congénital")))
C(Carte("paup-g-ec1", "086-01", "etiologies", "Ectropion : paralysie faciale", "single", 5,
    "Ectropion avec larmoiement et fermeture palpébrale incomplète : cause neurologique ?",
    ["Paralysie faciale"],
    ["Nerf VII", "Orbiculaire"],
    "Cause",
    "Ectropion : éversion du bord libre de la paupière inférieure ; causes séniles, paralytiques (paralysie faciale), cicatricielles ; complications : larmoiement, conjonctivite, kératite d’exposition.",
    COUF, saisie=unique("+Paralysie faciale", "Myasthénie oculaire", "Syndrome de Claude Bernard-Horner", "Paralysie du nerf III")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("paup-f-chal1", "086-05", "mecanismes", "Chalazion : glande", "single", 5,
    "Chalazion : structure palpébrale atteinte ?",
    ["Glande de Meibomius du tarse"],
    ["Sébacée", "Lipogranulome"],
    "Anatomie",
    "Chalazion : lipogranulome par obstruction d’une glande sébacée de Meibomius du tarse, nodule peu douloureux à distance du bord libre, parfois après une phase inflammatoire aiguë ; orgelet : infection staphylococcique du follicule ciliaire, sur le bord libre.",
    COUF, saisie=unique("+Glande de Meibomius du tarse", "Follicule d’un cil", "Glande lacrymale", "Canalicule lacrymal")))
C(Carte("paup-f-org1", "086-06", "signes", "Orgelet : évolution", "single", 5,
    "Orgelet non traité : évolution habituelle ?",
    ["Pustule qui se vide en quelques jours"],
    ["Durée", "Collection"],
    "Évolution",
    "Orgelet : tuméfaction rouge douloureuse du bord libre centrée par un cil (staphylocoque doré), évoluant vers une pustule qui se vide en quelques jours ; se distingue du chalazion par son siège sur le bord libre.",
    COUF, saisie=unique("+Pustule qui se vide en quelques jours", "Nodule fibreux persistant", "Cellulite orbitaire", "Ulcère de la cornée")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("paup-e-pto1", "086-03", "seuils", "Ptosis : seuil", "single", 4,
    "Ptosis : recouvrement cornéen par le bord libre supérieur ?",
    ["Plus de 2 mm"],
    ["Fente palpébrale", "Mesure", "Normal"],
    "Seuil",
    "Normalement, le bord libre de la paupière supérieure recouvre la cornée de 1 à 2 mm ; on parle de ptosis au-delà de 2 mm. On mesure la hauteur de la fente palpébrale et la fonction du releveur.",
    COUF, saisie=unique("+Plus de 2 mm", "Plus de 0,5 mm", "Plus de 8 mm", "Plus de 15 mm")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("paup-b-org1", "086-08", "signes", "Orgelet", "single", 4,
    "Orgelet : aspect ?",
    ["Nodule douloureux du bord libre"],
    ["Cil", "Suppuration"],
    "Aspect",
    "Orgelet : furoncle d’un follicule ciliaire : tuméfaction rouge, douloureuse, œdémateuse localisée au bord libre de la paupière, avec point blanc-jaune de suppuration centré sur un cil ; œdème palpébral de voisinage possible. Le chalazion est un nodule profond, peu douloureux, de la glande de Meibomius.",
    COUF, saisie=unique("+Nodule douloureux du bord libre", "Nodule profond indolore", "Vésicules groupées", "Ulcération indurée")))
C(Carte("paup-b-org2", "086-08", "maladies", "Orgelet ou chalazion", "single", 5,
    "Nodule palpébral profond, peu douloureux, chronique : diagnostic ?",
    ["Chalazion"],
    ["Meibomius", "Profond"],
    "Différentiel",
    "Chalazion : granulome inflammatoire de la glande de Meibomius, nodule profond peu douloureux ; l’orgelet est superficiel et douloureux.",
    COUF, saisie=unique("+Chalazion", "Orgelet", "Carcinome basocellulaire", "Xanthélasma")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("paup-n-pto1", "086-04", "etiologies", "Ptosis du sujet âgé", "single", 4,
    "Ptosis du sujet âgé, releveur fonctionnel : cause ?",
    ["Désinsertion aponévrotique"],
    ["Sénile", "Chirurgie"],
    "Cause",
    "Causes de ptosis : aponévrotique (désinsertion de l’aponévrose du releveur : âge, chirurgie oculaire, lentilles), congénitale (dysgénésie du releveur), neurogène (III, Claude Bernard-Horner), myogène (myasthénie, myopathies mitochondriales, maladie de Steinert), mécanique (tumeur palpébrale, chalazion).",
    COUF, saisie=unique("+Désinsertion aponévrotique", "Paralysie du III", "Myasthénie oculaire", "Syndrome de Claude Bernard-Horner")))
C(Carte("paup-n-pto2", "086-04", "etiologies", "Ptosis myogène", "multiple", 4,
    "Causes myogènes de ptosis ?",
    ["Myasthénie", "Maladie de Steinert", "Myopathie mitochondriale"],
    ["Muscle", "Bilatéral"],
    "Causes",
    "Causes myogènes : myasthénie (fluctuant), maladie de Steinert, myopathies mitochondriales (ophtalmoplégie externe progressive), dystrophie oculopharyngée.",
    CEN, saisie=multiple("+Myasthénie", "+Maladie de Steinert", "+Myopathie mitochondriale", "Paralysie du III", "Chalazion")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("paup-m-org2", "086-11", "complications", "Orgelet pressé", "single", 5,
    "Orgelet : pourquoi ne pas presser ?",
    ["Risque de diffusion"],
    ["Veine", "Cellulite"],
    "Raison",
    "Presser un orgelet expose à une diffusion (cellulite) et exceptionnellement à une thrombophlébite.",
    COUF, saisie=unique("+Risque de diffusion", "Cicatrice inesthétique", "Chute des cils", "Ptosis définitif")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("paup-t-tum1", "086-09", "maladies", "Tumeurs malignes palpébrales", "truefalse", 4,
    "Tumeurs malignes de la paupière : vrai ou faux ?",
    ["Évaluer"],
    ["Bord libre", "Cils"],
    "Diagnostic",
    "Le carcinome basocellulaire est la tumeur maligne palpébrale la plus fréquente (paupière inférieure, canthus interne) ; viennent ensuite le carcinome épidermoïde, le carcinome sébacé, le mélanome. Signes : perte de cils, déformation du bord libre, ulcération, lésion qui saigne.",
    COUF, saisie=vrai_faux("V Basocellulaire : le plus fréquent | Mélanome : le plus fréquent", "V Paupière inférieure plus touchée | Paupière supérieure plus touchée", "V Perte de cils : signe d’alerte | Perte de cils : signe rassurant")))
C(Carte("paup-t-cha1", "086-07", "signes", "Chalazion", "multiple", 3,
    "Chalazion chronique : aspect ?",
    ["Nodule ferme", "Non inflammatoire", "Visible à l’éversion palpébrale"],
    ["Meibomius", "Orgelet"],
    "Image",
    "Chalazion : nodule ferme de la paupière, pas inflammatoire en phase chronique, visible à l’éversion palpébrale (face conjonctivale). Pas de pustule centrée par un cil (orgelet).",
    COUF, saisie=multiple("+Nodule ferme", "+Non inflammatoire", "+Visible à l’éversion palpébrale", "Pustule centrée par un cil", "Perte de cils")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("paup-o-cha1", "086-10", "prises-en-charge", "Traitement du chalazion", "order", 3,
    "Chalazion : traitement par étapes ?",
    ["Hygiène et massages des paupières", "Collyre anti-inflammatoire si inflammation", "Curetage si persistance"],
    ["Meibomius", "Paupière"],
    "Étapes",
    "Chalazion : hygiène des paupières, chaleur et massages plusieurs fois par jour ; antibiotique-corticoïde local en phase inflammatoire ; curetage par voie conjonctivale sous anesthésie locale si persistance au-delà de quelques semaines.",
    COUF, saisie=ordre("Hygiène et massages des paupières", "Collyre anti-inflammatoire si inflammation", "Curetage si persistance")))
C(Carte("paup-o-cha2", "086-10", "prises-en-charge", "Chalazion persistant", "unique", 3,
    "Chalazion persistant plusieurs semaines : traitement ?",
    ["Curetage par voie conjonctivale"],
    ["Anesthésie locale", "Kyste"],
    "Chirurgie",
    "Si persistance au-delà de quelques semaines malgré les soins locaux : incision-curetage par voie conjonctivale sous anesthésie locale ; chalazion récidivant au même endroit chez l’adulte : analyse histologique (carcinome sébacé).",
    COUF, saisie=unique("+Curetage par voie conjonctivale", "Antibiotique oral prolongé pendant trois mois", "Radiothérapie palpébrale", "Exérèse de la paupière entière")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("paup-p-iii1", "086-12", "maladies", "Paralysie du III douloureuse", "unique", 3,
    "Ptosis douloureux avec mydriase aréactive : diagnostic à suspecter ?",
    ["Anévrisme de la communicante postérieure"],
    ["Pupille", "Urgence"],
    "Urgence",
    "Une paralysie du III douloureuse avec atteinte pupillaire doit faire suspecter un anévrisme de l’artère communicante postérieure menaçant de se rompre : angioscanner ou angio-IRM en urgence, puis artériographie et traitement.",
    CEN, saisie=unique("+Anévrisme de la communicante postérieure", "Myasthénie oculaire", "Syndrome de Claude Bernard-Horner", "Ptosis sénile")))
C(Carte("paup-p-iii2", "086-12", "etiologies", "Paralysie du III sans atteinte pupillaire", "unique", 4,
    "Paralysie du III épargnant la pupille, diabétique : cause fréquente ?",
    ["Microangiopathie"],
    ["Pupille", "Diabète"],
    "Étiologie",
    "Une paralysie du III sans atteinte pupillaire chez un diabétique ou hypertendu est souvent due à une microangiopathie, mais la surveillance reste nécessaire (la pupille peut s’atteindre secondairement).",
    CEN, saisie=unique("+Microangiopathie", "Anévrisme rompu", "Sclérose en plaques", "Tumeur de l’hypophyse")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("paup-q2-ect1", "086-01", "signes", "Ectropion ou entropion", "match", 2,
    "Anomalie palpébrale et conséquence : appariez.",
    ["Appariement"],
    ["Annexes", "Bord libre"],
    "Malposition",
    "Ectropion : bord libre éversé (laxité palpébrale), point lacrymal n’étant plus au contact du globe → larmoiement, conjonctive palpébrale exposée → conjonctivite chronique. Entropion : bascule du bord libre vers le globe → cils frottant la cornée (trichiasis), irritation, kératite. Traitement chirurgical.",
    COUF, saisie=appariement(("Ectropion", "Larmoiement"), ("Entropion", "Cils frottant la cornée"), ("Ptosis", "Paupière supérieure tombante"))))
C(Carte("paup-q2-org1", "086-06", "signes", "Orgelet ou chalazion", "match", 2,
    "Lésion palpébrale et caractéristique : appariez.",
    ["Appariement"],
    ["Paupière", "Tuméfaction"],
    "Différencier",
    "Orgelet : infection aiguë staphylococcique du follicule pilosébacé d’un cil (glande de Zeiss), furoncle du bord libre centré par un cil, rouge et douloureux. Chalazion : granulome inflammatoire d’une glande de Meibomius, nodule ferme peu douloureux à distance du bord libre, dans l’épaisseur de la paupière, évoluant sur plusieurs semaines.",
    COUF, saisie=appariement(("Orgelet", "Centré par un cil"), ("Chalazion", "Nodule ferme indolent"), ("Blépharite", "Bords libres croûteux"))))

# --- couverture 2026-12 (vague 26) ---
C(Carte("paup-r2-pto1", "086-03", "signes", "Ptosis", "truefalse", 2,
    "Ptosis : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Paupière", "Fente"],
    "Ptosis",
    "Chute de la paupière supérieure : on mesure la hauteur de la fente palpébrale et le recouvrement cornéen (normalement 1 à 2 mm) ; il peut masquer l’axe visuel (amblyopie chez l’enfant). À distinguer d’un pseudo-ptosis (dermatochalasis, énophtalmie). Ptosis + mydriase : paralysie du III ; + myosis : Claude Bernard-Horner.",
    COUF, saisie=vrai_faux("V Recouvrement normal de 1 à 2 mm | Recouvrement normal de 5 mm", "V Ptosis + myosis : Horner | Ptosis + myosis : paralysie du III", "V Risque d’amblyopie chez l’enfant | Sans risque visuel chez l’enfant")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("paup-w2-pto1", "086-04", "etiologies", "Causes de ptosis", "match", 3,
    "Associer chaque mécanisme de ptosis à son exemple.",
    ["Appariement"],
    ["Paupière", "Ophtalmologie"],
    "Mécanismes",
    "Ptosis : congénital (dysgénésie du releveur), aponévrotique (sujet âgé, après chirurgie oculaire ou port de lentilles), neurogène (III, Claude Bernard-Horner), myasthénique (fluctuant), myogène (ophtalmoplégie externe progressive, dystrophie oculopharyngée), mécanique (tumeur palpébrale).",
    COUF, saisie=appariement(("Aponévrotique", "Sujet âgé"), ("Myogène", "Dystrophie oculopharyngée"), ("Mécanique", "Tumeur palpébrale"), ("Congénital", "Dysgénésie du releveur"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("paup-x2-org1", "086-08", "maladies", "Orgelet", "unique", 1,
    "Photo : nodule douloureux du bord libre centré sur un cil avec point jaune ?",
    ["Orgelet"],
    ["Paupière", "Infection"],
    "Cil",
    "Orgelet : furoncle d’un follicule ciliaire (staphylocoque doré), tuméfaction rouge douloureuse œdémateuse localisée au bord libre, avec point blanc-jaune de suppuration centré sur un cil. Chalazion : granulome inflammatoire de la glande de Meibomius, nodule indolore à distance du bord libre.",
    COUF, saisie=unique("+Orgelet", "Chalazion", "Dacryocystite", "Xanthélasma")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("paup-y2-cha1", "086-10", "prises-en-charge", "Traitement du chalazion", "order", 2,
    "Chalazion : ordonner la prise en charge.",
    ["Ordre"],
    ["Paupière", "Glande"],
    "Étapes",
    "Chalazion : soins locaux (compresses chaudes, massage, hygiène palpébrale), traitement d’une blépharite ou d’une rosacée associée ; si persistance au-delà de quelques semaines : incision-curetage ; analyse histologique d’un chalazion récidivant au même endroit (carcinome sébacé).",
    COUF, saisie=ordre("Compresses chaudes et massages", "Incision-curetage si persistance", "Histologie si récidive au même site")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("paup-z2-iii1", "086-12", "imagerie", "Paralysie du III sans atteinte pupillaire", "unique", 3,
    "Paralysie du III pupille épargnée chez un diabétique : conduite ?",
    ["Surveillance de la pupille"],
    ["Ptosis", "Pupille"],
    "Conduite",
    "Une paralysie du III sans atteinte pupillaire chez un diabétique est souvent microvasculaire, mais la surveillance reste nécessaire : la pupille peut s’atteindre secondairement. Paralysie douloureuse avec mydriase : angioscanner ou angio-IRM en urgence, puis artériographie (anévrisme de la communicante postérieure).",
    COUF, saisie=unique("+Surveillance de la pupille", "Sortie sans suivi", "Artériographie immédiate de routine", "Corticothérapie à forte dose")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("paup-a3-ect1", "086-01", "complications", "Ectropion : conséquences", "multiple", 2,
    "Ectropion : complications ?",
    ["Larmoiement", "Conjonctivite chronique", "Kératite d’exposition"],
    ["Paupière", "Éversion"],
    "Complications",
    "Ectropion (bord libre éversé, laxité palpébrale du sujet âgé, paralysie faciale) : larmoiement (point lacrymal n’étant plus au contact du globe), conjonctivite chronique (conjonctive exposée), kératite d’exposition. Traitement chirurgical.",
    COUF, saisie=multiple("+Larmoiement", "+Conjonctivite chronique", "+Kératite d’exposition", "Glaucome aigu par fermeture", "Trichiasis par frottement des cils")))
C(Carte("paup-a3-ent1", "086-02", "prises-en-charge", "Entropion : traitement d’attente", "unique", 2,
    "Entropion en attente de chirurgie : mesure temporaire ?",
    ["Adhésif tirant la paupière"],
    ["Cils", "Bascule"],
    "Attente",
    "Entropion : bord libre retourné vers le globe (laxité de la paupière inférieure chez l’âgé, cicatrices : trachome, pemphigoïde des muqueuses) ; cils frottant la cornée, irritation, kératite. Attente : pansement adhésif tirant la paupière, larmes artificielles ; traitement chirurgical.",
    COUF, saisie=unique("+Adhésif tirant la paupière", "Épilation définitive des cils", "Collyre corticoïde au long cours", "Lentille de contact rigide")))
C(Carte("paup-a3-org1", "086-06", "germes", "Orgelet : nature", "unique", 2,
    "Orgelet : de quelle infection s’agit-il ?",
    ["Furoncle du follicule d’un cil"],
    ["Paupière", "Tuméfaction"],
    "Nature",
    "Orgelet : infection aiguë staphylococcique du follicule pilosébacé d’un cil (furoncle du bord libre centré par un cil). Chalazion : granulome inflammatoire d’une glande de Meibomius, nodule ferme à distance du bord libre.",
    COUF, saisie=unique("+Furoncle du follicule d’un cil", "Granulome d’une glande de Meibomius", "Kyste sudoral de la glande de Moll", "Infection du sac lacrymal")))
C(Carte("paup-a3-cha1", "086-05", "signes", "Chalazion : évolution", "truefalse", 2,
    "Chalazion : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Paupière", "Nodule"],
    "Évolution",
    "Chalazion : nodule peu douloureux situé dans l’épaisseur de la paupière, à distance du bord libre, évoluant sur plusieurs semaines, parfois après une phase inflammatoire aiguë ; granulome par obstruction d’une glande de Meibomius ; l’orgelet est une infection staphylococcique du follicule ciliaire.",
    COUF, saisie=vrai_faux("V Siège dans l’épaisseur de la paupière | Centré par un cil du bord libre", "V Évolue sur plusieurs semaines | Guérit en 48 heures", "V Phase inflammatoire possible au début | Fièvre élevée habituelle")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("paup-d3-pseudo1", "086-03", "signes", "Pseudo-ptosis", "multiple", 3,
    "Pseudo-ptosis : causes ?",
    ["Dermatochalasis", "Énophtalmie", "Rétraction palpébrale controlatérale"],
    ["Paupière", "Ptosis"],
    "Causes",
    "Ptosis : paupière supérieure abaissée recouvrant la cornée de plus de 2 mm en regard primaire, pouvant masquer l’axe visuel ; on mesure la hauteur de la fente palpébrale ; il faut le distinguer d’un pseudo-ptosis : dermatochalasis, énophtalmie, microphtalmie, rétraction palpébrale controlatérale ; causes de ptosis : III, Claude Bernard-Horner, myasthénie, sénile.",
    COUF, saisie=multiple("+Dermatochalasis", "+Énophtalmie", "+Rétraction palpébrale controlatérale", "Paralysie du III", "Myasthénie")))
C(Carte("paup-d3-chal1", "086-08", "maladies", "Chalazion", "unique", 2,
    "Chalazion : nature ?",
    ["Granulome inflammatoire meibomien"],
    ["Paupière", "Nodule"],
    "Nature",
    "Orgelet : furoncle d’un follicule ciliaire (staphylocoque doré), nodule douloureux du bord libre avec point blanc-jaune de suppuration centré sur un cil, œdème palpébral de voisinage possible ; chalazion : granulome inflammatoire de la glande de Meibomius, nodule profond, peu douloureux, chronique.",
    COUF, saisie=unique("+Granulome inflammatoire meibomien", "Furoncle d’un follicule ciliaire", "Carcinome basocellulaire", "Kyste sébacé infecté de la paupière inférieure")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("paup-e3-pto1", "086-04", "etiologies", "Ptosis : urgence", "unique", 3,
    "Ptosis avec mydriase et diplopie douloureuse : cause à éliminer ?",
    ["Anévrisme de la communicante postérieure"],
    ["Paupière", "Urgence"],
    "Cause",
    "Étiologies du ptosis : aponévrotique (sujet âgé, lentilles : le plus fréquent), myogène (myasthénie : fluctuant, diplopie ; myopathies), neurogène (paralysie du III avec mydriase : anévrisme de la communicante postérieure, urgence ; syndrome de Claude Bernard-Horner avec myosis : dissection carotidienne), congénital, mécanique (tumeur palpébrale).",
    CEN, saisie=unique("+Anévrisme de la communicante postérieure", "Désinsertion aponévrotique liée aux lentilles", "Myasthénie oculaire", "Ptosis congénital")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("paup-f3-chal1", "086-06", "maladies", "Chalazion : différence", "unique", 2,
    "Nodule palpébral indolore, chronique, à distance du bord libre : diagnostic ?",
    ["Chalazion"],
    ["Paupière", "Nodule"],
    "Diagnostic",
    "Orgelet : furoncle du follicule d’un cil (S. aureus), tuméfaction rouge douloureuse du bord libre centrée par un cil, évolution vers une pustule ; chalazion : granulome inflammatoire d’une glande de Meibomius, nodule ferme, peu ou pas douloureux, au sein du tarse, chronique ; traitement : soins de paupières, chaleur, corticoïdes locaux ou incision si persistance.",
    COUF, saisie=unique("+Chalazion", "Orgelet", "Blépharite ciliaire", "Dacryocystite")))
C(Carte("paup-f3-ect1", "086-01", "prises-en-charge", "Ectropion : traitement", "unique", 2,
    "Ectropion sénile symptomatique : traitement ?",
    ["Chirurgie palpébrale"],
    ["Paupière", "Âge"],
    "Traitement",
    "Ectropion (éversion du bord libre de la paupière inférieure) : sénile (laxité), cicatriciel, paralytique (paralysie faciale) ; complications : larmoiement, conjonctivite chronique, kératite d’exposition ; traitement : lubrifiants, protection cornéenne, puis chirurgie palpébrale (retente de la paupière) ; paralysie faciale : protection de la cornée.",
    CEN, saisie=unique("+Chirurgie palpébrale", "Collyre antibiotique au long cours", "Lentilles de contact rigides", "Corticothérapie générale")))
C(Carte("paup-f3-ent1", "086-02", "signes", "Entropion : distinction", "unique", 2,
    "Cils déviés vers la cornée sur un bord palpébral normalement positionné ?",
    ["Trichiasis"],
    ["Paupière", "Cils"],
    "Diagnostic",
    "Entropion : bascule du bord libre de la paupière vers le globe (sénile par laxité, cicatriciel : trachome, brûlures), frottement des cils sur la cornée : kératite, ulcère, larmoiement, irritation ; trichiasis : cils déviés sur un bord libre en position normale ; traitement : chirurgie, adhésif temporaire, lubrifiants.",
    CEN, saisie=unique("+Trichiasis", "Entropion", "Ectropion", "Ptosis aponévrotique")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("paup-g3-ch1", "086-05", "prises-en-charge", "Chalazion : traitement", "unique", 2,
    "Chalazion récent : traitement de première intention ?",
    ["Compresses chaudes et massages"],
    ["Paupière", "Traitement"],
    "Traitement",
    "Chalazion : lipogranulome de la glande de Meibomius ; traitement initial : soins de paupière (compresses chaudes, massages), pommade antibiotique-corticoïde courte selon le cas ; persistance > 1 mois : incision-curetage chirurgical ; récidive au même endroit : biopsie (carcinome sébacé).",
    COUF, saisie=unique("+Compresses chaudes et massages", "Exérèse chirurgicale immédiate", "Antibiothérapie générale prolongée", "Radiothérapie palpébrale")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("paup-i3-org1", "086-08", "maladies", "Orgelet ou chalazion", "match", 2,
    "Associer chaque lésion palpébrale à sa description",
    ["Appariement"],
    ["Paupière", "Œil"],
    "Orgelet",
    "Orgelet : furoncle d’un follicule ciliaire à staphylocoque doré : nodule douloureux du bord libre avec point blanc-jaune de suppuration centré sur un cil, œdème palpébral de voisinage possible ; chalazion : granulome inflammatoire d’une glande de Meibomius, nodule indolore à distance du bord libre, chronique.",
    COUF, saisie=appariement(("Orgelet", "Nodule douloureux centré sur un cil"), ("Chalazion", "Nodule indolore à distance du bord libre"), ("Germe de l’orgelet", "Staphylocoque doré"))))

# --- couverture 2026-12 (vague 42) ---
C(Carte("paup-j3-pto1", "086-04", "etiologies", "Ptosis : causes", "match", 3,
    "Associer chaque ptosis à sa cause",
    ["Appariement"],
    ["Paupière", "Œil"],
    "Ptosis",
    "Ptosis : aponévrotique du sujet âgé (le plus fréquent, aussi après chirurgie oculaire), myogène (myasthénie fluctuante, ophtalmoplégie externe progressive), neurogène (paralysie du III : anévrisme de la communicante postérieure avec mydriase ; syndrome de Claude Bernard-Horner avec myosis : dissection carotidienne), pseudoptosis (énophtalmie, dermatochalasis).",
    CEN, saisie=appariement(("Ptosis avec mydriase et céphalée brutale", "Anévrisme de la communicante postérieure"), ("Ptosis avec myosis et cervicalgie", "Dissection carotidienne"), ("Ptosis fluctuant le soir", "Myasthénie"), ("Ptosis du sujet âgé après chirurgie de cataracte", "Désinsertion aponévrotique"))))
C(Carte("paup-j3-chal1", "086-07", "signes", "Chalazion", "truefalse", 1,
    "Reconnaître un chalazion : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Paupière", "Nodule"],
    "Chalazion",
    "Chalazion : nodule arrondi de quelques millimètres, saillant sous la peau de la paupière, indolore à distance de la phase inflammatoire (glande de Meibomius) ; pas de pustule centrée par un cil (différence avec l’orgelet) ; chaleur, massage, soins des paupières, incision si persistance.",
    COUF, saisie=vrai_faux("V Nodule sous la peau de la paupière | Vésicule à la base des cils", "V Pas de pustule centrée par un cil | Pustule centrée par un cil", "F Glande lacrymale en cause | Glande de Meibomius en cause")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("paup-l3-org1", "086-06", "signes", "Orgelet vs chalazion", "truefalse", 2,
    "Orgelet : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Paupière", "Cil"],
    "Orgelet",
    "L’orgelet est une infection aiguë staphylococcique du follicule pilosébacé d’un cil (furoncle du bord libre) : tuméfaction rouge douloureuse du bord libre centrée par un cil, évoluant vers une pustule qui se vide en quelques jours ; il se distingue du chalazion (granulome inflammatoire d’une glande de Meibomius : nodule ferme peu douloureux à distance du bord libre).",
    COUF, saisie=vrai_faux("V Centré par un cil | Centré par une glande de Meibomius", "V Infection staphylococcique | Infection herpétique", "F Nodule ferme indolore à distance du bord libre | Tuméfaction douloureuse du bord libre")))
C(Carte("paup-l3-iii1", "086-12", "signes", "Paralysie du III douloureuse", "truefalse", 2,
    "Ptosis douloureux et paralysie du III : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Paupière", "Pupille"],
    "Anévrisme",
    "Un ptosis douloureux avec mydriase aréactive traduit une paralysie du III : une paralysie du III douloureuse avec atteinte pupillaire doit faire suspecter un anévrisme de l’artère communicante postérieure menaçant de se rompre : imagerie vasculaire cérébrale en urgence (angioscanner ou angio-IRM, puis artériographie), traitement endovasculaire ou chirurgical ; sans atteinte pupillaire (diabète) la pupille peut s’atteindre secondairement, mais la surveillance reste nécessaire.",
    CEN, saisie=vrai_faux("V Anévrisme de la communicante postérieure | Anévrisme de la communicante antérieure", "V Mydriase aréactive | Myosis serré", "F Imagerie vasculaire différée | Imagerie vasculaire en urgence")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("paup-m3-ect1", "086-01", "maladies", "Ectropion", "truefalse", 2,
    "Ectropion : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Paupière", "Larmes"],
    "Ectropion",
    "L’ectropion est une éversion du bord libre de la paupière, surtout inférieure, de causes séniles (laxité palpébrale du sujet âgé), cicatricielles ou paralytiques (paralysie faciale) ; complications : larmoiement (point lacrymal n’étant plus au contact du globe), conjonctive palpébrale exposée → conjonctivite chronique, kératite d’exposition ; l’entropion est la bascule du bord libre vers le globe avec cils frottant la cornée (trichiasis).",
    COUF, saisie=vrai_faux("V Éversion du bord libre | Bascule du bord libre vers le globe", "V Larmoiement par point lacrymal éversé | Sécheresse par excès de larmes", "F Cils frottant la cornée | Conjonctive exposée")))
C(Carte("paup-m3-ent1", "086-02", "complications", "Entropion", "truefalse", 2,
    "Entropion : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Paupière", "Cornée"],
    "Entropion",
    "L’entropion est une bascule du bord libre de la paupière vers le globe : cils frottant la cornée provoquant irritation, kératite, ulcère cornéen pouvant se surinfecter ; causes : sénile, cicatricielle (trachome, pemphigoïde des muqueuses), spastique ; à distinguer du trichiasis (cils déviés sur un bord libre en position normale) ; traitement chirurgical, en attendant pansement adhésif tirant la paupière.",
    COUF, saisie=vrai_faux("V Bord libre retourné vers le globe | Bord libre éversé", "V Ulcère cornéen possible | Larmoiement par éversion du point lacrymal", "F Trichiasis : bord libre basculé | Trichiasis : bord libre en position normale")))
C(Carte("paup-m3-cha1", "086-05", "maladies", "Chalazion", "truefalse", 2,
    "Nodule palpébral à distance du bord libre : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Paupière", "Nodule"],
    "Chalazion",
    "Chalazion : granulome inflammatoire d’une glande de Meibomius (glande sébacée du tarse), nodule peu douloureux situé dans l’épaisseur de la paupière, à distance du bord libre ; traitement : soins de paupières chauds, pommade antibiotique-corticoïde courte selon le cas ; incision-curetage chirurgical si persistance > 1 mois ; l’orgelet est une infection staphylococcique du follicule ciliaire.",
    COUF, saisie=vrai_faux("V Glande de Meibomius | Follicule d’un cil", "V À distance du bord libre | Centré par un cil", "F Incision en urgence dès le 1er jour | Incision si persistance > 1 mois")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("paup-o3-iii1", "086-12", "signes", "Paralysie du III douloureuse", "truefalse", 2,
    "Ptosis douloureux avec mydriase : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Paupière", "Pupille"],
    "III",
    "La paralysie complète du III associe ptosis, œil en abduction et abaissé, diplopie, mydriase aréflexique ; une paralysie du III douloureuse avec atteinte pupillaire doit faire suspecter un anévrisme de l’artère communicante postérieure menaçant de rompre : angio-scanner ou angio-IRM en urgence puis artériographie, traitement endovasculaire ; une paralysie du III sans atteinte pupillaire chez un diabétique évoque une cause microvasculaire, mais la surveillance reste nécessaire car la pupille peut s’atteindre secondairement.",
    CEN, saisie=vrai_faux("V Anévrisme de la communicante postérieure | Anévrisme de la communicante antérieure", "V Angio-scanner en urgence | IRM programmée à 3 mois", "F Mydriase évoque une cause microvasculaire | Pupille épargnée évoque une cause microvasculaire")))
C(Carte("paup-o3-cha2", "086-05", "maladies", "Chalazion ou orgelet", "match", 2,
    "Associer chaque lésion palpébrale à ses caractéristiques",
    ["Appariement"],
    ["Paupière", "Nodule"],
    "Chalazion",
    "Chalazion : inflammation granulomateuse d’une glande sébacée du tarse (glande de Meibomius), nodule peu douloureux situé dans l’épaisseur de la paupière, à distance du bord libre ; soins de paupières chauds, massages, pommade antibiotique-corticoïde courte selon le cas, incision si persistance ; récidive au même endroit chez l’adulte : biopsie (carcinome sébacé) ; l’orgelet est une infection staphylococcique du follicule ciliaire, douloureuse, centrée par un cil.",
    COUF, saisie=appariement(("Nodule du tarse peu douloureux", "Chalazion"), ("Pustule douloureuse centrée par un cil", "Orgelet"), ("Récidive au même endroit chez l’adulte", "Biopsie"), ("Traitement initial du chalazion", "Chaleur et massages"))))

# --- couverture 2026-12 (vague 52) ---
C(Carte("paup-t3-emb1", "086-12", "prises-en-charge", "Anévrisme et III : traitement", "unique", 2,
    "Paralysie du III par anévrisme intracrânien : traitement de première intention ?",
    ["Embolisation endovasculaire"],
    ["Œil", "Anévrisme"],
    "Traitement",
    "Une paralysie du III douloureuse avec atteinte pupillaire doit faire suspecter un anévrisme de la communicante postérieure : angioscanner ou angio-IRM en urgence puis artériographie ; traitement endovasculaire (embolisation) le plus souvent ; si la pupille est épargnée, la surveillance reste nécessaire car la pupille peut s’atteindre secondairement.",
    CEN, saisie=unique("+Embolisation endovasculaire", "Clip chirurgical systématique", "Corticothérapie à forte dose", "Antiagrégant plaquettaire")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("paup-u3-lac1", "086-13", "signes", "Imperforation lacrymale : signes", "multiple", 2,
    "Imperforation du canal lacrymonasal du nourrisson : signes ?",
    ["Larmoiement chronique", "Reflux à la pression du sac", "Sécrétions sans rougeur oculaire"],
    ["Larme", "Nourrisson"],
    "Signes",
    "Imperforation des voies lacrymales du nourrisson : larmoiement clair et sécrétions dès les premières semaines, souvent unilatéral, œil blanc, reflux de mucopus à la pression du sac lacrymal ; massage du sac ; guérison spontanée fréquente ; sondage si persistance (vers 12 mois) ; dacryocystite aiguë : complication.",
    COUF, saisie=multiple("+Larmoiement chronique", "+Reflux à la pression du sac", "+Sécrétions sans rougeur oculaire", "Photophobie intense", "Buphtalmie")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-086-01", "086-11", "maladies", "Paupières", "unique", 4,
    "Orgelet : quelle glande est infectée ?",
    ["Zeis, au bord du cil"],
    ["Staphylocoque", "Furoncle du cil"],
    "Anatomie",
    "Orgelet : follicule pilosébacé du cil ; chalazion : Meibomius.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Zeis, au bord du cil", "Lacrymale principale", "Meibomius, dans le tarse", "Sudorale frontale")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-086-02", "086-11", "prises-en-charge", "Orgelet", "unique", 6,
    "Orgelet de la paupière : quelle pommade prescrire ?",
    ["Antibiotique"],
    ["Staphylocoque doré", "Huit jours"],
    "Prise en charge",
    "Acide fusidique ou tétracycline locale.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Antibiotique", "Corticoïde", "Antivirale", "Anesthésique")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-086-03", "086-11", "prises-en-charge", "Orgelet", "unique", 6,
    "Orgelet : quel équipement ne plus mettre jusqu’à guérison ?",
    ["Lentilles de contact"],
    ["Jusqu’à guérison", "Pas de maquillage"],
    "Prise en charge",
    "Se laver les mains avant tout soin.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Lentilles de contact", "Lunettes de vue", "Compresse tiède", "Sérum physiologique")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-086-04", "086-02", "signes", "Paupières", "unique", 7,
    "Entropion : dans quel sens se retourne le bord de la paupière ?",
    ["Vers l’intérieur"],
    ["Cils contre la cornée", "Paupière inférieure"],
    "Sémiologie",
    "Ectropion : sens inverse.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Vers l’intérieur", "Vers l’extérieur", "Vers le haut", "Vers l’orbite osseuse")))
C(Carte("v70-086-05", "086-03", "signes", "Ptosis", "unique", 7,
    "Ptosis congénital : quel risque chez le nourrisson ?",
    ["Amblyopie"],
    ["Axe visuel couvert", "Chirurgie précoce"],
    "Sémiologie",
    "Suivi ophtalmologique rapproché.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Amblyopie", "Cataracte", "Conjonctivite", "Strabisme définitif")))
C(Carte("v70-086-06", "086-03", "maladies", "Ptosis", "unique", 7,
    "Mobilité de la paupière supérieure : quelle amplitude mesure le muscle releveur ?",
    ["≈ 15 mm"],
    ["Du regard bas au regard haut", "Choix de l’opération"],
    "Repère",
    "Faible si < 5 mm.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+≈ 15 mm", "≈ 2 mm", "≈ 30 mm", "≈ 50 mm")))
C(Carte("v70-086-07", "086-11", "signes", "Paupières", "unique", 7,
    "Orgelet ou chalazion : quel signe désigne l’orgelet ?",
    ["Douleur centrée sur un cil"],
    ["Point blanc", "Staphylocoque"],
    "Sémiologie",
    "Chalazion : glande de Meibomius.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Douleur centrée sur un cil", "Nodule indolore du tarse", "Durée de deux mois", "Peau normale")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-086-08", "086-10", "medicaments", "Chalazion", "unique", 7,
    "Chalazion : quel traitement initial ?",
    ["Chaleur et massages"],
    ["Dix minutes par jour", "Corticoïde local"],
    "Repère",
    "Récidivant âgé : biopsie.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Chaleur et massages", "Aciclovir", "Glace et repos", "Antibiotique oral")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-086-09", "086-13", "signes", "Voies lacrymales", "unique", 7,
    "Imperforation lacrymonasale : à quel âge discuter un sondage ?",
    ["6 à 12 mois"],
    ["Résolution spontanée ≈ 90 %", "Massages, lavage"],
    "Repère",
    "Puis intubation si échec.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+6 à 12 mois", "À la naissance", "6 ans", "15 ans")))
C(Carte("v71-086-01", "086-07", "maladies", "Bille de la paupière", "unique", 3,
    "Quelle boule indolore de la paupière dure des semaines ?",
    ["Chalazion"],
    ["Glande de Meibomius", "Loin du bord libre"],
    "Lésion",
    "L’orgelet est un furoncle du cil, au bord libre, douloureux.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Chalazion", "Orgelet", "Xanthélasma", "Dacryocystite")))
C(Carte("v71-086-02", "086-06", "maladies", "Bord de paupière", "unique", 2,
    "Quelle maladie est un furoncle de la racine d’un cil ?",
    ["Orgelet"],
    ["Point jaune", "Douleur vive"],
    "Maladie",
    "Des compresses chaudes suffisent presque toujours.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Orgelet", "Chalazion", "Dacryocystite", "Xanthélasma")))
C(Carte("v71-086-03", "086-06", "germes", "Germe des cils", "unique", 3,
    "Infection aiguë d’un cil : quel germe trouve-t-on presque toujours ?",
    ["Staphylococcus aureus"],
    ["Même germe que le furoncle", "Portage nasal"],
    "Germe",
    "Se laver les mains limite les récidives.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Staphylococcus aureus", "Streptococcus pneumoniae", "Haemophilus influenzae", "Pseudomonas aeruginosa")))
C(Carte("v71-086-04", "086-06", "maladies", "Boule froide", "unique", 3,
    "Quelle boule palpébrale résulte d’une glande de Meibomius bouchée ?",
    ["Chalazion"],
    ["Ni rougeur ni pus", "Plusieurs semaines"],
    "Lésion",
    "Récidivant après 60 ans, il faut le biopsier.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Chalazion", "Orgelet", "Xanthélasma", "Papillome")))
C(Carte("v71-086-05", "086-05", "maladies", "Une glande bouchée", "unique", 2,
    "Granulome d’une glande de Meibomius obstruée : quel nom ?",
    ["Chalazion"],
    ["Indolore", "Pas de germe"],
    "Nom",
    "L’orgelet, lui, est infectieux et douloureux.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Chalazion", "Orgelet du bord ciliaire", "Dacryocystite", "Blépharite")))
C(Carte("v71-086-06", "086-05", "prises-en-charge", "Paupière et patience", "unique", 2,
    "Glande de Meibomius obstruée depuis une semaine, non infectée : que conseiller ?",
    ["Compresses chaudes et massages"],
    ["Dix minutes matin et soir", "Pommade corticoïde parfois"],
    "Conseil",
    "La chirurgie s’adresse aux formes qui durent.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Compresses chaudes et massages", "Incision au bloc le jour même", "Antibiotique par voie orale", "Collyre antiviral")))
C(Carte("v71-086-07", "086-02", "mecanismes", "Pourquoi la cornée s’ulcère", "unique", 2,
    "Trichiasis et ulcère de cornée : quel mécanisme ?",
    ["Frottement des cils"],
    ["Larmoiement, corps étranger", "Kératite en bas"],
    "Mécanisme",
    "Les épiler soulage mais ils repoussent.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Frottement des cils", "Carence en vitamine A", "Hypertonie oculaire", "Exposition au soleil")))
C(Carte("v71-086-08", "086-02", "mecanismes", "Paupière qui pend", "unique", 2,
    "Ectropion sénile : quel mécanisme principal ?",
    ["Laxité palpébrale"],
    ["Œil qui pleure", "Test de pincement"],
    "Mécanisme",
    "La chirurgie retend la paupière.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Laxité palpébrale", "Rétraction cicatricielle", "Paralysie du III", "Inflammation du tarse")))
C(Carte("v71-086-09", "086-02", "maladies", "Cécité cornéenne en Afrique", "unique", 3,
    "Trachome évolué : quelle déviation finit par abîmer la cornée ?",
    ["Trichiasis"],
    ["Cils tournés vers l’œil", "Chlamydia trachomatis"],
    "Déviation",
    "C’est la première cause infectieuse de cécité.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Trichiasis", "Distichiasis congénital", "Madarose", "Blépharochalasis")))
C(Carte("v71-086-10", "086-02", "signes", "Bord cicatriciel du trachome", "unique", 2,
    "Trachome cicatriciel : dans quel sens tourne le bord de la paupière ?",
    ["Vers l’intérieur"],
    ["Entropion", "Cils contre l’œil"],
    "Sens",
    "C’est un entropion cicatriciel.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Vers l’intérieur", "Vers la tempe", "Vers l’avant et le bas", "Vers le nez")))
C(Carte("v71-086-11", "086-11", "prises-en-charge", "Laisser faire", "unique", 1,
    "Infection d’un follicule ciliaire : quelle prise en charge suffit d’ordinaire ?",
    ["Soins locaux chauds et antiseptiques"],
    ["Compresses plusieurs fois par jour", "Guérison en une semaine"],
    "Conduite",
    "La guérison survient en une semaine environ.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Soins locaux chauds et antiseptiques", "Antibiotique oral pendant dix jours", "Incision au bloc", "Corticoïde injecté")))
C(Carte("v71-086-12", "086-11", "complications", "Les doigts à distance", "unique", 1,
    "Furoncle de la paupière : pourquoi laisser l’évacuation se faire seule ?",
    ["Risque de diffusion"],
    ["Cellulite orbitaire", "Veines de la face"],
    "Motif",
    "Les veines de la face mènent au sinus caverneux.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Risque de diffusion", "Risque d’allergie au contenu", "Risque de cataracte", "Risque de ptosis congénital")))
C(Carte("v71-086-13", "086-11", "mecanismes", "Annexée au poil", "unique", 3,
    "Staphylocoque dans une glande annexée au poil palpébral : laquelle ?",
    ["Zeis, au bord du cil"],
    ["Sébacée", "Orgelet externe"],
    "Glande",
    "Meibomius, elle, donne le chalazion.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Zeis, au bord du cil", "Meibomius, dans l’épaisseur du tarse", "Lacrymale principale", "Krause, dans le cul-de-sac")))
C(Carte("v71-086-14", "086-11", "medicaments", "Contre un staphylocoque", "unique", 1,
    "Quel type de topique ophtalmique vise le germe d’un orgelet ?",
    ["Antibiotique"],
    ["Acide fusidique", "Quelques jours"],
    "Type",
    "L’acide fusidique en est un exemple.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Antibiotique", "Corticoïde seul", "Antiviral", "Antihistaminique local")))
C(Carte("v71-086-15", "086-11", "prises-en-charge", "À laisser dans son étui", "unique", 1,
    "Paupière infectée : quel dispositif porté sur l’œil suspendre ?",
    ["Lentilles de contact"],
    ["Kératite à craindre", "Étui à changer"],
    "Dispositif",
    "Leur étui se change aussi après l’infection.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Lentilles de contact", "Verres progressifs", "Lunettes de soleil", "Masque de nuit")))
C(Carte("v71-086-16", "086-11", "signes", "Au ras de la paupière", "unique", 2,
    "Le chalazion siège dans le tarse sans faire mal : qu’a de différent l’orgelet ?",
    ["Douleur centrée sur un cil"],
    ["Début en quelques heures", "Point jaune"],
    "Trait",
    "Le début se fait en quelques heures.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Douleur centrée sur un cil", "Baisse nette de l’acuité visuelle", "Nodule dur et ancien", "Œil sec")))
C(Carte("v71-086-17", "086-04", "signes", "Le test du froid", "unique", 2,
    "Paupière tombante qui remonte après un glaçon : quelle maladie ?",
    ["Myasthénie"],
    ["Fatigabilité", "Anticorps anti-RACh"],
    "Maladie",
    "Des anticorps anti-RACh la confirment.",
    ("Collège des enseignants de neurologie · Paralysies oculomotrices et ptosis", "https://www.cen-neurologie.fr"), saisie=unique("+Myasthénie", "Syndrome de Claude Bernard-Horner", "Botulisme", "Sénescence du releveur")))
C(Carte("v71-086-18", "086-04", "complications", "Une pupille qui alerte", "unique", 2,
    "Paralysie du III avec pupille dilatée : quelle lésion artérielle chercher en urgence ?",
    ["Anévrisme de la communicante postérieure"],
    ["Compression du nerf", "Angioscanner"],
    "Lésion",
    "Sa rupture donne une hémorragie méningée.",
    ("Collège des enseignants de neurologie · Paralysies oculomotrices et ptosis", "https://www.cen-neurologie.fr"), saisie=unique("+Anévrisme de la communicante postérieure", "Sténose de la carotide externe droite", "Dissection vertébrale", "Athérome sylvien")))
C(Carte("v71-086-19", "086-06", "etiologies", "Un cil infecté", "unique", 2,
    "Bouton aigu et douloureux du bord palpébral : de quelle infection s’agit-il ?",
    ["Furoncle du follicule d’un cil"],
    ["Staphylocoque doré", "Aigu, douloureux"],
    "Infection",
    "Le chalazion, lui, est une inflammation d’une glande de Meibomius.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Furoncle du follicule d’un cil", "Mycose de la glande lacrymale", "Herpès de la conjonctive", "Verrue du canthus")))
C(Carte("v71-086-20", "086-06", "signes", "Le petit abcès du cil", "unique", 1,
    "Orgelet : comment évolue-t-il spontanément ?",
    ["Pustule vidée en quelques jours"],
    ["Compresses chaudes", "Ne pas presser"],
    "Évolution",
    "Des compresses chaudes suffisent le plus souvent.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Pustule vidée en quelques jours", "Nodule indolore pendant des mois", "Extension constante à l’orbite", "Cicatrice du bord palpébral")))
C(Carte("v71-086-21", "086-02", "prises-en-charge", "Éloigner les cils", "unique", 2,
    "Entropion : quel moyen mécanique soulage la cornée avant l’opération ?",
    ["Adhésif tirant la paupière"],
    ["Traction vers la joue", "Larmes artificielles en plus"],
    "Moyen",
    "La chirurgie reste le seul traitement durable.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Adhésif tirant la paupière", "Collyre corticoïde quotidien", "Occlusion de l’œil le jour", "Épilation de tous les cils")))
C(Carte("v71-086-22", "086-12", "imagerie", "Une paupière tombe, la pupille s’élargit", "unique", 2,
    "Paralysie du III avec pupille dilatée : quelle imagerie sans attendre ?",
    ["Angioscanner ou angio-IRM cérébrale"],
    ["Anévrisme de la communicante postérieure", "Risque de rupture"],
    "Imagerie",
    "La pupille dilatée signe une compression.",
    ("Collège des enseignants de neurologie · Paralysies oculomotrices et ptosis", "https://www.cen-neurologie.fr"), saisie=unique("+Angioscanner ou angio-IRM cérébrale", "Radiographie des sinus", "Écho-Doppler temporal", "Scintigraphie de perfusion")))
C(Carte("v71-086-23", "086-12", "etiologies", "Le petit vaisseau du nerf", "unique", 2,
    "Ptosis douloureux du diabétique avec pupille normale : quel mécanisme probable ?",
    ["Microangiopathie"],
    ["Régression en trois mois", "Équilibre glycémique"],
    "Mécanisme",
    "Le centre du nerf souffre, ses fibres pupillaires superficielles sont épargnées.",
    ("Collège des enseignants de neurologie · Paralysies oculomotrices et ptosis", "https://www.cen-neurologie.fr"), saisie=unique("+Microangiopathie", "Compression anévrismale", "Démyélinisation", "Traumatisme orbitaire")))
C(Carte("v71-086-24", "086-12", "medicaments", "Des spires de platine", "unique", 2,
    "Anévrisme cérébral responsable d’un ptosis douloureux : quel traitement en premier ?",
    ["Embolisation endovasculaire"],
    ["Voie artérielle fémorale ou radiale", "Clip en alternative"],
    "Traitement",
    "La chirurgie par clip reste une alternative.",
    ("Collège des enseignants de neurologie · Paralysies oculomotrices et ptosis", "https://www.cen-neurologie.fr"), saisie=unique("+Embolisation endovasculaire", "Corticothérapie orale", "Radiothérapie stéréotaxique", "Anticoagulation prolongée")))
C(Carte("v71-086-25", "086-12", "prises-en-charge", "Revenir demain, puis encore", "unique", 3,
    "Ptosis récent du diabétique, réflexe photomoteur normal : que contrôler les jours suivants ?",
    ["Surveillance de la pupille"],
    ["Une dilatation secondaire ferait craindre un anévrisme", "Première semaine"],
    "Contrôle",
    "Une dilatation secondaire impose l’imagerie en urgence.",
    ("Collège des enseignants de neurologie · Paralysies oculomotrices et ptosis", "https://www.cen-neurologie.fr"), saisie=unique("+Surveillance de la pupille", "Mesure quotidienne du champ visuel", "Audiogramme hebdomadaire", "Dosage des ACAT chaque jour")))
C(Carte("v71-086-26", "086-01", "signes", "La paupière se retourne", "unique", 1,
    "Paupière inférieure qui bâille du vieillard : quelle malposition ?",
    ["Ectropion"],
    ["Larmoiement", "Conjonctive exposée"],
    "Malposition",
    "Le point lacrymal ne recueille plus les larmes.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Ectropion", "Entropion", "Ptosis", "Trichiasis")))
C(Carte("v71-086-27", "086-01", "etiologies", "Le nerf de l’orbiculaire", "unique", 2,
    "Orbiculaire sans tonus : quelle maladie neurologique fait tomber la paupière inférieure ?",
    ["Paralysie faciale"],
    ["Signe de Charles Bell", "Kératite d’exposition"],
    "Maladie",
    "La cornée doit être protégée dès le premier jour.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Paralysie faciale", "Paralysie du III", "Myasthénie", "Syndrome de Claude Bernard-Horner")))
C(Carte("v71-086-28", "086-01", "prises-en-charge", "Au-delà des larmes artificielles", "unique", 1,
    "Relâchement sénile de la paupière inférieure : quel traitement durable ?",
    ["Chirurgie palpébrale"],
    ["Retend le bord libre", "Anesthésie locale"],
    "Traitement",
    "Les gels protègent la cornée en attendant.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Chirurgie palpébrale", "Collyre antibiotique au long cours", "Toxine botulique", "Port de lunettes teintées")))
C(Carte("v71-086-29", "086-03", "signes", "Le rideau trop bas", "unique", 2,
    "Paupière supérieure et limbe : à partir de quel recouvrement parle-t-on de ptosis ?",
    ["Plus de 2 mm"],
    ["Regard droit devant", "Mesuré au réglet"],
    "Recouvrement",
    "La paupière normale couvre 1 à 2 mm du limbe supérieur.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Plus de 2 mm", "Plus de 0,5 mm", "Plus de 5 mm", "Plus de 8 mm")))
C(Carte("v71-086-30", "086-03", "signes", "La course de la paupière", "unique", 2,
    "Regard en bas puis en haut : de combien monte une paupière supérieure normale ?",
    ["≈ 15 mm"],
    ["Sourcil bloqué par le pouce", "Muscle releveur évalué"],
    "Amplitude",
    "Une course très réduite oriente vers une chirurgie de suspension au front.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+≈ 15 mm", "≈ 2 mm", "≈ 5 mm", "≈ 40 mm")))
C(Carte("v71-086-31", "086-07", "signes", "La paupière retournée", "unique", 2,
    "Photographie d’un chalazion vu par l’intérieur : que montre-t-elle ?",
    ["Aspect rougeâtre à la face conjonctivale"],
    ["À distance du bord libre", "Nodule"],
    "Image",
    "La peau en regard est peu inflammatoire.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Aspect rougeâtre à la face conjonctivale", "Pus au ras des cils", "Croûtes jaunes du bord", "Vésicules groupées")))
C(Carte("v71-086-32", "086-07", "signes", "Le bon geste pour le voir", "unique", 2,
    "Chalazion chronique discret : comment le rendre visible ?",
    ["Par l’éversion palpébrale"],
    ["Coton-tige", "Regard vers le bas"],
    "Geste",
    "On palpe aussi un nodule ferme dans le tarse.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Par l’éversion palpébrale", "Par la dilatation pupillaire", "Par la mesure de la pression", "Par un test de Schirmer")))
C(Carte("v71-086-33", "086-07", "signes", "Pas un orgelet", "unique", 1,
    "Reconnaître un chalazion : quel signe de l’orgelet lui manque ?",
    ["La pustule centrée par un cil"],
    ["Bord libre", "Staphylocoque"],
    "Signe absent",
    "Le chalazion vient d’une glande de Meibomius bouchée.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+La pustule centrée par un cil", "Le nodule sous la peau", "Le gonflement local", "Le siège palpébral")))
C(Carte("v71-086-34", "086-09", "signes", "Un chalazion qui revient", "unique", 4,
    "Bord de paupière : quel signe d’alerte fait craindre une tumeur maligne ?",
    ["Une perte de cils"],
    ["Nodule perlé", "Biopsie"],
    "Signe",
    "Le basocellulaire est le plus fréquent, en paupière inférieure.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 86 Pathologie des paupières", "https://www.sfo-online.fr"), saisie=unique("+Une perte de cils", "Une rougeur au réveil", "Un clignement rapide", "Une paupière grasse")))
