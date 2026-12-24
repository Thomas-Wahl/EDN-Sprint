"""Item 217 · Syndrome mononucléosique."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SFH = ("Société française d’hématologie · Référentiel d’hématologie, item 217 Syndrome mononucléosique", "https://sfh.hematologie.net")
PILLY = ("CMIT · E. Pilly, infections à EBV, CMV, primo-infection VIH, toxoplasmose", "https://www.infectiologie.com")

LOT = Lot(items=[217], theme={217: "hemato"}, icone={217: "droplet"}, etiquette={217: "Syndrome mononucléosique"})
C = LOT.cartes.append

C(Carte("smn-definition", "217-01", "biologie", "Définition du syndrome mononucléosique", "single", 1,
    "Comment définit-on un syndrome mononucléosique ?",
    ["Lymphocytes hyperbasophiles > 10 % des leucocytes"],
    ["Frottis", "Polymorphe"],
    "Définition",
    "Le syndrome mononucléosique est une anomalie qualitative de l’hémogramme : présence dans le sang de grandes cellules mononucléées hyperbasophiles (lymphocytes T activés, « lymphocytes stimulés »), représentant plus de 10 % des leucocytes, souvent avec hyperlymphocytose. Il traduit une réponse immunitaire T réactionnelle, le plus souvent à une infection virale. Ce n’est pas un diagnostic mais une orientation : il faut en chercher la cause.",
    SFH, saisie=unique("+Lymphocytes hyperbasophiles > 10 %", "Blastes circulants supérieurs à 20 %", "Hyperlymphocytose monomorphe de petits lymphocytes", "Monocytose supérieure à 1 G/L")))
C(Carte("smn-frottis", "217-02", "biologie", "Frottis d’un syndrome mononucléosique", "sort", 2,
    "Classez chaque aspect de frottis : syndrome mononucléosique ou leucémie aiguë ?",
    ["Cellules polymorphes hyperbasophiles → mononucléose"],
    ["Polymorphisme", "Blastes"],
    "Frottis sanguin",
    "Syndrome mononucléosique : grandes cellules à cytoplasme abondant, hyperbasophile (bleu foncé) en périphérie, festonné au contact des hématies, noyau parfois nucléolé ; population polymorphe (tous les intermédiaires avec les petits lymphocytes), sans cytopénies sévères (thrombopénie modérée possible). Leucémie aiguë : population monomorphe de blastes (haut rapport nucléocytoplasmique, chromatine fine, nucléoles), souvent avec anémie, thrombopénie et neutropénie. Le polymorphisme cellulaire est l’élément rassurant clé ; en cas de doute, avis de l’hématologiste.",
    SFH, saisie=tri("Syndrome mononucléosique", "Leucémie aiguë",
        a=["Population polymorphe", "Cytoplasme hyperbasophile festonné", "Absence de cytopénie profonde"],
        b=["Population monomorphe de blastes", "Chromatine fine nucléolée", "Pancytopénie associée"])))
C(Carte("smn-frottis-photo", "217-03", "biologie", "Reconnaître des lymphocytes hyperbasophiles", "single", 2,
    "Grands lymphocytes à cytoplasme bleu foncé, bord festonné sur les hématies : interprétation ?",
    ["Lymphocytes activés d’un syndrome mononucléosique"],
    ["Hyperbasophile", "Festonné"],
    "Frottis en image",
    "Sur un frottis coloré au May-Grünwald-Giemsa, des grandes cellules lymphoïdes au cytoplasme abondant, bleu foncé surtout en périphérie, venant « mouler » les hématies voisines (bord festonné), avec un noyau irrégulier, au sein d’une population variée, correspondent à des lymphocytes T activés (cellules mononucléées hyperbasophiles) : aspect typique de syndrome mononucléosique, par exemple au cours d’une mononucléose infectieuse à EBV.",
    SFH, saisie=unique("+Lymphocytes activés", "Blastes de leucémie aiguë", "Plasmocytes de myélome", "Tricholeucocytes")))
C(Carte("smn-interrogatoire", "217-04", "signes", "Interrogatoire devant un syndrome mononucléosique", "multi", 1,
    "Quels éléments rechercher à l’interrogatoire devant un syndrome mononucléosique ?",
    ["Prises de risque sexuel, médicaments, contage, grossesse"],
    ["VIH", "Médicaments"],
    "Interrogatoire",
    "Interrogatoire : âge, contage (« maladie du baiser » chez l’adolescent), prises de risque sexuel ou toxicomanie intraveineuse dans les semaines précédentes (primo-infection VIH : à évoquer systématiquement), contact avec un chat ou consommation de viande peu cuite (toxoplasmose), grossesse en cours (CMV, toxoplasmose : enjeu fœtal), immunodépression, transfusion récente (CMV), prises médicamenteuses récentes (DRESS : anticonvulsivants, allopurinol, sulfamides), voyages, vaccinations, chronologie des symptômes (fièvre, angine, adénopathies, éruption).",
    PILLY, saisie=multiple("+Prise de risque sexuel récente", "+Introduction récente d’un anticonvulsivant", "+Grossesse en cours", "+Contact avec un chat", "Antécédent d’appendicectomie", "Groupe sanguin")))
C(Carte("smn-vih", "217-04", "maladies", "Primo-infection VIH devant un syndrome mononucléosique", "multi", 1,
    "Quels éléments évoquent une primo-infection VIH devant un syndrome mononucléosique ?",
    ["Fièvre, éruption, ulcérations, prise de risque"],
    ["Muqueuses", "Fenêtre sérologique"],
    "Interrogatoire",
    "La primo-infection VIH survient 2 à 6 semaines après la contamination : fièvre, angine, adénopathies, éruption maculo-papuleuse du tronc, ulcérations buccales ou génitales, myalgies, diarrhée, parfois méningite lymphocytaire ; thrombopénie, cytolyse. Diagnostic : test combiné ELISA de 4e génération (anticorps et antigène p24) et, s’il est négatif ou douteux, charge virale ARN VIH plasmatique (positive avant la séroconversion). Proposer un dépistage VIH devant tout syndrome mononucléosique.",
    PILLY, saisie=multiple("+Éruption maculo-papuleuse du tronc", "+Ulcérations buccales ou génitales", "+Rapport sexuel non protégé 3 semaines avant", "+Dépistage par test combiné et charge virale", "Sérologie VIH négative suffisant à l’exclure", "Fièvre isolée sans contexte à risque depuis 2 ans")))
C(Carte("smn-etiologies", "217-05", "germes", "Causes infectieuses et diagnostic", "match", 1,
    "Associez chaque cause de syndrome mononucléosique à son examen diagnostique.",
    ["EBV → MNI-test, sérologie VCA/EBNA"],
    ["IgM", "Charge virale"],
    "Étiologies infectieuses",
    "EBV (mononucléose infectieuse, adolescent et adulte jeune : angine, adénopathies, splénomégalie, asthénie) : MNI-test (anticorps hétérophiles) puis sérologie spécifique (IgM anti-VCA positives, anti-EBNA négatifs). CMV (adulte, fièvre prolongée, hépatite) : IgM anti-CMV, avidité des IgG. Primo-infection VIH : test combiné et charge virale. Toxoplasmose : IgM et IgG, avidité. Autres : hépatites virales, HHV-6, adénovirus, rubéole, dengue, rickettsioses. L’amoxicilline donne une éruption dans la mononucléose à EBV.",
    PILLY, saisie=appariement(("EBV", "IgM anti-VCA sans anticorps anti-EBNA"), ("CMV", "IgM anti-CMV et avidité des IgG"), ("Primo-infection VIH", "Test combiné et charge virale"), ("Toxoplasmose", "IgM et IgG anti-toxoplasme"))))
C(Carte("smn-non-infectieux", "217-06", "etiologies", "Causes non infectieuses", "multi", 2,
    "Quelles causes non infectieuses de syndrome mononucléosique connaître ?",
    ["DRESS, maladies systémiques, hémopathies"],
    ["Médicament", "Éosinophilie"],
    "Étiologies non infectieuses",
    "Causes non infectieuses : DRESS syndrome (réaction médicamenteuse avec éosinophilie et symptômes systémiques : fièvre, éruption étendue, œdème du visage, adénopathies, atteinte hépatique, 2 à 8 semaines après l’introduction d’un anticonvulsivant, de l’allopurinol, d’un sulfamide), maladies auto-immunes (lupus), réaction du greffon contre l’hôte, certaines hémopathies (lymphomes, à évoquer si persistance ou cytopénies), vaccinations récentes.",
    SFH, saisie=multiple("+DRESS sous anticonvulsivant", "+Lupus systémique", "+Lymphome", "+DRESS sous allopurinol", "Carence martiale", "Hypothyroïdie")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "smn-definition": "edn-217-01-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("smn-v-cmv", "217-05", "germes", "Causes de syndrome mononucléosique", "single", 5,
    "Syndrome mononucléosique, MNI-test négatif, fièvre prolongée sans angine : agent probable ?",
    ["Cytomégalovirus"],
    ["Herpesviridae", "IgM", "Fièvre isolée"],
    "Test rapide négatif",
    "Causes de syndrome mononucléosique : EBV (angine, adénopathies ; MNI-test, sérologie VCA IgM), CMV (fièvre prolongée isolée ; sérologie IgM, avidité), primo-infection VIH (charge virale ou Ag p24), toxoplasmose (sérologie). Toujours rechercher un VIH devant un syndrome mononucléosique.",
    PILLY, saisie=unique("+Cytomégalovirus", "Streptocoque du groupe A", "Virus de l’hépatite A", "Parvovirus B19")))
C(Carte("smn-v-def", "217-01", "biologie", "Définition du syndrome mononucléosique", "single", 5,
    "Syndrome mononucléosique : cellules caractéristiques au frottis ?",
    ["Lymphocytes hyperbasophiles"],
    ["Frottis", "Cytoplasme", "Activés"],
    "Grandes cellules",
    "Syndrome mononucléosique : présence dans le sang de lymphocytes activés, grandes cellules à cytoplasme hyperbasophile, représentant plus de 10 % des leucocytes, en général avec hyperlymphocytose. À distinguer des blastes d’une leucémie aiguë (frottis relu par un biologiste).",
    SFH, saisie=unique("+Lymphocytes hyperbasophiles", "Blastes à corps d’Auer", "Polynucléaires hypersegmentés", "Plasmocytes dystrophiques")))
C(Carte("smn-w-ebv", "217-05", "germes", "Causes de syndrome mononucléosique", "single", 6,
    "Angine, polyadénopathie, splénomégalie chez un adolescent : test diagnostique rapide ?",
    ["MNI-test"],
    ["Anticorps hétérophiles", "Adolescent", "Angine"],
    "Mononucléose infectieuse",
    "MNI à EBV : MNI-test (anticorps hétérophiles), confirmé si besoin par sérologie EBV (IgM anti-VCA, absence d’anti-EBNA). CMV : IgM CMV ; VIH : test combiné antigène p24 + anticorps.",
    PILLY, saisie=unique("+MNI-test", "Hémocultures", "Sérologie de la toxoplasmose", "Prélèvement de gorge pour streptocoque A")))
C(Carte("smn-w-def", "217-01", "biologie", "Définition du syndrome mononucléosique", "single", 6,
    "Syndrome mononucléosique : seuil de cellules mononucléées ?",
    ["Plus de 50 %"],
    ["Lymphocytes", "Monocytes", "Formule"],
    "Pourcentage",
    "Syndrome mononucléosique : augmentation des cellules mononucléées (> 50 % des leucocytes) avec plus de 10 % de lymphocytes hyperbasophiles (activés).",
    SFH, saisie=unique("+Plus de 50 %", "Plus de 20 %", "Plus de 90 %", "Plus de 5 % des leucocytes circulants")))
C(Carte("smn-w-sexe", "217-04", "signes", "Interrogatoire du syndrome mononucléosique", "single", 6,
    "Syndrome mononucléosique, rapport sexuel non protégé il y a 3 semaines : infection à éliminer ?",
    ["Primo-infection VIH"],
    ["Exposition", "Antigène p24", "Éruption"],
    "Risque sexuel",
    "Interrogatoire : prises de risque sexuel ou sanguin (VIH), contage, contact avec chats ou viande peu cuite (toxoplasmose), médicaments (DRESS), transfusion récente (CMV), voyages.",
    PILLY, saisie=unique("+Primo-infection VIH", "Toxoplasmose", "Hépatite A", "Infection à cytomégalovirus post-transfusionnelle")))
C(Carte("smn-w-medic", "217-04", "signes", "Interrogatoire du syndrome mononucléosique", "single", 6,
    "Syndrome mononucléosique, fièvre, éruption après carbamazépine : diagnostic à évoquer ?",
    ["DRESS"],
    ["Toxidermie", "Éosinophilie", "Délai"],
    "Cause médicamenteuse",
    "DRESS : éruption fébrile 2 à 8 semaines après l’introduction d’un médicament (anticonvulsivants, allopurinol, sulfamides), éosinophilie, lymphocytes activés, atteinte hépatique ou rénale.",
    PILLY, saisie=unique("+DRESS", "Rubéole", "Varicelle", "Mononucléose infectieuse à EBV")))
C(Carte("smn-w-frottis", "217-02", "biologie", "Frottis du syndrome mononucléosique", "single", 6,
    "Syndrome mononucléosique : aspect des lymphocytes au frottis ?",
    ["Polymorphes, hyperbasophiles"],
    ["Cytoplasme bleu", "Hétérogènes", "Activés"],
    "Lymphocytes activés",
    "Frottis : population polymorphe de grandes cellules à cytoplasme hyperbasophile, bord festonné au contact des hématies. Une population monomorphe de blastes doit faire évoquer une leucémie aiguë.",
    SFH, saisie=unique("+Polymorphes, hyperbasophiles", "Monomorphes, blastiques", "Petits, matures, nus", "Cellules à noyau clivé en fleur et monomorphes")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("smn-x-in1", "217-04", "etiologies", "Syndrome mononucléosique", "match", 5,
    "Syndrome mononucléosique : associe chaque élément d’interrogatoire à la cause évoquée.",
    ["Viande peu cuite : toxoplasmose"],
    ["Exposition", "Contact", "Délai"],
    "Orientation",
    "Interrogatoire d’un syndrome mononucléosique : rapport sexuel non protégé ou toxicomanie IV dans les semaines précédentes (primo-infection VIH), adolescent avec contacts salivaires (MNI, « maladie du baiser »), consommation de viande peu cuite ou contact avec des chats (toxoplasmose), médicament introduit 2 à 8 semaines avant (DRESS), transfusion ou greffe (CMV).",
    PILLY, saisie=appariement(("Viande peu cuite", "Toxoplasmose"), ("Rapport non protégé récent", "Primo-infection VIH"), ("Adolescent, contacts salivaires", "Mononucléose infectieuse"), ("Carbamazépine depuis 4 semaines", "DRESS"))))
C(Carte("smn-x-in2", "217-04", "etiologies", "Primo-infection VIH", "truefalse", 5,
    "Primo-infection VIH devant un syndrome mononucléosique : vrai ou faux ?",
    ["Vrai"],
    ["Délai", "Dépistage", "Sérologie"],
    "Pièges",
    "La primo-infection VIH survient 2 à 6 semaines après la contamination ; elle est à évoquer systématiquement devant un syndrome mononucléosique. L’antigène p24 et la charge virale sont positifs avant la séroconversion ; une méningite lymphocytaire est parfois associée.",
    PILLY, saisie=vrai_faux("V Elle survient 2 à 6 semaines après la contamination | Elle survient 6 mois après la contamination",
                         "V L’antigène p24 est positif avant la séroconversion | L’antigène p24 apparaît après la séroconversion",
                         "V Elle est à évoquer systématiquement | Elle n’est évoquée qu’en cas de toxicomanie")))
C(Carte("smn-x-in3", "217-04", "etiologies", "DRESS", "single", 5,
    "DRESS : délai typique après l’introduction du médicament ?",
    ["2 à 8 semaines"],
    ["Toxidermie", "Chronologie", "Éosinophiles"],
    "Chronologie",
    "Le DRESS est une toxidermie grave : éruption fébrile 2 à 8 semaines après l’introduction d’un médicament (carbamazépine, allopurinol, sulfamides), avec hyperéosinophilie, syndrome mononucléosique et atteinte viscérale (hépatique, rénale).",
    PILLY, saisie=unique("+2 à 8 semaines", "Moins d’une heure", "24 à 48 heures", "Plus d’un an")))
C(Carte("smn-x-in4", "217-04", "signes", "Syndrome mononucléosique", "multi", 5,
    "Syndrome mononucléosique : éléments à préciser à l’interrogatoire ?",
    ["Chronologie des symptômes", "Médicaments récents", "Prises de risque sexuel", "Toxicomanie intraveineuse"],
    ["Délai", "Ordonnance", "Expositions"],
    "Recueil",
    "Interrogatoire : chronologie des symptômes, médicaments récents, prises de risque sexuel, toxicomanie intraveineuse dans les semaines précédentes, contacts (adolescents, enfants en crèche pour le CMV), alimentation (viande peu cuite), animaux, transfusions, voyages.",
    PILLY, saisie=multiple("+Chronologie des symptômes", "+Médicaments récents", "+Prises de risque sexuel", "Allergies saisonnières", "Groupe sanguin", "Antécédents de fracture")))
C(Carte("smn-x-in5", "217-04", "biologie", "Syndrome mononucléosique", "single", 5,
    "Syndrome mononucléosique : définition cytologique ?",
    ["Lymphocytes activés hyperbasophiles"],
    ["Frottis", "Cellules", "Morphologie"],
    "Hémogramme",
    "Le syndrome mononucléosique se définit au frottis par la présence de grands lymphocytes activés hyperbasophiles (plus de 10 % des leucocytes) ; il s’accompagne souvent d’une atteinte hépatique (cytolyse modérée).",
    SFH, saisie=unique("+Lymphocytes activés hyperbasophiles", "Blastes circulants", "Polynucléaires hypersegmentés", "Schizocytes nombreux avec haptoglobine effondrée")))
C(Carte("smn-x-in6", "217-04", "etiologies", "Mononucléose infectieuse", "truefalse", 5,
    "Mononucléose à EBV, transmission et signes : vrai ou faux ?",
    ["Vrai"],
    ["Adolescent", "Salive", "Amoxicilline"],
    "Particularités",
    "La mononucléose infectieuse (EBV), « maladie du baiser » de l’adolescent, se transmet par la salive ; l’amoxicilline donne une éruption chez la plupart des patients ; atteinte hépatique fréquente.",
    PILLY, saisie=vrai_faux("V Elle se transmet par la salive | Elle se transmet par la viande peu cuite",
                         "V L’amoxicilline provoque souvent une éruption | L’amoxicilline en est le traitement",
                         "V Une cytolyse hépatique est fréquente | Le foie est épargné")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("smn-z-et1", "217-05", "etiologies", "Causes infectieuses", "multi", 5,
    "Causes infectieuses de syndrome mononucléosique ?",
    ["EBV", "CMV", "Primo-infection VIH"],
    ["Angine", "Fièvre prolongée", "Rétrovirus"],
    "Étiologies",
    "Causes : EBV (MNI-test puis sérologie VCA), CMV (fièvre prolongée isolée, sérologie IgM), primo-infection VIH (charge virale, antigène p24), toxoplasmose (sérologie).",
    PILLY, saisie=multiple("+EBV", "+CMV", "+Primo-infection VIH", "Staphylocoque doré", "Escherichia coli")))
C(Carte("smn-z-et2", "217-05", "medicaments", "Amoxicilline et EBV", "single", 5,
    "Angine traitée par amoxicilline, éruption cutanée généralisée à J5 : diagnostic à évoquer ?",
    ["Mononucléose à EBV"],
    ["Virus", "Rash", "Aminopénicilline"],
    "Piège",
    "L’amoxicilline donne une éruption maculopapuleuse dans la mononucléose à EBV, sans constituer une vraie allergie.",
    PILLY, saisie=unique("+Mononucléose à EBV", "Scarlatine streptococcique", "Rougeole", "Varicelle")))
C(Carte("smn-z-et3", "217-05", "biologie", "Primo-infection VIH", "single", 5,
    "Syndrome mononucléosique, MNI-test négatif, prise de risque récente : examen à demander ?",
    ["Test VIH avec antigène p24"],
    ["Rétrovirus", "Combiné", "Risque"],
    "Diagnostic",
    "Tout syndrome mononucléosique impose de rechercher une primo-infection VIH : test combiné anticorps + antigène p24, voire charge virale.",
    PILLY, saisie=unique("+Test VIH avec antigène p24", "Sérologie de Lyme", "Hémocultures répétées sur trois jours", "Myélogramme")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("smn-f-def1", "217-01", "mecanismes", "Syndrome mononucléosique : mécanisme", "single", 6,
    "Syndrome mononucléosique : nature des lymphocytes hyperbasophiles ?",
    ["Lymphocytes T activés"],
    ["Réaction", "Immunité"],
    "Physiopathologie",
    "Syndrome mononucléosique : anomalie qualitative de l’hémogramme, présence dans le sang de lymphocytes activés (hyperbasophiles, > 10 % des leucocytes), traduisant une réponse immunitaire T réactionnelle (EBV, CMV, VIH, toxoplasmose, médicaments).",
    SFH, saisie=unique("+Lymphocytes T activés", "Blastes leucémiques", "Plasmocytes tumoraux", "Monocytes immatures")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("smn-e-poly1", "217-02", "biologie", "Mononucléose : élément rassurant", "single", 4,
    "Frottis d’un syndrome mononucléosique : élément rassurant clé ?",
    ["Polymorphisme cellulaire"],
    ["Hémopathie", "Blastes", "Monomorphe"],
    "Élément",
    "Le polymorphisme cellulaire est l’élément rassurant clé : grands lymphocytes hyperbasophiles à bord festonné au contact des hématies, tous les intermédiaires avec les petits lymphocytes ; une population monomorphe évoque une hémopathie.",
    SFH, saisie=unique("+Polymorphisme cellulaire", "Population monomorphe", "Corps d’Auer", "Hiatus de maturation")))
C(Carte("smn-e-fest1", "217-02", "biologie", "Bord festonné", "single", 5,
    "Lymphocytes hyperbasophiles du syndrome mononucléosique : aspect du cytoplasme au contact des hématies ?",
    ["Festonné"],
    ["Frottis", "Grand lymphocyte", "Basophile"],
    "Aspect",
    "Les lymphocytes activés ont un cytoplasme hyperbasophile à bord festonné au contact des hématies.",
    SFH, saisie=unique("+Festonné", "Vacuolé", "Granuleux", "Clair")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("smn-b-nin1", "217-06", "etiologies", "DRESS", "single", 4,
    "Syndrome mononucléosique, éosinophilie, éruption sous anticonvulsivant : diagnostic ?",
    ["DRESS"],
    ["Hypersensibilité", "Carbamazépine"],
    "Toxidermie",
    "Causes non infectieuses de syndrome mononucléosique : DRESS (réaction médicamenteuse avec éosinophilie et symptômes systémiques, 2 à 8 semaines après l’introduction d’un anticonvulsivant, allopurinol…, éruption étendue, fièvre, adénopathies), maladies auto-immunes (lupus), réaction du greffon contre l’hôte, hémopathies.",
    SFH, saisie=unique("+DRESS", "Mononucléose infectieuse", "Primo-infection à CMV", "Lupus systémique")))
C(Carte("smn-b-nin2", "217-06", "etiologies", "Délai du DRESS", "single", 5,
    "DRESS : délai après le début du médicament ?",
    ["2 à 8 semaines"],
    ["Retardé", "Hypersensibilité"],
    "Délai",
    "Le DRESS survient typiquement 2 à 8 semaines après l’introduction du médicament (anticonvulsivants, allopurinol, sulfamides).",
    SFH, saisie=unique("+2 à 8 semaines", "Quelques minutes", "24 à 48 heures", "Plus d’un an")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("smn-n-fro1", "217-03", "biologie", "Lymphocytes activés", "single", 5,
    "Frottis : grandes cellules lymphoïdes, cytoplasme bleu moulant les hématies ?",
    ["Lymphocytes activés"],
    ["EBV", "Polymorphe"],
    "Cellules",
    "Sur un frottis au May-Grünwald-Giemsa, le syndrome mononucléosique montre des grandes cellules lymphoïdes au cytoplasme abondant, bleu foncé surtout en périphérie, venant mouler les hématies voisines, au sein d’une population variée (polymorphe), par exemple au cours d’une mononucléose infectieuse à EBV.",
    SFH, saisie=unique("+Lymphocytes activés", "Blastes leucémiques", "Plasmocytes dystrophiques", "Tricholeucocytes")))
C(Carte("smn-n-fro2", "217-03", "biologie", "Polymorphisme du frottis", "single", 5,
    "Syndrome mononucléosique : argument contre une leucémie aiguë ?",
    ["Population polymorphe"],
    ["Monomorphe", "Blastes"],
    "Argument",
    "Le polymorphisme des cellules lymphoïdes oriente vers une réaction (EBV, CMV, toxoplasmose, VIH) ; une population monomorphe de blastes oriente vers une leucémie aiguë.",
    SFH, saisie=unique("+Population polymorphe", "Hyperleucocytose", "Anémie associée", "Fièvre élevée")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("smn-c-eti1", "217-05", "germes", "Causes de syndrome mononucléosique", "match", 3,
    "Agent et diagnostic du syndrome mononucléosique : appariez.",
    ["Appariement"],
    ["Lymphocytes", "Sérologie"],
    "Diagnostic",
    "EBV : adulte jeune, angine, MNI-test puis sérologie EBV si besoin ; éruption sous amoxicilline sans constituer une vraie allergie. CMV : fièvre prolongée isolée, sérologie. VIH : primo-infection, antigène p24 et sérologie combinée. Toxoplasmose : adénopathies, sérologie.",
    SFH, saisie=appariement(("EBV", "Angine de l’adulte jeune"), ("CMV", "Fièvre prolongée isolée"), ("Primo-infection VIH", "Antigène p24"), ("Toxoplasmose", "Adénopathies cervicales"))))
C(Carte("smn-c-eti2", "217-05", "medicaments", "Amoxicilline et MNI", "unique", 3,
    "MNI traitée par amoxicilline, éruption : interprétation ?",
    ["Pas une vraie allergie"],
    ["Éruption", "EBV"],
    "Interprétation",
    "L’éruption sous amoxicilline au cours d’une MNI est fréquente, sans constituer une vraie allergie à la pénicilline.",
    PILLY, saisie=unique("+Pas une vraie allergie", "Allergie IgE définitive", "Syndrome de Lyell", "DRESS")))
C(Carte("smn-c-eti3", "217-05", "biologie", "Démarche du syndrome mononucléosique", "order", 3,
    "Syndrome mononucléosique : démarche diagnostique ?",
    ["MNI-test", "Sérologie EBV", "Sérologies CMV, VIH, toxoplasmose"],
    ["Lymphocytes", "Virus"],
    "Étapes",
    "MNI-test d’abord, confirmé si besoin par sérologie EBV ; si négatif, sérologie spécifique CMV, VIH (antigène p24 + anticorps), toxoplasmose.",
    SFH, saisie=ordre("MNI-test", "Sérologie EBV", "Sérologies CMV, VIH, toxoplasmose")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("smn-s2-fro1", "217-02", "biologie", "Syndrome mononucléosique : frottis", "truefalse", 3,
    "Lymphocytes du syndrome mononucléosique au frottis : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Frottis", "Lymphocytes"],
    "Cellules",
    "Syndrome mononucléosique : grandes cellules mononucléées hyperbasophiles (cytoplasme bleu foncé, renforcé en périphérie), polymorphes, avec tous les intermédiaires avec les petits lymphocytes ; thrombopénie modérée possible. Des blastes (haut rapport nucléocytoplasmique, monomorphes) imposent l’avis de l’hématologiste.",
    SFH, saisie=vrai_faux("V Cellules polymorphes | Cellules monomorphes", "V Cytoplasme bleu foncé | Cytoplasme granuleux rose", "V Blastes : avis hématologique | Blastes : banal")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("smn-u2-ni1", "217-06", "etiologies", "Syndrome mononucléosique non infectieux", "multiple", 3,
    "Causes non infectieuses de syndrome mononucléosique ?",
    ["DRESS", "Maladies auto-immunes (lupus)", "Réaction du greffon contre l’hôte", "Lymphome", "Carence martiale"],
    ["Lymphocytes", "Hyperbasophiles"],
    "Non infectieux",
    "Causes non infectieuses de syndrome mononucléosique : réaction médicamenteuse avec éosinophilie (DRESS : éruption étendue, œdème du visage, fièvre, atteinte viscérale), maladies auto-immunes (lupus), réaction du greffon contre l’hôte, hémopathies (lymphome). Causes infectieuses : EBV, CMV, VIH, toxoplasmose.",
    SFH, saisie=multiple("+DRESS", "+Maladies auto-immunes (lupus)", "+Réaction du greffon contre l’hôte", "+Lymphome", "Carence martiale", "Hypokaliémie")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("smn-c3-def1", "217-01", "biologie", "Syndrome mononucléosique : diagnostic différentiel", "unique", 2,
    "Syndrome mononucléosique : diagnostic à éliminer au frottis ?",
    ["Leucémie aiguë"],
    ["Frottis", "Lymphocytes"],
    "Éliminer",
    "Le syndrome mononucléosique est une anomalie qualitative de l’hémogramme : augmentation des cellules mononucléées avec plus de 10 % de lymphocytes hyperbasophiles (lymphocytes T activés) ; il traduit une réponse immunitaire T réactionnelle, le plus souvent à une infection virale ; à distinguer des blastes d’une leucémie aiguë (frottis relu par un biologiste).",
    SFH, saisie=unique("+Leucémie aiguë", "Drépanocytose", "Carence martiale", "Thalassémie mineure")))
C(Carte("smn-c3-amox1", "217-05", "medicaments", "MNI : éruption sous amoxicilline", "vrai_faux", 2,
    "Éruption sous amoxicilline au cours d’une MNI : vrai ou faux ?",
    ["Vrai/Faux"],
    ["EBV", "Peau"],
    "Éruption",
    "L’éruption sous amoxicilline au cours d’une MNI est fréquente (maculopapuleuse, vers J5-J10) ; elle ne traduit pas une vraie allergie aux pénicillines et ne contre-indique pas l’amoxicilline ultérieurement ; diagnostic de MNI par MNI-test, confirmé si besoin par sérologie EBV (IgM anti-VCA).",
    PILLY, saisie=vrai_faux("V Fréquente | Exceptionnelle", "V Pas une vraie allergie | Allergie vraie aux pénicillines", "F Contre-indique l’amoxicilline à vie | Ne contre-indique pas l’amoxicilline")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("smn-d3-dress1", "217-06", "maladies", "DRESS", "multiple", 2,
    "DRESS : éléments diagnostiques ?",
    ["Œdème du visage", "Éosinophilie", "Cytolyse hépatique"],
    ["Médicament", "Peau"],
    "Éléments",
    "Causes non infectieuses de syndrome mononucléosique : DRESS (éruption étendue, fièvre, œdème du visage, adénopathies, éosinophilie, lymphocytes hyperbasophiles, atteinte hépatique ou rénale, 2 à 8 semaines après un anticonvulsivant, allopurinol, sulfamide, minocycline), maladies systémiques (lupus), hémopathies.",
    SFH, saisie=multiple("+Œdème du visage", "+Éosinophilie", "+Cytolyse hépatique", "Survenue dès le 1er jour du traitement", "Éruption limitée sans fièvre")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("smn-e3-fro1", "217-03", "biologie", "Syndrome mononucléosique : définition", "unique", 2,
    "Syndrome mononucléosique : définition sur l’hémogramme ?",
    ["Lymphocytes activés au-delà de 10 %"],
    ["Sang", "Lymphocyte"],
    "Définition",
    "Syndrome mononucléosique : présence dans le sang de cellules mononucléées hyperbasophiles (lymphocytes activés) en proportion > 10 % des leucocytes, avec une population polymorphe (argument contre une leucémie aiguë) ; causes : EBV, CMV, VIH primo-infection, toxoplasmose, hépatites.",
    SFH, saisie=unique("+Lymphocytes activés au-delà de 10 %", "Polynucléaires neutrophiles à plus de 80 %", "Blastes monomorphes", "Éosinophiles au-delà de 1 500/mm3")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("smn-h3-def1", "217-01", "biologie", "Syndrome mononucléosique : définition", "truefalse", 2,
    "Syndrome mononucléosique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sang", "Virus"],
    "Définition",
    "Le syndrome mononucléosique est une anomalie qualitative de l’hémogramme : présence dans le sang de grandes cellules mononucléées hyperbasophiles (lymphocytes activés) sur frottis relu par un biologiste ; il traduit une réponse immunitaire T réactionnelle, le plus souvent à une infection virale ; ce n’est pas un diagnostic mais une orientation : il faut en chercher la cause.",
    SFH, saisie=vrai_faux("V Anomalie qualitative de l’hémogramme | Anomalie quantitative de l’hémogramme", "V Réponse immunitaire T réactionnelle | Prolifération lymphocytaire B maligne", "F C’est un diagnostic étiologique | C’est une orientation dont on cherche la cause")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("smn-i3-frot1", "217-03", "biologie", "Frottis : syndrome mononucléosique", "truefalse", 2,
    "Frottis d’un syndrome mononucléosique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sang", "Microscope"],
    "Frottis",
    "Sur un frottis coloré au May-Grünwald-Giemsa : cellules mononucléées hyperbasophiles venant « mouler » les hématies voisines, polymorphisme des cellules lymphoïdes orientant vers une réaction (par exemple mononucléose infectieuse à EBV) : argument contre une leucémie aiguë ; une population monomorphe de blastes oriente vers une leucémie aiguë.",
    SFH, saisie=vrai_faux("V Polymorphisme : orientation réactionnelle | Polymorphisme : orientation leucémique", "V Cellules moulant les hématies voisines | Cellules à corps d’Auer nombreux", "F Population monomorphe : syndrome mononucléosique | Population monomorphe : leucémie aiguë")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("smn-ov1-ebv", "217-05", "germes", "Angine et syndrome mononucléosique", "unique", 3,
    "Angine, fatigue, polyadénopathie, syndrome mononucléosique chez un adolescent : agent probable ?",
    ["Virus d’Epstein-Barr"],
    ["MNI-test", "IgM anti-VCA"],
    "Mononucléose",
    "Mononucléose infectieuse : adolescent ou adulte jeune, angine (souvent pseudomembraneuse), fièvre, asthénie, polyadénopathie, splénomégalie ; syndrome mononucléosique ; diagnostic par MNI-test puis sérologie (IgM anti-VCA, absence d’anticorps anti-EBNA) ; l’amoxicilline donne une éruption ; le CMV et la toxoplasmose donnent un syndrome mononucléosique sans angine.",
    PILLY, saisie=unique("+Virus d’Epstein-Barr", "Streptocoque A", "Cytomégalovirus", "Toxoplasma gondii")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-217-01", "217-01", "etiologies", "Syndrome mononucléosique", "unique", 4,
    "Angine, rash sous amoxicilline et ganglions : quel virus ?",
    ["Epstein-Barr"],
    ["MNI-test", "Splénomégalie"],
    "Microbiologie",
    "MNI : EBV, éruption sous aminopénicilline.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 217 Syndrome mononucléosique", "https://sfh.hematologie.net"), saisie=unique("+Epstein-Barr", "Rougeole", "Parvovirus B19", "Cytomégalovirus")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-217-02", "217-04", "complications", "Mononucléose infectieuse", "unique", 5,
    "Mononucléose infectieuse : pourquoi interdire le sport de contact ?",
    ["Rupture de rate"],
    ["Splénomégalie", "3 à 4 semaines"],
    "Complication",
    "Douleur de l’hypocondre gauche et choc : urgence chirurgicale.",
    ("CMIT · E. Pilly, infections à EBV, CMV, primo-infection VIH, toxoplasmose", "https://www.infectiologie.com"), saisie=unique("+Rupture de rate", "Torsion testiculaire", "Contagion", "Fracture de fatigue")))
C(Carte("v70-217-03", "217-04", "etiologies", "Syndrome mononucléosique", "unique", 6,
    "Syndrome mononucléosique, chat à la maison, adénopathies cervicales : quelle cause ?",
    ["Toxoplasmose"],
    ["Viande peu cuite", "Sérologie"],
    "Étiologie",
    "Guérison spontanée ; dangereux pour le fœtus.",
    ("CMIT · E. Pilly, infections à EBV, CMV, primo-infection VIH, toxoplasmose", "https://www.infectiologie.com"), saisie=unique("+Toxoplasmose", "Leishmaniose", "Brucellose", "Trichinose")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-217-04", "217-01", "etiologies", "Syndrome mononucléosique", "unique", 6,
    "Syndrome mononucléosique chez un adulte : quel virus grave exclure ?",
    ["VIH"],
    ["Primo-infection", "ARN ou antigène p24"],
    "Microbiologie",
    "CMV, toxoplasmose et EBV complètent la liste.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 217 Syndrome mononucléosique", "https://sfh.hematologie.net"), saisie=unique("+VIH", "Rhinovirus", "Zika", "Rotavirus")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-217-05", "217-01", "biologie", "Syndrome mononucléosique", "unique", 7,
    "Syndrome mononucléosique : que révèle l’immunophénotypage des lymphocytes ?",
    ["Polyclonalité"],
    ["Majorité de CD8", "Prolifération réactionnelle"],
    "Biologie",
    "Il tranche avec une hémopathie.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 217 Syndrome mononucléosique", "https://sfh.hematologie.net"), saisie=unique("+Polyclonalité", "Monoclonalité B", "Blastes myéloïdes", "Absence de CD3")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-217-06", "217-04", "signes", "Syndrome mononucléosique", "unique", 7,
    "MNI : quel antibiotique pris avant l’éruption faut-il demander ?",
    ["Amoxicilline"],
    ["Exanthème maculopapuleux diffus", "Pas une vraie allergie"],
    "Antibiothérapie",
    "Il peut être repris plus tard.",
    ("CMIT · E. Pilly, infections à EBV, CMV, primo-infection VIH, toxoplasmose", "https://www.infectiologie.com"), saisie=unique("+Amoxicilline", "Pristinamycine", "Doxycycline", "Rifampicine")))
C(Carte("v71-217-01", "217-05", "biologie", "Test rapide du baiser", "unique", 4,
    "Quel test rapide confirme une mononucléose de l’adolescent ?",
    ["MNI-test"],
    ["Anticorps hétérophiles", "Souvent négatif avant 5 ans"],
    "Test",
    "Négatif au début : le refaire, ou doser les VCA IgM.",
    ("CMIT · E. Pilly, infections à EBV, CMV, primo-infection VIH, toxoplasmose", "https://www.infectiologie.com"), saisie=unique("+MNI-test", "TROD angine", "Test à la tuberculine", "Coombs")))
C(Carte("v71-217-02", "217-05", "germes", "Fièvre sans angine", "unique", 6,
    "Quel virus donne une mononucléose fébrile sans angine chez l’adulte ?",
    ["Cytomégalovirus"],
    ["Cytolyse hépatique", "MNI-test négatif"],
    "Virus",
    "Grave chez le greffé et pour le fœtus.",
    ("CMIT · E. Pilly, infections à EBV, CMV, primo-infection VIH, toxoplasmose", "https://www.infectiologie.com"), saisie=unique("+Cytomégalovirus", "Rhinovirus", "Rotavirus", "Papillomavirus")))
C(Carte("v71-217-03", "217-01", "biologie", "Tous différents", "unique", 7,
    "Quel caractère des lymphocytes rassure devant un syndrome mononucléosique ?",
    ["Polyclonalité"],
    ["Réaction bénigne", "Leucémie : une seule population"],
    "Résultat",
    "On n’y recourt que si le frottis laisse un doute.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 217 Syndrome mononucléosique", "https://sfh.hematologie.net"), saisie=unique("+Polyclonalité", "Monoclonalité", "Absence de lymphocytes T", "Excès de plasmocytes")))
C(Carte("v71-217-04", "217-01", "maladies", "Blastes trompeurs", "unique", 4,
    "Quelle maladie grave ressemble à une mononucléose sur la NFS ?",
    ["Leucémie aiguë"],
    ["Anémie, thrombopénie", "Lecture du frottis"],
    "Maladie",
    "Des cytopénies associées doivent faire appeler l’hématologue.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 217 Syndrome mononucléosique", "https://sfh.hematologie.net"), saisie=unique("+Leucémie aiguë", "Drépanocytose", "Hémophilie", "Polyglobulie")))
C(Carte("v71-217-05", "217-01", "biologie", "Gros lymphocytes bleus", "unique", 4,
    "Quelle proportion cherche-t-on au frottis devant angine et ganglions ?",
    ["Plus de 50 %"],
    ["Lymphocytes hyperbasophiles", "Au moins un sur dix"],
    "Proportion",
    "Le frottis suffit à le reconnaître.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 217 Syndrome mononucléosique", "https://sfh.hematologie.net"), saisie=unique("+Plus de 50 %", "Plus de 5 %", "Plus de 20 %", "Plus de 90 %")))
C(Carte("v71-217-06", "217-01", "germes", "Rash et amoxicilline", "unique", 2,
    "Éruption généralisée après amoxicilline pour une angine : quel virus en cause ?",
    ["Epstein-Barr"],
    ["Ganglions cervicaux postérieurs", "Pas une allergie"],
    "Virus",
    "Inutile d’interdire les pénicillines à vie.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 217 Syndrome mononucléosique", "https://sfh.hematologie.net"), saisie=unique("+Epstein-Barr", "Rougeole", "Parvovirus B19", "Coxsackie")))
C(Carte("v71-217-07", "217-04", "maladies", "Trois semaines après une rencontre", "unique", 1,
    "Angine, éruption et ulcérations génitales, grands lymphocytes bleus : quelle infection dépister ?",
    ["Primo-infection VIH"],
    ["Test combiné Ag p24", "Contagiosité maximale"],
    "Infection",
    "Un test combiné peut devoir être répété.",
    ("CMIT · E. Pilly, infections à EBV, CMV, primo-infection VIH, toxoplasmose", "https://www.infectiologie.com"), saisie=unique("+Primo-infection VIH", "Cytomégalovirose", "Rubéole", "Hépatite C")))
C(Carte("v71-217-08", "217-04", "maladies", "Le médicament, pas le virus", "unique", 3,
    "Lymphocytes activés, visage gonflé, éosinophiles à 3 G/L sous allopurinol : quel diagnostic ?",
    ["DRESS"],
    ["Atteinte hépatique", "HHV-6 réactivé"],
    "Diagnostic",
    "Le médicament est interdit à vie.",
    ("CMIT · E. Pilly, infections à EBV, CMV, primo-infection VIH, toxoplasmose", "https://www.infectiologie.com"), saisie=unique("+DRESS", "Pemphigus", "Érythème noueux", "Maladie sérique bénigne")))
C(Carte("v71-217-09", "217-04", "seuils", "Un long silence", "unique", 3,
    "Allopurinol débuté le 1er du mois : quand un DRESS apparaît-il ?",
    ["2 à 8 semaines"],
    ["Plus tardif que la PEAG", "Éosinophilie"],
    "Latence",
    "Un exanthème simple survient plus tôt, vers J7.",
    ("CMIT · E. Pilly, infections à EBV, CMV, primo-infection VIH, toxoplasmose", "https://www.infectiologie.com"), saisie=unique("+2 à 8 semaines", "2 à 8 heures", "1 à 2 jours", "6 à 12 mois")))
C(Carte("v71-217-10", "217-04", "biologie", "De grandes cellules bleues", "unique", 2,
    "Que voit-on au microscope devant une fatigue due à l’EBV ?",
    ["Lymphocytes activés hyperbasophiles"],
    ["Population polymorphe", "Réaction bénigne"],
    "Cellules",
    "Leur aspect varié oppose cette réaction à une leucémie.",
    ("CMIT · E. Pilly, infections à EBV, CMV, primo-infection VIH, toxoplasmose", "https://www.infectiologie.com"), saisie=unique("+Lymphocytes activés hyperbasophiles", "Lymphoblastes monomorphes", "Neutrophiles dégranulés", "Plasmocytes dystrophiques")))
C(Carte("v71-217-11", "217-04", "complications", "Un choc au flanc gauche", "unique", 2,
    "Rugbyman avec une MNI : quel accident redouter en mêlée ?",
    ["Rupture de rate"],
    ["Splénomégalie", "Éviction de 3 à 4 semaines"],
    "Accident",
    "L’arrêt dure trois à quatre semaines au moins.",
    ("CMIT · E. Pilly, infections à EBV, CMV, primo-infection VIH, toxoplasmose", "https://www.infectiologie.com"), saisie=unique("+Rupture de rate", "Fracture du crâne", "Torsion testiculaire", "Perforation gastrique")))
C(Carte("v71-217-12", "217-04", "germes", "Le chaton n’y est pour rien, ou presque", "unique", 3,
    "Ganglions du cou, peu de fièvre, grands lymphocytes, viande saignante : quelle infection ?",
    ["Toxoplasmose"],
    ["IgM puis IgG", "Grave si enceinte"],
    "Infection",
    "Elle guérit seule chez l’immunocompétent.",
    ("CMIT · E. Pilly, infections à EBV, CMV, primo-infection VIH, toxoplasmose", "https://www.infectiologie.com"), saisie=unique("+Toxoplasmose", "Tuberculose", "Brucellose", "Listériose")))
C(Carte("v71-217-13", "217-04", "medicaments", "L’éruption de l’angine traitée", "unique", 1,
    "Quelle prescription inutile déclenche une éruption chez neuf malades sur dix avec EBV ?",
    ["Amoxicilline"],
    ["Pas une allergie vraie", "Pénicilline A"],
    "Médicament",
    "Une allergie ne doit pas être inscrite à tort.",
    ("CMIT · E. Pilly, infections à EBV, CMV, primo-infection VIH, toxoplasmose", "https://www.infectiologie.com"), saisie=unique("+Amoxicilline", "Paracétamol", "Azithromycine", "Ibuprofène")))
C(Carte("v71-217-14", "217-03", "biologie", "Un frottis bariolé", "unique", 2,
    "Adolescent fatigué, grands lymphocytes bleus : quel trait rassure au frottis ?",
    ["Population polymorphe"],
    ["Cellules de tailles variées", "Hémoglobine normale"],
    "Trait",
    "Les cellules malignes, elles, se ressemblent toutes.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 217 Syndrome mononucléosique", "https://sfh.hematologie.net"), saisie=unique("+Population polymorphe", "Population uniforme de blastes", "Corps d’Auer", "Érythroblastose")))
C(Carte("v71-217-15", "217-05", "signes", "Un antibiotique révélateur", "unique", 1,
    "Éruption maculeuse sous amoxicilline pour une angine : quelle maladie révèle-t-elle ?",
    ["Mononucléose à EBV"],
    ["Pas de contre-indication définitive", "MNI-test"],
    "Maladie",
    "Les pénicillines pourront être réutilisées plus tard.",
    ("CMIT · E. Pilly, infections à EBV, CMV, primo-infection VIH, toxoplasmose", "https://www.infectiologie.com"), saisie=unique("+Mononucléose à EBV", "Allergie vraie à vie", "Scarlatine", "Rougeole")))
C(Carte("v71-217-16", "217-05", "germes", "La maladie du baiser", "unique", 1,
    "Maladie du baiser : quel est le virus en cause ?",
    ["Virus d’Epstein-Barr"],
    ["Salive", "Incubation de 4 à 6 semaines"],
    "Virus",
    "Il se transmet par la salive.",
    ("CMIT · E. Pilly, infections à EBV, CMV, primo-infection VIH, toxoplasmose", "https://www.infectiologie.com"), saisie=unique("+Virus d’Epstein-Barr", "Cytomégalovirus", "Virus de l’herpès simplex", "Adénovirus")))
C(Carte("v71-217-17", "217-02", "signes", "Des cellules bleues et variées", "unique", 6,
    "Cellules de Downey : comment les décrire ?",
    ["Polymorphes, hyperbasophiles"],
    ["Lymphocytes T activés", "Cytoplasme abondant"],
    "Description",
    "Leur variété s’oppose à la monotonie d’une leucémie.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 217 Syndrome mononucléosique", "https://sfh.hematologie.net"), saisie=unique("+Polymorphes, hyperbasophiles", "Monomorphes, à chromatine mottée", "Chevelues, à villosités", "Petites, à noyau encoché")))
C(Carte("v71-217-18", "217-02", "biologie", "Une fausse alerte de l’automate", "unique", 4,
    "Lymphocytose hyperbasophile de l’adolescent : quel aspect du frottis rassure ?",
    ["Un polymorphisme cellulaire"],
    ["Mononucléose, CMV", "MNI-test"],
    "Aspect",
    "Un aspect uniforme ferait craindre une hémopathie.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 217 Syndrome mononucléosique", "https://sfh.hematologie.net"), saisie=unique("+Un polymorphisme cellulaire", "Un aspect monomorphe", "Des blastes identiques", "Des ombres de Gumprecht")))
