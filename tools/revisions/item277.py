"""Item 277 · Lithiase biliaire et complications."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

CDU = ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org")
HAS = ("HAS · Lithiase biliaire, indications de la cholécystectomie, 2013", "https://www.has-sante.fr")
TOKYO = ("Tokyo Guidelines 2018 · Acute cholangitis and cholecystitis, J Hepatobiliary Pancreat Sci 2018", "https://doi.org/10.1002/jhbp.512")
CHIR = ("Collège français de chirurgie digestive · Référentiel, item 277", "https://www.snfcp.org")

LOT = Lot(items=[277], theme={277: "gastro"}, icone={277: "stomach"}, etiquette={277: "Lithiase biliaire"})
C = LOT.cartes.append

C(Carte("bili-def", "277-01", "maladies", "Lithiase biliaire et complications", "match", 1,
    "Lithiase biliaire : associe chaque terme à sa définition.",
    ["Cholécystolithiase : calculs vésiculaires ; cholédocolithiase : calcul de la VBP ; cholécystite : inflammation de la vésicule"],
    ["Vésicule ou voie biliaire principale", "Complications"],
    "Définition",
    "Lithiase biliaire : présence de calculs dans les voies biliaires, le plus souvent dans la vésicule (cholécystolithiase), parfois dans la voie biliaire principale (cholédocolithiase, par migration). Complications : colique hépatique, cholécystite aiguë, migration (angiocholite, pancréatite aiguë biliaire), plus rarement fistule bilio-digestive avec iléus biliaire, cancer de la vésicule.",
    CDU, saisie=appariement(("Cholécystolithiase", "Calculs dans la vésicule"), ("Cholédocolithiase", "Calcul dans la voie biliaire principale"), ("Cholécystite aiguë", "Inflammation infectée de la vésicule"), ("Angiocholite", "Infection de la voie biliaire obstruée"))))
C(Carte("bili-epid", "277-02", "sante-publique", "Épidémiologie de la lithiase", "truefalse", 2,
    "Lithiase biliaire : vrai ou faux ?",
    ["Fréquente, souvent asymptomatique, pas de dépistage ni de traitement si asymptomatique"],
    ["10 à 20 % des adultes", "Découverte fortuite"],
    "Épidémiologie",
    "La lithiase vésiculaire touche environ 10 à 20 % des adultes, plus souvent les femmes, avec une prévalence croissante avec l’âge. Elle reste asymptomatique dans environ 80 % des cas ; le risque de devenir symptomatique est d’environ 1 à 2 % par an. Il n’y a pas de dépistage, et une lithiase asymptomatique découverte fortuitement ne se traite pas.",
    HAS, saisie=vrai_faux("V Elle est le plus souvent asymptomatique | Elle est le plus souvent symptomatique", "F Une lithiase asymptomatique impose une cholécystectomie | Une lithiase asymptomatique n’impose pas de cholécystectomie", "V Elle est plus fréquente chez la femme | Elle est plus fréquente chez l’homme", "F Un dépistage échographique est recommandé | Aucun dépistage échographique n’est recommandé")))
C(Carte("bili-calculs", "277-03", "maladies", "Types de calculs", "sort", 2,
    "Calcul cholestérolique ou pigmentaire ?",
    ["Cholestérolique : jaune, 80-90 %, radiotransparent ; pigmentaire : noir ou brun, hémolyse, infection"],
    ["Bilirubinate de calcium", "Composition"],
    "Calcul",
    "Calculs cholestéroliques : 80 à 90 % en France, jaunâtres, radiotransparents, formés dans la vésicule. Calculs pigmentaires noirs (bilirubinate de calcium) : hémolyse chronique, cirrhose, souvent radio-opaques. Calculs pigmentaires bruns : formés dans les voies biliaires infectées ou sténosées (déconjugaison bactérienne de la bilirubine).",
    CDU, saisie=tri("Cholestérolique", "Pigmentaire", a=["Le plus fréquent en France", "Bile sursaturée en cholestérol", "Obésité"], b=["Drépanocytose", "Cirrhose", "Bilirubinate de calcium"])))
C(Carte("bili-complic-meca", "277-04", "mecanismes", "Mécanismes des complications", "match", 2,
    "Associe chaque complication de la lithiase vésiculaire à son mécanisme.",
    ["Cholécystite : calcul enclavé dans le cystique ; migration : passage dans la VBP ; iléus biliaire : fistule"],
    ["Obstruction", "Infection"],
    "Mécanisme",
    "Colique hépatique : obstruction transitoire du canal cystique. Cholécystite aiguë : obstruction prolongée du cystique ou du collet, inflammation puis infection de la vésicule. Migration lithiasique : passage d’un calcul dans la voie biliaire principale, responsable d’angiocholite (obstruction et infection) ou de pancréatite aiguë (obstruction de l’ampoule). Iléus biliaire : fistule cholécysto-duodénale et calcul bloqué dans l’iléon.",
    CDU, saisie=appariement(("Cholécystite aiguë", "Calcul enclavé dans le canal cystique"), ("Angiocholite", "Calcul dans la VBP avec infection"), ("Pancréatite aiguë biliaire", "Obstruction de l’ampoule de Vater"), ("Iléus biliaire", "Fistule bilio-digestive"))))
C(Carte("bili-physio", "277-05", "mecanismes", "Formation des calculs", "multi", 3,
    "Mécanismes de formation des calculs cholestéroliques ?",
    ["Bile sursaturée en cholestérol, nucléation, hypomotilité vésiculaire"],
    ["Sels biliaires", "Stase"],
    "Lithogenèse",
    "Calcul cholestérolique : sursaturation de la bile en cholestérol (excès de cholestérol ou défaut de sels biliaires et de phospholipides), nucléation de cristaux de cholestérol favorisée par le mucus, et hypomotilité vésiculaire (stase : grossesse, jeûne, nutrition parentérale). Calcul pigmentaire : excès de bilirubine non conjuguée (hémolyse) ou déconjugaison bactérienne dans une bile infectée.",
    CDU, saisie=multiple("+Sursaturation de la bile en cholestérol", "+Nucléation de cristaux", "+Hypomotilité vésiculaire", "Excès de sels biliaires", "Hypersécrétion de phospholipides", "Hypercontractilité vésiculaire")))
C(Carte("bili-douleur", "277-06", "signes", "Douleur biliaire", "multi", 1,
    "Caractéristiques de la colique hépatique ?",
    ["Épigastrique ou hypochondre droit, brutale, irradiant à l’épaule droite, inhibe l’inspiration"],
    ["Moins de 6 heures", "Sans fièvre"],
    "Colique",
    "Colique hépatique : douleur de l’épigastre ou de l’hypochondre droit, de début brutal, intense, continue, irradiant vers l’épaule ou l’omoplate droite, en hémiceinture, inhibant l’inspiration profonde, durant de 15 minutes à quelques heures (moins de 6 heures), avec nausées ou vomissements, sans fièvre ni ictère.",
    CDU, saisie=multiple("+Douleur épigastrique ou de l’hypochondre droit", "+Irradiation à l’épaule droite", "+Inhibition de l’inspiration", "+Durée inférieure à 6 heures", "Fièvre élevée", "Soulagement par l’alimentation")))
C(Carte("bili-diff", "277-07", "maladies", "Diagnostics différentiels de la colique hépatique", "multi", 2,
    "Trois diagnostics différentiels principaux d’une colique hépatique ?",
    ["Infarctus du myocarde inférieur, ulcère gastroduodénal, pancréatite aiguë"],
    ["ECG", "Lipase"],
    "Différentiel",
    "Devant une douleur épigastrique évoquant une colique hépatique, éliminer un infarctus du myocarde inférieur (ECG, troponine), un ulcère gastroduodénal compliqué (perforation : pneumopéritoine) et une pancréatite aiguë (lipase). Autres : colique néphrétique droite, pyélonéphrite, appendicite sous-hépatique, pneumopathie basale droite.",
    CDU, saisie=multiple("+Infarctus du myocarde inférieur", "+Ulcère gastroduodénal", "+Pancréatite aiguë", "Migraine abdominale", "Hernie inguinale", "Torsion testiculaire")))
C(Carte("bili-echo", "277-08", "imagerie", "Diagnostic de la lithiase symptomatique", "single", 1,
    "Examen de première intention pour une lithiase vésiculaire symptomatique ?",
    ["Échographie abdominale"],
    ["Cône d’ombre", "À jeun"],
    "Non irradiant",
    "Diagnostic de la lithiase vésiculaire symptomatique : colique hépatique typique et échographie abdominale (à jeun) montrant des images hyperéchogènes avec cône d’ombre postérieur, mobiles avec les changements de position. La biologie est normale dans la colique hépatique simple.",
    CDU, saisie=unique("+Échographie abdominale", "Scanner abdominal injecté", "Bili-IRM", "Cholangiographie rétrograde")))
C(Carte("bili-cholecystite", "277-09", "maladies", "Cholécystite aiguë", "multi", 1,
    "Signes d’une cholécystite aiguë lithiasique ?",
    ["Douleur de l’hypochondre droit > 6 h, fièvre, Murphy, hyperleucocytose"],
    ["Pas d’ictère", "Échographie"],
    "Cholécystite",
    "Cholécystite aiguë : douleur de l’hypochondre droit prolongée (plus de 6 heures), fièvre modérée vers 38,5 °C, défense de l’hypochondre droit, signe de Murphy (arrêt de l’inspiration à la palpation), hyperleucocytose et CRP élevée. Pas d’ictère en principe : un ictère doit faire chercher un calcul de la VBP ou un syndrome de Mirizzi.",
    CDU, saisie=multiple("+Douleur de l’hypochondre droit prolongée", "+Fièvre", "+Signe de Murphy", "+Hyperleucocytose", "Ictère franc constant", "Lipase supérieure à 3 fois la normale")))
C(Carte("bili-migration", "277-10", "biologie", "Migration lithiasique", "single", 2,
    "Douleur biliaire brève, transaminases à 15 N le jour même : diagnostic ?",
    ["Migration lithiasique"],
    ["Cytolyse précoce transitoire", "Puis cholestase"],
    "Calcul mobile",
    "La migration d’un calcul dans la VBP donne une douleur biliaire avec cytolyse précoce et transitoire (transaminases parfois supérieures à 10 fois la normale dans les premières heures), puis cholestase, avec ictère possible. Elle peut se compliquer d’angiocholite ou de pancréatite aiguë (doser la lipase) ; le calcul peut aussi passer spontanément dans le duodénum.",
    CDU, saisie=unique("+Migration lithiasique", "Hépatite virale aiguë", "Cholécystite aiguë", "Hépatite alcoolique")))
C(Carte("bili-charcot", "277-11", "signes", "Angiocholite aiguë", "order", 1,
    "Classe les signes de la triade de Charcot dans leur ordre d’apparition.",
    ["Douleur, fièvre, ictère"],
    ["24 à 48 heures", "Frissons"],
    "Charcot",
    "L’angiocholite associe, dans cet ordre et en 24 à 48 heures, douleur biliaire, fièvre élevée avec frissons, puis ictère (triade de Charcot). Biologie : cholestase, cytolyse, syndrome inflammatoire ; hémocultures souvent positives (entérobactéries, entérocoque, anaérobies). Imagerie : dilatation de la VBP, calcul.",
    TOKYO, saisie=ordre("Douleur de l’hypochondre droit", "Fièvre avec frissons", "Ictère")))
C(Carte("bili-irm", "277-12", "imagerie", "Bili-IRM d’empierrement", "single", 2,
    "Bili-IRM : multiples images en hyposignal dans une VBP dilatée. Diagnostic ?",
    ["Empierrement cholédocien"],
    ["Séquences T2", "Lacunes"],
    "Bili-IRM",
    "En bili-IRM (séquences pondérées T2, la bile en hypersignal), les calculs apparaissent comme des images lacunaires en hyposignal, arrondies, au sein d’une VBP dilatée : plusieurs calculs définissent l’empierrement cholédocien. Traitement par CPRE avec sphinctérotomie ou chirurgie.",
    CDU, saisie=unique("+Empierrement cholédocien", "Cholangiocarcinome", "Cholangite sclérosante primitive", "Kyste du cholédoque")))
C(Carte("bili-echo-cholecystite", "277-13", "imagerie", "Échographie de la cholécystite", "multi", 2,
    "Signes échographiques de cholécystite aiguë ?",
    ["Paroi épaissie > 4 mm, double contour, calcul enclavé, liquide, Murphy échographique"],
    ["Vésicule distendue", "Obstacle"],
    "Échographie",
    "Échographie de cholécystite aiguë : épaississement de la paroi vésiculaire (supérieur à 4 mm), feuilleté ou en double contour, vésicule distendue, calcul enclavé dans le collet, épanchement périvésiculaire, signe de Murphy échographique (douleur au passage de la sonde), hyperhémie pariétale au doppler.",
    CDU, saisie=multiple("+Paroi épaissie de plus de 4 mm", "+Double contour pariétal", "+Calcul enclavé dans le collet", "+Murphy échographique", "Vésicule scléroatrophique vide", "Aérobilie isolée")))
C(Carte("bili-evolution-angio", "277-14", "complications", "Évolutions de l’angiocholite", "multi", 2,
    "Évolutions possibles d’une angiocholite aiguë ?",
    ["Guérison sous traitement, choc septique, défaillances viscérales et abcès hépatiques"],
    ["Urgence", "Traitement de l’obstacle"],
    "Évolution",
    "Trois évolutions : guérison sous antibiotiques et drainage biliaire ; aggravation en choc septique ; défaillances viscérales (insuffisance rénale aiguë, troubles de conscience, angiocholite grave) et abcès hépatiques. La gravité se juge sur les défaillances d’organe (classification de Tokyo).",
    TOKYO, saisie=multiple("+Guérison sous antibiotiques et drainage", "+Choc septique", "+Insuffisance rénale aiguë", "+Abcès hépatiques", "Évolution vers la cirrhose biliaire en quelques jours", "Guérison spontanée habituelle sans traitement")))
C(Carte("bili-fdr-chol", "277-15", "etiologies", "Facteurs de risque des calculs cholestéroliques", "multi", 2,
    "Facteurs de risque des calculs cholestéroliques ?",
    ["Âge, sexe féminin, œstrogènes et grossesse, obésité, perte de poids rapide, hérédité"],
    ["Chirurgie bariatrique", "Sursaturation"],
    "Cholestérol",
    "Facteurs de risque des calculs cholestéroliques : âge, sexe féminin, œstrogènes (grossesse, contraception, traitement hormonal), obésité et syndrome métabolique, amaigrissement rapide (chirurgie bariatrique, régimes), prédisposition familiale et ethnique. Autres : nutrition parentérale, fibrates, analogues de la somatostatine, résection iléale.",
    CDU, saisie=multiple("+Sexe féminin", "+Grossesse", "+Obésité", "+Perte de poids rapide", "+Âge", "Hémolyse chronique", "Cirrhose")))
C(Carte("bili-fdr-pigment", "277-16", "etiologies", "Facteurs de risque des calculs pigmentaires", "multi", 3,
    "Facteurs de risque des calculs pigmentaires ?",
    ["Hémolyse chronique, cirrhose, infection ou sténose biliaire, maladie ou résection iléale"],
    ["Hémolyse chronique", "Bilirubine non conjuguée"],
    "Pigment",
    "Calculs pigmentaires : hémolyse chronique (drépanocytose, sphérocytose héréditaire, valves mécaniques), cirrhose, infection ou stase biliaire (sténoses, parasitoses, calculs bruns), maladie de Crohn iléale ou résection iléale (augmentation de la bilirubine dans le côlon).",
    CDU, saisie=multiple("+Drépanocytose", "+Cirrhose", "+Sténose biliaire infectée", "+Résection iléale", "Grossesse", "Contraception œstroprogestative")))
C(Carte("bili-angio-exam", "277-17", "imagerie", "Examen urgent de l’angiocholite", "single", 1,
    "Examen d’imagerie de première intention en urgence devant une angiocholite ?",
    ["Échographie abdominale"],
    ["Dilatation de la VBP", "Puis bili-IRM ou écho-endoscopie"],
    "Urgence",
    "Devant une angiocholite, l’échographie abdominale est faite en urgence : dilatation des voies biliaires, lithiase vésiculaire, parfois calcul de la VBP (souvent mal vu). Avec hémocultures et bilan biologique. Si le doute persiste, bili-IRM ou écho-endoscopie ; un scanner en cas de doute diagnostique ou de complication.",
    CDU, saisie=unique("+Échographie abdominale", "Bili-IRM d’emblée", "Cholangiographie percutanée", "Radiographie d’abdomen sans préparation")))
C(Carte("bili-imagerie", "277-18", "imagerie", "Imagerie de la lithiase", "sort", 2,
    "Imagerie indiquée ou non ?",
    ["Indiquée : douleur biliaire, complication ; non : dépistage chez un asymptomatique"],
    ["Échographie", "Découverte fortuite"],
    "Imagerie",
    "L’échographie est indiquée devant une douleur évocatrice ou une complication (fièvre, ictère, cytolyse ou cholestase). Elle n’est pas indiquée pour dépister une lithiase chez un sujet asymptomatique, et une lithiase découverte fortuitement ne nécessite ni surveillance ni imagerie répétée.",
    HAS, saisie=tri("Imagerie indiquée", "Imagerie non indiquée", a=["Colique hépatique typique", "Fièvre, douleur et ictère", "Douleur biliaire avec cytolyse"], b=["Dépistage d’un adulte asymptomatique", "Surveillance d’une lithiase asymptomatique connue"])))
C(Carte("bili-cholecystite-img", "277-19", "imagerie", "Imagerie de la cholécystite", "single", 2,
    "Suspicion de cholécystite aiguë : examen de première intention ?",
    ["Échographie abdominale"],
    ["Scanner si doute ou complication", "Patient obèse"],
    "Cholécystite",
    "Échographie abdominale en première intention ; scanner abdominal injecté en cas de doute diagnostique, d’échographie non contributive ou de suspicion de complication (perforation, abcès, cholécystite emphysémateuse ou gangreneuse). Une bili-IRM est demandée si un calcul de la VBP est suspecté.",
    CDU, saisie=unique("+Échographie abdominale", "Scanner sans injection", "Bili-IRM", "Cholangiographie rétrograde")))
C(Carte("bili-migration-img", "277-20", "imagerie", "Imagerie de la migration", "single", 3,
    "Migration lithiasique suspectée, échographie sans calcul de la VBP : examen suivant ?",
    ["Bili-IRM ou écho-endoscopie"],
    ["Échographie peu sensible pour la VBP", "Selon la probabilité"],
    "Migration",
    "L’échographie est peu sensible pour les calculs de la VBP. Si une migration est suspectée (cytolyse, cholestase, dilatation), une bili-IRM ou une écho-endoscopie (la plus sensible pour les petits calculs) confirme le calcul. La CPRE est réservée au traitement, pas au diagnostic.",
    CDU, saisie=unique("+Bili-IRM ou écho-endoscopie", "CPRE diagnostique", "Scintigraphie hépatobiliaire", "Surveillance simple")))
C(Carte("bili-vbp-exam", "277-21", "imagerie", "Recherche d’un calcul de la VBP", "match", 3,
    "Associe chaque examen à sa place dans la recherche d’un calcul de la VBP.",
    ["Échographie : première intention ; bili-IRM : non invasive ; écho-endoscopie : la plus sensible ; CPRE : thérapeutique"],
    ["Sensibilité", "Invasivité"],
    "Examen",
    "Échographie : première intention, peu sensible pour la VBP. Bili-IRM : non invasive, bonne sensibilité sauf petits calculs. Écho-endoscopie : la plus sensible, sous anesthésie. CPRE : geste thérapeutique (sphinctérotomie et extraction). Cholangiographie peropératoire : pendant la cholécystectomie.",
    CDU, saisie=appariement(("Échographie", "Première intention, peu sensible pour la VBP"), ("Bili-IRM", "Non invasive"), ("Écho-endoscopie", "La plus sensible pour les petits calculs"), ("CPRE", "Geste thérapeutique"))))
C(Carte("bili-ttt", "277-22", "prises-en-charge", "Traitement de la lithiase symptomatique", "single", 1,
    "Traitement d’une lithiase vésiculaire symptomatique non compliquée ?",
    ["Cholécystectomie par cœlioscopie"],
    ["Programmée", "Asymptomatique : rien"],
    "Chirurgie",
    "Une lithiase vésiculaire symptomatique (coliques hépatiques) relève d’une cholécystectomie par cœlioscopie, programmée. La crise de colique hépatique se traite par antalgiques et antispasmodiques. La lithiase asymptomatique ne se traite pas (sauf cas particuliers).",
    HAS, saisie=unique("+Cholécystectomie par cœlioscopie", "Acide ursodésoxycholique au long cours", "Lithotritie extracorporelle", "Surveillance échographique annuelle")))
C(Carte("bili-cholecystite-ttt", "277-23", "prises-en-charge", "Traitement de la cholécystite", "multi", 1,
    "Traitement d’une cholécystite aiguë lithiasique ?",
    ["Hospitalisation, à jeun, antibiotiques IV, antalgiques, cholécystectomie cœlioscopique précoce"],
    ["Amoxicilline-acide clavulanique", "Drainage si inopérable"],
    "Cholécystite",
    "Hospitalisation, à jeun, perfusion, antalgiques, antibiothérapie (amoxicilline-acide clavulanique, ou céphalosporine de 3e génération et métronidazole), et cholécystectomie par cœlioscopie précoce. Chez un patient inopérable : drainage percutané de la vésicule (cholécystostomie).",
    CHIR, saisie=multiple("+Antibiothérapie", "+Cholécystectomie par cœlioscopie", "+Mise à jeun", "+Antalgiques", "Traitement médical sans chirurgie", "Cholécystectomie à 6 mois en première intention")))
C(Carte("bili-delai", "277-26", "prises-en-charge", "Délai de la cholécystectomie", "single", 2,
    "Délai idéal de la cholécystectomie dans une cholécystite aiguë ?",
    ["Dans les 72 heures"],
    ["Chirurgie précoce", "Moins de complications"],
    "Délai",
    "La cholécystectomie est réalisée précocement, idéalement dans les 72 heures suivant le diagnostic (au plus dans la première semaine), ce qui réduit la durée d’hospitalisation et les récidives sans majorer les complications. Au-delà, l’intervention est souvent différée de 6 à 8 semaines.",
    TOKYO, saisie=unique("+Dans les 72 heures", "Après 3 mois", "En cas de récidive", "Après normalisation de la CRP à 1 mois")))
C(Carte("bili-angio-ttt", "277-24", "prises-en-charge", "Traitement de l’angiocholite", "multi", 2,
    "Principes du traitement de l’angiocholite aiguë lithiasique ?",
    ["Antibiothérapie IV et drainage biliaire par CPRE"],
    ["Endoscopie", "Puis cholécystectomie"],
    "Angiocholite",
    "Angiocholite : antibiothérapie IV probabiliste active sur les bacilles à Gram négatif et les anaérobies (céphalosporine de 3e génération et métronidazole, ou pipéracilline-tazobactam) et drainage biliaire par CPRE (cathétérisme de la papille sous duodénoscope, sphinctérotomie endoscopique et extraction du calcul au ballonnet ou au panier), dans les 24 à 48 heures, en urgence si grave. Complications de la CPRE : pancréatite, hémorragie, perforation. Cholécystectomie ensuite.",
    TOKYO, saisie=multiple("+Antibiothérapie intraveineuse", "+Drainage biliaire par CPRE", "+Sphinctérotomie endoscopique", "Cholécystectomie en urgence", "Corticothérapie", "Surveillance sans antibiotique")))
C(Carte("bili-choc", "277-25", "prises-en-charge", "Angiocholite avec choc septique", "multi", 1,
    "Angiocholite avec choc septique : prise en charge ?",
    ["Réanimation, remplissage, noradrénaline, antibiotiques dans l’heure, drainage biliaire urgent"],
    ["Contrôle de la source", "Hémocultures"],
    "Choc",
    "Choc septique sur angiocholite : réanimation, hémocultures puis antibiothérapie IV à large spectre dans l’heure (pipéracilline-tazobactam, plus aminoside si choc), remplissage vasculaire, noradrénaline si hypotension persistante, et drainage biliaire en urgence (CPRE, à défaut drainage percutané), seul contrôle de la source.",
    TOKYO, saisie=multiple("+Antibiothérapie dans l’heure", "+Remplissage vasculaire", "+Noradrénaline si besoin", "+Drainage biliaire en urgence", "Cholécystectomie en urgence d’abord", "Attendre l’antibiogramme")))
C(Carte("bili-vbp-ttt", "277-27", "prises-en-charge", "Désobstruction de la VBP", "single", 2,
    "Deux traitements pour désobstruer la VBP hors urgence septique ?",
    ["Sphinctérotomie endoscopique ou extraction chirurgicale"],
    ["CPRE", "Cœlioscopie"],
    "Désobstruction",
    "Hors urgence, un calcul de la VBP est extrait soit par CPRE avec sphinctérotomie endoscopique (puis cholécystectomie), soit chirurgicalement lors de la cholécystectomie (extraction par voie transcystique ou cholédocotomie sous cœlioscopie).",
    CHIR, saisie=unique("+Sphinctérotomie endoscopique", "Acide ursodésoxycholique ou surveillance", "Lithotritie ou antibiotiques", "Drainage percutané ou radiothérapie")))
C(Carte("bili-complic-cholecystite", "277-28", "complications", "Complications septiques de la cholécystite", "multi", 2,
    "Complications septiques de la cholécystite aiguë ?",
    ["Gangrène, perforation, péritonite biliaire, abcès, fistule, cholécystite emphysémateuse"],
    ["Diabétique", "Scanner"],
    "Complications",
    "Complications : cholécystite gangreneuse, perforation avec péritonite biliaire généralisée ou abcès sous-hépatique localisé, fistule bilio-digestive (iléus biliaire), cholécystite emphysémateuse (diabétique, anaérobies, gaz dans la paroi), sepsis et choc septique.",
    CDU, saisie=multiple("+Péritonite biliaire", "+Abcès sous-hépatique", "+Cholécystite gangreneuse", "+Cholécystite emphysémateuse", "Cirrhose biliaire", "Hémorragie digestive massive")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "bili-def": "edn-277-01-v58",
    "bili-ttt": "edn-277-22-v58",
    "bili-epid": "lot-277-02",
    "bili-calculs": "lot-277-03",
    "bili-complic-meca": "lot-277-04",
    "bili-physio": "lot-277-05",
    "bili-douleur": "lot-277-06",
    "bili-diff": "lot-277-07",
    "bili-echo": "lot-277-08",
    "bili-cholecystite": "lot-277-09",
    "bili-migration": "lot-277-10",
    "bili-charcot": "lot-277-11",
    "bili-evolution-angio": "lot-277-14",
    "bili-fdr-chol": "lot-277-15",
    "bili-fdr-pigment": "lot-277-16",
    "bili-angio-exam": "lot-277-17",
    "bili-imagerie": "lot-277-18",
    "bili-cholecystite-img": "lot-277-19",
    "bili-migration-img": "lot-277-20",
    "bili-vbp-exam": "lot-277-21",
    "bili-cholecystite-ttt": "lot-277-23",
    "bili-angio-ttt": "lot-277-24",
    "bili-choc": "lot-277-25",
    "bili-delai": "lot-277-26",
    "bili-complic-cholecystite": "lot-277-28"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("bili-w-evol", "277-14", "complications", "Évolutions de l’angiocholite", "single", 6,
    "Angiocholite : évolution grave à craindre en l’absence de drainage ?",
    ["Choc septique"],
    ["Bactériémie", "Défaillance", "Gram négatif"],
    "Complication systémique",
    "Angiocholite : trois évolutions : guérison sous antibiotiques avec drainage, choc septique (angiocholite grave), insuffisance rénale aiguë (angiocholite urémigène) ; abcès hépatiques possibles.",
    TOKYO, saisie=unique("+Choc septique", "Cirrhose biliaire", "Cancer de la vésicule", "Pancréatite chronique calcifiante")))
C(Carte("bili-w-ttt", "277-22", "prises-en-charge", "Traitement de la lithiase symptomatique", "single", 6,
    "Lithiase vésiculaire asymptomatique de découverte fortuite : conduite ?",
    ["Abstention"],
    ["Pas de chirurgie", "Surveillance clinique", "Fortuite"],
    "Indication opératoire",
    "Lithiase vésiculaire asymptomatique : abstention (pas de cholécystectomie). Lithiase symptomatique ou compliquée : cholécystectomie par cœlioscopie.",
    HAS, saisie=unique("+Abstention", "Cholécystectomie", "Acide ursodésoxycholique", "Sphinctérotomie endoscopique préventive")))
C(Carte("bili-w-cholec", "277-23", "medicaments", "Traitement de la cholécystite aiguë", "single", 6,
    "Cholécystite aiguë lithiasique : antibiothérapie probabiliste type ?",
    ["Amoxicilline-acide clavulanique"],
    ["Entérobactéries", "Anaérobies", "Voie IV"],
    "Spectre",
    "Cholécystite aiguë : antibiothérapie (amoxicilline-acide clavulanique, ou C3G + métronidazole), à jeun, antalgiques, puis cholécystectomie cœlioscopique précoce (< 72 h, au mieux 24-48 h).",
    TOKYO, saisie=unique("+Amoxicilline-acide clavulanique", "Vancomycine", "Fluconazole", "Doxycycline par voie orale pendant dix jours")))
C(Carte("bili-w-choc", "277-25", "prises-en-charge", "Angiocholite grave", "single", 6,
    "Angiocholite en choc septique : geste de drainage urgent ?",
    ["Drainage biliaire endoscopique"],
    ["CPRE", "Sphinctérotomie", "Désobstruction"],
    "Contrôle de la source",
    "Angiocholite grave : réanimation (remplissage, noradrénaline), hémocultures, antibiothérapie IV (C3G + métronidazole ou pipéracilline-tazobactam), drainage biliaire en urgence (CPRE, ou percutané si échec).",
    TOKYO, saisie=unique("+Drainage biliaire endoscopique", "Cholécystectomie à froid", "Lithotritie extracorporelle", "Surveillance sous antibiotiques sans geste")))
C(Carte("bili-w-douleur", "277-06", "signes", "Douleur biliaire", "single", 6,
    "Douleur biliaire : caractéristique de la crise ?",
    ["Inhibition respiratoire"],
    ["Inspiration", "Bloquée", "Brutale"],
    "Signe associé",
    "Colique hépatique : douleur épigastrique ou de l’hypochondre droit, brutale, intense, irradiant à l’épaule droite ou dans le dos, avec inhibition respiratoire, durée < 6 h, souvent postprandiale.",
    CDU, saisie=unique("+Inhibition respiratoire", "Soulagée par l’alimentation", "Diarrhée associée", "Durée supérieure à 48 heures")))
C(Carte("bili-w-diff", "277-07", "maladies", "Diagnostics différentiels de la colique hépatique", "single", 6,
    "Douleur épigastrique : diagnostic différentiel cardiologique à éliminer ?",
    ["Infarctus du myocarde inférieur"],
    ["ECG", "Troponine", "Épigastralgie"],
    "Urgence cardiologique",
    "Différentiels de la colique hépatique : ulcère gastroduodénal (perforé), pancréatite aiguë, infarctus du myocarde inférieur ; aussi colique néphrétique droite, pneumopathie de la base droite.",
    CDU, saisie=unique("+Infarctus du myocarde inférieur", "Péricardite constrictive", "Myocardite", "Rétrécissement aortique serré calcifié du sujet âgé")))
C(Carte("bili-w-dg", "277-08", "imagerie", "Diagnostic de la lithiase vésiculaire", "single", 6,
    "Lithiase vésiculaire à l’échographie : signe caractéristique ?",
    ["Cône d’ombre postérieur"],
    ["Hyperéchogène", "Mobile", "Déclive"],
    "Signe acoustique",
    "Lithiase vésiculaire : image hyperéchogène, mobile, déclive, avec cône d’ombre postérieur ; l’échographie a une sensibilité > 95 % pour la lithiase vésiculaire.",
    CDU, saisie=unique("+Cône d’ombre postérieur", "Renforcement postérieur", "Image hypoéchogène", "Paroi fine sans calcul visible")))
C(Carte("bili-w-cc", "277-09", "signes", "Cholécystite aiguë", "single", 6,
    "Cholécystite aiguë : signe clinique classique ?",
    ["Signe de Murphy"],
    ["Inspiration bloquée", "Hypochondre droit", "Palpation"],
    "Examen",
    "Cholécystite aiguë : douleur de l’hypochondre droit > 6 h, fièvre, défense et signe de Murphy (inhibition respiratoire à la palpation), hyperleucocytose ; échographie de confirmation.",
    TOKYO, saisie=unique("+Signe de Murphy", "Signe de Rovsing", "Signe de Cullen", "Signe du psoas à droite")))
C(Carte("bili-w-migr", "277-10", "biologie", "Migration lithiasique", "single", 6,
    "Migration lithiasique : anomalie biologique précoce et transitoire ?",
    ["Cytolyse hépatique"],
    ["Transaminases", "Pic précoce", "Quelques heures"],
    "Enzymes hépatiques",
    "Migration lithiasique : douleur biliaire brève avec cytolyse précoce et transitoire (transaminases parfois > 10 N), puis cholestase ; lipasémie à doser (pancréatite) ; bili-IRM ou écho-endoscopie.",
    CDU, saisie=unique("+Cytolyse hépatique", "Hypokaliémie", "Thrombopénie", "Hyperéosinophilie sanguine")))
C(Carte("bili-w-angio", "277-11", "signes", "Angiocholite aiguë", "single", 6,
    "Angiocholite aiguë : ordre chronologique de la triade de Charcot ?",
    ["Douleur, fièvre, ictère"],
    ["48 heures", "Triade", "Succession"],
    "Séquence",
    "Angiocholite : triade de Charcot : douleur biliaire, puis fièvre avec frissons, puis ictère, en 48 h ; cholestase et syndrome inflammatoire ; hémocultures positives à BGN.",
    TOKYO, saisie=unique("+Douleur, fièvre, ictère", "Ictère, fièvre, douleur", "Fièvre, ictère, douleur", "Ictère, douleur puis fièvre tardive")))
C(Carte("bili-w-angio-img", "277-17", "imagerie", "Imagerie de l’angiocholite", "single", 6,
    "Angiocholite : signe échographique indirect d’obstacle sur la voie biliaire ?",
    ["Dilatation de la voie biliaire principale"],
    ["Calibre", "Obstacle", "Échographie"],
    "Signe indirect",
    "Angiocholite : échographie en urgence (dilatation de la VBP, lithiase vésiculaire) ; la lithiase de la VBP est souvent non vue : bili-IRM ou écho-endoscopie pour la confirmer.",
    CDU, saisie=unique("+Dilatation de la voie biliaire principale", "Vésicule scléroatrophique", "Aérobilie", "Épaississement pariétal circonférentiel du duodénum")))
C(Carte("bili-w-lith-img", "277-18", "imagerie", "Imagerie de la lithiase biliaire", "single", 6,
    "Lithiase vésiculaire symptomatique avant cholécystectomie : examen recherchant une lithiase de la VBP ?",
    ["Bili-IRM"],
    ["Voie biliaire", "Sans irradiation", "Cholangiographie"],
    "Bilan préopératoire",
    "Avant cholécystectomie : recherche d’une lithiase de la VBP si cholestase, dilatation ou antécédent de migration : bili-IRM ou écho-endoscopie ; ou cholangiographie peropératoire.",
    HAS, saisie=unique("+Bili-IRM", "ASP", "Scintigraphie", "TEP-scanner")))
C(Carte("bili-w-cc-img", "277-19", "imagerie", "Imagerie de la cholécystite aiguë", "single", 6,
    "Cholécystite aiguë : signe échographique de paroi ?",
    ["Paroi vésiculaire épaissie > 4 mm"],
    ["Œdème", "Dédoublement", "Inflammation"],
    "Mesure",
    "Échographie de cholécystite aiguë : paroi épaissie (> 4 mm), feuilletée, Murphy échographique, épanchement périvésiculaire, lithiase enclavée dans l’infundibulum. Scanner si doute ou complication.",
    TOKYO, saisie=unique("+Paroi vésiculaire épaissie > 4 mm", "Vésicule vide", "Paroi fine", "Aérobilie avec iléus biliaire du grêle")))
C(Carte("bili-w-migr-img", "277-20", "imagerie", "Imagerie de la migration lithiasique", "single", 6,
    "Migration lithiasique suspectée : examen le plus sensible pour un petit calcul de la VBP ?",
    ["Écho-endoscopie"],
    ["Voie haute", "Sensibilité", "Petits calculs"],
    "Examen endoscopique",
    "Migration lithiasique : échographie souvent normale pour la VBP ; bili-IRM ou écho-endoscopie (la plus sensible pour les petits calculs distaux), CPRE réservée au traitement.",
    CDU, saisie=unique("+Écho-endoscopie", "ASP", "Scanner sans injection", "Cholangiographie intraveineuse")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("bili-h-ang1", "277-14", "complications", "Angiocholite : gravité", "single", 5,
    "Angiocholite : sur quoi se juge la gravité ?",
    ["Défaillances d’organe"],
    ["Tokyo", "Drainage"],
    "Évolution",
    "Trois évolutions : guérison sous antibiotiques et drainage, choc septique, défaillances viscérales (insuffisance rénale, confusion) et décès. La gravité se juge sur les défaillances d’organe (Tokyo) et impose un drainage biliaire urgent (CPRE).",
    TOKYO, saisie=unique("+Défaillances d’organe", "Taille du calcul", "Taux de bilirubine", "Durée de la douleur avant l’admission")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("bili-f-dg1", "277-08", "biologie", "Colique hépatique : biologie", "single", 5,
    "Colique hépatique simple : bilan biologique attendu ?",
    ["Normal"],
    ["Sans complication", "Bilan"],
    "Biologie",
    "Colique hépatique : douleur épigastrique ou de l’hypochondre droit, brutale, < 6 h, inhibant l’inspiration, sans fièvre ; la biologie est normale (sinon cholécystite, angiocholite, pancréatite) ; échographie : calcul avec cône d’ombre postérieur.",
    CDU, saisie=unique("+Normal", "Cholestase ictérique", "Hyperleucocytose franche", "Lipase à 5 fois la normale")))
C(Carte("bili-f-ttt1", "277-22", "medicaments", "Colique hépatique : antalgie", "single", 5,
    "Crise de colique hépatique : traitement immédiat ?",
    ["Antalgiques et antispasmodiques"],
    ["Crise", "Symptomatique"],
    "Traitement",
    "Crise de colique hépatique : antalgiques et antispasmodiques ; lithiase vésiculaire symptomatique : cholécystectomie par cœlioscopie ; lithiase asymptomatique : pas de traitement.",
    CHIR, saisie=unique("+Antalgiques et antispasmodiques", "Antibiothérapie IV", "Cholécystectomie en urgence", "Acide ursodésoxycholique")))
C(Carte("bili-f-cc1", "277-09", "signes", "Cholécystite : ictère", "single", 6,
    "Cholécystite aiguë avec ictère : diagnostic associé à rechercher ?",
    ["Calcul de la voie biliaire principale"],
    ["Obstacle", "Cholédoque"],
    "Complication",
    "Cholécystite aiguë : douleur de l’hypochondre droit > 6 h, fièvre modérée vers 38,5 °C, signe de Murphy (arrêt de l’inspiration à la palpation), hyperleucocytose ; un ictère doit faire chercher un calcul de la VBP (syndrome de Mirizzi, angiocholite).",
    TOKYO, saisie=unique("+Calcul de la voie biliaire principale", "Hépatite virale", "Cancer du pancréas", "Hémolyse")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("bili-e-cn1", "277-07", "maladies", "Différentiel : colique néphrétique", "single", 4,
    "Douleur de l’hypochondre droit irradiant vers les organes génitaux : diagnostic différentiel ?",
    ["Colique néphrétique droite"],
    ["Lombaire", "Hématurie", "Bandelette"],
    "Diagnostic",
    "Devant une douleur épigastrique ou de l’hypochondre droit évoquant une colique hépatique, éliminer : infarctus inférieur, ulcère, pancréatite, colique néphrétique droite, pneumopathie basale droite.",
    CDU, saisie=unique("+Colique néphrétique droite", "Cholécystite", "Hépatite aiguë", "Appendicite")))
C(Carte("bili-e-pneu1", "277-07", "imagerie", "Pneumopathie basale droite", "single", 4,
    "Douleur de l’hypochondre droit, fièvre, toux : examen pour un diagnostic différentiel ?",
    ["Radiographie thoracique"],
    ["Base", "Poumon", "Crépitants"],
    "Examen",
    "Une pneumopathie basale droite peut mimer une pathologie biliaire : radiographie thoracique.",
    CDU, saisie=unique("+Radiographie thoracique", "Cholangio-IRM", "Fibroscopie", "Lipasémie")))
C(Carte("bili-e-drain1", "277-23", "prises-en-charge", "Cholécystite : patient fragile", "single", 5,
    "Cholécystite aiguë grave chez un patient inopérable : geste ?",
    ["Drainage percutané"],
    ["Radiologie", "Vésicule", "Tokyo"],
    "Geste",
    "Cholécystite aiguë : antibiotiques (amoxicilline-acide clavulanique ou C3G + métronidazole), cholécystectomie cœlioscopique précoce (au mieux 24-48 h) ; drainage percutané de la vésicule si patient inopérable.",
    TOKYO, saisie=unique("+Drainage percutané", "Cholécystectomie à froid", "Sphinctérotomie", "Lithotritie")))
C(Carte("bili-e-chir1", "277-23", "prises-en-charge", "Cholécystectomie : délai", "single", 4,
    "Cholécystite aiguë : délai idéal de la cholécystectomie ?",
    ["Dans les 72 heures"],
    ["Précoce", "Cœlioscopie", "Hospitalisation"],
    "Délai",
    "La cholécystectomie précoce, idéalement dans les 72 heures suivant le diagnostic (Tokyo 2018), réduit la durée d’hospitalisation et les complications.",
    TOKYO, saisie=unique("+Dans les 72 heures", "6 semaines", "6 mois", "2 heures")))
C(Carte("bili-e-migr1", "277-10", "biologie", "Migration : transaminases", "single", 5,
    "Migration lithiasique : niveau des transaminases dans les premières heures ?",
    ["Parfois > 10 N"],
    ["Cytolyse", "Transitoire", "Précoce"],
    "Niveau",
    "La migration d’un calcul dans la VBP donne une douleur biliaire avec cytolyse précoce, parfois > 10 N dans les premières heures, rapidement régressive ; le calcul peut passer spontanément dans le duodénum.",
    CDU, saisie=unique("+Parfois > 10 N", "Normales", "< 1,5 N", "Supérieures à 100 N")))
C(Carte("bili-e-ang1", "277-11", "signes", "Charcot : délai", "single", 4,
    "Triade de Charcot : délai d’installation habituel ?",
    ["24 à 48 heures"],
    ["Douleur", "Fièvre", "Ictère"],
    "Délai",
    "L’angiocholite associe la triade de Charcot : douleur, fièvre, puis ictère, s’installant en 24 à 48 heures.",
    TOKYO, saisie=unique("+24 à 48 heures", "Quelques minutes", "2 à 3 semaines", "Plusieurs mois")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("bili-d-dl1", "277-06", "signes", "Colique hépatique", "single", 4,
    "Colique hépatique : durée typique ?",
    ["15 minutes à quelques heures"],
    ["Épigastre", "Inspiration"],
    "Durée",
    "Colique hépatique : douleur épigastrique ou de l’hypochondre droit, continue malgré son nom, en barre ou en hémiceinture, irradiant à l’épaule droite, inhibant l’inspiration profonde, durant de 15 minutes à quelques heures, sans fièvre ni ictère.",
    CDU, saisie=unique("+15 minutes à quelques heures", "Quelques secondes", "Plusieurs semaines", "Plus de 48 heures")))
C(Carte("bili-d-dl2", "277-06", "signes", "Colique non compliquée", "single", 5,
    "Colique hépatique non compliquée : signes généraux ?",
    ["Ni fièvre ni ictère"],
    ["Cholécystite", "Angiocholite"],
    "Absence",
    "Sans fièvre ni ictère : la fièvre évoque une cholécystite, l’ictère fébrile une angiocholite.",
    CDU, saisie=unique("+Ni fièvre ni ictère", "Fièvre à 39 °C", "Ictère fébrile", "Choc")))
C(Carte("bili-d-ang1", "277-25", "prises-en-charge", "Choc sur angiocholite", "single", 4,
    "Angiocholite avec choc : geste de drainage ?",
    ["CPRE en urgence"],
    ["Sphinctérotomie", "Voie biliaire"],
    "Drainage",
    "Choc septique sur angiocholite : antibiothérapie IV à large spectre dans l’heure (pipéracilline-tazobactam ou C3G + métronidazole, plus aminoside si choc), remplissage, noradrénaline si hypotension persistante, drainage biliaire urgent par CPRE avec sphinctérotomie, à défaut drainage percutané.",
    TOKYO, saisie=unique("+CPRE en urgence", "Cholécystectomie à froid", "Surveillance simple", "Lithotritie")))
C(Carte("bili-d-ang2", "277-25", "prises-en-charge", "Antibiotiques de l’angiocholite grave", "single", 5,
    "Angiocholite avec choc septique : antibiothérapie ?",
    ["Pipéracilline-tazobactam + aminoside"],
    ["Large spectre", "Heure"],
    "Molécules",
    "Antibiothérapie large spectre dans l’heure, aminoside ajouté si choc.",
    TOKYO, saisie=unique("+Pipéracilline-tazobactam + aminoside", "Amoxicilline orale", "Fosfomycine", "Doxycycline")))
C(Carte("bili-d-img1", "277-18", "imagerie", "Lithiase de la VBP", "single", 4,
    "Avant cholécystectomie, cholestase : examen pour la VBP ?",
    ["Bili-IRM ou écho-endoscopie"],
    ["Voie biliaire principale", "Migration"],
    "Examen",
    "Lithiase biliaire : échographie en première intention ; avant cholécystectomie, recherche d’une lithiase de la VBP si cholestase, antécédent de migration ou dilatation (bili-IRM, écho-endoscopie, ou cholangiographie peropératoire). Une lithiase asymptomatique découverte fortuitement ne nécessite ni surveillance ni imagerie répétée.",
    CDU, saisie=unique("+Bili-IRM ou écho-endoscopie", "Scintigraphie hépatique", "Radiographie de l’abdomen sans préparation", "Transit œso-gastro-duodénal")))
C(Carte("bili-d-img2", "277-18", "prises-en-charge", "Lithiase fortuite", "single", 5,
    "Lithiase vésiculaire asymptomatique fortuite : surveillance ?",
    ["Ni surveillance ni imagerie répétée"],
    ["Asymptomatique", "Abstention"],
    "Attitude",
    "Pas de surveillance ni de cholécystectomie préventive, sauf exceptions.",
    CDU, saisie=unique("+Ni surveillance ni imagerie répétée", "Échographie annuelle", "Cholécystectomie préventive", "Bili-IRM à deux ans")))
C(Carte("bili-d-cho1", "277-19", "imagerie", "Cholécystite : échographie", "multi", 4,
    "Cholécystite aiguë : signes échographiques ?",
    ["Paroi épaissie, Murphy échographique, calcul enclavé"],
    ["Vésicule", "Infundibulum"],
    "Image",
    "Échographie : paroi vésiculaire épaissie (> 4 mm), lithiase enclavée dans l’infundibulum, Murphy échographique, épanchement périvésiculaire. Scanner abdominal injecté en cas de doute diagnostique ou de suspicion de complication (perforation, cholécystite emphysémateuse) ; bili-IRM si un calcul de la VBP est suspecté.",
    CDU, saisie=multiple("+Paroi épaissie", "+Murphy échographique", "+Lithiase enclavée", "Vésicule plicaturée", "Splénomégalie")))
C(Carte("bili-d-cho2", "277-19", "imagerie", "Cholécystite compliquée", "single", 5,
    "Cholécystite suspecte de complication : examen ?",
    ["Scanner abdominal injecté"],
    ["Perforation", "Emphysémateuse"],
    "Complication",
    "Le scanner injecté recherche perforation, abcès, cholécystite emphysémateuse.",
    CDU, saisie=unique("+Scanner abdominal injecté", "Radiographie thoracique", "Échographie de contrôle à 6 mois", "Coloscopie")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("bili-b-ang2", "277-17", "imagerie", "Lithiase de la VBP", "single", 5,
    "Lithiase de la VBP suspectée, échographie peu contributive : examen ?",
    ["Bili-IRM ou écho-endoscopie"],
    ["Voie biliaire principale", "Confirmation"],
    "Imagerie",
    "Si le doute persiste sur une lithiase de la voie biliaire principale : bili-IRM ou écho-endoscopie pour la confirmer, avant la CPRE thérapeutique.",
    HAS, saisie=unique("+Bili-IRM ou écho-endoscopie", "Scintigraphie hépatobiliaire", "Radiographie de l’abdomen", "Doppler portal")))
C(Carte("bili-b-ang3", "277-17", "biologie", "Biologie de l’angiocholite", "multiple", 4,
    "Angiocholite : bilan biologique initial ?",
    ["Hémocultures", "Bilan hépatique", "Lipase", "NFS et CRP"],
    ["Cholestase", "Bactériémie"],
    "Biologie",
    "Bilan : NFS, CRP, bilan hépatique (cholestase, cytolyse), lipase, hémocultures, créatinine, lactates si sepsis.",
    CDU, saisie=multiple("+Hémocultures", "+Bilan hépatique", "+Lipase", "+NFS et CRP", "Troponine de principe", "Sérologie VHE")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("bili-m-mig1", "277-20", "imagerie", "Migration lithiasique : imagerie", "single", 5,
    "Migration lithiasique suspectée, risque intermédiaire : examen ?",
    ["Écho-endoscopie ou bili-IRM"],
    ["Cholédoque", "Distaux"],
    "Imagerie",
    "Migration suspectée (cytolyse, cholestase) : échographie d’abord ; si doute, écho-endoscopie (la plus sensible pour les petits calculs distaux) ou bili-IRM, qui confirme le calcul ; la CPRE est réservée au traitement.",
    HAS, saisie=unique("+Écho-endoscopie ou bili-IRM", "CPRE diagnostique", "ASP", "Scintigraphie")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("bili-o-cpre1", "277-24", "prises-en-charge", "CPRE : déroulement", "order", 4,
    "CPRE pour calcul cholédocien : étapes ?",
    ["Cathétérisme de la papille", "Sphinctérotomie", "Extraction au ballonnet"],
    ["Duodénoscope", "Voie biliaire"],
    "CPRE",
    "CPRE : cathétérisme de la papille sous duodénoscope, opacification, sphinctérotomie biliaire, extraction du calcul au ballonnet ou au panier ; complications : pancréatite aiguë, hémorragie, perforation.",
    CDU, saisie=ordre("Cathétérisme de la papille", "Sphinctérotomie", "Extraction au ballonnet")))
C(Carte("bili-o-cpl1", "277-01", "complications", "Complications de la lithiase biliaire", "multiple", 3,
    "Lithiase vésiculaire : complications ?",
    ["Cholécystite aiguë", "Angiocholite", "Pancréatite aiguë", "Iléus biliaire"],
    ["Migration", "Vésicule"],
    "Complications",
    "Complications : colique hépatique, cholécystite aiguë, migration (lithiase de la voie biliaire principale, angiocholite, pancréatite aiguë biliaire), plus rarement fistule bilio-digestive avec iléus biliaire, syndrome de Mirizzi, cancer de la vésicule.",
    CDU, saisie=multiple("+Cholécystite aiguë", "+Angiocholite", "+Pancréatite aiguë", "+Iléus biliaire", "Ulcère duodénal", "Hépatite virale")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("bili-ov2-del1", "277-26", "prises-en-charge", "Cholécystite : stratégie chirurgicale", "unique", 3,
    "Cholécystite aiguë vue à J1, patient opérable : stratégie chirurgicale ?",
    ["Cholécystectomie précoce"],
    ["Vésicule", "Chirurgie"],
    "Délai",
    "Cholécystite aiguë chez un patient opérable : cholécystectomie précoce, idéalement dans les 72 heures (au plus dans la première semaine), qui réduit la durée d’hospitalisation et les récidives sans majorer les complications ; au-delà, refroidissement par antibiotiques et intervention différée de 6 à 8 semaines ; drainage percutané réservé aux patients inopérables.",
    TOKYO, saisie=unique("+Cholécystectomie précoce", "Cholécystectomie à 6 semaines", "Drainage percutané d’abord", "Antibiothérapie puis surveillance")))
C(Carte("bili-i-del2", "277-26", "prises-en-charge", "Cholécystite vue tardivement", "unique", 5,
    "Cholécystite vue au 10e jour : délai de chirurgie ?",
    ["Différée de 6 à 8 semaines"],
    ["Inflammation", "Antibiotiques"],
    "Retard",
    "Au-delà de la première semaine, l’inflammation rend la dissection difficile : antibiothérapie et cholécystectomie souvent différée de 6 à 8 semaines (ou drainage si échec).",
    TOKYO, saisie=unique("+Différée de 6 à 8 semaines", "Immédiate en urgence", "Dans les 24 heures", "Abstention chirurgicale définitive")))
C(Carte("bili-i-del3", "277-26", "prises-en-charge", "Cholécystectomie précoce : intérêt", "vrai_faux", 4,
    "Cholécystectomie précoce : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Délai", "Récidive"],
    "Précoce",
    "La chirurgie précoce réduit la durée d’hospitalisation et les récidives sans majorer les complications.",
    TOKYO, saisie=vrai_faux("V Durée d’hospitalisation réduite | Durée d’hospitalisation allongée", "V Récidives réduites | Récidives majorées", "F Complications majorées | Complications non majorées")))
C(Carte("bili-i-vbp1", "277-27", "prises-en-charge", "Lithiase de la VBP : traitements", "match", 4,
    "Technique et moment : appariez.",
    ["Appariement"],
    ["Voie biliaire", "Calcul"],
    "Désobstruction",
    "Hors urgence, un calcul de la VBP est extrait soit par CPRE avec sphinctérotomie endoscopique, puis cholécystectomie, soit chirurgicalement lors de la cholécystectomie (extraction par voie transcystique ou cholédocotomie sous cœlioscopie).",
    CDU, saisie=appariement(("CPRE avec sphinctérotomie", "Avant la cholécystectomie"), ("Voie transcystique", "Pendant la cholécystectomie"), ("Cholédocotomie", "Par cœlioscopie"))))
C(Carte("bili-i-vbp2", "277-27", "prises-en-charge", "Lithiase de la VBP : options", "multiple", 4,
    "Calcul de la VBP hors urgence : options ?",
    ["Sphinctérotomie endoscopique puis cholécystectomie", "Extraction transcystique peropératoire", "Cholédocotomie sous cœlioscopie"],
    ["Voie biliaire", "Endoscopie"],
    "Options",
    "Deux stratégies équivalentes : endoscopique (CPRE avec sphinctérotomie endoscopique puis cholécystectomie) ou chirurgicale en un temps (extraction transcystique ou cholédocotomie lors de la cholécystectomie cœlioscopique).",
    CDU, saisie=multiple("+Sphinctérotomie endoscopique puis cholécystectomie", "+Extraction transcystique peropératoire", "+Cholédocotomie sous cœlioscopie", "Dissolution par acide ursodésoxycholique", "Lithotritie extracorporelle")))
C(Carte("bili-i-vbp3", "277-27", "prises-en-charge", "CPRE : suite", "unique", 4,
    "Calcul de la VBP extrait par CPRE, vésicule lithiasique : suite ?",
    ["Cholécystectomie"],
    ["Récidive", "Vésicule"],
    "Suite",
    "Après sphinctérotomie endoscopique, la cholécystectomie est indiquée pour éviter les récidives (cholécystite, migration), sauf patient très fragile.",
    CDU, saisie=unique("+Cholécystectomie", "Surveillance simple", "Nouvelle CPRE annuelle", "Acide ursodésoxycholique au long cours")))
C(Carte("bili-i-cho2", "277-15", "etiologies", "Lithiase cholestérolique : situations", "match", 5,
    "Situation et mécanisme lithogène : appariez.",
    ["Appariement"],
    ["Vésicule", "Bile"],
    "Mécanismes",
    "Grossesse et traitement hormonal : estrogènes augmentant la sécrétion de cholestérol. Nutrition parentérale : stase vésiculaire. Chirurgie bariatrique : amaigrissement rapide. Syndrome métabolique : hypersécrétion de cholestérol.",
    CDU, saisie=appariement(("Nutrition parentérale", "Stase vésiculaire"), ("Traitement hormonal", "Effet des estrogènes"), ("Chirurgie bariatrique", "Amaigrissement rapide"))))
C(Carte("bili-i-pig2", "277-16", "etiologies", "Calculs bruns", "unique", 5,
    "Calculs pigmentaires bruns : contexte ?",
    ["Infection biliaire"],
    ["Parasitose", "Asie"],
    "Bruns",
    "Les calculs bruns se forment dans les voies biliaires, favorisés par l’infection biliaire et les parasitoses (Asie) ; les calculs noirs dans la vésicule, favorisés par l’hémolyse et la cirrhose.",
    CDU, saisie=unique("+Infection biliaire", "Hémolyse chronique", "Grossesse", "Obésité")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("bili-l-vbp1", "277-21", "imagerie", "Recherche d’un calcul de la VBP", "match", 3,
    "Examen et caractéristique : appariez.",
    ["Appariement"],
    ["Cholédoque", "Lithiase"],
    "Examens",
    "Bili-IRM : non invasive, examen diagnostique de référence. Écho-endoscopie : très sensible, sous anesthésie, peut précéder la CPRE dans le même temps. Cholangiographie peropératoire : pendant la cholécystectomie. CPRE : thérapeutique (sphinctérotomie, extraction), non diagnostique de première intention.",
    CDU, saisie=appariement(("Bili-IRM", "Non invasive"), ("Écho-endoscopie", "Sous anesthésie, très sensible"), ("Cholangiographie peropératoire", "Pendant la cholécystectomie"), ("CPRE", "Sphinctérotomie et extraction"))))
C(Carte("bili-l-irm1", "277-12", "imagerie", "Bili-IRM d’un empierrement", "truefalse", 3,
    "Bili-IRM et empierrement cholédocien : vrai ou faux ?",
    ["Évaluer"],
    ["Cholédoque", "Séquences"],
    "Aspect",
    "En bili-IRM (séquences pondérées T2), la bile apparaît en hypersignal et les calculs comme des images lacunaires en hyposignal ; plusieurs calculs définissent l’empierrement cholédocien. Traitement par CPRE avec sphinctérotomie et extraction.",
    CDU, saisie=vrai_faux("V Calculs en hyposignal | Calculs en hypersignal", "V Bile en hypersignal T2 | Bile en hyposignal T2", "V Traitement par CPRE | Traitement par dissolution orale")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("bili-a-phy1", "277-05", "mecanismes", "Calcul pigmentaire noir", "multiple", 3,
    "Lithiase pigmentaire noire : causes favorisantes ?",
    ["Hémolyse chronique", "Cirrhose", "Nutrition parentérale"],
    ["Bilirubine", "Pigment"],
    "Terrain",
    "Calcul pigmentaire : excès de bilirubine non conjuguée (hémolyse chronique, cirrhose), nutrition parentérale prolongée ; calcul brun par déconjugaison bactérienne dans une bile infectée.",
    CDU, saisie=multiple("+Hémolyse chronique", "+Cirrhose", "+Nutrition parentérale", "Hypothyroïdie", "Hyperuricémie")))
C(Carte("bili-a-phy2", "277-05", "mecanismes", "Bile lithogène cholestérolique", "truefalse", 3,
    "Lithiase cholestérolique : mécanisme, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sursaturation", "Vésicule"],
    "Mécanisme",
    "La bile devient lithogène par excès de cholestérol, défaut de sels biliaires ou de phospholipides, et hypomotricité vésiculaire. Le calcul brun se forme par déconjugaison bactérienne dans une bile infectée.",
    CDU, saisie=vrai_faux("V Défaut de sels biliaires favorisant | Excès de sels biliaires favorisant", "V Hypomotricité vésiculaire favorisante | Hypermotricité vésiculaire favorisante", "V Calcul brun lié à une bile infectée | Calcul brun lié à une hémolyse")))
C(Carte("bili-a-cpl1", "277-04", "mecanismes", "Iléus biliaire", "unique", 3,
    "Iléus biliaire : site habituel de blocage du calcul ?",
    ["Iléon terminal"],
    ["Fistule", "Occlusion"],
    "Siège",
    "L’iléus biliaire résulte d’une fistule cholécysto-duodénale : le calcul migre et se bloque le plus souvent dans l’iléon terminal, plus étroit.",
    CDU, saisie=unique("+Iléon terminal", "Angle colique gauche", "Pylore", "Jéjunum proximal")))
C(Carte("bili-a-cpl2", "277-04", "mecanismes", "Complications vésiculaires et mécanisme", "match", 3,
    "Complication et mécanisme : appariez.",
    ["Appariement"],
    ["Vésicule", "Lithiase"],
    "Mécanismes",
    "Colique hépatique : obstruction transitoire du canal cystique. Cholécystite : obstruction prolongée puis inflammation et infection. Iléus biliaire : fistule puis calcul bloqué dans l’iléon.",
    CDU, saisie=appariement(("Colique hépatique", "Obstruction cystique brève"), ("Cholécystite aiguë", "Obstruction prolongée et inflammation"), ("Iléus biliaire", "Fistule bilio-digestive"))))
C(Carte("bili-a-epi1", "277-02", "sante-publique", "Lithiase asymptomatique", "unique", 2,
    "Lithiase vésiculaire asymptomatique : risque annuel de devenir symptomatique ?",
    ["1 à 2 %"],
    ["Évolution", "Fréquence"],
    "Risque",
    "La lithiase vésiculaire touche 10 à 20 % des adultes ; elle reste asymptomatique dans environ 80 % des cas et le risque de devenir symptomatique est de 1 à 2 % par an.",
    CDU, saisie=unique("+1 à 2 %", "15 à 20 %", "30 à 40 %", "5 à 10 %")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("bili-c-cal1", "277-03", "maladies", "Types de calculs biliaires", "match", 3,
    "Type de calcul et caractéristique : appariez.",
    ["Appariement"],
    ["Bile", "Lithiase"],
    "Types",
    "Cholestérolique : jaunâtre, formé dans la vésicule, le plus fréquent. Pigmentaire noir : hémolyse, cirrhose, souvent radio-opaque, formé dans la vésicule. Pigmentaire brun : formé dans les voies biliaires infectées et sténosées, par déconjugaison bactérienne de la bilirubine.",
    CDU, saisie=appariement(("Cholestérolique", "Jaunâtre"), ("Pigmentaire noir", "Souvent radio-opaque"), ("Pigmentaire brun", "Voies biliaires infectées"))))

# --- couverture 2026-12 (vague 25) ---
C(Carte("bili-q2-ang1", "277-14", "complications", "Évolution de l’angiocholite", "multiple", 3,
    "Angiocholite : évolutions graves possibles ?",
    ["Choc septique", "Angiocholite urémigène", "Troubles de conscience"],
    ["Bile", "Gravité"],
    "Évolution",
    "Trois évolutions : guérison sous antibiotiques, angiocholite grave (choc septique, angiocholite urémigène avec insuffisance rénale, troubles de conscience ; classification de Tokyo) qui impose un drainage biliaire urgent (CPRE), abcès hépatiques. Triade de Charcot : douleur, fièvre, ictère.",
    TOKYO, saisie=multiple("+Choc septique", "+Angiocholite urémigène", "+Troubles de conscience", "Cholécystite chronique scléroatrophique", "Cirrhose biliaire en 48 heures")))
C(Carte("bili-q2-lv1", "277-08", "signes", "Lithiase vésiculaire symptomatique", "truefalse", 2,
    "Lithiase vésiculaire symptomatique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vésicule", "Calcul"],
    "Diagnostic",
    "Colique hépatique typique : douleur épigastrique ou de l’hypochondre droit, brutale, intense, inhibant l’inspiration (Murphy), irradiant vers l’épaule droite, < 6 h, sans fièvre. Échographie : image hyperéchogène avec cône d’ombre, mobile avec les changements de position.",
    CDU, saisie=vrai_faux("V Cône d’ombre postérieur | Renforcement sans cône d’ombre", "V Calcul mobile avec la position | Calcul fixe quelle que soit la position", "V Pas de fièvre dans la colique simple | Fièvre élevée dans la colique simple")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("bili-r2-mig1", "277-10", "biologie", "Migration lithiasique", "order", 4,
    "Ordre d’apparition des anomalies biologiques lors d’une migration ?",
    ["Ordre"],
    ["Vésicule", "Bilan"],
    "Chronologie",
    "La migration d’un calcul dans la VBP donne une douleur biliaire avec cytolyse précoce et transitoire, puis cholestase avec ictère possible ; le calcul peut aussi passer spontanément dans le duodénum. Elle peut se compliquer d’angiocholite ou de pancréatite aiguë.",
    CDU, saisie=ordre("Douleur biliaire", "Cytolyse transitoire", "Cholestase", "Ictère")))
C(Carte("bili-r2-cho1", "277-23", "prises-en-charge", "Cholécystite aiguë : traitement", "truefalse", 3,
    "Traitement de la cholécystite aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vésicule", "Chirurgie"],
    "Traitement",
    "Cholécystite aiguë : hospitalisation, à jeun, perfusion, antalgiques, antibiothérapie (amoxicilline-acide clavulanique, ou céphalosporine de 3e génération et métronidazole) et cholécystectomie cœlioscopique précoce (< 72 h), qui réduit la durée d’hospitalisation et les complications.",
    TOKYO, saisie=vrai_faux("V Chirurgie précoce < 72 h | Chirurgie après 3 mois en règle", "V Antibiothérapie associée | Antalgique sans antibiotique", "V Cholécystectomie cœlioscopique | Lithotritie de la vésicule")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("bili-s2-ddx1", "277-07", "maladies", "Colique hépatique : différentiels", "multiple", 3,
    "Diagnostics différentiels à évoquer devant une colique hépatique ?",
    ["Infarctus inférieur", "Ulcère perforé", "Pneumopathie de la base droite"],
    ["Épigastre", "Douleur"],
    "Différentiel",
    "Devant une douleur épigastrique évoquant une colique hépatique, éliminer : infarctus du myocarde inférieur (ECG, troponine), ulcère gastroduodénal compliqué (perforation), pancréatite aiguë (lipase) ; une pneumopathie de la base droite peut mimer une pathologie biliaire, comme une appendicite sous-hépatique ou une pyélonéphrite droite.",
    CDU, saisie=multiple("+Infarctus inférieur", "+Ulcère perforé", "+Pneumopathie de la base droite", "Diverticulite sigmoïdienne", "Colique néphrétique gauche")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("bili-u2-cho1", "277-25", "prises-en-charge", "Angiocholite grave", "multiple", 3,
    "Choc septique sur angiocholite : prise en charge ?",
    ["Antibiothérapie IV à large spectre dans l’heure", "Remplissage puis noradrénaline si besoin", "Drainage biliaire urgent par CPRE", "Drainage percutané si CPRE impossible", "Cholécystectomie en urgence première"],
    ["Bile", "Sepsis"],
    "Contrôle de la source",
    "Angiocholite grave avec choc septique : hémocultures, antibiothérapie IV à large spectre dans l’heure, remplissage, noradrénaline si hypotension persistante, et drainage biliaire en urgence par CPRE (sphinctérotomie), à défaut drainage percutané : c’est le contrôle de la source. Cholécystectomie à distance.",
    TOKYO, saisie=multiple("+Antibiothérapie IV à large spectre dans l’heure", "+Remplissage puis noradrénaline si besoin", "+Drainage biliaire urgent par CPRE", "+Drainage percutané si CPRE impossible", "Cholécystectomie en urgence première", "Abstention d’antibiotique avant le drainage")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("bili-w2-dou1", "277-06", "signes", "Douleur biliaire", "truefalse", 2,
    "Colique hépatique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vésicule", "Hypochondre"],
    "Caractéristiques",
    "Colique hépatique : douleur de l’hypochondre droit ou épigastrique, brutale, intense, continue malgré son nom, irradiant à l’épaule droite ou en hémiceinture, inhibant l’inspiration profonde, durant < 6 h. Si fièvre : la fièvre évoque une cholécystite, l’ictère fébrile une angiocholite.",
    CDU, saisie=vrai_faux("V Douleur continue | Douleur intermittente à paroxysmes", "V Inhibe l’inspiration profonde | Soulagée par l’inspiration profonde", "V Fièvre : évoquer une cholécystite | Fièvre : colique simple")))
C(Carte("bili-w2-cho1", "277-19", "imagerie", "Imagerie de la cholécystite", "truefalse", 3,
    "Imagerie de la cholécystite aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vésicule", "Fièvre"],
    "Échographie",
    "Échographie en première intention : paroi épaissie > 4 mm, feuilletée, épanchement périvésiculaire, Murphy échographique, calcul. Scanner en cas de doute ou de suspicion de complication (cholécystite gangreneuse, emphysémateuse, perforation). Une bili-IRM est demandée si un calcul de la VBP est suspecté.",
    CDU, saisie=vrai_faux("V Paroi feuilletée épaissie | Paroi fine de 1 mm", "V Scanner si complication suspectée | Scanner en première intention", "V Bili-IRM si calcul de la VBP suspecté | Bili-IRM avant chaque cholécystectomie")))
C(Carte("bili-w2-lit1", "277-18", "imagerie", "Imagerie de la lithiase biliaire", "match", 3,
    "Associer chaque situation de lithiase biliaire à la conduite d’imagerie.",
    ["Appariement"],
    ["Vésicule", "Cholédoque"],
    "Indications",
    "Lithiase vésiculaire : échographie en première intention. Recherche d’une lithiase de la VBP si cholestase ou antécédent de migration : bili-IRM ou écho-endoscopie, ou cholangiographie peropératoire. Lithiase asymptomatique : pas de surveillance ni de cholécystectomie préventive, sauf exceptions.",
    CDU, saisie=appariement(("Douleur biliaire typique", "Échographie"), ("Cholestase avec suspicion de calcul cholédocien", "Bili-IRM ou écho-endoscopie"), ("Lithiase vésiculaire asymptomatique", "Abstention"))))

# --- couverture 2026-12 (vague 30) ---

# --- couverture 2026-12 (vague 31) ---
C(Carte("bili-y2-del2", "277-26", "prises-en-charge", "Cholécystite vue tardivement", "unique", 3,
    "Cholécystite vue au 10e jour : attitude ?",
    ["Antibiotiques puis chirurgie à 6-8 semaines"],
    ["Vésicule", "Calendrier"],
    "Retard",
    "Au-delà de la première semaine, l’inflammation rend la dissection difficile : antibiothérapie puis cholécystectomie différée à 6-8 semaines ; drainage percutané si échec ou terrain fragile.",
    TOKYO, saisie=unique("+Antibiotiques puis chirurgie à 6-8 semaines", "Abstention et surveillance clinique simple au domicile", "Cholécystectomie immédiate", "Sphinctérotomie endoscopique")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("bili-a3-mir1", "277-09", "maladies", "Syndrome de Mirizzi", "unique", 3,
    "Cholécystite avec ictère par compression de la voie biliaire principale : nom ?",
    ["Syndrome de Mirizzi"],
    ["Vésicule", "Ictère"],
    "Syndrome",
    "Cholécystite aiguë : douleur de l’hypochondre droit > 6 h, fièvre modérée vers 38,5 °C, signe de Murphy (inhibition respiratoire à la palpation), hyperleucocytose ; échographie de confirmation. Ictère : calcul de la voie biliaire principale ou syndrome de Mirizzi (compression par un calcul du collet).",
    CDU, saisie=unique("+Syndrome de Mirizzi", "Syndrome de Budd-Chiari", "Syndrome de Dubin-Johnson", "Syndrome de Gilbert")))
C(Carte("bili-a3-mig1", "277-10", "complications", "Migration lithiasique : complications", "multiple", 2,
    "Migration lithiasique : complications ?",
    ["Angiocholite", "Pancréatite aiguë"],
    ["Calcul", "Cholédoque"],
    "Complications",
    "Migration lithiasique : douleur biliaire, cytolyse précoce et transitoire puis cholestase ; le calcul peut aussi passer spontanément dans le duodénum. Elle peut se compliquer d’angiocholite ou de pancréatite aiguë (doser la lipase) ; bili-IRM ou écho-endoscopie.",
    CDU, saisie=multiple("+Angiocholite", "+Pancréatite aiguë", "Cholécystite gangréneuse", "Hépatite fulminante")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("bili-b3-ang1", "277-14", "prises-en-charge", "Angiocholite : drainage", "unique", 2,
    "Angiocholite grave avec défaillance d’organe : geste urgent ?",
    ["Drainage biliaire endoscopique"],
    ["Bile", "Urgence"],
    "Geste",
    "Angiocholite : triade de Charcot (douleur, fièvre, ictère) ; trois évolutions : guérison sous antibiothérapie, choc septique, ou défaillances d’organe (insuffisance rénale, angiocholite grave, classification de Tokyo), qui impose un drainage biliaire urgent (sphinctérotomie endoscopique).",
    TOKYO, saisie=unique("+Drainage biliaire endoscopique", "Cholécystectomie à froid", "Surveillance sans geste", "Ponction de vésicule à l’aiguille")))
C(Carte("bili-b3-hemo1", "277-11", "biologie", "Angiocholite : biologie", "multiple", 2,
    "Angiocholite lithiasique : anomalies biologiques attendues ?",
    ["Hémocultures souvent positives", "Cholestase", "Syndrome inflammatoire"],
    ["Bile", "Biologie"],
    "Biologie",
    "L’angiocholite associe la triade de Charcot (douleur, fièvre, ictère en 24-48 h) à un syndrome inflammatoire, une cholestase et une cytolyse, des hémocultures souvent positives ; échographie puis bili-IRM ou écho-endoscopie.",
    CDU, saisie=multiple("+Hémocultures souvent positives", "+Cholestase", "+Syndrome inflammatoire", "Lipasémie à 10 fois la normale", "Hémoglobine élevée")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("bili-c3-scan1", "277-17", "imagerie", "Angiocholite : scanner", "unique", 2,
    "Angiocholite, échographie non contributive et doute diagnostique : examen ?",
    ["Scanner abdominal injecté"],
    ["Voie biliaire", "Imagerie"],
    "Examen",
    "Devant une angiocholite : bilan biologique (NFS, CRP, bilan hépatique, lipase, hémocultures, lactates si sepsis) ; échographie en urgence (lithiase vésiculaire, dilatation de la voie biliaire), un scanner en cas de doute diagnostique ou de complication ; bili-IRM ou écho-endoscopie pour confirmer la lithiase de la VBP avant la CPRE thérapeutique.",
    TOKYO, saisie=unique("+Scanner abdominal injecté", "Radiographie d’abdomen sans préparation", "Scintigraphie hépatobiliaire", "Coloscopie")))
C(Carte("bili-c3-colh1", "277-08", "signes", "Colique hépatique", "multiple", 1,
    "Colique hépatique typique : caractéristiques ?",
    ["Irradiation vers l’épaule droite", "Inhibition de l’inspiration", "Durée de moins de 6 heures"],
    ["Vésicule", "Douleur"],
    "Caractéristiques",
    "Diagnostic de la lithiase vésiculaire symptomatique : colique hépatique typique : douleur épigastrique ou de l’hypochondre droit, brutale, intense, irradiant vers l’épaule droite, inhibant l’inspiration, durant moins de 6 h, sans fièvre ; bilan biologique normal ; échographie : calcul hyperéchogène avec cône d’ombre postérieur.",
    CDU, saisie=multiple("+Irradiation vers l’épaule droite", "+Inhibition de l’inspiration", "+Durée de moins de 6 heures", "Fièvre à 39 °C", "Douleur calmée par l’alimentation")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("bili-ov2-dd1", "277-07", "maladies", "Colique hépatique : différentiel pancréatique", "unique", 3,
    "Douleur épigastrique transfixiante, lipasémie à 5 fois la normale : diagnostic ?",
    ["Pancréatite aiguë"],
    ["Biologie", "Épigastre"],
    "Différentiel",
    "Devant une douleur évoquant une colique hépatique, trois diagnostics différentiels principaux : pancréatite aiguë (lipasémie > 3 fois la normale), infarctus du myocarde inférieur (ECG, troponine), ulcère gastroduodénal ; une lithiase biliaire peut d’ailleurs être la cause de la pancréatite.",
    CDU, saisie=unique("+Pancréatite aiguë", "Colique hépatique simple", "Cholécystite aiguë", "Ulcère gastroduodénal")))
C(Carte("bili-d3-cho1", "277-23", "prises-en-charge", "Cholécystite : chirurgie", "unique", 2,
    "Cholécystite aiguë lithiasique : traitement chirurgical ?",
    ["Cholécystectomie cœlioscopique précoce"],
    ["Vésicule", "Chirurgie"],
    "Chirurgie",
    "Cholécystite aiguë lithiasique : hospitalisation, à jeun, antalgiques, antibiothérapie IV (amoxicilline-acide clavulanique), cholécystectomie cœlioscopique précoce dans les 24-48 h (au plus tard 7 jours) ; drainage percutané si patient inopérable avec forme grave.",
    CDU, saisie=unique("+Cholécystectomie cœlioscopique précoce", "Cholécystectomie différée à 3 mois après refroidissement", "CPRE avec sphinctérotomie", "Lithotritie extracorporelle")))
C(Carte("bili-d3-mig1", "277-20", "imagerie", "Migration lithiasique : imagerie", "match", 2,
    "Risque de lithiase de la VBP et conduite : appariez.",
    ["Appariement"],
    ["Voies biliaires", "Calcul"],
    "Conduite",
    "Migration lithiasique : échographie en première intention (peu sensible pour la VBP) ; risque élevé (calcul visible dans la VBP, angiocholite) : CPRE d’emblée ; risque intermédiaire (VBP dilatée, cholestase) : écho-endoscopie (la plus sensible pour les petits calculs) ou bili-IRM ; risque faible : cholécystectomie avec ou sans cholangiographie peropératoire.",
    CDU, saisie=appariement(("Calcul visible dans la VBP", "CPRE"), ("Risque intermédiaire", "Écho-endoscopie ou bili-IRM"), ("Risque faible", "Cholécystectomie"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("bili-e3-cpl1", "277-26", "complications", "Cholécystite : complications", "multiple", 2,
    "Cholécystite aiguë : complications ?",
    ["Perforation", "Iléus biliaire", "Cholécystite gangréneuse"],
    ["Vésicule", "Infection"],
    "Complications",
    "Complications de la cholécystite aiguë : cholécystite gangréneuse, perforation (péritonite biliaire, abcès sous-hépatique), plastron vésiculaire, fistule bilio-digestive (iléus biliaire), cholécystite emphysémateuse (diabétique) ; traitement : antibiothérapie et cholécystectomie cœlioscopique précoce (dans les 72 h).",
    TOKYO, saisie=multiple("+Perforation", "+Iléus biliaire", "+Cholécystite gangréneuse", "Achalasie", "Ulcère duodénal")))
C(Carte("bili-e3-chol1", "277-15", "etiologies", "Lithiase cholestérolique : médicaments", "multiple", 3,
    "Lithiase cholestérolique : médicaments favorisants ?",
    ["Fibrates", "Analogues de la somatostatine", "Œstrogènes"],
    ["Vésicule", "Médicament"],
    "Médicaments",
    "Six facteurs de risque de calculs cholestéroliques : âge, sexe féminin, œstrogènes et grossesse, obésité et syndrome métabolique, amaigrissement rapide (chirurgie bariatrique), facteurs génétiques ; médicaments : œstrogènes, fibrates, analogues de la somatostatine (octréotide), ceftriaxone (boue biliaire).",
    CDU, saisie=multiple("+Fibrates", "+Analogues de la somatostatine", "+Œstrogènes", "Acide ursodésoxycholique", "Régime riche en fibres")))
C(Carte("bili-e3-ang1", "277-24", "prises-en-charge", "Angiocholite : drainage", "unique", 2,
    "Angiocholite lithiasique : technique de drainage de première intention ?",
    ["Sphinctérotomie endoscopique"],
    ["Voies biliaires", "Drainage"],
    "Drainage",
    "Traitement de l’angiocholite aiguë : antibiothérapie IV active sur entérobactéries et anaérobies + drainage biliaire (urgent si grave : choc, défaillance) par cathétérisme rétrograde (CPRE) avec sphinctérotomie endoscopique et extraction du calcul ; drainage percutané si échec ; cholécystectomie à distance.",
    TOKYO, saisie=unique("+Sphinctérotomie endoscopique", "Cholécystectomie en urgence d’emblée", "Drainage chirurgical par laparotomie", "Ponction-aspiration échoguidée de la vésicule")))
C(Carte("bili-e3-echo1", "277-13", "imagerie", "Cholécystite : Murphy échographique", "unique", 2,
    "Douleur maximale au passage de la sonde sur la vésicule : nom ?",
    ["Signe de Murphy échographique"],
    ["Vésicule", "Échographie"],
    "Signe",
    "Échographie de la cholécystite aiguë : paroi vésiculaire épaissie (> 4 mm), feuilletée (double contour), calcul enclavé dans le collet, signe de Murphy échographique (douleur au passage de la sonde), épanchement périvésiculaire ; vésicule distendue.",
    CHIR, saisie=unique("+Signe de Murphy échographique", "Signe de Courvoisier", "Signe de Cullen", "Signe du croissant gazeux sous-phrénique")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("bili-f3-chol1", "277-22", "prises-en-charge", "Lithiase biliaire : indications particulières", "multiple", 3,
    "Lithiase vésiculaire asymptomatique : situations justifiant une cholécystectomie ?",
    ["Vésicule porcelaine", "Calcul de plus de 3 cm", "Polype vésiculaire de plus de 1 cm"],
    ["Bile", "Chirurgie"],
    "Indications",
    "Lithiase vésiculaire symptomatique : cholécystectomie cœlioscopique ; asymptomatique : abstention, sauf situations particulières : vésicule porcelaine, calcul > 3 cm, polype > 1 cm associé, drépanocytose (discutée), avant greffe ou chirurgie bariatrique selon les équipes ; colique hépatique : antalgiques, antispasmodiques.",
    CHIR, saisie=multiple("+Vésicule porcelaine", "+Calcul de plus de 3 cm", "+Polype vésiculaire de plus de 1 cm", "Découverte fortuite à 80 ans", "Calcul unique de 5 mm asymptomatique")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("bili-g3-chol2", "277-09", "imagerie", "Cholécystite : échographie", "multiple", 2,
    "Cholécystite aiguë lithiasique : quels signes à l’imagerie ?",
    ["Paroi épaissie feuilletée", "Murphy échographique", "Épanchement périvésiculaire"],
    ["Vésicule", "Imagerie"],
    "Échographie",
    "Cholécystite aiguë lithiasique : échographie : calculs vésiculaires, paroi épaissie (> 4 mm) feuilletée, épanchement périvésiculaire, signe de Murphy échographique ; traitement : antibiothérapie et cholécystectomie cœlioscopique précoce (< 72 h) ; complications : perforation, péritonite, syndrome de Mirizzi.",
    TOKYO, saisie=multiple("+Paroi épaissie feuilletée", "+Murphy échographique", "+Épanchement périvésiculaire", "Voies biliaires intrahépatiques dilatées isolées", "Aérobilie")))
C(Carte("bili-g3-mig1", "277-10", "prises-en-charge", "Migration lithiasique : traitement", "unique", 3,
    "Calcul de la voie biliaire principale : traitement le plus fréquent ?",
    ["Sphinctérotomie endoscopique"],
    ["Bile", "Calcul"],
    "Traitement",
    "Lithiase de la voie biliaire principale : diagnostic par écho-endoscopie ou bili-IRM ; extraction par sphinctérotomie endoscopique (CPRE) ou chirurgie (cœlioscopie avec exploration de la voie biliaire) ; cholécystectomie associée pour éviter les récidives.",
    CHIR, saisie=unique("+Sphinctérotomie endoscopique", "Acide ursodésoxycholique au long cours", "Lithotritie extracorporelle", "Surveillance clinique simple")))
C(Carte("bili-g3-ang1", "277-14", "prises-en-charge", "Angiocholite : antibiothérapie", "multiple", 2,
    "Angiocholite aiguë : prise en charge ?",
    ["Hémocultures", "Antibiothérapie IV", "Drainage biliaire endoscopique"],
    ["Bile", "Infection"],
    "Prise en charge",
    "Angiocholite : hospitalisation, hémocultures, antibiothérapie IV probabiliste active sur les entérobactéries et les anaérobies (céftriaxone + métronidazole ou amoxicilline-acide clavulanique selon gravité), drainage biliaire (CPRE) urgent si grave ou dans les 48-72 h sinon ; évolution : guérison, choc septique, insuffisance rénale (angiocholite urémigène), abcès hépatiques.",
    TOKYO, saisie=multiple("+Hémocultures", "+Antibiothérapie IV", "+Drainage biliaire endoscopique", "Cholécystectomie en urgence sans drainage", "Antibiothérapie orale à domicile")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("bili-i3-angio1", "277-17", "imagerie", "Angiocholite : examens", "multiple", 2,
    "Angiocholite : bilan de première intention en urgence ?",
    ["Hémocultures", "Échographie abdominale", "Lactates si sepsis"],
    ["Bile", "Fièvre"],
    "Bilan",
    "Angiocholite : bilan hépatique (cholestase, cytolyse), lipase, NFS, CRP, hémocultures, lactates si sepsis ; échographie abdominale (dilatation des voies biliaires, lithiase vésiculaire) ; si doute sur une lithiase de la VBP : bili-IRM ou écho-endoscopie pour confirmer avant la CPRE thérapeutique.",
    TOKYO, saisie=multiple("+Hémocultures", "+Échographie abdominale", "+Lactates si sepsis", "Coloscopie en urgence", "Ponction lombaire")))
C(Carte("bili-i3-cpl1", "277-28", "complications", "Cholécystite : complications septiques", "multiple", 2,
    "Cholécystite qui s’aggrave malgré les antibiotiques : complications infectieuses ?",
    ["Péritonite biliaire", "Abcès sous-hépatique", "Cholécystite emphysémateuse du diabétique"],
    ["Vésicule", "Fièvre"],
    "Complications",
    "Complications septiques de la cholécystite : abcès sous-hépatique localisé, perforation avec péritonite biliaire généralisée, cholécystite gangréneuse ou emphysémateuse (diabétique, anaérobies), fistule bilio-digestive (iléus biliaire), choc septique.",
    TOKYO, saisie=multiple("+Péritonite biliaire", "+Abcès sous-hépatique", "+Cholécystite emphysémateuse du diabétique", "Pancréatite chronique calcifiante", "Ulcère gastrique")))
C(Carte("bili-i3-choc1", "277-25", "prises-en-charge", "Angiocholite grave : traitement", "order", 3,
    "Fièvre, ictère et hypotension : classer les gestes dans le temps",
    ["Ordre"],
    ["Bile", "Choc"],
    "Choc",
    "Angiocholite grave avec choc septique : hémocultures, antibiothérapie IV à large spectre dans l’heure (C3G + métronidazole ou pipéracilline-tazobactam), remplissage puis noradrénaline si hypotension persistante, drainage biliaire en urgence par CPRE (à défaut drainage percutané) : seul contrôle de la source.",
    TOKYO, saisie=ordre("Hémocultures", "Antibiothérapie IV dans l’heure", "Noradrénaline si hypotension persistante", "Drainage biliaire par CPRE")))
C(Carte("bili-i3-cholt1", "277-23", "prises-en-charge", "Cholécystite aiguë : traitement", "multiple", 2,
    "Cholécystite aiguë : principes du traitement ?",
    ["Cholécystectomie précoce", "Amoxicilline-acide clavulanique", "Drainage percutané si inopérable"],
    ["Vésicule", "Chirurgie"],
    "Traitement",
    "Cholécystite aiguë : hospitalisation, perfusion, antalgiques, antibiothérapie (amoxicilline-acide clavulanique ou céphalosporine de 3e génération + métronidazole) ; cholécystectomie cœlioscopique précoce, au plus tard 7 jours, qui réduit la durée d’hospitalisation et les complications ; drainage percutané de la vésicule si patient inopérable.",
    TOKYO, saisie=multiple("+Cholécystectomie précoce", "+Amoxicilline-acide clavulanique", "+Drainage percutané si inopérable", "Cholécystectomie différée à 6 mois en règle", "Abstention thérapeutique")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("bili-j3-col1", "277-08", "signes", "Colique hépatique", "truefalse", 2,
    "Colique hépatique simple, biologie et échographie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vésicule", "Douleur"],
    "Colique",
    "Colique hépatique typique : douleur épigastrique ou de l’hypochondre droit, brutale, inhibant l’inspiration, durant moins de 6 heures ; biologie normale dans la colique simple (sinon cholécystite, angiocholite, pancréatite) ; échographie de sensibilité > 95 % pour la lithiase vésiculaire.",
    CDU, saisie=vrai_faux("V Biologie normale dans la colique simple | Cholestase marquée dans la colique simple", "V Échographie sensible à plus de 95 % | Échographie sensible à 50 %", "F Douleur au-delà de 24 h typique d’une colique simple | Douleur au-delà de 6 h évoquant une cholécystite")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("bili-k3-angt1", "277-24", "prises-en-charge", "Angiocholite : traitement", "truefalse", 2,
    "Traitement de l’angiocholite aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Bile", "Fièvre"],
    "Drainage",
    "Deux principes : antibiothérapie IV probabiliste active sur les bacilles à Gram négatif (entérobactéries) et anaérobies (céphalosporine de 3e génération + métronidazole, ou pipéracilline-tazobactam si gravité), et drainage biliaire par CPRE (sphinctérotomie, extraction), en urgence si choc, sinon dans les 24 à 48 heures ; drainage percutané si échec.",
    TOKYO, saisie=vrai_faux("V Drainage par CPRE | Drainage par cholécystectomie en urgence", "V CPRE dans les 24 à 48 heures | CPRE après 3 mois", "F Antibiothérapie anti-Gram positif | Antibiothérapie anti-Gram négatif")))
C(Carte("bili-k3-irm1", "277-12", "imagerie", "Bili-IRM : empierrement cholédocien", "truefalse", 2,
    "Bili-IRM d’une lithiase de la voie biliaire principale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Bile", "IRM"],
    "Lacunes",
    "En bili-IRM (séquences pondérées T2, bile en hypersignal), les calculs apparaissent comme des images lacunaires en hyposignal, arrondies, au sein d’une VBP dilatée ; empierrement si calculs multiples ; traitement par CPRE ou chirurgie.",
    CDU, saisie=vrai_faux("V Calculs en hyposignal T2 | Calculs en hypersignal T2", "V Bile en hypersignal T2 | Bile en hyposignal T2", "F Injection de gadolinium nécessaire | Pas d’injection nécessaire")))
C(Carte("bili-k3-chol1", "277-13", "imagerie", "Cholécystite aiguë : échographie", "multiple", 2,
    "Échographie de cholécystite aiguë : signes ?",
    ["Paroi épaissie feuilletée", "Calcul enclavé dans le collet", "Douleur au passage de la sonde"],
    ["Vésicule", "Échographie"],
    "Signes",
    "Échographie de cholécystite aiguë : épaississement de la paroi vésiculaire (> 4 mm, aspect feuilleté), vésicule distendue, calcul enclavé dans le collet, épanchement périvésiculaire, signe de Murphy échographique (douleur au passage de la sonde), hyperhémie pariétale au doppler.",
    CDU, saisie=multiple("+Paroi épaissie feuilletée", "+Calcul enclavé dans le collet", "+Douleur au passage de la sonde", "Pneumobilie", "Paroi fine régulière")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("bili-m3-trt1", "277-22", "prises-en-charge", "Lithiase biliaire symptomatique : traitement", "truefalse", 2,
    "Traitement de la lithiase biliaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vésicule", "Calcul"],
    "Traitement",
    "La lithiase asymptomatique ne se traite pas, sauf situations particulières (drépanocytose, chirurgie bariatrique selon les équipes, vésicule porcelaine) ; la crise de colique hépatique se traite par antalgiques ; une lithiase vésiculaire symptomatique impose une cholécystectomie cœlioscopique programmée ; compliquée (cholécystite) : cholécystectomie précoce ; lithiase de la voie biliaire principale : sphinctérotomie endoscopique ou extraction chirurgicale.",
    CHIR, saisie=vrai_faux("V Lithiase symptomatique : cholécystectomie programmée | Lithiase symptomatique : surveillance", "V Asymptomatique : abstention | Asymptomatique : cholécystectomie", "F Colique hépatique : antibiotiques | Colique hépatique : antalgiques")))
C(Carte("bili-m3-chol1", "277-09", "signes", "Cholécystite aiguë : diagnostic", "truefalse", 2,
    "Cholécystite aiguë lithiasique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vésicule", "Fièvre"],
    "Cholécystite",
    "Cholécystite aiguë lithiasique (compression par un calcul du collet) : douleur de l’hypochondre droit prolongée (> 6 h), fièvre modérée vers 38,5 °C, signe de Murphy (inhibition respiratoire à la palpation) ; biologie : syndrome inflammatoire sans cholestase importante (sinon calcul de la voie biliaire principale) ; échographie ; antibiothérapie et cholécystectomie cœlioscopique précoce.",
    TOKYO, saisie=vrai_faux("V Fièvre modérée vers 38,5 °C | Fièvre à 40 °C avec frissons et ictère", "V Arrêt de l’inspiration à la palpation | Défense généralisée", "F Cholécystectomie à distance de 6 mois | Cholécystectomie cœlioscopique précoce")))
C(Carte("bili-m3-mig1", "277-10", "biologie", "Migration lithiasique", "truefalse", 2,
    "Migration d’un calcul dans la voie biliaire principale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Bile", "Calcul"],
    "Migration",
    "La migration d’un calcul dans la VBP donne une douleur biliaire avec cytolyse précoce (transaminases parfois supérieures à 10 fois la normale dans les premières heures, puis cholestase) ; doser la lipase (pancréatite) ; diagnostic par écho-endoscopie ou bili-IRM ; le calcul peut aussi passer spontanément dans le duodénum ; traitement : sphinctérotomie endoscopique ou cœlioscopie avec exploration de la voie biliaire, cholécystectomie associée pour éviter les récidives.",
    CDU, saisie=vrai_faux("V Cytolyse précoce parfois > 10N | Cytolyse tardive après 1 semaine", "V Écho-endoscopie ou bili-IRM | Scintigraphie osseuse", "F Cholécystectomie inutile après extraction | Cholécystectomie associée")))
C(Carte("bili-m3-ang1", "277-11", "signes", "Angiocholite", "order", 2,
    "Triade de Charcot : remettre les signes dans l’ordre d’apparition",
    ["Ordre"],
    ["Bile", "Fièvre"],
    "Charcot",
    "L’angiocholite associe la triade de Charcot s’installant en 24 à 48 heures : douleur de l’hypochondre droit, puis fièvre élevée avec frissons, puis ictère ; biologie : syndrome inflammatoire, cholestase, cytolyse, hémocultures (entérobactéries) ; imagerie : échographie, bili-IRM, écho-endoscopie ; drainage biliaire endoscopique et antibiothérapie.",
    TOKYO, saisie=ordre("Douleur de l’hypochondre droit", "Fièvre avec frissons", "Ictère", "Drainage biliaire")))
C(Carte("bili-m3-ang2", "277-14", "prises-en-charge", "Angiocholite : évolutions", "truefalse", 2,
    "Évolution et traitement d’une angiocholite : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Bile", "Sepsis"],
    "Évolutions",
    "Trois évolutions possibles de l’angiocholite : favorable sous antibiotiques, choc septique, angiocholite urémigène avec insuffisance rénale ; la gravité se juge sur les défaillances d’organe (classification de Tokyo) ; antibiothérapie IV probabiliste active sur les entérobactéries (amoxicilline-acide clavulanique ou C3G ± métronidazole selon gravité) et drainage biliaire endoscopique en urgence si grave, dans les 48-72 h sinon.",
    TOKYO, saisie=vrai_faux("V Drainage en urgence si grave | Drainage à 3 mois si grave", "V Angiocholite urémigène | Angiocholite hémorragique cérébrale", "F Gravité jugée sur le niveau de fièvre | Gravité jugée sur les défaillances d’organe")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("bili-n3-cho1", "277-23", "prises-en-charge", "Cholécystite aiguë : traitement", "truefalse", 2,
    "Cholécystite aiguë lithiasique : traitement, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vésicule", "Chirurgie"],
    "Traitement",
    "Traitement : hospitalisation, à jeun, perfusion, antalgiques, antibiothérapie (amoxicilline-acide clavulanique ou céphalosporine de 3e génération + métronidazole selon la gravité), cholécystectomie cœlioscopique précoce, au mieux 24-48 h et au plus tard 7 jours, qui réduit la durée d’hospitalisation et les complications ; drainage percutané si patient inopérable.",
    CHIR, saisie=vrai_faux("V Cholécystectomie précoce | Cholécystectomie différée à 3 mois", "V C3G + métronidazole possible | Fluoroquinolone en monothérapie recommandée", "F Chirurgie au-delà de 3 semaines préférable | Chirurgie dans les 7 jours préférable")))
C(Carte("bili-n3-ang1", "277-17", "imagerie", "Angiocholite : imagerie", "order", 2,
    "Suspicion d’angiocholite lithiasique : remettre les examens dans l’ordre",
    ["Ordre"],
    ["Voies biliaires", "Urgence"],
    "Imagerie",
    "Devant une angiocholite : échographie abdominale en urgence (lithiase vésiculaire, dilatation des voies biliaires), complétée d’un scanner si doute ou recherche de complication ; si le doute persiste sur une lithiase de la voie biliaire principale : bili-IRM ou écho-endoscopie pour confirmer la lithiase de la VBP avant la CPRE thérapeutique.",
    TOKYO, saisie=ordre("Échographie abdominale en urgence", "Bili-IRM ou écho-endoscopie si doute", "CPRE avec sphinctérotomie", "Cholécystectomie à distance")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("bili-p3-img1", "277-11", "imagerie", "Angiocholite : imagerie de l’obstacle", "multiple", 2,
    "Angiocholite aiguë : examens pour visualiser l’obstacle biliaire ?",
    ["Échographie abdominale", "Bili-IRM", "Écho-endoscopie"],
    ["Voies biliaires", "Fièvre"],
    "Imagerie",
    "Angiocholite aiguë : triade de Charcot (douleur, fièvre, ictère en 24 à 48 h) ; biologie : syndrome inflammatoire, cholestase, cytolyse, hémocultures (entérobactéries, entérocoque, anaérobies) ; imagerie : échographie en première intention (dilatation des voies biliaires), puis bili-IRM ou écho-endoscopie pour visualiser un calcul de la voie biliaire principale.",
    CDU, saisie=multiple("+Échographie abdominale", "+Bili-IRM", "+Écho-endoscopie", "Scintigraphie hépatobiliaire", "Coloscopie")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-277-01", "277-01", "maladies", "Lithiase biliaire", "unique", 4,
    "Calcul vésiculaire sans aucun symptôme : quelle prise en charge ?",
    ["Abstention"],
    ["80 % des porteurs", "Pas de suivi"],
    "Diagnostic",
    "Pas de chirurgie sauf situations rares (vésicule porcelaine).",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Abstention", "Cholécystectomie préventive", "Dissolution par antibiotique", "Surveillance mensuelle")))
C(Carte("v70-277-02", "277-28", "complications", "Lithiase biliaire", "unique", 5,
    "Cholécystite : quelle communication explique un iléus biliaire ?",
    ["Fistule bilio-digestive"],
    ["Aérobilie", "Calcul dans le grêle"],
    "Complication",
    "Le calcul passe dans le duodénum par une fistule et se bloque dans l’iléon.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Fistule bilio-digestive", "Hernie hiatale", "Sténose du pylore", "Shunt porto-cave")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-277-03", "277-01", "complications", "Lithiase biliaire", "unique", 7,
    "Calcul enclavé dans le collet comprimant la voie principale : quel syndrome ?",
    ["Mirizzi"],
    ["Ictère", "Cholédoque libre de calcul"],
    "Complication",
    "Bouveret : calcul bloqué dans le duodénum.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Mirizzi", "Bouveret", "Budd-Chiari", "Zollinger-Ellison")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-277-04", "277-20", "imagerie", "Lithiase biliaire", "unique", 7,
    "Échographie : quel signe indirect d’un calcul du cholédoque ?",
    ["Voie biliaire dilatée"],
    ["Cholédoque > 7 mm", "Calcul souvent masqué"],
    "Imagerie",
    "Gaz duodénaux gênants.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Voie biliaire dilatée", "Vésicule absente", "Foie hyperéchogène", "Paroi gastrique épaisse")))
C(Carte("v70-277-05", "277-20", "imagerie", "Lithiase biliaire", "unique", 7,
    "CPRE : pourquoi n’est-elle plus un examen diagnostique ?",
    ["Risque de pancréatite"],
    ["Remplacée par bili-IRM", "Geste thérapeutique"],
    "Exploration",
    "Sphinctérotomie et extraction.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Risque de pancréatite", "Coût du gel", "Allergie constante", "Image floue")))
C(Carte("v70-277-06", "277-20", "imagerie", "Lithiase biliaire", "unique", 7,
    "Écho-endoscopie biliaire : quelle contrainte par rapport à la bili-IRM ?",
    ["Anesthésie générale"],
    ["Meilleure pour petits calculs", "Sphinctérotomie enchaînée"],
    "Imagerie",
    "Bili-IRM : non invasive.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Anesthésie générale", "Injection d’iode", "Trois jours d’hospitalisation", "Irradiation")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-277-07", "277-01", "imagerie", "Lithiase biliaire", "unique", 7,
    "Aérobilie et occlusion du grêle : quel diagnostic ?",
    ["Iléus biliaire"],
    ["Fistule cholécystoduodénale", "Triade de Rigler"],
    "Imagerie",
    "Calcul bloqué à la valvule.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Iléus biliaire", "Angiocholite", "Hernie étranglée", "Mirizzi")))
C(Carte("v70-277-08", "277-06", "signes", "Lithiase biliaire", "unique", 7,
    "Douleur biliaire : où se projette-t-elle en arrière ?",
    ["Pointe de l’omoplate droite"],
    ["Hémiceinture, en bretelle", "Nuit, après repas"],
    "Sémiologie",
    "Épigastre dans deux tiers des cas.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Pointe de l’omoplate droite", "Lombes gauches", "Coccyx", "Nuque")))
C(Carte("v70-277-09", "277-08", "imagerie", "Lithiase biliaire", "unique", 7,
    "Calcul biliaire : dans quelle partie de la vésicule s’enclave-t-il ?",
    ["Collet"],
    ["Canal cystique", "Distension douloureuse"],
    "Imagerie",
    "Obstruction transitoire : colique.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Collet", "Fond", "Corps", "Séreuse")))
C(Carte("v70-277-10", "277-09", "complications", "Cholécystite", "unique", 7,
    "Cholécystite : quelle perforation migre un calcul vers l’iléon ?",
    ["Iléus biliaire"],
    ["Fistule cholécystoduodénale", "Aérobilie"],
    "Complication",
    "Occlusion du sujet âgé.",
    ("Tokyo Guidelines 2018 · Acute cholangitis and cholecystitis, J Hepatobiliary Pancreat Sci 2018", "https://doi.org/10.1002/jhbp.512"), saisie=unique("+Iléus biliaire", "Hémobilie", "Péritonite stercorale", "Volvulus")))
C(Carte("v70-277-11", "277-11", "biologie", "Angiocholite", "unique", 7,
    "Angiocholite : quelle bactérie en premier ?",
    ["Escherichia coli"],
    ["Hémoculture souvent positive", "Origine digestive"],
    "Microbiologie",
    "Klebsiella puis entérocoque.",
    ("Tokyo Guidelines 2018 · Acute cholangitis and cholecystitis, J Hepatobiliary Pancreat Sci 2018", "https://doi.org/10.1002/jhbp.512"), saisie=unique("+Escherichia coli", "Streptocoque A", "Pneumocoque", "Candida")))
C(Carte("v70-277-12", "277-22", "complications", "Lithiase biliaire", "unique", 7,
    "Cholécystectomie : quelle complication redoutée du geste ?",
    ["Plaie de la voie principale"],
    ["0,3 à 0,5 %", "Clip mal placé"],
    "Repère",
    "Exposer le triangle de Calot.",
    ("Collège français de chirurgie digestive · Référentiel, item 277", "https://www.snfcp.org"), saisie=unique("+Plaie de la voie principale", "Embolie graisseuse", "Fistule trachéale", "Perforation vésicale")))
C(Carte("v70-277-13", "277-24", "medicaments", "Angiocholite", "unique", 7,
    "Angiocholite : quelle durée d’antibiotique après drainage efficace ?",
    ["3 à 7 jours"],
    ["C3G et métronidazole", "Bactériémie : plus long"],
    "Délai",
    "Hémocultures d’emblée.",
    ("Tokyo Guidelines 2018 · Acute cholangitis and cholecystitis, J Hepatobiliary Pancreat Sci 2018", "https://doi.org/10.1002/jhbp.512"), saisie=unique("+3 à 7 jours", "12 heures", "6 semaines", "3 mois")))
C(Carte("v70-277-14", "277-25", "biologie", "Angiocholite", "unique", 7,
    "Angiocholite grave : quel trouble de coagulation corrige la vitamine K ?",
    ["TP bas par cholestase"],
    ["Malabsorption lipidique", "Facteur V normal"],
    "Nutrition",
    "Voie intraveineuse.",
    ("Tokyo Guidelines 2018 · Acute cholangitis and cholecystitis, J Hepatobiliary Pancreat Sci 2018", "https://doi.org/10.1002/jhbp.512"), saisie=unique("+TP bas par cholestase", "Thrombopénie", "TCA isolé", "Déficit en facteur XIII")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-277-15", "277-02", "sante-publique", "Lithiase biliaire", "unique", 7,
    "Calculs vésiculaires : quelle fréquence en population adulte ?",
    ["≈ 10 à 15 %"],
    ["Femme, âge, obésité", "80 % muets"],
    "Santé publique",
    "Après 60 ans : 20-30 %.",
    ("HAS · Lithiase biliaire, indications de la cholécystectomie, 2013", "https://www.has-sante.fr"), saisie=unique("+≈ 10 à 15 %", "≈ 1 %", "≈ 50 %", "≈ 80 %")))
C(Carte("v70-277-16", "277-21", "complications", "Lithiase biliaire", "unique", 7,
    "CPRE : quelle complication la plus fréquente ?",
    ["Pancréatite aiguë"],
    ["≈ 5 %", "Indométacine rectale préventive"],
    "Repère",
    "Lipasémie si douleur.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Pancréatite aiguë", "Perforation", "Hémorragie", "Angiocholite")))
C(Carte("v71-277-01", "277-12", "imagerie", "Aérobilie ou calcul", "unique", 10,
    "Bili-IRM : image arrondie flottant à la surface de la bile. Nature ?",
    ["Bulle d’air"],
    ["Patient sur le dos", "Hyposignal"],
    "Nature",
    "L’air monte, le calcul tombe dans la partie déclive. L’aérobilie est fréquente après sphinctérotomie.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Bulle d’air", "Calcul", "Tumeur", "Caillot")))
C(Carte("v71-277-02", "277-12", "imagerie", "Voie biliaire remplie", "unique", 7,
    "Voie biliaire principale remplie de calculs du hile à la papille : quel nom ?",
    ["Empierrement"],
    ["Bili-IRM", "Angiocholite"],
    "Nom",
    "Plusieurs séances d’endoscopie ou une chirurgie sont parfois nécessaires.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Empierrement", "Cholestérolose", "Pneumobilie", "Sténose de Klatskin")))
C(Carte("v71-277-03", "277-12", "imagerie", "Vide qui flotte", "unique", 8,
    "Sphinctérotomie il y a un mois, vide arrondi au-dessus de la bile : quelle nature ?",
    ["Bulle d’air"],
    ["Partie haute", "Calcul en bas"],
    "Nature",
    "L’air monte, le calcul tombe. Changer de position lève le doute.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Bulle d’air", "Calcul", "Tumeur", "Parasite")))
C(Carte("v71-277-04", "277-14", "scores", "Trois grades de Tokyo", "unique", 4,
    "Classification de Tokyo de l’angiocholite : qu’est-ce qui définit la forme sévère ?",
    ["Défaillances d’organe"],
    ["Choc, confusion, oligurie", "Drainage urgent"],
    "Critère",
    "Une seule suffit pour drainer en urgence.",
    ("Tokyo Guidelines 2018 · Acute cholangitis and cholecystitis, J Hepatobiliary Pancreat Sci 2018", "https://doi.org/10.1002/jhbp.512"), saisie=unique("+Défaillances d’organe", "Taille du calcul en millimètres", "Taux de bilirubine", "Intensité de la douleur")))
C(Carte("v71-277-05", "277-07", "maladies", "Une douleur qui descend", "unique", 2,
    "Douleur du flanc droit vers la bourse, agitation, hématurie : quel diagnostic ?",
    ["Colique néphrétique droite"],
    ["Bandelette", "Dilatation pyélique"],
    "Diagnostic",
    "Le malade ne trouve aucune position calmante.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Colique néphrétique droite", "Colique hépatique", "Appendicite", "Torsion du testicule gauche")))
C(Carte("v71-277-06", "277-07", "imagerie", "Un ventre qui tousse", "unique", 3,
    "Mal sous les côtes à droite, 39 °C, polypnée, écho normale : quelle imagerie ?",
    ["Radiographie thoracique"],
    ["Foyer de la base", "Crépitants"],
    "Imagerie",
    "Une pneumonie de la base simule une cholécystite.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Radiographie thoracique", "Cholangio-IRM", "Coloscopie", "Urographie intraveineuse")))
C(Carte("v71-277-07", "277-07", "maladies", "En barre, vers le dos", "unique", 1,
    "Douleur en barre soulagée penché en avant, lipase très haute : quelle maladie ?",
    ["Pancréatite aiguë"],
    ["Lithiase ou alcool", "Seuil de trois fois la normale"],
    "Maladie",
    "Calcul et alcool en sont les deux grandes causes.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Pancréatite aiguë", "Colique hépatique simple", "Infarctus inférieur", "Ulcère duodénal")))
C(Carte("v71-277-08", "277-17", "imagerie", "Un chiffre à lire", "unique", 2,
    "Cholédoque à 12 mm à l’échographie : comment nommer cette anomalie ?",
    ["Dilatation de la voie biliaire principale"],
    ["Plus de 7 mm", "Obstacle en aval"],
    "Anomalie",
    "Au-delà de 7 mm, un obstacle est à chercher.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Dilatation de la voie biliaire principale", "Épaississement de la paroi vésiculaire simple", "Kyste du foie", "Calibre normal")))
C(Carte("v71-277-09", "277-01", "prises-en-charge", "Laisser dormir la pierre", "unique", 1,
    "Lithiase vésiculaire vue lors d’une échographie rénale, aucun symptôme : que faire ?",
    ["Abstention"],
    ["Risque de complication faible", "Exception : vésicule porcelaine"],
    "Conduite",
    "La chirurgie est réservée aux calculs symptomatiques.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Abstention", "Cholécystectomie préventive", "Lithotritie", "Acide ursodésoxycholique à vie")))
C(Carte("v71-277-10", "277-01", "etiologies", "Un calcul mal placé", "unique", 2,
    "Ictère par compression extrinsèque du canal hépatique, vésicule scléroatrophique : quel nom propre ?",
    ["Mirizzi"],
    ["Collet vésiculaire ou cystique", "Fistule possible"],
    "Syndrome",
    "Une fistule cholécystobiliaire peut se former.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Mirizzi", "Lemmel", "Bouveret", "Budd-Chiari")))
C(Carte("v71-277-11", "277-11", "signes", "Un jour après l’autre", "unique", 2,
    "Douleur, puis fièvre, puis jaunisse : en combien de temps la triade d’une angiocholite se complète-t-elle ?",
    ["24 à 48 heures"],
    ["Ordre évocateur", "Sepsis possible avant la fin"],
    "Délai",
    "Le sepsis peut précéder la fin de la triade.",
    ("Tokyo Guidelines 2018 · Acute cholangitis and cholecystitis, J Hepatobiliary Pancreat Sci 2018", "https://doi.org/10.1002/jhbp.512"), saisie=unique("+24 à 48 heures", "10 à 30 minutes", "7 à 10 jours", "3 à 4 semaines")))
C(Carte("v71-277-12", "277-11", "germes", "Un germe venu de l’intestin", "unique", 1,
    "Bile purulente mise en culture : quelle entérobactérie attend-on le plus ?",
    ["Escherichia coli"],
    ["Klebsiella, entérocoque aussi", "Origine digestive"],
    "Germe",
    "Klebsiella et entérocoques suivent.",
    ("Tokyo Guidelines 2018 · Acute cholangitis and cholecystitis, J Hepatobiliary Pancreat Sci 2018", "https://doi.org/10.1002/jhbp.512"), saisie=unique("+Escherichia coli", "Staphylococcus aureus", "Streptococcus pneumoniae", "Candida albicans")))
C(Carte("v71-277-13", "277-20", "imagerie", "Un bon examen qui endort", "unique", 3,
    "Écho-endoscopie pour un microcalcul du cholédoque : quel inconvénient par rapport à la bili-IRM ?",
    ["Anesthésie générale"],
    ["À jeun", "Très sensible pour les petits calculs"],
    "Contrainte",
    "Elle voit mieux les très petits calculs.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Anesthésie générale", "Irradiation forte", "Jeûne de trois jours", "Injection de gadolinium")))
C(Carte("v71-277-14", "277-20", "imagerie", "Un canal trop large", "unique", 1,
    "Cytolyse et hypochondre douloureux, calcul non vu à l’échographie : quelle image trahit l’obstacle ?",
    ["Voie biliaire dilatée"],
    ["Plus de 7 mm environ", "Bili-IRM ensuite"],
    "Signe indirect",
    "Le cholédoque dépasse 7 mm environ.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Voie biliaire dilatée", "Foie hyperéchogène", "Vésicule absente", "Pancréas calcifié")))
C(Carte("v71-277-15", "277-20", "complications", "Regarder peut coûter cher", "unique", 1,
    "Cathétériser la papille juste pour voir : quelle complication a fait abandonner cet usage ?",
    ["Risque de pancréatite"],
    ["3 à 5 % des gestes", "Bili-IRM préférée"],
    "Raison",
    "Elle survient dans 3 à 5 % des gestes.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Risque de pancréatite", "Risque d’allergie au gluten", "Risque de phlébite", "Risque de cirrhose")))
C(Carte("v71-277-16", "277-26", "seuils", "Ne pas laisser refroidir", "unique", 2,
    "Cholécystite aiguë : au-delà de quel délai l’opération devient-elle plus difficile ?",
    ["Après 72 heures"],
    ["Adhérences inflammatoires", "Conversion plus fréquente"],
    "Délai",
    "Les adhérences compliquent alors la dissection.",
    ("Tokyo Guidelines 2018 · Acute cholangitis and cholecystitis, J Hepatobiliary Pancreat Sci 2018", "https://doi.org/10.1002/jhbp.512"), saisie=unique("+Après 72 heures", "Après 6 heures", "Après 12 heures", "Après 6 mois")))
C(Carte("v71-277-17", "277-26", "prises-en-charge", "Autant le faire tout de suite", "unique", 1,
    "Vésicule infectée, patient en bon état : opérer pendant l’hospitalisation ou plus tard ?",
    ["Cholécystectomie précoce"],
    ["Cœlioscopie", "Séjour plus court"],
    "Stratégie",
    "Attendre expose à des récidives et à un séjour plus long.",
    ("Tokyo Guidelines 2018 · Acute cholangitis and cholecystitis, J Hepatobiliary Pancreat Sci 2018", "https://doi.org/10.1002/jhbp.512"), saisie=unique("+Cholécystectomie précoce", "Drainage percutané d’emblée", "Dissolution médicale", "Lithotritie")))
C(Carte("v71-277-18", "277-06", "seuils", "Une crise à l’heure du dessert", "unique", 2,
    "Combien de temps dure une crise de lithiase vésiculaire simple ?",
    ["15 minutes à quelques heures"],
    ["Au-delà de six : cholécystite", "Installation rapide"],
    "Durée",
    "Une douleur prolongée fait craindre une complication.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+15 minutes à quelques heures", "Quelques secondes", "Une minute environ", "Plusieurs semaines")))
C(Carte("v71-277-19", "277-06", "signes", "Ce qui doit manquer", "unique", 1,
    "Colique hépatique simple : quels deux signes sont absents à l’examen ?",
    ["Ni fièvre ni ictère"],
    ["Bilan hépatique normal", "Leur présence signe une complication"],
    "Absents",
    "Leur apparition oriente vers une infection ou une migration.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Ni fièvre ni ictère", "Ni douleur ni nausée", "Ni anorexie ni asthénie", "Ni pâleur ni soif")))
C(Carte("v71-277-20", "277-06", "signes", "Le souffle coupé", "unique", 2,
    "Quel retentissement de la douleur biliaire gêne le patient à l’inspiration ?",
    ["Inhibition respiratoire"],
    ["Début brutal", "Hypocondre droit ou épigastre"],
    "Signe",
    "La palpation sous-costale reproduit ce blocage.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Inhibition respiratoire", "Hoquet rebelle", "Toux quinteuse", "Bâillements")))
C(Carte("v71-277-21", "277-06", "signes", "Jusque dans le dos", "unique", 1,
    "Colique hépatique : quelle irradiation postérieure est typique ?",
    ["Pointe de l’omoplate droite"],
    ["Trajet en hémiceinture", "Épaule du même côté possible"],
    "Irradiation",
    "La douleur remonte aussi parfois vers l’épaule.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Pointe de l’omoplate droite", "Creux poplité", "Fosse lombaire gauche", "Coccyx")))
C(Carte("v71-277-22", "277-08", "imagerie", "Un caillou qui fait de l’ombre", "unique", 1,
    "Quel examen simple voit un caillou mobile dans la vésicule ?",
    ["Échographie abdominale"],
    ["Cône d’ombre postérieur", "À jeun si possible"],
    "Examen",
    "Sa sensibilité dépasse 95 % pour les calculs vésiculaires.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Échographie abdominale", "Scanner injecté", "Cholangio-IRM", "Cliché sans préparation")))
C(Carte("v71-277-23", "277-08", "biologie", "Après la crise", "unique", 1,
    "Douleur biliaire de deux heures, apyrexie : quel bilan hépatique attendre ?",
    ["Normal"],
    ["Pas de fièvre", "Douleur cédant seule"],
    "Bilan",
    "Une anomalie ferait chercher une migration ou une cholécystite.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Normal", "Cytolyse majeure", "Bilirubine conjuguée élevée", "CRP à 150 mg/L")))
C(Carte("v71-277-24", "277-08", "signes", "Là où ça coince", "unique", 2,
    "Vésicule contractée sur un calcul : quelle zone bouchée déclenche la douleur ?",
    ["Collet"],
    ["Départ du canal cystique", "Infundibulum voisin"],
    "Zone",
    "La mise en tension de la vésicule provoque la douleur.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Collet", "Fond", "Corps", "Ampoule de Vater")))
C(Carte("v71-277-25", "277-09", "complications", "L’ictère de trop", "unique", 2,
    "Bilirubine à 60 au cours d’une cholécystite : quelle association craindre ?",
    ["Calcul de la voie biliaire principale"],
    ["Cholédoque à 11 mm", "Cholestase"],
    "Association",
    "Une cholécystite isolée ne donne pas d’ictère franc.",
    ("Tokyo Guidelines 2018 · Acute cholangitis and cholecystitis, J Hepatobiliary Pancreat Sci 2018", "https://doi.org/10.1002/jhbp.512"), saisie=unique("+Calcul de la voie biliaire principale", "Tumeur du pancréas", "Hépatite virale aiguë", "Hémolyse")))
C(Carte("v71-277-26", "277-09", "complications", "Écrasé de l’extérieur", "unique", 3,
    "Gros calcul du collet qui écrase le canal hépatique commun : quel nom ?",
    ["Syndrome de Mirizzi"],
    ["Cholestase sans calcul cholédocien", "Fistule possible"],
    "Syndrome",
    "La dissection au bloc est difficile, avec un risque pour le cholédoque.",
    ("Tokyo Guidelines 2018 · Acute cholangitis and cholecystitis, J Hepatobiliary Pancreat Sci 2018", "https://doi.org/10.1002/jhbp.512"), saisie=unique("+Syndrome de Mirizzi", "Syndrome de Budd-Chiari", "Syndrome de Zollinger-Ellison", "Syndrome de Boerhaave")))
C(Carte("v71-277-27", "277-09", "complications", "Un caillou dans l’intestin", "unique", 3,
    "Pneumobilie et occlusion du grêle : quelle complication lithiasique ?",
    ["Iléus biliaire"],
    ["Fistule cholécysto-duodénale", "Femme âgée"],
    "Complication",
    "Le calcul se bloque surtout près de la valvule iléocæcale.",
    ("Tokyo Guidelines 2018 · Acute cholangitis and cholecystitis, J Hepatobiliary Pancreat Sci 2018", "https://doi.org/10.1002/jhbp.512"), saisie=unique("+Iléus biliaire", "Volvulus du cæcum", "Invagination tumorale", "Hématome de paroi")))
C(Carte("v71-277-28", "277-25", "prises-en-charge", "Déboucher cette nuit", "unique", 2,
    "Angiocholite grave : quelle technique évacue le pus par le duodénum ?",
    ["CPRE en urgence"],
    ["Sphinctérotomie", "Prothèse si extraction impossible"],
    "Geste",
    "La vésicule sera retirée à distance.",
    ("Tokyo Guidelines 2018 · Acute cholangitis and cholecystitis, J Hepatobiliary Pancreat Sci 2018", "https://doi.org/10.1002/jhbp.512"), saisie=unique("+CPRE en urgence", "Cholécystectomie ouverte", "Lithotritie extracorporelle", "Lavage péritonéal")))
C(Carte("v71-277-29", "277-25", "medicaments", "Large et vite", "unique", 3,
    "Choc septique d’origine biliaire : quelle antibiothérapie probabiliste ?",
    ["Pipéracilline-tazobactam + aminoside"],
    ["Entérobactéries et anaérobies couvertes", "Dès la première heure"],
    "Antibiotiques",
    "On adapte ensuite aux hémocultures et à la bile prélevée.",
    ("Tokyo Guidelines 2018 · Acute cholangitis and cholecystitis, J Hepatobiliary Pancreat Sci 2018", "https://doi.org/10.1002/jhbp.512"), saisie=unique("+Pipéracilline-tazobactam + aminoside", "Amoxicilline seule", "Vancomycine + rifampicine", "Métronidazole seul")))
C(Carte("v71-277-30", "277-25", "biologie", "Une vitamine perdue", "unique", 2,
    "Pourquoi donner de la vitamine K avant de drainer une voie biliaire bouchée ?",
    ["TP bas par cholestase"],
    ["Facteur V conservé", "Vitamine liposoluble mal absorbée"],
    "Anomalie",
    "Sans bile dans l’intestin, la vitamine K n’est plus absorbée.",
    ("Tokyo Guidelines 2018 · Acute cholangitis and cholecystitis, J Hepatobiliary Pancreat Sci 2018", "https://doi.org/10.1002/jhbp.512"), saisie=unique("+TP bas par cholestase", "Thrombopénie par hypersplénisme", "Fibrinogène bas par CIVD", "Déficit congénital en facteur VIII")))
C(Carte("v71-277-31", "277-05", "mecanismes", "Marron et infecté", "unique", 3,
    "Quel calcul se forme dans une bile infectée ?",
    ["Le calcul brun"],
    ["Voie biliaire principale", "Asie"],
    "Calcul",
    "Il est lié à la stase et aux bactéries.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Le calcul brun", "Le calcul noir", "Le calcul jaune pur", "Le calcul d’acide urique")))
C(Carte("v71-277-32", "277-05", "mecanismes", "La bile qui stagne", "unique", 2,
    "Calcul cholestérolique : quel défaut moteur favorise sa formation ?",
    ["Une hypomotilité vésiculaire"],
    ["Jeûne prolongé", "Grossesse"],
    "Défaut",
    "La bile stagne, les cristaux ont le temps de s’agréger.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Une hypomotilité vésiculaire", "Une hyperactivité du côlon", "Un spasme de l’œsophage", "Une vidange gastrique rapide")))
C(Carte("v71-277-33", "277-05", "mecanismes", "Trop chargée, elle cristallise", "unique", 2,
    "Première étape de la formation d’une lithiase claire : que se passe-t-il dans la bile ?",
    ["Une sursaturation en cholestérol"],
    ["Obésité", "Cristaux ensuite"],
    "Étape",
    "Un défaut de sels biliaires a le même effet.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Une sursaturation en cholestérol", "Une infection à E. coli", "Un excès de bilirubine", "Une hémorragie")))
C(Carte("v71-277-34", "277-05", "etiologies", "Nourri par la veine", "unique", 2,
    "Lithiase pigmentaire noire : quel traitement prolongé d’une insuffisance intestinale la favorise ?",
    ["La nutrition parentérale"],
    ["Voie veineuse", "Grêle court"],
    "Traitement",
    "L’hémolyse chronique et la cirrhose y exposent aussi.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+La nutrition parentérale", "La corticothérapie inhalée", "La vitamine C orale", "La kinésithérapie")))
C(Carte("v71-277-35", "277-22", "complications", "Un clip au mauvais endroit", "unique", 7,
    "Ictère au troisième jour d’une ablation de vésicule : quel accident opératoire ?",
    ["Une plaie de la voie principale"],
    ["Triangle de Calot", "Cholangiographie"],
    "Accident",
    "La dissection prudente du triangle de Calot la prévient.",
    ("Collège français de chirurgie digestive · Référentiel, item 277", "https://www.snfcp.org"), saisie=unique("+Une plaie de la voie principale", "Une hépatite virale", "Un lâchage de moignon appendiculaire", "Une plaie de rate")))
C(Carte("v71-277-36", "277-28", "mecanismes", "Un passage anormal", "unique", 5,
    "Iléus biliaire : par quelle voie le calcul gagne-t-il l’intestin ?",
    ["Fistule bilio-digestive"],
    ["Aérobilie", "Duodénum le plus souvent"],
    "Voie",
    "La vésicule adhère puis s’ouvre dans le duodénum.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 277", "https://www.snfge.org"), saisie=unique("+Fistule bilio-digestive", "Papille dilatée", "Canal de Wirsung", "Diverticule de Meckel")))
