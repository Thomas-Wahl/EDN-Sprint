"""Item 114 · Exanthème et érythrodermie de l’adulte et de l’enfant."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEDEF = ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org")
PILLY = ("CMIT · E. Pilly, ECN Pilly, exanthèmes infectieux", "https://www.infectiologie.com")
AHA = ("McCrindle BW et al. Diagnosis, treatment, and long-term management of Kawasaki disease. Circulation 2017;135:e927-99", "https://doi.org/10.1161/CIR.0000000000000484")
SPF = ("Santé publique France · Rougeole, données de surveillance et conduite à tenir", "https://www.santepubliquefrance.fr")

LOT = Lot(items=[114], theme={114: "derm"}, icone={114: "skin"}, etiquette={114: "Exanthème et érythrodermie"})
C = LOT.cartes.append

C(Carte("erd-exantheme-def", "114-01", "signes", "Définition d’un exanthème", "single", 1,
    "Définition d’un exanthème ?",
    ["Érythème diffus d’apparition brutale et transitoire"],
    ["Énanthème", "Souvent fébrile"],
    "Exanthème",
    "Un exanthème est une éruption érythémateuse diffuse, d’apparition brutale, transitoire, souvent fébrile, isolée ou associée à un énanthème (atteinte des muqueuses). Il est le plus souvent d’origine infectieuse (virale) ou médicamenteuse. On le décrit selon trois types sémiologiques : morbilliforme, roséoliforme, scarlatiniforme.",
    CEDEF, saisie=unique("+Érythème diffus d’apparition brutale et transitoire", "Érythème chronique de plus de 6 mois", "Éruption vésiculeuse localisée", "Érythème touchant plus de 90 % de la surface corporelle depuis des semaines")))
C(Carte("erd-erythrodermie-def", "114-02", "signes", "Définition d’une érythrodermie", "multi", 1,
    "Caractéristiques d’une érythrodermie ?",
    ["Érythème généralisé (> 90 % de la surface), inflammatoire, desquamatif, prurigineux, durable"],
    ["Plusieurs semaines", "Urgence"],
    "Érythrodermie",
    "L’érythrodermie est un érythème généralisé touchant plus de 90 % de la surface corporelle, inflammatoire, souvent prurigineux et squameux (desquamation fine ou en lambeaux), évoluant depuis au moins quelques jours à semaines, avec atteinte fréquente des phanères (chute des cheveux, des ongles) et œdème du visage. Ce n’est pas un exanthème, qui est transitoire.",
    CEDEF, saisie=multiple("Atteinte de plus de 30 % de la surface corporelle", "+Desquamation", "+Évolution prolongée", "+Prurit fréquent", "Résolution spontanée en 48 heures", "Vésicules localisées")))
C(Carte("erd-types", "114-03", "signes", "Trois types d’exanthème", "match", 1,
    "Associe chaque type d’exanthème à sa description.",
    ["Morbilliforme : maculopapules avec peau saine ; roséoliforme : macules rosées pâles ; scarlatiniforme : nappes rouges sans peau saine"],
    ["Peau saine intercalaire", "Granité"],
    "Types",
    "Exanthème morbilliforme : maculopapules rouges, légèrement en relief, pouvant confluer en plaques, séparées par des intervalles de peau saine. Exanthème roséoliforme : petites macules rosées pâles, peu nombreuses, bien séparées, parfois à peine visibles. Exanthème scarlatiniforme : nappes rouge vif, diffuses, sans intervalle de peau saine, granitées au toucher, prédominant aux plis, suivies d’une desquamation en lambeaux.",
    CEDEF, saisie=appariement(("Morbilliforme", "Maculopapules séparées par de la peau saine"), ("Roséoliforme", "Macules rosées pâles peu visibles"), ("Scarlatiniforme", "Nappes rouge vif sans peau saine"))))
C(Carte("erd-megalerytheme", "114-04", "maladies", "Mégalérythème épidémique", "multi", 2,
    "Éléments du mégalérythème épidémique ?",
    ["Parvovirus B19, enfant d’âge scolaire, érythème des joues puis aspect en guirlandes des membres"],
    ["Cinquième maladie", "Femme enceinte"],
    "Mégalérythème",
    "Le mégalérythème épidémique (cinquième maladie) est dû au parvovirus B19 : enfant d’âge scolaire, peu ou pas de fièvre, érythème des joues en « paire de gifles », puis éruption réticulée en guirlandes ou en dentelle des membres et du tronc, fluctuante pendant plusieurs jours. Chez l’adulte, arthralgies ou polyarthrite. Risques : anasarque fœtoplacentaire chez la femme enceinte, érythroblastopénie aiguë chez le patient atteint d’hémolyse chronique (drépanocytose, sphérocytose).",
    PILLY, saisie=multiple("+Parvovirus B19", "+Érythème des joues", "Aspect en cocarde des paumes", "+Risque d’anasarque fœtale", "Signe de Köplik", "Langue framboisée")))
C(Carte("erd-ampicilline", "114-05", "medicaments", "Éruption à l’ampicilline au cours d’une MNI", "truefalse", 2,
    "Éruption sous amoxicilline au cours d’une mononucléose : vrai ou faux ?",
    ["Exanthème morbilliforme fréquent, non allergique, sans contre-indication définitive"],
    ["EBV", "Angine"],
    "Rash à l’ampicilline",
    "Au cours d’une mononucléose infectieuse (EBV), la prise d’une aminopénicilline (souvent prescrite à tort pour une angine) déclenche très fréquemment un exanthème morbilliforme, généralisé, prurigineux, quelques jours après la prise. Il ne traduit pas une allergie vraie durable : il n’impose pas de contre-indication définitive aux pénicillines (un avis allergologique peut être demandé). D’où la règle de ne pas prescrire d’amoxicilline devant une angine sans test de diagnostic rapide positif.",
    PILLY, saisie=vrai_faux("V L’éruption est morbilliforme | L’éruption est vésiculeuse", "V Elle survient chez une majorité des patients exposés | Elle survient chez moins de 1 % des patients exposés", "F Elle contre-indique définitivement les pénicillines | Elle ne contre-indique pas définitivement les pénicillines", "V Elle est due à l’interaction entre l’EBV et l’aminopénicilline | Elle traduit une allergie IgE-médiée à la pénicilline")))
C(Carte("erd-complications", "114-06", "complications", "Complications systémiques de l’érythrodermie", "multi", 1,
    "Complications systémiques d’une érythrodermie ?",
    ["Déshydratation, troubles thermiques, hypoalbuminémie, infection, insuffisance cardiaque à haut débit"],
    ["Pertes cutanées", "Infection"],
    "Complications",
    "L’érythrodermie entraîne des complications générales : troubles de la thermorégulation (hypothermie ou fièvre), déshydratation par pertes insensibles cutanées, troubles hydroélectrolytiques, hypoalbuminémie et dénutrition (pertes protidiques par desquamation), infections cutanées et sepsis (staphylocoque), insuffisance cardiaque à haut débit (vasodilatation cutanée), thromboses veineuses. Le pronostic vital peut être engagé chez le sujet âgé.",
    CEDEF, saisie=multiple("+Déshydratation", "+Hypothermie", "Hyperalbuminémie", "+Sepsis à staphylocoque", "Polyglobulie", "Hypercalcémie")))
C(Carte("erd-sssss", "114-07", "maladies", "Épidermolyse staphylococcique", "multi", 2,
    "Éléments du diagnostic d’une épidermolyse staphylococcique aiguë ?",
    ["Jeune enfant, érythème péri-orificiel, décollement superficiel, Nikolsky positif, muqueuses épargnées"],
    ["Toxine exfoliante", "Clivage sous-corné"],
    "Épidermolyse staphylococcique",
    "L’épidermolyse staphylococcique aiguë (SSSS) est due aux toxines exfoliantes d’un staphylocoque doré à partir d’un foyer souvent banal (ORL, ombilic, impétigo) : jeune enfant (moins de 5 ans), fièvre, érythème scarlatiniforme débutant autour des orifices et aux plis, puis décollement épidermique superficiel avec signe de Nikolsky positif, sans atteinte muqueuse. Les bulles sont stériles : prélever le foyer initial. Histologie si doute : clivage sous-corné (superficiel), contrairement à la nécrolyse épidermique (nécrose de tout l’épiderme). Traitement : antibiothérapie antistaphylococcique intraveineuse, soins locaux.",
    CEDEF, saisie=multiple("+Signe de Nikolsky positif", "+Muqueuses épargnées", "Érythème en cocarde", "+Prélèvement du foyer infectieux initial", "Atteinte muqueuse érosive constante", "Contenu des bulles riche en staphylocoques")))
C(Carte("erd-kawasaki", "114-08", "maladies", "Signes du syndrome de Kawasaki", "multi", 2,
    "Critères cliniques du syndrome de Kawasaki ?",
    ["Fièvre ≥ 5 jours, conjonctivite, chéilite, exanthème, atteinte des extrémités, adénopathie cervicale"],
    ["Anévrismes coronaires", "Immunoglobulines"],
    "Kawasaki",
    "Syndrome de Kawasaki : fièvre prolongée d’au moins 5 jours chez un jeune enfant irritable, avec au moins 4 des 5 critères : conjonctivite bilatérale non purulente, atteinte buccale (chéilite, lèvres fissurées, langue framboisée, énanthème), exanthème polymorphe, atteinte des extrémités (œdème et érythème palmoplantaire, puis desquamation en doigts de gant), adénopathie cervicale > 1,5 cm. Urgence car risque d’anévrismes coronaires : échocardiographie, immunoglobulines intraveineuses et aspirine.",
    AHA, saisie=multiple("+Fièvre depuis au moins 5 jours", "+Conjonctivite bilatérale non purulente", "+Érythème palmoplantaire", "Adénopathie cervicale de moins de 5 mm", "Vésicules buccales", "Signe de Köplik")))
C(Carte("erd-urgence", "114-09", "prises-en-charge", "Prise en charge d’une érythrodermie", "multi", 2,
    "Mesures immédiates devant une érythrodermie ?",
    ["Hospitalisation, réhydratation, réchauffement, émollients, arrêt des médicaments suspects, biopsie"],
    ["Urgence dermatologique", "Bilan étiologique"],
    "Urgence",
    "L’érythrodermie est une urgence : hospitalisation (souvent), surveillance de la température, du poids, de la diurèse et de l’hémodynamique, réhydratation et correction des troubles ioniques, maintien au chaud (chambre chauffée), apports nutritionnels et protidiques, émollients et soins de peau, prévention de la thrombose ; arrêt de tout médicament non indispensable introduit récemment ; recherche et traitement d’une infection ; bilan étiologique : biopsie cutanée, hémogramme avec recherche de cellules de Sézary, éosinophilie, bilan hépatique et rénal (DRESS).",
    CEDEF, saisie=multiple("+Réhydratation", "Bain froid", "+Arrêt des médicaments suspects", "+Biopsie cutanée", "Exposition solaire thérapeutique", "Corticothérapie générale d’emblée")))
C(Carte("erd-cause-principale", "114-10", "etiologies", "Principale cause d’exanthème selon l’âge", "single", 1,
    "Principale cause d’exanthème chez l’enfant ?",
    ["Infection virale"],
    ["Interrogatoire médicamenteux", "Contage"],
    "Étiologies",
    "Chez l’enfant, l’exanthème est le plus souvent d’origine infectieuse, surtout virale (exanthème subit, mégalérythème, entérovirus, rougeole), plus rarement bactérienne (scarlatine) ou inflammatoire (Kawasaki). Chez l’adulte, les deux grandes causes sont les infections virales et les toxidermies médicamenteuses : l’interrogatoire précise toute prise médicamenteuse dans les semaines précédentes.",
    CEDEF, saisie=unique("+Infection virale", "Toxidermie", "Scarlatine", "Syndrome de Kawasaki")))
C(Carte("erd-adulte-trois", "114-11", "etiologies", "Trois causes à évoquer chez l’adulte", "multi", 2,
    "Causes à évoquer systématiquement devant un exanthème de l’adulte ?",
    ["Toxidermie, primo-infection VIH, syphilis secondaire"],
    ["Sérologies", "Rapports à risque"],
    "Adulte",
    "Devant un exanthème de l’adulte, trois causes doivent être évoquées systématiquement en raison de leurs conséquences : la toxidermie (arrêt du médicament, recherche de signes de gravité), la primo-infection par le VIH (sérologie combinée avec antigène p24, ou charge virale) et la syphilis secondaire (roséole syphilitique, TPHA-VDRL ou test tréponémique). Une hépatite virale peut aussi débuter par une éruption.",
    CEDEF, saisie=multiple("+Toxidermie", "+Primo-infection VIH", "+Syphilis secondaire", "Exanthème subit", "Mégalérythème épidémique isolé", "Scarlatine")))
C(Carte("erd-roseoliforme", "114-12", "etiologies", "Causes d’exanthème roséoliforme", "multi", 2,
    "Causes principales d’exanthème roséoliforme ?",
    ["Exanthème subit, rubéole, primo-infection VIH, syphilis secondaire"],
    ["HHV-6", "Roséole"],
    "Roséoliforme",
    "Quatre causes principales d’exanthème roséoliforme : exanthème subit du nourrisson (HHV-6, éruption à la chute de la fièvre), rubéole (adénopathies cervicales postérieures, arthralgies), primo-infection VIH (fièvre, angine, ulcérations, adénopathies) et syphilis secondaire (roséole syphilitique du tronc). Certaines infections à entérovirus, arboviroses et toxidermies peuvent aussi être roséoliformes.",
    PILLY, saisie=multiple("+Exanthème subit", "+Rubéole", "Varicelle", "+Syphilis secondaire", "Scarlatine", "Épidermolyse staphylococcique")))
C(Carte("erd-morbilliforme", "114-13", "etiologies", "Causes d’exanthème morbilliforme", "multi", 2,
    "Causes principales d’exanthème morbilliforme ?",
    ["Rougeole, toxidermie, autres viroses (EBV, entérovirus, parvovirus B19)"],
    ["Köplik", "Médicament"],
    "Morbilliforme",
    "Principales causes d’exanthème morbilliforme : la rougeole (catarrhe, signe de Köplik, éruption descendante), les toxidermies (exanthème maculopapuleux médicamenteux, la forme de toxidermie la plus fréquente) et d’autres infections virales (EBV, en particulier sous amoxicilline, CMV, entérovirus, parvovirus B19, arboviroses comme la dengue). La rubéole peut aussi être morbilliforme.",
    PILLY, saisie=multiple("+Rougeole", "+Toxidermie", "+Mononucléose sous amoxicilline", "Scarlatine", "Épidermolyse staphylococcique", "Syndrome de choc toxique")))
C(Carte("erd-scarlatiniforme", "114-14", "etiologies", "Causes d’exanthème scarlatiniforme", "multi", 2,
    "Causes d’exanthème scarlatiniforme ?",
    ["Scarlatine, toxidermie, choc toxique staphylococcique, Kawasaki"],
    ["Streptocoque A", "Toxines"],
    "Scarlatiniforme",
    "Les deux causes principales d’exanthème scarlatiniforme sont la scarlatine (streptocoque A sécréteur de toxine érythrogène : angine, langue framboisée, éruption des plis) et les toxidermies. À évoquer aussi : syndrome de choc toxique staphylococcique ou streptococcique (hypotension, défaillances, tampon ou plaie), syndrome de Kawasaki, épidermolyse staphylococcique au début.",
    PILLY, saisie=multiple("+Scarlatine", "+Toxidermie", "+Syndrome de choc toxique staphylococcique", "Rubéole", "Exanthème subit", "Mégalérythème épidémique")))
C(Carte("erd-grossesse", "114-15", "etiologies", "Exanthèmes à risque chez la femme enceinte", "multi", 2,
    "Exanthèmes à risque fœtal chez la femme enceinte ?",
    ["Rubéole, parvovirus B19, syphilis, primo-infection VIH"],
    ["Sérologies", "Transmission verticale"],
    "Grossesse",
    "Chez la femme enceinte, quatre exanthèmes à risque doivent être recherchés : rubéole (embryofœtopathie au premier trimestre), parvovirus B19 (anasarque fœtoplacentaire par anémie fœtale), syphilis secondaire (syphilis congénitale), primo-infection VIH (transmission materno-fœtale) ; la rougeole expose aussi à des complications maternelles et à la prématurité. Bilan : sérologies (avec avidité des IgG), PCR, avis spécialisé.",
    PILLY, saisie=multiple("+Rubéole", "+Parvovirus B19", "+Syphilis secondaire", "Urticaire aiguë", "Exanthème subit", "Pityriasis rosé de Gibert")))
C(Carte("erd-rougeole", "114-16", "maladies", "Évoquer une rougeole", "truefalse", 1,
    "Rougeole : vrai ou faux ?",
    ["Catarrhe oculonasal, toux, Köplik, éruption descendante derrière les oreilles ; déclaration obligatoire"],
    ["Non vacciné", "PCR salivaire"],
    "Rougeole",
    "La rougeole est évoquée chez un enfant ou un adulte non ou mal vacciné : incubation de 10 à 12 jours, phase d’invasion avec fièvre élevée, catarrhe oculonasal (conjonctivite, rhinite), toux, signe de Köplik (petites taches blanches sur la face interne des joues), puis exanthème morbilliforme débutant derrière les oreilles et descendant en 3 jours. Formes plus sévères chez l’adulte (pneumopathie, hépatite), l’immunodéprimé et la femme enceinte. Confirmation par PCR salivaire ou IgM, déclaration obligatoire, éviction, vaccination des contacts dans les 72 heures ou immunoglobulines.",
    SPF, saisie=vrai_faux("V L’éruption débute derrière les oreilles | L’éruption débute aux extrémités", "V Le signe de Köplik précède l’éruption | Le signe de Köplik apparaît après la fin de l’éruption", "F La rougeole n’est pas à déclaration obligatoire | La rougeole est à déclaration obligatoire", "F La rougeole de l’adulte est habituellement bénigne | La rougeole de l’adulte peut être grave")))
C(Carte("erd-erythrodermie-causes", "114-17", "etiologies", "Causes d’érythrodermie de l’adulte", "multi", 1,
    "Causes d’érythrodermie de l’adulte ?",
    ["Psoriasis, eczéma, toxidermie (DRESS), lymphome T cutané (Sézary), gale profuse"],
    ["Dermatose préexistante", "Biopsie"],
    "Causes",
    "Causes d’érythrodermie de l’adulte : dermatoses préexistantes généralisées (psoriasis, dermatite atopique et autres eczémas), toxidermies (DRESS surtout), lymphomes T cutanés (syndrome de Sézary : érythrodermie prurigineuse, adénopathies, cellules de Sézary circulantes), gale profuse ou croûteuse ; plus rarement pityriasis rubra pilaire. Environ 10 à 20 % restent idiopathiques. L’interrogatoire médicamenteux et la biopsie sont essentiels.",
    CEDEF, saisie=multiple("+Psoriasis", "+Toxidermie", "+Syndrome de Sézary", "Urticaire aiguë", "Acné", "Vitiligo")))
C(Carte("erd-langue", "114-18", "signes", "Langue framboisée", "single", 2,
    "Langue rouge vif dépapillée après un enduit blanc, angine et éruption des plis : diagnostic ?",
    ["Scarlatine"],
    ["Streptocoque A", "Dépapillation"],
    "Langue framboisée",
    "La langue framboisée de la scarlatine est d’abord recouverte d’un enduit blanchâtre, puis se dépapille de la pointe et des bords vers le centre pour devenir rouge vif, framboisée, vers le 4e à 6e jour. Elle s’associe à une angine érythémateuse et à un exanthème scarlatiniforme prédominant aux plis. Une langue framboisée se voit aussi dans le syndrome de Kawasaki et les chocs toxiques.",
    PILLY, saisie=unique("+Scarlatine", "Rougeole", "Rubéole", "Herpès buccal")))
C(Carte("erd-photo-morbilli", "114-19", "signes", "Reconnaître un exanthème morbilliforme", "single", 1,
    "Maculopapules rouges confluentes, intervalles de peau saine, début derrière les oreilles : type d’exanthème ?",
    ["Morbilliforme"],
    ["Relief", "Rougeole"],
    "Peau saine entre les lésions",
    "L’exanthème morbilliforme associe des maculopapules rouges, légèrement surélevées, de quelques millimètres, pouvant confluer en plaques à contours irréguliers, en gardant des intervalles de peau saine. Le début derrière les oreilles avec extension descendante est typique de la rougeole.",
    CEDEF, saisie=unique("+Morbilliforme", "Roséoliforme", "Scarlatiniforme", "Érythrodermie")))
C(Carte("erd-photo-scarlatini", "114-20", "signes", "Reconnaître un exanthème scarlatiniforme", "single", 1,
    "Nappes rouge vif sans peau saine, granitées, accentuées aux plis : type d’exanthème ?",
    ["Scarlatiniforme"],
    ["Signe de Pastia", "Desquamation"],
    "Pas d’intervalle de peau saine",
    "L’exanthème scarlatiniforme réalise de grandes nappes érythémateuses rouge vif, diffuses, sans intervalle de peau saine, granitées au toucher, chaudes, prédominant aux plis de flexion (où elles forment des lignes plus foncées, signe de Pastia), épargnant souvent le pourtour de la bouche, suivies d’une desquamation en lambeaux, notamment aux paumes et aux plantes.",
    CEDEF, saisie=unique("+Scarlatiniforme", "Morbilliforme", "Roséoliforme", "Urticarien")))
C(Carte("erd-photo-erythrodermie", "114-21", "signes", "Reconnaître une érythrodermie", "single", 1,
    "Rougeur de tout le tégument avec desquamation diffuse depuis 3 semaines : diagnostic ?",
    ["Érythrodermie"],
    ["> 90 % de la surface", "Urgence"],
    "Durée de plusieurs semaines",
    "Aspect d’une érythrodermie : rougeur diffuse de tout le tégument, sans intervalle de peau saine (ou avec quelques îlots épargnés), squames fines ou en lambeaux, œdème du visage, ectropion, chute des cheveux et altération des ongles, évoluant depuis plusieurs semaines. Elle se distingue d’un exanthème par sa durée et sa desquamation importante.",
    CEDEF, saisie=unique("+Érythrodermie", "Exanthème roséoliforme", "Urticaire aiguë", "Coup de soleil limité")))
C(Carte("erd-photo-megalerytheme", "114-22", "signes", "Reconnaître un mégalérythème", "single", 2,
    "Joues rouges en paire de gifles puis éruption en dentelle des membres : diagnostic ?",
    ["Mégalérythème épidémique"],
    ["Parvovirus B19", "Enfant scolaire"],
    "Érythème infectieux",
    "Le mégalérythème épidémique donne un érythème intense et œdémateux des joues (aspect souffleté) épargnant le pourtour de la bouche, puis une éruption maculeuse réticulée en guirlandes ou en dentelle sur les faces d’extension des membres, fluctuant avec la chaleur, l’effort ou le soleil pendant une à trois semaines.",
    PILLY, saisie=unique("+Mégalérythème épidémique", "Rougeole morbilliforme", "Scarlatine", "Exanthème subit du nourrisson")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "erd-exantheme-def": "edn-114-01-v58",
    "erd-erythrodermie-def": "edn-114-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("erd-w-urg", "114-09", "prises-en-charge", "Érythrodermie : urgence", "single", 6,
    "Érythrodermie : mesure immédiate prioritaire ?",
    ["Hospitalisation"],
    ["Hypothermie", "Pertes hydriques", "Surveillance"],
    "Orientation",
    "Érythrodermie : urgence dermatologique ; hospitalisation, arrêt des médicaments suspects, réchauffement, réhydratation, soins locaux émollients, surveillance des complications.",
    CEDEF, saisie=unique("+Hospitalisation", "Antibiothérapie orale", "Photothérapie", "Corticothérapie orale à domicile")))
C(Carte("erd-w-types", "114-03", "signes", "Types d’exanthème", "single", 6,
    "Exanthème fait de petites macules rose pâle peu nombreuses : type ?",
    ["Roséoliforme"],
    ["Rose", "Discret", "Rubéole"],
    "Aspect",
    "Trois types : roséoliforme (macules rosées pâles, espacées : rubéole, exanthème subit), morbilliforme (maculopapules avec intervalles de peau saine : rougeole), scarlatiniforme (nappe sans intervalle sain).",
    CEDEF, saisie=unique("+Roséoliforme", "Morbilliforme", "Scarlatiniforme", "Vésiculeux")))
C(Carte("erd-w-comp", "114-06", "complications", "Complications de l’érythrodermie", "single", 6,
    "Érythrodermie : complication thermique ?",
    ["Hypothermie"],
    ["Vasodilatation", "Perte de chaleur", "Frissons"],
    "Régulation",
    "Érythrodermie : hypothermie, déshydratation (pertes insensibles), hypoalbuminémie, surinfections, sepsis, décompensation cardiaque à haut débit, dénutrition.",
    CEDEF, saisie=unique("+Hypothermie", "Hypertension", "Hyperkaliémie", "Polyglobulie secondaire")))
C(Carte("erd-w-ssss", "114-07", "germes", "Épidermolyse staphylococcique", "single", 6,
    "Épidermolyse staphylococcique : mécanisme du décollement ?",
    ["Toxine exfoliatrice"],
    ["Staphylococcus aureus", "Desmogléine", "Clivage superficiel"],
    "Médiateur",
    "Épidermolyse staphylococcique aiguë : nourrisson, érythème douloureux des plis puis décollement superficiel (Nikolsky +), muqueuses épargnées ; toxine exfoliatrice ciblant la desmogléine 1 ; antibiotique antistaphylococcique.",
    CEDEF, saisie=unique("+Toxine exfoliatrice", "Toxidermie médicamenteuse", "Auto-anticorps antipemphigoïde", "Brûlure chimique")))
C(Carte("erd-w-cause", "114-10", "etiologies", "Causes d’exanthème", "single", 6,
    "Exanthème chez l’adulte : principale cause ?",
    ["Médicamenteuse"],
    ["Toxidermie", "Délai", "Antibiotiques"],
    "Cause fréquente",
    "Exanthème : chez l’enfant surtout viral ; chez l’adulte, toxidermie médicamenteuse (antibiotiques, anticonvulsivants, allopurinol) au premier plan, puis infections (VIH, syphilis, virus).",
    CEDEF, saisie=unique("+Médicamenteuse", "Virale", "Bactérienne", "Parasitaire au retour de voyage")))
C(Carte("erd-w-roug", "114-16", "signes", "Rougeole", "single", 6,
    "Rougeole : signe pathognomonique de la phase d’invasion ?",
    ["Signe de Köplik"],
    ["Face interne des joues", "Points blancs", "Énanthème"],
    "Signe buccal",
    "Rougeole : invasion (fièvre, catarrhe oculo-nasal, toux, signe de Köplik), puis exanthème morbilliforme descendant débutant derrière les oreilles ; déclaration obligatoire ; complications pulmonaires et neurologiques.",
    PILLY, saisie=unique("+Signe de Köplik", "Langue framboisée", "Signe de Nikolsky", "Signe de Darier")))
C(Carte("erd-w-erythro-cause", "114-17", "etiologies", "Causes d’érythrodermie de l’adulte", "single", 6,
    "Érythrodermie de l’adulte : cause dermatologique fréquente ?",
    ["Psoriasis"],
    ["Dermatose préexistante", "Squames", "Arrêt de corticoïdes"],
    "Dermatose sous-jacente",
    "Érythrodermie de l’adulte : dermatoses préexistantes (psoriasis, eczéma), toxidermies (DRESS), lymphome T cutané (syndrome de Sézary), plus rarement gale profuse.",
    CEDEF, saisie=unique("+Psoriasis", "Vitiligo", "Acné", "Rosacée papulopustuleuse")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("erd-q-urg1", "114-09", "biologie", "Cellules de Sézary", "single", 5,
    "Érythrodermie : anomalie de l’hémogramme à rechercher ?",
    ["Cellules de Sézary"],
    ["Lymphome", "Frottis", "Lymphocytes T"],
    "Biologie",
    "Érythrodermie = urgence : hospitalisation, réhydratation, correction des troubles ioniques, réchauffement, émollients, arrêt de tout médicament non indispensable introduit récemment ; bilan : hémogramme avec recherche de cellules de Sézary, ionogramme, fonction rénale, biopsie cutanée.",
    CEDEF, saisie=unique("+Cellules de Sézary", "Schizocytes", "Blastes myéloïdes", "Corps de Howell-Jolly")))
C(Carte("erd-q-urg2", "114-09", "complications", "Érythrodermie : complications", "multi", 5,
    "Complications aiguës d’une érythrodermie ?",
    ["Déshydratation", "Hypothermie", "Sepsis"],
    ["Barrière cutanée", "Pertes", "Risque vital"],
    "Complications",
    "La perte de la fonction barrière expose à la déshydratation, aux troubles ioniques, à l’hypothermie, à la dénutrition, au sepsis et à la décompensation cardiaque.",
    CEDEF, saisie=multiple("+Déshydratation", "+Hypothermie", "+Sepsis", "Hypercalcémie", "Polyglobulie")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("erd-g-sss1", "114-07", "signes", "Épidermolyse staphylococcique : muqueuses", "truefalse", 5,
    "Épidermolyse staphylococcique aiguë : vrai ou faux ?",
    ["Muqueuses épargnées"],
    ["Toxine", "Nikolsky"],
    "Diagnostic",
    "Jeune enfant ; due aux toxines exfoliantes d’un staphylocoque doré à partir d’un foyer souvent banal ; érythème scarlatiniforme débutant autour des orifices, puis décollement superficiel (Nikolsky positif) ; muqueuses épargnées, contrairement à la nécrolyse épidermique toxique.",
    CEDEF, saisie=vrai_faux("V Le signe de Nikolsky est positif | Le signe de Nikolsky est négatif",
                          "V L’érythème débute autour des orifices | L’érythème débute aux extrémités",
                          "F Le clivage est profond, sous l’épiderme | Le clivage est superficiel, intraépidermique")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("erd-f-comp1", "114-06", "complications", "Érythrodermie : pertes", "single", 5,
    "Érythrodermie : mécanisme de la déshydratation ?",
    ["Pertes cutanées insensibles"],
    ["Peau", "Évaporation"],
    "Mécanisme",
    "Complications de l’érythrodermie : déshydratation par pertes insensibles cutanées, troubles de la thermorégulation (hypothermie), hypoalbuminémie (exsudation, desquamation), surinfections et sepsis, insuffisance cardiaque à haut débit ; pronostic vital engagé chez le sujet âgé.",
    CEDEF, saisie=unique("+Pertes cutanées insensibles", "Diarrhée", "Diurèse osmotique", "Vomissements")))
C(Carte("erd-f-typ1", "114-03", "signes", "Exanthème scarlatiniforme", "single", 5,
    "Érythème en nappe sans intervalle de peau saine, desquamation en lambeaux : type ?",
    ["Scarlatiniforme"],
    ["Nappe", "Lambeaux"],
    "Type",
    "Exanthèmes : morbilliforme (maculopapules pouvant confluer en plaques, avec intervalles de peau saine), roséoliforme (petites macules rose pâle peu nombreuses), scarlatiniforme (nappe sans intervalle sain, suivie d’une desquamation en lambeaux).",
    CEDEF, saisie=unique("+Scarlatiniforme", "Morbilliforme", "Roséoliforme", "Urticarien")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("erd-d-cause1", "114-10", "etiologies", "Exanthème de l’adulte", "single", 4,
    "Exanthème de l’adulte : élément d’interrogatoire prioritaire ?",
    ["Prise médicamenteuse récente"],
    ["Semaines précédentes", "Toxidermie"],
    "Chronologie",
    "Exanthème : chez l’enfant, surtout viral (rougeole, rubéole, exanthème subit, mégalérythème) ; chez l’adulte, deux grandes causes : virale et médicamenteuse (toxidermie) ; plus rarement bactérienne (scarlatine, syphilis). L’interrogatoire précise toute prise médicamenteuse des semaines précédentes.",
    CEDEF, saisie=unique("+Prise médicamenteuse récente", "Antécédent d’eczéma dans l’enfance", "Exposition solaire récente", "Voyage remontant à cinq ans")))
C(Carte("erd-d-cause2", "114-10", "etiologies", "Exanthème bactérien", "single", 5,
    "Exanthème d’origine bactérienne : exemple classique ?",
    ["Scarlatine"],
    ["Streptocoque", "Angine"],
    "Germe",
    "Causes bactériennes d’exanthème, plus rares : scarlatine (streptocoque A), syphilis secondaire, rickettsiose.",
    PILLY, saisie=unique("+Scarlatine", "Roséole infantile", "Mégalérythème épidémique", "Mononucléose infectieuse")))
C(Carte("erd-d-cause3", "114-10", "etiologies", "Exanthème subit", "single", 4,
    "Nourrisson, 3 jours de forte fièvre puis éruption à la défervescence : cause ?",
    ["HHV-6"],
    ["Roséole", "Défervescence"],
    "Virus",
    "Exanthème subit (roséole infantile) : HHV-6, nourrisson de 6 mois à 2 ans ; éruption à la chute de la fièvre.",
    PILLY, saisie=unique("+HHV-6", "Parvovirus B19", "Virus de la rougeole", "Entérovirus coxsackie")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("erd-b-ery2", "114-17", "etiologies", "Érythrodermie idiopathique", "single", 5,
    "Érythrodermie : part idiopathique ?",
    ["10 à 20 %"],
    ["Sans cause", "Surveillance"],
    "Proportion",
    "Environ 10 à 20 % restent idiopathiques : surveiller (lymphome T possible).",
    CEDEF, saisie=unique("+10 à 20 %", "Moins de 1 %", "60 à 80 %", "Plus de 95 %")))
C(Carte("erd-b-ery3", "114-17", "biologie", "Hémopathie", "single", 5,
    "Érythrodermie : examen sanguin orientant vers un lymphome T ?",
    ["Cellules de Sézary circulantes"],
    ["Frottis", "Clone T"],
    "Recherche",
    "Recherche de cellules de Sézary (frottis, cytométrie), clone T.",
    CEDEF, saisie=unique("+Cellules de Sézary circulantes", "Éosinophilie isolée", "IgE totales", "Anticorps antinucléaires")))
C(Carte("erd-b-def1", "114-02", "maladies", "Érythrodermie : définition", "single", 4,
    "Érythrodermie : définition ?",
    ["Érythème diffus > 90 %, durable"],
    ["Surface", "Squames"],
    "Définition",
    "Érythrodermie : érythème inflammatoire généralisé (> 90 % de la surface cutanée), squameux, évoluant depuis au moins quelques jours à semaines, avec atteinte fréquente des phanères (chute des cheveux, ongles) et œdème du visage, desquamation en lambeaux ou fine.",
    CEDEF, saisie=unique("+Érythème diffus > 90 %, durable", "Exanthème viral transitoire", "Érythème localisé du visage", "Urticaire généralisée")))
C(Carte("erd-b-def2", "114-02", "signes", "Érythrodermie : signes associés", "multi", 5,
    "Érythrodermie : signes associés ?",
    ["Desquamation, chute des cheveux, œdème du visage"],
    ["Phanères", "Lambeaux"],
    "Sémiologie",
    "Desquamation en lambeaux ou fine, atteinte des phanères (cheveux, ongles), œdème du visage, prurit.",
    CEDEF, saisie=multiple("+Desquamation", "+Chute des cheveux", "+Œdème du visage", "Bulles tendues", "Pustules folliculaires isolées")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("erd-n-exa1", "114-01", "maladies", "Types d’exanthème", "multiple", 4,
    "Types sémiologiques d’exanthème ?",
    ["Morbilliforme", "Scarlatiniforme", "Roséoliforme"],
    ["Rougeole", "Scarlatine"],
    "Types",
    "Un exanthème est une éruption érythémateuse diffuse d’apparition brutale, le plus souvent d’origine infectieuse ou médicamenteuse, parfois associée à un énanthème (atteinte des muqueuses). On le décrit selon trois types sémiologiques : morbilliforme, scarlatiniforme, roséoliforme.",
    CEDEF, saisie=multiple("+Morbilliforme", "+Scarlatiniforme", "+Roséoliforme", "Bulleux", "Pustuleux")))
C(Carte("erd-n-exa2", "114-01", "maladies", "Énanthème", "single", 5,
    "Énanthème : définition ?",
    ["Éruption des muqueuses"],
    ["Bouche", "Exanthème"],
    "Terme",
    "L’énanthème est l’atteinte des muqueuses (signe de Köplik, langue framboisée) qui accompagne parfois un exanthème.",
    PILLY, saisie=unique("+Éruption des muqueuses", "Éruption des plis", "Desquamation palmaire", "Prurit généralisé")))
C(Carte("erd-n-mor1", "114-19", "signes", "Exanthème morbilliforme", "single", 4,
    "Exanthème morbilliforme : aspect ?",
    ["Maculopapules avec peau saine"],
    ["Rougeole", "Intervalles"],
    "Aspect",
    "Exanthème morbilliforme : maculopapules rouges de quelques millimètres, légèrement surélevées, pouvant confluer en plaques à contours irréguliers en gardant des intervalles de peau saine. Le début derrière les oreilles avec extension descendante est typique de la rougeole.",
    CEDEF, saisie=unique("+Maculopapules avec peau saine", "Nappe rouge sans peau saine", "Vésicules en bouquet", "Plaques squameuses")))
C(Carte("erd-n-mor2", "114-19", "signes", "Rougeole : début de l’éruption", "single", 4,
    "Rougeole : début de l’éruption ?",
    ["Derrière les oreilles"],
    ["Descendante", "Visage"],
    "Topographie",
    "L’éruption de la rougeole débute derrière les oreilles puis s’étend de façon descendante en 3 jours.",
    SPF, saisie=unique("+Derrière les oreilles", "Aux pieds", "Au tronc", "Aux plis de flexion")))
C(Carte("erd-n-sca1", "114-20", "signes", "Exanthème scarlatiniforme", "single", 4,
    "Exanthème scarlatiniforme : aspect ?",
    ["Nappe sans peau saine"],
    ["Plis", "Granité"],
    "Aspect",
    "Exanthème scarlatiniforme : nappes rouge vif, granitées au toucher, sans intervalle de peau saine, prédominant aux plis de flexion où elles forment des lignes plus foncées, épargnant souvent le pourtour de la bouche, suivies d’une desquamation en lambeaux.",
    CEDEF, saisie=unique("+Nappe sans peau saine", "Maculopapules séparées", "Vésicules sur peau saine", "Pustules folliculaires")))
C(Carte("erd-n-sca2", "114-20", "signes", "Desquamation de la scarlatine", "single", 5,
    "Scarlatine : desquamation ?",
    ["En lambeaux"],
    ["Paumes", "Plantes"],
    "Évolution",
    "La scarlatine est suivie d’une desquamation en lambeaux, notamment palmo-plantaire ; la rougeole desquame finement.",
    PILLY, saisie=unique("+En lambeaux", "Absente", "Fine et furfuracée", "Croûteuse")))
C(Carte("erd-n-ery1", "114-21", "signes", "Érythrodermie", "single", 4,
    "Érythrodermie : ce qui la distingue d’un exanthème ?",
    ["Durée de plusieurs semaines"],
    ["Squames", "Totalité"],
    "Distinction",
    "Érythrodermie : rougeur diffuse de tout le tégument (≥ 90 %), sans intervalle de peau saine ou avec quelques îlots épargnés, avec squames fines, évoluant depuis plusieurs semaines. Elle se distingue d’un exanthème par sa durée et la desquamation.",
    CEDEF, saisie=unique("+Durée de plusieurs semaines", "Présence de vésicules", "Fièvre", "Atteinte du visage")))
C(Carte("erd-n-ery2", "114-21", "signes", "Surface de l’érythrodermie", "single", 5,
    "Érythrodermie : surface atteinte ?",
    ["≥ 90 %"],
    ["Tégument", "Diffuse"],
    "Seuil",
    "L’érythrodermie touche au moins 90 % de la surface cutanée.",
    CEDEF, saisie=unique("+≥ 90 %", "≥ 10 %", "≥ 30 %", "≥ 50 %")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("exan-m-rou1", "114-16", "signes", "Rougeole", "order", 5,
    "Rougeole : ordre des phases",
    ["Ordre"],
    ["Morbilliforme", "Descendant"],
    "Évolution",
    "Incubation de 10 à 12 jours, phase d’invasion avec fièvre élevée, catarrhe oculonasal, toux et signe de Köplik (petites taches blanches sur la face interne des joues), puis exanthème morbilliforme descendant débutant derrière les oreilles. Évoquée chez un enfant ou un adulte non vacciné ; vaccination des contacts dans les 72 heures.",
    PILLY, saisie=ordre("Incubation", "Invasion catarrhale", "Signe de Köplik", "Éruption descendante")))
C(Carte("exan-m-rou2", "114-16", "prises-en-charge", "Contact de rougeole", "single", 5,
    "Contact de rougeole non vacciné : délai pour le vaccin ?",
    ["72 heures"],
    ["Post-exposition", "ROR"],
    "Délai",
    "Vaccination ROR des contacts non immunisés dans les 72 heures suivant l’exposition (immunoglobulines dans les 6 jours chez les sujets à risque).",
    SPF, saisie=unique("+72 heures", "3 semaines", "1 mois", "6 mois")))
C(Carte("exan-m-rou3", "114-16", "signes", "Signe de Köplik", "single", 4,
    "Signe de Köplik : description ?",
    ["Taches blanches jugales"],
    ["Muqueuse", "Invasion"],
    "Aspect",
    "Le signe de Köplik : petites taches blanches sur fond rouge à la face interne des joues, pathognomonique de la rougeole en phase d’invasion.",
    PILLY, saisie=unique("+Taches blanches jugales", "Langue framboisée", "Vésicules du palais", "Gencives hémorragiques")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("erd-o-meg1", "114-04", "complications", "Parvovirus B19 : complications", "match", 4,
    "Parvovirus B19, terrain et complication : appariez.",
    ["Appariement"],
    ["Cinquième maladie", "Érythrovirus"],
    "Terrains",
    "Mégalérythème épidémique (cinquième maladie) : érythème des joues en « paire de gifles » puis éruption réticulée fluctuante pendant plusieurs jours ; arthralgies chez l’adulte. Hémolyse chronique : érythroblastopénie aiguë. Femme enceinte : anasarque fœtoplacentaire par anémie fœtale. Immunodéprimé : anémie chronique.",
    CEDEF, saisie=appariement(("Hémolyse chronique", "Érythroblastopénie aiguë"), ("Grossesse", "Anasarque fœtoplacentaire"), ("Adulte immunocompétent", "Arthralgies"), ("Immunodéprimé", "Anémie chronique"))))
C(Carte("erd-o-meg2", "114-04", "signes", "Mégalérythème épidémique", "truefalse", 3,
    "Mégalérythème épidémique : vrai ou faux ?",
    ["Évaluer"],
    ["Paire de gifles", "Parvovirus"],
    "Éruption",
    "Érythème vultueux des joues puis éruption en guirlandes ou réticulée des membres, fluctuante pendant plusieurs jours (chaleur, effort) ; fièvre modérée ; arthralgies chez l’adulte ; contagiosité terminée à l’éruption.",
    CEDEF, saisie=vrai_faux("V Éruption fluctuante plusieurs jours | Éruption fixe en 24 heures", "V Arthralgies fréquentes chez l’adulte | Arthralgies fréquentes chez le nourrisson", "V Atteinte des joues au début | Atteinte des paumes au début")))
C(Carte("erd-o-kaw1", "114-08", "signes", "Syndrome de Kawasaki", "multiple", 4,
    "Syndrome de Kawasaki : signes ?",
    ["Fièvre d’au moins 5 jours", "Lèvres fissurées", "Langue framboisée", "Desquamation en doigts de gant"],
    ["Coronaires", "Irritabilité"],
    "Critères",
    "Fièvre prolongée ≥ 5 jours chez un jeune enfant irritable, conjonctivite bilatérale non purulente, chéilite (lèvres fissurées), langue framboisée, exanthème polymorphe, œdème puis desquamation en doigts de gant, adénopathie cervicale. Urgence : risque d’anévrismes coronaires, IgIV et aspirine.",
    AHA, saisie=multiple("+Fièvre d’au moins 5 jours", "+Lèvres fissurées", "+Langue framboisée", "+Desquamation en doigts de gant", "Vésicules buccales", "Conjonctivite purulente")))
C(Carte("erd-o-gro1", "114-15", "complications", "Exanthèmes à risque pendant la grossesse", "match", 4,
    "Infection éruptive et risque pendant la grossesse : appariez.",
    ["Appariement"],
    ["Transmission materno-fœtale", "Fœtus"],
    "Grossesse",
    "Quatre exanthèmes à risque chez la femme enceinte : rubéole (embryofœtopathie au 1er trimestre), parvovirus B19 (anasarque fœtoplacentaire par anémie fœtale), varicelle (pneumopathie maternelle, varicelle congénitale ou néonatale), syphilis (transmission materno-fœtale) ; la rougeole expose aussi à des complications maternelles.",
    PILLY, saisie=appariement(("Rubéole", "Embryofœtopathie"), ("Parvovirus B19", "Anasarque fœtoplacentaire"), ("Varicelle", "Pneumopathie maternelle"), ("Syphilis", "Atteinte congénitale"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("erd-i-meg1", "114-22", "signes", "Mégalérythème : éruption", "multiple", 4,
    "Mégalérythème épidémique : éruption ?",
    ["Érythème œdémateux des joues", "Épargne du pourtour de la bouche", "Éruption réticulée en guirlandes", "Recrudescence au soleil"],
    ["Parvovirus B19", "Cinquième maladie"],
    "Enfant",
    "Mégalérythème épidémique (parvovirus B19) : érythème intense, œdémateux des joues (aspect souffleté) épargnant le pourtour de la bouche, puis éruption maculeuse réticulée en dentelle (guirlandes) sur les faces d’extension des membres, recrudescente à la chaleur et au soleil pendant une à trois semaines.",
    CEDEF, saisie=multiple("+Érythème œdémateux des joues", "+Épargne du pourtour de la bouche", "+Éruption réticulée en guirlandes", "+Recrudescence au soleil", "Vésicules en bouquets", "Desquamation des paumes")))
C(Carte("erd-i-meg2", "114-22", "germes", "Mégalérythème : virus", "unique", 3,
    "Joues souffletées puis éruption en dentelle : virus ?",
    ["Parvovirus B19"],
    ["Cinquième maladie", "Érythrovirus"],
    "Enfant",
    "Mégalérythème épidémique = parvovirus B19 : joues souffletées puis éruption en dentelle des membres. Risques : crise aplasique (drépanocytose), anasarque fœtale chez la femme enceinte.",
    CEDEF, saisie=unique("+Parvovirus B19", "HHV-6", "Virus de la rougeole", "Entérovirus")))
C(Carte("erd-i-meg3", "114-22", "complications", "Parvovirus B19 : terrains à risque", "multiple", 5,
    "Parvovirus B19 : terrains à risque ?",
    ["Femme enceinte", "Drépanocytose", "Immunodéprimé", "Sphérocytose héréditaire"],
    ["Anasarque", "Érythroblastes"],
    "Tropisme",
    "Tropisme pour les précurseurs érythroïdes : crise aplasique chez les patients à hémolyse chronique (drépanocytose, sphérocytose), anémie chronique chez l’immunodéprimé, anasarque fœtale chez la femme enceinte.",
    CEDEF, saisie=multiple("+Femme enceinte", "+Drépanocytose", "+Immunodéprimé", "+Sphérocytose héréditaire", "Adolescent sportif sain", "Hypertension artérielle")))
C(Carte("erd-i-ebv1", "114-05", "signes", "Rash à l’amoxicilline et EBV", "unique", 4,
    "Angine traitée par amoxicilline, éruption généralisée à J5 : diagnostic ?",
    ["Mononucléose"],
    ["Test de diagnostic rapide", "Allergie"],
    "Rash",
    "Au cours d’une mononucléose infectieuse (EBV), l’amoxicilline, souvent prescrite à tort pour une angine, déclenche quelques jours après la prise un exanthème maculo-papuleux généralisé, prurigineux, sans valeur d’allergie le plus souvent. D’où la règle : pas d’amoxicilline sans TDR positif.",
    PILLY, saisie=unique("+Mononucléose", "Scarlatine", "Syndrome de Lyell médicamenteux", "Rougeole")))
C(Carte("erd-i-ebv2", "114-05", "prises-en-charge", "Rash EBV : conduite", "vrai_faux", 5,
    "Rash à l’amoxicilline sous EBV : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Allergologue", "Angine"],
    "Conduite",
    "Ce rash n’est le plus souvent pas une allergie vraie ; un avis allergologique peut être demandé pour lever l’étiquette. Prévention : pas d’amoxicilline devant une angine sans TDR positif.",
    PILLY, saisie=vrai_faux("V Avis allergologique possible | Avis allergologique exclu", "V Pas d’amoxicilline sans TDR positif | Amoxicilline sans TDR recommandée", "F Allergie vraie dans la majorité des cas | Allergie vraie dans une minorité des cas")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("erd-l-lan1", "114-18", "signes", "Langue framboisée", "order", 3,
    "Langue de la scarlatine : évolution ?",
    ["Enduit blanchâtre", "Dépapillation de la pointe et des bords", "Langue rouge vif"],
    ["Streptocoque", "Exanthème"],
    "Évolution",
    "La langue framboisée de la scarlatine est d’abord recouverte d’un enduit blanchâtre, puis se dépapille de la pointe et des bords vers le centre pour devenir rouge vif (vers J6). Elle s’associe à une angine érythémateuse. Une langue framboisée se voit aussi dans le syndrome de Kawasaki et les chocs toxiques.",
    CEDEF, saisie=ordre("Enduit blanchâtre", "Dépapillation de la pointe et des bords", "Langue rouge vif")))
C(Carte("erd-l-lan2", "114-18", "signes", "Causes de langue framboisée", "multiple", 3,
    "Langue framboisée : causes ?",
    ["Scarlatine", "Syndrome de Kawasaki", "Choc toxique staphylococcique"],
    ["Exanthème", "Enfant"],
    "Causes",
    "Langue framboisée : scarlatine (avec angine érythémateuse), syndrome de Kawasaki (avec chéilite, conjonctivite, fièvre prolongée), chocs toxiques staphylococcique et streptococcique.",
    PILLY, saisie=multiple("+Scarlatine", "+Syndrome de Kawasaki", "+Choc toxique staphylococcique", "Rougeole", "Varicelle")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("erd-p-urg1", "114-09", "prises-en-charge", "Érythrodermie : prise en charge", "multiple", 3,
    "Érythrodermie : mesures urgentes ?",
    ["Arrêt des médicaments récents non indispensables", "Correction des troubles ioniques", "Soins locaux émollients", "Surveillance de la température"],
    ["Peau", "Urgence"],
    "Urgence",
    "L’érythrodermie est une urgence : la perte de la fonction barrière expose à la déshydratation, à l’hypothermie et à l’infection. Hospitalisation, arrêt de tout médicament non indispensable introduit récemment, correction des troubles hydroélectrolytiques, soins locaux émollients, surveillance de la température.",
    CEDEF, saisie=multiple("+Arrêt des médicaments récents non indispensables", "+Correction des troubles ioniques", "+Soins locaux émollients", "+Surveillance de la température", "Bains chauds prolongés", "Corticoïdes généraux d’emblée")))
C(Carte("erd-p-urg2", "114-09", "complications", "Risques de l’érythrodermie", "multiple", 3,
    "Érythrodermie : complications liées à la perte de la barrière cutanée ?",
    ["Déshydratation", "Hypothermie", "Surinfection"],
    ["Peau", "Gravité"],
    "Complications",
    "La perte de la fonction barrière expose à la déshydratation, aux troubles ioniques, à l’hypothermie, à la dénutrition et aux surinfections ; décompensation cardiaque chez le sujet âgé.",
    CEDEF, saisie=multiple("+Déshydratation", "+Hypothermie", "+Surinfection", "Polyglobulie", "Hypercalcémie")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("erd-s2-typ1", "114-03", "signes", "Types d’exanthèmes", "match", 3,
    "Associer chaque type d’exanthème à son aspect.",
    ["Appariement"],
    ["Éruption", "Sémiologie"],
    "Trois types",
    "Exanthème roséoliforme : petites macules rose pâle peu nombreuses. Morbilliforme : maculopapules légèrement en relief pouvant confluer en plaques, avec intervalles de peau saine. Scarlatiniforme : érythème en nappe sans intervalle sain, granité au toucher, suivi d’une desquamation en lambeaux.",
    CEDEF, saisie=appariement(("Roséoliforme", "Macules rose pâle espacées"), ("Morbilliforme", "Maculopapules confluentes"), ("Scarlatiniforme", "Nappe granitée sans peau saine"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("erd-u2-cau1", "114-17", "etiologies", "Causes d’érythrodermie", "multiple", 2,
    "Causes d’érythrodermie chez l’adulte ?",
    ["Psoriasis", "Dermatite atopique", "Toxidermie (DRESS)", "Lymphome T cutané (Sézary)"],
    ["Rougeur", "Généralisée"],
    "Étiologies",
    "Causes d’érythrodermie de l’adulte : dermatoses préexistantes généralisées (psoriasis, dermatite atopique, plus rarement pityriasis rubra pilaire), toxidermie (DRESS : l’interrogatoire médicamenteux est essentiel), lymphome T cutané (syndrome de Sézary, érythrodermie prurigineuse), gale profuse.",
    CEDEF, saisie=multiple("+Psoriasis", "+Dermatite atopique", "+Toxidermie (DRESS)", "+Lymphome T cutané (Sézary)", "Urticaire aiguë", "Acné")))
C(Carte("erd-u2-scl1", "114-20", "signes", "Exanthème scarlatiniforme", "truefalse", 2,
    "Aspect d’un exanthème scarlatiniforme : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Streptocoque", "Éruption"],
    "Aspect",
    "Exanthème scarlatiniforme : nappes rouges diffuses, granitées au toucher, sans intervalle de peau saine, prédominant aux plis de flexion où elles forment des lignes plus foncées, épargnant souvent le pourtour de la bouche, suivies d’une desquamation en larges lambeaux, notamment palmo-plantaire. La rougeole desquame finement.",
    CEDEF, saisie=vrai_faux("V Nappes granitées au toucher | Nappes lisses et veloutées", "V Desquamation palmo-plantaire en lambeaux | Desquamation fine furfuracée", "V Renforcement aux plis de flexion | Renforcement sur les faces d’extension")))
C(Carte("erd-u2-asp1", "114-21", "signes", "Aspect d’une érythrodermie", "multiple", 2,
    "Érythrodermie : signes cliniques ?",
    ["Rougeur diffuse de plus de 90 % du tégument", "Squames", "Œdème du visage", "Chute des cheveux"],
    ["Peau", "Inflammation"],
    "Définition",
    "Érythrodermie : rougeur diffuse de tout le tégument (> 90 %), sans intervalle de peau saine ou avec quelques îlots épargnés, inflammatoire, prurigineuse, avec desquamation (squames fines ou en lambeaux), œdème du visage, chute des cheveux et des ongles, adénopathies.",
    CEDEF, saisie=multiple("+Rougeur diffuse de plus de 90 % du tégument", "+Squames", "+Œdème du visage", "+Chute des cheveux", "Larges intervalles de peau saine", "Atteinte localisée au visage")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("erd-w2-exa1", "114-01", "signes", "Définition d’un exanthème", "truefalse", 2,
    "Exanthème : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Éruption", "Peau"],
    "Définition",
    "Exanthème : éruption cutanée érythémateuse diffuse d’apparition brutale, transitoire. On le décrit selon trois types sémiologiques : morbilliforme, roséoliforme, scarlatiniforme. Il est le plus souvent d’origine infectieuse (virale) ou médicamenteuse. L’énanthème (atteinte muqueuse : Köplik, langue framboisée) accompagne parfois un exanthème.",
    CEDEF, saisie=vrai_faux("V Trois types sémiologiques | Un type sémiologique", "V Souvent viral ou médicamenteux | Souvent auto-immun", "V Énanthème : atteinte muqueuse | Énanthème : atteinte unguéale")))
C(Carte("erd-w2-mor1", "114-19", "signes", "Exanthème morbilliforme", "multiple", 2,
    "Exanthème morbilliforme : caractéristiques ?",
    ["Maculopapules rouges de quelques millimètres", "Intervalles de peau saine", "Extension descendante dans la rougeole", "Légèrement surélevé"],
    ["Enfant", "Éruption"],
    "Aspect",
    "Exanthème morbilliforme : maculopapules rouges de quelques millimètres, légèrement surélevées, pouvant confluer en plaques à contours irréguliers en gardant des intervalles de peau saine. Dans la rougeole, il débute derrière les oreilles et s’étend de façon descendante en 3 jours.",
    CEDEF, saisie=multiple("+Maculopapules rouges de quelques millimètres", "+Intervalles de peau saine", "+Extension descendante dans la rougeole", "+Légèrement surélevé", "Nappes sans intervalle de peau saine", "Vésicules en bouquet")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("erd-x2-adu1", "114-11", "etiologies", "Exanthème de l’adulte", "multiple", 2,
    "Exanthème de l’adulte : causes à évoquer d’emblée ?",
    ["Toxidermie", "Primo-infection VIH", "Syphilis secondaire"],
    ["Éruption", "Adulte"],
    "Conséquences",
    "Devant un exanthème de l’adulte, trois causes sont évoquées systématiquement : toxidermie (arrêt du médicament, recherche de signes de gravité), primo-infection VIH (sérologie combinée avec antigène p24), syphilis secondaire. Une hépatite virale peut aussi débuter par une éruption.",
    CEDEF, saisie=multiple("+Toxidermie", "+Primo-infection VIH", "+Syphilis secondaire", "Rougeole de l’enfant", "Acné")))
C(Carte("erd-x2-ros1", "114-12", "etiologies", "Exanthème roséoliforme", "match", 3,
    "Associer chaque exanthème roséoliforme à son indice.",
    ["Appariement"],
    ["Exanthème", "Enfant"],
    "Indices",
    "Exanthème roséoliforme : roséole (HHV6, éruption à la chute de la fièvre chez le nourrisson), rubéole (adénopathies cervicales postérieures), primo-infection VIH, certaines infections à entérovirus ; les toxidermies peuvent aussi être roséoliformes.",
    CEDEF, saisie=appariement(("Roséole", "Éruption à la chute de la fièvre"), ("Rubéole", "Adénopathies cervicales postérieures"), ("Primo-infection VIH", "Antigène p24"), ("Toxidermie", "Médicament introduit"))))
C(Carte("erd-x2-kaw1", "114-08", "maladies", "Syndrome de Kawasaki", "truefalse", 2,
    "Syndrome de Kawasaki : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Fièvre"],
    "Urgence",
    "Kawasaki : fièvre prolongée d’au moins 5 jours chez un jeune enfant irritable, avec conjonctivite bilatérale, chéilite, langue framboisée, exanthème, œdème puis desquamation des extrémités, adénopathie cervicale. Urgence car risque d’anévrismes coronaires : échocardiographie, immunoglobulines intraveineuses et aspirine.",
    AHA, saisie=vrai_faux("V Fièvre d’au moins 5 jours | Fièvre de 24 heures", "V Anévrismes coronaires | Anévrismes cérébraux", "V Immunoglobulines intraveineuses | Antibiothérapie intraveineuse")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("erd-a3-mes1", "114-09", "prises-en-charge", "Érythrodermie : mesures générales", "multiple", 2,
    "Érythrodermie : mesures de prise en charge ?",
    ["Chambre chauffée", "Apports nutritionnels", "Prévention de la thrombose"],
    ["Peau", "Rougeur"],
    "Mesures",
    "L’érythrodermie est une urgence : hospitalisation, chambre chauffée et maintien au chaud, réhydratation, apports nutritionnels, émollients, prévention de la thrombose, arrêt des médicaments non indispensables ; complications : déshydratation, hypothermie, surinfection, décompensation cardiaque chez le sujet âgé.",
    CEDEF, saisie=multiple("+Chambre chauffée", "+Apports nutritionnels", "+Prévention de la thrombose", "Restriction hydrique", "Bains froids répétés")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("erd-b3-roseo1", "114-10", "germes", "Exanthème subit : virus", "unique", 2,
    "Exanthème subit (roséole) : virus en cause ?",
    ["HHV-6"],
    ["Nourrisson", "Fièvre"],
    "Virus",
    "Exanthème : chez l’enfant surtout viral (les deux grandes causes sont les infections virales et médicamenteuses), plus rarement bactérienne (scarlatine, syndrome de choc toxique) ; chez l’adulte surtout médicamenteux. Exanthème subit (HHV-6) : forte fièvre 3 jours puis éruption à la chute de la fièvre.",
    PILLY, saisie=unique("+HHV-6", "Parvovirus B19", "Virus de la rougeole", "Streptocoque A")))
C(Carte("erd-b3-sys1", "114-06", "complications", "Érythrodermie : complications systémiques", "multiple", 2,
    "Érythrodermie : complications générales ?",
    ["Hypoalbuminémie", "Thromboses veineuses", "Surinfections"],
    ["Peau", "Rougeur"],
    "Complications",
    "L’érythrodermie entraîne des complications générales : déshydratation par pertes cutanées insensibles, hypothermie, pertes protidiques par desquamation (dénutrition, hypoalbuminémie), surinfections, thromboses veineuses, décompensation cardiaque. Le pronostic vital peut être engagé chez le sujet âgé.",
    CEDEF, saisie=multiple("+Hypoalbuminémie", "+Thromboses veineuses", "+Surinfections", "Hypercalcémie", "Polyglobulie")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("erd-d3-esss1", "114-07", "maladies", "Épidermolyse staphylococcique", "multiple", 2,
    "Épidermolyse staphylococcique aiguë : caractéristiques ?",
    ["Muqueuses épargnées", "Bulles stériles", "Érythème douloureux des plis"],
    ["Staphylocoque", "Bulle"],
    "Caractéristiques",
    "L’épidermolyse staphylococcique aiguë (enfant) est due aux toxines exfoliantes d’un staphylocoque doré à partir d’un foyer infectieux (toxine exfoliatrice ciblant la desmogléine 1, clivage sous-corné) : érythème douloureux des plis et péri-orificiel, décollement en linge mouillé, signe de Nikolsky ; muqueuses épargnées, contrairement à la nécrolyse épidermique toxique ; les bulles sont stériles ; antibiothérapie antistaphylococcique intraveineuse.",
    CEDEF, saisie=multiple("+Muqueuses épargnées", "+Bulles stériles", "+Érythème douloureux des plis", "Atteinte muqueuse érosive sévère", "Nécrose de toute l’épaisseur de l’épiderme")))
C(Carte("erd-d3-roug1", "114-16", "prises-en-charge", "Rougeole : prophylaxie post-exposition", "multiple", 2,
    "Contact de rougeole : prophylaxie post-exposition ?",
    ["ROR dans les 72 heures", "Immunoglobulines dans les 6 jours si à risque", "Déclaration obligatoire"],
    ["Rougeole", "Contact"],
    "Prophylaxie",
    "Rougeole : incubation de 10 à 12 jours, phase d’invasion avec fièvre élevée, catarrhe oculonasal, toux, signe de Köplik (petites taches blanches sur fond rouge à la face interne des joues), puis exanthème morbilliforme descendant débutant derrière les oreilles ; contact non immunisé : vaccin ROR dans les 72 heures, immunoglobulines dans les 6 jours chez les sujets à risque (nourrisson < 6 mois, femme enceinte, immunodéprimé) ; déclaration obligatoire.",
    AHA, saisie=multiple("+ROR dans les 72 heures", "+Immunoglobulines dans les 6 jours si à risque", "+Déclaration obligatoire", "Antibioprophylaxie par macrolide", "Vaccin ROR chez la femme enceinte")))
C(Carte("erd-d3-ery1", "114-02", "signes", "Érythrodermie vs exanthème", "truefalse", 2,
    "Érythrodermie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Rougeur"],
    "Définition",
    "Érythrodermie : érythème généralisé (> 90 % de la surface corporelle), sans intervalle de peau saine ou avec quelques îlots épargnés, évoluant depuis au moins quelques jours à semaines, avec desquamation importante et atteinte fréquente des phanères (chute des cheveux, altération des ongles) ; ce n’est pas un exanthème, qui est transitoire.",
    CEDEF, saisie=vrai_faux("V Plus de 90 % de la surface | Plus de 30 % de la surface", "V Durable, quelques jours à semaines | Transitoire en quelques heures", "F Intervalles de peau saine nombreux | Intervalles de peau saine rares")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("erd-e3-ros2", "114-12", "etiologies", "Exanthème roséoliforme : causes", "match", 2,
    "Indice et cause d’exanthème roséoliforme : appariez.",
    ["Appariement"],
    ["Peau", "Éruption"],
    "Causes",
    "Causes principales d’exanthème roséoliforme : exanthème subit (HHV6, nourrisson : fièvre élevée 3 jours puis éruption à la défervescence), rubéole (adénopathies occipitales, arthralgies), primo-infection VIH (syndrome pseudo-grippal, ulcérations, prise de risque), syphilis secondaire (roséole, atteinte palmoplantaire).",
    CEDEF, saisie=appariement(("Éruption à la défervescence chez le nourrisson", "Exanthème subit"), ("Adénopathies occipitales", "Rubéole"), ("Ulcérations buccales après prise de risque", "Primo-infection VIH"), ("Lésions palmoplantaires", "Syphilis secondaire"))))
C(Carte("erd-e3-adu1", "114-11", "biologie", "Exanthème de l’adulte : bilan", "multiple", 2,
    "Exanthème fébrile de l’adulte : examens à ne pas oublier ?",
    ["Sérologie VIH", "Sérologie syphilitique", "Chronologie des médicaments"],
    ["Peau", "Adulte"],
    "Examens",
    "Exanthème de l’adulte : trois causes à évoquer systématiquement : toxidermie (chronologie médicamenteuse), primo-infection VIH (sérologie de 4e génération ± charge virale ARN), syphilis secondaire (sérologie TPHA-VDRL ou test tréponémique) ; NFS (syndrome mononucléosique, éosinophilie), bilan hépatique.",
    CEDEF, saisie=multiple("+Sérologie VIH", "+Sérologie syphilitique", "+Chronologie des médicaments", "Sérologie de la rubéole isolée", "Dosage de la TSH")))
C(Carte("erd-e3-scar2", "114-18", "signes", "Scarlatine : signes", "multiple", 2,
    "Scarlatine : signes caractéristiques ?",
    ["Langue framboisée", "Pâleur péribuccale", "Accentuation aux plis"],
    ["Peau", "Gorge"],
    "Signes",
    "Scarlatine (streptocoque A sécréteur de toxine érythrogène) : début brutal, fièvre, angine, exanthème scarlatiniforme débutant au tronc et aux plis (signe de Pastia), visage rouge avec pâleur péribuccale, langue blanche puis framboisée (dépapillée de la pointe vers la base en quelques jours), desquamation en lambeaux des extrémités ; traitement : amoxicilline.",
    CEDEF, saisie=multiple("+Langue framboisée", "+Pâleur péribuccale", "+Accentuation aux plis", "Signe de Köplik", "Vésicules")))
C(Carte("erd-e3-meg1", "114-22", "complications", "Parvovirus B19 : terrains", "match", 2,
    "Terrain et complication du parvovirus B19 : appariez.",
    ["Appariement"],
    ["Virus", "Érythème"],
    "Complications",
    "Mégalérythème épidémique (parvovirus B19) : enfant, joues rouges en paire de gifles puis éruption en dentelle des membres ; adulte : arthralgies, polyarthrite aiguë ; terrains à risque : femme enceinte (anasarque fœtale par anémie), hémolyse chronique (drépanocytose : crise aplasique), immunodéprimé (érythroblastopénie chronique).",
    CEDEF, saisie=appariement(("Femme enceinte", "Anasarque fœtale"), ("Drépanocytose", "Crise aplasique"), ("Immunodéprimé", "Érythroblastopénie chronique"), ("Adulte", "Polyarthrite aiguë"))))

# --- couverture 2026-12 (vague 39) ---
C(Carte("erd-g3-ery1", "114-09", "etiologies", "Érythrodermie : causes", "multiple", 2,
    "Érythrodermie : principales causes ?",
    ["Psoriasis", "Toxidermie", "Syndrome de Sézary"],
    ["Peau", "Urgence"],
    "Causes",
    "Érythrodermie : érythème généralisé (> 90 % de la surface) ; causes : dermatoses préexistantes (psoriasis, eczéma), toxidermie (DRESS), lymphome T cutané (syndrome de Sézary), gale profuse ; urgence : hospitalisation, réhydratation, réchauffement, arrêt des médicaments suspects.",
    CEDEF, saisie=multiple("+Psoriasis", "+Toxidermie", "+Syndrome de Sézary", "Vitiligo", "Acné")))
C(Carte("erd-g3-ex1", "114-10", "maladies", "Exanthème : rougeole", "multiple", 2,
    "Rougeole : signes ?",
    ["Signe de Köplik", "Éruption descendante", "Catarrhe oculo-nasal"],
    ["Enfant", "Éruption"],
    "Signes",
    "Rougeole (paramyxovirus) : incubation 10-12 jours, phase d’invasion (fièvre, catarrhe oculo-nasal, toux, signe de Köplik), puis éruption maculopapuleuse descendante débutant derrière les oreilles ; maladie à déclaration obligatoire ; complications : pneumonie, encéphalite ; prévention : vaccination ROR.",
    PILLY, saisie=multiple("+Signe de Köplik", "+Éruption descendante", "+Catarrhe oculo-nasal", "Éruption à la défervescence", "Langue framboisée")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("erd-h3-cplx1", "114-06", "complications", "Érythrodermie : complications", "multiple", 2,
    "Érythrodermie : quelles complications générales craindre ?",
    ["Déshydratation par pertes insensibles", "Insuffisance cardiaque à haut débit", "Dénutrition"],
    ["Peau", "Rougeur"],
    "Systémique",
    "Érythrodermie : déshydratation par pertes insensibles cutanées, pertes protidiques par desquamation et exsudation (dénutrition), hypothermie, insuffisance cardiaque à haut débit, surinfections ; pronostic vital engagé chez le sujet âgé.",
    CEDEF, saisie=multiple("+Déshydratation par pertes insensibles", "+Insuffisance cardiaque à haut débit", "+Dénutrition", "Polyglobulie", "Hypertension intracrânienne")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("erd-i3-pho1", "114-21", "signes", "Érythrodermie : aspect", "truefalse", 1,
    "Érythrodermie à l’examen : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Rougeur"],
    "Aspect",
    "L’érythrodermie touche au moins 90 % de la surface cutanée, sans intervalle de peau saine ou avec quelques îlots épargnés, évoluant depuis plusieurs semaines, avec desquamation importante (fine ou en lambeaux), ectropion, altération des ongles et des phanères.",
    CEDEF, saisie=vrai_faux("V Au moins 90 % de la surface cutanée | Au moins 30 % de la surface cutanée", "V Desquamation possible en lambeaux | Desquamation absente en règle", "F Évolution de quelques heures | Évolution de plusieurs semaines")))
C(Carte("erd-i3-exan1", "114-03", "signes", "Exanthèmes : trois types", "match", 2,
    "Associer chaque type d’exanthème à sa description",
    ["Appariement"],
    ["Peau", "Éruption"],
    "Types",
    "Exanthème roséoliforme : petites macules rosées pâles peu nombreuses (exanthème subit) ; morbilliforme : maculopapules légèrement en relief pouvant confluer en plaques avec intervalles de peau saine (rougeole) ; scarlatiniforme : érythème en nappe sans intervalle sain, prédominant aux plis, suivi d’une desquamation en lambeaux.",
    CEDEF, saisie=appariement(("Roséoliforme", "Macules rosées pâles peu nombreuses"), ("Morbilliforme", "Maculopapules confluentes"), ("Scarlatiniforme", "Nappe sans intervalle sain"))))
C(Carte("erd-i3-roug1", "114-16", "maladies", "Rougeole : évocation", "truefalse", 2,
    "Rougeole, incubation, Koplik et début de l’éruption : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fièvre", "Éruption"],
    "Rougeole",
    "Rougeole : incubation de 10 à 12 jours ; phase d’invasion avec fièvre élevée, catarrhe oculo-nasal, toux, signe de Koplik (petites taches blanches sur fond rouge à la face interne des joues), pathognomonique de la rougeole en phase d’invasion ; puis exanthème morbilliforme descendant débutant derrière les oreilles ; immunoglobulines dans les 6 jours chez les sujets à risque.",
    PILLY, saisie=vrai_faux("V Koplik pathognomonique | Koplik banal", "V Éruption débutant derrière les oreilles | Éruption débutant aux pieds", "F Incubation de 2 jours | Incubation de 10 à 12 jours")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("erd-j3-scar1", "114-20", "signes", "Exanthème scarlatiniforme", "multiple", 2,
    "Exanthème scarlatiniforme : caractéristiques ?",
    ["Nappes rouges sans intervalle de peau saine", "Accentuation aux plis de flexion", "Desquamation en lambeaux des paumes"],
    ["Peau", "Enfant"],
    "Scarlatiniforme",
    "Exanthème scarlatiniforme : grandes nappes érythémateuses rouge vif sans intervalle de peau saine, granité, prédominant aux plis de flexion où elles forment des lignes plus foncées, épargnant souvent le pourtour de la bouche, desquamation secondaire en lambeaux notamment aux paumes ; la rougeole desquame finement.",
    CEDEF, saisie=multiple("+Nappes rouges sans intervalle de peau saine", "+Accentuation aux plis de flexion", "+Desquamation en lambeaux des paumes", "Maculopapules séparées par de la peau saine", "Vésicules ombiliquées")))
C(Carte("erd-j3-morb1", "114-19", "signes", "Exanthème morbilliforme", "truefalse", 1,
    "Exanthème morbilliforme : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Fièvre"],
    "Morbilliforme",
    "Exanthème morbilliforme : maculopapules rouges pouvant confluer en plaques à contours irréguliers en gardant des intervalles de peau saine ; l’éruption de la rougeole débute derrière les oreilles et s’étend de façon descendante en 3 jours.",
    CEDEF, saisie=vrai_faux("V Intervalles de peau saine | Nappes sans intervalle de peau saine", "V Rougeole : début derrière les oreilles | Rougeole : début aux pieds", "F Extension ascendante dans la rougeole | Extension descendante dans la rougeole")))
C(Carte("erd-j3-morb2", "114-13", "etiologies", "Exanthème morbilliforme : causes", "multiple", 2,
    "Exanthème morbilliforme : principales causes ?",
    ["Rougeole", "Toxidermie maculopapuleuse", "Dengue"],
    ["Peau", "Virus"],
    "Causes",
    "Principales causes d’exanthème morbilliforme : rougeole (éruption descendante, Köplik), autres infections virales (EBV, HHV6, parvovirus, entérovirus, arboviroses comme la dengue ; la rubéole peut aussi être morbilliforme), exanthème maculopapuleux médicamenteux (la forme de toxidermie la plus fréquente, en particulier sous amoxicilline au cours d’une mononucléose).",
    CEDEF, saisie=multiple("+Rougeole", "+Toxidermie maculopapuleuse", "+Dengue", "Impétigo", "Varicelle")))
C(Carte("erd-j3-scar2", "114-14", "etiologies", "Exanthème scarlatiniforme : causes", "match", 2,
    "Associer chaque cause d’exanthème scarlatiniforme à son indice",
    ["Appariement"],
    ["Peau", "Toxine"],
    "Causes",
    "Les deux causes principales d’exanthème scarlatiniforme sont la scarlatine (streptocoque A sécréteur de toxine érythrogène : angine, langue framboisée, éruption des plis) et le syndrome de choc toxique staphylococcique (hypotension, défaillances viscérales) ; aussi épidermolyse staphylococcique au début, Kawasaki, toxidermie.",
    PILLY, saisie=appariement(("Scarlatine", "Langue framboisée"), ("Choc toxique staphylococcique", "Hypotension et défaillances"), ("Maladie de Kawasaki", "Fièvre de plus de 5 jours"))))

# --- couverture 2026-12 (vague 44) ---
C(Carte("erd-l3-exa1", "114-10", "etiologies", "Exanthème : principales causes", "truefalse", 2,
    "Causes d’exanthème : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Éruption", "Peau"],
    "Causes",
    "Les deux grandes causes d’exanthème sont les infections virales (enfant) et les médicaments (adulte) : l’interrogatoire précise toute prise médicamenteuse dans les semaines précédentes ; rougeole : éruption maculopapuleuse descendante débutant derrière les oreilles ; roséole (nourrisson de 6 mois à 2 ans) : forte fièvre 3 jours puis éruption à la chute de la fièvre ; causes bactériennes : scarlatine, syndrome de choc toxique.",
    CEDEF, saisie=vrai_faux("V Adulte : cause médicamenteuse fréquente | Adulte : cause médicamenteuse exceptionnelle", "V Roséole : éruption à la chute de la fièvre | Roséole : éruption avant la fièvre", "F Rougeole : éruption ascendante débutant aux pieds | Rougeole : éruption descendante débutant derrière les oreilles")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("erd-m3-ery1", "114-09", "prises-en-charge", "Érythrodermie : urgence", "multiple", 2,
    "Érythrodermie aux urgences : que faire d’emblée ?",
    ["Arrêt des médicaments récents non indispensables", "Maintien au chaud", "Bilan hépatique"],
    ["Peau", "Rouge"],
    "Urgence",
    "L’érythrodermie est une urgence : la perte de la fonction barrière expose à la déshydratation, à l’hypothermie, aux infections et à la décompensation cardiaque chez le sujet âgé ; prise en charge : hospitalisation, arrêt de tout médicament non indispensable introduit récemment, maintien au chaud, apports hydroélectrolytiques, émollients, traitement d’une infection, bilan étiologique (NFS, éosinophiles, bilan hépatique, biopsie) ; causes : toxidermie (DRESS), psoriasis, eczéma, lymphome cutané.",
    CEDEF, saisie=multiple("+Arrêt des médicaments récents non indispensables", "+Maintien au chaud", "+Bilan hépatique", "Corticothérapie générale d’emblée", "Bains chauds prolongés")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("erd-n3-mor1", "114-13", "etiologies", "Exanthème morbilliforme : causes", "multiple", 2,
    "Exanthème morbilliforme : causes principales ?",
    ["Rougeole", "Toxidermie", "Primo-infection VIH", "Mononucléose sous amoxicilline"],
    ["Éruption", "Fièvre"],
    "Morbilliforme",
    "Principales causes d’exanthème morbilliforme : rougeole (éruption descendante, signe de Köplik), exanthème maculopapuleux médicamenteux (toxidermie, en particulier sous amoxicilline au cours d’une mononucléose), mononucléose infectieuse, primo-infection VIH et d’autres infections virales (entérovirus, parvovirus B19, HHV6) ; la rubéole peut aussi être morbilliforme.",
    CEDEF, saisie=multiple("+Rougeole", "+Toxidermie", "+Primo-infection VIH", "+Mononucléose sous amoxicilline", "Scarlatine", "Urticaire au froid")))
C(Carte("erd-n3-sca1", "114-14", "etiologies", "Exanthème scarlatiniforme : causes", "truefalse", 2,
    "Exanthème scarlatiniforme : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Éruption", "Toxines"],
    "Scarlatiniforme",
    "Les deux causes principales d’exanthème scarlatiniforme sont la scarlatine (streptocoque A sécréteur de toxine érythrogène : angine, langue framboisée, éruption des plis, desquamation en larges lambeaux) et les toxidermies ; aussi choc toxique staphylococcique et épidermolyse staphylococcique au début, maladie de Kawasaki.",
    CEDEF, saisie=vrai_faux("V Langue framboisée dans la scarlatine | Signe de Köplik dans la scarlatine", "V Streptocoque A toxinogène | Méningocoque toxinogène", "F Éruption épargnant les plis | Éruption prédominant aux plis")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("erd-o3-ery1", "114-09", "complications", "Érythrodermie : complications", "multiple", 2,
    "Érythrodermie : complications à redouter ?",
    ["Déshydratation", "Hypothermie", "Sepsis", "Décompensation cardiaque"],
    ["Peau", "Urgence"],
    "Urgence",
    "L’érythrodermie (érythème généralisé > 90 % de la surface) est une urgence dermatologique : la perte de la fonction barrière expose à la déshydratation, aux troubles hydroélectrolytiques (fonction rénale), à l’hypothermie, aux surinfections et sepsis, à la dénutrition, à la décompensation cardiaque chez le sujet âgé ; bilan : hémogramme avec recherche de cellules de Sézary, biopsie ; hospitalisation, traitement d’une infection, émollients.",
    CEDEF, saisie=multiple("+Déshydratation", "+Hypothermie", "+Sepsis", "+Décompensation cardiaque", "Polyglobulie", "Hyperthermie maligne peropératoire")))
C(Carte("erd-o3-exa1", "114-10", "etiologies", "Exanthème : causes infantiles", "match", 2,
    "Associer chaque exanthème de l’enfant à son agent",
    ["Appariement"],
    ["Éruption", "Enfant"],
    "Causes",
    "Les deux grandes causes d’exanthème sont les infections virales (première cause chez l’enfant) et les médicaments (l’interrogatoire précise toute prise médicamenteuse dans les semaines précédentes) ; rougeole (incubation 10-12 jours, maladie à déclaration obligatoire), exanthème subit (HHV-6 : forte fièvre 3 jours puis éruption), mégalérythème épidémique (parvovirus B19 : joues souffletées), rubéole ; causes bactériennes d’exanthème : scarlatine, syndrome de choc toxique.",
    CEDEF, saisie=appariement(("Fièvre 3 jours puis éruption à la défervescence", "HHV-6"), ("Joues souffletées", "Parvovirus B19"), ("Signe de Köplik", "Rougeole"), ("Langue framboisée", "Streptocoque A"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("erd-q3-def1", "114-09", "seuils", "Érythrodermie : définition", "unique", 2,
    "Érythrodermie : surface cutanée atteinte retenue dans la définition ?",
    ["Plus de 90 %"],
    ["Peau", "Urgence"],
    "Seuil",
    "Érythrodermie : érythème généralisé > 90 % de la surface cutanée, souvent squameux ; c’est une urgence dermatologique (hypothermie, déshydratation, dénutrition, infections, décompensation cardiaque) : hospitalisation, réchauffement, apports hydroélectrolytiques, émollients, traitement d’une infection, arrêt des médicaments suspects.",
    CEDEF, saisie=unique("+Plus de 90 %", "Plus de 30 %", "Plus de 50 %", "Plus de 10 %")))
C(Carte("erd-q3-rou1", "114-10", "seuils", "Rougeole : incubation", "unique", 2,
    "Rougeole : durée d’incubation ?",
    ["10 à 12 jours"],
    ["Éruption", "Virus"],
    "Incubation",
    "Exanthèmes : causes virales le plus souvent chez l’enfant (rougeole : incubation 10-12 jours, catarrhe oculo-respiratoire, signe de Köplik, maladie à déclaration obligatoire ; rubéole ; exanthème subit ; mégalérythème) ; chez l’adulte, penser aux médicaments et à la primo-infection VIH ; causes bactériennes : scarlatine, syndrome de choc toxique.",
    SPF, saisie=unique("+10 à 12 jours", "2 à 3 jours", "3 à 4 semaines", "6 à 8 semaines")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("erd-r3-bio1", "114-09", "biologie", "Érythrodermie : bilan initial", "multiple", 2,
    "Érythrodermie : bilan biologique initial ?",
    ["Ionogramme et fonction rénale", "Albuminémie", "NFS avec éosinophiles", "Hémocultures si fièvre"],
    ["Peau", "Urgence"],
    "Bilan",
    "L’érythrodermie est une urgence dermatologique : hospitalisation, réchauffement, apports hydro-électrolytiques et nutritionnels, émollients, arrêt des médicaments suspects, traitement d’une infection ; bilan : NFS (éosinophilie, cellules de Sézary), ionogramme et fonction rénale, albuminémie, bilan hépatique, hémocultures si fièvre, biopsie cutanée.",
    CEDEF, saisie=multiple("+Ionogramme et fonction rénale", "+Albuminémie", "+NFS avec éosinophiles", "+Hémocultures si fièvre", "Sérologie de Lyme", "Dosage des IgE spécifiques alimentaires")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("erd-t3-prp1", "114-17", "etiologies", "Érythrodermie : cause rare", "unique", 2,
    "Érythrodermie de l’adulte : cause dermatologique rare ?",
    ["Pityriasis rubra pilaire"],
    ["Peau", "Rougeur"],
    "Cause",
    "Causes d’érythrodermie de l’adulte : dermatoses préexistantes généralisées (psoriasis, eczéma), plus rarement pityriasis rubra pilaire ; toxidermies (DRESS : l’interrogatoire médicamenteux est essentiel) ; lymphome T cutané (syndrome de Sézary) ; une part reste idiopathique.",
    CEDEF, saisie=unique("+Pityriasis rubra pilaire", "Acné rosacée", "Vitiligo", "Mélasma centro-facial du visage")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-114-01", "114-07", "mecanismes", "Épidermolyse staphylococcique", "unique", 7,
    "Épidermolyse staphylococcique : où se fait le clivage ?",
    ["Épiderme superficiel"],
    ["Cicatrisation sans trace", "Desmogléine 1"],
    "Mécanisme",
    "Le décollement est superficiel, à l’inverse de la nécrolyse épidermique, plus profonde.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Épiderme superficiel", "Derme profond", "Hypoderme", "Jonction dermo-épidermique")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-114-02", "114-03", "signes", "Exanthèmes", "unique", 7,
    "Exanthème scarlatiniforme : quel toucher de peau ?",
    ["Rugueux, granité"],
    ["Sans peau saine", "Plis plus marqués"],
    "Sémiologie",
    "Desquamation en doigt de gant.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Rugueux, granité", "Lisse et froid", "Cartonné", "Gras")))
C(Carte("v70-114-03", "114-06", "complications", "Érythrodermie", "unique", 7,
    "Érythrodermie : quelle insuffisance cardiaque ?",
    ["À débit élevé"],
    ["Vasodilatation cutanée", "Sujet âgé"],
    "Complication",
    "Pertes protéiques associées.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+À débit élevé", "Par tamponnade", "Par sténose aortique", "Par infarctus")))
C(Carte("v70-114-04", "114-07", "medicaments", "Épidermolyse staphylococcique", "unique", 7,
    "Épidermolyse staphylococcique du nourrisson : quel traitement ?",
    ["Antibiotique antistaphylococcique intraveineux"],
    ["Oxacilline ou céfazoline", "Soins locaux"],
    "Repère",
    "Corticoïdes contre-indiqués.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Antibiotique antistaphylococcique intraveineux", "Corticoïde oral", "Aciclovir", "Immunoglobulines seules")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-114-05", "114-02", "medicaments", "Érythrodermie", "unique", 7,
    "Érythrodermie : quelle prise en charge d’emblée ?",
    ["Hospitalisation"],
    ["Réhydrater, réchauffer", "Dermocorticoïdes"],
    "Traitement",
    "Arrêter les médicaments suspects.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Hospitalisation", "Exposition solaire", "Consultation à un mois", "Vaccination")))
C(Carte("v70-114-06", "114-08", "complications", "Kawasaki", "unique", 7,
    "Kawasaki : dans quel délai donner les immunoglobulines ?",
    ["Avant le 10e jour"],
    ["2 g/kg", "Aspirine associée"],
    "Échéance",
    "Diminue les anévrismes.",
    ("McCrindle BW et al. Diagnosis, treatment, and long-term management of Kawasaki disease. Circulation 2017;135:e927-99", "https://doi.org/10.1161/CIR.0000000000000484"), saisie=unique("+Avant le 10e jour", "Après 6 semaines", "Avant la 2e heure", "Après le 21e jour")))
C(Carte("v70-114-07", "114-12", "signes", "Exanthèmes", "unique", 7,
    "Rubéole : quels ganglions la font évoquer ?",
    ["Occipitaux"],
    ["Fièvre modérée", "Éruption pâle fugace"],
    "Sémiologie",
    "Éviction non obligatoire.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Occipitaux", "Inguinaux", "Épitrochléens", "Axillaires")))
C(Carte("v70-114-08", "114-13", "signes", "Exanthèmes", "unique", 7,
    "Rougeole : combien de jours dure la phase catarrhale ?",
    ["2 à 4 jours"],
    ["Toux, nez, yeux", "Contagion maximale"],
    "Durée",
    "Éruption derrière les oreilles d’abord.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+2 à 4 jours", "1 heure", "3 semaines", "10 à 15 jours")))
C(Carte("v70-114-09", "114-19", "etiologies", "Exanthèmes", "unique", 7,
    "Exanthème morbilliforme après amoxicilline dans une angine : quel virus ?",
    ["EBV"],
    ["Non allergique le plus souvent", "Adénopathies"],
    "Microbiologie",
    "Pas d’étiquette d’allergie.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+EBV", "HPV", "Rotavirus", "VRS")))
C(Carte("v70-114-10", "114-20", "etiologies", "Exanthèmes", "unique", 7,
    "Nappes rouges scarlatiniformes et hypotension chez une femme réglée : quelle cause ?",
    ["Choc toxique staphylococcique"],
    ["Tampon", "Toxine TSST-1"],
    "Étiologie",
    "Desquamation à J10.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Choc toxique staphylococcique", "Rubéole", "Syphilis", "Dengue")))
C(Carte("v71-114-01", "114-19", "signes", "Rougeurs confluentes", "unique", 5,
    "Taches rouges qui se rejoignent, peau saine entre elles : quel type d’éruption ?",
    ["Morbilliforme"],
    ["Modèle : rougeole", "Médicaments aussi"],
    "Type",
    "La forme scarlatiniforme, elle, ne laisse aucun intervalle de peau saine.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Morbilliforme", "Scarlatiniforme", "Roséoliforme", "Vésiculeuse")))
C(Carte("v71-114-02", "114-19", "etiologies", "Virus et pénicilline", "unique", 4,
    "Quel virus fait apparaître une éruption quand on donne de l’amoxicilline ?",
    ["EBV"],
    ["Mononucléose", "Pas une vraie allergie"],
    "Virus",
    "L’éruption survient chez une grande partie des patients et n’interdit pas l’antibiotique plus tard.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+EBV", "CMV", "Rougeole", "Parvovirus B19")))
C(Carte("v71-114-03", "114-07", "mecanismes", "Un poison venu du nez", "unique", 3,
    "Peau ébouillantée d’un nourrisson sans germe dans les bulles : qu’est-ce qui décolle l’épiderme ?",
    ["Toxine exfoliatrice"],
    ["Cible la desmogléine 1", "Bulles stériles"],
    "Cause",
    "Le foyer est souvent nasal, ombilical ou conjonctival.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Toxine exfoliatrice", "Complexes immuns", "Virus herpès", "Mastocytes activés")))
C(Carte("v71-114-04", "114-07", "medicaments", "Peau décollée d’un petit", "unique", 3,
    "SSSS du nourrisson : quelle prescription hospitalière ?",
    ["Antibiotique antistaphylococcique intraveineux"],
    ["Cloxacilline", "Soins doux de peau"],
    "Prescription",
    "Les corticoïdes sont contre-indiqués.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Antibiotique antistaphylococcique intraveineux", "Corticoïde à forte dose", "Aciclovir par voie orale", "Immunoglobulines et plasmaphérèse")))
C(Carte("v71-114-05", "114-16", "signes", "Avant même l’éruption", "unique", 2,
    "Rougeole avant l’éruption : que voit-on en face des molaires ?",
    ["Taches blanches jugales"],
    ["Pathognomonique", "Petits grains sur fond rouge"],
    "Aspect",
    "Elles précèdent l’éruption de un à deux jours.",
    ("CMIT · E. Pilly, ECN Pilly, exanthèmes infectieux", "https://www.infectiologie.com"), saisie=unique("+Taches blanches jugales", "Ulcérations profondes", "Langue framboisée", "Vésicules du voile")))
C(Carte("v71-114-06", "114-03", "signes", "Comme un coup de soleil granuleux", "unique", 1,
    "Rougeur diffuse sans peau saine, plis plus rouges : quel type d’exanthème ?",
    ["Scarlatiniforme"],
    ["Peau râpeuse", "Desquamation en doigt de gant"],
    "Type",
    "Les mains pèlent en doigt de gant.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Scarlatiniforme", "Morbilliforme", "Roséoliforme", "Vésiculeux")))
C(Carte("v71-114-07", "114-03", "signes", "Du papier de verre", "unique", 1,
    "Scarlatine : que sent la main posée sur la peau ?",
    ["Rugueux, granité"],
    ["Papier de verre", "Plis rouges"],
    "Toucher",
    "On le compare à du papier de verre.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Rugueux, granité", "Lisse et froid", "Cartonné, infiltré", "Moite et souple")))
C(Carte("v71-114-08", "114-02", "seuils", "Plus de blanc nulle part", "unique", 1,
    "Peau rouge de la tête aux pieds depuis des semaines : quelle étendue définit une érythrodermie ?",
    ["Érythème diffus > 90 %, durable"],
    ["Squames", "Prurit et frissons"],
    "Définition",
    "Elle s’accompagne de squames, de prurit et de frissons.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Érythème diffus > 90 %, durable", "Érythème du seul visage", "Érythème de 30 %, fugace", "Bulles sur 50 % du corps")))
C(Carte("v71-114-09", "114-02", "prises-en-charge", "La peau ne protège plus", "unique", 1,
    "Pertes d’eau, de chaleur et de protéines par une peau rouge généralisée : où soigner ?",
    ["Hospitalisation"],
    ["Hypothermie, sepsis", "Émollients et bilan"],
    "Lieu",
    "Les pertes hydriques et le sepsis menacent.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Hospitalisation", "Consultation dans un mois", "Hôpital de jour", "Téléconsultation")))
C(Carte("v71-114-10", "114-17", "sante-publique", "Sans cause retrouvée", "unique", 3,
    "Rougeur de plus de 90 % du corps, bilan complet négatif : quelle fréquence de ces formes ?",
    ["10 à 20 %"],
    ["Suivi et nouvelles biopsies", "Lymphome cutané révélé plus tard"],
    "Proportion",
    "On répète les biopsies, car un lymphome peut se révéler.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+10 à 20 %", "1 à 2 %", "60 à 70 %", "80 à 90 %")))
C(Carte("v71-114-11", "114-17", "maladies", "Des îlots de peau saine", "unique", 3,
    "Érythrodermie orangée laissant des îlots clairs, paumes épaissies : quelle dermatose rare ?",
    ["Pityriasis rubra pilaire"],
    ["Kératose folliculaire", "Kératodermie jaune des paumes"],
    "Dermatose",
    "Les follicules forment des papules râpeuses.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Pityriasis rubra pilaire", "Pityriasis rosé de Gibert", "Pityriasis versicolor", "Lichen plan érosif")))
C(Carte("v71-114-12", "114-20", "signes", "Rugueux comme du papier de verre", "unique", 1,
    "Toxine streptococcique et éruption diffuse rouge vif : comment qualifier l’exanthème ?",
    ["Scarlatiniforme"],
    ["Peau granitée", "Plis plus rouges"],
    "Type",
    "Il n’y a pas d’intervalle de peau saine.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Scarlatiniforme", "Roséoliforme", "Vésiculeux", "Morbilliforme")))
C(Carte("v71-114-13", "114-20", "signes", "La peau tombe comme un gant", "unique", 2,
    "Quinzième jour d’une infection à toxine érythrogène : comment pèlent les doigts ?",
    ["En lambeaux"],
    ["Mains et pieds", "Deuxième semaine"],
    "Desquamation",
    "Celle de la rougeole est fine.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+En lambeaux", "En fine poudre", "En squames grasses", "Sans desquamation")))
C(Carte("v71-114-14", "114-20", "maladies", "Un tampon oublié", "unique", 2,
    "Érythrodermie fébrile et collapsus pendant les règles : quelle maladie ?",
    ["Choc toxique staphylococcique"],
    ["TSST-1", "Atteinte de plusieurs organes"],
    "Toxi-infection",
    "La toxine TSST-1 agit comme superantigène.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Choc toxique staphylococcique", "Choc septique à méningocoque", "Syndrome sérotoninergique", "Rubéole compliquée")))
C(Carte("v71-114-15", "114-01", "signes", "Rouge partout, puis plus rien", "unique", 1,
    "Quel type de lésion partagent rougeole, rubéole et scarlatine ?",
    ["Érythème diffus brutal et transitoire"],
    ["S’efface à la vitropression", "Fièvre fréquente"],
    "Lésion",
    "On parle d’exanthème.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Érythème diffus brutal et transitoire", "Bulles tendues persistantes", "Papules chroniques", "Nodules profonds")))
C(Carte("v71-114-16", "114-01", "signes", "Regarder aussi la bouche", "unique", 1,
    "Koplik, langue framboisée, gorge rouge : quel terme désigne ces signes ?",
    ["Éruption des muqueuses"],
    ["Abaisse-langue", "Précède parfois les signes cutanés"],
    "Terme",
    "On l’appelle énanthème.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Éruption des muqueuses", "Éruption des plis", "Éruption des paumes", "Éruption du cuir chevelu")))
C(Carte("v71-114-17", "114-08", "prises-en-charge", "Protéger les coronaires à temps", "unique", 2,
    "Kawasaki : jusqu’à quel jour de fièvre les immunoglobulines préviennent-elles l’anévrisme ?",
    ["Avant le 10e jour"],
    ["2 g/kg en une perfusion", "Aspirine associée"],
    "Limite",
    "Le risque d’anévrisme passe de 25 à 4 %.",
    ("McCrindle BW et al. Diagnosis, treatment, and long-term management of Kawasaki disease. Circulation 2017;135:e927-99", "https://doi.org/10.1161/CIR.0000000000000484"), saisie=unique("+Avant le 10e jour", "Avant le 2e jour", "Avant le 30e jour", "Avant le 60e jour")))
C(Carte("v71-114-18", "114-10", "germes", "Presque toujours la même famille", "unique", 1,
    "Enfant fébrile, éruption maculeuse, vacciné : quelle cause est la plus probable ?",
    ["Infection virale"],
    ["Guérison spontanée", "Bon état général"],
    "Cause",
    "Chez l’adulte, les médicaments sont plus souvent en cause.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Infection virale", "Allergie alimentaire", "Toxidermie grave", "Infection fongique")))
C(Carte("v71-114-19", "114-10", "maladies", "L’exception bactérienne", "unique", 1,
    "Streptocoque A et éruption granitée : quelle maladie de l’enfant ?",
    ["Scarlatine"],
    ["Langue framboisée", "Amoxicilline"],
    "Maladie",
    "L’exanthème laisse une desquamation en doigt de gant.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Scarlatine", "Roséole", "Rubéole", "Varicelle")))
C(Carte("v71-114-20", "114-10", "sante-publique", "Une dizaine de jours", "unique", 2,
    "Contact avec un cas de rougeole : quand guetter la fièvre ?",
    ["10 à 12 jours"],
    ["Vaccin dans les 72 heures", "Contagieux avant l’éruption"],
    "Délai",
    "L’éruption apparaît environ quatorze jours après le contage.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+10 à 12 jours", "1 à 2 jours", "30 à 40 jours", "3 à 4 jours")))
C(Carte("v71-114-21", "114-18", "signes", "Une langue de framboise", "unique", 1,
    "Langue qui pèle puis devient framboisée, joues rouges : quelle maladie ?",
    ["Scarlatine"],
    ["Streptocoque A", "Pâleur autour de la bouche"],
    "Maladie",
    "Un TDR positif de la gorge confirme le germe.",
    ("CMIT · E. Pilly, ECN Pilly, exanthèmes infectieux", "https://www.infectiologie.com"), saisie=unique("+Scarlatine", "Syndrome de Kawasaki", "Candidose", "Érythème polymorphe")))
C(Carte("v71-114-22", "114-21", "maladies", "Rouge de la tête aux pieds", "unique", 2,
    "Peau entièrement rouge et squameuse depuis un mois, frissons : quel diagnostic ?",
    ["Érythrodermie"],
    ["Adénopathies", "Psoriasis ou lymphome"],
    "Diagnostic",
    "Une biopsie cherche la cause.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Érythrodermie", "Exanthème viral", "Érysipèle étendu", "Urticaire généralisée")))
C(Carte("v71-114-23", "114-21", "signes", "Elle dure, elle", "unique", 2,
    "Exanthème ou érythrodermie : quel caractère évolutif oriente vers la seconde ?",
    ["Durée de plusieurs semaines"],
    ["Chronicité", "Squames abondantes"],
    "Caractère",
    "Un exanthème viral guérit en moins de dix jours.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Durée de plusieurs semaines", "Disparition en deux jours", "Évolution par poussées horaires", "Début après le bain")))
C(Carte("v71-114-24", "114-21", "seuils", "Presque toute la peau", "unique", 1,
    "Érythrodermie : quelle fraction minimale du tégument est touchée ?",
    ["≥ 90 %"],
    ["Presque aucun intervalle sain", "Règle des neuf"],
    "Fraction",
    "La paume du patient représente 1 % de surface.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+≥ 90 %", "≥ 10 %", "≥ 30 %", "≥ 50 %")))
C(Carte("v71-114-25", "114-22", "maladies", "Les joues d’abord", "unique", 1,
    "Joues écarlates puis dentelle rose des bras à 6 ans : quelle maladie ?",
    ["Mégalérythème épidémique"],
    ["Cinquième maladie", "Réapparaît à la chaleur"],
    "Maladie",
    "L’enfant n’est plus contagieux au stade éruptif.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Mégalérythème épidémique", "Scarlatine", "Rubéole", "Roséole")))
C(Carte("v71-114-26", "114-22", "germes", "Danger pour la drépanocytose", "unique", 2,
    "Quel virus bloque les érythroblastes et donne des joues rouges ?",
    ["Parvovirus B19"],
    ["Anasarque fœtale", "Crise érythroblastopénique"],
    "Virus",
    "Une femme enceinte exposée doit contrôler sa sérologie.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Parvovirus B19", "Entérovirus", "Herpèsvirus 6", "Adénovirus")))
C(Carte("v71-114-27", "114-09", "prises-en-charge", "Ne pas la laisser chez elle", "unique", 1,
    "Érythrodermie fébrile du sujet âgé : quelle décision prendre d’emblée ?",
    ["Hospitalisation"],
    ["Pertes hydriques", "Chambre chauffée"],
    "Décision",
    "On corrige les pertes et on arrête les médicaments suspects.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Hospitalisation", "Contrôle dans un mois", "Puvathérapie en ville", "Corticoïde oral au domicile")))
C(Carte("v71-114-28", "114-05", "maladies", "Un antibiotique révélateur", "unique", 2,
    "Angine de l’adolescent, éruption après amoxicilline, rate palpable : quel diagnostic ?",
    ["Mononucléose infectieuse"],
    ["EBV", "Grands lymphocytes bleus"],
    "Diagnostic",
    "Ce n’est pas une allergie, la pénicilline reste permise.",
    ("CMIT · E. Pilly, ECN Pilly, exanthèmes infectieux", "https://www.infectiologie.com"), saisie=unique("+Mononucléose infectieuse", "Allergie à la pénicilline", "Scarlatine", "Diphtérie")))
C(Carte("v71-114-29", "114-12", "signes", "Des ganglions derrière la tête", "unique", 2,
    "Éruption pâle et fugace d’un jour : quels ganglions palper pour la rubéole ?",
    ["Occipitaux"],
    ["Nuque", "Avant l’éruption"],
    "Siège",
    "Ils persistent parfois plusieurs semaines.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Occipitaux", "Inguinaux", "Épitrochléens", "Axillaires")))
C(Carte("v71-114-30", "114-13", "sante-publique", "Avant les boutons", "unique", 2,
    "Catarrhe de la rougeole : combien de temps avant l’éruption ?",
    ["2 à 4 jours"],
    ["Koplik", "Très contagieux"],
    "Durée",
    "Fièvre élevée, toux et conjonctivite dominent alors.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+2 à 4 jours", "10 à 15 jours", "Quelques heures", "3 semaines")))
C(Carte("v71-114-31", "114-06", "complications", "Trop de sang pour la peau", "unique", 7,
    "Dermatose généralisée du sujet âgé : quelle défaillance d’organe redouter ?",
    ["Une insuffisance cardiaque à débit élevé"],
    ["Vasodilatation cutanée", "Tachycardie"],
    "Défaillance",
    "Pertes thermiques et hydroélectrolytiques s’y associent.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 114, exanthème et érythrodermie", "https://www.sfdermato.org"), saisie=unique("+Une insuffisance cardiaque à débit élevé", "Une tamponnade", "Une insuffisance mitrale aiguë", "Un choc hémorragique")))
