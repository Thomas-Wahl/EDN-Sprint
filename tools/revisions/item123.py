"""Item 123 · Vieillissement normal : aspects biologiques, fonctionnels et relationnels. Prévention."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNEG = ("Collège national des enseignants de gériatrie · Référentiel, item 123 Vieillissement normal", "https://www.cneg-geriatrie.fr")
INSEE = ("Insee · Bilan démographique annuel", "https://www.insee.fr")
FRIED = ("Fried LP et al. · Frailty in older adults: evidence for a phenotype (2001), doi:10.1093/gerona/56.3.M146", "https://doi.org/10.1093/gerona/56.3.M146")

LOT = Lot(items=[123], theme={123: "geriatrie"}, icone={123: "cane"}, etiquette={123: "Vieillissement normal"})
C = LOT.cartes.append

def U(cid, obj, case, notion, enonce, ans, signes, disc, corr, src, choix, diff=2):
    C(Carte(cid, obj, case, notion, "single", diff, enonce, [ans], signes, disc, corr, src, saisie=unique("+" + ans, *choix)))

U("vieil-definition", "123-01", "mecanismes", "Définition du vieillissement",
  "Définition du vieillissement ?", "Modifications progressives liées au temps", ["Réserve", "Hétérogène"], "Processus",
  "Le vieillissement correspond à l’ensemble des processus physiologiques et psychologiques qui modifient la structure et les fonctions de l’organisme à partir de l’âge mûr, sous l’effet du temps. Il est progressif, inéluctable, hétérogène d’un individu à l’autre et d’un organe à l’autre, et réduit les réserves fonctionnelles, ce qui diminue la capacité d’adaptation au stress. Il ne doit pas être confondu avec les maladies, plus fréquentes avec l’âge.",
  CNEG, ["Ensemble des maladies du sujet âgé", "Perte d’autonomie après 75 ans", "Déclin cognitif obligatoire"])
U("vieil-gerontologie", "123-02", "sante-publique", "Définition de la gérontologie",
  "Discipline étudiant le vieillissement sous tous ses aspects ?", "Gérontologie", ["Pluridisciplinaire", "Social"], "Plus large que la gériatrie",
  "La gérontologie est l’étude du vieillissement et de la vieillesse sous tous leurs aspects : biologique, médical, psychologique, social, économique, démographique et culturel. Elle est pluridisciplinaire (médecins, sociologues, psychologues, travailleurs sociaux). La gériatrie en est la branche médicale.",
  CNEG, ["Gériatrie", "Gérontopsychiatrie", "Démographie"])
C(Carte("vieil-bouchon", "123-03", "methodologie", "Gériatrie et modèle de Bouchon", "match", 2,
    "Associez chaque élément du modèle 1+2+3 de Bouchon à sa signification.",
    ["1 → vieillissement de l’organe"],
    ["Maladie chronique", "Facteur précipitant"],
    "1 + 2 + 3",
    "La gériatrie est la discipline médicale qui prend en charge les personnes âgées malades, en tenant compte de leur polypathologie, de leur fragilité et de leur environnement (évaluation gériatrique standardisée). Raisonnement gériatrique (Bouchon, 1984) : la décompensation d’une fonction résulte de 1, l’effet du vieillissement sur cette fonction (réduction des réserves) ; 2, une ou des affections chroniques qui l’altèrent ; 3, un facteur précipitant aigu (infection, médicament, déshydratation). On agit sur 2 et 3 ; le 1 n’explique jamais à lui seul la décompensation.",
    CNEG, saisie=appariement(("1", "Vieillissement de l’organe"), ("2", "Maladies chroniques"), ("3", "Facteur précipitant aigu"))))
U("vieil-age", "123-04", "sante-publique", "Âge de la vieillesse",
  "Âge retenu par l’OMS pour définir une personne âgée ?", "65 ans", ["OMS", "Âge chronologique"], "Seuil international",
  "Selon l’OMS, une personne est dite âgée à partir de 65 ans. En pratique gériatrique, la population cible a souvent plus de 75 ans, voire 85 ans, avec une polypathologie. L’âge chronologique ne suffit pas : l’âge physiologique et l’état fonctionnel varient fortement d’un individu à l’autre. Dans les statistiques sociales, l’âge de 60 ans est parfois utilisé.",
  CNEG, ["50 ans", "75 ans", "85 ans"])
C(Carte("vieil-demographie", "123-05", "sante-publique", "Définition démographique du vieillissement", "truefalse", 2,
    "Vrai ou faux sur le vieillissement démographique ?",
    ["Augmentation de la part des personnes âgées"],
    ["Natalité", "Baby-boom"],
    "Proportion",
    "Le vieillissement démographique est l’augmentation de la proportion des personnes âgées dans la population totale. Il résulte de la baisse de la natalité (vieillissement par le bas), de l’allongement de l’espérance de vie (vieillissement par le haut) et de l’arrivée des générations du baby-boom aux grands âges. En France, environ 21 % de la population a plus de 65 ans ; la part des plus de 75 ans va fortement augmenter d’ici 2050.",
    INSEE, saisie=vrai_faux("V Il traduit l’augmentation de la proportion de personnes âgées | Il traduit la baisse de la proportion de personnes âgées", "V La baisse de la natalité y contribue | La hausse de la natalité y contribue", "F Il ne dépend que de l’espérance de vie", "F La part des plus de 75 ans va diminuer | La part des plus de 75 ans va augmenter")))
C(Carte("vieil-esperance", "123-06", "sante-publique", "Espérance de vie en France", "match", 3,
    "Associez chaque indicateur à sa valeur approximative en France.",
    ["Espérance de vie des femmes → environ 85 ans"],
    ["Écart hommes-femmes", "Sans incapacité"],
    "Ordres de grandeur",
    "Espérance de vie à la naissance en France : environ 85 à 86 ans pour les femmes et 80 ans pour les hommes, parmi les plus élevées d’Europe pour les femmes. Espérance de vie à 65 ans : environ 23 ans pour les femmes et 19 ans pour les hommes. Espérance de vie sans incapacité à la naissance : environ 65 ans. L’écart d’espérance de vie entre cadres et ouvriers est d’environ 6 ans chez les hommes.",
    INSEE, saisie=appariement(("Femmes à la naissance", "Environ 85 ans"), ("Hommes à la naissance", "Environ 80 ans"), ("Sans incapacité à la naissance", "Environ 65 ans"))))
C(Carte("vieil-consequences", "123-07", "sante-publique", "Conséquences économiques et sociales", "multi", 3,
    "Conséquences économiques et sociales du vieillissement de la population ?",
    ["Augmentation des dépenses de santé et de dépendance"],
    ["Protection sociale", "Entourage"],
    "Financement",
    "Conséquences : hausse des dépenses de santé (polypathologie, maladies chroniques) et de prise en charge de la dépendance (APA, établissements, création de la cinquième branche autonomie de la Sécurité sociale en 2020), pression sur le financement des retraites, besoins d’adaptation des logements, des transports et des services, rôle croissant des aidants familiaux (souvent eux-mêmes âgés), développement de la « silver économie », participation sociale et bénévolat des retraités.",
    CNEG, saisie=multiple("+Hausse des dépenses de dépendance", "+Pression sur les retraites", "+Rôle croissant des aidants", "+Adaptation des logements", "Baisse des dépenses de santé", "Diminution des besoins d’aide à domicile")))
U("vieil-agisme", "123-08", "sante-publique", "Âgisme",
  "Définition de l’âgisme ?", "Discrimination fondée sur l’âge", ["Stéréotype", "Préjugé"], "Traitement défavorable",
  "L’âgisme (Butler, 1969) désigne les stéréotypes, préjugés et discriminations envers les personnes en raison de leur âge, en particulier les personnes âgées. Dans le soin, il se traduit par des limitations de traitement non justifiées par l’état de santé, l’attribution de symptômes au « grand âge », l’infantilisation ou la moindre inclusion dans les essais cliniques. Il nuit à la santé et à la qualité de vie.",
  CNEG, ["Peur du vieillissement", "Maladie liée à l’âge", "Isolement social du sujet âgé"])
C(Carte("vieil-fragilite", "123-09", "sante-publique", "Vulnérabilité et fragilité", "truefalse", 2,
    "Vrai ou faux sur la fragilité du sujet âgé ?",
    ["Réversible avec une intervention précoce"],
    ["Réserves", "Dépendance"],
    "État intermédiaire",
    "La fragilité est un syndrome clinique reflétant une diminution des capacités physiologiques de réserve, qui altère les mécanismes d’adaptation au stress. Elle est un état intermédiaire entre le vieillissement robuste et la dépendance, potentiellement réversible, et prédit la survenue d’événements défavorables (chutes, hospitalisation, entrée en institution, décès). Vulnérabilité : exposition accrue à des risques du fait de l’état de santé et du contexte social. Repérage en soins primaires (grille du Gérontopôle de Toulouse).",
    CNEG, saisie=vrai_faux("V La fragilité est potentiellement réversible | La fragilité est irréversible", "V Elle prédit les chutes et l’hospitalisation | Elle ne prédit pas les chutes", "F Elle est synonyme de dépendance | Elle est distincte de la dépendance", "F Elle concerne la majorité des plus de 65 ans | Elle ne concerne qu’une partie des plus de 65 ans")))
U("vieil-physiopatho", "123-10", "mecanismes", "Physiopathologie générale du vieillissement",
  "Conséquence fonctionnelle commune au vieillissement des organes ?", "Diminution des réserves fonctionnelles", ["Stress", "Décompensation"], "Adaptation",
  "Le vieillissement des organes réduit leurs réserves fonctionnelles sans altérer, au repos, leur fonction de base : l’organe fonctionne normalement dans les conditions habituelles mais s’adapte moins bien à une agression (infection, déshydratation, effort, médicament), d’où les décompensations en cascade. Il s’associe à des modifications de la composition corporelle (baisse de la masse maigre et de l’eau totale, hausse de la masse grasse), qui modifient la pharmacocinétique.",
  CNEG, ["Insuffisance d’organe au repos", "Arrêt de toute fonction après 80 ans", "Augmentation de la masse musculaire"])
C(Carte("vieil-organes-mots", "123-11", "signes", "Mots-clés du vieillissement d’organes", "match", 3,
    "Associez chaque mot-clé au vieillissement d’organe concerné.",
    ["Presbyacousie → audition"],
    ["Sarcopénie", "Presbytie"],
    "Mots-clés",
    "Mots-clés du vieillissement d’organes : presbytie (vision de près), presbyacousie (audition, aigus), sarcopénie (perte de masse et de force musculaires), ostéopénie, rigidité artérielle (hypertension systolique), baisse du débit de filtration glomérulaire, diminution de la sensation de soif, altération de la régulation thermique, ralentissement de la vitesse de traitement de l’information, sommeil plus fragmenté, immunosénescence.",
    CNEG, saisie=appariement(("Presbyacousie", "Audition"), ("Presbytie", "Vision de près"), ("Sarcopénie", "Muscle"), ("Immunosénescence", "Immunité"))))
C(Carte("vieil-cardio", "123-12", "mecanismes", "Vieillissement cardiovasculaire", "multi", 3,
    "Conséquences cliniques du vieillissement cardiovasculaire ?",
    ["HTA systolique isolée"],
    ["Rigidité artérielle", "Diastole"],
    "Rigidité",
    "Vieillissement cardiovasculaire : rigidité artérielle (augmentation de la pression artérielle systolique et de la pression pulsée, HTA systolique isolée), hypertrophie ventriculaire gauche et altération du remplissage (dysfonction diastolique, insuffisance cardiaque à fraction d’éjection préservée), dépendance accrue à la contraction atriale (mal tolérée en cas de fibrillation atriale), baisse de la fréquence cardiaque maximale à l’effort, diminution de la sensibilité du baroréflexe (hypotension orthostatique), dégénérescence du tissu de conduction et des valves (rétrécissement aortique calcifié).",
    CNEG, saisie=multiple("+HTA systolique isolée", "+Insuffisance cardiaque à FE préservée", "+Hypotension orthostatique", "+Mauvaise tolérance de la fibrillation atriale", "Augmentation de la fréquence cardiaque maximale", "Bradycardie extrême constante")))
U("vieil-biologie", "123-13", "mecanismes", "Biologie du vieillissement",
  "Définition de la biologie du vieillissement ?", "Étude des mécanismes cellulaires et moléculaires du vieillissement", ["Cellule", "Sénescence"], "Échelle cellulaire",
  "La biologie du vieillissement (biogérontologie) étudie les mécanismes cellulaires, moléculaires et génétiques qui sous-tendent le vieillissement des organismes, et les facteurs qui le modulent (génétique, environnement, restriction calorique), dans le but d’allonger la durée de vie en bonne santé.",
  CNEG, ["Étude des maladies du sujet âgé", "Biochimie des examens chez le sujet âgé", "Démographie des personnes âgées"], diff=3)
C(Carte("vieil-fried", "123-14", "scores", "Critères de fragilité de Fried", "multi", 1,
    "Critères du phénotype de fragilité de Fried ?",
    ["Perte de poids involontaire"],
    ["Mobilité", "Dynamomètre"],
    "Cinq critères",
    "Phénotype de fragilité de Fried (2001), 5 critères : perte de poids involontaire (plus de 4,5 kg ou 5 % en un an), épuisement ressenti, vitesse de marche lente, faible force de préhension, faible activité physique. Fragile si au moins 3 critères, préfragile si 1 ou 2, robuste si aucun. Le déclin fonctionnel correspond à la perte progressive des capacités à réaliser les activités de la vie quotidienne (échelles ADL de Katz, IADL de Lawton).",
    FRIED, saisie=multiple("+Perte de poids involontaire", "+Épuisement", "+Vitesse de marche lente", "+Faible force de préhension", "Troubles cognitifs", "Hypertension artérielle")))
C(Carte("vieil-mecanismes", "123-15", "mecanismes", "Mécanismes biologiques du vieillissement", "multi", 3,
    "Mécanismes biologiques impliqués dans le vieillissement ?",
    ["Raccourcissement des télomères"],
    ["Radicaux libres", "Sucres"],
    "Mécanismes",
    "Mécanismes : raccourcissement des télomères et sénescence cellulaire, stress oxydant (radicaux libres) et dysfonction mitochondriale, glycation non enzymatique des protéines (produits de glycation avancée, rigidité du collagène), accumulation de lésions de l’ADN et défaut de réparation, altération de la protéostase et de l’autophagie, épuisement des cellules souches, inflammation chronique de bas grade (« inflammaging »), facteurs génétiques (longévité familiale).",
    CNEG, saisie=multiple("+Raccourcissement des télomères", "+Stress oxydant", "+Glycation des protéines", "+Inflammation chronique de bas grade", "Augmentation de la division cellulaire", "Allongement des télomères")))
C(Carte("vieil-organes", "123-16", "signes", "Modifications liées au vieillissement des organes", "sort", 2,
    "Modification physiologique du vieillissement ou signe pathologique ?",
    ["Baisse du débit de filtration glomérulaire : physiologique"],
    ["Normal", "Pathologique"],
    "Ne pas banaliser",
    "Modifications physiologiques reconnues : baisse progressive du débit de filtration glomérulaire, diminution de la sensation de soif, presbytie et presbyacousie, ralentissement cognitif modéré sans retentissement, fragmentation du sommeil, baisse de la masse musculaire, constipation favorisée, diminution de la capacité vitale. À l’inverse, sont pathologiques et ne doivent pas être attribués à l’âge : anémie, troubles cognitifs avec retentissement, incontinence, chutes, dénutrition, dépression, confusion.",
    CNEG, saisie=tri("Physiologique", "Pathologique", a=["Baisse du débit de filtration glomérulaire", "Diminution de la soif", "Presbytie"], b=["Anémie", "Troubles cognitifs avec retentissement", "Chutes répétées"])))
C(Carte("vieil-prevention", "123-17", "prises-en-charge", "Prévention du vieillissement pathologique", "multi", 2,
    "Stratégies de prévention du vieillissement pathologique ?",
    ["Activité physique régulière"],
    ["Nutrition", "Isolement"],
    "Prévention",
    "Prévention : activité physique régulière (endurance, renforcement musculaire, équilibre), alimentation suffisante en protéines et en calcium avec vitamine D, maintien du lien social et des activités cognitives, contrôle des facteurs de risque cardiovasculaire, vaccinations (grippe, pneumocoque, zona, COVID), correction des déficits sensoriels (lunettes, appareils auditifs), révision régulière des médicaments, prévention des chutes, repérage de la fragilité (programme ICOPE de l’OMS).",
    CNEG, saisie=multiple("+Activité physique régulière", "+Apports protéiques suffisants", "+Maintien du lien social", "+Correction des déficits auditifs", "Restriction protéique", "Isolement social")))
C(Carte("vieil-sociologie", "123-18", "sante-publique", "Aspects sociologiques du vieillissement", "truefalse", 3,
    "Vrai ou faux sur les aspects sociologiques du vieillissement ?",
    ["La vieillesse est aussi une construction sociale"],
    ["Retraite", "Représentations"],
    "Construction sociale",
    "Sur le plan sociologique et anthropologique, la vieillesse n’est pas seulement biologique : c’est une construction sociale dont les seuils (retraite, statut) et les représentations (sagesse, déclin, charge) varient selon les époques et les cultures. Transitions de vie : retraite, veuvage, entrée en institution, perte de rôles sociaux. Le « bien vieillir » valorise la participation sociale, l’autonomie et l’utilité sociale ; l’isolement social touche une part importante des plus de 75 ans.",
    CNEG, saisie=vrai_faux("V Les représentations de la vieillesse varient selon les cultures | Les représentations de la vieillesse sont identiques d’une culture à l’autre", "V La retraite et le veuvage sont des transitions majeures | La retraite et le veuvage sont sans effet", "F La vieillesse est un phénomène biologique avant tout", "F L’isolement social est rare après 75 ans | L’isolement social est fréquent après 75 ans")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "vieil-definition": "edn-123-01-v58",
    "vieil-gerontologie": "edn-123-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 19) ---
C(Carte("vieil-i-def1", "123-01", "mecanismes", "Vieillissement : définition", "vrai_faux", 3,
    "Vieillissement : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Physiologique", "Réserves"],
    "Définition",
    "Le vieillissement correspond à l’ensemble des processus physiologiques et psychologiques qui modifient la structure et les fonctions de l’organisme à partir de l’âge mûr ; il réduit les réserves fonctionnelles et la capacité d’adaptation au stress. Il ne doit pas être confondu avec les maladies.",
    CNEG, saisie=vrai_faux("V Réduction des réserves fonctionnelles | Augmentation des réserves fonctionnelles", "V Moindre adaptation au stress | Meilleure adaptation au stress", "F Synonyme de maladie | Distinct des maladies", "V Début à l’âge mûr | Début à la naissance")))
C(Carte("vieil-i-def2", "123-01", "mecanismes", "Vieillissement et maladie", "unique", 3,
    "Vieillissement : conséquence principale ?",
    ["Réduction des réserves fonctionnelles"],
    ["Âge mûr", "Physiologique"],
    "Processus",
    "Le vieillissement physiologique réduit les réserves fonctionnelles et la capacité d’adaptation au stress, sans entraîner à lui seul de défaillance d’organe : une décompensation fait rechercher une maladie ou un facteur précipitant.",
    CNEG, saisie=unique("+Réduction des réserves fonctionnelles", "Insuffisance d’organe au repos", "Démence à partir de 80 ans", "Disparition de l’homéostasie de base")))
C(Carte("vieil-i-bou1", "123-03", "methodologie", "Schéma de Bouchon", "multiple", 4,
    "Schéma 1 + 2 + 3 de Bouchon : composantes ?",
    ["Effet du vieillissement", "Affections chroniques", "Facteur précipitant"],
    ["Décompensation", "Fonction"],
    "Bouchon",
    "Schéma de Bouchon : la décompensation d’une fonction résulte de 1) l’effet du vieillissement sur cette fonction, 2) des affections chroniques qui l’altèrent, 3) d’un facteur précipitant (souvent curable) ; rechercher et traiter le 3.",
    CNEG, saisie=multiple("+Effet du vieillissement", "+Affections chroniques", "+Facteur précipitant", "Âge chronologique", "Isolement social")))
C(Carte("vieil-i-bou2", "123-03", "methodologie", "Gériatrie : définition", "vrai_faux", 4,
    "Gériatrie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Polypathologie", "Bouchon"],
    "Discipline",
    "La gériatrie est la discipline médicale qui prend en charge les personnes âgées malades en tenant compte de leur polypathologie, avec l’évaluation gériatrique standardisée ; selon Bouchon, le facteur précipitant (3) est à rechercher et à traiter.",
    CNEG, saisie=vrai_faux("V Prise en compte de la polypathologie | Prise en compte d’une maladie isolée", "V Évaluation gériatrique standardisée | Évaluation limitée à l’organe malade", "V Facteur précipitant souvent curable | Facteur précipitant rarement curable")))
C(Carte("vieil-i-agi1", "123-08", "sante-publique", "Âgisme : manifestations", "multiple", 3,
    "Âgisme : manifestations ?",
    ["Limitation de traitement injustifiée", "Moindre inclusion dans les essais cliniques", "Symptômes attribués au « grand âge »", "Stéréotypes sur les personnes âgées"],
    ["Discrimination", "Butler"],
    "Âgisme",
    "L’âgisme désigne les stéréotypes, préjugés et discriminations envers les personnes en raison de leur âge, en particulier les personnes âgées : limitations de traitement non justifiées par l’état de santé, moindre inclusion dans les essais cliniques, attribution de symptômes au « grand âge ».",
    CNEG, saisie=multiple("+Limitation de traitement injustifiée", "+Moindre inclusion dans les essais cliniques", "+Symptômes attribués au « grand âge »", "+Stéréotypes sur les personnes âgées", "Évaluation gériatrique standardisée", "Adaptation posologique à la clairance")))
C(Carte("vieil-i-agi2", "123-08", "sante-publique", "Âgisme : définition", "unique", 3,
    "Stéréotypes et discriminations liés à l’âge : terme ?",
    ["Âgisme"],
    ["Préjugés", "Butler"],
    "Discrimination",
    "L’âgisme (Butler, 1969) désigne les stéréotypes et discriminations envers les personnes en raison de leur âge ; en médecine : sous-traitement, sous-représentation dans les essais.",
    CNEG, saisie=unique("+Âgisme", "Gérontologie", "Fragilité", "Sénescence")))
C(Carte("vieil-i-agi3", "123-08", "sante-publique", "Âgisme en pratique", "unique", 4,
    "Patiente très âgée autonome, chimiothérapie refusée pour l’âge seul : biais ?",
    ["Âgisme"],
    ["État de santé", "Discrimination"],
    "Biais",
    "Limiter un traitement en raison de l’âge chronologique seul, sans justification par l’état de santé (évaluation gériatrique), relève de l’âgisme.",
    CNEG, saisie=unique("+Âgisme", "Biais de confirmation", "Obstination déraisonnable", "Principe de bienfaisance")))
C(Carte("vieil-i-ger1", "123-02", "sante-publique", "Gérontologie", "multiple", 3,
    "Gérontologie : aspects étudiés ?",
    ["Biologique", "Psychologique", "Social", "Économique"],
    ["Vieillesse", "Branche médicale"],
    "Discipline",
    "La gérontologie étudie le vieillissement et la vieillesse sous tous leurs aspects : biologique, psychologique, social, économique ; elle réunit médecins, psychologues, travailleurs sociaux. La gériatrie en est la branche médicale.",
    CNEG, saisie=multiple("+Biologique", "+Psychologique", "+Social", "+Économique", "Chirurgical", "Radiologique")))
C(Carte("vieil-i-ger2", "123-02", "sante-publique", "Gérontologie et gériatrie", "unique", 3,
    "Branche médicale de la gérontologie ?",
    ["Gériatrie"],
    ["Vieillesse", "Médecine"],
    "Discipline",
    "La gérontologie, pluridisciplinaire, étudie la vieillesse sous tous ses aspects ; la gériatrie en est la branche médicale, qui prend en charge les personnes âgées malades.",
    CNEG, saisie=unique("+Gériatrie", "Sénologie", "Gériatrie sociale", "Psychogérontologie")))
C(Carte("vieil-i-age1", "123-04", "seuils", "Âge de la vieillesse", "match", 4,
    "Contexte et seuil d’âge : appariez.",
    ["Appariement"],
    ["OMS", "Statistiques"],
    "Seuils",
    "Statistiques sociales et OMS : 60 ou 65 ans. Pratique gériatrique : population cible souvent de plus de 75 ans, voire 85 ans. L’âge chronologique ne suffit pas : l’état fonctionnel varie fortement d’un individu à l’autre.",
    CNEG, saisie=appariement(("OMS", "60 ans"), ("Population gériatrique", "Plus de 75 ans"), ("Grand âge", "85 ans"))))
C(Carte("vieil-i-age2", "123-04", "seuils", "Âge et état fonctionnel", "vrai_faux", 3,
    "Âge de la vieillesse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Chronologique", "Hétérogénéité"],
    "Seuil",
    "L’âge chronologique ne suffit pas à définir la vieillesse : l’état fonctionnel varie fortement d’un individu à l’autre. En pratique gériatrique, la population cible a souvent plus de 75 ans.",
    CNEG, saisie=vrai_faux("V État fonctionnel très variable | État fonctionnel homogène", "V Cible gériatrique souvent après 75 ans | Cible gériatrique souvent après 55 ans", "F Âge chronologique suffisant | Âge chronologique insuffisant")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("vieil-l-fri2", "123-14", "scores", "Seuil de fragilité", "unique", 3,
    "Fried : nombre de critères pour « fragile » ?",
    ["≥ 3 sur 5"],
    ["Gériatrie", "Phénotype"],
    "Seuil",
    "Fragile si au moins 3 des 5 critères de Fried ; préfragile si 1 ou 2 ; robuste si aucun.",
    FRIED, saisie=unique("+≥ 3 sur 5", "≥ 1 sur 5", "5 sur 5", "≥ 2 sur 7")))
C(Carte("vieil-l-fra1", "123-09", "maladies", "Fragilité : définition", "truefalse", 3,
    "Fragilité : réversibilité et repérage, vrai ou faux ?",
    ["Évaluer"],
    ["Réserve", "Gériatrie"],
    "Définition",
    "La fragilité est un syndrome clinique reflétant une diminution des capacités physiologiques de réserve, qui altère les mécanismes d’adaptation au stress ; c’est un état intermédiaire entre le vieillissement robuste et la dépendance, potentiellement réversible, qui prédit la survenue d’événements défavorables (chutes, hospitalisation, décès). Repérage en soins primaires. La vulnérabilité désigne une exposition accrue à des risques du fait de l’état de santé ou social.",
    CNEG, saisie=vrai_faux("V État potentiellement réversible | État irréversible", "V Intermédiaire entre robustesse et dépendance | Synonyme de dépendance", "V Repérage en soins primaires | Repérage en réanimation")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("vieil-a-pre1", "123-17", "prises-en-charge", "Prévention du vieillissement", "multiple", 2,
    "Bien vieillir : actions de prévention ?",
    ["Renforcement musculaire", "Révision régulière des médicaments", "Repérage de la fragilité"],
    ["Prévention", "Autonomie"],
    "Prévention",
    "Stratégies : activité physique et renforcement musculaire, nutrition (apports en calcium avec vitamine D, protéines), contrôle des facteurs de risque cardiovasculaire, révision régulière des médicaments, prévention des chutes, repérage de la fragilité, stimulation cognitive et lien social.",
    CNEG, saisie=multiple("+Renforcement musculaire", "+Révision régulière des médicaments", "+Repérage de la fragilité", "Régime hypocalorique strict", "Repos prolongé")))
C(Carte("vieil-a-pre2", "123-17", "prises-en-charge", "Prévention du vieillissement : vrai/faux", "truefalse", 3,
    "Prévention du vieillissement : vrai ou faux ?",
    ["Évaluer"],
    ["Fragilité", "Os"],
    "Prévention",
    "La prévention repose sur l’activité physique, des apports suffisants en calcium avec vitamine D et en protéines, le contrôle des facteurs de risque cardiovasculaire et la prévention des chutes.",
    CNEG, saisie=vrai_faux("V Apports protéiques suffisants | Restriction protéique conseillée", "V Contrôle du risque cardiovasculaire | Arrêt du contrôle tensionnel après 75 ans", "V Prévention des chutes | Chutes non évitables")))
C(Carte("vieil-a-dem1", "123-05", "sante-publique", "Démographie du vieillissement", "truefalse", 2,
    "Pyramide des âges française : vrai ou faux ?",
    ["Évaluer"],
    ["Population", "Baby-boom"],
    "Démographie",
    "Environ 21 % de la population a plus de 65 ans. Le vieillissement « par le haut » résulte de l’allongement de l’espérance de vie et de l’arrivée des générations du baby-boom aux grands âges ; le vieillissement « par le bas » de la baisse de la fécondité.",
    INSEE, saisie=vrai_faux("V Environ 21 % de plus de 65 ans | Environ 5 % de plus de 65 ans", "V Baby-boomers arrivant aux grands âges | Baby-boomers encore jeunes adultes", "V Vieillissement par le haut : longévité | Vieillissement par le haut : natalité")))
C(Carte("vieil-a-bio1", "123-13", "mecanismes", "Biologie du vieillissement", "truefalse", 3,
    "Biologie du vieillissement : vrai ou faux ?",
    ["Évaluer"],
    ["Biogérontologie", "Durée"],
    "Définition",
    "La biogérontologie étudie les mécanismes cellulaires, moléculaires et génétiques qui sous-tendent le vieillissement des organismes et les facteurs qui le modulent (génétique, environnement, restriction calorique), dans le but d’allonger la durée de vie en bonne santé.",
    CNEG, saisie=vrai_faux("V Vise la durée de vie en bonne santé | Vise seulement la longévité maximale", "V Restriction calorique étudiée | Restriction calorique sans intérêt", "V Mécanismes génétiques étudiés | Génétique hors du champ")))
C(Carte("vieil-a-bio2", "123-13", "mecanismes", "Modulateurs du vieillissement", "multiple", 3,
    "Biogérontologie : facteurs modulant le vieillissement ?",
    ["Génétique", "Environnement", "Restriction calorique"],
    ["Longévité", "Modèles"],
    "Modulateurs",
    "Le vieillissement est modulé par la génétique, l’environnement et des interventions comme la restriction calorique (allonge la vie dans des modèles animaux).",
    CNEG, saisie=multiple("+Génétique", "+Environnement", "+Restriction calorique", "Signe astrologique", "Groupe sanguin")))
C(Carte("vieil-a-phy1", "123-10", "mecanismes", "Physiopathologie du vieillissement", "truefalse", 3,
    "Vieillissement d’organe : vrai ou faux ?",
    ["Évaluer"],
    ["Réserve", "Agression"],
    "Physiopathologie",
    "Avec l’âge, l’organe fonctionne normalement dans les conditions habituelles mais s’adapte moins bien à une agression (réduction des réserves fonctionnelles), d’où les décompensations en cascade. Composition corporelle : baisse de la masse maigre et de l’eau, hausse de la masse grasse, qui modifient la pharmacocinétique.",
    CNEG, saisie=vrai_faux("V Fonction normale au repos | Fonction altérée même au repos", "V Masse grasse augmentée | Masse grasse diminuée", "V Pharmacocinétique modifiée | Pharmacocinétique inchangée")))
C(Carte("vieil-a-phy2", "123-10", "mecanismes", "Composition corporelle âgée", "multiple", 3,
    "Vieillissement : modifications de la composition corporelle ?",
    ["Baisse de la masse maigre", "Hausse de la masse grasse", "Baisse de l’eau totale"],
    ["Médicaments", "Distribution"],
    "Composition",
    "Avec l’âge : baisse de la masse maigre (sarcopénie) et de l’eau totale, hausse de la masse grasse ; les médicaments liposolubles ont un volume de distribution accru, les hydrosolubles une concentration plus élevée.",
    CNEG, saisie=multiple("+Baisse de la masse maigre", "+Hausse de la masse grasse", "+Baisse de l’eau totale", "Hausse de la masse musculaire", "Hausse de l’eau totale")))
C(Carte("vieil-a-phy3", "123-10", "mecanismes", "Décompensations en cascade", "unique", 3,
    "Sujet âgé : mécanisme des décompensations en cascade ?",
    ["Réduction des réserves fonctionnelles"],
    ["Agression", "Organes"],
    "Physiopathologie",
    "La réduction des réserves fonctionnelles de chaque organe explique qu’une agression aiguë entraîne des défaillances successives.",
    CNEG, saisie=unique("+Réduction des réserves fonctionnelles", "Défaillance d’organe permanente au repos", "Excès d’immunité", "Hyperactivité thyroïdienne")))
C(Carte("vieil-a-cv1", "123-12", "mecanismes", "Vieillissement cardiovasculaire", "match", 3,
    "Modification liée à l’âge et conséquence : appariez.",
    ["Appariement"],
    ["Cœur", "Artères"],
    "Cardiovasculaire",
    "Rigidité artérielle : augmentation de la pression artérielle systolique. Hypertrophie ventriculaire gauche et dysfonction diastolique : dépendance accrue à la contraction atriale (FA mal tolérée). Dégénérescence du tissu de conduction : blocs, dysfonction sinusale. Diminution de la sensibilité du baroréflexe : hypotension orthostatique. Baisse de la fréquence cardiaque maximale à l’effort.",
    CNEG, saisie=appariement(("Rigidité artérielle", "PA systolique augmentée"), ("Dysfonction diastolique", "FA mal tolérée"), ("Baroréflexe émoussé", "Hypotension orthostatique"), ("Tissu de conduction", "Blocs auriculo-ventriculaires"))))
C(Carte("vieil-a-mec1", "123-15", "mecanismes", "Mécanismes du vieillissement", "multiple", 3,
    "Sénescence : processus cellulaires impliqués ?",
    ["Sénescence cellulaire", "Dysfonction mitochondriale", "Épuisement des cellules souches"],
    ["Stress oxydant", "Glycation"],
    "Mécanismes",
    "Mécanismes : stress oxydant (radicaux libres) et dysfonction mitochondriale, sénescence cellulaire (raccourcissement des télomères), instabilité génomique, épuisement des cellules souches, produits de glycation avancée (rigidité du collagène), inflammation chronique.",
    CNEG, saisie=multiple("+Sénescence cellulaire", "+Dysfonction mitochondriale", "+Épuisement des cellules souches", "Allongement des télomères", "Baisse de la glycation")))
C(Carte("vieil-a-mec2", "123-15", "mecanismes", "Glycation", "unique", 3,
    "Produits de glycation avancée : conséquence tissulaire ?",
    ["Rigidité du collagène"],
    ["Sucres", "Protéines"],
    "Mécanismes",
    "Les produits de glycation avancée pontent le collagène et l’élastine, rigidifiant artères, peau et articulations.",
    CNEG, saisie=unique("+Rigidité du collagène", "Fonte osseuse rapide", "Hyperplasie médullaire", "Allongement des télomères")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("vieil-c-eco1", "123-07", "sante-publique", "Conséquences du vieillissement", "truefalse", 3,
    "Vieillissement de la population : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Société", "Dépendance"],
    "Conséquences",
    "Hausse des maladies chroniques et des besoins de soins et de prise en charge de la dépendance ; création de la cinquième branche autonomie de la Sécurité sociale en 2020 ; aidants souvent eux-mêmes âgés ; développement de la « silver économie » ; participation sociale des retraités.",
    INSEE, saisie=vrai_faux("V Branche autonomie créée en 2020 | Branche autonomie créée en 1945", "V Aidants souvent âgés | Aidants surtout adolescents", "V Silver économie en développement | Silver économie en recul")))
C(Carte("vieil-c-org1", "123-11", "mecanismes", "Vieillissement des organes", "match", 3,
    "Organe et modification liée à l’âge : appariez.",
    ["Appariement"],
    ["Physiologie", "Âge"],
    "Mots-clés",
    "Rein : baisse du débit de filtration glomérulaire. Cerveau : ralentissement de la vitesse de traitement de l’information. Hypothalamus : diminution de la sensation de soif, altération de la régulation thermique. Muscle : perte de masse (sarcopénie). Poumon : diminution de la capacité vitale. Oreille : presbyacousie.",
    CNEG, saisie=appariement(("Rein", "Filtration glomérulaire diminuée"), ("Cerveau", "Traitement de l’information ralenti"), ("Soif", "Sensation diminuée"), ("Poumon", "Capacité vitale réduite"))))
C(Carte("vieil-c-org2", "123-16", "mecanismes", "Vieillissement ou maladie", "truefalse", 3,
    "Vieillissement normal des organes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Âge", "Pathologie"],
    "Distinction",
    "Modifications liées à l’âge : baisse de la masse musculaire, diminution de la capacité vitale, fragmentation du sommeil, constipation favorisée, presbyacousie, presbytie ; des symptômes francs (anémie, confusion, incontinence) ne doivent pas être attribués à l’âge.",
    CNEG, saisie=vrai_faux("V Sommeil plus fragmenté | Sommeil plus profond", "V Anémie : chercher une cause | Anémie : normale avec l’âge", "V Capacité vitale diminuée | Capacité vitale augmentée")))
C(Carte("vieil-c-esp1", "123-06", "sante-publique", "Espérance de vie et catégorie sociale", "unique", 3,
    "Hommes : écart d’espérance de vie entre cadres et ouvriers ?",
    ["≈ 6 ans"],
    ["Inégalités", "Social"],
    "Inégalités",
    "L’écart d’espérance de vie à 35 ans entre cadres et ouvriers est d’environ 6 ans chez les hommes ; l’espérance de vie des femmes françaises est parmi les plus élevées d’Europe.",
    INSEE, saisie=unique("+≈ 6 ans", "≈ 6 mois", "≈ 20 ans", "≈ 1 an")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("vieil-y2-ger1", "123-02", "sante-publique", "Gérontologie et gériatrie", "match", 2,
    "Gérontologie, gériatrie, démographie : associer chaque terme à sa définition.",
    ["Appariement"],
    ["Âge", "Médecine"],
    "Définitions",
    "Gérontologie : étude de la vieillesse sous tous ses aspects (médical, psychologique, social, démographique), réunissant médecins, travailleurs sociaux, psychologues. Gériatrie : discipline médicale qui prend en charge les personnes âgées malades.",
    CNEG, saisie=appariement(("Gérontologie", "Étude globale de la vieillesse"), ("Gériatrie", "Soins des personnes âgées malades"), ("Démographie", "Étude des populations"))))
C(Carte("vieil-y2-dec1", "123-14", "signes", "Déclin fonctionnel", "match", 2,
    "Associer chaque échelle à ce qu’elle évalue.",
    ["Appariement"],
    ["Autonomie", "Gériatrie"],
    "Échelles",
    "Déclin fonctionnel : perte progressive des capacités à réaliser les activités de la vie quotidienne, mesurée par les échelles ADL de Katz (activités de base : toilette, habillage, continence, alimentation) et IADL de Lawton (activités instrumentales : téléphone, médicaments, budget, transports). Fried : fragilité.",
    FRIED, saisie=appariement(("ADL de Katz", "Activités de base"), ("IADL de Lawton", "Activités instrumentales"), ("Fried", "Phénotype de fragilité"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("vieil-e3-ger1", "123-02", "sante-publique", "Gérontologie vs gériatrie", "match", 1,
    "Vieillissement, terme et définition : appariez.",
    ["Appariement"],
    ["Âge", "Discipline"],
    "Définitions",
    "Gérontologie : étude du vieillissement sous tous ses aspects (biologique, psychologique, social, économique) ; gériatrie : branche médicale prenant en charge les maladies des personnes âgées ; vieillissement : ensemble des processus physiologiques et psychologiques modifiant l’organisme après la maturité ; sénescence : vieillissement cellulaire.",
    CNEG, saisie=appariement(("Gérontologie", "Étude globale du vieillissement"), ("Gériatrie", "Médecine des personnes âgées"), ("Sénescence", "Vieillissement cellulaire"))))
C(Carte("vieil-e3-org1", "123-11", "mecanismes", "Vieillissement d’organes", "match", 2,
    "Mot-clé du vieillissement et organe : appariez.",
    ["Appariement"],
    ["Vieillissement", "Organes"],
    "Organes",
    "Vieillissement d’organes : presbyacousie (audition), presbytie (vision de près), sarcopénie (muscle), ostéopénie (os), rigidité artérielle (HTA systolique), baisse du débit de filtration glomérulaire (rein), diminution de la sensation de soif, réduction de la réserve fonctionnelle (concept de fragilité).",
    CNEG, saisie=appariement(("Presbyacousie", "Audition"), ("Sarcopénie", "Muscle"), ("Presbytie", "Vision de près"), ("Rigidité artérielle", "HTA systolique"))))

# --- couverture 2026-12 (vague 43) ---
C(Carte("vieil-k3-fried1", "123-14", "scores", "Fragilité de Fried", "multiple", 2,
    "Phénotype de Fried : quels critères de fragilité ?",
    ["Vitesse de marche lente", "Faible force de préhension", "Perte de poids involontaire"],
    ["Âgé", "Fragilité"],
    "Fried",
    "Phénotype de fragilité de Fried (2001) : perte de poids involontaire, épuisement, faible activité physique, vitesse de marche lente, faible force de préhension ; fragile si au moins 3 des 5 critères de Fried, préfragile si 1 ou 2 ; le déclin fonctionnel correspond à la perte progressive des capacités à réaliser les activités de la vie quotidienne (toilette, habillage, continence).",
    FRIED, saisie=multiple("+Vitesse de marche lente", "+Faible force de préhension", "+Perte de poids involontaire", "Hypertension artérielle", "Troubles cognitifs")))
C(Carte("vieil-k3-meca1", "123-15", "mecanismes", "Vieillissement : mécanismes", "multiple", 2,
    "Mécanismes biologiques du vieillissement ?",
    ["Radicaux libres", "Raccourcissement des télomères", "Glycation non enzymatique des protéines"],
    ["Âge", "Cellule"],
    "Mécanismes",
    "Mécanismes : stress oxydant (radicaux libres), accumulation de lésions de l’ADN avec défaut de réparation, raccourcissement des télomères, glycation non enzymatique des protéines (les produits de glycation avancée pontent le collagène), altération de la protéostase, sénescence cellulaire ; facteurs génétiques (longévité familiale).",
    CNEG, saisie=multiple("+Radicaux libres", "+Raccourcissement des télomères", "+Glycation non enzymatique des protéines", "Hyperactivité thyroïdienne", "Allongement des télomères")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("vieil-u3-soc1", "123-18", "sante-publique", "Vieillissement : approche sociale", "unique", 2,
    "Vieillissement : transition sociale majeure exposant à l’isolement ?",
    ["Veuvage"],
    ["Âge", "Société"],
    "Transition",
    "Aspects sociologiques et anthropologiques : la vieillesse est une construction sociale variable selon les cultures et les époques ; transitions : retraite, veuvage, entrée en institution, perte d’autonomie ; risque d’isolement social et d’âgisme ; rôle des aidants.",
    CNEG, saisie=unique("+Veuvage", "Entrée dans la vie active", "Naissance d’un petit-enfant", "Déménagement en ville")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-123-01", "123-03", "mecanismes", "Gériatrie", "unique", 7,
    "Schéma 1+2+3 de Bouchon : que représente le 3 ?",
    ["Facteur précipitant aigu"],
    ["Infection, médicament, fracture", "Le plus réversible"],
    "Mécanisme",
    "1 : âge, 2 : maladies.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 123 Vieillissement normal", "https://www.cneg-geriatrie.fr"), saisie=unique("+Facteur précipitant aigu", "Vieillissement", "Maladie chronique", "Décès")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-123-02", "123-05", "sante-publique", "Vieillissement", "unique", 7,
    "France : quelle part de la population a 75 ans ou plus ?",
    ["≈ 10 %"],
    ["65 ans et plus : 21", "Hausse rapide jusqu’en 2040"],
    "Santé publique",
    "85 ans et plus : ≈ 3-4 %.",
    ("Insee · Bilan démographique annuel", "https://www.insee.fr"), saisie=unique("+≈ 10 %", "≈ 1 %", "≈ 30 %", "≈ 45 %")))
C(Carte("v70-123-03", "123-10", "mecanismes", "Vieillissement", "unique", 7,
    "Sujet âgé : pourquoi le diazépam agit-il plus longtemps ?",
    ["Masse grasse augmentée"],
    ["Molécule lipophile", "Demi-vie allongée"],
    "Mécanisme",
    "Eau diminuée : digoxine plus concentrée.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 123 Vieillissement normal", "https://www.cneg-geriatrie.fr"), saisie=unique("+Masse grasse augmentée", "Rein accéléré", "Albumine haute", "Eau totale en hausse")))
C(Carte("v70-123-04", "123-12", "mecanismes", "Vieillissement", "unique", 7,
    "HTA systolique isolée du sujet âgé : quelle cause artérielle ?",
    ["Rigidité des grosses artères"],
    ["Pression pulsée élargie", "Onde de pouls rapide"],
    "Mécanisme",
    "Diastolique normale ou basse.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 123 Vieillissement normal", "https://www.cneg-geriatrie.fr"), saisie=unique("+Rigidité des grosses artères", "Sténose d’une artère rénale", "Vasospasme", "Anémie")))
C(Carte("v70-123-05", "123-14", "signes", "Fragilité", "unique", 7,
    "Fried : quelle perte de poids sur un an compte ?",
    ["≥ 4,5 kg"],
    ["Non volontaire", "Premier des cinq critères"],
    "Seuil",
    "Autres : marche, poignée, activité, épuisement.",
    ("Fried LP et al. · Frailty in older adults: evidence for a phenotype (2001), doi:10.1093/gerona/56.3.M146", "https://doi.org/10.1093/gerona/56.3.M146"), saisie=unique("+≥ 4,5 kg", "≥ 1 kg", "≥ 10 kg", "≥ 20 kg")))
C(Carte("v71-123-01", "123-08", "sante-publique", "Trop vieux pour ça ?", "unique", 1,
    "Refuser un soin au seul motif des années vécues : quelle attitude est-ce là ?",
    ["Discrimination fondée sur l’âge"],
    ["Âgisme", "Stéréotypes négatifs"],
    "Attitude",
    "On l’appelle âgisme.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 123 Vieillissement normal", "https://www.cneg-geriatrie.fr"), saisie=unique("+Discrimination fondée sur l’âge", "Discrimination fondée sur l’origine", "Discrimination fondée sur le sexe", "Discrimination fondée sur le revenu")))
C(Carte("v71-123-02", "123-01", "sante-publique", "Ni maladie ni accident", "unique", 2,
    "Vieillir selon le biologiste : de quoi s’agit-il ?",
    ["Modifications progressives liées au temps"],
    ["Universel", "Baisse des réserves"],
    "Définition",
    "Il n’explique jamais seul une défaillance d’organe.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 123 Vieillissement normal", "https://www.cneg-geriatrie.fr"), saisie=unique("+Modifications progressives liées au temps", "Maladies chroniques cumulées", "Perte brutale des fonctions", "Accident génétique unique")))
C(Carte("v71-123-03", "123-02", "sante-publique", "L’étude du grand âge", "unique", 1,
    "Sociologues, démographes et médecins du grand âge : quelle discipline partagent-ils ?",
    ["Gérontologie"],
    ["Science globale", "Plus large que la médecine"],
    "Discipline",
    "Elle étudie aussi l’économie et le logement des aînés.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 123 Vieillissement normal", "https://www.cneg-geriatrie.fr"), saisie=unique("+Gérontologie", "Pédiatrie", "Podologie", "Épistémologie")))
C(Carte("v71-123-04", "123-02", "sante-publique", "Le médecin des aînés", "unique", 1,
    "Quelle spécialité soigne les patients âgés polypathologiques ?",
    ["Gériatrie"],
    ["Évaluation globale", "Court séjour dédié"],
    "Spécialité",
    "Elle a son propre diplôme d’études spécialisées depuis 2017.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 123 Vieillissement normal", "https://www.cneg-geriatrie.fr"), saisie=unique("+Gériatrie", "Gérontologie sociale", "Obstétrique", "Médecine scolaire")))
C(Carte("v71-123-05", "123-15", "mecanismes", "Du sucre sur les fibres", "unique", 3,
    "Produits de glycation dans la paroi artérielle : quel effet sur les fibres ?",
    ["Rigidité du collagène"],
    ["Pontages", "Accéléré par le diabète"],
    "Effet",
    "Peau, cristallin et artères en subissent l’effet.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 123 Vieillissement normal", "https://www.cneg-geriatrie.fr"), saisie=unique("+Rigidité du collagène", "Dissolution de l’élastine en eau", "Croissance du muscle", "Fluidité des membranes")))
C(Carte("v71-123-06", "123-06", "sante-publique", "Une inégalité devant la mort", "unique", 2,
    "À 35 ans, un cadre vit plus longtemps qu’un ouvrier : de combien ?",
    ["≈ 6 ans"],
    ["Données de l’Insee", "Écart moindre chez la femme"],
    "Écart",
    "Il est d’environ trois ans chez les femmes.",
    ("Insee · Bilan démographique annuel", "https://www.insee.fr"), saisie=unique("+≈ 6 ans", "≈ 6 mois", "≈ 15 ans", "≈ 25 ans")))
C(Carte("v71-123-07", "123-18", "sante-publique", "Le lit trop grand", "unique", 1,
    "Quel événement familial isole soudain un couple âgé réduit à un ?",
    ["Veuvage"],
    ["Surmortalité la première année", "Dépression"],
    "Événement",
    "Il touche surtout les femmes après 75 ans.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 123 Vieillissement normal", "https://www.cneg-geriatrie.fr"), saisie=unique("+Veuvage", "Retraite progressive", "Naissance d’un petit-fils", "Déménagement choisi")))
C(Carte("v71-123-08", "123-12", "mecanismes", "Des artères comme des tuyaux", "unique", 2,
    "170/65 chez une femme de 82 ans : quelle modification artérielle l’explique ?",
    ["Rigidité des grosses artères"],
    ["Pression pulsée élevée", "Onde réfléchie précoce"],
    "Cause",
    "Une diastolique trop basse limite le traitement.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 123 Vieillissement normal", "https://www.cneg-geriatrie.fr"), saisie=unique("+Rigidité des grosses artères", "Rétrécissement des artères rénales", "Dilatation des petites veines", "Spasme des artérioles")))
C(Carte("v71-123-09", "123-04", "sante-publique", "Le même âge, deux vies", "unique", 2,
    "Pourquoi l’âge civil ne suffit-il pas à définir la vieillesse ?",
    ["État fonctionnel très variable"],
    ["Autonomie", "Fragilité"],
    "Raison",
    "C’est pourquoi on évalue la fragilité, pas seulement les années.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 123 Vieillissement normal", "https://www.cneg-geriatrie.fr"), saisie=unique("+État fonctionnel très variable", "Date de naissance souvent inconnue", "Retraite trop tardive", "Espérance de vie identique pour tous")))
C(Carte("v71-123-10", "123-04", "sante-publique", "Quand vient le gériatre", "unique", 2,
    "À partir de quel âge parle-t-on souvent de population gériatrique ?",
    ["Plus de 75 ans"],
    ["Polypathologie", "Service spécialisé"],
    "Âge",
    "L’OMS retient un seuil plus bas pour la « personne âgée ».",
    ("Collège national des enseignants de gériatrie · Référentiel, item 123 Vieillissement normal", "https://www.cneg-geriatrie.fr"), saisie=unique("+Plus de 75 ans", "Plus de 50 ans", "Plus de 95 ans", "Plus de 55 ans")))
C(Carte("v71-123-11", "123-05", "sante-publique", "Moins de berceaux", "unique", 2,
    "Vieillissement démographique : quel phénomène y contribue par le bas ?",
    ["La baisse de la natalité"],
    ["Base étroite", "Fécondité"],
    "Phénomène",
    "L’allongement de la vie agit par le haut.",
    ("Insee · Bilan démographique annuel", "https://www.insee.fr"), saisie=unique("+La baisse de la natalité", "La hausse des mariages", "L’immigration des jeunes", "La baisse du chômage")))
C(Carte("v71-123-12", "123-05", "sante-publique", "La vague de l’après-guerre", "unique", 2,
    "Pyramide des âges française : quelle génération arrive aux grands âges ?",
    ["Les baby-boomers"],
    ["Nés entre 1946 et 1973", "Dépendance"],
    "Génération",
    "La part des plus de 75 ans va donc croître.",
    ("Insee · Bilan démographique annuel", "https://www.insee.fr"), saisie=unique("+Les baby-boomers", "Les générations creuses de 1915", "Les milléniaux", "La génération Z")))
