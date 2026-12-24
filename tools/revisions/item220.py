"""Item 220 · Adénopathie superficielle de l’adulte et de l’enfant."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

HEMA = ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net")
PED = ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, adénopathies de l’enfant", "https://www.cnpu.fr")
PILLY = ("CMIT · E. Pilly, ECN Pilly, adénopathies infectieuses", "https://www.infectiologie.com")

LOT = Lot(items=[220], theme={220: "hemato"}, icone={220: "immune"}, etiquette={220: "Adénopathie"})
C = LOT.cartes.append

C(Carte("adp-decouverte-enfant", "220-01", "signes", "Découverte d’une adénopathie chez l’enfant", "single", 2,
    "Adénopathie pathologique chez l’enfant : critère de taille cervicale ?",
    ["Plus de 1 cm"],
    ["Seuils selon le territoire", "Épitrochléenne > 0,5 cm"],
    "Taille",
    "Les ganglions palpables sont fréquents et physiologiques chez l’enfant (cervicaux, inguinaux). On parle d’adénopathie au-delà de 1 cm (cervicale ou axillaire), 1,5 cm en inguinal, 0,5 cm en épitrochléen ; toute adénopathie sus-claviculaire est pathologique. Circonstances : découverte par les parents, à l’examen systématique, ou dans un contexte infectieux (fièvre, angine) ou d’altération de l’état général.",
    PED, saisie=unique("+Plus de 1 cm", "Plus de 3 mm de diamètre", "Plus de 4 cm", "Adénopathie palpable")))
C(Carte("adp-orientation-enfant", "220-02", "signes", "Signes d’alerte d’une adénopathie de l’enfant", "multi", 1,
    "Signes d’alerte devant une adénopathie de l’enfant ?",
    ["Sus-claviculaire, > 3 cm, dure, fixée, signes généraux, cytopénie"],
    ["Hémopathie", "Évolution > 6 semaines"],
    "Alerte",
    "Signes faisant craindre une hémopathie ou un cancer : localisation sus-claviculaire, taille > 3 cm, consistance dure ou fixée, adénopathies généralisées ou augmentation progressive au-delà de 4 à 6 semaines, signes généraux (fièvre prolongée, sueurs nocturnes, amaigrissement), hépatosplénomégalie, anomalies de l’hémogramme, masse médiastinale (toux, dyspnée, syndrome cave supérieur). Une adénopathie inflammatoire avec porte d’entrée ORL est le plus souvent bénigne.",
    PED, saisie=multiple("+Siège sus-claviculaire", "Taille de 8 mm", "+Sueurs nocturnes et amaigrissement", "+Splénomégalie", "Ganglion inguinal de 8 mm", "Adénopathie douloureuse après une angine")))
C(Carte("adp-organes-lymphoides", "220-03", "signes", "Examen des autres organes lymphoïdes", "multi", 1,
    "Que faut-il examiner devant une adénopathie superficielle ?",
    ["Toutes les aires ganglionnaires, rate, foie, amygdales, anneau de Waldeyer"],
    ["Schéma daté", "Porte d’entrée"],
    "Examen",
    "Devant une adénopathie : palper toutes les aires ganglionnaires (cervicales, sus-claviculaires, axillaires, épitrochléennes, inguinales) et décrire chaque adénopathie sur un schéma daté (siège, taille, consistance, mobilité, sensibilité, signes inflammatoires) ; rechercher une splénomégalie et une hépatomégalie ; examiner l’oropharynx (amygdales, anneau de Waldeyer) ; examiner le territoire de drainage à la recherche d’une porte d’entrée ou d’un cancer (peau, ORL, sein, organes génitaux, anus).",
    HEMA, saisie=multiple("+Palpation de la rate", "+Examen de l’anneau de Waldeyer", "+Palpation de toutes les aires ganglionnaires", "Examen des paupières", "Fond d’œil", "Toucher vaginal")))
C(Carte("adp-interrogatoire", "220-04", "signes", "Interrogatoire devant une adénopathie", "multi", 1,
    "Éléments d’interrogatoire utiles devant une adénopathie ?",
    ["Âge, durée, contact animal, voyages, sexualité, médicaments, signes généraux"],
    ["Animaux", "Signes généraux"],
    "Interrogatoire",
    "Interrogatoire : âge, ancienneté et évolution, contexte infectieux récent, contact avec des animaux (chat : griffes du chat ; toxoplasmose), voyages, prises de risque sexuel (VIH, syphilis), vaccination BCG, tuberculose dans l’entourage, médicaments (anticonvulsivants : DRESS ; pseudolymphome), tabac et alcool (cancer ORL), signes généraux (fièvre, sueurs, amaigrissement : symptômes B), prurit (lymphome de Hodgkin), douleur à l’ingestion d’alcool.",
    HEMA, saisie=multiple("+Griffure de chat récente", "+Rapport sexuel non protégé", "Prise d’amoxicilline", "+Prurit et sueurs nocturnes", "Groupe sanguin", "Âge de la ménarche")))
C(Carte("adp-contexte", "220-05", "maladies", "Orientation selon le contexte", "match", 2,
    "Associe chaque tableau à l’étiologie la plus probable.",
    ["Angine et polyadénopathie : MNI ; prurit, sueurs : Hodgkin ; hyperlymphocytose : LLC"],
    ["Généralisées", "Hémogramme"],
    "Contexte",
    "Polyadénopathie : adolescent avec angine, fatigue, splénomégalie et syndrome mononucléosique, mononucléose infectieuse (EBV) ; primo-infection VIH (fièvre, éruption, ulcérations) ; toxoplasmose ; adulte âgé avec hyperlymphocytose B monoclonale, leucémie lymphoïde chronique ; enfant avec cytopénies et blastes, leucémie aiguë ; sujet jeune avec adénopathie cervicale et prurit, sueurs nocturnes, lymphome de Hodgkin ; lupus, sarcoïdose, DRESS médicamenteux.",
    HEMA, saisie=appariement(("Adolescent, angine, syndrome mononucléosique", "Mononucléose infectieuse"), ("Sujet âgé, hyperlymphocytose B monoclonale", "Leucémie lymphoïde chronique"), ("Jeune adulte, prurit et sueurs nocturnes", "Lymphome de Hodgkin"), ("Éruption et ulcérations après un rapport à risque", "Primo-infection VIH"))))
C(Carte("adp-cervicales", "220-06", "etiologies", "Adénites cervicales selon l’évolution", "match", 2,
    "Associe chaque adénite cervicale à sa cause typique.",
    ["Aiguë : pyogène ; subaiguë : griffes du chat ; chronique : mycobactérie"],
    ["Staphylocoque", "Bartonella"],
    "Adénites",
    "Adénite aiguë : pyogène (staphylocoque doré, streptocoque A) à partir d’une porte d’entrée ORL ou dentaire, risque d’adénophlegmon. Subaiguë (quelques semaines) : maladie des griffes du chat (Bartonella henselae), toxoplasmose. Chronique (plus de 1 à 2 mois), fistulisante : tuberculose ganglionnaire chez l’adulte et l’adolescent, mycobactérie atypique chez le jeune enfant (lésion violacée, unilatérale, traitement chirurgical). Ne pas oublier le cancer ORL chez l’adulte fumeur.",
    PILLY, saisie=appariement(("Adénite aiguë après une carie", "Staphylocoque ou streptocoque"), ("Adénite subaiguë après contact avec un chaton", "Bartonella henselae"), ("Adénite chronique fistulisée de l’adulte", "Tuberculose ganglionnaire"), ("Adénite violacée unilatérale chez un enfant de 2 ans", "Mycobactérie atypique"))))
C(Carte("adp-differentiel", "220-07", "maladies", "Diagnostics différentiels d’une adénopathie", "sort", 2,
    "Range chaque masse : vraie adénopathie ou diagnostic différentiel ?",
    ["Kyste du tractus thyréoglosse, parotide, hernie, lipome : différentiels"],
    ["Masse cervicale", "Échographie"],
    "Différentiel",
    "Diagnostics différentiels d’une adénopathie localisée : cervicaux (kyste du tractus thyréoglosse, médian et mobile à la déglutition ; kyste de la deuxième fente branchiale ; nodule thyroïdien ; glande sous-mandibulaire ou parotide ; lymphangiome), axillaires (hidrosadénite, glande mammaire accessoire), inguinaux (hernie inguinale ou crurale, ectopie testiculaire, anévrisme fémoral) ; ailleurs lipome, kyste sébacé, neurofibrome.",
    PED, saisie=tri("Vraie adénopathie", "Diagnostic différentiel", a=["Ganglion sus-claviculaire de Troisier", "Ganglion cervical de mononucléose"], b=["Kyste du tractus thyréoglosse", "Hernie crurale", "Hidrosadénite axillaire", "Parotide hypertrophiée"])))
C(Carte("adp-frequentes-enfant", "220-08", "etiologies", "Causes fréquentes d’adénopathie chez l’enfant", "single", 1,
    "Cause la plus fréquente d’adénopathie cervicale chez l’enfant ?",
    ["Infection virale ORL"],
    ["Réactionnelle", "Bénigne"],
    "Étiologie",
    "Chez l’enfant, les adénopathies sont avant tout réactionnelles à une infection ORL virale (rhinopharyngite, angine) ; puis infections bactériennes (adénite à pyogène), mononucléose infectieuse, maladie des griffes du chat, toxoplasmose, mycobactéries atypiques, maladie de Kawasaki (adénopathie cervicale unilatérale > 1,5 cm avec fièvre). Les causes malignes (lymphome, leucémie, neuroblastome) sont rares mais à ne pas manquer.",
    PED, saisie=unique("+Infection virale ORL", "Lymphome de Hodgkin", "Leucémie aiguë", "Tuberculose")))
C(Carte("adp-ponction-biopsie", "220-09", "prises-en-charge", "Cytoponction, biopsie ou exérèse", "truefalse", 2,
    "Cytoponction et biopsie ganglionnaire : vrai ou faux ?",
    ["Lymphome suspecté : exérèse chirurgicale complète, pas de cytoponction seule"],
    ["Architecture", "Bactériologie"],
    "Prélèvement",
    "La cytoponction est simple et utile pour orienter (métastase de carcinome, suppuration avec envoi en bactériologie, mycobactéries) mais elle ne permet pas de diagnostiquer ni de classer un lymphome. Devant une suspicion de lymphome, il faut une exérèse ganglionnaire chirurgicale complète (ou à défaut une biopsie au trocart guidée par imagerie) avec analyse histologique, immunohistochimique, congélation d’un fragment et prélèvement en bactériologie. Indications : adénopathie persistante au-delà de 4 à 6 semaines sans cause, signes d’alerte, cytopénie inexpliquée.",
    HEMA, saisie=vrai_faux("V La cytoponction ne suffit pas à classer un lymphome | La cytoponction suffit à classer un lymphome", "V L’exérèse ganglionnaire complète est préférée en cas de suspicion de lymphome | La microbiopsie est préférée à l’exérèse en cas de suspicion de lymphome", "F Une biopsie se fait dès le premier jour pour une adénopathie récente isolée | Une adénopathie récente isolée peut être surveillée quelques semaines", "V Un fragment est envoyé en bactériologie | Aucun fragment n’est envoyé en bactériologie")))
C(Carte("adp-biologie", "220-10", "biologie", "Biologie de première intention", "multi", 2,
    "Biologie de première intention devant une polyadénopathie de l’adulte ?",
    ["Hémogramme, frottis, CRP, LDH, sérologies VIH, EBV, toxoplasmose, syphilis"],
    ["Lymphocytose", "Infections virales"],
    "Biologie",
    "Adénopathie localisée inflammatoire avec porte d’entrée : souvent aucun examen. Polyadénopathie ou adénopathie inexpliquée : hémogramme avec frottis (syndrome mononucléosique, hyperlymphocytose, blastes), CRP, LDH, bilan hépatique ; sérologies VIH (avec antigène p24), EBV, CMV, toxoplasmose, syphilis ; selon le contexte : Bartonella, intradermoréaction ou test IGRA, anticorps antinucléaires, immunophénotypage des lymphocytes si hyperlymphocytose.",
    HEMA, saisie=multiple("+Hémogramme avec frottis", "+Sérologie VIH", "Sérologie VHE", "+LDH", "Myélogramme", "Dosage de la TSH")))
C(Carte("adp-imagerie", "220-11", "imagerie", "Imagerie devant une adénopathie", "match", 3,
    "Adénopathie : associe chaque examen d’imagerie à son indication.",
    ["Échographie : nature ganglionnaire ; scanner TAP : profondes ; TEP : lymphome"],
    ["Radiographie thoracique", "TEP-scanner"],
    "Imagerie",
    "Échographie : confirme la nature ganglionnaire, précise la structure (hile, nécrose, abcès) et guide la ponction. Radiographie thoracique : élargissement médiastinal (lymphome, sarcoïdose, tuberculose). Scanner thoraco-abdomino-pelvien : adénopathies profondes, bilan d’extension. TEP-scanner au FDG : bilan d’extension et évaluation du lymphome, choix du ganglion le plus actif à biopsier. Pas de TEP en première intention pour une adénopathie isolée banale.",
    HEMA, saisie=appariement(("Échographie", "Nature ganglionnaire et guidage"), ("Radiographie thoracique", "Recherche d’un élargissement médiastinal"), ("Scanner thoraco-abdomino-pelvien", "Adénopathies profondes"), ("TEP-scanner", "Bilan d’extension d’un lymphome"))))
C(Carte("adp-examens-enfant", "220-12", "prises-en-charge", "Examens de première intention chez l’enfant", "single", 2,
    "Enfant, adénopathie cervicale inflammatoire après une angine, bon état général : conduite ?",
    ["Antibiothérapie et réévaluation clinique"],
    ["Pas d’examen", "Amoxicilline-acide clavulanique"],
    "Enfant",
    "Une adénite cervicale aiguë isolée chez un enfant en bon état général se traite par antibiothérapie probabiliste (amoxicilline-acide clavulanique) et réévaluation clinique, sans examen d’emblée. Échographie si fluctuation (abcès). Si adénopathie persistante ou signes d’alerte : hémogramme avec frottis, CRP, LDH, radiographie thoracique (masse médiastinale avant toute anesthésie), échographie, sérologies selon le contexte, puis avis spécialisé et biopsie.",
    PED, saisie=unique("+Antibiotique et réévaluation", "Biopsie immédiate", "TEP-scanner", "Myélogramme")))

# --- variantes 2026-12 ---
C(Carte("adp-v-decouverte", "220-01", "signes", "Adénopathie de l’enfant : quand s’inquiéter", "truefalse", 5,
    "Ganglion palpé chez l’enfant : vrai ou faux ?",
    ["Souvent palpable, réactionnelle et bénigne"],
    ["Taille", "Cervical", "Fréquence"],
    "Normal ou non",
    "Chez l’enfant, des ganglions cervicaux, axillaires ou inguinaux de moins de 1 cm (1,5 cm en inguinal) sont fréquents et le plus souvent réactionnels. Sont pathologiques : taille > 1 cm (> 1,5 cm en inguinal), toute adénopathie sus-claviculaire ou épitrochléenne, évolution sans régression, signes associés.",
    PED, saisie=vrai_faux("V Un ganglion inguinal de 1 cm peut être normal | Un ganglion inguinal de 1 cm est pathologique",
                          "V Une adénopathie sus-claviculaire est pathologique | Une adénopathie sus-claviculaire est banale",
                          "F Un ganglion cervical de 5 mm est pathologique | Un ganglion cervical de 5 mm est souvent normal")))
C(Carte("adp-v-orientation", "220-02", "signes", "Adénopathie suspecte de l’enfant", "single", 6,
    "Enfant : adénopathie sus-claviculaire dure de 3 cm, sueurs nocturnes. Diagnostic à évoquer ?",
    ["Lymphome"],
    ["Signes généraux", "Médiastin", "Biopsie"],
    "Hémopathie",
    "Signes d’alerte : localisation sus-claviculaire, taille > 3 cm, consistance dure, adhérence, évolution progressive, signes généraux (fièvre prolongée, sueurs, amaigrissement), hépatosplénomégalie, cytopénies, masse médiastinale. Ils font évoquer un lymphome (Hodgkin chez l’adolescent) ou une leucémie aiguë : hémogramme, radiographie thoracique, exérèse ganglionnaire.",
    PED, saisie=unique("+Lymphome", "Adénite virale", "Maladie des griffes du chat", "Adénite à pyogène")))
C(Carte("adp-v-organes", "220-03", "signes", "Examen des organes lymphoïdes", "truefalse", 5,
    "Examen devant une adénopathie : vrai ou faux ?",
    ["Toutes les aires, rate, foie, amygdales"],
    ["Palpation", "Splénomégalie", "Anneau de Waldeyer"],
    "Examen complet",
    "Devant une adénopathie, examiner toutes les aires ganglionnaires (cervicales, sus-claviculaires, axillaires, épitrochléennes, inguinales), la rate, le foie, l’anneau de Waldeyer (amygdales), la peau et le territoire de drainage (porte d’entrée). Une polyadénopathie oriente vers une cause systémique.",
    PED, saisie=vrai_faux("V Le territoire de drainage est examiné | Le territoire de drainage est sans intérêt",
                          "V Une splénomégalie est recherchée | La rate n’est pas examinée",
                          "F Une polyadénopathie oriente vers une cause locale | Une polyadénopathie oriente vers une cause systémique")))
C(Carte("adp-v-interro", "220-04", "signes", "Interrogatoire et adénopathie", "match", 5,
    "Associe chaque élément d’interrogatoire à la cause évoquée.",
    ["Chat : griffes ; rapport à risque : VIH ; voyage : tuberculose"],
    ["Animal", "Sexualité", "Migration"],
    "Contexte",
    "Interrogatoire : âge, durée et évolution, signes généraux, contact avec un chat (Bartonella henselae), avec des animaux ou des tiques, exposition sexuelle (VIH, syphilis), voyage ou contact tuberculeux, prise de médicaments (DRESS, anticonvulsivants), vaccinations récentes (BCG), lésion cutanée du territoire.",
    PILLY, saisie=appariement(("Griffure de chaton", "Bartonella henselae"), ("Rapport sexuel à risque", "Primo-infection VIH"), ("Contage tuberculeux", "Tuberculose ganglionnaire"), ("Anticonvulsivant récent", "DRESS"))))
C(Carte("adp-v-biopsie", "220-09", "methodologie", "Cytoponction ou exérèse", "single", 6,
    "Adénopathie suspecte de lymphome : prélèvement de référence ?",
    ["Exérèse ganglionnaire complète"],
    ["Architecture", "Histologie", "Chirurgie"],
    "Ganglion entier",
    "Suspicion de lymphome : exérèse chirurgicale complète du ganglion le plus suspect (architecture nécessaire à la classification), avec examen anatomopathologique, immunohistochimie et biologie moléculaire. La cytoponction est utile pour une adénite suppurée (bactériologie) ou une métastase de carcinome, mais ne suffit pas pour un lymphome. Microbiopsie échoguidée possible pour un ganglion profond.",
    HEMA, saisie=unique("+Exérèse ganglionnaire complète", "Cytoponction à l’aiguille fine", "Scanner cervical", "Sérologies virales")))
C(Carte("adp-v-cervicales", "220-06", "etiologies", "Adénites cervicales", "truefalse", 6,
    "Adénites cervicales : vrai ou faux ?",
    ["Aiguë : pyogène ; chronique : mycobactérie"],
    ["Durée", "Fistule", "Chat"],
    "Rythme évolutif",
    "Adénite aiguë : pyogène (staphylocoque, streptocoque), inflammatoire, douloureuse, parfois abcédée. Subaiguë : maladie des griffes du chat, toxoplasmose, mononucléose. Chronique : mycobactéries (tuberculose ; mycobactérie atypique chez le jeune enfant avec fistulisation, traitée par exérèse), lymphome, métastase ORL chez l’adulte fumeur.",
    PILLY, saisie=vrai_faux("V Une mycobactérie atypique peut fistuliser chez l’enfant | Une mycobactérie atypique ne fistulise pas",
                            "V Une métastase ORL est à craindre chez l’adulte fumeur | Une métastase ORL est rare chez le fumeur",
                            "F La maladie des griffes du chat donne une adénite suraiguë | La maladie des griffes du chat donne une adénite subaiguë")))
C(Carte("adp-v-differentiel", "220-07", "maladies", "Diagnostics différentiels", "single", 6,
    "Masse cervicale médiane, mobile à la protraction de la langue. Diagnostic ?",
    ["Kyste du tractus thyréoglosse"],
    ["Ligne médiane", "Déglutition", "Embryologie"],
    "Pas un ganglion",
    "Diagnostics différentiels des adénopathies cervicales : kyste du tractus thyréoglosse (médian, mobile à la déglutition et à la protraction de la langue), kyste du 2e arc branchial (latéral, bord antérieur du sternocléidomastoïdien), tuméfaction salivaire, nodule thyroïdien, lipome ; en inguinal, une hernie.",
    PED, saisie=unique("+Kyste du tractus thyréoglosse", "Adénite à pyogène", "Lymphome ganglionnaire", "Kyste branchial")))
C(Carte("adp-v-frequentes", "220-08", "etiologies", "Causes fréquentes chez l’enfant", "multi", 5,
    "Causes fréquentes d’adénopathie superficielle chez l’enfant ?",
    ["Infections ORL virales, adénite à pyogène, griffes du chat"],
    ["Réactionnel", "Gorge", "Animal"],
    "Bénin le plus souvent",
    "Causes fréquentes chez l’enfant : adénopathies réactionnelles à une infection virale ORL (la plus fréquente), adénite bactérienne à pyogène, mononucléose infectieuse (EBV), maladie des griffes du chat, toxoplasmose, mycobactérie atypique. Les hémopathies malignes sont rares mais à ne pas manquer.",
    PED, saisie=multiple("+Infection virale ORL", "+Adénite à pyogène", "+Mononucléose infectieuse", "Lymphome de Hodgkin", "Leucémie aiguë", "Sarcoïdose")))
C(Carte("adp-w-decouverte", "220-01", "signes", "Adénopathie de l’enfant", "single", 6,
    "Enfant, ganglion inguinal de 1,2 cm, mobile, indolore : interprétation ?",
    ["Taille physiologique"],
    ["Inguinal", "Seuil", "Région"],
    "Seuil selon le site",
    "Chez l’enfant, une adénopathie est pathologique au-delà de 1 cm en général, 1,5 cm en région inguinale, et dès 0,5 cm en sus-claviculaire ou épitrochléen. Les petits ganglions cervicaux et inguinaux sont fréquents.",
    PED, saisie=unique("+Taille physiologique", "Lymphome à biopsier en urgence", "Tuberculose ganglionnaire certaine", "Métastase de neuroblastome")))
C(Carte("adp-w-orient-chat", "220-02", "etiologies", "Orientation d’une adénopathie de l’enfant", "single", 6,
    "Enfant griffé par un chaton, adénopathie axillaire inflammatoire : diagnostic ?",
    ["Maladie des griffes du chat"],
    ["Bartonella", "Griffure", "Inoculation"],
    "Zoonose",
    "La maladie des griffes du chat (Bartonella henselae) donne une adénopathie régionale, parfois suppurée, de drainage d’une griffure ou d’une morsure de chat ; diagnostic sérologique ou PCR.",
    PILLY, saisie=unique("+Maladie des griffes du chat", "Lymphome de Hodgkin débutant", "Leucémie aiguë", "Tuberculose ganglionnaire avec fistulisation")))
C(Carte("adp-w-organes", "220-03", "signes", "Examen des organes lymphoïdes", "single", 6,
    "Adénopathie cervicale avec splénomégalie et angine : diagnostic chez un adolescent ?",
    ["Mononucléose infectieuse"],
    ["EBV", "Rate", "Amygdales"],
    "Syndrome mononucléosique",
    "Adénopathies cervicales, angine, splénomégalie, asthénie chez l’adolescent évoquent une mononucléose (EBV) : MNI-test, sérologie, frottis (syndrome mononucléosique). Éviter l’amoxicilline (éruption).",
    PILLY, saisie=unique("+Mononucléose infectieuse", "Angine streptococcique", "Griffes du chat", "Abcès dentaire")))
C(Carte("adp-w-interro", "220-04", "etiologies", "Interrogatoire devant une adénopathie", "single", 6,
    "Adénopathie cervicale chronique, toux, contage familial récent : cause à évoquer ?",
    ["Tuberculose"],
    ["Contage", "BK", "Intradermoréaction"],
    "Mycobactérie",
    "Un contage tuberculeux, une adénopathie cervicale froide évoluant vers la fistulisation, une altération de l’état général évoquent une tuberculose ganglionnaire : IDR ou test IGRA, ponction, culture.",
    PILLY, saisie=unique("+Tuberculose", "Maladie des griffes du chat", "Toxoplasmose", "Rubéole")))
C(Carte("adp-w-biopsie-ctdc", "220-09", "biologie", "Prélèvements ganglionnaires", "truefalse", 6,
    "Prélèvements devant une adénopathie : vrai ou faux ?",
    ["Cytoponction : orientation, pas de typage de lymphome"],
    ["Aiguille", "Architecture", "Exérèse"],
    "Limites",
    "La cytoponction oriente (infection, métastase de carcinome) mais ne permet pas le diagnostic et la classification d’un lymphome, qui exige l’exérèse ganglionnaire complète (ou une biopsie au trocart) avec analyse de l’architecture.",
    HEMA, saisie=vrai_faux("V L’exérèse complète permet de typer un lymphome | La cytoponction suffit à typer un lymphome",
                           "V La cytoponction peut orienter vers une métastase | La cytoponction est sans intérêt",
                           "V Les corticoïdes avant biopsie sont évités | Les corticoïdes avant biopsie sont conseillés")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("adp-y-en1", "220-02", "signes", "Adénopathie suspecte de l’enfant", "truefalse", 4,
    "Adénopathie de l’enfant : vrai ou faux ?",
    ["Vrai"],
    ["Durée", "ORL", "Hémogramme"],
    "Orientation",
    "Une adénopathie inflammatoire avec porte d’entrée ORL est le plus souvent bénigne. Signes faisant craindre une hémopathie : siège sus-claviculaire, taille > 3 cm, dure, fixée, augmentation progressive au-delà de 4 à 6 semaines, fièvre prolongée, sueurs, anomalies de l’hémogramme, masse médiastinale.",
    PED, saisie=vrai_faux("V Une adénopathie inflammatoire avec porte d’entrée ORL est le plus souvent bénigne | Une adénopathie avec porte d’entrée ORL est le plus souvent maligne",
                        "V Une persistance au-delà de 4 à 6 semaines inquiète | Une persistance au-delà de 4 à 6 jours inquiète",
                        "V Le siège sus-claviculaire inquiète | Le siège sus-claviculaire est rassurant")))
C(Carte("adp-y-en2", "220-02", "complications", "Masse médiastinale", "single", 5,
    "Adolescent avec adénopathies cervicales, œdème du visage et turgescence jugulaire : complication ?",
    ["Syndrome cave supérieur"],
    ["Médiastin", "Veine", "Compression"],
    "Urgence",
    "Une masse médiastinale (lymphome de Hodgkin chez l’adolescent, lymphome lymphoblastique) peut comprimer la veine cave supérieure : radiographie de thorax avant toute anesthésie.",
    HEMA, saisie=unique("+Syndrome cave supérieur", "Angio-œdème héréditaire", "Thyroïdite subaiguë", "Oreillons compliqués")))
C(Carte("adp-y-en3", "220-02", "maladies", "Adénopathie selon le contexte", "match", 5,
    "Associez le contexte à la cause d’adénopathie de l’enfant.",
    ["Griffure de chat : bartonellose", "Angine fébrile, splénomégalie : MNI", "Adolescent, sueurs, médiastin : Hodgkin"],
    ["Animal", "Rate", "Âge"],
    "Contexte",
    "Maladie des griffes du chat (Bartonella henselae) : adénopathie régionale après griffure. MNI : polyadénopathie, angine, splénomégalie. Hodgkin chez l’adolescent : adénopathie cervicale, masse médiastinale, signes généraux.",
    PILLY, saisie=appariement(("Griffure de chaton", "Bartonellose"), ("Angine fébrile avec splénomégalie", "Mononucléose infectieuse"), ("Adolescent avec sueurs et masse médiastinale", "Lymphome de Hodgkin"))))
C(Carte("adp-y-en4", "220-02", "biologie", "Bilan de l’adénopathie suspecte", "multi", 5,
    "Adénopathie suspecte de l’enfant : premiers examens ?",
    ["Hémogramme", "LDH", "Radiographie de thorax", "Échographie ganglionnaire"],
    ["Sang", "Médiastin", "Imagerie"],
    "Bilan",
    "Devant une adénopathie suspecte : hémogramme, LDH, radiographie de thorax (masse médiastinale), échographie ; biopsie ganglionnaire si suspicion d’hémopathie, sans corticothérapie préalable.",
    HEMA, saisie=multiple("+Hémogramme", "+LDH", "Scintigraphie osseuse", "+Échographie ganglionnaire", "Corticothérapie d’épreuve", "Antibiothérapie de 6 mois")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("adp-j-enf1", "220-08", "etiologies", "Adénite à pyogène", "single", 4,
    "Enfant, adénopathie cervicale unilatérale > 1,5 cm, inflammatoire, fébrile : cause ?",
    ["Adénite à pyogène"],
    ["Streptocoque", "Staphylocoque", "Aiguë"],
    "Cause",
    "Causes fréquentes d’adénopathie superficielle chez l’enfant : infections ORL virales d’abord, puis infections bactériennes (adénite à pyogène : adénopathie cervicale unilatérale > 1,5 cm avec fièvre), maladie des griffes du chat, mycobactéries atypiques, toxoplasmose, EBV.",
    PED, saisie=unique("+Adénite à pyogène", "Hodgkin", "Leucémie aiguë", "Neuroblastome")))
C(Carte("adp-j-enf2", "220-08", "germes", "Griffes du chat", "single", 5,
    "Enfant, adénopathie axillaire après griffure de chaton : germe ?",
    ["Bartonella henselae"],
    ["Félin", "Lymphoréticulose", "Griffure"],
    "Germe",
    "La maladie des griffes du chat (Bartonella henselae) donne une adénopathie régionale du territoire de la griffure, parfois suppurée.",
    PILLY, saisie=unique("+Bartonella henselae", "Pasteurella multocida", "Toxoplasma gondii", "Francisella tularensis")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("adp-h-dif1", "220-07", "maladies", "Masse cervicale latérale", "single", 5,
    "Masse cervicale latérale fluctuante, bord antérieur du sternocléidomastoïdien, adulte jeune : diagnostic ?",
    ["Kyste de la 2e fente branchiale"],
    ["Embryologie", "Latérale"],
    "Différentiel",
    "Diagnostics différentiels d’une adénopathie : kyste du tractus thyréoglosse (médian, mobile à la protraction de la langue), kyste de la deuxième fente branchiale (latéral), glande salivaire, lipome, hernie, glande mammaire accessoire (axillaire), anévrisme.",
    PED, saisie=unique("+Kyste de la 2e fente branchiale", "Kyste du tractus thyréoglosse", "Nodule thyroïdien kystique isolé", "Lipome sous-cutané de la région cervicale")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("adp-d-circ1", "220-01", "signes", "Adénopathie de l’enfant : seuils", "single", 4,
    "Enfant : taille définissant une adénopathie épitrochléenne ?",
    ["> 0,5 cm"],
    ["Coude", "Seuil"],
    "Taille",
    "Chez l’enfant : adénopathie si > 1 cm (cervicale, axillaire), > 1,5 cm (inguinale), > 0,5 cm en épitrochléen ; toute adénopathie sus-claviculaire est suspecte. Circonstances : découverte par les parents, à l’examen systématique ou dans un contexte infectieux ; alerte si évolution sans régression, signes généraux ou altération de l’état général.",
    HEMA, saisie=unique("+> 0,5 cm", "> 3 cm", "> 5 cm", "> 2 cm")))
C(Carte("adp-d-circ2", "220-01", "signes", "Adénopathie suspecte de l’enfant", "multi", 5,
    "Adénopathie de l’enfant : éléments inquiétants ?",
    ["Sus-claviculaire, sans régression, AEG"],
    ["Hémopathie", "Lymphome"],
    "Alerte",
    "Siège sus-claviculaire, taille > 2 cm, évolution sans régression, dureté, AEG, sueurs, hépatosplénomégalie.",
    HEMA, saisie=multiple("+Siège sus-claviculaire", "+Évolution sans régression", "+Altération de l’état général", "Contexte de rhinopharyngite", "Taille de 8 mm cervicale")))
C(Carte("adp-d-exam1", "220-03", "signes", "Examen des aires", "multi", 4,
    "Adénopathie : aires ganglionnaires à palper ?",
    ["Cervicales, sus-claviculaires, axillaires, épitrochléennes, inguinales"],
    ["Schéma", "Rate"],
    "Examen",
    "Examiner toutes les aires (cervicales, sus-claviculaires, axillaires, épitrochléennes, inguinales), la rate, le foie, l’anneau de Waldeyer, les organes génitaux ; décrire chaque adénopathie sur un schéma daté. Éviter l’amoxicilline (éruption si mononucléose) et les corticoïdes avant diagnostic.",
    HEMA, saisie=multiple("+Épitrochléennes", "+Sus-claviculaires", "+Axillaires", "Poplitées profondes", "Mésentériques")))
C(Carte("adp-d-exam2", "220-03", "prises-en-charge", "Adénopathies sans diagnostic", "single", 5,
    "Adénopathies de l’enfant sans diagnostic : traitement à éviter ?",
    ["Corticoïdes"],
    ["Lymphome", "Masquer"],
    "Prudence",
    "Les corticoïdes peuvent masquer un lymphome ou une leucémie et retarder le diagnostic.",
    HEMA, saisie=unique("+Corticoïdes", "Paracétamol", "Surveillance clinique", "Hydratation")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("adp-b-pre1", "220-09", "biologie", "Exérèse ganglionnaire", "single", 4,
    "Suspicion de lymphome : prélèvement ganglionnaire ?",
    ["Exérèse chirurgicale"],
    ["Architecture", "Classification"],
    "Prélèvement",
    "Exérèse chirurgicale si adénopathie persistante au-delà de 4 à 6 semaines sans cause ou suspicion de lymphome (l’architecture est nécessaire à la classification), ou à défaut une biopsie au trocart guidée par imagerie (microbiopsie échoguidée pour un ganglion profond). La cytoponction est utile pour une adénite suppurée (envoi en bactériologie) ou une métastase de carcinome.",
    HEMA, saisie=unique("+Exérèse chirurgicale", "Cytoponction à l’aiguille fine", "Myélogramme", "Surveillance clinique 6 mois")))
C(Carte("adp-b-pre2", "220-09", "biologie", "Cytoponction ganglionnaire", "single", 5,
    "Adénite suppurée : intérêt de la cytoponction ?",
    ["Bactériologie"],
    ["Pus", "Germe"],
    "Indication",
    "La cytoponction d’une adénite suppurée permet l’analyse bactériologique (culture, mycobactéries) ; elle ne suffit pas pour classer un lymphome.",
    PILLY, saisie=unique("+Bactériologie", "Classer un lymphome de Hodgkin", "Mesurer la taille exacte", "Remplacer l’exérèse dans un lymphome")))
C(Carte("adp-b-pre3", "220-09", "biologie", "Délai avant biopsie", "single", 4,
    "Adénopathie inexpliquée : délai avant prélèvement ?",
    ["4 à 6 semaines"],
    ["Persistance", "Sans cause"],
    "Délai",
    "Une adénopathie persistant au-delà de 4 à 6 semaines sans cause identifiée doit être prélevée (plus tôt si suspicion de malignité).",
    HEMA, saisie=unique("+4 à 6 semaines", "48 heures", "6 mois", "1 an d’évolution")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("adp-m-ex1", "220-12", "prises-en-charge", "Adénopathie de l’enfant : première intention", "single", 4,
    "Adénopathie cervicale aiguë inflammatoire avec porte d’entrée chez l’enfant ?",
    ["Antibiotique d’emblée"],
    ["Angine", "Impétigo"],
    "Conduite",
    "Adénopathie localisée inflammatoire avec porte d’entrée : amoxicilline-acide clavulanique sans examen d’emblée, réévaluation ; échographie si fluctuation (abcès) ; si adénopathie persistante malgré traitement : bilan puis avis spécialisé.",
    PED, saisie=unique("+Antibiotique d’emblée", "Biopsie chirurgicale immédiate", "Scanner cervical", "Myélogramme")))
C(Carte("adp-m-ex2", "220-12", "imagerie", "Adénopathie et anesthésie", "single", 5,
    "Biopsie d’adénopathie sous anesthésie générale : examen préalable indispensable ?",
    ["Radiographie thoracique"],
    ["Médiastin", "Lymphome"],
    "Avant anesthésie",
    "Avant toute anesthésie générale pour biopsie : radiographie thoracique pour éliminer une masse médiastinale (lymphome, risque de compression trachéale et d’arrêt à l’induction).",
    HEMA, saisie=unique("+Radiographie thoracique", "ECG", "Échographie abdominale", "IRM cérébrale")))
C(Carte("adp-m-ex3", "220-10", "biologie", "Bilan d’adénopathie selon le contexte", "match", 5,
    "Associer contexte d’adénopathie et examen de première intention",
    ["Associer"],
    ["Contexte", "Orientation"],
    "Bilan orienté",
    "Syndrome mononucléosique : sérologie EBV (MNI test) ; adénopathie chronique avec contage : test IGRA ; adénopathies généralisées avec arthralgies : anticorps antinucléaires ; griffure de chat : sérologie Bartonella ; adénopathie inexpliquée : NFS, frottis, LDH, radiographie thoracique.",
    PILLY, saisie=appariement(("Syndrome mononucléosique", "Sérologie EBV"), ("Contage tuberculeux", "Test IGRA"), ("Arthralgies et éruption", "Anticorps antinucléaires"), ("Griffure de chat", "Sérologie Bartonella"))))

# --- couverture 2026-12 (vague 16) ---
C(Carte("adp-r-int1", "220-04", "signes", "Adénopathie : orientation par l’interrogatoire", "match", 5,
    "Associer élément d’interrogatoire et orientation",
    ["Associer"],
    ["Interrogatoire", "Fistule"],
    "Orientation",
    "Douleur à l’ingestion d’alcool : lymphome de Hodgkin ; adénopathie cervicale froide évoluant vers la fistulisation : tuberculose (test IGRA) ; contact avec un chat : griffes du chat ; lésion cutanée du territoire de drainage : cause infectieuse locale.",
    HEMA, saisie=appariement(("Douleur à l’alcool", "Lymphome de Hodgkin"), ("Fistulisation froide", "Tuberculose"), ("Griffure de chaton", "Bartonella"), ("Plaie du territoire drainé", "Infection locale"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("adp-t-img1", "220-11", "imagerie", "Imagerie d’une adénopathie", "truefalse", 4,
    "Adénopathie : vrai ou faux ?",
    ["Évaluer"],
    ["Ponction", "TEP"],
    "Imagerie",
    "Échographie en première intention : précise la structure et guide la ponction ; scanner TAP si suspicion de lymphome, tuberculose, sarcoïdose ou cancer ; TEP-scanner pour le bilan d’extension et le choix du ganglion le plus actif à biopsier. Pas de TEP en première intention pour une adénopathie isolée banale.",
    HEMA, saisie=vrai_faux("V Échographie en première intention | TEP en première intention", "V TEP : choisir le ganglion à biopsier | TEP : remplace la biopsie", "V Échographie guide la ponction | Ponction sans guidage recommandée")))
C(Carte("adp-t-ori1", "220-05", "etiologies", "Adénopathie selon le contexte", "match", 4,
    "Adénopathie : contexte évocateur ?",
    ["Appariement"],
    ["Orientation", "Associé"],
    "Diagnostic",
    "Enfant avec cytopénies : leucémie aiguë. Adénopathies avec splénomégalie : hémopathie, mononucléose. Contact avec un chat : griffes du chat. Fièvre, éruption et éosinophilie après un médicament : DRESS médicamenteux. Adénopathies hilaires bilatérales : sarcoïdose. Femme enceinte : toxoplasmose.",
    HEMA, saisie=appariement(("Enfant avec cytopénies", "Leucémie aiguë"), ("Éruption après un médicament", "DRESS"), ("Adénopathies hilaires bilatérales", "Sarcoïdose"), ("Griffure de chat", "Bartonellose"))))
C(Carte("adp-t-cer1", "220-06", "etiologies", "Adénites cervicales", "match", 4,
    "Adénite cervicale : traitement ou évolution ?",
    ["Appariement"],
    ["Durée", "Aiguë"],
    "Étiologies",
    "Aiguë : à partir d’une porte d’entrée ORL (streptocoque, staphylocoque), risque d’adénophlegmon (traitement chirurgical). Subaiguë (quelques semaines) : griffes du chat, toxoplasmose, EBV. Chronique (plus de 1 à 2 mois) : tuberculose, mycobactérie atypique chez l’enfant (traitée par exérèse), lymphome, métastase.",
    PILLY, saisie=appariement(("Adénophlegmon", "Drainage chirurgical"), ("Mycobactérie atypique de l’enfant", "Exérèse"), ("Griffes du chat", "Évolution en semaines"))))

# --- couverture 2026-12 (vague 24) ---
C(Carte("adp-n2-dd1", "220-07", "signes", "Fausses adénopathies cervicales", "match", 3,
    "Masse cervicale et diagnostic différentiel : appariez.",
    ["Appariement"],
    ["Cou", "Masse"],
    "Faux ganglion",
    "Diagnostics différentiels d’une adénopathie : nodule thyroïdien (mobile à la déglutition), kyste du tractus thyréoglosse (médian, mobile à la protraction de la langue), kyste branchial (bord antérieur du sternocléidomastoïdien), glande sous-mandibulaire, glande mammaire accessoire (aisselle), hernie (aine).",
    HEMA, saisie=appariement(("Nodule thyroïdien", "Mobile à la déglutition"), ("Kyste thyréoglosse", "Mobile à la protraction linguale"), ("Kyste branchial", "Bord du sternocléidomastoïdien"))))

# --- couverture 2026-12 (vague 25) ---
C(Carte("adp-q2-enf1", "220-08", "etiologies", "Adénopathie de l’enfant : causes", "match", 3,
    "Présentation et cause d’adénopathie chez l’enfant : appariez.",
    ["Appariement"],
    ["Ganglion", "Enfant"],
    "Causes",
    "Causes fréquentes : infections virales d’abord (EBV, CMV), puis bactériennes (adénite à pyogènes : adénopathie cervicale unilatérale > 1,5 cm avec fièvre). Griffure de chat (Bartonella) : adénopathie régionale du territoire de la griffure. Mycobactéries atypiques : adénopathie sous-mandibulaire violacée peu inflammatoire. Hémopathies malignes : rares mais à ne pas manquer.",
    PED, saisie=appariement(("Griffure de chat", "Bartonella henselae"), ("Angine fébrile et splénomégalie", "EBV"), ("Ganglion violacé indolent", "Mycobactérie atypique"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("adp-w2-enf1", "220-12", "biologie", "Adénopathie superficielle de l’enfant", "match", 3,
    "Associer chaque adénopathie de l’enfant à la conduite de première intention.",
    ["Appariement"],
    ["Ganglion", "Enfant"],
    "Conduite",
    "Adénopathie localisée inflammatoire avec porte d’entrée : amoxicilline-acide clavulanique sans examen d’emblée, puis avis spécialisé si adénopathie persistante malgré traitement. Adénopathie suspecte (dure, > 3 cm, sus-claviculaire, signes généraux) : NFS, LDH, radiographie thoracique pour éliminer une masse médiastinale avant toute anesthésie, biopsie. Polyadénopathies : sérologies EBV, CMV, toxoplasmose.",
    PED, saisie=appariement(("Adénite cervicale avec angine", "Amoxicilline-clavulanate"), ("Sus-claviculaire dure", "Radiographie thoracique puis biopsie"), ("Polyadénopathies fébriles", "Sérologie EBV"))))

# --- couverture 2026-12 (vague 35) ---
C(Carte("adp-c3-cort1", "220-03", "medicaments", "Adénopathie : corticoïdes", "unique", 2,
    "Adénopathies inexpliquées : pourquoi éviter les corticoïdes ?",
    ["Ils peuvent masquer un lymphome"],
    ["Ganglion", "Diagnostic"],
    "Raison",
    "Devant une adénopathie : examiner toutes les aires ganglionnaires, la rate, le foie, les amygdales, les organes génitaux, et décrire chaque adénopathie sur un schéma daté ; éviter les corticoïdes qui peuvent masquer un lymphome et retarder le diagnostic ; éviter l’amoxicilline si MNI possible.",
    HEMA, saisie=unique("+Ils peuvent masquer un lymphome", "Ils favorisent les adénites suppurées", "Ils provoquent des hémorragies ganglionnaires", "Ils rendent les sérologies positives")))
C(Carte("adp-c3-schema1", "220-03", "signes", "Adénopathie : description", "multiple", 1,
    "Adénopathie superficielle : éléments à décrire ?",
    ["Taille", "Consistance", "Mobilité"],
    ["Ganglion", "Examen"],
    "Description",
    "Description d’une adénopathie : siège, taille (> 1 cm, > 1,5 cm inguinal), consistance, mobilité, sensibilité, signes inflammatoires, fistulisation ; examen de toutes les aires et des organes lymphoïdes ; schéma daté.",
    HEMA, saisie=multiple("+Taille", "+Consistance", "+Mobilité", "Couleur des ongles", "Groupe sanguin")))
C(Carte("adp-c3-kaw1", "220-08", "etiologies", "Adénopathie de l’enfant : Kawasaki", "unique", 3,
    "Enfant, fièvre > 5 jours, adénopathie cervicale, conjonctivite : diagnostic ?",
    ["Maladie de Kawasaki"],
    ["Enfant", "Fièvre"],
    "Diagnostic",
    "Causes fréquentes d’adénopathie superficielle chez l’enfant : infections ORL virales d’abord, puis infections bactériennes (adénite à streptocoque ou staphylocoque : adénopathie cervicale unilatérale > 1,5 cm avec fièvre), griffes du chat (adénopathie régionale du territoire de la griffure), MNI, mycobactéries atypiques ; maladie de Kawasaki ; les hémopathies malignes sont rares mais à ne pas manquer.",
    PED, saisie=unique("+Maladie de Kawasaki", "Maladie des griffes du chat", "Rhinopharyngite virale simple", "Leucémie aiguë myéloïde")))
C(Carte("adp-c3-ing1", "220-07", "signes", "Pseudo-adénopathies inguinales", "multiple", 3,
    "Tuméfaction inguinale : diagnostics différentiels d’une adénopathie ?",
    ["Hernie inguinale", "Ectopie testiculaire", "Anévrisme fémoral"],
    ["Aine", "Masse"],
    "Différentiels",
    "Diagnostics différentiels des adénopathies localisées : cervicales (kyste du tractus thyréoglosse, kyste branchial, glande sous-mandibulaire, tuméfaction salivaire), axillaires (glande mammaire accessoire, lipome), inguinales (hernie, ectopie testiculaire, anévrisme fémoral, lipome).",
    HEMA, saisie=multiple("+Hernie inguinale", "+Ectopie testiculaire", "+Anévrisme fémoral", "Kyste du tractus thyréoglosse", "Goitre")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("adp-d3-bio1", "220-12", "biologie", "Adénopathie de l’enfant : bilan", "multiple", 2,
    "Adénopathie de l’enfant sans cause évidente : examens de première intention ?",
    ["NFS avec frottis", "Échographie ganglionnaire", "Radiographie thoracique"],
    ["Ganglion", "Enfant"],
    "Examens",
    "Adénopathie superficielle de l’enfant sans porte d’entrée évidente : NFS-frottis, CRP, LDH, échographie ganglionnaire, sérologies orientées (EBV, CMV, toxoplasmose, Bartonella), IDR ou test IGRA, radiographie thoracique (masse médiastinale, indispensable avant toute anesthésie générale pour biopsie) ; biopsie si signes de malignité.",
    HEMA, saisie=multiple("+NFS avec frottis", "+Échographie ganglionnaire", "+Radiographie thoracique", "IRM cervicale d’emblée", "Biopsie chirurgicale d’emblée")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("adp-e3-bio1", "220-10", "biologie", "Adénopathies : sérologies", "multiple", 2,
    "Polyadénopathie fébrile de l’adulte jeune : sérologies initiales ?",
    ["VIH", "EBV", "Toxoplasmose"],
    ["Ganglion", "Infection"],
    "Sérologies",
    "Polyadénopathies : bilan de première intention : hémogramme avec frottis (syndrome mononucléosique, lymphocytose), CRP, LDH, sérologies orientées (VIH, EBV, CMV, toxoplasmose, syphilis), radiographie thoracique ; biopsie ganglionnaire si persistance > 4-6 semaines ou signes de gravité.",
    PILLY, saisie=multiple("+VIH", "+EBV", "+Toxoplasmose", "Sérologie de la rage", "Sérologie de la leptospirose")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("adp-h3-enf1", "220-08", "maladies", "Adénopathie de l’enfant : causes", "match", 2,
    "Associer chaque adénopathie de l’enfant à sa cause",
    ["Appariement"],
    ["Enfant", "Ganglion"],
    "Causes",
    "Adénopathie de l’enfant : causes virales d’abord, puis infections bactériennes ; adénite à pyogène : adénopathie cervicale unilatérale > 1,5 cm avec fièvre ; maladie des griffes du chat : adénopathie régionale du territoire de la griffure ; mycobactérie atypique : adénopathie sous-mandibulaire violacée peu inflammatoire ; les hémopathies malignes sont rares mais à ne pas manquer.",
    PED, saisie=appariement(("Adénite à pyogène", "Cervicale unilatérale fébrile > 1,5 cm"), ("Maladie des griffes du chat", "Territoire de la griffure"), ("Mycobactérie atypique", "Sous-mandibulaire violacée peu inflammatoire"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("adp-i3-dd1", "220-07", "maladies", "Adénopathie : diagnostics différentiels", "match", 2,
    "Associer chaque tuméfaction à sa région",
    ["Appariement"],
    ["Cou", "Palpation"],
    "Différentiel",
    "Diagnostics différentiels d’une adénopathie localisée : cervicale : glande sous-mandibulaire ou tuméfaction salivaire, kyste du tractus thyréoglosse (médian), kyste branchial (bord antérieur du sternocléidomastoïdien), lymphangiome ; axillaire : glande mammaire accessoire, hidrosadénite ; inguinale : hernie ; neurofibrome, lipome.",
    HEMA, saisie=appariement(("Kyste branchial", "Bord antérieur du sternocléidomastoïdien"), ("Kyste du tractus thyréoglosse", "Masse médiane ascensionnant à la déglutition"), ("Glande mammaire accessoire", "Creux axillaire"), ("Hernie", "Pli inguinal"))))

# --- couverture 2026-12 (vague 42) ---
C(Carte("adp-j3-enf1", "220-12", "biologie", "Adénopathie de l’enfant : premiers examens", "truefalse", 3,
    "Adénopathie superficielle de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ganglion", "Enfant"],
    "Examens",
    "Adénopathie localisée inflammatoire avec porte d’entrée : antibiothérapie probabiliste, puis avis spécialisé si persistance malgré traitement ; sans porte d’entrée évidente : NFS, CRP, sérologies orientées, échographie ; radiographie thoracique indispensable avant toute anesthésie générale pour biopsie (masse médiastinale, risque de compression trachéale).",
    PED, saisie=vrai_faux("V Adénite isolée en bon état général : antibiothérapie probabiliste | Adénite isolée en bon état général : biopsie d’emblée", "V Radio thoracique avant anesthésie pour biopsie | Radio thoracique inutile avant biopsie", "F Masse médiastinale sans risque à l’anesthésie | Masse médiastinale à risque de compression trachéale")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("adp-t3-cir1", "220-01", "signes", "Adénopathie de l’enfant : découverte", "multiple", 2,
    "Adénopathie superficielle de l’enfant : circonstances de découverte habituelles ?",
    ["Palpation par les parents", "Examen systématique", "Contexte infectieux"],
    ["Enfant", "Ganglion"],
    "Circonstances",
    "Circonstances de découverte d’une adénopathie superficielle de l’enfant : découverte par les parents, à l’examen systématique ou dans un contexte infectieux ; siège cervical surtout, inguinal, axillaire ; taille pathologique > 1 cm (> 1,5 cm en inguinal, > 0,5 cm en épitrochléen).",
    PED, saisie=multiple("+Palpation par les parents", "+Examen systématique", "+Contexte infectieux", "Échographie anténatale", "Dosage sanguin systématique")))
C(Carte("adp-t3-arc1", "220-09", "biologie", "Lymphome : limite de la cytoponction", "unique", 2,
    "Suspicion de lymphome : pourquoi la cytoponction ganglionnaire ne suffit-elle pas ?",
    ["Pas d’architecture ganglionnaire"],
    ["Ganglion", "Lymphome"],
    "Limite",
    "Une adénopathie persistant au-delà de 4 à 6 semaines sans cause identifiée doit être prélevée ; suspicion de lymphome : exérèse ganglionnaire complète (architecture nécessaire à la classification), ou à défaut une biopsie au trocart guidée par imagerie ; microbiopsie échoguidée possible pour un ganglion profond ; cytoponction : orientation, adénite suppurée.",
    HEMA, saisie=unique("+Pas d’architecture ganglionnaire", "Elle est trop douloureuse", "Elle est systématiquement contre-indiquée chez l’enfant", "Elle dissémine le lymphome")))

# --- questions nouvelles v69 ---
C(Carte("v69-220-01", "220-06", "germes", "Adénite froide de l’enfant", "unique", 6,
    "Enfant de 3 ans, ganglion sous-maxillaire violacé, froid, qui fistulise : quel germe ?",
    ["Mycobactérie atypique"],
    ["Apyrexie", "Bon état général"],
    "IDR faiblement positive",
    "Les mycobactéries atypiques (M. avium) donnent chez le petit enfant une adénite unilatérale froide, violacée, qui peut fistuliser ; l’exérèse guérit.",
    ("CMIT · E. Pilly, ECN Pilly, adénopathies infectieuses", "https://www.infectiologie.com"), saisie=unique("+Mycobactérie atypique", "Streptocoque A", "Bartonella henselae", "Virus d’Epstein-Barr")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-220-01", "220-01", "signes", "Adénopathie", "unique", 5,
    "Enfant : quelle localisation ganglionnaire est toujours suspecte ?",
    ["Sus-claviculaire"],
    ["Lymphome", "Biopsie"],
    "Anatomie",
    "Un ganglion sus-claviculaire de l’enfant fait craindre lymphome ou neuroblastome.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, adénopathies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Sus-claviculaire", "Sous-angulo-maxillaire", "Inguinale", "Axillaire")))
C(Carte("v70-220-02", "220-04", "signes", "Adénopathie", "unique", 5,
    "Ganglion dur, fixé, indolore : quelle nature craindre ?",
    ["Métastatique"],
    ["Sujet âgé", "Tabac"],
    "Sémiologie",
    "Dur et fixé : métastase ; élastique et mobile : lymphome ; douloureux : infection.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Métastatique", "Réactionnelle", "Allergique", "Suppurée")))
C(Carte("v70-220-03", "220-04", "etiologies", "Adénopathie", "unique", 5,
    "Adénopathie inguinale : territoire à examiner ?",
    ["Membre, périnée, anus"],
    ["Drainage", "Toucher rectal"],
    "Étiologie",
    "Chercher plaie du pied, IST, cancer de l’anus, de la vulve, du pénis.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Membre, périnée, anus", "Rétine et nez", "Langue", "Bras, sein, thorax")))
C(Carte("v70-220-04", "220-04", "etiologies", "Adénopathie", "unique", 5,
    "Adénopathie axillaire isolée chez une femme : premier cancer à chercher ?",
    ["Sein"],
    ["Mammographie", "Mélanome aussi"],
    "Étiologie",
    "Examen des seins, mammographie, échographie, biopsie du ganglion.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Sein", "Estomac", "Col utérin", "Pancréas")))
C(Carte("v70-220-05", "220-05", "etiologies", "Adénopathie", "unique", 5,
    "Adénopathies et mal de gorge, éruption après amoxicilline : agent ?",
    ["EBV"],
    ["Adolescent", "MNI-test"],
    "Étiologie",
    "Éruption après pénicilline A au cours d’une mononucléose : pas une allergie.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+EBV", "CMV", "Staphylocoque", "VIH tardif")))
C(Carte("v70-220-06", "220-06", "prises-en-charge", "Adénopathie", "unique", 5,
    "Adénite cervicale aiguë fluctuante, fébrile : geste ?",
    ["Drainage"],
    ["Collection", "Staphylocoque, streptocoque"],
    "Prise en charge",
    "Adénophlegmon : antibiothérapie IV, scanner injecté, drainage si collecté.",
    ("CMIT · E. Pilly, ECN Pilly, adénopathies infectieuses", "https://www.infectiologie.com"), saisie=unique("+Drainage", "Attente", "Corticoïde seul", "Biopsie au trocart")))
C(Carte("v70-220-07", "220-06", "medicaments", "Adénopathie", "unique", 5,
    "Adénite aiguë bactérienne de l’enfant : antibiotique oral ?",
    ["Amoxicilline-acide clavulanique"],
    ["Staphylocoque et streptocoque", "7-10 jours"],
    "Antibiothérapie",
    "Couvre Staphylococcus aureus et Streptococcus pyogenes.",
    ("CMIT · E. Pilly, ECN Pilly, adénopathies infectieuses", "https://www.infectiologie.com"), saisie=unique("+Amoxicilline-acide clavulanique", "Métronidazole", "Azithromycine en dose unique", "Cotrimoxazole")))
C(Carte("v70-220-08", "220-11", "imagerie", "Adénopathie", "unique", 5,
    "Échographie : signe rassurant dans un ganglion ?",
    ["Hile graisseux conservé"],
    ["Ovale", "Vascularisation centrale"],
    "Imagerie",
    "Bénin : ovale, hile conservé ; suspect : rond, sans hile, nécrosé, vascularisation anarchique.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Hile graisseux conservé", "Forme ronde", "Calcifications", "Vascularisation périphérique")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-220-09", "220-04", "signes", "Adénopathie", "unique", 5,
    "Triade de signes généraux d’un lymphome : fièvre, sueurs et quoi ?",
    ["Amaigrissement"],
    ["> 10 % en 6 mois", "Signes B"],
    "Sémiologie",
    "Le prurit est fréquent dans le Hodgkin mais n’est pas un signe B.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Amaigrissement", "Diarrhée", "Douleur osseuse", "Constipation")))
C(Carte("v70-220-10", "220-04", "etiologies", "Adénopathie", "unique", 5,
    "Ganglion sus-claviculaire gauche : quel cancer chercher ?",
    ["Digestif"],
    ["Ganglion de Troisier", "Canal thoracique"],
    "Étiologie",
    "Il draine l’abdomen : estomac, pancréas, mais aussi ovaire et testicule.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Digestif", "Cutané", "Cérébral", "Thyroïdien seul")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-220-11", "220-06", "seuils", "Adénite de l’enfant", "unique", 7,
    "Adénite tuberculeuse de l’enfant : quelle durée de traitement ?",
    ["6 mois"],
    ["Quadrithérapie puis bithérapie", "Fistulisation possible"],
    "Repère",
    "Le ganglion peut grossir au début du traitement.",
    ("CMIT · E. Pilly, ECN Pilly, adénopathies infectieuses", "https://www.infectiologie.com"), saisie=unique("+6 mois", "2 semaines", "1 mois", "3 ans")))
C(Carte("v70-220-12", "220-07", "maladies", "Diagnostic différentiel des adénopathies", "unique", 7,
    "Nouveau-né, masse du cou ferme et torticolis : quel diagnostic ?",
    ["Fibromatosis colli"],
    ["Muscle sterno-cléido-mastoïdien", "Kinésithérapie"],
    "Repère",
    "Guérison en quelques mois.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, adénopathies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Fibromatosis colli", "Adénite", "Lymphome", "Lymphangiome")))
C(Carte("v70-220-13", "220-09", "imagerie", "Adénopathie de l’enfant", "unique", 7,
    "Lymphome de l’enfant : quelle imagerie fait le bilan d’extension ?",
    ["TEP-scanner"],
    ["18-FDG", "Aussi pour la réponse"],
    "Exploration",
    "Il précède la première cure de chimiothérapie.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+TEP-scanner", "Transit du grêle", "Échographie rénale", "Scintigraphie thyroïdienne")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-220-14", "220-01", "sante-publique", "Adénopathies de l’enfant", "unique", 6,
    "Enfant sain : quelle part a des ganglions du cou palpables ?",
    ["Environ la moitié"],
    ["Petits, mobiles", "Infections ORL"],
    "Proportion",
    "C’est le motif de consultation le plus souvent bénin.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, adénopathies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Environ la moitié", "Moins de 1 %", "Tous sans exception", "Environ 5 %")))
C(Carte("v70-220-15", "220-01", "maladies", "Adénopathies de l’enfant", "unique", 7,
    "Boule médiane du cou qui monte en tirant la langue : quelle cause ?",
    ["Kyste thyréoglosse"],
    ["Enfant", "Os hyoïde"],
    "Diagnostic",
    "Échographie pour vérifier la thyroïde en place.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, adénopathies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Kyste thyréoglosse", "Adénopathie", "Kyste dermoïde du sourcil", "Hygroma kystique")))
C(Carte("v70-220-16", "220-02", "germes", "Adénopathies de l’enfant", "unique", 7,
    "Adénite aiguë suppurée de l’enfant : quel germe domine ?",
    ["Staphylocoque doré"],
    ["Avec le streptocoque A", "Fluctuation"],
    "Microbiologie",
    "Amoxicilline-acide clavulanique, ponction si collection.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, adénopathies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Staphylocoque doré", "Escherichia coli", "Pneumocoque", "Listeria")))
C(Carte("v70-220-17", "220-03", "signes", "Adénopathies de l’enfant", "unique", 6,
    "Ganglion épitrochléen : quel territoire examiner ?",
    ["Main et avant-bras"],
    ["Face interne du coude", "Griffure"],
    "Sémiologie",
    "Chez l’adulte : penser aussi à la syphilis.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Main et avant-bras", "Périnée", "Pied", "Poitrine")))
C(Carte("v70-220-18", "220-03", "signes", "Adénopathies de l’enfant", "unique", 6,
    "Ganglion occipital : que faut-il examiner ?",
    ["Cuir chevelu"],
    ["Poux, teigne", "Rubéole aussi"],
    "Sémiologie",
    "Une surinfection de lésions de grattage suffit.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Cuir chevelu", "Gorge", "Main", "Aisselle")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-220-19", "220-02", "signes", "Adénopathie de l’enfant", "unique", 6,
    "Enfant : quel aspect du ganglion est rassurant ?",
    ["Mou, mobile, moins de 1 cm"],
    ["Cervical bilatéral", "Rhume récent"],
    "Sémiologie",
    "Un ganglion de plus de 2 cm durant 4 à 6 semaines se biopsie.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, adénopathies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Mou, mobile, moins de 1 cm", "Dur, fixé, 3 cm", "Pierreux, sus-claviculaire", "Rapidement croissant")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-220-20", "220-05", "etiologies", "Adénopathies", "unique", 7,
    "Éruption, arthralgies et ganglions occipitaux : quelle virose ?",
    ["Rubéole"],
    ["Femme jeune", "Grossesse à vérifier"],
    "Étiologie",
    "Vaccination ROR.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Rubéole", "Rougeole", "Varicelle", "Oreillons")))
C(Carte("v70-220-21", "220-05", "etiologies", "Adénopathies", "unique", 7,
    "Ganglions et prurit après les bains, alcool douloureux : quelle hémopathie ?",
    ["Hodgkin"],
    ["Signes généraux", "Jeune adulte"],
    "Étiologie",
    "Douleur ganglionnaire à l’alcool.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Hodgkin", "Myélome", "LLC", "Burkitt")))
C(Carte("v71-220-01", "220-09", "biologie", "Ganglion qui suppure", "unique", 5,
    "Pourquoi ponctionner un ganglion mou et rouge ?",
    ["Bactériologie"],
    ["Pyogènes, griffe du chat", "Mycobactéries"],
    "But",
    "On demande la recherche de mycobactéries et une PCR Bartonella.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Bactériologie", "Dosage hormonal", "Mesure de pression", "Caryotype")))
C(Carte("v71-220-02", "220-09", "prises-en-charge", "Attendre ou prélever", "unique", 5,
    "Ganglion sans cause : combien de temps observer avant la biopsie ?",
    ["4 à 6 semaines"],
    ["Plus tôt si dur ou volumineux", "Pas de corticoïdes avant"],
    "Délai",
    "Une adénopathie sus-claviculaire se prélève sans attendre.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+4 à 6 semaines", "2 à 3 jours", "6 mois", "2 ans")))
C(Carte("v71-220-03", "220-09", "imagerie", "Bilan du lymphome enfant", "unique", 6,
    "Quel examen évalue l’étendue d’un lymphome de Hodgkin de l’enfant ?",
    ["TEP-scanner"],
    ["Avant et après deux cures", "Réponse métabolique"],
    "Examen",
    "La réponse précoce permet d’éviter la radiothérapie chez beaucoup d’enfants.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+TEP-scanner", "Radiographie du squelette", "Échographie seule", "Scintigraphie au gallium")))
C(Carte("v71-220-04", "220-09", "imagerie", "Aiguille insuffisante", "unique", 6,
    "Que manque-t-il à une ponction à l’aiguille pour classer un lymphome ?",
    ["Architecture ganglionnaire"],
    ["Biopsie-exérèse", "Pièce fraîche"],
    "Manque",
    "On garde le ganglion entier, une partie fraîche, sans formol.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Architecture ganglionnaire", "Couleur du pus", "Cellules sanguines", "Résultat rapide")))
C(Carte("v71-220-05", "220-01", "signes", "Boule médiane", "unique", 4,
    "Quelle masse médiane du cou suit la langue quand on la tire ?",
    ["Kyste thyréoglosse"],
    ["Près de l’os hyoïde", "Enfant"],
    "Masse",
    "Infecté, il devient rouge ; on l’opère à distance.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, adénopathies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Kyste thyréoglosse", "Kyste branchial", "Lipome", "Adénopathie")))
C(Carte("v71-220-06", "220-01", "seuils", "Ganglion du coude", "unique", 7,
    "Dès quelle taille un ganglion du coude est-il anormal chez l’enfant ?",
    ["Plus de 0,5 cm"],
    ["Épitrochléen", "Griffure de chat"],
    "Taille",
    "Au cou, la limite est de 1 cm ; à l’aine, de 1,5 cm.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, adénopathies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Plus de 0,5 cm", "Plus de 3 cm", "Plus de 5 cm", "Plus de 10 cm")))
C(Carte("v71-220-07", "220-01", "sante-publique", "Cou de l’enfant", "unique", 3,
    "Quelle proportion d’enfants sains a des ganglions du cou palpables ?",
    ["La moitié"],
    ["Petits, mobiles", "Rhumes répétés"],
    "Proportion",
    "D’où une surveillance simple quand ils sont petits et souples.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, adénopathies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+La moitié", "1 sur 1 000", "1 sur 100", "1 sur 50")))
C(Carte("v71-220-08", "220-01", "signes", "Une bille à l’aine", "unique", 3,
    "Ganglion de l’aine d’un enfant, 1 cm, souple : qu’en conclure ?",
    ["Taille physiologique"],
    ["Jusqu’à 1,5 cm", "Simple surveillance"],
    "Conclusion",
    "On explore s’il grossit ou durcit.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, adénopathies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Taille physiologique", "Lymphome débutant", "Tuberculose ganglionnaire", "Maladie des griffes du chat")))
C(Carte("v71-220-09", "220-01", "signes", "Juste au-dessus de l’os", "unique", 3,
    "Quelle aire ganglionnaire palpable impose un bilan rapide chez l’enfant ?",
    ["Sus-claviculaire"],
    ["Cliché thoracique", "Lymphome médiastinal"],
    "Aire",
    "Aucune infection banale ne l’explique en général.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, adénopathies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Sus-claviculaire", "Sous-maxillaire", "Inguinale", "Cervicale antérieure")))
C(Carte("v71-220-10", "220-01", "seuils", "Un centimètre au cou", "unique", 3,
    "À partir de quel diamètre un ganglion cervical d’enfant compte-t-il comme augmenté ?",
    ["Plus de 1 cm"],
    ["Mou, mobile, isolé : rassurant", "Durée et consistance comptent aussi"],
    "Diamètre",
    "Les petits ganglions du cou sont banals chez l’enfant.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, adénopathies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Plus de 1 cm", "Plus de 0,3 cm", "Plus de 3 cm", "Plus de 5 cm")))
C(Carte("v71-220-11", "220-04", "maladies", "Un ganglion qui suppure", "unique", 3,
    "Ganglion cervical froid qui fistulise à la peau : quelle infection ?",
    ["Tuberculose"],
    ["Nécrose caséeuse", "Migrant"],
    "Infection",
    "La ponction permet culture et PCR.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Tuberculose", "Maladie des griffes du chat", "Toxoplasmose", "Mononucléose infectieuse")))
C(Carte("v71-220-12", "220-04", "signes", "Dur comme la pierre", "unique", 2,
    "Adénopathie pierreuse adhérente aux plans profonds : quelle origine ?",
    ["Métastatique"],
    ["Âge > 50 ans", "Tabac et alcool"],
    "Origine",
    "Une cervicale haute fait examiner les voies aérodigestives.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Métastatique", "Virale", "Médicamenteuse", "Réactionnelle à une griffure")))
C(Carte("v71-220-13", "220-04", "signes", "Le bas du corps", "unique", 2,
    "Ganglion inguinal : quelles régions s’y drainent ?",
    ["Membre, périnée, anus"],
    ["Plaie du pied", "Organes génitaux externes"],
    "Régions",
    "Le testicule se draine, lui, vers les ganglions lombo-aortiques.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Membre, périnée, anus", "Testicule, rein, ovaire", "Vessie, prostate, rectum haut", "Estomac, pancréas, rate")))
C(Carte("v71-220-14", "220-04", "etiologies", "Sous le bras", "unique", 2,
    "Ganglion axillaire dur chez une femme de 55 ans : quel organe explorer ?",
    ["Sein"],
    ["Mammographie", "Palpation bilatérale"],
    "Organe",
    "Une mammographie normale conduit à discuter une IRM.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Sein", "Ovaire", "Thyroïde", "Estomac, puis pancréas")))
C(Carte("v71-220-15", "220-04", "signes", "Trois signes B", "unique", 2,
    "Quel troisième signe général recherche-t-on avec fièvre et sueurs nocturnes ?",
    ["Amaigrissement"],
    ["Plus de 10 % en 6 mois", "Classification d’Ann Arbor"],
    "Signe",
    "Le prurit n’entre pas dans les signes B.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Amaigrissement", "Prurit", "Asthénie", "Douleur à l’ingestion d’alcool")))
C(Carte("v71-220-16", "220-04", "etiologies", "Virchow l’avait vu", "unique", 3,
    "Ganglion de Troisier : quelle origine tumorale évoque-t-il ?",
    ["Digestif"],
    ["Sus-claviculaire gauche", "Conduit thoracique"],
    "Origine",
    "Un cancer pelvien ou bronchique est aussi possible.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Digestif", "Cérébral", "Thyroïdien", "Cutané de la face")))
C(Carte("v71-220-17", "220-06", "germes", "Froid et violet", "unique", 2,
    "Adénite froide d’un petit enfant en bon état général : quel agent ?",
    ["Mycobactérie atypique"],
    ["IDR parfois faiblement positive", "Exérèse possible"],
    "Agent",
    "Elle guérit seule ou après exérèse chirurgicale.",
    ("CMIT · E. Pilly, ECN Pilly, adénopathies infectieuses", "https://www.infectiologie.com"), saisie=unique("+Mycobactérie atypique", "Staphylocoque doré", "Virus d’Epstein-Barr", "Toxoplasma gondii")))
C(Carte("v71-220-18", "220-06", "prises-en-charge", "Du pus sous la peau", "unique", 1,
    "Adénophlegmon du cou collecté au scanner : quel geste ?",
    ["Drainage"],
    ["Amoxicilline-acide clavulanique associée", "Prélèvement du pus"],
    "Geste",
    "On envoie le pus en bactériologie.",
    ("CMIT · E. Pilly, ECN Pilly, adénopathies infectieuses", "https://www.infectiologie.com"), saisie=unique("+Drainage", "Biopsie du nerf", "Laser", "Radiothérapie")))
C(Carte("v71-220-19", "220-06", "medicaments", "Couvrir deux coques", "unique", 1,
    "Ganglion du cou rouge et fébrile à 4 ans, sans collection : quelle molécule per os ?",
    ["Amoxicilline-acide clavulanique"],
    ["Staphylocoque et streptocoque", "Réévaluation à 48 heures"],
    "Molécule",
    "Elle couvre le staphylocoque doré et le streptocoque A.",
    ("CMIT · E. Pilly, ECN Pilly, adénopathies infectieuses", "https://www.infectiologie.com"), saisie=unique("+Amoxicilline-acide clavulanique", "Doxycycline", "Ciprofloxacine", "Rifampicine")))
C(Carte("v71-220-20", "220-06", "seuils", "Une quadrithérapie qui s’allège", "unique", 2,
    "Ganglion à BK chez l’enfant : pour combien de temps prescrire les antituberculeux ?",
    ["6 mois"],
    ["Quadrithérapie puis bithérapie", "Contage à chercher"],
    "Durée",
    "La quadrithérapie dure deux mois, puis on passe à deux molécules.",
    ("CMIT · E. Pilly, ECN Pilly, adénopathies infectieuses", "https://www.infectiologie.com"), saisie=unique("+6 mois", "6 semaines", "24 mois", "10 jours")))
C(Carte("v71-220-21", "220-07", "maladies", "Le cou penché du bébé", "unique", 3,
    "Bébé de trois semaines, olive dure dans le sterno-cléido-mastoïdien, tête inclinée : quel diagnostic ?",
    ["Fibromatosis colli"],
    ["Accouchement difficile", "Kinésithérapie, guérison spontanée"],
    "Diagnostic",
    "La kinésithérapie suffit le plus souvent.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, adénopathies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Fibromatosis colli", "Kyste branchial", "Lymphangiome", "Abcès cervical")))
C(Carte("v71-220-22", "220-08", "maladies", "La vascularite à échographier", "unique", 2,
    "Quelle vascularite du nourrisson menace les artères coronaires ?",
    ["Maladie de Kawasaki"],
    ["Langue framboisée", "Desquamation des doigts"],
    "Vascularite",
    "Les immunoglobulines réduisent le risque d’anévrisme.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, adénopathies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Maladie de Kawasaki", "Purpura rhumatoïde", "Périartérite noueuse", "Artérite de Takayasu")))
C(Carte("v71-220-23", "220-10", "biologie", "Avant la biopsie", "unique", 1,
    "Polyadénopathie de l’adulte : quel examen sanguin demander en tout premier ?",
    ["Un hémogramme avec frottis"],
    ["Blastes", "Lymphocytes atypiques"],
    "Examen",
    "Une biopsie ganglionnaire suit si le bilan ne conclut pas.",
    ("CMIT · E. Pilly, ECN Pilly, adénopathies infectieuses", "https://www.infectiologie.com"), saisie=unique("+Un hémogramme avec frottis", "Un dosage de la vitamine D", "Un groupe sanguin", "Une recherche de facteur V Leiden")))
C(Carte("v71-220-24", "220-10", "germes", "Steak saignant et litière", "unique", 2,
    "Polyadénopathie cervicale peu fébrile, asthénie, chat à la maison : quelle parasitose ?",
    ["Toxoplasmose"],
    ["Sérologie", "Viande peu cuite"],
    "Parasitose",
    "Elle est bénigne, sauf grossesse et immunodépression.",
    ("CMIT · E. Pilly, ECN Pilly, adénopathies infectieuses", "https://www.infectiologie.com"), saisie=unique("+Toxoplasmose", "Giardiose", "Amibose", "Oxyurose")))
C(Carte("v71-220-25", "220-10", "biologie", "Le grand-père toussait", "unique", 2,
    "Adénopathie et contage tuberculeux : quel examen en première intention ?",
    ["Un test IGRA"],
    ["Ganglion froid", "Fistule"],
    "Examen",
    "La ponction avec culture confirme ensuite.",
    ("CMIT · E. Pilly, ECN Pilly, adénopathies infectieuses", "https://www.infectiologie.com"), saisie=unique("+Un test IGRA", "Une sérologie EBV", "Des anticorps antinucléaires", "Une sérologie Bartonella")))
C(Carte("v71-220-26", "220-10", "biologie", "Des joues rouges au soleil", "unique", 2,
    "Adénopathies, arthralgies et éruption du visage : quel examen en première intention ?",
    ["Des anticorps antinucléaires"],
    ["Femme jeune", "Lupus"],
    "Examen",
    "On complète par une bandelette urinaire.",
    ("CMIT · E. Pilly, ECN Pilly, adénopathies infectieuses", "https://www.infectiologie.com"), saisie=unique("+Des anticorps antinucléaires", "Un test IGRA", "Une sérologie Bartonella", "Un frottis vaginal")))
C(Carte("v71-220-27", "220-10", "biologie", "Le chat du voisin", "unique", 1,
    "Contexte d’adénopathie et examen : que demander après une griffure de chat ?",
    ["Une sérologie Bartonella"],
    ["Aisselle", "Azithromycine"],
    "Examen",
    "La PCR sur ganglion est une alternative.",
    ("CMIT · E. Pilly, ECN Pilly, adénopathies infectieuses", "https://www.infectiologie.com"), saisie=unique("+Une sérologie Bartonella", "Un test IGRA", "Une ponction lombaire", "Une TEP")))
C(Carte("v71-220-28", "220-11", "imagerie", "L’aiguille suit l’écran", "unique", 1,
    "Adénopathie, examen d’imagerie : lequel confirme sa nature et guide la ponction ?",
    ["Une échographie"],
    ["Hile graisseux", "Sans irradiation"],
    "Examen",
    "Le scanner explore les aires profondes.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Une échographie", "Une TEP", "Une scintigraphie", "Une radiographie")))
C(Carte("v71-220-29", "220-09", "medicaments", "Pas de cortisone avant", "unique", 2,
    "Prélèvements devant une adénopathie : quel traitement éviter avant la biopsie ?",
    ["Les corticoïdes"],
    ["Lymphome masqué", "Lyse cellulaire"],
    "Traitement",
    "L’exérèse complète permet de typer un lymphome.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Les corticoïdes", "Les antalgiques", "Les antihistaminiques", "Les vitamines")))
C(Carte("v71-220-30", "220-11", "imagerie", "Cinq aires, une très brillante", "unique", 3,
    "Adénopathie et lymphome suspecté : à quoi peut servir la TEP avant la biopsie ?",
    ["Choisir le ganglion à prélever"],
    ["Fixation la plus forte", "Accessible"],
    "But",
    "Elle fait ensuite le bilan d’extension.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Choisir le ganglion à prélever", "Typer le lymphome", "Remplacer l’histologie", "Traiter la lésion")))
C(Carte("v71-220-31", "220-12", "medicaments", "Rouge, chaud, en forme", "unique", 2,
    "Ganglion cervical rouge et chaud chez un enfant en bon état : quel antibiotique ?",
    ["Amoxicilline-clavulanate"],
    ["Staphylocoque, streptocoque", "Réévaluer à 48 heures"],
    "Antibiotique",
    "Une fluctuation ferait drainer.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, adénopathies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Amoxicilline-clavulanate", "Azithromycine", "Ciprofloxacine", "Vancomycine")))
C(Carte("v71-220-32", "220-09", "biologie", "Une aiguille très fine", "unique", 2,
    "Prélèvements devant une adénopathie : à quoi sert la cytoponction ?",
    ["Orienter vers une métastase"],
    ["Ganglion dur", "Cellules carcinomateuses"],
    "Utilité",
    "Un lymphome, lui, se type sur un ganglion entier.",
    ("Société française d’hématologie · Référentiel du collège d’hématologie, item 220", "https://sfh.hematologie.net"), saisie=unique("+Orienter vers une métastase", "Typer un lymphome", "Guérir l’infection", "Mesurer le ganglion")))
C(Carte("v71-220-33", "220-12", "medicaments", "Dix jours avant d’aller plus loin", "unique", 1,
    "Adénite isolée de l’enfant en bon état général : quel traitement ?",
    ["Une antibiothérapie probabiliste"],
    ["Staphylocoque et streptocoque", "Réévaluation à 48-72 h"],
    "Traitement",
    "Les corticoïdes sont proscrits sans diagnostic.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, adénopathies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Une antibiothérapie probabiliste", "Une corticothérapie", "Une chimiothérapie", "Une radiothérapie")))
