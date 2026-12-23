"""Item 157 · Bactériémies et fongémies de l’adulte et de l’enfant."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

PILLY = ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html")
SSC = ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y")
IDSA_SA = ("ESCMID-IDSA · Bactériémie à Staphylococcus aureus", "https://doi.org/10.1093/cid/ciy1095")

LOT = Lot(items=[157], theme={157: "infectio"}, icone={157: "microbe"}, etiquette={157: "Bactériémie"})
C = LOT.cartes.append

C(Carte("bcm-def", "157-01", "maladies", "Définition d’une bactériémie", "truefalse", 1,
    "Bactériémie et fongémie : vrai ou faux ?",
    ["Micro-organismes viables dans le sang, prouvés par hémoculture"],
    ["Sepsis, localisations secondaires", "Contaminants : deux hémocultures"],
    "Hémoculture",
    "Bactériémie (ou fongémie) : présence de bactéries (ou de levures) viables dans le sang, démontrée par au moins une hémoculture positive à un germe pathogène, ou au moins deux à un germe commensal de la peau (staphylocoque à coagulase négative, corynébactérie, Cutibacterium). Risques évolutifs : sepsis, choc septique, localisations secondaires (endocardite, spondylodiscite, arthrite, abcès), décès.",
    PILLY, saisie=vrai_faux("V Un S. aureus sur une hémoculture suffit | Un S. aureus sur une hémoculture est une contamination", "F Un staphylocoque coagulase négative sur un flacon suffit | Un staphylocoque coagulase négative exige au moins deux flacons positifs", "V Une endocardite peut compliquer | Une endocardite ne complique pas", "V Le choc septique est un risque | Le choc septique est impossible")))
C(Carte("bcm-epid", "157-02", "sante-publique", "Fréquence des bactériémies", "truefalse", 2,
    "Épidémiologie des bactériémies : vrai ou faux ?",
    ["E. coli en tête, puis S. aureus ; mortalité 15 à 30 %"],
    ["Candidémie : mortalité élevée", "Un tiers nosocomiales"],
    "E. coli",
    "Les bactériémies sont fréquentes, communautaires ou associées aux soins. E. coli est le germe le plus fréquent, suivi de S. aureus. La mortalité globale est de 15 à 30 %, plus élevée pour S. aureus (20 à 30 %) et les candidémies (environ 40 %). Les complications (endocardite, foyers secondaires) sont surtout liées à S. aureus, aux streptocoques, aux entérocoques et à Candida.",
    PILLY, saisie=vrai_faux("V E. coli est le germe le plus fréquent | Le pneumocoque est le germe le plus fréquent", "V La mortalité de S. aureus atteint 20 à 30 % | La mortalité de S. aureus est inférieure à 2 %", "F Les candidémies sont bénignes | Les candidémies sont graves", "V Une part est associée aux soins | Elles ne sont pas associées aux soins")))
C(Carte("bcm-orientation", "157-03", "signes", "Rechercher porte d’entrée et localisations secondaires", "sort", 2,
    "Range ces éléments : porte d’entrée ou localisation secondaire ?",
    ["Porte d’entrée : urine, peau, cathéter, dents ; secondaire : valve, rachis, articulation"],
    ["Examen complet", "Souffle cardiaque"],
    "Avant ou après",
    "L’examen recherche la porte d’entrée (urinaire, digestive, cutanée, cathéter, pulmonaire, dentaire, ORL, gynécologique) et les localisations secondaires (endocardite : souffle, signes emboliques ; spondylodiscite : rachialgie ; arthrite ; abcès ; endophtalmie au fond d’œil pour Candida).",
    PILLY, saisie=tri("Porte d’entrée", "Localisation secondaire", a=["Pyélonéphrite", "Cathéter veineux central", "Abcès dentaire"], b=["Endocardite", "Spondylodiscite", "Endophtalmie"])))
C(Carte("bcm-germes", "157-04", "germes", "Germe selon la porte d’entrée", "match", 2,
    "Associe chaque porte d’entrée au germe le plus probable.",
    ["Urinaire : E. coli ; cutanée : S. aureus ; dentaire : streptocoques oraux"],
    ["Côlon : S. gallolyticus", "Terrain"],
    "Porte d’entrée",
    "Urinaire et biliaire : entérobactéries (E. coli), entérocoques. Cutanée, cathéter, usage de drogues IV : S. aureus, staphylocoques coagulase négative. Dentaire : streptocoques oraux (risque d’endocardite). Pulmonaire : pneumocoque. Digestive basse : entérobactéries, anaérobies (Bacteroides), entérocoques, Streptococcus gallolyticus (cancer colique). Terrain : Listeria chez l’immunodéprimé ou la femme enceinte.",
    PILLY, saisie=appariement(("Pyélonéphrite", "Escherichia coli"), ("Toxicomanie intraveineuse", "Staphylococcus aureus"), ("Soins dentaires", "Streptocoques oraux"), ("Pneumonie", "Pneumocoque"))))
C(Carte("bcm-gallolyticus", "157-04", "germes", "Streptococcus gallolyticus", "single", 2,
    "Bactériémie à Streptococcus gallolyticus : examen à demander ?",
    ["Coloscopie"],
    ["Ex-bovis", "Endocardite associée"],
    "Côlon",
    "La bactériémie à Streptococcus gallolyticus (ex-S. bovis) est associée aux lésions coliques (polypes, cancer colorectal) et à l’endocardite : coloscopie et échocardiographie sont systématiques.",
    PILLY, saisie=unique("+Coloscopie", "Fibroscopie bronchique", "Échographie rénale", "IRM cérébrale")))
C(Carte("bcm-fongemie", "157-05", "germes", "Fongémies", "multi", 2,
    "Facteurs de risque de candidémie ?",
    ["Cathéter central, nutrition parentérale, antibiothérapie large, chirurgie abdominale, réanimation"],
    ["Candida albicans", "Neutropénie"],
    "Candida",
    "Les fongémies sont dues surtout à Candida (albicans, puis glabrata, parapsilosis lié aux cathéters). Terrain : réanimation, cathéter veineux central, nutrition parentérale, antibiothérapie à large spectre, chirurgie abdominale, neutropénie, immunodépression. Portes d’entrée : cathéter, tube digestif. Complications : endophtalmie, endocardite.",
    PILLY, saisie=multiple("+Cathéter veineux central", "+Nutrition parentérale", "+Antibiothérapie à large spectre", "Chirurgie de la cataracte", "Vaccination récente", "Âge inférieur à 30 ans sans antécédent")))
C(Carte("bcm-catheter", "157-06", "maladies", "Infection liée au cathéter", "truefalse", 2,
    "Infection liée au cathéter : vrai ou faux ?",
    ["Hémocultures couplées, délai différentiel, retrait si S. aureus ou Candida"],
    ["Tunnelite", "Staphylocoques"],
    "Délai différentiel",
    "Bactériémie liée au cathéter : hémocultures prélevées simultanément sur le cathéter et en périphérie, positives au même germe, avec positivité plus précoce d’au moins 2 h sur le cathéter, ou culture du cathéter retiré positive au même germe. Germes : staphylocoques (coagulase négative, aureus), bacilles Gram négatif, Candida. Retrait du cathéter si S. aureus, Candida, Pseudomonas, sepsis grave, tunnelite ou thrombophlébite suppurée.",
    PILLY, saisie=vrai_faux("V Un délai différentiel de plus de 2 h est évocateur | Un délai différentiel de 10 minutes est évocateur", "V Le cathéter est retiré si S. aureus | Le cathéter est laissé en place si S. aureus", "F Une candidémie autorise le maintien du cathéter | Une candidémie impose le retrait du cathéter", "V Les staphylocoques dominent | Les bacilles à Gram négatif dominent")))
C(Carte("bcm-aureus", "157-07", "germes", "Particularités de S. aureus", "multi", 2,
    "Particularités d’une bactériémie à Staphylococcus aureus ?",
    ["Mortalité élevée, endocardite fréquente, foyers secondaires, toujours pathogène"],
    ["Rechercher une endocardite", "Expertise"],
    "Toujours significatif",
    "Une hémoculture à S. aureus n’est jamais une contamination. Mortalité de 20 à 30 %, endocardite dans 10 à 25 % des cas, localisations secondaires fréquentes (spondylodiscite, arthrite, abcès), portes d’entrée cutanées ou cathéters. Échocardiographie systématique, hémocultures de contrôle, avis infectiologique (améliore la survie), antibiothérapie prolongée.",
    IDSA_SA, saisie=multiple("+Jamais considéré comme contaminant", "+Échocardiographie systématique", "Foyers secondaires rares", "+Avis infectiologique", "Traitement de 5 jours", "Antibiotique oral d’emblée")))
C(Carte("bcm-prelevements", "157-08", "biologie", "Prélèvements avant antibiothérapie", "truefalse", 2,
    "Prélèvements avant antibiotique en cas de sepsis : vrai ou faux ?",
    ["Hémocultures et porte d’entrée avant antibiotique, sans retarder le traitement"],
    ["Choc : antibiotique dans l’heure", "Purpura fulminans : pas d’attente"],
    "Avant mais vite",
    "Les hémocultures et les prélèvements de la porte d’entrée (ECBU, pus, LCS selon le contexte) sont faits avant l’antibiothérapie, sans la retarder : dans l’heure en cas de choc septique ou de sepsis, immédiatement en cas de purpura fulminans (injection avant tout prélèvement).",
    SSC, saisie=vrai_faux("V Les hémocultures précèdent l’antibiotique | Les hémocultures suivent l’antibiotique", "V L’antibiotique est donné dans l’heure en cas de choc | L’antibiotique est donné dans les 24 h en cas de choc", "F On attend le résultat des hémocultures pour traiter un choc | On n’attend pas le résultat des hémocultures pour traiter un choc", "V Le purpura fulminans est traité avant tout prélèvement | Le purpura fulminans attend les prélèvements")))
C(Carte("bcm-hemocultures", "157-09", "biologie", "Hémocultures : modalités", "multi", 2,
    "Bonnes pratiques de prélèvement des hémocultures chez l’adulte ?",
    ["40 à 60 mL en une ponction, aérobie et anaérobie, asepsie rigoureuse"],
    ["Volume : facteur clé", "Endocardite : prélèvements espacés"],
    "Volume",
    "Chez l’adulte, on prélève 40 à 60 mL de sang (4 à 6 flacons de 10 mL, aérobies et anaérobies) lors d’une ponction veineuse unique, avec une asepsie rigoureuse, avant l’antibiothérapie ; le volume est le principal facteur de sensibilité. En cas de suspicion d’endocardite, plusieurs prélèvements espacés documentent la bactériémie continue.",
    PILLY, saisie=multiple("+40 à 60 mL de sang", "Flacon aérobie unique", "+Asepsie cutanée rigoureuse", "+Avant l’antibiothérapie", "Attendre un pic fébrile", "Un flacon de 2 mL")))
C(Carte("bcm-contaminant", "157-09", "biologie", "Contamination ou bactériémie vraie", "single", 2,
    "Un flacon sur quatre à staphylocoque coagulase négative, sans cathéter : interprétation ?",
    ["Contamination probable"],
    ["Flore cutanée", "Deux flacons nécessaires"],
    "Commensal",
    "Un germe commensal de la peau (staphylocoque coagulase négative, corynébactérie, Bacillus, Cutibacterium) isolé dans un seul flacon, sans matériel ni contexte évocateur, correspond le plus souvent à une contamination. Il faut au moins deux hémocultures positives au même germe pour retenir une bactériémie.",
    PILLY, saisie=unique("+Contamination probable", "Endocardite certaine", "Bactériémie à traiter 6 semaines", "Fongémie")))
C(Carte("bcm-examens", "157-10", "imagerie", "Examens selon le germe", "match", 2,
    "Associe chaque situation à l’examen complémentaire indiqué.",
    ["Échocardiographie, fond d’œil, coloscopie, imagerie de la porte d’entrée"],
    ["Endocardite", "Endophtalmie"],
    "Bilan d’extension",
    "Examens orientés : échocardiographie (S. aureus, streptocoques oraux, entérocoque, Candida, hémocultures persistantes), fond d’œil (candidémie : endophtalmie), coloscopie (S. gallolyticus), imagerie de la porte d’entrée (uroscanner, échographie hépatobiliaire, scanner) et des localisations secondaires (IRM rachidienne si douleur).",
    PILLY, saisie=appariement(("Candidémie", "Fond d’œil"), ("Bactériémie à S. aureus", "Échocardiographie"), ("Streptococcus gallolyticus", "Coloscopie"), ("Rachialgie fébrile", "IRM rachidienne"))))
C(Carte("bcm-marqueurs", "157-11", "biologie", "Marqueurs inflammatoires et bactériémie", "truefalse", 2,
    "CRP et procalcitonine au cours d’une bactériémie : vrai ou faux ?",
    ["Orientent, ne confirment ni n’excluent ; PCT utile au suivi"],
    ["PCT plutôt bactérienne", "Décroissance sous traitement"],
    "Orientation",
    "CRP et procalcitonine sont des marqueurs non spécifiques : une valeur normale n’exclut pas une bactériémie et une valeur élevée ne la prouve pas. La procalcitonine, plus spécifique des infections bactériennes, aide à surveiller l’évolution et à raccourcir l’antibiothérapie. La décroissance des marqueurs sous traitement est un argument d’efficacité.",
    PILLY, saisie=vrai_faux("V Une CRP normale n’exclut pas une bactériémie | Une CRP normale exclut une bactériémie", "V La procalcitonine aide à décider l’arrêt des antibiotiques | La procalcitonine n’aide pas à décider l’arrêt des antibiotiques", "F Une PCT élevée suffit au diagnostic | Une PCT élevée ne suffit pas au diagnostic", "V Leur décroissance témoigne de l’efficacité | Leur décroissance témoigne d’un échec")))
C(Carte("bcm-probabiliste", "157-12", "medicaments", "Antibiothérapie probabiliste", "truefalse", 2,
    "Antibiothérapie probabiliste d’une bactériémie : vrai ou faux ?",
    ["Selon porte d’entrée, terrain, gravité, écologie ; bactéricide, IV, précoce"],
    ["Aminoside si choc", "Échinocandine si candidémie"],
    "Porte d’entrée",
    "L’antibiothérapie probabiliste est guidée par la porte d’entrée présumée, le terrain (immunodépression, BMR, soins récents), la gravité et l’écologie locale : bactéricide, IV, à doses adaptées, débutée sans délai. Exemples : C3G pour une pyélonéphrite, association d’un aminoside en cas de choc, anti-staphylococcique si porte cutanée, échinocandine si candidémie suspectée.",
    PILLY, saisie=vrai_faux("V Elle dépend de la porte d’entrée | Elle est identique quelle que soit la porte d’entrée", "V Un aminoside s’ajoute en cas de choc | Un aminoside est contre-indiqué en cas de choc", "F Elle attend l’antibiogramme | Elle n’attend pas l’antibiogramme", "V Une échinocandine traite une candidémie suspectée | Une échinocandine est inutile devant une candidémie suspectée")))
C(Carte("bcm-documentee", "157-13", "medicaments", "Antibiotique adapté au germe", "match", 2,
    "Associe chaque germe sensible à son antibiotique de référence.",
    ["SAMS : cloxacilline ; streptocoque : amoxicilline ; SARM : vancomycine"],
    ["Antibiogramme", "Spectre étroit"],
    "Désescalade",
    "Après documentation, on choisit l’antibiotique efficace au spectre le plus étroit (désescalade). S. aureus sensible à la méticilline : pénicilline M (cloxacilline) ou céfazoline. SARM : vancomycine ou daptomycine. Streptocoque ou entérocoque sensible : amoxicilline. Entérobactérie : selon l’antibiogramme, avec relais oral possible. Candida : échinocandine puis fluconazole si sensible.",
    PILLY, saisie=appariement(("S. aureus sensible à la méticilline", "Cloxacilline"), ("SARM", "Vancomycine"), ("Streptocoque sensible", "Amoxicilline"), ("Candida albicans sensible", "Fluconazole en relais"))))
C(Carte("bcm-porte", "157-14", "prises-en-charge", "Traiter la porte d’entrée", "multi", 2,
    "Mesures de traitement de la porte d’entrée ?",
    ["Retrait du cathéter, drainage d’abcès, levée d’obstacle, soins dentaires"],
    ["Contrôle de la source", "Sinon rechute"],
    "Source",
    "Le traitement de la porte d’entrée conditionne la guérison : ablation du cathéter ou du matériel infecté, drainage d’un abcès, levée d’un obstacle urinaire ou biliaire infecté, soins dentaires, débridement d’une plaie. Sans contrôle de la source, l’infection persiste ou rechute malgré l’antibiotique.",
    PILLY, saisie=multiple("+Retrait du cathéter infecté", "+Drainage d’un abcès", "+Levée d’un obstacle urinaire", "Repos au lit strict", "Doubler la durée d’antibiotique sans geste", "Ajout d’un antifongique")))
C(Carte("bcm-source", "157-15", "prises-en-charge", "Contrôle de la source infectieuse", "truefalse", 2,
    "Contrôle de la source en cas de choc septique : vrai ou faux ?",
    ["Le plus rapidement possible, idéalement dans les 6 à 12 h"],
    ["Geste le moins invasif efficace", "Radiologie interventionnelle"],
    "Rapide",
    "En cas de sepsis ou de choc septique, la source doit être contrôlée le plus vite possible (idéalement dans les 6 à 12 h) par le geste le moins invasif efficace : drainage percutané radioguidé, endoscopie (drainage biliaire), chirurgie, retrait de dispositif.",
    SSC, saisie=vrai_faux("V Le contrôle de la source est urgent | Le contrôle de la source peut attendre", "V Le drainage percutané est une option | Le drainage percutané est contre-indiqué", "F Il attend la fin de l’antibiothérapie | Il n’attend pas la fin de l’antibiothérapie", "V Le retrait d’un cathéter infecté en fait partie | Un cathéter infecté est laissé en place")))
C(Carte("bcm-aureus-suivi", "157-16", "prises-en-charge", "Suivi d’une bactériémie à S. aureus", "multi", 3,
    "Suivi d’une bactériémie à Staphylococcus aureus ?",
    ["Hémocultures de contrôle à 48-72 h, échocardiographie, recherche de foyers, durée adaptée"],
    ["14 jours si non compliquée", "4 à 6 semaines sinon"],
    "Négativation",
    "Suivi : hémocultures de contrôle à 48-72 h jusqu’à négativation, échocardiographie (transœsophagienne si risque d’endocardite), recherche de foyers secondaires, avis infectiologique. Durée : au moins 14 jours après la première hémoculture négative si bactériémie non compliquée (cathéter retiré, pas d’endocardite ni de matériel, apyrexie et négativation en 72 h) ; 4 à 6 semaines sinon.",
    IDSA_SA, saisie=multiple("+Hémocultures de contrôle", "Électrocardiogramme d’effort", "+Recherche de foyers secondaires", "+Au moins 14 jours d’antibiotique", "Arrêt dès l’apyrexie", "Traitement de 3 jours")))
C(Carte("bcm-nosocomial", "157-17", "medicaments", "Bactériémie associée aux soins", "truefalse", 3,
    "Bactériémie nosocomiale : vrai ou faux ?",
    ["Couvrir BMR et Pseudomonas selon le risque ; désescalader ensuite"],
    ["Pipéracilline-tazobactam, céfépime", "Vancomycine si SARM"],
    "BMR",
    "Pour une bactériémie associée aux soins, l’antibiothérapie probabiliste couvre les germes hospitaliers selon le risque : bêtalactamine anti-Pseudomonas (pipéracilline-tazobactam, céfépime, carbapénème si EBLSE connue), associée à un aminoside si choc, et à la vancomycine si SARM ou cathéter suspect. On désescalade à l’antibiogramme pour préserver l’écologie.",
    PILLY, saisie=vrai_faux("V Le Pseudomonas est couvert selon le risque | Le Pseudomonas n’est pas couvert", "V La vancomycine est ajoutée si SARM suspecté | La vancomycine est inutile si SARM suspecté", "F Un carbapénème est systématique | Un carbapénème n’est pas systématique", "V La désescalade est la règle | L’escalade est la règle")))
C(Carte("bcm-surveillance", "157-18", "prises-en-charge", "Surveillance sous traitement", "multi", 2,
    "Fièvre persistante à J5 d’une bactériémie traitée : que rechercher ?",
    ["Foyer non drainé, endocardite, résistance, complication du traitement"],
    ["Hémocultures de contrôle", "Imagerie"],
    "Échec",
    "Surveillance : température, hémodynamique, hémocultures de contrôle (systématiques pour S. aureus et Candida), marqueurs inflammatoires, tolérance. Une fièvre persistante fait rechercher un foyer non drainé ou un matériel infecté, une endocardite, une localisation secondaire, une résistance ou un sous-dosage, une infection associée aux soins, une fièvre médicamenteuse ou une thrombose veineuse.",
    PILLY, saisie=multiple("+Abcès non drainé", "+Endocardite", "+Germe résistant", "Évolution habituelle à respecter", "Guérison normale à poursuivre sans bilan", "Effet de l’apyrexie")))
C(Carte("bcm-enfant", "157-04", "germes", "Bactériémies de l’enfant", "match", 3,
    "Associe chaque âge pédiatrique au germe de bactériémie typique.",
    ["Nouveau-né : streptocoque B, E. coli ; enfant : pneumocoque, méningocoque"],
    ["Infection materno-fœtale", "Vaccination"],
    "Âge",
    "Nouveau-né : streptocoque du groupe B et E. coli (infection materno-fœtale), Listeria plus rarement. Nourrisson et enfant : pneumocoque, méningocoque, S. aureus (ostéoarticulaire), E. coli (pyélonéphrite), Salmonella ; Haemophilus b rare grâce à la vaccination.",
    PILLY, saisie=appariement(("Nouveau-né", "Streptocoque du groupe B"), ("Purpura fébrile de l’enfant", "Méningocoque"), ("Ostéomyélite de l’enfant", "Staphylococcus aureus"))))

# Reprise de l’historique des anciennes cartes de l’item (retirées avant la révision).
HISTORIQUE = {
    "bcm-def": "edn-157-01-v58",
    "bcm-porte": "edn-157-14-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("bcm-v-proba", "157-12", "medicaments", "Probabiliste selon la porte d’entrée", "match", 6,
    "Associe chaque porte d’entrée de bactériémie à l’antibiothérapie probabiliste.",
    ["Cathéter : vancomycine ; urinaire : C3G"],
    ["Matériel", "Urine", "Peau"],
    "Germes attendus",
    "Antibiothérapie probabiliste orientée par la porte d’entrée : urinaire (C3G : céfotaxime ou ceftriaxone ± amikacine si choc), cathéter (vancomycine ou daptomycine ± anti-Gram négatif, retrait du cathéter), cutanée (cloxacilline ou céfazoline), digestive (C3G + métronidazole ou pipéracilline-tazobactam). Élargir en cas de sepsis grave ou de bactérie multirésistante connue.",
    PILLY, saisie=appariement(("Cathéter veineux central", "Vancomycine"), ("Pyélonéphrite", "Céphalosporine de 3e génération"), ("Cellulite", "Cloxacilline"))))
C(Carte("bcm-v-documentee", "157-13", "medicaments", "Antibiothérapie documentée", "truefalse", 6,
    "Bactériémie documentée : vrai ou faux ?",
    ["Spectre le plus étroit efficace"],
    ["Désescalade", "Antibiogramme", "Durée"],
    "Adapter",
    "Après identification et antibiogramme : désescalade vers la molécule efficace au spectre le plus étroit (SAMS : cloxacilline ou céfazoline, plus efficaces que la vancomycine ; streptocoque : amoxicilline ; E. coli sensible : amoxicilline ou C3G selon le site). La durée dépend du germe et du foyer (S. aureus : au moins 14 jours, plus si complication).",
    PILLY, saisie=vrai_faux("V La cloxacilline surpasse la vancomycine sur un SAMS | La vancomycine surpasse la cloxacilline sur un SAMS",
                            "V La durée dépend du germe et du foyer | La durée est la même quel que soit le germe",
                            "F On garde le spectre large par sécurité | On restreint le spectre selon l’antibiogramme")))
C(Carte("bcm-v-porte", "157-14", "prises-en-charge", "Traiter la porte d’entrée", "single", 6,
    "Bactériémie à S. aureus sur cathéter central chez un patient stable. Geste indispensable ?",
    ["Retrait du cathéter"],
    ["Matériel", "Biofilm", "Source"],
    "Contrôle de la source",
    "Le contrôle de la source est indispensable : retrait du cathéter infecté (obligatoire pour S. aureus, Candida, Pseudomonas), drainage d’un abcès, levée d’un obstacle urinaire ou biliaire, débridement, ablation de matériel infecté. Sans contrôle de la source, l’antibiothérapie échoue.",
    PILLY, saisie=unique("+Retrait du cathéter", "Verrou d’antibiotique", "Changement de pansement", "Héparinisation")))
C(Carte("bcm-v-orient", "157-03", "signes", "Orientation de la porte d’entrée", "truefalse", 5,
    "Bactériémie : vrai ou faux ?",
    ["Le germe oriente vers la porte d’entrée"],
    ["Côlon", "Peau", "Urine"],
    "Germe et site",
    "Le germe isolé oriente vers la porte d’entrée : E. coli (urinaire, digestive, biliaire), S. aureus (cutanée, cathéter), streptocoque oral (dentaire, endocardite), Streptococcus gallolyticus (côlon : coloscopie), entérocoque (urinaire, digestive), Candida (cathéter, chirurgie digestive), pneumocoque (pulmonaire, méningée).",
    PILLY, saisie=vrai_faux("V Un Streptococcus gallolyticus impose une coloscopie | Un Streptococcus gallolyticus n’a pas de lien avec le côlon",
                            "V Un E. coli oriente vers une porte urinaire ou digestive | Un E. coli oriente vers une porte cutanée",
                            "F Un streptocoque oral évoque une porte urinaire | Un streptocoque oral évoque une porte dentaire")))
C(Carte("bcm-v-prelev", "157-08", "biologie", "Prélèvements d’urgence", "multi", 5,
    "Sepsis : prélèvements à faire avant l’antibiotique ?",
    ["Hémocultures, prélèvement de la porte d’entrée"],
    ["Flacons", "Urines", "Délai"],
    "Sans retarder",
    "En cas de sepsis : hémocultures (2 paires aérobie + anaérobie, volume suffisant) et prélèvement de la porte d’entrée présumée (ECBU, pus, liquide, cathéter), sans retarder l’antibiotique au-delà d’une heure en cas de choc. Lactates pour évaluer la gravité.",
    SSC, saisie=multiple("+Hémocultures", "+ECBU si point d’appel urinaire", "+Lactates", "Attendre le résultat des hémocultures", "Biopsie hépatique")))
C(Carte("bcm-v-marqueurs", "157-11", "biologie", "Marqueurs inflammatoires", "single", 6,
    "Procalcitonine dans une bactériémie : principale utilité ?",
    ["Guider l’arrêt du traitement"],
    ["Désescalade", "Cinétique", "Bactérien"],
    "Pilotage",
    "CRP et procalcitonine orientent sans confirmer ni exclure une bactériémie. La procalcitonine est plus spécifique d’une infection bactérienne ; sa décroissance aide à décider l’arrêt de l’antibiothérapie (réanimation, infections respiratoires). Leur normalité n’élimine pas une infection débutante ou localisée.",
    PILLY, saisie=unique("+Guider l’arrêt du traitement", "Identifier le germe en cause", "Remplacer les hémocultures", "Choisir la bonne molécule")))
C(Carte("bcm-v-aureus", "157-07", "germes", "Bactériémie à S. aureus", "truefalse", 6,
    "Bactériémie à Staphylococcus aureus : vrai ou faux ?",
    ["Rechercher endocardite et foyers secondaires"],
    ["ETT", "Hémocultures de contrôle", "Métastases septiques"],
    "Germe grave",
    "Toute bactériémie à S. aureus impose : échographie cardiaque (ETT, ETO selon le risque), hémocultures de contrôle à 48-72 h, recherche de foyers secondaires (spondylodiscite, arthrite, abcès), retrait du matériel infecté, avis infectiologique. Mortalité élevée (20-30 %). Un S. aureus dans une hémoculture n’est pas un contaminant.",
    PILLY, saisie=vrai_faux("V Des hémocultures de contrôle sont faites à 48-72 h | Les hémocultures de contrôle sont réservées au choc",
                            "V Un avis infectiologique améliore le pronostic | L’avis infectiologique est sans effet",
                            "F Un S. aureus dans une hémoculture est un contaminant | Un S. aureus dans une hémoculture est pathogène")))
C(Carte("bcm-w-proba-urin", "157-12", "medicaments", "Antibiothérapie probabiliste", "single", 6,
    "Bactériémie sur pyélonéphrite communautaire sans facteur de risque de BLSE : antibiotique ?",
    ["Céfotaxime ou ceftriaxone"],
    ["Entérobactéries", "Céphalosporine", "Urinaire"],
    "Porte d’entrée urinaire",
    "Le choix probabiliste dépend de la porte d’entrée, du terrain, de la gravité et de l’écologie. Urinaire communautaire : C3G (céfotaxime, ceftriaxone), ± aminoside si sepsis grave. Cathéter : vancomycine.",
    PILLY, saisie=unique("+Céfotaxime ou ceftriaxone", "Vancomycine", "Amoxicilline orale", "Méropénème et vancomycine en association")))
C(Carte("bcm-w-doc-sams", "157-13", "medicaments", "Antibiothérapie documentée", "single", 6,
    "Bactériémie à S. aureus sensible à la méticilline : antibiotique de référence ?",
    ["Cloxacilline"],
    ["Pénicilline M", "Spectre", "Désescalade"],
    "Spectre étroit",
    "Sur documentation, l’antibiotique au spectre le plus étroit efficace est choisi : SAMS → pénicilline M (cloxacilline) ou céfazoline ; SARM → vancomycine ou daptomycine ; streptocoque → amoxicilline.",
    IDSA_SA, saisie=unique("+Cloxacilline", "Vancomycine", "Amoxicilline", "Méropénème en continu")))
C(Carte("bcm-w-porte-abces", "157-14", "prises-en-charge", "Traitement de la porte d’entrée", "single", 6,
    "Bactériémie persistante sous antibiotique adapté : cause à rechercher ?",
    ["Foyer non drainé"],
    ["Abcès", "Matériel", "Contrôle de la source"],
    "Collection",
    "Une bactériémie persistante sous antibiotique adapté fait rechercher un foyer non contrôlé (abcès, matériel infecté, obstacle, endocardite) : drainage, retrait du matériel, levée d’obstacle.",
    PILLY, saisie=unique("+Foyer non drainé", "Dose trop forte", "Allergie", "Interaction médicamenteuse avec le paracétamol")))
C(Carte("bcm-w-orient-germe", "157-03", "germes", "Orientation selon le germe", "single", 6,
    "Bactériémie à Streptococcus gallolyticus : exploration à prévoir ?",
    ["Coloscopie"],
    ["Côlon", "Tumeur", "Endocardite"],
    "Porte d’entrée digestive",
    "Le germe oriente la recherche de porte d’entrée et de localisations secondaires : S. gallolyticus (ex-bovis) → coloscopie (néoplasie colique) et échocardiographie ; entérobactérie → urinaire ou digestif ; S. aureus → peau, cathéter.",
    PILLY, saisie=unique("+Coloscopie", "Panoramique dentaire", "Fibroscopie bronchique", "Cystoscopie avec biopsies vésicales")))
C(Carte("bcm-w-prelev-delai", "157-08", "prises-en-charge", "Prélèvements avant antibiotique", "single", 6,
    "Choc septique : hémocultures avant antibiotique, à condition de ?",
    ["Ne pas retarder le traitement"],
    ["Délai", "Heure", "Priorité"],
    "Urgence thérapeutique",
    "En cas de sepsis ou de choc septique, les hémocultures sont prélevées avant l’antibiothérapie, sans la retarder : antibiotique dans l’heure. Prélever aussi la porte d’entrée (urines, pus).",
    SSC, saisie=unique("+Ne pas retarder le traitement", "Attendre le pic fébrile", "Faire 6 paires", "Attendre la culture avant de traiter le patient")))
C(Carte("bcm-w-crp", "157-11", "biologie", "Marqueurs inflammatoires", "single", 6,
    "CRP normale chez un patient fébrile : bactériémie ?",
    ["Pas exclue"],
    ["Cinétique", "Précocité", "Sensibilité"],
    "Marqueur imparfait",
    "La CRP et la procalcitonine orientent mais ne confirment ni n’excluent une bactériémie (cinétique, précocité). Seule l’hémoculture fait le diagnostic ; la PCT aide à décider l’arrêt des antibiotiques.",
    PILLY, saisie=unique("+Pas exclue", "Exclue", "Confirmée", "Exclue si la procalcitonine est aussi normale")))
C(Carte("bcm-w-aureus-ett", "157-07", "imagerie", "Bactériémie à S. aureus", "single", 6,
    "Bactériémie à Staphylococcus aureus : examen à réaliser ?",
    ["Échocardiographie"],
    ["Valves", "Végétation", "Cœur"],
    "Endocardite",
    "Toute bactériémie à S. aureus impose une échocardiographie (transthoracique, transœsophagienne selon le risque), des hémocultures de contrôle et la recherche de foyers secondaires ; avis infectiologue.",
    IDSA_SA, saisie=unique("+Échocardiographie", "Scanner cérébral", "Coloscopie", "Électroencéphalogramme de surveillance")))
C(Carte("bcm-w-def-fong", "157-01", "maladies", "Fongémie", "single", 6,
    "Levure dans une hémoculture : conduite ?",
    ["Traitement antifongique"],
    ["Candida", "Échinocandine", "Fond d’œil"],
    "Pathogène vrai",
    "Une fongémie (Candida surtout) n’est pas un contaminant : traitement antifongique (échinocandine en probabiliste), retrait du cathéter, fond d’œil et échocardiographie, hémocultures de contrôle.",
    PILLY, saisie=unique("+Traitement antifongique", "Considérer comme contaminant", "Contrôle à 1 mois", "Antibiothérapie par amoxicilline orale")))
C(Carte("bcm-w-hemoc-vol", "157-09", "methodologie", "Hémocultures", "single", 6,
    "Hémocultures de l’adulte : volume total à prélever ?",
    ["40 à 60 mL"],
    ["Flacons", "Sensibilité", "Ponction unique"],
    "Rendement",
    "Chez l’adulte, 40 à 60 mL de sang (4 à 6 flacons aérobies et anaérobies) en une ponction unique, avant antibiotique ; le volume est le premier facteur de sensibilité.",
    PILLY, saisie=unique("+40 à 60 mL", "5 mL", "250 mL", "1 à 2 mL par flacon")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("bcm-s-g1", "157-04", "germes", "Usage de drogues IV", "single", 5,
    "Bactériémie chez un usager de drogues IV : germe principal ?",
    ["Staphylococcus aureus"],
    ["Peau", "Injection", "Endocardite droite"],
    "Terrain",
    "Germes selon porte d’entrée et terrain : urinaire → E. coli ; cutanée et usage de drogues IV → S. aureus ; cathéter → staphylocoques coagulase négative, S. aureus ; digestive → entérobactéries, entérocoques (S. gallolyticus associé aux lésions coliques) ; nouveau-né → streptocoque B, E. coli (infection materno-fœtale).",
    PILLY, saisie=unique("+Staphylococcus aureus", "Escherichia coli", "Streptococcus pneumoniae", "Listeria monocytogenes")))
C(Carte("bcm-s-g2", "157-04", "germes", "Cathéter", "single", 5,
    "Bactériémie sur cathéter veineux central : germes les plus fréquents ?",
    ["Staphylocoques"],
    ["Matériel", "Biofilm", "Peau"],
    "Porte d’entrée",
    "Les bactériémies sur cathéter sont dues surtout aux staphylocoques (coagulase négative et S. aureus), plus rarement aux bacilles à Gram négatif et aux Candida.",
    PILLY, saisie=unique("+Staphylocoques", "Pneumocoques", "Méningocoques", "Anaérobies stricts")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("bcm-q-hc1", "157-09", "biologie", "Deux flacons positifs", "single", 5,
    "Staphylocoque coagulase négative : condition pour retenir une bactériémie ?",
    ["Au moins deux hémocultures positives"],
    ["Commensal", "Contaminant", "Répétition"],
    "Interprétation",
    "Hémocultures : 40 à 60 mL (4 à 6 flacons de 10 mL) en une ponction avant antibiotique, asepsie stricte ; pour un germe commensal de la peau (staphylocoque coagulase négative), il faut au moins deux hémocultures positives au même germe pour retenir une bactériémie ; dans l’endocardite, plusieurs prélèvements espacés documentent la bactériémie continue.",
    SSC, saisie=unique("+Au moins deux hémocultures positives", "Un flacon aérobie isolé", "Un flacon anaérobie", "Une culture d’urine positive au même germe")))
C(Carte("bcm-q-hc2", "157-09", "biologie", "Volume", "single", 4,
    "Hémocultures : principal déterminant de la sensibilité ?",
    ["Volume de sang prélevé"],
    ["Flacons", "Remplissage", "mL"],
    "Sensibilité",
    "Le volume de sang prélevé est le principal déterminant de la sensibilité des hémocultures : 10 mL par flacon chez l’adulte.",
    SSC, saisie=unique("+Volume de sang prélevé", "Heure du prélèvement", "Température du patient", "Bras choisi")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("bcm-j-porte1", "157-14", "methodologie", "Porte d’entrée : principe", "truefalse", 5,
    "Bactériémie et porte d’entrée : vrai ou faux ?",
    ["Traitement de la source indispensable"],
    ["Rechute", "Contrôle"],
    "Principe",
    "Le traitement de la porte d’entrée (retrait du cathéter, drainage d’abcès, levée d’obstacle, soins dentaires) conditionne la guérison ; un foyer non contrôlé expose à la persistance ou à la rechute malgré l’antibiotique.",
    SSC, saisie=vrai_faux("V Un abcès non drainé expose à la rechute | Un abcès non drainé guérit sous antibiotique",
                          "V Un obstacle urinaire infecté se lève en urgence | Un obstacle urinaire infecté se lève à distance",
                          "F L’antibiotique dispense du retrait du cathéter infecté | Le cathéter infecté à S. aureus doit être retiré")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("bcm-e-cut1", "157-12", "medicaments", "Porte d’entrée cutanée", "single", 4,
    "Bactériémie avec porte d’entrée cutanée : cible de l’antibiothérapie probabiliste ?",
    ["Staphylocoque"],
    ["Peau", "Cocci", "Anti"],
    "Cible",
    "Antibiothérapie probabiliste selon la porte d’entrée : anti-staphylococcique si porte cutanée ou cathéter (vancomycine ou daptomycine ± anti-Gram négatif) ; élargir en cas de sepsis grave ou de choc.",
    PILLY, saisie=unique("+Staphylocoque", "Entérocoque", "Anaérobies", "Pseudomonas")))
C(Carte("bcm-e-larg1", "157-12", "medicaments", "Bactériémie grave", "single", 5,
    "Bactériémie avec choc septique : adaptation du spectre probabiliste ?",
    ["Élargir"],
    ["Gravité", "Mortalité", "Désescalade"],
    "Adaptation",
    "En cas de sepsis grave ou de choc, élargir le spectre et associer ; désescalade secondaire selon l’antibiogramme.",
    SSC, saisie=unique("+Élargir", "Restreindre", "Attendre l’antibiogramme", "Monothérapie orale")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("bcm-b-mk1", "157-11", "biologie", "Marqueurs inflammatoires et bactériémie", "truefalse", 4,
    "CRP et procalcitonine dans les bactériémies : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Non spécifiques", "Évolution"],
    "Interprétation",
    "CRP et procalcitonine sont des marqueurs non spécifiques : leur normalité n’élimine pas une infection débutante et une valeur élevée ne la prouve pas. Ils aident à surveiller l’évolution ; la PCT sert surtout à guider l’arrêt des antibiotiques (infections respiratoires, réanimation).",
    PILLY, saisie=vrai_faux("V Une CRP normale n’élimine pas une infection débutante | Une CRP normale élimine une infection débutante", "V Une PCT élevée ne prouve pas la bactériémie | Une PCT élevée prouve la bactériémie", "V La CRP aide à surveiller l’évolution | La CRP est inutile pour suivre l’évolution", "V La PCT peut guider l’arrêt des antibiotiques | La PCT guide le choix de la molécule")))
C(Carte("bcm-b-mk2", "157-11", "biologie", "Usage de la procalcitonine", "single", 5,
    "Procalcitonine : usage validé ?",
    ["Guider l’arrêt des antibiotiques"],
    ["Réanimation", "Respiratoire"],
    "Usage",
    "La procalcitonine aide à décider l’arrêt des antibiotiques dans les infections respiratoires et en réanimation ; elle ne remplace pas les hémocultures.",
    SSC, saisie=unique("+Guider l’arrêt des antibiotiques", "Identifier le germe", "Remplacer les hémocultures", "Choisir la molécule")))
C(Carte("bcm-b-sa1", "157-16", "prises-en-charge", "Durée de traitement SA non compliquée", "single", 4,
    "Bactériémie à S. aureus non compliquée : durée d’antibiotique ?",
    ["14 jours"],
    ["Hémoculture négative", "Point de départ"],
    "Durée",
    "Bactériémie à S. aureus non compliquée (cathéter retiré, pas d’endocardite ni de matériel, hémocultures négatives à 72 h) : au moins 14 jours après la première hémoculture négative ; 4 à 6 semaines sinon.",
    IDSA_SA, saisie=unique("+14 jours", "5 jours", "7 jours", "3 mois minimum")))
C(Carte("bcm-b-sa3", "157-16", "prises-en-charge", "Forme compliquée", "single", 5,
    "Bactériémie à S. aureus avec endocardite : durée ?",
    ["4 à 6 semaines"],
    ["Compliquée", "Foyer profond"],
    "Durée",
    "Forme compliquée (endocardite, foyer profond, matériel, persistance des hémocultures) : 4 à 6 semaines d’antibiothérapie.",
    IDSA_SA, saisie=unique("+4 à 6 semaines", "14 jours", "7 jours", "6 mois")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("bcm-n-sa1", "157-07", "seuils", "Bactériémie à S. aureus", "single", 5,
    "Bactériémie à S. aureus : fréquence de l’endocardite ?",
    ["10 à 25 %"],
    ["Échographie", "Mortalité"],
    "Fréquence",
    "Bactériémie à S. aureus : mortalité 20 à 30 %, endocardite dans 10 à 25 % des cas (échographie systématique, transœsophagienne selon le risque), portes d’entrée cutanées et cathéters ; retrait du matériel infecté, antibiothérapie prolongée.",
    PILLY, saisie=unique("+10 à 25 %", "Moins de 2 %", "50 à 60 %", "Plus de 80 %")))
C(Carte("bcm-n-sa2", "157-07", "prises-en-charge", "Prise en charge d’une bactériémie à S. aureus", "multiple", 5,
    "Bactériémie à S. aureus : mesures ?",
    ["Échocardiographie", "Retrait du cathéter", "Hémocultures de contrôle"],
    ["Endocardite", "Matériel"],
    "Mesures",
    "Toute bactériémie à S. aureus impose une échocardiographie, le retrait du matériel infecté, des hémocultures de contrôle et une antibiothérapie prolongée.",
    IDSA_SA, saisie=multiple("+Échocardiographie", "+Retrait du cathéter", "+Hémocultures de contrôle", "Antibiothérapie de 3 jours", "Abstention si apyrexie")))
C(Carte("bcm-n-def1", "157-01", "maladies", "Bactériémie à germe commensal", "single", 5,
    "Staphylocoque coagulase négative : hémocultures positives requises ?",
    ["Au moins deux"],
    ["Commensal", "Peau"],
    "Seuil",
    "Bactériémie : au moins une hémoculture positive à un germe pathogène, ou au moins deux à un germe commensal de la peau (staphylocoque coagulase négative, corynébactérie). Risque : localisations secondaires, sepsis.",
    PILLY, saisie=unique("+Au moins deux", "Une suffit", "Au moins quatre", "Trois sur trois")))
C(Carte("bcm-n-fon1", "157-01", "prises-en-charge", "Fongémie à Candida", "multiple", 5,
    "Candidémie : prise en charge ?",
    ["Échinocandine", "Retrait du cathéter", "Fond d’œil"],
    ["Levure", "Localisations"],
    "Mesures",
    "Candidémie : échinocandine en probabiliste, retrait du cathéter, fond d’œil et échographie cardiaque à la recherche de localisations secondaires, hémocultures de contrôle.",
    PILLY, saisie=multiple("+Échinocandine", "+Retrait du cathéter", "+Fond d’œil", "Amphotéricine B orale", "Surveillance simple")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("bcm-m-fon1", "157-05", "germes", "Fongémies", "multiple", 5,
    "Candidémie : terrains et portes d’entrée ?",
    ["Cathéter veineux central", "Chirurgie digestive", "Neutropénie", "Antibiothérapie large"],
    ["Candida", "Réanimation"],
    "Facteurs",
    "Les fongémies sont dues surtout à Candida (albicans, puis glabrata, parapsilosis) ; portes d’entrée : cathéter veineux central, tube digestif (chirurgie abdominale) ; terrain : réanimation, nutrition parentérale, antibiothérapie à large spectre, neutropénie, colonisation multiple.",
    PILLY, saisie=multiple("+Cathéter veineux central", "+Chirurgie digestive", "+Neutropénie", "+Antibiothérapie large", "Hypertension artérielle", "Asthme")))
C(Carte("bcm-m-fon2", "157-05", "germes", "Candida et fongémie", "single", 5,
    "Fongémie : espèce la plus fréquente ?",
    ["Candida albicans"],
    ["Levure", "Glabrata"],
    "Espèce",
    "Candida albicans est l’espèce la plus fréquente, puis C. glabrata (souvent moins sensible au fluconazole) et C. parapsilosis (cathéters).",
    PILLY, saisie=unique("+Candida albicans", "Aspergillus fumigatus", "Cryptococcus neoformans", "Mucor")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("bcm-r-nos1", "157-17", "medicaments", "Infection associée aux soins : antibiothérapie", "truefalse", 5,
    "Bactériémie associée aux soins : vrai ou faux ?",
    ["Évaluer"],
    ["Écologie", "Pseudomonas"],
    "Principes",
    "Antibiothérapie probabiliste couvrant les germes hospitaliers selon le risque : bêtalactamine anti-Pseudomonas, carbapénème si EBLSE connue, associée à un aminoside si choc, vancomycine si SARM suspect ; désescalade à l’antibiogramme pour préserver l’écologie.",
    PILLY, saisie=vrai_faux("V Désescalade à l’antibiogramme | Élargissement du spectre à l’antibiogramme", "V Carbapénème si EBLSE connue | Amoxicilline si EBLSE connue", "V Aminoside ajouté si choc | Aminoside contre-indiqué si choc")))
C(Carte("bcm-r-doc1", "157-13", "medicaments", "Antibiothérapie documentée", "match", 5,
    "Associer germe documenté et traitement",
    ["Associer"],
    ["Antibiogramme", "Relais"],
    "Documentation",
    "S. aureus sensible à la méticilline : cloxacilline ou céfazoline ; SARM : vancomycine ou daptomycine ; candidémie : échinocandine ; streptocoque : amoxicilline ; relais oral possible selon le site et le germe.",
    PILLY, saisie=appariement(("SAMS", "Céfazoline"), ("SARM", "Daptomycine"), ("Candidémie", "Échinocandine"), ("Streptocoque", "Amoxicilline"))))
C(Carte("bcm-r-sec1", "157-03", "maladies", "Localisations secondaires", "match", 5,
    "Associer germe de bactériémie et localisation à rechercher",
    ["Associer"],
    ["Embolies", "Fond d’œil"],
    "Orientation",
    "S. aureus : endocardite, spondylodiscite (rachialgie), signes emboliques ; Streptococcus gallolyticus : néoplasie colique ; Candida : endophtalmie au fond d’œil ; anaérobies : porte d’entrée digestive ou gynécologique.",
    PILLY, saisie=appariement(("Streptococcus gallolyticus", "Néoplasie colique"), ("Candida", "Endophtalmie"), ("S. aureus et rachialgie", "Spondylodiscite"), ("Bacteroides", "Digestive"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("bcm-t-exa1", "157-10", "imagerie", "Bilan d’une bactériémie", "match", 4,
    "Bactériémie : examen orienté ?",
    ["Appariement"],
    ["Localisation", "Porte d’entrée"],
    "Examens",
    "Examens orientés vers la porte d’entrée et des localisations secondaires : échocardiographie si S. aureus, streptocoque, entérocoque ou hémocultures persistantes ; fond d’œil si candidémie (endophtalmie) ; échographie hépatobiliaire si porte d’entrée digestive ; coloscopie si S. gallolyticus.",
    PILLY, saisie=appariement(("Candidémie", "Fond d’œil"), ("Entérocoque", "Échocardiographie"), ("Streptococcus gallolyticus", "Coloscopie"), ("Bacille Gram négatif digestif", "Échographie hépatobiliaire"))))
C(Carte("bcm-t-sur1", "157-18", "biologie", "Surveillance d’une bactériémie", "multiple", 4,
    "Bactériémie à S. aureus : surveillance ?",
    ["Hémocultures de contrôle", "Courbe thermique", "Marqueurs inflammatoires"],
    ["48-72 h", "Persistance"],
    "Surveillance",
    "Surveillance : courbe thermique, état hémodynamique, hémocultures de contrôle (S. aureus, Candida), marqueurs inflammatoires. Une fièvre persistante doit faire rechercher une localisation secondaire, un matériel infecté, une infection associée aux soins ou une fièvre médicamenteuse.",
    PILLY, saisie=multiple("+Hémocultures de contrôle", "+Courbe thermique", "+Marqueurs inflammatoires", "Sérologie streptococcique", "Procalcitonine quotidienne pendant 3 mois")))
C(Carte("bcm-t-src1", "157-15", "prises-en-charge", "Contrôle de la source", "truefalse", 4,
    "Contrôle de la source infectieuse : vrai ou faux ?",
    ["Évaluer"],
    ["Choc septique", "Drainage"],
    "Prise en charge",
    "Contrôle de la source le plus tôt possible, surtout en cas de choc septique (dans les 6-12 h), par le geste le moins invasif efficace : retrait de cathéter, drainage percutané, endoscopie (CPRE), chirurgie.",
    SSC, saisie=vrai_faux("V Geste le moins invasif efficace | Chirurgie ouverte en première intention", "V Urgent si choc septique | Différé après guérison du choc", "V Retrait d’un cathéter infecté | Cathéter laissé en place")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("bcm-l-kt1", "157-06", "complications", "Infection liée au cathéter", "truefalse", 3,
    "Cathéter infecté : formes et complications, vrai ou faux ?",
    ["Évaluer"],
    ["Voie veineuse", "Bactériémie"],
    "Particularités",
    "Infection locale : pus au point de sortie, tunnelite. Bactériémie liée au cathéter : hémoculture en périphérie positive et culture du cathéter retiré positive au même germe (ou critères différentiels). Germes : staphylocoques (coagulase négative, doré), BGN dont Pseudomonas, Candida. Complications : sepsis grave, thrombophlébite suppurée, endocardite.",
    PILLY, saisie=vrai_faux("V Même germe sur cathéter et hémoculture | Germes différents requis", "V Tunnelite = infection locale | Tunnelite = infection urinaire", "V Thrombophlébite suppurée possible | Thrombophlébite exclue")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("bcm-c-hem1", "157-09", "biologie", "Prélèvement des hémocultures", "truefalse", 3,
    "Hémocultures de l’adulte : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Flacons", "Bactériémie"],
    "Modalités",
    "4 à 6 flacons de 10 mL, idéalement lors d’une ponction veineuse unique (sauf endocardite, où plusieurs prélèvements espacés documentent la bactériémie continue), avant antibiothérapie.",
    PILLY, saisie=vrai_faux("V 10 mL par flacon | 1 mL par flacon", "V Ponction veineuse unique habituelle | Six ponctions à 1 h d’intervalle habituelles", "V Avant antibiothérapie | Après 48 h d’antibiothérapie")))
C(Carte("bcm-c-hem2", "157-09", "biologie", "Staphylocoque coagulase négative", "unique", 3,
    "Une hémoculture à staphylocoque coagulase négative, sans matériel : interprétation ?",
    ["Contamination probable"],
    ["Peau", "Commensal"],
    "Interprétation",
    "Un germe commensal de la peau (staphylocoque coagulase négative) dans un seul flacon, sans matériel ni contexte évocateur, évoque une contamination.",
    PILLY, saisie=unique("+Contamination probable", "Endocardite certaine", "Sepsis grave", "Ostéite probable")))
C(Carte("bcm-c-hem3", "157-09", "biologie", "Hémocultures et endocardite", "unique", 3,
    "Suspicion d’endocardite : particularité des hémocultures ?",
    ["Prélèvements espacés"],
    ["Valve", "Bactériémie continue"],
    "Modalités",
    "Dans l’endocardite, plusieurs prélèvements espacés documentent la bactériémie continue.",
    PILLY, saisie=unique("+Prélèvements espacés", "Un flacon unique", "Prélèvement artériel", "Après antibiotique")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("bcm-p-ger1", "157-04", "germes", "Germe et porte d’entrée", "match", 3,
    "Bactériémie et porte d’entrée ou terrain : appariez.",
    ["Appariement"],
    ["Sang", "Porte d’entrée"],
    "Étiologie",
    "Streptococcus gallolyticus : lésions coliques (coloscopie). Staphylococcus aureus : cathéter, peau, usage de drogues IV. Entérobactéries : urines, voies biliaires. Streptocoque B : infection materno-fœtale. Haemophilus b : rare grâce à la vaccination.",
    PILLY, saisie=appariement(("Streptococcus gallolyticus", "Lésion colique"), ("Staphylococcus aureus", "Cathéter ou drogue IV"), ("Escherichia coli", "Voie urinaire"), ("Streptocoque B", "Materno-fœtale"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("bcm-s2-prb1", "157-12", "medicaments", "Bactériémie : antibiothérapie probabiliste", "truefalse", 3,
    "Bactériémie : élargir puis désescalader, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sang", "Antibiotique"],
    "Probabiliste",
    "Après hémocultures : antibiothérapie précoce, à doses adaptées, selon la porte d’entrée, le terrain et l’écologie (soins récents, bactérie multirésistante connue). Élargir en cas de sepsis grave ou de choc (bêtalactamine à large spectre ± aminoside, vancomycine ou daptomycine si SARM ou cathéter), puis désescalade secondaire selon l’antibiogramme.",
    PILLY, saisie=vrai_faux("V Désescalade selon l’antibiogramme | Spectre large maintenu", "V Choc : élargir le spectre | Choc : attendre l’antibiogramme", "V BMR connue : en tenir compte | BMR connue : sans incidence")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("bcm-u2-sui1", "157-16", "prises-en-charge", "Bactériémie à S. aureus", "multiple", 3,
    "Bactériémie à Staphylococcus aureus : modalités de suivi ?",
    ["Hémocultures de contrôle", "Échographie cardiaque", "Avis infectiologique", "Retrait du cathéter en cause"],
    ["Staphylocoque", "Sang"],
    "Suivi",
    "Bactériémie à S. aureus : avis infectiologique, hémocultures de contrôle à 48-72 h, échographie cardiaque (transœsophagienne si risque d’endocardite), cathéter retiré, recherche de foyers secondaires. Durée : au moins 14 jours après la première hémoculture négative si bactériémie non compliquée (pas d’endocardite ni de matériel, apyrexie et hémocultures négatives rapidement).",
    PILLY, saisie=multiple("+Hémocultures de contrôle", "+Échographie cardiaque", "+Avis infectiologique", "+Retrait du cathéter en cause", "Traitement oral de 7 jours d’emblée", "Aucune hémoculture de contrôle")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("bcm-x2-fie1", "157-18", "complications", "Fièvre persistante sous traitement d’une bactériémie", "multiple", 2,
    "Bactériémie traitée, fièvre persistante : causes ?",
    ["Localisation secondaire", "Matériel infecté", "Fièvre médicamenteuse"],
    ["Sang", "Antibiotique"],
    "Persistance",
    "Une fièvre persistante sous traitement doit faire rechercher une localisation secondaire (endocardite, abcès, spondylodiscite), un matériel infecté (cathéter), une infection associée aux soins, une thrombose veineuse, une fièvre médicamenteuse.",
    PILLY, saisie=multiple("+Localisation secondaire", "+Matériel infecté", "+Fièvre médicamenteuse", "Guérison en cours sans autre cause", "Hypothyroïdie")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("bcm-c3-ped1", "157-04", "germes", "Bactériémie de l’enfant", "match", 2,
    "Âge et germe de bactériémie typique : appariez.",
    ["Appariement"],
    ["Enfant", "Bactériémie"],
    "Âge",
    "Germes selon porte d’entrée : urinaire (E. coli), cutanée et cathéter (staphylocoques, plus rarement aux bacilles à Gram négatif), digestive basse (entérobactéries, entérocoque, S. gallolyticus : coloscopie), usager de drogues IV (S. aureus, risque d’endocardite) ; Listeria chez l’immunodéprimé. Enfant : nouveau-né (streptocoque B, E. coli), nourrisson (pneumocoque, méningocoque) ; Haemophilus b rare grâce à la vaccination.",
    PILLY, saisie=appariement(("Nouveau-né", "Streptocoque B"), ("Nourrisson", "Pneumocoque"), ("Usager de drogues IV", "Staphylococcus aureus"))))

# --- couverture 2026-12 (vague 36) ---
C(Carte("bcm-d3-sa1", "157-16", "prises-en-charge", "Bactériémie à S. aureus : suivi", "multiple", 2,
    "Bactériémie à S. aureus : mesures de suivi ?",
    ["Hémocultures de contrôle", "Échocardiographie", "Recherche d’un foyer profond"],
    ["Bactériémie", "Staphylocoque"],
    "Suivi",
    "Bactériémie à Staphylococcus aureus : hémocultures de contrôle à 48-72 h, échocardiographie (transthoracique, transœsophagienne si risque d’endocardite), recherche d’un foyer profond, retrait du matériel ; durée : au moins 14 jours après la première hémoculture négative si non compliquée (pas d’endocardite ni de matériel, hémocultures négatives rapidement), 4 à 6 semaines si compliquée.",
    PILLY, saisie=multiple("+Hémocultures de contrôle", "+Échocardiographie", "+Recherche d’un foyer profond", "Sérologie staphylococcique", "Arrêt des antibiotiques dès l’apyrexie")))
C(Carte("bcm-d3-nos1", "157-17", "medicaments", "Bactériémie associée aux soins", "unique", 3,
    "Bactériémie associée aux soins, risque de Pseudomonas : probabiliste ?",
    ["Pipéracilline-tazobactam"],
    ["Hôpital", "Bactériémie"],
    "Antibiotique",
    "Pour une bactériémie associée aux soins, l’antibiothérapie probabiliste couvre les germes hospitaliers selon le risque : bêtalactamine anti-Pseudomonas (pipéracilline-tazobactam, céfépime), ± amikacine si sepsis, + vancomycine si SARM suspecté (cathéter) ; carbapénème si BLSE connue ; désescalade selon l’antibiogramme.",
    PILLY, saisie=unique("+Pipéracilline-tazobactam", "Amoxicilline", "Ceftriaxone associée au métronidazole per os", "Pristinamycine")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("bcm-e3-sa1", "157-18", "prises-en-charge", "Bactériémie à S. aureus : bilan", "multiple", 2,
    "Bactériémie à S. aureus : examens du suivi ?",
    ["Hémocultures de contrôle", "Échocardiographie", "Recherche de localisations secondaires"],
    ["Sang", "Staphylocoque"],
    "Suivi",
    "Bactériémie à S. aureus : hémocultures de contrôle à 48-72 h (persistance = complication), échocardiographie (transthoracique ± transœsophagienne) pour rechercher une endocardite, recherche de localisations secondaires, retrait des cathéters ; surveillance clinique (fièvre, foyer) et biologique (CRP) ; fièvre persistante : foyer non drainé, endocardite, résistance.",
    PILLY, saisie=multiple("+Hémocultures de contrôle", "+Échocardiographie", "+Recherche de localisations secondaires", "Sérologie staphylococcique", "Coloscopie systématique")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("bcm-g3-hc1", "157-08", "biologie", "Hémocultures : modalités", "multiple", 2,
    "Hémocultures chez l’adulte : bonnes pratiques de prélèvement ?",
    ["Avant l’antibiothérapie", "Volume de sang suffisant", "Flacons aérobie et anaérobie"],
    ["Bactériémie", "Culture"],
    "Modalités",
    "Hémocultures : avant toute antibiothérapie, asepsie rigoureuse, volume suffisant (8-10 mL par flacon, 40-60 mL au total chez l’adulte : 4 à 6 flacons aérobie et anaérobie), prélèvement unique possible (méthode unique) ; ne pas retarder l’antibiothérapie d’un choc septique ; prélèvements orientés vers la porte d’entrée.",
    SSC, saisie=multiple("+Avant l’antibiothérapie", "+Volume de sang suffisant", "+Flacons aérobie et anaérobie", "Attendre un pic fébrile pour prélever", "Prélèvement sur la tubulure de perfusion")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("bcm-j3-nos1", "157-17", "medicaments", "Bactériémie associée aux soins : probabiliste", "multiple", 3,
    "Bactériémie associée aux soins avec sepsis : antibiothérapie probabiliste ?",
    ["Pipéracilline-tazobactam", "Amikacine si sepsis", "Vancomycine si cathéter suspect"],
    ["Hôpital", "Sang"],
    "Nosocomial",
    "Pour une bactériémie associée aux soins, l’antibiothérapie probabiliste couvre les germes hospitaliers selon le risque : bêtalactamine anti-Pseudomonas (pipéracilline-tazobactam, céfépime) ± amikacine si sepsis, + vancomycine si cathéter ou SARM suspecté ; réévaluation à 48-72 h selon l’antibiogramme.",
    PILLY, saisie=multiple("+Pipéracilline-tazobactam", "+Amikacine si sepsis", "+Vancomycine si cathéter suspect", "Amoxicilline en monothérapie", "Fosfomycine orale")))
C(Carte("bcm-j3-sa1", "157-16", "prises-en-charge", "Bactériémie à S. aureus : suivi", "truefalse", 3,
    "Bactériémie à Staphylococcus aureus : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sang", "Staphylocoque"],
    "Suivi",
    "Bactériémie à Staphylococcus aureus : hémocultures de contrôle à 48-72 h jusqu’à négativation, échocardiographie (transœsophagienne si risque d’endocardite), retrait du matériel ; durée au moins 14 jours après la première hémoculture négative si bactériémie non compliquée (pas d’endocardite ni de matériel, hémocultures négatives rapidement, apyrexie à 72 h), 4 à 6 semaines sinon ; avis infectiologique.",
    IDSA_SA, saisie=vrai_faux("V Hémocultures de contrôle jusqu’à négativation | Pas d’hémoculture de contrôle", "V 14 jours minimum si non compliquée | 5 jours si non compliquée", "F Échographie cardiaque inutile | Échographie cardiaque recommandée")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("bcm-t3-kt1", "157-12", "medicaments", "Bactériémie sur cathéter : probabiliste", "unique", 2,
    "Bactériémie liée aux soins sur cathéter : antibiothérapie probabiliste ?",
    ["Vancomycine ou daptomycine ± anti-Gram négatif"],
    ["Cathéter", "Sang"],
    "Probabiliste",
    "Antibiothérapie probabiliste d’une bactériémie selon la porte d’entrée et le terrain : sur cathéter ou liée aux soins récents, vancomycine ou daptomycine ± anti-Gram négatif ; élargir en cas de sepsis grave ou de choc ; à doses adaptées, puis désescalade selon l’antibiogramme.",
    PILLY, saisie=unique("+Vancomycine ou daptomycine ± anti-Gram négatif", "Amoxicilline seule à forte dose par voie orale", "Fluoroquinolone seule en monothérapie orale", "Fluconazole seul")))
C(Carte("bcm-t3-vol1", "157-08", "seuils", "Hémocultures : volume", "unique", 2,
    "Hémocultures de l’adulte : volume de sang par flacon ?",
    ["8 à 10 mL"],
    ["Sang", "Flacon"],
    "Volume",
    "Prélèvements d’urgence avant antibiothérapie : hémocultures (8-10 mL par flacon, 40-60 mL au total chez l’adulte, prélèvement unique possible en cas d’urgence), prélèvements orientés selon le foyer ; lactates pour évaluer la gravité ; ils ne doivent pas retarder l’antibiothérapie du choc septique.",
    PILLY, saisie=unique("+8 à 10 mL", "1 à 2 mL", "50 mL", "100 mL dans un seul flacon")))
C(Carte("bcm-t3-pct1", "157-11", "biologie", "Procalcitonine et hémocultures", "unique", 2,
    "Procalcitonine élevée chez un patient fébrile : remplace-t-elle les hémocultures ?",
    ["Non"],
    ["Infection", "Marqueur"],
    "Place",
    "Au cours d’une bactériémie, CRP et procalcitonine sont des marqueurs non spécifiques : elle ne remplace pas les hémocultures ; elle peut aider à la décision d’arrêt des antibiotiques (réanimation) ; une valeur normale n’élimine pas une infection localisée.",
    PILLY, saisie=unique("+Non", "Oui, toujours", "Oui, si supérieure à 2 ng/mL", "Non, sauf si elle dépasse 10 ng/mL")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("bcm-u3-cmp1", "157-02", "complications", "Bactériémie à S. aureus", "multiple", 2,
    "Bactériémie à Staphylococcus aureus : complications à rechercher ?",
    ["Endocardite", "Spondylodiscite", "Abcès profonds"],
    ["Staphylocoque", "Sang"],
    "Complications",
    "Bactériémies : fréquentes (E. coli premier germe), mortalité élevée pour S. aureus (20 à 30 %) ; complications : endocardite (échocardiographie systématique pour S. aureus), localisations secondaires ostéoarticulaires, spondylodiscite, abcès, choc septique.",
    PILLY, saisie=multiple("+Endocardite", "+Spondylodiscite", "+Abcès profonds", "Hépatite virale", "Pancréatite")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("bcm-ov4-kt1", "157-06", "maladies", "Frissons au branchement d’une voie centrale : bactériémie liée au cathéter", "unique", 4,
    "Nutrition parentérale sur voie centrale, frissons à chaque branchement : diagnostic ?",
    ["Bactériémie liée au cathéter"],
    ["Frissons à la manipulation", "Voie veineuse centrale"],
    "Frissons rythmés par les branchements",
    "Des frissons ou une fièvre déclenchés par la manipulation ou le branchement d’une voie veineuse centrale évoquent une bactériémie liée au cathéter. Il faut des hémocultures couplées (cathéter et périphérie : un délai différentiel de positivité ≥ 2 heures est en faveur) et le plus souvent le retrait du cathéter avec mise en culture. Germes les plus fréquents : staphylocoques, puis bacilles à Gram négatif et Candida.",
    PILLY, saisie=unique("+Bactériémie liée au cathéter", "Réaction allergique à la perfusion", "Thrombose veineuse profonde", "Pyélonéphrite aiguë")))
C(Carte("bcm-ov4-cand1", "157-05", "germes", "Réanimation, chirurgie digestive, voie centrale, antibiotiques larges : candidémie", "unique", 7,
    "Réanimation, chirurgie digestive, voie centrale, fièvre sous antibiotiques larges : diagnostic ?",
    ["Candidémie"],
    ["Terrain à risque de levures", "Fièvre persistante"],
    "Antibiothérapie large et voie centrale",
    "La candidémie (Candida albicans le plus souvent) survient sur un terrain : séjour en réanimation, chirurgie digestive, cathéter veineux central, nutrition parentérale, antibiothérapie à large spectre, neutropénie. Une fièvre persistante sous antibiotiques larges doit la faire rechercher par hémocultures. Traitement : échinocandine, retrait du cathéter, fond d’œil et échographie cardiaque à la recherche de localisations secondaires.",
    PILLY, saisie=unique("+Candidémie", "Aspergillose invasive", "Bactériémie à pneumocoque", "Fièvre médicamenteuse")))
C(Carte("bcm-ov4-sa1", "157-07", "germes", "Staphylococcus aureus dans une hémoculture : jamais un contaminant", "unique", 7,
    "Fièvre, un seul flacon positif à Staphylococcus aureus : interprétation ?",
    ["Bactériémie vraie"],
    ["Germe pathogène d’emblée", "Un flacon suffit"],
    "Un flacon suffit pour ce germe",
    "Staphylococcus aureus n’est jamais considéré comme un contaminant : un seul flacon positif suffit à retenir une bactériémie, à traiter (cloxacilline si sensible), avec recherche de la porte d’entrée, échocardiographie et hémocultures de contrôle. À l’inverse, un staphylocoque à coagulase négative dans un seul flacon, sans matériel, est le plus souvent une contamination.",
    PILLY, saisie=unique("+Bactériémie vraie", "Contamination probable", "Colonisation cutanée", "Résultat à recontrôler avant traitement")))
C(Carte("bcm-ov4-bact1", "157-04", "etiologies", "Bactériémie à Bacteroides : porte d’entrée digestive", "unique", 5,
    "Frissons, hémocultures à Bacteroides fragilis : porte d’entrée probable ?",
    ["Digestive"],
    ["Anaérobie strict", "Flore colique"],
    "Anaérobie de la flore intestinale",
    "Les bactéries anaérobies comme Bacteroides fragilis appartiennent à la flore du côlon : leur bactériémie oriente vers une porte d’entrée digestive (abcès, perforation, cancer colique, infection biliaire), parfois gynécologique. Le traitement associe une antibiothérapie active sur les anaérobies (métronidazole, amoxicilline-acide clavulanique, pipéracilline-tazobactam) et le contrôle de la source.",
    PILLY, saisie=unique("+Digestive", "Urinaire", "Cutanée", "Pulmonaire")))
C(Carte("bcm-ov4-eto1", "157-10", "imagerie", "Bactériémie à S. aureus sur prothèse valvulaire, ETT normale : ETO", "unique", 5,
    "Valve prothétique, bactériémie à S. aureus, ETT normale : examen suivant ?",
    ["Échographie cardiaque transœsophagienne"],
    ["Prothèse valvulaire", "ETT peu sensible"],
    "Sensibilité insuffisante de la voie transthoracique",
    "Toute bactériémie à Staphylococcus aureus impose une échocardiographie. L’échographie transthoracique est peu sensible, en particulier sur prothèse valvulaire : une ETT normale n’élimine pas l’endocardite, et l’échographie transœsophagienne est indiquée (prothèse ou matériel intracardiaque, bactériémie persistante, localisations secondaires). La TEP-TDM au FDG complète le bilan d’une endocardite sur prothèse douteuse.",
    IDSA_SA, saisie=unique("+Échographie cardiaque transœsophagienne", "Arrêt des explorations cardiaques à ce stade", "Scanner thoracique", "Coronarographie")))
C(Carte("bcm-ov4-aspl1", "157-04", "germes", "Asplénie et choc septique foudroyant : pneumocoque", "unique", 5,
    "Splénectomie ancienne, fièvre, choc septique foudroyant : germe le plus probable ?",
    ["Streptococcus pneumoniae"],
    ["Asplénie", "Germe encapsulé"],
    "Bactérie encapsulée",
    "Chez les patients aspléniques, le risque d’infection fulminante est dû aux bactéries encapsulées, au premier rang Streptococcus pneumoniae, puis Haemophilus influenzae et méningocoque. Prévention : vaccinations (pneumocoque, méningocoques, Haemophilus), antibioprophylaxie et éducation du patient (consulter et traiter en urgence toute fièvre).",
    PILLY, saisie=unique("+Streptococcus pneumoniae", "Staphylococcus aureus", "Escherichia coli", "Streptococcus agalactiae")))
C(Carte("bcm-ov4-bil1", "157-15", "prises-en-charge", "Angiocholite bactériémique : drainage biliaire endoscopique", "unique", 5,
    "Fièvre, ictère, douleur de l’hypochondre droit, hémocultures positives : geste urgent ?",
    ["Drainage biliaire par voie endoscopique"],
    ["Triade de Charcot", "Obstacle cholédocien"],
    "Infection en amont d’un obstacle",
    "Fièvre, ictère et douleur de l’hypochondre droit forment la triade de Charcot de l’angiocholite, souvent bactériémique (E. coli, Klebsiella, entérocoque, anaérobies). Le contrôle de la source repose sur le drainage biliaire, par voie endoscopique rétrograde (sphinctérotomie, extraction du calcul), en urgence en cas de sepsis, associé à une antibiothérapie active sur les entérobactéries.",
    PILLY, saisie=unique("+Drainage biliaire par voie endoscopique", "Cholécystectomie cœlioscopique en urgence", "Antibiothérapie sans geste", "Laparotomie exploratrice")))
C(Carte("bcm-ov4-pf1", "157-08", "prises-en-charge", "Purpura fulminans : antibiotique immédiat, avant tout prélèvement", "unique", 4,
    "Fièvre, purpura extensif nécrotique, au domicile : premier geste ?",
    ["Injection immédiate de ceftriaxone"],
    ["Purpura fulminans", "Urgence vitale"],
    "Ne pas retarder l’antibiotique",
    "Devant un purpura fébrile extensif ou nécrotique (purpura fulminans), l’antibiothérapie est injectée immédiatement, sur place, avant tout prélèvement : ceftriaxone (ou céfotaxime) IV, à défaut IM, puis transfert médicalisé. C’est l’exception à la règle des hémocultures avant antibiotique ; dans les autres sepsis, les hémocultures sont prélevées sans retarder le traitement.",
    PILLY, saisie=unique("+Injection immédiate de ceftriaxone", "Hémocultures puis antibiotique à l’hôpital", "Ponction lombaire première", "Transfert sans traitement")))

# --- questions nouvelles v69 ---
C(Carte("v69-157-01", "157-03", "etiologies", "Entérocoque après urologie", "unique", 5,
    "Entérocoque dans le sang après un geste sur la prostate : quelle porte d’entrée ?",
    ["Urinaire"],
    ["Bacille ou coque digestif", "ECBU à demander"],
    "Voie du geste",
    "Entérocoques et entérobactéries passent dans le sang lors d’un geste urologique ; si l’entérocoque persiste, on cherche une endocardite et un cancer colique.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Urinaire", "Cutanée", "Dentaire", "Pulmonaire")))
C(Carte("v69-157-02", "157-13", "medicaments", "Entérobactérie BLSE", "unique", 5,
    "Bactériémie grave à E. coli BLSE : quel antibiotique de référence ?",
    ["Carbapénème"],
    ["Résistance aux C3G", "Antibiogramme"],
    "Méropénème ou imipénème",
    "Une BLSE inactive les pénicillines et les C3G : un carbapénème est le traitement de référence des formes graves, avec relais plus étroit dès que l’antibiogramme le permet.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Carbapénème", "Ceftriaxone", "Amoxicilline", "Clindamycine")))
C(Carte("v69-157-03", "157-14", "prises-en-charge", "Candida et cathéter", "unique", 5,
    "Candidémie sur cathéter central : que faire du cathéter ?",
    ["Le retirer rapidement"],
    ["Levure dans le sang", "Fond d’œil à prévoir"],
    "Biofilm",
    "Un cathéter colonisé par Candida doit être retiré : le biofilm protège les levures. Fond d’œil et échocardiographie complètent le bilan, avec une échinocandine.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Le retirer rapidement", "Le garder avec un verrou", "Le rincer au sérum", "Le changer sur guide")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-157-01", "157-01", "maladies", "Bactériémie", "unique", 5,
    "Fongémie : quel genre de levure domine ?",
    ["Candida"],
    ["Cathéter, réanimation", "Fond d’œil"],
    "Microbiologie",
    "Candida est la première cause de fongémie ; Aspergillus ne pousse presque jamais en hémoculture.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Candida", "Aspergillus", "Cryptococcus", "Mucor")))
C(Carte("v70-157-02", "157-03", "signes", "Bactériémie", "unique", 5,
    "Bactériémie à streptocoque du groupe A : porte d’entrée à chercher ?",
    ["Cutanée"],
    ["Érysipèle", "Plaie"],
    "Sémiologie",
    "S. pyogenes entre surtout par la peau : plaie, varicelle, intertrigo.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Cutanée", "Urinaire", "Digestive", "Dentaire")))
C(Carte("v70-157-03", "157-08", "prises-en-charge", "Bactériémie", "unique", 5,
    "Désinfection avant hémoculture : quel produit ?",
    ["Chlorhexidine alcoolique"],
    ["Friction, séchage", "Contamination évitée"],
    "Prise en charge",
    "Antiseptique alcoolique avec temps de séchage : moins de faux positifs.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Chlorhexidine alcoolique", "Eau savonneuse seule", "Eau oxygénée", "Dakin")))
C(Carte("v70-157-04", "157-11", "biologie", "Bactériémie", "unique", 5,
    "CRP : combien de temps après l’agression atteint-elle son pic ?",
    ["48 heures"],
    ["Demi-vie 19 h", "Synthèse hépatique"],
    "Délai",
    "Elle monte dès la 6e heure, culmine vers 48 h ; la procalcitonine monte dès 3 h.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+48 heures", "30 minutes", "6 heures", "10 jours")))
C(Carte("v70-157-05", "157-12", "medicaments", "Bactériémie", "unique", 5,
    "Bactériémie d’origine biliaire : quelle association probabiliste ?",
    ["C3G et métronidazole"],
    ["Entérobactéries, anaérobies", "Drainage"],
    "Traitement",
    "Céfotaxime ou ceftriaxone + métronidazole, plus drainage de l’obstacle.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+C3G et métronidazole", "Cloxacilline et gentamicine", "Vancomycine seule", "Macrolide")))
C(Carte("v70-157-06", "157-13", "medicaments", "Bactériémie", "unique", 5,
    "Bactériémie à SARM : antibiotique de référence ?",
    ["Vancomycine"],
    ["Daptomycine en alternative", "Taux résiduel"],
    "Antibiothérapie",
    "La méticillino-résistance rend inefficaces presque toutes les bêtalactamines.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Vancomycine", "Cloxacilline", "Céfazoline", "Amoxicilline")))
C(Carte("v70-157-07", "157-13", "germes", "Bactériémie", "unique", 5,
    "Bactériémie à Pseudomonas : antibiotique actif ?",
    ["Céfépime"],
    ["Ceftazidime aussi", "Pipéracilline-tazobactam"],
    "Antibiothérapie",
    "Actifs : ceftazidime, céfépime, pipéracilline-tazobactam, méropénem, ciprofloxacine, amikacine.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Céfépime", "Amoxicilline", "Ceftriaxone", "Cotrimoxazole")))
C(Carte("v70-157-08", "157-14", "prises-en-charge", "Porte d’entrée", "unique", 5,
    "Bactériémie sur pyélonéphrite avec cavités dilatées : geste ?",
    ["Drainage en urgence"],
    ["Sonde JJ ou néphrostomie", "Obstacle"],
    "Prise en charge",
    "L’antibiotique seul échoue sur une rétention purulente : dérivation dans les heures.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Drainage en urgence", "Lithotritie", "Néphrectomie", "Alcalinisation")))
C(Carte("v70-157-09", "157-14", "prises-en-charge", "Porte d’entrée", "unique", 5,
    "Bactériémie sur chambre implantable tunnelisée au pus : conduite ?",
    ["Ablation du dispositif"],
    ["Tunnellite", "Pas de conservation"],
    "Prise en charge",
    "Tunnellite, choc, S. aureus ou Candida : retrait ; verrou seulement si germe peu virulent.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Ablation du dispositif", "Verrou antibiotique", "Rinçage", "Pansement seul")))
C(Carte("v70-157-10", "157-14", "prises-en-charge", "Porte d’entrée", "unique", 5,
    "Hémocultures de contrôle après S. aureus : quand ?",
    ["48 à 72 heures"],
    ["Jusqu’à négativation", "Endocardite"],
    "Délai",
    "S. aureus et Candida exigent des hémocultures de contrôle jusqu’à négativité.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+48 à 72 heures", "Jamais", "3 semaines", "2 heures")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-157-11", "157-03", "signes", "Bactériémie", "unique", 4,
    "Bactériémie à staphylocoque doré : quel organe toujours explorer ?",
    ["Cœur"],
    ["Échocardiographie systématique", "Dorsalgies aussi"],
    "Anatomie",
    "Échocardiographie systématique : endocardite dans 10-25 %.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Cœur", "Vésicule", "Prostate", "Sinus")))
C(Carte("v70-157-12", "157-13", "medicaments", "Bactériémie", "unique", 4,
    "Bactériémie à entérocoque fécal : quel antibiotique ?",
    ["Amoxicilline"],
    ["Résistance aux céphalosporines", "Foyer urinaire"],
    "Antibiothérapie",
    "E. faecalis : amoxicilline ; céphalosporines inefficaces.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Amoxicilline", "Ceftriaxone", "Cloxacilline", "Azithromycine")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-157-13", "157-01", "seuils", "Candidémie", "unique", 6,
    "Candidémie : durée de traitement après la première hémoculture négative ?",
    ["14 jours"],
    ["Hémocultures répétées", "Fond d’œil"],
    "Délai",
    "Compter à partir de la négativation, avec retrait du cathéter.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+14 jours", "24 heures", "3 jours", "6 mois")))
C(Carte("v70-157-14", "157-03", "germes", "Bactériémie", "unique", 7,
    "Bactériémie à Clostridium septicum : quelle maladie chercher ?",
    ["Cancer colique"],
    ["Coloscopie", "Myonécrose spontanée"],
    "Étiologie",
    "Comme Streptococcus gallolyticus, il révèle souvent une tumeur du côlon.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Cancer colique", "Endocardite", "Lithiase biliaire", "Cancer du poumon")))
C(Carte("v70-157-15", "157-11", "biologie", "Procalcitonine", "unique", 5,
    "Procalcitonine : combien de temps après l’agression s’élève-t-elle ?",
    ["3 à 6 heures"],
    ["Plus précoce que la CRP", "Pic à 24 heures"],
    "Délai",
    "La CRP monte vers 6-12 heures et culmine à 48 heures.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+3 à 6 heures", "5 minutes", "48 heures", "7 jours")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-157-16", "157-03", "signes", "Bactériémie", "unique", 6,
    "Bactériémie : quels tissus inspecter pour trouver une embolie septique ?",
    ["Doigts et conjonctives"],
    ["Purpura, nodosités", "Examen quotidien"],
    "Sémiologie",
    "Faux panaris d’Osler et placards de Janeway.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Doigts et conjonctives", "Cheveux", "Dents de lait", "Cérumen")))
C(Carte("v70-157-17", "157-07", "complications", "Bactériémie à S. aureus", "unique", 7,
    "Bactériémie à S. aureus et mal de dos : quelle localisation chercher ?",
    ["Vertèbre"],
    ["IRM", "Métastase septique"],
    "Anatomie",
    "Un foyer secondaire allonge le traitement à six semaines.",
    ("ESCMID-IDSA · Bactériémie à Staphylococcus aureus", "https://doi.org/10.1093/cid/ciy1095"), saisie=unique("+Vertèbre", "Rein polykystique", "Prostate", "Utérus")))
C(Carte("v70-157-18", "157-08", "seuils", "Hémocultures", "unique", 7,
    "Hémocultures : combien de temps au plus entre prélèvement et étuve ?",
    ["Quelques heures"],
    ["Température ambiante", "Jamais au réfrigérateur"],
    "Exploration",
    "Un délai long fait perdre des germes.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Quelques heures", "Deux jours", "Cinq jours", "Trois jours")))
C(Carte("v70-157-19", "157-12", "prises-en-charge", "Bactériémie", "unique", 6,
    "Bactériémie liée à un urètre bouché : quel geste avec l’antibiotique ?",
    ["Drainer les urines"],
    ["Sonde ou cathéter", "Source contrôlée"],
    "Geste",
    "Un obstacle rend l’antibiotique inefficace.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Drainer les urines", "Transfuser", "Dialyser d’emblée", "Faire jeûner")))
C(Carte("v70-157-20", "157-13", "prises-en-charge", "Bactériémie", "unique", 7,
    "Bactériémie, germe identifié et sensible : que faire du spectre ?",
    ["Le réduire"],
    ["Désescalade à 48-72 h", "Moins de résistances"],
    "Microbiologie",
    "Le relais oral est possible pour les entérobactéries.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Le réduire", "L’élargir", "Le garder identique", "Associer trois molécules")))
C(Carte("v70-157-21", "157-14", "prises-en-charge", "Bactériémie", "unique", 6,
    "Abcès du foie de 6 cm avec bactériémie : quel geste ?",
    ["Ponction-drainage"],
    ["Sous échographie ou scanner", "Culture du pus"],
    "Prise en charge",
    "L’antibiotique seul suffit pour les petits abcès multiples.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Ponction-drainage", "Transplantation", "Radiothérapie", "Embolisation")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-157-22", "157-01", "imagerie", "Bactériémie", "unique", 7,
    "Candidémie : pourquoi demander un fond d’œil ?",
    ["Dépister une choriorétinite"],
    ["Même sans plainte", "Durée prolongée si positif"],
    "Imagerie",
    "Un traitement de 4 à 6 semaines est alors requis.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Dépister une choriorétinite", "Chercher un œdème papillaire", "Mesurer la tension", "Voir un anneau vert")))
C(Carte("v70-157-23", "157-15", "prises-en-charge", "Contrôle de la source", "unique", 7,
    "Vésicule infectée, patient inopérable : quel drainage ?",
    ["Cholécystostomie"],
    ["Voie percutanée transhépatique", "Anesthésie locale"],
    "Prise en charge",
    "La cholécystectomie est différée.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Cholécystostomie", "Gastrostomie", "Néphrostomie", "Colostomie")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-157-24", "157-07", "etiologies", "Bactériémie", "unique", 7,
    "S. aureus en ville : quelle porte d’entrée chercher d’abord ?",
    ["Peau"],
    ["Plaie, furoncle, injection", "Examen nu"],
    "Étiologie",
    "Pieds du diabétique.",
    ("ESCMID-IDSA · Bactériémie à Staphylococcus aureus", "https://doi.org/10.1093/cid/ciy1095"), saisie=unique("+Peau", "Urines", "Côlon", "Dents")))
C(Carte("v70-157-25", "157-09", "sante-publique", "Hémocultures", "unique", 7,
    "Hémocultures en série unique : combien de ponctions veineuses ?",
    ["1"],
    ["Volume total de 40 à 60 mL", "Moins de contaminations"],
    "Nombre",
    "Sauf suspicion d’endocardite.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+1", "4", "6", "10")))
C(Carte("v70-157-26", "157-11", "biologie", "Marqueurs inflammatoires", "unique", 7,
    "CRP : par quelle interleukine le foie est-il stimulé ?",
    ["IL-6"],
    ["Synthèse hépatique", "Aussi facteur nécrosant"],
    "Biologie",
    "Bloquée par le tocilizumab.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+IL-6", "IL-2", "IL-10", "IL-5")))
C(Carte("v70-157-27", "157-11", "biologie", "Marqueurs inflammatoires", "unique", 7,
    "CRP : demi-vie plasmatique après arrêt du stimulus ?",
    ["≈ 19 heures"],
    ["Diminue de moitié chaque jour", "Suivi du traitement"],
    "Biologie",
    "Constante, quel que soit le malade.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+≈ 19 heures", "1 heure", "5 jours", "3 semaines")))
C(Carte("v70-157-28", "157-12", "medicaments", "Bactériémie", "unique", 7,
    "Bactériémie de porte dentaire chez un sujet sain : quel antibiotique ?",
    ["Amoxicilline"],
    ["Streptocoques oraux", "Chercher une endocardite"],
    "Antibiothérapie",
    "Panoramique dentaire.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Amoxicilline", "Ciprofloxacine", "Vancomycine", "Gentamicine seule")))
C(Carte("v70-157-29", "157-13", "medicaments", "Bactériémie", "unique", 7,
    "Bactériémie à Listeria : quelle classe est naturellement inactive ?",
    ["Céphalosporines"],
    ["Résistance naturelle", "Amoxicilline à choisir"],
    "Traitement",
    "Même problème pour l’entérocoque.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Céphalosporines", "Pénicillines", "Aminosides", "Sulfamides")))
C(Carte("v70-157-30", "157-13", "medicaments", "Bactériémie", "unique", 7,
    "E. coli multisensible sous céfotaxime : que faire ?",
    ["Relayer par amoxicilline"],
    ["Désescalade", "Pression de sélection moindre"],
    "Traitement",
    "Dès l’antibiogramme.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Relayer par amoxicilline", "Le garder 21 jours", "Ajouter un aminoside", "Tout arrêter")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-157-31", "157-02", "sante-publique", "Bactériémies", "unique", 7,
    "Bactériémie à S. aureus : quelle mortalité ?",
    ["≈ 20 à 30 %"],
    ["Échographie cardiaque systématique", "Hémocultures de contrôle"],
    "Santé publique",
    "Traiter au moins 14 jours.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+≈ 20 à 30 %", "≈ 1 %", "≈ 5 %", "≈ 80 %")))
C(Carte("v71-157-01", "157-18", "prises-en-charge", "Bactériémie à entérobactérie", "unique", 7,
    "Bactériémie à E. coli, évolution favorable : faut-il des hémocultures de contrôle ?",
    ["Non"],
    ["Apyrexie", "Porte d’entrée contrôlée"],
    "Conduite",
    "Le contrôle systématique vise S. aureus et Candida. Ici, la clinique suffit.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Non", "Oui, chaque jour", "Oui, pendant un mois", "Oui, après chaque fièvre")))
C(Carte("v71-157-02", "157-18", "seuils", "Candidémie", "unique", 8,
    "Candidémie : à partir de quand compte-t-on les 14 jours de traitement ?",
    ["Première hémoculture négative"],
    ["Contrôles quotidiens", "Sans localisation secondaire"],
    "Point de départ",
    "On répète les hémocultures jusqu’à négativation. Une localisation secondaire allonge le traitement.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Première hémoculture négative", "Premier jour de fièvre", "Retrait de la perfusion", "Retour de l’appétit")))
C(Carte("v71-157-03", "157-10", "imagerie", "Bactériémie et rachis", "unique", 6,
    "Bactériémie à S. aureus avec douleur du dos : quel examen ?",
    ["IRM du rachis"],
    ["Spondylodiscite", "Risque d’épidurite"],
    "Examen",
    "La douleur rachidienne fébrile évoque une localisation secondaire. L’IRM est positive bien avant la radiographie.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+IRM du rachis", "Radiographie du thorax", "EMG", "Ostéodensitométrie")))
C(Carte("v71-157-04", "157-10", "imagerie", "Bactériémie à Klebsiella", "unique", 11,
    "Bactériémie à Klebsiella hypervirulente : quel organe explorer d’abord ?",
    ["Foie"],
    ["Abcès", "Origine asiatique, diabète"],
    "Organe",
    "Ces souches donnent un abcès hépatique, parfois une endophtalmie ou une méningite.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Foie", "Thyroïde", "Sein", "Testicule")))
C(Carte("v71-157-05", "157-18", "biologie", "Bactériémie à S. aureus", "unique", 5,
    "Bactériémie à S. aureus, apyrexie obtenue : que faut-il refaire quand même ?",
    ["Hémocultures"],
    ["48 à 72 heures", "Jusqu’à négativation"],
    "Contrôle",
    "Une bactériémie persistante sans fièvre existe : elle fait chercher une endocardite ou un foyer profond.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Hémocultures", "ECBU", "Coproculture", "Ponction lombaire")))
C(Carte("v71-157-06", "157-18", "seuils", "Bactériémie à S. aureus", "unique", 7,
    "Bactériémie à S. aureus : à compter de quel jour court la durée du traitement ?",
    ["Première hémoculture négative"],
    ["14 jours au moins", "Contrôles répétés"],
    "Point de départ",
    "On compte les jours efficaces, sang stérilisé. Une endocardite ou un matériel en place allonge la durée.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Première hémoculture négative", "Premier frisson", "Premier pic de CRP", "Admission à l’hôpital")))
C(Carte("v71-157-07", "157-10", "complications", "Foie et Klebsiella", "unique", 8,
    "Quelle localisation profonde donne une Klebsiella hypervirulente ?",
    ["Abcès du foie"],
    ["Asie, diabète", "Œil menacé"],
    "Localisation",
    "L’endophtalmie associée peut faire perdre la vue.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Abcès du foie", "Arthrite", "Otite", "Endométrite")))
C(Carte("v71-157-08", "157-10", "signes", "Dos et staphylocoque", "unique", 5,
    "Mal de dos et S. aureus dans le sang : que craindre ?",
    ["Spondylodiscite"],
    ["IRM du rachis", "Déficit moteur à chercher"],
    "Complication",
    "Une épidurite comprime la moelle : examen neurologique répété.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Spondylodiscite", "Lumbago", "Arthrose", "Hernie discale")))
C(Carte("v71-157-09", "157-07", "signes", "Porte d’entrée du staphylocoque", "unique", 3,
    "Quelle est la porte d’entrée habituelle du staphylocoque doré ?",
    ["Peau"],
    ["Plaie, panaris", "Cathéter à l’hôpital"],
    "Porte",
    "S. aureus dans les urines traduit souvent une bactériémie.",
    ("ESCMID-IDSA · Bactériémie à Staphylococcus aureus", "https://doi.org/10.1093/cid/ciy1095"), saisie=unique("+Peau", "Côlon", "Poumon", "Vessie")))
C(Carte("v71-157-10", "157-07", "sante-publique", "Endocardite et staphylocoque", "unique", 6,
    "Quel est le risque d’endocardite quand S. aureus passe dans le sang ?",
    ["10 à 25 %"],
    ["Échographie pour tous", "Prothèse"],
    "Part",
    "C’est la raison d’une échocardiographie systématique.",
    ("ESCMID-IDSA · Bactériémie à Staphylococcus aureus", "https://doi.org/10.1093/cid/ciy1095"), saisie=unique("+10 à 25 %", "0,1 à 1 %", "50 à 60 %", "80 à 90 %")))
C(Carte("v71-157-11", "157-07", "biologie", "Un flacon suffit", "unique", 5,
    "Un seul flacon positif à quel germe suffit pour affirmer une bactériémie ?",
    ["Staphylococcus aureus"],
    ["Pathogène par nature", "Traitement immédiat"],
    "Germe",
    "Les germes de la peau demandent au moins deux hémocultures.",
    ("ESCMID-IDSA · Bactériémie à Staphylococcus aureus", "https://doi.org/10.1093/cid/ciy1095"), saisie=unique("+Staphylococcus aureus", "Staphylococcus epidermidis", "Cutibacterium acnes", "Corynebacterium")))
C(Carte("v71-157-12", "157-10", "imagerie", "Moelle comprimée", "unique", 2,
    "Quel examen montre une compression de la moelle ?",
    ["IRM du rachis"],
    ["T2 et gadolinium", "En urgence"],
    "Examen",
    "Elle voit aussi une infection du disque dès les premiers jours.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+IRM du rachis", "Radiographie", "Électromyogramme", "Scintigraphie")))
C(Carte("v71-157-13", "157-10", "maladies", "Disque infecté", "unique", 3,
    "Quelle infection explique une dorsalgie avec CRP élevée ?",
    ["Spondylodiscite"],
    ["Douleur inflammatoire", "Biopsie si hémocultures négatives"],
    "Infection",
    "Six semaines d’antibiotique suffisent le plus souvent.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Spondylodiscite", "Sacralgie", "Méningite", "Myosite")))
C(Carte("v71-157-14", "157-10", "imagerie", "Végétation de 3 mm", "unique", 4,
    "Quel examen voit une végétation de 3 mm ?",
    ["Échographie cardiaque transœsophagienne"],
    ["Sonde derrière l’oreillette", "Abcès de l’anneau"],
    "Examen",
    "On le répète à une semaine si le doute persiste.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Échographie cardiaque transœsophagienne", "Échographie cardiaque transthoracique", "Radiographie", "ECG")))
C(Carte("v71-157-15", "157-07", "biologie", "Un flacon qui compte", "unique", 3,
    "Hémoculture : quel germe n’est pas un contaminant, même isolé une fois ?",
    ["Staphylococcus aureus"],
    ["Écho-cœur ensuite", "Recontrôler à 48 heures"],
    "Germe",
    "Un staphylocoque blanc demande, lui, plusieurs flacons.",
    ("ESCMID-IDSA · Bactériémie à Staphylococcus aureus", "https://doi.org/10.1093/cid/ciy1095"), saisie=unique("+Staphylococcus aureus", "Cutibacterium acnes", "Corynebacterium", "Staphylococcus epidermidis")))
C(Carte("v71-157-16", "157-03", "imagerie", "Un germe, un côlon", "unique", 3,
    "Endocardite à streptocoque du groupe D : quel examen digestif programmer ?",
    ["Coloscopie"],
    ["Adénome ou cancer", "Ancien S. bovis"],
    "Examen",
    "Le lien avec les tumeurs coliques est fort.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Coloscopie", "Échographie du foie", "Manométrie", "Vidéocapsule")))
C(Carte("v71-157-17", "157-03", "germes", "Après le bistouri de l’urologue", "unique", 3,
    "Hémoculture à E. faecalis deux jours après une cystoscopie : quelle porte d’entrée ?",
    ["Urinaire"],
    ["Prostate", "ECBU"],
    "Porte",
    "L’endocardite reste à rechercher.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Urinaire", "Pulmonaire", "Cutanée", "Dentaire")))
C(Carte("v71-157-18", "157-03", "germes", "Une simple écorchure", "unique", 2,
    "S. pyogenes dans le sang d’un jardinier : quelle porte d’entrée examiner d’abord ?",
    ["Cutanée"],
    ["Plaie, varicelle, intertrigo", "Aussi le pharynx"],
    "Porte",
    "La gorge est l’autre origine classique.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Cutanée", "Urinaire", "Biliaire", "Pulmonaire")))
C(Carte("v71-157-19", "157-03", "germes", "L’anaérobie qui trahit", "unique", 4,
    "Myonécrose spontanée à C. septicum : quelle maladie sous-jacente dépister ?",
    ["Cancer colique"],
    ["Muqueuse rompue", "Coloscopie après stabilisation"],
    "Maladie",
    "Une neutropénie est l’autre terrain classique.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Cancer colique", "Ulcère gastrique", "Tuberculose intestinale", "Maladie cœliaque")))
C(Carte("v71-157-20", "157-03", "signes", "De petites taches rouges", "unique", 3,
    "Staphylocoque doré dans le sang : où chercher des emboles à l’œil nu ?",
    ["Doigts et conjonctives"],
    ["Janeway, Osler", "Purpura"],
    "Zones",
    "Le fond d’œil complète l’examen.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Doigts et conjonctives", "Cuir chevelu et nuque", "Dos et fesses", "Genoux et coudes")))
C(Carte("v71-157-21", "157-08", "prises-en-charge", "Une heure, pas plus", "unique", 3,
    "Choc septique, accès veineux difficile, flacons non prélevés : quelle règle prime ?",
    ["Ne pas retarder le traitement"],
    ["Antibiotique dans l’heure", "Mortalité croissante"],
    "Règle",
    "Chaque heure perdue augmente la mortalité.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Ne pas retarder le traitement", "Attendre le laboratoire", "Multiplier les prélèvements", "Attendre la pose d’un cathéter central")))
C(Carte("v71-157-22", "157-08", "seuils", "Remplir assez", "unique", 3,
    "Flacon aérobie rempli de 2 mL seulement : combien aurait-il fallu ?",
    ["8 à 10 mL"],
    ["Sensibilité liée au volume", "Repère sur l’étiquette"],
    "Volume",
    "Le volume compte plus que le nombre de ponctions.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+8 à 10 mL", "1 à 2 mL", "20 à 25 mL", "40 à 50 mL")))
C(Carte("v71-157-23", "157-08", "medicaments", "Dans la sacoche du médecin", "unique", 1,
    "Adolescente fébrile, taches violettes qui s’étendent, SAMU à 30 minutes : que faire ?",
    ["Injection immédiate de ceftriaxone"],
    ["Deux grammes", "IV ou IM"],
    "Geste",
    "On note l’heure et la dose pour l’hôpital.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Injection immédiate de ceftriaxone", "Paracétamol et surveillance", "Ponction lombaire à domicile", "Appel au laboratoire")))
C(Carte("v71-157-24", "157-08", "prises-en-charge", "Éviter la fausse alerte", "unique", 3,
    "Staphylocoque blanc sur un seul flacon : quel antiseptique cutané réduit ce risque ?",
    ["Chlorhexidine alcoolique"],
    ["Temps de séchage", "Bouchon désinfecté aussi"],
    "Produit",
    "On laisse sécher avant de piquer.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Chlorhexidine alcoolique", "Eau et savon doux", "Eau oxygénée", "Sérum physiologique")))
C(Carte("v71-157-25", "157-08", "prises-en-charge", "Le coursier est en retard", "unique", 4,
    "Prélèvement à 18 heures, laboratoire fermé jusqu’à demain : quel délai avant l’incubation ne pas dépasser ?",
    ["Quelques heures"],
    ["Température ambiante", "Jamais au réfrigérateur"],
    "Délai",
    "On ne met jamais les flacons au froid.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Quelques heures", "Quelques jours", "Une semaine", "Quelques secondes")))
C(Carte("v71-157-26", "157-01", "prises-en-charge", "Jamais une simple souillure", "unique", 1,
    "Une hémoculture sur trois pousse à Candida : que décider ?",
    ["Traitement antifongique"],
    ["Échinocandine", "Retrait du cathéter"],
    "Décision",
    "On retire aussi le cathéter.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Traitement antifongique", "Attendre un second flacon", "Antibiotique à large spectre", "Simple surveillance")))
C(Carte("v71-157-27", "157-01", "biologie", "Compter les flacons", "unique", 1,
    "S. epidermidis : combien d’hémocultures doivent pousser pour y croire ?",
    ["Au moins deux"],
    ["Contaminant de la peau", "Même antibiogramme"],
    "Nombre",
    "Une souche isolée vient souvent de la peau.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Au moins deux", "Une seule suffit", "Toutes sans exception", "Exactement dix")))
C(Carte("v71-157-28", "157-01", "germes", "Une levure de nos muqueuses", "unique", 1,
    "Levure des hémocultures en réanimation : quel genre est isolé neuf fois sur dix ?",
    ["Candida"],
    ["Tube digestif et cathéter", "Fluconazole parfois inactif"],
    "Genre",
    "Il vient du tube digestif ou du cathéter.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Candida", "Aspergillus", "Cryptococcus", "Pneumocystis")))
C(Carte("v71-157-29", "157-01", "seuils", "Le compte à rebours", "unique", 2,
    "Levures disparues du sang, sans métastase septique : quelle durée d’antifongique ensuite ?",
    ["14 jours"],
    ["Depuis la première culture stérile", "Fond d’œil normal"],
    "Durée",
    "Une localisation profonde prolonge le traitement.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+14 jours", "3 jours", "5 jours", "6 mois")))
C(Carte("v71-157-30", "157-01", "complications", "Une levure dans l’œil", "unique", 2,
    "Septicémie à levures : pourquoi appeler l’ophtalmologue même sans plainte ?",
    ["Dépister une choriorétinite"],
    ["Taches blanches du fond d’œil", "Traitement prolongé"],
    "Motif",
    "Elle peut rester muette et prolonge le traitement.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Dépister une choriorétinite", "Mesurer la réfraction", "Chercher un glaucome", "Prescrire des larmes")))
C(Carte("v71-157-31", "157-09", "seuils", "Remplir les flacons", "unique", 2,
    "Suspicion de bactériémie de l’adulte : combien de sang ensemencer au total ?",
    ["40 à 60 mL"],
    ["Quatre à six flacons", "Aérobies et anaérobies"],
    "Quantité",
    "Cela remplit quatre à six flacons.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+40 à 60 mL", "5 à 10 mL", "10 à 15 mL", "150 à 200 mL")))
C(Carte("v71-157-32", "157-09", "biologie", "Un germe de la peau", "unique", 2,
    "S. epidermidis dans un seul flacon : que faut-il pour y croire ?",
    ["Au moins deux hémocultures positives"],
    ["Contamination fréquente", "Même antibiogramme"],
    "Condition",
    "Les souches doivent avoir le même antibiogramme.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Au moins deux hémocultures positives", "Une CRP supérieure à 100 mg/L", "Une fièvre à 40 °C", "Un germe multisensible")))
C(Carte("v71-157-33", "157-09", "biologie", "Un flacon à moitié vide", "unique", 1,
    "Hémocultures mal remplies : quel facteur clé de positivité est négligé ?",
    ["Volume de sang prélevé"],
    ["Chaque millilitre compte", "Dix par flacon"],
    "Facteur",
    "Chaque millilitre ajouté augmente la sensibilité.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Volume de sang prélevé", "Moment du pic fébrile", "Température du flacon", "Côté de la ponction")))
C(Carte("v71-157-34", "157-09", "biologie", "Prendre son temps", "unique", 3,
    "Endocardite subaiguë : comment organiser les trois paires de flacons ?",
    ["Prélèvements espacés"],
    ["Bactériémie continue à prouver", "Avant antibiotique"],
    "Organisation",
    "On prouve ainsi une bactériémie continue.",
    ("CMIT · Pilly étudiant, bactériémies et fongémies", "https://www.infectiologie.com/fr/pilly-etudiant.html"), saisie=unique("+Prélèvements espacés", "Tout sur le cathéter en place", "Une seule ponction", "Après la première dose")))
C(Carte("v71-157-35", "157-07", "biologie", "Un seul suffit", "unique", 2,
    "Staphylocoque doré dans un flacon sur quatre : que retenir ?",
    ["Bactériémie vraie"],
    ["Traiter sans attendre", "Porte d’entrée à chercher"],
    "Interprétation",
    "Seuls les germes cutanés banals exigent plusieurs flacons.",
    ("ESCMID-IDSA · Bactériémie à Staphylococcus aureus", "https://doi.org/10.1093/cid/ciy1095"), saisie=unique("+Bactériémie vraie", "Contamination cutanée", "Colonisation nasale", "Portage transitoire")))
C(Carte("v71-157-36", "157-07", "complications", "Un dos qui fait mal", "unique", 2,
    "S. aureus dans le sang et raideur du dos : quel os examiner par IRM ?",
    ["Vertèbre"],
    ["Spondylodiscite", "Épidurite possible"],
    "Os",
    "Une spondylodiscite prolonge le traitement et menace la moelle.",
    ("ESCMID-IDSA · Bactériémie à Staphylococcus aureus", "https://doi.org/10.1093/cid/ciy1095"), saisie=unique("+Vertèbre", "Sternum", "Crête iliaque", "Côte")))
