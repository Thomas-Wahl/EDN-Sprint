"""Item 320 · Myélome multiple des os."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SFH = ("Société française d’hématologie · Référentiel d’hématologie, item 320 Myélome multiple", "https://sfh.hematologie.net")
IMWG = ("IMWG · Rajkumar SV et al. Updated criteria for the diagnosis of multiple myeloma. Lancet Oncol 2014;15:e538-48", "https://doi.org/10.1016/S1470-2045(14)70442-5")

LOT = Lot(items=[320], theme={320: "hemato"}, icone={320: "onco"}, etiquette={320: "Myélome"})
C = LOT.cartes.append

C(Carte("mye-definition", "320-01", "maladies", "Définition du myélome", "single", 1,
    "Comment définit-on le myélome multiple ?",
    ["Prolifération plasmocytaire clonale médullaire"],
    ["Lignée B terminale", "Moelle"],
    "Définition",
    "Le myélome multiple est une hémopathie maligne caractérisée par la prolifération d’un clone de plasmocytes dans la moelle osseuse, sécrétant le plus souvent une immunoglobuline monoclonale complète (IgG > IgA) et/ou des chaînes légères libres (myélome à chaînes légères, 15-20 %). Rare avant 40 ans, âge médian au diagnostic vers 70 ans. Il est toujours précédé d’une gammapathie monoclonale de signification indéterminée (MGUS).",
    SFH, saisie=unique("+Prolifération plasmocytaire clonale", "Prolifération de lymphocytes B ganglionnaires", "Prolifération de myéloblastes", "Infiltration lymphoplasmocytaire sécrétant une IgM")))
C(Carte("mye-mgus", "320-02", "biologie", "Critères de MGUS", "multi", 2,
    "Quels critères définissent une gammapathie monoclonale de signification indéterminée (MGUS) ?",
    ["Pic < 30 g/L, plasmocytose < 10 %"],
    ["Seuil du pic", "Sans atteinte d’organe"],
    "MGUS",
    "MGUS (IMWG) : immunoglobuline monoclonale sérique < 30 g/L, plasmocytose médullaire clonale < 10 % et absence d’atteinte d’organe (pas de critère CRAB ni d’amylose). Fréquente (environ 3 % après 50 ans), elle évolue vers un myélome ou une autre hémopathie lymphoïde à un rythme d’environ 1 % par an : surveillance clinique et électrophorèse à vie. Myélome indolent (smoldering) : pic ≥ 30 g/L ou plasmocytose 10-60 %, sans événement définissant le myélome. Un pic se reconnaît à l’électrophorèse comme une bande étroite, le plus souvent dans les gammaglobulines.",
    IMWG, saisie=multiple("+Immunoglobuline monoclonale inférieure à 30 g/L", "+Plasmocytose médullaire inférieure à 10 %", "+Absence de critère CRAB", "Lésions lytiques multiples", "Protéinurie de Bence Jones supérieure à 1 g/24 h")))
C(Carte("mye-asympto", "320-03", "signes", "Présentations du myélome", "truefalse", 2,
    "Présentation clinique du myélome : vrai ou faux ?",
    ["Douleurs osseuses fréquentes, formes asymptomatiques"],
    ["Douleur osseuse", "Indolent"],
    "Présentation clinique",
    "La présentation la plus fréquente est faite de douleurs osseuses (rachis, côtes, bassin), d’horaire inflammatoire, avec possibles fractures pathologiques ou tassements vertébraux, et d’altération de l’état général. Autres : anémie, insuffisance rénale, hypercalcémie, infections bactériennes récidivantes (pneumocoque), compression médullaire. Il existe des formes asymptomatiques (myélome indolent) découvertes sur une VS élevée, une hyperprotidémie ou une électrophorèse : elles ne se traitent pas mais se surveillent, sauf critères de haut risque.",
    SFH, saisie=vrai_faux("V Les douleurs osseuses sont la présentation la plus fréquente | Les signes neurologiques sont la présentation la plus fréquente", "V Il existe des formes asymptomatiques | Le myélome est symptomatique par définition", "V Les infections à pneumocoque sont favorisées | Les infections à pneumocoque sont rares", "F Une forme indolente se traite d’emblée par chimiothérapie | Une forme indolente se surveille sans chimiothérapie", "F Les adénopathies sont au premier plan | Les adénopathies sont rares")))
C(Carte("mye-waldenstrom", "320-04", "maladies", "Maladie de Waldenström", "single", 2,
    "Quelle immunoglobuline monoclonale caractérise la maladie de Waldenström ?",
    ["IgM"],
    ["Lymphoplasmocytaire", "Hyperviscosité"],
    "Waldenström",
    "La maladie de Waldenström est un lymphome lymphoplasmocytaire avec infiltration médullaire et immunoglobuline monoclonale IgM (mutation MYD88 L265P dans plus de 90 % des cas). Elle donne adénopathies, splénomégalie, syndrome d’hyperviscosité (céphalées, troubles visuels, saignements), neuropathie (anti-MAG), cryoglobulinémie, mais pas de lésions osseuses lytiques, contrairement au myélome. Un myélome à IgM est exceptionnel.",
    SFH, saisie=unique("+IgM", "IgG", "IgA", "IgE")))
C(Carte("mye-crab", "320-05", "signes", "Critères CRAB", "match", 1,
    "Associez chaque lettre de CRAB à son atteinte.",
    ["C → hypercalcémie"],
    ["Calcium", "Bone"],
    "Critères CRAB",
    "CRAB = atteintes d’organe définissant le myélome symptomatique : C (calcium) hypercalcémie > 2,75 mmol/L ; R (renal) insuffisance rénale (créatinine > 177 µmol/L ou clairance < 40 mL/min) ; A (anemia) hémoglobine < 10 g/dL ou baisse de plus de 2 g/dL ; B (bone) au moins une lésion lytique osseuse. Depuis 2014 (IMWG, « SLiM-CRAB »), sont aussi traités : plasmocytose ≥ 60 %, rapport chaînes légères libres ≥ 100, plus d’une lésion focale en IRM.",
    IMWG, saisie=appariement(("C", "Hypercalcémie"), ("R", "Insuffisance rénale"), ("A", "Anémie"), ("B", "Lésions osseuses lytiques"))))
C(Carte("mye-decouverte", "320-06", "signes", "Circonstances de découverte", "multi", 1,
    "Quelles circonstances doivent faire évoquer un myélome ?",
    ["Douleurs osseuses, VS élevée, IRA, hypercalcémie"],
    ["VS", "Protidémie"],
    "Circonstances de découverte",
    "Évoquer un myélome devant : douleurs osseuses persistantes ou fracture pathologique (tassement vertébral), anémie normocytaire arégénérative, insuffisance rénale inexpliquée, hypercalcémie, infections bactériennes récidivantes, VS très accélérée avec CRP normale, hyperprotidémie, rouleaux érythrocytaires sur le frottis, compression médullaire, ou découverte fortuite d’un pic à l’électrophorèse. La VS peut être normale dans un myélome à chaînes légères.",
    SFH, saisie=multiple("+Tassement vertébral sans traumatisme", "+VS très élevée avec CRP normale", "+Insuffisance rénale inexpliquée", "+Hypercalcémie", "Hyperleucocytose à polynucléaires neutrophiles", "Hypocalcémie")))
C(Carte("mye-examens", "320-07", "biologie", "Mettre en évidence la gammapathie", "order", 2,
    "Classez les examens dans l’ordre logique pour caractériser une gammapathie monoclonale.",
    ["Électrophorèse, immunofixation, chaînes légères libres"],
    ["Électrophorèse", "Immunofixation"],
    "Examens de la gammapathie",
    "1) Électrophorèse des protéines sériques : détecte et quantifie le pic. 2) Immunofixation sérique : identifie le type de chaîne lourde (G, A, M…) et de chaîne légère (kappa ou lambda), indispensable, elle détecte aussi les petits pics. 3) Dosage sérique des chaînes légères libres et de leur rapport kappa/lambda (myélome à chaînes légères, suivi). Urines : protéinurie des 24 h, électrophorèse et immunofixation urinaires (protéinurie de Bence Jones, non détectée par la bandelette). Puis myélogramme (plasmocytose ≥ 10 %).",
    SFH, saisie=ordre("Électrophorèse des protéines sériques", "Immunofixation sérique", "Dosage des chaînes légères libres sériques", "Myélogramme")))
C(Carte("mye-rein", "320-08", "complications", "Atteintes rénales du myélome", "multi", 2,
    "Quels sont les trois types de complications rénales du myélome ?",
    ["Tubulopathie, amylose AL, dépôts de chaînes"],
    ["Tubulopathie", "Syndrome néphrotique"],
    "Complications rénales",
    "1) Néphropathie à cylindres myélomateux (tubulopathie, la plus fréquente) : précipitation des chaînes légères avec la protéine de Tamm-Horsfall, insuffisance rénale aiguë favorisée par déshydratation, hypercalcémie, AINS, produits de contraste iodés ; protéinurie faite de chaînes légères (bandelette négative). 2) Amylose AL : syndrome néphrotique (albumine). 3) Maladie des dépôts de chaînes légères (Randall) : syndrome néphrotique et insuffisance rénale. Prévention : hydratation, éviter néphrotoxiques ; traitement urgent du myélome.",
    SFH, saisie=multiple("+Néphropathie à cylindres myélomateux", "+Amylose AL", "+Maladie des dépôts de chaînes légères", "Glomérulonéphrite extracapillaire à anticorps anti-MBG", "Néphropathie à IgA")))
C(Carte("mye-hypercalcemie", "320-09", "prises-en-charge", "Hypercalcémie du myélome", "multi", 1,
    "Hypercalcémie à 3,5 mmol/L sur myélome : quel traitement en urgence ?",
    ["Hydratation, bisphosphonates IV, corticoïdes"],
    ["Volémie", "Antirésorptif"],
    "Urgence de l’hypercalcémie",
    "L’hypercalcémie est une urgence (troubles de conscience, déshydratation, insuffisance rénale, troubles du rythme : ECG). Traitement : réhydratation par sérum salé isotonique, bisphosphonate IV (zolédronate, dose adaptée à la fonction rénale) ou dénosumab si insuffisance rénale sévère, corticoïdes (efficaces dans le myélome), arrêt des médicaments hypercalcémiants (thiazidiques, vitamine D, calcium), et traitement spécifique du myélome. Les diurétiques de l’anse ne s’ajoutent qu’après réhydratation. Dialyse si insuffisance rénale anurique.",
    SFH, saisie=multiple("+Réhydratation par sérum salé isotonique", "+Bisphosphonate IV", "+Corticoïdes", "+Arrêt des thiazidiques", "Supplémentation en vitamine D", "Furosémide sans réhydratation")))
C(Carte("mye-radio", "320-10", "imagerie", "Lésion lytique du myélome", "single", 2,
    "Aspect radiographique typique d’une lésion osseuse myélomateuse ?",
    ["Lacune à l’emporte-pièce, sans condensation"],
    ["Crâne", "Ostéocondensation"],
    "Imagerie osseuse",
    "Les lésions myélomateuses sont des lacunes purement lytiques, arrondies, bien limitées, « à l’emporte-pièce », sans liseré de condensation périphérique (l’activité ostéoblastique est inhibée), typiquement au crâne (« crâne criblé »), au rachis, aux côtes, au bassin et aux os longs proximaux. Autres aspects : déminéralisation diffuse, tassements vertébraux. La scintigraphie est souvent normale (pas d’ostéoformation). Imagerie actuelle de référence : scanner corps entier basse dose, IRM, TEP-TDM ; la radiographie standard du squelette est délaissée.",
    SFH, saisie=unique("+Lacune à l’emporte-pièce", "Condensation osseuse diffuse", "Ostéolyse en bulbe d’oignon", "Verre dépoli avec liseré")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "mye-definition": "edn-320-01-v58",
    "mye-mgus": "lot-320-02",
    "mye-waldenstrom": "lot-320-04",
    "mye-crab": "lot-320-05",
    "mye-examens": "lot-320-07",
    "mye-rein": "lot-320-08",
    "mye-hypercalcemie": "lot-320-09"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("mye-v-rein", "320-08", "complications", "Atteintes rénales du myélome", "single", 5,
    "Myélome, insuffisance rénale aiguë, protéinurie faite de chaînes légères : mécanisme ?",
    ["Tubulopathie à cylindres"],
    ["Tubule", "Précipitation", "Bence Jones"],
    "Atteinte la plus fréquente",
    "Trois atteintes rénales du myélome : tubulopathie à cylindres myélomateux (la plus fréquente, protéinurie de chaînes légères, favorisée par déshydratation, AINS, produits iodés, hypercalcémie), amylose AL (syndrome néphrotique, albuminurie) et dépôts de chaînes légères (Randall).",
    SFH, saisie=unique("+Tubulopathie à cylindres", "Amylose AL glomérulaire avec albuminurie", "Glomérulonéphrite extracapillaire à croissants", "Néphropathie interstitielle immuno-allergique")))
C(Carte("mye-v-calc", "320-09", "prises-en-charge", "Hypercalcémie du myélome", "order", 5,
    "Ordonne la prise en charge d’une hypercalcémie sévère sur myélome.",
    ["Hydratation, bisphosphonate IV, corticoïdes, traitement du myélome"],
    ["Volémie", "Os", "Clone"],
    "Urgence",
    "Hypercalcémie symptomatique ou > 3 mmol/L : arrêt des médicaments hypercalcémiants, réhydratation par sérum salé isotonique, bisphosphonate IV (ou dénosumab si insuffisance rénale sévère), corticoïdes, puis traitement spécifique du myélome. ECG et surveillance de la calcémie et de la fonction rénale.",
    SFH, saisie=ordre("Réhydratation par sérum salé", "Bisphosphonate intraveineux", "Corticothérapie", "Traitement spécifique du myélome")))
C(Carte("mye-w-decouv", "320-06", "signes", "Circonstances de découverte", "single", 6,
    "Myélome : circonstance de découverte la plus fréquente ?",
    ["Douleurs osseuses"],
    ["Rachis", "Lyse", "Fracture"],
    "Révélation",
    "Circonstances de découverte du myélome : douleurs osseuses (rachis, côtes) ou fracture pathologique, anémie, VS élevée, hyperprotidémie, insuffisance rénale, hypercalcémie, infections récidivantes, découverte d’un pic sur une électrophorèse.",
    SFH, saisie=unique("+Douleurs osseuses", "Adénopathies périphériques", "Splénomégalie", "Prurit à l’eau après la douche")))
C(Carte("mye-w-exam", "320-07", "biologie", "Mise en évidence d’une gammapathie", "single", 6,
    "Pic monoclonal à l’électrophorèse : examen qui le type ?",
    ["Immunofixation"],
    ["Chaîne lourde", "Chaîne légère", "Isotype"],
    "Caractérisation",
    "Gammapathie monoclonale : électrophorèse des protéines sériques (pic étroit), immunofixation sérique (type de chaîne lourde et légère), dosage des chaînes légères libres sériques, protéinurie des 24 h avec électrophorèse et immunofixation urinaires (Bence Jones).",
    IMWG, saisie=unique("+Immunofixation", "Bandelette urinaire", "Myélogramme", "Dosage pondéral des immunoglobulines")))
C(Carte("mye-w-def", "320-01", "maladies", "Définition", "single", 6,
    "Myélome multiple : cellule proliférante ?",
    ["Plasmocyte"],
    ["Moelle", "Clone", "Immunoglobuline"],
    "Hémopathie",
    "Myélome multiple : hémopathie maligne caractérisée par la prolifération clonale de plasmocytes médullaires, sécrétant le plus souvent une immunoglobuline monoclonale (IgG > IgA > chaînes légères), responsable d’atteintes d’organes (CRAB).",
    SFH, saisie=unique("+Plasmocyte", "Lymphocyte T", "Polynucléaire", "Mégacaryocyte")))
C(Carte("mye-w-mgus", "320-02", "seuils", "MGUS", "single", 6,
    "MGUS : plasmocytose médullaire maximale ?",
    ["< 10 %"],
    ["Moelle", "Sans CRAB", "Pic < 30 g/L"],
    "Critère diagnostique",
    "MGUS : pic monoclonal < 30 g/L, plasmocytose médullaire < 10 %, absence de CRAB et de critère SLiM. Risque de progression ≈ 1 %/an : surveillance clinique et biologique. Myélome : plasmocytose ≥ 10 % + critère CRAB ou SLiM.",
    IMWG, saisie=unique("+< 10 %", "< 60 %", "< 30 %", "< 1 %")))
C(Carte("mye-w-asympt", "320-03", "maladies", "Présentation clinique", "single", 6,
    "Myélome indolent (smoldering) : définition ?",
    ["Myélome sans atteinte d’organe"],
    ["Asymptomatique", "Surveillance", "CRAB absent"],
    "Forme asymptomatique",
    "Myélome indolent : pic ≥ 30 g/L ou plasmocytose 10-60 %, sans CRAB ni critère SLiM ; surveillance (pas de traitement sauf essais ou haut risque). Le myélome symptomatique est traité.",
    IMWG, saisie=unique("+Myélome sans atteinte d’organe", "Myélome avec fracture", "MGUS à IgM", "Plasmocytome solitaire")))
C(Carte("mye-w-crab", "320-05", "maladies", "Critères CRAB", "single", 6,
    "Critères CRAB : signification du R ?",
    ["Insuffisance rénale"],
    ["Renal", "Créatinine", "Chaînes légères"],
    "Acronyme",
    "CRAB : hyperCalcémie (> 2,75 mmol/L), insuffisance Rénale (créatinine > 177 µmol/L ou clairance < 40 mL/min), Anémie (Hb < 10 g/dL), lésions osseuses (Bone) lytiques. SLiM : plasmocytose ≥ 60 %, ratio chaînes légères ≥ 100, > 1 lésion focale à l’IRM.",
    IMWG, saisie=unique("+Insuffisance rénale", "Rate", "Rash cutané prurigineux", "Rétention urinaire aiguë douloureuse")))
C(Carte("mye-w-rx", "320-10", "imagerie", "Lésion lytique", "single", 6,
    "Radiographie : aspect de la lésion lytique myélomateuse ?",
    ["Géode à l’emporte-pièce"],
    ["Crâne", "Sans condensation", "Ronde"],
    "Aspect typique",
    "Lésions lytiques du myélome : géodes à l’emporte-pièce sans condensation périphérique (crâne « troué », côtes, bassin, rachis), ostéoporose diffuse, fractures. Bilan actuel : scanner corps entier basse dose, IRM ou TEP-scanner.",
    SFH, saisie=unique("+Géode à l’emporte-pièce", "Condensation diffuse", "Ostéophytes", "Bulbe d’oignon")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("mye-s-ex1", "320-07", "biologie", "Chaînes légères libres", "single", 6,
    "Gammapathie : dosage sérique très sensible des chaînes légères ?",
    ["Kappa et lambda libres"],
    ["Rapport", "Néphelométrie", "Bence Jones"],
    "Examens",
    "Électrophorèse des protéines sériques (pic), immunofixation (identifie le type de chaîne lourde et légère, détecte aussi les petits pics), dosage des chaînes légères libres sériques et de leur rapport kappa/lambda, recherche de protéinurie de Bence Jones (électrophorèse et immunofixation urinaires).",
    IMWG, saisie=unique("+Kappa et lambda libres", "Albumine sérique", "Haptoglobine", "Ferritine et coefficient de saturation")))
C(Carte("mye-s-ex2", "320-07", "biologie", "Bence Jones", "single", 5,
    "Protéinurie de Bence Jones : nature ?",
    ["Chaînes légères libres urinaires"],
    ["Urines", "Monoclonale", "Rein"],
    "Définition",
    "La protéinurie de Bence Jones correspond à l’élimination urinaire de chaînes légères libres monoclonales ; elle est recherchée par électrophorèse et immunofixation des urines.",
    IMWG, saisie=unique("+Chaînes légères libres urinaires", "Albumine filtrée en grande quantité", "Hémoglobine libre filtrée par le rein", "Myoglobine")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("mye-q-dec1", "320-06", "biologie", "Myélome : VS normale", "single", 6,
    "Myélome avec VS normale : forme évoquée ?",
    ["À chaînes légères"],
    ["Pic absent", "Protéinurie", "Bence Jones"],
    "Forme",
    "Circonstances de découverte d’un myélome : douleurs osseuses (la plus fréquente), fractures pathologiques, VS élevée, anémie normocytaire arégénérative, insuffisance rénale aiguë, hypercalcémie, infections bactériennes récidivantes ; la VS peut être normale dans un myélome à chaînes légères.",
    IMWG, saisie=unique("+À chaînes légères", "À IgG kappa", "Myélome indolent à IgA", "Leucémie à plasmocytes")))
C(Carte("mye-q-dec2", "320-06", "biologie", "Myélome : anémie", "single", 4,
    "Myélome : type d’anémie habituel ?",
    ["Normocytaire arégénérative"],
    ["Envahissement", "Moelle", "Réticulocytes"],
    "Anémie",
    "L’anémie du myélome est normocytaire, normochrome, arégénérative, liée à l’envahissement médullaire et à l’insuffisance rénale ; elle s’associe souvent à des rouleaux érythrocytaires.",
    SFH, saisie=unique("+Normocytaire arégénérative", "Microcytaire par carence martiale", "Macrocytaire régénérative", "Hémolytique avec schizocytes")))
C(Carte("mye-q-cal1", "320-09", "medicaments", "Dénosumab", "single", 6,
    "Hypercalcémie myélomateuse avec insuffisance rénale sévère : alternative aux bisphosphonates ?",
    ["Dénosumab"],
    ["Anti-RANKL", "Rein", "Ostéoclaste"],
    "Traitement",
    "Hypercalcémie sévère du myélome : réhydratation (sérum salé isotonique), bisphosphonate IV à dose adaptée à la fonction rénale ou dénosumab si insuffisance rénale sévère, corticoïdes, traitement du myélome ; les diurétiques de l’anse ne s’ajoutent qu’après réhydratation, en cas de surcharge.",
    IMWG, saisie=unique("+Dénosumab", "Calcitonine orale", "Thiazidique", "Vitamine D")))
C(Carte("mye-q-cal2", "320-09", "medicaments", "Furosémide : place", "truefalse", 5,
    "Hypercalcémie sévère du myélome : vrai ou faux ?",
    ["Réhydrater d’abord"],
    ["Ordre", "Volémie"],
    "Séquence",
    "La réhydratation est la première mesure ; le furosémide ne s’ajoute qu’après réhydratation en cas de surcharge, les thiazidiques sont contre-indiqués.",
    SFH, saisie=vrai_faux("V La réhydratation précède le furosémide | Le furosémide précède la réhydratation",
                          "V Les thiazidiques sont contre-indiqués | Les thiazidiques sont recommandés",
                          "F La dose de bisphosphonate ne dépend pas du rein | La dose de bisphosphonate dépend de la fonction rénale")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("mye-j-ren1", "320-08", "complications", "Myélome : rein", "truefalse", 5,
    "Néphropathie à cylindres myélomateux : vrai ou faux ?",
    ["Favorisée par la déshydratation"],
    ["Tamm-Horsfall", "Chaînes légères"],
    "Mécanisme",
    "Trois atteintes rénales du myélome : néphropathie à cylindres (précipitation des chaînes légères avec l’uromoduline, favorisée par déshydratation, hypercalcémie, AINS, produits iodés), amylose AL (syndrome néphrotique) et maladie des dépôts de chaînes.",
    SFH, saisie=vrai_faux("V Les produits de contraste iodés la favorisent | Les produits de contraste iodés la préviennent",
                          "V L’hypercalcémie la favorise | L’hypercalcémie protège le rein du myélome",
                          "F Elle donne typiquement un syndrome néphrotique | L’amylose AL donne typiquement un syndrome néphrotique")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("mye-d-rx1", "320-10", "imagerie", "Lacune myélomateuse", "single", 4,
    "Lacune de myélome : aspect radiographique ?",
    ["Lyse à l’emporte-pièce sans liseré"],
    ["Ostéoblaste", "Condensation"],
    "Aspect",
    "Lésion lytique de myélome : lacunes à l’emporte-pièce, bien limitées, sans liseré de condensation périphérique (l’activité ostéoblastique est inhibée) ; crâne, rachis, côtes, bassin. Imagerie actuelle de référence : scanner corps entier basse dose (ou IRM, TEP) ; la radiographie standard du squelette est délaissée.",
    IMWG, saisie=unique("+Lyse à l’emporte-pièce sans liseré", "Condensation diffuse en ivoire", "Lacune à liseré épais", "Ostéophytose")))
C(Carte("mye-d-rx2", "320-10", "imagerie", "Bilan osseux du myélome", "single", 5,
    "Myélome : imagerie osseuse de référence actuelle ?",
    ["Scanner corps entier basse dose"],
    ["Radiographies", "Délaissé"],
    "Référence",
    "Le scanner corps entier basse dose remplace le bilan radiographique standard ; IRM ou TEP selon les cas.",
    IMWG, saisie=unique("+Scanner corps entier basse dose", "Scintigraphie osseuse", "Radiographies du squelette", "Échographie")))
C(Carte("mye-d-rx3", "320-10", "imagerie", "Scintigraphie et myélome", "single", 5,
    "Myélome : pourquoi la scintigraphie osseuse est peu sensible ?",
    ["Activité ostéoblastique inhibée"],
    ["Fixation", "Lyse pure"],
    "Mécanisme",
    "La scintigraphie détecte l’activité ostéoblastique, inhibée dans le myélome : lésions souvent non fixantes.",
    IMWG, saisie=unique("+Activité ostéoblastique inhibée", "Excès d’ostéoblastes", "Hypercalcémie", "Insuffisance rénale")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("mye-b-def2", "320-01", "maladies", "Précurseur du myélome", "single", 4,
    "Myélome : stade précurseur constant ?",
    ["MGUS"],
    ["Gammapathie", "Indéterminée"],
    "Précurseur",
    "Le myélome est toujours précédé d’une gammapathie monoclonale de signification indéterminée (MGUS), puis parfois d’un myélome indolent.",
    IMWG, saisie=unique("+MGUS", "Leucémie lymphoïde chronique", "Maladie de Waldenström", "Amylose AA")))
C(Carte("mye-b-def3", "320-01", "maladies", "Âge du myélome", "single", 5,
    "Myélome : âge médian au diagnostic ?",
    ["≈ 70 ans"],
    ["Sujet âgé", "Rare avant 40"],
    "Âge",
    "L’âge médian au diagnostic est d’environ 70 ans ; le myélome est rare avant 40 ans.",
    SFH, saisie=unique("+≈ 70 ans", "≈ 30 ans", "≈ 45 ans", "≈ 90 ans")))
C(Carte("mye-b-crab1", "320-05", "biologie", "Critères CRAB", "multiple", 4,
    "Critères CRAB du myélome ?",
    ["Hypercalcémie", "Insuffisance rénale", "Anémie", "Lésions osseuses"],
    ["Organe", "Symptomatique"],
    "CRAB",
    "CRAB = atteintes d’organe définissant le myélome symptomatique : hypercalcémie > 2,75 mmol/L, insuffisance rénale (créatinine > 177 µmol/L ou clairance < 40 mL/min), anémie < 10 g/dL, lésions osseuses lytiques. Critères SLiM : plasmocytose ≥ 60 %, rapport chaînes légères libres ≥ 100, > 1 lésion focale à l’IRM.",
    IMWG, saisie=multiple("+Hypercalcémie", "+Insuffisance rénale", "+Anémie", "+Lésions osseuses", "Thrombocytose", "Hyperkaliémie")))
C(Carte("mye-b-crab2", "320-05", "biologie", "Critères SLiM", "single", 5,
    "Myélome : rapport de chaînes légères libres définissant la maladie ?",
    ["≥ 100"],
    ["SLiM", "Kappa/lambda"],
    "Seuil",
    "Les critères SLiM (plasmocytose ≥ 60 %, rapport CLL impliquée/non impliquée ≥ 100, > 1 lésion focale à l’IRM) définissent un myélome même sans CRAB.",
    IMWG, saisie=unique("+≥ 100", "≥ 2", "≥ 10", "≥ 1 000")))
C(Carte("mye-b-crab3", "320-05", "biologie", "Critère rénal du myélome", "single", 5,
    "CRAB : critère rénal ?",
    ["Clairance < 40 mL/min"],
    ["Créatinine", "177"],
    "Seuil",
    "Critère rénal : clairance < 40 mL/min ou créatinine > 177 µmol/L, attribuable au myélome.",
    IMWG, saisie=unique("+Clairance < 40 mL/min", "Clairance < 90 mL/min", "Protéinurie > 0,5 g/j", "Hématurie")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("mye-n-mgu1", "320-02", "maladies", "Critères de MGUS", "multiple", 5,
    "MGUS : critères ?",
    ["Pic < 30 g/L", "Plasmocytes médullaires < 10 %", "Pas d’atteinte d’organe"],
    ["CRAB", "Progression"],
    "Critères",
    "MGUS : composant monoclonal < 30 g/L, plasmocytose médullaire < 10 %, absence d’atteinte d’organe (sans événement définissant le myélome) ; prévalence environ 3 % après 50 ans ; risque de progression ≈ 1 %/an vers myélome ou une autre hémopathie lymphoïde. Un pic se reconnaît à l’électrophorèse comme une bande étroite.",
    IMWG, saisie=multiple("+Pic < 30 g/L", "+Plasmocytes médullaires < 10 %", "+Pas d’atteinte d’organe", "Hypercalcémie", "Lésions lytiques")))
C(Carte("mye-n-mgu2", "320-02", "seuils", "Risque évolutif d’une MGUS", "single", 5,
    "MGUS : risque annuel de progression ?",
    ["Environ 1 %"],
    ["Myélome", "Surveillance"],
    "Risque",
    "Risque de progression d’environ 1 % par an vers un myélome ou une autre hémopathie lymphoïde : surveillance prolongée.",
    IMWG, saisie=unique("+Environ 1 %", "Environ 25 %", "Environ 50 %", "Environ 10 %")))
C(Carte("mye-n-mgu3", "320-02", "biologie", "Pic monoclonal", "single", 5,
    "Électrophorèse : aspect d’un pic monoclonal ?",
    ["Bande étroite"],
    ["Clone", "Gammaglobulines"],
    "Aspect",
    "Un pic monoclonal se reconnaît comme une bande étroite (base étroite), à typer par immunofixation ; une augmentation polyclonale est large, en dôme.",
    SFH, saisie=unique("+Bande étroite", "Dôme large", "Hypogammaglobulinémie", "Double pic albumine")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("mye-r-cli1", "320-03", "maladies", "Myélome symptomatique ou indolent", "match", 5,
    "Associer forme de myélome et caractéristique",
    ["Associer"],
    ["CRAB", "Plasmocytose"],
    "Présentation",
    "Myélome symptomatique : douleurs osseuses avec possibles fractures pathologiques, altération de l’état général, infections bactériennes récidivantes, anémie, insuffisance rénale, hypercalcémie (CRAB). Myélome indolent : plasmocytose 10-60 % ou pic ≥ 30 g/L, sans CRAB ni critère SLiM : surveillance sauf critères de haut risque.",
    IMWG, saisie=appariement(("Indolent", "Surveillance"), ("Fracture pathologique", "Symptomatique"), ("Plasmocytose ≥ 60 %", "Critère SLiM"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("mye-i-wal1", "320-04", "maladies", "Maladie de Waldenström : définition", "multiple", 4,
    "Maladie de Waldenström : caractéristiques ?",
    ["Lymphome lymphoplasmocytaire", "IgM monoclonale", "Mutation MYD88 L265P", "Infiltration médullaire"],
    ["Hyperviscosité", "Lyse osseuse"],
    "Waldenström",
    "La maladie de Waldenström est un lymphome lymphoplasmocytaire avec infiltration médullaire et immunoglobuline monoclonale IgM ; mutation MYD88 L265P dans plus de 90 % des cas. Elle donne adénopathies, splénomégalie, syndrome d’hyperviscosité, neuropathie anti-MAG, cryoglobulinémie, mais pas de lésions osseuses lytiques.",
    SFH, saisie=multiple("+Lymphome lymphoplasmocytaire", "+IgM monoclonale", "+Mutation MYD88 L265P", "+Infiltration médullaire", "Lésions osseuses lytiques", "IgG monoclonale")))
C(Carte("mye-i-wal2", "320-04", "maladies", "Waldenström ou myélome", "match", 4,
    "Hémopathie et caractéristique : appariez.",
    ["Appariement"],
    ["Pic", "Os"],
    "Différentiel",
    "Waldenström : IgM, MYD88 L265P, adénopathies, hyperviscosité, pas de lésions lytiques. Myélome : IgG ou IgA (ou chaînes légères), lésions osseuses lytiques, hypercalcémie, insuffisance rénale. MGUS IgM : pic < 30 g/L sans infiltration significative ni symptôme.",
    IMWG, saisie=appariement(("Maladie de Waldenström", "IgM et MYD88"), ("Myélome multiple", "Lésions lytiques"), ("MGUS", "Sans symptôme ni atteinte d’organe"))))
C(Carte("mye-i-wal3", "320-04", "complications", "Waldenström : hyperviscosité", "unique", 4,
    "Waldenström avec céphalées, flou visuel et épistaxis : complication ?",
    ["Syndrome d’hyperviscosité"],
    ["Fond d’œil", "Échanges plasmatiques"],
    "Urgence",
    "L’IgM pentamérique augmente la viscosité : céphalées, troubles visuels (fond d’œil : veines dilatées, hémorragies), saignements muqueux, troubles de conscience ; urgence : échanges plasmatiques.",
    SFH, saisie=unique("+Syndrome d’hyperviscosité", "Hypercalcémie", "Compression médullaire par plasmocytome", "Amylose cardiaque")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("mye-n2-dec1", "320-06", "signes", "Myélome : circonstances de découverte", "multiple", 2,
    "Circonstances évocatrices d’un myélome ?",
    ["Douleurs osseuses", "Infections bactériennes récidivantes", "Pic à l’électrophorèse", "Rouleaux sur le frottis"],
    ["Plasmocyte", "Os"],
    "Découverte",
    "Évoquer un myélome devant : douleurs osseuses, fracture pathologique, anémie liée à l’envahissement médullaire, hypercalcémie, insuffisance rénale, infections bactériennes récidivantes, VS élevée avec rouleaux érythrocytaires, ou découverte fortuite d’un pic à l’électrophorèse (CRAB).",
    SFH, saisie=multiple("+Douleurs osseuses", "+Infections bactériennes récidivantes", "+Pic à l’électrophorèse", "+Rouleaux sur le frottis", "Polyglobulie", "Hyperéosinophilie")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("mye-q2-hca1", "320-09", "prises-en-charge", "Hypercalcémie : urgence", "order", 3,
    "Hypercalcémie sévère : ordonnez le traitement.",
    ["Ordre"],
    ["Calcium", "Urgence"],
    "Traitement",
    "L’hypercalcémie est une urgence (troubles de conscience, troubles du rythme). Arrêt des médicaments hypercalcémiants, réhydratation par sérum salé isotonique en premier, puis bisphosphonate IV (ou dénosumab si insuffisance rénale), corticoïdes dans le myélome ; le furosémide ne s’ajoute qu’après réhydratation en cas de surcharge. Dialyse si insuffisance rénale anurique.",
    SFH, saisie=ordre("Arrêt des médicaments hypercalcémiants", "Réhydratation au sérum salé", "Bisphosphonate IV", "Dialyse si anurie")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("mye-s2-def1", "320-01", "maladies", "Myélome : définition", "truefalse", 3,
    "Myélome multiple : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Plasmocytes", "Moelle"],
    "Définition",
    "Le myélome multiple est une hémopathie maligne caractérisée par la prolifération d’un clone de plasmocytes dans la moelle osseuse, sécrétant le plus souvent une immunoglobuline monoclonale complète et/ou des chaînes légères libres, responsable d’atteintes d’organes (CRAB). Le myélome est toujours précédé d’une gammapathie monoclonale de signification indéterminée, puis parfois d’un myélome indolent.",
    IMWG, saisie=vrai_faux("V Précédé d’une MGUS | Sans phase prémaligne", "V Clone plasmocytaire | Clone lymphocytaire T", "V Chaînes légères possibles | Chaînes légères exclues")))
C(Carte("mye-s2-rx1", "320-10", "imagerie", "Myélome : lésions lytiques", "truefalse", 3,
    "Imagerie des lésions osseuses du myélome : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Os", "Imagerie"],
    "Lacunes",
    "Lésions lytiques du myélome : lacunes à l’emporte-pièce, bien limitées, sans condensation périphérique, typiquement au crâne (« crâne criblé »), au rachis, au bassin, aux côtes et aux os longs proximaux. Imagerie actuelle de référence : scanner corps entier faible dose, IRM ou TEP ; la radiographie standard du squelette est délaissée.",
    IMWG, saisie=vrai_faux("V Lacunes sans condensation | Lésions ostéocondensantes", "V Scanner corps entier faible dose | Radiographies du squelette en référence", "V Crâne criblé | Crâne épargné")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("mye-w2-crab1", "320-05", "seuils", "Critères CRAB", "match", 2,
    "Associer chaque lettre CRAB à son seuil.",
    ["Appariement"],
    ["Myélome", "Plasmocyte"],
    "Acronyme",
    "CRAB = atteintes d’organe du myélome symptomatique : hypercalcémie > 2,75 mmol/L, insuffisance rénale (créatinine > 177 µmol/L ou clairance < 40 mL/min), anémie (Hb < 10 g/dL), lésions osseuses lytiques. Les critères SLiM (plasmocytose ≥ 60 %, ratio de chaînes légères ≥ 100, > 1 lésion focale à l’IRM) définissent un myélome même sans CRAB.",
    IMWG, saisie=appariement(("C", "Calcémie > 2,75 mmol/L"), ("R", "Créatinine > 177 µmol/L"), ("A", "Hémoglobine < 10 g/dL"), ("B", "Lésions osseuses lytiques"))))
C(Carte("mye-w2-mgu1", "320-02", "seuils", "Évolution d’une MGUS", "unique", 2,
    "MGUS : risque annuel d’évolution maligne ?",
    ["Environ 1 %"],
    ["Pic", "Surveillance"],
    "Taux",
    "MGUS : prévalence d’environ 3 % après 50 ans ; évolue vers un myélome ou une autre hémopathie lymphoïde à un rythme d’environ 1 % par an, d’où une surveillance clinique et biologique prolongée.",
    IMWG, saisie=unique("+Environ 1 %", "Environ 10 %", "Environ 25 %", "Environ 0,01 %")))
C(Carte("mye-w2-mgu2", "320-02", "maladies", "Critères de MGUS", "truefalse", 2,
    "Gammapathie de signification indéterminée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pic", "Électrophorèse"],
    "Critères",
    "MGUS : pic monoclonal < 30 g/L, plasmocytose médullaire < 10 %, sans critère CRAB ni événement définissant le myélome. Prévalence ≈ 3 % après 50 ans. Un pic monoclonal est étroit, une augmentation polyclonale est large.",
    IMWG, saisie=vrai_faux("V Prévalence d’environ 3 % après 50 ans | Prévalence d’environ 30 % après 50 ans", "V Absence de critère CRAB | Au moins un critère CRAB", "V Plasmocytose médullaire < 10 % | Plasmocytose médullaire > 60 %")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("mye-x2-wal1", "320-04", "maladies", "Maladie de Waldenström", "truefalse", 2,
    "Maladie de Waldenström : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pic", "Lymphome"],
    "IgM",
    "Waldenström : lymphome lymphoplasmocytaire avec pic IgM ; adénopathies, splénomégalie, hyperviscosité (l’IgM pentamérique augmente la viscosité : céphalées, troubles visuels), neuropathie anti-MAG, cryoglobulinémie. Différent de la MGUS IgM : pic < 30 g/L sans infiltration significative ni symptôme.",
    SFH, saisie=vrai_faux("V Pic IgM | Pic IgA", "V Hyperviscosité possible | Hyperviscosité exclue", "V Neuropathie anti-MAG | Neuropathie anti-Hu")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("mye-z2-cir1", "320-06", "signes", "Myélome : anémie", "unique", 2,
    "Myélome : mécanisme principal de l’anémie ?",
    ["Envahissement médullaire"],
    ["Plasmocyte", "Moelle"],
    "Anémie",
    "Évoquer un myélome devant : douleurs osseuses, fracture pathologique, compression médullaire, VS élevée, hypercalcémie, insuffisance rénale, infections récidivantes, découverte fortuite d’un pic à l’électrophorèse ; anémie normocytaire arégénérative liée à l’envahissement médullaire.",
    IMWG, saisie=unique("+Envahissement médullaire", "Carence martiale", "Hémolyse", "Saignement digestif occulte chronique")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("mye-c3-mgus1", "320-01", "maladies", "Myélome : précurseur", "order", 2,
    "Myélome : ordre de la filiation clonale ?",
    ["Ordre"],
    ["Plasmocyte", "Clone"],
    "Filiation",
    "Le myélome est toujours précédé d’une gammapathie monoclonale de signification indéterminée (MGUS), puis parfois d’un myélome indolent (smoldering), avant le myélome symptomatique : prolifération plasmocytaire clonale médullaire sécrétant le plus souvent une immunoglobuline monoclonale complète et/ou des chaînes légères, responsable d’atteintes d’organes (CRAB).",
    IMWG, saisie=ordre("MGUS", "Myélome indolent", "Myélome symptomatique")))
C(Carte("mye-c3-tamm1", "320-08", "mecanismes", "Néphropathie à cylindres", "unique", 3,
    "Néphropathie à cylindres myélomateux : mécanisme ?",
    ["Précipitation avec la protéine de Tamm-Horsfall"],
    ["Rein", "Chaînes légères"],
    "Mécanisme",
    "Trois types de complications rénales du myélome : tubulopathie à cylindres myélomateux (la plus fréquente : précipitation des chaînes légères avec la protéine de Tamm-Horsfall, favorisée par déshydratation, hypercalcémie, AINS, produits iodés ; bandelette négative, protéinurie faite de chaînes légères ; insuffisance rénale aiguë ; traitement urgent du myélome), amylose AL, maladie des dépôts de chaînes légères (Randall).",
    SFH, saisie=unique("+Précipitation avec la protéine de Tamm-Horsfall", "Dépôts de complexes immuns", "Thrombose des veines rénales", "Glomérulonéphrite extracapillaire à croissants épithéliaux")))
C(Carte("mye-c3-hca1", "320-09", "signes", "Hypercalcémie : signes de gravité", "multiple", 2,
    "Hypercalcémie sévère : signes de gravité ?",
    ["Troubles de conscience", "Troubles du rythme", "Insuffisance rénale"],
    ["Calcium", "Urgence"],
    "Signes",
    "Hypercalcémie sévère du myélome : signes de gravité : troubles de conscience, troubles du rythme (QT court), insuffisance rénale, déshydratation ; la réhydratation est la première mesure (sérum salé), puis bisphosphonates IV (ou dénosumab si insuffisance rénale sévère), corticoïdes ; les diurétiques de l’anse ne s’ajoutent qu’après réhydratation en cas de surcharge ; dialyse si insuffisance rénale anurique.",
    SFH, saisie=multiple("+Troubles de conscience", "+Troubles du rythme", "+Insuffisance rénale", "Hypertension intracrânienne", "Fièvre élevée")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("mye-d3-gam1", "320-07", "biologie", "Gammapathie : examens", "order", 2,
    "Gammapathie monoclonale : examens dans l’ordre ?",
    ["Ordre"],
    ["Immunoglobulines", "Sang"],
    "Ordre",
    "Mise en évidence d’une gammapathie monoclonale : électrophorèse des protéines sériques (pic étroit), immunofixation (typage de la chaîne lourde et légère), dosage des chaînes légères libres sériques kappa et lambda (rapport), puis bilan de retentissement (CRAB) et myélogramme selon le contexte ; protéinurie de Bence Jones (chaînes légères libres urinaires) par immunofixation urinaire.",
    IMWG, saisie=ordre("Électrophorèse des protéines sériques", "Immunofixation", "Chaînes légères libres", "Myélogramme")))
C(Carte("mye-d3-crab1", "320-05", "seuils", "CRAB : seuils", "match", 3,
    "Critère CRAB et seuil : appariez.",
    ["Appariement"],
    ["Myélome", "Critères"],
    "Seuils",
    "Critères CRAB du myélome symptomatique : hypercalcémie (> 2,75 mmol/L ou > 0,25 au-dessus de la normale), insuffisance rénale (clairance < 40 mL/min ou créatinine > 177 µmol/L), anémie (hémoglobine < 10 g/dL ou 2 g/dL sous la normale), lésions osseuses lytiques (≥ 1 au scanner ou TEP) ; biomarqueurs SLiM : plasmocytes ≥ 60 %, rapport de chaînes légères ≥ 100, > 1 lésion focale à l’IRM.",
    IMWG, saisie=appariement(("Calcémie", "> 2,75 mmol/L"), ("Clairance de la créatinine", "< 40 mL/min"), ("Hémoglobine", "< 10 g/dL"), ("Lésions lytiques", "≥ 1 au scanner"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("mye-e3-wal1", "320-04", "maladies", "Waldenström : manifestations", "multiple", 2,
    "Maladie de Waldenström : manifestations possibles ?",
    ["Syndrome d’hyperviscosité", "Neuropathie anti-MAG", "Splénomégalie"],
    ["Sang", "IgM"],
    "Manifestations",
    "Maladie de Waldenström : lymphome lymphoplasmocytaire avec IgM monoclonale ; infiltration médullaire (cytopénies), syndrome tumoral (adénopathies, splénomégalie) ; complications liées à l’IgM : hyperviscosité (céphalées, flou visuel, épistaxis), neuropathie anti-MAG, cryoglobulinémie, maladie des agglutinines froides ; pas de lésions osseuses lytiques (≠ myélome).",
    SFH, saisie=multiple("+Syndrome d’hyperviscosité", "+Neuropathie anti-MAG", "+Splénomégalie", "Lésions osseuses lytiques", "Hypercalcémie constante")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("mye-g3-crab1", "320-06", "complications", "Myélome : critères CRAB", "match", 2,
    "Lettre CRAB du myélome et atteinte : appariez.",
    ["Appariement"],
    ["Myélome", "Organes"],
    "CRAB",
    "Myélome : atteintes d’organe CRAB : hyperCalcémie, insuffisance Rénale (tubulopathie à cylindres myélomateux), Anémie, lésions osseuses (Bone : lyse, fractures) ; circonstances de découverte : douleurs osseuses, VS élevée, pic monoclonal, infections récidivantes, insuffisance rénale ; myélome à chaînes légères : VS normale.",
    IMWG, saisie=appariement(("C", "Hypercalcémie"), ("R", "Insuffisance rénale"), ("A", "Anémie"), ("B", "Lésions osseuses"))))

# --- couverture 2026-12 (vague 40) ---
C(Carte("mye-h3-rein1", "320-08", "complications", "Myélome : atteintes rénales", "match", 3,
    "Associer chaque atteinte rénale du myélome à son mécanisme",
    ["Appariement"],
    ["Rein", "Plasmocyte"],
    "Rein",
    "Myélome : 1) néphropathie à cylindres myélomateux, la plus fréquente (précipitation des chaînes légères avec la protéine de Tamm-Horsfall ; bandelette négative) ; 2) amylose AL (albuminurie, syndrome néphrotique) ; 3) maladie des dépôts de chaînes légères ; prévention : hydratation, éviter AINS et produits iodés ; traitement urgent du myélome.",
    SFH, saisie=appariement(("Tubulopathie à cylindres", "Précipitation avec la protéine de Tamm-Horsfall"), ("Amylose AL", "Syndrome néphrotique avec albumine"), ("Maladie des dépôts de chaînes légères", "Dépôts glomérulaires non amyloïdes"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("mye-i3-def1", "320-01", "maladies", "Myélome : définition", "truefalse", 2,
    "Plasmocytes clonaux, MGUS et forme indolente : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Plasmocyte", "Moelle"],
    "Définition",
    "Le myélome est une hémopathie maligne caractérisée par la prolifération clonale de plasmocytes médullaires, sécrétant le plus souvent une immunoglobuline monoclonale complète et/ou des chaînes légères, responsable d’atteintes d’organes (CRAB) ; il est toujours précédé d’une gammapathie monoclonale de signification indéterminée ; forme asymptomatique : myélome indolent (smoldering).",
    IMWG, saisie=vrai_faux("V Précédé d’une MGUS | Précédé d’une leucémie lymphoïde", "V Prolifération de plasmocytes médullaires | Prolifération de lymphocytes T médullaires", "F Pas de forme asymptomatique | Forme indolente asymptomatique")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("mye-m3-rein1", "320-08", "complications", "Myélome : atteintes rénales", "match", 2,
    "Associer chaque atteinte rénale du myélome à son trait",
    ["Appariement"],
    ["Rein", "Myélome"],
    "Atteintes rénales",
    "Trois atteintes rénales du myélome : tubulopathie myélomateuse (néphropathie à cylindres, la plus fréquente, insuffisance rénale aiguë, bandelette négative car chaînes légères non détectées), amylose AL (syndrome néphrotique avec albumine), maladie des dépôts de chaînes légères (Randall) ; facteurs favorisants : hypercalcémie, déshydratation, AINS, produits de contraste ; prévention : hydratation, éviter AINS ; traitement urgent du myélome.",
    IMWG, saisie=appariement(("Néphropathie à cylindres", "La plus fréquente"), ("Amylose AL", "Syndrome néphrotique"), ("Maladie de Randall", "Dépôts de chaînes légères"), ("Bandelette urinaire", "Négative pour les chaînes légères"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("mye-n3-def1", "320-01", "maladies", "Myélome : définition", "truefalse", 2,
    "Myélome multiple : définition, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Plasmocytes", "Moelle"],
    "Définition",
    "Le myélome est une hémopathie maligne caractérisée par la prolifération clonale de plasmocytes médullaires, sécrétant le plus souvent une immunoglobuline monoclonale complète et/ou des chaînes légères, responsable d’atteintes d’organes (CRAB : hypercalcémie, insuffisance rénale, anémie, lésions osseuses) ; il est précédé d’une gammapathie monoclonale de signification indéterminée (MGUS) ; IgG le plus souvent.",
    IMWG, saisie=vrai_faux("V Prolifération plasmocytaire clonale | Prolifération lymphocytaire T", "V Précédé d’une MGUS | Sans gammapathie préalable", "F IgM la plus fréquente | IgG la plus fréquente")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("mye-ov1-epp", "320-07", "biologie", "Myélome : examen sanguin initial", "unique", 3,
    "Suspicion de myélome : examen sanguin de première intention ?",
    ["Électrophorèse"],
    ["Pic monoclonal", "Immunofixation"],
    "Gammapathie",
    "Myélome : électrophorèse des protéines sériques (pic monoclonal, parfois hypogammaglobulinémie dans les myélomes à chaînes légères) complétée par l’immunofixation et le dosage des chaînes légères libres sériques ; myélogramme (plasmocytes ≥ 10 %) ; bilan CRAB (calcémie, créatininémie, hémogramme, imagerie osseuse par scanner corps entier faible dose ou IRM) ; la scintigraphie osseuse est inutile.",
    IMWG, saisie=unique("+Électrophorèse", "Frottis sanguin", "Dosage de la PTH", "Hémocultures")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-320-01", "320-03", "biologie", "Myélome", "unique", 4,
    "Critères CRAB : que représente la lettre A ?",
    ["Anémie"],
    ["Hémoglobine < 10 g/dL", "Myélome"],
    "Biologie",
    "C calcium, R rein, A anémie, B os.",
    ("IMWG · Rajkumar SV et al. Updated criteria for the diagnosis of multiple myeloma. Lancet Oncol 2014;15:e538-48", "https://doi.org/10.1016/S1470-2045(14)70442-5"), saisie=unique("+Anémie", "Albuminurie", "Adénopathie", "Amylose")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-320-02", "320-08", "signes", "Rein et myélome", "unique", 7,
    "Néphropathie à cylindres : quel contraste entre bandelette et dosage urinaire ?",
    ["Bandelette négative, protéines élevées"],
    ["Chaînes légères", "Albumine faible"],
    "Biologie",
    "La bandelette ne voit que l’albumine.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 320 Myélome multiple", "https://sfh.hematologie.net"), saisie=unique("+Bandelette négative, protéines élevées", "Bandelette positive, protéines nulles", "Tout négatif", "Hématurie isolée")))
C(Carte("v70-320-03", "320-08", "medicaments", "Rein et myélome", "unique", 7,
    "Néphropathie à cylindres : quel traitement réduit vite les chaînes légères ?",
    ["Dexaméthasone"],
    ["Dès le diagnostic", "Avec bortézomib"],
    "Repère",
    "L’hydratation abondante est associée d’emblée.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 320 Myélome multiple", "https://sfh.hematologie.net"), saisie=unique("+Dexaméthasone", "Furosémide", "Allopurinol", "Érythropoïétine")))
C(Carte("v70-320-04", "320-09", "medicaments", "Hypercalcémie du myélome", "unique", 7,
    "Hypercalcémie et créatinine à 400 µmol/L : quel antirésorptif possible ?",
    ["Dénosumab"],
    ["Non éliminé par le rein", "Hypocalcémie possible"],
    "Traitement",
    "Carence en vitamine D à corriger avant.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 320 Myélome multiple", "https://sfh.hematologie.net"), saisie=unique("+Dénosumab", "Zolédronate", "Pamidronate", "Clodronate")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-320-05", "320-03", "complications", "Myélome", "unique", 7,
    "Myélome avec grosse langue et ecchymoses des paupières : quelle complication ?",
    ["Amylose AL"],
    ["Chaînes légères déposées", "Cœur et rein"],
    "Repère",
    "Biopsie de graisse sous-cutanée ou de glande salivaire.",
    ("IMWG · Rajkumar SV et al. Updated criteria for the diagnosis of multiple myeloma. Lancet Oncol 2014;15:e538-48", "https://doi.org/10.1016/S1470-2045(14)70442-5"), saisie=unique("+Amylose AL", "Hypothyroïdie", "Hypercalcémie", "Maladie de Willebrand")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-320-06", "320-07", "biologie", "Gammapathie", "unique", 7,
    "IgM monoclonale et adénopathies : quel diagnostic ?",
    ["Maladie de Waldenström"],
    ["Hyperviscosité", "Infiltration lymphoplasmocytaire"],
    "Biologie",
    "Mutation MYD88.",
    ("IMWG · Rajkumar SV et al. Updated criteria for the diagnosis of multiple myeloma. Lancet Oncol 2014;15:e538-48", "https://doi.org/10.1016/S1470-2045(14)70442-5"), saisie=unique("+Maladie de Waldenström", "Leucémie à plasmocytes", "Amylose", "MGUS IgG")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-320-07", "320-03", "complications", "Myélome", "unique", 7,
    "Myélome : quelle atteinte rénale classique ?",
    ["Tubulopathie à cylindres"],
    ["Chaînes légères", "AINS et iode interdits"],
    "Complication",
    "Protéinurie sans albumine.",
    ("IMWG · Rajkumar SV et al. Updated criteria for the diagnosis of multiple myeloma. Lancet Oncol 2014;15:e538-48", "https://doi.org/10.1016/S1470-2045(14)70442-5"), saisie=unique("+Tubulopathie à cylindres", "Glomérulonéphrite à croissants", "Pyélonéphrite", "Polykystose")))
C(Carte("v70-320-08", "320-10", "imagerie", "Myélome", "unique", 7,
    "Lésion ostéolytique : quelle imagerie voit le mieux l’atteinte médullaire ?",
    ["IRM"],
    ["Rachis et bassin", "Compression à écarter"],
    "Repère",
    "Critère : plus d’une lésion focale.",
    ("IMWG · Rajkumar SV et al. Updated criteria for the diagnosis of multiple myeloma. Lancet Oncol 2014;15:e538-48", "https://doi.org/10.1016/S1470-2045(14)70442-5"), saisie=unique("+IRM", "Densitométrie", "Échographie", "Scintigraphie osseuse")))
C(Carte("v71-320-01", "320-09", "signes", "Calcium et conscience", "unique", 5,
    "Quels signes imposent la réanimation dans une hypercalcémie ?",
    ["Coma et troubles du rythme"],
    ["Au-dessus de 3,5 mmol/L", "Réhydratation"],
    "Signes",
    "Sérum salé, puis bisphosphonate IV ; dialyse en cas d’anurie.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 320 Myélome multiple", "https://sfh.hematologie.net"), saisie=unique("+Coma et troubles du rythme", "Crampes et fourmis", "Prurit et toux", "Fièvre et éruption")))
C(Carte("v71-320-02", "320-08", "biologie", "Une bandelette aveugle", "unique", 4,
    "IRA et os douloureux, bandelette muette, 5 g/L au laboratoire : quelle discordance ?",
    ["Bandelette négative, protéines élevées"],
    ["Chaînes légères", "La bandelette ne voit que l’albumine"],
    "Discordance",
    "La bandelette ne détecte que l’albumine.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 320 Myélome multiple", "https://sfh.hematologie.net"), saisie=unique("+Bandelette négative, protéines élevées", "Bandelette positive, protéines nulles", "Leucocytes positifs, protéines absentes", "Bandelette positive au glucose")))
C(Carte("v71-320-03", "320-08", "medicaments", "Couper la source", "unique", 4,
    "IRA révélant un myélome : quel corticoïde débuter sans attendre l’hématologue ?",
    ["Dexaméthasone"],
    ["Fortes doses sur 4 jours", "Avec bortézomib"],
    "Molécule",
    "Le bortézomib y est vite associé.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 320 Myélome multiple", "https://sfh.hematologie.net"), saisie=unique("+Dexaméthasone", "Hydrocortisone", "Fludrocortisone", "Prednisolone en collyre")))
C(Carte("v71-320-04", "320-10", "mecanismes", "Un os qui ne répond plus", "unique", 3,
    "Myélome avec lyses étendues : pourquoi les phosphatases alcalines restent-elles normales ?",
    ["Activité ostéoblastique inhibée"],
    ["DKK1 en excès", "Pas de condensation"],
    "Raison",
    "Les lacunes n’ont donc pas de liseré dense.",
    ("IMWG · Rajkumar SV et al. Updated criteria for the diagnosis of multiple myeloma. Lancet Oncol 2014;15:e538-48", "https://doi.org/10.1016/S1470-2045(14)70442-5"), saisie=unique("+Activité ostéoblastique inhibée", "Fonction hépatique conservée", "Dosage faussé par l’IgG monoclonale", "Os épargné")))
C(Carte("v71-320-05", "320-05", "seuils", "Un déséquilibre extrême", "unique", 3,
    "Critères SLiM du myélome : quel ratio de chaînes légères libres impose de traiter ?",
    ["≥ 100"],
    ["Même sans symptôme", "Plasmocytes ≥ 60 % autre critère"],
    "Seuil",
    "Ce seuil suffit même sans anémie ni lyse osseuse.",
    ("IMWG · Rajkumar SV et al. Updated criteria for the diagnosis of multiple myeloma. Lancet Oncol 2014;15:e538-48", "https://doi.org/10.1016/S1470-2045(14)70442-5"), saisie=unique("+≥ 100", "≥ 2", "≥ 10", "≥ 1 000")))
C(Carte("v71-320-06", "320-07", "biologie", "Un pic à chercher", "unique", 1,
    "VS à 110 mm, CRP normale : quel examen du sang demander en premier ?",
    ["Électrophorèse"],
    ["Pic étroit en gamma", "Immunofixation ensuite"],
    "Examen",
    "L’immunofixation identifie ensuite l’isotype.",
    ("IMWG · Rajkumar SV et al. Updated criteria for the diagnosis of multiple myeloma. Lancet Oncol 2014;15:e538-48", "https://doi.org/10.1016/S1470-2045(14)70442-5"), saisie=unique("+Électrophorèse", "Sérologie de la toxoplasmose", "Hémocultures", "D-dimères")))
C(Carte("v71-320-07", "320-07", "maladies", "Un sang trop épais", "unique", 2,
    "Hyperviscosité, rate palpable, infiltration lymphoplasmocytaire de la moelle : quelle hémopathie ?",
    ["Maladie de Waldenström"],
    ["Mutation MYD88", "Neuropathie possible"],
    "Hémopathie",
    "La mutation MYD88 est très fréquente.",
    ("IMWG · Rajkumar SV et al. Updated criteria for the diagnosis of multiple myeloma. Lancet Oncol 2014;15:e538-48", "https://doi.org/10.1016/S1470-2045(14)70442-5"), saisie=unique("+Maladie de Waldenström", "Leucémie à tricholeucocytes", "Myélome multiple", "Maladie de Vaquez")))
C(Carte("v71-320-08", "320-06", "maladies", "Un myélome sans grand pic", "unique", 2,
    "Myélome sans pic à l’électrophorèse, protéinurie de Bence-Jones : quelle forme ?",
    ["À chaînes légères"],
    ["Rapport kappa sur lambda anormal", "Atteinte rénale fréquente"],
    "Forme",
    "L’hypogammaglobulinémie est souvent le seul indice à l’électrophorèse.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 320 Myélome multiple", "https://sfh.hematologie.net"), saisie=unique("+À chaînes légères", "À IgG kappa", "À IgA lambda", "Indolent stable")))
C(Carte("v71-320-09", "320-06", "biologie", "L’usine en panne", "unique", 2,
    "VGM à 90 et réticulocytes bas dans un myélome : comment qualifier l’anémie ?",
    ["Normocytaire arégénérative"],
    ["Moelle envahie", "Érythropoïétine parfois basse"],
    "Anémie",
    "Une insuffisance rénale associée l’aggrave.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 320 Myélome multiple", "https://sfh.hematologie.net"), saisie=unique("+Normocytaire arégénérative", "Microcytaire hyposidérémique", "Macrocytaire carentielle", "Hémolytique régénérative")))
C(Carte("v71-320-10", "320-06", "mecanismes", "Plus de place pour les rouges", "unique", 2,
    "Plasmocytes à 40 % au myélogramme : comment expliquent-ils l’anémie ?",
    ["Envahissement médullaire"],
    ["Érythropoïèse étouffée", "Autres cytopénies possibles"],
    "Mécanisme",
    "L’insuffisance rénale et l’inflammation y participent aussi.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 320 Myélome multiple", "https://sfh.hematologie.net"), saisie=unique("+Envahissement médullaire", "Hémolyse mécanique", "Carence martiale", "Saignement occulte")))
C(Carte("v71-320-11", "320-01", "sante-publique", "Une maladie du sujet mûr", "unique", 1,
    "Prolifération plasmocytaire maligne : à quel âge la découvre-t-on le plus souvent ?",
    ["≈ 70 ans"],
    ["Rare avant 40 ans", "Légère prédominance masculine"],
    "Âge",
    "Il représente environ 10 % des hémopathies malignes.",
    ("IMWG · Rajkumar SV et al. Updated criteria for the diagnosis of multiple myeloma. Lancet Oncol 2014;15:e538-48", "https://doi.org/10.1016/S1470-2045(14)70442-5"), saisie=unique("+≈ 70 ans", "≈ 20 ans", "≈ 35 ans", "≈ 50 ans")))
C(Carte("v71-320-12", "320-03", "complications", "Des yeux cernés de sang", "unique", 7,
    "Purpura périorbitaire, syndrome néphrotique, pic lambda : quelle complication du myélome ?",
    ["Une amylose AL"],
    ["Rouge Congo", "Macroglossie"],
    "Complication",
    "L’atteinte cardiaque en fait le pronostic.",
    ("IMWG · Rajkumar SV et al. Updated criteria for the diagnosis of multiple myeloma. Lancet Oncol 2014;15:e538-48", "https://doi.org/10.1016/S1470-2045(14)70442-5"), saisie=unique("+Une amylose AL", "Une leucémie secondaire", "Un syndrome d’hyperviscosité", "Une neuropathie au bortézomib")))
C(Carte("v71-320-13", "320-03", "complications", "Des bouchons dans les tubes", "unique", 7,
    "IRA d’un myélome, protéinurie faite de chaînes légères : quelle lésion ?",
    ["Une tubulopathie à cylindres"],
    ["Déshydratation", "AINS"],
    "Lésion",
    "L’hypercalcémie et l’iode la favorisent.",
    ("IMWG · Rajkumar SV et al. Updated criteria for the diagnosis of multiple myeloma. Lancet Oncol 2014;15:e538-48", "https://doi.org/10.1016/S1470-2045(14)70442-5"), saisie=unique("+Une tubulopathie à cylindres", "Une néphropathie à IgA", "Une nécrose papillaire", "Une glomérulosclérose")))
C(Carte("v71-320-14", "320-02", "seuils", "Dix grammes et rien d’autre", "unique", 6,
    "Pic à 12 g/L sans signe CRAB : quelle plasmocytose garde le diagnostic de MGUS ?",
    ["< 10 %"],
    ["Moins de 30 g/L", "Surveillance annuelle"],
    "Plasmocytose",
    "Au-dessus, on parle de myélome indolent.",
    ("IMWG · Rajkumar SV et al. Updated criteria for the diagnosis of multiple myeloma. Lancet Oncol 2014;15:e538-48", "https://doi.org/10.1016/S1470-2045(14)70442-5"), saisie=unique("+< 10 %", "< 30 %", "< 60 %", "< 1 %")))
C(Carte("v71-320-15", "320-03", "prises-en-charge", "Attendre sans traiter", "unique", 6,
    "Myélome indolent : quelle prise en charge habituelle ?",
    ["Une surveillance"],
    ["Pas de critère CRAB", "Bilan tous les trois mois"],
    "Conduite",
    "Une atteinte d’organe déclenche le traitement.",
    ("IMWG · Rajkumar SV et al. Updated criteria for the diagnosis of multiple myeloma. Lancet Oncol 2014;15:e538-48", "https://doi.org/10.1016/S1470-2045(14)70442-5"), saisie=unique("+Une surveillance", "Une autogreffe", "Une chimiothérapie", "Une radiothérapie")))
C(Carte("v71-320-16", "320-07", "biologie", "Le pic qui n’existe pas", "unique", 6,
    "Néphropathie à cylindres suspectée : quel dosage du sérum demander avec l’électrophorèse ?",
    ["Kappa et lambda libres"],
    ["Rapport très déséquilibré", "Suivi sous traitement"],
    "Dosage",
    "Il détecte des myélomes sans pic à l’électrophorèse.",
    ("IMWG · Rajkumar SV et al. Updated criteria for the diagnosis of multiple myeloma. Lancet Oncol 2014;15:e538-48", "https://doi.org/10.1016/S1470-2045(14)70442-5"), saisie=unique("+Kappa et lambda libres", "IgG et IgM", "Alpha et bêta-globulines", "C3 et C4")))
