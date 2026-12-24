"""Item 315 · Leucémies aiguës."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SFH = ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net")
CNPU = ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, leucémies de l’enfant", "https://www.cnpu.fr")

LOT = Lot(items=[315], theme={315: "hemato"}, icone={315: "droplet"}, etiquette={315: "Leucémies aiguës"})
C = LOT.cartes.append

C(Carte("lam-definition", "315-01", "seuils", "Seuil de blastes définissant la LA", "slider", 1,
    "Pourcentage minimal de blastes médullaires définissant une leucémie aiguë (OMS), en % ?",
    ["20"],
    ["Myélogramme", "Blocage de maturation"],
    "Définition",
    "La leucémie aiguë est une hémopathie maligne liée à la prolifération clonale de précurseurs hématopoïétiques bloqués à un stade précoce de différenciation (blastes), envahissant la moelle et entraînant une insuffisance médullaire. Définition (OMS) : au moins 20 % de blastes dans la moelle (myélogramme) ; certaines anomalies génétiques récurrentes suffisent quel que soit le pourcentage. Divergence : la classification FAB historique retenait 30 %, encore cité dans certains documents.",
    SFH, saisie=curseur("Blastes", 20, 5, 50, 5, "%")))
C(Carte("lam-categories", "315-02", "maladies", "Catégories de leucémies aiguës", "sort", 1,
    "Classez chaque caractéristique : leucémie aiguë myéloïde ou lymphoïde ?",
    ["Corps d’Auer → myéloïde"],
    ["Enfant", "Adulte"],
    "Catégories",
    "Deux grandes catégories selon la lignée : leucémies aiguës myéloïdes (LAM : adulte, âge médian vers 70 ans ; corps d’Auer, myéloperoxydase positive ; LAM3 ou leucémie aiguë promyélocytaire avec CIVD et t(15;17)) et leucémies aiguës lymphoïdes (LAL : 80 % des LA de l’enfant, B le plus souvent, T avec masse médiastinale ; CD19, CD10, CD3 en immunophénotypage). L’immunophénotypage par cytométrie en flux confirme la lignée.",
    SFH, saisie=tri("LA myéloïde", "LA lymphoïde",
        a=["Corps d’Auer", "Myéloperoxydase positive", "Forme la plus fréquente chez l’adulte âgé"],
        b=["Forme la plus fréquente chez l’enfant", "Masse médiastinale de la forme T", "Marqueurs CD19 et CD10"])))
C(Carte("lam-etiologies", "315-03", "etiologies", "Étiologies des leucémies aiguës", "multi", 2,
    "Quels facteurs favorisent la survenue d’une leucémie aiguë ?",
    ["Chimiothérapie, radiations, benzène, trisomie 21"],
    ["Secondaire", "Génétique"],
    "Étiologies",
    "La majorité des LA sont de novo, sans cause retrouvée. Facteurs connus : chimiothérapies antérieures (alkylants, inhibiteurs de topo-isomérase II), radiations ionisantes, benzène (exposition professionnelle, reconnue en maladie professionnelle), tabac (LAM), évolution d’une hémopathie (syndrome myélodysplasique, syndrome myéloprolifératif : acutisation de la LMC), prédispositions constitutionnelles (trisomie 21, anémie de Fanconi, syndrome de Li-Fraumeni, mutations germinales).",
    SFH, saisie=multiple("+Chimiothérapie antérieure par alkylants", "+Exposition professionnelle au benzène", "+Trisomie 21", "+Syndrome myélodysplasique", "Infection par le VHC", "Carence martiale")))
C(Carte("lam-insuff-med", "315-04", "signes", "Insuffisance médullaire", "match", 1,
    "Associez chaque cytopénie à ses signes cliniques.",
    ["Thrombopénie → purpura, ecchymoses"],
    ["Pâleur", "Fièvre"],
    "Insuffisance médullaire",
    "L’insuffisance médullaire associe : syndrome anémique (pâleur, asthénie, dyspnée d’effort, tachycardie, souffle anorganique, décompensation d’une cardiopathie), syndrome infectieux lié à la neutropénie (fièvre, angine ulcéro-nécrotique, infections bactériennes ou fongiques sévères), syndrome hémorragique lié à la thrombopénie (purpura pétéchial et ecchymotique cutanéo-muqueux, bulles hémorragiques endobuccales, épistaxis, gingivorragies, hémorragies rétiniennes ou méningées). Syndrome tumoral associé : adénopathies, splénomégalie, hypertrophie gingivale (LAM monoblastique), douleurs osseuses.",
    SFH, saisie=appariement(("Anémie", "Pâleur et dyspnée d’effort"), ("Neutropénie", "Fièvre et angine ulcéro-nécrotique"), ("Thrombopénie", "Purpura et bulles hémorragiques buccales"))))
C(Carte("lam-gravite", "315-05", "signes", "Signes de gravité d’une LA", "multi", 1,
    "Quels éléments témoignent de la gravité d’une leucémie aiguë au diagnostic ?",
    ["CIVD, hyperleucocytose, lyse, sepsis neutropénique"],
    ["Leucostase", "CIVD"],
    "Signes de gravité",
    "Urgences : sepsis ou choc septique sur neutropénie (antibiothérapie probabiliste en urgence), hémorragie grave (thrombopénie profonde, CIVD surtout dans la LAM3 promyélocytaire : acide tout-trans-rétinoïque en urgence dès la suspicion), hyperleucocytose avec leucostase (> 50-100 G/L : détresse respiratoire, troubles neurologiques, priapisme), syndrome de lyse tumorale (hyperkaliémie, hyperphosphorémie, hypocalcémie, hyperuricémie, insuffisance rénale aiguë), atteinte neuroméningée, masse médiastinale compressive. Toute LA suspectée impose une hospitalisation en urgence en hématologie.",
    SFH, saisie=multiple("+Coagulation intravasculaire disséminée", "+Hyperleucocytose avec détresse respiratoire", "+Hyperkaliémie et hyperphosphorémie", "+Fièvre avec neutropénie", "Anémie à 11 g/dL isolée", "Fatigue modérée isolée")))
C(Carte("lam-hemogramme", "315-06", "biologie", "Hémogramme évocateur de LA", "multi", 1,
    "Quels éléments de l’hémogramme évoquent une leucémie aiguë ?",
    ["Bi- ou pancytopénie, blastes circulants"],
    ["Réticulocytes", "Lame"],
    "Hémogramme",
    "Évocateurs : anémie normocytaire arégénérative (réticulocytes bas), thrombopénie, neutropénie, présence de blastes circulants au frottis sanguin (le frottis doit être demandé), leucocytes variables (normaux, bas ou très élevés : le chiffre des leucocytes ne permet ni d’affirmer ni d’éliminer). Un hiatus leucémique (blastes et polynucléaires sans intermédiaires) s’oppose à la myélémie équilibrée des SMP. Une hémogramme normal n’élimine pas une LA débutante, mais c’est rare.",
    SFH, saisie=multiple("+Anémie arégénérative", "+Thrombopénie", "+Blastes au frottis sanguin", "+Neutropénie", "Myélémie équilibrée sans hiatus", "Polyglobulie")))
C(Carte("lam-myelogramme", "315-07", "biologie", "Intérêt du myélogramme", "multi", 2,
    "Quels examens réalise-t-on sur le myélogramme d’une leucémie aiguë ?",
    ["Cytologie, immunophénotypage, caryotype, biologie moléculaire"],
    ["Pronostic", "Lignée"],
    "Myélogramme",
    "Le myélogramme, indispensable, affirme le diagnostic (≥ 20 % de blastes) et permet la caractérisation : cytologie et cytochimie (myéloperoxydase), immunophénotypage par cytométrie en flux (lignée myéloïde ou lymphoïde B ou T), caryotype et FISH (anomalies récurrentes pronostiques : t(15;17), t(8;21), chromosome Philadelphie dans la LAL), biologie moléculaire (NPM1, FLT3, BCR-ABL), et la conservation de matériel (cryothèque). La biopsie ostéomédullaire n’est utile que si la moelle est fibreuse ou pauvre (aspiration « sèche »).",
    SFH, saisie=multiple("+Cytologie", "+Immunophénotypage", "+Caryotype", "+Biologie moléculaire", "Dosage de la vitamine B12", "Dosage de la ferritine")))
C(Carte("lam-enfant-epi", "315-08", "sante-publique", "Leucémies aiguës de l’enfant", "truefalse", 1,
    "Leucémies aiguës de l’enfant : vrai ou faux ?",
    ["Premier cancer de l’enfant, LAL majoritaire"],
    ["Pic", "Guérison"],
    "Épidémiologie chez l’enfant",
    "Les leucémies sont le premier cancer de l’enfant (environ 30 % des cancers pédiatriques), avec un pic entre 2 et 5 ans. Les LAL représentent environ 80 % des cas (LAL B surtout), les LAM environ 15 %. Le pronostic est bon : guérison de près de 90 % des LAL de l’enfant. Facteurs de risque : trisomie 21 (risque multiplié par 20), syndromes de prédisposition, radiations. Elles sont prises en charge dans des centres spécialisés, selon des protocoles nationaux.",
    CNPU, saisie=vrai_faux("V Les leucémies sont le premier cancer de l’enfant | Les leucémies sont des cancers rares chez l’enfant", "V La LAL représente environ 80 % des cas | La LAL représente environ 20 % des cas", "V Le pic de fréquence se situe entre 2 et 5 ans | Le pic de fréquence se situe entre 12 et 15 ans", "F La LAM est la plus fréquente chez l’enfant | La LAL est la plus fréquente chez l’enfant", "F Le taux de guérison des LAL est inférieur à 30 % | Le taux de guérison des LAL dépasse 80 %")))
C(Carte("lam-enfant-evoquer", "315-09", "signes", "Évoquer une LA chez l’enfant", "multi", 1,
    "Quels signes doivent faire évoquer une leucémie aiguë chez l’enfant ?",
    ["Pâleur, purpura, douleurs osseuses, adénopathies"],
    ["Marche", "Syndrome tumoral"],
    "Circonstances chez l’enfant",
    "Chez l’enfant : pâleur, asthénie, fièvre persistante, purpura ou ecchymoses inexpliquées, douleurs osseuses avec boiterie ou refus de marcher (souvent prises pour une arthrite juvénile ou une ostéomyélite), adénopathies, hépatosplénomégalie, détresse respiratoire sur masse médiastinale (LAL T), atteinte testiculaire ou neurologique. Biologie : cytopénies, blastes au frottis, élévation des LDH et de l’uricémie. Ne pas prescrire de corticoïdes avant le diagnostic (ils masquent une LAL et compromettent le diagnostic et le pronostic).",
    CNPU, saisie=multiple("+Pâleur et asthénie", "+Purpura inexpliqué", "+Douleurs osseuses avec boiterie", "+Hépatosplénomégalie", "Prurit isolé", "Prise de poids rapide")))
C(Carte("lam-enfant-myelo", "315-10", "prises-en-charge", "Myélogramme chez l’enfant", "multi", 2,
    "Chez l’enfant, quand faut-il réaliser un myélogramme ?",
    ["Cytopénies inexpliquées, blastes, avant corticoïdes"],
    ["Chronologie", "Hémogramme"],
    "Myélogramme chez l’enfant",
    "Indications chez l’enfant : blastes circulants, bicytopénie ou pancytopénie inexpliquée, cytopénie avec syndrome tumoral (adénopathies, hépatosplénomégalie, masse médiastinale), douleurs osseuses inexpliquées avec anomalie de l’hémogramme ou LDH élevées, et avant toute corticothérapie si une hémopathie n’est pas éliminée (ex. avant de traiter un PTI atypique ou une arthrite juvénile). Il est réalisé sous anesthésie ou sédation adaptée, en centre spécialisé.",
    CNPU, saisie=multiple("+Bicytopénie inexpliquée", "+Blastes au frottis", "+Avant corticoïdes si cytopénie inexpliquée", "+Masse médiastinale avec cytopénie", "Thrombopénie isolée typique d’un PTI aigu", "Anémie ferriprive microcytaire")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "lam-etiologies": "edn-315-03-v58",
    "lam-definition": "lot-315-01",
    "lam-categories": "lot-315-02",
    "lam-insuff-med": "lot-315-04",
    "lam-gravite": "lot-315-05",
    "lam-hemogramme": "lot-315-06",
    "lam-myelogramme": "lot-315-07",
    "lam-enfant-epi": "lot-315-08",
    "lam-enfant-evoquer": "lot-315-09"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("lam-v-civd", "315-05", "complications", "Gravité d’une leucémie aiguë", "single", 6,
    "Leucémie aiguë promyélocytaire au diagnostic : complication immédiate la plus redoutée ?",
    ["Coagulation intravasculaire disséminée"],
    ["Hémostase", "Fibrinogène", "Promyélocytes"],
    "LAM 3",
    "Signes de gravité d’une leucémie aiguë : CIVD (surtout LAM promyélocytaire : risque hémorragique majeur, traitement urgent par ATRA), hyperleucocytose avec leucostase, syndrome de lyse, sepsis sur neutropénie, anémie ou thrombopénie profondes, infiltration méningée.",
    SFH, saisie=unique("+Coagulation intravasculaire disséminée", "Syndrome d’hyperviscosité plasmatique majeure", "Compression médullaire par un chlorome épidural", "Hypercalcémie maligne par lyse osseuse diffuse")))
C(Carte("lam-w-grav", "315-05", "complications", "Gravité d’une leucémie aiguë", "single", 6,
    "Leucémie aiguë hyperleucocytaire, dyspnée, troubles de conscience : complication ?",
    ["Leucostase"],
    ["Blastes > 100 G/L", "Hyperviscosité", "Capillaires"],
    "Complication rhéologique",
    "Gravité d’une LA : leucostase (hyperleucocytose, détresse respiratoire, troubles neurologiques), CIVD, syndrome de lyse tumorale, sepsis sur neutropénie, hémorragie sur thrombopénie profonde.",
    SFH, saisie=unique("+Leucostase", "Hypercalcémie", "Syndrome néphrotique", "Embolie pulmonaire fibrinocruorique")))
C(Carte("lam-w-im", "315-04", "signes", "Insuffisance médullaire", "single", 6,
    "Leucémie aiguë : signe clinique de la thrombopénie centrale ?",
    ["Purpura pétéchial"],
    ["Plaquettes", "Muqueuses", "Saignement"],
    "Signe hémorragique",
    "Insuffisance médullaire : anémie (pâleur, dyspnée, asthénie), neutropénie (infections, angine ulcéronécrotique), thrombopénie (purpura pétéchial, ecchymoses, saignements muqueux).",
    SFH, saisie=unique("+Purpura pétéchial", "Splénomégalie", "Hypertrophie gingivale", "Adénopathies cervicales bilatérales")))
C(Carte("lam-w-nfs", "315-06", "biologie", "Hémogramme de leucémie aiguë", "single", 6,
    "Hémogramme : anomalie très évocatrice de leucémie aiguë ?",
    ["Blastes circulants"],
    ["Frottis", "Cellules immatures", "Hiatus"],
    "Cellules anormales",
    "LA à l’hémogramme : blastes circulants (inconstants), bi- ou pancytopénie, anémie normocytaire arégénérative, thrombopénie, leucocytes variables (bas, normaux ou très élevés).",
    SFH, saisie=unique("+Blastes circulants", "Hyperéosinophilie", "Polyglobulie", "Myélémie")))
C(Carte("lam-w-enf", "315-09", "signes", "Leucémie aiguë de l’enfant", "single", 6,
    "Enfant, douleurs osseuses, boiterie, pâleur, hépatosplénomégalie : diagnostic à évoquer ?",
    ["Leucémie aiguë lymphoblastique"],
    ["Infiltration médullaire", "Pancytopénie", "Myélogramme"],
    "Hémopathie de l’enfant",
    "LAL de l’enfant (cancer le plus fréquent de l’enfant, pic 2-5 ans) : douleurs osseuses, boiterie, syndrome tumoral (adénopathies, hépatosplénomégalie), insuffisance médullaire. Myélogramme au moindre doute.",
    CNPU, saisie=unique("+Leucémie aiguë lymphoblastique", "Arthrite juvénile idiopathique oligoarticulaire", "Ostéomyélite", "Synovite aiguë transitoire de hanche")))
C(Carte("lam-w-def", "315-01", "maladies", "Définition des leucémies aiguës", "single", 6,
    "Leucémie aiguë : mécanisme définissant la maladie ?",
    ["Prolifération de précurseurs bloqués"],
    ["Blastes", "Clonal", "Maturation"],
    "Blocage de maturation",
    "LA : prolifération clonale de précurseurs hématopoïétiques bloqués à un stade précoce (blastes ≥ 20 % de la moelle selon l’OMS), entraînant une insuffisance médullaire.",
    SFH, saisie=unique("+Prolifération de précurseurs bloqués", "Prolifération de cellules matures", "Destruction périphérique", "Aplasie médullaire d’origine toxique")))
C(Carte("lam-w-cat", "315-02", "maladies", "Catégories de leucémies aiguës", "single", 6,
    "Leucémie aiguë de l’adulte : catégorie la plus fréquente ?",
    ["Myéloïde"],
    ["Adulte", "Âge médian élevé", "Myéloblastes"],
    "Lignée",
    "Deux catégories : LA myéloïdes (≈ 80 % chez l’adulte, âge médian ≈ 70 ans) et LA lymphoïdes (B ou T, ≈ 80 % chez l’enfant).",
    SFH, saisie=unique("+Myéloïde", "Lymphoïde B", "Lymphoïde T", "Biphénotypique")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("lam-u-grav1", "315-05", "prises-en-charge", "LAM3", "single", 5,
    "Suspicion de LAM3 promyélocytaire avec CIVD : traitement à débuter immédiatement ?",
    ["Acide tout-trans-rétinoïque"],
    ["Différenciation", "Hémorragie", "Promyélocytes"],
    "Urgence spécifique",
    "Dans la LAM3 promyélocytaire, la CIVD expose à des hémorragies graves : acide tout-trans-rétinoïque (ATRA) en urgence dès la suspicion, avec correction de l’hémostase.",
    SFH, saisie=unique("+Acide tout-trans-rétinoïque", "Héparine à dose curative", "Corticothérapie à forte dose", "Hydroxyurée per os en continu")))
C(Carte("lam-u-grav2", "315-05", "complications", "Gravité d’une leucémie aiguë", "multi", 5,
    "Leucémie aiguë : signes de gravité ?",
    ["Choc septique sur neutropénie", "CIVD", "Hyperleucocytose", "Syndrome de lyse"],
    ["Infection", "Coagulation", "Leucostase", "Rein"],
    "Gravité",
    "Toute LA suspectée impose une hospitalisation en urgence en hématologie. Signes de gravité : choc septique sur neutropénie (antibiothérapie probabiliste en urgence), CIVD (surtout LAM3), hyperleucocytose avec leucostase, syndrome de lyse, anémie ou thrombopénie profondes mal tolérées.",
    SFH, saisie=multiple("+Choc septique sur neutropénie", "+CIVD", "+Hyperleucocytose", "+Syndrome de lyse", "Adénopathie cervicale isolée", "Prurit")))
C(Carte("lam-u-nfs1", "315-06", "biologie", "Hémogramme et leucémie", "truefalse", 5,
    "Hémogramme et leucémie aiguë : vrai ou faux ?",
    ["Leucocytes variables, frottis indispensable"],
    ["Blastes", "Hiatus", "Lame"],
    "Hémogramme",
    "Dans la LA, les leucocytes sont variables (le chiffre ne permet ni d’affirmer ni d’éliminer), le frottis doit être demandé (blastes circulants, hiatus leucémique qui s’oppose à la myélémie équilibrée des SMP) ; un hémogramme normal n’élimine pas une LA débutante.",
    SFH, saisie=vrai_faux("V Les leucocytes peuvent être bas, normaux ou élevés | Une hyperleucocytose est indispensable au diagnostic",
                          "V Le frottis sanguin doit être demandé | Le frottis est inutile si les leucocytes sont normaux",
                          "V Un hémogramme normal n’élimine pas une LA débutante | Un hémogramme normal élimine une LA")))
C(Carte("lam-u-nfs2", "315-06", "biologie", "Hiatus leucémique", "single", 5,
    "Frottis : blastes et polynucléaires sans formes intermédiaires : terme ?",
    ["Hiatus leucémique"],
    ["Maturation", "Intermédiaires", "Myélémie"],
    "Frottis",
    "Le hiatus leucémique (blastes et cellules matures sans formes intermédiaires) s’oppose à la myélémie équilibrée des syndromes myéloprolifératifs.",
    SFH, saisie=unique("+Hiatus leucémique", "Myélémie équilibrée", "Réaction leucémoïde", "Lymphocytose réactionnelle")))
C(Carte("lam-u-enf1", "315-09", "signes", "Leucémie de l’enfant", "single", 5,
    "Enfant, douleurs osseuses, pâleur, purpura : diagnostic à évoquer ?",
    ["Leucémie aiguë"],
    ["Os", "Moelle", "Myélogramme"],
    "Circonstances",
    "La LA est le cancer le plus fréquent de l’enfant : pâleur, purpura, fièvre, douleurs osseuses (souvent prises pour une arthrite juvénile), adénopathies, hépatosplénomégalie, détresse respiratoire sur masse médiastinale ; myélogramme au moindre doute.",
    CNPU, saisie=unique("+Leucémie aiguë", "Arthrite juvénile idiopathique", "Purpura rhumatoïde", "Ostéomyélite aiguë")))
C(Carte("lam-u-enf2", "315-09", "prises-en-charge", "Corticoïdes et leucémie", "single", 5,
    "Enfant avec adénopathies et cytopénies inexpliquées : traitement à éviter avant diagnostic ?",
    ["Corticoïdes"],
    ["Diagnostic", "Lymphoblastes", "Myélogramme"],
    "Piège",
    "Ne pas prescrire de corticoïdes avant le diagnostic d’une leucémie aiguë : ils peuvent masquer le diagnostic (lyse des lymphoblastes) et compromettre la classification.",
    CNPU, saisie=unique("+Corticoïdes", "Paracétamol", "Antibiotique en cas de fièvre", "Transfusion de globules rouges")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("lam-s-im1", "315-04", "signes", "Neutropénie", "single", 5,
    "Leucémie aiguë : manifestation clinique de la neutropénie ?",
    ["Infections sévères"],
    ["Fièvre", "Bactéries", "Angine"],
    "Insuffisance médullaire",
    "Insuffisance médullaire : syndrome anémique (pâleur, dyspnée, tachycardie), syndrome infectieux lié à la neutropénie (fièvre, angine ulcéronécrotique, infections sévères), syndrome hémorragique cutanéo-muqueux (purpura pétéchial et ecchymotique) ; syndrome tumoral associé.",
    SFH, saisie=unique("+Infections sévères", "Purpura pétéchial", "Pâleur", "Splénomégalie")))
C(Carte("lam-s-im2", "315-04", "signes", "Insuffisance médullaire", "truefalse", 5,
    "Insuffisance médullaire de la leucémie aiguë : vrai ou faux ?",
    ["Anémie, infections, hémorragies"],
    ["Trois lignées", "Cytopénies", "Moelle"],
    "Clinique",
    "L’insuffisance médullaire associe syndrome anémique, syndrome infectieux (neutropénie) et syndrome hémorragique (thrombopénie) ; le syndrome tumoral est un mécanisme distinct (prolifération blastique).",
    SFH, saisie=vrai_faux("V Une angine ulcéronécrotique peut révéler | Une angine révèle rarement une leucémie",
                          "V Le purpura est pétéchial et ecchymotique | Le purpura est infiltré et nécrotique",
                          "V Les adénopathies relèvent du syndrome tumoral | Les adénopathies relèvent de l’insuffisance médullaire")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("lam-d-def1", "315-01", "maladies", "Seuil de blastes", "single", 4,
    "Leucémie aiguë (OMS) : seuil de blastes médullaires ?",
    ["20 %"],
    ["Moelle", "Myélogramme"],
    "Seuil",
    "La leucémie aiguë est une hémopathie maligne liée à la prolifération clonale de précurseurs hématopoïétiques bloqués à un stade précoce de différenciation (blastes), envahissant la moelle et entraînant une insuffisance médullaire. Critère OMS : ≥ 20 % de blastes médullaires ; certaines anomalies génétiques récurrentes suffisent quel que soit le pourcentage ; la classification FAB historique retenait 30 %, seuil encore cité dans certains documents.",
    SFH, saisie=unique("+20 %", "5 %", "50 %", "30 %")))
C(Carte("lam-d-def2", "315-01", "maladies", "LA : mécanisme", "single", 5,
    "Leucémie aiguë : anomalie fondamentale ?",
    ["Blocage de différenciation précoce"],
    ["Clonal", "Précurseurs"],
    "Physiopathologie",
    "Prolifération clonale de précurseurs bloqués à un stade précoce : envahissement médullaire et insuffisance médullaire (anémie, thrombopénie, neutropénie).",
    SFH, saisie=unique("+Blocage de différenciation précoce", "Excès de cellules matures", "Hémolyse périphérique", "Carence en folates")))
C(Carte("lam-d-def3", "315-01", "maladies", "LA et génétique", "single", 5,
    "Leucémie aiguë avec t(15;17), 12 % de blastes : diagnostic retenu ?",
    ["Oui"],
    ["Anomalie récurrente", "Promyélocytaire"],
    "Exception",
    "Certaines anomalies génétiques récurrentes (t(15;17), t(8;21), inv(16)) suffisent au diagnostic quel que soit le pourcentage de blastes.",
    SFH, saisie=unique("+Oui", "Non, seuil 20 % requis", "Non, seuil 30 % requis", "Oui, une fois à 20 % de blastes")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("lam-n-cat1", "315-02", "maladies", "Catégories de leucémies aiguës", "single", 5,
    "Leucémie aiguë : examen confirmant la lignée ?",
    ["Cytométrie en flux"],
    ["Myéloïde", "Lymphoïde"],
    "Examen",
    "Deux grandes catégories selon la lignée : leucémies aiguës myéloïdes (âge médian vers 70 ans) et lymphoïdes (enfant) ; l’immunophénotypage par cytométrie en flux confirme la lignée. Forme particulière : leucémie aiguë promyélocytaire (LAM3, t(15;17)) avec CIVD.",
    SFH, saisie=unique("+Cytométrie en flux", "Électrophorèse des protéines", "Biopsie ganglionnaire", "Frottis sanguin")))
C(Carte("lam-n-cat2", "315-02", "maladies", "LAM3", "single", 5,
    "Leucémie aiguë promyélocytaire : complication initiale ?",
    ["CIVD"],
    ["t(15;17)", "Hémorragie"],
    "Complication",
    "La leucémie aiguë promyélocytaire (LAM3, t(15;17), PML-RARA) se complique de CIVD : urgence, acide tout-trans-rétinoïque.",
    SFH, saisie=unique("+CIVD", "Hyperviscosité", "Hypercalcémie", "Syndrome cave")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("lam-m-mye1", "315-07", "biologie", "Myélogramme dans les leucémies aiguës", "multiple", 5,
    "Leucémie aiguë : apports du myélogramme ?",
    ["Affirme le diagnostic", "Immunophénotypage", "Caryotype", "Biologie moléculaire"],
    ["Blastes", "Lignée"],
    "Cytologie",
    "Myélogramme : affirme le diagnostic (≥ 20 % de blastes), lignée myéloïde ou lymphoïde (cytochimie, immunophénotypage par cytométrie en flux), caryotype et biologie moléculaire (anomalies récurrentes pronostiques). La biopsie ostéomédullaire n’est utile que si la moelle est fibreuse.",
    SFH, saisie=multiple("+Affirme le diagnostic", "+Immunophénotypage", "+Caryotype", "+Biologie moléculaire", "Dosage de l’EPO", "Électrophorèse")))
C(Carte("lam-m-mye2", "315-07", "seuils", "Seuil de blastes", "single", 4,
    "Seuil médullaire de blastes définissant la leucémie aiguë ?",
    ["≥ 20 %"],
    ["Moelle", "OMS"],
    "Seuil",
    "Leucémie aiguë : au moins 20 % de blastes médullaires (OMS).",
    SFH, saisie=unique("+≥ 20 %", "≥ 5 %", "≥ 50 %", "≥ 10 %")))
C(Carte("lam-m-ped1", "315-10", "prises-en-charge", "Myélogramme chez l’enfant", "multiple", 5,
    "Enfant : indications du myélogramme ?",
    ["Cytopénie avec syndrome tumoral", "Douleurs osseuses et hémogramme anormal", "Avant corticothérapie si doute", "PTI atypique"],
    ["Blastes", "Hémopathie"],
    "Indications",
    "Indications chez l’enfant : cytopénie(s) inexpliquée(s), cytopénie avec syndrome tumoral, douleurs osseuses inexpliquées avec anomalie de l’hémogramme, avant toute corticothérapie si une hémopathie n’est pas éliminée (arthrite juvénile, PTI) et avant de traiter un PTI atypique.",
    CNPU, saisie=multiple("+Cytopénie avec syndrome tumoral", "+Douleurs osseuses et hémogramme anormal", "+Avant corticothérapie si doute", "+PTI atypique", "PTI typique de l’enfant", "Anémie ferriprive carentielle")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("lam-o-eti1", "315-03", "etiologies", "Leucémies aiguës : causes", "multiple", 4,
    "Leucémies aiguës : facteurs favorisants connus ?",
    ["Inhibiteurs de topo-isomérase II", "Benzène", "Évolution d’un syndrome myélodysplasique", "Trisomie 21"],
    ["Secondaires", "De novo"],
    "Étiologies",
    "La majorité des LA sont de novo, sans cause retrouvée. Facteurs connus : chimiothérapies (alkylants, inhibiteurs de topo-isomérase II), radiations ionisantes, benzène (reconnu en maladie professionnelle), évolution d’une hémopathie (syndrome myélodysplasique ou myéloprolifératif), trisomie 21 et autres syndromes constitutionnels.",
    SFH, saisie=multiple("+Inhibiteurs de topo-isomérase II", "+Benzène", "+Évolution d’un syndrome myélodysplasique", "+Trisomie 21", "Hépatite A", "Carence martiale")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("lam-c-enf1", "315-09", "signes", "Leucémie aiguë de l’enfant", "multiple", 3,
    "Leucémie de l’enfant : signes cliniques d’appel ?",
    ["Douleurs osseuses", "Pâleur", "Hépatosplénomégalie"],
    ["Hémogramme", "Pédiatrie"],
    "Orientation",
    "Cancer le plus fréquent de l’enfant : pâleur, fièvre persistante, purpura, douleurs osseuses (refus de marcher, souvent prises pour une arthrite juvénile), adénopathies, hépatosplénomégalie, détresse respiratoire sur masse médiastinale ; myélogramme au moindre doute.",
    SFH, saisie=multiple("+Douleurs osseuses", "+Pâleur", "+Hépatosplénomégalie", "Prurit isolé", "Eczéma")))
C(Carte("lam-c-enf2", "315-09", "maladies", "Douleurs osseuses de l’enfant", "unique", 3,
    "Enfant qui refuse de marcher avec cytopénies : diagnostic à évoquer ?",
    ["Leucémie aiguë"],
    ["Os", "Hémogramme"],
    "Piège",
    "Les douleurs osseuses de la leucémie aiguë sont souvent prises pour une arthrite juvénile : hémogramme et myélogramme au moindre doute, avant toute corticothérapie.",
    SFH, saisie=unique("+Leucémie aiguë", "Synovite transitoire", "Maladie de Kawasaki", "Ostéochondrite")))
C(Carte("lam-c-gra2", "315-05", "maladies", "LAM3 et CIVD", "unique", 3,
    "Leucémie aiguë avec CIVD sévère : type à évoquer ?",
    ["LAM3 promyélocytaire"],
    ["Hémorragie", "Coagulation"],
    "Forme",
    "La CIVD s’observe surtout dans la LAM3 promyélocytaire, exposant à des hémorragies graves ; traitement urgent par acide tout-trans-rétinoïque.",
    SFH, saisie=unique("+LAM3 promyélocytaire", "LAL B de l’enfant", "LMC", "LLC")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("lam-s2-hiat1", "315-06", "biologie", "Leucémie aiguë : hémogramme", "truefalse", 3,
    "Leucémie aiguë : hiatus et réticulocytes, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Blastes", "Sang"],
    "Hiatus",
    "Évocateurs : cytopénies (anémie arégénérative avec réticulocytes bas, thrombopénie, neutropénie), blastose circulante, hiatus leucémique (blastes et cellules matures sans formes intermédiaires), qui s’oppose à la myélémie équilibrée des syndromes myéloprolifératifs. Leucocytose variable, parfois normale ou basse.",
    SFH, saisie=vrai_faux("V Hiatus sans formes intermédiaires | Myélémie équilibrée", "V Réticulocytes bas | Réticulocytes élevés", "V Leucocytes parfois bas | Leucocytes élevés en règle")))
C(Carte("lam-s2-def1", "315-01", "seuils", "Leucémie aiguë : définition", "truefalse", 3,
    "Définition de la leucémie aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Moelle", "Blastes"],
    "Seuil OMS",
    "La leucémie aiguë est une hémopathie maligne liée à la prolifération clonale de précurseurs hématopoïétiques bloqués à un stade précoce de différenciation (blastes), entraînant une insuffisance médullaire. Seuil OMS : ≥ 20 % de blastes médullaires (la classification FAB historique retenait 30 %, seuil encore cité dans certains documents) ; certaines anomalies génétiques récurrentes (t(8;21), inv(16), t(15;17)) suffisent quel que soit le pourcentage.",
    SFH, saisie=vrai_faux("V ≥ 20 % de blastes (OMS) | ≥ 5 % de blastes (OMS)", "V Anomalies récurrentes suffisantes | Anomalies génétiques sans valeur", "V Blocage de différenciation | Maturation complète")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("lam-w2-lam3", "315-02", "maladies", "Leucémie aiguë promyélocytaire", "truefalse", 2,
    "Leucémie aiguë promyélocytaire (LAM3) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Moelle", "Hémorragie"],
    "Forme",
    "LAM3 : translocation t(15;17) (PML-RARA), CIVD fréquente avec risque hémorragique majeur, urgence thérapeutique ; traitement par acide tout-trans-rétinoïque (ATRA) et trioxyde d’arsenic, de très bon pronostic.",
    SFH, saisie=vrai_faux("V Translocation t(15;17) | Translocation t(9;22)", "V CIVD fréquente | Thrombose veineuse sans CIVD", "V Traitement par ATRA | Traitement par imatinib")))
C(Carte("lam-w2-cat1", "315-02", "maladies", "Catégories de leucémies aiguës", "unique", 1,
    "Leucémies aiguës : base des deux grandes catégories ?",
    ["Lignée myéloïde ou lymphoïde"],
    ["Blastes", "Sang"],
    "Classement",
    "Deux grandes catégories selon la lignée des blastes : leucémies aiguës myéloïdes (adulte, âge médian vers 70 ans) et lymphoïdes (enfant surtout). LAM3 promyélocytaire : forme particulière avec CIVD.",
    SFH, saisie=unique("+Lignée myéloïde ou lymphoïde", "Âge au diagnostic", "Taux de leucocytes", "Présence d’une splénomégalie")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("lam-x2-mye1", "315-07", "biologie", "Myélogramme dans les leucémies aiguës", "multiple", 2,
    "Myélogramme d’une leucémie aiguë : analyses ?",
    ["Cytométrie en flux", "Caryotype médullaire", "Biologie moléculaire"],
    ["Moelle", "Blastes"],
    "Analyses",
    "Myélogramme : blastes ≥ 20 %, cytologie, immunophénotypage par cytométrie en flux (lignée myéloïde ou lymphoïde), caryotype et biologie moléculaire (anomalies récurrentes pronostiques). La biopsie ostéomédullaire n’est utile que si la moelle est fibreuse (aspiration impossible).",
    SFH, saisie=multiple("+Cytométrie en flux", "+Caryotype médullaire", "+Biologie moléculaire", "Biopsie ostéomédullaire de principe", "Ferritinémie")))
C(Carte("lam-x2-enf1", "315-10", "biologie", "Myélogramme chez l’enfant", "truefalse", 2,
    "Myélogramme chez l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Moelle", "Enfant"],
    "Indication",
    "Chez l’enfant : myélogramme devant une anomalie inexpliquée de l’hémogramme (bi- ou pancytopénie, blastes), des douleurs osseuses faisant évoquer une arthrite juvénile, et avant toute corticothérapie si une hémopathie n’est pas éliminée. Réalisé sous sédation adaptée ou anesthésie, en centre spécialisé.",
    SFH, saisie=vrai_faux("V Avant corticoïdes si hémopathie possible | Après corticoïdes si hémopathie possible", "V Sous sédation adaptée | Sans antalgie", "V Douleurs osseuses pseudo-arthritiques | Douleurs osseuses sans intérêt")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("lam-z2-med1", "315-05", "complications", "Leucémie aiguë : complications au diagnostic", "match", 2,
    "Associer chaque complication de leucémie aiguë à son mécanisme.",
    ["Appariement"],
    ["Moelle", "Blastes"],
    "Gravité",
    "Signes de gravité d’une leucémie aiguë : CIVD (LAM3, hémorragies graves, risque hémorragique majeur), leucostase (hyperleucocytose : détresse respiratoire, troubles neurologiques), syndrome de lyse, sepsis sur neutropénie (antibiothérapie probabiliste en urgence), masse médiastinale compressive (LAL T). Toute LA suspectée impose une hospitalisation en urgence en hématologie.",
    SFH, saisie=appariement(("Leucostase", "Hyperleucocytose"), ("CIVD", "Leucémie promyélocytaire"), ("Compression trachéale", "Masse médiastinale"), ("Choc septique", "Neutropénie"))))
C(Carte("lam-z2-enf1", "315-09", "signes", "Leucémie aiguë de l’enfant", "truefalse", 2,
    "Leucémie aiguë de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Moelle", "Enfant"],
    "Présentation",
    "La leucémie aiguë est le cancer le plus fréquent de l’enfant ; signes : pâleur, purpura, fièvre persistante, douleurs osseuses souvent prises pour une arthrite juvénile, refus de marcher, adénopathies, hépatosplénomégalie, détresse respiratoire sur masse médiastinale. Myélogramme au moindre doute ; pas de corticoïdes avant le diagnostic.",
    SFH, saisie=vrai_faux("V Cancer le plus fréquent de l’enfant | Cancer rare de l’enfant", "V Douleurs osseuses fréquentes | Douleurs osseuses exceptionnelles", "V Peut simuler une arthrite juvénile | Distincte d’une arthrite juvénile")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("lam-b3-fab1", "315-01", "seuils", "Leucémie aiguë : seuil historique", "unique", 3,
    "Leucémie aiguë : seuil de blastes de l’ancienne classification FAB ?",
    ["30 %"],
    ["Leucémie", "Blastes"],
    "FAB",
    "La leucémie aiguë est une hémopathie maligne liée à la prolifération clonale de précurseurs bloqués à un stade précoce de différenciation, entraînant une insuffisance médullaire ; seuil OMS : 20 % de blastes médullaires (la classification FAB historique retenait 30 %, seuil encore cité dans certains documents) ; certaines anomalies, t(15;17), t(8;21), inv(16), suffisent quel que soit le pourcentage.",
    SFH, saisie=unique("+30 %", "20 %", "10 %", "50 %")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("lam-d3-myel1", "315-07", "biologie", "Leucémie aiguë : myélogramme", "multiple", 2,
    "Leucémie aiguë : analyses réalisées sur le myélogramme ?",
    ["Immunophénotypage", "Caryotype", "Biologie moléculaire"],
    ["Moelle", "Blastes"],
    "Analyses",
    "Myélogramme d’une leucémie aiguë : affirme le diagnostic (blastes ≥ 20 %), cytologie (myéloïde ou lymphoïde, corps d’Auer, myéloperoxydase), immunophénotypage par cytométrie en flux, caryotype et FISH, biologie moléculaire (NPM1, FLT3, BCR-ABL1) : pronostic et thérapeutique ; maladie résiduelle.",
    SFH, saisie=multiple("+Immunophénotypage", "+Caryotype", "+Biologie moléculaire", "Coloration de Perls exclusive", "Dosage du fer sérique")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("lam-f3-civd1", "315-05", "complications", "Leucémie promyélocytaire : CIVD", "unique", 3,
    "Leucémie aiguë associée classiquement à une CIVD inaugurale : type ?",
    ["LAM3 promyélocytaire"],
    ["Sang", "Coagulation"],
    "Type",
    "Leucémies aiguës : signes de gravité : CIVD (typique de la LAM3 promyélocytaire, urgence : ATRA dès la suspicion), hyperleucocytose avec leucostase (détresse respiratoire, troubles neurologiques), syndrome de lyse tumorale, neutropénie fébrile, thrombopénie hémorragique.",
    SFH, saisie=unique("+LAM3 promyélocytaire", "LAL de la lignée B", "LAM2 avec maturation", "Leucémie lymphoïde chronique")))
C(Carte("lam-f3-enf1", "315-09", "signes", "Leucémie de l’enfant : signes", "multiple", 2,
    "Enfant : signes évocateurs de leucémie aiguë ?",
    ["Douleurs osseuses", "Purpura", "Hépatosplénomégalie"],
    ["Enfant", "Sang"],
    "Signes",
    "Leucémie aiguë de l’enfant (LAL surtout, pic 2-5 ans) : pâleur, asthénie, fièvre, purpura, douleurs osseuses (boiterie, refus de marcher), adénopathies, hépatosplénomégalie ; NFS avec cytopénies, parfois blastes circulants ; myélogramme pour le diagnostic.",
    CNPU, saisie=multiple("+Douleurs osseuses", "+Purpura", "+Hépatosplénomégalie", "Prurit à l’eau chaude", "Prise de poids")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("lam-g3-type1", "315-01", "biologie", "Leucémie aiguë : typage", "unique", 2,
    "Leucémie aiguë : examen déterminant la lignée myéloïde ou lymphoïde ?",
    ["Immunophénotypage en cytométrie de flux"],
    ["Sang", "Blastes"],
    "Typage",
    "Leucémie aiguë : blastes ≥ 20 % dans la moelle (OMS) ou anomalie génétique définissante ; typage par immunophénotypage en cytométrie de flux (lignée myéloïde ou lymphoïde B ou T), cytochimie (myéloperoxydase), corps d’Auer (myéloïde) ; caryotype et biologie moléculaire pour le pronostic.",
    SFH, saisie=unique("+Immunophénotypage en cytométrie de flux", "Électrophorèse des protéines sériques", "Biopsie ostéomédullaire", "Test de Coombs direct et haptoglobine sérique")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("lam-i3-myel1", "315-07", "biologie", "Leucémie aiguë : myélogramme", "truefalse", 2,
    "Myélogramme d’une leucémie aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Moelle", "Blastes"],
    "Myélogramme",
    "Myélogramme d’une leucémie aiguë : au moins 20 % de blastes médullaires ; cytochimie et immunophénotypage par cytométrie en flux (lignée myéloïde ou lymphoïde) ; caryotype et biologie moléculaire : anomalies récurrentes pronostiques (t(15;17), t(8;21)) ; la biopsie ostéomédullaire n’est utile que si la moelle est fibreuse.",
    SFH, saisie=vrai_faux("V Seuil de 20 % de blastes médullaires | Seuil de 5 % de blastes médullaires", "V Immunophénotypage par cytométrie en flux | Immunophénotypage par électrophorèse", "F Biopsie ostéomédullaire en règle | Biopsie ostéomédullaire si moelle fibreuse")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("lam-j3-myel1", "315-10", "biologie", "Myélogramme chez l’enfant", "multiple", 2,
    "Chez l’enfant, quand faut-il ponctionner la moelle ?",
    ["Cytopénie avec adénopathies", "Douleurs osseuses et hémogramme anormal", "Hépatosplénomégalie avec cytopénie"],
    ["Moelle", "Enfant"],
    "Myélogramme",
    "Indications chez l’enfant : cytopénie(s) inexpliquée(s), blastes circulants, cytopénie avec syndrome tumoral (adénopathies, hépatosplénomégalie), douleurs osseuses inexpliquées avec anomalie de l’hémogramme ; il est réalisé sous anesthésie en centre spécialisé, avant toute corticothérapie.",
    SFH, saisie=multiple("+Cytopénie avec adénopathies", "+Douleurs osseuses et hémogramme anormal", "+Hépatosplénomégalie avec cytopénie", "Thrombopénie isolée lors d’une varicelle", "Anémie ferriprive isolée")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("lam-l3-enf1", "315-09", "signes", "Leucémie aiguë de l’enfant", "multiple", 2,
    "Leucémie aiguë de l’enfant : circonstances évocatrices ?",
    ["Refus de marcher", "Ecchymoses inexpliquées", "Masse médiastinale"],
    ["Enfant", "Sang"],
    "Circonstances",
    "Circonstances évocatrices : pâleur, ecchymoses inexpliquées, fièvre persistante, douleurs osseuses et refus de marcher, adénopathies, hépatosplénomégalie, atteinte testiculaire, détresse respiratoire sur masse médiastinale (LAL T) ; biologie : cytopénies, blastes au frottis, syndrome de lyse des lymphoblastes ; myélogramme au moindre doute.",
    SFH, saisie=multiple("+Refus de marcher", "+Ecchymoses inexpliquées", "+Masse médiastinale", "Polyglobulie isolée", "Hypertension artérielle")))
C(Carte("lam-l3-gr1", "315-05", "complications", "Leucémie aiguë : gravité", "truefalse", 2,
    "Leucémie aiguë : signes de gravité, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sang", "Urgence"],
    "Gravité",
    "Signes de gravité : sepsis sur neutropénie (antibiothérapie probabiliste en urgence), hémorragie sur thrombopénie profonde, CIVD (LAM3 promyélocytaire : risque hémorragique majeur, traitement urgent par acide tout-trans-rétinoïque dès la suspicion), leucostase si hyperleucocytose, syndrome de lyse ; toute LA suspectée impose une hospitalisation en urgence en hématologie.",
    SFH, saisie=vrai_faux("V LAM3 : ATRA dès la suspicion | LAM3 : ATRA après le caryotype", "V CIVD : hémorragies graves | CIVD : thromboses isolées", "F Bilan ambulatoire programmé | Hospitalisation en urgence en hématologie")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("lam-m3-def1", "315-01", "seuils", "Leucémie aiguë : définition", "truefalse", 2,
    "Critères définissant une leucémie aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Moelle", "Blastes"],
    "Définition",
    "La leucémie aiguë est une hémopathie maligne liée à la prolifération clonale de précurseurs hématopoïétiques bloqués à un stade précoce (blastes), entraînant une insuffisance médullaire ; diagnostic : blastes ≥ 20 % au myélogramme (OMS ; la classification FAB historique retenait 30 %, seuil encore cité dans certains documents) ; certaines anomalies (t(8;21), inv(16), t(15;17)) suffisent au diagnostic quel que soit le pourcentage de blastes ; immunophénotypage, cytogénétique, biologie moléculaire pour le pronostic.",
    SFH, saisie=vrai_faux("V Blastes ≥ 20 % (OMS) | Blastes ≥ 5 % (OMS)", "V t(15;17) suffisante quel que soit le pourcentage | t(15;17) sans valeur diagnostique", "F Prolifération de cellules matures | Prolifération de précurseurs bloqués")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("lam-n3-mye1", "315-07", "biologie", "Leucémie aiguë : myélogramme", "multiple", 2,
    "Leucémie aiguë : à quoi sert la ponction médullaire ?",
    ["Affirmer le diagnostic", "Préciser la lignée", "Caryotype pronostique", "Évaluer la réponse au traitement"],
    ["Moelle", "Blastes"],
    "Myélogramme",
    "Myélogramme d’une leucémie aiguë : il affirme le diagnostic (blastes ≥ 20 %), précise la lignée myéloïde ou lymphoïde (cytochimie, immunophénotypage), et permet caryotype et biologie moléculaire à la recherche d’anomalies récurrentes pronostiques (chromosome Philadelphie dans la LAL) ; évaluation de la réponse au traitement.",
    SFH, saisie=multiple("+Affirmer le diagnostic", "+Préciser la lignée", "+Caryotype pronostique", "+Évaluer la réponse au traitement", "Mesurer la ferritinémie", "Dépister une carence martiale")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("lam-o3-enf1", "315-09", "signes", "Leucémie aiguë de l’enfant : signes d’appel", "multiple", 2,
    "Enfant : signes devant faire évoquer une leucémie aiguë ?",
    ["Refus de marcher par douleurs osseuses", "Purpura", "Adénopathies diffuses", "Masse médiastinale"],
    ["Enfant", "Moelle"],
    "Signes d’appel",
    "Évoquer une LA chez l’enfant devant pâleur, fièvre persistante, infections, purpura, douleurs osseuses avec refus de marcher, adénopathies, hépatosplénomégalie, atteinte testiculaire, détresse respiratoire sur masse médiastinale (LAL T) ; biologie : cytopénies, blastes au frottis, syndrome de lyse des lymphoblastes ; myélogramme au moindre doute, sans corticoïdes préalables qui compromettent le diagnostic.",
    SFH, saisie=multiple("+Refus de marcher par douleurs osseuses", "+Purpura", "+Adénopathies diffuses", "+Masse médiastinale", "Hypertension artérielle isolée", "Bon appétit")))
C(Carte("lam-o3-def1", "315-01", "seuils", "Leucémie aiguë : critères", "truefalse", 2,
    "Leucémie aiguë : seuil de blastes médullaires et critères, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Blastes", "Moelle"],
    "Critères",
    "La leucémie aiguë est une hémopathie maligne liée à la prolifération clonale de précurseurs hématopoïétiques bloqués à un stade précoce (blastes), envahissant la moelle et entraînant une insuffisance médullaire ; critère : blastes ≥ 20 % des cellules médullaires (OMS), la classification FAB historique retenait 30 %, seuil encore cité dans certains documents ; typage par immunophénotypage en cytométrie de flux ; caryotype et biologie moléculaire pour le pronostic.",
    SFH, saisie=vrai_faux("V Blastes ≥ 20 % selon l’OMS | Blastes ≥ 5 % selon l’OMS", "V FAB : seuil historique de 30 % | FAB : seuil historique de 10 %", "F Typage par le caryotype | Typage par immunophénotypage")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("lam-p3-mye1", "315-07", "biologie", "Myélogramme : apport de chaque analyse", "match", 2,
    "Leucémie aiguë : relier chaque analyse de la moelle à son apport",
    ["Appariement"],
    ["Moelle", "Hématologie"],
    "Analyses",
    "Myélogramme d’une leucémie aiguë : cytologie (affirme le diagnostic, blastes ≥ 20 %), immunophénotypage par cytométrie en flux (précise la lignée myéloïde ou lymphoïde), caryotype et biologie moléculaire à la recherche d’anomalies récurrentes pronostiques (t(15;17), t(8;21), chromosome Philadelphie dans la LAL) ; myélogrammes ultérieurs pour l’évaluation de la réponse au traitement.",
    SFH, saisie=appariement(("Cytologie", "Pourcentage de blastes"), ("Cytométrie en flux", "Lignée myéloïde ou lymphoïde"), ("Caryotype", "Anomalies chromosomiques pronostiques"), ("Myélogramme de contrôle", "Réponse au traitement"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("lam-q3-enf1", "315-09", "signes", "LA de l’enfant : signes évocateurs", "multiple", 2,
    "Leucémie aiguë de l’enfant : signes ou situations évocateurs ?",
    ["Augmentation du volume testiculaire", "Fièvre persistante", "Syndrome de lyse au diagnostic"],
    ["Enfant", "Moelle"],
    "Circonstances",
    "Leucémie aiguë de l’enfant (LAL surtout) : syndrome d’insuffisance médullaire (pâleur, infections, fièvre persistante, purpura), syndrome tumoral (adénopathies, hépatosplénomégalie, atteinte testiculaire, douleurs osseuses, refus de marcher), syndrome de lyse des lymphoblastes ; éviter les corticoïdes avant le diagnostic ; myélogramme au moindre doute.",
    SFH, saisie=multiple("+Augmentation du volume testiculaire", "+Fièvre persistante", "+Syndrome de lyse au diagnostic", "Hypertrophie parotidienne", "Hippocratisme digital")))
C(Carte("lam-q3-ins1", "315-01", "mecanismes", "Leucémie aiguë : conséquence médullaire", "unique", 2,
    "Leucémie aiguë : conséquence directe de l’envahissement de la moelle ?",
    ["Insuffisance médullaire"],
    ["Moelle", "Blastes"],
    "Mécanisme",
    "La leucémie aiguë est une hémopathie maligne liée à la prolifération clonale de précurseurs hématopoïétiques bloqués dans leur différenciation (blastes ≥ 20 % de la moelle ; 30 % dans l’ancienne classification FAB, seuil encore cité dans certains documents), entraînant une insuffisance médullaire (anémie, neutropénie, thrombopénie) ; caryotype et biologie moléculaire pour le pronostic.",
    SFH, saisie=unique("+Insuffisance médullaire", "Hypercalcémie maligne", "Syndrome d’hyperviscosité", "Amylose AL")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("lam-s3-mol1", "315-01", "biologie", "LA : biologie moléculaire", "unique", 2,
    "Leucémie aiguë : intérêt de la cytogénétique et de la biologie moléculaire ?",
    ["Classer et établir le pronostic"],
    ["Moelle", "Gènes"],
    "Intérêt",
    "La leucémie aiguë est une hémopathie maligne liée à la prolifération clonale de précurseurs bloqués (blastes) envahissant la moelle : au moins 20 % de blastes médullaires (OMS), 30 % étant un seuil encore cité dans certains documents ; cytologie et immunophénotypage pour la lignée, cytogénétique et biologie moléculaire pour la classification et le pronostic.",
    SFH, saisie=unique("+Classer et établir le pronostic", "Compter les blastes médullaires", "Affirmer seule le diagnostic positif", "Remplacer le myélogramme")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("lam-u3-age1", "315-08", "seuils", "LAL de l’enfant : âge", "unique", 2,
    "Leucémie aiguë lymphoblastique de l’enfant : pic de fréquence ?",
    ["Entre 2 et 5 ans"],
    ["Leucémie", "Enfant"],
    "Âge",
    "Leucémies aiguës de l’enfant : premier cancer de l’enfant (≈ 30 %), LAL ≈ 80 % des cas avec un pic entre 2 et 5 ans ; facteurs favorisants : trisomie 21, irradiation ; pronostic des LAL de l’enfant bon (≈ 90 % de guérison).",
    SFH, saisie=unique("+Entre 2 et 5 ans", "Avant 3 mois", "Entre 12 et 15 ans", "Uniquement à l’adolescence")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-315-01", "315-04", "signes", "Leucémie aiguë", "unique", 4,
    "Leucémie aiguë : quel signe buccal évoque une forme monoblastique ?",
    ["Hypertrophie des gencives"],
    ["Infiltration", "LAM4 ou LAM5"],
    "Sémiologie",
    "L’infiltration gingivale est typique des formes à composante monocytaire.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Hypertrophie des gencives", "Carie multiple", "Muguet isolé", "Dépapillation de la langue")))
C(Carte("v70-315-02", "315-04", "complications", "Leucémie aiguë", "unique", 5,
    "Leucémie avec saignements diffus et fibrinogène bas : quel sous-type ?",
    ["Promyélocytaire"],
    ["CIVD", "Acide tout-transrétinoïque"],
    "Complication",
    "LAM3 : CIVD ; t(15;17) ; acide tout-transrétinoïque et arsenic en urgence.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Promyélocytaire", "Lymphoblastique B", "Monoblastique", "Mégacaryoblastique")))
C(Carte("v70-315-03", "315-06", "biologie", "Leucémie aiguë", "unique", 5,
    "Blaste avec corps d’Auer : quelle lignée ?",
    ["Myéloïde"],
    ["Bâtonnets azurophiles", "Frottis"],
    "Biologie",
    "Les corps d’Auer signent une LAM.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Myéloïde", "Histiocytaire", "Lymphoïde T", "Plasmocytaire")))
C(Carte("v70-315-04", "315-08", "sante-publique", "Leucémie aiguë", "unique", 4,
    "LAL de l’enfant : taux de guérison actuel ?",
    ["Environ 90 %"],
    ["Chimiothérapie prolongée", "Meilleur que chez l’adulte"],
    "Proportion",
    "Survie à 5 ans ≈ 90 % chez l’enfant, moindre chez l’adulte.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, leucémies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Environ 90 %", "Environ 10 %", "Environ 30 %", "Environ 50 %")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-315-05", "315-04", "signes", "Leucémie aiguë", "unique", 7,
    "Leucémie aiguë : sous quel taux de plaquettes craindre l’hémorragie grave ?",
    ["Moins de 20 G/L"],
    ["Bulles buccales", "Fond d’œil"],
    "Seuil",
    "Une coagulopathie associée relève ce seuil.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Moins de 20 G/L", "Moins de 100 G/L", "Moins de 150 G/L", "Moins de 400 G/L")))
C(Carte("v70-315-06", "315-04", "signes", "Leucémie aiguë", "unique", 6,
    "Leucémie aiguë : pourquoi l’anémie est-elle mal tolérée ?",
    ["Installation rapide"],
    ["Dyspnée, tachycardie", "Pas d’adaptation"],
    "Sémiologie",
    "Les anémies chroniques, elles, sont mieux supportées.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Installation rapide", "Fer très bas", "Sang trop visqueux", "Rate trop petite")))
C(Carte("v70-315-07", "315-06", "biologie", "Leucémie aiguë", "unique", 7,
    "Blastes, D-dimères très élevés, fibrinogène à 0,8 g/L : quel type ?",
    ["Promyélocytaire"],
    ["CIVD", "Translocation t(15;17)"],
    "Biologie",
    "Acide tout-trans-rétinoïque sans attendre la génétique.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Promyélocytaire", "À cellules chevelues", "Lymphoïde T", "Mégacaryocytaire")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-315-08", "315-10", "biologie", "Hémopathies de l’enfant", "unique", 7,
    "Purpura thrombopénique immunologique typique de l’enfant : quelle place du myélogramme ?",
    ["Inutile"],
    ["Bon état, pas de rate ni ganglion", "Frottis normal"],
    "Biologie",
    "Fait si signe atypique.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, leucémies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Inutile", "Obligatoire dans l’heure", "Hebdomadaire", "Avant tout frottis")))
C(Carte("v71-315-01", "315-02", "biologie", "Reconnaître la lignée", "unique", 5,
    "Quel examen distingue blastes lymphoïdes et myéloïdes ?",
    ["Cytométrie en flux"],
    ["Marqueurs de surface", "Moelle ou sang"],
    "Examen",
    "CD19 pour B, CD3 pour T, myéloperoxydase pour myéloïde.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Cytométrie en flux", "Hémogramme", "Ferritine", "Biopsie du ganglion")))
C(Carte("v71-315-02", "315-01", "mecanismes", "Moelle bloquée", "unique", 3,
    "Quelle anomalie cellulaire définit une leucémie aiguë ?",
    ["Prolifération de précurseurs bloqués"],
    ["Blastes d’au moins 20 %", "Installation rapide"],
    "Définition",
    "La moelle ne produit plus de cellules normales.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Prolifération de précurseurs bloqués", "Accumulation de cellules matures", "Destruction immunologique des plaquettes", "Excès de plasmocytes différenciés")))
C(Carte("v71-315-03", "315-01", "seuils", "Avant l’OMS", "unique", 6,
    "Ancienne classification franco-américano-britannique : quel taux de blastes médullaires exigeait-elle ?",
    ["30 %"],
    ["L’OMS a retenu 20 %", "Myélogramme"],
    "Taux",
    "Certaines anomalies génétiques dispensent du seuil.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+30 %", "5 %", "10 %", "50 %")))
C(Carte("v71-315-04", "315-01", "biologie", "Myéloïde ou lymphoïde", "unique", 4,
    "Marqueurs CD des blastes : par quelle technique les lit-on ?",
    ["Immunophénotypage en cytométrie de flux"],
    ["CD19, CD3, CD33", "Résultat en quelques heures"],
    "Technique",
    "La morphologie seule ne suffit pas.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Immunophénotypage en cytométrie de flux", "Électrophorèse des protéines du sérum", "Dosage de la LDH sérique", "Biopsie d’un ganglion superficiel")))
C(Carte("v71-315-05", "315-01", "complications", "Trois lignées en panne", "unique", 3,
    "Quelle conséquence des blastes explique anémie, infections et saignements ?",
    ["Insuffisance médullaire"],
    ["Pancytopénie", "Syndrome hémorragique"],
    "Conséquence",
    "Fièvre et neutropénie imposent une antibiothérapie immédiate.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Insuffisance médullaire", "Hypersplénisme", "Hémolyse intravasculaire", "Consommation des facteurs")))
C(Carte("v71-315-06", "315-01", "biologie", "Le caryotype guide le traitement", "unique", 4,
    "À quoi sert le caryotype d’une leucémie aiguë au diagnostic ?",
    ["Classer et établir le pronostic"],
    ["Greffe discutée selon le risque", "Thérapie ciblée"],
    "Utilité",
    "La t(15;17) change tout le traitement.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Classer et établir le pronostic", "Doser la chimiothérapie orale", "Suivre la fonction rénale", "Repérer une infection latente")))
C(Carte("v71-315-07", "315-04", "complications", "Sans défenses", "unique", 1,
    "Blastes dans la moelle, 0,2 G/L de neutrophiles : quelle conséquence clinique ?",
    ["Infections sévères"],
    ["Fièvre sans foyer", "Candidose, angine"],
    "Conséquence",
    "Une fièvre isolée suffit à déclencher l’antibiotique.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Infections sévères", "Thromboses veineuses", "Pâleur", "Pétéchies")))
C(Carte("v71-315-08", "315-04", "signes", "Des gencives envahies", "unique", 2,
    "LAM à composante monocytaire : que montre la bouche ?",
    ["Hypertrophie des gencives"],
    ["LAM4, LAM5", "Leucémides cutanées"],
    "Signe",
    "Des leucémides cutanées s’y associent.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Hypertrophie des gencives", "Langue géographique", "Sécheresse", "Taches brunes de la joue")))
C(Carte("v71-315-09", "315-04", "seuils", "Le seuil qui saigne", "unique", 1,
    "Blastes et thrombopénie : au-dessous de quel chiffre transfuser en prévention ?",
    ["Moins de 20 G/L"],
    ["Fond d’œil", "Purpura muqueux"],
    "Seuil",
    "Fièvre ou purpura muqueux font transfuser plus tôt.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Moins de 20 G/L", "Moins de 150 G/L", "Moins de 100 G/L", "Moins de 80 G/L")))
C(Carte("v71-315-10", "315-04", "maladies", "Le fibrinogène s’effondre", "unique", 1,
    "Ecchymoses en nappe, CIVD, corps d’Auer en fagots : quelle LAM ?",
    ["Promyélocytaire"],
    ["Acide tout-trans-rétinoïque", "t(15;17)"],
    "Sous-type",
    "L’acide rétinoïque se débute sans attendre la génétique.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Promyélocytaire", "Mégacaryoblastique", "Érythroblastique", "Monoblastique")))
C(Carte("v71-315-11", "315-04", "mecanismes", "Le corps n’a pas le temps", "unique", 2,
    "Hémoglobine à 7 g/dL : pourquoi dyspnée majeure en cas de leucémie aiguë ?",
    ["Installation rapide"],
    ["Quelques semaines", "Pas d’adaptation"],
    "Explication",
    "Une baisse sur des années serait mieux supportée.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Installation rapide", "Hémolyse cachée", "Carence en fer", "Excès de plasma")))
C(Carte("v71-315-12", "315-05", "complications", "Des vaisseaux encombrés", "unique", 3,
    "Plus de 100 G/L de blastes : quelle complication atteint poumons et cerveau ?",
    ["Leucostase"],
    ["Hydroxyurée en urgence", "Transfusion à éviter"],
    "Complication",
    "Transfuser des globules rouges l’aggrave.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Leucostase", "Syndrome de lyse tumorale", "Thrombose porte", "Hémolyse")))
C(Carte("v71-315-13", "315-05", "medicaments", "Faire mûrir", "unique", 2,
    "Fusion PML-RARA : quelle molécule fait mûrir les cellules leucémiques ?",
    ["Acide tout-trans-rétinoïque"],
    ["Associé à l’arsenic", "Sans attendre la génétique"],
    "Molécule",
    "Un trioxyde d’arsenic lui est associé.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Acide tout-trans-rétinoïque", "Acide folinique à forte dose", "Imatinib", "Cytarabine")))
C(Carte("v71-315-14", "315-06", "biologie", "Le coup de fil du biologiste", "unique", 1,
    "Quelles cellules du frottis sanguin font évoquer une leucémie aiguë ?",
    ["Blastes circulants"],
    ["Chromatine fine", "Cytoplasme basophile"],
    "Cellules",
    "Ils peuvent manquer dans le sang et n’être vus que dans la moelle.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Blastes circulants", "Schizocytes nombreux", "Lymphocytes activés", "Drépanocytes")))
C(Carte("v71-315-15", "315-06", "biologie", "Des aiguilles dans la cellule", "unique", 2,
    "Bâtonnets rouges dans le cytoplasme : quelle lignée leucémique ?",
    ["Myéloïde"],
    ["Granulations azurophiles", "CD13 et CD33"],
    "Lignée",
    "Ces corps d’Auer ne se voient pas dans une leucémie lymphoblastique.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Myéloïde", "Lymphoïde B", "Lymphoïde T", "Plasmocytaire")))
C(Carte("v71-315-16", "315-06", "maladies", "L’urgence qui saigne", "unique", 2,
    "Quelle leucémie aiguë se traite par acide tout-trans rétinoïque ?",
    ["Promyélocytaire"],
    ["CIVD inaugurale", "Fusion PML-RARA"],
    "Type",
    "Le traitement débute dès la suspicion, avant la génétique.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Promyélocytaire", "Lymphoblastique", "Monoblastique", "Mégacaryoblastique")))
C(Carte("v71-315-17", "315-09", "medicaments", "Ne pas effacer les preuves", "unique", 2,
    "Ganglions, pâleur et plaquettes basses chez un enfant : quel médicament peut masquer la leucémie ?",
    ["Corticoïdes"],
    ["Myélogramme d’abord", "Lyse des blastes"],
    "Médicament",
    "Ils peuvent aussi déclencher un syndrome de lyse.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Corticoïdes", "Antipaludéens", "Paracétamol", "Fer")))
C(Carte("v71-315-18", "315-02", "signes", "Une ombre derrière le sternum", "unique", 2,
    "LAL de forme T : quelle masse voit-on à la radiographie ?",
    ["Une masse médiastinale"],
    ["Adolescent", "Syndrome cave"],
    "Masse",
    "Elle correspond au thymus.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Une masse médiastinale", "Une masse hépatique", "Une masse surrénale", "Une masse osseuse")))
C(Carte("v71-315-19", "315-02", "etiologies", "L’âge des petits", "unique", 1,
    "Quelle leucémie aiguë est la plus fréquente chez l’enfant ?",
    ["La leucémie aiguë lymphoïde"],
    ["CD19, CD10", "Guérison fréquente"],
    "Type",
    "Après 60 ans, c’est la forme myéloïde.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+La leucémie aiguë lymphoïde", "La leucémie aiguë myéloïde", "La leucémie myéloïde chronique", "La leucémie lymphoïde chronique")))
C(Carte("v71-315-20", "315-02", "biologie", "Un bâtonnet rose", "unique", 2,
    "Blastes au myélogramme : quelle inclusion oriente vers une leucémie aiguë myéloïde ?",
    ["Les corps d’Auer"],
    ["Blastes", "Cytoplasme"],
    "Inclusion",
    "La myéloperoxydase est également positive.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 315 Leucémies aiguës", "https://sfh.hematologie.net"), saisie=unique("+Les corps d’Auer", "Les corps de Howell-Jolly", "Les corps de Heinz", "Les corps de Lewy")))
C(Carte("v71-315-21", "315-08", "sante-publique", "Une leucémie de l’enfant", "unique", 4,
    "Leucémie aiguë lymphoblastique à cinq ans : quelle chance de guérir ?",
    ["Environ 90 %"],
    ["Protocoles nationaux", "Deux ans de traitement"],
    "Chance",
    "Le pronostic est moins bon avant un an et chez l’adulte.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, leucémies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Environ 90 %", "Environ 30 %", "Environ 50 %", "Environ 10 %")))
C(Carte("v71-315-22", "315-10", "prises-en-charge", "Une ponction évitable", "unique", 7,
    "Pétéchies à 4 ans, plaquettes à 12, reste normal : quelle place pour la ponction médullaire ?",
    ["Inutile"],
    ["Hémogramme par ailleurs normal", "Pas d’organomégalie"],
    "Place",
    "On la fait si une autre lignée est touchée.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, leucémies de l’enfant", "https://www.cnpu.fr"), saisie=unique("+Inutile", "Urgente dès l’arrivée", "Systématique à J2", "Obligatoire avant tout conseil")))
