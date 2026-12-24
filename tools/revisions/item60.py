"""Item 60 · Facteurs de risque, prévention, dépistage des troubles psychiques de l’enfant à la personne âgée."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNUP = ("Collège national des universitaires de psychiatrie · Référentiel, item 60", "https://www.asso-aesp.fr")
OMS = ("OMS · Santé mentale : renforcer notre action, aide-mémoire (2022)", "https://www.who.int")

LOT = Lot(items=[60], theme={60: "psy"}, icone={60: "mind"}, etiquette={60: "Prévention des troubles psychiques"})
C = LOT.cartes.append

C(Carte("prpsy-sante-mentale", "60-01", "sante-publique", "Définition de la santé mentale", "single", 1,
    "Définition OMS de la santé mentale ?",
    ["Bien-être permettant de faire face aux difficultés"],
    ["Pas seulement l’absence de trouble", "Contribution"],
    "Définition positive",
    "Santé mentale (OMS) : état de bien-être mental qui permet de faire face aux sources de stress de la vie, de réaliser son potentiel, de bien apprendre et bien travailler, et de contribuer à la vie de la communauté. Elle ne se réduit pas à l’absence de trouble mental. Elle comprend trois dimensions : santé mentale positive, détresse psychologique réactionnelle, troubles psychiatriques.",
    OMS, saisie=unique("+Bien-être face aux difficultés", "Absence de diagnostic psychiatrique", "Absence de traitement psychotrope", "Quotient intellectuel normal")))
C(Carte("prpsy-prevalence", "60-02", "sante-publique", "Prévalence des troubles psychiatriques", "slider", 2,
    "Proportion de personnes touchées par un trouble psychique au cours de leur vie (en %) ?",
    ["20 %"],
    ["Fréquent", "Adolescence"],
    "Un sur cinq",
    "Environ une personne sur cinq (20 %) présentera un trouble psychique au cours d’une année ou de sa vie selon les estimations (OMS, études en population générale), et environ la moitié des troubles débutent avant 14 ans, les trois quarts avant 25 ans. Les plus fréquents sont les troubles anxieux, la dépression et les troubles liés à l’usage de substances. Chez l’enfant et l’adolescent, environ 10 à 20 % présentent un trouble.",
    OMS, saisie=curseur("Proportion", 20, 0, 60, 5, "%")))
C(Carte("prpsy-esperance", "60-03", "complications", "Réduction de l’espérance de vie", "truefalse", 2,
    "Vrai ou faux sur l’espérance de vie des patients atteints de troubles psychiatriques sévères ?",
    ["Réduite de 10 à 20 ans"],
    ["Comorbidités", "Tabac"],
    "Surmortalité somatique",
    "L’espérance de vie des personnes atteintes de troubles psychiatriques sévères (schizophrénie, trouble bipolaire, dépression sévère) est réduite de 10 à 20 ans. La surmortalité est surtout due aux maladies somatiques (cardiovasculaires, respiratoires, cancers), favorisées par les comorbidités addictives (tabac surtout, alcool), le syndrome métabolique (antipsychotiques, sédentarité), le moindre accès aux soins somatiques et le retard diagnostique, puis au suicide.",
    CNUP, saisie=vrai_faux("V Les causes somatiques dominent la surmortalité | Le suicide domine la surmortalité", "V Le tabagisme contribue fortement à la surmortalité | Le tabagisme contribue peu à la surmortalité", "F La surmortalité est due au suicide avant tout", "F L’espérance de vie est identique à la population générale | L’espérance de vie est réduite de 10 à 20 ans")))
C(Carte("prpsy-handicap", "60-04", "sante-publique", "Handicap et suicide", "truefalse", 3,
    "Vrai ou faux sur l’impact des troubles psychiatriques ?",
    ["Première cause d’années vécues avec incapacité"],
    ["Suicide", "Jeune"],
    "Fardeau",
    "Les troubles psychiatriques sont parmi les premières causes d’années vécues avec une incapacité dans le monde (dépression en tête) et le premier poste de dépenses de l’assurance maladie par pathologie en France. Ils exposent à une surmortalité, notamment par suicide : environ 9 000 suicides par an en France, la majorité chez des personnes présentant un trouble psychiatrique ; le suicide est la première cause de mortalité chez les 25-34 ans et la deuxième chez les 15-24 ans.",
    CNUP, saisie=vrai_faux("V Le suicide est une cause majeure de décès chez le jeune | Le suicide est une cause rare de décès chez le jeune", "V La dépression est une cause majeure d’incapacité | La dépression est une cause mineure d’incapacité", "F Les troubles psychiatriques coûtent peu à l’assurance maladie | Les troubles psychiatriques sont un poste majeur de dépenses", "F La plupart des suicidés n’ont pas de trouble psychique | La plupart des suicidés ont un trouble psychique")))
C(Carte("prpsy-gxe", "60-05", "mecanismes", "Interactions gène-environnement", "single", 3,
    "Modèle expliquant l’émergence de la plupart des troubles psychiatriques ?",
    ["Vulnérabilité-stress (gène × environnement)"],
    ["Épigénétique", "Héritabilité"],
    "Interaction",
    "La plupart des troubles psychiatriques sont multifactoriels : une vulnérabilité génétique (héritabilité élevée de la schizophrénie et du trouble bipolaire, polygénique) interagit avec des facteurs environnementaux (complications obstétricales, traumatismes de l’enfance, cannabis, urbanité, migration, stress), via des mécanismes épigénétiques. Modèle vulnérabilité-stress : le trouble survient quand les facteurs de stress dépassent les capacités d’adaptation d’un sujet vulnérable.",
    CNUP, saisie=unique("+Vulnérabilité-stress", "Monogénique mendélien", "Purement environnemental", "Infectieux")))
C(Carte("prpsy-definitions", "60-06", "methodologie", "Facteur de risque, vulnérabilité, stress", "match", 2,
    "Associez chaque notion à sa définition.",
    ["Facteur de stress → événement déclenchant"],
    ["Vulnérabilité", "Facteur de risque"],
    "Définitions",
    "Facteur de risque : caractéristique associée statistiquement à une probabilité accrue de survenue d’un trouble (pas forcément causale). Vulnérabilité : prédisposition individuelle (génétique, développementale, psychologique) à développer un trouble en présence de facteurs de stress. Facteur de stress : événement ou situation exigeant une adaptation, qui peut précipiter le trouble (deuil, séparation, perte d’emploi, traumatisme). Facteur de protection : réduit la probabilité de survenue (soutien social, résilience).",
    CNUP, saisie=appariement(("Facteur de risque", "Association statistique avec le trouble"), ("Vulnérabilité", "Prédisposition individuelle"), ("Facteur de stress", "Événement déclenchant"), ("Facteur de protection", "Réduit la probabilité du trouble"))))
C(Carte("prpsy-types-fdr", "60-07", "etiologies", "Types de facteurs de risque", "sort", 3,
    "Facteur de risque environnemental ou biologique ?",
    ["Consommation de cannabis : environnemental"],
    ["Génétique", "Social"],
    "Classer",
    "Facteurs de risque : génétiques (antécédents familiaux), biologiques (complications obstétricales, prématurité, infections prénatales, maladies somatiques, lésions cérébrales), environnementaux et toxiques (cannabis à l’adolescence, alcool, urbanité), psychosociaux (maltraitance et traumatismes de l’enfance, harcèlement, précarité, isolement, migration, discrimination, chômage, événements de vie). Ils sont cumulatifs.",
    CNUP, saisie=tri("Environnemental ou social", "Biologique ou génétique", a=["Consommation de cannabis", "Maltraitance dans l’enfance", "Précarité"], b=["Antécédent familial", "Complication obstétricale", "Lésion cérébrale"])))
C(Carte("prpsy-prevention", "60-08", "prises-en-charge", "Types de prévention", "match", 1,
    "Associez chaque niveau de prévention à un exemple en psychiatrie.",
    ["Prévention tertiaire → réhabilitation psychosociale"],
    ["Primaire", "Secondaire"],
    "Niveaux",
    "Prévention primaire : éviter l’apparition du trouble (réduction des facteurs de risque : prévention du cannabis, des violences, soutien à la parentalité, compétences psychosociales). Secondaire : dépistage et prise en charge précoce (repérage de la dépression, intervention précoce dans la psychose). Tertiaire : réduire les complications, rechutes et handicap (réhabilitation psychosociale, éducation thérapeutique, prévention du suicide après une tentative, comme le dispositif VigilanS). Classification de Gordon : universelle, sélective (groupes à risque), indiquée (sujets présentant des signes précoces).",
    CNUP, saisie=appariement(("Primaire", "Prévention du cannabis chez l’adolescent"), ("Secondaire", "Intervention précoce dans la psychose"), ("Tertiaire", "Réhabilitation psychosociale"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "prpsy-sante-mentale": "edn-060-01-v58",
    "prpsy-definitions": "edn-060-06-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 17) ---
C(Carte("prpsy-t-prev1", "060-08", "sante-publique", "Prévention en psychiatrie", "match", 4,
    "Prévention en santé mentale : niveau ?",
    ["Appariement"],
    ["OMS", "Caplan"],
    "Types de prévention",
    "Primaire : éviter l’apparition du trouble (réduction des facteurs de risque, soutien à la parentalité). Secondaire : prise en charge précoce des sujets présentant des signes précoces. Tertiaire : réduire les rechutes et le handicap (prévention du suicide après une tentative, réhabilitation).",
    OMS, saisie=appariement(("Soutien à la parentalité", "Primaire"), ("Intervention précoce", "Secondaire"), ("Suivi après tentative de suicide", "Tertiaire"))))
C(Carte("prpsy-t-prev2", "060-08", "sante-publique", "Prévention ciblée", "single", 4,
    "Prévention ciblée (Gordon) : population visée ?",
    ["Sujets à signes précoces"],
    ["Universelle", "Sélective"],
    "Types de prévention",
    "Classification de Gordon : universelle (toute la population), sélective (groupes à risque), ciblée ou indiquée (sujets présentant des signes précoces sans trouble constitué).",
    OMS, saisie=unique("+Sujets à signes précoces", "Population générale", "Patients en rémission", "Soignants")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("prpsy-o-def1", "060-01", "sante-publique", "Santé mentale : définition", "multiple", 3,
    "Santé mentale (OMS) : composantes ?",
    ["Santé mentale positive", "Détresse psychologique réactionnelle", "Troubles psychiatriques"],
    ["Bien-être", "Communauté"],
    "Dimensions",
    "OMS : état de bien-être permettant de réaliser son potentiel, de faire face aux difficultés normales de la vie, de travailler et de contribuer à la vie de la communauté. Elle ne se réduit pas à l’absence de trouble ; trois dimensions : santé mentale positive, détresse psychologique réactionnelle, troubles psychiatriques.",
    OMS, saisie=multiple("+Santé mentale positive", "+Détresse psychologique réactionnelle", "+Troubles psychiatriques", "Quotient intellectuel", "Niveau de diplôme")))
C(Carte("prpsy-o-def2", "060-01", "sante-publique", "Santé mentale selon l’OMS", "truefalse", 3,
    "Santé mentale selon l’OMS : vrai ou faux ?",
    ["Évaluer"],
    ["Bien-être", "Potentiel"],
    "Définition",
    "La santé mentale est un état de bien-être permettant de réaliser son potentiel, de faire face aux difficultés de la vie, de travailler et de contribuer à la communauté ; elle ne se réduit pas à l’absence de trouble mental.",
    OMS, saisie=vrai_faux("V Plus que l’absence de trouble | Simple absence de trouble", "V Contribution à la communauté | Dimension individuelle isolée", "V Capacité à faire face au stress | Absence de stress")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("prpsy-l-epi1", "060-02", "seuils", "Prévalence des troubles psychiques", "truefalse", 3,
    "Épidémiologie des troubles psychiatriques : vrai ou faux ?",
    ["Évaluer"],
    ["Population", "Âge de début"],
    "Épidémiologie",
    "Selon les études en population générale, environ une personne sur cinq présentera un trouble psychique au cours d’une année ; environ la moitié des troubles débutent avant 14 ans et les trois quarts avant 25 ans. Les plus fréquents sont les troubles anxieux, puis les troubles dépressifs et les troubles liés à l’usage de substances.",
    OMS, saisie=vrai_faux("V Moitié des troubles avant 14 ans | Moitié des troubles après 40 ans", "V Troubles anxieux les plus fréquents | Schizophrénie la plus fréquente", "V Une personne sur cinq par an | Une personne sur cent par an")))
C(Carte("prpsy-l-epi2", "060-02", "seuils", "Âge de début des troubles psychiques", "unique", 3,
    "Trois quarts des troubles psychiques : début avant quel âge ?",
    ["25 ans"],
    ["Adolescence", "Population"],
    "Âge",
    "Environ la moitié des troubles psychiques débutent avant 14 ans et les trois quarts avant 25 ans, d’où l’importance du repérage chez l’adolescent et le jeune adulte.",
    OMS, saisie=unique("+25 ans", "10 ans", "45 ans", "65 ans")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("prpsy-a-fdr1", "060-06", "etiologies", "Facteur de risque, vulnérabilité, stress", "match", 3,
    "Vulnérabilité psychique, notion et définition : appariez.",
    ["Appariement"],
    ["Psychiatrie", "Modèle"],
    "Définitions",
    "Facteur de risque : élément associé statistiquement à la survenue d’un trouble, pas forcément causal. Vulnérabilité : prédisposition individuelle (génétique, psychologique). Facteur de stress : situation exigeant une adaptation (perte d’emploi, deuil). Le soutien social est un facteur de protection.",
    CNUP, saisie=appariement(("Facteur de risque", "Association statistique"), ("Vulnérabilité", "Prédisposition individuelle"), ("Facteur de stress", "Situation exigeant une adaptation"), ("Soutien social", "Facteur de protection"))))
C(Carte("prpsy-a-fdr2", "060-06", "etiologies", "Facteur de risque", "truefalse", 3,
    "Facteurs en psychiatrie : vrai ou faux ?",
    ["Évaluer"],
    ["Association", "Adaptation"],
    "Définitions",
    "Un facteur de risque est associé statistiquement au trouble sans être forcément causal. La vulnérabilité est génétique ou psychologique. Un facteur de stress (perte d’emploi) exige une adaptation ; le soutien social protège.",
    CNUP, saisie=vrai_faux("V Facteur de risque pas forcément causal | Facteur de risque forcément causal", "V Soutien social protecteur | Soutien social aggravant", "V Vulnérabilité génétique possible | Vulnérabilité acquise à l’âge adulte seulement")))
C(Carte("prpsy-a-esp1", "060-03", "sante-publique", "Espérance de vie et troubles psychiques", "multiple", 3,
    "Surmortalité des troubles psychiques sévères : causes ?",
    ["Comorbidités addictives", "Syndrome métabolique", "Moindre accès aux soins somatiques"],
    ["Bipolaire", "Schizophrénie"],
    "Causes",
    "Les troubles sévères (schizophrénie, trouble bipolaire, dépression sévère) réduisent l’espérance de vie de 10 à 20 ans, surtout par causes somatiques favorisées par les comorbidités addictives (tabac), le syndrome métabolique (antipsychotiques), le moindre accès aux soins somatiques et le retard diagnostique, plus le suicide.",
    CNUP, saisie=multiple("+Comorbidités addictives", "+Syndrome métabolique", "+Moindre accès aux soins somatiques", "Excès de dépistages", "Surconsommation de soins somatiques")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("prpsy-c-gxe1", "060-05", "mecanismes", "Modèle stress-vulnérabilité", "truefalse", 3,
    "Gènes et environnement en psychiatrie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vulnérabilité", "Interaction"],
    "Modèle",
    "La plupart des troubles psychiatriques sont multifactoriels : une vulnérabilité génétique (héritabilité élevée de la schizophrénie et du trouble bipolaire) interagit avec des facteurs environnementaux (complications obstétricales, cannabis, traumatismes) ; le trouble survient quand les facteurs de stress dépassent les capacités d’adaptation d’un sujet vulnérable.",
    CNUP, saisie=vrai_faux("V Héritabilité élevée du trouble bipolaire | Héritabilité nulle du trouble bipolaire", "V Troubles multifactoriels | Troubles monogéniques le plus souvent", "V Complications obstétricales favorisantes | Complications obstétricales protectrices")))
C(Carte("prpsy-c-fdr1", "060-07", "etiologies", "Facteurs de risque psychiatriques", "match", 3,
    "Type de facteur et exemple : appariez.",
    ["Appariement"],
    ["Vulnérabilité", "Trouble mental"],
    "Facteurs",
    "Biologiques : infections prénatales, prématurité, maladies somatiques. Environnementaux : toxiques (cannabis), urbanité. Sociaux : précarité, isolement, migration, maltraitance. Génétiques : antécédents familiaux.",
    CNUP, saisie=appariement(("Biologique", "Infection prénatale"), ("Environnemental", "Urbanité"), ("Toxique", "Cannabis"), ("Génétique", "Antécédents familiaux"))))
C(Carte("prpsy-c-sui1", "060-04", "sante-publique", "Suicide en France", "truefalse", 3,
    "Suicide en France : chiffres et terrain, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Mortalité", "Jeunes"],
    "Épidémiologie",
    "Environ 9 000 suicides par an en France, la majorité chez des personnes présentant un trouble psychiatrique ; deuxième cause de décès chez les 15-24 ans ; les troubles mentaux exposent à une surmortalité et à des comorbidités.",
    OMS, saisie=vrai_faux("V ≈ 9 000 suicides par an | ≈ 900 suicides par an", "V 2e cause de décès des 15-24 ans | 10e cause de décès des 15-24 ans", "V Majorité avec trouble psychiatrique | Minorité avec trouble psychiatrique")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-060-01", "060-02", "sante-publique", "Santé mentale", "unique", 7,
    "Trouble psychique : quelle proportion de Français sera touchée au cours de sa vie ?",
    ["≈ 1 sur 3"],
    ["Anxiété en tête", "Chaque année : 1 sur 5"],
    "Santé publique",
    "Première dépense de l’assurance maladie.",
    ("OMS · Santé mentale : renforcer notre action, aide-mémoire (2022)", "https://www.who.int"), saisie=unique("+≈ 1 sur 3", "≈ 1 sur 200", "≈ 3 sur 4", "≈ 1 sur 30")))
