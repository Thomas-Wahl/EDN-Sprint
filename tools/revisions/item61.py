"""Item 61 · Bases des classifications des troubles mentaux."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

AESP = ("AESP · Référentiel de psychiatrie, item 61 Classifications des troubles mentaux", "https://www.asso-aesp.fr")

LOT = Lot(items=[61], theme={61: "psy"}, icone={61: "mind"}, etiquette={61: "Classifications en psychiatrie"})
C = LOT.cartes.append

C(Carte("clsm-semio", "61-01", "signes", "Signe, symptôme, syndrome", "match", 2,
    "Sémiologie psychiatrique : associez chaque terme à sa définition.",
    ["Syndrome → ensemble cohérent de signes"],
    ["Symptôme", "Signe"],
    "Sémiologie",
    "Symptôme : manifestation subjective rapportée par le patient (tristesse, angoisse). Signe : manifestation observable par le clinicien (ralentissement psychomoteur, incurie). Syndrome : regroupement cohérent de signes et symptômes, fréquemment associés, sans préjuger de la cause (syndrome dépressif, syndrome délirant, syndrome confusionnel). Trouble : entité nosographique définie par des critères (syndrome, durée, retentissement, exclusions).",
    AESP, saisie=appariement(("Symptôme", "Plainte subjective du patient"), ("Signe", "Observation du clinicien"), ("Syndrome", "Ensemble cohérent de manifestations"), ("Trouble", "Entité définie par des critères"))))
C(Carte("clsm-categoriel", "61-02", "methodologie", "Approche catégorielle et dimensionnelle", "sort", 3,
    "Classez chaque caractéristique : approche catégorielle ou dimensionnelle ?",
    ["Catégorielle : présence ou absence"],
    ["Continuum", "Seuil"],
    "Catégories et dimensions",
    "Approche catégorielle (DSM, CIM) : le trouble est présent ou absent selon des critères et un seuil (nombre de symptômes, durée), favorisant la fiabilité inter-juges et la communication, au risque de comorbidités artificielles et de cas « non spécifiés ». Approche dimensionnelle : les manifestations se répartissent sur un continuum de sévérité avec la population générale (échelles de dépression, traits de personnalité), plus fine mais moins pratique pour décider. Le DSM-5 introduit des spécifications dimensionnelles.",
    AESP, saisie=tri("Catégorielle", "Dimensionnelle", a=["Présence ou absence du trouble", "Seuil de critères", "Fiabilité inter-juges"], b=["Continuum avec la normale", "Score de sévérité", "Traits de personnalité"])))
C(Carte("clsm-trouble", "61-03", "methodologie", "Critères d’un trouble mental", "multi", 2,
    "Éléments nécessaires pour parler de trouble mental ?",
    ["Souffrance ou altération du fonctionnement"],
    ["Durée", "Hors norme culturelle"],
    "Retentissement",
    "Trouble mental (DSM-5) : syndrome caractérisé par une perturbation cliniquement significative de la cognition, de la régulation émotionnelle ou du comportement, reflétant un dysfonctionnement des processus psychologiques, biologiques ou développementaux, habituellement associé à une détresse ou à une altération du fonctionnement social, professionnel ou dans d’autres domaines. Ne sont pas des troubles : une réaction attendue et culturellement admise à un événement (deuil), un comportement déviant ou un conflit avec la société sans dysfonctionnement individuel.",
    AESP, saisie=multiple("+Perturbation cliniquement significative", "+Détresse ou altération du fonctionnement", "+Pas une simple réaction culturellement attendue", "Comportement socialement déviant", "Émotion intense passagère")))
C(Carte("clsm-systemes", "61-04", "methodologie", "Systèmes nosographiques", "match", 3,
    "Associez chaque classification à son origine.",
    ["CIM-11 → OMS"],
    ["DSM-5-TR", "CFTMEA"],
    "Classifications",
    "Classifications : CIM (Classification internationale des maladies, OMS ; CIM-10 utilisée pour le codage PMSI en France, CIM-11 entrée en vigueur en 2022), DSM (Manuel diagnostique et statistique, Association américaine de psychiatrie ; DSM-5 en 2013, DSM-5-TR en 2022), athéoriques et à critères ; CFTMEA (classification française des troubles mentaux de l’enfant et de l’adolescent), d’inspiration psychodynamique. Les classifications servent la communication, la recherche, l’épidémiologie et le codage, pas l’explication des causes.",
    AESP, saisie=appariement(("CIM-11", "Organisation mondiale de la santé"), ("DSM-5-TR", "Association américaine de psychiatrie"), ("CFTMEA", "Classification française de l’enfant"))))
C(Carte("clsm-categories", "61-05", "maladies", "Grandes catégories diagnostiques", "sort", 2,
    "Classez chaque trouble : neurodéveloppemental ou débutant surtout à l’âge adulte ?",
    ["Neurodéveloppemental : TDAH"],
    ["Trouble du spectre de l’autisme", "Schizophrénie"],
    "Âge de début",
    "Grandes catégories (DSM-5) : troubles neurodéveloppementaux (début dans l’enfance : trouble du développement intellectuel, troubles du spectre de l’autisme, TDAH, troubles des apprentissages, tics) ; spectre de la schizophrénie et autres troubles psychotiques ; troubles bipolaires ; troubles dépressifs ; troubles anxieux ; TOC ; troubles liés aux traumatismes ; troubles des conduites alimentaires ; troubles liés aux substances et addictifs ; troubles neurocognitifs ; troubles de la personnalité. L’adolescence est l’âge de début de nombreux troubles psychotiques, de l’humeur et alimentaires.",
    AESP, saisie=tri("Neurodéveloppemental", "Début surtout à l’adolescence ou à l’âge adulte", a=["TDAH", "Trouble du spectre de l’autisme", "Trouble du développement intellectuel"], b=["Schizophrénie", "Trouble bipolaire", "Trouble neurocognitif majeur"])))
C(Carte("clsm-dsm", "61-05", "methodologie", "Caractéristiques du DSM", "multi", 3,
    "Caractéristiques du DSM-5 ?",
    ["Athéorique"],
    ["Opérationnel", "Catégoriel"],
    "Manuel international",
    "Le DSM-5 (2013, révisé en DSM-5-TR en 2022) est une classification athéorique (sans présupposé étiologique), descriptive, à critères diagnostiques explicites (nombre de symptômes, durée, retentissement, exclusions), principalement catégorielle avec des spécifications dimensionnelles. Le DSM-5 a abandonné le système multiaxial du DSM-IV. Limites : hétérogénéité au sein d’une catégorie, comorbidités, risque de médicalisation.",
    AESP, saisie=multiple("+Athéorique", "+Critères diagnostiques explicites", "+Publié par l’Association américaine de psychiatrie", "Fondé sur la psychanalyse", "Système multiaxial conservé")))

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 21) ---
C(Carte("clsm-a-def1", "061-03", "maladies", "Trouble mental : critères", "truefalse", 2,
    "Définition d’un trouble mental (DSM-5) : vrai ou faux ?",
    ["Évaluer"],
    ["Détresse", "Fonctionnement"],
    "Critères",
    "Un trouble mental est une perturbation de la cognition, de la régulation émotionnelle ou du comportement reflétant un dysfonctionnement des processus psychologiques, habituellement associé à une détresse ou une altération du fonctionnement. Une réponse culturellement admise à un événement (deuil) ou un conflit avec la société sans dysfonctionnement individuel ne sont pas des troubles mentaux.",
    AESP, saisie=vrai_faux("V Deuil culturellement admis : non pathologique | Deuil culturellement admis : trouble mental", "V Conflit social sans dysfonction : non pathologique | Conflit social sans dysfonction : trouble mental", "V Détresse habituellement associée | Détresse rarement associée")))
C(Carte("clsm-a-def2", "061-03", "maladies", "Trouble mental : dimension", "multiple", 3,
    "Trouble mental : domaines perturbés ?",
    ["Cognition", "Régulation émotionnelle", "Comportement"],
    ["DSM", "Dysfonctionnement"],
    "Définition",
    "Le DSM-5 définit le trouble mental comme une perturbation cliniquement significative de la cognition, de la régulation émotionnelle ou du comportement, reflétant un dysfonctionnement des processus psychologiques, biologiques ou développementaux.",
    AESP, saisie=multiple("+Cognition", "+Régulation émotionnelle", "+Comportement", "Opinions politiques", "Croyances religieuses partagées")))
C(Carte("clsm-a-def3", "061-03", "maladies", "Retentissement", "unique", 3,
    "Trouble mental : conséquence habituellement associée ?",
    ["Détresse ou altération du fonctionnement"],
    ["Social", "Critère"],
    "Définition",
    "Le trouble mental est habituellement associé à une détresse ou à une altération du fonctionnement social, professionnel ou dans d’autres domaines importants.",
    AESP, saisie=unique("+Détresse ou altération du fonctionnement", "Hospitalisation", "Traitement médicamenteux", "Anomalie franche à l’imagerie cérébrale")))
C(Carte("clsm-a-cat1", "061-05", "maladies", "DSM-5", "truefalse", 3,
    "Classification DSM-5 : vrai ou faux ?",
    ["Évaluer"],
    ["Catégories", "Révision"],
    "Classification",
    "Le DSM-5 (2013), révisé en DSM-5-TR en 2022, a abandonné le système multiaxial du DSM-IV ; l’approche est principalement catégorielle avec des spécifications dimensionnelles, malgré l’hétérogénéité au sein d’une catégorie.",
    AESP, saisie=vrai_faux("V Système multiaxial abandonné | Système multiaxial conservé", "V Révision DSM-5-TR en 2022 | Révision DSM-5-TR en 2002", "V Approche surtout catégorielle | Approche purement dimensionnelle")))
C(Carte("clsm-a-cat2", "061-05", "maladies", "Catégories diagnostiques", "multiple", 3,
    "Grandes catégories du DSM-5 ?",
    ["Troubles liés aux traumatismes", "Troubles des conduites alimentaires", "Troubles neurodéveloppementaux"],
    ["Classification", "Chapitres"],
    "Catégories",
    "Grandes catégories : troubles neurodéveloppementaux, spectre de la schizophrénie, troubles bipolaires, dépressifs, anxieux, obsessionnels-compulsifs, liés aux traumatismes et au stress, des conduites alimentaires, de l’usage de substances, de la personnalité, neurocognitifs.",
    AESP, saisie=multiple("+Troubles liés aux traumatismes", "+Troubles des conduites alimentaires", "+Troubles neurodéveloppementaux", "Troubles de l’humeur politique", "Névrose d’argent")))
C(Carte("clsm-a-cat3", "061-05", "maladies", "Limites catégorielles", "unique", 3,
    "Approche catégorielle : limite principale ?",
    ["Hétérogénéité au sein d’une catégorie"],
    ["Dimension", "Spécification"],
    "Classification",
    "Les catégories regroupent des patients hétérogènes ; le DSM-5 ajoute des spécifications dimensionnelles (sévérité, caractéristiques) pour en tenir compte.",
    AESP, saisie=unique("+Hétérogénéité au sein d’une catégorie", "Absence de critères", "Impossibilité de coder", "Diagnostics posés par biologie")))
C(Carte("clsm-a-sym1", "061-01", "signes", "Signe, symptôme, syndrome", "match", 3,
    "Notion et exemple : appariez.",
    ["Appariement"],
    ["Sémiologie", "Clinique"],
    "Sémiologie",
    "Symptôme : vécu rapporté par le patient (tristesse, angoisse). Signe : élément observé par le clinicien (ralentissement psychomoteur). Syndrome : ensemble de signes et symptômes fréquemment associés, décrit sans préjuger de la cause (syndrome dépressif). Le retentissement fonctionnel est évalué.",
    AESP, saisie=appariement(("Symptôme", "Tristesse rapportée"), ("Signe", "Ralentissement observé"), ("Syndrome", "Association sans préjuger de la cause"))))
C(Carte("clsm-a-sym2", "061-01", "signes", "Syndrome en psychiatrie", "unique", 3,
    "Syndrome en psychiatrie : définition ?",
    ["Signes et symptômes fréquemment associés"],
    ["Cause", "Regroupement"],
    "Sémiologie",
    "Un syndrome est un regroupement de signes et symptômes fréquemment associés, décrit sans préjuger de la cause (un syndrome dépressif peut être primaire ou secondaire).",
    AESP, saisie=unique("+Signes et symptômes fréquemment associés", "Maladie de cause connue", "Symptôme isolé", "Diagnostic définitif")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("clsm-c-nos1", "061-04", "methodologie", "Classifications en psychiatrie", "match", 3,
    "Classification et caractéristique : appariez.",
    ["Appariement"],
    ["Nosographie", "Manuel"],
    "Systèmes",
    "CIM-10 : utilisée pour le codage PMSI en France ; CIM-11 : entrée en vigueur en 2022 (OMS) ; DSM-5 : manuel diagnostique et statistique de l’association américaine de psychiatrie ; CFTMEA : classification française de l’enfant, d’inspiration psychodynamique.",
    AESP, saisie=appariement(("CIM-10", "Codage PMSI"), ("CIM-11", "En vigueur depuis 2022"), ("DSM-5", "Association américaine de psychiatrie"), ("CFTMEA", "Inspiration psychodynamique"))))
C(Carte("clsm-c-dim1", "061-02", "methodologie", "Catégoriel ou dimensionnel", "truefalse", 3,
    "Approches catégorielle et dimensionnelle : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Continuum", "Diagnostic"],
    "Approches",
    "Catégorielle : présence ou absence d’un trouble selon un nombre de symptômes, pratique pour décider, au risque de comorbidités artificielles. Dimensionnelle : continuum de sévérité avec la population générale (échelles de dépression), plus fine mais moins pratique pour décider ; le DSM-5 introduit des spécifications dimensionnelles.",
    AESP, saisie=vrai_faux("V Dimensionnelle : continuum de sévérité | Dimensionnelle : tout ou rien", "V Catégorielle : comorbidités artificielles possibles | Catégorielle : comorbidités exclues par construction", "V DSM-5 : spécifications dimensionnelles | DSM-5 : rejet du dimensionnel")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-061-01", "061-04", "sante-publique", "Nosographie", "unique", 7,
    "CIM-11 : quelle organisation la publie ?",
    ["OMS"],
    ["Toutes les maladies", "Codage international"],
    "Santé publique",
    "DSM-5 : APA.",
    ("AESP · Référentiel de psychiatrie, item 61 Classifications des troubles mentaux", "https://www.asso-aesp.fr"), saisie=unique("+OMS", "Association américaine de psychiatrie", "Inserm", "UNICEF")))
