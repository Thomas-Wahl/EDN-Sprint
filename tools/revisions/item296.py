"""Item 296 · Agranulocytose médicamenteuse."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

SFH = ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net")
ANSM = ("ANSM · Métamizole et risque d’agranulocytose ; antithyroïdiens de synthèse, rappel des règles de surveillance", "https://ansm.sante.fr")
IDSA = ("IDSA · Clinical practice guideline for the use of antimicrobial agents in neutropenic patients with cancer, Clin Infect Dis 2011", "https://doi.org/10.1093/cid/cir073")

LOT = Lot(items=[296], theme={296: "hemato"}, icone={296: "droplet"}, etiquette={296: "Agranulocytose"})
C = LOT.cartes.append

C(Carte("agra-def", "296-01", "seuils", "Définition de l’agranulocytose", "single", 1,
    "Seuil de polynucléaires neutrophiles définissant l’agranulocytose ?",
    ["Moins de 0,5 G/L"],
    ["Neutropénie profonde", "Risque infectieux"],
    "Seuil",
    "Neutropénie : polynucléaires neutrophiles inférieurs à 1,5 G/L chez l’adulte (seuil plus bas, vers 1 G/L, chez les sujets d’origine africaine : neutropénie ethnique bénigne). Agranulocytose : neutrophiles inférieurs à 0,5 G/L, avec risque infectieux majeur, d’autant plus que le chiffre est bas (inférieur à 0,1 G/L) et la durée longue.",
    SFH, saisie=unique("+Moins de 0,5 G/L", "Moins de 1,5 G/L", "Moins de 1 G/L", "Moins de 2 G/L")))
C(Carte("agra-seuils", "296-01", "seuils", "Neutropénie et agranulocytose", "match", 2,
    "Associe chaque taux de neutrophiles à sa définition.",
    ["< 1,5 G/L : neutropénie ; < 0,5 G/L : agranulocytose"],
    ["Adulte", "Sévérité"],
    "Taux",
    "Neutrophiles normaux chez l’adulte : 1,5 à 7 G/L. Neutropénie : moins de 1,5 G/L. Agranulocytose : moins de 0,5 G/L. Le risque infectieux devient majeur en dessous de 0,5 G/L et extrême en dessous de 0,1 G/L.",
    SFH, saisie=appariement(("3 G/L", "Normal"), ("1 G/L", "Neutropénie"), ("0,3 G/L", "Agranulocytose"))))
C(Carte("agra-meca", "296-02", "mecanismes", "Mécanismes de l’agranulocytose", "sort", 3,
    "Mécanisme immunoallergique ou toxique ?",
    ["Immunoallergique : brutal, dose-indépendant ; toxique : progressif, dose-dépendant"],
    ["Réintroduction", "Précurseurs médullaires"],
    "Mécanisme",
    "Mécanisme immunoallergique : destruction des neutrophiles et de leurs précurseurs par des anticorps (médicament haptène), début brutal, indépendant de la dose, récidive immédiate et plus grave à la réintroduction (métamizole, antithyroïdiens). Mécanisme toxique : atteinte directe des précurseurs myéloïdes, installation progressive, dépendant de la dose et de la durée (phénothiazines, clozapine, chimiothérapie).",
    SFH, saisie=tri("Immunoallergique", "Toxique", a=["Installation brutale", "Indépendant de la dose", "Récidive rapide à la réintroduction"], b=["Installation progressive", "Dépendant de la dose cumulée", "Atteinte directe des précurseurs"])))
C(Carte("agra-decouverte", "296-03", "signes", "Circonstances de découverte", "multi", 1,
    "Circonstances de découverte d’une agranulocytose médicamenteuse ?",
    ["Fièvre ou angine sous traitement, hémogramme de surveillance"],
    ["Médicaments à risque connu", "Surveillance hématologique obligatoire"],
    "Découverte",
    "L’agranulocytose est découverte devant une fièvre, une angine ou une infection sous traitement récemment introduit, ou sur un hémogramme de surveillance systématique (clozapine, et devant toute fièvre ou angine sous antithyroïdiens de synthèse), plus rarement par hasard. Toute fièvre sous antithyroïdien impose un hémogramme en urgence.",
    ANSM, saisie=multiple("+Fièvre sous antithyroïdien de synthèse", "+Angine sous traitement récemment introduit", "+Hémogramme de surveillance sous clozapine", "Purpura pétéchial", "Splénomégalie", "Adénopathies diffuses")))
C(Carte("agra-ats", "296-03", "medicaments", "Surveillance des antithyroïdiens", "single", 2,
    "Fièvre à 39 °C et angine sous carbimazole : premier examen ?",
    ["Hémogramme en urgence"],
    ["Information du patient", "Premiers mois"],
    "Sans attendre",
    "Les antithyroïdiens de synthèse (carbimazole, thiamazole, propylthiouracile) exposent à l’agranulocytose immunoallergique, surtout les trois premiers mois. Le patient est informé : toute fièvre, angine ou infection impose un hémogramme en urgence et l’arrêt du traitement si les neutrophiles sont inférieurs à 1 G/L, avec contre-indication définitive des antithyroïdiens en cas d’agranulocytose.",
    ANSM, saisie=unique("+Hémogramme en urgence", "Test de diagnostic rapide du streptocoque", "Dosage de la TSH", "Échographie thyroïdienne")))
C(Carte("agra-infection", "296-04", "signes", "Tableau infectieux", "multi", 1,
    "Signes infectieux évocateurs d’une agranulocytose ?",
    ["Fièvre élevée, angine ulcéro-nécrotique, signes locaux pauvres"],
    ["Sepsis", "Pas de pus"],
    "Infection",
    "Fièvre élevée brutale avec frissons, souvent isolée ; angine ulcéro-nécrotique ou stomatite, lésions périnéales ou anales ; pneumopathie, sepsis ou choc septique. Les signes locaux sont pauvres (absence de pus, image radiologique discrète) faute de neutrophiles. Germes : bacilles à Gram négatif (entérobactéries, Pseudomonas), staphylocoques.",
    SFH, saisie=multiple("+Fièvre élevée avec frissons", "+Angine ulcéro-nécrotique", "+Lésions périnéales", "+Choc septique", "Abcès collecté volumineux", "Purpura thrombopénique")))
C(Carte("agra-signes-locaux", "296-04", "signes", "Pauvreté des signes locaux", "truefalse", 2,
    "Infection chez un patient agranulocytaire : vrai ou faux ?",
    ["Signes locaux pauvres, fièvre souvent seul signe"],
    ["Absence de neutrophiles", "Urgence"],
    "Signes locaux",
    "Sans neutrophiles, la réaction inflammatoire locale est faible : pas de pus, foyer pulmonaire peu visible, ECBU sans leucocyturie. La fièvre est souvent le seul signe et suffit à imposer une antibiothérapie urgente. L’évolution vers le choc septique peut être très rapide.",
    SFH, saisie=vrai_faux("V La fièvre peut être le seul signe | La fièvre manque toujours", "F La leucocyturie est constante si infection urinaire | La leucocyturie peut manquer en cas d’infection urinaire", "V Un choc septique peut survenir en quelques heures | Un choc septique ne survient qu’après plusieurs jours", "F L’absence de pus élimine une infection | L’absence de pus n’élimine pas une infection")))
C(Carte("agra-nfs", "296-05", "biologie", "Hémogramme de l’agranulocytose", "multi", 1,
    "Hémogramme typique d’une agranulocytose médicamenteuse ?",
    ["Neutropénie isolée, hémoglobine et plaquettes normales"],
    ["Frottis", "Autres lignées"],
    "Isolée",
    "L’agranulocytose médicamenteuse donne une neutropénie isolée, souvent profonde : hémoglobine et plaquettes normales, pas de cellules anormales au frottis. Une monocytose ou une myélémie transitoire annoncent la récupération. Une atteinte d’autres lignées ou des blastes orientent vers une aplasie ou une hémopathie.",
    SFH, saisie=multiple("+Neutrophiles inférieurs à 0,5 G/L", "+Hémoglobine normale", "+Plaquettes normales", "Blastes circulants", "Thrombopénie profonde", "Anémie macrocytaire")))
C(Carte("agra-myelo", "296-06", "biologie", "Indications du myélogramme", "multi", 2,
    "Indications du myélogramme devant une agranulocytose ?",
    ["Autres cytopénies, cellules anormales, pas de médicament, pas de récupération"],
    ["Diagnostic différentiel", "Hémopathie"],
    "Myélogramme",
    "Le myélogramme n’est pas systématique devant une agranulocytose isolée avec médicament suspect. Il est indiqué si une autre lignée est atteinte, si le frottis montre des cellules anormales (blastes), sans médicament imputable, ou si les neutrophiles ne remontent pas une à deux semaines après l’arrêt. Aspect typique : disparition de la lignée granuleuse ou blocage de maturation au stade promyélocyte.",
    SFH, saisie=multiple("+Thrombopénie associée", "+Blastes au frottis", "+Absence de médicament suspect", "+Pas de remontée après arrêt du médicament", "Neutropénie isolée sous métamizole", "Fièvre isolée")))
C(Carte("agra-myelo-aspect", "296-06", "biologie", "Aspect médullaire", "single", 3,
    "Aspect typique du myélogramme dans l’agranulocytose immunoallergique ?",
    ["Blocage de maturation granuleuse"],
    ["Promyélocytes", "Autres lignées normales"],
    "Moelle",
    "Dans l’agranulocytose immunoallergique, la moelle est de richesse normale, avec lignées érythroblastique et mégacaryocytaire normales et soit une disparition des précurseurs granuleux, soit un blocage de maturation au stade promyélocyte ou myélocyte (aspect parfois trompeur de leucémie aiguë promyélocytaire, sans corps d’Auer).",
    SFH, saisie=unique("+Blocage de maturation granuleuse", "Moelle pauvre sur les trois lignées", "Envahissement blastique", "Mégaloblastose")))
C(Carte("agra-enquete", "296-07", "etiologies", "Enquête étiologique", "multi", 1,
    "Éléments de l’enquête étiologique d’une agranulocytose ?",
    ["Tous les médicaments, automédication, chronologie, déclaration"],
    ["Imputabilité", "Déclaration"],
    "Enquête",
    "Recenser tous les médicaments des semaines précédentes, y compris automédication, phytothérapie, toxiques (cocaïne coupée au lévamisole) ; établir la chronologie (imputabilité) ; éliminer les autres causes (infection virale, carence en B12 ou folates, hémopathie, auto-immunité) ; déclarer au centre régional de pharmacovigilance ; ne jamais réintroduire le médicament pour tester.",
    SFH, saisie=multiple("+Recenser l’automédication", "+Établir la chronologie des prises", "+Déclarer à la pharmacovigilance", "Réintroduire le médicament pour confirmer", "Test cutané au médicament", "Dosage des anticorps antinucléaires d’abord")))
C(Carte("agra-culprits", "296-07", "medicaments", "Médicaments responsables", "multi", 1,
    "Agranulocytose aiguë : quels médicaments sont les plus souvent en cause ?",
    ["Métamizole, antithyroïdiens, clozapine, sulfasalazine, cotrimoxazole"],
    ["Pharmacovigilance", "Surveillance"],
    "Médicament",
    "Principaux médicaments : métamizole (noramidopyrine, retiré en France mais disponible à l’étranger), antithyroïdiens de synthèse, clozapine, sulfasalazine, cotrimoxazole et sulfamides, dapsone, défériprone, carbamazépine, bêtalactamines à forte dose prolongée, ticlopidine. La liste n’est jamais exhaustive : tout médicament peut être en cause.",
    ANSM, saisie=multiple("+Métamizole", "+Carbimazole", "+Clozapine", "+Sulfasalazine", "+Cotrimoxazole", "Paracétamol", "Lévothyroxine")))
C(Carte("agra-clozapine", "296-07", "medicaments", "Clozapine", "single", 2,
    "Antipsychotique imposant une surveillance régulière de l’hémogramme ?",
    ["Clozapine"],
    ["Schizophrénie résistante", "Hebdomadaire au début"],
    "Antipsychotique",
    "La clozapine, réservée à la schizophrénie résistante, expose à l’agranulocytose : hémogramme avant traitement, chaque semaine pendant 18 semaines, puis chaque mois jusqu’à 1 an, toutes les 12 semaines la 2e année et une fois par an ensuite, en l’absence de neutropénie (ANSM 2025 ; auparavant, chaque mois à vie). Arrêt définitif si les neutrophiles passent sous 1 G/L.",
    ANSM, saisie=unique("+Clozapine", "Olanzapine", "Rispéridone", "Aripiprazole")))
C(Carte("agra-diff", "296-07", "etiologies", "Autres causes de neutropénie", "multi", 2,
    "Diagnostics à éliminer devant une neutropénie isolée ?",
    ["Infection virale, carence B12 ou folates, hémopathie, auto-immunité, ethnique"],
    ["Diagnostic différentiel", "Contexte"],
    "Différentiel",
    "Devant une neutropénie, éliminer : neutropénie ethnique bénigne (sujets d’origine africaine, modérée, sans infection), infection virale (VIH, EBV, hépatites) ou bactérienne sévère, carence en vitamine B12 ou folates, hypersplénisme, lupus ou syndrome de Felty, hémopathie (leucémie aiguë, myélodysplasie, leucémie à grands lymphocytes granuleux).",
    SFH, saisie=multiple("+Neutropénie ethnique bénigne", "+Infection virale", "+Carence en vitamine B12", "+Leucémie aiguë", "Hyperthyroïdie", "Diabète")))
C(Carte("agra-ttt", "296-08", "prises-en-charge", "Prise en charge de l’agranulocytose fébrile", "multi", 1,
    "Agranulocytose fébrile : mesures urgentes ?",
    ["Arrêt du médicament, hospitalisation, hémocultures, antibiotiques IV larges"],
    ["Neutropénie fébrile", "Dans l’heure"],
    "Urgence",
    "Agranulocytose fébrile : urgence vitale. Arrêt du médicament suspect (et des non indispensables), hospitalisation, isolement protecteur, hémocultures et prélèvements orientés puis antibiothérapie intraveineuse probabiliste à large spectre active sur Pseudomonas (pipéracilline-tazobactam ou céfépime, plus aminoside si choc, plus vancomycine si cathéter ou lésion cutanée), débutée dans l’heure.",
    IDSA, saisie=multiple("+Arrêt du médicament suspect", "+Hospitalisation", "+Hémocultures avant antibiotiques", "+Antibiothérapie IV active sur Pseudomonas", "Attendre le résultat des hémocultures", "Amoxicilline orale")))
C(Carte("agra-ordre", "296-08", "prises-en-charge", "Séquence de prise en charge", "order", 2,
    "Classe les étapes devant une agranulocytose fébrile.",
    ["Arrêt du médicament, hémocultures, antibiotiques IV, déclaration"],
    ["Délai", "Pharmacovigilance"],
    "Étapes",
    "Arrêter immédiatement le médicament suspect, prélever les hémocultures, débuter sans attendre l’antibiothérapie probabiliste intraveineuse à large spectre, puis déclarer au centre régional de pharmacovigilance et remettre au patient une carte de contre-indication définitive.",
    SFH, saisie=ordre("Arrêt du médicament suspect", "Hémocultures", "Antibiothérapie IV probabiliste", "Déclaration de pharmacovigilance")))
C(Carte("agra-apyretique", "296-11", "prises-en-charge", "Agranulocytose apyrétique", "truefalse", 2,
    "Agranulocytose médicamenteuse sans fièvre : vrai ou faux ?",
    ["Arrêt du médicament, surveillance rapprochée, consultation si fièvre"],
    ["Ambulatoire possible", "Éducation"],
    "Apyrexie",
    "Sans fièvre et en bon état général, la prise en charge peut être ambulatoire : arrêt du médicament, hémogramme rapproché jusqu’à remontée, hygiène buccale et cutanée, pas de prise de température rectale ni d’injection intramusculaire, consultation en urgence à la moindre fièvre. Pas d’antibiotique préventif systématique.",
    SFH, saisie=vrai_faux("V Une prise en charge ambulatoire est possible | L’hospitalisation est requise", "V Toute fièvre impose une consultation en urgence | Une fièvre peut attendre la consultation suivante", "F Une antibiothérapie préventive est systématique | Une antibiothérapie préventive n’est pas systématique", "F Le médicament est poursuivi à dose réduite | Le médicament responsable est arrêté")))
C(Carte("agra-gcsf", "296-11", "medicaments", "Facteurs de croissance", "single", 3,
    "Intérêt du G-CSF dans une agranulocytose médicamenteuse ?",
    ["Peut raccourcir la neutropénie, discuté si grave"],
    ["Facteur de croissance", "Non systématique"],
    "G-CSF",
    "Le G-CSF (filgrastim) peut raccourcir la durée de l’agranulocytose médicamenteuse ; il est discuté dans les formes graves (neutrophiles inférieurs à 0,1 G/L, sepsis sévère, sujet âgé, comorbidités), sans être systématique.",
    SFH, saisie=unique("+Peut raccourcir la neutropénie", "Indiqué dans chaque agranulocytose", "Contre-indiqué", "Remplace l’antibiothérapie")))
C(Carte("agra-ci", "296-11", "prises-en-charge", "Contre-indication définitive", "multi", 1,
    "Après une agranulocytose immunoallergique, que faire du médicament ?",
    ["Contre-indication définitive, carte remise au patient"],
    ["Rechallenge", "Réactions croisées"],
    "Réintroduction",
    "Le médicament responsable est contre-indiqué à vie, ainsi que les molécules de structure proche (par exemple tous les antithyroïdiens de synthèse après une agranulocytose au carbimazole : traitement radical de l’hyperthyroïdie). Le patient reçoit une carte ou un document mentionnant la contre-indication ; déclaration de pharmacovigilance obligatoire.",
    ANSM, saisie=multiple("+Contre-indication définitive", "+Molécules apparentées évitées", "+Document remis au patient", "Réintroduction à demi-dose", "Désensibilisation", "Reprise après normalisation")))
C(Carte("agra-chimio", "296-09", "prises-en-charge", "Neutropénie post-chimiothérapie", "truefalse", 3,
    "Agranulocytose après chimiothérapie : vrai ou faux ?",
    ["Attendue, durée prévisible, risque lié à profondeur et durée"],
    ["Nadir", "Neutropénie fébrile"],
    "Chimiothérapie",
    "Après chimiothérapie, l’agranulocytose est attendue (effet toxique dose-dépendant), avec un nadir et une durée prévisibles selon le protocole, et une récupération spontanée. Le risque infectieux dépend de la profondeur et surtout de la durée (plus de 7 jours : haut risque, comme après chimiothérapie d’induction de leucémie aiguë). Le G-CSF prophylactique est indiqué selon le risque de neutropénie fébrile.",
    IDSA, saisie=vrai_faux("V La durée est prévisible selon le protocole | La durée est imprévisible", "V Une neutropénie de plus de 7 jours est à haut risque | Une neutropénie de plus de 7 jours est à faible risque", "F Elle interdit de reprendre la chimiothérapie | La chimiothérapie peut être reprise", "V La récupération est spontanée | La récupération exige une greffe")))
C(Carte("agra-pronostic", "296-10", "prises-en-charge", "Pronostic de l’agranulocytose médicamenteuse", "multi", 2,
    "Facteurs de mauvais pronostic d’une agranulocytose médicamenteuse accidentelle ?",
    ["Âge élevé, sepsis grave, neutrophiles < 0,1 G/L, comorbidités"],
    ["Mortalité", "Récupération en 1 à 3 semaines"],
    "Pronostic",
    "Agranulocytose médicamenteuse accidentelle : guérison habituelle en une à trois semaines après l’arrêt du médicament, mortalité de quelques pour cent liée aux infections. Facteurs de gravité : âge supérieur à 65 ans, neutrophiles inférieurs à 0,1 G/L, sepsis grave ou choc, comorbidités (insuffisance rénale, cardiaque), retard au diagnostic.",
    SFH, saisie=multiple("+Âge supérieur à 65 ans", "+Neutrophiles inférieurs à 0,1 G/L", "+Choc septique", "+Insuffisance rénale associée", "Découverte sur hémogramme de surveillance", "Monocytose")))
C(Carte("agra-postchimio-vs", "296-10", "prises-en-charge", "Post-chimiothérapie ou accidentelle", "sort", 3,
    "Agranulocytose post-chimiothérapie ou médicamenteuse accidentelle ?",
    ["Chimiothérapie : attendue, prévisible ; accidentelle : imprévisible, médicament contre-indiqué"],
    ["Pronostic", "Déclaration"],
    "Contexte",
    "Post-chimiothérapie : attendue, dose-dépendante, durée prévisible, toutes les lignées souvent touchées, chimiothérapie poursuivie avec adaptation. Accidentelle : imprévisible, souvent immunoallergique, neutropénie isolée, déclaration de pharmacovigilance et contre-indication définitive, récupération en une à trois semaines après l’arrêt.",
    SFH, saisie=tri("Post-chimiothérapie", "Accidentelle", a=["Nadir prévisible", "Atteinte des autres lignées fréquente", "Traitement poursuivi après adaptation"], b=["Survenue imprévisible", "Neutropénie isolée", "Contre-indication définitive du médicament"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "agra-def": "edn-296-01-v58",
    "agra-meca": "lot-296-02",
    "agra-decouverte": "lot-296-03",
    "agra-infection": "lot-296-04",
    "agra-nfs": "lot-296-05",
    "agra-myelo": "lot-296-06",
    "agra-enquete": "lot-296-07",
    "agra-ttt": "lot-296-08",
    "agra-chimio": "lot-296-09",
    "agra-pronostic": "lot-296-10",
    "agra-apyretique": "lot-296-11"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("agra-v-nfs", "296-05", "biologie", "Hémogramme de l’agranulocytose", "single", 5,
    "Sous thiamazole, fièvre, angine, PNN 0,2 G/L, Hb et plaquettes normales : diagnostic ?",
    ["Agranulocytose médicamenteuse"],
    ["Antithyroïdien", "Neutrophiles", "Isolée"],
    "Moins de 0,5 G/L",
    "Agranulocytose : polynucléaires neutrophiles < 0,5 G/L, isolée (hémoglobine et plaquettes normales), le plus souvent médicamenteuse (antithyroïdiens de synthèse, métamizole, clozapine, cotrimoxazole). Fièvre = urgence : arrêt du médicament, hospitalisation, antibiothérapie probabiliste large, déclaration de pharmacovigilance.",
    SFH, saisie=unique("+Agranulocytose médicamenteuse", "Leucémie aiguë myéloïde débutante", "Aplasie médullaire idiopathique", "Hypersplénisme sur cirrhose")))
C(Carte("agra-w-nfs", "296-05", "biologie", "Hémogramme de l’agranulocytose", "single", 6,
    "Agranulocytose médicamenteuse immunoallergique : autres lignées à l’hémogramme ?",
    ["Normales"],
    ["Hémoglobine", "Plaquettes", "Isolée"],
    "Cytopénie isolée",
    "Agranulocytose médicamenteuse : neutropénie isolée profonde (PNN < 0,5 G/L, souvent < 0,1), hémoglobine et plaquettes normales, parfois monocytose de récupération. Une atteinte des autres lignées doit faire évoquer une hémopathie.",
    SFH, saisie=unique("+Normales", "Effondrées", "Blastes circulants", "Thrombopénie et anémie macrocytaire")))
C(Carte("agra-w-pec1", "296-08", "medicaments", "Prise en charge de l’agranulocytose", "single", 6,
    "Agranulocytose fébrile : délai d’administration de l’antibiothérapie ?",
    ["Dans l’heure"],
    ["Urgence", "Probabiliste", "Après hémocultures"],
    "Délai",
    "Agranulocytose fébrile : hospitalisation, hémocultures puis antibiothérapie probabiliste IV à large spectre (bêtalactamine antipyocyanique) dans l’heure ; arrêt du médicament suspect ; isolement protecteur.",
    IDSA, saisie=unique("+Dans l’heure", "Après 48 heures", "Après le myélogramme", "Après résultat des hémocultures")))
C(Carte("agra-w-pec2", "296-08", "prises-en-charge", "Prise en charge de l’agranulocytose", "single", 6,
    "Agranulocytose médicamenteuse : mesure administrative obligatoire ?",
    ["Déclaration de pharmacovigilance"],
    ["CRPV", "Effet indésirable", "Signalement"],
    "Signalement",
    "Agranulocytose médicamenteuse : arrêt définitif du médicament et des apparentés, déclaration au centre régional de pharmacovigilance, carte d’allergie remise au patient ; réintroduction contre-indiquée.",
    ANSM, saisie=unique("+Déclaration de pharmacovigilance", "Déclaration de maladie professionnelle", "Signalement au procureur", "Déclaration à l’ARS sous quarante-huit heures")))
C(Carte("agra-w-circ", "296-03", "medicaments", "Découverte de l’agranulocytose", "single", 6,
    "Agranulocytose médicamenteuse : antalgique classiquement en cause ?",
    ["Métamizole"],
    ["Noramidopyrine", "Pyrazolé", "ANSM"],
    "Molécule à risque",
    "Médicaments d’agranulocytose : métamizole (noramidopyrine), antithyroïdiens de synthèse, clozapine, sulfamides (cotrimoxazole), bêtalactamines à forte dose, dapsone, déférasirox, AINS.",
    ANSM, saisie=unique("+Métamizole", "Paracétamol", "Tramadol", "Morphine à libération prolongée")))
C(Carte("agra-w-inf", "296-04", "signes", "Tableau infectieux de l’agranulocytose", "single", 6,
    "Agranulocytose : caractéristique des infections ?",
    ["Peu de signes inflammatoires locaux"],
    ["Pus absent", "Fièvre isolée", "Évolution rapide"],
    "Sémiologie trompeuse",
    "Infections de l’agranulocytaire : fièvre souvent isolée, signes locaux pauvres (pas de pus, pas de foyer radiologique net), angine ulcéronécrotique, risque de choc septique rapide.",
    SFH, saisie=unique("+Peu de signes inflammatoires locaux", "Abcès volumineux", "Pus abondant", "Fièvre modérée avec évolution lente sur des semaines")))
C(Carte("agra-w-myelo", "296-06", "biologie", "Myélogramme dans l’agranulocytose", "single", 6,
    "Agranulocytose : indication du myélogramme ?",
    ["Anomalie d’une autre lignée"],
    ["Hémopathie", "Blastes", "Doute"],
    "Situation",
    "Myélogramme si anomalie d’une autre lignée, blastes, absence de médicament suspect, absence de récupération après 7-15 jours d’arrêt, ou doute sur une hémopathie.",
    SFH, saisie=unique("+Anomalie d’une autre lignée", "Fièvre", "Prise de carbimazole", "Neutropénie modérée isolée chez un sujet d’origine africaine")))
C(Carte("agra-w-def", "296-01", "seuils", "Définition de l’agranulocytose", "single", 6,
    "Agranulocytose : seuil de polynucléaires neutrophiles ?",
    ["< 0,5 G/L"],
    ["Neutropénie profonde", "Infection", "PNN"],
    "Valeur",
    "Agranulocytose : PNN < 0,5 G/L ; neutropénie : PNN < 1,5 G/L (< 1,2 G/L chez les sujets d’origine africaine) ; risque infectieux majeur si < 0,2 G/L.",
    SFH, saisie=unique("+< 0,5 G/L", "< 1,5 G/L", "< 4 G/L", "< 0,05 G/L")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("agra-y-en1", "296-07", "medicaments", "Clozapine", "truefalse", 5,
    "Clozapine et agranulocytose : vrai ou faux ?",
    ["Vrai"],
    ["Hémogramme", "Semaines", "Schizophrénie"],
    "Surveillance",
    "La clozapine est réservée à la schizophrénie résistante. Hémogramme chaque semaine pendant 18 semaines, puis chaque mois jusqu’à 1 an, toutes les 12 semaines la 2e année et une fois par an ensuite, en l’absence de neutropénie (ANSM 2025 ; auparavant, chaque mois à vie) ; arrêt définitif si les neutrophiles passent sous 1 G/L.",
    ANSM, saisie=vrai_faux("V Elle est réservée à la schizophrénie résistante | Elle est le premier choix de la schizophrénie",
                          "V L’hémogramme est hebdomadaire pendant 18 semaines | L’hémogramme est annuel pendant 18 semaines",
                          "V L’arrêt est définitif si les neutrophiles chutent sous le seuil | La reprise est possible dès la remontée des neutrophiles")))
C(Carte("agra-y-en2", "296-07", "medicaments", "Réintroduction", "single", 5,
    "Agranulocytose médicamenteuse guérie : test de réintroduction du médicament suspect ?",
    ["Contre-indiqué"],
    ["Imputabilité", "Récidive", "Allergie"],
    "Règle",
    "On ne réintroduit jamais le médicament suspect pour tester l’imputabilité : risque de récidive plus grave. Déclaration de pharmacovigilance et contre-indication notée.",
    ANSM, saisie=unique("+Contre-indiqué", "Recommandé à demi-dose", "Recommandé sous corticoïdes", "Possible après 1 mois")))
C(Carte("agra-y-en3", "296-07", "etiologies", "Causes rares d’agranulocytose", "multi", 6,
    "Agranulocytose : causes moins connues à rechercher ?",
    ["Cocaïne coupée au lévamisole", "Bêtalactamines à forte dose prolongée", "Métamizole acheté à l’étranger"],
    ["Toxicomanie", "Antibiotique", "Voyage"],
    "Interrogatoire",
    "Tout médicament peut être en cause : bêtalactamines à forte dose prolongée, métamizole (retiré en France mais disponible à l’étranger), cocaïne coupée au lévamisole. L’interrogatoire inclut automédication et toxiques.",
    SFH, saisie=multiple("+Cocaïne coupée au lévamisole", "+Bêtalactamines à forte dose prolongée", "+Métamizole acheté à l’étranger", "Paracétamol à dose usuelle", "Vitamine D")))
C(Carte("agra-y-en4", "296-07", "maladies", "Neutropénie ethnique", "single", 5,
    "Neutropénie modérée stable chez un sujet d’origine africaine asymptomatique : diagnostic ?",
    ["Neutropénie ethnique bénigne"],
    ["Constitutionnel", "Duffy", "Stable"],
    "Différentiel",
    "Diagnostics à éliminer devant une neutropénie : infection virale, carence en B12 ou folates, hémopathie (dont leucémie à grands lymphocytes granuleux), auto-immunité, et neutropénie ethnique bénigne chez les sujets d’origine africaine.",
    SFH, saisie=unique("+Neutropénie ethnique bénigne", "Agranulocytose médicamenteuse", "Leucémie aiguë myéloïde", "Aplasie médullaire idiopathique")))
C(Carte("agra-y-ci1", "296-03", "medicaments", "Antithyroïdiens de synthèse", "truefalse", 4,
    "Antithyroïdiens de synthèse et agranulocytose : vrai ou faux ?",
    ["Vrai"],
    ["Fièvre", "Mois", "Seuil"],
    "Surveillance",
    "Carbimazole, thiamazole et propylthiouracile exposent à l’agranulocytose immunoallergique, surtout les trois premiers mois. Fièvre ou angine : hémogramme en urgence ; arrêt si neutrophiles < 1 G/L ; contre-indication définitive des antithyroïdiens après agranulocytose.",
    ANSM, saisie=vrai_faux("V Le risque est maximal les trois premiers mois | Le risque apparaît après deux ans",
                          "V L’arrêt se fait si les neutrophiles sont < 1 G/L | L’arrêt se fait si les neutrophiles sont < 4 G/L",
                          "V Une agranulocytose contre-indique ensuite les antithyroïdiens | Une agranulocytose autorise le passage au propylthiouracile")))
C(Carte("agra-y-ci2", "296-03", "medicaments", "Médicaments à risque", "match", 5,
    "Associez la classe au médicament pourvoyeur d’agranulocytose.",
    ["Antithyroïdien : carbimazole", "Antalgique : métamizole", "Antipsychotique : clozapine", "Anti-infectieux : cotrimoxazole"],
    ["Classe", "Pharmacovigilance", "Neutrophiles"],
    "Pourvoyeurs",
    "Médicaments d’agranulocytose : antithyroïdiens (carbimazole, thiamazole, PTU), métamizole (noramidopyrine), clozapine, sulfamides (cotrimoxazole, sulfasalazine), bêtalactamines à forte dose.",
    ANSM, saisie=appariement(("Antithyroïdien de synthèse", "Carbimazole"), ("Antalgique", "Métamizole"), ("Antipsychotique", "Clozapine"), ("Sulfamide anti-infectieux", "Cotrimoxazole"))))
C(Carte("agra-y-ci3", "296-03", "signes", "Découverte fortuite", "single", 5,
    "Agranulocytose médicamenteuse : circonstance de découverte la plus fréquente ?",
    ["Fièvre ou infection sous traitement"],
    ["Angine", "Hasard", "Surveillance"],
    "Découverte",
    "Découverte habituelle par une fièvre ou une infection (angine ulcéronécrotique) sous traitement ; parfois sur un hémogramme de surveillance, plus rarement par hasard.",
    SFH, saisie=unique("+Fièvre ou infection sous traitement", "Saignement cutanéomuqueux", "Splénomégalie palpable", "Ictère cholestatique avec prurit généralisé")))
C(Carte("agra-y-nf1", "296-05", "biologie", "Hémogramme de l’agranulocytose", "truefalse", 5,
    "Hémogramme d’une agranulocytose médicamenteuse : vrai ou faux ?",
    ["Vrai"],
    ["Frottis", "Lignées", "Récupération"],
    "Isolée",
    "Agranulocytose médicamenteuse : neutropénie isolée < 0,5 G/L, hémoglobine et plaquettes normales, pas de cellules anormales au frottis. Une monocytose puis une myélémie transitoire annoncent la récupération. L’atteinte d’autres lignées ou des blastes orientent vers une hémopathie ou une aplasie.",
    SFH, saisie=vrai_faux("V Les autres lignées sont normales | Une anémie profonde est habituelle",
                          "V Une myélémie transitoire annonce la récupération | Une myélémie transitoire annonce une leucémie",
                          "V Le frottis ne montre pas de cellules anormales | Le frottis montre des blastes")))
C(Carte("agra-y-nf2", "296-05", "biologie", "Atteinte de plusieurs lignées", "single", 5,
    "Neutropénie profonde avec anémie et thrombopénie : orientation ?",
    ["Hémopathie ou aplasie"],
    ["Myélogramme", "Lignées", "Moelle"],
    "Différentiel",
    "Une atteinte des autres lignées doit faire évoquer une hémopathie (leucémie aiguë, myélodysplasie) ou une aplasie médullaire : frottis et myélogramme.",
    SFH, saisie=unique("+Hémopathie ou aplasie", "Agranulocytose immunoallergique typique", "Neutropénie ethnique bénigne", "Infection virale banale")))
C(Carte("agra-y-nf3", "296-05", "prises-en-charge", "Agranulocytose fébrile", "order", 5,
    "Agranulocytose fébrile : ordre de prise en charge ?",
    ["Arrêt du médicament", "Hémocultures", "Antibiothérapie large", "Pharmacovigilance"],
    ["Urgence", "Isolement", "Déclaration"],
    "Fièvre",
    "Fièvre = urgence : arrêt du médicament suspect, hospitalisation, prélèvements (hémocultures), antibiothérapie probabiliste large IV sans délai, puis déclaration de pharmacovigilance.",
    SFH, saisie=ordre("Arrêt du médicament suspect", "Hémocultures", "Antibiothérapie probabiliste large", "Déclaration de pharmacovigilance")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("agra-z-my1", "296-06", "biologie", "Aspects du myélogramme", "truefalse", 5,
    "Myélogramme d’une agranulocytose médicamenteuse : vrai ou faux ?",
    ["Vrai"],
    ["Richesse", "Promyélocyte", "Piège"],
    "Myélogramme",
    "La moelle est de richesse normale, avec soit un blocage de maturation au stade promyélocyte (aspect parfois trompeur de leucémie aiguë promyélocytaire), soit une disparition des précurseurs granuleux ; les autres lignées sont normales.",
    SFH, saisie=vrai_faux("V La moelle est de richesse normale | La moelle est envahie par des blastes",
                          "V Un blocage au stade promyélocyte est possible | Un blocage au stade promyélocyte élimine le diagnostic",
                          "V Les autres lignées sont normales | Les trois lignées sont effondrées")))
C(Carte("agra-z-my2", "296-06", "biologie", "Indications", "multi", 5,
    "Agranulocytose : situations imposant un myélogramme ?",
    ["Autre lignée atteinte", "Cellules anormales au frottis", "Absence de médicament imputable"],
    ["Plaquettes", "Blastes", "Iatrogénie"],
    "Indication",
    "Le myélogramme est indiqué si une autre lignée est atteinte, s’il existe des cellules anormales au frottis, en l’absence de médicament imputable ou si la neutropénie ne se corrige pas après l’arrêt du médicament.",
    SFH, saisie=multiple("+Autre lignée atteinte", "+Cellules anormales au frottis", "+Absence de médicament imputable", "Fièvre isolée", "Neutropénie corrigée en 7 jours")))
C(Carte("agra-z-pc1", "296-08", "prises-en-charge", "Après l’épisode", "truefalse", 5,
    "Après une agranulocytose médicamenteuse : vrai ou faux ?",
    ["Vrai"],
    ["Carte", "Déclaration", "Réintroduction"],
    "Suite",
    "Agranulocytose fébrile = urgence vitale : arrêt du médicament, hospitalisation, hémocultures, antibiothérapie IV large spectre dans l’heure ; puis déclaration au centre régional de pharmacovigilance, réintroduction contre-indiquée et carte d’allergie remise au patient.",
    ANSM, saisie=vrai_faux("V La réintroduction du médicament est contre-indiquée | Le médicament peut être réintroduit à demi-dose",
                           "V Une carte d’allergie est remise au patient | Une simple mention orale suffit",
                           "V Une déclaration de pharmacovigilance est faite | La déclaration est facultative pour une agranulocytose")))
C(Carte("agra-z-pc2", "296-08", "medicaments", "Antibiothérapie", "single", 5,
    "Agranulocytose fébrile : type d’antibiothérapie ?",
    ["β-lactamine IV à large spectre"],
    ["Pseudomonas", "Veine", "Probabiliste"],
    "Antibiotique",
    "Antibiothérapie probabiliste IV à large spectre active sur Pseudomonas (pipéracilline-tazobactam ou céphalosporine anti-pyocyanique), dans l’heure, après hémocultures.",
    IDSA, saisie=unique("+β-lactamine IV à large spectre", "Amoxicilline orale", "Fosfomycine-trométamol en dose unique orale", "Métronidazole oral")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("agra-g-def1", "296-01", "maladies", "Agranulocytose : mécanisme", "single", 5,
    "Agranulocytose sous métamizole apparue en quelques jours : mécanisme principal ?",
    ["Immuno-allergique"],
    ["Délai court", "Médicament"],
    "Physiopathologie",
    "Agranulocytose médicamenteuse : mécanisme immuno-allergique (survenue rapide, réintroduction interdite, ex. métamizole, antithyroïdiens) ou toxique dose-dépendant (chimiothérapie, survenue plus lente).",
    ANSM, saisie=unique("+Immuno-allergique", "Toxicité médullaire dose-dépendante", "Carence en folates", "Hypersplénisme")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("agra-e-ats1", "296-11", "medicaments", "Agranulocytose au carbimazole", "single", 5,
    "Agranulocytose au carbimazole : médicaments contre-indiqués ensuite ?",
    ["Antithyroïdiens de synthèse"],
    ["Classe", "Croisée", "Thyroïde"],
    "Contre-indication",
    "Après une agranulocytose immunoallergique, contre-indication définitive du médicament et souvent de sa classe (tous les antithyroïdiens de synthèse après une agranulocytose au carbimazole) ; carte remise au patient.",
    ANSM, saisie=unique("+Antithyroïdiens de synthèse", "Bêtabloquants", "Corticoïdes", "Lévothyroxine")))
C(Carte("agra-e-gest1", "296-11", "prises-en-charge", "Agranulocytose : gestes à éviter", "single", 4,
    "Agranulocytose : geste à éviter ?",
    ["Injection intramusculaire"],
    ["Infection", "Effraction", "Rectal"],
    "Geste",
    "Agranulocytose : pas de prise de température rectale ni d’injection intramusculaire (effraction cutanéo-muqueuse) ; isolement protecteur si neutrophiles < 0,1 G/L.",
    SFH, saisie=unique("+Injection intramusculaire", "Prise orale", "Lavage des mains", "Bain de bouche")))
C(Carte("agra-e-inf1", "296-04", "signes", "Agranulocytose : fièvre", "single", 4,
    "Agranulocytose fébrile sans foyer clinique : conduite ?",
    ["Antibiothérapie urgente"],
    ["Neutropénie", "Probabiliste", "Hémocultures"],
    "Conduite",
    "Chez l’agranulocytaire, la réaction inflammatoire locale est faible : la fièvre seule suffit à imposer une antibiothérapie urgente ; l’image radiologique peut être discrète.",
    IDSA, saisie=unique("+Antibiothérapie urgente", "Surveillance 48 h", "Paracétamol", "Corticothérapie")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("agra-l-med1", "296-10", "complications", "Agranulocytose médicamenteuse : pronostic", "truefalse", 4,
    "Agranulocytose médicamenteuse idiosyncrasique : vrai ou faux ?",
    ["Évaluer"],
    ["Neutrophiles", "Iatrogénie"],
    "Pronostic",
    "Guérison habituelle en une à trois semaines après l’arrêt du médicament ; mortalité de quelques pour cent liée aux infections. Facteurs de gravité : âge, comorbidités, choc septique, neutrophiles < 0,1 G/L, retard au diagnostic. Mécanisme non dose-dépendant (idiosyncrasique). Déclaration de pharmacovigilance et contre-indication définitive.",
    ANSM, saisie=vrai_faux("V Guérison en 1 à 3 semaines | Guérison en 6 à 12 mois", "V Non dose-dépendante | Dose-dépendante", "V Retard diagnostique aggravant | Retard diagnostique sans effet")))
C(Carte("agra-l-chi1", "296-09", "complications", "Neutropénie post-chimiothérapie", "truefalse", 3,
    "Neutropénie après chimiothérapie : durée et G-CSF, vrai ou faux ?",
    ["Évaluer"],
    ["Neutrophiles", "Aplasie"],
    "Pronostic",
    "Effet toxique dose-dépendant et prévisible, de durée variable : courte après chimiothérapie de tumeur solide, prolongée (> 7 jours) comme après chimiothérapie d’induction de leucémie aiguë, avec risque infectieux plus élevé. Le G-CSF prophylactique est indiqué selon le risque de neutropénie fébrile.",
    SFH, saisie=vrai_faux("V Dose-dépendante | Idiosyncrasique", "V Prolongée après induction de leucémie | Courte après induction de leucémie", "V G-CSF selon le risque de neutropénie fébrile | G-CSF interdit en prophylaxie")))
C(Carte("agra-l-mec1", "296-02", "mecanismes", "Mécanismes de l’agranulocytose médicamenteuse", "multiple", 4,
    "Agranulocytose idiosyncrasique : médicaments classiques ?",
    ["Antithyroïdiens de synthèse", "Clozapine", "Métamizole"],
    ["Neutrophiles", "Haptène"],
    "Médicaments",
    "Mécanisme immuno-allergique (médicament haptène, destruction des neutrophiles périphériques) ou toxique sur les précurseurs. Médicaments classiques : antithyroïdiens de synthèse, métamizole (noramidopyrine), clozapine, phénothiazines, sulfamides, bêta-lactamines à forte dose.",
    ANSM, saisie=multiple("+Antithyroïdiens de synthèse", "+Clozapine", "+Métamizole", "Paracétamol à dose usuelle", "Lévothyroxine")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("agra-p-eti1", "296-07", "medicaments", "Agranulocytose médicamenteuse : enquête", "truefalse", 3,
    "Imputabilité d’une agranulocytose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Neutrophiles", "Médicament"],
    "Enquête",
    "Tout médicament peut être en cause (antithyroïdiens, métamizole retiré en France mais disponible à l’étranger, clozapine…) ; on ne réintroduit jamais le médicament suspect pour tester l’imputabilité (risque de récidive plus grave) ; déclaration en pharmacovigilance. Diagnostic différentiel : leucémie à grands lymphocytes granuleux.",
    ANSM, saisie=vrai_faux("V Réintroduction proscrite | Réintroduction pour confirmer", "V Récidive plus grave possible | Récidive atténuée", "V Métamizole disponible à l’étranger | Métamizole sans risque")))
C(Carte("agra-p-eti2", "296-07", "biologie", "Surveillance des antithyroïdiens", "unique", 3,
    "Antithyroïdiens de synthèse : surveillance de l’hémogramme ?",
    ["Avant, puis chaque mois"],
    ["Neutrophiles", "Thyroïde"],
    "Surveillance",
    "Hémogramme avant le traitement puis chaque mois tant que le traitement dure (selon les AMM, au moins les premiers mois), et en urgence devant toute fièvre ou angine.",
    ANSM, saisie=unique("+Avant, puis chaque mois", "Une fois par an", "Seulement si fièvre", "Une fois par semestre")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("agra-n2-def1", "296-01", "seuils", "Agranulocytose : seuils", "match", 2,
    "Polynucléaires neutrophiles et interprétation : appariez.",
    ["Appariement"],
    ["Neutrophiles", "Infection"],
    "Seuils",
    "Neutrophiles normaux chez l’adulte : 1,5-7 G/L (jusqu’à 1,2 G/L chez les sujets d’origine africaine : neutropénie ethnique bénigne). Neutropénie < 1,5 G/L ; agranulocytose < 0,5 G/L avec risque infectieux majeur. Mécanisme médicamenteux immuno-allergique ou toxique dose-dépendant.",
    SFH, saisie=appariement(("3 G/L", "Normal"), ("1 G/L", "Neutropénie"), ("0,2 G/L", "Agranulocytose"))))

# --- couverture 2026-12 (vague 31) ---
C(Carte("agra-y2-mec1", "296-02", "mecanismes", "Mécanismes de l’agranulocytose médicamenteuse", "truefalse", 3,
    "Mécanismes d’une agranulocytose médicamenteuse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Neutrophile", "Médicament"],
    "Mécanisme",
    "Deux mécanismes : immuno-allergique (médicament haptène, destruction des neutrophiles périphériques, survenue rapide en cas de réintroduction) ou toxique dose-dépendant (atteinte des précurseurs médullaires : chimiothérapie, phénothiazines, bêta-lactamines à forte dose). Médicaments classiques : antithyroïdiens, métamizole, clozapine, sulfamides.",
    SFH, saisie=vrai_faux("V Immuno-allergique : récidive rapide si reprise | Immuno-allergique : tolérance à la reprise", "V Toxique : dose-dépendant | Toxique : indépendant de la dose", "V Antithyroïdiens classiques | Antithyroïdiens sans risque")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("agra-z2-rei1", "296-07", "medicaments", "Réintroduction après agranulocytose", "unique", 2,
    "Agranulocytose médicamenteuse : réintroduction pour tester l’imputabilité ?",
    ["Non, contre-indication"],
    ["Neutrophile", "Médicament"],
    "Réintroduction",
    "Enquête : tout médicament peut être en cause, interrogatoire incluant l’automédication ; on ne réintroduit pas le médicament suspect pour tester l’imputabilité (contre-indication notée) ; diagnostics à éliminer : leucémie à grands lymphocytes granuleux, carences, infections virales.",
    SFH, saisie=unique("+Non, contre-indication", "Oui, à demi-dose", "Non, sauf en hospitalisation", "Oui, après 1 mois")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("agra-a3-cart1", "296-08", "sante-publique", "Agranulocytose : suites", "multiple", 2,
    "Agranulocytose médicamenteuse : mesures après l’épisode ?",
    ["Déclaration de pharmacovigilance", "Carte de contre-indication", "Éviction définitive du médicament"],
    ["Neutrophiles", "Toxicité"],
    "Suites",
    "Agranulocytose fébrile = urgence vitale : arrêt du médicament, hospitalisation, isolement protecteur, hémocultures et prélèvements orientés, antibiothérapie IV à large spectre dans l’heure (céphalosporine anti-pyocyanique) ; puis déclarer au centre régional de pharmacovigilance et remettre au patient une carte de contre-indication définitive.",
    SFH, saisie=multiple("+Déclaration de pharmacovigilance", "+Carte de contre-indication", "+Éviction définitive du médicament", "Réintroduction à demi-dose", "Vaccination antigrippale urgente")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("agra-b3-foy1", "296-04", "signes", "Agranulocytose : infection pulmonaire", "unique", 2,
    "Agranulocytose fébrile : particularité d’une pneumopathie ?",
    ["Image radiologique discrète"],
    ["Neutropénie", "Poumon"],
    "Poumon",
    "Infection chez l’agranulocytaire : faute de neutrophiles, la réaction inflammatoire locale est faible ; foyer pulmonaire peu visible, l’image radiologique peut être discrète (pas de foyer radiologique net), pas de pus ; fièvre souvent seul signe ; bacilles à Gram négatif et cocci à Gram positif ; antibiothérapie urgente.",
    SFH, saisie=unique("+Image radiologique discrète", "Expectoration purulente abondante", "Épanchement pleural massif", "Foyer systématisé net")))
C(Carte("agra-b3-eth1", "296-01", "seuils", "Neutropénie ethnique", "unique", 3,
    "Seuil de neutropénie chez les sujets d’origine africaine ?",
    ["< 1,2 G/L"],
    ["Neutrophiles", "Ethnie"],
    "Seuil",
    "Neutrophiles normaux chez l’adulte ≥ 1,5 G/L ; neutropénie < 1,5 G/L (< 1,2 G/L chez les sujets d’origine africaine : neutropénie ethnique bénigne) ; agranulocytose < 0,5 G/L avec risque infectieux majeur ; mécanisme immuno-allergique ou toxique dose-dépendant.",
    SFH, saisie=unique("+< 1,2 G/L", "< 0,5 G/L", "< 2,5 G/L", "< 0,1 G/L")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("agra-c3-med1", "296-05", "medicaments", "Agranulocytose : médicaments", "multiple", 2,
    "Médicaments classiquement responsables d’agranulocytose ?",
    ["Antithyroïdiens de synthèse", "Cotrimoxazole", "Clozapine"],
    ["Neutrophiles", "Iatrogénie"],
    "Médicaments",
    "Agranulocytose médicamenteuse : neutropénie isolée < 0,5 G/L, hémoglobine et plaquettes normales (une atteinte des autres lignées doit faire évoquer une hémopathie) ; médicaments : antithyroïdiens de synthèse, métamizole, clozapine, cotrimoxazole, bêtalactamines, sulfasalazine ; fièvre = urgence : arrêt du médicament, hémocultures, antibiothérapie large IV.",
    ANSM, saisie=multiple("+Antithyroïdiens de synthèse", "+Cotrimoxazole", "+Clozapine", "Paracétamol", "Amoxicilline")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("agra-f3-med1", "296-07", "medicaments", "Agranulocytose : médicaments", "match", 2,
    "Médicament et contexte d’agranulocytose : appariez.",
    ["Appariement"],
    ["Sang", "Médicament"],
    "Médicaments",
    "Agranulocytose médicamenteuse (PNN < 0,5 G/L) : enquête sur tous les médicaments (y compris automédication) des dernières semaines ; médicaments classiques : antithyroïdiens de synthèse, métamizole, clozapine (surveillance hebdomadaire de l’hémogramme), sulfamides (cotrimoxazole), bêta-lactamines à forte dose, déferiprone ; toxiques : cocaïne coupée au lévamisole ; ne jamais réintroduire.",
    ANSM, saisie=appariement(("Hyperthyroïdie traitée", "Carbimazole"), ("Schizophrénie résistante", "Clozapine"), ("Antalgique hors AMM en France", "Métamizole"), ("Usage de cocaïne", "Lévamisole"))))
C(Carte("agra-f3-pec1", "296-08", "prises-en-charge", "Agranulocytose : mesures", "multiple", 2,
    "Agranulocytose non fébrile : mesures ?",
    ["Arrêt du médicament", "Surveillance de la température", "Hémogramme jusqu’à correction"],
    ["Sang", "Infection"],
    "Mesures",
    "Agranulocytose médicamenteuse : arrêt définitif du médicament suspect, déclaration en pharmacovigilance, contre-indication à vie ; si fièvre : urgence (hémocultures, bêta-lactamine IV large spectre dans l’heure, hospitalisation) ; sans fièvre : surveillance de la température, éducation (consulter au moindre signe infectieux), hygiène, hémogramme jusqu’à correction (1 à 3 semaines), G-CSF discuté.",
    IDSA, saisie=multiple("+Arrêt du médicament", "+Surveillance de la température", "+Hémogramme jusqu’à correction", "Corticothérapie prophylactique", "Réintroduction du médicament à demi-dose")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("agra-g3-cause1", "296-01", "etiologies", "Agranulocytose : médicaments", "multiple", 2,
    "Médicaments fréquemment responsables d’agranulocytose ?",
    ["Antithyroïdiens de synthèse", "Clozapine", "Métamizole"],
    ["Neutrophiles", "Iatrogénie"],
    "Médicaments",
    "Agranulocytose médicamenteuse (PNN < 0,5 G/L) : métamizole, antithyroïdiens de synthèse, clozapine, sulfamides (cotrimoxazole), bêtalactamines à forte dose, carbamazépine, déferiprone ; immuno-allergique (brutale) ou toxique (dose-dépendante) ; arrêt définitif du médicament et déclaration.",
    ANSM, saisie=multiple("+Antithyroïdiens de synthèse", "+Clozapine", "+Métamizole", "Paracétamol", "Amlodipine")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("agra-h3-hem1", "296-05", "biologie", "Agranulocytose : hémogramme", "truefalse", 2,
    "Agranulocytose médicamenteuse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sang", "Médicament"],
    "Agranulocytose",
    "L’agranulocytose médicamenteuse donne une neutropénie isolée (< 0,5 G/L) ; une atteinte des autres lignées doit faire évoquer une hémopathie (myélodysplasie) : myélogramme ; médicaments : métamizole, antithyroïdiens ; fièvre = urgence : hospitalisation, antibiothérapie probabiliste large IV sans délai.",
    SFH, saisie=vrai_faux("V Neutropénie isolée | Pancytopénie habituelle", "V Métamizole : cause classique | Paracétamol : cause classique", "F Autres lignées atteintes : évolution habituelle | Autres lignées atteintes : évoquer une hémopathie")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("agra-l3-def1", "296-01", "seuils", "Neutropénie ethnique bénigne", "single", 2,
    "Sujet d’origine africaine : seuil de neutropénie habituellement retenu ?",
    ["< 1,2 G/L"],
    ["Neutrophiles", "Médicament"],
    "Seuil",
    "Agranulocytose : polynucléaires neutrophiles < 0,5 G/L, avec risque infectieux majeur (neutrophiles normaux chez l’adulte ≥ 1,5 G/L ; < 1,2 G/L chez les sujets d’origine africaine : neutropénie ethnique bénigne) ; mécanisme médicamenteux immuno-allergique (brutal) ou toxique dose-dépendant ; médicaments en cause : antithyroïdiens, métamizole, clozapine, bêtalactamines à forte dose, cotrimoxazole.",
    SFH, saisie=unique("+< 1,2 G/L", "< 1,5 G/L", "< 0,5 G/L", "< 2,5 G/L")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("agra-m3-pec1", "296-08", "prises-en-charge", "Agranulocytose : prise en charge", "truefalse", 2,
    "Prise en charge d’une agranulocytose médicamenteuse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Neutrophiles", "Infection"],
    "Prise en charge",
    "Agranulocytose fébrile = urgence vitale : hospitalisation, isolement protecteur, hémocultures puis bêta-lactamine IV large spectre dans l’heure (céphalosporine anti-pyocyanique ou pipéracilline-tazobactam) ; arrêt du médicament suspect, puis déclarer au centre régional de pharmacovigilance ; remettre au patient une carte de contre-indication définitive ; récupération en 1 à 3 semaines ; G-CSF discuté ; consulter au moindre signe infectieux.",
    SFH, saisie=vrai_faux("V Antibiotique IV dans l’heure | Antibiotique après résultat des hémocultures", "V Déclaration à la pharmacovigilance | Déclaration facultative", "F Réintroduction prudente du médicament | Contre-indication définitive")))
C(Carte("agra-m3-enq1", "296-07", "etiologies", "Agranulocytose : enquête", "truefalse", 2,
    "Enquête étiologique d’une agranulocytose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Neutrophiles", "Médicament"],
    "Enquête",
    "Recenser tous les médicaments des semaines précédentes, l’interrogatoire inclut automédication et phytothérapie ; tout médicament peut être en cause, la liste n’est jamais exhaustive ; on ne réintroduit jamais le médicament suspect pour tester l’imputabilité ; éliminer les autres causes (hémopathie, leucémie à grands lymphocytes granuleux, carence, infection virale, auto-immunité) ; surveillance de la NFS sous antithyroïdiens : avant puis chaque mois tant que le traitement dure.",
    SFH, saisie=vrai_faux("V Automédication à rechercher | Automédication sans intérêt", "V Pas de réintroduction pour tester | Réintroduction pour confirmer", "F Liste fermée de médicaments en cause | Tout médicament peut être en cause")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("agra-o3-def1", "296-01", "seuils", "Neutropénie : seuils", "match", 2,
    "Associer chaque taux de neutrophiles à sa signification",
    ["Appariement"],
    ["Neutrophiles", "Seuils"],
    "Définition",
    "Neutrophiles normaux chez l’adulte > 1,5 G/L ; neutropénie < 1,5 G/L ; agranulocytose < 0,5 G/L avec risque infectieux majeur ; neutropénie ethnique bénigne (sujets d’origine africaine) entre 1 et 1,5 G/L sans risque ; mécanisme médicamenteux immuno-allergique (métamizole, antithyroïdiens, bêtalactamines à forte dose) ou toxique dose-dépendant (chimiothérapie).",
    SFH, saisie=appariement(("0,3 G/L", "Agranulocytose"), ("1,2 G/L", "Neutropénie"), ("2,5 G/L", "Normal"), ("1,3 G/L chez un sujet d’origine africaine", "Neutropénie ethnique possible"))))
C(Carte("agra-o3-pec1", "296-08", "prises-en-charge", "Agranulocytose médicamenteuse : prise en charge", "order", 2,
    "Agranulocytose fébrile médicamenteuse : remettre les mesures dans l’ordre",
    ["Ordre"],
    ["Neutrophiles", "Urgence"],
    "Prise en charge",
    "Agranulocytose fébrile = urgence vitale : arrêt du médicament suspect, hémocultures, bêta-lactamine IV large spectre dans l’heure (céphalosporine anti-pyocyanique), isolement protecteur, surveillance de la température ; puis déclarer au centre régional de pharmacovigilance ; contre-indication définitive du médicament ; récupération en 1 à 3 semaines ; éducation : consulter au moindre signe infectieux.",
    SFH, saisie=ordre("Arrêt du médicament suspect", "Hémocultures", "Antibiothérapie IV dans l’heure", "Déclaration de pharmacovigilance")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("agra-q3-mec1", "296-01", "mecanismes", "Agranulocytose : mécanismes", "truefalse", 2,
    "Agranulocytose médicamenteuse : mécanismes, molécules et reprise, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Neutrophiles", "Iatrogénie"],
    "Mécanismes",
    "Agranulocytose : polynucléaires neutrophiles < 0,5 G/L (normaux chez l’adulte 1,5-7 G/L), risque infectieux majeur ; mécanisme immuno-allergique (brutal, quelle que soit la dose : métamizole, antithyroïdiens) ou toxique dose-dépendant (bêtalactamines à forte dose, chimiothérapie) ; arrêt définitif du médicament et déclaration en pharmacovigilance.",
    ANSM, saisie=vrai_faux("V Immuno-allergique ou toxique dose-dépendant | Toujours génétique", "V Bêtalactamines à forte dose possibles | Bêtalactamines jamais en cause", "V Arrêt définitif du médicament | Reprise du médicament après guérison")))
C(Carte("agra-q3-rec1", "296-08", "maladies", "Agranulocytose : récupération", "unique", 2,
    "Agranulocytose médicamenteuse : délai habituel de récupération après l’arrêt ?",
    ["1 à 3 semaines"],
    ["Neutrophiles", "Évolution"],
    "Évolution",
    "Agranulocytose médicamenteuse : arrêt immédiat et définitif du médicament ; agranulocytose fébrile = urgence vitale : hospitalisation, hémocultures, antibiothérapie probabiliste IV à large spectre (céphalosporine anti-pyocyanique, pipéracilline-tazobactam) ; récupération en 1 à 3 semaines ; puis déclarer au centre régional de pharmacovigilance et contre-indiquer définitivement la molécule.",
    SFH, saisie=unique("+1 à 3 semaines", "24 à 48 heures", "3 à 6 mois", "Plus d’un an")))

# --- couverture 2026-12 (vague 50) ---

# --- couverture 2026-12 (vague 51) ---
C(Carte("agra-s3-rei1", "296-08", "medicaments", "Agranulocytose : réintroduction", "unique", 2,
    "Agranulocytose médicamenteuse : réintroduction du médicament responsable ?",
    ["Contre-indiquée définitivement"],
    ["Neutrophiles", "Iatrogénie"],
    "Réintroduction",
    "Agranulocytose médicamenteuse : arrêt immédiat du médicament, agranulocytose fébrile = urgence vitale (hospitalisation, isolement, céphalosporine anti-pyocyanique), puis déclarer au centre régional de pharmacovigilance ; réintroduction contre-indiquée définitivement ; éducation : consulter au moindre signe infectieux.",
    ANSM, saisie=unique("+Contre-indiquée définitivement", "Possible à demi-dose sous surveillance", "Possible après 1 mois", "Obligatoire")))
C(Carte("agra-s3-iso1", "296-11", "seuils", "Agranulocytose : isolement protecteur", "unique", 2,
    "Agranulocytose : seuil de neutrophiles justifiant un isolement protecteur ?",
    ["< 0,1 G/L"],
    ["Neutrophiles", "Isolement"],
    "Seuil",
    "Agranulocytose aiguë médicamenteuse : arrêt du médicament ainsi que les molécules de structure proche, hémogramme rapproché jusqu’à remontée, isolement protecteur si neutrophiles < 0,1 G/L, G-CSF selon les cas ; après une agranulocytose aux antithyroïdiens, traitement radical de l’hyperthyroïdie.",
    SFH, saisie=unique("+< 0,1 G/L", "< 1,5 G/L", "< 1 G/L", "< 3 G/L")))
C(Carte("agra-s3-ger1", "296-04", "etiologies", "Agranulocytose : bactéries en cause", "multiple", 2,
    "Agranulocytose fébrile : bactéries le plus souvent en cause ?",
    ["Bacilles à Gram négatif", "Cocci à Gram positif"],
    ["Neutrophiles", "Infection"],
    "Bactéries",
    "Infection chez l’agranulocytaire : la réaction inflammatoire locale est faible (foyer pulmonaire peu visible, pas de pus), fièvre souvent isolée ; germes principaux : bacilles à Gram négatif (entérobactéries, Pseudomonas) et cocci à Gram positif (staphylocoques, streptocoques) ; antibiothérapie probabiliste urgente.",
    SFH, saisie=multiple("+Bacilles à Gram négatif", "+Cocci à Gram positif", "Mycobactéries atypiques", "Bactéries intracellulaires")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-296-01", "296-03", "prises-en-charge", "Agranulocytose", "unique", 5,
    "Clozapine : à quel rythme contrôler la NFS au début ?",
    ["Chaque semaine"],
    ["18 premières semaines", "Carnet dédié"],
    "Prise en charge",
    "Hebdomadaire 18 semaines, mensuelle jusqu’à 1 an, puis espacée si aucune neutropénie (ANSM 2025).",
    ("ANSM · Métamizole et risque d’agranulocytose ; antithyroïdiens de synthèse, rappel des règles de surveillance", "https://ansm.sante.fr"), saisie=unique("+Chaque semaine", "Chaque trimestre", "Chaque semestre", "Uniquement si fièvre")))
C(Carte("v70-296-02", "296-03", "medicaments", "Agranulocytose", "unique", 4,
    "Agranulocytose fébrile sous carbimazole : quelle décision sur le traitement ?",
    ["Arrêt définitif"],
    ["Contre-indiqué à vie", "Pharmacovigilance"],
    "Repère",
    "Arrêt immédiat et définitif, antibiotiques, déclaration.",
    ("ANSM · Métamizole et risque d’agranulocytose ; antithyroïdiens de synthèse, rappel des règles de surveillance", "https://ansm.sante.fr"), saisie=unique("+Arrêt définitif", "Dose divisée par deux", "Reprise à J3", "Poursuite sous antibiotique")))
C(Carte("v70-296-03", "296-04", "signes", "Agranulocytose", "unique", 4,
    "Agranulocytose : quelles lésions de la bouche ?",
    ["Ulcérations nécrotiques"],
    ["Sans pus", "Douleur à la déglutition"],
    "Sémiologie",
    "Angine et ulcérations nécrotiques, sans pus faute de neutrophiles.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Ulcérations nécrotiques", "Vésicules groupées", "Plaques blanches détachables", "Taches pigmentées")))
C(Carte("v70-296-04", "296-04", "signes", "Agranulocytose", "unique", 5,
    "Abcès chez un patient sans neutrophiles : que manque-t-il ?",
    ["Pus"],
    ["Inflammation pauvre", "Collection absente"],
    "Sémiologie",
    "Le pus est fait de neutrophiles altérés : absent en agranulocytose.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Pus", "Douleur", "Fièvre", "Germes")))
C(Carte("v70-296-05", "296-06", "biologie", "Agranulocytose", "unique", 5,
    "Myélogramme d’agranulocytose : quelle maladie faut-il éliminer ?",
    ["Leucémie aiguë"],
    ["Promyélocytes", "Blastes"],
    "Biologie",
    "Un blocage promyélocytaire peut mimer une leucémie aiguë promyélocytaire.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Leucémie aiguë", "Thalassémie mineure", "Maladie de Willebrand", "Gammapathie bénigne")))
C(Carte("v70-296-06", "296-06", "biologie", "Agranulocytose", "unique", 5,
    "Où réaliser un myélogramme si les plaquettes sont basses ?",
    ["Sternum ou crête iliaque"],
    ["Compression manuelle", "Pas de contre-indication"],
    "Biologie",
    "La thrombopénie ne contre-indique pas le myélogramme, contrairement à la biopsie.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Sternum ou crête iliaque", "Vertèbre lombaire", "Tibia de l’adulte", "Crâne")))
C(Carte("v70-296-07", "296-06", "biologie", "Agranulocytose", "unique", 5,
    "Myélogramme : quel aspect annonce une remontée proche des neutrophiles ?",
    ["Promyélocytes en grand nombre"],
    ["Blocage de maturation", "Quelques jours"],
    "Biologie",
    "La reprise granuleuse commence par un afflux de promyélocytes.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Promyélocytes en grand nombre", "Moelle désertique", "Blastes à 40 %", "Fibrose diffuse")))
C(Carte("v70-296-08", "296-11", "medicaments", "Agranulocytose", "unique", 4,
    "Agranulocytose fébrile : quelle famille d’antibiotique en première ligne ?",
    ["Bêtalactamine antipyocyanique"],
    ["Pipéracilline-tazobactam", "IV sans délai"],
    "Antibiothérapie",
    "Pipéracilline-tazobactam ou céfépime, dans l’heure.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Bêtalactamine antipyocyanique", "Macrolide oral", "Cycline", "Cotrimoxazole")))
C(Carte("v70-296-09", "296-11", "prises-en-charge", "Agranulocytose", "unique", 4,
    "Agranulocytose médicamenteuse : à qui déclarer l’accident ?",
    ["Centre de pharmacovigilance"],
    ["CRPV", "Obligation du médecin"],
    "Acteur",
    "Tout effet indésirable grave est déclaré au CRPV.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Centre de pharmacovigilance", "Agence de l’eau", "Mutuelle", "Procureur")))
C(Carte("v70-296-10", "296-11", "prises-en-charge", "Agranulocytose", "unique", 5,
    "Agranulocytose médicamenteuse : durée habituelle avant la remontée ?",
    ["7 à 14 jours"],
    ["Après l’arrêt", "G-CSF"],
    "Délai",
    "La récupération suit l’arrêt du médicament en une à deux semaines.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+7 à 14 jours", "1 à 2 heures", "3 à 6 mois", "2 à 3 mois")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-296-11", "296-03", "sante-publique", "Agranulocytose", "unique", 5,
    "Agranulocytose médicamenteuse : après combien de temps d’exposition le plus souvent ?",
    ["Moins de 3 mois"],
    ["Surveillance hebdomadaire", "Antithyroïdiens"],
    "Délai",
    "Délai court de 1 à 2 semaines pour un mécanisme immuno-allergique.",
    ("ANSM · Métamizole et risque d’agranulocytose ; antithyroïdiens de synthèse, rappel des règles de surveillance", "https://ansm.sante.fr"), saisie=unique("+Moins de 3 mois", "5 minutes", "Le premier jour", "10 ans")))
C(Carte("v70-296-12", "296-06", "mecanismes", "Agranulocytose", "unique", 6,
    "Agranulocytose : quel stade cellulaire réapparaît en premier dans la moelle ?",
    ["Promyélocyte"],
    ["Aspect de blocage", "Régénération"],
    "Mécanisme",
    "Il ne faut pas confondre avec une leucémie aiguë promyélocytaire.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Promyélocyte", "Polynucléaire", "Érythroblaste", "Plasmocyte")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-296-13", "296-03", "medicaments", "Agranulocytose", "unique", 7,
    "Quel antibiotique antifolique expose à l’agranulocytose ?",
    ["Cotrimoxazole"],
    ["Sulfamide", "Toxidermies aussi"],
    "Antibiothérapie",
    "Hémogramme en cas de traitement prolongé.",
    ("ANSM · Métamizole et risque d’agranulocytose ; antithyroïdiens de synthèse, rappel des règles de surveillance", "https://ansm.sante.fr"), saisie=unique("+Cotrimoxazole", "Amoxicilline", "Doxycycline", "Pivmécillinam")))
C(Carte("v70-296-14", "296-04", "germes", "Agranulocytose", "unique", 7,
    "Neutropénie profonde prolongée, nodule pulmonaire avec halo : quel germe ?",
    ["Aspergillus"],
    ["Galactomannane", "Plus de 7 jours"],
    "Microbiologie",
    "Traitement par voriconazole ou isavuconazole.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Aspergillus", "Mycoplasme", "Pneumocystis", "Histoplasma")))
C(Carte("v70-296-15", "296-06", "imagerie", "Myélogramme", "unique", 6,
    "Ponction sternale : quel antécédent chirurgical la contre-indique ?",
    ["Sternotomie"],
    ["Cicatrice médiane", "Choisir la crête iliaque"],
    "Risque",
    "Irradiation du sternum : même refus.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Sternotomie", "Pacemaker", "Thyroïdectomie", "Grossesse")))
C(Carte("v70-296-16", "296-09", "medicaments", "Neutropénie de chimiothérapie", "unique", 7,
    "Après la chimiothérapie, à quel jour tombent les neutrophiles au plus bas ?",
    ["J7 à J14"],
    ["Nadir", "Récupération spontanée"],
    "Traitement",
    "Retour habituel vers J21.",
    ("IDSA · Clinical practice guideline for the use of antimicrobial agents in neutropenic patients with cancer, Clin Infect Dis 2011", "https://doi.org/10.1093/cid/cir073"), saisie=unique("+J7 à J14", "J1", "J30 à J40", "Le 2e mois")))
C(Carte("v70-296-17", "296-09", "scores", "Neutropénie de chimiothérapie", "unique", 7,
    "Fièvre et neutropénie courte : quel score évalue le bas risque ?",
    ["MASCC"],
    ["≥ 21 points", "Traitement ambulatoire possible"],
    "Évaluation",
    "Antibiothérapie orale par amoxicilline-acide clavulanique et ciprofloxacine.",
    ("IDSA · Clinical practice guideline for the use of antimicrobial agents in neutropenic patients with cancer, Clin Infect Dis 2011", "https://doi.org/10.1093/cid/cir073"), saisie=unique("+MASCC", "SOFA", "Genève", "CURB-65")))
C(Carte("v70-296-18", "296-09", "prises-en-charge", "Neutropénie de chimiothérapie", "unique", 7,
    "Neutropénie attendue de plus de 7 jours : quel isolement ?",
    ["Protecteur"],
    ["Chambre à pression positive", "Alimentation contrôlée"],
    "Prise en charge",
    "Port du masque et hygiène des mains des visiteurs.",
    ("IDSA · Clinical practice guideline for the use of antimicrobial agents in neutropenic patients with cancer, Clin Infect Dis 2011", "https://doi.org/10.1093/cid/cir073"), saisie=unique("+Protecteur", "Gouttelettes", "Contact", "Aucun")))
C(Carte("v70-296-19", "296-11", "medicaments", "Agranulocytose", "unique", 7,
    "Neutropénie fébrile en choc : quel aminoside associer d’emblée ?",
    ["Amikacine"],
    ["Dose unique journalière", "Bêtalactamine large déjà en place"],
    "Traitement",
    "Une à trois doses, sans relais.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Amikacine", "Néomycine", "Érythromycine", "Acide fusidique")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-296-20", "296-04", "complications", "Agranulocytose", "unique", 8,
    "Aplasie fébrile, douleur iliaque droite : quelle complication ?",
    ["Entérocolite neutropénique"],
    ["Cæcum épaissi au scanner", "Risque de perforation"],
    "Complication",
    "Traitement médical d’abord : jeûne, antibiotiques anti-anaérobies.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Entérocolite neutropénique", "Appendicite simple", "Crohn", "Colique néphrétique")))
C(Carte("v70-296-21", "296-05", "biologie", "Agranulocytose", "unique", 8,
    "Sortie d’aplasie : quelle cellule remonte en premier ?",
    ["Monocyte"],
    ["Un à quelques jours d’avance", "Bon signe"],
    "Biologie",
    "Les neutrophiles suivent.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Monocyte", "Neutrophile", "Éosinophile", "Plaquette")))
C(Carte("v70-296-22", "296-05", "biologie", "Agranulocytose", "unique", 8,
    "Agranulocytose médicamenteuse : quel aspect de la moelle au début de la reprise ?",
    ["Blocage au promyélocyte"],
    ["Faux aspect de leucémie", "Contrôle rapide"],
    "Biologie",
    "Pas de corps d’Auer ni de CIVD.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Blocage au promyélocyte", "Envahissement par des blastes", "Fibrose", "Désert complet")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-296-23", "296-11", "signes", "Agranulocytose", "unique", 7,
    "Agranulocytose : quelle lésion ouvre souvent le tableau ?",
    ["Ulcération buccale"],
    ["Gorge douloureuse", "Pas de pus"],
    "Sémiologie",
    "L’absence de pus s’explique par l’absence de neutrophiles.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Ulcération buccale", "Érythème noueux", "Xanthome", "Leucoplasie")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-296-24", "296-04", "signes", "Agranulocytose", "unique", 7,
    "Fièvre et neutropénie profonde : quelle porte d’entrée inspecter sans la toucher ?",
    ["Région anale"],
    ["Toucher rectal évité", "Fissures, abcès"],
    "Sémiologie",
    "Bouche, cathéter, peau également.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Région anale", "Narines", "Cuir chevelu", "Conduit auditif")))
C(Carte("v70-296-25", "296-06", "imagerie", "Agranulocytose", "unique", 7,
    "Myélogramme : quelle précaution si les plaquettes sont à 15 G/L ?",
    ["Compression prolongée"],
    ["Geste possible au sternum", "Biopsie plus à risque"],
    "Imagerie",
    "Pas de seuil contre-indiquant le myélogramme.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Compression prolongée", "Transfusion obligatoire", "Contre-indication absolue", "Sédation")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-296-26", "296-02", "mecanismes", "Agranulocytose", "unique", 7,
    "Agranulocytose allergique : combien de temps après la première prise ?",
    ["7 à 14 jours environ"],
    ["Heures si réexposition", "Myélogramme : arrêt de maturation"],
    "Délai",
    "Antithyroïdiens : 3 premiers mois.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+7 à 14 jours environ", "1 heure", "5 ans", "6 mois")))
C(Carte("v71-296-01", "296-04", "signes", "Infection sans pus", "unique", 5,
    "Pourquoi un abcès ne se forme-t-il pas chez un patient sans neutrophiles ?",
    ["Absence de pus"],
    ["Rougeur discrète", "Imagerie pauvre"],
    "Raison",
    "Les foyers peuvent apparaître au moment où les globules remontent.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Absence de pus", "Absence de fièvre", "Peau trop épaisse", "Germe inoffensif")))
C(Carte("v71-296-02", "296-04", "imagerie", "Halo du scanner", "unique", 6,
    "Quel champignon donne un nodule entouré d’un halo chez l’aplasique ?",
    ["Aspergillus"],
    ["Galactomannane", "Voriconazole"],
    "Champignon",
    "Le halo est du sang autour du nodule ; le croissant gazeux vient à la guérison.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Aspergillus", "Candida", "Pneumocystis", "Cryptococcus")))
C(Carte("v71-296-03", "296-04", "signes", "Zone à regarder", "unique", 5,
    "Quelle région inspecte-t-on sans y mettre le doigt chez l’aplasique fébrile ?",
    ["Anus"],
    ["Fissure, cellulite", "Toucher contre-indiqué"],
    "Région",
    "Une fissure anale suffit à provoquer une bactériémie.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Anus", "Oreille", "Ombilic", "Bouche")))
C(Carte("v71-296-04", "296-04", "signes", "Bouche de l’agranulocytose", "unique", 4,
    "Quelle lésion de la gorge signe une agranulocytose médicamenteuse ?",
    ["Ulcération nécrotique"],
    ["Angine très douloureuse", "NFS en urgence"],
    "Lésion",
    "Carbimazole, clozapine et métamizole : NFS devant toute angine.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Ulcération nécrotique", "Vésicule", "Enduit blanc", "Pétéchie")))
C(Carte("v71-296-05", "296-04", "complications", "Cæcum et aplasie", "unique", 7,
    "Quel autre nom porte la typhlite du patient aplasique ?",
    ["Entérocolite neutropénique"],
    ["Cæcum épaissi au scanner", "Risque de perforation"],
    "Nom",
    "La coloscopie est contre-indiquée, le repos digestif de règle.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Entérocolite neutropénique", "Colite ischémique", "Maladie de Crohn", "Colite microscopique")))
C(Carte("v71-296-06", "296-03", "medicaments", "Un antalgique retiré en France", "unique", 5,
    "Noramidopyrine rapportée d’Espagne, puis angine nécrosante : quel est l’autre nom ?",
    ["Métamizole"],
    ["Neutrophiles à zéro", "Vendu à l’étranger"],
    "Molécule",
    "Il n’est plus commercialisé en France.",
    ("ANSM · Métamizole et risque d’agranulocytose ; antithyroïdiens de synthèse, rappel des règles de surveillance", "https://ansm.sante.fr"), saisie=unique("+Métamizole", "Mefénamate", "Nefopam", "Kétoprofène")))
C(Carte("v71-296-07", "296-03", "signes", "Comment on la découvre", "unique", 3,
    "Neutrophiles effondrés par un médicament : quel tableau amène le malade ?",
    ["Fièvre ou infection sous traitement"],
    ["Angine nécrosante", "Frissons"],
    "Tableau",
    "L’état général s’altère brutalement.",
    ("ANSM · Métamizole et risque d’agranulocytose ; antithyroïdiens de synthèse, rappel des règles de surveillance", "https://ansm.sante.fr"), saisie=unique("+Fièvre ou infection sous traitement", "Bleus et saignements des gencives", "Pâleur et essoufflement", "Contrôle systématique sans symptôme")))
C(Carte("v71-296-08", "296-03", "biologie", "Surveillance rapprochée", "unique", 3,
    "Antipsychotique à risque hématologique : quel rythme de NFS les 18 premières semaines ?",
    ["Chaque semaine"],
    ["Carnet de suivi", "Puis tous les mois"],
    "Rythme",
    "Elle devient ensuite mensuelle.",
    ("ANSM · Métamizole et risque d’agranulocytose ; antithyroïdiens de synthèse, rappel des règles de surveillance", "https://ansm.sante.fr"), saisie=unique("+Chaque semaine", "Tous les jours", "Tous les trois mois", "Une fois par an")))
C(Carte("v71-296-09", "296-03", "prises-en-charge", "Jamais plus ce comprimé", "unique", 3,
    "Neutrophiles à 100/mm³ sous antithyroïdien : que devient l’ordonnance ?",
    ["Arrêt définitif"],
    ["Contre-indication à vie", "Iode 131 ou chirurgie"],
    "Décision",
    "Un autre antithyroïdien de synthèse est aussi exclu.",
    ("ANSM · Métamizole et risque d’agranulocytose ; antithyroïdiens de synthèse, rappel des règles de surveillance", "https://ansm.sante.fr"), saisie=unique("+Arrêt définitif", "Demi-dose pendant quinze jours", "Reprise après guérison de l’angine", "Relais par propylthiouracile")))
C(Carte("v71-296-10", "296-03", "seuils", "La période à risque", "unique", 4,
    "Agranulocytose et médicament : quelle fenêtre d’exposition est la plus dangereuse ?",
    ["Moins de 3 mois"],
    ["Réintroduction plus rapide", "Mécanisme immunoallergique"],
    "Fenêtre",
    "La surveillance est donc renforcée au début.",
    ("ANSM · Métamizole et risque d’agranulocytose ; antithyroïdiens de synthèse, rappel des règles de surveillance", "https://ansm.sante.fr"), saisie=unique("+Moins de 3 mois", "Entre 1 et 2 ans", "Après 5 ans", "Lors du premier comprimé seulement")))
C(Carte("v71-296-11", "296-03", "medicaments", "Un comprimé contre la cystite", "unique", 4,
    "Triméthoprime associé à un sulfamide : quel antibiotique menace les neutrophiles ?",
    ["Cotrimoxazole"],
    ["Folates", "Toxidermie"],
    "Antibiotique",
    "Il bloque aussi la synthèse des folates.",
    ("ANSM · Métamizole et risque d’agranulocytose ; antithyroïdiens de synthèse, rappel des règles de surveillance", "https://ansm.sante.fr"), saisie=unique("+Cotrimoxazole", "Fosfomycine-trométamol", "Nitrofurantoïne", "Pivmécillinam")))
C(Carte("v71-296-12", "296-03", "biologie", "Gorge douloureuse sous traitement", "unique", 1,
    "Angine ulcérée chez une basedowienne traitée : quelle prise de sang immédiate ?",
    ["Hémogramme en urgence"],
    ["Neutrophiles", "Arrêt du médicament"],
    "Examen",
    "Moins de 500 neutrophiles impose l’hospitalisation.",
    ("ANSM · Métamizole et risque d’agranulocytose ; antithyroïdiens de synthèse, rappel des règles de surveillance", "https://ansm.sante.fr"), saisie=unique("+Hémogramme en urgence", "TSH et T4 libre", "Test de diagnostic rapide", "Sérologie de la mononucléose")))
C(Carte("v71-296-13", "296-05", "maladies", "Antithyroïdien et gorge ulcérée", "unique", 1,
    "Antithyroïdien et angine ulcéreuse fébrile : quel diagnostic ?",
    ["Agranulocytose médicamenteuse"],
    ["Arrêt immédiat", "Hospitalisation"],
    "Diagnostic",
    "Le médicament est arrêté et contre-indiqué à vie.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Agranulocytose médicamenteuse", "Mononucléose infectieuse", "Leucémie chronique", "Diphtérie")))
C(Carte("v71-296-14", "296-05", "biologie", "Une seule lignée s’effondre", "unique", 2,
    "Agranulocytose immunoallergique : comment sont hémoglobine et plaquettes ?",
    ["Normales"],
    ["Atteinte isolée des granuleux", "Myélogramme utile"],
    "Valeurs",
    "Une atteinte associée oriente vers la moelle.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Normales", "Effondrées", "Très augmentées", "Abaissées de moitié")))
C(Carte("v71-296-15", "296-05", "biologie", "Le premier signe de reprise", "unique", 3,
    "Fin d’aplasie : quelle cellule annonce la remontée des neutrophiles ?",
    ["Monocyte"],
    ["Sur la formule sanguine", "Un à deux jours d’avance"],
    "Cellule",
    "Elle précède les neutrophiles de un à deux jours.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Monocyte", "Érythroblaste", "Mégacaryocyte", "Plasmocyte")))
C(Carte("v71-296-16", "296-05", "biologie", "Moelle arrêtée net", "unique", 3,
    "Myélogramme d’une agranulocytose qui repart : quel aspect ?",
    ["Blocage au promyélocyte"],
    ["Faux air de leucémie", "Évolution en quelques jours"],
    "Aspect",
    "On peut le confondre avec une leucémie.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Blocage au promyélocyte", "Envahissement par des blastes", "Fibrose de la trame", "Excès de plasmocytes")))
C(Carte("v71-296-17", "296-05", "etiologies", "Trois lignées en baisse", "unique", 2,
    "Vers quoi mène une pancytopénie centrale ?",
    ["Hémopathie ou aplasie"],
    ["Myélogramme", "Avis d’hématologie"],
    "Orientation",
    "Le myélogramme est l’examen clé.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Hémopathie ou aplasie", "Agranulocytose allergique", "Infection urinaire", "Carence en iode")))
C(Carte("v71-296-18", "296-11", "medicaments", "Plus jamais cette famille", "unique", 2,
    "Agranulocytose sous carbimazole : quelle famille interdire à vie ?",
    ["Antithyroïdiens de synthèse"],
    ["PTU compris", "Iode 131 ou chirurgie"],
    "Famille",
    "Le propylthiouracile est interdit lui aussi.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Antithyroïdiens de synthèse", "Bêtabloquants", "Iodures en solution", "Corticoïdes")))
C(Carte("v71-296-19", "296-11", "prises-en-charge", "Pas dans la fesse", "unique", 1,
    "Neutrophiles à zéro : quelle voie d’administration éviter ?",
    ["Injection intramusculaire"],
    ["Risque d’abcès", "Hématome"],
    "Geste",
    "La voie rectale est évitée aussi.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Injection intramusculaire", "Comprimé avalé", "Perfusion sur voie centrale", "Aérosol")))
C(Carte("v71-296-20", "296-11", "medicaments", "Couvrir le pyocyanique", "unique", 1,
    "Neutropénie fébrile : pipéracilline-tazobactam ou céfépime, quelle famille ?",
    ["Bêtalactamine antipyocyanique"],
    ["Première heure", "Voie veineuse"],
    "Famille",
    "On n’attend pas le résultat des hémocultures.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Bêtalactamine antipyocyanique", "Macrolide de nouvelle génération", "Glycopeptide", "Fluoroquinolone")))
C(Carte("v71-296-21", "296-11", "sante-publique", "Un formulaire à remplir", "unique", 1,
    "Effet indésirable grave d’un médicament : qui prévenir ?",
    ["Centre de pharmacovigilance"],
    ["Déclaration immédiate", "Portail en ligne"],
    "Destinataire",
    "Un patient peut aussi déclarer.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Centre de pharmacovigilance", "Laboratoire de biologie", "Agence de la biomédecine", "Ordre des pharmaciens")))
C(Carte("v71-296-22", "296-11", "medicaments", "Un aminoside pour le choc", "unique", 3,
    "Quel aminoside garde la meilleure activité sur Pseudomonas ?",
    ["Amikacine"],
    ["Dose unique", "Pyocyanique"],
    "Antibiotique",
    "Il est donné en dose unique élevée.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Amikacine", "Spiramycine", "Gentamicine en collyre", "Vancomycine")))
C(Carte("v71-296-23", "296-11", "signes", "La bouche avant la fièvre", "unique", 1,
    "Angine nécrotique, aphtes creusants : quelle lésion révèle l’agranulocytose ?",
    ["Ulcération buccale"],
    ["Pas de pus", "Bain de bouche"],
    "Lésion",
    "L’absence de pus vient du manque de neutrophiles.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Ulcération buccale", "Vésicules en bouquet", "Leucoplasie", "Perlèche")))
C(Carte("v71-296-24", "296-11", "medicaments", "Relancer la moelle", "unique", 2,
    "Agranulocytose médicamenteuse : quel effet espérer du G-CSF ?",
    ["Peut raccourcir la neutropénie"],
    ["Injection quotidienne", "Bénéfice discuté"],
    "Effet",
    "Il ne remplace ni l’arrêt ni les antibiotiques.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Peut raccourcir la neutropénie", "Remplace l’antibiothérapie", "Prévient les récidives", "Neutralise le toxique")))
C(Carte("v71-296-25", "296-06", "imagerie", "Tous au même stade", "unique", 3,
    "Moelle d’un patient à 0 neutrophile, bloquée aux promyélocytes : quel mécanisme décrit-on ?",
    ["Blocage de maturation granuleuse"],
    ["Autres lignées normales", "Médicament à arrêter"],
    "Aspect",
    "Les autres lignées sont normales.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Blocage de maturation granuleuse", "Envahissement par des blastes", "Fibrose diffuse", "Moelle déserte des trois lignées")))
C(Carte("v71-296-26", "296-06", "maladies", "Et si c’étaient des blastes ?", "unique", 1,
    "Neutrophiles à zéro et fièvre : quel diagnostic grave le myélogramme écarte-t-il ?",
    ["Leucémie aiguë"],
    ["Promyélocytes : piège", "Corps d’Auer"],
    "Diagnostic",
    "La forme à promyélocytes peut tromper.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Leucémie aiguë", "Mononucléose", "Anémie ferriprive", "Maladie de Gilbert")))
C(Carte("v71-296-27", "296-06", "prises-en-charge", "Un os que l’on peut comprimer", "unique", 1,
    "Ponction de moelle à 20 G/L de plaquettes : quel site choisir ?",
    ["Sternum ou crête iliaque"],
    ["Os superficiels", "Geste possible au lit"],
    "Site",
    "Ces os sont superficiels, donc faciles à comprimer.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Sternum ou crête iliaque", "Tibia de l’adulte", "Vertèbre lombaire", "Fémur")))
C(Carte("v71-296-28", "296-06", "prises-en-charge", "Une cicatrice au milieu", "unique", 2,
    "Myélogramme chez un ponté coronarien : qu’est-ce qui fait préférer le bassin ?",
    ["Sternotomie"],
    ["Radiothérapie locale aussi", "Crête iliaque postérieure"],
    "Antécédent",
    "Une irradiation locale pose le même problème.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Sternotomie", "Pacemaker", "Splénectomie", "Prothèse de hanche")))
C(Carte("v71-296-29", "296-06", "prises-en-charge", "Appuyer cinq minutes", "unique", 1,
    "Thrombopénie profonde et ponction iliaque : que faire juste après ?",
    ["Compression prolongée"],
    ["Appui manuel de plusieurs minutes", "Pas de transfusion obligatoire"],
    "Précaution",
    "Une transfusion préalable n’est pas nécessaire.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Compression prolongée", "Glace seule", "Transfusion systématique avant", "Suture")))
C(Carte("v71-296-30", "296-02", "seuils", "Le temps de se sensibiliser", "unique", 2,
    "Chute immunoallergique des neutrophiles : quel délai après une première exposition au médicament ?",
    ["7 à 14 jours environ"],
    ["Plus court si déjà exposé", "Chute brutale"],
    "Délai",
    "Il se réduit à quelques heures en cas de réexposition.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+7 à 14 jours environ", "1 à 2 heures", "6 à 12 mois", "3 ans")))
C(Carte("v71-296-31", "296-07", "prises-en-charge", "Avant la première boîte", "unique", 2,
    "Carbimazole prescrit pour une maladie de Basedow : quel calendrier de NFS ?",
    ["Avant, puis chaque mois"],
    ["Fièvre ou angine : arrêt et NFS", "Neutropénie"],
    "Calendrier",
    "Une fièvre ou une angine impose l’arrêt et une NFS.",
    ("ANSM · Métamizole et risque d’agranulocytose ; antithyroïdiens de synthèse, rappel des règles de surveillance", "https://ansm.sante.fr"), saisie=unique("+Avant, puis chaque mois", "Une seule fois à un an", "Chaque jour pendant dix jours", "Aucun contrôle")))
C(Carte("v71-296-32", "296-07", "medicaments", "Un neutrophile sous surveillance", "unique", 1,
    "Schizophrénie résistante, prise de sang chaque semaine au début : quel antipsychotique ?",
    ["Clozapine"],
    ["Agranulocytose redoutée", "Carnet de suivi"],
    "Médicament",
    "On redoute l’agranulocytose.",
    ("ANSM · Métamizole et risque d’agranulocytose ; antithyroïdiens de synthèse, rappel des règles de surveillance", "https://ansm.sante.fr"), saisie=unique("+Clozapine", "Rispéridone", "Aripiprazole", "Halopéridol")))
C(Carte("v71-296-33", "296-08", "seuils", "Le compte à rebours", "unique", 1,
    "Fièvre à 38,5 °C et 200 neutrophiles : quel délai maximal avant l’antibiotique ?",
    ["Dans l’heure"],
    ["Hémocultures juste avant", "Urgence infectieuse"],
    "Délai",
    "On prélève les hémocultures juste avant.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Dans l’heure", "Dans les 6 heures", "Après les cultures positives", "Dans les 24 heures")))
C(Carte("v71-296-34", "296-08", "medicaments", "Large d’emblée", "unique", 2,
    "Neutropénie profonde fébrile : quel traitement probabiliste à l’hôpital ?",
    ["β-lactamine IV à large spectre"],
    ["Active sur le Pseudomonas", "Pipéracilline-tazobactam"],
    "Traitement",
    "Elle doit être active sur le Pseudomonas.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+β-lactamine IV à large spectre", "Macrolide oral", "Doxycycline orale", "Vancomycine seule")))
C(Carte("v71-296-35", "296-08", "prises-en-charge", "Plus jamais ce comprimé", "unique", 1,
    "Agranulocytose due au néomercazole : quelle suite pour ce médicament ?",
    ["Contre-indiquée définitivement"],
    ["Carte remise au patient", "Pharmacovigilance"],
    "Conduite",
    "Une carte est remise au patient.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Contre-indiquée définitivement", "Reprise à demi-dose", "Reprise après un mois", "Reprise sous corticoïdes")))
C(Carte("v71-296-36", "296-08", "seuils", "La moelle se réveille", "unique", 2,
    "Médicament coupable arrêté : en combien de temps les neutrophiles remontent-ils ?",
    ["1 à 3 semaines"],
    ["Raccourci par le G-CSF", "Isolement protecteur"],
    "Délai",
    "Un facteur de croissance peut raccourcir ce délai.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+1 à 3 semaines", "1 à 3 heures", "1 à 3 mois", "1 à 3 ans")))
C(Carte("v71-296-37", "296-09", "seuils", "La semaine du creux", "unique", 2,
    "Fièvre sous chimiothérapie : pendant quelle période le risque infectieux culmine-t-il ?",
    ["J7 à J14"],
    ["Neutrophiles au plus bas", "Récupération vers J21"],
    "Période",
    "C’est le moment du nadir.",
    ("IDSA · Clinical practice guideline for the use of antimicrobial agents in neutropenic patients with cancer, Clin Infect Dis 2011", "https://doi.org/10.1093/cid/cir073"), saisie=unique("+J7 à J14", "J1 à J3", "J21 à J28", "J30 à J45")))
C(Carte("v71-296-38", "296-09", "scores", "Vingt et un points pour rentrer", "unique", 3,
    "Total supérieur ou égal à 21 chez un neutropénique fébrile : quel score ?",
    ["MASCC"],
    ["Traitement ambulatoire envisageable", "Âge, symptômes, tension"],
    "Score",
    "Un total d’au moins 21 définit le bas risque.",
    ("IDSA · Clinical practice guideline for the use of antimicrobial agents in neutropenic patients with cancer, Clin Infect Dis 2011", "https://doi.org/10.1093/cid/cir073"), saisie=unique("+MASCC", "CURB-65", "qSOFA", "Child-Pugh")))
C(Carte("v71-296-39", "296-09", "prises-en-charge", "Visiteurs masqués, fleurs interdites", "unique", 1,
    "Chambre seule, air filtré, visiteurs masqués : quel type d’isolement ?",
    ["Protecteur"],
    ["Aplasie prolongée", "Lutte contre les spores d’Aspergillus"],
    "Isolement",
    "Il protège le patient de son entourage.",
    ("IDSA · Clinical practice guideline for the use of antimicrobial agents in neutropenic patients with cancer, Clin Infect Dis 2011", "https://doi.org/10.1093/cid/cir073"), saisie=unique("+Protecteur", "Contact", "Septique", "Gouttelettes")))
C(Carte("v71-296-40", "296-04", "signes", "La gorge sans pus", "unique", 1,
    "Agranulocytose : quel signe infectieux dans la gorge ?",
    ["Une angine ulcéro-nécrotique"],
    ["Pas de pus", "Clozapine"],
    "Signe",
    "Toute angine sous médicament à risque impose une NFS.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Une angine ulcéro-nécrotique", "Une angine vésiculeuse", "Un purpura du voile", "Une amygdale unique")))
C(Carte("v71-296-41", "296-04", "complications", "Tout va très vite", "unique", 2,
    "Infection d’un patient agranulocytaire : quelle évolution redouter en quelques heures ?",
    ["Un choc septique"],
    ["Antibiotique dans l’heure", "Fièvre seule"],
    "Évolution",
    "L’absence de pus ne rassure pas.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Un choc septique", "Une guérison spontanée", "Une allergie", "Une thrombose porte")))
C(Carte("v71-296-42", "296-04", "germes", "Venus de la peau", "unique", 2,
    "Agranulocytose fébrile sur cathéter : quelles bactéries en cause ?",
    ["Des cocci à Gram positif"],
    ["Staphylocoques", "Rougeur du tunnel"],
    "Bactéries",
    "Les bacilles à Gram négatif viennent surtout du tube digestif.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 296", "https://sfh.hematologie.net"), saisie=unique("+Des cocci à Gram positif", "Des spirochètes", "Des bacilles acido-alcoolo-résistants", "Des mycoplasmes")))
