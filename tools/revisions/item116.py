"""Item 116 · Prurit."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEDEF = ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org")

LOT = Lot(items=[116], theme={116: "derm"}, icone={116: "skin"}, etiquette={116: "Prurit"})
C = LOT.cartes.append

C(Carte("prur-definitions", "116-01", "signes", "Définitions du prurit", "match", 1,
    "Vocabulaire du prurit : associez chaque terme à sa définition.",
    ["Prurit aquagénique → déclenché par le contact avec l’eau"],
    ["Lésion", "Eau"],
    "Définitions",
    "Prurit : sensation conduisant au besoin de se gratter. Prurit sine materia : prurit sans lésion cutanée spécifique visible, seules des lésions de grattage pouvant exister (excoriations, prurigo, lichénification). Prurit aquagénique : prurit déclenché par le contact avec l’eau, quelle que soit sa température, sans lésion cutanée visible (évoquer une polyglobulie de Vaquez).",
    CEDEF, saisie=appariement(("Prurit", "Sensation conduisant au besoin de se gratter"), ("Prurit sine materia", "Sans lésion cutanée spécifique"), ("Prurit aquagénique", "Déclenché par le contact avec l’eau"))))
C(Carte("prur-mecanismes", "116-02", "mecanismes", "Mécanismes du prurit", "truefalse", 3,
    "Mécanismes du prurit : vrai ou faux ?",
    ["Histamine en cause surtout dans l’urticaire"],
    ["Fibres C", "Antihistaminiques"],
    "Physiopathologie",
    "Le prurit est transmis par des fibres nerveuses amyéliniques C spécialisées, vers la moelle puis le thalamus et le cortex. Médiateurs : histamine (urticaire, mastocytose), mais la plupart des prurits sont non histaminergiques (protéases, IL-31, neuropeptides, sérotonine, opioïdes, acide lysophosphatidique dans la cholestase) : c’est pourquoi les antihistaminiques sont souvent inefficaces. Le grattage entretient un cercle vicieux prurit-grattage. Des prurits sont d’origine neuropathique ou centrale (opioïdes μ).",
    CEDEF, saisie=vrai_faux("V Les fibres C transmettent le prurit | Le prurit est transmis par les fibres motrices", "V Le grattage entretient le prurit | Le grattage fait disparaître durablement le prurit", "V Les opioïdes peuvent provoquer un prurit | Les opioïdes ne provoquent pas de prurit", "F L’histamine explique tous les prurits | L’histamine n’explique pas tous les prurits", "F Les antihistaminiques sont efficaces dans la plupart des prurits | Les antihistaminiques sont souvent inefficaces hors urticaire")))
C(Carte("prur-diagnostic", "116-03", "signes", "Diagnostic d’un prurit", "multi", 1,
    "Éléments clés de l’interrogatoire et de l’examen d’un prurit ?",
    ["Entourage, médicaments, lésions spécifiques, ganglions"],
    ["Contagion", "Peau"],
    "Diagnostic",
    "Interrogatoire : ancienneté, mode de début, horaire (nocturne : gale), localisation, facteurs déclenchants (eau, effort), prurit dans l’entourage (gale, pédiculose), médicaments récents, terrain (âge, atopie, grossesse), voyages, signes généraux (fièvre, sueurs, amaigrissement : lymphome), retentissement (sommeil). Examen : rechercher des lésions dermatologiques spécifiques, distinguer les lésions de grattage, examiner les plis, les ongles, le cuir chevelu, les ganglions, le foie, la rate, la thyroïde.",
    CEDEF, saisie=multiple("+Prurit dans l’entourage", "+Médicaments récents", "Recherche d’un souffle carotidien", "+Lésions dermatologiques spécifiques", "Groupe sanguin", "Vaccination contre la grippe")))
C(Carte("prur-prurigo", "116-04", "signes", "Lésions de prurigo", "single", 2,
    "Papules et nodules excoriés, croûteux, sur les faces d’extension ?",
    ["Prurigo"],
    ["Grattage", "Nodules"],
    "Photographie",
    "Le prurigo associe des papules ou nodules fermes, souvent excoriés et croûteux au sommet, prédominant sur les zones accessibles au grattage (faces d’extension des membres, haut du dos), laissant des cicatrices pigmentées ou dépigmentées. C’est une lésion secondaire au grattage chronique, quelle que soit la cause du prurit.",
    CEDEF, saisie=unique("+Prurigo", "Lichénification", "Urticaire", "Pemphigoïde bulleuse", "Psoriasis")))
C(Carte("prur-lichenification", "116-05", "signes", "Lichénification", "single", 2,
    "Plaque épaissie, quadrillage cutané accentué, après grattage chronique ?",
    ["Lichénification"],
    ["Épaississement", "Frottement"],
    "Photographie",
    "La lichénification est un épaississement de la peau avec accentuation du quadrillage cutané, souvent hyperpigmentée, en plaque bien limitée, due au frottement et au grattage répétés (nuque, chevilles, organes génitaux) : lichen simplex chronique ou lésions de dermatite atopique ancienne.",
    CEDEF, saisie=unique("+Lichénification", "Prurigo", "Lichen plan", "Xérose", "Excoriation")))
C(Carte("prur-bilan", "116-06", "biologie", "Bilan de première intention d’un prurit sine materia", "multi", 1,
    "Examens de première intention devant un prurit sine materia généralisé ?",
    ["NFS, ferritine, bilan hépatique, créatinine, TSH"],
    ["Hémopathie", "Cholestase"],
    "Bilan",
    "Première intention : hémogramme (polyglobulie, éosinophilie, lymphocytose), ferritine (carence martiale), bilan hépatique (GGT, phosphatases alcalines, bilirubine : cholestase), créatinine, TSH, glycémie, CRP ou VS, électrophorèse des protéines, sérologies VIH, VHB et VHC, radiographie thoracique (adénopathies médiastinales du lymphome de Hodgkin). Orientation ensuite selon les résultats.",
    CEDEF, saisie=multiple("+Hémogramme", "+Ferritine", "+Bilan hépatique avec GGT et phosphatases alcalines", "Dosage de la vitamine D", "Biopsie cutanée sur peau saine", "IRM cérébrale")))
C(Carte("prur-arbre", "116-07", "prises-en-charge", "Arbre décisionnel", "order", 2,
    "Ordonnez la démarche étiologique devant un prurit.",
    ["Lésions spécifiques, localisation, bilan, réévaluation"],
    ["Dermatose", "Sine materia"],
    "Arbre",
    "1) Existe-t-il des lésions dermatologiques spécifiques ? Si oui : dermatose prurigineuse (gale, dermatite atopique, urticaire, pemphigoïde bulleuse, lichen plan…). 2) Sinon, prurit sine materia : localisé ou généralisé ? 3) Généralisé : rechercher une xérose, un médicament, puis bilan systématique des causes générales. 4) Bilan négatif : réévaluation régulière (une pemphigoïde ou un lymphome peut se révéler secondairement) ; le prurit psychogène est un diagnostic d’élimination.",
    CEDEF, saisie=ordre("Rechercher des lésions spécifiques", "Distinguer localisé ou généralisé", "Rechercher xérose et médicaments", "Bilan des causes générales", "Réévaluation régulière")))
C(Carte("prur-dermatoses", "116-08", "maladies", "Prurit diffus avec lésions cutanées", "multi", 1,
    "Trois causes principales de prurit diffus avec lésions cutanées ?",
    ["Gale, dermatite atopique, urticaire"],
    ["Entourage", "Atopie"],
    "Dermatoses",
    "Principales causes de prurit diffus avec lésions spécifiques : gale (prurit nocturne, familial, sillons, nodules génitaux), dermatite atopique et eczémas, urticaire (papules œdémateuses fugaces). Chez le sujet âgé, penser à la pemphigoïde bulleuse (phase prébulleuse parfois). Autres : lichen plan, pédiculose corporelle, dermatite herpétiforme, mastocytose.",
    CEDEF, saisie=multiple("+Gale", "+Dermatite atopique", "+Urticaire", "Polyglobulie de Vaquez", "Cholestase", "Insuffisance rénale chronique")))
C(Carte("prur-sine-materia", "116-09", "etiologies", "Prurit diffus sine materia", "multi", 1,
    "Causes de prurit diffus sine materia ?",
    ["Cholestase, IRC, hémopathies, dysthyroïdie, carence martiale"],
    ["Hémopathie", "Médicaments"],
    "Causes générales",
    "Causes : xérose cutanée (sujet âgé, la plus fréquente), cholestase (cirrhose biliaire primitive, cholangite sclérosante, médicaments, grossesse), insuffisance rénale chronique (dialyse), hémopathies (lymphome de Hodgkin, polyglobulie de Vaquez, lymphomes T cutanés, mastocytose), endocrinopathies (hyper- ou hypothyroïdie), carence martiale, VIH, parasitoses (helminthoses), médicaments (opioïdes, chloroquine, hydroxyéthylamidon), cancers solides (rare), causes psychogènes (diagnostic d’élimination).",
    CEDEF, saisie=multiple("+Cholangite biliaire primitive", "+Insuffisance rénale chronique", "+Lymphome de Hodgkin", "Carence en vitamine D", "Gale", "Urticaire chronique")))
C(Carte("prur-aquagenique", "116-10", "etiologies", "Cause de prurit aquagénique", "single", 2,
    "Cause classique de prurit aquagénique à rechercher ?",
    ["Polyglobulie de Vaquez"],
    ["JAK2", "Hématocrite"],
    "Aquagénique",
    "Un prurit aquagénique doit faire rechercher une polyglobulie de Vaquez (hémogramme, mutation JAK2 V617F), dont il peut précéder le diagnostic de plusieurs années. Autres causes : mastocytose, syndrome myélodysplasique, forme idiopathique.",
    CEDEF, saisie=unique("+Polyglobulie de Vaquez", "Gale", "Cholestase gravidique", "Hypothyroïdie", "Insuffisance rénale")))
C(Carte("prur-scalp", "116-11", "germes", "Prurit du cuir chevelu", "single", 1,
    "Cause de prurit du cuir chevelu à rechercher systématiquement ?",
    ["Pédiculose du cuir chevelu"],
    ["Lentes", "Enfant"],
    "Scalp",
    "Devant un prurit du cuir chevelu, rechercher systématiquement une pédiculose (poux et lentes, surtout derrière les oreilles et sur la nuque, enfants d’âge scolaire et leur entourage), éventuellement compliquée d’impétiginisation et d’adénopathies cervicales. Autres causes : dermite séborrhéique, psoriasis, eczéma de contact (teintures).",
    CEDEF, saisie=unique("+Pédiculose du cuir chevelu", "Teigne tondante", "Pelade", "Alopécie androgénétique", "Lichen plan pilaire")))
C(Carte("prur-localise", "116-12", "etiologies", "Causes de prurit localisé", "match", 3,
    "Associez chaque prurit localisé à une cause.",
    ["Prurit anal de l’enfant → oxyurose"],
    ["Topographie", "Vulve"],
    "Localisé",
    "Prurit anal : oxyurose (enfant), hémorroïdes, dermatite de contact, candidose, psoriasis. Prurit vulvaire : candidose, lichen scléreux, eczéma de contact. Cuir chevelu : pédiculose, dermite séborrhéique. Dos (région interscapulaire) : notalgie paresthésique (neuropathique). Avant-bras exposés : prurit brachioradial (neuropathie cervicale, soleil).",
    CEDEF, saisie=appariement(("Prurit anal de l’enfant", "Oxyurose"), ("Prurit vulvaire de la femme âgée", "Lichen scléreux"), ("Prurit interscapulaire", "Notalgie paresthésique"), ("Prurit de la face externe des avant-bras", "Prurit brachioradial"))))
C(Carte("prur-grossesse", "116-13", "maladies", "Prurit spécifique de la grossesse", "multi", 2,
    "Causes de prurit spécifiques de la grossesse ?",
    ["Cholestase gravidique, pemphigoïde gestationnelle, éruption polymorphe"],
    ["Acides biliaires", "Fœtus"],
    "Grossesse",
    "Trois causes spécifiques : cholestase intrahépatique gravidique (prurit sans lésion, palmoplantaire, nocturne, au 3e trimestre ; acides biliaires élevés ; risque fœtal : prématurité, mort fœtale ; acide ursodésoxycholique), pemphigoïde gestationnelle (bulles débutant en péri-ombilical, auto-immune, risque fœtal), éruption polymorphe de la grossesse (papules urticariennes sur les vergetures abdominales, primipare, 3e trimestre, bénigne). La dermatose atopique de la grossesse est aussi décrite.",
    CEDEF, saisie=multiple("+Cholestase intrahépatique gravidique", "+Pemphigoïde gestationnelle", "+Éruption polymorphe de la grossesse", "Polyglobulie de Vaquez", "Gale", "Lichen plan")))
C(Carte("prur-pec", "116-14", "prises-en-charge", "Principes de prise en charge", "multi", 1,
    "Principes de prise en charge d’un prurit ?",
    ["Traiter la cause, émollients, ongles courts"],
    ["Étiologie", "Urticaire"],
    "Traitement",
    "Traiter la cause chaque fois que possible. Mesures générales : émollients quotidiens (xérose), douches tièdes et courtes, savons surgras, vêtements amples en coton, ongles courts, éviter les irritants. Antihistaminiques H1 surtout efficaces dans l’urticaire. Traitements selon la cause : résines (cholestyramine), rifampicine ou naltrexone dans les cholestases, photothérapie UVB, gabapentinoïdes (prurit neuropathique, urémique). Pas de corticothérapie générale à l’aveugle.",
    CEDEF, saisie=multiple("+Traiter la cause", "+Émollients quotidiens", "Ongles longs", "+Antihistaminiques dans l’urticaire", "Corticothérapie générale", "Bains chauds prolongés")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "prur-definitions": "edn-116-01-v58",
    "prur-pec": "edn-116-14-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("prur-w-pec", "116-14", "prises-en-charge", "Prise en charge du prurit", "single", 6,
    "Prurit sénile sur peau sèche : mesure de première intention ?",
    ["Émollients quotidiens"],
    ["Xérose", "Hydratation", "Toilette douce"],
    "Soins cutanés",
    "Prise en charge : traitement de la cause, émollients, toilette avec syndet, ongles courts, éviter la chaleur et la laine ; antihistaminiques surtout dans l’urticaire. Éviter les antihistaminiques sédatifs chez le sujet âgé.",
    CEDEF, saisie=unique("+Émollients quotidiens", "Corticoïdes oraux", "Antihistaminiques sédatifs", "Douches chaudes et prolongées au savon antiseptique")))
C(Carte("prur-w-diag", "116-03", "biologie", "Diagnostic d’un prurit", "single", 6,
    "Prurit sine materia généralisé : examen biologique de première intention ?",
    ["NFS"],
    ["Hémopathie", "Polyglobulie", "Éosinophiles"],
    "Hémogramme",
    "Prurit sans lésion spécifique : NFS (polyglobulie, éosinophilie, lymphome), ferritine, TSH, créatinine, bilan hépatique (cholestase), glycémie ; ± sérologies VIH, VHC, radiographie thoracique.",
    CEDEF, saisie=unique("+NFS", "PSA", "Troponine", "Dosage des IgE spécifiques alimentaires")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("prur-g-dia1", "116-03", "signes", "Prurit : signe spécifique", "single", 5,
    "Prurit à recrudescence nocturne, sillons interdigitaux, entourage atteint : diagnostic ?",
    ["Gale"],
    ["Contage", "Nocturne"],
    "Diagnostic",
    "Diagnostic d’un prurit : interrogatoire (début, horaire, entourage, médicaments, contacts), recherche de lésions spécifiques (sillons de gale, urticaire, eczéma) distinctes des lésions de grattage ; prurit sine materia : NFS, bilan hépatique, rénal, TSH, ferritine.",
    CEDEF, saisie=unique("+Gale", "Urticaire chronique", "Pemphigoïde", "Psoriasis")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("prur-d-pec1", "116-14", "prises-en-charge", "Prurit : mesures générales", "multi", 4,
    "Prurit : mesures générales d’hygiène conseillées ?",
    ["Douches tièdes, savons surgras, coton"],
    ["Xérose", "Émollients"],
    "Peau sèche",
    "Prurit : traiter la cause ; mesures générales : douches tièdes courtes, savons surgras, émollients, ongles courts, vêtements amples en coton ; antihistaminiques non sédatifs (éviter les sédatifs chez le sujet âgé) ; pas de corticothérapie générale à l’aveugle.",
    CEDEF, saisie=multiple("+Douches tièdes", "+Savons surgras", "+Vêtements amples en coton", "Bains chauds prolongés", "Vêtements en laine contre la peau")))
C(Carte("prur-d-pec2", "116-14", "prises-en-charge", "Prurit du sujet âgé", "single", 5,
    "Prurit du sujet âgé : classe d’antihistaminiques à éviter ?",
    ["Sédatifs"],
    ["Anticholinergique", "Confusion"],
    "Effet central",
    "Chez le sujet âgé, les antihistaminiques H1 de 1re génération (hydroxyzine…) exposent à confusion, chutes, rétention urinaire.",
    CEDEF, saisie=unique("+Sédatifs", "Non sédatifs de 2e génération", "Formes locales en crème", "Anti-H2 gastriques")))
C(Carte("prur-d-pec3", "116-14", "prises-en-charge", "Prurit sans cause", "single", 5,
    "Prurit généralisé sans cause trouvée : attitude à proscrire ?",
    ["Corticothérapie générale à l’aveugle"],
    ["Bilan", "Masquer"],
    "Démarche",
    "Sans diagnostic, une corticothérapie générale masque la cause (lymphome, cholestase, pemphigoïde) et expose à ses effets indésirables.",
    CEDEF, saisie=unique("+Corticothérapie générale à l’aveugle", "Émollients quotidiens", "Bilan biologique orienté", "Réévaluation clinique à distance")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("prur-b-sm1", "116-06", "biologie", "Prurit sine materia", "multi", 4,
    "Prurit sine materia : bilan de première intention ?",
    ["NFS, ferritine, créatinine, bilan hépatique, TSH, glycémie"],
    ["Systémique", "Hémopathie"],
    "Bilan",
    "Prurit sine materia : première intention : NFS, ferritine (carence martiale), créatinine, bilan hépatique (cholestase), TSH, glycémie, électrophorèse des protéines, sérologies VIH/VHC selon contexte, radiographie thoracique (adénopathies médiastinales du lymphome de Hodgkin). Orientation ensuite selon les résultats.",
    CEDEF, saisie=multiple("+Ferritine", "+Bilan hépatique", "+TSH", "IgE spécifiques alimentaires", "Biopsie cutanée de principe")))
C(Carte("prur-b-sm2", "116-06", "imagerie", "Radio et prurit", "single", 5,
    "Prurit sine materia : intérêt de la radiographie thoracique ?",
    ["Adénopathies de Hodgkin"],
    ["Médiastin", "Lymphome"],
    "But",
    "Le prurit peut révéler un lymphome de Hodgkin : radiographie thoracique (adénopathies médiastinales).",
    CEDEF, saisie=unique("+Adénopathies de Hodgkin", "Pneumopathie infectieuse", "Cardiomégalie", "Épanchement pleural")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("prur-n-cau2", "116-08", "etiologies", "Prurit du sujet âgé", "single", 5,
    "Sujet âgé, prurit diffus résistant avant toute bulle : à évoquer ?",
    ["Pemphigoïde bulleuse"],
    ["Prébulleuse", "Immunofluorescence"],
    "Diagnostic",
    "Chez le sujet âgé, un prurit diffus avec lésions urticariennes ou eczématiformes doit faire penser à la pemphigoïde bulleuse en phase prébulleuse (biopsie avec immunofluorescence).",
    CEDEF, saisie=unique("+Pemphigoïde bulleuse", "Psoriasis", "Pityriasis rosé", "Zona")))
C(Carte("prur-n-arb1", "116-07", "etiologies", "Prurit sine materia", "order", 5,
    "Démarche devant un prurit : ordre ?",
    ["Lésions spécifiques ?", "Bilan systémique", "Diagnostic d’élimination"],
    ["Arbre", "Psychogène"],
    "Démarche",
    "1) Existe-t-il des lésions dermatologiques spécifiques ? Si oui, dermatose prurigineuse. 2) Sinon (prurit sine materia), chercher une cause systémique (cholestase, insuffisance rénale, hémopathie, carence martiale, thyroïde, médicaments). 3) Bilan négatif : surveillance, un lymphome peut se révéler secondairement ; le prurit psychogène est un diagnostic d’élimination.",
    CEDEF, saisie=ordre("Chercher une dermatose spécifique", "Bilan d’une cause systémique", "Diagnostic d’élimination et surveillance")))
C(Carte("prur-n-arb2", "116-07", "etiologies", "Prurit psychogène", "single", 4,
    "Prurit psychogène : statut diagnostique ?",
    ["Diagnostic d’élimination"],
    ["Bilan négatif", "Lymphome"],
    "Statut",
    "Le prurit psychogène est un diagnostic d’élimination, après bilan négatif ; un lymphome peut se révéler secondairement.",
    CEDEF, saisie=unique("+Diagnostic d’élimination", "Diagnostic de première intention", "Diagnostic biologique", "Diagnostic histologique")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("prur-m-sm1", "116-09", "etiologies", "Prurit sine materia", "multiple", 5,
    "Prurit diffus sans lésion : causes ?",
    ["Xérose cutanée", "Cholestase", "Insuffisance rénale", "Polyglobulie de Vaquez"],
    ["Hémopathie", "Élimination"],
    "Causes",
    "Prurit sine materia : xérose cutanée (la plus fréquente, sujet âgé), cholestase, insuffisance rénale chronique, hémopathies (Vaquez, Hodgkin), carence martiale, dysthyroïdie, médicaments, cancers solides, VIH ; causes psychogènes = diagnostic d’élimination.",
    CEDEF, saisie=multiple("+Xérose cutanée", "+Cholestase", "+Insuffisance rénale", "+Polyglobulie de Vaquez", "Hypertension artérielle", "Asthme")))
C(Carte("prur-m-sca1", "116-11", "germes", "Prurit du cuir chevelu de l’enfant", "single", 4,
    "Enfant scolarisé, prurit du scalp derrière les oreilles : rechercher ?",
    ["Poux"],
    ["Lentes", "Impétiginisation"],
    "Cause",
    "Prurit du scalp chez l’enfant d’âge scolaire : rechercher systématiquement une pédiculose (lentes, surtout derrière les oreilles), éventuellement compliquée d’impétiginisation et d’adénopathies cervicales. Autres : dermite séborrhéique, eczéma de contact, psoriasis.",
    CEDEF, saisie=unique("+Poux", "Teigne microsporique", "Psoriasis", "Pelade")))
C(Carte("prur-m-def1", "116-01", "signes", "Prurit aquagénique", "single", 5,
    "Prurit au contact de l’eau : évoquer ?",
    ["Polyglobulie de Vaquez"],
    ["Bain", "JAK2"],
    "Cause",
    "Le prurit aquagénique, déclenché par le contact de l’eau quelle que soit sa température, sans lésion, doit faire évoquer une polyglobulie de Vaquez. Prurit sine materia : sans lésion cutanée spécifique, seules des lésions de grattage pouvant exister (excoriations, lichénification).",
    CEDEF, saisie=unique("+Polyglobulie de Vaquez", "Urticaire au froid", "Gale", "Dermatite atopique")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("prur-i-aqu1", "116-10", "etiologies", "Prurit aquagénique", "unique", 4,
    "Prurit après la douche : maladie à rechercher ?",
    ["Polyglobulie de Vaquez"],
    ["JAK2", "Hémogramme"],
    "Aquagénique",
    "Prurit aquagénique : évoque une polyglobulie de Vaquez (mutation JAK2 V617F), dont il peut précéder le diagnostic de plusieurs années ; autres causes : syndrome myélodysplasique, mastocytose, forme idiopathique. Hémogramme.",
    CEDEF, saisie=unique("+Polyglobulie de Vaquez", "Cholestase intrahépatique gravidique", "Hypothyroïdie", "Gale")))
C(Carte("prur-i-aqu2", "116-10", "biologie", "Prurit aquagénique : bilan", "multiple", 5,
    "Prurit aquagénique : bilan ?",
    ["Hémogramme", "Mutation JAK2 V617F", "Tryptase sérique", "Frottis sanguin"],
    ["Mastocytose", "Myéloprolifératif"],
    "Bilan",
    "Prurit aquagénique : hémogramme, recherche de mutation JAK2 V617F (Vaquez), tryptase (mastocytose), frottis (myélodysplasie) ; il peut précéder le diagnostic de plusieurs années, à répéter. Forme idiopathique d’exclusion.",
    CEDEF, saisie=multiple("+Hémogramme", "+Mutation JAK2 V617F", "+Tryptase sérique", "+Frottis sanguin", "Sérologie de Lyme", "IgE spécifiques alimentaires")))
C(Carte("prur-i-aqu3", "116-10", "etiologies", "Prurit aquagénique : causes", "multiple", 5,
    "Prurit aquagénique : causes ?",
    ["Polyglobulie de Vaquez", "Syndrome myélodysplasique", "Mastocytose", "Forme idiopathique"],
    ["Eau", "Contact"],
    "Douche",
    "Causes du prurit aquagénique : polyglobulie de Vaquez (en tête), syndrome myélodysplasique, mastocytose, autres hémopathies, forme idiopathique (diagnostic d’exclusion).",
    CEDEF, saisie=multiple("+Polyglobulie de Vaquez", "+Syndrome myélodysplasique", "+Mastocytose", "+Forme idiopathique", "Dermatite atopique", "Psoriasis")))
C(Carte("prur-i-gro1", "116-13", "maladies", "Prurit de la grossesse", "match", 5,
    "Dermatose de la grossesse et indice : appariez.",
    ["Appariement"],
    ["Grossesse", "Prurit"],
    "Spécifiques",
    "Pemphigoïde gravidique : bulles débutant en péri-ombilical. Éruption polymorphe (PUPPP) : papules urticariennes sur les vergetures abdominales, épargne ombilicale. Cholestase gravidique : prurit sans lésion, acides biliaires élevés. Dermatose atopique de la grossesse aussi décrite.",
    CEDEF, saisie=appariement(("Pemphigoïde gravidique", "Bulles péri-ombilicales"), ("Éruption polymorphe", "Papules sur les vergetures"), ("Cholestase gravidique", "Acides biliaires élevés"))))
C(Carte("prur-i-gro2", "116-13", "complications", "Cholestase gravidique", "unique", 5,
    "Prurit sans lésion au 3e trimestre : risque principal ?",
    ["Risque fœtal"],
    ["Acides biliaires", "Paumes"],
    "Cholestase",
    "Cholestase gravidique : prurit sans lésion primitive, palmo-plantaire, nocturne, au 3e trimestre ; acides biliaires élevés ; risque fœtal (prématurité, mort fœtale in utero) ; acide ursodésoxycholique, accouchement anticipé selon le taux.",
    CEDEF, saisie=unique("+Risque fœtal", "Risque d’hépatite fulminante maternelle", "Risque de pemphigoïde néonatale", "Risque de rétinopathie maternelle")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("prur-l-lic1", "116-05", "signes", "Lichénification", "truefalse", 3,
    "Lichénification : vrai ou faux ?",
    ["Évaluer"],
    ["Prurit", "Peau épaissie"],
    "Lésion",
    "La lichénification est un épaississement cutané en plaque bien limitée, quadrillée, souvent hyperpigmentée, due au frottement et au grattage répétés ; on la voit dans les lésions de dermatite atopique ancienne, la névrodermite (nuque, organes génitaux, chevilles).",
    CEDEF, saisie=vrai_faux("V Due au frottement répété | Due à une infection fongique", "V Souvent hyperpigmentée | Franchement dépigmentée", "V Dermatite atopique ancienne | Dermatite atopique débutante du nourrisson")))
C(Carte("prur-l-prg1", "116-04", "signes", "Prurigo", "multiple", 3,
    "Prurigo : caractéristiques ?",
    ["Nodules fermes excoriés", "Zones accessibles au grattage", "Cicatrices pigmentées"],
    ["Prurit", "Excoriation"],
    "Lésion",
    "Le prurigo est une lésion secondaire au grattage chronique, quelle que soit la cause du prurit : papules ou nodules fermes excoriés, prédominant sur les zones accessibles au grattage (faces d’extension des membres, haut du dos), laissant des cicatrices pigmentées ou achromiques.",
    CEDEF, saisie=multiple("+Nodules fermes excoriés", "+Zones accessibles au grattage", "+Cicatrices pigmentées", "Milieu du dos atteint en priorité", "Vésicules en bouquet")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("prur-a-loc1", "116-12", "etiologies", "Prurit localisé", "match", 3,
    "Localisation du prurit et cause : appariez.",
    ["Appariement"],
    ["Topographie", "Démangeaison"],
    "Étiologies",
    "Cuir chevelu : pédiculose, dermite séborrhéique, psoriasis. Anus : hémorroïdes, oxyurose, eczéma de contact. Dos (zone interscapulaire, notalgie paresthésique) : neuropathie cervicale ou dorsale. Zone de contact (montre, bijou) : eczéma de contact.",
    CEDEF, saisie=appariement(("Cuir chevelu", "Pédiculose"), ("Région anale", "Oxyurose"), ("Dos interscapulaire", "Neuropathie cervicale"), ("Sous un bracelet", "Eczéma de contact"))))
C(Carte("prur-a-loc2", "116-12", "etiologies", "Prurit du cuir chevelu", "multiple", 3,
    "Prurit du cuir chevelu : causes ?",
    ["Pédiculose", "Dermite séborrhéique", "Psoriasis"],
    ["Localisé", "Tête"],
    "Étiologies",
    "Prurit du cuir chevelu : pédiculose (lentes), dermite séborrhéique, psoriasis, eczéma de contact (teintures).",
    CEDEF, saisie=multiple("+Pédiculose", "+Dermite séborrhéique", "+Psoriasis", "Hémorroïdes", "Notalgie paresthésique")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("prur-n2-dia1", "116-03", "signes", "Examen d’un prurit", "multiple", 3,
    "Prurit : éléments de l’examen clinique ?",
    ["Distinguer lésions primaires et de grattage", "Examiner les plis", "Examiner le cuir chevelu"],
    ["Peau", "Démangeaison"],
    "Démarche",
    "Interrogatoire : mode de début, facteurs déclenchants, prurit familial, médicaments. Examen : distinguer les lésions de grattage des lésions élémentaires, examiner les plis (gale), le cuir chevelu (pédiculose), les ongles ; sans lésion spécifique : prurit sine materia, bilan des causes générales.",
    CEDEF, saisie=multiple("+Distinguer lésions primaires et de grattage", "+Examiner les plis", "+Examiner le cuir chevelu", "Biopsie cutanée d’emblée", "Patch-tests en première intention")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("prur-u2-cau1", "116-08", "etiologies", "Prurit diffus avec lésions", "match", 3,
    "Associer chaque dermatose prurigineuse à son argument.",
    ["Appariement"],
    ["Démangeaison", "Lésion"],
    "Orientation",
    "Principales causes de prurit diffus avec lésions spécifiques : gale (prurit nocturne familial, sillons, nodules génitaux), urticaire (papules œdémateuses fugaces), pemphigoïde bulleuse (sujet âgé ; des lésions eczématiformes doivent faire penser à la pemphigoïde en phase prébulleuse), dermatite atopique, lichen plan, psoriasis.",
    CEDEF, saisie=appariement(("Gale", "Nodules génitaux"), ("Urticaire", "Papules fugaces"), ("Pemphigoïde bulleuse", "Sujet âgé, phase eczématiforme"), ("Lichen plan", "Papules violines des poignets"))))
C(Carte("prur-u2-pec1", "116-14", "prises-en-charge", "Prise en charge du prurit", "multiple", 3,
    "Prurit : mesures de prise en charge ?",
    ["Traiter la cause", "Émollients et toilette au syndet", "Éviter les irritants", "Naltrexone dans les cholestases"],
    ["Démangeaison", "Peau sèche"],
    "Principes",
    "Prise en charge : traitement étiologique, émollients, toilette avec syndet, éviter les irritants (laine, savons, eau chaude), ongles courts. Traitements selon la cause : naltrexone ou cholestyramine dans les cholestases, gabapentinoïdes pour un prurit neuropathique. Les antihistaminiques sont surtout efficaces dans l’urticaire ; leur usage systématique est inutile et expose à ses effets indésirables.",
    CEDEF, saisie=multiple("+Traiter la cause", "+Émollients et toilette au syndet", "+Éviter les irritants", "+Naltrexone dans les cholestases", "Antihistaminiques au long cours pour un prurit quelconque", "Bains très chauds prolongés")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("prur-w2-sca1", "116-11", "germes", "Prurit du scalp de l’enfant", "unique", 1,
    "Prurit du cuir chevelu chez l’enfant scolarisé : cause à rechercher ?",
    ["Pédiculose"],
    ["École", "Cuir chevelu"],
    "Recherche",
    "Prurit du scalp chez l’enfant d’âge scolaire : pédiculose à rechercher systématiquement (lentes, poux, surtout derrière les oreilles et sur la nuque), éventuellement compliquée d’impétiginisation et d’adénopathies cervicales. Autres causes : dermite séborrhéique, eczéma de contact, teigne, psoriasis.",
    CEDEF, saisie=unique("+Pédiculose", "Teigne", "Psoriasis", "Eczéma de contact")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("prur-x2-def1", "116-01", "maladies", "Prurit sine materia et aquagénique", "match", 2,
    "Associer chaque prurit à sa définition.",
    ["Appariement"],
    ["Démangeaison", "Peau"],
    "Définitions",
    "Prurit : sensation conduisant au besoin de se gratter. Prurit sine materia : sans lésion dermatologique spécifique, seules des lésions de grattage pouvant exister (excoriations, lichénification). Prurit aquagénique : déclenché par le contact de l’eau quelle que soit sa température (évoque une polyglobulie de Vaquez).",
    CEDEF, saisie=appariement(("Prurit sine materia", "Sans lésion spécifique"), ("Prurit aquagénique", "Déclenché par l’eau"), ("Lichénification", "Grattage chronique"))))
C(Carte("prur-x2-arb1", "116-07", "etiologies", "Démarche diagnostique du prurit", "truefalse", 2,
    "Prurit, démarche diagnostique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Démangeaison", "Bilan"],
    "Arbre",
    "Démarche : 1) dermatose spécifique (gale, pemphigoïde bulleuse au stade prébulleux, lichen plan…) ; 2) sinon prurit sine materia : bilan (NFS, ferritine, bilan hépatique, créatinine, TSH, sérologies, radiographie thoracique) ; 3) causes médicamenteuses ; 4) bilan négatif : surveillance, car un lymphome peut se révéler secondairement.",
    CEDEF, saisie=vrai_faux("V Pemphigoïde possible au stade prébulleux | Pemphigoïde exclue sans bulle", "V Bilan négatif : surveillance | Bilan négatif : diagnostic psychogène définitif", "V Lymphome révélé secondairement possible | Lymphome éliminé par un premier bilan normal")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("prur-y2-pru1", "116-04", "maladies", "Prurigo", "unique", 2,
    "Papules excoriées des faces d’extension, croûteuses au sommet : lésion ?",
    ["Prurigo"],
    ["Grattage", "Démangeaison"],
    "Lésion secondaire",
    "Le prurigo est une lésion secondaire au grattage chronique, quelle que soit la cause du prurit : papules ou nodules excoriés, croûteux au sommet, sur les faces d’extension des membres et le haut du dos.",
    CEDEF, saisie=unique("+Prurigo", "Psoriasis", "Lichen plan", "Pemphigoïde bulleuse")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("prur-a3-bil1", "116-03", "biologie", "Prurit sine materia : bilan", "multiple", 2,
    "Prurit généralisé sine materia : bilan de première intention ?",
    ["Bilan hépatique", "TSH", "Ferritine"],
    ["Grattage", "Démangeaison"],
    "Bilan",
    "Prurit : interrogatoire (mode de début, facteurs déclenchants, médicaments, entourage) et examen distinguant lésions primaires et de grattage. Prurit sine materia : bilan des causes générales : NFS, ferritine, créatinine, bilan hépatique, TSH, glycémie, sérologies VIH-VHC selon contexte, radiographie thoracique.",
    CEDEF, saisie=multiple("+Bilan hépatique", "+TSH", "+Ferritine", "Électroencéphalogramme", "Biopsie médullaire d’emblée")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("prur-c3-pemph1", "116-08", "biologie", "Pemphigoïde : diagnostic", "unique", 2,
    "Pemphigoïde bulleuse suspectée : examen de confirmation ?",
    ["Biopsie avec immunofluorescence directe"],
    ["Bulle", "Sujet âgé"],
    "Confirmation",
    "Principales causes de prurit diffus avec lésions spécifiques : gale (prurit nocturne familial, sillons), dermatite atopique, pemphigoïde bulleuse (sujet âgé, prurit pouvant précéder les bulles ; biopsie avec immunofluorescence directe, sérologie) ; aussi pédiculose corporelle, urticaire, lichen.",
    CEDEF, saisie=unique("+Biopsie avec immunofluorescence directe", "Test de Mantoux", "Dermoscopie des bulles", "Prélèvement mycologique des squames et des ongles")))
C(Carte("prur-c3-pou1", "116-11", "complications", "Pédiculose : complications", "multiple", 2,
    "Pédiculose du cuir chevelu : complications possibles ?",
    ["Impétiginisation", "Adénopathies cervicales", "Lésions de grattage"],
    ["Poux", "Enfant"],
    "Complications",
    "Prurit du scalp chez l’enfant d’âge scolaire : pédiculose (lentes surtout derrière les oreilles), éventuellement compliquée d’impétiginisation et d’adénopathies cervicales ; diagnostics différentiels : dermite séborrhéique, eczéma de contact, psoriasis.",
    CEDEF, saisie=multiple("+Impétiginisation", "+Adénopathies cervicales", "+Lésions de grattage", "Alopécie cicatricielle définitive", "Cécité")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("prur-d3-sm1", "116-09", "etiologies", "Prurit sine materia : causes", "multiple", 2,
    "Prurit diffus sans lésion spécifique : causes ?",
    ["Cholestase", "Insuffisance rénale chronique", "Maladie de Vaquez"],
    ["Prurit", "Étiologie"],
    "Causes",
    "Prurit sine materia : xérose cutanée (la plus fréquente, sujet âgé), cholestase, insuffisance rénale chronique, hémopathies (Hodgkin, Vaquez), dysthyroïdies, carence martiale, cancers solides, médicaments, VIH ; causes psychogènes = diagnostic d’élimination.",
    CEDEF, saisie=multiple("+Cholestase", "+Insuffisance rénale chronique", "+Maladie de Vaquez", "Psoriasis en plaques", "Urticaire")))
C(Carte("prur-d3-bil1", "116-06", "biologie", "Prurit sine materia : bilan", "multiple", 2,
    "Prurit sine materia généralisé : bilan de première intention ?",
    ["Ferritine", "Électrophorèse des protéines", "Radiographie thoracique"],
    ["Prurit", "Bilan"],
    "Bilan",
    "Première intention : NFS, ferritine (carence martiale), créatinine, bilan hépatique, TSH, glycémie, électrophorèse des protéines sériques, sérologies VIH et hépatites selon le contexte, radiographie thoracique (adénopathies médiastinales) ; orientation ensuite selon les résultats.",
    CEDEF, saisie=multiple("+Ferritine", "+Électrophorèse des protéines", "+Radiographie thoracique", "Biopsie cutanée d’emblée", "IRM cérébrale")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("prur-e3-ttt1", "116-14", "prises-en-charge", "Prurit : mesures", "multiple", 1,
    "Prurit : mesures générales ?",
    ["Émollients quotidiens", "Douches tièdes", "Ongles courts"],
    ["Démangeaison", "Peau"],
    "Mesures",
    "Prise en charge du prurit : traiter la cause, émollients quotidiens (xérose), douches tièdes et courtes, savons surgras ou pains sans savon, vêtements en coton, ongles courts, éviter la chaleur ; antihistaminiques non sédatifs (éviter les sédatifs chez le sujet âgé), pas de corticothérapie générale à l’aveugle.",
    CEDEF, saisie=multiple("+Émollients quotidiens", "+Douches tièdes", "+Ongles courts", "Bains chauds prolongés", "Savon alcalin")))
C(Carte("prur-e3-prg1", "116-04", "maladies", "Prurigo : causes", "multiple", 2,
    "Prurigo chronique : causes à rechercher ?",
    ["Dermatite atopique", "Insuffisance rénale chronique", "Cholestase"],
    ["Démangeaison", "Nodules"],
    "Causes",
    "Prurigo : papules et nodules excoriés, croûteux au sommet, des faces d’extension des membres, conséquence d’un grattage chronique ; rechercher une cause de prurit (dermatite atopique, cholestase, insuffisance rénale, hémopathie, carence martiale, VIH), une piqûre d’insecte (prurigo strophulus de l’enfant) ; traitement : dermocorticoïdes forts, photothérapie.",
    CEDEF, saisie=multiple("+Dermatite atopique", "+Insuffisance rénale chronique", "+Cholestase", "Psoriasis en plaques", "Acné")))

# --- couverture 2026-12 (vague 39) ---

# --- couverture 2026-12 (vague 40) ---
C(Carte("prur-h3-pou1", "116-11", "maladies", "Pédiculose du cuir chevelu", "multiple", 2,
    "Pédiculose du cuir chevelu : éléments du diagnostic ?",
    ["Lentes derrière les oreilles", "Impétiginisation possible", "Examiner l’entourage"],
    ["Cheveux", "Enfant"],
    "Pédiculose",
    "Devant un prurit du cuir chevelu de l’enfant d’âge scolaire : rechercher une pédiculose (lentes surtout derrière les oreilles), éventuellement compliquée d’impétiginisation ; traiter l’enfant et examiner son entourage ; diagnostics différentiels : dermite séborrhéique, eczéma de contact, psoriasis.",
    CEDEF, saisie=multiple("+Lentes derrière les oreilles", "+Impétiginisation possible", "+Examiner l’entourage", "Fièvre élevée", "Diarrhée")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("prur-i3-les1", "116-08", "maladies", "Prurit diffus avec lésions", "match", 2,
    "Associer chaque prurit à sa dermatose",
    ["Appariement"],
    ["Peau", "Démangeaisons"],
    "Causes",
    "Prurit diffus avec lésions spécifiques : gale (prurit nocturne familial, sillons), pemphigoïde bulleuse (prurit pouvant précéder les bulles ; lésions eczématiformes ou urticariennes en phase prébulleuse), dermatite atopique, urticaire, pédiculose corporelle, lichen plan, mastocytose, psoriasis.",
    CEDEF, saisie=appariement(("Gale", "Prurit nocturne familial"), ("Pemphigoïde bulleuse", "Prurit précédant les bulles"), ("Pédiculose corporelle", "Lésions de grattage du dos des précaires"), ("Mastocytose", "Signe de Darier"))))

# --- couverture 2026-12 (vague 43) ---
C(Carte("prur-k3-prg1", "116-04", "signes", "Prurigo", "truefalse", 2,
    "Prurigo : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Grattage"],
    "Prurigo",
    "Le prurigo est une lésion secondaire au grattage chronique, quelle que soit la cause du prurit : papules ou nodules excoriés, prédominant sur les zones accessibles au grattage (faces d’extension des membres), laissant des cicatrices pigmentées ; rechercher une cause de prurit ; prurigo strophulus de l’enfant (piqûres d’insectes).",
    CEDEF, saisie=vrai_faux("V Lésion secondaire au grattage | Lésion primitive sans grattage", "V Faces d’extension des membres | Plis et muqueuses", "F Pas de cause de prurit à rechercher | Cause de prurit à rechercher")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("prur-m3-dg1", "116-03", "prises-en-charge", "Prurit : démarche", "truefalse", 2,
    "Démarche diagnostique devant un prurit : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Démangeaison", "Peau"],
    "Prurit",
    "Interrogatoire (mode de début, facteurs déclenchants, prurit familial, médicaments) et examen : rechercher des lésions dermatologiques spécifiques (gale, eczéma, urticaire, pemphigoïde) avant de parler de prurit sine materia ; sinon bilan des causes générales : NFS, ferritine, créatinine, bilan hépatique, TSH, glycémie, électrophorèse, sérologies VIH-VHC selon contexte, radiographie thoracique (lymphome).",
    CEDEF, saisie=vrai_faux("V Lésions spécifiques d’abord | Bilan général avant l’examen cutané", "V Radiographie thoracique pour un lymphome | Scanner cérébral de première intention", "F Prurit sine materia : bilan inutile | Prurit sine materia : bilan des causes générales")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("prur-n3-scal1", "116-11", "etiologies", "Prurit du cuir chevelu", "unique", 2,
    "Écolier qui se gratte la tête : diagnostic à évoquer d’abord ?",
    ["Pédiculose du cuir chevelu"],
    ["Cuir chevelu", "Enfant"],
    "Cause",
    "Devant un prurit du cuir chevelu de l’enfant d’âge scolaire, rechercher systématiquement une pédiculose (lentes à la base des cheveux, éventuellement compliquée d’impétiginisation) ; traiter l’enfant et l’entourage ; diagnostics différentiels : dermite séborrhéique, psoriasis, eczéma de contact (teintures).",
    CEDEF, saisie=unique("+Pédiculose du cuir chevelu", "Pelade", "Teigne tondante microsporique", "Psoriasis du cuir chevelu")))
C(Carte("prur-n3-dif1", "116-08", "etiologies", "Prurit diffus avec lésions spécifiques", "match", 2,
    "Associer chaque aspect de prurit diffus avec lésions à sa cause",
    ["Appariement"],
    ["Prurit", "Dermatose"],
    "Causes",
    "Principales causes de prurit diffus avec lésions spécifiques : gale (sillons, prurit familial nocturne), dermatite atopique (eczéma des plis), urticaire (papules œdémateuses fugaces), pemphigoïde bulleuse du sujet âgé (prurit pouvant précéder les bulles), lichen plan, dermatite herpétiforme, toxidermies, mastocytose.",
    CEDEF, saisie=appariement(("Prurit familial nocturne avec sillons", "Gale"), ("Papules œdémateuses fugaces", "Urticaire"), ("Sujet âgé, prurit puis bulles", "Pemphigoïde bulleuse"), ("Eczéma des plis chez l’enfant", "Dermatite atopique"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("prur-o3-pou1", "116-11", "prises-en-charge", "Pédiculose : traitement", "multiple", 2,
    "Pédiculose du cuir chevelu : mesures de prise en charge ?",
    ["Produit pédiculicide renouvelé à J7-J10", "Peigne fin", "Examen de la famille", "Lavage du linge à 60 °C"],
    ["Poux", "Enfant"],
    "Traitement",
    "Pédiculose : lentes à la base des cheveux, poux vivants ; traitement : produit pédiculicide (diméticone, perméthrine) renouvelé à 7-10 jours, peigne fin à lentes ; traiter l’enfant et les sujets atteints de l’entourage ; laver le linge et la literie à 60 °C ; pas d’éviction scolaire ; examiner toute la famille.",
    CEDEF, saisie=multiple("+Produit pédiculicide renouvelé à J7-J10", "+Peigne fin", "+Examen de la famille", "+Lavage du linge à 60 °C", "Éviction scolaire de 15 jours", "Rasage systématique du crâne")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("prur-u3-his1", "116-02", "mecanismes", "Prurit : histamine", "unique", 2,
    "Prurit cholestatique : efficacité des antihistaminiques ?",
    ["Faible"],
    ["Prurit", "Histamine"],
    "Efficacité",
    "Physiopathologie du prurit : fibres nerveuses amyéliniques C, médiateurs histaminiques (urticaire) et non histaminiques (cholestase, insuffisance rénale, opioïdes, prurit neuropathique) ; cercle prurit-grattage ; les antihistaminiques sont peu efficaces dans les prurits non histaminiques (cholestase : cholestyramine).",
    CEDEF, saisie=unique("+Faible", "Excellente, traitement de référence", "Meilleure que dans l’urticaire", "Constante en 24 heures")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-116-01", "116-03", "etiologies", "Prurit", "unique", 7,
    "Prurit généralisé du dialysé : quel mécanisme ?",
    ["Urémique"],
    ["Hyperphosphatémie", "Difélikéfaline"],
    "Étiologie",
    "Xérose associée, émollients.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Urémique", "Allergique", "Parasitaire", "Psychogène")))
C(Carte("v70-116-02", "116-06", "biologie", "Prurit", "unique", 7,
    "Prurit sans lésion : quel premier résultat évoque une cause hépatique ?",
    ["Phosphatases alcalines élevées"],
    ["Avec gamma-GT", "Cholestase"],
    "Biologie",
    "Bilirubine parfois normale.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Phosphatases alcalines élevées", "Créatinine élevée", "TSH basse", "Lipase basse")))
C(Carte("v70-116-03", "116-09", "etiologies", "Prurit", "unique", 7,
    "Prurit diffus sine materia : quelle dysthyroïdie ?",
    ["Hyperthyroïdie"],
    ["Peau chaude, moite", "TSH effondrée"],
    "Étiologie",
    "Hypothyroïdie par sécheresse aussi.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Hyperthyroïdie", "Thyroïdite indolore guérie", "Goitre simple", "Nodule froid")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-116-04", "116-04", "etiologies", "Prurigo", "unique", 7,
    "Prurigo sans lésion primitive, prurit diffus : quel bilan ?",
    ["Foie, rein, NFS, fer, TSH"],
    ["Cholestase, Hodgkin, urémie", "VIH selon le contexte"],
    "Exploration",
    "Et radio du thorax.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Foie, rein, NFS, fer, TSH", "Radiographies osseuses", "Bilan auto-immun complet", "Tests allergologiques seuls")))
C(Carte("v70-116-05", "116-12", "etiologies", "Prurit", "unique", 7,
    "Prurit localisé au milieu du dos, tache pigmentée, sujet âgé : quelle origine ?",
    ["Neuropathique"],
    ["Notalgie paresthésique", "Racines dorsales"],
    "Étiologie",
    "Capsaïcine locale.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Neuropathique", "Allergique", "Bactérienne", "Médicamenteuse")))
C(Carte("v70-116-06", "116-13", "biologie", "Prurit", "unique", 7,
    "Prurit des paumes au 3e trimestre : à partir de quel taux d’acides biliaires conclure ?",
    ["> 10 µmol/L"],
    ["> 100 : risque fœtal net", "Acide ursodésoxycholique"],
    "Seuil",
    "Extraction vers 36-37 SA si très élevé.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+> 10 µmol/L", "> 1 µmol/L", "> 200 µmol/L", "> 500 µmol/L")))
C(Carte("v71-116-01", "116-02", "mecanismes", "Médiateurs du prurit", "unique", 11,
    "Prurit atopique : quelle interleukine le némolizumab bloque-t-il ?",
    ["IL-31"],
    ["Lymphocyte Th2", "Récepteur des fibres nerveuses"],
    "Médiateur",
    "Cette cytokine agit directement sur les nerfs sensitifs. Les antihistaminiques n’y peuvent rien.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+IL-31", "IL-6", "IL-17", "IL-1")))
C(Carte("v71-116-02", "116-02", "medicaments", "Prurit du foie", "unique", 6,
    "Que valent les antihistaminiques contre le prurit d’une cholestase ?",
    ["Peu d’efficacité"],
    ["Colestyramine d’abord", "Histamine non en cause"],
    "Valeur",
    "On utilise colestyramine, rifampicine puis bézafibrate.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Peu d’efficacité", "Efficacité complète", "Efficacité en une heure", "Efficacité prouvée chez l’enfant")))
C(Carte("v71-116-03", "116-02", "mecanismes", "Cytokine du grattage", "unique", 9,
    "Quelle interleukine déclenche le prurit de la dermatite atopique ?",
    ["IL-31"],
    ["Lymphocytes Th2", "Némolizumab"],
    "Interleukine",
    "Son récepteur est porté par les fibres nerveuses de la peau.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+IL-31", "IL-1", "IL-6", "IL-23")))
C(Carte("v71-116-04", "116-09", "etiologies", "Gratter sans boutons", "unique", 5,
    "Quelle maladie endocrinienne fait gratter sans lésion de peau ?",
    ["Hyperthyroïdie"],
    ["TSH", "Peau chaude"],
    "Maladie",
    "NFS, ferritine, créatinine et bilan hépatique complètent le tri.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Hyperthyroïdie", "Acromégalie", "Maladie d’Addison", "Hyperprolactinémie")))
C(Carte("v71-116-05", "116-02", "medicaments", "Une ordonnance peu utile", "unique", 2,
    "Cholestase et démangeaisons : que valent la cétirizine et ses cousins ?",
    ["Peu d’efficacité"],
    ["Cholestyramine préférée", "Médiateur : pas l’histamine"],
    "Valeur",
    "L’histamine n’est pas le médiateur en cause.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Peu d’efficacité", "Efficacité constante", "Toxicité hépatique majeure", "Efficacité après un mois de traitement")))
C(Carte("v71-116-06", "116-03", "maladies", "Tout le foyer se gratte", "unique", 1,
    "Démangeaisons vespérales, poignets et fesses atteints, conjoint aussi : quel diagnostic ?",
    ["Gale"],
    ["Sarcoptes", "Traiter tout le foyer"],
    "Diagnostic",
    "Le prurit vient d’une réaction immunitaire au parasite.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Gale", "Eczéma de contact", "Urticaire chronique", "Dermatite herpétiforme")))
C(Carte("v71-116-07", "116-03", "mecanismes", "Une peau qui démange sans lésion", "unique", 1,
    "Insuffisance rénale terminale et démangeaisons : de quel type de prurit s’agit-il ?",
    ["Urémique"],
    ["Sécheresse de la peau", "Gabapentine à dose réduite"],
    "Type",
    "La sécheresse cutanée et l’inflammation y contribuent.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Urémique", "Cholestatique", "Neurogène", "Psychogène")))
C(Carte("v71-116-08", "116-14", "medicaments", "Pas pour les aînés", "unique", 1,
    "Hydroxyzine à 85 ans : à quelle famille d’antihistaminiques à éviter appartient-elle ?",
    ["Sédatifs"],
    ["Chutes et confusion", "Effet atropinique"],
    "Famille",
    "Cétirizine et loratadine sont mieux tolérées.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Sédatifs", "Non anticholinergiques", "Topiques", "De deuxième génération")))
C(Carte("v71-116-09", "116-14", "medicaments", "Ne pas masquer", "unique", 1,
    "Démangeaisons diffuses inexpliquées : quelle prescription d’épreuve refuser ?",
    ["Corticothérapie générale à l’aveugle"],
    ["Lymphome masqué", "Bilan d’abord"],
    "Prescription",
    "Elle peut masquer un lymphome ou aggraver une gale.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Corticothérapie générale à l’aveugle", "Émollient quotidien", "Bilan sanguin de base", "Antihistaminique peu sédatif")))
C(Carte("v71-116-10", "116-05", "signes", "Une peau de cuir", "unique", 1,
    "Peau épaisse, grise, aux plis marqués, à force de gratter : quel nom ?",
    ["Lichénification"],
    ["Nuque et chevilles", "Dermatite atopique ancienne"],
    "Lésion",
    "Elle régresse si le grattage cesse.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Lichénification", "Hyperkératose palmaire", "Atrophie", "Sclérose cutanée")))
C(Carte("v71-116-11", "116-06", "imagerie", "Pourquoi une radio du thorax ?", "unique", 2,
    "Démangeaisons sans lésion à 28 ans : que cherche la radio du thorax ?",
    ["Adénopathies de Hodgkin"],
    ["Médiastin", "Sueurs nocturnes"],
    "Cible",
    "Une LDH et une NFS complètent la recherche.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Adénopathies de Hodgkin", "Fracture de côte", "Dilatation des bronches", "Calcification valvulaire")))
C(Carte("v71-116-12", "116-08", "maladies", "Le prurit avant la bulle", "unique", 2,
    "Prurit intense et tenace après 80 ans, plaques ortiées : quelle dermatose attendre ?",
    ["Pemphigoïde bulleuse"],
    ["Éosinophilie", "Bulles tendues plus tard"],
    "Dermatose",
    "Anti-BP180 et immunofluorescence la confirment.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Pemphigoïde bulleuse", "Pemphigus vulgaire", "Porphyrie cutanée", "Dermatite herpétiforme")))
C(Carte("v71-116-13", "116-08", "imagerie", "Une lueur verte sous la bulle", "unique", 2,
    "Bulle tendue du sujet âgé : quel prélèvement montre des dépôts linéaires ?",
    ["Biopsie avec immunofluorescence directe"],
    ["IgG et C3", "Peau péribulleuse"],
    "Examen",
    "Le décollement se fait sous l’épiderme.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Biopsie avec immunofluorescence directe", "Biopsie osseuse", "Écouvillon bactérien", "Cytodiagnostic de Tzanck")))
C(Carte("v71-116-14", "116-11", "germes", "Ça gratte à l’école", "unique", 1,
    "Écolière qui se gratte la nuque et les tempes : que chercher mèche par mèche ?",
    ["Poux"],
    ["Lentes accrochées", "Peigne fin"],
    "Parasite",
    "Toute la famille est examinée.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Poux", "Teigne", "Aoûtats", "Punaises")))
C(Carte("v71-116-15", "116-01", "maladies", "La douche qui démange", "unique", 2,
    "Démangeaisons après chaque douche, visage rouge, rate palpable : quelle maladie ?",
    ["Polyglobulie de Vaquez"],
    ["JAK2", "Hématocrite haut"],
    "Maladie",
    "Une aspirine et des saignées préviennent les thromboses.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Polyglobulie de Vaquez", "Leucémie lymphoïde chronique", "Hémochromatose", "Mastocytose")))
C(Carte("v71-116-16", "116-13", "complications", "Ce n’est pas la mère le plus exposé", "unique", 2,
    "Cholestase gravidique : pour qui le danger est-il le plus grand ?",
    ["Risque fœtal"],
    ["Mort in utero", "Terminaison programmée"],
    "Danger",
    "Il croît avec le taux d’acides biliaires.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Risque fœtal", "Risque maternel hépatique", "Risque de cirrhose", "Risque de diabète")))
C(Carte("v71-116-17", "116-13", "seuils", "Un dosage à jeun", "unique", 2,
    "Suspicion de cholestase gravidique : quelle valeur d’acides biliaires la confirme ?",
    ["> 10 µmol/L"],
    ["Avec des ALAT hautes", "Risque majeur dès 100"],
    "Seuil",
    "Au-dessus de 40, la forme est dite sévère.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+> 10 µmol/L", "> 1 µmol/L", "> 100 µmol/L", "> 200 µmol/L")))
C(Carte("v71-116-18", "116-04", "biologie", "Chercher sous la peau", "unique", 2,
    "Se gratter sans raison visible depuis trois mois : quel bilan sanguin ?",
    ["Foie, rein, NFS, fer, TSH"],
    ["Cholestase, urémie, hémopathie", "Première ligne"],
    "Bilan",
    "Une sérologie VIH et VHC peut compléter.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Foie, rein, NFS, fer, TSH", "Anticoagulants et facteurs", "Hormones sexuelles et GH", "Marqueurs tumoraux seuls")))
C(Carte("v71-116-19", "116-12", "etiologies", "Un nerf pincé dans le dos", "unique", 3,
    "Notalgie paresthésique entre l’omoplate et le rachis : quelle origine ?",
    ["Neuropathique"],
    ["Racines dorsales", "Capsaïcine"],
    "Origine",
    "La tache brune vient du grattage.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Neuropathique", "Allergique", "Parasitaire", "Cholestatique")))
C(Carte("v71-116-20", "116-07", "maladies", "Gratter avant les bulles", "unique", 2,
    "Prurit tenace du sujet âgé, peau presque nue : quelle dermatose bulleuse envisager ?",
    ["Pemphigoïde au stade prébulleux"],
    ["Éosinophilie", "Immunofluorescence directe"],
    "Dermatose",
    "Les bulles peuvent n’apparaître que des semaines plus tard.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Pemphigoïde au stade prébulleux", "Pemphigus vulgaire", "Épidermolyse staphylococcique", "Porphyrie cutanée tardive")))
C(Carte("v71-116-21", "116-07", "etiologies", "Un ganglion en retard", "unique", 3,
    "Prurit inexpliqué, bilan normal : quelle maladie peut se déclarer plus tard ?",
    ["Lymphome révélé secondairement"],
    ["Surveillance clinique", "Ganglions"],
    "Maladie",
    "On réexamine donc régulièrement le patient, aires ganglionnaires comprises.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Lymphome révélé secondairement", "Eczéma atopique", "Mastocytose de l’enfant", "Gale norvégienne")))
C(Carte("v71-116-22", "116-07", "prises-en-charge", "Partout ou à un endroit", "unique", 2,
    "Démarche devant un prurit sans lésion spécifique : quelle distinction faire ensuite ?",
    ["Localisé ou généralisé"],
    ["Xérose", "Médicaments"],
    "Distinction",
    "Une forme diffuse fait rechercher une cause générale ou médicamenteuse.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+Localisé ou généralisé", "Matinal ou vespéral", "Héréditaire ou acquis", "Sec ou suintant")))
C(Carte("v71-116-23", "116-09", "etiologies", "Se gratter sans rien voir", "unique", 2,
    "Prurit diffus sine materia : quelle cause hépatique auto-immune ?",
    ["La cholangite biliaire primitive"],
    ["Anti-mitochondries", "Femme de 50 ans"],
    "Cause",
    "Le prurit peut précéder l’ictère de plusieurs années.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 116 Prurit", "https://www.sfdermato.org"), saisie=unique("+La cholangite biliaire primitive", "La stéatose simple", "L’angiome du foie", "La maladie de Gilbert")))
