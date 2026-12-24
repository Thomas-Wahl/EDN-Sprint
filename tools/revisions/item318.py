"""Item 318 · Leucémie lymphoïde chronique."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SFH = ("Société française d’hématologie · Référentiel, item 318 Leucémie lymphoïde chronique", "https://sfh.hematologie.net")
IWCLL = ("iwCLL · Guidelines for diagnosis, indications for treatment of CLL (Hallek 2018), doi:10.1182/blood-2017-09-806398", "https://doi.org/10.1182/blood-2017-09-806398")

LOT = Lot(items=[318], theme={318: "hemato"}, icone={318: "droplet"}, etiquette={318: "Leucémie lymphoïde chronique"})
C = LOT.cartes.append

C(Carte("llcx-definition", "318-01", "maladies", "Définition de la LLC", "single", 1,
    "Seuil de lymphocytose B monoclonale définissant une LLC ?",
    ["≥ 5 G/L"],
    ["Monoclonale", "3 mois"],
    "Immunophénotypage",
    "La leucémie lymphoïde chronique (LLC) est une hémopathie lymphoïde B chronique définie par une lymphocytose B monoclonale sanguine ≥ 5 G/L (persistant plus de 3 mois) de petits lymphocytes matures au phénotype caractéristique. En dessous de 5 G/L sans adénopathie ni cytopénie : lymphocytose B monoclonale (MBL), qui évolue rarement. Le lymphome lymphocytique est la même maladie à expression ganglionnaire.",
    IWCLL, saisie=unique("+≥ 5 G/L", "≥ 1,5 G/L", "≥ 10 G/L", "≥ 50 G/L")))
C(Carte("llcx-clonalite", "318-02", "mecanismes", "Preuve de la clonalité", "single", 2,
    "Moyen simple de prouver la clonalité B d’une lymphocytose ?",
    ["Restriction isotypique kappa ou lambda"],
    ["Immunophénotypage", "Chaîne légère"],
    "Monotypie",
    "Le caractère clonal (prolifération issue d’une seule cellule) se prouve simplement par l’immunophénotypage des lymphocytes sanguins en cytométrie de flux : expression d’un seul type de chaîne légère d’immunoglobuline de surface (kappa ou lambda), dite restriction isotypique. Un rapport kappa/lambda équilibré évoque une lymphocytose polyclonale réactionnelle.",
    SFH, saisie=unique("+Restriction kappa ou lambda", "Myélogramme", "Électrophorèse", "Caryotype médullaire")))
C(Carte("llcx-clinique", "318-03", "signes", "Circonstances cliniques de découverte", "multi", 2,
    "Circonstances cliniques révélant une LLC ?",
    ["Adénopathies superficielles indolores"],
    ["Asymptomatique", "Hypogammaglobulinémie"],
    "Adénopathies",
    "La LLC est le plus souvent découverte fortuitement sur un hémogramme chez un sujet de plus de 60 ans asymptomatique. Circonstances cliniques : polyadénopathies superficielles bilatérales, symétriques, indolores, splénomégalie, infections récidivantes (hypogammaglobulinémie), complications auto-immunes (anémie hémolytique auto-immune, thrombopénie immunologique), plus rarement signes généraux ou syndrome tumoral volumineux.",
    SFH, saisie=multiple("+Polyadénopathies indolores", "+Splénomégalie", "+Infections récidivantes", "+Anémie hémolytique auto-immune", "Douleurs osseuses lytiques", "Hypercalcémie")))
C(Carte("llcx-biologie", "318-04", "biologie", "Circonstances biologiques de découverte", "truefalse", 1,
    "Vrai ou faux sur l’hémogramme d’une LLC ?",
    ["Hyperlymphocytose de petits lymphocytes"],
    ["Ombres de Gumprecht", "Examen au microscope"],
    "Frottis",
    "Hémogramme : hyperlymphocytose isolée, souvent découverte fortuitement, faite de petits lymphocytes matures, à chromatine mottée ; frottis avec nombreuses ombres de Gumprecht (cellules écrasées). Anémie ou thrombopénie : soit insuffisance médullaire par envahissement (stade avancé), soit mécanisme auto-immun (test de Coombs, réticulocytes). Hypogammaglobulinémie fréquente à l’électrophorèse, parfois pic monoclonal de faible taux.",
    SFH, saisie=vrai_faux("V Les ombres de Gumprecht sont fréquentes au frottis | Les ombres de Gumprecht sont exceptionnelles au frottis", "V Une hypogammaglobulinémie est fréquente | Une hypergammaglobulinémie polyclonale est fréquente", "F Les lymphocytes sont des blastes | Les lymphocytes sont matures", "F Une anémie est due à l’envahissement médullaire par principe | Une anémie peut être auto-immune")))
C(Carte("llcx-confirmation", "318-05", "biologie", "Confirmation du diagnostic de LLC", "multi", 2,
    "Examens confirmant et caractérisant une LLC ?",
    ["Immunophénotypage avec score de Matutes"],
    ["CD5", "Myélogramme inutile"],
    "Immunophénotype",
    "Diagnostic par immunophénotypage sanguin : lymphocytes B (CD19, CD20 faible) coexprimant CD5 et CD23, immunoglobulines de surface et CD79b faibles, FMC7 négatif ; score de Matutes ≥ 4 sur 5 (une valeur de 3 doit faire discuter un autre lymphome, notamment du manteau, avec recherche de cycline D1 ou de la translocation t(11;14)). Le myélogramme et la biopsie ganglionnaire ne sont pas nécessaires au diagnostic. Avant traitement : FISH (délétion 17p), mutation TP53, statut mutationnel IGHV.",
    IWCLL, saisie=multiple("+Immunophénotypage lymphocytaire", "+Score de Matutes", "+Recherche de délétion 17p avant traitement", "Myélogramme", "Biopsie ganglionnaire")))
C(Carte("llcx-traitement", "318-06", "prises-en-charge", "Principes du traitement de la LLC", "truefalse", 2,
    "Vrai ou faux sur le traitement de la LLC ?",
    ["Pas de traitement au stade A"],
    ["Binet", "Maladie active"],
    "Abstention",
    "Classification de Binet : A (moins de 3 aires lymphoïdes), B (3 aires ou plus), C (hémoglobine inférieure à 100 g/L ou plaquettes inférieures à 100 G/L). Pas de traitement aux stades A et B non évolutifs (surveillance) ; traitement au stade C ou en cas de maladie active (symptômes généraux, syndrome tumoral volumineux ou symptomatique, temps de doublement lymphocytaire inférieur à 6 mois, cytopénie autoimmune résistante). Traitements actuels : thérapies ciblées (inhibiteurs de BTK, vénétoclax associé à un anti-CD20). Prévention des infections : vaccinations (pneumocoque, grippe, COVID), immunoglobulines si infections répétées avec hypogammaglobulinémie.",
    IWCLL, saisie=vrai_faux("V Un stade A non évolutif est surveillé | Un stade A non évolutif est traité d’emblée", "V Les vaccinations font partie de la prise en charge | Les vaccinations sont contre-indiquées", "F Tout patient est traité dès le diagnostic | Un patient n’est pas toujours traité dès le diagnostic", "F Le vaccin contre le zona vivant atténué est recommandé | Le vaccin recombinant contre le zona est recommandé")))
C(Carte("llcx-ancien", "318-06", "methodologie", "Traitement de la LLC : avant et maintenant", "sort", 3,
    "Traitement historique ou traitement actuel de première ligne de la LLC ?",
    ["Chlorambucil : historique"],
    ["Chimio-immunothérapie", "Inhibiteurs de BTK"],
    "Thérapies ciblées",
    "Historiquement : chlorambucil (sujet âgé fragile), puis chimio-immunothérapie FCR (fludarabine, cyclophosphamide, rituximab) chez le sujet jeune en forme. Depuis le début des années 2020, la première ligne repose sur les thérapies ciblées : inhibiteurs de la tyrosine kinase de Bruton (ibrutinib, acalabrutinib, zanubrutinib) en continu, ou vénétoclax associé à l’obinutuzumab (durée fixe), en particulier en cas de délétion 17p ou mutation TP53, pour lesquelles la chimiothérapie est inefficace. Les référentiels anciens citent encore le FCR.",
    IWCLL, saisie=tri("Historique", "Actuel", a=["Chlorambucil", "Fludarabine, cyclophosphamide, rituximab"], b=["Inhibiteur de BTK", "Vénétoclax et obinutuzumab"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "llcx-definition": "edn-318-01-v58",
    "llcx-clonalite": "lot-318-02",
    "llcx-clinique": "lot-318-03",
    "llcx-biologie": "lot-318-04",
    "llcx-confirmation": "lot-318-05",
    "llcx-traitement": "lot-318-06"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("llcx-w-def", "318-01", "maladies", "Définition de la LLC", "single", 6,
    "LLC : nature de la prolifération ?",
    ["Lymphocytes B matures"],
    ["Clonale", "CD5+", "Sang et moelle"],
    "Lignée",
    "LLC : hémopathie lymphoïde chronique, prolifération clonale de petits lymphocytes B matures CD5+, CD23+, dans le sang, la moelle et les organes lymphoïdes ; lymphocytose B monoclonale ≥ 5 G/L.",
    SFH, saisie=unique("+Lymphocytes B matures", "Lymphocytes T cytotoxiques", "Blastes myéloïdes", "Plasmocytes sécrétant une immunoglobuline monoclonale")))
C(Carte("llcx-w-clin", "318-03", "signes", "Circonstances cliniques", "single", 6,
    "LLC : circonstance de découverte la plus fréquente ?",
    ["Hémogramme systématique"],
    ["Fortuit", "Asymptomatique", "Bilan"],
    "Découverte fortuite",
    "LLC : découverte fortuite sur hémogramme dans ≈ 80 % des cas ; sinon polyadénopathie, splénomégalie, infections, cytopénie auto-immune, signes généraux.",
    IWCLL, saisie=unique("+Hémogramme systématique", "Syndrome hémorragique", "Fracture pathologique", "Insuffisance rénale")))
C(Carte("llcx-w-bio", "318-04", "biologie", "Circonstances biologiques", "single", 6,
    "LLC : aspect des lymphocytes sur le frottis ?",
    ["Petits lymphocytes, ombres de Gumprecht"],
    ["Cellules fragiles", "Frottis", "Noyaux écrasés"],
    "Artefact du frottis",
    "Frottis de LLC : petits lymphocytes d’aspect mature, à chromatine mottée, avec nombreuses ombres de Gumprecht (cellules écrasées). Confirmation par immunophénotypage (score de Matutes).",
    SFH, saisie=unique("+Petits lymphocytes, ombres de Gumprecht", "Grands lymphocytes à corps d’Auer", "Tricholeucocytes", "Plasmocytes en rouleaux")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("llcx-s-cli1", "318-03", "signes", "Complications auto-immunes", "single", 6,
    "LLC : complication auto-immune hématologique classique ?",
    ["Hémolyse à Coombs positif"],
    ["Coombs", "Auto-anticorps", "Hémolyse"],
    "Circonstances",
    "LLC : souvent découverte fortuitement sur un hémogramme chez un sujet de plus de 60 ans asymptomatique ; sinon adénopathies, splénomégalie, syndrome tumoral volumineux, infections, cytopénies auto-immunes (anémie hémolytique, thrombopénie immunologique).",
    SFH, saisie=unique("+Hémolyse à Coombs positif", "Anémie de Biermer", "Thalassémie", "Sphérocytose héréditaire")))
C(Carte("llcx-s-cli2", "318-03", "signes", "Infections et LLC", "single", 5,
    "LLC : mécanisme principal des infections à répétition ?",
    ["Hypogammaglobulinémie"],
    ["Immunité humorale", "Encapsulés", "Immunoglobulines"],
    "Circonstances",
    "Les infections récidivantes (bactéries encapsulées, zona) sont fréquentes dans la LLC du fait d’une hypogammaglobulinémie ; elles peuvent révéler la maladie.",
    SFH, saisie=unique("+Hypogammaglobulinémie", "Neutropénie profonde", "Splénectomie chirurgicale", "Asplénie fonctionnelle")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("llcx-j-def1", "318-01", "biologie", "LLC : phénotype", "single", 5,
    "LLC : score immunophénotypique caractéristique ?",
    ["Score de Matutes ≥ 4"],
    ["CD5", "Cytométrie", "Phénotype"],
    "Diagnostic",
    "LLC : lymphocytose B monoclonale ≥ 5 G/L de petits lymphocytes matures au phénotype caractéristique (CD5+, CD23+, score de Matutes ≥ 4) ; le lymphome lymphocytique est la même maladie à expression ganglionnaire.",
    IWCLL, saisie=unique("+Score de Matutes ≥ 4", "Score de Matutes 0", "Score de Sokal", "Score IPI")))
C(Carte("llcx-j-def2", "318-01", "biologie", "Frottis : ombres de Gumprecht", "single", 6,
    "LLC : anomalie typique du frottis sanguin ?",
    ["Ombres de Gumprecht"],
    ["Lymphocytes écrasés", "Frottis", "Fragilité"],
    "Frottis",
    "Le frottis de LLC montre des petits lymphocytes matures et des noyaux écrasés (ombres de Gumprecht).",
    SFH, saisie=unique("+Ombres de Gumprecht", "Corps d’Auer", "Schizocytes abondants", "Hématies en rouleaux")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("llcx-b-bio2", "318-04", "biologie", "Ombres de Gumprecht", "single", 4,
    "Ombres de Gumprecht : définition ?",
    ["Cellules écrasées"],
    ["Fragilité", "Frottis"],
    "Terme",
    "Les ombres de Gumprecht sont des lymphocytes fragiles écrasés lors de l’étalement, typiques de la LLC.",
    SFH, saisie=unique("+Cellules écrasées", "Inclusions dans les hématies", "Plaquettes géantes", "Blastes en mitose")))
C(Carte("llcx-b-bio3", "318-04", "biologie", "Cytopénies de la LLC", "multiple", 5,
    "LLC : mécanismes d’une anémie ?",
    ["Envahissement médullaire", "Hémolyse auto-immune"],
    ["Stade avancé", "Coombs"],
    "Mécanismes",
    "Une cytopénie au cours de la LLC traduit soit un stade avancé (envahissement médullaire, Binet C), soit un mécanisme auto-immun (AHAI à Coombs positif, PTI).",
    IWCLL, saisie=multiple("+Envahissement médullaire", "+Hémolyse auto-immune", "Carence en vitamine C", "Hypersplénisme portal")))
C(Carte("llcx-b-bio4", "318-04", "biologie", "Protéines dans la LLC", "single", 5,
    "LLC : anomalie à l’électrophorèse des protides ?",
    ["Hypogammaglobulinémie"],
    ["Infections", "Pic"],
    "Électrophorèse",
    "La LLC s’accompagne souvent d’une hypogammaglobulinémie (risque infectieux), parfois d’un pic monoclonal de faible taux.",
    SFH, saisie=unique("+Hypogammaglobulinémie", "Hypergammaglobulinémie polyclonale", "Bloc bêta-gamma", "Hyperalbuminémie")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("llcx-t-dia1", "318-05", "biologie", "Diagnostic de la LLC", "truefalse", 4,
    "Diagnostic d’une leucémie lymphoïde chronique : vrai ou faux ?",
    ["Évaluer"],
    ["Matutes", "Immunophénotypage"],
    "Diagnostic",
    "Diagnostic par immunophénotypage sanguin : lymphocytose B monoclonale ≥ 5 G/L, CD5+, CD23+, CD20 faible, immunoglobuline de surface faible ; score de Matutes 4-5 (une valeur de 3 doit faire discuter un autre lymphome, avec recherche de la translocation t(11;14) du lymphome du manteau). Myélogramme et biopsie ganglionnaire ne sont pas nécessaires au diagnostic. Pronostic : del(17p)/TP53, statut mutationnel IGHV.",
    IWCLL, saisie=vrai_faux("V Myélogramme inutile au diagnostic | Myélogramme indispensable", "V Matutes à 3 : discuter un autre lymphome | Matutes à 3 : LLC certaine", "V CD20 faible | CD20 très fort")))
C(Carte("llcx-t-dia2", "318-05", "biologie", "Immunophénotype de la LLC", "multiple", 4,
    "LLC : marqueurs typiques ?",
    ["CD5+", "CD23+", "CD20 faible"],
    ["Matutes", "B monoclonal"],
    "Diagnostic",
    "Phénotype : CD19+, CD5+, CD23+, CD20 faible, immunoglobuline de surface faible, FMC7 −, CD79b faible.",
    IWCLL, saisie=multiple("+CD5+", "+CD23+", "+CD20 faible", "CD10+", "FMC7 fort")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("llcx-i-trt1", "318-06", "medicaments", "LLC : indication de traitement", "multiple", 5,
    "LLC : critères de mise en traitement ?",
    ["Temps de doublement lymphocytaire < 6 mois", "Anémie ou thrombopénie par envahissement", "Symptômes B", "Syndrome tumoral volumineux"],
    ["Binet", "Abstention"],
    "Indications",
    "LLC : abstention-surveillance dans les formes asymptomatiques (Binet A, B). Traitement si maladie active (iwCLL) : temps de doublement lymphocytaire inférieur à 6 mois, insuffisance médullaire (Binet C), symptômes B, syndrome tumoral volumineux ou symptomatique, cytopénie auto-immune résistante.",
    IWCLL, saisie=multiple("+Temps de doublement lymphocytaire < 6 mois", "+Anémie ou thrombopénie par envahissement", "+Symptômes B", "+Syndrome tumoral volumineux", "Lymphocytose isolée à 15 G/L", "Stade A de Binet asymptomatique")))
C(Carte("llcx-i-trt2", "318-06", "medicaments", "LLC : première ligne", "multiple", 5,
    "LLC à traiter : options de première ligne actuelles ?",
    ["Inhibiteur de BTK", "Vénétoclax associé à un anti-CD20", "Immunoglobulines si infections répétées", "Thérapies ciblées sans chimiothérapie"],
    ["Bruton", "BCL-2"],
    "Première ligne",
    "Depuis le début des années 2020, la première ligne repose sur les thérapies ciblées : inhibiteurs de la tyrosine kinase de Bruton (ibrutinib, acalabrutinib, zanubrutinib) en continu ou vénétoclax (anti-BCL-2) associé à un anti-CD20 en durée fixe. Immunoglobulines si infections répétées avec hypogammaglobulinémie ; vaccinations.",
    SFH, saisie=multiple("+Inhibiteur de BTK", "+Vénétoclax associé à un anti-CD20", "+Immunoglobulines si infections répétées", "+Thérapies ciblées sans chimiothérapie", "Allogreffe en première ligne", "Splénectomie de principe")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("llcx-l-clo1", "318-02", "biologie", "Clonalité de la LLC", "truefalse", 3,
    "Leucémie lymphoïde chronique : clonalité, vrai ou faux ?",
    ["Évaluer"],
    ["Lymphocytes", "Cytométrie"],
    "Clonalité",
    "Le caractère clonal (prolifération issue d’une seule cellule) se prouve simplement par l’immunophénotypage des lymphocytes sanguins en cytométrie de flux : expression d’un seul type de chaîne légère d’immunoglobuline de surface (kappa ou lambda), CD5+, CD23+, score de Matutes ≥ 4.",
    IWCLL, saisie=vrai_faux("V Un type de chaîne légère exprimé | Les deux types de chaînes légères exprimés", "V Prouvée sur le sang | Prouvée par myélogramme exigé", "V Issue d’une cellule unique | Issue de nombreuses cellules")))
C(Carte("llcx-l-clo2", "318-02", "biologie", "Examen de la clonalité", "unique", 3,
    "Lymphocytose chronique : examen simple prouvant la clonalité ?",
    ["Immunophénotypage sanguin"],
    ["Lymphocytes", "Chaînes légères"],
    "Examen",
    "L’immunophénotypage des lymphocytes sanguins en cytométrie de flux prouve la clonalité B (restriction isotypique kappa ou lambda) et calcule le score de Matutes ; le myélogramme n’est pas nécessaire au diagnostic de LLC.",
    SFH, saisie=unique("+Immunophénotypage sanguin", "Myélogramme", "Biopsie ganglionnaire", "Électrophorèse des protéines")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("llcx-p-def2", "318-01", "maladies", "LLC et lymphome lymphocytique", "truefalse", 3,
    "Leucémie lymphoïde chronique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Lymphocytes", "Frottis"],
    "Définition",
    "Le frottis de LLC montre des petits lymphocytes matures avec ombres de Gumprecht ; le lymphome lymphocytique est la même maladie à expression ganglionnaire ; en dessous de 5 G/L sans adénopathie ni cytopénie : MBL.",
    SFH, saisie=vrai_faux("V Petits lymphocytes matures | Blastes nombreux", "V Lymphome lymphocytique : même maladie | Lymphome lymphocytique : maladie distincte", "V Sous 5 G/L isolé : MBL | Sous 5 G/L isolé : LLC")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("llcx-r2-cir1", "318-03", "signes", "LLC : circonstances de découverte", "truefalse", 2,
    "Découverte d’une LLC : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Lymphocytes", "Sujet âgé"],
    "Circonstances",
    "La LLC est le plus souvent découverte fortuitement sur un hémogramme (hyperlymphocytose) chez un sujet de plus de 60 ans asymptomatique ; plus rarement syndrome tumoral (adénopathies, splénomégalie), complications auto-immunes (anémie hémolytique, thrombopénie immunologique), infections à bactéries encapsulées, plus rarement signes généraux.",
    SFH, saisie=vrai_faux("V Découverte fortuite fréquente | Découverte fortuite exceptionnelle", "V Après 60 ans le plus souvent | Avant 30 ans le plus souvent", "V Anémie hémolytique auto-immune | Polyglobulie auto-immune")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("llcx-c3-inf1", "318-03", "complications", "LLC : infections", "multiple", 2,
    "LLC : complications infectieuses et auto-immunes ?",
    ["Infections à bactéries encapsulées", "Anémie hémolytique auto-immune", "Thrombopénie immunologique"],
    ["Lymphocytes", "Infection"],
    "Complications",
    "Circonstances cliniques de la LLC : souvent découverte fortuitement sur un hémogramme ; adénopathies superficielles indolores, splénomégalie, syndrome tumoral volumineux, plus rarement signes généraux ; complications qui peuvent révéler la maladie : infections à bactéries encapsulées (hypogammaglobulinémie), anémie hémolytique auto-immune, thrombopénie immunologique.",
    SFH, saisie=multiple("+Infections à bactéries encapsulées", "+Anémie hémolytique auto-immune", "+Thrombopénie immunologique", "Polyglobulie", "Hypercalcémie")))
C(Carte("llcx-c3-mbl1", "318-01", "seuils", "Lymphocytose B monoclonale", "unique", 3,
    "Clone B < 5 G/L sans adénopathie ni cytopénie : diagnostic ?",
    ["Lymphocytose B monoclonale"],
    ["Lymphocytes", "Clone"],
    "Diagnostic",
    "LLC : lymphocytose B monoclonale ≥ 5 G/L, persistant plus de 3 mois, petits lymphocytes matures, ombres de Gumprecht (des noyaux écrasés), score de Matutes ≥ 4 ; en dessous de 5 G/L sans adénopathie ni cytopénie : lymphocytose B monoclonale (MBL), qui évolue rarement en LLC.",
    IWCLL, saisie=unique("+Lymphocytose B monoclonale", "Leucémie lymphoïde chronique", "Lymphome du manteau", "Leucémie aiguë lymphoblastique")))
C(Carte("llcx-c3-cyt1", "318-04", "biologie", "LLC : cytopénie", "multiple", 3,
    "LLC avec anémie : mécanismes à distinguer ?",
    ["Envahissement médullaire", "Hémolyse auto-immune", "Toxicité thérapeutique"],
    ["Anémie", "LLC"],
    "Mécanismes",
    "Une cytopénie au cours de la LLC traduit soit un stade avancé (envahissement médullaire), soit une cause auto-immune (AHAI à Coombs positif, PTI), soit une toxicité des traitements ; test de Coombs, réticulocytes ; électrophorèse : hypogammaglobulinémie, parfois pic monoclonal de faible taux ; frottis : petits lymphocytes à chromatine mottée.",
    SFH, saisie=multiple("+Envahissement médullaire", "+Hémolyse auto-immune", "+Toxicité thérapeutique", "Carence en vitamine C", "Hémochromatose")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("llcx-e3-clo1", "318-02", "biologie", "LLC : score de Matutes", "unique", 2,
    "Immunophénotypage d’une LLC : score diagnostique ?",
    ["Score de Matutes"],
    ["Sang", "Lymphocyte"],
    "Score",
    "LLC : prolifération clonale de lymphocytes B matures ; clonalité prouvée par l’immunophénotypage sanguin (restriction isotypique kappa ou lambda des immunoglobulines de surface) ; diagnostic : lymphocytose B monoclonale > 5 G/L, score de Matutes ≥ 4 (CD5+, CD23+, FMC7-, CD79b faible, Ig de surface faible) ; frottis : ombres de Gumprecht.",
    SFH, saisie=unique("+Score de Matutes", "Score de Binet", "Score de Sokal", "Index de Karnofsky")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("llcx-i3-def1", "318-01", "biologie", "LLC : définition", "truefalse", 2,
    "Seuil, durée et phénotype de la lymphocytose de LLC : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sang", "Lymphocytes"],
    "Définition",
    "LLC : hémopathie lymphoïde B chronique définie par une lymphocytose B monoclonale sanguine ≥ 5 G/L persistant plus de 3 mois ; frottis : petits lymphocytes matures, noyaux écrasés (ombres de Gumprecht) ; immunophénotype CD5+ CD23+ (score de Matutes) ; en dessous de 5 G/L sans adénopathie ni cytopénie : lymphocytose B monoclonale, qui évolue rarement.",
    SFH, saisie=vrai_faux("V Seuil de lymphocytose B ≥ 5 G/L | Seuil de lymphocytose B ≥ 50 G/L", "V Phénotype CD5+ CD23+ | Phénotype CD5− CD23−", "F Lymphocytose transitoire de quelques jours | Lymphocytose persistant plus de 3 mois")))
C(Carte("llcx-i3-cyt1", "318-04", "biologie", "LLC : cytopénies", "multiple", 3,
    "LLC avec anémie : mécanismes possibles ?",
    ["Envahissement médullaire", "AHAI à Coombs positif", "Toxicité des traitements"],
    ["Sang", "Lymphocytes"],
    "Cytopénie",
    "LLC souvent découverte fortuitement sur un hémogramme ; une cytopénie traduit soit un stade avancé (envahissement médullaire), soit une cause auto-immune (AHAI à Coombs positif, PTI), soit une toxicité des traitements ; test de Coombs systématique ; parfois pic monoclonal de faible taux, hypogammaglobulinémie.",
    SFH, saisie=multiple("+Envahissement médullaire", "+AHAI à Coombs positif", "+Toxicité des traitements", "Carence en vitamine C", "Hémochromatose")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("llcx-n3-def1", "318-01", "biologie", "LLC : définition", "unique", 2,
    "Leucémie lymphoïde chronique : seuil de lymphocytose B clonale ?",
    ["≥ 5 G/L"],
    ["Lymphocytes", "Sang"],
    "Définition",
    "La LLC se définit par une lymphocytose B clonale ≥ 5 G/L persistante ; le frottis montre des petits lymphocytes matures avec ombres de Gumprecht (noyaux écrasés) ; immunophénotypage : score de Matutes ≥ 4 ; en dessous de 5 G/L sans adénopathie ni cytopénie : lymphocytose B monoclonale, qui évolue rarement vers une LLC.",
    SFH, saisie=unique("+≥ 5 G/L", "≥ 1 G/L", "≥ 10 G/L", "≥ 30 G/L")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-318-01", "318-03", "signes", "LLC", "unique", 7,
    "LLC : quel aspect des ganglions ?",
    ["Symétriques, fermes, indolores"],
    ["Toutes les aires", "Splénomégalie"],
    "Sémiologie",
    "Asymétrie brutale : Richter.",
    ("Société française d’hématologie · Référentiel, item 318 Leucémie lymphoïde chronique", "https://sfh.hematologie.net"), saisie=unique("+Symétriques, fermes, indolores", "Unique et pierreux", "Douloureux et rouge", "Fistulisé")))
C(Carte("v70-318-02", "318-03", "complications", "LLC", "unique", 7,
    "LLC : comment nomme-t-on sa transformation en lymphome agressif ?",
    ["Syndrome de Richter"],
    ["Ganglion qui grossit vite", "LDH élevés"],
    "Complication",
    "TEP puis biopsie.",
    ("Société française d’hématologie · Référentiel, item 318 Leucémie lymphoïde chronique", "https://sfh.hematologie.net"), saisie=unique("+Syndrome de Richter", "Syndrome d’Evans", "Syndrome de Sézary", "Crise blastique")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-318-03", "318-06", "sante-publique", "LLC", "unique", 7,
    "LLC stade A de Binet sans signe actif : quelle conduite ?",
    ["Surveillance"],
    ["Hémogramme tous les 6-12 mois", "Vaccins"],
    "Santé publique",
    "Traiter si maladie active.",
    ("iwCLL · Guidelines for diagnosis, indications for treatment of CLL (Hallek 2018), doi:10.1182/blood-2017-09-806398", "https://doi.org/10.1182/blood-2017-09-806398"), saisie=unique("+Surveillance", "Allogreffe", "Chimiothérapie immédiate", "Radiothérapie")))
C(Carte("v71-318-01", "318-03", "biologie", "Découverte d’une LLC", "unique", 5,
    "Homme de 70 ans sans symptôme, lymphocytes à 18 G/L : quelle hémopathie ?",
    ["Leucémie lymphoïde chronique"],
    ["Hyperlymphocytose durable", "Immunophénotypage"],
    "Hémopathie",
    "Le frottis montre de petits lymphocytes mûrs et des ombres de Gumprecht. L’immunophénotypage du sang suffit au diagnostic.",
    ("Société française d’hématologie · Référentiel, item 318 Leucémie lymphoïde chronique", "https://sfh.hematologie.net"), saisie=unique("+Leucémie lymphoïde chronique", "Leucémie aiguë lymphoblastique", "Maladie de Vaquez", "Maladie de Hodgkin")))
C(Carte("v71-318-02", "318-03", "signes", "Découverte de la LLC", "unique", 3,
    "Comment découvre-t-on la plupart des leucémies lymphoïdes chroniques ?",
    ["Hémogramme systématique"],
    ["Patient sans plainte", "Lymphocytose"],
    "Découverte",
    "Une hyperlymphocytose de plus de 5 G/L pendant trois mois lance le bilan.",
    ("Société française d’hématologie · Référentiel, item 318 Leucémie lymphoïde chronique", "https://sfh.hematologie.net"), saisie=unique("+Hémogramme systématique", "Fracture spontanée", "Hémorragie grave", "Douleur osseuse")))
C(Carte("v71-318-03", "318-03", "mecanismes", "Infections de la LLC", "unique", 6,
    "Quel déficit de la LLC favorise les pneumonies à répétition ?",
    ["Hypogammaglobulinémie"],
    ["Bactéries encapsulées", "Vaccins, immunoglobulines"],
    "Déficit",
    "Électrophorèse des protéines au diagnostic, puis vaccination contre le pneumocoque.",
    ("Société française d’hématologie · Référentiel, item 318 Leucémie lymphoïde chronique", "https://sfh.hematologie.net"), saisie=unique("+Hypogammaglobulinémie", "Neutropénie cyclique", "Déficit en complément", "Déficit en IgE")))
C(Carte("v71-318-04", "318-03", "complications", "LLC qui s’emballe", "unique", 7,
    "Fièvre, amaigrissement, ganglion qui grossit vite dans une LLC : quel syndrome ?",
    ["Richter"],
    ["LDH élevées", "Biopsie du ganglion"],
    "Syndrome",
    "C’est la transformation en lymphome diffus à grandes cellules B. Le pronostic est sombre.",
    ("Société française d’hématologie · Référentiel, item 318 Leucémie lymphoïde chronique", "https://sfh.hematologie.net"), saisie=unique("+Richter", "Lynch", "Sézary", "Evans")))
C(Carte("v71-318-05", "318-01", "biologie", "Cellules écrasées", "unique", 5,
    "Quel artéfact du frottis oriente vers une hémopathie B du sujet âgé ?",
    ["Ombres de Gumprecht"],
    ["Noyaux nus", "Plus de 5 G/L de lymphocytes"],
    "Aspect",
    "On les voit surtout dans la leucémie lymphoïde chronique.",
    ("Société française d’hématologie · Référentiel, item 318 Leucémie lymphoïde chronique", "https://sfh.hematologie.net"), saisie=unique("+Ombres de Gumprecht", "Corps d’Auer", "Corps de Jolly", "Schizocytes")))
C(Carte("v71-318-06", "318-01", "maladies", "Avant la LLC", "unique", 7,
    "Quel état sans symptôme précède la LLC ?",
    ["Lymphocytose B monoclonale"],
    ["Clone sous 5 G/L", "Aucune adénopathie"],
    "État",
    "Environ 1 à 2 % des formes à haut compte évoluent chaque année.",
    ("Société française d’hématologie · Référentiel, item 318 Leucémie lymphoïde chronique", "https://sfh.hematologie.net"), saisie=unique("+Lymphocytose B monoclonale", "Gammapathie de signification indéterminée", "Myélodysplasie", "Thrombocytémie")))
C(Carte("v71-318-07", "318-02", "biologie", "Une seule chaîne légère", "unique", 4,
    "Lymphocytes B tous porteurs de la même chaîne légère : quel argument pour un clone ?",
    ["Restriction kappa ou lambda"],
    ["Cytométrie en flux", "Rapport très déséquilibré"],
    "Argument",
    "Une population normale mêle les deux chaînes.",
    ("Société française d’hématologie · Référentiel, item 318 Leucémie lymphoïde chronique", "https://sfh.hematologie.net"), saisie=unique("+Restriction kappa ou lambda", "Rapport CD4/CD8 abaissé", "Présence de blastes", "Taux d’IgE élevé")))
C(Carte("v71-318-08", "318-02", "scores", "Cinq marqueurs, cinq points", "unique", 3,
    "CD5, CD23, FMC7, CD22 et chaînes de surface : quel score les additionne ?",
    ["Score de Matutes"],
    ["LLC si 4 ou 5", "Cytométrie"],
    "Score",
    "La classification de Binet sert ensuite au pronostic.",
    ("Société française d’hématologie · Référentiel, item 318 Leucémie lymphoïde chronique", "https://sfh.hematologie.net"), saisie=unique("+Score de Matutes", "Score de Binet", "Score de Sokal", "Score d’Ann Arbor")))
C(Carte("v71-318-09", "318-02", "biologie", "Une prise de sang suffit", "unique", 2,
    "Lymphocytose à 7 G/L depuis un an, 70 ans : quel examen ?",
    ["Immunophénotypage sanguin"],
    ["Cytométrie en flux", "Diagnostic de LLC"],
    "Examen",
    "Ni myélogramme ni biopsie ne sont nécessaires.",
    ("Société française d’hématologie · Référentiel, item 318 Leucémie lymphoïde chronique", "https://sfh.hematologie.net"), saisie=unique("+Immunophénotypage sanguin", "Myélogramme", "Biopsie ganglionnaire", "Caryotype constitutionnel")))
C(Carte("v71-318-10", "318-04", "biologie", "Des taches sur la lame", "unique", 2,
    "Frottis d’une LLC : à quoi correspondent les ombres décrites par le biologiste ?",
    ["Cellules écrasées"],
    ["Lymphocytes fragiles", "Étalement de la lame"],
    "Nature",
    "Les lymphocytes, fragiles, éclatent à l’étalement.",
    ("Société française d’hématologie · Référentiel, item 318 Leucémie lymphoïde chronique", "https://sfh.hematologie.net"), saisie=unique("+Cellules écrasées", "Plaquettes géantes", "Parasites sanguins", "Précipités de colorant")))
C(Carte("v71-318-11", "318-04", "complications", "Des infections à répétition", "unique", 2,
    "Pneumonies à répétition au cours d’une LLC : quelle anomalie des protides l’explique ?",
    ["Hypogammaglobulinémie"],
    ["Vaccins anti-pneumococciques", "Immunoglobulines substitutives"],
    "Anomalie",
    "Des perfusions d’immunoglobulines sont parfois nécessaires.",
    ("Société française d’hématologie · Référentiel, item 318 Leucémie lymphoïde chronique", "https://sfh.hematologie.net"), saisie=unique("+Hypogammaglobulinémie", "Pic des alpha-2", "Hyperalbuminémie", "Bloc bêta-gamma")))
C(Carte("v71-318-12", "318-06", "prises-en-charge", "Ne rien presser", "unique", 1,
    "42 G/L de lymphocytes monoclonaux, ni ganglion ni cytopénie : quelle attitude ?",
    ["Surveillance"],
    ["NFS tous les six mois", "Traitement si stade actif"],
    "Conduite",
    "Le traitement précoce n’allonge pas la survie.",
    ("iwCLL · Guidelines for diagnosis, indications for treatment of CLL (Hallek 2018), doi:10.1182/blood-2017-09-806398", "https://doi.org/10.1182/blood-2017-09-806398"), saisie=unique("+Surveillance", "Chimiothérapie immédiate", "Greffe de moelle", "Ibrutinib d’emblée")))
C(Carte("v71-318-13", "318-05", "biologie", "Un score sur cinq", "unique", 2,
    "LLC : quel score sanguin confirme le diagnostic ?",
    ["Le score de Matutes"],
    ["Immunophénotypage", "4 ou 5"],
    "Score",
    "Le myélogramme est inutile au diagnostic.",
    ("iwCLL · Guidelines for diagnosis, indications for treatment of CLL (Hallek 2018), doi:10.1182/blood-2017-09-806398", "https://doi.org/10.1182/blood-2017-09-806398"), saisie=unique("+Le score de Matutes", "Le score de Gleason", "Le score de Binet", "Le score IPSS")))
C(Carte("v71-318-14", "318-05", "biologie", "Le bras court du chromosome", "unique", 2,
    "LLC : quelle anomalie génétique rechercher avant tout traitement ?",
    ["Une délétion 17p"],
    ["TP53", "Résistance à la chimiothérapie"],
    "Anomalie",
    "Elle oriente vers les thérapies ciblées.",
    ("iwCLL · Guidelines for diagnosis, indications for treatment of CLL (Hallek 2018), doi:10.1182/blood-2017-09-806398", "https://doi.org/10.1182/blood-2017-09-806398"), saisie=unique("+Une délétion 17p", "Une translocation t(9;22)", "Une trisomie 21", "Une mutation JAK2")))
C(Carte("v71-318-15", "318-05", "biologie", "Présent à la surface", "unique", 2,
    "LLC : quel marqueur T est exprimé de façon typique par les lymphocytes B ?",
    ["Le CD5"],
    ["Cytométrie", "Avec CD23"],
    "Marqueur",
    "Le CD20 est faiblement exprimé.",
    ("iwCLL · Guidelines for diagnosis, indications for treatment of CLL (Hallek 2018), doi:10.1182/blood-2017-09-806398", "https://doi.org/10.1182/blood-2017-09-806398"), saisie=unique("+Le CD5", "Le CD3", "Le CD8", "Le CD4")))
C(Carte("v71-318-16", "318-03", "signes", "Sous les doigts", "unique", 7,
    "Hyperlymphocytose à 72 ans : comment sont les adénopathies palpées ?",
    ["Symétriques, fermes, indolores"],
    ["LLC", "Classification de Binet"],
    "Aspect",
    "Une masse qui grossit vite fait craindre un Richter.",
    ("Société française d’hématologie · Référentiel, item 318 Leucémie lymphoïde chronique", "https://sfh.hematologie.net"), saisie=unique("+Symétriques, fermes, indolores", "Unilatérales, dures, fixées", "Rouges, chaudes, fluctuantes", "Isolées, sus-claviculaires, pierreuses")))
