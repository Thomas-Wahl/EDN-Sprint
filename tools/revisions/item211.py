"""Item 211 · Sarcoïdose."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEP = ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr")
PNDS = ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr")
ATS = ("Crouser ED et al. Diagnosis and detection of sarcoidosis. An official ATS clinical practice guideline. Am J Respir Crit Care Med 2020;201:e26-51", "https://doi.org/10.1164/rccm.202002-0251ST")

LOT = Lot(items=[211], theme={211: "pneumo"}, icone={211: "lungs"}, etiquette={211: "Sarcoïdose"})
C = LOT.cartes.append

C(Carte("sarc-def", "211-01", "maladies", "Définition de la sarcoïdose", "single", 1,
    "Lésion histologique caractéristique de la sarcoïdose ?",
    ["Granulome épithélioïde et gigantocellulaire sans nécrose caséeuse"],
    ["Granulomatose systémique", "Cause inconnue"],
    "Définition",
    "La sarcoïdose est une granulomatose systémique de cause inconnue, caractérisée par l’infiltration des organes atteints par des granulomes épithélioïdes et gigantocellulaires sans nécrose caséeuse. L’atteinte médiastinopulmonaire est la plus fréquente (environ 90 %). La nécrose caséeuse oriente au contraire vers une tuberculose.",
    PNDS, saisie=unique("+Granulome épithélioïde sans nécrose", "Granulome avec nécrose caséeuse", "Vascularite nécrosante", "Infiltrat à éosinophiles")))
C(Carte("sarc-epid", "211-02", "sante-publique", "Épidémiologie de la sarcoïdose", "truefalse", 2,
    "Épidémiologie de la sarcoïdose : vrai ou faux ?",
    ["Adulte jeune de 25 à 45 ans, plus fréquente et plus sévère chez les Afro-Antillais"],
    ["Prévalence variable", "Femme"],
    "Épidémiologie",
    "La sarcoïdose touche surtout l’adulte jeune (25 à 45 ans, second pic après 50 ans chez la femme), avec une légère prédominance féminine. Sa prévalence varie selon l’origine : plus élevée chez les Afro-Américains et Afro-Antillais (formes plus sévères et plus chroniques) et dans les pays nordiques ; en France, environ 30 cas pour 100 000 habitants. Elle est rare chez l’enfant et après 70 ans.",
    PNDS, saisie=vrai_faux("V Elle touche surtout l’adulte de 25 à 45 ans | Elle touche surtout le sujet de plus de 70 ans", "V Elle est plus fréquente chez les sujets afro-antillais | Elle est plus rare chez les sujets afro-antillais", "F C’est une maladie surtout pédiatrique | C’est une maladie surtout de l’adulte jeune", "F Sa prévalence est identique d’une population à l’autre | Sa prévalence varie selon les populations")))
C(Carte("sarc-granulome", "211-03", "mecanismes", "Formation du granulome", "order", 3,
    "Classe les étapes de la formation du granulome sarcoïdien.",
    ["Antigène persistant, présentation aux lymphocytes CD4 Th1, cytokines (IFN-γ, TNF-α), différenciation des macrophages en cellules épithélioïdes"],
    ["Th1", "TNF-α"],
    "Physiopathologie",
    "Sur un terrain génétique prédisposé (HLA), un ou plusieurs antigènes non identifiés, persistants et peu dégradables, sont présentés par les macrophages et cellules dendritiques aux lymphocytes T CD4 ; la réponse Th1 (et Th17) produit IFN-γ, IL-2 et TNF-α, qui recrutent et activent les macrophages ; ceux-ci se différencient en cellules épithélioïdes et fusionnent en cellules géantes multinucléées, organisées en granulome entouré de lymphocytes. La persistance du granulome peut évoluer vers la fibrose. D’où l’efficacité des anti-TNF dans les formes réfractaires.",
    ATS, saisie=ordre("Antigène persistant présenté aux lymphocytes CD4", "Réponse Th1 avec IFN-γ et TNF-α", "Activation des macrophages", "Cellules épithélioïdes et géantes", "Granulome organisé")))
C(Carte("sarc-criteres", "211-04", "methodologie", "Critères diagnostiques de la sarcoïdose", "multi", 1,
    "Trois éléments nécessaires au diagnostic de sarcoïdose ?",
    ["Tableau clinico-radiologique compatible, granulome sans nécrose caséeuse, exclusion des autres granulomatoses"],
    ["Diagnostic d’exclusion", "Löfgren"],
    "Diagnostic",
    "Le diagnostic repose sur trois éléments : un tableau clinique et radiologique compatible, la mise en évidence histologique de granulomes épithélioïdes et gigantocellulaires sans nécrose caséeuse, et l’exclusion des autres causes de granulomatose (tuberculose surtout). Exception : le syndrome de Löfgren typique, dont le diagnostic est clinique et ne nécessite pas de biopsie. Le bilan évalue ensuite l’extension et la sévérité.",
    ATS, saisie=multiple("+Tableau clinico-radiologique compatible", "+Granulome sans nécrose caséeuse", "+Exclusion des autres granulomatoses", "Élévation de l’enzyme de conversion", "IDR à la tuberculine positive", "Sérologie spécifique positive")))
C(Carte("sarc-lofgren", "211-05", "maladies", "Syndrome de Löfgren", "multi", 1,
    "Éléments du syndrome de Löfgren ?",
    ["Érythème noueux, adénopathies hilaires bilatérales, fièvre, arthralgies des chevilles"],
    ["Bon pronostic", "Pas de biopsie"],
    "Löfgren",
    "Le syndrome de Löfgren est une forme aiguë de sarcoïdose : érythème noueux, adénopathies hilaires bilatérales et symétriques, fièvre, arthralgies ou périarthrite des chevilles, chez l’adulte jeune (souvent femme, au printemps). Son diagnostic est clinique, sans biopsie nécessaire si le tableau est typique ; l’évolution est spontanément favorable en quelques mois dans plus de 90 % des cas. Atteinte respiratoire fréquente par ailleurs : adénopathies médiastinales, infiltrat interstitiel, toux, dyspnée, souvent asymptomatique.",
    PNDS, saisie=multiple("+Érythème noueux", "+Adénopathies hilaires bilatérales", "+Périarthrite des chevilles", "Hypothermie", "Nécrose caséeuse ganglionnaire", "Uvéite postérieure")))
C(Carte("sarc-extra", "211-06", "complications", "Manifestations extrarespiratoires", "match", 2,
    "Associe chaque atteinte extrarespiratoire de la sarcoïdose à son expression.",
    ["Œil : uvéite ; cœur : BAV, troubles du rythme ; peau : lupus pernio ; rein : hypercalciurie"],
    ["Mort subite", "Dépistage systématique"],
    "Extrarespiratoire",
    "Atteintes extrarespiratoires : ophtalmologique (uvéite antérieure ou postérieure, examen systématique), cutanée (sarcoïdes, lupus pernio du nez et des joues, érythème noueux), cardiaque (blocs de conduction, troubles du rythme ventriculaire, mort subite, insuffisance cardiaque : ECG systématique), neurologique (paralysie faciale, méningite, atteinte hypothalamo-hypophysaire avec diabète insipide), rénale et métabolique (hypercalciurie, hypercalcémie, néphrocalcinose, néphrite interstitielle granulomateuse), hépatique, ganglionnaire, parotidienne (syndrome de Heerfordt), osseuse.",
    PNDS, saisie=appariement(("Atteinte oculaire", "Uvéite"), ("Atteinte cardiaque", "Bloc auriculoventriculaire"), ("Atteinte cutanée du visage", "Lupus pernio"), ("Atteinte rénale", "Hypercalciurie et néphrocalcinose"))))
C(Carte("sarc-differentiel", "211-07", "signes", "Signes faisant chercher un autre diagnostic", "multi", 2,
    "Éléments atypiques imposant de chercher un autre diagnostic ?",
    ["Fièvre prolongée hors Löfgren, altération de l’état général, adénopathies asymétriques ou compressives, âge extrême"],
    ["Tuberculose", "Lymphome"],
    "Drapeaux rouges",
    "Éléments inhabituels devant faire chercher une tuberculose, un lymphome ou un cancer : fièvre prolongée (en dehors d’un syndrome de Löfgren), sueurs nocturnes, amaigrissement important, adénopathies médiastinales asymétriques, compressives ou nécrotiques, adénopathies périphériques volumineuses, hépatosplénomégalie importante, âge < 15 ans ou > 60 ans, exposition professionnelle (béryllium), traitement immunomodulateur, contage tuberculeux, épanchement pleural, excavation.",
    CEP, saisie=multiple("+Fièvre prolongée sans érythème noueux", "+Adénopathies médiastinales compressives", "+Amaigrissement important", "Contage grippal", "Adénopathies hilaires bilatérales symétriques", "Érythème noueux avec arthralgies des chevilles")))
C(Carte("sarc-erytheme", "211-08", "signes", "Érythème noueux", "multi", 1,
    "Aspect typique d’un érythème noueux ?",
    ["Nouures rouges, chaudes, douloureuses, face antérieure des jambes, évolution contusiforme"],
    ["Biligoneuse", "Sans ulcération"],
    "Érythème noueux",
    "L’érythème noueux réalise des nouures (nodules dermo-hypodermiques) de 1 à 4 cm, rouges, chaudes, douloureuses à la palpation, bilatérales, siégeant sur la face antérieure des jambes (parfois avant-bras), sans ulcération, évoluant par poussées en prenant les teintes successives d’une ecchymose (évolution contusiforme dite biligoneuse) et disparaissant sans cicatrice en 2 à 3 semaines. Causes : sarcoïdose, infection streptococcique, MICI, tuberculose primaire, Yersinia, médicaments, grossesse.",
    CEP, saisie=multiple("+Nouures douloureuses", "Face postérieure des bras", "+Évolution contusiforme", "+Disparition sans cicatrice", "Ulcérations nécrotiques", "Atteinte unilatérale du tronc")))
C(Carte("sarc-secondaires", "211-09", "etiologies", "Granulomatoses secondaires", "multi", 2,
    "Causes de granulomatose à éliminer avant de retenir une sarcoïdose ?",
    ["Tuberculose, mycobactéries atypiques, mycoses, bérylliose, médicaments, déficit immunitaire, lymphome, Crohn"],
    ["Nécrose caséeuse", "Iatrogénie"],
    "Granulomatoses secondaires",
    "Granulomatoses à éliminer : infections (tuberculose, mycobactéries non tuberculeuses, histoplasmose et autres mycoses, maladie des griffes du chat, brucellose), expositions (bérylliose, silice, pneumopathie d’hypersensibilité), médicaments (inhibiteurs de points de contrôle immunitaire, interféron, anti-TNF), déficit immunitaire commun variable, réaction sarcoïdosique au contact d’un lymphome ou d’un cancer, maladie de Crohn, granulomatose avec polyangéite.",
    CEP, saisie=multiple("+Tuberculose", "+Bérylliose", "Lymphome sans granulome", "+Immunothérapie anti-PD-1", "Diabète de type 2", "Hypothyroïdie")))
C(Carte("sarc-biologie", "211-10", "biologie", "Intérêt et limites des tests biologiques", "truefalse", 2,
    "Biologie de la sarcoïdose : vrai ou faux ?",
    ["Aucun test diagnostique ; ECA élevée inconstante et non spécifique ; calciurie, lymphopénie, anergie tuberculinique"],
    ["ECA", "Calcium"],
    "Biologie",
    "Aucun test biologique ne fait le diagnostic. L’enzyme de conversion de l’angiotensine est élevée dans environ la moitié des cas, non spécifique (marqueur de la charge granulomateuse, utile au suivi). Autres anomalies : lymphopénie, hypergammaglobulinémie polyclonale, hypercalciurie (plus fréquente) et hypercalcémie (production de calcitriol par les granulomes), cholestase en cas d’atteinte hépatique ; IDR à la tuberculine souvent négative (anergie). Bilan : calcémie, calciurie des 24 heures, créatinine, bilan hépatique, hémogramme.",
    PNDS, saisie=vrai_faux("V Aucun test biologique ne fait le diagnostic | Un test biologique fait le diagnostic", "V L’enzyme de conversion peut être normale | L’enzyme de conversion est élevée de façon constante", "F Une enzyme de conversion élevée suffit au diagnostic | Une enzyme de conversion élevée ne suffit pas au diagnostic", "V Une hypercalciurie est fréquente | Une hypocalciurie est fréquente")))
C(Carte("sarc-imagerie", "211-11", "imagerie", "Imagerie de la sarcoïdose", "match", 2,
    "Associe chaque examen d’imagerie à son intérêt dans la sarcoïdose.",
    ["Radiographie : stades ; scanner thoracique : micronodules périlymphatiques ; IRM cardiaque : atteinte cardiaque ; TEP : activité"],
    ["Stades radiologiques", "Fibrose"],
    "Imagerie",
    "Radiographie thoracique : classification en stades (0 normal ; I adénopathies hilaires seules ; II adénopathies et atteinte parenchymateuse ; III atteinte parenchymateuse seule ; IV fibrose). Scanner thoracique : adénopathies hilaires bilatérales et symétriques, micronodules de distribution périlymphatique (scissures, septa, bronchovasculaire), fibrose, cible des biopsies. IRM cardiaque (ou TEP) si signes cardiaques ou ECG anormal. TEP-scanner au FDG : activité inflammatoire, recherche d’un site extrathoracique à biopsier, formes réfractaires.",
    CEP, saisie=appariement(("Radiographie thoracique", "Stade radiologique"), ("Scanner thoracique", "Micronodules périlymphatiques"), ("IRM cardiaque", "Recherche d’une atteinte myocardique"), ("TEP-scanner", "Cible extrathoracique à biopsier"))))
C(Carte("sarc-biopsies", "211-12", "prises-en-charge", "Stratégie des prélèvements", "order", 2,
    "Classe les prélèvements du moins au plus invasif.",
    ["Peau ou glandes salivaires accessoires, fibroscopie avec biopsies bronchiques et LBA, EBUS, médiastinoscopie"],
    ["Site le plus accessible", "LBA CD4/CD8"],
    "Anatomopathologie",
    "La preuve histologique est cherchée sur le site le plus accessible et le moins invasif : lésion cutanée, biopsie des glandes salivaires accessoires, ganglion périphérique ; puis fibroscopie bronchique avec biopsies bronchiques étagées et lavage bronchoalvéolaire (lymphocytose avec rapport CD4/CD8 élevé, > 3,5 évocateur) ; ponction des adénopathies médiastinales guidée par écho-endoscopie (EBUS) ; médiastinoscopie ou biopsie chirurgicale en dernier recours. Examens microbiologiques systématiques des prélèvements (mycobactéries).",
    ATS, saisie=ordre("Biopsie d’une lésion cutanée", "Biopsie des glandes salivaires accessoires", "Fibroscopie avec biopsies bronchiques", "Ponction ganglionnaire par EBUS", "Médiastinoscopie")))
C(Carte("sarc-efr", "211-13", "biologie", "Explorations fonctionnelles respiratoires", "single", 2,
    "Anomalie fonctionnelle respiratoire la plus sensible dans la sarcoïdose ?",
    ["Baisse de la DLCO"],
    ["Trouble restrictif", "Obstruction possible"],
    "EFR",
    "Les EFR évaluent le retentissement : la diminution de la capacité de diffusion du monoxyde de carbone (DLCO) est l’anomalie la plus précoce et la plus sensible ; trouble ventilatoire restrictif (baisse de la CPT et de la CVF) dans les formes parenchymateuses et fibrosantes ; trouble ventilatoire obstructif possible (atteinte bronchique). Elles peuvent être anormales malgré une radiographie peu évocatrice et servent au suivi et aux indications de traitement.",
    CEP, saisie=unique("+Baisse de la DLCO", "Hyperinflation isolée", "Augmentation de la CPT", "Hypercapnie de repos")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "sarc-def": "edn-211-definition",
    "sarc-epid": "edn-211-age",
    "sarc-granulome": "edn-211-macrophages",
    "sarc-criteres": "edn-211-histologie",
    "sarc-lofgren": "edn-211-lofgren",
    "sarc-extra": "edn-211-coeur",
    "sarc-differentiel": "edn-211-asymetrie",
    "sarc-secondaires": "edn-211-tuberculose",
    "sarc-biologie": "edn-211-eca",
    "sarc-imagerie": "edn-211-radio",
    "sarc-biopsies": "edn-211-ebus",
    "sarc-efr": "edn-211-restriction"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("sarc-v-crit", "211-04", "maladies", "Diagnostic de sarcoïdose", "truefalse", 6,
    "Critères du diagnostic de sarcoïdose : vrai ou faux ?",
    ["Tableau compatible, granulome, exclusion"],
    ["Histologie", "Tuberculose", "Biopsie"],
    "Trois conditions",
    "Diagnostic de sarcoïdose : tableau clinico-radiologique compatible, mise en évidence d’un granulome épithélioïde et gigantocellulaire sans nécrose caséeuse (biopsie la moins invasive possible), et exclusion des autres granulomatoses (tuberculose, mycoses, bérylliose, médicaments). Le syndrome de Löfgren dispense de la biopsie.",
    ATS, saisie=vrai_faux("V Il faut exclure les autres granulomatoses | Il est superflu d’exclure les autres granulomatoses",
                          "V La biopsie la moins invasive est privilégiée | La biopsie la plus invasive est privilégiée",
                          "F Une enzyme de conversion élevée suffit au diagnostic | Une enzyme de conversion élevée ne suffit pas au diagnostic")))
C(Carte("sarc-v-lof", "211-05", "maladies", "Syndrome de Löfgren", "single", 6,
    "Femme jeune, érythème noueux, fièvre, arthralgies des chevilles, adénopathies hilaires. Syndrome ?",
    ["Syndrome de Löfgren"],
    ["Aigu", "Bon pronostic", "Sans biopsie"],
    "Sarcoïdose aiguë",
    "Formes fréquentes : atteinte médiastino-pulmonaire (adénopathies hilaires bilatérales symétriques, infiltrat interstitiel), syndrome de Löfgren (érythème noueux, adénopathies hilaires, fièvre, arthrite des chevilles), d’évolution favorable en quelques mois.",
    PNDS, saisie=unique("+Syndrome de Löfgren", "Syndrome de Heerfordt", "Tuberculose primaire", "Lymphome de Hodgkin")))
C(Carte("sarc-v-def", "211-01", "maladies", "Définition de la sarcoïdose", "single", 6,
    "Sarcoïdose : nature de la maladie ?",
    ["Granulomatose systémique"],
    ["Multisystémique", "Inconnue", "Épithélioïde"],
    "Définition",
    "Sarcoïdose : granulomatose systémique de cause inconnue, caractérisée par des granulomes épithélioïdes et gigantocellulaires sans nécrose caséeuse, touchant surtout le poumon et les ganglions médiastinaux, mais aussi la peau, l’œil, le foie, le cœur, le système nerveux.",
    PNDS, saisie=unique("+Granulomatose systémique", "Vascularite nécrosante", "Infection mycobactérienne", "Hémopathie lymphoïde")))
C(Carte("sarc-v-en", "211-08", "signes", "Érythème noueux", "single", 6,
    "Nouures rouges douloureuses des jambes, évoluant en teintes d’ecchymose ?",
    ["Érythème noueux"],
    ["Hypoderme", "Biligenèse", "Prétibial"],
    "Panniculite",
    "Érythème noueux : nouures (nodules hypodermiques) rouges, chaudes, douloureuses, des faces antérieures des jambes, évoluant selon les teintes de la biligénie, sans ulcération ni cicatrice. Causes : streptocoque, sarcoïdose, MICI, tuberculose, médicaments, grossesse.",
    PNDS, saisie=unique("+Érythème noueux", "Érysipèle", "Vascularite", "Thrombophlébite")))
C(Carte("sarc-w-diag-bio", "211-04", "methodologie", "Diagnostic de sarcoïdose", "single", 6,
    "Sarcoïdose : site de biopsie le moins invasif à privilégier ?",
    ["Glandes salivaires accessoires"],
    ["Lèvre inférieure", "Granulome", "Peu invasif"],
    "Preuve histologique",
    "Diagnostic : tableau clinico-radiologique compatible, granulome épithélioïde et gigantocellulaire sans nécrose caséeuse, exclusion des autres granulomatoses. Biopsies du moins au plus invasif : lésion cutanée, glandes salivaires accessoires, biopsies bronchiques, EBUS ganglionnaire.",
    PNDS, saisie=unique("+Glandes salivaires accessoires", "Foie", "Rein", "Ganglion médiastinal par médiastinoscopie")))
C(Carte("sarc-w-diag-lof", "211-04", "methodologie", "Diagnostic de sarcoïdose", "single", 6,
    "Syndrome de Löfgren typique : preuve histologique nécessaire ?",
    ["Non"],
    ["Tableau typique", "Exception", "Clinique suffit"],
    "Situation particulière",
    "La preuve histologique peut être omise dans le syndrome de Löfgren typique (et le syndrome de Heerfordt), où le tableau est assez spécifique. Sinon, une preuve histologique est indispensable.",
    PNDS, saisie=unique("+Non", "Oui, biopsie hépatique", "Oui, biopsie cutanée de la nouure", "Non, sauf si chevilles gonflées")))
C(Carte("sarc-w-stade", "211-05", "imagerie", "Atteinte respiratoire", "single", 6,
    "Radiographie : adénopathies hilaires et infiltrat pulmonaire. Stade ?",
    ["Stade II"],
    ["Classification", "Scadding", "Parenchyme"],
    "Classification radiologique",
    "Stades radiologiques (Scadding) : 0 normal, I adénopathies hilaires bilatérales isolées, II adénopathies + atteinte parenchymateuse, III atteinte parenchymateuse sans adénopathie, IV fibrose.",
    CEP, saisie=unique("+Stade II", "Stade I", "Stade III", "Stade IV avec fibrose pulmonaire")))
C(Carte("sarc-w-adp", "211-05", "imagerie", "Atteinte respiratoire", "single", 6,
    "Aspect typique des adénopathies médiastinales de la sarcoïdose ?",
    ["Hilaires bilatérales symétriques"],
    ["Non compressives", "Radiographie", "Médiastin"],
    "Distribution",
    "Adénopathies de la sarcoïdose : hilaires bilatérales, symétriques, non compressives, souvent associées à des adénopathies latéro-trachéales droites. Une adénopathie unilatérale ou compressive doit faire chercher un autre diagnostic.",
    CEP, saisie=unique("+Hilaires bilatérales symétriques", "Unilatérales compressives", "Calcifiées en coquille d’œuf d’emblée", "Axillaires isolées")))
C(Carte("sarc-w-def", "211-01", "maladies", "Définition", "single", 6,
    "Sarcoïdose : définition ?",
    ["Granulomatose systémique de cause inconnue"],
    ["Plusieurs organes", "Inflammatoire", "Étiologie"],
    "Nature",
    "Sarcoïdose : maladie inflammatoire systémique de cause inconnue, caractérisée par des granulomes épithélioïdes et gigantocellulaires sans nécrose caséeuse, touchant surtout le poumon et les ganglions médiastinaux.",
    PNDS, saisie=unique("+Granulomatose systémique de cause inconnue", "Infection mycobactérienne", "Vascularite", "Lymphome de bas grade des ganglions médiastinaux")))
C(Carte("sarc-w-en", "211-08", "signes", "Érythème noueux", "single", 6,
    "Photographie : érythème noueux. Localisation typique ?",
    ["Faces d’extension des jambes"],
    ["Prétibial", "Bilatéral", "Jambes"],
    "Topographie",
    "Érythème noueux : nouures (nodules dermohypodermiques) rouges, chaudes, douloureuses, bilatérales, prédominant aux faces d’extension des jambes, évoluant en teintes de biligenèse en 2-3 semaines sans cicatrice.",
    CEP, saisie=unique("+Faces d’extension des jambes", "Paumes des mains", "Visage", "Faces de flexion des avant-bras et des poignets")))
C(Carte("sarc-w-extra", "211-06", "signes", "Atteintes extra-respiratoires", "single", 6,
    "Sarcoïdose : anomalie phosphocalcique typique ?",
    ["Hypercalciurie"],
    ["Calcitriol", "Granulome", "Lithiase"],
    "Mécanisme vitaminique",
    "Atteintes extra-respiratoires : peau (érythème noueux, sarcoïdes, lupus pernio), œil (uvéite), hypercalciurie et hypercalcémie (production de calcitriol par les granulomes), cœur (troubles de conduction), système nerveux, foie, rein, glandes salivaires.",
    PNDS, saisie=unique("+Hypercalciurie", "Hypocalcémie", "Hyperparathyroïdie primaire", "Hypophosphatémie par fuite rénale")))
C(Carte("sarc-w-diff", "211-07", "signes", "Diagnostics différentiels", "single", 6,
    "Granulome à centre caséeux : quelle maladie évoquer ?",
    ["Tuberculose"],
    ["Mycobactérie", "Infection", "Différentiel"],
    "Aspect histologique",
    "Éléments atypiques imposant de chercher un autre diagnostic : nécrose caséeuse, fièvre prolongée, altération de l’état général marquée, adénopathies asymétriques ou compressives, âge > 50 ans au début. Différentiels : tuberculose, lymphome, bérylliose, granulomatose médicamenteuse.",
    PNDS, saisie=unique("+Tuberculose", "Sarcoïdose", "Asthme", "Pneumopathie d’hypersensibilité aiguë")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("sarc-z-lo1", "211-05", "maladies", "Évolution du Löfgren", "truefalse", 5,
    "Syndrome de Löfgren : vrai ou faux ?",
    ["Vrai"],
    ["Pronostic", "Biopsie", "Âge"],
    "Évolution",
    "Le syndrome de Löfgren de l’adulte jeune évolue spontanément favorablement en quelques mois dans plus de 90 % des cas ; sans biopsie nécessaire si le tableau est typique.",
    PNDS, saisie=vrai_faux("V Il guérit spontanément dans la grande majorité des cas | Il évolue le plus souvent vers la fibrose",
                           "V La biopsie n’est pas nécessaire si le tableau est typique | La biopsie est indispensable",
                           "V Il touche surtout l’adulte jeune | Il touche surtout le sujet de plus de 80 ans")))
C(Carte("sarc-z-lo2", "211-05", "imagerie", "Stades radiographiques", "match", 5,
    "Associez le stade radiographique de la sarcoïdose à l’aspect.",
    ["I : adénopathies seules", "II : adénopathies et parenchyme", "III : parenchyme seul", "IV : fibrose"],
    ["Ganglions", "Poumon", "Rétraction"],
    "Classification",
    "Stades : 0 normal ; I adénopathies hilaires seules ; II adénopathies + atteinte parenchymateuse ; III atteinte parenchymateuse sans adénopathie ; IV fibrose.",
    ATS, saisie=appariement(("Stade I", "Adénopathies hilaires isolées"), ("Stade II", "Adénopathies et infiltrat"), ("Stade III", "Infiltrat sans adénopathie"), ("Stade IV", "Fibrose pulmonaire"))))
C(Carte("sarc-z-lo3", "211-05", "imagerie", "Adénopathies atypiques", "single", 6,
    "Sarcoïdose suspectée : aspect ganglionnaire qui doit faire chercher un autre diagnostic ?",
    ["Adénopathie unilatérale compressive"],
    ["Asymétrie", "Compression", "Lymphome"],
    "Atypie",
    "Typiquement, les adénopathies sont hilaires bilatérales symétriques non compressives, souvent associées à des latéro-trachéales droites ; une adénopathie unilatérale ou compressive fait chercher un lymphome, une tuberculose ou un cancer.",
    CEP, saisie=unique("+Adénopathie unilatérale compressive", "Adénopathies hilaires bilatérales symétriques", "Adénopathie latéro-trachéale droite", "Adénopathies non compressives")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("sarc-j-def1", "211-01", "signes", "Sarcoïdose : atteinte", "single", 4,
    "Sarcoïdose : localisation la plus fréquente ?",
    ["Médiastinopulmonaire"],
    ["Hiles", "Poumon", "Fréquence"],
    "Atteinte",
    "La sarcoïdose est une granulomatose systémique de cause inconnue (granulome épithélioïde et gigantocellulaire sans nécrose caséeuse) ; l’atteinte médiastinopulmonaire est la plus fréquente ; la nécrose caséeuse oriente au contraire vers une tuberculose.",
    CEP, saisie=unique("+Médiastinopulmonaire", "Cardiaque", "Neurologique", "Rénale avec néphrocalcinose")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("sarc-h-en1", "211-08", "signes", "Érythème noueux : évolution", "single", 5,
    "Érythème noueux : évolution d’une nouure ?",
    ["Teintes successives d’une ecchymose"],
    ["Biligenèse", "Sans cicatrice"],
    "Aspect",
    "Nouures rouges, chaudes, douloureuses, des faces d’extension des jambes, évoluant par poussées en prenant les teintes successives d’une ecchymose (biligenèse) en 2-3 semaines, sans cicatrice. Causes : sarcoïdose (Löfgren), streptocoque, tuberculose, MICI, médicaments.",
    CEP, saisie=unique("+Teintes successives d’une ecchymose", "Ulcération puis cicatrice", "Nécrose centrale", "Fistulisation purulente avec cicatrice")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("sarc-f-ex1", "211-06", "maladies", "Sarcoïdose : diabète insipide", "single", 6,
    "Sarcoïdose avec polyurie hypotonique et soif intense : atteinte ?",
    ["Hypothalamo-hypophysaire"],
    ["Neurosarcoïdose", "ADH"],
    "Extra-respiratoire",
    "Atteintes extra-respiratoires de la sarcoïdose : peau (érythème noueux, sarcoïdes), œil (uvéite), ganglions, foie, cœur (BAV, troubles du rythme), système nerveux (paralysie faciale, atteinte hypothalamo-hypophysaire avec diabète insipide), rein (hypercalciurie, néphrite interstitielle granulomateuse).",
    PNDS, saisie=unique("+Hypothalamo-hypophysaire", "Rénale tubulaire", "Surrénalienne", "Thyroïdienne")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("sarc-e-gran1", "211-04", "biologie", "Sarcoïdose : histologie", "single", 4,
    "Sarcoïdose : lésion histologique attendue ?",
    ["Granulome épithélioïde sans nécrose"],
    ["Biopsie", "Caséeuse", "Géante"],
    "Lésion",
    "Le diagnostic repose sur trois éléments : tableau clinico-radiologique compatible, mise en évidence histologique de granulomes épithélioïdes et gigantocellulaires sans nécrose caséeuse, exclusion des diagnostics différentiels. La preuve histologique peut être omise dans le syndrome de Löfgren typique.",
    ATS, saisie=unique("+Granulome épithélioïde sans nécrose", "Granulome avec nécrose caséeuse", "Vascularite nécrosante", "Fibrose isolée")))
C(Carte("sarc-e-excl1", "211-04", "maladies", "Sarcoïdose : diagnostic différentiel", "single", 4,
    "Granulome épithélioïde : diagnostic à exclure avant de conclure à une sarcoïdose ?",
    ["Tuberculose"],
    ["Exclusion", "Mycobactérie", "Culture"],
    "Exclusion",
    "La sarcoïdose est un diagnostic d’exclusion : éliminer tuberculose, mycoses, bérylliose, granulomatoses médicamenteuses, lymphome.",
    PNDS, saisie=unique("+Tuberculose", "Asthme", "BPCO", "Embolie pulmonaire")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("sarc-d-atyp1", "211-07", "maladies", "Sarcoïdose atypique", "multi", 4,
    "Suspicion de sarcoïdose : éléments atypiques imposant un autre diagnostic ?",
    ["Fièvre, sueurs nocturnes, grosses adénopathies périphériques"],
    ["Tuberculose", "Lymphome"],
    "Alerte",
    "Éléments atypiques imposant de chercher un autre diagnostic : âge < 18 ou > 50 ans, fièvre élevée en dehors d’un syndrome de Löfgren, sueurs nocturnes, AEG marquée, adénopathies périphériques volumineuses, splénomégalie importante, exposition professionnelle (béryllium), adénopathies médiastinales asymétriques ou compressives. Éléments inhabituels devant faire chercher une tuberculose : contact, excavation, nécrose caséeuse.",
    CEP, saisie=multiple("+Sueurs nocturnes", "+Adénopathies périphériques volumineuses", "+Exposition professionnelle au béryllium", "Adénopathies hilaires bilatérales symétriques", "Érythème noueux")))
C(Carte("sarc-d-atyp2", "211-07", "maladies", "Sarcoïdose ou tuberculose", "single", 5,
    "Granulome sur biopsie : aspect qui fait chercher une tuberculose ?",
    ["Nécrose caséeuse"],
    ["Mycobactérie", "Caséum"],
    "Histologie",
    "Le granulome sarcoïdien est sans nécrose caséeuse ; une nécrose caséeuse oriente vers la tuberculose.",
    CEP, saisie=unique("+Nécrose caséeuse", "Cellules géantes", "Cellules épithélioïdes", "Couronne lymphocytaire")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("sarc-b-his1", "211-12", "biologie", "Preuve histologique de sarcoïdose", "single", 4,
    "Sarcoïdose : où chercher la preuve histologique ?",
    ["Site le plus accessible"],
    ["Granulome", "Peau"],
    "Stratégie",
    "La preuve histologique (granulome épithélioïde et gigantocellulaire sans nécrose caséeuse) est cherchée sur le site le plus accessible : peau, glandes salivaires accessoires, biopsies bronchiques étagées, ponction des adénopathies médiastinales guidée par écho-endoscopie ; biopsie chirurgicale en dernier recours. Examens microbiologiques systématiques des prélèvements (tuberculose). LBA : lymphocytose avec rapport CD4/CD8 élevé (> 3,5 évocateur).",
    PNDS, saisie=unique("+Site le plus accessible", "Médiastinoscopie d’emblée", "Biopsie pulmonaire chirurgicale", "Ponction-biopsie hépatique")))
C(Carte("sarc-b-his2", "211-12", "biologie", "LBA de la sarcoïdose", "single", 4,
    "Sarcoïdose : rapport CD4/CD8 du LBA évocateur ?",
    ["> 3,5"],
    ["Lymphocytose", "Alvéolite"],
    "Seuil",
    "Le LBA montre une alvéolite lymphocytaire avec un rapport CD4/CD8 élevé ; au-delà de 3,5, il est évocateur.",
    PNDS, saisie=unique("+> 3,5", "< 1", "≈ 1", "< 0,5")))
C(Carte("sarc-b-his3", "211-12", "biologie", "Écho-endoscopie bronchique", "single", 5,
    "Adénopathies médiastinales isolées : prélèvement de choix ?",
    ["Ponction sous écho-endoscopie"],
    ["EBUS", "Mini-invasif"],
    "Technique",
    "La ponction des adénopathies médiastinales guidée par écho-endoscopie bronchique (EBUS) ou œsophagienne a un excellent rendement ; la biopsie chirurgicale reste le dernier recours.",
    ATS, saisie=unique("+Ponction sous écho-endoscopie", "Thoracotomie exploratrice", "Biopsie pulmonaire transpariétale", "Médiastinoscopie de première intention")))
C(Carte("sarc-b-his4", "211-12", "biologie", "Granulome et tuberculose", "single", 5,
    "Biopsie granulomateuse : examen associé de principe ?",
    ["Recherche de mycobactéries"],
    ["Diagnostic différentiel", "Culture"],
    "Microbiologie",
    "Les prélèvements sont envoyés en microbiologie (mycobactéries, champignons), car la tuberculose est le principal diagnostic différentiel du granulome.",
    PNDS, saisie=unique("+Recherche de mycobactéries", "Recherche de virus", "Immunofixation sérique", "Caryotype médullaire")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("sarc-n-gra1", "211-09", "etiologies", "Granulomatoses secondaires", "multiple", 5,
    "Granulomatoses à éliminer avant une sarcoïdose ?",
    ["Tuberculose", "Pneumopathie d’hypersensibilité", "Bérylliose", "Immunothérapie anti-PD1"],
    ["Granulome", "Exposition"],
    "Différentiels",
    "Avant de retenir une sarcoïdose : infections (tuberculose, mycobactéries atypiques, mycoses, maladie des griffes du chat), pneumopathie d’hypersensibilité, bérylliose, médicaments (inhibiteurs de points de contrôle immunitaire, interféron), lymphomes, déficit immunitaire commun variable, granulomatose avec polyangéite.",
    CEP, saisie=multiple("+Tuberculose", "+Pneumopathie d’hypersensibilité", "+Bérylliose", "+Immunothérapie anti-PD1", "Asthme allergique", "Mucoviscidose")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("sarc-m-efr1", "211-13", "biologie", "EFR de la sarcoïdose", "multiple", 5,
    "Sarcoïdose : anomalies des EFR ?",
    ["DLCO abaissée", "Trouble restrictif", "Trouble obstructif possible"],
    ["Retentissement", "Précoce"],
    "EFR",
    "Sarcoïdose : la diminution de la capacité de diffusion du monoxyde de carbone (DLCO) est l’anomalie la plus précoce ; trouble ventilatoire restrictif ; trouble ventilatoire obstructif possible (atteinte bronchique). Les EFR évaluent le retentissement et peuvent être anormales malgré une radiographie peu évocatrice.",
    ATS, saisie=multiple("+DLCO abaissée", "+Trouble restrictif", "+Trouble obstructif possible", "Hypercapnie de repos", "Distension majeure")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("sarc-r-stad1", "211-11", "imagerie", "Stades radiologiques de la sarcoïdose", "match", 4,
    "Associer stade radiologique et aspect",
    ["Associer"],
    ["Hiles", "Stade"],
    "Classification",
    "Stade 0 : normal ; I : adénopathies hilaires seules, bilatérales, symétriques, non compressives ; II : adénopathies et atteinte parenchymateuse ; III : atteinte parenchymateuse sans adénopathie ; IV : fibrose (distorsion, rétraction des scissures). ECG anormal : rechercher une atteinte cardiaque (IRM).",
    CEP, saisie=appariement(("Stade 0", "Radiographie normale"), ("Stade I", "Adénopathies hilaires seules"), ("Stade III", "Parenchyme sans adénopathie"), ("Stade IV", "Fibrose"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("sarc-i-bio1", "211-10", "biologie", "Sarcoïdose : biologie", "multiple", 4,
    "Sarcoïdose : anomalies biologiques ?",
    ["ECA élevée", "Hypercalciurie", "Lymphopénie", "Hypergammaglobulinémie polyclonale"],
    ["Granulome", "Calcitriol"],
    "Biologie",
    "ECA : marqueur de la charge granulomateuse, peu spécifique, utile au suivi. Hypercalciurie (calciurie des 24 heures) et hypercalcémie par production de calcitriol par les granulomes. Lymphopénie, hypergammaglobulinémie polyclonale, cholestase en cas d’atteinte hépatique.",
    CEP, saisie=multiple("+ECA élevée", "+Hypercalciurie", "+Lymphopénie", "+Hypergammaglobulinémie polyclonale", "Hypocalcémie", "Hyperéosinophilie majeure")))
C(Carte("sarc-i-bio2", "211-10", "biologie", "Sarcoïdose : ECA", "vrai_faux", 5,
    "Enzyme de conversion dans la sarcoïdose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Charge", "Spécificité"],
    "ECA",
    "L’ECA reflète la charge granulomateuse ; peu sensible et peu spécifique, elle ne fait pas le diagnostic mais est utile au suivi. L’hypercalcémie est liée à la production de calcitriol par les granulomes.",
    CEP, saisie=vrai_faux("V ECA reflet de la charge granulomateuse | ECA reflet de la fonction rénale", "F ECA suffisante au diagnostic | ECA insuffisante au diagnostic", "V Calcitriol produit par les granulomes | Calcitriol abaissé par les granulomes")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("sarc-l-gra1", "211-03", "mecanismes", "Formation du granulome sarcoïdosique", "truefalse", 4,
    "Granulome de la sarcoïdose : vrai ou faux ?",
    ["Évaluer"],
    ["Épithélioïde", "Lymphocytes"],
    "Mécanisme",
    "Sur un terrain génétique prédisposé, un ou plusieurs antigènes non identifiés peu dégradables sont présentés aux lymphocytes T CD4 de type Th1 (IL-2, interféron γ) et Th17 ; les macrophages activés produisent du TNF-α et forment le granulome épithélioïde et gigantocellulaire sans nécrose caséeuse. D’où l’efficacité des anti-TNF dans les formes réfractaires.",
    PNDS, saisie=vrai_faux("V Antigènes peu dégradables | Antigène unique identifié", "V Réponse Th1 et Th17 | Réponse Th2 prédominante", "V Anti-TNF efficaces si réfractaire | Anti-TNF contre-indiqués si réfractaire")))
C(Carte("sarc-l-gra2", "211-03", "mecanismes", "Cytokine clé du granulome", "unique", 4,
    "Sarcoïdose réfractaire : cible thérapeutique logique ?",
    ["TNF-α"],
    ["Macrophage", "Épithélioïde"],
    "Cible",
    "Le TNF-α produit par les macrophages activés est indispensable à la formation et au maintien du granulome : les anti-TNF (infliximab) sont utilisés dans les formes réfractaires.",
    ATS, saisie=unique("+TNF-α", "IgE", "IL-5", "Histamine")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("sarc-c-epi1", "211-02", "sante-publique", "Épidémiologie de la sarcoïdose", "truefalse", 3,
    "Sarcoïdose : origine et pics d’âge, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Prévalence", "Origine"],
    "Épidémiologie",
    "Adulte jeune (pic 25-45 ans, second pic après 50 ans chez la femme), légère prédominance féminine, environ 30 cas pour 100 000 habitants ; prévalence plus élevée chez les Afro-Américains (formes plus sévères et plus chroniques) et dans les pays nordiques.",
    CEP, saisie=vrai_faux("V Plus fréquente chez les Afro-Américains | Plus rare chez les Afro-Américains", "V Second pic chez la femme après 50 ans | Second pic chez l’enfant", "V Fréquente dans les pays nordiques | Absente des pays nordiques")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("sarc-p-en1", "211-08", "signes", "Érythème noueux", "truefalse", 3,
    "Érythème noueux : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Jambes"],
    "Sémiologie",
    "Nouures : nodules dermo-hypodermiques de 1 à 4 cm, chauds, douloureux, des faces d’extension des jambes, évoluant selon les teintes de la biligénie en 2-3 semaines sans cicatrice ; causes : infection streptococcique, sarcoïdose, MICI, tuberculose, médicaments.",
    CEP, saisie=vrai_faux("V Nodules de 1 à 4 cm | Nodules de plus de 10 cm", "V Évolution en 2-3 semaines | Évolution sur 6 mois", "V Pas de cicatrice | Cicatrice atrophique")))
C(Carte("sarc-p-en2", "211-08", "etiologies", "Causes d’érythème noueux", "multiple", 3,
    "Érythème noueux : causes ?",
    ["Infection streptococcique", "Sarcoïdose", "Maladie de Crohn", "Tuberculose"],
    ["Peau", "Étiologie"],
    "Étiologies",
    "Causes de l’érythème noueux : infection streptococcique, sarcoïdose (syndrome de Löfgren), MICI, tuberculose primaire, yersiniose, médicaments, grossesse.",
    CEP, saisie=multiple("+Infection streptococcique", "+Sarcoïdose", "+Maladie de Crohn", "+Tuberculose", "Psoriasis", "Vitiligo")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("sarc-n2-gra1", "211-01", "maladies", "Granulome de sarcoïdose", "unique", 2,
    "Sarcoïdose : lésion histologique ?",
    ["Granulome sans nécrose caséeuse"],
    ["Biopsie", "Granulomatose"],
    "Histologie",
    "La sarcoïdose est une granulomatose systémique de cause inconnue, touchant surtout le poumon et les ganglions médiastinaux (environ 90 %). Granulome épithélioïde et gigantocellulaire sans nécrose caséeuse ; la nécrose caséeuse oriente vers une tuberculose.",
    PNDS, saisie=unique("+Granulome sans nécrose caséeuse", "Granulome avec nécrose caséeuse", "Vascularite nécrosante", "Fibrose en rayon de miel")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("sarc-s2-ext1", "211-06", "signes", "Sarcoïdose extra-respiratoire", "match", 3,
    "Associer chaque atteinte de sarcoïdose à sa manifestation.",
    ["Appariement"],
    ["Granulome", "Systémique"],
    "Atteintes",
    "Manifestations extra-respiratoires : peau (érythème noueux, sarcoïdes), œil (uvéite, examen systématique), cœur (blocs de conduction, troubles du rythme, mort subite), rein (néphrite interstitielle granulomateuse), hypercalcémie par production de calcitriol par les granulomes, système nerveux (paralysie faciale), foie.",
    CEP, saisie=appariement(("Cœur", "Blocs de conduction"), ("Rein", "Néphrite interstitielle"), ("Calcium", "Production de calcitriol"), ("Œil", "Uvéite"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("sarc-u2-efr1", "211-13", "biologie", "EFR dans la sarcoïdose", "truefalse", 3,
    "Explorations fonctionnelles respiratoires dans la sarcoïdose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Granulomatose", "Spirométrie"],
    "Fonction",
    "Les EFR évaluent le retentissement et servent au suivi. La diminution de la capacité de diffusion du monoxyde de carbone (DLCO) est l’anomalie la plus précoce. Trouble ventilatoire restrictif dans les formes parenchymateuses, parfois obstructif (atteinte bronchique). Elles peuvent être anormales malgré une radiographie peu évocatrice.",
    CEP, saisie=vrai_faux("V Baisse de DLCO précoce | DLCO conservée jusqu’au stade de fibrose", "V Possibles anomalies malgré une radiographie peu parlante | Normales tant que la radiographie est normale", "V Trouble obstructif possible | Trouble obstructif exclut le diagnostic")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("sarc-x2-ana1", "211-12", "biologie", "Preuve histologique de la sarcoïdose", "multiple", 3,
    "Sarcoïdose : stratégie de prélèvements ?",
    ["Site le moins invasif d’abord", "Recherche de mycobactéries sur le prélèvement", "Ponction ganglionnaire endoscopique"],
    ["Granulome", "Poumon"],
    "Histologie",
    "Granulome épithélioïde gigantocellulaire sans nécrose caséeuse ; prélèvement le moins invasif (peau, glandes salivaires accessoires, ponction ganglionnaire per-endoscopique bronchique ou œsophagienne à excellent rendement) ; examens microbiologiques systématiques car la tuberculose est le principal diagnostic différentiel. LBA : alvéolite lymphocytaire avec CD4/CD8 élevé. Biopsie chirurgicale en dernier recours.",
    PNDS, saisie=multiple("+Site le moins invasif d’abord", "+Recherche de mycobactéries sur le prélèvement", "+Ponction ganglionnaire endoscopique", "Biopsie chirurgicale en première intention", "Ponction hépatique de principe")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("sarc-a3-cas1", "211-01", "maladies", "Sarcoïdose : nécrose caséeuse", "unique", 2,
    "Granulome avec nécrose caséeuse : diagnostic à évoquer ?",
    ["Tuberculose"],
    ["Granulome", "Biopsie"],
    "Nécrose",
    "Sarcoïdose : granulomatose systémique de cause inconnue, touchant surtout le poumon et le médiastin (environ 90 %), granulome épithélioïde et gigantocellulaire sans nécrose caséeuse. La nécrose caséeuse oriente au contraire vers une tuberculose.",
    CEP, saisie=unique("+Tuberculose", "Sarcoïdose", "Granulomatose avec polyangéite", "Bérylliose chronique")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("sarc-c3-ecg1", "211-06", "prises-en-charge", "Sarcoïdose : dépistage des atteintes", "multiple", 2,
    "Sarcoïdose : examens de dépistage des atteintes extra-respiratoires ?",
    ["ECG", "Examen ophtalmologique", "Calciurie des 24 heures"],
    ["Granulome", "Bilan"],
    "Dépistage",
    "Manifestations extra-respiratoires de la sarcoïdose : peau (érythème noueux, sarcoïdes, lupus pernio), œil (uvéite : examen ophtalmologique systématique), cœur (troubles conductifs : ECG systématique), système nerveux (paralysie faciale), rein, foie, hypercalciurie ; bilan systématique : ECG, examen ophtalmologique, calcémie, calciurie, créatinine, bilan hépatique.",
    PNDS, saisie=multiple("+ECG", "+Examen ophtalmologique", "+Calciurie des 24 heures", "Myélogramme", "Coloscopie")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("sarc-d3-efr1", "211-13", "signes", "Sarcoïdose : EFR", "truefalse", 2,
    "EFR dans la sarcoïdose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Granulome", "Fonction"],
    "EFR",
    "Sarcoïdose : EFR souvent normales dans les stades I ; anomalie la plus sensible : baisse de la DLCO ; trouble ventilatoire restrictif dans les formes parenchymateuses et fibrosantes ; trouble obstructif possible (atteinte bronchique) ; suivi de la CVF et de la DLCO.",
    CEP, saisie=vrai_faux("V Baisse de la DLCO la plus sensible | Baisse du VEMS la plus sensible", "V Trouble obstructif possible | Trouble obstructif exclu", "F Anomalies dès le stade I | Souvent normales au stade I")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("sarc-e3-tep1", "211-11", "imagerie", "Sarcoïdose : imagerie cardiaque", "unique", 3,
    "Sarcoïdose : examen de référence d’une atteinte cardiaque ?",
    ["IRM cardiaque"],
    ["Granulome", "Cœur"],
    "Examen",
    "Imagerie de la sarcoïdose : radiographie thoracique (stades 0 à IV), scanner thoracique (micronodules périlymphatiques, adénopathies, fibrose), IRM cardiaque (rehaussement tardif) et TEP-FDG pour l’atteinte cardiaque, TEP pour activité ou site de biopsie, IRM cérébrale si neurosarcoïdose.",
    CEP, saisie=unique("+IRM cardiaque", "Radiographie thoracique de face", "Coronarographie cardiaque", "Scintigraphie osseuse")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("sarc-g3-lof1", "211-01", "maladies", "Sarcoïdose : syndrome de Löfgren", "multiple", 2,
    "Syndrome de Löfgren : éléments ?",
    ["Érythème noueux", "Adénopathies hilaires bilatérales", "Arthralgies des chevilles"],
    ["Granulome", "Poumon"],
    "Löfgren",
    "Syndrome de Löfgren : forme aiguë de sarcoïdose : érythème noueux, adénopathies hilaires bilatérales symétriques, fièvre, arthralgies (chevilles) ; pronostic excellent (régression spontanée) ; diagnostic clinico-radiologique sans biopsie obligatoire.",
    PNDS, saisie=multiple("+Érythème noueux", "+Adénopathies hilaires bilatérales", "+Arthralgies des chevilles", "Nécrose caséeuse à la biopsie", "Fièvre prolongée de plusieurs mois")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("sarc-h3-atyp1", "211-07", "maladies", "Sarcoïdose : éléments atypiques", "multiple", 3,
    "Sarcoïdose suspectée : quels éléments font douter du diagnostic ?",
    ["Fièvre élevée hors Löfgren", "Épanchement pleural", "Âge > 50 ans au début"],
    ["Poumon", "Granulome"],
    "Atypiques",
    "Éléments atypiques faisant chercher un autre diagnostic (tuberculose, lymphome) : âge > 50 ans au début, fièvre élevée en dehors d’un syndrome de Löfgren, altération de l’état général marquée, épanchement pleural, traitement immunomodulateur ; le granulome sarcoïdien est sans nécrose caséeuse.",
    CEP, saisie=multiple("+Fièvre élevée hors Löfgren", "+Épanchement pleural", "+Âge > 50 ans au début", "Adénopathies hilaires bilatérales", "Érythème noueux")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("sarc-i3-extra1", "211-06", "maladies", "Sarcoïdose : atteintes extra-respiratoires", "multiple", 2,
    "Sarcoïdose : manifestations extra-respiratoires ?",
    ["Syndrome de Heerfordt", "Diabète insipide", "Troubles conductifs cardiaques"],
    ["Granulome", "Organes"],
    "Extra-respiratoire",
    "Atteintes extra-respiratoires de la sarcoïdose : érythème noueux (syndrome de Löfgren), uvéite, syndrome de Heerfordt (uvéite, parotidite, paralysie faciale), système nerveux (atteinte hypothalamo-hypophysaire avec diabète insipide), cœur (troubles conductifs, mort subite), hypercalcémie, rein.",
    CEP, saisie=multiple("+Syndrome de Heerfordt", "+Diabète insipide", "+Troubles conductifs cardiaques", "Ulcère gastrique", "Hypertrichose")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("sarc-j3-gra1", "211-09", "etiologies", "Granulomatoses secondaires", "multiple", 3,
    "Avant de retenir une sarcoïdose : granulomatoses à éliminer ?",
    ["Maladie des griffes du chat", "Inhibiteurs de points de contrôle immunitaire", "Déficit immunitaire commun variable"],
    ["Granulome", "Poumon"],
    "Secondaires",
    "Granulomatoses à éliminer avant de retenir une sarcoïdose : infections (tuberculose, mycobactéries, maladie des griffes du chat, mycoses), médicaments dont les inhibiteurs de points de contrôle immunitaire, bérylliose, réaction sarcoïdosique au contact d’un lymphome ou cancer, déficit immunitaire commun variable, granulomatose avec polyangéite, Crohn.",
    CEP, saisie=multiple("+Maladie des griffes du chat", "+Inhibiteurs de points de contrôle immunitaire", "+Déficit immunitaire commun variable", "Amylose AA", "Hypothyroïdie")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("sarc-k3-dg1", "211-04", "scores", "Sarcoïdose : critères", "truefalse", 2,
    "Diagnostic de sarcoïdose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Granulome", "Poumon"],
    "Critères",
    "Le diagnostic repose sur trois éléments : tableau clinico-radiologique compatible, mise en évidence histologique de granulomes épithélioïdes et gigantocellulaires sans nécrose caséeuse, exclusion des autres granulomatoses ; la preuve histologique peut être omise dans le syndrome de Löfgren typique, où le tableau est assez spécifique ; le bilan évalue ensuite l’extension.",
    PNDS, saisie=vrai_faux("V Granulomes sans nécrose caséeuse | Granulomes avec nécrose caséeuse", "V Löfgren typique : biopsie non indispensable | Löfgren typique : biopsie bronchique requise", "F Exclusion des autres granulomatoses facultative | Exclusion des autres granulomatoses nécessaire")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("sarc-n3-def1", "211-01", "maladies", "Sarcoïdose : définition", "truefalse", 2,
    "Sarcoïdose : définition, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Granulome", "Systémique"],
    "Définition",
    "La sarcoïdose est une granulomatose systémique de cause inconnue touchant surtout le poumon et les ganglions médiastinaux, caractérisée par l’infiltration des organes atteints par des granulomes épithélioïdes et gigantocellulaires sans nécrose caséeuse ; la nécrose caséeuse oriente au contraire vers une tuberculose ; le syndrome de Löfgren (forme aiguë) permet un diagnostic clinico-radiologique sans biopsie obligatoire, pronostic excellent avec régression spontanée.",
    CEP, saisie=vrai_faux("V Granulomes sans nécrose caséeuse | Granulomes avec nécrose caséeuse", "V Löfgren : régression spontanée | Löfgren : évolution fibrosante", "F Atteinte surtout cutanée | Atteinte surtout pulmonaire et ganglionnaire")))
C(Carte("sarc-n3-ddx1", "211-07", "maladies", "Sarcoïdose : signes d’alerte", "multiple", 2,
    "Sarcoïdose suspectée : éléments imposant de chercher un autre diagnostic ?",
    ["Fièvre élevée hors Löfgren", "Altération marquée de l’état général", "Granulome nécrotique", "Traitement par immunothérapie"],
    ["Sarcoïdose", "Atypie"],
    "Différentiels",
    "Éléments atypiques imposant de chercher un autre diagnostic : fièvre élevée en dehors d’un syndrome de Löfgren, altération de l’état général marquée, granulomes nécrotiques (tuberculose), adénopathies volumineuses asymétriques (lymphome), exposition au béryllium, traitement immunomodulateur (granulomatose médicamenteuse : anti-TNF, immunothérapie), déficit immunitaire commun variable.",
    CEP, saisie=multiple("+Fièvre élevée hors Löfgren", "+Altération marquée de l’état général", "+Granulome nécrotique", "+Traitement par immunothérapie", "Érythème noueux avec adénopathies hilaires", "Uvéite antérieure")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("sarc-ov2-dia1", "211-04", "signes", "Sarcoïdose : troisième élément du diagnostic", "unique", 3,
    "Tableau compatible et granulome sans nécrose : 3e élément du diagnostic de sarcoïdose ?",
    ["Écarter tuberculose, champignons, béryllium"],
    ["Poumon", "Biopsie"],
    "Critères",
    "Diagnostic de sarcoïdose : tableau clinico-radiologique compatible, granulome épithélioïde et gigantocellulaire sans nécrose caséeuse, et élimination des autres granulomatoses (tuberculose surtout, mycobactéries atypiques, bérylliose, médicaments) ; l’enzyme de conversion n’est ni sensible ni spécifique ; preuve histologique non requise dans un syndrome de Löfgren typique.",
    PNDS, saisie=unique("+Écarter tuberculose, champignons, béryllium", "Enzyme de conversion de l’angiotensine élevée", "Hypercalciurie des 24 heures", "Fixation intense au TEP-scanner")))
C(Carte("sarc-s3-lof1", "211-05", "maladies", "Syndrome de Löfgren : évolution", "unique", 2,
    "Syndrome de Löfgren : évolution habituelle ?",
    ["Guérison spontanée en quelques mois"],
    ["Sarcoïdose", "Pronostic"],
    "Évolution",
    "Formes fréquentes de la sarcoïdose : atteinte médiastino-pulmonaire avec adénopathies hilaires bilatérales et symétriques, souvent associées à des adénopathies latéro-trachéales droites ; syndrome de Löfgren (érythème noueux, adénopathies hilaires, arthrites des chevilles, fièvre) : l’évolution est spontanément favorable en quelques mois dans plus de 90 % des cas.",
    PNDS, saisie=unique("+Guérison spontanée en quelques mois", "Évolution fibrosante dans la majorité des cas en 2 ans", "Décès fréquent", "Chronicité constante")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-211-01", "211-04", "biologie", "Sarcoïdose", "unique", 5,
    "Sarcoïdose : quel dosage sérique est parfois élevé ?",
    ["ECA"],
    ["Peu spécifique", "Suivi"],
    "Biologie",
    "L’enzyme de conversion de l’angiotensine est élevée dans 60 % des cas : ni sensible ni spécifique.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+ECA", "Lipase", "ASAT", "Aldolase")))
C(Carte("v70-211-02", "211-05", "signes", "Sarcoïdose", "unique", 5,
    "Sarcoïdose : lésion violacée infiltrée du nez et des joues ?",
    ["Lupus pernio"],
    ["Chronique", "Atteinte ORL"],
    "Sémiologie",
    "Le lupus pernio accompagne les formes chroniques, notamment ORL.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Lupus pernio", "Vespertilio", "Rosacée", "Érysipèle")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-211-03", "211-10", "biologie", "Sarcoïdose", "unique", 6,
    "Sarcoïdose : que donne le test tuberculinique ?",
    ["Anergie"],
    ["Lymphopénie", "Repositivation suspecte"],
    "Exploration",
    "Un test qui redevient positif fait chercher une tuberculose.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Anergie", "Réaction > 15 mm", "Réaction bulleuse", "Virage récent")))
C(Carte("v70-211-04", "211-10", "mecanismes", "Sarcoïdose", "unique", 6,
    "Hypercalcémie de la sarcoïdose : quelle enzyme du granulome est en cause ?",
    ["1-alpha-hydroxylase"],
    ["Calcitriol", "PTH basse"],
    "Seuil",
    "Éviter soleil et vitamine D sans contrôle.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+1-alpha-hydroxylase", "Enzyme de conversion", "Phosphatase alcaline", "Lipase")))
C(Carte("v70-211-05", "211-11", "imagerie", "Sarcoïdose", "unique", 5,
    "Sarcoïdose radiologique de stade IV : que montre le cliché ?",
    ["Fibrose"],
    ["Lésions irréversibles", "Lobes supérieurs"],
    "Imagerie",
    "Stade I adénopathies, II mixte, III parenchyme seul.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Fibrose", "Cliché normal", "Adénopathies seules", "Miliaire")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-211-06", "211-04", "signes", "Sarcoïdose", "unique", 7,
    "Sarcoïdose : quelle anomalie du calcium est possible ?",
    ["Hypercalcémie"],
    ["Vitamine D activée par le granulome", "Éviter le soleil"],
    "Sémiologie",
    "Une hypercalciurie est encore plus fréquente.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Hypercalcémie", "Hypophosphatémie grave", "Hypocalciurie", "Aucune")))
C(Carte("v70-211-07", "211-04", "biologie", "Sarcoïdose", "unique", 7,
    "Lavage alvéolaire d’une sarcoïdose : quelles cellules dominent ?",
    ["Lymphocytes CD4"],
    ["Rapport CD4/CD8 élevé", "> 3,5"],
    "Biologie",
    "Le CD8 domine dans la pneumopathie d’hypersensibilité.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Lymphocytes CD4", "Cellules de Langerhans", "Éosinophiles", "Sidérophages")))
C(Carte("v70-211-08", "211-05", "sante-publique", "Sarcoïdose", "unique", 6,
    "Sarcoïdose : quelle part guérit sans traitement ?",
    ["≈ 2 sur 3"],
    ["Surveillance simple", "Moins de deux ans"],
    "Santé publique",
    "Les formes chroniques durent plus de cinq ans.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+≈ 2 sur 3", "≈ 1 sur 100", "≈ 1 sur 20", "Aucune")))
C(Carte("v70-211-09", "211-05", "complications", "Sarcoïdose", "unique", 7,
    "Sarcoïdose : quelle atteinte tue par trouble du rythme ?",
    ["Cardiaque"],
    ["Bloc auriculoventriculaire", "IRM ou TEP"],
    "Complication",
    "ECG annuel systématique.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Cardiaque", "Cutanée", "Oculaire", "Salivaire")))
C(Carte("v70-211-10", "211-08", "mecanismes", "Érythème noueux", "unique", 7,
    "Érythème noueux : quelle couche de la peau est enflammée ?",
    ["Hypoderme"],
    ["Atteinte profonde", "Pas de vascularite"],
    "Mécanisme",
    "La biopsie est inutile si l’aspect est typique.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Hypoderme", "Épiderme", "Derme superficiel", "Couche cornée")))
C(Carte("v70-211-11", "211-08", "etiologies", "Érythème noueux", "unique", 7,
    "Érythème noueux, aphtes buccaux et génitaux : quelle maladie ?",
    ["Behçet"],
    ["Uvéite", "Hypersensibilité au point de piqûre"],
    "Étiologie",
    "HLA-B51 est un marqueur associé.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Behçet", "Lupus", "Psoriasis", "Kawasaki")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-211-12", "211-09", "etiologies", "Granulomatose", "unique", 7,
    "Granulomes hépatiques d’un fermier fébrile : quelle zoonose ?",
    ["Fièvre Q"],
    ["En anneau, « doughnut »", "Mises bas"],
    "Étiologie",
    "Coxiella burnetii.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Fièvre Q", "Lyme", "Leptospirose", "Echinococcose")))
C(Carte("v70-211-13", "211-09", "etiologies", "Granulomatose", "unique", 7,
    "Éleveur d’oiseaux, granulomes pulmonaires mal formés : quelle maladie ?",
    ["Pneumopathie d’hypersensibilité"],
    ["Précipitines", "Bronchiolite granulomateuse"],
    "Étiologie",
    "Éviction de l’antigène.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Pneumopathie d’hypersensibilité", "Bérylliose", "Asbestose", "Granulomatose éosinophilique")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-211-14", "211-03", "mecanismes", "Sarcoïdose", "unique", 7,
    "Granulome sarcoïdosique : qu’observe-t-on au centre ?",
    ["Cellules épithélioïdes"],
    ["Macrophages transformés", "Pas de nécrose caséeuse"],
    "Mécanisme",
    "Couronne lymphocytaire.",
    ("Crouser ED et al. Diagnosis and detection of sarcoidosis. An official ATS clinical practice guideline. Am J Respir Crit Care Med 2020;201:e26-51", "https://doi.org/10.1164/rccm.202002-0251ST"), saisie=unique("+Cellules épithélioïdes", "Polynucléaires altérés", "Plasmocytes", "Éosinophiles")))
C(Carte("v70-211-15", "211-09", "etiologies", "Granulomatoses", "unique", 7,
    "Granulomatose pulmonaire d’un ouvrier de l’aéronautique : quel métal ?",
    ["Béryllium"],
    ["Test de prolifération lymphocytaire", "Mime la sarcoïdose"],
    "Étiologie",
    "Prothésistes dentaires aussi.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Béryllium", "Aluminium", "Cuivre", "Argent")))
C(Carte("v71-211-01", "211-13", "seuils", "Suivi de la sarcoïdose", "unique", 8,
    "Sarcoïdose : quelle baisse de la CVF traduit une aggravation ?",
    ["10 %"],
    ["Suivi fonctionnel", "DLCO : 15 %"],
    "Seuil",
    "En dessous, l’écart peut venir de la variabilité de la mesure. La DLCO doit baisser de 15 %.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+10 %", "1 %", "2 %", "50 %")))
C(Carte("v71-211-02", "211-13", "complications", "Sarcoïdose évoluée", "unique", 8,
    "Sarcoïdose fibreuse, DLCO effondrée : quelle complication vasculaire chercher ?",
    ["Hypertension pulmonaire"],
    ["Dyspnée disproportionnée", "Échocardiographie"],
    "Complication",
    "Une DLCO très basse par rapport aux volumes oriente vers les vaisseaux. L’échographie cardiaque la dépiste.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Hypertension pulmonaire", "Anévrisme aortique", "Thrombose cave", "Artérite temporale")))
C(Carte("v71-211-03", "211-13", "biologie", "Suivre la fonction", "unique", 7,
    "Sarcoïdose pulmonaire : quel paramètre perd 10 % quand la maladie progresse ?",
    ["CVF"],
    ["Trouble restrictif", "Tous les 3 à 6 mois"],
    "Paramètre",
    "Une baisse de 15 % de la DLCO a la même signification.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+CVF", "VEMS sur CVF", "Débit de pointe", "PaCO2")))
C(Carte("v71-211-04", "211-13", "complications", "Vaisseaux du poumon", "unique", 7,
    "Sarcoïdose stade IV, syncope d’effort, éclat de B2 : quelle complication ?",
    ["Hypertension pulmonaire"],
    ["DLCO effondrée", "Échocardiographie"],
    "Complication",
    "On la confirme par cathétérisme droit. Elle aggrave nettement le pronostic.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Hypertension pulmonaire", "Embolie graisseuse", "Péricardite", "Coarctation")))
C(Carte("v71-211-05", "211-10", "signes", "Peau muette", "unique", 6,
    "Tuberculine négative chez un vacciné par le BCG, ganglions des hiles : que traduit-elle ?",
    ["Anergie"],
    ["Sarcoïdose", "Lymphocytes retenus dans les granulomes"],
    "État",
    "Les lymphocytes sont attirés dans les organes. Un test devenu positif fait chercher une tuberculose.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Anergie", "Allergie", "Tuberculose active", "Erreur d’injection")))
C(Carte("v71-211-06", "211-10", "mecanismes", "Vitamine D activée", "unique", 8,
    "Granulomes et calcium élevé : quelle vitamine y est activée en excès ?",
    ["Vitamine D"],
    ["1-alpha-hydroxylase", "Éviter le soleil"],
    "Vitamine",
    "Le macrophage fabrique du calcitriol. Soleil et compléments aggravent l’hypercalcémie.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Vitamine D", "Vitamine K", "Vitamine C", "Vitamine B1")))
C(Carte("v71-211-07", "211-13", "seuils", "Souffle qui baisse", "unique", 7,
    "Quel pourcentage de CVF perdu signe une aggravation de la sarcoïdose ?",
    ["10 %"],
    ["Ou 15 % de DLCO", "Tous les trois à six mois"],
    "Pourcentage",
    "On compare toujours avec le meilleur chiffre antérieur.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+10 %", "1 %", "3 %", "50 %")))
C(Carte("v71-211-08", "211-13", "imagerie", "Paramètre suivi", "unique", 5,
    "Quel volume respiratoire suit-on au cours d’une sarcoïdose ?",
    ["CVF"],
    ["Avec la DLCO", "Syndrome restrictif"],
    "Volume",
    "La radiographie seule ne reflète pas la fonction.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+CVF", "Volume résiduel", "Espace mort", "Débit de pointe")))
C(Carte("v71-211-09", "211-05", "maladies", "Trio de Löfgren", "unique", 5,
    "Érythème noueux, ganglions des hiles et chevilles gonflées : quel syndrome ?",
    ["Löfgren"],
    ["Sarcoïdose aiguë", "Pas de biopsie"],
    "Syndrome",
    "Il guérit seul neuf fois sur dix.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Löfgren", "Heerfordt", "Sjögren", "Felty")))
C(Carte("v71-211-10", "211-05", "signes", "Ganglions de la sarcoïdose", "unique", 4,
    "Comment se répartissent les ganglions médiastinaux de la sarcoïdose ?",
    ["Hilaires bilatéraux symétriques"],
    ["Non compressifs", "Paratrachéal droit aussi"],
    "Répartition",
    "Asymétriques ou compressifs : penser à un lymphome ou à une tuberculose.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Hilaires bilatéraux symétriques", "Unilatéraux", "Compressifs", "Sus-claviculaires isolés")))
C(Carte("v71-211-11", "211-05", "signes", "Nez violet", "unique", 6,
    "Comment s’appelle la plaque violacée du nez dans la sarcoïdose ?",
    ["Lupus pernio"],
    ["Froide, infiltrée", "Forme chronique"],
    "Nom",
    "Elle annonce une maladie longue et une atteinte ORL.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Lupus pernio", "Lupus discoïde", "Rosacée", "Rhinophyma")))
C(Carte("v71-211-12", "211-05", "sante-publique", "Guérir seule", "unique", 5,
    "Quel pronostic spontané annoncer à un patient atteint de sarcoïdose ?",
    ["2 sur 3"],
    ["En deux ans environ", "Surveillance"],
    "Part",
    "On ne traite donc que les atteintes gênantes ou menaçantes.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+2 sur 3", "1 sur 20", "1 sur 10", "9 sur 10")))
C(Carte("v71-211-13", "211-05", "complications", "Granulome mortel", "unique", 5,
    "Quel organe atteint par la sarcoïdose fait craindre une mort subite ?",
    ["Cœur"],
    ["Bloc, tachycardie ventriculaire", "IRM, TEP"],
    "Organe",
    "Un ECG se fait à toute sarcoïdose ; on implante parfois un défibrillateur.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Cœur", "Œil", "Peau", "Foie")))
C(Carte("v71-211-14", "211-05", "signes", "Durée du Löfgren", "unique", 5,
    "Quel pronostic a la sarcoïdose qui débute par un érythème noueux ?",
    ["Guérison spontanée"],
    ["Quelques mois", "Colchicine ou AINS"],
    "Évolution",
    "Une récidive est rare. On surveille par la clinique et la radiographie.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Guérison spontanée", "Fibrose pulmonaire", "Passage à la chronicité", "Insuffisance rénale")))
C(Carte("v71-211-15", "211-10", "mecanismes", "Vitamine et granulome", "unique", 7,
    "Quelle vitamine ne faut-il pas donner sans dosage dans la sarcoïdose ?",
    ["Vitamine D"],
    ["Hypercalcémie", "Soleil aussi"],
    "Vitamine",
    "Le granulome la transforme en calcitriol sans contrôle.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Vitamine D", "Vitamine C", "Vitamine K", "Vitamine B12")))
C(Carte("v71-211-16", "211-10", "biologie", "Enzyme du granulome", "unique", 7,
    "Quelle enzyme active la vitamine D dans les macrophages sarcoïdiens ?",
    ["1-alpha-hydroxylase"],
    ["Non freinée par la PTH", "Calcitriol haut"],
    "Enzyme",
    "Les corticoïdes la freinent en quelques jours.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+1-alpha-hydroxylase", "Lactate déshydrogénase", "Enzyme de conversion", "Lipase")))
C(Carte("v71-211-17", "211-10", "biologie", "Électrophorèse", "unique", 6,
    "Quelle anomalie des protéines du sang accompagne la sarcoïdose ?",
    ["Hypergammaglobulinémie polyclonale"],
    ["Lymphopénie associée", "Non spécifique"],
    "Anomalie",
    "L’activité cutanée faible à la tuberculine complète le tableau.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Hypergammaglobulinémie polyclonale", "Pic monoclonal", "Hypogammaglobulinémie", "Hypoalbuminémie profonde")))
C(Carte("v71-211-18", "211-05", "imagerie", "D’un seul côté", "unique", 4,
    "Quel aspect des ganglions du médiastin remet en cause une sarcoïdose ?",
    ["Adénopathie unilatérale compressive"],
    ["Lymphome ou tuberculose à éliminer", "Biopsie"],
    "Aspect",
    "Les formes typiques ne compriment pas.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Adénopathie unilatérale compressive", "Adénopathies hilaires bilatérales symétriques", "Calcifications en coquille d’œuf", "Ganglions médiastinaux non compressifs")))
C(Carte("v71-211-19", "211-05", "complications", "Syncope et granulomes", "unique", 5,
    "Quel organe touché par la sarcoïdose expose à la mort subite ?",
    ["Cardiaque"],
    ["BAV du sujet jeune", "IRM et TEP"],
    "Atteinte",
    "Un ECG est fait chez tout patient au diagnostic.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Cardiaque", "Cutanée", "Hépatique", "Ganglionnaire")))
C(Carte("v71-211-20", "211-07", "maladies", "Un ganglion ramolli", "unique", 1,
    "Ganglion cervical, cellules géantes et caséum : quelle maladie traiter ?",
    ["Tuberculose"],
    ["Culture sur milieu spécial", "Déclaration"],
    "Maladie",
    "Elle est à déclarer à l’ARS.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Tuberculose", "Sarcoïdose", "Lymphome", "Maladie des griffes du chat")))
C(Carte("v71-211-21", "211-07", "signes", "Un centre comme du fromage", "unique", 2,
    "Sarcoïdose ou tuberculose : quel détail du granulome oriente vers le bacille ?",
    ["Nécrose caséeuse"],
    ["Centre blanchâtre", "Cellules épithélioïdes"],
    "Aspect",
    "Elle est absente d’un granulome de sarcoïdose.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Nécrose caséeuse", "Fibrose périphérique", "Éosinophiles nombreux", "Calcium intracellulaire")))
C(Carte("v71-211-22", "211-01", "signes", "Hiles et poumons", "unique", 1,
    "Sarcoïdose : quel territoire est touché dans neuf cas sur dix ?",
    ["Médiastinopulmonaire"],
    ["Adénopathies hilaires", "Souvent asymptomatique"],
    "Territoire",
    "Il est atteint chez neuf patients sur dix.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Médiastinopulmonaire", "Cutané isolé", "Neurologique", "Rénal")))
C(Carte("v71-211-23", "211-06", "biologie", "Trop de calcium dans les urines", "unique", 2,
    "Granulomes producteurs de vitamine D active : quelle anomalie urinaire est la plus fréquente ?",
    ["Hypercalciurie"],
    ["Calculs possibles", "Éviter vitamine D et soleil"],
    "Anomalie",
    "Elle précède souvent l’élévation du calcium sanguin.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Hypercalciurie", "Protéinurie massive", "Glycosurie", "Myoglobinurie")))
C(Carte("v71-211-24", "211-06", "complications", "Une soif sans sucre", "unique", 3,
    "Granulomatose des poumons, dix litres d’urine par jour, glycémie normale : quel territoire est infiltré ?",
    ["Hypothalamo-hypophysaire"],
    ["IRM de la selle", "Déficits antérieurs associés"],
    "Territoire",
    "On cherche aussi un déficit antéhypophysaire.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Hypothalamo-hypophysaire", "Surrénalien", "Parathyroïdien", "Pancréatique")))
C(Carte("v71-211-25", "211-09", "maladies", "Le poumon du colombophile", "unique", 2,
    "Lymphocytose alvéolaire à CD8, pigeons à la maison : quelle granulomatose non sarcoïdosique ?",
    ["Pneumopathie d’hypersensibilité"],
    ["Précipitines", "Éviction de l’antigène"],
    "Maladie",
    "L’éviction de l’antigène est le vrai traitement.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Pneumopathie d’hypersensibilité", "Granulomatose avec polyangéite", "Silicose", "Tuberculose miliaire")))
C(Carte("v71-211-26", "211-09", "maladies", "Un anneau autour d’un vide", "unique", 3,
    "Granulome hépatique « en anneau », contact avec des chèvres : quelle maladie ?",
    ["Fièvre Q"],
    ["Coxiella burnetii", "Doxycycline"],
    "Maladie",
    "L’endocardite en est la forme chronique redoutée.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Fièvre Q", "Maladie de Lyme", "Tularémie", "Psittacose")))
C(Carte("v71-211-27", "211-09", "etiologies", "Un alliage pour fusées", "unique", 3,
    "Tableau de sarcoïdose chez un soudeur d’alliages légers, test lymphocytaire positif : quel métal ?",
    ["Béryllium"],
    ["Maladie professionnelle", "Test de prolifération lymphocytaire"],
    "Métal",
    "C’est une maladie professionnelle indemnisable.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Béryllium", "Mercure", "Plomb", "Fer")))
C(Carte("v71-211-28", "211-04", "signes", "Une pelote sans trou", "unique", 1,
    "Biopsie bronchique d’une sarcoïdose : quelle lésion lire ?",
    ["Granulome épithélioïde sans nécrose"],
    ["Cellules géantes", "Colorations de BAAR négatives"],
    "Lésion",
    "La nécrose fait d’abord chercher une tuberculose.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Granulome épithélioïde sans nécrose", "Nécrose caséeuse", "Vascularite leucocytoclasique", "Dépôts amyloïdes")))
C(Carte("v71-211-29", "211-04", "etiologies", "Le grand imitateur", "unique", 1,
    "Granulomes à la biopsie : quelle infection écarter avant les corticoïdes ?",
    ["Tuberculose"],
    ["IGRA", "Culture sur milieu de Löwenstein"],
    "Infection",
    "Lymphome et maladie de Crohn donnent aussi des granulomes.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Tuberculose", "Grippe", "Varicelle", "Pneumocystose")))
C(Carte("v71-211-30", "211-04", "biologie", "Le granulome fait de la vitamine D", "unique", 2,
    "Vacances au soleil, puis soif et constipation dans une sarcoïdose : quelle anomalie ?",
    ["Hypercalcémie"],
    ["1,25-OH-vitamine D haute", "PTH basse"],
    "Anomalie",
    "On évite les suppléments de vitamine D sans contrôle.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Hypercalcémie", "Hypokaliémie", "Hyponatrémie", "Hypoglycémie")))
C(Carte("v71-211-31", "211-04", "prises-en-charge", "Un petit geste dans la lèvre", "unique", 2,
    "Sarcoïdose suspectée, ni peau ni ganglion à biopsier : que prélever sous anesthésie locale ?",
    ["Glandes salivaires accessoires"],
    ["Face interne de la lèvre", "Avant la bronchoscopie"],
    "Site",
    "Le rendement est d’environ un tiers des cas.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Glandes salivaires accessoires", "Médiastin par sternotomie", "Foie par laparotomie", "Rein")))
C(Carte("v71-211-32", "211-04", "biologie", "Le lavage raconte", "unique", 2,
    "LBA à 45 % d’une même population dans une sarcoïdose : laquelle ?",
    ["Lymphocytes CD4"],
    ["Rapport supérieur à 3,5", "Fibroscopie"],
    "Cellules",
    "Une pneumopathie d’hypersensibilité montre plutôt des CD8.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Lymphocytes CD4", "Neutrophiles", "Éosinophiles", "Mastocytes")))
C(Carte("v71-211-33", "211-10", "biologie", "Normale, et alors ?", "unique", 2,
    "Sarcoïdose : quel dosage peut être normal malgré la maladie ?",
    ["L’enzyme de conversion"],
    ["Peu sensible", "Peu spécifique"],
    "Dosage",
    "Le diagnostic repose sur l’histologie.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+L’enzyme de conversion", "La troponine", "L’hémoglobine glyquée", "Le PSA")))
C(Carte("v71-211-34", "211-10", "mecanismes", "Le soleil lui réussit mal", "unique", 3,
    "Sarcoïdose et hypercalcémie : que produisent les granulomes ?",
    ["Du calcitriol"],
    ["1-alpha-hydroxylase", "Exposition solaire"],
    "Substance",
    "Vitamine D et soleil sont donc déconseillés.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Du calcitriol", "De la calcitonine", "De la PTH", "De la rénine")))
C(Carte("v71-211-35", "211-08", "mecanismes", "Sous la peau", "unique", 6,
    "Panniculite septale : quel compartiment cutané est atteint ?",
    ["L’hypoderme"],
    ["Nouures", "Sans ulcération"],
    "Compartiment",
    "La guérison se fait sans cicatrice.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+L’hypoderme", "L’épiderme", "La jonction dermo-épidermique", "La couche cornée")))
C(Carte("v71-211-36", "211-08", "maladies", "La route de la soie", "unique", 7,
    "Bipolarité aphteuse et nouures chez un homme turc : quelle maladie ?",
    ["La maladie de Behçet"],
    ["HLA-B51", "Hyperréactivité cutanée"],
    "Maladie",
    "Uvéite et thromboses veineuses en font la gravité.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+La maladie de Behçet", "La maladie de Crohn", "Le syndrome de Sweet", "La maladie de Whipple")))
C(Carte("v71-211-37", "211-08", "signes", "Des bleus sans coup", "unique", 6,
    "Dermo-hypodermite nodulaire qui passe du rouge au jaune-vert : quel diagnostic ?",
    ["Un érythème noueux"],
    ["Trois semaines", "Fièvre"],
    "Diagnostic",
    "Streptocoque et sarcoïdose en sont les causes classiques.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Un érythème noueux", "Un purpura vasculaire", "Un lymphome cutané", "Une gomme syphilitique")))
C(Carte("v71-211-38", "211-08", "signes", "Devant plutôt que derrière", "unique", 6,
    "Boules rouges symétriques de l’érythème noueux : où les chercher ?",
    ["Aux faces d’extension des jambes"],
    ["Tibias", "Bilatéral"],
    "Siège",
    "Au mollet, on pense à l’érythème induré de Bazin.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Aux faces d’extension des jambes", "Aux paumes", "Au cuir chevelu", "Aux plis inguinaux")))
C(Carte("v71-211-39", "211-04", "biologie", "Un diagnostic par élimination", "unique", 6,
    "Diagnostic de sarcoïdose : que faut-il exclure devant les nodules épithélioïdes ?",
    ["Les autres granulomatoses"],
    ["Tuberculose et béryllium", "Biopsie"],
    "À exclure",
    "L’enzyme de conversion élevée ne suffit pas.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Les autres granulomatoses", "Les autres anémies", "Les autres arthrites", "Les autres bronchites")))
C(Carte("v71-211-40", "211-11", "complications", "Trop tard pour guérir", "unique", 5,
    "Sarcoïdose pulmonaire : quelle évolution est irréversible ?",
    ["Fibrose"],
    ["Rétraction vers le haut", "Hypertension pulmonaire"],
    "Évolution",
    "Les corticoïdes n’y changent plus rien.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Fibrose", "Adénopathie", "Micronodulation", "Alvéolite")))
C(Carte("v71-211-41", "211-11", "imagerie", "Un cliché et des chevilles", "unique", 4,
    "Syndrome de Löfgren, stade I : quel aspect radiologique ?",
    ["Adénopathies hilaires seules"],
    ["Bilatérales et symétriques", "Poumons clairs"],
    "Aspect",
    "Ce stade guérit seul dans la majorité des cas.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 211, sarcoïdose", "https://cep.splf.fr"), saisie=unique("+Adénopathies hilaires seules", "Cliché normal", "Parenchyme seul atteint", "Fibrose rétractile")))
C(Carte("v71-211-42", "211-03", "mecanismes", "Autour des géantes", "unique", 6,
    "Sarcoïdose : quelles cellules dérivées des macrophages entourent les géantes ?",
    ["Cellules épithélioïdes"],
    ["Sans nécrose caséeuse", "Couronne lymphocytaire"],
    "Cellules",
    "Le même granulome avec caséum évoque la tuberculose.",
    ("Crouser ED et al. Diagnosis and detection of sarcoidosis. An official ATS clinical practice guideline. Am J Respir Crit Care Med 2020;201:e26-51", "https://doi.org/10.1164/rccm.202002-0251ST"), saisie=unique("+Cellules épithélioïdes", "Cellules de Langerhans", "Cellules de Reed-Sternberg", "Cellules mastocytaires")))
C(Carte("v71-211-43", "211-01", "maladies", "Un caséum au milieu", "unique", 3,
    "Ganglion à nécrose caséeuse : quelle maladie, et non une sarcoïdose ?",
    ["La tuberculose"],
    ["Culture sur milieu spécial", "PCR"],
    "Maladie",
    "Le granulome de la sarcoïdose n’a pas de nécrose caséeuse.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+La tuberculose", "La maladie de Crohn", "La toxoplasmose", "Le lymphome de Hodgkin")))
C(Carte("v71-211-44", "211-01", "imagerie", "De part et d’autre des hiles", "unique", 3,
    "Syndrome de Löfgren : que montre la radiographie du thorax ?",
    ["Des adénopathies hilaires bilatérales"],
    ["Érythème noueux", "Chevilles douloureuses"],
    "Image",
    "Ce tableau guérit spontanément le plus souvent.",
    ("HAS · PNDS sarcoïdose, 2019", "https://www.has-sante.fr"), saisie=unique("+Des adénopathies hilaires bilatérales", "Une caverne apicale", "Une miliaire", "Un épanchement unilatéral")))
