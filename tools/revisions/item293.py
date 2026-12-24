"""Item 293 · Le médecin préleveur de cellules et de tissus pour l’anatomie et cytologie pathologiques."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

ACP = ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org")
INCA = ("INCa · Recommandations pré-analytiques pour les tests moléculaires et les tumorothèques", "https://www.e-cancer.fr")

LOT = Lot(items=[293], theme={293: "prevention"}, icone={293: "scan"}, etiquette={293: "Anatomie pathologique"})
C = LOT.cartes.append

C(Carte("acp-realisation", "293-01", "methodologie", "Réaliser un prélèvement tissulaire", "multi", 1,
    "Quelles règles respecter lors d’une biopsie destinée à l’anatomie pathologique ?",
    ["Prélèvement représentatif, non écrasé, fixé immédiatement"],
    ["Fixation", "Ischémie froide"],
    "Phase pré-analytique",
    "Prélèvement représentatif de la lésion (en zone non nécrotique, en bordure pour une ulcération, en nombre suffisant), manipulé sans écrasement ni dessèchement, immergé immédiatement dans un fixateur adapté : formol tamponné à 4 % en volume suffisant (environ 10 fois le volume du tissu), avec un délai d’ischémie froide le plus court possible (moins d’une heure) et une durée de fixation de 6 à 72 heures (indispensable à la fiabilité de l’immunohistochimie et des tests moléculaires). Cytologie : étalement et fixation immédiats (alcool, milieu liquide) ou envoi rapide.",
    ACP, saisie=multiple("+Prélèvement représentatif de la lésion", "+Absence d’écrasement", "+Immersion rapide dans le formol tamponné", "+Volume de fixateur suffisant", "Conservation à sec 24 heures avant fixation", "Écrasement du fragment pour l’étaler")))
C(Carte("acp-transmission", "293-02", "methodologie", "Transmettre un prélèvement", "truefalse", 2,
    "Transmission d’un prélèvement au laboratoire d’ACP : vrai ou faux ?",
    ["Pot identifié, fiche jointe, emballage sécurisé"],
    ["Identification", "Délai"],
    "Transmission",
    "Chaque pot est identifié (nom, prénom, date de naissance, nature et site du prélèvement, latéralité), accompagné de la fiche de demande, et acheminé dans un emballage sécurisé (triple emballage, absorbant) adapté au risque biologique et chimique (formol), dans un délai compatible avec la conservation ; les prélèvements frais (non fixés) doivent arriver très rapidement, sans délai, au laboratoire. Un prélèvement non identifié ne peut être analysé. La traçabilité couvre toute la chaîne pré-analytique.",
    ACP, saisie=vrai_faux("V Chaque pot porte l’identité du patient et le site | Le site du prélèvement n’a pas à figurer sur le pot", "V La fiche de demande accompagne le prélèvement | La fiche de demande est facultative", "V Un prélèvement frais doit arriver sans délai | Un prélèvement frais peut attendre le lendemain", "F Un pot non identifié peut être analysé si urgent", "F Les pots de plusieurs patients peuvent être regroupés sans étiquette")))
C(Carte("acp-fiche", "293-03", "methodologie", "Fiche de renseignements", "multi", 1,
    "Quelles informations doivent figurer sur la fiche de demande d’examen anatomopathologique ?",
    ["Identité, site, contexte clinique, question posée"],
    ["Contexte", "Délais"],
    "Fiche de renseignements",
    "Fiche de demande : identité du patient et du médecin préleveur (coordonnées), date et heure du prélèvement et de la mise en fixateur, nature et site précis du prélèvement (latéralité, nombre de fragments, repères d’orientation), renseignements cliniques (symptômes, aspect endoscopique ou radiologique, hypothèse diagnostique), antécédents pertinents (cancer, greffe, immunodépression), traitements antérieurs (chimiothérapie, radiothérapie, hormonothérapie qui modifient l’aspect des tissus), question posée, caractère urgent. Une fiche incomplète expose à des erreurs d’interprétation.",
    ACP, saisie=multiple("+Site précis et latéralité", "+Heure de mise dans le fixateur", "+Hypothèse diagnostique", "+Traitements antérieurs comme la radiothérapie", "Numéro de sécurité sociale du médecin", "Profession des parents")))
C(Carte("acp-fiche-pieges", "293-03", "methodologie", "Renseignements cliniques indispensables", "single", 2,
    "Biopsie mammaire après chimiothérapie néoadjuvante : quelle information est indispensable pour le pathologiste ?",
    ["Traitement néoadjuvant reçu"],
    ["Remaniements", "Réponse"],
    "Fiche de renseignements",
    "Les traitements antérieurs (chimiothérapie néoadjuvante, radiothérapie, hormonothérapie) modifient profondément l’aspect des tissus (fibrose, atypies réactionnelles, disparition partielle de la tumeur) : le pathologiste doit en être informé pour évaluer la réponse thérapeutique (score de réponse) et ne pas méconnaître un résidu tumoral ou surinterpréter des atypies radiques. De même, signaler une grossesse, une immunodépression, un antécédent de cancer (métastase possible), un médicament (biopsie hépatique ou cutanée).",
    ACP, saisie=unique("+La cure déjà reçue", "Le groupe sanguin", "Le poids de la patiente", "Le nom du laboratoire de ville")))
C(Carte("acp-techniques", "293-04", "methodologie", "Techniques morphologiques", "match", 2,
    "Associez chaque technique morphologique à son apport.",
    ["Immunohistochimie → expression de protéines (HER2, RH)"],
    ["HES", "FISH"],
    "Techniques morphologiques",
    "Chaîne technique : examen macroscopique, échantillonnage, inclusion en paraffine, coupes, coloration standard HES (hématéine-éosine-safran) pour l’analyse morphologique ; colorations spéciales (PAS pour les champignons et le mucus, Ziehl pour les mycobactéries, rouge Congo pour l’amylose) ; immunohistochimie (anticorps marqués : origine d’une tumeur, facteurs pronostiques et prédictifs comme récepteurs hormonaux, HER2, PD-L1, Ki67) ; hybridation in situ (FISH : amplification de HER2, translocations). Le compte rendu intègre ces données et les classifications (TNM, grade).",
    ACP, saisie=appariement(("Coloration HES", "Analyse morphologique standard"), ("Immunohistochimie", "Expression de protéines comme HER2"), ("Hybridation in situ", "Amplification ou translocation génique"), ("Rouge Congo", "Mise en évidence de l’amylose"))))
C(Carte("acp-moleculaire", "293-05", "biologie", "Biologie moléculaire sur tissu", "multi", 2,
    "Quelles conditions permettent une analyse moléculaire fiable sur prélèvement tumoral ?",
    ["Fixation formol bien conduite, cellularité tumorale suffisante"],
    ["ADN", "Cellularité"],
    "Biologie moléculaire",
    "Les analyses moléculaires (PCR, séquençage de nouvelle génération : mutations EGFR, KRAS, BRAF, fusions ALK, instabilité microsatellitaire) sont réalisées sur ADN ou ARN extraits du tissu fixé et inclus en paraffine ou congelé. Conditions : fixation au formol tamponné (pas de fixateurs acides comme le Bouin, qui dégradent l’ADN), délai d’ischémie froide court, durée de fixation maîtrisée, pourcentage de cellules tumorales suffisant (évalué par le pathologiste, en général au moins 10-20 %), quantité de matériel suffisante. Elles guident les thérapies ciblées (plateformes de génétique moléculaire de l’INCa).",
    INCA, saisie=multiple("+Fixation au formol tamponné", "+Délai d’ischémie froide court", "+Proportion suffisante de cellules tumorales", "+Sélection de la zone par le pathologiste", "Fixation au liquide de Bouin", "Congélation après 48 heures à température ambiante")))
C(Carte("acp-extemporane", "293-06", "methodologie", "Examen extemporané", "truefalse", 1,
    "Examen extemporané : vrai ou faux ?",
    ["Examen per-opératoire sur tissu congelé"],
    ["Congélation", "Geste chirurgical"],
    "Examen extemporané",
    "L’examen extemporané est un examen anatomopathologique réalisé pendant l’intervention, sur tissu frais congelé, rendu en 20 à 30 minutes, dans le but de modifier le geste chirurgical : nature bénigne ou maligne d’une lésion, qualité des marges d’exérèse, envahissement d’un ganglion sentinelle, représentativité d’un prélèvement. Ses limites (qualité morphologique moindre, lésions de petite taille, os, tissu adipeux, lymphomes) imposent une confirmation systématique sur l’examen définitif en paraffine. Il nécessite une planification avec le laboratoire et un prélèvement non fixé.",
    ACP, saisie=vrai_faux("V Il est réalisé sur tissu frais congelé", "V Son résultat doit pouvoir modifier le geste opératoire | Son résultat ne modifie pas le geste opératoire", "V Il est confirmé par l’examen définitif", "F Il se réalise sur un prélèvement fixé au formol", "F Il remplace l’examen définitif")))
C(Carte("acp-frais", "293-07", "methodologie", "Tumeurs à adresser à l’état frais", "multi", 2,
    "Quelles tumeurs doivent être adressées à l’état frais au laboratoire d’ACP ?",
    ["Lymphomes, tumeurs de l’enfant, sarcomes"],
    ["Congélation", "Tumorothèque"],
    "Prélèvements à l’état frais",
    "Doivent impérativement être adressés frais (non fixés), immédiatement, au laboratoire : suspicion de lymphome (ganglion, masse), tumeurs de l’enfant, sarcomes et tumeurs rares, pour permettre la congélation d’un fragment (tumorothèque) et des techniques spécifiques (cytométrie en flux, cytogénétique, biologie moléculaire sur matériel congelé), avant fixation du reste. Le pathologiste oriente le tissu. Autres prélèvements frais : biopsies rénales, musculaires et nerveuses (immunofluorescence, microscopie électronique), examen extemporané.",
    INCA, saisie=multiple("+Ganglion suspect de lymphome", "+Tumeur solide de l’enfant", "+Sarcome", "Polype colique de 5 mm", "Biopsie gastrique pour Helicobacter pylori")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "acp-realisation": "lot-293-01",
    "acp-transmission": "lot-293-02",
    "acp-fiche": "lot-293-03",
    "acp-techniques": "lot-293-04",
    "acp-moleculaire": "lot-293-05",
    "acp-extemporane": "lot-293-06",
    "acp-frais": "lot-293-07"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("acp-w-fiche1", "293-03", "methodologie", "Fiche de renseignements ACP", "single", 6,
    "Fiche de demande d’examen anatomopathologique : information clinique indispensable ?",
    ["Contexte et hypothèse du prescripteur"],
    ["Contexte", "Traitement antérieur", "Siège"],
    "Contenu",
    "Fiche ACP : identité, préleveur, date et heure, nature et siège du prélèvement, renseignements cliniques, traitements antérieurs (chimiothérapie, radiothérapie), hypothèse diagnostique, examens demandés.",
    ACP, saisie=unique("+Contexte et hypothèse du prescripteur", "Groupe sanguin", "Numéro de chambre", "Coordonnées complètes de la famille proche")))
C(Carte("acp-w-fiche2", "293-03", "methodologie", "Fiche de renseignements ACP", "single", 6,
    "Fiche ACP d’une pièce tissulaire : horaire à noter pour les analyses moléculaires ?",
    ["Heure de mise en fixateur"],
    ["Ischémie froide", "Formol", "Délai"],
    "Traçabilité",
    "Noter l’heure du prélèvement et de mise en fixateur (durée d’ischémie froide < 1 h idéalement) ; la durée de fixation conditionne la qualité des analyses immunohistochimiques et moléculaires.",
    INCA, saisie=unique("+Heure de mise en fixateur", "Heure du repas", "Heure de l’anesthésie", "Heure de sortie de bloc du chirurgien")))
C(Carte("acp-w-real", "293-01", "methodologie", "Réalisation d’un prélèvement", "single", 6,
    "Prélèvement tissulaire pour histologie standard : fixateur de référence ?",
    ["Formol tamponné à 4 %"],
    ["Fixation", "Volume", "Paraffine"],
    "Fixation",
    "Fixation : formol tamponné à 4 % (volume ≥ 10 fois celui de la pièce), 6 à 48 h ; pas de fixation si examen extemporané, cytogénétique, cryopréservation ou lymphome suspecté (état frais).",
    ACP, saisie=unique("+Formol tamponné à 4 %", "Sérum physiologique", "Alcool à 70 %", "Eau stérile pour préparation injectable")))
C(Carte("acp-w-transm", "293-02", "methodologie", "Transmission des prélèvements", "single", 6,
    "Prélèvement tissulaire à l’état frais : délai d’acheminement au laboratoire ?",
    ["Immédiat"],
    ["Moins de 30 minutes", "Coursier", "Ischémie"],
    "Délai",
    "État frais : acheminement immédiat (< 30 min) au laboratoire d’ACP, sur compresse humide, sans fixateur ; prélèvement fixé : délai moins critique, flacon étanche identifié avec la fiche.",
    ACP, saisie=unique("+Immédiat", "Dans les 48 heures", "Le lendemain", "En fin de semaine")))
C(Carte("acp-w-ihc", "293-04", "methodologie", "Techniques morphologiques", "single", 6,
    "Technique révélant un antigène sur coupe tissulaire par anticorps ?",
    ["Immunohistochimie"],
    ["Marquage", "Anticorps", "Coupe"],
    "Technique",
    "Techniques morphologiques : coloration standard HES, colorations spéciales, immunohistochimie (anticorps : origine, diagnostic, facteurs prédictifs : RH, HER2, PD-L1), hybridation in situ.",
    ACP, saisie=unique("+Immunohistochimie", "Cytométrie en flux", "Spectrométrie de masse", "Électrophorèse des protéines")))
C(Carte("acp-w-mol", "293-05", "methodologie", "Biologie moléculaire tissulaire", "single", 6,
    "Cancer bronchique non à petites cellules : analyse moléculaire guidant la thérapie ciblée ?",
    ["Recherche de mutation EGFR"],
    ["Séquençage", "Thérapie ciblée", "Prédictif"],
    "Biomarqueur",
    "Biologie moléculaire sur tissu : séquençage (EGFR, KRAS, BRAF), réarrangements (ALK, ROS1 par FISH ou séquençage), instabilité microsatellitaire ; réalisée sur plateformes INCa à partir du bloc tumoral.",
    INCA, saisie=unique("+Recherche de mutation EGFR", "Caryotype sanguin", "Dosage de l’ACE", "Typage HLA de classe I et II")))
C(Carte("acp-w-extemp", "293-06", "methodologie", "Examen extemporané", "single", 6,
    "Examen extemporané : objectif ?",
    ["Orienter le geste chirurgical en cours"],
    ["Peropératoire", "Congélation", "Marges"],
    "Intérêt",
    "Extemporané : examen peropératoire sur tissu frais congelé, réponse en 20-30 min, pour adapter le geste (malignité, marges, ganglion sentinelle) ; diagnostic à confirmer sur prélèvement fixé.",
    ACP, saisie=unique("+Orienter le geste chirurgical en cours", "Remplacer l’examen définitif", "Rechercher des mutations", "Dater précisément l’ancienneté de la lésion")))
C(Carte("acp-w-frais", "293-07", "methodologie", "Tumeurs à adresser à l’état frais", "single", 6,
    "Adénopathie suspecte de lymphome : modalité d’envoi de la biopsie ?",
    ["Frais, sans fixateur"],
    ["Sans formol", "Congélation", "Cytogénétique"],
    "Conditionnement",
    "À adresser à l’état frais : lymphomes, tumeurs pédiatriques, sarcomes, tumeurs rares, tumeurs pour tumorothèque, examens extemporanés ; permet congélation, cytogénétique, cytométrie.",
    ACP, saisie=unique("+Frais, sans fixateur", "Dans le formol", "Dans l’alcool", "Dans du liquide de Bouin")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("acp-x-fi1", "293-03", "prises-en-charge", "Fiche de demande d’examen anatomopathologique", "multi", 5,
    "Fiche de demande d’examen anatomopathologique : informations sur le prélèvement ?",
    ["Nombre de fragments", "Repères d’orientation", "Heure de mise en fixateur", "Médecin préleveur"],
    ["Pièce", "Fils", "Horaire", "Contact"],
    "Contenu",
    "Fiche de demande : identité du patient et du médecin préleveur, site et nature du prélèvement, nombre de fragments, repères d’orientation (fils), heure de prélèvement et de mise en fixateur, renseignements cliniques, hypothèse diagnostique, traitements antérieurs. Une fiche incomplète expose à des erreurs d’interprétation.",
    ACP, saisie=multiple("+Nombre de fragments", "+Repères d’orientation", "+Heure de mise en fixateur", "+Médecin préleveur", "Groupe sanguin", "Numéro de sécurité sociale du préleveur")))
C(Carte("acp-x-fi2", "293-03", "seuils", "Pré-analytique en anatomopathologie", "single", 5,
    "Pièce opératoire tumorale : durée d’ischémie froide idéale ?",
    ["Moins d’une heure"],
    ["Fixation", "Délai", "Biologie moléculaire"],
    "Qualité pré-analytique",
    "La durée d’ischémie froide (entre exérèse et fixation) doit être idéalement < 1 h ; la durée de fixation conditionne la qualité des analyses immunohistochimiques et moléculaires.",
    ACP, saisie=unique("+Moins d’une heure", "Moins de 24 heures", "Moins d’une semaine", "Sans importance")))
C(Carte("acp-x-fi3", "293-03", "prises-en-charge", "Renseignements cliniques en anatomopathologie", "truefalse", 5,
    "Traitements antérieurs sur la fiche ACP : vrai ou faux ?",
    ["Vrai"],
    ["Rayons", "Réponse", "Atypies"],
    "Pièges d’interprétation",
    "Le pathologiste doit être informé d’une chimiothérapie, radiothérapie ou hormonothérapie antérieure, qui modifient l’aspect des tissus : évaluer la réponse thérapeutique (disparition partielle de la tumeur), ne pas méconnaître un résidu tumoral et ne pas surinterpréter des atypies radiques.",
    ACP, saisie=vrai_faux("V Une radiothérapie peut donner des atypies trompeuses | Une radiothérapie ne modifie pas les tissus",
                         "V La réponse à une chimiothérapie néoadjuvante s’évalue | La réponse à une chimiothérapie néoadjuvante est invisible",
                         "V L’hormonothérapie antérieure est à signaler | L’hormonothérapie antérieure est inutile à signaler")))
C(Carte("acp-x-fi4", "293-03", "prises-en-charge", "Fiche de demande d’examen anatomopathologique", "single", 4,
    "Pièce d’exérèse tumorale : élément permettant d’évaluer les marges ?",
    ["Repères d’orientation"],
    ["Fils", "Limites", "Chirurgien"],
    "Marges",
    "Les repères d’orientation (fils, encre) posés par le chirurgien et décrits sur la fiche permettent au pathologiste de situer les marges d’exérèse et de dire quelle berge est envahie.",
    ACP, saisie=unique("+Repères d’orientation", "Poids du patient", "Heure du repas", "Groupe sanguin du patient")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("acp-g-mol1", "293-05", "biologie", "Biologie moléculaire : fixateur", "single", 6,
    "Biopsie tumorale destinée à une analyse moléculaire : fixateur recommandé ?",
    ["Formol tamponné"],
    ["ADN", "Fixation"],
    "Préanalytique",
    "Fixation en formol tamponné à 4 %, délai d’ischémie court, durée de fixation de 6 à 48 h ; éviter le Bouin et les fixateurs acides qui dégradent l’ADN ; la cellularité tumorale doit être évaluée par le pathologiste.",
    ACP, saisie=unique("+Formol tamponné", "Liquide de Bouin", "Alcool-acide de Carnoy", "Glutaraldéhyde")))
C(Carte("acp-g-frais1", "293-07", "methodologie", "État frais : délai", "single", 5,
    "Biopsie ganglionnaire envoyée à l’état frais : contrainte d’acheminement ?",
    ["Acheminement rapide au laboratoire"],
    ["Fraîcheur", "Congélation"],
    "Transport",
    "Prélèvement adressé frais (lymphome, sarcome, tumeur de l’enfant) : acheminement rapide au laboratoire, sans fixateur, pour permettre congélation (tumorothèque), cytogénétique et biologie moléculaire.",
    ACP, saisie=unique("+Acheminement rapide au laboratoire", "Fixation préalable au formol 24 h", "Acheminement sous 48 h à température ambiante", "Immersion dans le sérum physiologique 24 h")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("acp-f-fix1", "293-01", "seuils", "Fixation : volume", "single", 6,
    "Fixation d’une pièce opératoire : volume de formol recommandé ?",
    ["10 fois le volume du tissu"],
    ["Proportion", "Pénétration"],
    "Préanalytique",
    "Prélèvement pour l’anatomopathologie : représentatif, non écrasé, délai d’ischémie froide le plus court possible, formol tamponné à 4 % (environ 10 fois le volume du tissu), durée de fixation de 6 à 72 h ; fiche de renseignements cliniques.",
    ACP, saisie=unique("+10 fois le volume du tissu", "Volume égal au tissu", "Quelques gouttes", "2 fois le volume")))
C(Carte("acp-f-tec1", "293-04", "methodologie", "Coloration standard", "single", 5,
    "Coloration standard des coupes histologiques en France ?",
    ["Hématéine-éosine-safran"],
    ["Routine", "HES"],
    "Technique",
    "Techniques morphologiques : coloration standard hématéine-éosine-safran (HES), colorations spéciales, immunohistochimie (diagnostic, facteurs pronostiques et prédictifs comme récepteurs hormonaux, HER2) ; le compte rendu intègre ces données.",
    ACP, saisie=unique("+Hématéine-éosine-safran", "Giemsa", "Ziehl-Neelsen", "Perls")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("acp-i-tra1", "293-02", "biologie", "Transmission des prélèvements", "multiple", 4,
    "Transmission d’un prélèvement en anatomie pathologique : règles ?",
    ["Identification avec date de naissance", "Emballage adapté au risque biologique", "Délai compatible avec la conservation", "Renseignements cliniques"],
    ["Traçabilité", "Pré-analytique"],
    "Pré-analytique",
    "Identification du patient (nom, prénom, date de naissance), renseignements cliniques, emballage adapté au risque biologique, acheminement dans un délai compatible avec la conservation ; les prélèvements frais (extemporané, congélation, cytogénétique) doivent arriver très rapidement, sur compresse humide. La traçabilité couvre toute la chaîne pré-analytique.",
    ACP, saisie=multiple("+Identification avec date de naissance", "+Emballage adapté au risque biologique", "+Délai compatible avec la conservation", "+Renseignements cliniques", "Prélèvement frais envoyé le lendemain", "Pièce séchée à l’air")))
C(Carte("acp-i-ext1", "293-06", "biologie", "Examen extemporané", "multiple", 4,
    "Examen extemporané : caractéristiques ?",
    ["Rendu en 20 à 30 minutes", "Qualité des marges d’exérèse", "Envahissement d’un ganglion sentinelle", "Planification avec le laboratoire"],
    ["Congélation", "Peropératoire"],
    "Extemporané",
    "Examen extemporané : examen histologique peropératoire sur tissu congelé, rendu en 20 à 30 minutes, pour guider le geste (nature d’une lésion, qualité des marges d’exérèse, envahissement d’un ganglion sentinelle). Qualité morphologique moindre, à confirmer sur coupes en paraffine ; inadapté aux lésions de petite taille ; nécessite une planification avec le laboratoire.",
    ACP, saisie=multiple("+Rendu en 20 à 30 minutes", "+Qualité des marges d’exérèse", "+Envahissement d’un ganglion sentinelle", "+Planification avec le laboratoire", "Diagnostic définitif sans relecture", "Idéal pour les lésions millimétriques")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("acp-c-fic1", "293-03", "methodologie", "Fiche de renseignements anatomopathologiques", "multiple", 3,
    "Bon de demande d’anatomopathologie : mentions indispensables ?",
    ["Traitement néoadjuvant reçu", "Orientation de la pièce", "Heure de fixation"],
    ["Pathologiste", "Prélèvement"],
    "Contenu",
    "Identité, renseignements cliniques, traitement antérieur (chimiothérapie néoadjuvante : le pathologiste doit en être informé pour évaluer la réponse thérapeutique), repères d’orientation décrits sur la fiche permettant de situer les marges d’exérèse, heure de prélèvement et de fixation (durée d’ischémie froide < 1 h idéalement, durée de fixation conditionnant l’immunohistochimie). Une fiche incomplète expose à des erreurs d’interprétation.",
    ACP, saisie=multiple("+Traitement néoadjuvant reçu", "+Orientation de la pièce", "+Heure de fixation", "Numéro de mutuelle", "Taille des chaussures")))
C(Carte("acp-c-fic3", "293-03", "methodologie", "Chimiothérapie néoadjuvante et pathologiste", "unique", 3,
    "Pourquoi signaler une chimiothérapie préopératoire au pathologiste ?",
    ["Évaluer la réponse thérapeutique"],
    ["Néoadjuvant", "Pièce"],
    "Intérêt",
    "Le pathologiste doit être informé d’une chimiothérapie néoadjuvante pour évaluer la réponse thérapeutique (score de régression tumorale).",
    ACP, saisie=unique("+Évaluer la réponse thérapeutique", "Choisir le fixateur pour la conservation", "Facturer l’acte", "Accélérer le rendu")))
C(Carte("acp-c-fic4", "293-03", "methodologie", "Repérage des marges", "unique", 3,
    "Pièce opératoire : rôle des repères décrits sur la fiche ?",
    ["Situer les marges d’exérèse"],
    ["Orientation", "Chirurgie"],
    "Repères",
    "Les fils ou repères décrits sur la fiche permettent au pathologiste d’orienter la pièce et de situer les marges d’exérèse.",
    ACP, saisie=unique("+Situer les marges d’exérèse", "Mesurer le poids", "Dater l’intervention", "Identifier le chirurgien")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("acp-q2-fra1", "293-07", "biologie", "Prélèvements à l’état frais", "multiple", 3,
    "Prélèvements à adresser frais (non fixés) au pathologiste ?",
    ["Suspicion de lymphome", "Tumeur de l’enfant", "Sarcome", "Biopsie rénale"],
    ["Anatomopathologie", "Congélation"],
    "État frais",
    "Doivent être adressés frais (rapidement) : suspicion de lymphome, tumeurs de l’enfant, sarcomes, tumeurs rares, biopsies rénales et musculaires, pour permettre la congélation d’un fragment (tumorothèque, biologie moléculaire sur matériel congelé) et des techniques spécifiques (cytométrie en flux, immunofluorescence). Le pathologiste oriente le tissu.",
    ACP, saisie=multiple("+Suspicion de lymphome", "+Tumeur de l’enfant", "+Sarcome", "+Biopsie rénale", "Polype colique banal", "Frottis cervico-utérin")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("acp-r2-fix1", "293-01", "methodologie", "Prélèvement tissulaire : règles", "truefalse", 3,
    "Prélèvement pour anatomopathologie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Biopsie", "Fixation"],
    "Préanalytique",
    "Prélèvement manipulé sans écrasement ni dessèchement, ischémie froide la plus courte possible, fixation au formol tamponné de 6 à 72 heures (indispensable à la fiabilité de l’immunohistochimie et de la biologie moléculaire), pas de fixation si examen extemporané ; fiche de renseignements cliniques. Éviter les fixateurs acides (Bouin) qui dégradent l’ADN.",
    ACP, saisie=vrai_faux("V Formol tamponné | Fixateur de Bouin", "V Extemporané : à l’état frais | Extemporané : fixé 24 h", "V Ischémie froide courte | Ischémie froide prolongée")))
C(Carte("acp-r2-mol1", "293-05", "methodologie", "Biologie moléculaire tissulaire", "multiple", 4,
    "Biologie moléculaire sur tissu tumoral : bonnes pratiques ?",
    ["Fixation de 6 à 48 h", "Plateformes INCa", "Séquençage de nouvelle génération"],
    ["Tumeur", "ADN"],
    "Moléculaire",
    "Biologie moléculaire réalisée sur les plateformes de génétique moléculaire de l’INCa, à partir du bloc tumoral (ADN et ARN extraits du tissu fixé au formol, durée de fixation de 6 à 48 h, pas de fixateurs acides comme le Bouin) ; techniques : PCR, séquençage de nouvelle génération (NGS), FISH.",
    INCA, saisie=multiple("+Fixation de 6 à 48 h", "+Plateformes INCa", "+Séquençage de nouvelle génération", "Fixation au liquide de Bouin", "Prélèvement congelé exigé")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("acp-z2-fix1", "293-01", "methodologie", "Fixation au formol", "unique", 2,
    "Prélèvement pour immunohistochimie : durée de fixation au formol ?",
    ["6 à 72 heures"],
    ["Biopsie", "Laboratoire"],
    "Fixation",
    "Prélèvement tissulaire : délai d’ischémie froide le plus court possible, fixation au formol tamponné à 4 % (10 fois le volume) pendant 6 à 72 heures, indispensable à la fiabilité de l’immunohistochimie ; pas de fixation si examen extemporané ; fiche de renseignements cliniques.",
    ACP, saisie=unique("+6 à 72 heures", "5 minutes", "2 semaines au minimum", "30 jours")))
C(Carte("acp-z2-fic1", "293-03", "methodologie", "Fiche de demande d’anatomopathologie", "truefalse", 2,
    "Fiche de demande d’anatomopathologie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Biopsie", "Laboratoire"],
    "Renseignements",
    "La durée de fixation conditionne la qualité des analyses immunohistochimiques ; une fiche incomplète expose à des erreurs d’interprétation ; signaler une chimiothérapie préopératoire (disparition partielle de la tumeur, ne pas méconnaître un résidu tumoral) ; repères d’orientation pour dire quelle berge est envahie ; durée d’ischémie froide < 1 h idéalement.",
    ACP, saisie=vrai_faux("V Ischémie froide < 1 h idéalement | Ischémie froide de 24 h acceptable", "V Repères pour les berges | Repères inutiles", "V Signaler une chimiothérapie préalable | Taire les traitements antérieurs")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("acp-a3-chn1", "293-04", "biologie", "Chaîne technique anatomopathologique", "order", 2,
    "Examen anatomopathologique : ordonnez la chaîne technique.",
    ["Ordre"],
    ["Tissu", "Microscope"],
    "Chaîne",
    "Chaîne technique : fixation (formol), examen macroscopique, inclusion en paraffine, coupes, coloration (HES), puis techniques complémentaires (immunohistochimie, colorations spéciales : Ziehl pour les mycobactéries, PAS) ; le compte rendu intègre ces données et les facteurs pronostiques et prédictifs comme récepteurs hormonaux.",
    ACP, saisie=ordre("Fixation au formol", "Examen macroscopique", "Inclusion en paraffine", "Coupes et coloration")))
C(Carte("acp-a3-bouin1", "293-05", "biologie", "Biologie moléculaire : fixateur proscrit", "unique", 3,
    "Analyse moléculaire tumorale : fixateur à éviter ?",
    ["Liquide de Bouin"],
    ["Tumeur", "ADN"],
    "Fixateur",
    "Analyse moléculaire fiable : formol tamponné, durée de fixation maîtrisée (6 à 48 h), pas de fixateurs acides comme le Bouin, quantité de matériel suffisante et pourcentage de cellules tumorales (en général au moins 10-20 %) ; ADN ou ARN extraits du tissu fixé au formol. Elles guident les thérapies ciblées (EGFR, ALK dans le CBNPC).",
    ACP, saisie=unique("+Liquide de Bouin", "Formol tamponné", "Congélation", "Sérum physiologique")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("acp-c3-frais1", "293-07", "methodologie", "Prélèvement frais : raison", "multiple", 2,
    "Pourquoi adresser frais une biopsie suspecte de lymphome ?",
    ["Congélation d’un fragment", "Cytométrie en flux", "Cytogénétique"],
    ["Biopsie", "Laboratoire"],
    "Raisons",
    "Doivent impérativement être adressés frais (non fixés, acheminement rapide) : suspicion de lymphome, tumeurs pédiatriques, sarcomes, certaines tumeurs pour biologie moléculaire ; le pathologiste oriente le tissu pour permettre la congélation d’un fragment (biologie moléculaire sur matériel congelé, tumorothèque), la cytométrie en flux et des techniques spécifiques (cytogénétique).",
    ACP, saisie=multiple("+Congélation d’un fragment", "+Cytométrie en flux", "+Cytogénétique", "Coloration plus rapide", "Économie de formol")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("acp-f3-fix1", "293-03", "methodologie", "ACP : fixation", "unique", 2,
    "Pièce tumorale pour histologie standard : fixateur habituel ?",
    ["Formol tamponné à 4 %"],
    ["Anatomopathologie", "Prélèvement"],
    "Fixation",
    "Fiche de demande d’examen ACP : identité, préleveur, date et heure (ischémie froide < 1 h, fixation), nature et site du prélèvement, repères d’orientation (marges), renseignements cliniques (antécédents, imagerie, traitements antérieurs dont néoadjuvants), question posée ; fixation habituelle au formol tamponné à 4 % (volume suffisant) ; prélèvement frais si congélation ou biologie moléculaire.",
    ACP, saisie=unique("+Formol tamponné à 4 %", "Sérum physiologique", "Alcool à 70 %", "Eau distillée")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("acp-g3-ext1", "293-01", "sante-publique", "Examen extemporané", "unique", 3,
    "Examen anatomopathologique peropératoire sur tissu congelé : nom ?",
    ["Examen extemporané"],
    ["Anatomopathologie", "Bloc"],
    "Technique",
    "Prélèvement pour anatomopathologie : fixation rapide (formol tamponné 4 %, 10 fois le volume, durée adaptée), feuille de demande renseignée, orientation de la pièce ; examen extemporané : analyse peropératoire sur tissu frais congelé (marges, nature d’une lésion), résultat en 20-30 min, toujours complété par l’examen définitif.",
    ACP, saisie=unique("+Examen extemporané", "Examen immunohistochimique", "Cytoponction", "Hybridation in situ")))
C(Carte("acp-g3-mol1", "293-05", "sante-publique", "Tumorothèque : conditions", "unique", 3,
    "Analyses moléculaires ultérieures : conservation recommandée d’un fragment tumoral frais ?",
    ["Congélation à -80 °C"],
    ["Tumeur", "Biologie moléculaire"],
    "Conservation",
    "Biologie moléculaire sur tumeur : prélèvement fixé au formol tamponné 6-48 h (éviter Bouin et fixateurs acides), pourcentage de cellules tumorales suffisant ; congélation d’un fragment frais (tumorothèque, azote liquide ou -80 °C) avec consentement ; techniques : PCR, séquençage NGS, FISH.",
    INCA, saisie=unique("+Congélation à -80 °C", "Fixation au liquide de Bouin", "Conservation à température ambiante", "Fixation à l’alcool absolu")))
C(Carte("acp-g3-ihc1", "293-04", "sante-publique", "Techniques d’anatomopathologie", "match", 3,
    "Technique et cible : appariez.",
    ["Appariement"],
    ["Anatomopathologie", "Techniques"],
    "Techniques",
    "Techniques en anatomie pathologique : coloration standard (HES : morphologie), colorations spéciales (PAS, Ziehl), immunohistochimie (expression protéique : origine tumorale, HER2, PD-L1), hybridation in situ FISH (amplification, translocation), biologie moléculaire (mutations : EGFR, KRAS, BRAF).",
    ACP, saisie=appariement(("Immunohistochimie", "Expression d’une protéine"), ("FISH", "Amplification ou translocation"), ("Séquençage", "Mutation génique"), ("Coloration de Ziehl", "Bacilles acido-résistants"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("acp-i3-frais1", "293-07", "methodologie", "Anatomopathologie : prélèvement frais", "truefalse", 3,
    "Prélèvements tumoraux adressés frais : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tissu", "Laboratoire"],
    "Frais",
    "Doivent impérativement être adressés frais (acheminement rapide au laboratoire) : lymphomes (ganglion), tumeurs pédiatriques, sarcomes, certaines tumeurs pour biologie moléculaire : le pathologiste oriente le tissu pour permettre la congélation d’un fragment (biologie moléculaire sur matériel congelé, techniques spécifiques) avant fixation du reste.",
    ACP, saisie=vrai_faux("V Ganglion suspect de lymphome adressé frais | Ganglion suspect de lymphome fixé d’emblée", "V Congélation d’un fragment avant fixation | Fixation avant congélation", "F Acheminement différé sans conséquence | Acheminement rapide au laboratoire")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("acp-l3-pre1", "293-01", "prises-en-charge", "Anatomopathologie : prélèvement", "truefalse", 2,
    "Prélèvement pour l’anatomopathologie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Biopsie", "Fixation"],
    "Prélèvement",
    "Le prélèvement est immergé immédiatement dans un fixateur adapté (formol tamponné à 4 %, fixation de 6 à 72 heures, indispensable à la fiabilité de l’immunohistochimie), avec un délai d’ischémie froide le plus court possible ; éviter les fixateurs acides (Bouin) qui dégradent l’ADN ; analyse peropératoire (extemporanée) sur tissu frais congelé ; feuille de demande et fiche de renseignements cliniques renseignées.",
    ACP, saisie=vrai_faux("V Formol tamponné 6 à 72 h | Formol tamponné 2 semaines", "V Extemporané sur tissu frais congelé | Extemporané sur tissu fixé", "F Fixateurs acides recommandés | Fixateurs acides évités")))
C(Carte("acp-l3-fic1", "293-03", "sante-publique", "Fiche de renseignements", "multiple", 2,
    "Fiche de renseignements anatomopathologique : informations utiles ?",
    ["Repères d’orientation de la pièce", "Antécédent de radiothérapie", "Heure de fixation"],
    ["Biopsie", "Demande"],
    "Renseignements",
    "La fiche de renseignements précise : identité, site précis du prélèvement, type de prélèvement, repères d’orientation pour dire quelle berge est envahie (fils), heure de prélèvement et de fixation (la durée de fixation au formol tamponné à 4 % conditionne la qualité des analyses immunohistochimiques), antécédents et traitements (radiothérapie : ne pas surinterpréter des atypies radiques ; chimiothérapie néoadjuvante : disparition partielle de la tumeur, ne pas méconnaître un résidu tumoral), question posée ; une fiche incomplète expose à des erreurs d’interprétation.",
    ACP, saisie=multiple("+Repères d’orientation de la pièce", "+Antécédent de radiothérapie", "+Heure de fixation", "Groupe sanguin du patient", "Profession du conjoint")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("acp-m3-mol1", "293-05", "biologie", "Biologie moléculaire tissulaire", "truefalse", 2,
    "Biologie moléculaire sur prélèvement tissulaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tumeur", "ADN"],
    "Moléculaire",
    "Biologie moléculaire réalisée sur les plateformes de génétique moléculaire de l’INCa à partir du bloc tumoral (ADN et ARN extraits du tissu fixé au formol et inclus en paraffine, durée de fixation maîtrisée) ; quantité de matériel suffisante et pourcentage de cellules tumorales en général au moins 10-20 % ; elles guident les thérapies ciblées (EGFR, KRAS, BRAF, ALK…) ; le Bouin dégrade l’ADN.",
    INCA, saisie=vrai_faux("V Sur bloc fixé au formol | Sur bloc fixé au Bouin", "V Cellules tumorales ≥ 10-20 % | Cellules tumorales ≥ 90 %", "F Sans intérêt pour les thérapies ciblées | Guide les thérapies ciblées")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("acp-n3-tech1", "293-04", "biologie", "Anatomie pathologique : techniques", "match", 2,
    "Associer chaque technique d’anatomie pathologique à son usage",
    ["Appariement"],
    ["Biopsie", "Laboratoire"],
    "Techniques",
    "Chaîne technique : fixation (formol), inclusion en paraffine, coupes, coloration standard hématéine-éosine-safran ; colorations spéciales (rouge Congo pour l’amylose, PAS, Perls) ; immunohistochimie par anticorps marqués (origine d’une tumeur, marqueurs prédictifs comme récepteurs hormonaux, HER2) ; examen extemporané sur tissu congelé ; biologie moléculaire ; le compte rendu intègre ces données.",
    ACP, saisie=appariement(("Amylose", "Rouge Congo"), ("Récepteurs hormonaux", "Immunohistochimie"), ("Coloration standard", "Hématéine-éosine-safran"), ("Résultat peropératoire", "Examen extemporané"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("acp-o3-fiche1", "293-03", "prises-en-charge", "Fiche de renseignements en anatomopathologie", "multiple", 2,
    "Demande d’examen anatomopathologique : informations indispensables ?",
    ["Site précis du prélèvement", "Traitement néoadjuvant reçu", "Repères d’orientation de la pièce", "Durée de fixation"],
    ["Échantillon", "Laboratoire"],
    "Fiche",
    "La fiche de renseignements précise : identité, site précis du prélèvement, type de geste, renseignements cliniques et antécédents (traitement néoadjuvant : disparition partielle de la tumeur, ne pas méconnaître un résidu tumoral), heure de prélèvement et durée de fixation conditionnant l’immunohistochimie (formol tamponné à 4 %), repères d’orientation pour dire quelle berge est envahie, question posée ; une fiche incomplète expose à des erreurs d’interprétation.",
    ACP, saisie=multiple("+Site précis du prélèvement", "+Traitement néoadjuvant reçu", "+Repères d’orientation de la pièce", "+Durée de fixation", "Groupe sanguin du patient", "Profession des parents")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("acp-p3-reg1", "293-01", "prises-en-charge", "Prélèvement anatomopathologique : règles", "match", 2,
    "Relier chaque étape du prélèvement tissulaire à la règle à respecter",
    ["Appariement"],
    ["Biopsie", "Histologie"],
    "Règles",
    "Prélèvement pour études morphologiques : fixation immédiate dans un fixateur adapté (formol tamponné 4 %, environ 10 fois le volume du tissu) avec un délai d’ischémie froide le plus court possible, indispensable à la fiabilité de l’immunohistochimie ; examen extemporané sur tissu frais congelé, résultat en 20-30 min, toujours complété par l’examen définitif ; feuille de demande renseignée (fiche de renseignements cliniques).",
    ACP, saisie=appariement(("Délai avant fixation", "Ischémie froide la plus courte possible"), ("Volume de fixateur", "Environ 10 fois celui du tissu"), ("Examen extemporané", "Contrôlé par l’examen définitif"), ("Demande d’examen", "Renseignements cliniques joints"))))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-293-01", "293-02", "prises-en-charge", "Anatomie pathologique", "unique", 4,
    "Pièce opératoire : quel liquide fixateur utiliser ?",
    ["Formol"],
    ["Volume dix fois supérieur", "Fixation"],
    "Prise en charge",
    "Formol tamponné à 4 %, volume ≥ 10 fois celui de la pièce.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Formol", "Eau distillée", "Alcool iodé", "Sérum physiologique")))
C(Carte("v70-293-02", "293-06", "prises-en-charge", "Anatomie pathologique", "unique", 5,
    "Examen extemporané : sur quel type de coupe ?",
    ["Congelée"],
    ["Cryostat", "Réponse en 20 minutes"],
    "Exploration",
    "La congélation remplace la paraffine : rapide mais moins précise.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Congelée", "Incluse en paraffine", "Colorée à l’argent", "Décalcifiée")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-293-03", "293-02", "prises-en-charge", "Prélèvements tissulaires", "unique", 7,
    "Suspicion de lymphome : dans quel état envoyer le ganglion ?",
    ["Frais"],
    ["Compresse humide", "Arrivée dans l’heure"],
    "Prise en charge",
    "Il permet cytométrie, congélation et biologie moléculaire.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Frais", "Desséché", "Dans l’alcool", "Étalé sur lame seule")))
C(Carte("v70-293-04", "293-02", "prises-en-charge", "Prélèvements tissulaires", "unique", 6,
    "Formol : quel volume par rapport à la pièce ?",
    ["10 fois plus"],
    ["Pièce immergée", "Fixation 6 à 72 heures"],
    "Seuil",
    "Un excès de durée abîme l’ADN et l’immunomarquage.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+10 fois plus", "Même volume", "Moitié moins", "2 fois plus")))
C(Carte("v70-293-05", "293-06", "methodologie", "Examen extemporané", "unique", 7,
    "Quel tissu se prête mal à l’examen extemporané ?",
    ["Os"],
    ["Coupe impossible à congeler", "Décalcification longue"],
    "Exploration",
    "Le tissu graisseux pose aussi des problèmes de coupe.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Os", "Ganglion", "Ovaire", "Poumon")))
C(Carte("v70-293-06", "293-06", "methodologie", "Examen extemporané", "unique", 6,
    "Pourquoi ne pas demander un extemporané par simple curiosité ?",
    ["Il consomme le tissu"],
    ["Petite lésion", "Artefacts de congélation"],
    "Méthode",
    "Il n’est justifié que s’il change le geste en cours.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Il consomme le tissu", "Il irradie", "Il infecte", "Il coûte un an d’attente")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-293-07", "293-02", "sante-publique", "Anatomopathologie", "unique", 7,
    "Fixation au formol : quelle durée pour une petite biopsie ?",
    ["6 à 48 heures"],
    ["Sinon marquages altérés", "Tamponné à 4 %"],
    "Repère",
    "Pièce opératoire : 24 à 72 heures.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+6 à 48 heures", "5 minutes", "3 semaines", "2 mois")))
C(Carte("v70-293-08", "293-04", "biologie", "Anatomopathologie", "unique", 7,
    "Bleu de Perls : que colore-t-il ?",
    ["Fer"],
    ["Hémosidérine", "Hémochromatose"],
    "Biologie",
    "Bleu alcian : mucines.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Fer", "Mucus", "Graisse", "Calcium")))
C(Carte("v70-293-09", "293-04", "biologie", "Anatomopathologie", "unique", 7,
    "PAS : que met en évidence cette coloration ?",
    ["Glycogène, champignons"],
    ["Membranes basales aussi", "Rouge magenta"],
    "Biologie",
    "Gomori-Grocott : champignons en noir.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Glycogène, champignons", "Fer", "Amyloïde", "Fibres nerveuses")))
C(Carte("v70-293-10", "293-07", "sante-publique", "Anatomopathologie", "unique", 7,
    "Ganglion suspect de lymphome : quel fixateur pour le fragment restant ?",
    ["Formol tamponné"],
    ["Une partie congelée, une fixée", "Morphologie"],
    "Santé publique",
    "Jamais tout fixer d’emblée.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Formol tamponné", "Alcool pur", "Eau stérile", "Glutaraldéhyde seul")))
C(Carte("v71-293-01", "293-04", "imagerie", "Bleu du pathologiste", "unique", 6,
    "Quelle coloration montre le fer dans un tissu ?",
    ["Bleu de Perls"],
    ["Hémochromatose", "Sidéroblastes"],
    "Coloration",
    "Le rouge Congo sert à l’amylose.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Bleu de Perls", "Rouge Congo", "PAS", "Ziehl")))
C(Carte("v71-293-02", "293-04", "imagerie", "Rose et champignons", "unique", 7,
    "Quelle coloration montre glycogène et paroi des champignons ?",
    ["PAS"],
    ["Rose violacé", "Membrane basale aussi"],
    "Coloration",
    "Le Grocott, en noir, montre aussi les champignons.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+PAS", "Bleu de Perls", "Rouge Congo", "Orcéine")))
C(Carte("v71-293-03", "293-04", "imagerie", "Anticorps sur lame", "unique", 4,
    "Quelle technique cherche HER2 ou Ki67 sur une coupe de tumeur ?",
    ["Immunohistochimie"],
    ["Anticorps colorés", "Quelques heures"],
    "Technique",
    "HER2 à deux croix : on confirme par hybridation in situ.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Immunohistochimie", "PCR", "Caryotype", "Western blot")))
C(Carte("v71-293-04", "293-03", "medicaments", "Figer un tissu", "unique", 4,
    "Quel produit conserve une biopsie sans déformer les cellules ?",
    ["Formol tamponné à 4 %"],
    ["Dix fois le volume du tissu", "6 à 72 heures"],
    "Produit",
    "Un tissu destiné à la congélation part au contraire à sec.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Formol tamponné à 4 %", "Sérum physiologique", "Alcool à 70°", "Eau stérile")))
C(Carte("v71-293-05", "293-03", "mecanismes", "Encre sur la pièce", "unique", 5,
    "À quoi sert l’encrage d’une pièce opératoire ?",
    ["Situer les marges d’exérèse"],
    ["Une couleur par face", "Lecture au microscope"],
    "But",
    "L’encre atteinte par la tumeur signe une résection incomplète.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Situer les marges d’exérèse", "Colorer les noyaux", "Désinfecter la pièce", "Dater le prélèvement")))
C(Carte("v71-293-06", "293-01", "prises-en-charge", "Un bocal bien rempli", "unique", 3,
    "Dans quelle quantité de formol plonge-t-on un prélèvement ?",
    ["10 fois le volume du tissu"],
    ["Bocal adapté", "Fixation homogène"],
    "Quantité",
    "Trop peu de fixateur laisse le centre se dégrader.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+10 fois le volume du tissu", "2 fois le volume du tissu", "La moitié du volume du tissu", "100 fois le volume du tissu")))
C(Carte("v71-293-07", "293-01", "seuils", "HER2 et patience", "unique", 4,
    "Récepteurs hormonaux et HER2 : combien de temps laisser la biopsie dans le formol ?",
    ["6 à 72 heures"],
    ["Antigènes préservés", "Biologie moléculaire possible"],
    "Durée",
    "Une fixation trop longue dégrade les acides nucléiques.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+6 à 72 heures", "1 à 2 heures", "5 à 7 jours", "10 à 15 jours selon la taille")))
C(Carte("v71-293-08", "293-04", "biologie", "Rose magenta", "unique", 4,
    "Réaction à l’acide périodique de Schiff : que colore-t-elle en rose ?",
    ["Glycogène, champignons"],
    ["Membranes basales", "Mucines neutres"],
    "Cible",
    "L’alcool-acido-résistance demande, elle, un Ziehl.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Glycogène, champignons", "Fer, cuivre", "Graisses neutres", "Amylose, calcium")))
C(Carte("v71-293-09", "293-04", "biologie", "Du bleu dans le foie", "unique", 3,
    "Surcharge hépatique : quelle coloration confirme l’hémosidérine ?",
    ["Bleu de Perls"],
    ["Hémochromatose", "Grains cytoplasmiques"],
    "Coloration",
    "Elle sert aussi à voir les sidéroblastes en couronne.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Bleu de Perls", "Rouge Congo", "Trichrome de Masson", "Bleu de toluidine")))
C(Carte("v71-293-10", "293-02", "prises-en-charge", "Le chrono du tissu vivant", "unique", 2,
    "Pièce non fixée destinée à la congélation : quel délai jusqu’au laboratoire ?",
    ["Immédiat"],
    ["ARN fragile", "Transport prévenu d’avance"],
    "Délai",
    "Les ARN se dégradent en quelques minutes.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Immédiat", "Le lendemain matin", "Trois jours au froid", "Une semaine en milieu salin")))
C(Carte("v71-293-11", "293-02", "prises-en-charge", "Le bon bocal", "unique", 1,
    "Biopsie ordinaire destinée à la paraffine : quel liquide verser dans le pot ?",
    ["Formol"],
    ["Aldéhyde", "Cancérogène, hotte ventilée"],
    "Liquide",
    "On le manipule sous hotte ventilée.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Formol", "Alcool à 70°", "Eau stérile", "Sérum physiologique")))
C(Carte("v71-293-12", "293-02", "seuils", "Un grand pot pour un petit tissu", "unique", 2,
    "Volume de fixateur par rapport à la pièce : quelle proportion respecter ?",
    ["10 fois plus"],
    ["Fixation homogène", "Pot assez large"],
    "Proportion",
    "Un pot trop petit empêche une fixation homogène.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+10 fois plus", "Volume égal", "Moitié moins", "100 fois plus")))
C(Carte("v71-293-13", "293-02", "seuils", "Ni trop court ni trop long", "unique", 3,
    "Fragment de biopsie dans le fixateur : quelle durée préserve l’analyse moléculaire ?",
    ["6 à 48 heures"],
    ["HER2 faussé sinon", "Noter l’heure"],
    "Durée",
    "Trop longue, elle abîme l’ADN.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+6 à 48 heures", "5 à 10 minutes", "10 à 15 jours", "2 à 3 mois")))
C(Carte("v71-293-14", "293-02", "prises-en-charge", "Pas de bocal tout de suite", "unique", 2,
    "Adénopathie retirée pour suspicion de lymphome : comment la confier au pathologiste ?",
    ["À l’état frais"],
    ["Cytométrie en flux", "Apposition sur lame"],
    "Transmission",
    "La cytométrie exige des cellules vivantes.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+À l’état frais", "Dans l’alcool pur", "Séchée sur buvard", "Congelée à domicile")))
C(Carte("v71-293-15", "293-07", "prises-en-charge", "Surtout pas de formol", "unique", 1,
    "Exérèse d’un ganglion suspect d’hémopathie : comment remettre la pièce au pathologiste ?",
    ["À l’état frais"],
    ["Cytométrie et biologie moléculaire possibles", "Compresse humide de sérum"],
    "Modalité",
    "Le formol empêcherait une partie des analyses.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+À l’état frais", "Dans l’alcool", "Dans l’eau stérile", "Dans la paraffine")))
C(Carte("v71-293-16", "293-07", "prises-en-charge", "Contre la montre", "unique", 1,
    "Ganglion non fixé posé sur une compresse humide : quelle contrainte pour l’infirmière ?",
    ["Acheminement rapide au laboratoire"],
    ["Cellules fragiles", "Pathologiste prévenu"],
    "Contrainte",
    "Au-delà de quelques heures, les cellules se dégradent.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Acheminement rapide au laboratoire", "Congélation à domicile", "Envoi postal en fin de semaine", "Conservation à température chaude")))
C(Carte("v71-293-17", "293-07", "prises-en-charge", "Garder une partie pour la lame", "unique", 2,
    "Ganglion partagé en deux : dans quel liquide mettre la part destinée à la morphologie ?",
    ["Formol tamponné"],
    ["Inclusion en paraffine ensuite", "Morphologie conservée"],
    "Fixateur",
    "Il préserve l’architecture pour l’immunohistochimie.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Formol tamponné", "Sérum glucosé", "Alcool à 70°", "Eau distillée")))
C(Carte("v71-293-18", "293-06", "mecanismes", "Pas le temps pour la paraffine", "unique", 1,
    "Cryostat à −20 °C, lame prête en dix minutes : quelle sorte de coupe ?",
    ["Congelée"],
    ["Tissu frais, sans formol", "Morphologie moins fine"],
    "Coupe",
    "La morphologie est moins fine qu’en paraffine.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Congelée", "Déparaffinée", "Semi-fine en résine", "Décalcifiée")))
C(Carte("v71-293-19", "293-06", "methodologie", "Le prix de la curiosité", "unique", 3,
    "Petite biopsie unique et demande peropératoire non justifiée : quel inconvénient majeur ?",
    ["Il consomme le tissu"],
    ["Matériel perdu pour la biologie moléculaire", "Artefacts"],
    "Inconvénient",
    "Le fragment congelé peut manquer pour les analyses suivantes.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Il consomme le tissu", "Il retarde la cicatrice", "Il dissémine la tumeur", "Il exige une radiothérapie")))
C(Carte("v71-293-20", "293-06", "methodologie", "Une réponse avant de refermer", "unique", 2,
    "Tumeur découverte bloc ouvert, nature inconnue : dans quel but appeler le pathologiste ?",
    ["Orienter le geste chirurgical en cours"],
    ["Réponse en vingt minutes", "Marges ou ganglion"],
    "But",
    "Le diagnostic définitif vient après inclusion en paraffine.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Orienter le geste chirurgical en cours", "Donner le grade définitif", "Chercher une mutation", "Rassurer la famille")))
C(Carte("v71-293-21", "293-03", "methodologie", "Des cellules qui font peur", "unique", 2,
    "Traitements antérieurs sur la fiche ACP : lequel donne des atypies trompeuses ?",
    ["Une radiothérapie"],
    ["Noyaux monstrueux", "Champ irradié"],
    "Traitement",
    "Sans cette information, on peut conclure à tort à une récidive.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Une radiothérapie", "Un antalgique", "Un vaccin", "Un anticoagulant")))
C(Carte("v71-293-22", "293-03", "seuils", "La pièce attend sur la paillasse", "unique", 2,
    "Fiche de demande d’anatomopathologie : quelle ischémie froide viser ?",
    ["< 1 h idéalement"],
    ["Fixation rapide", "Immunohistochimie"],
    "Durée",
    "Un délai long fausse l’étude des récepteurs hormonaux.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+< 1 h idéalement", "< 24 h au maximum", "< 1 semaine en général", "< 12 h le plus souvent")))
C(Carte("v71-293-23", "293-03", "sante-publique", "Ce que l’anatomopathologiste doit lire", "unique", 6,
    "Bon d’anatomopathologie : quelle rubrique guide l’interprétation ?",
    ["Renseignements cliniques et hypothèse"],
    ["Siège du prélèvement", "Date et heure"],
    "Rubrique",
    "Un antécédent de cancer doit toujours y figurer.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Renseignements cliniques et hypothèse", "Adresse et profession du patient", "Tarif et code de l’acte", "Marque et taille de l’aiguille")))
C(Carte("v71-293-24", "293-05", "biologie", "Une cible pour un comprimé", "unique", 6,
    "Adénocarcinome bronchique : quelle analyse ouvre droit à l’osimertinib ?",
    ["Recherche de mutation EGFR"],
    ["Bloc de paraffine ou sang", "Non-fumeur"],
    "Analyse",
    "ALK, ROS1, KRAS et PD-L1 sont testés en même temps.",
    ("INCa · Recommandations pré-analytiques pour les tests moléculaires et les tumorothèques", "https://www.e-cancer.fr"), saisie=unique("+Recherche de mutation EGFR", "Recherche de BCR-ABL", "Dosage de la NSE", "Typage HLA")))
C(Carte("v71-293-25", "293-03", "prises-en-charge", "Une lame sans histoire", "unique", 6,
    "Pathologiste devant un bon presque vide : quel renseignement lui manque le plus ?",
    ["Contexte et hypothèse du prescripteur"],
    ["Antécédents, localisation, traitements", "Identité vérifiée"],
    "Renseignement",
    "La même lame se lit différemment selon l’histoire du patient.",
    ("Collège français des pathologistes (CoPath) · Référentiel d’anatomie et cytologie pathologiques, item 293", "https://www.sfpathol.org"), saisie=unique("+Contexte et hypothèse du prescripteur", "Numéro de chambre", "Groupe sanguin", "Nom de l’anesthésiste")))
