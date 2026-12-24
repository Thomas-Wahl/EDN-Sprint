"""Item 303 · Tumeurs de l’estomac."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CDU = ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 303 Tumeurs de l’estomac", "https://www.snfge.org")
TNCD = ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’estomac", "https://www.snfge.org/tncd")
HP = ("Malfertheiner P et al. Management of Helicobacter pylori infection: the Maastricht VI/Florence consensus report. Gut 2022;71:1724-62", "https://doi.org/10.1136/gutjnl-2022-327745")

LOT = Lot(items=[303], theme={303: "gastro"}, icone={303: "onco"}, etiquette={303: "Cancer de l’estomac"})
C = LOT.cartes.append

C(Carte("estm-definition", "303-01", "maladies", "Tumeurs de l’estomac", "sort", 2,
    "Tumeur gastrique bénigne ou maligne ?",
    ["GIST : potentiel malin variable"],
    ["Adénocarcinome", "Polype"],
    "Définition",
    "Tumeurs malignes de l’estomac : adénocarcinome (≈ 90 %), lymphomes (MALT, diffus à grandes cellules B), tumeurs stromales (GIST, exprimant c-KIT/CD117, au potentiel malin variable), tumeurs neuroendocrines. Tumeurs bénignes : polypes (hyperplasiques, glandulo-kystiques ; les adénomes sont des lésions précancéreuses), lipomes, léiomyomes.",
    CDU, saisie=tri("Bénigne", "Maligne", a=["Polype hyperplasique", "Polype glandulo-kystique", "Lipome"], b=["Adénocarcinome", "Lymphome du MALT", "Linite plastique"])))
C(Carte("estm-incidence", "303-02", "sante-publique", "Incidence du cancer gastrique", "single", 3,
    "Nombre de nouveaux cancers de l’estomac par an en France ?",
    ["Environ 6 500"],
    ["Tendance", "Hommes"],
    "Épidémiologie",
    "Environ 6 500 à 7 000 nouveaux cas par an en France, avec une prédominance masculine (≈ 2 hommes pour 1 femme) et un âge moyen au diagnostic proche de 70 ans. L’incidence des cancers distaux diminue (recul d’Helicobacter pylori, meilleure conservation des aliments) ; celle des cancers du cardia est stable ou en hausse. Survie à 5 ans ≈ 25 à 30 %, d’où une prévalence faible.",
    TNCD, saisie=unique("+Environ 6 500", "Environ 600", "Environ 60 000", "Environ 150 000")))
C(Carte("estm-facteurs", "303-03", "etiologies", "Facteurs de risque", "multi", 1,
    "Facteurs de risque d’adénocarcinome gastrique ?",
    ["Helicobacter pylori, sel, tabac, gastrite atrophique"],
    ["Infection", "Génétique"],
    "Facteurs de risque",
    "Facteurs de risque : infection à Helicobacter pylori (principal facteur, cancérigène de classe I), alimentation riche en sel, en aliments fumés ou salés, pauvre en fruits et légumes, tabac, gastrectomie partielle ancienne (moignon gastrique, plus de 15 ans), maladie de Biermer (gastrite atrophique auto-immune), prédispositions génétiques (cancer gastrique diffus héréditaire par mutation de CDH1, syndrome de Lynch, polypose adénomateuse familiale), antécédent familial au premier degré. Pour le cardia : obésité et reflux.",
    CDU, saisie=multiple("+Helicobacter pylori", "+Maladie de Biermer", "+Alimentation riche en sel", "+Mutation de CDH1", "Consommation de café", "Ulcère duodénal guéri")))
C(Carte("estm-carcinogenese", "303-04", "mecanismes", "Carcinogenèse et lésions prédisposantes", "order", 2,
    "Ordonnez la cascade de carcinogenèse gastrique de type intestinal.",
    ["Gastrite, atrophie, métaplasie, dysplasie, cancer"],
    ["Correa", "Helicobacter"],
    "Carcinogenèse",
    "Cascade de Correa : gastrite chronique (Helicobacter pylori) → gastrite atrophique → métaplasie intestinale → dysplasie de bas puis de haut grade → adénocarcinome de type intestinal. Lésions prédisposantes : gastrite chronique atrophique (H. pylori, maladie de Biermer), métaplasie intestinale étendue, adénomes gastriques, moignon de gastrectomie, maladie de Ménétrier. L’éradication d’H. pylori réduit le risque, surtout avant l’atrophie.",
    HP, saisie=ordre("Gastrite chronique à Helicobacter pylori", "Gastrite atrophique", "Métaplasie intestinale", "Dysplasie", "Adénocarcinome intestinal")))
C(Carte("estm-hp", "303-05", "germes", "Indications de la recherche d’Helicobacter pylori", "multi", 2,
    "Indications de la recherche d’Helicobacter pylori ?",
    ["Ulcère, lymphome MALT, apparentés de cancer gastrique"],
    ["Famille", "Carence"],
    "Helicobacter pylori",
    "Rechercher et traiter H. pylori : ulcère gastrique ou duodénal, lymphome du MALT, dyspepsie, anémie ferriprive inexpliquée, carence en vitamine B12, purpura thrombopénique immunologique, avant un traitement prolongé par AINS ou aspirine chez un patient à risque, apparentés au premier degré d’un patient atteint de cancer gastrique, après gastrectomie partielle pour cancer, lésions prénéoplasiques (atrophie, métaplasie), syndrome de Lynch. Diagnostic : biopsies gastriques (histologie, culture ou PCR avec antibiogramme) ou test respiratoire à l’urée marquée ; contrôle de l’éradication par test respiratoire au moins 4 semaines après les antibiotiques.",
    HP, saisie=multiple("+Ulcère gastroduodénal", "+Lymphome du MALT", "+Apparenté au premier degré d’un cancer gastrique", "+Anémie ferriprive inexpliquée", "Reflux gastro-œsophagien typique isolé", "Hémorroïdes")))
C(Carte("estm-adk", "303-06", "maladies", "Type histologique le plus fréquent", "single", 1,
    "Type histologique le plus fréquent des cancers de l’estomac ?",
    ["Adénocarcinome"],
    ["Glandulaire", "90 %"],
    "Histologie",
    "L’adénocarcinome représente environ 90 % des cancers de l’estomac. Les lymphomes (≈ 5 %), les tumeurs stromales et les tumeurs neuroendocrines sont plus rares.",
    CDU, saisie=unique("+Adénocarcinome", "Carcinome épidermoïde", "Lymphome du MALT", "Tumeur stromale", "Tumeur neuroendocrine")))
C(Carte("estm-histologie", "303-07", "maladies", "Types histologiques et évolution", "sort", 3,
    "Adénocarcinome de type intestinal ou diffus (Lauren) ?",
    ["Cellules en bague à chaton : diffus"],
    ["Linite", "Correa"],
    "Classification de Lauren",
    "Type intestinal : structures glandulaires, sujet âgé, homme, lié à H. pylori et à la cascade de Correa, meilleur pronostic. Type diffus : cellules indépendantes en « bague à chaton », infiltration de la paroi (linite plastique), sujet plus jeune, formes héréditaires (CDH1), mauvais pronostic. Évolution : extension pariétale et aux organes voisins, ganglionnaire (ganglion de Troisier), péritonéale (carcinose, tumeur de Krukenberg ovarienne), hépatique et pulmonaire.",
    TNCD, saisie=tri("Type intestinal", "Type diffus", a=["Structures glandulaires", "Cascade de Correa", "Sujet âgé"], b=["Cellules en bague à chaton", "Linite plastique", "Mutation de CDH1"])))
C(Carte("estm-decouverte", "303-08", "signes", "Circonstances de découverte", "multi", 1,
    "Circonstances de découverte d’un cancer gastrique ?",
    ["Épigastralgies, AEG, anémie ferriprive, hémorragie"],
    ["Troisier", "Vomissements"],
    "Découverte",
    "Souvent tardives : épigastralgies (parfois de type ulcéreux), dyspepsie, altération de l’état général (amaigrissement, anorexie, dégoût de la viande), anémie ferriprive, hémorragie digestive (hématémèse, méléna), dysphagie (cardia), vomissements (sténose antro-pylorique), masse épigastrique, métastases (ganglion de Troisier, hépatomégalie, ascite, tumeur de Krukenberg), syndromes paranéoplasiques (thromboses, acanthosis nigricans).",
    CDU, saisie=multiple("+Anémie ferriprive", "+Amaigrissement", "+Épigastralgies", "+Ganglion sus-claviculaire gauche", "Ictère isolé de première intention", "Polyglobulie")))
C(Carte("estm-examen", "303-09", "signes", "Examen clinique", "multi", 2,
    "Étapes de l’examen clinique d’un cancer gastrique suspecté ?",
    ["État général, abdomen, ganglions, touchers pelviens"],
    ["Carcinose", "Nutrition"],
    "Examen",
    "Évaluer l’état général (poids, perte de poids, état nutritionnel, performance status), palper l’abdomen (masse épigastrique, hépatomégalie, ascite), les aires ganglionnaires (sus-claviculaire gauche : ganglion de Troisier), réaliser un toucher rectal (nodule du cul-de-sac de Douglas : carcinose) et un examen gynécologique (tumeur de Krukenberg), rechercher des signes d’anémie.",
    CDU, saisie=multiple("+Pesée et perte de poids", "+Palpation sus-claviculaire gauche", "+Toucher rectal", "+Recherche d’ascite", "Fond d’œil", "Examen otoscopique")))
C(Carte("estm-biologie", "303-10", "biologie", "Bilan biologique", "multi", 2,
    "Bilan biologique d’un cancer gastrique ?",
    ["NFS, ferritine, albumine, bilan hépatique, créatinine"],
    ["Nutrition", "Marqueurs"],
    "Biologie",
    "Bilan : NFS et ferritine (anémie ferriprive), albumine et préalbumine (dénutrition), bilan hépatique, créatinine, ionogramme, bilan d’hémostase avant geste. Les marqueurs tumoraux (ACE, CA 19-9) ne sont pas diagnostiques ; ils peuvent servir au suivi. Statut HER2, MSI, PD-L1 et claudine 18.2 déterminés sur la tumeur pour les formes avancées.",
    TNCD, saisie=multiple("+Hémogramme", "+Ferritine", "+Albuminémie", "+Bilan hépatique", "ACE comme examen diagnostique", "Dosage de la gastrine")))
C(Carte("estm-endoscopie", "303-11", "imagerie", "Endoscopie et examens paracliniques", "order", 2,
    "Ordonnez le bilan d’un adénocarcinome gastrique potentiellement opérable.",
    ["Endoscopie avec biopsies, scanner, cœlioscopie"],
    ["Biopsies", "Carcinose"],
    "Bilan",
    "1) Endoscopie œsogastroduodénale avec biopsies multiples de toute lésion suspecte ; tout ulcère gastrique est biopsié et contrôlé jusqu’à cicatrisation. 2) Scanner thoraco-abdomino-pelvien (métastases, extension). 3) Écho-endoscopie pour les tumeurs superficielles ou localement avancées (T et N). 4) Cœlioscopie exploratrice pour rechercher une carcinose avant traitement des formes localement avancées. Le TEP n’est pas systématique.",
    TNCD, saisie=ordre("Endoscopie avec biopsies multiples", "Scanner thoraco-abdomino-pelvien", "Écho-endoscopie selon le stade", "Cœlioscopie exploratrice si forme avancée")))
C(Carte("estm-differentiels", "303-12", "etiologies", "Diagnostics différentiels", "multi", 3,
    "Diagnostics différentiels d’un adénocarcinome gastrique ?",
    ["Ulcère bénin, lymphome, GIST, maladie de Ménétrier"],
    ["Biopsies", "Linite"],
    "Différentiels",
    "Diagnostics différentiels : ulcère gastrique bénin (d’où les biopsies systématiques et le contrôle de cicatrisation), lymphome gastrique, tumeur stromale (sous-muqueuse, biopsies souvent négatives : écho-endoscopie), gastrite hypertrophique (maladie de Ménétrier) face à une linite, métastase gastrique (mélanome, sein), envahissement par un cancer du pancréas ou du côlon transverse.",
    CDU, saisie=multiple("+Ulcère gastrique bénin", "+Lymphome gastrique", "+Tumeur stromale", "+Maladie de Ménétrier", "Œsophagite à éosinophiles", "Achalasie du cardia")))
C(Carte("estm-gastroscopie", "303-13", "imagerie", "Gastroscopie avec biopsies", "truefalse", 2,
    "Gastroscopie avec biopsies : vrai ou faux ?",
    ["Jeûne préalable, rétrovision du cardia"],
    ["Pince", "Risques"],
    "Gastroscopie",
    "La gastroscopie se fait à jeun (6 h pour les solides), sous anesthésie locale pharyngée ou sédation, après information et recueil du consentement. L’endoscope explore l’œsophage, l’estomac (avec rétrovision pour voir le cardia et la grosse tubérosité) et le duodénum ; des biopsies sont prélevées à la pince sur les lésions (multiples sur un ulcère ou une tumeur) et, selon l’indication, selon le protocole de Sydney pour H. pylori et l’atrophie. Risques rares : perforation, hémorragie, inhalation, complications de la sédation.",
    CDU, saisie=vrai_faux("V Le patient est à jeun | Le patient peut manger juste avant", "V La rétrovision explore le cardia | La rétrovision explore le pylore", "V Les biopsies se font à la pince | Les biopsies se font à l’aiguille", "F Une perforation est fréquente | Une perforation est rare", "F Une biopsie suffit sur un ulcère suspect | Plusieurs biopsies sont nécessaires sur un ulcère suspect")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "estm-definition": "edn-303-01-v58",
    "estm-incidence": "lot-303-02",
    "estm-facteurs": "lot-303-03",
    "estm-carcinogenese": "lot-303-04",
    "estm-hp": "lot-303-05",
    "estm-adk": "lot-303-06",
    "estm-histologie": "lot-303-07",
    "estm-decouverte": "lot-303-08",
    "estm-examen": "lot-303-09",
    "estm-biologie": "lot-303-10",
    "estm-endoscopie": "lot-303-11"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("estm-w-decouv", "303-08", "signes", "Circonstances de découverte", "single", 6,
    "Épigastralgies, amaigrissement, anémie ferriprive : examen clé ?",
    ["Gastroscopie avec biopsies"],
    ["Endoscopie", "Histologie", "Signes d’alarme"],
    "Exploration directe",
    "Cancer gastrique : épigastralgies, amaigrissement, anémie ferriprive, dysphagie, vomissements, hémorragie digestive, ganglion de Troisier. Gastroscopie avec biopsies multiples.",
    CDU, saisie=unique("+Gastroscopie avec biopsies", "Échographie abdominale", "Transit baryté", "Coloscopie")))
C(Carte("estm-w-exam", "303-09", "signes", "Examen clinique", "single", 6,
    "Cancer gastrique : adénopathie sus-claviculaire gauche à rechercher ?",
    ["Ganglion de Troisier"],
    ["Creux sus-claviculaire", "Gauche", "Métastase"],
    "Éponyme",
    "Examen clinique : état général et nutritionnel, palpation abdominale (masse, hépatomégalie, ascite), ganglion de Troisier, toucher rectal (carcinose : nodule du cul-de-sac de Douglas).",
    CDU, saisie=unique("+Ganglion de Troisier", "Signe de Murphy", "Signe de Courvoisier", "Nodule de l’ombilic")))
C(Carte("estm-w-bio", "303-10", "biologie", "Bilan biologique", "single", 6,
    "Cancer gastrique : bilan biologique avant traitement ?",
    ["NFS, albumine, fonction du foie"],
    ["Anémie", "Dénutrition", "Opérabilité"],
    "État général",
    "Bilan biologique : NFS (anémie), ferritine, albumine (dénutrition), bilan hépatique, créatinine. Les marqueurs tumoraux (ACE, CA 19-9) n’ont pas d’intérêt diagnostique.",
    TNCD, saisie=unique("+NFS, albumine, fonction du foie", "PSA", "Lipase", "ACE et CA 19-9")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("estm-d-circ1", "303-08", "signes", "Cancer gastrique : découverte", "multi", 4,
    "Cancer de l’estomac : circonstances de découverte ?",
    ["Épigastralgies, AEG, anémie, vomissements"],
    ["Antre", "Saignement"],
    "Révélation",
    "Circonstances de découverte : épigastralgies, altération de l’état général, dégoût de la viande, anémie ferriprive, hémorragie digestive, vomissements (sténose antro-pylorique), dysphagie (cardia), métastases (ganglion de Troisier, tumeur de Krukenberg, ascite), syndromes paranéoplasiques (acanthosis nigricans, thromboses).",
    TNCD, saisie=multiple("+Altération de l’état général", "+Anémie ferriprive", "+Vomissements par sténose antro-pylorique", "Polyurie", "Hypertension artérielle")))
C(Carte("estm-d-circ2", "303-08", "signes", "Tumeur de Krukenberg", "single", 5,
    "Tumeur de Krukenberg : définition ?",
    ["Métastase ovarienne d’un cancer digestif"],
    ["Ovaire", "Bague à chaton"],
    "Nature",
    "Tumeur de Krukenberg : métastase ovarienne, souvent bilatérale, d’un adénocarcinome gastrique à cellules en bague à chaton.",
    TNCD, saisie=unique("+Métastase ovarienne d’un cancer digestif", "Tumeur primitive de l’ovaire", "Tératome mature", "Kyste fonctionnel")))
C(Carte("estm-d-circ3", "303-08", "signes", "Paranéoplasique", "single", 5,
    "Cancer gastrique : manifestation cutanée paranéoplasique ?",
    ["Acanthosis nigricans"],
    ["Plis", "Hyperpigmentation"],
    "Peau",
    "L’acanthosis nigricans malin est associé aux adénocarcinomes digestifs, gastriques surtout.",
    TNCD, saisie=unique("+Acanthosis nigricans", "Psoriasis", "Vitiligo", "Pemphigus")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("estm-b-bio2", "303-10", "biologie", "Marqueurs du cancer gastrique", "single", 5,
    "ACE et CA 19-9 dans le cancer gastrique : intérêt ?",
    ["Suivi"],
    ["Diagnostic", "Non spécifique"],
    "Rôle",
    "ACE et CA 19-9 ne sont ni sensibles ni spécifiques : pas d’intérêt diagnostique, ils peuvent servir au suivi s’ils sont élevés initialement.",
    CDU, saisie=unique("+Suivi", "Diagnostic positif", "Dépistage de population", "Choix de la chirurgie")))
C(Carte("estm-b-bio3", "303-10", "biologie", "Biomarqueurs tumoraux", "multiple", 5,
    "Cancer gastrique avancé : biomarqueurs à déterminer sur la tumeur ?",
    ["HER2", "PD-L1", "Statut MSI", "Claudine 18.2"],
    ["Thérapie ciblée", "Immunothérapie"],
    "Biomarqueurs",
    "Dans les formes avancées : HER2 (trastuzumab), PD-L1 et MSI (immunothérapie), claudine 18.2 (zolbétuximab).",
    TNCD, saisie=multiple("+HER2", "+PD-L1", "+Statut MSI", "+Claudine 18.2", "PSA", "BRAF V600E")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("estm-n-fdr2", "303-03", "germes", "Cancérigène gastrique", "single", 5,
    "Cancer de l’estomac : principal facteur de risque ?",
    ["H. pylori"],
    ["Classe I", "Gastrite"],
    "Facteur",
    "Helicobacter pylori est le principal facteur de risque, classé cancérigène de classe I par le CIRC.",
    HP, saisie=unique("+H. pylori", "Reflux gastro-œsophagien", "Consommation de café", "Prise d’IPP prolongée")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("estm-m-ex1", "303-09", "signes", "Cancer gastrique : examen clinique", "multiple", 5,
    "Cancer gastrique : signes cliniques d’extension ?",
    ["Ganglion de Troisier", "Nodule du Douglas", "Ascite", "Hépatomégalie"],
    ["Carcinose", "Krukenberg"],
    "Examen clinique",
    "Examen clinique : état général (performance status, poids), masse épigastrique, ganglion de Troisier, hépatomégalie, ascite, toucher rectal (nodule du cul-de-sac de Douglas : carcinose) et examen gynécologique (tumeur de Krukenberg, métastase ovarienne).",
    CDU, saisie=multiple("+Ganglion de Troisier", "+Nodule du Douglas", "+Ascite", "+Hépatomégalie", "Splénomégalie isolée", "Souffle carotidien")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("estm-t-def1", "303-01", "maladies", "Tumeurs de l’estomac", "match", 4,
    "Tumeur gastrique : caractéristique ?",
    ["Appariement"],
    ["Histologie", "Marqueur"],
    "Définition",
    "Adénocarcinome (≈ 90 %) ; lymphomes (MALT, diffus à grandes cellules B) ; tumeurs stromales (GIST) exprimant c-KIT/CD117 ; tumeurs neuroendocrines ; les adénomes sont des lésions précancéreuses.",
    TNCD, saisie=appariement(("≈ 90 % des cancers", "Adénocarcinome"), ("c-KIT/CD117", "Tumeur stromale"), ("Helicobacter pylori", "Lymphome du MALT"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("estm-o-hp2", "303-05", "biologie", "Contrôle d’éradication d’H. pylori", "unique", 3,
    "Contrôle de l’éradication d’H. pylori : modalité ?",
    ["Test respiratoire à 4 semaines"],
    ["Urée marquée", "IPP"],
    "Contrôle",
    "Contrôle par test respiratoire à l’urée marquée au moins 4 semaines après l’arrêt des antibiotiques (et 2 semaines après l’arrêt des IPP) ; la sérologie reste positive longtemps et ne sert pas au contrôle.",
    TNCD, saisie=unique("+Test respiratoire à 4 semaines", "Sérologie le lendemain", "Sérologie de contrôle à 1 an de distance", "Gastroscopie à 4 semaines")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("estm-i-exa1", "303-11", "imagerie", "Cancer gastrique : bilan", "order", 4,
    "Cancer de l’estomac : examens dans l’ordre ?",
    ["Endoscopie avec biopsies", "Scanner thoraco-abdomino-pelvien", "Écho-endoscopie si tumeur superficielle", "Cœlioscopie exploratrice si localement avancée"],
    ["Carcinose", "Extension"],
    "Bilan",
    "1) Endoscopie œsogastroduodénale avec biopsies multiples de toute lésion suspecte (un ulcère gastrique est biopsié et contrôlé jusqu’à cicatrisation). 2) Scanner thoraco-abdomino-pelvien pour l’extension et les métastases. 3) Écho-endoscopie pour les tumeurs superficielles. 4) Cœlioscopie exploratrice pour rechercher une carcinose avant traitement des formes localement avancées.",
    TNCD, saisie=ordre("Endoscopie avec biopsies", "Scanner thoraco-abdomino-pelvien", "Écho-endoscopie si tumeur superficielle", "Cœlioscopie exploratrice si localement avancée")))
C(Carte("estm-i-exa2", "303-11", "imagerie", "Carcinose gastrique", "unique", 5,
    "Cancer gastrique localement avancé : examen pour la carcinose ?",
    ["Cœlioscopie exploratrice"],
    ["Péritoine", "Scanner"],
    "Péritoine",
    "Le scanner détecte mal une carcinose péritonéale débutante : la cœlioscopie exploratrice (± cytologie péritonéale) la recherche avant traitement des formes localement avancées.",
    TNCD, saisie=unique("+Cœlioscopie exploratrice", "Échographie abdominale de contraste", "Scintigraphie osseuse", "Dosage de l’ACE")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("estm-l-dif1", "303-12", "imagerie", "Ulcère gastrique : bénin ou malin", "truefalse", 3,
    "Lésion ulcérée gastrique : vrai ou faux ?",
    ["Évaluer"],
    ["Estomac", "Endoscopie"],
    "Différentiel",
    "Diagnostics différentiels du cancer gastrique : ulcère bénin, lymphome gastrique, linite (biopsies souvent négatives, intérêt de l’écho-endoscopie et de biopsies profondes), envahissement par un cancer du pancréas. Tout ulcère gastrique impose des biopsies multiples d’emblée et le contrôle de cicatrisation par endoscopie avec nouvelles biopsies.",
    TNCD, saisie=vrai_faux("V Biopsies de tout ulcère gastrique | Biopsies réservées aux ulcères de plus de 3 cm", "V Linite : biopsies souvent négatives | Linite : biopsies standard contributives", "V Contrôle endoscopique de cicatrisation | Pas de contrôle si douleurs disparues")))
C(Carte("estm-l-dif2", "303-12", "imagerie", "Linite gastrique", "unique", 4,
    "Linite suspectée, biopsies standard négatives : examen utile ?",
    ["Écho-endoscopie"],
    ["Estomac", "Paroi"],
    "Examen",
    "La linite infiltre la sous-muqueuse sous une muqueuse peu modifiée : les biopsies standard sont souvent négatives ; l’écho-endoscopie montre l’épaississement pariétal et guide des biopsies profondes (macrobiopsies).",
    TNCD, saisie=unique("+Écho-endoscopie", "Test respiratoire à l’urée", "Transit œsogastroduodénal", "Dosage de la gastrine")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("estm-a-his1", "303-06", "biologie", "Histologie gastrique", "unique", 2,
    "Cancer de l’estomac : type histologique majoritaire ?",
    ["Adénocarcinome"],
    ["Fréquence", "Épithélium"],
    "Histologie",
    "Adénocarcinome dans ≈ 90 % des cas ; les lymphomes (≈ 5 %), les tumeurs stromales (GIST) et les tumeurs neuroendocrines sont plus rares.",
    CDU, saisie=unique("+Adénocarcinome", "Lymphome MALT", "Tumeur stromale", "Carcinome épidermoïde")))
C(Carte("estm-a-his2", "303-06", "biologie", "Tumeurs gastriques non adénocarcinomateuses", "multiple", 3,
    "Estomac : tumeurs malignes plus rares que l’adénocarcinome ?",
    ["Lymphome", "GIST", "Tumeur neuroendocrine"],
    ["Rare", "Paroi"],
    "Histologie",
    "Hors adénocarcinome (≈ 90 %) : lymphomes (≈ 5 %), tumeurs stromales gastro-intestinales, tumeurs neuroendocrines.",
    CDU, saisie=multiple("+Lymphome", "+GIST", "+Tumeur neuroendocrine", "Mésothéliome", "Séminome")))
C(Carte("estm-a-epi1", "303-02", "sante-publique", "Épidémiologie gastrique", "truefalse", 3,
    "Cancer de l’estomac en France : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Incidence", "Pronostic"],
    "Épidémiologie",
    "≈ 2 hommes pour 1 femme, âge moyen au diagnostic proche de 70 ans ; l’incidence des cancers distaux diminue (recul d’Helicobacter pylori, meilleure conservation des aliments) ; survie à 5 ans ≈ 25 à 30 %.",
    CDU, saisie=vrai_faux("V Sex-ratio ≈ 2 hommes pour 1 femme | Sex-ratio ≈ 1 homme pour 2 femmes", "V Cancers distaux en baisse | Cancers distaux en hausse", "V Survie à 5 ans ≈ 25-30 % | Survie à 5 ans ≈ 80-90 %")))
C(Carte("estm-a-epi2", "303-02", "sante-publique", "Baisse du cancer gastrique distal", "multiple", 3,
    "Cancer gastrique distal : causes de la baisse d’incidence ?",
    ["Recul d’Helicobacter pylori", "Réfrigération des aliments"],
    ["Tendance", "Environnement"],
    "Tendance",
    "L’incidence des cancers distaux diminue grâce au recul d’Helicobacter pylori et à une meilleure conservation des aliments (moins de salaisons et fumaisons).",
    CDU, saisie=multiple("+Recul d’Helicobacter pylori", "+Réfrigération des aliments", "Dépistage organisé", "Vaccination HPV")))
C(Carte("estm-a-fog1", "303-13", "prises-en-charge", "Préparer une gastroscopie", "truefalse", 2,
    "Gastroscopie diagnostique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Endoscopie", "Préparation"],
    "Modalités",
    "Jeûne de 6 h pour les solides, après information et recueil du consentement ; sous anesthésie locale pharyngée ou sédation ; exploration de l’œsophage, de l’estomac (dont la grosse tubérosité en rétrovision) et du duodénum.",
    CDU, saisie=vrai_faux("V Jeûne de 6 h pour les solides | Jeûne de 1 h pour les solides", "V Anesthésie locale pharyngée possible | Anesthésie générale exigée", "V Rétrovision sur la grosse tubérosité | Rétrovision sur le côlon")))
C(Carte("estm-a-car1", "303-04", "mecanismes", "Cascade de Correa", "order", 3,
    "Cascade de Correa : étapes ?",
    ["Gastrite chronique", "Atrophie", "Métaplasie intestinale", "Dysplasie", "Adénocarcinome"],
    ["Carcinogenèse", "Helicobacter"],
    "Séquence",
    "Helicobacter pylori : gastrite chronique, atrophie, métaplasie intestinale, dysplasie puis adénocarcinome ; l’éradication réduit le risque.",
    CDU, saisie=ordre("Gastrite chronique", "Atrophie", "Métaplasie intestinale", "Dysplasie", "Adénocarcinome")))
C(Carte("estm-a-car2", "303-04", "etiologies", "Lésions prédisposant au cancer gastrique", "multiple", 3,
    "Cancer gastrique : lésions prédisposantes ?",
    ["Maladie de Biermer", "Moignon de gastrectomie", "Maladie de Ménétrier"],
    ["Terrain", "Muqueuse"],
    "Lésions",
    "Gastrite à Helicobacter pylori, gastrite atrophique auto-immune (Biermer), moignon de gastrectomie, maladie de Ménétrier, polypes adénomateux, métaplasie intestinale.",
    CDU, saisie=multiple("+Maladie de Biermer", "+Moignon de gastrectomie", "+Maladie de Ménétrier", "Hernie hiatale", "Ulcère duodénal")))
C(Carte("estm-a-evo1", "303-07", "maladies", "Linite gastrique", "unique", 4,
    "Linite gastrique : particularité ?",
    ["Infiltration de la paroi"],
    ["Cellules indépendantes", "Pronostic"],
    "Forme",
    "La linite (cellules indépendantes) infiltre la paroi, de mauvais pronostic ; l’adénocarcinome intestinal de Lauren a un meilleur pronostic. Évolution : extension pariétale, aux organes voisins, ganglionnaire, péritonéale, ovarienne (tumeur de Krukenberg).",
    CDU, saisie=unique("+Infiltration de la paroi", "Lésion bourgeonnante", "Bon pronostic habituel", "Origine lymphoïde")))
C(Carte("estm-a-evo2", "303-07", "maladies", "Métastase ovarienne gastrique", "unique", 3,
    "Cancer gastrique : nom de la métastase ovarienne ?",
    ["Tumeur de Krukenberg"],
    ["Ovaire", "Dissémination"],
    "Éponyme",
    "La tumeur de Krukenberg est une métastase ovarienne, souvent d’un cancer gastrique à cellules indépendantes, par voie péritonéale.",
    CDU, saisie=unique("+Tumeur de Krukenberg", "Nodule de Sœur Marie-Joseph", "Ganglion de Troisier", "Tumeur de Brenner")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("estm-w2-mar1", "303-10", "biologie", "Marqueurs du cancer gastrique", "truefalse", 2,
    "Cancer gastrique, bilan biologique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Estomac", "Biologie"],
    "Bilan",
    "Marqueurs tumoraux (ACE, CA 19-9) ni sensibles ni spécifiques : aucun intérêt diagnostique, ils peuvent servir au suivi s’ils sont élevés initialement. Bilan : NFS (anémie ferriprive), bilan d’hémostase avant geste, fonction rénale, albumine.",
    TNCD, saisie=vrai_faux("V Marqueurs sans intérêt diagnostique | Marqueurs utiles au diagnostic", "V ACE et CA 19-9 pour le suivi si élevés | ACE et CA 19-9 pour le dépistage", "V Rechercher une anémie ferriprive | Rechercher une polyglobulie")))
C(Carte("estm-w2-kru1", "303-08", "signes", "Métastases ovariennes gastriques", "unique", 2,
    "Métastases ovariennes d’un cancer gastrique : nom ?",
    ["Tumeur de Krukenberg"],
    ["Estomac", "Ovaire"],
    "Éponyme",
    "Tumeur de Krukenberg : métastases ovariennes d’un adénocarcinome gastrique à cellules en bague à chaton. Ganglion de Troisier : sus-claviculaire gauche. Nodule de Sœur Marie-Joseph : ombilical. Acanthosis nigricans malin : syndrome paranéoplasique cutané.",
    TNCD, saisie=unique("+Tumeur de Krukenberg", "Ganglion de Troisier", "Nodule de Sœur Marie-Joseph", "Signe de Blumberg")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("estm-x2-exa1", "303-09", "signes", "Examen clinique d’un cancer gastrique", "multiple", 2,
    "Cancer gastrique : examen clinique ?",
    ["Ganglion de Troisier", "Toucher rectal", "Performance status"],
    ["Estomac", "Métastases"],
    "Examen",
    "Examen clinique : état général (performance status, poids), masse épigastrique, hépatomégalie, ascite, ganglion de Troisier, nodule ombilical, toucher rectal (carcinose : signe de Blumer) et examen gynécologique (métastase ovarienne, tumeur de Krukenberg).",
    TNCD, saisie=multiple("+Ganglion de Troisier", "+Toucher rectal", "+Performance status", "Fond d’œil", "Otoscopie")))

# --- couverture 2026-12 (vague 31) ---

# --- couverture 2026-12 (vague 35) ---
C(Carte("estm-c3-smj1", "303-08", "signes", "Nodule de Sœur Marie-Joseph", "unique", 3,
    "Nodule de Sœur Marie-Joseph : définition ?",
    ["Métastase ombilicale"],
    ["Ombilic", "Métastase"],
    "Définition",
    "Circonstances de découverte du cancer gastrique : épigastralgies, AEG, dégoût de la viande, anémie ferriprive, vomissements, dysphagie ; métastases : ganglion de Troisier, ascite, tumeur de Krukenberg (métastases ovariennes d’un adénocarcinome gastrique à cellules en bague à chaton), nodule de Sœur Marie-Joseph (métastase ombilicale) ; syndrome paranéoplasique cutané : l’acanthosis nigricans malin est associé aux adénocarcinomes digestifs.",
    CDU, saisie=unique("+Métastase ombilicale", "Adénopathie sus-claviculaire gauche", "Métastase ovarienne", "Nodule de carcinose du cul-de-sac de Douglas")))

# --- couverture 2026-12 (vague 36) ---

# --- couverture 2026-12 (vague 37) ---
C(Carte("estm-e3-hp1", "303-05", "prises-en-charge", "H. pylori : indications particulières", "multiple", 2,
    "Recherche de H. pylori : indications en dehors de l’ulcère ?",
    ["Anémie ferriprive inexpliquée", "Apparenté de cancer gastrique", "Lymphome du MALT"],
    ["Estomac", "Bactérie"],
    "Indications",
    "Indications de la recherche de H. pylori : ulcère gastroduodénal, lymphome du MALT, apparentés au 1er degré de cancer gastrique, antécédent de gastrectomie partielle pour cancer, avant traitement prolongé par AINS ou aspirine chez un patient à risque, anémie ferriprive inexpliquée, carence en B12, PTI, dyspepsie.",
    HP, saisie=multiple("+Anémie ferriprive inexpliquée", "+Apparenté de cancer gastrique", "+Lymphome du MALT", "Reflux gastro-œsophagien typique isolé", "Toux chronique")))
C(Carte("estm-e3-his1", "303-07", "maladies", "Cancer gastrique : facteurs de risque", "multiple", 2,
    "Adénocarcinome gastrique : facteurs de risque ?",
    ["Helicobacter pylori", "Maladie de Biermer", "Alimentation salée"],
    ["Estomac", "Cancer"],
    "Facteurs",
    "Cancer gastrique : adénocarcinome (> 90 %), classification de Lauren : type intestinal (cascade de Correa : gastrite à H. pylori, atrophie, métaplasie intestinale, dysplasie) et type diffus (cellules en bague à chaton, linite) ; facteurs de risque : H. pylori, tabac, sel, gastrectomie partielle, maladie de Biermer, CDH1 (forme diffuse héréditaire).",
    TNCD, saisie=multiple("+Helicobacter pylori", "+Maladie de Biermer", "+Alimentation salée", "Consommation de café", "Régime riche en fruits")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("estm-i3-fdr1", "303-03", "sante-publique", "Cancer gastrique : facteurs de risque", "multiple", 2,
    "Cancer gastrique : facteurs de risque ?",
    ["Helicobacter pylori", "Gastrectomie partielle ancienne", "Mutation de CDH1"],
    ["Estomac", "Cancer"],
    "Risque",
    "Cancer gastrique : Helicobacter pylori (classé cancérigène de classe I par le CIRC), gastrite atrophique auto-immune (Biermer), gastrectomie partielle ancienne, tabac, alimentation salée et fumée pauvre en fruits, antécédent familial au premier degré, prédispositions génétiques (cancer gastrique diffus héréditaire par mutation de CDH1, syndrome de Lynch, polypose adénomateuse familiale).",
    CDU, saisie=multiple("+Helicobacter pylori", "+Gastrectomie partielle ancienne", "+Mutation de CDH1", "Consommation de café", "Végétarisme")))
C(Carte("estm-i3-dec1", "303-08", "signes", "Cancer gastrique : découverte", "match", 3,
    "Associer chaque signe au cancer gastrique",
    ["Appariement"],
    ["Estomac", "Cancer"],
    "Découverte",
    "Circonstances de découverte du cancer gastrique : épigastralgies, dégoût de la viande, altération de l’état général, vomissements (sténose antro-pylorique), anémie ; métastases : ganglion de Troisier, nodule de Sœur Marie-Joseph (ombilical), tumeur de Krukenberg (métastases ovariennes d’un adénocarcinome à cellules en bague à chaton) ; syndrome paranéoplasique cutané : acanthosis nigricans malin.",
    CDU, saisie=appariement(("Nodule ombilical", "Sœur Marie-Joseph"), ("Métastase ovarienne", "Tumeur de Krukenberg"), ("Acanthosis nigricans", "Syndrome paranéoplasique"), ("Vomissements alimentaires", "Sténose antro-pylorique"))))

# --- couverture 2026-12 (vague 42) ---
C(Carte("estm-j3-exa1", "303-09", "signes", "Cancer de l’estomac : examen clinique", "multiple", 2,
    "Cancer gastrique : éléments de l’examen clinique ?",
    ["Ganglion sus-claviculaire gauche", "Examen gynécologique", "Toucher rectal"],
    ["Estomac", "Cancer"],
    "Examen",
    "Examen clinique : évaluer l’état général (perte de poids, performance status), masse épigastrique, hépatomégalie, ascite (carcinose), ganglion de Troisier sus-claviculaire gauche, toucher rectal (carcinose du cul-de-sac de Douglas) et un examen gynécologique (métastase ovarienne, tumeur de Krukenberg).",
    TNCD, saisie=multiple("+Ganglion sus-claviculaire gauche", "+Examen gynécologique", "+Toucher rectal", "Signe de Murphy", "Réflexe achilléen")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("estm-k3-endo1", "303-11", "imagerie", "Cancer gastrique : examens", "order", 2,
    "Cancer gastrique : remettre les examens dans l’ordre",
    ["Ordre"],
    ["Estomac", "Endoscopie"],
    "Bilan",
    "1) Endoscopie œsogastroduodénale avec biopsies multiples de toute lésion suspecte (tout ulcère gastrique est biopsié et contrôlé jusqu’à cicatrisation) ; 2) scanner thoraco-abdomino-pelvien (métastases ; il détecte mal une carcinose péritonéale débutante) ; 3) écho-endoscopie pour les tumeurs superficielles ; cœlioscopie ± cytologie péritonéale ; le TEP n’est pas systématique.",
    TNCD, saisie=ordre("Endoscopie avec biopsies", "Scanner thoraco-abdomino-pelvien", "Écho-endoscopie si tumeur superficielle")))
C(Carte("estm-k3-hist1", "303-07", "maladies", "Cancer gastrique : histologie et évolution", "truefalse", 2,
    "Histologie et évolution du cancer gastrique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Estomac", "Cancer"],
    "Lauren",
    "Adénocarcinome dans 90 % des cas ; classification de Lauren : l’adénocarcinome intestinal a un meilleur pronostic, le diffus est souvent un cancer gastrique à cellules indépendantes (« bague à chaton », linite, mauvais pronostic) ; extension pariétale, aux organes voisins, lymphatique (ganglion de Troisier), hématogène (foie) et par voie péritonéale (carcinose, Krukenberg).",
    TNCD, saisie=vrai_faux("V Cellules en bague à chaton : mauvais pronostic | Cellules en bague à chaton : bon pronostic", "V Type intestinal : meilleur pronostic | Type intestinal : pire pronostic", "F Extension péritonéale exceptionnelle | Extension péritonéale fréquente")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("estm-n3-fdr1", "303-03", "etiologies", "Cancer de l’estomac : facteurs de risque", "multiple", 2,
    "Adénocarcinome de l’estomac : quels facteurs de risque ?",
    ["Helicobacter pylori", "Maladie de Biermer", "Syndrome de Lynch", "Gastrectomie partielle ancienne"],
    ["Estomac", "Cancer"],
    "Facteurs",
    "Facteurs de risque : Helicobacter pylori (classé cancérigène de classe I par le CIRC), gastrite atrophique auto-immune (Biermer), gastrectomie partielle ancienne, alimentation riche en sel et fumée pauvre en fruits et légumes, tabac ; prédispositions génétiques : antécédent familial au premier degré, syndrome de Lynch, polypose adénomateuse familiale, mutation CDH1.",
    TNCD, saisie=multiple("+Helicobacter pylori", "+Maladie de Biermer", "+Syndrome de Lynch", "+Gastrectomie partielle ancienne", "Prise d’IPP au long cours", "Régime riche en fruits et légumes")))
C(Carte("estm-n3-exa1", "303-09", "signes", "Cancer gastrique : examen clinique", "multiple", 2,
    "Cancer de l’estomac : éléments de l’examen clinique ?",
    ["Ganglion de Troisier", "Masse épigastrique", "Ascite", "Perte de poids"],
    ["Estomac", "Métastases"],
    "Examen",
    "Examen clinique : évaluer l’état général (perte de poids, OMS), masse épigastrique, hépatomégalie métastatique, ascite (carcinose), ganglion de Troisier (sus-claviculaire gauche), toucher rectal (carcinose du cul-de-sac de Douglas), métastase ovarienne (tumeur de Krukenberg) chez la femme.",
    CDU, saisie=multiple("+Ganglion de Troisier", "+Masse épigastrique", "+Ascite", "+Perte de poids", "Splénomégalie isolée", "Ictère cutanéo-muqueux constant")))
C(Carte("estm-n3-endo1", "303-11", "imagerie", "Cancer gastrique : explorations", "match", 2,
    "Associer chaque examen du cancer gastrique à son intérêt",
    ["Appariement"],
    ["Estomac", "Bilan"],
    "Examens",
    "Endoscopie œsogastroduodénale avec biopsies multiples de toute lésion suspecte (un ulcère gastrique est contrôlé jusqu’à cicatrisation) ; scanner thoraco-abdomino-pelvien pour l’extension ; le scanner détecte mal une carcinose péritonéale débutante : cœlioscopie ± cytologie péritonéale avant chirurgie ; écho-endoscopie pour les petites lésions ; le TEP n’est pas systématique.",
    TNCD, saisie=appariement(("Diagnostic histologique", "Endoscopie avec biopsies"), ("Métastases hépatiques et pulmonaires", "Scanner thoraco-abdomino-pelvien"), ("Carcinose débutante", "Cœlioscopie"), ("Ulcère gastrique", "Contrôle jusqu’à cicatrisation"))))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-303-01", "303-01", "maladies", "Tumeurs de l’estomac", "unique", 5,
    "Linite gastrique : quelle cellule caractérise ce cancer ?",
    ["Cellule en bague à chaton"],
    ["Paroi rigide", "Femme jeune"],
    "Diagnostic",
    "Adénocarcinome à cellules indépendantes : infiltration de la paroi.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 303 Tumeurs de l’estomac", "https://www.snfge.org"), saisie=unique("+Cellule en bague à chaton", "Cellule de Reed-Sternberg", "Cellule de Paneth", "Cellule claire")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-303-02", "303-03", "sante-publique", "Cancer de l’estomac", "unique", 7,
    "Quel groupe sanguin augmente un peu le risque de cancer gastrique ?",
    ["A"],
    ["Forme diffuse", "Facteur mineur"],
    "Santé publique",
    "O : ulcère duodénal.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 303 Tumeurs de l’estomac", "https://www.snfge.org"), saisie=unique("+A", "O", "B", "AB négatif")))
C(Carte("v70-303-03", "303-03", "prises-en-charge", "Cancer de l’estomac", "unique", 7,
    "Porteur d’une mutation CDH1 : quelle prévention proposer ?",
    ["Gastrectomie totale"],
    ["Forme diffuse héréditaire", "Entre 20 et 30 ans"],
    "Génétique",
    "Sein : carcinome lobulaire.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 303 Tumeurs de l’estomac", "https://www.snfge.org"), saisie=unique("+Gastrectomie totale", "Coloscopie annuelle", "Aspirine", "Vagotomie")))
C(Carte("v70-303-04", "303-05", "medicaments", "Cancer de l’estomac", "unique", 7,
    "Éradication d’H. pylori sans antibiogramme : combien de jours de quadrithérapie bismuthée ?",
    ["10 jours"],
    ["Oméprazole associé", "Test 4 semaines après"],
    "Durée",
    "Trithérapie guidée : 10 jours aussi.",
    ("Malfertheiner P et al. Management of Helicobacter pylori infection: the Maastricht VI/Florence consensus report. Gut 2022;71:1724-62", "https://doi.org/10.1136/gutjnl-2022-327745"), saisie=unique("+10 jours", "3 jours", "6 semaines", "2 jours")))
C(Carte("v70-303-05", "303-10", "medicaments", "Cancer gastrique", "unique", 7,
    "Gastrectomie totale : quelle vitamine à vie ?",
    ["B12 injectable"],
    ["Facteur intrinsèque absent", "Fer également"],
    "Nutrition",
    "1 mg par mois environ.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’estomac", "https://www.snfge.org/tncd"), saisie=unique("+B12 injectable", "C orale", "A", "E")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-303-06", "303-02", "sante-publique", "Cancer de l’estomac", "unique", 7,
    "Cancer du cardia : pourquoi augmente-t-il ?",
    ["Reflux et obésité"],
    ["Distal : en baisse", "Occident"],
    "Santé publique",
    "Diagnostic souvent tardif.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 303 Tumeurs de l’estomac", "https://www.snfge.org"), saisie=unique("+Reflux et obésité", "Helicobacter", "Tuberculose et VIH", "Alcool seul")))
C(Carte("v70-303-07", "303-12", "signes", "Tumeurs de l’estomac", "unique", 7,
    "Tumeur sous-muqueuse de l’estomac, KIT positif : quel nom ?",
    ["GIST"],
    ["Cellules de Cajal", "Imatinib"],
    "Sémiologie",
    "Écho-endoscopie avec ponction.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’estomac", "https://www.snfge.org/tncd"), saisie=unique("+GIST", "Linite", "Lymphome du MALT", "Carcinoïde")))
C(Carte("v71-303-01", "303-03", "mecanismes", "Cancer gastrique familial", "unique", 8,
    "Cancer gastrique diffus héréditaire : quel gène est muté ?",
    ["CDH1"],
    ["E-cadhérine", "Cancer lobulaire du sein"],
    "Gène",
    "La mutation expose aussi au cancer lobulaire du sein. Une gastrectomie prophylactique est discutée chez l’adulte porteur.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 303 Tumeurs de l’estomac", "https://www.snfge.org"), saisie=unique("+CDH1", "BRCA1", "MLH1", "APC")))
C(Carte("v71-303-02", "303-07", "mecanismes", "Tumeur stromale", "unique", 7,
    "Tumeur stromale gastro-intestinale : quel gène est le plus souvent muté ?",
    ["KIT"],
    ["Marqueur CD117", "Réponse à l’imatinib"],
    "Gène",
    "La mutation de KIT, plus rarement de PDGFRA, active en permanence un récepteur à activité tyrosine kinase, cible de l’imatinib.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’estomac", "https://www.snfge.org/tncd"), saisie=unique("+KIT", "KRAS", "HER2", "RET")))
C(Carte("v71-303-03", "303-05", "prises-en-charge", "Vérifier que la bactérie est partie", "unique", 1,
    "Comment contrôler l’éradication d’Helicobacter, et quand ?",
    ["Test respiratoire à 4 semaines"],
    ["Urée marquée", "Arrêt des IPP deux semaines"],
    "Contrôle",
    "Les IPP doivent être arrêtés deux semaines avant.",
    ("Malfertheiner P et al. Management of Helicobacter pylori infection: the Maastricht VI/Florence consensus report. Gut 2022;71:1724-62", "https://doi.org/10.1136/gutjnl-2022-327745"), saisie=unique("+Test respiratoire à 4 semaines", "Sérologie à six mois", "Endoscopie dès l’arrêt", "Coproculture à dix jours")))
C(Carte("v71-303-04", "303-08", "signes", "Un petit bouton au nombril", "unique", 2,
    "Induration du nombril chez un malade amaigri : que signifie ce nodule de Sœur Marie-Joseph ?",
    ["Métastase ombilicale"],
    ["Cancer digestif ou ovarien", "Mauvais pronostic"],
    "Signification",
    "Il annonce une carcinose.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 303 Tumeurs de l’estomac", "https://www.snfge.org"), saisie=unique("+Métastase ombilicale", "Hernie étranglée", "Kyste sébacé", "Granulome de suture")))
C(Carte("v71-303-05", "303-08", "signes", "Des ovaires pleins d’anneaux", "unique", 3,
    "Tumeurs ovariennes bilatérales à cellules en bague à chaton : quel nom leur donner ?",
    ["Tumeur de Krukenberg"],
    ["Origine gastrique", "Fibroscopie à faire"],
    "Nom",
    "On cherche le cancer primitif dans l’estomac.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 303 Tumeurs de l’estomac", "https://www.snfge.org"), saisie=unique("+Tumeur de Krukenberg", "Tumeur de Brenner", "Tératome mature", "Tumeur de Wilms")))
C(Carte("v71-303-06", "303-08", "imagerie", "Voir et prélever", "unique", 1,
    "Homme de 65 ans, satiété précoce et ferritine basse : quel examen en premier ?",
    ["Gastroscopie avec biopsies"],
    ["Diagnostic histologique", "Bilan d’extension ensuite"],
    "Examen",
    "Le bilan d’extension vient ensuite.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 303 Tumeurs de l’estomac", "https://www.snfge.org"), saisie=unique("+Gastroscopie avec biopsies", "Scanner cérébral", "Écho-doppler", "Transit du grêle")))
C(Carte("v71-303-07", "303-03", "etiologies", "Une bactérie à éradiquer", "unique", 1,
    "Quelle infection éradicable précède la plupart des cancers gastriques ?",
    ["H. pylori"],
    ["Gastrite atrophique", "Test respiratoire à l’urée"],
    "Infection",
    "L’éradication est proposée aux apparentés au premier degré.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 303 Tumeurs de l’estomac", "https://www.snfge.org"), saisie=unique("+H. pylori", "Virus de l’hépatite C", "Candida albicans", "Clostridioides difficile")))
C(Carte("v71-303-08", "303-10", "medicaments", "Le facteur intrinsèque a disparu", "unique", 7,
    "Estomac retiré : quelle supplémentation vitaminique prévoir ?",
    ["Vitamine B12 injectable"],
    ["Anémie macrocytaire", "Neuropathie"],
    "Supplémentation",
    "Les réserves du foie durent quelques années.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’estomac", "https://www.snfge.org/tncd"), saisie=unique("+Vitamine B12 injectable", "Vitamine C orale", "Vitamine K orale", "Vitamine A injectable")))
C(Carte("v71-303-09", "303-01", "maladies", "Une bosse sous la muqueuse", "unique", 4,
    "Lésion sous-muqueuse gastrique exprimant c-KIT/CD117 : quelle nature ?",
    ["Tumeur stromale"],
    ["Imatinib", "Cellules de Cajal"],
    "Nature",
    "Elle saigne volontiers dans la lumière.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 303 Tumeurs de l’estomac", "https://www.snfge.org"), saisie=unique("+Tumeur stromale", "Adénocarcinome", "Lymphome du MALT", "Lipome")))
C(Carte("v71-303-10", "303-01", "maladies", "Un estomac de cuir", "unique", 5,
    "Paroi gastrique rigide et rétrécie : quelle cellule tumorale à la biopsie ?",
    ["Cellule en bague à chaton"],
    ["Biopsies profondes", "Noyau refoulé"],
    "Cellule",
    "La muqueuse peut sembler normale à l’endoscopie.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 303 Tumeurs de l’estomac", "https://www.snfge.org"), saisie=unique("+Cellule en bague à chaton", "Cellule de Reed-Sternberg", "Cellule caliciforme", "Cellule géante de Langhans")))
C(Carte("v71-303-11", "303-10", "biologie", "Avant de couper ou de perfuser", "unique", 6,
    "Cancer gastrique avant chimiothérapie : quel bilan sanguin de base demander ?",
    ["NFS, albumine, fonction du foie"],
    ["Anémie, dénutrition, métastases", "Créatinine aussi"],
    "Bilan",
    "Les marqueurs tumoraux ne servent pas au diagnostic.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’estomac", "https://www.snfge.org/tncd"), saisie=unique("+NFS, albumine, fonction du foie", "CA 125, AFP, hCG", "TSH, T4, cortisol", "PSA, calcitonine, LDH")))
