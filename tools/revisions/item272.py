"""Item 272 · Ulcère gastrique et duodénal. Gastrite."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CDU = ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org")
HAS = ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr")
MAAS = ("Maastricht VI / Florence consensus 2022 · Management of Helicobacter pylori infection (Gut 2022)", "https://doi.org/10.1136/gutjnl-2022-327745")
ESGE = ("ESGE 2021 · Endoscopic diagnosis and management of nonvariceal upper gastrointestinal hemorrhage", "https://doi.org/10.1055/a-1369-5274")

LOT = Lot(items=[272], theme={272: "gastro"}, icone={272: "stomach"}, etiquette={272: "Ulcère et gastrite"})
C = LOT.cartes.append

C(Carte("ugd-def", "272-01", "maladies", "Définition de l’ulcère", "single", 1,
    "Qu’est-ce qui distingue un ulcère d’une érosion gastrique ?",
    ["Perte de substance dépassant la musculaire muqueuse"],
    ["Couche", "Profondeur"],
    "Définition",
    "L’ulcère gastrique ou duodénal est une perte de substance de la paroi qui atteint et dépasse la musculaire muqueuse (atteinte de la sous-muqueuse voire de la musculeuse), à la différence de l’érosion, limitée à la muqueuse. L’ulcère chronique cicatrise par une fibrose ; il siège surtout au bulbe duodénal et à l’antre ou la petite courbure gastrique.",
    CDU, saisie=unique("+Perte de substance au-delà de la musculaire muqueuse", "Perte de substance limitée à l’épithélium de surface", "Présence d’Helicobacter pylori", "Lésion de plus de 1 cm")))
C(Carte("ugd-prevalence", "272-02", "sante-publique", "Épidémiologie de l’ulcère", "truefalse", 2,
    "Épidémiologie de l’ulcère gastroduodénal : vrai ou faux ?",
    ["Fréquence en baisse, AINS désormais cause majeure"],
    ["Incidence en baisse", "AINS"],
    "Épidémiologie",
    "La prévalence de l’ulcère sur la vie est d’environ 5 à 10 % ; son incidence baisse dans les pays industrialisés grâce au recul d’Helicobacter pylori et à l’éradication. La part des ulcères liés aux AINS et à l’aspirine augmente, avec des patients plus âgés et plus souvent compliqués. L’ulcère duodénal reste plus fréquent que l’ulcère gastrique. La grande majorité des porteurs de H. pylori ne feront jamais d’ulcère (risque sur la vie de l’ordre de 10 à 15 %).",
    CDU, saisie=vrai_faux("V L’incidence de l’ulcère diminue en France | L’incidence de l’ulcère augmente en France", "V La part des ulcères liés aux AINS augmente | La part des ulcères liés aux AINS diminue", "V L’ulcère duodénal est plus fréquent que le gastrique | L’ulcère gastrique est plus fréquent que le duodénal", "F La plupart des porteurs de H. pylori développent un ulcère | La plupart des porteurs de H. pylori ne développent pas d’ulcère", "F La prévalence sur la vie dépasse 30 % | La prévalence sur la vie est d’environ 5 à 10 %")))
C(Carte("ugd-hemorragie-meca", "272-03", "mecanismes", "Mécanisme de l’ulcère hémorragique", "single", 2,
    "Ulcère bulbaire postérieur hémorragique : quelle artère est classiquement érodée ?",
    ["Artère gastroduodénale"],
    ["Face postérieure du bulbe", "Érosion artérielle"],
    "Mécanisme",
    "L’hémorragie ulcéreuse résulte de l’érosion d’un vaisseau du fond de l’ulcère ; une hémorragie abondante d’un ulcère de la face postérieure du bulbe correspond classiquement à l’érosion de l’artère gastroduodénale, celle d’un ulcère de la petite courbure à une branche de l’artère gastrique gauche (coronaire stomachique). Les ulcères de la face antérieure se perforent plutôt qu’ils ne saignent.",
    CDU, saisie=unique("+Artère gastroduodénale", "Artère splénique", "Artère gastroépiploïque gauche", "Artère mésentérique supérieure")))
C(Carte("ugd-fdr-compl", "272-03", "etiologies", "Facteurs des formes compliquées", "multi", 2,
    "Quels facteurs favorisent les complications d’un ulcère ?",
    ["AINS, aspirine, anticoagulants, âge, H. pylori"],
    ["Gastrotoxiques", "Âge"],
    "Facteurs de complication",
    "Les complications (hémorragie, perforation) sont favorisées par les AINS (y compris les coxibs, à moindre degré) et l’aspirine même à faible dose, les anticoagulants et les antiagrégants, les corticoïdes associés aux AINS, les ISRS associés aux AINS, l’âge avancé, un antécédent d’ulcère compliqué et l’infection à H. pylori. Le tabac retarde la cicatrisation. Le stress psychologique et les épices ne sont pas des facteurs démontrés.",
    CDU, saisie=multiple("+AINS", "+Aspirine à faible dose", "+Anticoagulants", "+Âge supérieur à 65 ans", "+Antécédent d’ulcère compliqué", "Alimentation épicée")))
C(Carte("ugd-douleur", "272-04", "signes", "Douleur ulcéreuse typique", "multi", 1,
    "Quelles caractéristiques évoquent une douleur ulcéreuse typique ?",
    ["Crampe épigastrique, postprandiale tardive, calmée par l’alimentation, périodique"],
    ["Type de douleur", "Rythme avec les repas"],
    "Syndrome ulcéreux",
    "La douleur ulcéreuse typique est une crampe ou une faim douloureuse épigastrique, sans irradiation, postprandiale tardive (1 à 3 heures après le repas), calmée par l’alimentation ou les antiacides, rythmée par les repas et évoluant par poussées de quelques semaines (périodicité). Elle est inconstante : beaucoup d’ulcères sont peu symptomatiques ou révélés par une complication, surtout sous AINS. Une douleur déclenchée par le décubitus et soulagée par la position assise oriente plutôt vers une péricardite.",
    CDU, saisie=multiple("+Crampe épigastrique", "+Postprandiale tardive", "+Calmée par l’alimentation", "+Évolution par poussées", "Calmée par la position penchée en avant", "Irradiation vers l’épaule gauche à l’effort")))
C(Carte("ugd-endoscopie", "272-05", "imagerie", "Endoscopie devant une douleur ulcéreuse", "single", 1,
    "Quel examen confirme le diagnostic d’ulcère ?",
    ["Endoscopie œsogastroduodénale"],
    ["Examen de référence", "Biopsies"],
    "Diagnostic",
    "L’endoscopie œsogastroduodénale est l’examen de référence devant une douleur ulcéreuse : elle confirme l’ulcère, précise son siège, permet les biopsies (gastriques systématiques pour H. pylori ; biopsies des berges d’un ulcère gastrique pour éliminer un cancer). Elle est indiquée devant une douleur évocatrice, des signes d’alarme (amaigrissement, anémie, dysphagie, vomissements) ou un âge supérieur à 45-50 ans. Le scanner n’a pas de place dans l’ulcère non compliqué ; le transit baryté est abandonné.",
    CDU, saisie=unique("+Endoscopie œsogastroduodénale", "Scanner abdominal", "Transit œsogastroduodénal", "Échographie abdominale")))
C(Carte("ugd-hp-tests", "272-06", "biologie", "Tests de recherche d’H. pylori", "sort", 1,
    "Test invasif ou non invasif ?",
    ["Invasif : biopsies ; non invasif : test respiratoire, antigène fécal, sérologie"],
    ["Endoscopie", "Urée marquée"],
    "Tests H. pylori",
    "Tests invasifs (sur biopsies endoscopiques) : histologie, culture avec antibiogramme, PCR (détection de la résistance à la clarithromycine et aux fluoroquinolones), test rapide à l’uréase. Tests non invasifs : test respiratoire à l’urée marquée au carbone 13, antigène dans les selles (monoclonal), sérologie. La sérologie n’est pas faussée par les IPP mais reste positive après éradication : elle ne sert jamais au contrôle. Avant un test respiratoire ou fécal : arrêt des IPP 2 semaines et des antibiotiques 4 semaines.",
    HAS, saisie=tri("Invasif", "Non invasif", a=["Histologie sur biopsies", "Culture avec antibiogramme", "PCR sur biopsie"], b=["Test respiratoire à l’urée 13C", "Antigène dans les selles", "Sérologie"])))
C(Carte("ugd-hp-controle", "272-06", "biologie", "Contrôle de l’éradication", "single", 2,
    "Quel test pour contrôler l’éradication de H. pylori ?",
    ["Test respiratoire à l’urée 13C"],
    ["Pas la sérologie", "4 semaines"],
    "Contrôle",
    "Le contrôle de l’éradication est systématique, au moins 4 semaines après la fin des antibiotiques et 2 semaines après l’arrêt des IPP, par test respiratoire à l’urée marquée (ou par biopsies si une endoscopie est de toute façon indiquée, comme pour l’ulcère gastrique). La sérologie reste positive des mois après l’éradication et ne permet pas ce contrôle.",
    HAS, saisie=unique("+Test respiratoire à l’urée 13C", "Sérologie H. pylori", "Test à l’uréase", "Pas de contrôle")))
C(Carte("ugd-gravite", "272-07", "signes", "Signes de gravité d’une douleur ulcéreuse", "multi", 1,
    "Quels signes imposent une prise en charge urgente devant une douleur ulcéreuse ?",
    ["Hématémèse, méléna, contracture, vomissements incoercibles, choc"],
    ["Hémorragie", "Perforation"],
    "Gravité",
    "Sont des signes de gravité : hématémèse ou méléna (hémorragie), douleur brutale en coup de poignard avec contracture (perforation), vomissements alimentaires répétés (sténose), signes de choc (tachycardie, hypotension, marbrures), anémie mal tolérée. Une douleur ulcéreuse rythmée par les repas, sans ces signes, relève d’une endoscopie programmée.",
    CDU, saisie=multiple("+Méléna", "+Contracture abdominale", "+Vomissements alimentaires répétés", "+Tachycardie avec hypotension", "Douleur calmée par l’alimentation", "Brûlure épigastrique isolée")))
C(Carte("ugd-complications", "272-08", "complications", "Complications de l’ulcère", "match", 1,
    "Associe chaque complication de l’ulcère à son signe révélateur.",
    ["Hémorragie : méléna ; perforation : contracture ; sténose : vomissements ; cancer : ulcère gastrique"],
    ["Quatre complications", "Hémorragie la plus fréquente"],
    "Complications",
    "Les quatre complications de l’ulcère sont l’hémorragie (la plus fréquente, hématémèse ou méléna), la perforation (douleur brutale, contracture, pneumopéritoine), la sténose pyloroduodénale (vomissements tardifs d’aliments non digérés, clapotage à jeun) et la cancérisation (ulcère gastrique seulement).",
    CDU, saisie=appariement(("Hémorragie", "Méléna"), ("Perforation", "Contracture abdominale"), ("Sténose pyloroduodénale", "Vomissements alimentaires tardifs"), ("Cancérisation", "Ulcère gastrique qui ne cicatrise pas"))))
C(Carte("ugd-hematemese", "272-09", "prises-en-charge", "Stratégie devant une hématémèse", "order", 1,
    "Classe les étapes de la prise en charge d’une hématémèse ulcéreuse.",
    ["Réanimation, IPP IV, endoscopie sous 24 h avec hémostase, recherche H. pylori"],
    ["Stabiliser d’abord", "Endoscopie sous 24 h"],
    "Hématémèse",
    "Devant une hématémèse : évaluer la gravité (pouls, PA, score de Glasgow-Blatchford), deux voies veineuses et remplissage, transfusion avec cible d’hémoglobine 7 g/dL (8 si coronaropathie), IPP IV à forte dose, érythromycine IV 30 à 120 min avant l’endoscopie pour vidanger l’estomac, endoscopie dans les 24 h après stabilisation (hémostase endoscopique des lésions Forrest Ia, Ib, IIa et IIb), puis recherche et éradication de H. pylori et arrêt des AINS. En cas d’échec, embolisation artérielle ou chirurgie.",
    ESGE, saisie=ordre("Évaluer la gravité et poser deux voies veineuses", "Remplissage et transfusion si Hb < 7 g/dL", "IPP IV forte dose et érythromycine", "Endoscopie avec hémostase dans les 24 h", "Recherche et éradication de H. pylori")))
C(Carte("ugd-transfusion", "272-09", "seuils", "Seuil transfusionnel de l’hémorragie digestive", "slider", 2,
    "Seuil transfusionnel d’hémoglobine (g/dL) d’une hémorragie ulcéreuse sans coronaropathie ?",
    ["7"],
    ["Transfusion restrictive", "8 si coronarien"],
    "Transfusion",
    "La transfusion est restrictive : seuil 7 g/dL avec cible 7 à 9 g/dL, seuil 8 g/dL et cible ≥ 10 g/dL en cas de maladie cardiovasculaire. Une transfusion libérale augmente la récidive hémorragique et la mortalité, notamment en cas d’hypertension portale.",
    ESGE, saisie=curseur("Hémoglobine", 7, 5, 11, 1, "g/dL")))
C(Carte("ugd-perforation", "272-10", "prises-en-charge", "Ulcère perforé", "multi", 1,
    "Quelles mesures dans un ulcère perforé ?",
    ["À jeun, aspiration gastrique, IPP IV, antibiotiques, avis chirurgical"],
    ["Péritonite", "Sonde"],
    "Perforation",
    "L’ulcère perforé impose : mise à jeun, sonde d’aspiration nasogastrique, voie veineuse et rééquilibration, IPP IV à forte dose, antibiothérapie (péritonite), avis chirurgical urgent (suture de la perforation par cœlioscopie, avec toilette péritonéale). La méthode de Taylor (traitement médical seul sous aspiration) se discute seulement chez un patient vu tôt, à jeun, sans signe de sepsis et sans aggravation. L’endoscopie est contre-indiquée : l’insufflation aggrave le pneumopéritoine.",
    CDU, saisie=multiple("+Mise à jeun", "+Aspiration nasogastrique", "+IPP intraveineux", "+Avis chirurgical urgent", "Endoscopie digestive haute en urgence", "Alimentation précoce")))
C(Carte("ugd-contracture", "272-11", "imagerie", "Contracture abdominale", "single", 1,
    "Contracture abdominale brutale : quel examen en première intention ?",
    ["Scanner abdominopelvien"],
    ["Pneumopéritoine", "Pas d’endoscopie"],
    "Contracture",
    "Devant une contracture abdominale, l’examen de première intention est le scanner abdominopelvien, qui montre le pneumopéritoine (plus sensible que l’ASP debout) et un éventuel épanchement, et élimine les diagnostics différentiels. L’abdomen sans préparation n’est plus recommandé en première intention ; l’endoscopie est contre-indiquée en cas de suspicion de perforation.",
    CDU, saisie=unique("+Scanner abdominopelvien", "Abdomen sans préparation", "Endoscopie œsogastroduodénale", "Échographie abdominale")))
C(Carte("ugd-degenerescence", "272-12", "complications", "Risque de cancer selon la localisation", "sort", 2,
    "Ulcère à biopsier et contrôler, ou non ?",
    ["Gastrique : biopsies et contrôle ; duodénal : pas de risque de cancer"],
    ["Ulcère gastrique", "Contrôle endoscopique"],
    "Dégénérescence",
    "L’ulcère duodénal ne dégénère pas : pas de biopsie des berges ni de contrôle endoscopique s’il est non compliqué (seul le test respiratoire contrôle l’éradication). Un ulcère gastrique peut être un cancer ulcéré : biopsies multiples des berges au diagnostic, puis endoscopie de contrôle avec nouvelles biopsies après 6 à 8 semaines de traitement, jusqu’à cicatrisation.",
    CDU, saisie=tri("Biopsies et contrôle", "Pas de contrôle", a=["Ulcère de la petite courbure", "Ulcère antral", "Ulcère de la grande courbure"], b=["Ulcère bulbaire antérieur", "Ulcère bulbaire postérieur non compliqué", "Ulcère postbulbaire"])))
C(Carte("ugd-eradication", "272-13", "medicaments", "Éradication de H. pylori", "single", 1,
    "Traitement probabiliste de H. pylori, sensibilité inconnue ?",
    ["Quadrithérapie bismuthée 10 jours"],
    ["Sel métallique", "Sensibilité inconnue"],
    "Éradication",
    "Selon la HAS (2017), si la sensibilité à la clarithromycine est connue (PCR ou culture), traitement guidé : trithérapie IPP-amoxicilline-clarithromycine 10 jours si souche sensible, sinon IPP-amoxicilline-lévofloxacine. Sans antibiogramme : quadrithérapie bismuthée (IPP + bismuth, métronidazole, tétracycline) 10 jours, ou quadrithérapie concomitante (IPP, amoxicilline, clarithromycine, métronidazole) 14 jours. La trithérapie probabiliste avec clarithromycine (ancienne règle) est abandonnée : la résistance à la clarithromycine dépasse 20 % en France. Contrôle par test respiratoire.",
    HAS, saisie=unique("+Quadrithérapie bismuthée 10 jours", "Trithérapie 7 jours", "IPP 8 semaines", "Amoxicilline 14 jours")))
C(Carte("ugd-ttt-ulcere", "272-13", "prises-en-charge", "Traitement de l’ulcère non compliqué", "truefalse", 2,
    "Ulcère non compliqué : vrai ou faux ?",
    ["Éradiquer H. pylori, arrêter les AINS, contrôler l’ulcère gastrique"],
    ["IPP", "Arrêt AINS"],
    "Traitement",
    "Ulcère duodénal non compliqué à H. pylori : l’éradication suffit, sans IPP prolongé après la fin du traitement. Ulcère gastrique : IPP poursuivi 3 à 7 semaines après l’éradication (4 à 8 semaines au total), puis endoscopie de contrôle avec biopsies. Ulcère sous AINS : arrêt de l’AINS et IPP 4 à 8 semaines ; si l’AINS est indispensable, IPP associé. Les règles hygiénodiététiques sont limitées à l’arrêt du tabac ; aucun régime alimentaire n’est utile.",
    CDU, saisie=vrai_faux("V L’ulcère duodénal non compliqué ne nécessite pas d’IPP prolongé après éradication | L’ulcère duodénal non compliqué impose un IPP à vie", "V L’ulcère gastrique impose une endoscopie de contrôle | L’ulcère gastrique se passe d’endoscopie de contrôle", "V Un ulcère sous AINS impose l’arrêt de l’AINS si possible | Un ulcère sous AINS permet de poursuivre l’AINS sans changement", "F Un régime alimentaire strict accélère la cicatrisation | Aucun régime n’est nécessaire", "F L’éradication se contrôle par sérologie | L’éradication se contrôle par test respiratoire à l’urée")))
C(Carte("ugd-ancien", "272-13", "medicaments", "Ancienne règle ou règle actuelle ?", "sort", 2,
    "Traitement de H. pylori : ancienne règle ou règle actuelle ?",
    ["Ancienne : trithérapie probabiliste clarithromycine 7 jours"],
    ["Résistances", "HAS 2017"],
    "Évolution des règles",
    "Règles anciennes : trithérapie IPP-amoxicilline-clarithromycine probabiliste de 7 jours, traitement séquentiel, contrôle facultatif. Règles actuelles (HAS 2017, Maastricht VI 2022) : traitement guidé par la sensibilité à la clarithromycine (PCR sur biopsies) ou quadrithérapie bismuthée ou concomitante probabiliste, durée 10 à 14 jours, contrôle systématique de l’éradication. Maastricht VI recommande de privilégier le traitement guidé et une durée de 14 jours pour les trithérapies.",
    MAAS, saisie=tri("Ancienne règle", "Règle actuelle", a=["Trithérapie clarithromycine probabiliste 7 jours", "Traitement séquentiel", "Contrôle de l’éradication facultatif"], b=["Traitement guidé par la PCR", "Quadrithérapie bismuthée 10 jours", "Contrôle systématique par test respiratoire"])))
C(Carte("ugd-gastrite-def", "272-14", "maladies", "Définition de la gastrite", "single", 1,
    "Sur quel examen repose le diagnostic de gastrite ?",
    ["Histologie des biopsies gastriques"],
    ["Diagnostic histologique", "Inflammation"],
    "Définition",
    "La gastrite est une inflammation de la muqueuse gastrique, de définition histologique : son diagnostic repose sur les biopsies, non sur l’aspect endoscopique (une muqueuse d’aspect normal peut être inflammatoire et inversement). Une gastropathie désigne une atteinte de la muqueuse sans infiltrat inflammatoire marqué (AINS, reflux biliaire, hypertension portale).",
    CDU, saisie=unique("+Biopsies de la muqueuse", "Aspect endoscopique de la muqueuse", "Sérologie H. pylori", "Symptômes de dyspepsie")))
C(Carte("ugd-gastrite-types", "272-15", "maladies", "Principaux types de gastrite", "match", 2,
    "Associe chaque gastrite à sa caractéristique.",
    ["H. pylori : antrale ; auto-immune : fundique ; chimique : AINS ; granulomateuse : Crohn"],
    ["Antre ou fundus", "Biermer"],
    "Types",
    "Gastrite chronique à H. pylori : la plus fréquente, à prédominance antrale, peut évoluer vers l’atrophie, la métaplasie intestinale et le cancer (cascade de Correa). Gastrite auto-immune : atrophie fundique, anticorps anti-facteur intrinsèque et anti-cellules pariétales, carence en vitamine B12 (maladie de Biermer), risque de tumeurs neuroendocrines et de cancer. Gastropathie chimique : AINS, reflux biliaire, alcool. Gastrite granulomateuse : Crohn, sarcoïdose. Gastrite lymphocytaire : maladie cœliaque. Gastrite à éosinophiles : allergique.",
    CDU, saisie=appariement(("Gastrite à H. pylori", "Prédominance antrale"), ("Gastrite auto-immune", "Atrophie fundique et carence en B12"), ("Gastropathie chimique", "AINS ou reflux biliaire"), ("Gastrite granulomateuse", "Maladie de Crohn"), ("Gastrite lymphocytaire", "Maladie cœliaque"))))
C(Carte("ugd-gastrite-causes", "272-16", "etiologies", "Causes de gastrite", "multi", 2,
    "Quelles sont des causes de gastrite ou de gastropathie ?",
    ["H. pylori, auto-immunité, AINS, reflux biliaire, Crohn"],
    ["Infectieuse", "Médicamenteuse"],
    "Étiologies",
    "Causes : infection à H. pylori (de loin la première), auto-immunité (Biermer), AINS et aspirine, alcool, reflux biliaire (estomac opéré), maladie de Crohn, maladie cœliaque (lymphocytaire), infections opportunistes (CMV chez l’immunodéprimé), allergie (éosinophiles). Le stress n’est pas une cause de gastrite chronique, hors ulcérations de stress du patient de réanimation.",
    CDU, saisie=multiple("+Helicobacter pylori", "+Auto-immunité", "+AINS", "+Reflux biliaire", "+Maladie de Crohn", "Café")))
C(Carte("ugd-biopsies", "272-17", "methodologie", "Biopsies gastriques", "single", 2,
    "Protocole de biopsies pour une gastrite (Sydney) ?",
    ["Antre, angle et fundus"],
    ["5 biopsies", "Atrophie"],
    "Biopsies",
    "Le protocole de Sydney modifié prévoit 5 biopsies : 2 antrales, 1 de l’angle et 2 fundiques, adressées dans des flacons séparés. Il permet le diagnostic de H. pylori (avec culture ou PCR si possible), le typage de la gastrite, l’évaluation de l’atrophie et de la métaplasie intestinale (score OLGA/OLGIM). Une atrophie ou une métaplasie étendue impose une surveillance endoscopique (environ tous les 3 ans).",
    MAAS, saisie=unique("+Antre, angle et fundus", "Antre (2 biopsies)", "Fundus (2 biopsies)", "Bulbe duodénal")))
C(Carte("ugd-gastrite-ttt", "272-18", "prises-en-charge", "Traitement des gastrites", "match", 2,
    "Associe chaque gastrite à son traitement.",
    ["H. pylori : éradication ; auto-immune : vitamine B12 ; chimique : arrêt de l’AINS"],
    ["Traiter la cause", "B12"],
    "Traitement",
    "On traite la cause : éradication de H. pylori (avec contrôle), supplémentation en vitamine B12 par voie parentérale ou orale à forte dose et surveillance endoscopique dans la gastrite auto-immune, arrêt de l’AINS ou de l’alcool pour la gastropathie chimique, régime sans gluten pour la gastrite lymphocytaire de la maladie cœliaque. Les IPP ne traitent que les symptômes.",
    CDU, saisie=appariement(("Gastrite à H. pylori", "Éradication"), ("Gastrite auto-immune", "Vitamine B12"), ("Gastropathie aux AINS", "Arrêt de l’AINS"), ("Gastrite lymphocytaire cœliaque", "Régime sans gluten"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "ugd-endoscopie": "edn-272-05-v58",
    "ugd-complications": "edn-272-08-v58",
    "ugd-def": "lot-272-01",
    "ugd-hemorragie-meca": "lot-272-03",
    "ugd-douleur": "lot-272-04",
    "ugd-hp-tests": "lot-272-06",
    "ugd-gravite": "lot-272-07",
    "ugd-hematemese": "lot-272-09",
    "ugd-perforation": "lot-272-10",
    "ugd-contracture": "lot-272-11",
    "ugd-degenerescence": "lot-272-12",
    "ugd-eradication": "lot-272-13",
    "ugd-gastrite-def": "lot-272-14",
    "ugd-gastrite-types": "lot-272-15",
    "ugd-gastrite-causes": "lot-272-16",
    "ugd-biopsies": "lot-272-17",
    "ugd-gastrite-ttt": "lot-272-18"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("ugd-w-grav", "272-07", "signes", "Gravité d’une douleur ulcéreuse", "single", 6,
    "Douleur ulcéreuse : signe de gravité imposant une prise en charge urgente ?",
    ["Méléna"],
    ["Hémorragie", "Selles noires", "Choc"],
    "Signe hémorragique",
    "Gravité : hémorragie (hématémèse, méléna, choc), perforation (douleur brutale en coup de poignard, contracture), sténose (vomissements), douleur devenue permanente ; AEG (cancer).",
    CDU, saisie=unique("+Méléna", "Pyrosis", "Ballonnement", "Douleur calmée par l’alimentation")))
C(Carte("ugd-w-comp", "272-08", "complications", "Complications de l’ulcère", "single", 6,
    "Ulcère gastroduodénal : complication la plus fréquente ?",
    ["Hémorragie digestive"],
    ["Hématémèse", "AINS", "Anticoagulants"],
    "Complication",
    "Complications de l’ulcère : hémorragie (la plus fréquente), perforation, sténose pyloro-bulbaire, cancérisation (ulcère gastrique) ; favorisées par AINS, aspirine, anticoagulants, âge.",
    CDU, saisie=unique("+Hémorragie digestive", "Perforation", "Sténose pylorique", "Cancérisation")))
C(Carte("ugd-w-perf", "272-10", "prises-en-charge", "Ulcère perforé", "single", 6,
    "Ulcère perforé : mesure médicale immédiate ?",
    ["IPP IV et aspiration gastrique"],
    ["Sonde nasogastrique", "À jeun", "Antibiotiques"],
    "Traitement initial",
    "Ulcère perforé : à jeun, sonde nasogastrique en aspiration, IPP IV, antibiothérapie, antalgiques, réanimation ; suture chirurgicale (cœlioscopie) ; méthode de Taylor dans des cas sélectionnés.",
    CDU, saisie=unique("+IPP IV et aspiration gastrique", "Alimentation précoce", "AINS", "Endoscopie haute")))
C(Carte("ugd-w-contr", "272-11", "imagerie", "Contracture abdominale", "single", 6,
    "Contracture abdominale brutale : signe recherché au scanner ?",
    ["Pneumopéritoine"],
    ["Air libre", "Perforation", "Sous-diaphragmatique"],
    "Signe d’imagerie",
    "Contracture abdominale : scanner abdominopelvien en première intention (pneumopéritoine, épanchement, cause) ; l’ASP n’est plus recommandé ; endoscopie contre-indiquée si perforation suspectée.",
    CDU, saisie=unique("+Pneumopéritoine", "Aérobilie", "Niveaux hydroaériques", "Calcifications pancréatiques")))
C(Carte("ugd-w-gastr", "272-18", "medicaments", "Traitement de la gastrite", "single", 6,
    "Gastrite à Helicobacter pylori : traitement ?",
    ["Éradication de la bactérie"],
    ["Quadrithérapie", "Contrôle", "Test respiratoire"],
    "Traitement étiologique",
    "Gastrite : traitement de la cause : éradication de H. pylori (quadrithérapie bismuthée ou guidée par l’antibiogramme, 10-14 j, contrôle par test respiratoire), arrêt des AINS ; gastrite auto-immune : vitamine B12.",
    MAAS, saisie=unique("+Éradication de la bactérie", "IPP au long cours", "Antiacides à la demande", "Régime sans gluten")))
C(Carte("ugd-w-douleur", "272-04", "signes", "Douleur ulcéreuse", "single", 6,
    "Douleur ulcéreuse typique : rythme ?",
    ["Postprandiale tardive, calmée par l’alimentation"],
    ["Horaire", "Faim douloureuse", "Périodicité"],
    "Rythme",
    "Douleur ulcéreuse typique : épigastrique, à type de crampe ou de faim douloureuse, postprandiale tardive, calmée par l’alimentation ou les antiacides, évoluant par poussées ; souvent atypique.",
    CDU, saisie=unique("+Postprandiale tardive, calmée par l’alimentation", "Nocturne, calmée par le jeûne", "Déclenchée par l’effort", "Permanente, indépendante des repas et du sommeil")))
C(Carte("ugd-w-fogd", "272-05", "imagerie", "Endoscopie devant une douleur ulcéreuse", "single", 6,
    "Ulcère gastrique à l’endoscopie : geste systématique ?",
    ["Biopsies"],
    ["Cancer", "Bords", "Contrôle"],
    "Exclure un cancer",
    "Endoscopie haute : indiquée devant une douleur épigastrique avec signe d’alarme ou après 45-50 ans ; ulcère gastrique : biopsies multiples et contrôle endoscopique de cicatrisation (cancer). Ulcère duodénal : pas de biopsie de l’ulcère.",
    ESGE, saisie=unique("+Biopsies", "Ligature", "Sclérothérapie", "Pose de prothèse")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("ugd-j-co1", "272-08", "signes", "Sténose ulcéreuse", "single", 5,
    "Vomissements tardifs d’aliments de la veille, clapotage à jeun : complication ?",
    ["Sténose pyloro-bulbaire"],
    ["Obstacle", "Estomac", "Vidange"],
    "Complication",
    "Complications de l’ulcère : hémorragie (la plus fréquente : hématémèse, méléna), perforation (douleur brutale, contracture), sténose (vomissements tardifs, clapotage à jeun), cancérisation (ulcère gastrique).",
    CDU, saisie=unique("+Sténose pyloro-bulbaire", "Perforation", "Pancréatite aiguë", "Cholécystite")))
C(Carte("ugd-j-pf1", "272-10", "imagerie", "Pneumopéritoine", "single", 4,
    "Ulcère perforé suspecté : examen d’imagerie de choix ?",
    ["Scanner abdominal"],
    ["Pneumopéritoine", "Air", "Coupes"],
    "Imagerie",
    "L’ulcère perforé impose : scanner (pneumopéritoine), à jeun, aspiration gastrique, IPP IV à forte dose, antibiotiques, avis chirurgical (suture) ; méthode de Taylor (traitement médical) dans des cas sélectionnés.",
    CDU, saisie=unique("+Scanner abdominal", "Fibroscopie œsogastrique", "IRM pancréatique", "Échographie pelvienne")))
C(Carte("ugd-j-pf2", "272-10", "methodologie", "Fibroscopie et perforation", "single", 6,
    "Ulcère perforé : examen contre-indiqué en phase aiguë ?",
    ["Fibroscopie œsogastrique"],
    ["Insufflation", "Air", "Péritoine"],
    "Contre-indication",
    "La fibroscopie est contre-indiquée en cas de perforation suspectée (insufflation aggravant le pneumopéritoine) ; le scanner fait le diagnostic.",
    CDU, saisie=unique("+Fibroscopie œsogastrique", "Scanner abdominal", "Radiographie thoracique", "Lipasémie et CRP")))
C(Carte("ugd-j-gr1", "272-07", "signes", "Perforation : douleur", "single", 4,
    "Ulcéreux, douleur épigastrique brutale en coup de poignard : complication ?",
    ["Perforation"],
    ["Contracture", "Brutal", "Péritonite"],
    "Gravité",
    "Une douleur ulcéreuse rythmée par les repas est banale ; une douleur brutale en coup de poignard avec contracture évoque une perforation ; hématémèse ou méléna, une hémorragie ; vomissements, une sténose.",
    HAS, saisie=unique("+Perforation", "Sténose", "Cancérisation", "Pancréatite chronique")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("ugd-h-ctr1", "272-11", "imagerie", "Contracture : ASP", "truefalse", 5,
    "Contracture abdominale brutale : vrai ou faux ?",
    ["ASP abandonné en 1re intention"],
    ["Pneumopéritoine", "Perforation"],
    "Imagerie",
    "Scanner abdominopelvien en première intention (pneumopéritoine, épanchement, cause). L’abdomen sans préparation n’est plus recommandé en première intention ; l’endoscopie est contre-indiquée en cas de suspicion de perforation.",
    CDU, saisie=vrai_faux("V Le scanner montre le pneumopéritoine | Le scanner ne détecte pas un petit pneumopéritoine",
                          "V L’endoscopie est contre-indiquée si perforation suspectée | L’endoscopie confirme en urgence une perforation suspectée",
                          "F Un ASP normal élimine une perforation | Un ASP normal n’élimine pas une perforation")))
C(Carte("ugd-h-hem1", "272-09", "medicaments", "Hématémèse : érythromycine", "single", 5,
    "Hématémèse ulcéreuse : intérêt de l’érythromycine IV avant l’endoscopie ?",
    ["Vidanger l’estomac"],
    ["Prokinétique", "Caillots"],
    "Stratégie",
    "Réanimation, transfusion restrictive (seuil 7 g/dL sans coronaropathie : une transfusion libérale augmente la récidive), IPP IV, érythromycine IV 30 à 120 min avant l’endoscopie pour vidanger l’estomac, endoscopie dans les 24 h avec hémostase.",
    ESGE, saisie=unique("+Vidanger l’estomac", "Traiter Helicobacter pylori", "Prévenir l’infection d’ascite", "Réduire l’acidité gastrique")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("ugd-g-gas1", "272-18", "medicaments", "Gastrite chimique", "single", 5,
    "Gastrite sous AINS au long cours, arrêt impossible : prévention ?",
    ["Inhibiteur de la pompe à protons"],
    ["Acidité", "Protection"],
    "Traitement",
    "Traitement des gastrites : H. pylori : éradication avec contrôle ; auto-immune (Biermer) : vitamine B12 et surveillance endoscopique ; chimique (AINS, alcool) : arrêt du toxique ou IPP si poursuite indispensable.",
    CDU, saisie=unique("+Inhibiteur de la pompe à protons", "Antihistaminique H1", "Pansement gastrique", "Vitamine B12 injectable")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("ugd-d-dl1", "272-04", "signes", "Douleur ulcéreuse", "single", 4,
    "Douleur ulcéreuse typique : horaire ?",
    ["1 à 3 heures après le repas"],
    ["Faim", "Calmée"],
    "Rythme",
    "Douleur ulcéreuse : épigastrique, à type de crampe ou de faim douloureuse, survenant 1 à 3 heures après le repas, calmée par l’alimentation ou les antiacides, évoluant par poussées de quelques semaines ; beaucoup d’ulcères sont peu symptomatiques (AINS). Une douleur déclenchée par le décubitus et soulagée par la position assise oriente plutôt vers une péricardite.",
    CDU, saisie=unique("+1 à 3 heures après le repas", "Pendant le repas", "Au réveil à jeun", "Après 12 heures de jeûne")))
C(Carte("ugd-d-dl2", "272-04", "signes", "Ulcère peu douloureux", "single", 5,
    "Ulcère gastroduodénal sous AINS : présentation fréquente ?",
    ["Peu symptomatique"],
    ["Hémorragie", "Révélation"],
    "Forme",
    "Beaucoup d’ulcères, surtout sous AINS, sont peu symptomatiques et révélés par une complication (hémorragie, perforation).",
    CDU, saisie=unique("+Peu symptomatique", "Douleur atroce", "Fièvre élevée", "Vomissements fécaloïdes")))
C(Carte("ugd-d-dl3", "272-04", "signes", "Poussées ulcéreuses", "single", 5,
    "Maladie ulcéreuse : évolution de la douleur ?",
    ["Par poussées de quelques semaines"],
    ["Périodicité", "Accalmie"],
    "Chronologie",
    "La douleur évolue par poussées de quelques semaines séparées d’accalmies.",
    CDU, saisie=unique("+Par poussées de quelques semaines", "Continue, d’intensité croissante", "Brève de quelques secondes", "Nocturne pendant des années")))
C(Carte("ugd-d-endo1", "272-05", "imagerie", "Indication de la gastroscopie", "multi", 4,
    "Douleur épigastrique : signes d’alarme imposant une endoscopie ?",
    ["Âge > 45-50 ans, amaigrissement, anémie, dysphagie"],
    ["Cancer", "Saignement"],
    "Alarme",
    "Endoscopie haute indiquée devant une douleur évocatrice d’ulcère, ou une douleur épigastrique avec signe d’alarme (âge supérieur à 45-50 ans, amaigrissement, anémie, dysphagie, vomissements, hémorragie) ; le scanner n’a pas de place dans l’ulcère non compliqué, le transit baryté est abandonné ; ulcère gastrique : contrôle endoscopique de cicatrisation avec biopsies.",
    CDU, saisie=multiple("+Amaigrissement", "+Anémie", "+Dysphagie", "Pyrosis isolé chez un sujet de 25 ans", "Éructations")))
C(Carte("ugd-d-endo2", "272-05", "imagerie", "Contrôle d’un ulcère gastrique", "single", 5,
    "Ulcère gastrique traité : examen de contrôle ?",
    ["Endoscopie avec biopsies"],
    ["Cicatrisation", "Cancer"],
    "Suivi",
    "Un ulcère gastrique justifie un contrôle endoscopique de cicatrisation avec biopsies (cancer).",
    CDU, saisie=unique("+Endoscopie avec biopsies", "Transit baryté", "Scanner abdominal", "Contrôle clinique simple")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("ugd-b-hp1", "272-06", "biologie", "Test respiratoire à l’urée", "single", 4,
    "Contrôle d’éradication d’H. pylori : délai après antibiotiques ?",
    ["Au moins 4 semaines"],
    ["Test respiratoire", "Urée"],
    "Délai",
    "Contrôle d’éradication par test respiratoire à l’urée marquée au moins 4 semaines après la fin des antibiotiques et 2 semaines après l’arrêt des IPP (ou par biopsies si une endoscopie est de toute façon indiquée). Tests invasifs : biopsies (histologie, test rapide à l’uréase, culture ou PCR avec détection de la résistance à la clarithromycine). La sérologie n’est pas faussée par les IPP mais reste positive après éradication.",
    HAS, saisie=unique("+Au moins 4 semaines", "Le lendemain", "48 heures", "1 an")))
C(Carte("ugd-b-hp2", "272-06", "biologie", "Sérologie H. pylori", "single", 5,
    "Sérologie H. pylori : limite ?",
    ["Longtemps positive après guérison"],
    ["Cicatrice", "Contrôle"],
    "Limite",
    "La sérologie n’est pas faussée par les IPP mais reste positive après éradication : elle ne sert pas au contrôle.",
    MAAS, saisie=unique("+Longtemps positive après guérison", "Faussée par les IPP", "Exige une endoscopie", "Faussée par l’alimentation")))
C(Carte("ugd-b-hp3", "272-06", "biologie", "PCR sur biopsies", "single", 4,
    "Biopsies gastriques : intérêt de la PCR H. pylori ?",
    ["Résistance à la clarithromycine"],
    ["Antibiogramme", "Mutation"],
    "Intérêt",
    "La PCR sur biopsies détecte H. pylori et la résistance à la clarithromycine, ce qui guide une trithérapie ciblée.",
    HAS, saisie=unique("+Résistance à la clarithromycine", "Charge virale", "Dosage de la gastrine", "Score de Forrest")))
C(Carte("ugd-b-hp4", "272-06", "biologie", "Arrêt des IPP", "single", 5,
    "Test respiratoire : délai après arrêt des IPP ?",
    ["2 semaines"],
    ["Faux négatif", "Uréase"],
    "Délai",
    "Les IPP diminuent la charge bactérienne : arrêt 2 semaines avant le test respiratoire ou les biopsies (risque de faux négatif).",
    MAAS, saisie=unique("+2 semaines", "24 heures", "3 mois", "6 mois au minimum")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("ugd-n-gas1", "272-14", "maladies", "Gastrite ou gastropathie", "match", 5,
    "Gastrite, gastropathie, ulcère : associer terme et définition",
    ["Associer"],
    ["Histologie", "Biopsie"],
    "Définitions",
    "La gastrite est une inflammation de la muqueuse gastrique, définie sur l’histologie et non sur l’aspect endoscopique (une muqueuse d’aspect normal peut être inflammatoire). Une gastropathie désigne une atteinte de la muqueuse sans infiltrat inflammatoire marqué (AINS, reflux biliaire, hypertension portale).",
    CDU, saisie=appariement(("Gastrite", "Infiltrat inflammatoire"), ("Gastropathie", "Sans infiltrat marqué"), ("Ulcère", "Dépasse la musculaire muqueuse"))))
C(Carte("ugd-n-gas2", "272-14", "imagerie", "Diagnostic de gastrite", "single", 5,
    "Gastrite : diagnostic posé sur ?",
    ["Histologie"],
    ["Biopsies", "Endoscopie"],
    "Critère",
    "Le diagnostic de gastrite est histologique, sur biopsies ; une muqueuse d’aspect normal peut être inflammatoire.",
    CDU, saisie=unique("+Histologie", "Aspect endoscopique", "Douleur épigastrique", "Sérologie H. pylori")))
C(Carte("ugd-n-gas3", "272-14", "etiologies", "Causes de gastropathie", "multiple", 5,
    "Gastropathies : causes ?",
    ["AINS", "Reflux biliaire", "Hypertension portale"],
    ["Muqueuse", "Congestion"],
    "Causes",
    "Gastropathies (sans infiltrat inflammatoire marqué) : AINS, alcool, reflux biliaire, hypertension portale.",
    CDU, saisie=multiple("+AINS", "+Reflux biliaire", "+Hypertension portale", "Helicobacter pylori", "Maladie de Biermer")))
C(Carte("ugd-n-ulc1", "272-01", "maladies", "Ulcère ou érosion", "single", 5,
    "Ulcère : différence avec une érosion ?",
    ["Dépasse la musculaire muqueuse"],
    ["Paroi", "Profondeur"],
    "Définition",
    "L’ulcère gastrique ou duodénal est une perte de substance de la paroi qui atteint la musculeuse en dépassant la musculaire muqueuse, à la différence de l’érosion (limitée à la muqueuse) ; l’ulcère chronique cicatrise par une fibrose ; il siège surtout au bulbe duodénal et à la petite courbure gastrique.",
    CDU, saisie=unique("+Dépasse la musculaire muqueuse", "Limité à l’épithélium", "Saigne plus souvent", "D’origine médicamenteuse")))
C(Carte("ugd-n-ulc2", "272-01", "maladies", "Siège des ulcères", "multiple", 5,
    "Ulcères gastroduodénaux : sièges habituels ?",
    ["Bulbe duodénal", "Petite courbure gastrique"],
    ["Antre", "Angulus"],
    "Siège",
    "Siège : surtout au bulbe duodénal et à la petite courbure gastrique ; cicatrisation par fibrose pour l’ulcère chronique.",
    CDU, saisie=multiple("+Bulbe duodénal", "+Petite courbure gastrique", "Grande courbure", "Iléon terminal", "Fundus")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("ugd-o-bio1", "272-17", "methodologie", "Protocole de Sydney", "unique", 4,
    "Protocole de Sydney modifié : nombre de biopsies gastriques ?",
    ["5"],
    ["Antre", "Fundus"],
    "Sydney",
    "Protocole de Sydney modifié : 5 biopsies (2 antrales, 2 fundiques, 1 angulaire), adressées dans des flacons séparés ; recherche d’Helicobacter pylori, de gastrite atrophique et de métaplasie intestinale (score OLGA/OLGIM) ; une métaplasie étendue impose une surveillance endoscopique.",
    MAAS, saisie=unique("+5", "1", "2", "12")))
C(Carte("ugd-o-bio2", "272-17", "methodologie", "Biopsies gastriques", "truefalse", 4,
    "Biopsies gastriques : vrai ou faux ?",
    ["Évaluer"],
    ["OLGA", "Métaplasie"],
    "Biopsies",
    "Biopsies selon Sydney (2 antrales, 2 fundiques, 1 angulaire) dans des flacons séparés ; score OLGA/OLGIM pour stadifier l’atrophie et la métaplasie ; une métaplasie étendue impose une surveillance endoscopique ; ulcère gastrique : biopsies multiples des berges (cancer).",
    ESGE, saisie=vrai_faux("V Flacons séparés par site | Flacon unique mélangé", "V Métaplasie étendue surveillée | Métaplasie étendue sans suivi", "V Biopsies des berges d’un ulcère gastrique | Biopsies inutiles dans l’ulcère gastrique")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("ugd-i-gas1", "272-12", "prises-en-charge", "Ulcère gastrique : suivi", "multiple", 4,
    "Ulcère gastrique : suivi ?",
    ["Biopsies multiples des berges au diagnostic", "Endoscopie de contrôle à 6-8 semaines", "Nouvelles biopsies au contrôle", "Test respiratoire de contrôle d’éradication"],
    ["Cancer", "Cicatrisation"],
    "Ulcère gastrique",
    "Risque de cancer : biopsies multiples des berges au diagnostic puis endoscopie de contrôle avec nouvelles biopsies après 6 à 8 semaines de traitement, jusqu’à cicatrisation. L’éradication d’H. pylori se contrôle par test respiratoire (ou biopsies lors de l’endoscopie). Ulcère duodénal : pas de dégénérescence, pas d’endoscopie de contrôle systématique.",
    CDU, saisie=multiple("+Biopsies multiples des berges au diagnostic", "+Endoscopie de contrôle à 6-8 semaines", "+Nouvelles biopsies au contrôle", "+Test respiratoire de contrôle d’éradication", "Sérologie H. pylori de contrôle", "Arrêt du suivi sans contrôle")))
C(Carte("ugd-i-gas2", "272-12", "complications", "Ulcère et cancer : localisation", "match", 4,
    "Localisation d’ulcère et suivi : appariez.",
    ["Appariement"],
    ["Estomac", "Duodénum"],
    "Localisation",
    "Ulcère gastrique : risque de cancer (ulcère malin d’emblée), biopsies et endoscopie de contrôle jusqu’à cicatrisation. Ulcère duodénal : pas de risque de dégénérescence, pas d’endoscopie de contrôle sauf complication.",
    CDU, saisie=appariement(("Ulcère gastrique", "Endoscopie de contrôle avec biopsies"), ("Ulcère duodénal", "Pas de dégénérescence"), ("Contrôle d’éradication", "Test respiratoire"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("ugd-a-hem1", "272-03", "complications", "Ulcère hémorragique", "truefalse", 3,
    "Ulcère gastroduodénal compliqué : vrai ou faux ?",
    ["Évaluer"],
    ["Artère", "Perforation"],
    "Mécanisme",
    "L’hémorragie ulcéreuse résulte de l’érosion d’un vaisseau du fond de l’ulcère : celle d’un ulcère de la face postérieure du bulbe à l’artère gastroduodénale, celle d’un ulcère de la petite courbure à une branche de l’artère gastrique gauche. Les ulcères de la face antérieure se perforent plutôt qu’ils ne saignent.",
    CDU, saisie=vrai_faux("V Face postérieure du bulbe : artère gastroduodénale | Face postérieure du bulbe : artère splénique", "V Face antérieure : perforation | Face antérieure : hémorragie", "V Petite courbure : artère gastrique gauche | Petite courbure : artère mésentérique")))
C(Carte("ugd-a-hem2", "272-03", "etiologies", "Facteurs des ulcères compliqués", "multiple", 3,
    "Ulcère compliqué : facteurs favorisants ?",
    ["AINS", "Corticoïdes associés aux AINS", "Anticoagulants"],
    ["Hémorragie", "Récidive"],
    "Facteurs",
    "Facteurs : AINS et aspirine, corticoïdes associés aux AINS, anticoagulants, ISRS, âge, antécédent ulcéreux, H. pylori (principal facteur de récidive, éradication indispensable). Le tabac retarde la cicatrisation ; les épices ne sont pas des facteurs démontrés.",
    CDU, saisie=multiple("+AINS", "+Corticoïdes associés aux AINS", "+Anticoagulants", "Alimentation épicée", "Consommation de lait")))
C(Carte("ugd-a-hem3", "272-03", "germes", "Récidive ulcéreuse", "unique", 2,
    "Ulcère duodénal : principal facteur de récidive ?",
    ["Helicobacter pylori non éradiqué"],
    ["Éradication", "Contrôle"],
    "Récidive",
    "H. pylori non éradiqué est le principal facteur de récidive ulcéreuse ; l’éradication est contrôlée par test respiratoire à l’urée marquée.",
    CDU, saisie=unique("+Helicobacter pylori non éradiqué", "Alimentation épicée", "Stress quotidien", "Café")))
C(Carte("ugd-a-gas1", "272-16", "etiologies", "Causes des gastrites", "multiple", 3,
    "Gastrite : causes ?",
    ["Helicobacter pylori", "AINS et aspirine", "Auto-immunité"],
    ["Biopsies", "Estomac"],
    "Étiologies",
    "Causes : H. pylori (de loin la première), AINS et aspirine, auto-immunité (Biermer), reflux biliaire sur estomac opéré, alcool, infections opportunistes chez l’immunodéprimé (CMV), maladie de Crohn. Le stress n’est pas une cause de gastrite chronique, hors ulcérations de stress du patient de réanimation.",
    CDU, saisie=multiple("+Helicobacter pylori", "+AINS et aspirine", "+Auto-immunité", "Stress psychologique quotidien", "Épices")))
C(Carte("ugd-a-gas2", "272-16", "etiologies", "Gastrite et stress", "truefalse", 3,
    "Gastrites : vrai ou faux ?",
    ["Évaluer"],
    ["Réanimation", "Opéré"],
    "Étiologies",
    "H. pylori est de loin la première cause. Le stress n’est pas une cause de gastrite chronique, hors ulcérations de stress du patient de réanimation. L’estomac opéré expose à une gastrite par reflux biliaire.",
    CDU, saisie=vrai_faux("V Stress : pas une cause de gastrite chronique | Stress : 1re cause de gastrite chronique", "V Ulcérations de stress en réanimation | Ulcérations de stress inconnues", "V Reflux biliaire sur estomac opéré | Reflux biliaire sans lien avec la chirurgie")))
C(Carte("ugd-a-gas3", "272-15", "maladies", "Types de gastrite", "match", 3,
    "Gastrite et caractéristique : appariez.",
    ["Appariement"],
    ["Atrophie", "Biermer"],
    "Types",
    "Gastrite à H. pylori : la plus fréquente, antrale puis pangastrite, évoluant vers l’atrophie et la métaplasie intestinale (cascade de Correa, cancer). Gastrite auto-immune (Biermer) : fundique, anticorps anti-facteur intrinsèque et anti-cellules pariétales, carence en B12, risque de tumeurs neuroendocrines.",
    CDU, saisie=appariement(("Gastrite à H. pylori", "Cascade de Correa"), ("Gastrite auto-immune", "Anti-facteur intrinsèque"), ("Gastrite fundique atrophique", "Tumeurs neuroendocrines"))))
C(Carte("ugd-a-gas4", "272-15", "complications", "Cascade de Correa", "order", 3,
    "De la gastrite au cancer : dans quel ordre les étapes de Correa ?",
    ["Gastrite chronique", "Atrophie", "Métaplasie intestinale", "Dysplasie", "Adénocarcinome"],
    ["Helicobacter", "Cancer"],
    "Carcinogenèse",
    "Gastrite chronique (H. pylori), atrophie, métaplasie intestinale, dysplasie puis adénocarcinome gastrique.",
    CDU, saisie=ordre("Gastrite chronique", "Atrophie", "Métaplasie intestinale", "Dysplasie", "Adénocarcinome")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("ugd-p-gra1", "272-07", "prises-en-charge", "Douleur ulcéreuse : gravité", "multiple", 3,
    "Douleur ulcéreuse : signes de gravité imposant l’urgence ?",
    ["Douleur devenue permanente", "Hématémèse", "Anémie mal tolérée", "Marbrures"],
    ["Estomac", "Urgence"],
    "Gravité",
    "Une douleur ulcéreuse rythmée par les repas est banale et relève d’une endoscopie programmée ; urgence si douleur devenue permanente ou brutale (perforation), hémorragie (hématémèse, méléna), anémie mal tolérée, signes de choc (marbrures, tachycardie), vomissements (sténose).",
    CDU, saisie=multiple("+Douleur devenue permanente", "+Hématémèse", "+Anémie mal tolérée", "+Marbrures", "Douleur rythmée par les repas", "Pyrosis postprandial")))
C(Carte("ugd-p-gra2", "272-07", "prises-en-charge", "Douleur ulcéreuse banale", "unique", 3,
    "Douleur épigastrique rythmée par les repas sans signe de gravité : conduite ?",
    ["Endoscopie programmée"],
    ["Estomac", "Endoscopie"],
    "Démarche",
    "Une douleur ulcéreuse typique, rythmée par les repas, sans signe de gravité relève d’une endoscopie programmée (avec biopsies et recherche d’Helicobacter pylori).",
    ESGE, saisie=unique("+Endoscopie programmée", "Endoscopie en urgence la nuit", "Scanner abdominal injecté", "Chirurgie exploratrice")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("ugd-n2-perf1", "272-10", "prises-en-charge", "Ulcère perforé", "multiple", 3,
    "Ulcère perforé : mesures adaptées ?",
    ["Aspiration gastrique", "IPP IV forte dose", "Suture cœlioscopique", "Antibiothérapie"],
    ["Pneumopéritoine", "Chirurgie"],
    "Perforation",
    "Ulcère perforé : à jeun, aspiration gastrique, IPP IV à forte dose, antibiothérapie, suture de la perforation par cœlioscopie ; méthode de Taylor (traitement médical) dans des cas sélectionnés. L’endoscopie est contre-indiquée (l’insufflation aggrave le pneumopéritoine). Recherche et éradication d’H. pylori.",
    CDU, saisie=multiple("+Aspiration gastrique", "+IPP IV forte dose", "+Suture cœlioscopique", "+Antibiothérapie", "Fibroscopie gastrique d’emblée", "Lavement baryté")))
C(Carte("ugd-n2-cpl1", "272-08", "complications", "Complications de l’ulcère", "match", 3,
    "Complication de l’ulcère et signe : appariez.",
    ["Appariement"],
    ["Estomac", "Complication"],
    "Complications",
    "Hémorragie (la plus fréquente) : hématémèse, méléna. Perforation : douleur brutale en coup de poignard, contracture, pneumopéritoine. Sténose pyloro-bulbaire : vomissements alimentaires tardifs, clapotage à jeun. Complications favorisées par AINS et aspirine.",
    CDU, saisie=appariement(("Hémorragie", "Méléna"), ("Perforation", "Contracture abdominale"), ("Sténose pylorique", "Clapotage à jeun"))))

# --- couverture 2026-12 (vague 26) ---

# --- couverture 2026-12 (vague 27) ---
C(Carte("ugd-s2-hem1", "272-09", "prises-en-charge", "Hématémèse : stratégie", "truefalse", 3,
    "Hémorragie digestive haute : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sang", "Endoscopie"],
    "Stratégie",
    "Hématémèse : évaluer la gravité (score de Glasgow-Blatchford), deux voies veineuses, transfusion restrictive (cible Hb 7 g/dL, 8 si coronaropathie, ≥ 10 g/dL en cas de maladie cardiovasculaire instable selon certains), car une transfusion libérale augmente la récidive hémorragique ; IPP IV, arrêt des AINS, endoscopie dans les 24 h puis hémostase endoscopique ; embolisation artérielle ou chirurgie si échec.",
    ESGE, saisie=vrai_faux("V Transfusion restrictive | Transfusion libérale", "V Endoscopie dans les 24 h | Endoscopie à 1 semaine", "V Embolisation si échec | Embolisation en premier")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("ugd-z2-end1", "272-07", "prises-en-charge", "Douleur ulcéreuse simple", "unique", 2,
    "Douleur ulcéreuse typique sans gravité : examen ?",
    ["Endoscopie programmée avec biopsies"],
    ["Estomac", "Ulcère"],
    "Conduite",
    "Une douleur ulcéreuse rythmée par les repas est banale : endoscopie programmée avec biopsies et recherche d’Helicobacter pylori. Signes de gravité imposant l’urgence : hématémèse, méléna, douleur brutale (perforation), douleur devenue permanente, vomissements (sténose).",
    CDU, saisie=unique("+Endoscopie programmée avec biopsies", "Scanner abdominal en urgence avec injection", "Laparotomie exploratrice", "Transit baryté")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("ugd-a3-ains1", "272-08", "etiologies", "Ulcère compliqué : rôle des AINS", "unique", 2,
    "Ulcère compliqué : facteur favorisant médicamenteux principal ?",
    ["AINS"],
    ["Ulcère", "Estomac"],
    "Facteur",
    "Complications : hémorragie (la plus fréquente, méléna ou hématémèse), perforation (douleur brutale en coup de poignard, contracture, pneumopéritoine), sténose (vomissements tardifs), cancérisation (gastrique) ; complications favorisées par AINS, aspirine et anticoagulants.",
    CDU, saisie=unique("+AINS", "Inhibiteurs de la pompe à protons", "Paracétamol", "Lévothyroxine")))
C(Carte("ugd-a3-sca1", "272-11", "imagerie", "Contracture : scanner", "unique", 2,
    "Contracture abdominale : avantage du scanner sur l’ASP ?",
    ["Plus sensible et étiologique"],
    ["Abdomen", "Douleur"],
    "Avantage",
    "Contracture abdominale brutale : scanner abdominopelvien en première intention, plus sensible que l’ASP debout pour le pneumopéritoine et un éventuel épanchement, et élimine les diagnostics différentiels. L’abdomen sans préparation n’est plus recommandé en première intention.",
    CDU, saisie=unique("+Plus sensible et étiologique", "Moins irradiant que l’ASP", "Disponible sans injection seulement", "Réalisable au lit du patient")))
C(Carte("ugd-a3-tay1", "272-10", "prises-en-charge", "Ulcère perforé : méthode de Taylor", "unique", 3,
    "Ulcère perforé : traitement médical seul dans des cas sélectionnés ?",
    ["Méthode de Taylor"],
    ["Perforation", "Péritoine"],
    "Méthode",
    "L’ulcère perforé impose : à jeun, voie veineuse, aspiration gastrique, IPP IV, antibiothérapie, chirurgie (suture avec toilette péritonéale) ; méthode de Taylor (traitement médical avec aspiration) dans des cas sélectionnés. L’endoscopie est contre-indiquée en phase aiguë : l’insufflation aggrave le pneumopéritoine.",
    CDU, saisie=unique("+Méthode de Taylor", "Méthode de Seldinger", "Manœuvre de Pringle", "Méthode de Kocher")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("ugd-b3-b12", "272-18", "medicaments", "Gastrite auto-immune : B12", "unique", 2,
    "Gastrite auto-immune avec carence en B12 : traitement ?",
    ["Vitamine B12 à vie"],
    ["Estomac", "Carence"],
    "Biermer",
    "Gastrite : on traite la cause ; H. pylori : éradication (quadrithérapie bismuthée), contrôle par test respiratoire ; auto-immune (Biermer) : supplémentation en vitamine B12 par voie parentérale ou orale à forte dose, surveillance endoscopique ; gastrite aux AINS : arrêt ou IPP. Les IPP ne traitent que les symptômes.",
    HAS, saisie=unique("+Vitamine B12 à vie", "IPP au long cours", "Éradication de H. pylori", "Fer intraveineux")))
C(Carte("ugd-b3-ctl1", "272-18", "prises-en-charge", "Contrôle de l’éradication", "unique", 2,
    "Contrôle de l’éradication de H. pylori après gastrite : méthode ?",
    ["Test respiratoire à l’urée"],
    ["Helicobacter", "Contrôle"],
    "Contrôle",
    "Éradication de H. pylori : quadrithérapie bismuthée 10 jours ; contrôle par test respiratoire à l’urée marquée au moins 4 semaines après l’antibiothérapie et 2 semaines après l’arrêt des IPP.",
    MAAS, saisie=unique("+Test respiratoire à l’urée", "Test sérologique", "Coproculture standard", "Dosage de la gastrinémie à jeun")))
C(Carte("ugd-b3-dou1", "272-04", "signes", "Ulcère : diagnostic différentiel", "unique", 3,
    "Douleur épigastrique déclenchée par le décubitus, soulagée assis : orientation ?",
    ["Péricardite"],
    ["Épigastre", "Douleur"],
    "Position",
    "Douleur ulcéreuse typique : crampe ou faim douloureuse épigastrique, sans irradiation, postprandiale tardive, calmée par l’alimentation ou les antiacides, évoluant par poussées ; ulcères sous AINS souvent révélés par une complication. Une douleur déclenchée par le décubitus et soulagée par la position assise oriente plutôt vers une péricardite.",
    CDU, saisie=unique("+Péricardite", "Ulcère duodénal", "Pancréatite chronique", "Colique hépatique")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("ugd-d3-gas1", "272-14", "maladies", "Gastrite vs gastropathie", "truefalse", 2,
    "Gastrite : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Estomac", "Histologie"],
    "Gastrite",
    "Gastrite : inflammation de la muqueuse gastrique définie histologiquement (biopsies gastriques, classification de Sydney) ; causes : Helicobacter pylori (principale), auto-immune (Biermer, fundique) ; gastropathie : lésions sans inflammation significative (AINS, alcool, hypertension portale) ; l’aspect endoscopique est mal corrélé à l’histologie.",
    CDU, saisie=vrai_faux("V Diagnostic histologique | Diagnostic endoscopique", "V Helicobacter pylori cause principale | AINS cause principale", "F Aspect endoscopique suffisant | Aspect endoscopique mal corrélé")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("ugd-e3-hp1", "272-06", "biologie", "H. pylori : faux négatifs", "multiple", 2,
    "Test respiratoire à l’urée : causes de faux négatif ?",
    ["IPP non arrêtés", "Antibiothérapie récente", "Bismuth récent"],
    ["Estomac", "Bactérie"],
    "Faux négatifs",
    "Recherche de H. pylori : tests invasifs (biopsies gastriques : histologie, culture avec antibiogramme, PCR avec résistance à la clarithromycine) ; non invasifs (test respiratoire à l’urée 13C, antigène fécal, sérologie : reste positive après éradication) ; faux négatifs : IPP (arrêt 2 semaines), antibiotiques (arrêt 4 semaines), bismuth.",
    MAAS, saisie=multiple("+IPP non arrêtés", "+Antibiothérapie récente", "+Bismuth récent", "Repas copieux la veille", "Jeûne de 6 heures")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("ugd-f3-perf1", "272-11", "imagerie", "Pneumopéritoine : radiographie", "unique", 2,
    "Pneumopéritoine sur radiographie debout : signe ?",
    ["Croissant gazeux sous-diaphragmatique"],
    ["Abdomen", "Air"],
    "Signe",
    "Contracture abdominale brutale : scanner abdominopelvien en première intention (pneumopéritoine, épanchement, cause), l’ASP est abandonné ; sur une radiographie debout : croissant gazeux sous-diaphragmatique ; contracture généralisée : péritonite (ulcère perforé, perforation diverticulaire).",
    CDU, saisie=unique("+Croissant gazeux sous-diaphragmatique", "Niveaux hydroaériques du grêle", "Grisaille diffuse", "Calcifications pancréatiques et aérobilie diffuse")))
C(Carte("ugd-f3-hdh1", "272-08", "scores", "Hémorragie ulcéreuse : score", "unique", 3,
    "Hémorragie digestive haute : score de risque avant endoscopie ?",
    ["Glasgow-Blatchford"],
    ["Estomac", "Saignement"],
    "Score",
    "Complications de l’ulcère : hémorragie (la plus fréquente : hématémèse, méléna), perforation (douleur en coup de poignard, contracture), sténose pyloro-duodénale (vomissements tardifs, clapotage à jeun), cancérisation (ulcère gastrique : biopsies) ; hémorragie : score de Glasgow-Blatchford avant endoscopie (sortie si 0-1), Rockall après ; classification de Forrest à l’endoscopie.",
    ESGE, saisie=unique("+Glasgow-Blatchford", "Child-Pugh modifié de Turcotte", "Ranson", "Forrest")))
C(Carte("ugd-f3-dou1", "272-07", "signes", "Ulcère : douleur typique", "multiple", 1,
    "Douleur ulcéreuse typique : caractéristiques ?",
    ["Épigastrique", "Calmée par l’alimentation", "Évolution par poussées"],
    ["Estomac", "Douleur"],
    "Douleur",
    "Douleur ulcéreuse typique : épigastrique, à type de crampe ou faim douloureuse, postprandiale tardive (1 à 3 h après le repas), calmée par l’alimentation ou les antiacides, rythmée par les repas, évoluant par poussées ; gravité : douleur permanente ou brutale (perforation), hématémèse, méléna, vomissements (sténose), AEG ; endoscopie avec biopsies.",
    CDU, saisie=multiple("+Épigastrique", "+Calmée par l’alimentation", "+Évolution par poussées", "Aggravée par le jeûne nocturne", "Irradiation au bras gauche")))
C(Carte("ugd-f3-perf2", "272-10", "prises-en-charge", "Ulcère perforé : chirurgie", "unique", 2,
    "Ulcère perforé : traitement chirurgical habituel ?",
    ["Suture cœlioscopique et toilette"],
    ["Estomac", "Chirurgie"],
    "Chirurgie",
    "Ulcère perforé : à jeun, aspiration gastrique, IPP IV, antibiothérapie, réanimation ; scanner (pneumopéritoine) ; endoscopie contre-indiquée en phase aiguë ; traitement chirurgical habituel par cœlioscopie : suture de la perforation (± épiplooplastie) et toilette péritonéale ; traitement médical seul (méthode de Taylor) dans des cas sélectionnés ; éradication de H. pylori ensuite.",
    CDU, saisie=unique("+Suture cœlioscopique et toilette", "Gastrectomie totale d’emblée", "Vagotomie tronculaire isolée", "Gastrostomie d’alimentation percutanée endoscopique")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("ugd-g3-hp1", "272-18", "medicaments", "H. pylori : éradication", "unique", 3,
    "Éradication de H. pylori sans antibiogramme : schéma de première intention ?",
    ["Quadrithérapie bismuthée 10 jours"],
    ["Estomac", "Infection"],
    "Schéma",
    "Éradication d’Helicobacter pylori : guidée par l’antibiogramme si disponible (trithérapie IPP + amoxicilline + clarithromycine ou lévofloxacine) ; sans antibiogramme : quadrithérapie bismuthée 10 jours (IPP + bismuth + métronidazole + tétracycline) ou concomitante ; contrôle par test respiratoire à l’urée ≥ 4 semaines après l’antibiotique et 2 semaines après l’IPP.",
    MAAS, saisie=unique("+Quadrithérapie bismuthée 10 jours", "IPP 8 semaines", "Amoxicilline pendant 7 jours", "Clarithromycine et IPP pendant 14 jours")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("ugd-h3-dlr1", "272-04", "signes", "Douleur ulcéreuse : caractéristiques", "truefalse", 2,
    "Douleur de l’ulcère gastroduodénal : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Estomac", "Douleur"],
    "Douleur",
    "Douleur ulcéreuse : faim douloureuse épigastrique, sans irradiation, post-prandiale tardive, calmée par l’alimentation ou les antiacides, évoluant par poussées ; elle est inconstante (ulcères sous AINS souvent révélés par une complication) ; une douleur déclenchée par le décubitus soulagée par la position assise oriente plutôt vers une péricardite.",
    CDU, saisie=vrai_faux("V Faim douloureuse épigastrique | Douleur brûlante rétrosternale à l’effort", "V Calmée par les antiacides | Aggravée par les antiacides", "F Habituellement intense sous AINS | Inconstante, surtout sous AINS")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("ugd-m3-cpl1", "272-08", "complications", "Ulcère : complications", "match", 2,
    "Associer chaque complication de l’ulcère à son élément clé",
    ["Appariement"],
    ["Estomac", "Ulcère"],
    "Complications",
    "Complications de l’ulcère : hémorragie, la plus fréquente (hématémèse, méléna ; score de Glasgow-Blatchford avant endoscopie, sortie si 0-1 ; classification de Forrest à l’endoscopie, Rockall après) ; perforation : douleur brutale en coup de poignard, pneumopéritoine ; sténose pyloro-bulbaire : vomissements tardifs d’aliments non digérés ; cancérisation pour l’ulcère gastrique (biopsies).",
    CDU, saisie=appariement(("Hémorragie", "Complication la plus fréquente"), ("Perforation", "Douleur en coup de poignard"), ("Sténose pyloro-bulbaire", "Vomissements alimentaires tardifs"), ("Endoscopie d’un ulcère hémorragique", "Classification de Forrest"))))
C(Carte("ugd-m3-cont1", "272-11", "imagerie", "Contracture abdominale : imagerie", "single", 2,
    "Contracture abdominale brutale : examen d’imagerie de première intention ?",
    ["Scanner abdomino-pelvien"],
    ["Ventre", "Imagerie"],
    "Première intention",
    "Contracture abdominale brutale (péritonite par perforation) : scanner abdomino-pelvien en première intention, plus sensible que l’ASP debout pour le pneumopéritoine, qui recherche un éventuel épanchement, précise la cause et élimine les diagnostics différentiels ; l’abdomen sans préparation n’est plus recommandé en première intention ; contracture généralisée : avis chirurgical.",
    CDU, saisie=unique("+Scanner abdomino-pelvien", "Abdomen sans préparation debout", "Échographie abdominale", "Radiographie thoracique de face debout")))
C(Carte("ugd-m3-gas1", "272-18", "medicaments", "Gastrite : traitement", "truefalse", 2,
    "Traitement des gastrites : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Estomac", "Helicobacter"],
    "Gastrite",
    "Gastrite à Helicobacter pylori : éradication guidée par l’antibiogramme si disponible (trithérapie IPP + amoxicilline + clarithromycine si souche sensible) ou quadrithérapie bismuthée probabiliste (IPP + bismuth + métronidazole + tétracycline) 10 jours ; contrôle par test respiratoire à l’urée marquée au moins 4 semaines après l’antibiothérapie et 2 semaines après l’arrêt des IPP ; gastrite atrophique auto-immune (Biermer) : supplémentation en vitamine B12 par voie parentérale ou orale à forte dose ; régime sans gluten pour la gastrite lymphocytaire de la maladie cœliaque.",
    MAAS, saisie=vrai_faux("V Contrôle 4 semaines après l’antibiothérapie | Contrôle le lendemain de l’antibiothérapie", "V Arrêt des IPP 2 semaines avant le test | Poursuite des IPP pendant le test", "F Biermer : vitamine B12 inutile | Biermer : vitamine B12 au long cours")))
C(Carte("ugd-m3-dul1", "272-07", "signes", "Douleur ulcéreuse : gravité", "truefalse", 2,
    "Douleur ulcéreuse et gravité : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Estomac", "Douleur"],
    "Gravité",
    "Une douleur ulcéreuse rythmée par les repas est banale : épigastrique, à type de crampe ou de faim douloureuse, postprandiale tardive (1 à 3 h après le repas), calmée par l’alimentation ; signes de gravité imposant l’urgence : douleur devenue permanente, douleur brutale en coup de poignard avec contracture (perforation), hémorragie (hématémèse, méléna), vomissements (sténose) ; endoscopie et recherche d’Helicobacter pylori.",
    CDU, saisie=vrai_faux("V Postprandiale tardive 1 à 3 h | Immédiate pendant le repas", "V Douleur devenue permanente : urgence | Douleur devenue permanente : banale", "F Calmée par le jeûne | Calmée par l’alimentation")))
C(Carte("ugd-m3-perf1", "272-10", "prises-en-charge", "Ulcère perforé : prise en charge", "truefalse", 2,
    "Ulcère perforé : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Estomac", "Perforation"],
    "Perforation",
    "La fibroscopie est contre-indiquée en cas de perforation suspectée (l’insufflation aggrave le pneumopéritoine) ; l’ulcère perforé impose : à jeun, voie veineuse, sonde nasogastrique en aspiration, IPP IV, antibiothérapie, traitement chirurgical habituel par cœlioscopie (suture et toilette) ; le traitement médical seul (méthode de Taylor) se discute seulement chez un patient vu tôt, à jeun, sans signes de gravité ; éradication d’Helicobacter pylori ensuite.",
    CDU, saisie=vrai_faux("V Fibroscopie contre-indiquée | Fibroscopie en urgence", "V Cœlioscopie : suture et toilette | Gastrectomie totale", "F Méthode de Taylor chez le patient vu tard | Méthode de Taylor chez le patient vu tôt")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("ugd-o3-cpl1", "272-08", "complications", "Ulcère : complications", "match", 2,
    "Associer chaque complication d’ulcère gastroduodénal à son élément clé",
    ["Appariement"],
    ["Estomac", "Ulcère"],
    "Complications",
    "Complications de l’ulcère : hémorragie digestive (score de Glasgow-Blatchford avant endoscopie : sortie si 0-1 ; Rockall après ; endoscopie dans les 24 h, IPP IV), perforation (douleur brutale en coup de poignard, contracture, pneumopéritoine au scanner), sténose pyloro-bulbaire (vomissements, clapotage), cancérisation pour l’ulcère gastrique ; facteurs : AINS, aspirine, anticoagulants, Helicobacter pylori.",
    ESGE, saisie=appariement(("Douleur en coup de poignard, contracture", "Perforation"), ("Score avant endoscopie", "Glasgow-Blatchford"), ("Vomissements tardifs, clapotage", "Sténose pyloro-bulbaire"), ("Ulcère gastrique", "Biopsies des berges"))))
C(Carte("ugd-ov2-ctr1", "272-11", "imagerie", "Ventre de bois : imagerie", "unique", 2,
    "Douleur épigastrique en coup de poignard, ventre de bois : examen à demander ?",
    ["Scanner abdomino-pelvien"],
    ["Péritoine", "Gaz"],
    "Imagerie",
    "Contracture abdominale (« ventre de bois ») après une douleur brutale : péritonite par perforation d’ulcère jusqu’à preuve du contraire ; scanner abdomino-pelvien en première intention (pneumopéritoine, épanchement, cause) ; la fibroscopie est contre-indiquée si une perforation est suspectée ; l’ASP n’est plus recommandé.",
    CDU, saisie=unique("+Scanner abdomino-pelvien", "ASP debout", "Fibroscopie gastrique", "Échographie abdominale")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("ugd-q3-asp1", "272-11", "imagerie", "Contracture abdominale : ASP et scanner", "truefalse", 2,
    "Contracture abdominale : place de l’ASP et apport du scanner, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Abdomen", "Imagerie"],
    "Imagerie",
    "Contracture abdominale (péritonite, perforation d’ulcère) : le scanner abdomino-pelvien est l’examen de première intention, il recherche un pneumopéritoine et un éventuel épanchement, et élimine les diagnostics différentiels ; l’abdomen sans préparation n’est plus recommandé en première intention.",
    HAS, saisie=vrai_faux("V ASP plus recommandé en 1re intention | ASP examen de 1re intention", "V Scanner élimine des diagnostics différentiels | Scanner sans intérêt diagnostique", "V Scanner recherche un épanchement | Épanchement invisible au scanner")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("ugd-s3-chir1", "272-11", "prises-en-charge", "Contracture abdominale : avis", "unique", 2,
    "Contracture abdominale généralisée : avis spécialisé à demander sans attendre ?",
    ["Chirurgien viscéral"],
    ["Abdomen", "Urgence"],
    "Avis",
    "Contracture abdominale : signe de péritonite ; le scanner abdomino-pelvien injecté est l’examen de première intention, il confirme le pneumopéritoine et précise la cause ; l’abdomen sans préparation n’est plus recommandé en première intention ; contracture généralisée : avis chirurgical urgent.",
    CDU, saisie=unique("+Chirurgien viscéral", "Gastro-entérologue", "Infectiologue", "Médecin nutritionniste")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("ugd-u3-hp1", "272-02", "sante-publique", "Ulcère : causes actuelles", "multiple", 2,
    "Ulcère gastroduodénal : deux principales causes ?",
    ["Helicobacter pylori", "AINS et aspirine"],
    ["Estomac", "Cause"],
    "Causes",
    "Épidémiologie de l’ulcère : incidence en baisse avec le recul d’Helicobacter pylori ; les deux causes principales sont H. pylori et les AINS/aspirine (part croissante) ; ulcère duodénal plus fréquent que gastrique ; complications : hémorragie, perforation, sténose.",
    CDU, saisie=multiple("+Helicobacter pylori", "+AINS et aspirine", "Stress psychologique", "Alimentation épicée")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("ugd-ov1-ug", "272-12", "maladies", "Ulcère à biopsier et contrôler", "unique", 3,
    "Localisation d’ulcère imposant biopsies des berges et contrôle endoscopique ?",
    ["Ulcère gastrique"],
    ["Dégénérescence", "Adénocarcinome"],
    "Contrôle à 6 semaines",
    "Ulcère gastrique : biopsies multiples des berges et du fond (cancer ulcériforme) et contrôle endoscopique avec nouvelles biopsies après le traitement, jusqu’à cicatrisation ; l’ulcère duodénal ne dégénère pas : ni biopsie de l’ulcère ni contrôle endoscopique s’il est non compliqué, mais biopsies gastriques à la recherche d’H. pylori.",
    CDU, saisie=unique("+Ulcère gastrique", "Ulcère duodénal", "Œsophagite peptique", "Gastrite à H. pylori")))
C(Carte("ugd-ov1-ud", "272-12", "maladies", "Ulcère sans contrôle endoscopique", "unique", 3,
    "Ulcère sans risque de cancer, sans endoscopie de contrôle s’il est non compliqué ?",
    ["Ulcère duodénal"],
    ["Bulbe", "Helicobacter pylori"],
    "Pas de biopsie",
    "L’ulcère duodénal (bulbaire) n’expose pas au cancer : pas de biopsie de l’ulcère ni d’endoscopie de contrôle s’il est non compliqué (contrôle de l’éradication d’H. pylori par test respiratoire) ; l’ulcère gastrique, quelle que soit sa localisation (antre, petite courbure), impose biopsies et contrôle endoscopique.",
    CDU, saisie=unique("+Ulcère duodénal", "Ulcère gastrique", "Ulcère de l’antre", "Ulcère de la petite courbure")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-272-01", "272-13", "medicaments", "Ulcère", "unique", 5,
    "Ulcère duodénal à H. pylori non compliqué : faut-il refaire une endoscopie ?",
    ["Non, contrôle respiratoire suffit"],
    ["Test à l’urée marquée", "Éradication"],
    "Principe",
    "Ulcère duodénal : test respiratoire à 4 semaines ; ulcère gastrique : endoscopie et biopsies.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+Non, contrôle respiratoire suffit", "Non, aucun contrôle nécessaire", "Oui, à un mois", "Oui, chaque année")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-272-02", "272-09", "scores", "Hémorragie digestive", "unique", 6,
    "Hématémèse : quel score permet un retour à domicile sans endoscopie urgente ?",
    ["Glasgow-Blatchford"],
    ["Score de 0 à 1", "Critères cliniques et biologiques"],
    "Évaluation",
    "Urée, hémoglobine, PAS, pouls, méléna, syncope.",
    ("ESGE 2021 · Endoscopic diagnosis and management of nonvariceal upper gastrointestinal hemorrhage", "https://doi.org/10.1055/a-1369-5274"), saisie=unique("+Glasgow-Blatchford", "Rockall complet", "MELD", "Forrest")))
C(Carte("v70-272-03", "272-09", "scores", "Hémorragie digestive", "unique", 6,
    "Ulcère avec saignement en jet : quel stade de Forrest ?",
    ["Ia"],
    ["Hémostase endoscopique", "Haut risque de récidive"],
    "Évaluation",
    "Ib suintement, IIa vaisseau visible, IIb caillot, IIc taches, III base propre.",
    ("ESGE 2021 · Endoscopic diagnosis and management of nonvariceal upper gastrointestinal hemorrhage", "https://doi.org/10.1055/a-1369-5274"), saisie=unique("+Ia", "IIa", "IIc", "III")))
C(Carte("v70-272-04", "272-13", "medicaments", "Helicobacter pylori", "unique", 6,
    "H. pylori sensible à la clarithromycine : quelle durée de trithérapie ?",
    ["10 jours"],
    ["IPP double dose, amoxicilline", "Antibiogramme"],
    "Repère",
    "Contrôle par test à l’urée au moins 4 semaines après l’arrêt des antibiotiques.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+10 jours", "21 jours", "3 jours", "2 mois")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-272-05", "272-01", "mecanismes", "Ulcère", "unique", 7,
    "Ulcère chronique : que trouve-t-on dans la musculeuse au fond ?",
    ["Fibrose"],
    ["Socle scléreux", "Muscle interrompu"],
    "Mécanisme",
    "L’érosion, elle, reste dans la muqueuse.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Fibrose", "Cartilage", "Graisse", "Glandes")))
C(Carte("v70-272-06", "272-05", "prises-en-charge", "Ulcère", "unique", 7,
    "Biopsies d’H. pylori : combien de temps arrêter l’IPP avant ?",
    ["2 semaines"],
    ["Faux négatifs", "Antibiotiques : 4 semaines"],
    "Délai",
    "La sérologie n’est pas influencée par l’IPP.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+2 semaines", "12 heures", "3 mois", "1 an")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-272-07", "272-09", "sante-publique", "Hématémèse", "unique", 7,
    "Ulcère à fond propre, stade III de Forrest : quelle décision ?",
    ["Traitement oral et sortie"],
    ["Récidive < 5 %", "IPP"],
    "Santé publique",
    "Ia à IIa : geste endoscopique.",
    ("ESGE 2021 · Endoscopic diagnosis and management of nonvariceal upper gastrointestinal hemorrhage", "https://doi.org/10.1055/a-1369-5274"), saisie=unique("+Traitement oral et sortie", "Hémostase par clip", "Deuxième endoscopie à 6 h", "Réanimation")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-272-08", "272-01", "signes", "Ulcère", "unique", 7,
    "Ulcère : quelle couche est atteinte au-delà de la muqueuse ?",
    ["Musculeuse"],
    ["Sous-muqueuse traversée", "Socle scléreux"],
    "Sémiologie",
    "Exulcération : sous-muqueuse.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Musculeuse", "Séreuse toujours", "Endothélium", "Derme")))
C(Carte("v70-272-09", "272-13", "medicaments", "Ulcère", "unique", 7,
    "Ulcère gastroduodénal sous AINS indispensable : quelle association ?",
    ["Coxib et IPP"],
    ["Après cicatrisation", "Risque cardiovasculaire faible"],
    "Traitement",
    "Éradiquer H. pylori avant.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+Coxib et IPP", "Deux AINS", "AINS et corticoïde", "Aspirine et anti-H2")))
C(Carte("v70-272-10", "272-14", "signes", "Gastrite", "unique", 7,
    "Gastrite chronique auto-immune : quelle région est touchée ?",
    ["Fundus"],
    ["Cellules pariétales", "Anticorps antifacteur intrinsèque"],
    "Anatomie",
    "H. pylori : antre d’abord.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Fundus", "Antre", "Pylore", "Cardia seul")))
C(Carte("v70-272-11", "272-14", "complications", "Gastrite", "unique", 7,
    "Gastrite chronique à H. pylori : quelle lésion précède la dysplasie ?",
    ["Métaplasie intestinale"],
    ["Atrophie avant", "Cascade de Correa"],
    "Complication",
    "Surveillance endoscopique si étendue.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Métaplasie intestinale", "Ulcère aigu", "Polype hamartomateux", "Hyperplasie fovéolaire")))
C(Carte("v70-272-12", "272-17", "sante-publique", "Ulcère et gastrite", "unique", 7,
    "Ulcère gastrique : combien de biopsies des berges au minimum ?",
    ["6"],
    ["Même si aspect bénin", "Exclure un cancer"],
    "Nombre",
    "Refaire l’endoscopie à 8-12 semaines.",
    ("Maastricht VI / Florence consensus 2022 · Management of Helicobacter pylori infection (Gut 2022)", "https://doi.org/10.1136/gutjnl-2022-327745"), saisie=unique("+6", "1", "2", "20")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-272-13", "272-12", "imagerie", "Ulcère", "unique", 7,
    "Ulcère duodénal non compliqué : quel contrôle après traitement ?",
    ["Test respiratoire seul"],
    ["Pas de dégénérescence", "Vérifier l’éradication"],
    "Principe",
    "Gastrique : contrôle à 8-12 semaines.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Test respiratoire seul", "Endoscopie à 4 semaines", "Aucun contrôle", "Endoscopie chaque année")))
C(Carte("v70-272-14", "272-15", "complications", "Gastrite", "unique", 7,
    "Biermer : quelle tumeur surveiller par endoscopie ?",
    ["Tumeur neuroendocrine"],
    ["Hypergastrinémie", "Aussi adénocarcinome"],
    "Complication",
    "Tous les 3 ans.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Tumeur neuroendocrine", "Lymphome", "Tumeur stromale", "Léiomyome")))
C(Carte("v71-272-01", "272-13", "signes", "Bismuth", "unique", 5,
    "Quadrithérapie bismuthée : quelle couleur prennent les selles ?",
    ["Noires"],
    ["Effet attendu", "Fausse alerte"],
    "Couleur",
    "Le bismuth colore les selles sans saignement. Il faut prévenir le patient pour éviter la confusion avec un méléna.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+Noires", "Blanches", "Vertes", "Rouges")))
C(Carte("v71-272-02", "272-13", "prises-en-charge", "Tabac et ulcère", "unique", 4,
    "Ulcère non compliqué : quelle habitude retarde la cicatrisation ?",
    ["Tabagisme"],
    ["Mesure associée", "Récidive"],
    "Habitude",
    "Fumer ralentit la cicatrisation et favorise les récidives. L’arrêt fait partie du traitement.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+Tabagisme", "Café décaféiné", "Repas du soir", "Sédentarité")))
C(Carte("v71-272-03", "272-13", "prises-en-charge", "Contrôle après ulcère", "unique", 6,
    "Éradication de H. pylori après un ulcère du bulbe : comment la vérifier ?",
    ["Test respiratoire à l’urée"],
    ["Quatre semaines sans antibiotique", "Deux semaines sans IPP"],
    "Contrôle",
    "Pour un ulcère du bulbe simple, on ne refait pas d’endoscopie : le risque de cancer est négligeable.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+Test respiratoire à l’urée", "Sérologie", "Endoscopie systématique", "Dosage de gastrine")))
C(Carte("v71-272-04", "272-13", "medicaments", "AINS indispensable", "unique", 7,
    "Polyarthrite, antécédent d’ulcère, anti-inflammatoire nécessaire : quelle prescription prudente ?",
    ["Coxib et IPP"],
    ["Risque cardiovasculaire évalué", "H. pylori éradiqué"],
    "Prescription",
    "Chaque mesure réduit le risque de récidive, et leur association davantage.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+Coxib et IPP", "Kétoprofène et pansement", "Aspirine et anti-H2", "Deux AINS alternés")))
C(Carte("v71-272-05", "272-13", "medicaments", "Effet du bismuth", "unique", 4,
    "Selles noires sous sous-citrate de bismuth : que dire au patient ?",
    ["Coloration sans gravité"],
    ["Hémoglobine stable", "Quadrithérapie"],
    "Information",
    "Le bismuth noircit les selles et parfois la langue. Un méléna est collant, malodorant et s’accompagne de malaise.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+Coloration sans gravité", "Arrêt en urgence", "Transfusion probable", "Gastroscopie immédiate")))
C(Carte("v71-272-06", "272-13", "etiologies", "Habitude à corriger", "unique", 3,
    "Récidive d’ulcère après éradication réussie, sans AINS : quelle habitude corriger ?",
    ["Tabagisme"],
    ["Cicatrisation lente", "Sevrage"],
    "Habitude",
    "Il retarde la cicatrisation et favorise les récidives. Aucun régime alimentaire n’est nécessaire.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+Tabagisme", "Café", "Repas épicés", "Sédentarité")))
C(Carte("v71-272-07", "272-10", "imagerie", "Ulcère qui perfore", "unique", 4,
    "Quel examen montre l’air échappé d’un ulcère perforé ?",
    ["Scanner abdominal"],
    ["Petites bulles visibles", "Injection"],
    "Examen",
    "Il voit de très petites quantités d’air et situe la brèche.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Scanner abdominal", "Fibroscopie", "Transit baryté", "Échographie endoscopique")))
C(Carte("v71-272-08", "272-10", "imagerie", "Geste interdit", "unique", 4,
    "Suspicion de perforation gastrique : quel examen l’insufflation rend-elle dangereux ?",
    ["Fibroscopie œsogastrique"],
    ["Air poussé dans le péritoine", "Bloc"],
    "Examen",
    "Elle redevient utile à distance, pour chercher H. pylori et un cancer.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Fibroscopie œsogastrique", "Scanner abdominal", "Échographie abdominale", "Radiographie de thorax")))
C(Carte("v71-272-09", "272-13", "imagerie", "Bulbe cicatrisé", "unique", 5,
    "Un ulcère du bulbe simple exige-t-il une endoscopie de contrôle ?",
    ["Non"],
    ["Ulcère gastrique : oui", "Test respiratoire"],
    "Réponse",
    "L’ulcère gastrique, lui, se recontrôle car il peut cacher un cancer.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+Non", "Oui, à 4 semaines", "Oui, chaque année", "Oui, avec biopsies")))
C(Carte("v71-272-10", "272-13", "medicaments", "Souche sensible", "unique", 7,
    "Combien de jours dure la trithérapie guidée contre H. pylori ?",
    ["10 jours"],
    ["Amoxicilline, clarithromycine, IPP", "Antibiogramme ou PCR"],
    "Durée",
    "La quadrithérapie bismuthée dure dix jours et la concomitante quatorze.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+10 jours", "3 jours", "21 jours", "30 jours")))
C(Carte("v71-272-11", "272-13", "biologie", "Preuve d’éradication", "unique", 4,
    "Quel test vérifie la disparition de H. pylori après traitement ?",
    ["Test respiratoire à l’urée"],
    ["Quatre semaines après l’antibiotique", "IPP arrêté deux semaines"],
    "Test",
    "La sérologie reste positive des années et ne vérifie rien.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+Test respiratoire à l’urée", "Sérologie", "Coproculture", "Hémoculture")))
C(Carte("v71-272-12", "272-14", "mecanismes", "Estomac auto-immun", "unique", 6,
    "Quelle partie de l’estomac détruit la gastrite auto-immune ?",
    ["Fundus"],
    ["Cellules pariétales", "Biermer"],
    "Partie",
    "Moins d’acide et de facteur intrinsèque : carences en fer puis en B12.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Fundus", "Antre", "Pylore", "Cardia seul")))
C(Carte("v71-272-13", "272-14", "mecanismes", "Avant le cancer gastrique", "unique", 7,
    "Quelle lésion remplace la muqueuse gastrique avant la dysplasie ?",
    ["Métaplasie intestinale"],
    ["Atrophie d’abord", "Cascade de Correa"],
    "Lésion",
    "Étendue, elle justifie une surveillance endoscopique tous les trois ans.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Métaplasie intestinale", "Hyperplasie lymphoïde", "Ulcération", "Hamartome")))
C(Carte("v71-272-14", "272-13", "medicaments", "Selles sous fer", "unique", 4,
    "Supplément de fer oral : de quelle couleur deviennent les selles ?",
    ["Noires"],
    ["Sans odeur fétide", "Prévenir le patient"],
    "Couleur",
    "Cette couleur ne traduit pas un saignement.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+Noires", "Blanches", "Rouges", "Jaunes")))
C(Carte("v71-272-15", "272-04", "signes", "Trois semaines, puis plus rien", "unique", 2,
    "Ulcère non traité : comment la douleur évolue-t-elle dans l’année ?",
    ["Par poussées de quelques semaines"],
    ["Accalmies de plusieurs mois", "Récidives"],
    "Évolution",
    "Une douleur permanente fait craindre une complication.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Par poussées de quelques semaines", "En s’aggravant chaque jour", "Sans interruption pendant des mois", "En une seule crise")))
C(Carte("v71-272-16", "272-04", "maladies", "La douleur qui trompe l’estomac", "unique", 2,
    "Douleur épigastrique aggravée par l’inspiration, calmée penché en avant : quelle maladie du cœur ?",
    ["Péricardite"],
    ["Frottement", "PQ sous-décalé"],
    "Diagnostic",
    "L’ECG doit être fait devant toute douleur épigastrique.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Péricardite", "Myocardite fulminante", "Endocardite", "Angor stable")))
C(Carte("v71-272-17", "272-04", "signes", "Silence sous anti-inflammatoires", "unique", 2,
    "Patient sous AINS au long cours : comment se présente souvent un ulcère ?",
    ["Peu symptomatique"],
    ["Hémorragie révélatrice", "Sujet âgé"],
    "Présentation",
    "L’hémorragie est parfois le premier signe.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Peu symptomatique", "Hyperalgique dès le premier jour", "Fébrile", "Avec ictère")))
C(Carte("v71-272-18", "272-11", "imagerie", "Des coupes sans attendre", "unique", 1,
    "Ventre de bois chez un patient stable : quel examen demander ?",
    ["Scanner abdominopelvien"],
    ["Pneumopéritoine", "Cause visible"],
    "Examen",
    "Une instabilité mène directement au bloc.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Scanner abdominopelvien", "Échographie pelvienne", "Coloscopie", "Transit baryté")))
C(Carte("v71-272-19", "272-11", "imagerie", "Adieu l’ASP", "unique", 1,
    "Pneumopéritoine : pourquoi préférer le scanner à la radiographie ?",
    ["Plus sensible et étiologique"],
    ["Air libre minime", "Siège de la perforation"],
    "Avantage",
    "Il voit quelques bulles et leur origine.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Plus sensible et étiologique", "Moins irradiant", "Moins cher", "Réalisable sans radiologue")))
C(Carte("v71-272-20", "272-11", "imagerie", "De l’air sous la coupole", "unique", 1,
    "Cliché de thorax debout, ulcère perforé : quel signe chercher ?",
    ["Croissant gazeux sous-diaphragmatique"],
    ["Souvent à droite", "Absent dans un cas sur quatre"],
    "Signe",
    "Son absence n’élimine pas une perforation.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Croissant gazeux sous-diaphragmatique", "Niveaux liquides centraux", "Ligne bleue pleurale", "Images en cocarde")))
C(Carte("v71-272-21", "272-11", "prises-en-charge", "Un téléphone, tout de suite", "unique", 1,
    "Ventre de bois aux urgences : qui appeler avant même l’imagerie ?",
    ["Chirurgien viscéral"],
    ["Bloc opératoire", "À jeun"],
    "Avis",
    "Le patient reste à jeun, perfusé et antalgisé.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Chirurgien viscéral", "Rhumatologue", "Néphrologue", "Endocrinologue")))
C(Carte("v71-272-22", "272-01", "mecanismes", "Une cicatrice profonde", "unique", 2,
    "Ulcère ancien au microscope : quel tissu remplace le muscle ?",
    ["Fibrose"],
    ["Névromes", "Convergence des plis"],
    "Tissu",
    "Elle explique la convergence des plis.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Fibrose", "Graisse", "Cartilage", "Métaplasie intestinale")))
C(Carte("v71-272-23", "272-01", "mecanismes", "Plus loin que l’érosion", "unique", 1,
    "Érosion ou ulcère : quelle tunique profonde marque la différence ?",
    ["Musculeuse"],
    ["Sous-muqueuse dépassée", "Risque de perforation"],
    "Tunique",
    "L’érosion reste superficielle.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Musculeuse", "Séreuse seule", "Épithélium", "Couche de mucus")))
C(Carte("v71-272-24", "272-09", "medicaments", "Faire place nette", "unique", 2,
    "Érythromycine une demi-heure avant la fibroscopie d’urgence : quel but ?",
    ["Vidanger l’estomac"],
    ["Agoniste de la motiline", "QT à vérifier"],
    "But",
    "Elle stimule les récepteurs de la motiline.",
    ("ESGE 2021 · Endoscopic diagnosis and management of nonvariceal upper gastrointestinal hemorrhage", "https://doi.org/10.1055/a-1369-5274"), saisie=unique("+Vidanger l’estomac", "Tuer H. pylori", "Prévenir une pneumonie", "Calmer la douleur")))
C(Carte("v71-272-25", "272-09", "scores", "Trier sans endoscope", "unique", 2,
    "Hémorragie digestive haute : quel score utilise urée, hémoglobine et pression artérielle ?",
    ["Glasgow-Blatchford"],
    ["0 à 1 : très faible risque", "Avant l’endoscopie"],
    "Score",
    "À zéro ou un, le risque est très faible.",
    ("ESGE 2021 · Endoscopic diagnosis and management of nonvariceal upper gastrointestinal hemorrhage", "https://doi.org/10.1055/a-1369-5274"), saisie=unique("+Glasgow-Blatchford", "Forrest", "Child-Pugh", "Ranson")))
C(Carte("v71-272-26", "272-09", "prises-en-charge", "Une cicatrice propre", "unique", 2,
    "Endoscopie : cratère blanc sans vaisseau ni caillot : quelle suite ?",
    ["Traitement oral et sortie"],
    ["Forrest III", "Risque de récidive < 5 %"],
    "Suite",
    "La récidive survient dans moins de cinq pour cent des cas.",
    ("ESGE 2021 · Endoscopic diagnosis and management of nonvariceal upper gastrointestinal hemorrhage", "https://doi.org/10.1055/a-1369-5274"), saisie=unique("+Traitement oral et sortie", "Clip et réanimation", "Embolisation", "Deuxième endoscopie à 24 heures")))
C(Carte("v71-272-27", "272-06", "biologie", "Ne pas contrôler trop tôt", "unique", 1,
    "Quadrithérapie terminée contre H. pylori : quand prescrire le test de contrôle ?",
    ["Au moins 4 semaines après"],
    ["Test à l’urée marquée", "IPP arrêté aussi"],
    "Délai",
    "Un test trop précoce serait faussement négatif.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+Au moins 4 semaines après", "Le jour même", "Au troisième jour", "Deux ans après")))
C(Carte("v71-272-28", "272-06", "biologie", "Une mémoire trop longue", "unique", 2,
    "Anticorps anti-H. pylori : pourquoi ne servent-ils pas au contrôle ?",
    ["Positifs après éradication"],
    ["Cicatrice immunitaire", "Test respiratoire préféré"],
    "Limite",
    "Le test à l’urée marquée est préféré.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+Positifs après éradication", "Négatifs pendant l’infection", "Détruits par les IPP", "Trop coûteux")))
C(Carte("v71-272-29", "272-06", "biologie", "Un gène avant l’ordonnance", "unique", 2,
    "Fragment d’antre : que recherche l’amplification génique en plus de la bactérie ?",
    ["Résistance à la clarithromycine"],
    ["Trithérapie orientée", "Mutation de l’ARN 23S"],
    "Information",
    "Elle permet une trithérapie orientée.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+Résistance à la clarithromycine", "Résistance aux IPP", "Sensibilité au fer", "Virulence du CMV")))
C(Carte("v71-272-30", "272-06", "biologie", "Pause obligatoire", "unique", 1,
    "Test à l’urée marquée prévu lundi : combien de temps sans oméprazole avant ?",
    ["2 semaines"],
    ["Faux négatifs sinon", "Antiacides permis"],
    "Délai",
    "L’IPP réduit la quantité de bactéries.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+2 semaines", "24 heures", "48 heures", "3 mois")))
C(Carte("v71-272-31", "272-09", "seuils", "Ni trop ni trop peu", "unique", 2,
    "Ulcère hémorragique d’un sujet sans maladie du cœur : sous quelle hémoglobine transfuser ?",
    ["7 g/dL"],
    ["Attitude restrictive", "Coronarien : 8"],
    "Seuil",
    "Viser plus haut augmente la récidive.",
    ("ESGE 2021 · Endoscopic diagnosis and management of nonvariceal upper gastrointestinal hemorrhage", "https://doi.org/10.1055/a-1369-5274"), saisie=unique("+7 g/dL", "5 g/dL", "10 g/dL", "12 g/dL")))
C(Carte("v71-272-32", "272-18", "prises-en-charge", "Chasser la bactérie", "unique", 1,
    "Biopsies : gastrite chronique, bacilles spiralés dans le mucus. Quel but thérapeutique ?",
    ["Éradication de la bactérie"],
    ["Cancer prévenu", "Contrôle de l’efficacité ensuite"],
    "Traitement",
    "On contrôle ensuite l’efficacité.",
    ("Maastricht VI / Florence consensus 2022 · Management of Helicobacter pylori infection (Gut 2022)", "https://doi.org/10.1136/gutjnl-2022-327745"), saisie=unique("+Éradication de la bactérie", "IPP à vie", "Régime sans épices", "Pansement gastrique seul")))
C(Carte("v71-272-33", "272-18", "medicaments", "Un protecteur quotidien", "unique", 1,
    "Polyarthrite sous naproxène au long cours, 70 ans, ulcère ancien : que coprescrire ?",
    ["Inhibiteur de la pompe à protons"],
    ["Simple dose, tant que dure l’AINS", "Âge et antécédent"],
    "Prévention",
    "Il se poursuit tant que dure l’AINS.",
    ("Maastricht VI / Florence consensus 2022 · Management of Helicobacter pylori infection (Gut 2022)", "https://doi.org/10.1136/gutjnl-2022-327745"), saisie=unique("+Inhibiteur de la pompe à protons", "Antiacide à la demande", "Sucralfate au coucher", "Anti-H1")))
C(Carte("v71-272-34", "272-18", "biologie", "Souffler dans un tube", "unique", 1,
    "Quatre semaines après l’antibiothérapie d’une gastrite : quel examen vérifie la disparition de HP ?",
    ["Test respiratoire à l’urée"],
    ["IPP arrêté deux semaines", "Carbone 13"],
    "Contrôle",
    "L’IPP est arrêté deux semaines avant.",
    ("Maastricht VI / Florence consensus 2022 · Management of Helicobacter pylori infection (Gut 2022)", "https://doi.org/10.1136/gutjnl-2022-327745"), saisie=unique("+Test respiratoire à l’urée", "Sérologie HP", "Gastrinémie", "Test au D-xylose")))
C(Carte("v71-272-35", "272-18", "medicaments", "Quatre médicaments, dix jours", "unique", 2,
    "HP positif, aucune donnée de sensibilité : quelle association prescrire, et combien de temps ?",
    ["Quadrithérapie bismuthée 10 jours"],
    ["Selles noires bénignes", "IPP, tétracycline, métronidazole"],
    "Schéma",
    "Les selles noircissent sans gravité.",
    ("Maastricht VI / Florence consensus 2022 · Management of Helicobacter pylori infection (Gut 2022)", "https://doi.org/10.1136/gutjnl-2022-327745"), saisie=unique("+Quadrithérapie bismuthée 10 jours", "Trithérapie clarithromycine 7 jours", "Bithérapie 28 jours", "Monothérapie 5 jours")))
C(Carte("v71-272-36", "272-07", "complications", "Un ventre de bois", "unique", 1,
    "Ulcère connu, douleur brutale, contracture, pneumopéritoine : quelle complication ?",
    ["Perforation"],
    ["Air sous les coupoles", "Chirurgie en urgence"],
    "Complication",
    "De l’air apparaît sous les coupoles.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Perforation", "Hémorragie", "Sténose du pylore", "Pancréatite")))
C(Carte("v71-272-37", "272-03", "imagerie", "Le radiologue prend le relais", "unique", 3,
    "Hémorragie d’un ulcère du bulbe malgré l’endoscopie : quelle artère emboliser ?",
    ["Artère gastroduodénale"],
    ["Face postérieure du bulbe", "Branche de l’hépatique commune"],
    "Artère",
    "Elle naît de l’artère hépatique commune.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Artère gastroduodénale", "Artère splénique", "Artère mésentérique inférieure", "Artère gastrique gauche")))
C(Carte("v71-272-38", "272-03", "etiologies", "Il revient chaque printemps", "unique", 1,
    "Ulcère bulbaire récidivant sans AINS : quelle cause infectieuse contrôler ?",
    ["Helicobacter pylori non éradiqué"],
    ["Test respiratoire 4 semaines après traitement", "Observance"],
    "Cause",
    "Un contrôle d’éradication est systématique.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Helicobacter pylori non éradiqué", "Candida albicans résistant", "Clostridioides difficile toxinogène", "Salmonella enterica persistante")))
C(Carte("v71-272-39", "272-05", "imagerie", "Voir la perte de substance", "unique", 1,
    "Crampes épigastriques calmées par les repas : quel examen montre la lésion ?",
    ["Endoscopie œsogastroduodénale"],
    ["Biopsies antrales et fundiques", "À jeun"],
    "Examen",
    "Des biopsies cherchent H. pylori.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Endoscopie œsogastroduodénale", "Coloscopie", "Transit du grêle", "Cholangio-IRM")))
C(Carte("v71-272-40", "272-05", "prises-en-charge", "Souffler sans comprimé", "unique", 2,
    "Faux négatifs sous IPP : combien de temps l’arrêter avant de souffler ?",
    ["2 semaines"],
    ["Sans antibiotique depuis 4 semaines", "Faux négatifs"],
    "Délai",
    "L’IPP rend la bactérie indétectable.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+2 semaines", "2 jours", "12 heures", "6 mois")))
C(Carte("v71-272-41", "272-08", "complications", "Du noir dans les selles", "unique", 1,
    "Ulcère bulbaire : quel accident évolutif vient en tête ?",
    ["Hémorragie digestive"],
    ["Méléna ou anémie", "Artère gastroduodénale"],
    "Complication",
    "L’ulcère de la face postérieure du bulbe est le plus dangereux.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Hémorragie digestive", "Perforation", "Sténose du pylore", "Cancérisation")))
C(Carte("v71-272-42", "272-08", "medicaments", "Un comprimé pour le dos", "unique", 1,
    "Quelle famille d’antalgiques perfore et fait saigner les ulcères ?",
    ["AINS"],
    ["Inhibition des prostaglandines", "Souvent en automédication"],
    "Famille",
    "Un IPP est associé chez le sujet à risque.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+AINS", "Opioïdes", "Triptans", "Antispasmodiques")))
C(Carte("v71-272-43", "272-08", "scores", "Rentrer chez soi ou rester", "unique", 3,
    "Urée, hémoglobine, pression, zéro ou un, risque faible : quel score ?",
    ["Glasgow-Blatchford"],
    ["Urée, hémoglobine, pression", "Zéro ou un, risque faible"],
    "Score",
    "Le score de Rockall complet a besoin de l’endoscopie.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Glasgow-Blatchford", "Child-Pugh", "Forrest", "Balthazar")))
C(Carte("v71-272-44", "272-10", "prises-en-charge", "Vider l’estomac", "unique", 2,
    "Ulcère perforé : quel dispositif vide l’estomac en attendant le bloc ?",
    ["Une aspiration nasogastrique"],
    ["À jeun", "Méthode de Taylor"],
    "Dispositif",
    "IPP intraveineux et avis chirurgical urgent sont associés.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Une aspiration nasogastrique", "Une gastrostomie", "Un ballonnet œsophagien", "Un lavement")))
C(Carte("v71-272-45", "272-13", "prises-en-charge", "Revoir l’ulcère de l’estomac", "unique", 2,
    "Ulcère gastrique non compliqué : que prévoir après le traitement ?",
    ["Une endoscopie de contrôle"],
    ["Biopsies des berges", "Cancer à éliminer"],
    "Examen",
    "L’ulcère duodénal ne demande pas ce contrôle.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+Une endoscopie de contrôle", "Une coloscopie totale", "Une sérologie", "Un scanner abdominal")))
C(Carte("v71-272-46", "272-13", "medicaments", "Le comprimé contre l’arthrose", "unique", 1,
    "Ulcère non compliqué chez un arthrosique : quelle première mesure ?",
    ["L’arrêt de l’AINS si possible"],
    ["IPP", "Helicobacter à rechercher"],
    "Mesure",
    "Si l’AINS est indispensable, on y associe un IPP.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+L’arrêt de l’AINS si possible", "Le passage à l’aspirine", "L’ajout d’un corticoïde", "Un régime sans fibres")))
C(Carte("v71-272-47", "272-13", "medicaments", "Cicatrisé, et ensuite", "unique", 3,
    "Ulcère duodénal non compliqué, H. pylori éradiqué : quelle suite pour l’IPP ?",
    ["Pas d’IPP prolongé"],
    ["Cicatrisation obtenue", "Contrôle respiratoire"],
    "Suite",
    "L’éradication suffit à prévenir la récidive.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+Pas d’IPP prolongé", "IPP à vie", "IPP double dose six mois", "IPP injectable")))
C(Carte("v71-272-48", "272-14", "mecanismes", "Le nom sans l’inflammation", "unique", 2,
    "Muqueuse gastrique lésée sans infiltrat marqué : quel terme employer ?",
    ["Une gastropathie"],
    ["AINS, bile", "Biopsie pauvre"],
    "Terme",
    "L’ulcère, lui, dépasse la musculaire muqueuse.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Une gastropathie", "Une gastrite", "Un ulcère", "Une linite")))
C(Carte("v71-272-49", "272-14", "etiologies", "La bile remonte", "unique", 2,
    "Gastropathie chimique après gastrectomie partielle : quelle cause ?",
    ["Un reflux biliaire"],
    ["Anastomose", "Muqueuse rouge"],
    "Cause",
    "AINS et alcool en sont d’autres causes.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Un reflux biliaire", "Un reflux acide", "Une hypertension artérielle", "Une carence en zinc")))
C(Carte("v71-272-50", "272-14", "etiologies", "La mosaïque du cirrhotique", "unique", 2,
    "Gastropathie en mosaïque chez un cirrhotique : quelle cause ?",
    ["Une hypertension portale"],
    ["Varices", "Anémie"],
    "Cause",
    "Les bêtabloquants en réduisent le saignement.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+Une hypertension portale", "Une hypertension artérielle", "Une infection à CMV", "Une carence en B12")))
C(Carte("v71-272-51", "272-14", "mecanismes", "Plus profond que l’érosion", "unique", 3,
    "Gastrite, gastropathie, ulcère : quelle couche ce dernier dépasse-t-il ?",
    ["La musculaire muqueuse"],
    ["Fibrose du fond", "Saignement"],
    "Limite",
    "L’ulcère chronique interrompt aussi la musculeuse.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 272", "https://www.snfge.org"), saisie=unique("+La musculaire muqueuse", "L’épithélium de surface", "Le péritoine", "Les ganglions")))
C(Carte("v71-272-52", "272-13", "medicaments", "Inutile de continuer", "unique", 2,
    "Ulcère duodénal non compliqué, éradication faite : quel traitement est superflu ?",
    ["Un IPP prolongé"],
    ["7 jours puis stop", "Helicobacter pylori"],
    "Traitement",
    "L’ulcère gastrique, lui, impose un contrôle endoscopique.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+Un IPP prolongé", "Un contrôle par test respiratoire", "Un arrêt du tabac", "Un arrêt des AINS")))
C(Carte("v71-272-53", "272-13", "medicaments", "Soupe et riz blanc ?", "unique", 1,
    "Ulcère non compliqué : quelle mesure n’accélère pas la cicatrisation ?",
    ["Un régime alimentaire strict"],
    ["Idée reçue", "Lait, épices"],
    "Mesure",
    "L’arrêt des AINS et du tabac compte davantage.",
    ("HAS 2017 · Diagnostic et traitement de l’infection à Helicobacter pylori chez l’adulte", "https://www.has-sante.fr"), saisie=unique("+Un régime alimentaire strict", "Un arrêt du tabac", "Un traitement par IPP", "Une éradication d’Helicobacter pylori")))
