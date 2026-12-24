"""Item 291 · Cancer : cancérogenèse, oncogénétique."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

ONCO = ("Collège national des enseignants de cancérologie (CNEC) · Référentiel d’oncologie, item 291", "https://www.e-cancer.fr")
HW = ("Hanahan D. Hallmarks of cancer: new dimensions. Cancer Discov 2022;12:31-46", "https://doi.org/10.1158/2159-8290.CD-21-1059")
INCA = ("INCa · Oncogénétique et prédispositions héréditaires ; cancers professionnels", "https://www.e-cancer.fr")
INRS = ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr")

LOT = Lot(items=[291], theme={291: "prevention"}, icone={291: "onco"}, etiquette={291: "Cancérogenèse"})
C = LOT.cartes.append

C(Carte("cgen-histoire", "291-01", "mecanismes", "Histoire naturelle d’un cancer", "order", 1,
    "Classe les étapes de l’histoire naturelle d’un carcinome.",
    ["Initiation, promotion, dysplasie, carcinome in situ, carcinome invasif, métastases"],
    ["Membrane basale", "Latence"],
    "Histoire naturelle",
    "La cancérogenèse est un processus long (souvent plusieurs décennies) et multi-étapes : initiation (lésion irréversible de l’ADN par un agent mutagène), promotion (prolifération clonale favorisée par des facteurs non mutagènes), progression : dysplasie de bas puis de haut grade, carcinome in situ (membrane basale intacte), carcinome invasif (franchissement de la membrane basale), extension locorégionale (lymphatique, ganglions) puis à distance (métastases par voie hématogène). Cette longue phase préclinique justifie le dépistage.",
    ONCO, saisie=ordre("Initiation par une mutation", "Promotion et prolifération clonale", "Dysplasie", "Carcinome in situ", "Carcinome invasif", "Métastases")))
C(Carte("cgen-constit-tumoral", "291-02", "methodologie", "Analyse constitutionnelle ou tumorale", "sort", 2,
    "Range chaque caractéristique : analyse constitutionnelle ou analyse tumorale ?",
    ["Constitutionnelle : germinale, sang, héréditaire, consentement écrit ; tumorale : somatique, théranostique"],
    ["Germinale", "Somatique"],
    "Approches génétiques",
    "Analyse constitutionnelle (germinale) : réalisée sur l’ADN des cellules normales (sang, salive), recherche une variation présente dans toutes les cellules et transmissible (prédisposition héréditaire) ; consultation d’oncogénétique, consentement écrit, information de la parentèle. Analyse tumorale (somatique) : réalisée sur l’ADN de la tumeur, recherche les altérations acquises de la tumeur, à visée diagnostique, pronostique et surtout théranostique (EGFR, KRAS, BRAF, HER2, MSI). Une altération trouvée dans la tumeur peut parfois révéler une variation constitutionnelle (BRCA).",
    INCA, saisie=tri("Analyse constitutionnelle", "Analyse tumorale", a=["ADN extrait du sang", "Prédisposition transmissible", "Consentement écrit et information de la parentèle"], b=["ADN extrait de la tumeur", "Recherche d’une mutation EGFR pour choisir un traitement", "Altérations acquises"])))
C(Carte("cgen-sporadique", "291-03", "etiologies", "Cancers sporadiques et facteurs de risque", "multi", 2,
    "Facteurs de risque de cancers sporadiques ?",
    ["Âge, tabac, alcool, UV, infections oncogènes, obésité, expositions professionnelles"],
    ["Mutations somatiques", "Évitables"],
    "Cancers sporadiques",
    "Les cancers sporadiques (la grande majorité) résultent de l’accumulation de mutations somatiques au cours de la vie, sous l’effet de l’âge (erreurs de réplication) et de facteurs environnementaux : tabac (premier facteur évitable), alcool, alimentation et surpoids, sédentarité, UV, infections oncogènes (HPV, VHB, VHC, Helicobacter pylori, EBV), rayonnements ionisants, expositions professionnelles, pollution, certains traitements (hormones, immunosuppresseurs). Environ 40 % des cancers seraient attribuables à des facteurs évitables.",
    ONCO, saisie=multiple("+Tabac", "+Infection chronique par HPV", "+Obésité", "+Rayonnements ultraviolets", "Groupe sanguin O", "Vaccination contre l’hépatite B")))
C(Carte("cgen-hallmarks", "291-04", "mecanismes", "Caractéristiques des cellules cancéreuses", "multi", 2,
    "Propriétés acquises des cellules cancéreuses ?",
    ["Prolifération autonome, échappement à l’apoptose, immortalité, angiogenèse, invasion, échappement immunitaire"],
    ["Hanahan et Weinberg", "Immortalité réplicative"],
    "Biologie tumorale",
    "Les caractéristiques des cellules cancéreuses (Hanahan et Weinberg) : autosuffisance en signaux de prolifération, insensibilité aux signaux antiprolifératifs, résistance à l’apoptose, potentiel réplicatif illimité (réactivation de la télomérase), angiogenèse, invasion et capacité métastatique, reprogrammation du métabolisme énergétique (effet Warburg), échappement au système immunitaire ; favorisées par l’instabilité génomique et l’inflammation.",
    HW, saisie=multiple("+Résistance à l’apoptose", "+Réactivation de la télomérase", "+Angiogenèse", "+Échappement immunitaire", "Inhibition de contact conservée", "Dépendance stricte aux facteurs de croissance")))
C(Carte("cgen-oncogene", "291-05", "mecanismes", "Oncogène et gène suppresseur de tumeur", "match", 2,
    "Gènes et cancer : associe chaque notion à sa définition.",
    ["Oncogène : gain de fonction, un allèle suffit ; suppresseur : perte de fonction des deux allèles"],
    ["Knudson", "Deux coups"],
    "Oncogènes",
    "Un oncogène dérive d’un proto-oncogène qui favorise normalement la prolifération ; son activation (mutation activatrice, amplification, translocation) est un gain de fonction dominant : l’altération d’un seul allèle suffit (KRAS, BRAF, HER2 amplifié, MYC, BCR-ABL). Un gène suppresseur de tumeur freine la prolifération ou répare l’ADN ; sa perte de fonction est récessive au niveau cellulaire : les deux allèles doivent être inactivés (théorie des deux coups de Knudson : TP53, RB1, APC, BRCA1, BRCA2). Dans les prédispositions héréditaires, le premier coup est constitutionnel.",
    ONCO, saisie=appariement(("Oncogène", "Gain de fonction, un allèle suffit"), ("Gène suppresseur de tumeur", "Perte de fonction des deux allèles"), ("Théorie de Knudson", "Deux événements successifs"), ("Exemple d’oncogène", "KRAS"))))
C(Carte("cgen-heterogeneite", "291-06", "mecanismes", "Hétérogénéité tumorale", "truefalse", 3,
    "Hétérogénéité tumorale : vrai ou faux ?",
    ["Sous-clones différents dans une même tumeur et dans le temps ; source de résistance"],
    ["Intratumorale", "Biopsie liquide"],
    "Hétérogénéité",
    "L’hétérogénéité tumorale désigne la diversité génétique et phénotypique des cellules cancéreuses : entre patients atteints du même cancer (intertumorale), au sein d’une même tumeur (sous-clones), entre tumeur primitive et métastases, et au cours du temps sous la pression des traitements (sélection de clones résistants). Elle explique les résistances, et limite la représentativité d’une seule biopsie (intérêt de rebiopsier et de la biopsie liquide sur l’ADN tumoral circulant).",
    HW, saisie=vrai_faux("V Une tumeur contient plusieurs sous-clones | Une tumeur est formée d’un clone homogène", "V Les traitements sélectionnent des clones résistants | Les traitements éliminent les clones résistants", "F Les cellules d’une tumeur sont génétiquement identiques | Les cellules d’une tumeur sont génétiquement hétérogènes", "V Les métastases peuvent différer de la tumeur primitive | Les métastases sont identiques à la tumeur primitive")))
C(Carte("cgen-familial", "291-07", "methodologie", "Sporadique, familial ou héréditaire", "match", 1,
    "Associe chaque type de cancer à sa définition.",
    ["Sporadique : sans contexte ; familial : agrégation sans mutation identifiée ; syndrome : mutation germinale"],
    ["5 à 10 %", "Autosomique dominant"],
    "Définitions",
    "Cancer sporadique : survenant sans contexte familial particulier, lié à des altérations somatiques (la grande majorité). Cancer familial : agrégation de cas dans une famille plus fréquente que le hasard, sans mutation germinale identifiée (facteurs génétiques de faible pénétrance et environnement partagés). Syndrome de prédisposition héréditaire : mutation constitutionnelle d’un gène majeur (BRCA1/2, gènes MMR du syndrome de Lynch, APC, TP53), transmise le plus souvent sur le mode autosomique dominant, environ 5 à 10 % des cancers ; évoqué devant un âge jeune, des cancers multiples ou une histoire familiale chargée.",
    INCA, saisie=appariement(("Cancer sporadique", "Altérations somatiques sans contexte familial"), ("Cancer familial", "Agrégation familiale sans mutation identifiée"), ("Syndrome de prédisposition", "Mutation constitutionnelle d’un gène majeur"))))
C(Carte("cgen-sein-ovaire", "291-08", "prises-en-charge", "Suspecter un syndrome sein-ovaire", "multi", 2,
    "Situations faisant suspecter un syndrome sein-ovaire héréditaire ?",
    ["Cancer de l’ovaire, cancer du sein jeune ou triple négatif, cancer du sein chez l’homme, cas familiaux"],
    ["Gènes de réparation", "Oncogénétique"],
    "Sein-ovaire",
    "Une consultation d’oncogénétique est indiquée devant : cancer de l’ovaire (épithélial non mucineux) quel que soit l’âge, cancer du sein avant 36 ans environ, cancer du sein triple négatif avant 60 ans environ, cancer du sein bilatéral ou multiple, cancer du sein chez un homme, cancer du sein et de l’ovaire chez la même femme, plusieurs cas de cancers du sein ou de l’ovaire dans la même branche familiale (score d’Eisinger ≥ 3), mutation BRCA connue dans la famille, ainsi que certains cancers du pancréas ou de la prostate métastatiques. Gènes principaux : BRCA1, BRCA2, PALB2.",
    INCA, saisie=multiple("+Cancer de l’ovaire séreux à 55 ans", "+Cancer du sein chez un homme", "+Cancer du sein triple négatif à 38 ans", "+Mutation BRCA2 connue chez une sœur", "Cancer du sein hormonosensible à 78 ans sans antécédent", "Kyste ovarien fonctionnel")))
C(Carte("cgen-lynch", "291-09", "prises-en-charge", "Suspecter un syndrome de Lynch", "multi", 2,
    "Situations faisant suspecter un syndrome de Lynch ?",
    ["Tumeur MSI, cancer colorectal ou de l’endomètre jeune, cancers du spectre multiples, critères d’Amsterdam"],
    ["Gènes MMR", "3-2-1"],
    "Lynch",
    "Le syndrome de Lynch (mutation constitutionnelle d’un gène MMR : MLH1, MSH2, MSH6, PMS2 ; autosomique dominant) est évoqué devant : tumeur avec instabilité microsatellitaire ou perte d’expression d’une protéine MMR (hors hyperméthylation de MLH1), cancer colorectal ou de l’endomètre avant 50-60 ans, cancers multiples du spectre (côlon, endomètre, ovaire, intestin grêle, voies urinaires hautes, voies biliaires, estomac), critères d’Amsterdam (au moins 3 apparentés atteints, sur 2 générations, dont un avant 50 ans). Le statut MMR est recherché sur tout cancer colorectal et de l’endomètre.",
    INCA, saisie=multiple("+Cancer colorectal MSI à 42 ans", "+Cancer de l’endomètre à 48 ans", "+Tumeur de la voie excrétrice et cancer colique chez la même personne", "+Trois apparentés atteints sur deux générations", "Cancer du poumon chez un fumeur de 70 ans", "Polype hyperplasique isolé")))
C(Carte("cgen-paf", "291-10", "maladies", "Polypose adénomateuse familiale : définition", "single", 2,
    "Définition de la polypose adénomateuse familiale ?",
    ["Mutation APC, des centaines d’adénomes colorectaux"],
    ["Autosomique dominant", "Colectomie"],
    "PAF",
    "La polypose adénomateuse familiale est un syndrome de prédisposition lié à une mutation constitutionnelle du gène suppresseur de tumeur APC, autosomique dominant : développement dès l’adolescence de centaines à milliers d’adénomes colorectaux, avec un risque de cancer colorectal proche de 100 % avant 40-50 ans sans colectomie prophylactique. Manifestations associées : adénomes duodénaux, tumeurs desmoïdes, hypertrophie de l’épithélium pigmentaire rétinien. Forme atténuée avec moins de 100 polypes.",
    INCA, saisie=unique("+APC, centaines d’adénomes", "BRCA1, cancers du sein", "MLH1, tumeurs MSI", "PTEN, polypose hamartomateuse")))
C(Carte("cgen-anomalies", "291-11", "mecanismes", "Principales anomalies génétiques des cancers", "match", 3,
    "Associe chaque anomalie génétique à son exemple.",
    ["Translocation : BCR-ABL ; amplification : HER2 ; mutation ponctuelle : KRAS ; épigénétique : méthylation de MLH1"],
    ["Instabilité", "Thérapies ciblées"],
    "Anomalies génétiques",
    "Altérations des cancers : mutations ponctuelles (KRAS, BRAF V600E, EGFR, TP53), amplifications géniques (HER2 dans le cancer du sein, MYC), délétions (perte de CDKN2A), translocations créant un gène de fusion (BCR-ABL de la leucémie myéloïde chronique, ALK du cancer bronchique), anomalies épigénétiques (hyperméthylation du promoteur de MLH1), instabilité microsatellitaire (déficit MMR) ou chromosomique (aneuploïdie). Plusieurs sont des cibles thérapeutiques (imatinib, trastuzumab, inhibiteurs d’EGFR ou d’ALK).",
    ONCO, saisie=appariement(("Translocation", "BCR-ABL"), ("Amplification", "HER2"), ("Mutation ponctuelle", "KRAS"), ("Anomalie épigénétique", "Hyperméthylation de MLH1"))))
C(Carte("cgen-pro-general", "291-12", "sante-publique", "Généralités sur les cancers professionnels", "truefalse", 1,
    "Cancers professionnels : vrai ou faux ?",
    ["Latence longue, cliniquement identiques, sous-déclarés ; rechercher le parcours professionnel"],
    ["Curriculum laboris", "Tableaux"],
    "Cancers professionnels",
    "Les cancers professionnels ne se distinguent pas cliniquement des autres cancers ; ils surviennent après une latence longue (10 à 40 ans), souvent après la retraite, ce qui explique leur sous-déclaration. Il faut reconstituer le parcours professionnel (curriculum laboris) devant tout cancer, surtout broncho-pulmonaire, de la vessie, des sinus, mésothéliome, leucémie. Une reconnaissance en maladie professionnelle est possible par les tableaux ou le système complémentaire ; suivi post-professionnel pour les salariés exposés.",
    INRS, saisie=vrai_faux("V La latence entre exposition et cancer est longue | Le cancer survient peu après l’exposition", "V Ils sont souvent sous-déclarés | Ils sont le plus souvent déclarés", "F Ils ont un aspect histologique spécifique | Ils ne se distinguent pas histologiquement des autres cancers", "V Le parcours professionnel complet doit être recherché | Le dernier emploi suffit à rechercher")))
C(Carte("cgen-pro-prevalence", "291-13", "sante-publique", "Prévalence des cancers professionnels", "single", 3,
    "Part estimée des cancers d’origine professionnelle en France ?",
    ["Environ 4 à 8 % des cancers"],
    ["Mésothéliome", "Sous-reconnus"],
    "Prévalence",
    "On estime qu’environ 4 à 8 % des cancers sont d’origine professionnelle en France (davantage chez l’homme), soit 15 000 à 30 000 cas par an, alors que moins de 2 000 sont reconnus chaque année en maladie professionnelle, en majorité liés à l’amiante. La fraction attribuable professionnelle est très élevée pour le mésothéliome (environ 80 % chez l’homme) et l’adénocarcinome de l’ethmoïde.",
    INRS, saisie=unique("+Environ 4 à 8 %", "Moins de 0,1 %", "Environ 50 %", "Environ 30 %")))
C(Carte("cgen-pro-agents", "291-14", "etiologies", "Agents cancérogènes professionnels", "match", 1,
    "Associe chaque agent professionnel au cancer qu’il provoque.",
    ["Amiante : mésothéliome ; bois : ethmoïde ; benzène : leucémie ; amines aromatiques : vessie"],
    ["Tableaux de MP", "Chlorure de vinyle"],
    "Facteurs de risque",
    "Principaux agents : amiante (mésothéliome, cancer bronchopulmonaire, larynx, ovaire), poussières de bois (adénocarcinome de l’ethmoïde et des sinus), benzène (leucémies aiguës myéloïdes), amines aromatiques (cancer de la vessie : teintures, caoutchouc), silice cristalline (poumon), rayonnements ionisants (leucémies, poumon, thyroïde), hydrocarbures aromatiques polycycliques et goudrons (poumon, peau, vessie), chlorure de vinyle (angiosarcome hépatique), chrome, nickel, arsenic, gaz d’échappement diesel (poumon), travail de nuit (sein, probable).",
    INRS, saisie=appariement(("Amiante", "Mésothéliome"), ("Poussières de bois", "Adénocarcinome de l’ethmoïde"), ("Benzène", "Leucémie aiguë myéloïde"), ("Amines aromatiques", "Cancer de la vessie"), ("Chlorure de vinyle", "Angiosarcome hépatique"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "cgen-sporadique": "edn-291-03-v58",
    "cgen-pro-agents": "edn-291-14-v58",
    "cgen-histoire": "lot-291-01",
    "cgen-constit-tumoral": "lot-291-02",
    "cgen-hallmarks": "lot-291-04",
    "cgen-oncogene": "lot-291-05",
    "cgen-heterogeneite": "lot-291-06",
    "cgen-familial": "lot-291-07",
    "cgen-sein-ovaire": "lot-291-08",
    "cgen-lynch": "lot-291-09",
    "cgen-paf": "lot-291-10",
    "cgen-pro-general": "lot-291-12"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("cgen-v-bois", "291-14", "etiologies", "Cancers professionnels", "single", 6,
    "Menuisier, adénocarcinome de l’ethmoïde. Exposition en cause ?",
    ["Poussières de bois"],
    ["Ébéniste", "Sinus", "Tableau 47"],
    "Professionnel",
    "Principaux facteurs de cancers professionnels : amiante (mésothéliome, poumon), poussières de bois (adénocarcinome de l’ethmoïde), benzène (leucémies), amines aromatiques (vessie), rayonnements ionisants, silice, chrome, nickel, HAP, travail de nuit (sein, discuté).",
    INRS, saisie=unique("+Poussières de bois", "Vapeurs de benzène", "Fibres d’amiante", "Bruit")))
C(Carte("cgen-v-synd", "291-07", "maladies", "Cancer familial ou syndrome de prédisposition", "single", 6,
    "Cancer du sein à 35 ans, mutation BRCA1 identifiée. Catégorie ?",
    ["Cancer sur prédisposition génétique"],
    ["Mutation constitutionnelle", "Transmission", "Oncogénétique"],
    "Héréditaire",
    "Cancer sporadique : sans contexte familial particulier (le plus fréquent). Cancer familial : agrégation de cas dans une famille sans mutation identifiée. Syndrome de prédisposition génétique : mutation constitutionnelle transmissible (BRCA1/2, syndrome de Lynch), consultation d’oncogénétique.",
    INCA, saisie=unique("+Cancer sur prédisposition génétique", "Cancer sporadique sans contexte", "Cancer familial sans mutation", "Cancer radio-induit")))
C(Carte("cgen-v-pro", "291-12", "sante-publique", "Généralités sur les cancers professionnels", "truefalse", 6,
    "Caractéristiques des cancers professionnels : vrai ou faux ?",
    ["Latence longue, sous-déclarés"],
    ["Délai", "Reconnaissance", "Interrogatoire"],
    "Rechercher",
    "Cancers professionnels : latence longue (décennies) après l’exposition, cliniquement identiques aux autres cancers, largement sous-déclarés. Rechercher systématiquement le cursus laboris ; déclaration en maladie professionnelle (tableaux) ; suivi post-exposition.",
    INRS, saisie=vrai_faux("V La latence après exposition est longue | La latence après exposition est courte",
                           "V Ils sont sous-déclarés | Ils sont surdéclarés",
                           "F Ils ont une présentation clinique spécifique | Ils ressemblent cliniquement aux autres cancers")))
C(Carte("cgen-w-pro-fdr", "291-14", "etiologies", "Cancers professionnels", "single", 6,
    "Mésothéliome pleural : exposition professionnelle principale ?",
    ["Amiante"],
    ["Fibres", "Bâtiment", "Latence longue"],
    "Agent cancérogène",
    "Facteurs de risque professionnels : amiante (mésothéliome, cancer bronchique), poussières de bois (adénocarcinome de l’ethmoïde), benzène (leucémies), amines aromatiques (vessie), rayonnements ionisants, silice, gaz d’échappement diesel.",
    INRS, saisie=unique("+Amiante", "Benzène", "Poussières de bois", "Amines aromatiques des teintures")))
C(Carte("cgen-w-spor", "291-07", "maladies", "Sporadique, familial, héréditaire", "single", 6,
    "Plusieurs cas de cancer dans une famille sans mutation identifiée : catégorie ?",
    ["Cancer familial"],
    ["Agrégation", "Facteurs partagés", "Sans gène"],
    "Classification",
    "Cancer sporadique : sans contexte familial (≈ 90 %). Cancer familial : agrégation de cas sans mutation identifiée (facteurs génétiques et environnementaux partagés). Syndrome de prédisposition héréditaire : mutation constitutionnelle d’un gène à forte pénétrance (BRCA, Lynch).",
    INCA, saisie=unique("+Cancer familial", "Cancer sporadique", "Syndrome héréditaire", "Cancer professionnel reconnu")))
C(Carte("cgen-w-pro-gen", "291-12", "sante-publique", "Cancers professionnels", "single", 6,
    "Cancers professionnels : caractéristique épidémiologique ?",
    ["Sous-déclarés"],
    ["Reconnaissance", "Latence", "Interrogatoire"],
    "Problème majeur",
    "Cancers professionnels : ≈ 4 à 8 % des cancers, très sous-déclarés ; latence longue (10 à 40 ans) entre exposition et cancer ; reconnaissance via les tableaux de maladies professionnelles ; rechercher le curriculum laboris devant tout cancer.",
    INRS, saisie=unique("+Sous-déclarés", "Surdéclarés", "Latence de quelques mois", "Rares chez les ouvriers du bâtiment")))
C(Carte("cgen-w-hist", "291-01", "mecanismes", "Histoire naturelle", "single", 6,
    "Carcinome in situ : définition ?",
    ["Membrane basale non franchie"],
    ["Épithélium", "Pas d’invasion", "Pré-invasif"],
    "Stade",
    "Histoire naturelle : initiation (mutations), promotion, lésion précancéreuse (dysplasie), carcinome in situ (membrane basale intacte), carcinome invasif (franchissement de la membrane basale), extension locorégionale (ganglions) puis métastatique.",
    ONCO, saisie=unique("+Membrane basale non franchie", "Avec métastases ganglionnaires", "Avec invasion vasculaire", "Tumeur bénigne encapsulée sans atypies cellulaires")))
C(Carte("cgen-w-brca", "291-08", "etiologies", "Syndrome sein-ovaire", "single", 6,
    "Situation évocatrice d’un syndrome sein-ovaire héréditaire ?",
    ["Cancer de l’ovaire à tout âge"],
    ["BRCA", "Oncogénétique", "Familial"],
    "Indication d’une consultation",
    "Évoquer un syndrome sein-ovaire : cancer de l’ovaire (séreux de haut grade), cancer du sein avant 36 ans, cancer du sein triple négatif avant 51 ans, cancer du sein chez l’homme, sein bilatéral jeune, plusieurs cas apparentés. Consultation d’oncogénétique.",
    INCA, saisie=unique("+Cancer de l’ovaire à tout âge", "Cancer du sein à 75 ans", "Mastopathie fibrokystique", "Kyste fonctionnel de l’ovaire")))
C(Carte("cgen-w-lynch", "291-09", "etiologies", "Syndrome de Lynch", "single", 6,
    "Syndrome de Lynch : cancer extracolique le plus fréquent ?",
    ["Cancer de l’endomètre"],
    ["Femme", "Instabilité microsatellitaire", "Gynécologique"],
    "Spectre tumoral",
    "Syndrome de Lynch (gènes MMR : MLH1, MSH2, MSH6, PMS2) : cancers colorectaux jeunes, endomètre (le plus fréquent après le côlon), ovaire, voies urinaires, intestin grêle, estomac. Tumeurs avec instabilité microsatellitaire (MSI).",
    INCA, saisie=unique("+Cancer de l’endomètre", "Mélanome", "Cancer de la thyroïde", "Cancer bronchique à petites cellules")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("cgen-s-hist1", "291-01", "mecanismes", "Initiation", "single", 5,
    "Cancérogenèse : nom de l’étape de lésion irréversible de l’ADN par un mutagène ?",
    ["Initiation"],
    ["Mutation", "Première étape", "Irréversible"],
    "Étapes",
    "Cancérogenèse : initiation (lésion irréversible de l’ADN par un agent mutagène), promotion (prolifération clonale favorisée par des facteurs non mutagènes), progression (invasion, métastases) ; processus long dont la phase préclinique justifie le dépistage.",
    ONCO, saisie=unique("+Initiation", "Promotion", "Mutation", "Apoptose")))
C(Carte("cgen-s-hist2", "291-01", "mecanismes", "Dépistage", "single", 5,
    "Pourquoi l’histoire naturelle des cancers permet-elle le dépistage ?",
    ["Longue phase préclinique"],
    ["Lésions précancéreuses", "Délai", "Asymptomatique"],
    "Dépistage",
    "La cancérogenèse est un processus long (souvent plusieurs années) avec une phase préclinique détectable (lésions précancéreuses, cancer in situ) : c’est ce qui justifie le dépistage.",
    ONCO, saisie=unique("+Longue phase préclinique", "Évolution rapide en quelques semaines", "Symptômes précoces et bruyants", "Absence de lésion précancéreuse")))
C(Carte("cgen-s-pro1", "291-14", "etiologies", "Vessie et professions", "single", 5,
    "Cancer de vessie professionnel : agents classiques ?",
    ["Amines aromatiques"],
    ["Colorants", "Caoutchouc", "Urothélium"],
    "Agents",
    "Principaux agents professionnels : amiante (mésothéliome, poumon), poussières de bois (ethmoïde), amines aromatiques et hydrocarbures aromatiques polycycliques (vessie), benzène (leucémies), silice cristalline (poumon), rayonnements ionisants.",
    INRS, saisie=unique("+Amines aromatiques", "Poussières de bois", "Silice cristalline", "Bruit")))
C(Carte("cgen-s-pro2", "291-14", "etiologies", "Benzène", "single", 5,
    "Exposition professionnelle au benzène : cancer associé ?",
    ["Leucémie aiguë myéloïde"],
    ["Hématopoïèse", "Solvant", "Moelle"],
    "Agents",
    "Le benzène est un cancérogène hématologique (leucémies aiguës myéloïdes, syndromes myélodysplasiques) ; reconnaissance en maladie professionnelle selon les tableaux.",
    INRS, saisie=unique("+Leucémie aiguë myéloïde", "Mésothéliome", "Adénocarcinome de l’ethmoïde", "Carcinome hépatocellulaire")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("cgen-h-fam1", "291-07", "maladies", "Cancer sporadique", "truefalse", 5,
    "Cancers sporadiques, familiaux et prédisposition : vrai ou faux ?",
    ["La majorité des cancers sont sporadiques"],
    ["Pénétrance", "Mutation"],
    "Définitions",
    "Sporadique : la majorité, sans contexte familial. Familial : agrégation de cas dans une famille plus fréquente que le hasard, sans mutation identifiée (facteurs génétiques de faible pénétrance, environnement partagé). Syndrome de prédisposition : mutation constitutionnelle à forte pénétrance (BRCA, Lynch) ≈ 5-10 %.",
    ONCO, saisie=vrai_faux("V Un syndrome de prédisposition repose sur une mutation constitutionnelle | Un syndrome de prédisposition repose sur une mutation tumorale isolée",
                          "V Les syndromes de prédisposition représentent 5 à 10 % des cancers | Les syndromes de prédisposition représentent la moitié des cancers",
                          "F Un cancer familial a par définition une mutation identifiée | Un cancer familial n’a pas de mutation identifiée")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("cgen-g-ly1", "291-09", "biologie", "Lynch : test tumoral", "single", 6,
    "Cancer colorectal à 42 ans : test tumoral orientant vers un syndrome de Lynch ?",
    ["Recherche d’instabilité microsatellitaire"],
    ["MMR", "Immunohistochimie"],
    "Analyse tumorale",
    "Suspecter un Lynch : cancer colorectal ou de l’endomètre avant 60 ans, antécédents familiaux du spectre, tumeur avec phénotype MSI ou perte d’expression d’une protéine MMR en immunohistochimie ; consultation d’oncogénétique.",
    INCA, saisie=unique("+Recherche d’instabilité microsatellitaire", "Dosage de l’antigène carcino-embryonnaire", "Recherche de mutation BRCA1 tumorale", "Dosage de la chromogranine A sérique")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("cgen-n-so1", "291-08", "etiologies", "Suspicion de syndrome sein-ovaire", "multiple", 5,
    "Consultation d’oncogénétique sein-ovaire : indications ?",
    ["Cancer de l’ovaire épithélial", "Sein et ovaire chez la même femme", "Cancer du sein masculin", "Score d’Eisinger ≥ 3"],
    ["BRCA", "Famille"],
    "Indications",
    "Indications : cancer de l’ovaire épithélial non mucineux (séreux de haut grade) quel que soit l’âge, cancer du sein et de l’ovaire chez la même femme, cancer du sein avant 36 ans, triple négatif avant 51 ans, cancer du sein masculin, score d’Eisinger ≥ 3, certains cancers du pancréas et de la prostate.",
    ONCO, saisie=multiple("+Cancer de l’ovaire épithélial", "+Sein et ovaire chez la même femme", "+Cancer du sein masculin", "+Score d’Eisinger ≥ 3", "Cancer du sein à 75 ans isolé", "Kyste ovarien fonctionnel")))
C(Carte("cgen-n-paf1", "291-10", "maladies", "Polypose adénomateuse familiale", "single", 5,
    "PAF : gène ?",
    ["APC"],
    ["Suppresseur", "Dominant"],
    "Gène",
    "La polypose adénomateuse familiale est liée à une mutation constitutionnelle du gène suppresseur de tumeur APC, transmission autosomique dominante ; centaines à milliers d’adénomes, risque de cancer colorectal proche de 100 % avant 40-50 ans sans colectomie prophylactique ; forme atténuée < 100 polypes ; manifestations associées : hypertrophie de l’épithélium pigmentaire rétinien, tumeurs desmoïdes, adénomes duodénaux.",
    ONCO, saisie=unique("+APC", "BRCA2", "MLH1", "TP53")))
C(Carte("cgen-n-paf2", "291-10", "signes", "Manifestations extracoliques de la PAF", "multiple", 5,
    "PAF : manifestations associées ?",
    ["Hypertrophie de l’épithélium pigmentaire", "Tumeurs desmoïdes", "Adénomes duodénaux"],
    ["Rétine", "Extracolique"],
    "Associations",
    "Manifestations associées : hypertrophie congénitale de l’épithélium pigmentaire rétinien, tumeurs desmoïdes, adénomes duodénaux (ampoule), ostéomes.",
    ONCO, saisie=multiple("+Hypertrophie de l’épithélium pigmentaire", "+Tumeurs desmoïdes", "+Adénomes duodénaux", "Neurofibromes cutanés", "Taches café au lait")))
C(Carte("cgen-n-paf3", "291-10", "seuils", "PAF atténuée", "single", 5,
    "PAF atténuée : nombre de polypes ?",
    ["Moins de 100"],
    ["Adénomes", "Forme"],
    "Seuil",
    "La forme atténuée de PAF comporte moins de 100 polypes, d’apparition plus tardive.",
    ONCO, saisie=unique("+Moins de 100", "Plus de 1 000", "Plus de 5 000", "Plus de 500")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("cgen-m-onc1", "291-05", "mecanismes", "Oncogène ou suppresseur", "match", 5,
    "Associer gène et catégorie",
    ["Associer"],
    ["Prolifération", "Allèles"],
    "Oncogenèse",
    "Oncogènes (mutation activatrice ou amplification, dominante) : KRAS, HER2 amplifié, MYC ; gènes suppresseurs de tumeur (perte de fonction récessive au niveau cellulaire, deux coups ; dans les prédispositions héréditaires le premier coup est constitutionnel) : TP53, RB1, BRCA1, APC.",
    ONCO, saisie=appariement(("KRAS", "Oncogène"), ("TP53", "Suppresseur"), ("HER2 amplifié", "Oncogène activé"), ("RB1", "Deux coups de Knudson"))))
C(Carte("cgen-m-onc2", "291-05", "mecanismes", "Prédisposition héréditaire", "single", 5,
    "Prédisposition héréditaire au cancer : premier « coup » ?",
    ["Constitutionnel"],
    ["Allèle", "Récessif"],
    "Knudson",
    "Gène suppresseur : perte de fonction récessive au niveau cellulaire ; dans une prédisposition héréditaire, le premier coup est constitutionnel (germinal), le second somatique.",
    ONCO, saisie=unique("+Constitutionnel", "Somatique tardif", "Épigénétique acquis", "Viral")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("cgen-r-pro1", "291-12", "sante-publique", "Cancers professionnels", "truefalse", 4,
    "Cancers professionnels, part et suivi : vrai ou faux ?",
    ["Évaluer"],
    ["Tableaux", "Latence"],
    "Généralités",
    "≈ 4 à 8 % des cancers, latence de 10 à 40 ans après l’exposition ; rechercher le cursus laboris ; reconnaissance en maladie professionnelle possible par les tableaux ou le système complémentaire ; suivi post-exposition et post-professionnel pour les salariés exposés.",
    INRS, saisie=vrai_faux("V Latence de 10 à 40 ans | Latence de quelques mois", "V ≈ 4 à 8 % des cancers | ≈ 50 % des cancers", "V Suivi post-professionnel | Pas de suivi après la retraite")))
C(Carte("cgen-r-spo1", "291-03", "mecanismes", "Cancers sporadiques", "truefalse", 4,
    "Cancers sporadiques : vrai ou faux ?",
    ["Évaluer"],
    ["Somatique", "Évitable"],
    "Physiopathologie",
    "Les cancers sporadiques, la grande majorité, résultent de l’accumulation de mutations somatiques au cours de la vie (erreurs de réplication, carcinogènes) ; environ 40 % des cancers seraient attribuables à des facteurs évitables, le tabac étant le premier facteur évitable, puis l’alcool.",
    INCA, saisie=vrai_faux("V Mutations somatiques accumulées | Mutations germinales héritées", "V ≈ 40 % liés à des facteurs évitables | ≈ 5 % liés à des facteurs évitables", "V Tabac : premier facteur évitable | Alcool : premier facteur évitable")))
C(Carte("cgen-r-gen1", "291-11", "mecanismes", "Altérations génétiques ciblables", "match", 5,
    "Associer altération et cancer",
    ["Associer"],
    ["Fusion", "Cible"],
    "Altérations",
    "Translocations créant un gène de fusion : BCR-ABL de la leucémie myéloïde chronique ; amplification : HER2 dans le cancer du sein ; mutations ponctuelles : BRAF V600E (mélanome), EGFR (adénocarcinome bronchique) ; plusieurs sont des cibles thérapeutiques (imatinib, trastuzumab, inhibiteurs de BRAF).",
    HW, saisie=appariement(("BCR-ABL", "Leucémie myéloïde chronique"), ("HER2 amplifié", "Cancer du sein"), ("BRAF V600E", "Mélanome"), ("EGFR muté", "Adénocarcinome bronchique"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("cgen-o-hal1", "291-04", "mecanismes", "Caractéristiques des cellules cancéreuses", "multiple", 4,
    "Caractéristiques des cellules cancéreuses (Hanahan-Weinberg) ?",
    ["Autosuffisance en signaux de prolifération", "Potentiel réplicatif illimité", "Reprogrammation du métabolisme", "Capacité métastatique"],
    ["Hallmarks", "Instabilité"],
    "Hallmarks",
    "Caractéristiques : autosuffisance en signaux de prolifération, insensibilité aux signaux antiprolifératifs, résistance à l’apoptose, potentiel réplicatif illimité (télomérase), angiogenèse, invasion et capacité métastatique, reprogrammation du métabolisme énergétique, échappement immunitaire ; favorisées par l’instabilité génomique et l’inflammation.",
    HW, saisie=multiple("+Autosuffisance en signaux de prolifération", "+Potentiel réplicatif illimité", "+Reprogrammation du métabolisme", "+Capacité métastatique", "Sensibilité accrue à l’apoptose", "Inhibition contact conservée")))
C(Carte("cgen-o-con1", "291-02", "methodologie", "Génétique constitutionnelle ou tumorale", "match", 4,
    "Analyse génétique et caractéristique : appariez.",
    ["Appariement"],
    ["Germinale", "Somatique"],
    "Approches",
    "Constitutionnelle : réalisée sur l’ADN des cellules normales (sang), recherche une variation présente dans toutes les cellules, transmissible ; après consultation d’oncogénétique (Lynch, BRCA). Tumorale (somatique) : sur la tumeur, à visée diagnostique, pronostique ou théranostique (HER2, EGFR, KRAS).",
    ONCO, saisie=appariement(("Constitutionnelle", "ADN des cellules normales"), ("Tumorale", "ADN de la tumeur"), ("Amplification HER2", "Cible thérapeutique"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("cgen-i-pro1", "291-13", "sante-publique", "Cancers professionnels : épidémiologie", "multiple", 4,
    "Cancers professionnels en France : données ?",
    ["15 000 à 30 000 cas par an", "Moins de 2 000 reconnus par an", "Majorité liée à l’amiante", "Environ 80 % chez l’homme"],
    ["Sous-déclaration", "Fraction attribuable"],
    "Épidémiologie",
    "Environ 4 à 8 % des cancers seraient d’origine professionnelle, soit 15 000 à 30 000 cas par an, alors que moins de 2 000 sont reconnus chaque année en maladie professionnelle, en majorité liés à l’amiante ; environ 80 % chez l’homme. La fraction attribuable professionnelle est très élevée pour le mésothéliome.",
    INCA, saisie=multiple("+15 000 à 30 000 cas par an", "+Moins de 2 000 reconnus par an", "+Majorité liée à l’amiante", "+Environ 80 % chez l’homme", "Plus de 50 % des cancers", "Reconnaissance quasi exhaustive")))
C(Carte("cgen-i-pro2", "291-13", "sante-publique", "Mésothéliome : fraction attribuable", "unique", 4,
    "Cancer à la plus forte fraction attribuable professionnelle ?",
    ["Mésothéliome"],
    ["Amiante", "Plèvre"],
    "Fraction",
    "La fraction attribuable professionnelle est très élevée pour le mésothéliome (amiante, ≈ 80 % chez l’homme), plus faible pour le cancer bronchopulmonaire (≈ 10-20 %).",
    INCA, saisie=unique("+Mésothéliome", "Cancer du sein", "Cancer colorectal", "Mélanome")))
C(Carte("cgen-i-pro3", "291-13", "sante-publique", "Sous-reconnaissance", "vrai_faux", 4,
    "Cancers professionnels reconnus en France : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Amiante", "Déclaration"],
    "Reconnaissance",
    "15 000 à 30 000 cas par an, moins de 2 000 reconnus : forte sous-déclaration ; majorité liée à l’amiante ; prédominance masculine.",
    INCA, saisie=vrai_faux("V Forte sous-déclaration | Déclaration quasi exhaustive", "V Prédominance masculine | Prédominance féminine", "V Amiante en tête des reconnaissances | Amiante rare parmi les reconnaissances")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("cgen-l-het1", "291-06", "mecanismes", "Hétérogénéité tumorale", "match", 4,
    "Type d’hétérogénéité et définition : appariez.",
    ["Appariement"],
    ["Clones", "Biopsie"],
    "Types",
    "Hétérogénéité tumorale : diversité génétique et phénotypique des cellules cancéreuses. Intertumorale : entre patients atteints du même cancer. Intratumorale : au sein d’une même tumeur, et limite la représentativité d’une seule biopsie. Temporelle : évolution sous traitement, d’où l’intérêt de rebiopsier ou de la biopsie liquide sur l’ADN tumoral circulant.",
    ONCO, saisie=appariement(("Intertumorale", "Entre patients"), ("Intratumorale", "Au sein d’une même tumeur"), ("Temporelle", "Évolution sous traitement"))))
C(Carte("cgen-l-het2", "291-06", "mecanismes", "Biopsie liquide", "unique", 4,
    "Résistance acquise sous thérapie ciblée : moyen de suivre l’évolution clonale ?",
    ["ADN tumoral circulant"],
    ["Clones", "Résistance"],
    "Outil",
    "La biopsie liquide (ADN tumoral circulant) permet de suivre l’évolution clonale et de détecter des mutations de résistance ; une rebiopsie tissulaire reste souvent utile, l’hétérogénéité limitant la représentativité d’une seule biopsie.",
    INCA, saisie=unique("+ADN tumoral circulant", "Marqueur CA 125", "Scintigraphie osseuse", "Caryotype sanguin")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("cgen-c-pro1", "291-14", "etiologies", "Agents cancérogènes professionnels", "match", 3,
    "Agent professionnel et cancer : appariez.",
    ["Appariement"],
    ["Travail", "Exposition"],
    "Agents",
    "Amiante : mésothéliome, cancer bronchique. Poussières de bois : adénocarcinome de l’ethmoïde. Benzène : leucémies. Amines aromatiques : vessie. Hydrocarbures aromatiques polycycliques, silice cristalline, rayonnements ionisants ; reconnaissance en maladie professionnelle selon les tableaux.",
    INRS, saisie=appariement(("Amiante", "Mésothéliome"), ("Poussières de bois", "Adénocarcinome de l’ethmoïde"), ("Benzène", "Leucémie"), ("Amines aromatiques", "Cancer de vessie"))))
C(Carte("cgen-c-pro2", "291-14", "sante-publique", "Reconnaissance d’un cancer professionnel", "truefalse", 3,
    "Déclaration des cancers professionnels : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Travail", "Tableaux"],
    "Reconnaissance",
    "Les cancers professionnels sont sous-déclarés ; reconnaissance en maladie professionnelle selon les tableaux (présomption d’origine) ou par le comité régional ; interrogatoire professionnel exhaustif devant tout cancer.",
    INRS, saisie=vrai_faux("V Sous-déclarés | Sur-déclarés", "V Reconnaissance selon les tableaux | Reconnaissance décidée par l’employeur", "V Interroger sur le parcours professionnel | Interroger seulement sur l’emploi actuel")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("cgen-p-his1", "291-01", "mecanismes", "Étapes de la cancérogenèse", "order", 3,
    "Cancérogenèse : ordonnez les étapes.",
    ["Initiation", "Promotion", "Progression", "Dissémination métastatique"],
    ["Cellule", "Histoire naturelle"],
    "Histoire naturelle",
    "Processus long (souvent plusieurs décennies) et multi-étapes : initiation (lésion irréversible de l’ADN par un agent mutagène), promotion (prolifération clonale favorisée par des facteurs non mutagènes), progression (invasion), puis métastases par voie lymphatique ou hématogène.",
    ONCO, saisie=ordre("Initiation", "Promotion", "Progression", "Dissémination métastatique")))
C(Carte("cgen-p-his2", "291-01", "mecanismes", "Initiation et promotion", "match", 4,
    "Étape de la cancérogenèse et mécanisme : appariez.",
    ["Appariement"],
    ["Cellule", "ADN"],
    "Mécanismes",
    "Initiation : lésion irréversible de l’ADN par un agent mutagène. Promotion : prolifération clonale favorisée par des facteurs non mutagènes (hormones, inflammation). Progression : acquisition de capacités d’invasion et de dissémination.",
    ONCO, saisie=appariement(("Initiation", "Lésion irréversible de l’ADN"), ("Promotion", "Prolifération clonale"), ("Progression", "Capacité d’invasion"))))

# --- couverture 2026-12 (vague 27) ---

# --- couverture 2026-12 (vague 29) ---
C(Carte("cgen-w2-apc1", "291-10", "maladies", "Gène de la PAF", "unique", 1,
    "Polypose adénomateuse familiale : gène en cause ?",
    ["APC"],
    ["Côlon", "Prédisposition"],
    "Suppresseur",
    "PAF : mutation constitutionnelle du gène suppresseur de tumeur APC, transmission autosomique dominante, centaines d’adénomes dès l’adolescence, cancer colorectal quasi certain avant 40-50 ans sans colectomie prophylactique. MUTYH : polypose récessive. MLH1 : syndrome de Lynch.",
    INCA, saisie=unique("+APC", "MUTYH", "MLH1", "BRCA1")))
C(Carte("cgen-w2-paf1", "291-10", "maladies", "Polypose adénomateuse familiale", "truefalse", 2,
    "Polypose familiale liée au gène APC : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Côlon", "Génétique"],
    "Hérédité",
    "PAF : transmission autosomique dominante (gène APC), risque de cancer colorectal proche de 100 % sans colectomie prophylactique. Manifestations associées d’apparition plus tardive : tumeurs desmoïdes, adénomes duodénaux, ostéomes, hypertrophie de l’épithélium pigmentaire rétinien.",
    INCA, saisie=vrai_faux("V Transmission autosomique dominante | Transmission autosomique récessive", "V Cancer colorectal quasi certain sans colectomie | Cancer colorectal rare sans colectomie", "V Tumeurs desmoïdes associées possibles | Tumeurs desmoïdes sans lien avec la PAF")))

# --- couverture 2026-12 (vague 31) ---

# --- couverture 2026-12 (vague 34) ---
C(Carte("cgen-b3-hist1", "291-01", "mecanismes", "Cancérogenèse : métastases", "multiple", 2,
    "Histoire naturelle des cancers : vrai pour quels éléments ?",
    ["Processus multi-étapes", "Souvent sur plusieurs décennies", "Promotion par des facteurs non mutagènes"],
    ["Cancer", "Évolution"],
    "Histoire",
    "La cancérogenèse est un processus long (souvent plusieurs décennies) et multi-étapes : initiation (lésion de l’ADN), promotion (prolifération clonale favorisée par des facteurs non mutagènes), progression, carcinome in situ, invasion, puis métastases par voie lymphatique et métastases par voie hématogène ; la longue phase préclinique permet le dépistage.",
    ONCO, saisie=multiple("+Processus multi-étapes", "+Souvent sur plusieurs décennies", "+Promotion par des facteurs non mutagènes", "Initiation réversible à l’arrêt du tabac", "Apparition en quelques jours")))
C(Carte("cgen-b3-pro1", "291-14", "etiologies", "Cancers professionnels : agents", "match", 2,
    "Cancérogènes professionnels moins connus : appariez.",
    ["Appariement"],
    ["Travail", "Exposition"],
    "Agents",
    "Principaux agents professionnels : amiante (mésothéliome, poumon), poussières de bois (ethmoïde), amines aromatiques et hydrocarbures aromatiques polycycliques (vessie, poumon), benzène (leucémie aiguë myéloïde), silice cristalline (poumon), rayonnements ionisants (leucémies), gaz d’échappement diesel (poumon), chlorure de vinyle (angiosarcome hépatique).",
    INRS, saisie=appariement(("Chlorure de vinyle", "Angiosarcome du foie"), ("Silice cristalline", "Cancer bronchique"), ("Rayonnements ionisants", "Leucémie"), ("Poussières de bois", "Ethmoïde"))))
C(Carte("cgen-b3-lyn2", "291-09", "biologie", "Lynch : test tumoral", "unique", 3,
    "Cancer colorectal MSI : anomalie éliminant un syndrome de Lynch ?",
    ["Hyperméthylation de MLH1"],
    ["Lynch", "Tumeur"],
    "Tumeur",
    "Suspicion de syndrome de Lynch : tumeur MSI ou perte d’expression d’une protéine MMR en immunohistochimie (hors hyperméthylation de MLH1, sporadique), cancer colorectal ou de l’endomètre avant 50-60 ans, antécédents familiaux ; confirmation par mutation constitutionnelle d’un gène MMR ; cancers associés : endomètre (le plus fréquent après le côlon), ovaire, estomac, voies urinaires hautes.",
    ONCO, saisie=unique("+Hyperméthylation de MLH1", "Perte de MSH2", "Instabilité microsatellitaire", "Mutation constitutionnelle de MLH1")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("cgen-d3-so1", "291-08", "maladies", "Syndrome sein-ovaire : situations", "multiple", 2,
    "Syndrome sein-ovaire héréditaire : situations évocatrices ?",
    ["Cancer du sein chez l’homme", "Cancer du sein avant 36 ans", "Cancer de l’ovaire épithélial"],
    ["Génétique", "Famille"],
    "Situations",
    "Suspecter un syndrome sein-ovaire (BRCA1/2, PALB2…) : cancer de l’ovaire épithélial à tout âge (hors mucineux et borderline), cancer du sein avant 36 ans, triple négatif avant 51 ans, cancer du sein chez l’homme, cancers du sein bilatéraux, plusieurs cas de cancer du sein ou de l’ovaire dans la même branche familiale, mutation connue dans la famille ; consultation d’oncogénétique (score d’Eisinger).",
    ONCO, saisie=multiple("+Cancer du sein chez l’homme", "+Cancer du sein avant 36 ans", "+Cancer de l’ovaire épithélial", "Cancer du col de l’utérus", "Cancer de la thyroïde")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("cgen-e3-bio1", "291-04", "mecanismes", "Cancer : angiogenèse", "multiple", 2,
    "Caractéristiques de Hanahan et Weinberg : exemples ?",
    ["Angiogenèse", "Immortalité réplicative", "Échappement immunitaire"],
    ["Tumeur", "Cellule"],
    "Caractéristiques",
    "Biologie des cellules cancéreuses (Hanahan-Weinberg) : autosuffisance en signaux de prolifération, insensibilité aux signaux antiprolifératifs, échappement à l’apoptose, potentiel réplicatif illimité (télomérase), angiogenèse, invasion et métastases, reprogrammation métabolique (effet Warburg), échappement immunitaire, instabilité génomique, inflammation.",
    HW, saisie=multiple("+Angiogenèse", "+Immortalité réplicative", "+Échappement immunitaire", "Différenciation terminale accrue", "Dépendance aux facteurs de croissance")))
C(Carte("cgen-e3-onc1", "291-05", "mecanismes", "Gènes suppresseurs : exemples", "multiple", 2,
    "Gènes suppresseurs de tumeur : exemples ?",
    ["TP53", "RB1", "APC"],
    ["Tumeur", "Gènes"],
    "Exemples",
    "Oncogène : gain de fonction (mutation activatrice, amplification, translocation), un allèle muté suffit (dominant) : RAS, MYC, HER2, BCR-ABL ; gène suppresseur de tumeur : perte de fonction des deux allèles (Knudson, « deux coups »), le premier pouvant être constitutionnel : TP53, RB1, APC, BRCA1/2.",
    ONCO, saisie=multiple("+TP53", "+RB1", "+APC", "KRAS", "MYC")))
C(Carte("cgen-e3-gen1", "291-11", "mecanismes", "Anomalies génétiques : thérapies", "match", 2,
    "Altération moléculaire et thérapie ciblée : appariez.",
    ["Appariement"],
    ["Tumeur", "Cible"],
    "Thérapies",
    "Principales anomalies génétiques des cancers : mutations ponctuelles (KRAS, BRAF V600E, EGFR), amplifications (HER2), translocations (BCR-ABL, EML4-ALK), pertes (délétions de gènes suppresseurs), instabilité microsatellitaire ; thérapies ciblées : imatinib (BCR-ABL), trastuzumab (HER2), vémurafénib (BRAF), crizotinib (ALK), osimertinib (EGFR).",
    INCA, saisie=appariement(("BCR-ABL", "Imatinib"), ("HER2 amplifié", "Trastuzumab"), ("BRAF V600E", "Vémurafénib"), ("Réarrangement ALK", "Crizotinib"))))

# --- couverture 2026-12 (vague 39) ---
C(Carte("cgen-g3-brca1", "291-09", "maladies", "Syndrome seins-ovaires : BRCA", "multiple", 2,
    "Mutation BRCA1 ou BRCA2 : cancers associés ?",
    ["Cancer du sein", "Cancer de l’ovaire", "Cancer de la prostate"],
    ["Génétique", "Cancer"],
    "Cancers",
    "Prédisposition héréditaire : BRCA1 et BRCA2 (sein, ovaire, prostate, pancréas ; mélanome pour BRCA2) : consultation d’oncogénétique si cas familiaux, âge jeune, cancer de l’ovaire, cancer du sein triple négatif, cancer du sein masculin ; syndrome de Lynch (côlon, endomètre, voies urinaires ; tumeur MSI).",
    ONCO, saisie=multiple("+Cancer du sein", "+Cancer de l’ovaire", "+Cancer de la prostate", "Cancer du col utérin", "Cancer du testicule")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("cgen-h3-hist1", "291-01", "maladies", "Histoire naturelle des cancers", "order", 2,
    "Histoire naturelle d’un carcinome : ordre des étapes.",
    ["Ordre"],
    ["Cancer", "Évolution"],
    "Étapes",
    "Histoire naturelle des cancers : prolifération clonale (mutations, facteurs non mutagènes), lésion précancéreuse, carcinome in situ, invasion locale et extension locorégionale, puis métastases par voie lymphatique puis à distance par voie hématogène ; processus long dont la phase préclinique justifie le dépistage.",
    ONCO, saisie=ordre("Lésion précancéreuse", "Carcinome in situ", "Extension locorégionale", "Métastases à distance")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("cgen-j3-so1", "291-08", "etiologies", "Syndrome sein-ovaire : situations d’alerte", "multiple", 2,
    "Syndrome sein-ovaire : situations justifiant une consultation d’oncogénétique ?",
    ["Cancer de l’ovaire séreux de haut grade quel que soit l’âge", "Cancer du sein triple négatif avant 60 ans", "Mutation BRCA connue dans la famille"],
    ["Hérédité", "Gène"],
    "Oncogénétique",
    "Une consultation d’oncogénétique est indiquée devant un cancer de l’ovaire séreux de haut grade quel que soit l’âge, un cancer du sein triple négatif avant 60 ans environ, un cancer du sein chez l’homme, une mutation BRCA connue dans la famille, ainsi que certains cancers du pancréas et de la prostate métastatiques ; gènes principaux BRCA1 et BRCA2.",
    ONCO, saisie=multiple("+Cancer de l’ovaire séreux de haut grade quel que soit l’âge", "+Cancer du sein triple négatif avant 60 ans", "+Mutation BRCA connue dans la famille", "Cancer du col utérin avant 50 ans", "Cancer du poumon chez un fumeur")))
C(Carte("cgen-j3-onc1", "291-05", "mecanismes", "Oncogène et suppresseur de tumeur", "truefalse", 3,
    "Oncogènes et gènes suppresseurs : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Gène", "Cellule"],
    "Knudson",
    "Un oncogène dérive d’un proto-oncogène qui favorise normalement la prolifération : mutation activatrice, amplification ou translocation, effet dominant ; un gène suppresseur de tumeur freine la prolifération : sa perte de fonction est récessive au niveau cellulaire (deux coups, Knudson) ; dans les prédispositions héréditaires (BRCA1/2, RB1) le premier coup est constitutionnel, le second somatique.",
    ONCO, saisie=vrai_faux("V Oncogène activé de façon dominante | Oncogène inactivé de façon récessive", "V Suppresseur : deux allèles inactivés | Suppresseur : un allèle activé", "F Prédisposition héréditaire : premier coup somatique | Prédisposition héréditaire : premier coup constitutionnel")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("cgen-m3-lyn1", "291-09", "etiologies", "Syndrome de Lynch : suspicion", "multiple", 2,
    "Quels cancers ou tumeurs font chercher une mutation MMR ?",
    ["Cancer de l’endomètre avant 50 ans", "Tumeur avec instabilité microsatellitaire", "Tumeur des voies urinaires hautes"],
    ["Côlon", "Génétique"],
    "Lynch",
    "Suspicion de syndrome de Lynch : cancer colorectal avant 50-60 ans, cancer de l’endomètre avant 50-60 ans (le plus fréquent après le côlon chez la femme), cancers multiples du spectre (intestin grêle, voies urinaires hautes, ovaire, estomac, voies biliaires), antécédents familiaux du spectre, tumeur avec instabilité microsatellitaire ou perte d’expression d’une protéine MMR en immunohistochimie ; confirmation par mutation constitutionnelle d’un gène MMR ; le cancer du sein triple négatif évoque plutôt BRCA1.",
    ONCO, saisie=multiple("+Cancer de l’endomètre avant 50 ans", "+Tumeur avec instabilité microsatellitaire", "+Tumeur des voies urinaires hautes", "Cancer du sein triple négatif", "Mélanome")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("cgen-o3-lyn1", "291-09", "maladies", "Syndrome de Lynch : suspicion", "multiple", 2,
    "Situations devant faire suspecter un syndrome de Lynch ?",
    ["Cancer colorectal à 42 ans", "Cancer de l’endomètre à 48 ans", "Perte d’expression MSH2 en immunohistochimie", "Cancer urothélial et du côlon chez un même patient"],
    ["Intestin", "Génétique"],
    "Lynch",
    "Suspicion de syndrome de Lynch : cancer colorectal avant 50-60 ans, cancer de l’endomètre avant 50-60 ans (le plus fréquent après le côlon chez la femme), cancers multiples du spectre (ovaire, voies urinaires, intestin grêle, estomac), antécédents familiaux du spectre ; tumeur avec instabilité microsatellitaire ou perte d’expression d’une protéine MMR en immunohistochimie (hors hyperméthylation de MLH1) ; confirmation par mutation constitutionnelle d’un gène MMR ; le cancer du sein triple négatif évoque plutôt BRCA1.",
    ONCO, saisie=multiple("+Cancer colorectal à 42 ans", "+Cancer de l’endomètre à 48 ans", "+Perte d’expression MSH2 en immunohistochimie", "+Cancer urothélial et du côlon chez un même patient", "Cancer du sein triple négatif à 35 ans", "Cancer de la prostate à 75 ans")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("cgen-s3-die1", "291-14", "etiologies", "Diesel et cancer professionnel", "unique", 2,
    "Gaz d’échappement diesel : cancer professionnel associé ?",
    ["Cancer bronchopulmonaire"],
    ["Travail", "Moteur"],
    "Cancer",
    "Principaux agents de cancers professionnels : amiante (mésothéliome, poumon), silice cristalline, hydrocarbures aromatiques polycycliques, gaz d’échappement diesel (cancer bronchopulmonaire), benzène (leucémies), amines aromatiques (vessie), poussières de bois (adénocarcinome de l’ethmoïde), rayonnements ionisants.",
    INRS, saisie=unique("+Cancer bronchopulmonaire", "Mésothéliome pleural", "Leucémie aiguë myéloïde", "Adénocarcinome de l’ethmoïde")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("cgen-t3-ad1", "291-07", "maladies", "Prédisposition héréditaire : transmission", "unique", 2,
    "Syndrome de prédisposition héréditaire au cancer : mode de transmission habituel ?",
    ["Autosomique dominant"],
    ["Famille", "Gène"],
    "Transmission",
    "Cancer sporadique ; cancer familial : agrégation de cas dans une famille plus fréquente que le hasard, souvent liée à des facteurs génétiques de faible pénétrance et à l’environnement ; syndrome de prédisposition : mutation constitutionnelle d’un gène à forte pénétrance (BRCA1/2, gènes MMR du syndrome de Lynch), transmise le plus souvent sur le mode autosomique dominant.",
    ONCO, saisie=unique("+Autosomique dominant", "Autosomique récessif", "Lié à l’X", "Mitochondrial")))

# --- questions nouvelles v69 ---
C(Carte("v69-291-01", "291-12", "sante-publique", "Premier par la fréquence", "unique", 5,
    "Quel cancer professionnel est le plus souvent reconnu en France ?",
    ["Cancer bronchique"],
    ["Amiante surtout", "Tableaux 30 et 30 bis"],
    "Organe qui inhale",
    "L’amiante explique la majorité des cancers professionnels reconnus : cancer du poumon puis mésothéliome ; vessie, peau et hémopathies suivent.",
    ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr"), saisie=unique("+Cancer bronchique", "Cancer du sein", "Leucémie", "Cancer de l’ethmoïde")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-291-01", "291-02", "mecanismes", "Oncogénétique", "unique", 5,
    "Analyse constitutionnelle : sur quel prélèvement la fait-on ?",
    ["Prise de sang"],
    ["ADN des cellules saines", "Consentement"],
    "Exploration",
    "L’ADN constitutionnel est étudié sur les leucocytes ou la salive.",
    ("INCa · Oncogénétique et prédispositions héréditaires ; cancers professionnels", "https://www.e-cancer.fr"), saisie=unique("+Prise de sang", "Biopsie de la tumeur", "Liquide d’ascite", "Moelle osseuse tumorale")))
C(Carte("v70-291-02", "291-07", "mecanismes", "Oncogénétique", "unique", 5,
    "Part des cancers liés à une prédisposition héréditaire ?",
    ["5 à 10 %"],
    ["Une minorité", "Consultation dédiée"],
    "Proportion",
    "La grande majorité des cancers est sporadique.",
    ("INCa · Oncogénétique et prédispositions héréditaires ; cancers professionnels", "https://www.e-cancer.fr"), saisie=unique("+5 à 10 %", "60 à 70 %", "40 à 50 %", "Plus de 80 %")))
C(Carte("v70-291-03", "291-07", "mecanismes", "Oncogénétique", "unique", 5,
    "Quel élément familial évoque le plus une prédisposition ?",
    ["Cancers à un âge jeune"],
    ["Même branche", "Tumeurs multiples"],
    "Mécanisme",
    "Âge précoce, cancers multiples ou bilatéraux, même branche parentale.",
    ("INCa · Oncogénétique et prédispositions héréditaires ; cancers professionnels", "https://www.e-cancer.fr"), saisie=unique("+Cancers à un âge jeune", "Cancers après 80 ans", "Tabagisme partagé", "Cancers cutanés du nez")))
C(Carte("v70-291-04", "291-07", "prises-en-charge", "Oncogénétique", "unique", 4,
    "Femme porteuse d’une mutation BRCA1 : quelle imagerie annuelle des seins ?",
    ["IRM dès 30 ans"],
    ["Avec mammographie", "Chirurgie possible"],
    "Génétique",
    "IRM mammaire annuelle, associée à la mammographie, à partir de 30 ans.",
    ("INCa · Oncogénétique et prédispositions héréditaires ; cancers professionnels", "https://www.e-cancer.fr"), saisie=unique("+IRM dès 30 ans", "Scanner dès 40 ans", "Mammographie dès 15 ans", "TEP dès 50 ans")))
C(Carte("v70-291-05", "291-12", "sante-publique", "Cancers professionnels", "unique", 4,
    "Poussières de bois : quel cancer professionnel ?",
    ["Ethmoïde"],
    ["Menuisier", "Tableau 47"],
    "Santé publique",
    "Adénocarcinome de l’ethmoïde des menuisiers et ébénistes.",
    ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr"), saisie=unique("+Ethmoïde", "Vessie", "Peau du scrotum", "Angiosarcome du foie")))
C(Carte("v70-291-06", "291-12", "sante-publique", "Cancers professionnels", "unique", 4,
    "Amines aromatiques : quel organe ciblent-elles ?",
    ["Vessie"],
    ["Colorants, caoutchouc", "Hématurie"],
    "Anatomie",
    "Exposition dans les colorants, le caoutchouc, la chimie.",
    ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr"), saisie=unique("+Vessie", "Ethmoïde", "Pancréas", "Foie")))
C(Carte("v70-291-07", "291-12", "sante-publique", "Cancers professionnels", "unique", 5,
    "Chlorure de vinyle : quel cancer du foie ?",
    ["Angiosarcome"],
    ["Matières plastiques", "Tableau 52"],
    "Santé publique",
    "Le chlorure de vinyle monomère (PVC) provoque l’angiosarcome hépatique.",
    ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr"), saisie=unique("+Angiosarcome", "Cholangiocarcinome hilaire", "Lymphome hépatique", "Hépatocarcinome fibrolamellaire")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-291-08", "291-07", "sante-publique", "Oncogénétique", "unique", 7,
    "Prédisposition : quel examen de référence proposer à la famille du porteur ?",
    ["Test de la mutation familiale"],
    ["Adulte apparenté", "Consultation dédiée"],
    "Exploration",
    "Le test négatif ramène au risque de la population générale.",
    ("INCa · Oncogénétique et prédispositions héréditaires ; cancers professionnels", "https://www.e-cancer.fr"), saisie=unique("+Test de la mutation familiale", "Scanner annuel", "Caryotype", "Marqueurs tumoraux")))
C(Carte("v70-291-09", "291-12", "sante-publique", "Cancers professionnels", "unique", 7,
    "Cancer professionnel : qui remplit la déclaration de maladie professionnelle ?",
    ["Le malade lui-même"],
    ["Certificat médical joint", "Envoi à la caisse"],
    "Acteur",
    "Délai de deux ans après le lien médical établi.",
    ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr"), saisie=unique("+Le malade lui-même", "L’inspecteur du travail", "L’employeur", "Le préfet")))
C(Carte("v70-291-10", "291-12", "sante-publique", "Cancers professionnels", "unique", 7,
    "Mésothéliome : quel organisme indemnise les victimes ?",
    ["FIVA"],
    ["Amiante", "Cumulable avec la maladie professionnelle"],
    "Acteur",
    "Les ayants droit peuvent aussi le saisir.",
    ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr"), saisie=unique("+FIVA", "ONIAM", "CPAM seule", "ARS")))
C(Carte("v70-291-11", "291-14", "etiologies", "Cancers professionnels", "unique", 7,
    "Viticulteur, plaques kératosiques et cancer cutané : quel toxique ancien ?",
    ["Arsenic"],
    ["Pesticides d’autrefois", "Kératodermie"],
    "Étiologie",
    "Il expose aussi aux cancers bronchique et vésical.",
    ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr"), saisie=unique("+Arsenic", "Mercure", "Aluminium", "Monoxyde de carbone")))
C(Carte("v70-291-12", "291-14", "etiologies", "Cancers professionnels", "unique", 7,
    "Radon dans les sous-sols : quel cancer favorise-t-il ?",
    ["Bronchique"],
    ["Gaz radioactif", "Sol granitique"],
    "Étiologie",
    "Deuxième cause, après le tabac.",
    ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr"), saisie=unique("+Bronchique", "Colique", "Testiculaire", "Ovarien")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-291-13", "291-02", "prises-en-charge", "Oncogénétique", "unique", 8,
    "Variant BRCA trouvé dans une tumeur de l’ovaire : quelle suite ?",
    ["Consultation d’oncogénétique"],
    ["Peut être hérité", "Prise de sang ensuite"],
    "Prise en charge",
    "Une fois sur deux à trois, l’anomalie est germinale.",
    ("INCa · Oncogénétique et prédispositions héréditaires ; cancers professionnels", "https://www.e-cancer.fr"), saisie=unique("+Consultation d’oncogénétique", "Aucune", "Dépistage de toute la famille sans avis", "Nouvelle biopsie")))
C(Carte("v70-291-14", "291-06", "mecanismes", "Hétérogénéité tumorale", "unique", 7,
    "Biopsie unique d’une tumeur : que peut-elle manquer ?",
    ["Un sous-clone"],
    ["Prélèvement local", "Résistance ultérieure"],
    "Mécanisme",
    "L’ADN tumoral circulant reflète plusieurs sites.",
    ("Hanahan D. Hallmarks of cancer: new dimensions. Cancer Discov 2022;12:31-46", "https://doi.org/10.1158/2159-8290.CD-21-1059"), saisie=unique("+Un sous-clone", "Le sexe du patient", "Le stade TNM exact", "La douleur")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-291-15", "291-03", "mecanismes", "Cancérogenèse", "unique", 7,
    "Tumeur sans vaisseaux propres : quelle taille ne peut-elle dépasser ?",
    ["1 à 2 mm"],
    ["Diffusion de l’oxygène", "VEGF"],
    "Seuil",
    "L’hypoxie induit HIF-1, puis l’angiogenèse.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel d’oncologie, item 291", "https://www.e-cancer.fr"), saisie=unique("+1 à 2 mm", "1 à 2 cm", "5 cm", "10 cm")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-291-16", "291-07", "signes", "Oncogénétique", "unique", 7,
    "Premier membre testé d’une famille : comment l’appelle-t-on ?",
    ["Cas index"],
    ["Idéalement une personne malade", "Analyse complète des gènes"],
    "Sémiologie",
    "Apparentés : recherche ciblée.",
    ("INCa · Oncogénétique et prédispositions héréditaires ; cancers professionnels", "https://www.e-cancer.fr"), saisie=unique("+Cas index", "Cas témoin", "Patient zéro", "Receveur")))
C(Carte("v70-291-17", "291-07", "signes", "Oncogénétique", "unique", 7,
    "Mutation TP53 germinale : quel syndrome ?",
    ["Li-Fraumeni"],
    ["Sarcomes, sein jeune, corticosurrénalome", "Radiothérapie évitée"],
    "Génétique",
    "Transmission dominante.",
    ("INCa · Oncogénétique et prédispositions héréditaires ; cancers professionnels", "https://www.e-cancer.fr"), saisie=unique("+Li-Fraumeni", "Lynch", "Cowden", "Von Hippel-Lindau")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-291-18", "291-04", "mecanismes", "Biologie des cancers", "unique", 7,
    "Quelle enzyme rend les cellules cancéreuses immortelles ?",
    ["Télomérase"],
    ["Extrémités des chromosomes", "Absente des cellules normales adultes"],
    "Biologie",
    "Active dans ≈ 90 % des cancers.",
    ("Hanahan D. Hallmarks of cancer: new dimensions. Cancer Discov 2022;12:31-46", "https://doi.org/10.1158/2159-8290.CD-21-1059"), saisie=unique("+Télomérase", "Topoisomérase", "Cyclo-oxygénase", "Transaminase")))
C(Carte("v70-291-19", "291-04", "mecanismes", "Biologie des cancers", "unique", 7,
    "Effet Warburg : quel métabolisme privilégie la tumeur ?",
    ["Glycolyse"],
    ["Même en présence d’oxygène", "Exploité par la TEP"],
    "Mécanisme",
    "Lactates.",
    ("Hanahan D. Hallmarks of cancer: new dimensions. Cancer Discov 2022;12:31-46", "https://doi.org/10.1158/2159-8290.CD-21-1059"), saisie=unique("+Glycolyse", "Lipolyse seule", "Photosynthèse", "Cétogenèse")))
C(Carte("v70-291-20", "291-05", "mecanismes", "Oncogénétique", "unique", 7,
    "Gène suppresseur de tumeur : combien d’allèles à inactiver ?",
    ["Deux"],
    ["Knudson", "Rétinoblastome"],
    "Génétique",
    "Oncogène : un allèle suffit.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel d’oncologie, item 291", "https://www.e-cancer.fr"), saisie=unique("+Deux", "Un", "Trois", "Aucun")))
C(Carte("v70-291-21", "291-05", "mecanismes", "Oncogénétique", "unique", 7,
    "TP53 : quel rôle normal dans la cellule ?",
    ["Arrêt du cycle ou apoptose"],
    ["Gardien du génome", "Li-Fraumeni"],
    "Mécanisme",
    "Muté dans la moitié des cancers.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel d’oncologie, item 291", "https://www.e-cancer.fr"), saisie=unique("+Arrêt du cycle ou apoptose", "Accélérer la division", "Transporter le glucose", "Produire des hormones")))
C(Carte("v70-291-22", "291-08", "etiologies", "Oncogénétique", "unique", 7,
    "Polypes hamartomateux et taches pigmentées des lèvres : quel syndrome ?",
    ["Peutz-Jeghers"],
    ["Gène STK11", "Invagination du grêle"],
    "Étiologie",
    "Risque digestif, mammaire, pancréatique.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel d’oncologie, item 291", "https://www.e-cancer.fr"), saisie=unique("+Peutz-Jeghers", "Recklinghausen", "Cowden", "Li-Fraumeni")))
C(Carte("v70-291-23", "291-11", "medicaments", "Anomalies génétiques", "unique", 7,
    "Fusion ALK d’un cancer bronchique : quel type de traitement ?",
    ["Inhibiteur de tyrosine kinase"],
    ["Alectinib, lorlatinib", "Jeune non fumeur"],
    "Repère",
    "Diffusion cérébrale bonne.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel d’oncologie, item 291", "https://www.e-cancer.fr"), saisie=unique("+Inhibiteur de tyrosine kinase", "Radiothérapie", "Taxane", "Anti-VEGF")))
C(Carte("v71-291-01", "291-07", "sante-publique", "Le premier de la famille", "unique", 1,
    "Premier apparenté atteint à être testé en oncogénétique : quel nom ?",
    ["Cas index"],
    ["Test ciblé ensuite", "Arbre familial"],
    "Terme",
    "Une fois la mutation connue, on teste les apparentés.",
    ("INCa · Oncogénétique et prédispositions héréditaires ; cancers professionnels", "https://www.e-cancer.fr"), saisie=unique("+Cas index", "Témoin apparié", "Porteur sain", "Propositus secondaire")))
C(Carte("v71-291-02", "291-07", "mecanismes", "Une chance sur deux", "unique", 1,
    "BRCA, Lynch, polypose APC : quel mode de transmission ?",
    ["Autosomique dominant"],
    ["50 % à chaque enfant", "Les deux sexes"],
    "Transmission",
    "MUTYH fait exception : sa transmission est récessive.",
    ("INCa · Oncogénétique et prédispositions héréditaires ; cancers professionnels", "https://www.e-cancer.fr"), saisie=unique("+Autosomique dominant", "Lié à l’X récessif", "Autosomique récessif", "Mitochondrial")))
C(Carte("v71-291-03", "291-07", "maladies", "Des tumeurs dans tous les sens", "unique", 3,
    "Sarcome à 12 ans, sein à 28 ans, surrénale chez le frère : quel syndrome ?",
    ["Li-Fraumeni"],
    ["TP53", "Éviter les rayons"],
    "Syndrome",
    "La radiothérapie est évitée autant que possible.",
    ("INCa · Oncogénétique et prédispositions héréditaires ; cancers professionnels", "https://www.e-cancer.fr"), saisie=unique("+Li-Fraumeni", "Von Hippel-Lindau", "Cowden", "Peutz-Jeghers")))
C(Carte("v71-291-04", "291-07", "signes", "Trop jeune pour un cancer", "unique", 1,
    "Arbre généalogique et cancers : quel élément alerte le plus ?",
    ["Cancers à un âge jeune"],
    ["Même lignée", "Tumeurs multiples"],
    "Élément",
    "Deux cancers chez la même personne alertent aussi.",
    ("INCa · Oncogénétique et prédispositions héréditaires ; cancers professionnels", "https://www.e-cancer.fr"), saisie=unique("+Cancers à un âge jeune", "Cancers liés au tabac", "Cancers après 80 ans", "Cancers professionnels")))
C(Carte("v71-291-05", "291-12", "sante-publique", "L’amiante en tête", "unique", 1,
    "Amiante, silice, radon, gaz diesel : quel cancer provoquent-ils surtout ?",
    ["Cancer bronchique"],
    ["Tableaux 30 et 30 bis", "Synergie avec le tabac"],
    "Cancer",
    "Le tabac n’empêche pas la reconnaissance.",
    ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr"), saisie=unique("+Cancer bronchique", "Cancer du pancréas", "Cancer du sein", "Leucémie")))
C(Carte("v71-291-06", "291-12", "maladies", "La sciure du menuisier", "unique", 1,
    "Quel sinus surveille-t-on par nasofibroscopie chez les ébénistes ?",
    ["Ethmoïde"],
    ["Tableau 47", "Adénocarcinome"],
    "Siège",
    "La latence dépasse souvent vingt ans.",
    ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr"), saisie=unique("+Ethmoïde", "Larynx", "Cavum", "Sinus frontal")))
C(Carte("v71-291-07", "291-12", "maladies", "Les colorants dans les urines", "unique", 1,
    "Teinture, caoutchouc, goudrons : quel organe creux risque un cancer ?",
    ["Vessie"],
    ["Hématurie", "Cytologie urinaire"],
    "Organe",
    "Le tabac contient aussi ces substances.",
    ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr"), saisie=unique("+Vessie", "Œsophage", "Estomac", "Vésicule")))
C(Carte("v71-291-08", "291-12", "maladies", "Le plastique et le foie", "unique", 3,
    "Ouvrier du PVC nettoyant des cuves : quelle tumeur vasculaire du foie ?",
    ["Angiosarcome"],
    ["Tableau 52", "Très rare"],
    "Tumeur",
    "Elle est exceptionnelle hors exposition.",
    ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr"), saisie=unique("+Angiosarcome", "Hémangiome caverneux", "Hépatoblastome", "Adénome")))
C(Carte("v71-291-09", "291-12", "sante-publique", "À lui de signer", "unique", 1,
    "Reconnaissance en maladie professionnelle : qui envoie le dossier à la CPAM ?",
    ["Le malade lui-même"],
    ["Certificat médical initial joint", "Deux ans de délai"],
    "Déclarant",
    "Le médecin fournit seulement le certificat médical initial.",
    ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr"), saisie=unique("+Le malade lui-même", "L’employeur", "Le médecin du travail", "Le syndicat")))
C(Carte("v71-291-10", "291-12", "sante-publique", "Un fonds pour l’amiante", "unique", 2,
    "Plaques pleurales ou mésothéliome : quel fonds indemnise ?",
    ["FIVA"],
    ["Victimes de l’amiante", "Ayants droit aussi"],
    "Organisme",
    "Il indemnise aussi les familles et les expositions environnementales.",
    ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr"), saisie=unique("+FIVA", "ONIAM", "MDPH", "CMU")))
C(Carte("v71-291-11", "291-08", "maladies", "Des lèvres tachetées", "unique", 2,
    "Taches brunes péribuccales et invagination à dix ans : quel syndrome ?",
    ["Peutz-Jeghers"],
    ["Polypes hamartomateux", "Gène STK11"],
    "Syndrome",
    "Le risque de cancer digestif, mammaire et pancréatique est élevé.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel d’oncologie, item 291", "https://www.e-cancer.fr"), saisie=unique("+Peutz-Jeghers", "Gardner", "Cowden", "Lynch")))
C(Carte("v71-291-12", "291-06", "biologie", "Une prise de sang plutôt qu’une aiguille", "unique", 2,
    "Rechute sous inhibiteur d’EGFR : que chercher dans le plasma pour comprendre ?",
    ["ADN tumoral circulant"],
    ["Biopsie liquide", "T790M"],
    "Marqueur",
    "On parle de biopsie liquide.",
    ("Hanahan D. Hallmarks of cancer: new dimensions. Cancer Discov 2022;12:31-46", "https://doi.org/10.1158/2159-8290.CD-21-1059"), saisie=unique("+ADN tumoral circulant", "ARN viral", "Alpha-fœtoprotéine sérique", "Auto-anticorps")))
C(Carte("v71-291-13", "291-06", "mecanismes", "L’hétérogénéité se cache", "unique", 2,
    "Deux prélèvements d’une même tumeur, deux profils : qu’aurait manqué le premier seul ?",
    ["Un sous-clone"],
    ["Évolution branchée", "Résistance préexistante"],
    "Angle mort",
    "Il peut porter la mutation de résistance.",
    ("Hanahan D. Hallmarks of cancer: new dimensions. Cancer Discov 2022;12:31-46", "https://doi.org/10.1158/2159-8290.CD-21-1059"), saisie=unique("+Un sous-clone", "Un ganglion", "Une infection", "Une cicatrice")))
C(Carte("v71-291-14", "291-11", "medicaments", "Une clé dans la serrure", "unique", 1,
    "Réarrangement d’ALK, non-fumeuse de 42 ans : quelle famille prescrire ?",
    ["Inhibiteur de tyrosine kinase"],
    ["Alectinib", "Passage cérébral"],
    "Famille",
    "L’alectinib en est un exemple, efficace au cerveau.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel d’oncologie, item 291", "https://www.e-cancer.fr"), saisie=unique("+Inhibiteur de tyrosine kinase", "Inhibiteur de PARP", "Anticorps monoclonal anti-CD20", "Anti-aromatase")))
C(Carte("v71-291-15", "291-14", "etiologies", "Une fibre et trente ans", "unique", 1,
    "Quel matériau d’isolation explique la majorité des cancers de la plèvre ?",
    ["Amiante"],
    ["Interdit depuis 1997", "Tableaux 30 et 30 bis"],
    "Matériau",
    "Il est interdit en France depuis 1997.",
    ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr"), saisie=unique("+Amiante", "Laine de mouton", "Silice", "Ciment frais")))
C(Carte("v71-291-16", "291-14", "etiologies", "Un solvant et la moelle", "unique", 2,
    "Raffinerie, exposition ancienne au benzène : quelle hémopathie maligne redouter ?",
    ["Leucémie aiguë myéloïde"],
    ["Tableau 4", "Myélodysplasie auparavant parfois"],
    "Hémopathie",
    "Une myélodysplasie la précède parfois.",
    ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr"), saisie=unique("+Leucémie aiguë myéloïde", "Maladie de Hodgkin", "Myélome multiple", "Lymphome du MALT")))
C(Carte("v71-291-17", "291-14", "etiologies", "Vingt ans dans les fumées", "unique", 2,
    "Conducteur d’engins de mine : quel cancer les émissions diesel favorisent-elles ?",
    ["Cancer bronchopulmonaire"],
    ["Groupe 1 du CIRC", "Vessie possible"],
    "Cancer",
    "Elles sont classées cancérogènes certaines par le CIRC.",
    ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr"), saisie=unique("+Cancer bronchopulmonaire", "Cancer du sein", "Mélanome", "Cancer de la thyroïde")))
C(Carte("v71-291-18", "291-14", "etiologies", "Un poison des vignes", "unique", 3,
    "Kératoses des paumes et carcinomes chez un ancien vigneron : quel toxique en cause ?",
    ["Arsenic"],
    ["Traitements interdits en 2001", "Angiosarcome du foie aussi"],
    "Toxique",
    "Il provoque aussi un angiosarcome du foie.",
    ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr"), saisie=unique("+Arsenic", "Plomb", "Mercure", "Cuivre seul")))
C(Carte("v71-291-19", "291-14", "etiologies", "Un gaz sorti du granit", "unique", 2,
    "Maison bretonne mal ventilée, gaz radioactif du sol : quel cancer craindre ?",
    ["Bronchique"],
    ["Deuxième cause après le tabac", "Aérer le sous-sol"],
    "Siège",
    "Il en est la deuxième cause après le tabac.",
    ("INRS · Cancers professionnels, agents cancérogènes et tableaux de maladies professionnelles", "https://www.inrs.fr"), saisie=unique("+Bronchique", "Thyroïdien", "Cutané", "Osseux")))
C(Carte("v71-291-20", "291-02", "biologie", "Un tube plutôt qu’un bistouri", "unique", 1,
    "Rechercher une mutation héritée de BRCA1 : à partir de quoi travaille le laboratoire ?",
    ["Prise de sang"],
    ["ADN des leucocytes", "Consentement écrit"],
    "Prélèvement",
    "On extrait l’ADN des leucocytes.",
    ("INCa · Oncogénétique et prédispositions héréditaires ; cancers professionnels", "https://www.e-cancer.fr"), saisie=unique("+Prise de sang", "Biopsie de la tumeur", "Frottis du col", "Urines du matin")))
C(Carte("v71-291-21", "291-02", "prises-en-charge", "Du tissu à la famille", "unique", 3,
    "Mutation BRCA2 dans la pièce opératoire d’un cancer ovarien : vers qui diriger la patiente ?",
    ["Consultation d’oncogénétique"],
    ["Mutation peut-être héritée", "Test des apparentés"],
    "Orientation",
    "Elle précise si la mutation est héritée.",
    ("INCa · Oncogénétique et prédispositions héréditaires ; cancers professionnels", "https://www.e-cancer.fr"), saisie=unique("+Consultation d’oncogénétique", "Consultation d’addictologie", "Centre de dépistage du VIH", "Médecine du travail")))
C(Carte("v71-291-22", "291-03", "mecanismes", "Trop loin du capillaire", "unique", 7,
    "Angiogenèse tumorale non enclenchée : à quelle dimension la croissance stagne-t-elle ?",
    ["1 à 2 mm"],
    ["VEGF", "Hypoxie"],
    "Dimension",
    "L’hypoxie stabilise HIF, qui stimule le VEGF.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel d’oncologie, item 291", "https://www.e-cancer.fr"), saisie=unique("+1 à 2 mm", "0,01 mm", "1 à 2 cm", "5 cm")))
C(Carte("v71-291-23", "291-01", "mecanismes", "Pas encore un vrai cancer", "unique", 6,
    "Tumeur intraépithéliale : quelle limite n’a pas été dépassée ?",
    ["Membrane basale non franchie"],
    ["Aucune métastase possible", "pTis"],
    "Limite",
    "Sans vaisseau dans l’épithélium, elle ne peut pas essaimer.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel d’oncologie, item 291", "https://www.e-cancer.fr"), saisie=unique("+Membrane basale non franchie", "Capsule de l’organe intacte", "Ganglion sentinelle sain", "Séreuse non perforée")))
C(Carte("v71-291-24", "291-05", "mecanismes", "L’hypothèse de Knudson", "unique", 7,
    "Knudson et le rétinoblastome : combien d’événements génétiques faut-il ?",
    ["Deux"],
    ["RB1", "Forme héréditaire plus précoce"],
    "Nombre",
    "Dans la forme héréditaire, le premier est déjà présent à la naissance.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel d’oncologie, item 291", "https://www.e-cancer.fr"), saisie=unique("+Deux", "Un", "Cinq", "Dix")))
C(Carte("v71-291-25", "291-05", "mecanismes", "Le gardien du génome", "unique", 7,
    "ADN endommagé : que déclenche la protéine p53 ?",
    ["Arrêt du cycle ou apoptose"],
    ["Réparation", "Li-Fraumeni"],
    "Effet",
    "Sa perte laisse se multiplier des cellules altérées.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel d’oncologie, item 291", "https://www.e-cancer.fr"), saisie=unique("+Arrêt du cycle ou apoptose", "Division accélérée ou migration", "Fusion des chromosomes", "Angiogenèse et invasion")))
C(Carte("v71-291-26", "291-09", "complications", "Des saignements qui comptent", "unique", 6,
    "Métrorragies chez une femme porteuse d’une mutation MLH1 : quel cancer craindre ?",
    ["Cancer de l’endomètre"],
    ["Dès 30 à 35 ans", "Biopsie à la pipelle"],
    "Cancer",
    "Une hystérectomie préventive se discute après les grossesses.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel d’oncologie, item 291", "https://www.e-cancer.fr"), saisie=unique("+Cancer de l’endomètre", "Cancer du vagin", "Cancer du sein", "Cancer de la vulve")))
C(Carte("v71-291-27", "291-07", "sante-publique", "Un point commun à trois noms", "unique", 6,
    "Lynch, Li-Fraumeni, Cowden : à quelle catégorie appartiennent-ils ?",
    ["Syndromes de prédisposition"],
    ["Mutation constitutionnelle", "Consultation d’oncogénétique"],
    "Catégorie",
    "Ils expliquent 5 à 10 % des cancers.",
    ("INCa · Oncogénétique et prédispositions héréditaires ; cancers professionnels", "https://www.e-cancer.fr"), saisie=unique("+Syndromes de prédisposition", "Syndromes paranéoplasiques", "Syndromes de lyse tumorale", "Syndromes carcinoïdes")))
C(Carte("v71-291-28", "291-04", "mecanismes", "Du sucre même avec de l’air", "unique", 7,
    "Cellule cancéreuse bien oxygénée : quelle voie du glucose préfère-t-elle pourtant ?",
    ["La glycolyse"],
    ["Lactate produit", "Principe de la TEP"],
    "Voie",
    "C’est l’effet Warburg.",
    ("Hanahan D. Hallmarks of cancer: new dimensions. Cancer Discov 2022;12:31-46", "https://doi.org/10.1158/2159-8290.CD-21-1059"), saisie=unique("+La glycolyse", "La bêta-oxydation", "La cétogenèse", "Le cycle de l’urée")))
