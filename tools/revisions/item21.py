"""Item 21 · Mesure de l’état de santé de la population."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CUESP = ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr")
INSEE = ("INSEE · Bilan démographique 2024", "https://www.insee.fr")
CIF = ("OMS · Classification internationale du fonctionnement, du handicap et de la santé (CIF), 2001", "https://www.who.int/standards/classifications/international-classification-of-functioning-disability-and-health")

LOT = Lot(items=[21], theme={21: "prevention"}, icone={21: "study"}, etiquette={21: "État de santé"})
C = LOT.cartes.append

C(Carte("msp-esperance", "21-01", "sante-publique", "Espérance de vie et indicateurs", "truefalse", 1,
    "Espérance de vie et espérance de santé : vrai ou faux ?",
    ["Calculée à partir des taux de mortalité par âge"],
    ["Fictive", "Incapacité"],
    "Indicateurs",
    "L’espérance de vie à la naissance est le nombre moyen d’années que vivrait une génération fictive soumise toute sa vie aux taux de mortalité par âge de l’année considérée (indicateur du moment, indépendant de la structure d’âge). En France (INSEE 2024) : ≈ 80 ans chez l’homme, ≈ 85,6 ans chez la femme. L’espérance de santé (ex. espérance de vie sans incapacité, EVSI) combine mortalité et morbidité. Indicateurs démographiques : natalité, fécondité (≈ 1,6 enfant par femme), mortalité, structure d’âge.",
    INSEE, saisie=vrai_faux("V Elle repose sur une génération fictive | Elle repose sur le suivi d’une génération réelle", "V Elle ne dépend pas de la structure d’âge | Elle dépend de la structure d’âge de la population", "V Les femmes vivent plus longtemps en France | Les hommes vivent plus longtemps que les femmes en France", "F C’est l’âge moyen au décès de l’année | Elle diffère de l’âge moyen au décès de l’année", "F L’EVSI est supérieure à l’espérance de vie | L’EVSI est inférieure à l’espérance de vie")))
C(Carte("msp-indicateurs", "21-02", "sante-publique", "Indicateurs épidémiologiques", "match", 1,
    "Associez chaque indicateur à sa définition.",
    ["Incidence → nouveaux cas sur une période"],
    ["Prévalence", "Mortalité infantile"],
    "Indicateurs",
    "Prévalence : nombre de cas présents à un instant donné rapporté à la population (proportion ; P ≈ I × durée moyenne). Incidence : nouveaux cas pendant une période rapportés à la population à risque (taux). Mortalité : décès rapportés à la population (taux brut, spécifique par âge ou cause). Létalité : décès parmi les malades. Mortalité infantile : décès avant 1 an pour 1 000 naissances vivantes (≈ 4 ‰ en France, en hausse récente). Mortalité prématurée : décès avant 65 ans.",
    CUESP, saisie=appariement(("Prévalence", "Cas présents à un instant donné"), ("Incidence", "Nouveaux cas sur une période"), ("Létalité", "Décès parmi les malades"), ("Mortalité infantile", "Décès avant 1 an pour 1 000 naissances"))))
C(Carte("msp-standardisation", "21-03", "methodologie", "Standardisation", "sort", 3,
    "Standardisation directe ou indirecte ?",
    ["SMR : indirecte"],
    ["Population type", "Attendus"],
    "Standardisation",
    "La standardisation permet de comparer des taux entre populations de structures d’âge différentes. Directe : on applique les taux spécifiques par âge de chaque population étudiée à une population de référence (population type) → taux standardisés comparables. Indirecte : on applique les taux de référence à la population étudiée pour obtenir des décès attendus → SMR (ratio standardisé de mortalité = observés / attendus), utile pour les petits effectifs.",
    CUESP, saisie=tri("Directe", "Indirecte", a=["Population type de référence", "Taux standardisé comparable"], b=["Ratio observés sur attendus", "Utile pour les petits effectifs", "Taux de référence appliqués à la population étudiée"])))
C(Carte("msp-priorites", "21-04", "sante-publique", "Priorités de santé publique", "multi", 2,
    "Problèmes de santé publique prioritaires en France ?",
    ["Cancers, cardiovasculaire, tabac, alcool"],
    ["Mortalité prématurée", "Évitable"],
    "Priorités",
    "Premières causes de décès en France : cancers (1re cause, surtout chez l’homme), maladies cardiovasculaires (1re cause chez la femme et le sujet âgé). Mortalité prématurée élevée en France, en grande partie évitable : tabac (≈ 75 000 décès par an), alcool (≈ 41 000), accidents, suicides. La Stratégie nationale de santé fixe les priorités (prévention, inégalités sociales et territoriales de santé, santé mentale, vieillissement, maladies chroniques).",
    CUESP, saisie=multiple("+Tabagisme", "+Consommation d’alcool", "Inégalités sociales en régression", "+Santé mentale et suicide", "Mortalité par paludisme autochtone", "Mortalité maternelle comme première cause de décès")))
C(Carte("msp-criteres", "21-05", "sante-publique", "Critères de priorisation", "multi", 3,
    "Priorité de santé publique : sur quels critères la choisir ?",
    ["Ampleur, gravité, coût, interventions efficaces"],
    ["Ampleur", "Évitabilité"],
    "Critères",
    "Critères mobilisés : ampleur (prévalence, incidence), gravité (mortalité, années de vie perdues, incapacités, DALY), coût socio-économique, existence d’interventions efficaces et acceptables (évitabilité), inégalités de santé associées, perception sociale et demande de la population. La seule rareté ou le caractère spectaculaire d’une maladie ne suffisent pas.",
    CUESP, saisie=multiple("+Fréquence du problème", "+Gravité et années de vie perdues", "+Existence d’interventions efficaces", "Coût négligeable", "Rareté de la maladie", "Couverture médiatique ponctuelle")))
C(Carte("msp-handicap", "21-06", "sante-publique", "Définitions du handicap", "match", 2,
    "Associez chaque dimension de la CIF à son exemple.",
    ["Déficience → paralysie d’un membre"],
    ["Corps", "Participation"],
    "CIF",
    "La CIF (OMS 2001) décrit le fonctionnement selon trois niveaux : fonctions et structures corporelles (déficience), activités (limitation d’activité), participation (restriction de participation), en interaction avec des facteurs contextuels environnementaux et personnels (modèle biopsychosocial). La loi du 11 février 2005 définit le handicap comme toute limitation d’activité ou restriction de participation à la vie en société subie dans son environnement en raison d’une altération durable ou définitive d’une ou plusieurs fonctions.",
    CIF, saisie=appariement(("Déficience", "Paralysie d’un membre inférieur"), ("Limitation d’activité", "Impossibilité de marcher seul"), ("Restriction de participation", "Perte de l’emploi"), ("Facteur environnemental", "Absence de rampe d’accès"))))
C(Carte("msp-handicap-ancien", "21-06", "sante-publique", "Définitions du handicap", "sort", 3,
    "Ancienne classification ou classification actuelle du handicap ?",
    ["Désavantage : ancienne (Wood 1980)"],
    ["CIH", "CIF"],
    "Ancien ou actuel",
    "Ancienne classification internationale des handicaps (CIH, Wood, OMS 1980), modèle linéaire : déficience → incapacité → désavantage. Classification actuelle (CIF, OMS 2001), modèle interactif : déficience, limitation d’activité, restriction de participation, facteurs environnementaux et personnels. Les termes « incapacité » et « désavantage » relèvent de l’ancien modèle et ne doivent plus être utilisés comme dimensions de la CIF.",
    CIF, saisie=tri("Ancienne (CIH 1980)", "Actuelle (CIF 2001)", a=["Incapacité", "Désavantage", "Modèle linéaire"], b=["Limitation d’activité", "Restriction de participation", "Facteurs environnementaux"])))
C(Carte("msp-evsi", "21-07", "sante-publique", "Espérance de vie sans incapacité", "single", 3,
    "Espérance de vie sans incapacité à la naissance en France ?",
    ["Environ 65 ans"],
    ["DREES", "Écart"],
    "EVSI",
    "L’espérance de vie sans incapacité (EVSI) à la naissance est d’environ 65 à 67 ans en France (DREES, indicateur européen GALI : limitation dans les activités usuelles depuis au moins 6 mois), soit ≈ 15 ans de vie avec incapacité chez l’homme et ≈ 19 ans chez la femme. L’écart entre hommes et femmes est beaucoup plus faible que pour l’espérance de vie. Des écarts sociaux importants existent (≈ 10 ans entre cadres et ouvriers).",
    CUESP, saisie=unique("+Environ 65 ans", "Environ 45 ans", "Environ 80 ans", "Environ 55 ans")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "msp-esperance": "edn-021-01-v58",
    "msp-standardisation": "edn-021-03-v58",
    "msp-evsi": "lot-021-07"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("msp-v-evsi", "021-01", "sante-publique", "Espérance de santé", "single", 6,
    "Nombre moyen d’années vécues sans limitation d’activité ?",
    ["Espérance de vie sans incapacité"],
    ["Santé", "Autonomie", "Indicateur"],
    "Qualité de vie",
    "Espérance de vie : durée moyenne de vie calculée à partir des taux de mortalité par âge d’une année donnée. Espérance de vie sans incapacité (ou en bonne santé) : années vécues sans limitation d’activité. Années potentielles de vie perdues : mortalité prématurée.",
    INSEE, saisie=unique("+Espérance de vie sans incapacité", "Espérance de vie", "Années de vie perdues", "QALY")))
C(Carte("msp-v-prev", "021-02", "methodologie", "Indicateurs épidémiologiques", "single", 6,
    "Nombre de cas présents à un instant donné, rapporté à la population ?",
    ["Prévalence"],
    ["Stock", "Photographie", "Instant"],
    "Cas existants",
    "Prévalence : nombre de cas existants à un moment donné rapporté à la population (« stock »). Incidence : nouveaux cas survenus pendant une période (« flux »). Mortalité : décès dans la population. Létalité : décès parmi les malades.",
    CUESP, saisie=unique("+Prévalence", "Incidence", "Mortalité", "Létalité")))
C(Carte("msp-v-prio", "021-04", "sante-publique", "Priorités de santé publique", "truefalse", 6,
    "Priorités de santé publique en France : vrai ou faux ?",
    ["Cancers, cardiovasculaire, tabac, alcool"],
    ["Cigarette", "Tumeurs", "Évitable"],
    "Mortalité",
    "En France : les cancers sont la première cause de décès, devant les maladies cardiovasculaires. Le tabac est la première cause de mortalité évitable, devant l’alcool. La mortalité prématurée est élevée, surtout chez les hommes, avec de fortes inégalités sociales.",
    CUESP, saisie=vrai_faux("V Le tabac est la première cause de mortalité évitable | L’alcool est la première cause de mortalité évitable",
                            "V Les cancers sont la première cause de décès | Les infections sont la première cause de décès",
                            "F Les hommes ont une mortalité prématurée plus faible | Les hommes ont une mortalité prématurée plus élevée")))
C(Carte("msp-w-ind", "021-01", "methodologie", "Indicateurs de santé", "single", 6,
    "Espérance de vie à la naissance : définition ?",
    ["Durée de vie moyenne théorique"],
    ["Génération fictive", "Taux par âge", "Naissance"],
    "Indicateur",
    "Espérance de vie à la naissance : durée de vie moyenne d’une génération fictive soumise aux taux de mortalité par âge de l’année considérée. Espérance de vie sans incapacité : années vécues sans limitation d’activité.",
    CUESP, saisie=unique("+Durée de vie moyenne théorique", "Âge du plus vieux décédé", "Âge médian au décès de la population", "Nombre de naissances vivantes rapporté à la population")))
C(Carte("msp-w-epi", "021-02", "methodologie", "Indicateurs épidémiologiques", "single", 6,
    "Nouveaux cas pendant une période, rapportés à la population à risque ?",
    ["Incidence"],
    ["Nouveaux cas", "Période", "Taux"],
    "Indicateur dynamique",
    "Incidence : nombre de nouveaux cas pendant une période rapporté à la population à risque. Prévalence : nombre de cas présents à un instant donné rapporté à la population. Prévalence ≈ incidence × durée moyenne de la maladie (état stable).",
    CUESP, saisie=unique("+Incidence", "Prévalence", "Létalité", "Mortalité proportionnelle")))
C(Carte("msp-w-prio", "021-04", "sante-publique", "Priorités de santé publique", "single", 6,
    "Première cause de mortalité évitable en France ?",
    ["Tabac"],
    ["Prévention", "Comportement", "Décès prématurés"],
    "Facteur de risque",
    "Priorités de santé publique : tabac (≈ 75 000 décès/an, première cause de mortalité évitable), alcool (≈ 41 000), alimentation et sédentarité, cancers, maladies cardiovasculaires, santé mentale, inégalités sociales de santé.",
    CUESP, saisie=unique("+Tabac", "Accidents de la route", "Grippe", "Pollution sonore urbaine")))
C(Carte("msp-w-handi", "021-06", "methodologie", "Handicap", "single", 6,
    "Classification internationale du fonctionnement (CIF) : apport ?",
    ["Rôle de l’environnement"],
    ["Interaction", "Participation", "Facteurs contextuels"],
    "Modèle actuel",
    "CIF (OMS 2001) : le handicap résulte de l’interaction entre l’état de santé (fonctions et structures), les activités, la participation et les facteurs contextuels (environnementaux et personnels), à la différence du modèle linéaire de Wood (déficience, incapacité, désavantage).",
    CIF, saisie=unique("+Rôle de l’environnement", "Modèle linéaire", "La déficience comme unique critère", "Classement par diagnostic médical")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("msp-q-ind1", "021-02", "mecanismes", "Prévalence et durée", "single", 5,
    "Relation entre prévalence, incidence et durée moyenne de la maladie ?",
    ["P ≈ I × durée"],
    ["État stable", "Formule", "Chronicité"],
    "Relation",
    "Incidence : nouveaux cas pendant une période rapportés à la population à risque ; prévalence : cas présents à un instant donné rapportés à la population ; en situation stable, prévalence ≈ incidence × durée moyenne de la maladie ; mortalité : décès rapportés à la population ; létalité : décès rapportés aux malades.",
    CUESP, saisie=unique("+P ≈ I × durée", "P ≈ I / durée", "P ≈ I + durée", "P ≈ I − durée")))
C(Carte("msp-q-ind2", "021-02", "mecanismes", "Létalité", "single", 4,
    "Décès par une maladie rapportés au nombre de malades : indicateur ?",
    ["Létalité"],
    ["Gravité", "Malades", "Décès"],
    "Indicateur",
    "La létalité rapporte les décès par une maladie au nombre de malades (gravité de la maladie), la mortalité les rapporte à la population totale.",
    CUESP, saisie=unique("+Létalité", "Mortalité", "Morbidité", "Prévalence")))
C(Carte("msp-q-ind3", "021-02", "mecanismes", "Traitement et prévalence", "single", 6,
    "Traitement prolongeant la survie sans guérir : effet sur la prévalence ?",
    ["Augmentation"],
    ["Durée", "Survie", "Stock"],
    "Raisonnement",
    "Un traitement qui prolonge la survie sans guérir augmente la durée moyenne de la maladie et donc la prévalence, à incidence constante.",
    CUESP, saisie=unique("+Augmentation", "Diminution", "Effet nul", "Annulation")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("msp-d-handi1", "021-06", "sante-publique", "Définition légale du handicap", "single", 4,
    "Loi de 2005 : le handicap est une limitation subie dans quel cadre ?",
    ["Son environnement"],
    ["Participation", "Altération durable"],
    "Interaction",
    "Loi du 11 février 2005 : limitation d’activité ou restriction de participation à la vie en société subie dans son environnement en raison d’une altération durable ou définitive d’une ou plusieurs fonctions. La CIF décrit trois niveaux (fonctions et structures, activités, participation) en interaction avec les facteurs environnementaux et personnels.",
    CIF, saisie=unique("+Son environnement", "Son travail", "Sa famille", "Son logement")))
C(Carte("msp-d-cif1", "021-06", "sante-publique", "Niveaux de la CIF", "multi", 4,
    "Niveaux décrits par la CIF ?",
    ["Fonctions et structures, activités, participation"],
    ["OMS 2001", "Trois niveaux"],
    "Fonctionnement",
    "La CIF (OMS, 2001) décrit le fonctionnement selon trois niveaux : fonctions et structures corporelles, activités, participation, modulés par les facteurs environnementaux et personnels. Les notions de Wood (déficience, incapacité, désavantage) ne sont plus utilisées comme dimensions.",
    CIF, saisie=multiple("+Fonctions et structures corporelles", "+Activités", "+Participation", "Désavantage social", "Incapacité")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("msp-b-ind1", "021-01", "scores", "Espérance de vie", "single", 4,
    "Espérance de vie à la naissance des femmes en France (INSEE 2024) ?",
    ["≈ 85,6 ans"],
    ["INSEE", "Femmes"],
    "Valeur",
    "Indicateurs (INSEE 2024) : espérance de vie à la naissance ≈ 85,6 ans chez la femme, ≈ 80 ans chez l’homme ; espérance de vie sans incapacité (années vécues sans limitation d’activité) ≈ 65 ans ; indicateur conjoncturel de fécondité ≈ 1,6 enfant par femme (indicateur du moment) ; années potentielles de vie perdues (décès avant 65 ou 75 ans) mesurent la mortalité prématurée.",
    INSEE, saisie=unique("+≈ 85,6 ans", "≈ 75,2 ans", "≈ 92,4 ans", "≈ 80,0 ans")))
C(Carte("msp-b-ind2", "021-01", "scores", "Fécondité", "single", 5,
    "France 2024 : indicateur conjoncturel de fécondité ?",
    ["≈ 1,6 enfant par femme"],
    ["INSEE", "Moment"],
    "Valeur",
    "L’indicateur conjoncturel de fécondité est un indicateur du moment ; il est ≈ 1,6 en 2024, sous le seuil de renouvellement (2,1).",
    INSEE, saisie=unique("+≈ 1,6 enfant par femme", "≈ 2,8 enfants par femme", "≈ 1,0 enfant par femme", "≈ 2,1 enfants par femme")))
C(Carte("msp-b-ind3", "021-01", "scores", "Mortalité prématurée", "single", 5,
    "Indicateur pondérant les décès par leur précocité ?",
    ["Années potentielles de vie perdues"],
    ["Prématuré", "Âge limite"],
    "Nom",
    "Les années potentielles de vie perdues somment, pour chaque décès avant un âge limite, les années manquantes.",
    INSEE, saisie=unique("+Années potentielles de vie perdues", "Taux brut de mortalité générale", "Espérance de vie à 60 ans", "Taux de natalité")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("std-m-def1", "021-03", "methodologie", "Standardisation", "single", 5,
    "Standardisation des taux : but ?",
    ["Comparer à structure d’âge égale"],
    ["Directe", "Indirecte"],
    "But",
    "La standardisation permet de comparer des taux (mortalité) entre populations de structures différentes, en éliminant l’effet de l’âge : directe (population de référence, taux comparatifs) ou indirecte (taux de référence, ratio standardisé de mortalité, SMR).",
    INSEE, saisie=unique("+Comparer à structure d’âge égale", "Augmenter la puissance", "Supprimer le biais de sélection", "Calculer un intervalle de confiance")))
C(Carte("std-m-def2", "021-03", "methodologie", "SMR", "single", 5,
    "Standardisation indirecte : indicateur obtenu ?",
    ["SMR"],
    ["Attendu", "Observé"],
    "Indicateur",
    "La standardisation indirecte donne le ratio standardisé de mortalité (SMR) = décès observés / décès attendus ; la directe donne des taux comparatifs.",
    INSEE, saisie=unique("+SMR", "Odds ratio", "Risque relatif", "Taux brut")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("msp-t-prio1", "021-04", "sante-publique", "Mortalité évitable", "match", 4,
    "Décès annuels en France : cause ?",
    ["Appariement"],
    ["Évitable", "Prévention"],
    "Priorités de santé publique",
    "La Stratégie nationale de santé fixe les priorités ; mortalité en grande partie évitable : tabac ≈ 75 000 décès par an, alcool ≈ 41 000, avec de fortes inégalités sociales ; poids des maladies chroniques.",
    CUESP, saisie=appariement(("≈ 75 000", "Tabac"), ("≈ 41 000", "Alcool"), ("≈ 9 000", "Suicide"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("msp-i-evsi1", "021-07", "sante-publique", "Espérance de vie sans incapacité", "truefalse", 4,
    "Espérance de vie sans incapacité : vrai ou faux ?",
    ["Évaluer"],
    ["GALI", "Écart"],
    "EVSI",
    "Indicateur européen GALI : limitation dans les activités usuelles depuis au moins 6 mois. À la naissance ≈ 64-65 ans pour les deux sexes ; l’écart hommes-femmes est beaucoup plus faible que pour l’espérance de vie, soit ≈ 15 ans de vie avec incapacité chez l’homme et ≈ 20 ans chez la femme. Des écarts sociaux importants existent.",
    INSEE, saisie=vrai_faux("V Écart hommes-femmes faible | Écart hommes-femmes de 10 ans", "V Limitation depuis au moins 6 mois | Limitation depuis au moins 1 semaine", "V Écarts sociaux importants | Absence d’écart social")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("msp-q2-ind1", "021-02", "methodologie", "Indicateurs épidémiologiques", "match", 2,
    "Indicateur et définition : appariez.",
    ["Appariement"],
    ["Mesure", "Taux"],
    "Indicateurs",
    "Incidence : nouveaux cas pendant une période rapportés à la population à risque. Prévalence : cas existants à un instant donné. Mortalité : décès rapportés à la population totale. Létalité : décès rapportés aux malades. Mortalité infantile ≈ 4 ‰ en France, en hausse récente.",
    CUESP, saisie=appariement(("Incidence", "Nouveaux cas sur une période"), ("Prévalence", "Cas existants à un instant"), ("Létalité", "Décès parmi les malades"), ("Mortalité", "Décès dans la population"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("msp-s2-hand1", "021-06", "sante-publique", "Définition du handicap", "truefalse", 2,
    "Définition légale du handicap (loi de 2005) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Loi", "Participation"],
    "CIF",
    "Loi du 11 février 2005 : constitue un handicap toute limitation d’activité ou restriction de participation à la vie en société subie dans son environnement en raison d’une altération substantielle, durable ou définitive d’une ou plusieurs fonctions. Selon la CIF, le handicap résulte de l’interaction entre l’état de santé et les facteurs environnementaux et personnels.",
    CIF, saisie=vrai_faux("V Interaction santé et environnement | Lié à la maladie elle-même", "V Altération durable ou définitive | Altération brève et passagère", "V Restriction de participation sociale | Simple diagnostic médical")))

# --- couverture 2026-12 (vague 29) ---

# --- couverture 2026-12 (vague 35) ---
C(Carte("msp-c3-prio1", "021-05", "sante-publique", "Priorité de santé publique", "multiple", 2,
    "Critères pour définir une priorité de santé publique ?",
    ["Coût socio-économique", "Inégalités de santé associées", "Interventions efficaces disponibles"],
    ["Santé publique", "Priorité"],
    "Critères",
    "Critères mobilisés : ampleur (fréquence), gravité (mortalité, incapacités), coût socio-économique, existence d’interventions efficaces, inégalités de santé associées, perception sociale et demande de la population ; le caractère spectaculaire d’une maladie ne suffisent pas.",
    CUESP, saisie=multiple("+Coût socio-économique", "+Inégalités de santé associées", "+Interventions efficaces disponibles", "Médiatisation d’un cas", "Préférence personnelle du ministre")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("msp-e3-smr1", "021-03", "methodologie", "SMR : interprétation", "unique", 2,
    "SMR de 1,3 : interprétation ?",
    ["Surmortalité de 30 % à âge égal"],
    ["Mortalité", "Taux"],
    "Interprétation",
    "Le ratio standardisé de mortalité (SMR) = décès observés / décès attendus si la population étudiée avait les taux de la population de référence (standardisation indirecte) ; SMR = 1,3 : surmortalité de 30 % par rapport à la référence, à structure d’âge égale.",
    INSEE, saisie=unique("+Surmortalité de 30 % à âge égal", "Mortalité de 1,3 décès pour 1 000", "Sous-mortalité de 30 % à âge égal", "Mortalité identique à la référence")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("msp-i3-prio1", "021-05", "sante-publique", "Priorité de santé publique : critères", "multiple", 2,
    "Problème de santé publique prioritaire : critères ?",
    ["Prévalence et incidence", "Coût socio-économique", "Inégalités de santé associées"],
    ["Population", "Priorité"],
    "Critères",
    "Critères pour définir une priorité de santé publique : ampleur (prévalence, incidence, mortalité), gravité, coût socio-économique, inégalités de santé associées, existence de moyens d’action efficaces, perception sociale et demande de la population ; la médiatisation ou le caractère spectaculaire d’une maladie ne suffisent pas.",
    CUESP, saisie=multiple("+Prévalence et incidence", "+Coût socio-économique", "+Inégalités de santé associées", "Caractère spectaculaire de la maladie", "Rareté absolue")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("msp-t3-pre1", "021-01", "sante-publique", "Mortalité prématurée : seuil", "unique", 2,
    "Mortalité prématurée : âge en dessous duquel les décès sont comptés ?",
    ["65 ans"],
    ["Mortalité", "Âge"],
    "Seuil",
    "Indicateurs de santé : espérance de vie à la naissance, espérance de vie sans incapacité (années vécues sans limitation d’activité) ; l’indicateur conjoncturel de fécondité est un indicateur du moment (INSEE 2024) ; les décès avant 65 ans mesurent la mortalité prématurée, en partie évitable.",
    INSEE, saisie=unique("+65 ans", "1 an", "85 ans", "18 ans")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-021-01", "021-04", "sante-publique", "Priorités de santé", "unique", 4,
    "Première cause de mortalité prématurée (avant 65 ans) en France ?",
    ["Tumeurs"],
    ["Moins de 65 ans", "Toutes causes confondues"],
    "Santé publique",
    "Avant 65 ans, les cancers sont la première cause de décès, devant les morts violentes et les maladies cardiovasculaires.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+Tumeurs", "Suicides", "Accidents de la route", "Maladies infectieuses")))
C(Carte("v70-021-02", "021-04", "sante-publique", "Priorités de santé", "unique", 5,
    "Quel document fixe les priorités de santé publique de l’État pour plusieurs années ?",
    ["Stratégie nationale de santé"],
    ["Ministère de la Santé", "Décret pluriannuel"],
    "Repère",
    "La stratégie nationale de santé fixe des priorités pluriannuelles ; les ARS la déclinent dans les projets régionaux de santé.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+Stratégie nationale de santé", "Loi de financement de la Sécurité sociale", "Convention médicale", "Projet d’établissement")))
C(Carte("v70-021-03", "021-06", "sante-publique", "Handicap", "unique", 4,
    "Taux d’incapacité à partir duquel l’AAH est accordée sans condition d’emploi ?",
    ["80 %"],
    ["Évaluation par la CDAPH", "Allocation aux adultes handicapés"],
    "Proportion",
    "L’AAH est attribuée dès 80 % d’incapacité, ou entre 50 et 79 % s’il existe une restriction substantielle et durable d’accès à l’emploi.",
    ("OMS · Classification internationale du fonctionnement, du handicap et de la santé (CIF), 2001", "https://www.who.int/standards/classifications/international-classification-of-functioning-disability-and-health"), saisie=unique("+80 %", "50 %", "33 %", "66 %")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-021-04", "021-01", "sante-publique", "Démographie", "unique", 5,
    "Combien d’enfants par femme pour remplacer les générations ?",
    ["2,1"],
    ["Pays développé", "Mortalité faible"],
    "Nombre",
    "La France est en dessous depuis plusieurs années.",
    ("INSEE · Bilan démographique 2024", "https://www.insee.fr"), saisie=unique("+2,1", "1,2", "1,6", "3,5")))
C(Carte("v70-021-05", "021-01", "sante-publique", "Démographie", "unique", 3,
    "Naissances moins décès sur une année : quel indicateur ?",
    ["Solde naturel"],
    ["Avant tout échange médical", "Pièce présentée à la caméra"],
    "Santé publique",
    "La somme avec le solde migratoire donne la croissance totale.",
    ("INSEE · Bilan démographique 2024", "https://www.insee.fr"), saisie=unique("+Solde naturel", "Solde migratoire", "Taux de fécondité", "Densité")))
C(Carte("v70-021-06", "021-02", "methodologie", "Épidémiologie descriptive", "unique", 6,
    "Comparer la mortalité de régions d’âges différents : quelle méthode ?",
    ["Standardisation"],
    ["Population de référence", "Structure d’âge"],
    "Repère",
    "Directe ou indirecte, elle neutralise l’effet de l’âge.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+Standardisation", "Tirage au sort", "Appariement", "Stratégie du pire")))
C(Carte("v70-021-07", "021-04", "sante-publique", "Priorités de santé publique", "unique", 4,
    "Quelle agence mène les campagnes nationales de prévention ?",
    ["Santé publique France"],
    ["Surveillance épidémiologique", "Mois sans tabac"],
    "Repère",
    "Elle réunit surveillance, prévention et réserve sanitaire.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+Santé publique France", "Haute Autorité de santé", "ANSM", "Agence de la biomédecine")))
C(Carte("v70-021-08", "021-06", "sante-publique", "Handicap", "unique", 6,
    "MDPH : quelle commission décide des droits et prestations ?",
    ["CDAPH"],
    ["Équipe pluridisciplinaire", "Projet de vie"],
    "Cadre légal",
    "Elle attribue AAH, PCH et orientation.",
    ("OMS · Classification internationale du fonctionnement, du handicap et de la santé (CIF), 2001", "https://www.who.int/standards/classifications/international-classification-of-functioning-disability-and-health"), saisie=unique("+CDAPH", "ONIAM", "CRUQ", "CLIN")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-021-09", "021-04", "sante-publique", "Priorités de santé publique", "unique", 7,
    "Quel programme national vise l’alimentation et l’activité physique ?",
    ["PNNS"],
    ["Nutri-Score", "Cinq fruits et légumes"],
    "Nutrition",
    "Le PNSE concerne l’environnement.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+PNNS", "PNSE", "PRS", "PMSI")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-021-10", "021-07", "sante-publique", "Santé de la population", "unique", 7,
    "France : quelle espérance de vie à la naissance des femmes ?",
    ["≈ 85 à 86 ans"],
    ["Hommes : ≈ 80 ans", "Écart qui se réduit"],
    "Santé publique",
    "Insee 2024.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+≈ 85 à 86 ans", "≈ 75 ans", "≈ 95 ans", "≈ 65 ans")))
C(Carte("v71-021-01", "021-04", "sante-publique", "Mortalité prématurée", "unique", 5,
    "Décès avant 65 ans en France : quelles maladies arrivent en tête ?",
    ["Les maladies cancéreuses"],
    ["Mortalité prématurée", "Poumon"],
    "Maladies",
    "Le cancer du poumon y pèse lourd. Accidents et suicides dominent chez les plus jeunes.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+Les maladies cancéreuses", "Les maladies cardiovasculaires", "Les maladies infectieuses", "Les maladies neurologiques")))
C(Carte("v71-021-02", "021-04", "sante-publique", "Politique de santé", "unique", 5,
    "Décret du gouvernement énonçant ses grands axes sanitaires pour plusieurs années : quel document ?",
    ["Stratégie nationale de santé"],
    ["Ministère", "Prévention, inégalités"],
    "Document",
    "Les agences régionales la déclinent dans leurs projets régionaux de santé.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+Stratégie nationale de santé", "Projet régional de santé", "Contrat local de santé", "Rapport de la HAS")))
C(Carte("v71-021-03", "021-04", "sante-publique", "Santé publique France", "unique", 5,
    "Agence née en 2016 de la fusion InVS, INPES et EPRUS : laquelle ?",
    ["Santé publique France"],
    ["Surveillance, prévention, alerte", "Bulletins"],
    "Agence",
    "Elle surveille les épidémies, mène les campagnes et gère la réserve sanitaire.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+Santé publique France", "Haute Autorité de santé", "ANSM", "Anses")))
C(Carte("v71-021-04", "021-04", "sante-publique", "Nutrition", "unique", 3,
    "« Cinq fruits et légumes par jour » : de quel programme vient ce repère ?",
    ["PNNS"],
    ["Manger-bouger", "Depuis 2001"],
    "Programme",
    "Le programme fixe aussi des repères sur le sel, l’alcool et l’activité physique, et soutient le Nutri-Score.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+PNNS", "PMSI", "ONDAM", "PRADO")))
C(Carte("v71-021-05", "021-07", "sante-publique", "Vivre sans handicap", "unique", 5,
    "En France, à quel âge moyen arrive la première incapacité ?",
    ["65 ans environ"],
    ["Espérance de vie en bonne santé", "Hommes, femmes proches"],
    "Âge",
    "Les femmes vivent plus longtemps mais avec davantage d’années de gêne.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+65 ans environ", "45 ans environ", "75 ans environ", "85 ans environ")))
C(Carte("v71-021-06", "021-07", "sante-publique", "Vie des femmes", "unique", 3,
    "Combien d’années vit en moyenne une Française née aujourd’hui ?",
    ["85 à 86 ans"],
    ["Hommes : 80 ans", "Écart qui se réduit"],
    "Durée",
    "Les Françaises sont parmi les premières d’Europe.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+85 à 86 ans", "70 à 72 ans", "78 à 80 ans", "95 à 97 ans")))
C(Carte("v71-021-07", "021-03", "sante-publique", "À population comparable", "unique", 2,
    "Deux régions, l’une plus vieille que l’autre : à quoi sert le taux standardisé de décès ?",
    ["Comparer à structure d’âge égale"],
    ["Méthode directe ou indirecte", "Âge : facteur de confusion"],
    "But",
    "L’âge ne fausse plus la comparaison.",
    ("INSEE · Bilan démographique 2024", "https://www.insee.fr"), saisie=unique("+Comparer à structure d’âge égale", "Compter les décès réels", "Mesurer l’espérance de vie à la naissance", "Prévoir les naissances")))
C(Carte("v71-021-08", "021-03", "sante-publique", "Au-dessus de un", "unique", 3,
    "Ouvriers d’une usine, ratio standardisé de mortalité à 1,3 : qu’annoncer ?",
    ["Surmortalité de 30 %, âge égal"],
    ["Décès observés sur attendus", "Référence : 1"],
    "Lecture",
    "Il compare les décès observés aux décès attendus.",
    ("INSEE · Bilan démographique 2024", "https://www.insee.fr"), saisie=unique("+Surmortalité de 30 %, âge égal", "Mortalité de 13 pour mille", "Mortalité identique à la référence", "Un décès sur trois évitable")))
C(Carte("v71-021-09", "021-06", "seuils", "Quatre-vingts sur cent", "unique", 2,
    "Allocation aux adultes handicapés : quel taux l’ouvre sans regarder l’emploi ?",
    ["80 %"],
    ["Entre 50 et 79 %, conditions ajoutées", "Décision de la CDAPH"],
    "Taux",
    "Entre 50 et 79 %, il faut une restriction d’accès à l’emploi.",
    ("OMS · Classification internationale du fonctionnement, du handicap et de la santé (CIF), 2001", "https://www.who.int/standards/classifications/international-classification-of-functioning-disability-and-health"), saisie=unique("+80 %", "20 %", "50 %", "100 %")))
C(Carte("v71-021-10", "021-06", "sante-publique", "Ceux qui votent à la MDPH", "unique", 2,
    "Dossier de handicap instruit : quelle instance vote l’AAH et la PCH ?",
    ["CDAPH"],
    ["Représentants d’associations", "Recours possible"],
    "Instance",
    "Elle compte des représentants d’associations.",
    ("OMS · Classification internationale du fonctionnement, du handicap et de la santé (CIF), 2001", "https://www.who.int/standards/classifications/international-classification-of-functioning-disability-and-health"), saisie=unique("+CDAPH", "CPAM", "ARS", "CCAS")))
C(Carte("v71-021-11", "021-04", "sante-publique", "Quarante et un mille", "unique", 2,
    "Décès annuels en France : quelle consommation en cause ≈ 41 000 ?",
    ["La consommation d’alcool"],
    ["Deuxième cause évitable", "Cancers"],
    "Consommation",
    "Le tabac est la première cause évitable, le suicide fait environ 9 000 morts.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+La consommation d’alcool", "La consommation de cannabis", "La consommation d’opioïdes", "La consommation de sucre")))
C(Carte("v71-021-12", "021-04", "sante-publique", "Le mal-être, priorité", "unique", 2,
    "Quel domaine de santé publique regroupe dépression et passages à l’acte ?",
    ["Santé mentale et suicide"],
    ["3114", "Jeunes"],
    "Domaine",
    "Le numéro national de prévention est joignable jour et nuit.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+Santé mentale et suicide", "Santé environnementale", "Santé bucco-dentaire", "Santé au travail")))
C(Carte("v71-021-13", "021-07", "sante-publique", "Cadres et ouvriers", "unique", 2,
    "Espérance de vie sans incapacité : que montre la comparaison des métiers ?",
    ["Des écarts sociaux importants"],
    ["Pénibilité", "Accès aux soins"],
    "Constat",
    "L’écart entre hommes et femmes, lui, est faible.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+Des écarts sociaux importants", "Une égalité parfaite", "Un avantage aux ouvriers", "Une baisse chez les cadres")))
C(Carte("v71-021-14", "021-02", "maladies", "Vivre plus longtemps malade", "unique", 6,
    "Trithérapie du VIH, nouveaux cas stables : que devient le nombre de personnes atteintes ?",
    ["Augmentation de la prévalence"],
    ["Survie allongée", "Pas de guérison"],
    "Évolution",
    "La prévalence dépend de l’incidence et de la durée de la maladie.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+Augmentation de la prévalence", "Baisse de l’incidence", "Baisse de la prévalence", "Augmentation de la létalité")))
C(Carte("v71-021-15", "021-02", "methodologie", "La photo de groupe", "unique", 6,
    "Enquête transversale un jour donné : quel indicateur mesure-t-elle ?",
    ["La prévalence"],
    ["Photographie", "Cas anciens et nouveaux"],
    "Indicateur",
    "Elle ne renseigne pas sur la chronologie exposition-maladie.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+La prévalence", "L’incidence", "Le taux d’attaque", "Le risque relatif")))
C(Carte("v71-021-16", "021-02", "methodologie", "Le film des nouveaux", "unique", 6,
    "Cohorte suivie cinq ans, sujets sains au départ : quel indicateur calcule-t-on ?",
    ["L’incidence"],
    ["Suivi dans le temps", "Cas neufs"],
    "Indicateur",
    "Seuls les sujets indemnes à l’entrée comptent au dénominateur.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+L’incidence", "La prévalence", "La létalité", "La sensibilité")))
C(Carte("v71-021-17", "021-02", "methodologie", "À âge égal", "unique", 6,
    "Département côtier peuplé de retraités, mortalité brute élevée : quelle correction ?",
    ["La standardisation sur l’âge"],
    ["Structure de population", "Taux comparatif"],
    "Correction",
    "La standardisation directe ou indirecte neutralise la structure par âge.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+La standardisation sur l’âge", "L’appariement sur le sexe", "Le tirage au sort", "L’analyse en intention de traiter")))
C(Carte("v71-021-18", "021-01", "sante-publique", "Longtemps, mais comment ?", "unique", 6,
    "Quel indicateur combine mortalité et limitations d’activité déclarées ?",
    ["Espérance de vie sans incapacité"],
    ["Enquête européenne", "Vers 65 ans"],
    "Indicateur",
    "Il peut stagner alors que la longévité augmente.",
    ("INSEE · Bilan démographique 2024", "https://www.insee.fr"), saisie=unique("+Espérance de vie sans incapacité", "Taux de mortalité standardisé", "Années potentielles de vie perdues", "Taux de létalité")))
C(Carte("v71-021-19", "021-01", "sante-publique", "Quatre-vingt-cinq ans pour elles", "unique", 6,
    "Espérance de vie de 85 ans chez les Françaises : que représente ce nombre ?",
    ["Durée de vie moyenne théorique"],
    ["Génération fictive", "Taux du moment"],
    "Sens",
    "Personne ne vivra exactement avec les taux d’une seule année.",
    ("INSEE · Bilan démographique 2024", "https://www.insee.fr"), saisie=unique("+Durée de vie moyenne théorique", "Âge médian de la population", "Âge maximal atteint", "Âge moyen des retraitées")))
C(Carte("v71-021-20", "021-06", "sante-publique", "Trois étages d’une classification", "unique", 4,
    "Hémiplégie, déplacements et emploi : à quel niveau de la CIF appartient la première ?",
    ["Fonctions et structures corporelles"],
    ["Déficience", "Avant l’activité"],
    "Niveau",
    "Ne plus marcher relève de l’activité, ne plus travailler de la participation.",
    ("OMS · Classification internationale du fonctionnement, du handicap et de la santé (CIF), 2001", "https://www.who.int/standards/classifications/international-classification-of-functioning-disability-and-health"), saisie=unique("+Fonctions et structures corporelles", "Activités de la vie quotidienne", "Participation sociale", "Facteurs environnementaux")))
C(Carte("v71-021-21", "021-05", "sante-publique", "Pouvoir agir", "unique", 3,
    "Maladie fréquente et grave : que faut-il encore pour en faire une priorité ?",
    ["Existence d’interventions efficaces"],
    ["Coût acceptable", "Faisabilité"],
    "Critère",
    "Fréquence, gravité et possibilité d’agir vont ensemble.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 21", "https://www.cuesp.fr"), saisie=unique("+Existence d’interventions efficaces", "Existence d’un lobby industriel", "Origine génétique connue", "Intérêt de la presse")))
C(Carte("v71-021-22", "021-01", "sante-publique", "Cinq ans d’écart", "unique", 4,
    "Espérance de vie à la naissance en France en 2024 : chez les hommes ?",
    ["≈ 80 ans"],
    ["Écart d’environ 5 à 6 ans avec les femmes", "INSEE"],
    "Valeur",
    "Celle des femmes dépasse 85 ans.",
    ("INSEE · Bilan démographique 2024", "https://www.insee.fr"), saisie=unique("+≈ 80 ans", "≈ 70 ans", "≈ 74 ans", "≈ 88 ans")))
