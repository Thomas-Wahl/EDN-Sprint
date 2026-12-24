"""Item 52 · Strabisme et amblyopie de l’enfant."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

COUF = ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr")
HAS = ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr")

LOT = Lot(items=[52], theme={52: "ophtalmo"}, icone={52: "eye"}, etiquette={52: "Strabisme"})
C = LOT.cartes.append

C(Carte("strab-binoc", "52-01", "mecanismes", "Développement de la vision binoculaire", "order", 3,
    "Classe les étapes du développement visuel de l’enfant.",
    ["Fixation vers 1 mois, poursuite, vision binoculaire vers 4-6 mois, maturation jusqu’à 6-8 ans"],
    ["Période sensible", "Plasticité"],
    "Développement",
    "À la naissance, l’acuité visuelle est très faible. Le réflexe de fixation apparaît vers 1 mois, la poursuite oculaire ensuite ; la vision binoculaire et la coordination des deux yeux s’installent vers 4 à 6 mois (un strabisme intermittent avant 4 mois peut être physiologique). L’acuité et la vision binoculaire continuent de maturer pendant la période sensible, jusqu’à environ 6 à 8 ans : une amblyopie n’est récupérable que pendant cette période, d’où l’urgence du dépistage.",
    COUF, saisie=ordre("Fixation vers 1 mois", "Poursuite oculaire", "Vision binoculaire vers 4-6 mois", "Fin de la période sensible vers 6-8 ans")))
C(Carte("strab-depistage", "52-02", "prises-en-charge", "Dépistage aux examens obligatoires", "multi", 1,
    "Tests de dépistage d’un strabisme chez un nourrisson ?",
    ["Reflets cornéens, test de l’écran, poursuite, lueur pupillaire"],
    ["Examens du 9e et 24e mois", "Leucocorie"],
    "Dépistage",
    "Les examens obligatoires (8e jour, 9e et 24e mois notamment) comportent un dépistage visuel : interrogatoire des parents (l’enfant louche-t-il ?), inspection, reflets cornéens (centrés et symétriques à la lampe), lueur pupillaire (recherche d’une leucocorie), test de l’écran (cover test), poursuite oculaire, réaction à l’occlusion alternée de chaque œil (un enfant qui refuse l’occlusion du bon œil est suspect d’amblyopie). Dès 2,5-3 ans : mesure de l’acuité visuelle par images, test de vision stéréoscopique (Lang).",
    HAS, saisie=multiple("+Reflets cornéens", "+Test de l’écran", "+Lueur pupillaire", "+Réaction à l’occlusion alternée", "Mesure de la pression intraoculaire", "Champ visuel automatisé")))
C(Carte("strab-depistage-age", "52-02", "seuils", "Strabisme physiologique ou non", "sort", 2,
    "Range chaque situation : avis ophtalmologique ou simple surveillance ?",
    ["Strabisme constant ou après 4 mois : avis ; intermittent avant 4 mois : surveillance"],
    ["4 mois", "Pseudo-strabisme"],
    "Âge",
    "Un strabisme intermittent avant 4 mois peut être physiologique (vision binoculaire non encore établie). Tout strabisme constant, quel que soit l’âge, ou persistant après 4 mois, impose un avis ophtalmologique. Le pseudo-strabisme (épicanthus du nourrisson, racine du nez large) donne une impression de strabisme avec des reflets cornéens symétriques. Une leucocorie impose un avis en urgence (rétinoblastome, cataracte).",
    COUF, saisie=tri("Avis ophtalmologique", "Surveillance simple", a=["Strabisme constant à 2 mois", "Strabisme intermittent à 6 mois", "Leucocorie"], b=["Strabisme intermittent à 2 mois", "Épicanthus avec reflets symétriques"])))
C(Carte("strab-risque", "52-02", "etiologies", "Enfants à risque d’amblyopie", "multi", 2,
    "Facteurs de risque justifiant un examen ophtalmologique précoce ?",
    ["Prématurité, antécédents familiaux de strabisme ou d’amétropie forte, anomalie neurologique, trisomie 21"],
    ["Examen systématique", "Réfraction"],
    "Facteurs de risque",
    "Un examen ophtalmologique systématique, avec réfraction sous cycloplégie, est recommandé chez les enfants à risque : prématurité et petit poids de naissance, antécédents familiaux de strabisme ou d’amétropie forte, souffrance néonatale ou anomalie neurologique (infirmité motrice cérébrale), anomalies chromosomiques (trisomie 21), craniosténose, infections congénitales, exposition à certaines toxiques in utero.",
    HAS, saisie=multiple("+Prématurité", "+Strabisme chez un parent", "+Trisomie 21", "+Anomalie neurologique", "Allaitement maternel", "Rhinopharyngites répétées")))
C(Carte("strab-examen", "52-03", "imagerie", "Examen ophtalmologique d’un strabisme", "multi", 2,
    "Éléments de l’examen ophtalmologique d’un enfant strabique ?",
    ["Acuité visuelle, réfraction sous cycloplégie, test de l’écran, oculomotricité, fond d’œil"],
    ["Cyclopentolate", "Skiascopie"],
    "Examen",
    "Examen spécialisé : mesure de l’acuité visuelle adaptée à l’âge (de près et de loin, chaque œil séparément), réfraction objective sous cycloplégie (cyclopentolate ou atropine, skiascopie ou réfractomètre) à la recherche d’une hypermétropie, d’un astigmatisme ou d’une anisométropie, test de l’écran (déviation manifeste ou latente), étude de l’oculomotricité (paralysie), examen du segment antérieur et fond d’œil dilaté systématique (cause organique).",
    COUF, saisie=multiple("+Réfraction sous cycloplégie", "+Fond d’œil dilaté", "+Étude de l’oculomotricité", "+Acuité visuelle de chaque œil", "IRM cérébrale", "Électrorétinogramme")))
C(Carte("strab-amblyopie", "52-04", "etiologies", "Causes d’amblyopie", "match", 2,
    "Associe chaque situation au type d’amblyopie.",
    ["Strabisme : amblyopie strabique ; anisométropie : réfractive ; cataracte congénitale : privation"],
    ["Fonctionnelle", "Organique"],
    "Amblyopie",
    "L’amblyopie est une baisse d’acuité visuelle uni- ou bilatérale, par défaut de développement visuel pendant la période sensible. Causes fonctionnelles : strabique (l’œil dévié est neutralisé), anisométropique (différence de réfraction entre les deux yeux), amétropies bilatérales fortes (hypermétropie, astigmatisme). Amblyopie de privation (organique) : obstacle sur l’axe visuel, comme une cataracte congénitale, un ptosis complet, une opacité cornéenne, une hémorragie du vitré : traitement urgent de la cause.",
    COUF, saisie=appariement(("Ésotropie de l’œil droit", "Amblyopie strabique"), ("Hypermétropie forte d’un seul œil", "Amblyopie anisométropique"), ("Cataracte congénitale unilatérale", "Amblyopie de privation"), ("Ptosis congénital complet", "Amblyopie de privation par occlusion"))))
C(Carte("strab-causes", "52-05", "etiologies", "Causes de strabisme de l’enfant", "sort", 2,
    "Range chaque cause de strabisme : fonctionnelle ou organique ?",
    ["Fonctionnelle : accommodatif, ésotropie précoce ; organique : rétinoblastome, cataracte, paralysie du VI"],
    ["Fond d’œil", "Hypermétropie"],
    "Causes",
    "La grande majorité des strabismes de l’enfant sont fonctionnels : ésotropie précoce idiopathique, strabisme accommodatif lié à une hypermétropie (corrigé par les lunettes), strabisme divergent intermittent. Il faut toujours éliminer une cause organique : rétinoblastome, cataracte, toxoplasmose ou autre lésion maculaire, malformation, paralysie oculomotrice (paralysie du VI d’une hypertension intracrânienne, tumeur cérébrale), atteinte neurologique.",
    COUF, saisie=tri("Fonctionnelle", "Organique", a=["Strabisme accommodatif de l’hypermétrope", "Ésotropie précoce idiopathique", "Strabisme divergent intermittent"], b=["Rétinoblastome", "Cataracte congénitale", "Paralysie du VI par hypertension intracrânienne"])))
C(Carte("strab-raisonnement", "52-06", "prises-en-charge", "Raisonnement devant un strabisme", "truefalse", 2,
    "Conduite devant un strabisme de l’enfant : vrai ou faux ?",
    ["Fond d’œil systématique ; strabisme aigu avec diplopie : imagerie urgente ; traiter l’amblyopie d’abord"],
    ["Correction optique totale", "Occlusion"],
    "Raisonnement",
    "Devant un strabisme : toujours rechercher une cause organique (fond d’œil systématique ; leucocorie : rétinoblastome jusqu’à preuve du contraire). Un strabisme d’apparition brutale chez un enfant plus grand, avec diplopie, céphalées, vomissements ou paralysie oculomotrice, impose une imagerie cérébrale urgente. Strabisme fonctionnel : correction optique totale de l’amétropie, traitement de l’amblyopie (occlusion du bon œil, pénalisation par atropine), puis éventuellement chirurgie à visée fonctionnelle ou esthétique. On n’attend jamais que l’enfant « grandisse ».",
    COUF, saisie=vrai_faux("V Le fond d’œil est systématique | Le fond d’œil est inutile", "V Un strabisme brutal avec diplopie impose une imagerie urgente | Un strabisme brutal avec diplopie se surveille", "F On attend 6 ans avant de traiter l’amblyopie | L’amblyopie se traite dès son dépistage", "V L’occlusion du bon œil traite l’amblyopie | L’occlusion de l’œil amblyope traite l’amblyopie")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "strab-amblyopie": "edn-052-04-v54",
    "strab-causes": "edn-052-05-v54"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("strab-v-age", "052-02", "seuils", "Dépistage du strabisme", "single", 5,
    "Âge après lequel un strabisme même intermittent impose un avis ophtalmologique ?",
    ["4 mois"],
    ["Nourrisson", "Physiologique", "Alignement"],
    "Avant, c’est banal",
    "Un strabisme intermittent est fréquent et banal avant 4 mois. Un strabisme constant à tout âge, ou persistant après 4 mois, impose un avis ophtalmologique. Facteurs de risque justifiant un examen précoce : prématurité, antécédents familiaux, anomalie neurologique.",
    HAS, saisie=unique("+4 mois", "1 mois", "12 mois", "3 ans")))
C(Carte("strab-v-lueur", "052-02", "signes", "Leucocorie", "single", 6,
    "Lueur pupillaire blanche chez un enfant strabique : diagnostic à éliminer ?",
    ["Rétinoblastome"],
    ["Leucocorie", "Fond d’œil", "Urgence"],
    "Tumeur",
    "Une leucocorie (reflet pupillaire blanc) doit faire éliminer en urgence un rétinoblastome (fond d’œil sous dilatation), puis une cataracte congénitale. Tout strabisme de l’enfant impose un fond d’œil pour rechercher une cause organique.",
    COUF, saisie=unique("+Rétinoblastome", "Amblyopie fonctionnelle", "Hypermétropie forte", "Conjonctivite")))
C(Carte("strab-v-depist-vf", "052-02", "signes", "Repérage précoce du strabisme", "truefalse", 6,
    "Dépistage d’un strabisme chez le nourrisson : vrai ou faux ?",
    ["Avis précoce, reflets, écran"],
    ["Âge", "Lampe", "Cache"],
    "Repérer tôt",
    "Le dépistage est possible dès les premiers mois : reflets cornéens (centrés et symétriques normalement), test de l’écran, poursuite, lueur pupillaire. Un strabisme constant, même à 2 mois, justifie un avis ophtalmologique.",
    HAS, saisie=vrai_faux("V Un strabisme permanent à 2 mois justifie un avis | Un strabisme permanent à 2 mois justifie une surveillance",
                          "V Les reflets cornéens normaux sont centrés et symétriques | Les reflets cornéens normaux sont décentrés",
                          "F Un nourrisson est trop jeune pour être dépisté | Le dépistage est possible dès les premiers mois")))
C(Carte("strab-v-aigu", "052-06", "imagerie", "Strabisme aigu de l’enfant", "single", 6,
    "Strabisme aigu avec diplopie chez un enfant : examen urgent ?",
    ["IRM cérébrale"],
    ["Paralysie", "Hypertension intracrânienne", "Tumeur"],
    "Organique",
    "Raisonnement : strabisme d’apparition aiguë, avec diplopie, paralysie oculomotrice ou signe neurologique : cause organique à rechercher en urgence (IRM cérébrale : tumeur, hypertension intracrânienne). Strabisme progressif : fond d’œil, réfraction sous cycloplégie, traitement de l’amblyopie.",
    COUF, saisie=unique("+IRM cérébrale", "Réfraction sous cycloplégie", "Orthoptie différée", "Lunettes d’essai")))
C(Carte("strab-v-cyclo", "052-03", "prises-en-charge", "Examen d’un enfant strabique", "single", 6,
    "Mesure fiable de l’amétropie chez un enfant strabique ?",
    ["Skiascopie sous cycloplégie"],
    ["Accommodation", "Cyclopentolate", "Hypermétropie latente"],
    "Paralyser la mise au point",
    "L’accommodation de l’enfant masque son hypermétropie : la réfraction se mesure sous cycloplégie (cyclopentolate, atropine) par skiascopie ou réfractomètre. Examen complet : acuité, test de l’écran, oculomotricité, fond d’œil.",
    COUF, saisie=unique("+Skiascopie sous cycloplégie", "Autoréfractomètre", "Test de l’écran", "Échelle de Monoyer")))
C(Carte("strab-v-amblyo", "052-04", "etiologies", "Causes d’amblyopie", "truefalse", 6,
    "Causes d’amblyopie : vrai ou faux ?",
    ["Strabisme, anisométropie, privation"],
    ["Déviation", "Inégalité", "Obstacle"],
    "Trois mécanismes",
    "Amblyopie : baisse d’acuité par défaut de développement visuel. Causes : strabisme (amblyopie strabique), anisométropie ou amétropie forte (réfractive), obstacle sur l’axe visuel (cataracte congénitale, ptosis : amblyopie de privation). Traitement précoce : correction optique et occlusion du bon œil.",
    COUF, saisie=vrai_faux("V Une anisométropie peut causer une amblyopie | Une anisométropie protège de l’amblyopie",
                           "V Une cataracte congénitale cause une amblyopie de privation | Une cataracte congénitale cause une amblyopie réfractive",
                           "F On occlut l’œil amblyope pour le traiter | On occlut le bon œil pour traiter l’amblyopie")))
C(Carte("strab-v-cause", "052-05", "etiologies", "Causes de strabisme", "single", 6,
    "Ésotropie apparue vers {2-3} ans, corrigée par les lunettes : type ?",
    ["Strabisme accommodatif"],
    ["Hypermétropie", "Verres", "Convergence"],
    "Fonctionnel",
    "Causes fonctionnelles : strabisme accommodatif (hypermétropie, vers 2-3 ans, corrigé par les lunettes), ésotropie précoce (avant 6 mois). Causes organiques à éliminer : rétinoblastome, cataracte, paralysie oculomotrice, tumeur cérébrale.",
    COUF, saisie=unique("+Strabisme accommodatif", "Ésotropie précoce", "Paralysie du VI", "Rétinoblastome")))
C(Carte("strab-w-dep-ecran", "052-02", "signes", "Dépistage du strabisme", "single", 6,
    "Test de l’écran : mouvement de l’œil découvert vers l’extérieur. Signification ?",
    ["Strabisme convergent"],
    ["Refixation", "Déviation", "Occlusion"],
    "Sens de la correction",
    "Au test de l’écran unilatéral, si l’œil non masqué bouge pour reprendre la fixation, il était dévié : un mouvement vers l’extérieur signe une ésotropie (strabisme convergent), vers l’intérieur une exotropie.",
    COUF, saisie=unique("+Strabisme convergent", "Strabisme divergent", "Vision normale", "Paralysie du III")))
C(Carte("strab-w-dep-amblyo", "052-02", "complications", "Risque d’amblyopie", "single", 6,
    "Strabisme unilatéral constant non traité chez le jeune enfant : risque principal ?",
    ["Amblyopie"],
    ["Neutralisation", "Œil dévié", "Période sensible"],
    "Baisse d’acuité fonctionnelle",
    "Un strabisme unilatéral constant entraîne une neutralisation de l’œil dévié et une amblyopie, réversible si elle est traitée tôt (occlusion de l’œil sain) pendant la période sensible du développement visuel.",
    COUF, saisie=unique("+Amblyopie", "Glaucome", "Décollement de rétine", "Cataracte acquise de l’enfant")))
C(Carte("strab-w-dep-reflets", "052-02", "signes", "Dépistage du strabisme", "single", 6,
    "Reflets cornéens d’une lampe asymétriques chez un nourrisson : interprétation ?",
    ["Strabisme suspect"],
    ["Hirschberg", "Lumière", "Centrage"],
    "Défaut de parallélisme",
    "Le test des reflets cornéens (Hirschberg) : des reflets non centrés de façon symétrique font suspecter un strabisme ; un épicanthus peut donner un faux strabisme avec des reflets symétriques.",
    HAS, saisie=unique("+Strabisme suspect", "Examen normal", "Myopie forte", "Épicanthus")))
C(Carte("strab-w-rais-fo", "052-06", "imagerie", "Strabisme de l’enfant", "single", 6,
    "Strabisme de l’enfant : examen systématique pour éliminer une cause organique ?",
    ["Fond d’œil"],
    ["Rétine", "Tumeur", "Dilatation"],
    "Cause organique",
    "Tout strabisme de l’enfant impose un fond d’œil (rétinoblastome, cataracte, lésion rétinienne) et une réfraction sous cycloplégie ; un strabisme aigu avec diplopie fait rechercher une cause neurologique (IRM).",
    COUF, saisie=unique("+Fond d’œil", "Champ visuel", "Électrorétinogramme", "Angiographie à la fluorescéine")))
C(Carte("strab-w-exam-cyclo", "052-03", "methodologie", "Examen de l’enfant strabique", "single", 6,
    "Pourquoi mesurer la réfraction sous cycloplégie chez l’enfant ?",
    ["Supprimer l’accommodation"],
    ["Hypermétropie", "Collyre", "Atropine"],
    "Mesure réelle",
    "La cycloplégie (cyclopentolate, atropine) paralyse l’accommodation et révèle l’hypermétropie latente, cause fréquente de strabisme accommodatif.",
    COUF, saisie=unique("+Supprimer l’accommodation", "Dilater pour le confort", "Mesurer la pression", "Anesthésier la cornée")))
C(Carte("strab-w-amblyo-aniso", "052-04", "etiologies", "Causes d’amblyopie", "single", 6,
    "Enfant sans strabisme, hypermétropie forte d’un seul œil : type d’amblyopie ?",
    ["Amblyopie anisométropique"],
    ["Différence", "Réfraction", "Deux yeux"],
    "Asymétrie réfractive",
    "Causes d’amblyopie : strabisme, anisométropie (différence de réfraction entre les deux yeux), privation (cataracte congénitale, ptosis, opacité cornéenne).",
    COUF, saisie=unique("+Amblyopie anisométropique", "Amblyopie strabique", "Amblyopie de privation", "Amblyopie toxique")))
C(Carte("strab-w-cause-paral", "052-05", "etiologies", "Causes de strabisme", "single", 6,
    "Strabisme convergent aigu, diplopie et céphalées chez un enfant : cause ?",
    ["Paralysie du VI"],
    ["Hypertension intracrânienne", "Abduction", "Neurologique"],
    "Cause organique",
    "Un strabisme convergent aigu avec diplopie évoque une paralysie du VI, parfois révélatrice d’une hypertension intracrânienne (tumeur) : IRM cérébrale en urgence.",
    COUF, saisie=unique("+Paralysie du VI", "Strabisme accommodatif", "Ésotropie précoce", "Pseudo-strabisme par épicanthus")))
C(Carte("strab-w-binoc-age", "052-01", "mecanismes", "Développement visuel", "single", 6,
    "Âge habituel de mise en place de la vision binoculaire ?",
    ["4 à 6 mois"],
    ["Fusion", "Relief", "Nourrisson"],
    "Développement",
    "La fixation apparaît vers 1 mois, la poursuite vers 2-3 mois, la vision binoculaire vers 4-6 mois ; la maturation se poursuit jusqu’à 6-8 ans (période sensible de l’amblyopie).",
    COUF, saisie=unique("+4 à 6 mois", "Naissance", "2 ans", "6 ans")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("strab-x-dp1", "052-02", "methodologie", "Dépistage visuel de l’enfant", "match", 5,
    "Associez l’âge au test de dépistage visuel adapté.",
    ["Nourrisson : reflets cornéens", "Dès 2,5-3 ans : acuité par images", "Enfant : vision stéréoscopique"],
    ["Âge", "Examens obligatoires", "Carnet"],
    "Calendrier",
    "Les examens obligatoires de l’enfant comportent un dépistage visuel : reflets cornéens, test de l’écran et lueur pupillaire chez le nourrisson ; dès 2,5-3 ans, mesure de l’acuité visuelle par images et test de vision stéréoscopique.",
    HAS, saisie=appariement(("Nourrisson", "Reflets cornéens et test de l’écran"), ("Dès 2,5-3 ans", "Acuité visuelle par images"), ("Enfant d’âge préscolaire", "Test de vision stéréoscopique"))))
C(Carte("strab-x-dp2", "052-02", "mecanismes", "Amblyopie strabique", "truefalse", 5,
    "Strabisme et amblyopie : vrai ou faux ?",
    ["Vrai"],
    ["Cerveau", "Période sensible", "Œil dévié"],
    "Neutralisation",
    "Un strabisme unilatéral constant entraîne une neutralisation de l’œil dévié pendant la période sensible du développement visuel, d’où l’amblyopie. Avant 4 mois, la vision binoculaire non encore établie explique un strabisme intermittent physiologique.",
    COUF, saisie=vrai_faux("V L’œil dévié est neutralisé par le cerveau | L’œil fixateur est neutralisé par le cerveau",
                          "V Le risque est maximal pendant la période sensible | Le risque est maximal à l’âge adulte",
                          "V Un strabisme alternant protège mieux de l’amblyopie | Un strabisme alternant expose davantage à l’amblyopie")))
C(Carte("strab-x-dp3", "052-02", "imagerie", "Fond d’œil du strabisme", "single", 5,
    "Strabisme récent de l’enfant : examen recherchant une cause organique ?",
    ["Fond d’œil"],
    ["Rétine", "Tumeur", "Dilatation"],
    "Organique",
    "Tout strabisme de l’enfant impose un examen ophtalmologique avec fond d’œil (rétinoblastome, cataracte, anomalie rétinienne) et réfraction sous cycloplégique.",
    COUF, saisie=unique("+Fond d’œil", "Électroencéphalogramme", "Radiographie des orbites", "Audiogramme tonal")))
C(Carte("strab-x-dp4", "052-02", "signes", "Test de l’écran", "single", 5,
    "Test de l’écran : sens du test positif ?",
    ["Œil découvert qui bouge"],
    ["Masquer", "Fixation", "Déviation"],
    "Cover test",
    "Test de l’écran : on masque un œil ; si l’œil non masqué bouge pour reprendre la fixation, il était dévié : strabisme manifeste.",
    COUF, saisie=unique("+Œil découvert qui bouge", "Pupille qui se dilate", "Larmoiement à l’occlusion", "Clignement réflexe à la lumière")))
C(Carte("strab-x-dp5", "052-02", "etiologies", "Risque d’amblyopie", "multi", 5,
    "Nourrisson : contextes imposant un bilan ophtalmologique précoce ?",
    ["Prématurité", "Antécédents familiaux de strabisme", "Exposition toxique in utero", "Anomalie chromosomique"],
    ["Naissance", "Famille", "Grossesse"],
    "Terrain",
    "Facteurs de risque justifiant un examen précoce : prématurité, petit poids de naissance, antécédents familiaux de strabisme ou d’amétropie forte, anomalies chromosomiques, souffrance cérébrale, exposition à certains toxiques in utero.",
    HAS, saisie=multiple("+Prématurité", "+Antécédents familiaux de strabisme", "+Exposition toxique in utero", "+Anomalie chromosomique", "Allaitement maternel", "Rang de naissance")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("strab-s-ex1", "052-03", "signes", "Strabisme accommodatif", "single", 5,
    "Strabisme convergent de l’enfant : amétropie souvent en cause ?",
    ["Hypermétropie"],
    ["Accommodation", "Cycloplégie", "Lunettes"],
    "Examen",
    "Examen d’un enfant strabique : acuité visuelle, réfraction sous cycloplégie (révèle l’hypermétropie latente, cause fréquente de strabisme accommodatif), examen de l’oculomotricité, du segment antérieur et du fond d’œil (éliminer une cause organique : rétinoblastome, cataracte).",
    COUF, saisie=unique("+Hypermétropie", "Myopie", "Presbytie", "Astigmatisme")))
C(Carte("strab-s-ex2", "052-03", "imagerie", "Fond d’œil", "single", 5,
    "Strabisme de l’enfant : pourquoi le fond d’œil est-il systématique ?",
    ["Éliminer une cause organique"],
    ["Rétinoblastome", "Leucocorie", "Tumeur"],
    "Examen",
    "Tout strabisme de l’enfant impose un examen du fond d’œil pour éliminer une cause organique (rétinoblastome, cataracte, lésion maculaire).",
    COUF, saisie=unique("+Éliminer une cause organique", "Mesurer la pression oculaire", "Évaluer la convergence", "Dépister un daltonisme")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("strab-j-cau1", "052-05", "etiologies", "Strabisme : cause organique", "single", 5,
    "Strabisme de l’enfant avec leucocorie : cause à éliminer d’urgence ?",
    ["Rétinoblastome"],
    ["Fond d’œil", "Reflet pupillaire"],
    "Étiologie",
    "La plupart des strabismes de l’enfant sont fonctionnels (accommodatif, ésotropie précoce), mais tout strabisme impose un fond d’œil : rétinoblastome, cataracte congénitale, toxoplasmose rétinienne ; strabisme aigu avec diplopie : paralysie oculomotrice, IRM en urgence.",
    COUF, saisie=unique("+Rétinoblastome", "Hypermétropie", "Amblyopie fonctionnelle", "Conjonctivite allergique")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("strab-g-bin1", "052-01", "mecanismes", "Vision binoculaire : amblyopie", "single", 6,
    "Strabisme de l’enfant non traité : conséquence sur l’œil dévié ?",
    ["Amblyopie fonctionnelle"],
    ["Neutralisation", "Plasticité"],
    "Mécanisme",
    "La vision binoculaire se met en place vers 4-6 mois et mûrit jusqu’à 6-8 ans (période de plasticité) ; un strabisme entraîne une neutralisation de l’image de l’œil dévié, d’où amblyopie, traitée par correction optique et occlusion.",
    COUF, saisie=unique("+Amblyopie fonctionnelle", "Cataracte congénitale", "Décollement de rétine", "Glaucome congénital")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("strab-d-rais1", "052-06", "prises-en-charge", "Leucocorie et strabisme", "single", 4,
    "Strabisme avec reflet pupillaire blanc chez un nourrisson : diagnostic à éliminer ?",
    ["Rétinoblastome"],
    ["Fond d’œil", "Leucocorie"],
    "Urgence",
    "Strabisme de l’enfant : fond d’œil systématique (rétinoblastome jusqu’à preuve du contraire en cas de leucocorie), réfraction sous cycloplégie ; strabisme aigu ou paralysie oculomotrice : cause organique à rechercher en urgence. Traitement : correction optique totale, traitement de l’amblyopie (occlusion, pénalisation par atropine), puis chirurgie éventuelle.",
    COUF, saisie=unique("+Rétinoblastome", "Cataracte sénile", "Conjonctivite allergique", "Chalazion")))
C(Carte("strab-d-rais2", "052-06", "prises-en-charge", "Ordre du traitement", "order", 5,
    "Ordonne la prise en charge d’un strabisme avec amblyopie.",
    ["Correction optique, amblyopie, chirurgie"],
    ["Étapes", "Lunettes"],
    "Séquence",
    "Correction optique totale de l’amétropie, traitement de l’amblyopie (occlusion, pénalisation par atropine), puis éventuellement chirurgie.",
    COUF, saisie=ordre("Correction optique totale", "Traitement de l’amblyopie", "Chirurgie éventuelle")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("strab-t-ambl1", "052-04", "etiologies", "Causes d’amblyopie", "match", 4,
    "Amblyopie : mécanisme ?",
    ["Appariement"],
    ["Période sensible", "Fonctionnelle"],
    "Causes",
    "Amblyopie : baisse d’acuité par défaut de développement visuel pendant la période sensible. Causes fonctionnelles : strabisme (l’œil dévié est neutralisé), anisométropie (différence de réfraction entre les deux yeux), amétropies bilatérales fortes. Organique : cataracte congénitale, ptosis.",
    COUF, saisie=appariement(("Strabisme", "Œil dévié neutralisé"), ("Anisométropie", "Réfraction asymétrique"), ("Cataracte congénitale", "Privation visuelle"))))

# --- couverture 2026-12 (vague 23) ---
C(Carte("strab-p-exa1", "052-03", "imagerie", "Examen d’un enfant strabique", "multiple", 3,
    "Strabisme de l’enfant : examen ophtalmologique complet ?",
    ["Réfraction sous cycloplégie", "Fond d’œil", "Examen du segment antérieur"],
    ["Vision", "Enfant"],
    "Examen",
    "Tout strabisme impose un examen spécialisé complet : acuité, réfraction sous cycloplégique (révèle l’hypermétropie latente), examen du segment antérieur et fond d’œil (éliminer un rétinoblastome, une cataracte), étude de la déviation et de l’oculomotricité.",
    COUF, saisie=multiple("+Réfraction sous cycloplégie", "+Fond d’œil", "+Examen du segment antérieur", "IRM cérébrale de principe", "Électrorétinogramme")))
C(Carte("strab-p-exa2", "052-03", "maladies", "Strabisme et fond d’œil", "unique", 4,
    "Strabisme de l’enfant : diagnostic grave à éliminer au fond d’œil ?",
    ["Rétinoblastome"],
    ["Vision", "Tumeur"],
    "Gravité",
    "Le fond d’œil fait partie de l’examen de tout strabisme : il élimine un rétinoblastome (leucocorie) ou une autre cause organique de baisse visuelle.",
    COUF, saisie=unique("+Rétinoblastome", "Conjonctivite allergique", "Chalazion", "Dacryocystite")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("strab-q2-fo1", "052-05", "etiologies", "Strabisme de l’enfant : causes", "truefalse", 3,
    "Strabisme de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Déviation"],
    "Causes",
    "La grande majorité des strabismes de l’enfant sont fonctionnels (souvent accommodatifs, corrigés par les lunettes), mais tout strabisme impose un fond d’œil : rétinoblastome, cataracte, autre lésion maculaire. Strabisme paralytique aigu : IRM cérébrale en urgence (tumeur cérébrale, HTIC).",
    COUF, saisie=vrai_faux("V Fond d’œil devant tout strabisme | Fond d’œil si strabisme > 6 ans", "V Majorité fonctionnelle | Majorité tumorale", "V Paralytique aigu : IRM urgente | Paralytique aigu : lunettes et attente")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("strab-u2-bin1", "052-01", "mecanismes", "Vision binoculaire de l’enfant", "truefalse", 3,
    "Développement de la vision binoculaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nourrisson", "Amblyopie"],
    "Période sensible",
    "À la naissance, l’acuité visuelle est très faible ; la fixation et la coordination des deux yeux s’installent vers 4 à 6 mois. Un strabisme intermittent avant 4 mois peut être physiologique ; au-delà, tout strabisme doit être exploré. Un strabisme entraîne une neutralisation de l’image de l’œil dévié, d’où une amblyopie, récupérable seulement pendant la période sensible (avant 6-8 ans), traitée par correction optique puis occlusion.",
    COUF, saisie=vrai_faux("V Coordination vers 4 à 6 mois | Coordination dès la naissance", "V Strabisme intermittent avant 4 mois possible | Strabisme intermittent à 1 an banal", "V Amblyopie récupérable dans l’enfance | Amblyopie récupérable chez l’adulte")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("strab-b3-amb1", "052-06", "prises-en-charge", "Strabisme : rééducation de l’amblyopie", "multiple", 2,
    "Amblyopie : moyens de rééducation ?",
    ["Occlusion de l’œil sain", "Pénalisation par atropine", "Correction optique totale"],
    ["Strabisme", "Enfant"],
    "Rééducation",
    "Strabisme : fond d’œil systématique (rétinoblastome jusqu’à preuve du contraire en cas de leucocorie) ; strabisme d’apparition aiguë ou paralysie oculomotrice : cause organique à rechercher en urgence (IRM). Prise en charge : correction optique totale, traitement de l’amblyopie (occlusion, pénalisation par atropine), puis éventuellement chirurgie.",
    COUF, saisie=multiple("+Occlusion de l’œil sain", "+Pénalisation par atropine", "+Correction optique totale", "Collyre myotique", "Exercices de convergence")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("strab-c3-fo1", "052-03", "signes", "Strabisme : causes organiques", "multiple", 2,
    "Strabisme de l’enfant : causes organiques à éliminer au fond d’œil ?",
    ["Rétinoblastome", "Cicatrice maculaire", "Cataracte congénitale"],
    ["Œil", "Enfant"],
    "Fond d’œil",
    "Examen d’un enfant strabique : acuité visuelle de chaque œil séparément, réfraction sous cycloplégie (révèle l’hypermétropie latente, d’un astigmatisme), oculomotricité, déviation manifeste ou latente, fond d’œil systématique pour éliminer une cause organique : rétinoblastome, cataracte, lésion maculaire (toxoplasmose).",
    COUF, saisie=multiple("+Rétinoblastome", "+Cicatrice maculaire", "+Cataracte congénitale", "Conjonctivite", "Orgelet")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("strab-g3-amb1", "052-06", "maladies", "Amblyopie : âge critique", "truefalse", 2,
    "Amblyopie de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vision", "Enfant"],
    "Amblyopie",
    "Amblyopie : baisse d’acuité d’un œil par défaut de développement visuel (strabisme, anisométropie, obstacle) ; traitement d’autant plus efficace qu’il est précoce (avant 6-7 ans, période de plasticité) : correction optique totale (cycloplégie) puis occlusion de l’œil sain.",
    COUF, saisie=vrai_faux("V Plus efficace si traitée tôt | Aussi efficace à l’âge adulte", "V Réfraction sous cycloplégie | Réfraction sans cycloplégique", "F Occlusion de l’œil amblyope | Occlusion de l’œil sain")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("strab-i3-ex1", "052-03", "signes", "Strabisme : examen", "multiple", 2,
    "Suspicion de strabisme : examen ophtalmologique ?",
    ["Réfraction sous cycloplégie", "Fond d’œil systématique", "Test de l’écran"],
    ["Enfant", "Œil"],
    "Examen",
    "Tout strabisme impose un examen spécialisé complet : acuité, réfraction sous cycloplégie (atropine ou cyclopentolate) qui révèle l’hypermétropie latente, un astigmatisme ou une anisométropie ; test de l’écran pour une déviation manifeste ; fond d’œil systématique pour éliminer une cause organique (rétinoblastome : leucocorie).",
    COUF, saisie=multiple("+Réfraction sous cycloplégie", "+Fond d’œil systématique", "+Test de l’écran", "Champ visuel automatisé", "Électrorétinogramme systématique")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("strab-m3-dg1", "052-06", "prises-en-charge", "Strabisme de l’enfant", "truefalse", 2,
    "Raisonnement devant un strabisme de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Enfant"],
    "Strabisme",
    "Tout strabisme impose un examen ophtalmologique avec fond d’œil : cause organique à rechercher (rétinoblastome jusqu’à preuve du contraire en cas de leucocorie, cataracte) ; strabisme d’apparition aiguë ou paralysie oculomotrice : IRM cérébrale en urgence ; amblyopie (baisse d’acuité d’un œil par défaut de développement visuel) : correction optique, occlusion ou pénalisation par atropine, puis éventuellement chirurgie à visée fonctionnelle.",
    COUF, saisie=vrai_faux("V Leucocorie : rétinoblastome à éliminer | Leucocorie : variante normale", "V Strabisme aigu : IRM cérébrale | Strabisme aigu : simple surveillance", "F Chirurgie avant le traitement de l’amblyopie | Traitement de l’amblyopie avant la chirurgie")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("strab-o3-rai1", "052-06", "prises-en-charge", "Strabisme de l’enfant : raisonnement", "truefalse", 2,
    "Strabisme de l’enfant : raisonnement diagnostique, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Enfant"],
    "Strabisme",
    "Devant un strabisme de l’enfant : éliminer une cause organique à rechercher en urgence (rétinoblastome : fond d’œil ; strabisme d’apparition aiguë : paralysie oculomotrice, hypertension intracrânienne) ; rechercher une amblyopie (baisse d’acuité d’un œil par défaut de développement visuel) ; réfraction sous cycloplégique et correction optique totale ; traitement de l’amblyopie par occlusion ou pénalisation par atropine, puis éventuellement chirurgie à visée fonctionnelle ou esthétique.",
    COUF, saisie=vrai_faux("V Fond d’œil indispensable | Fond d’œil inutile", "V Strabisme aigu : imagerie urgente | Strabisme aigu : surveillance simple", "F Chirurgie avant de traiter l’amblyopie | Amblyopie traitée avant chirurgie")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("strab-s3-aig1", "052-06", "prises-en-charge", "Strabisme aigu de l’enfant", "unique", 2,
    "Strabisme d’apparition aiguë chez l’enfant : conduite ?",
    ["Bilan en urgence d’une cause organique"],
    ["Œil", "Enfant"],
    "Conduite",
    "Raisonnement devant un strabisme de l’enfant : strabisme d’apparition aiguë, éliminer une cause organique à rechercher en urgence (tumeur, paralysie oculomotrice, rétinoblastome) ; dépister et traiter l’amblyopie (baisse d’acuité d’un œil par défaut de développement visuel) : correction optique, occlusion, puis éventuellement chirurgie à visée fonctionnelle.",
    COUF, saisie=unique("+Bilan en urgence d’une cause organique", "Surveillance simple pendant 6 mois", "Correction optique totale seule, sans autre bilan", "Occlusion de l’œil sain seule")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-052-01", "052-02", "mecanismes", "Strabisme", "unique", 4,
    "Amblyopie : à partir de quel âge la récupération devient-elle difficile ?",
    ["Après 6-8 ans"],
    ["Plasticité visuelle", "Dépistage avant l’école"],
    "Repère",
    "La plasticité corticale décroît : l’amblyopie se traite d’autant mieux qu’elle est vue avant 3-4 ans, difficilement après 6-8 ans.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Après 6-8 ans", "Après 18 ans", "Après 15 ans", "Après 25 ans")))
C(Carte("v70-052-02", "052-02", "prises-en-charge", "Strabisme", "unique", 4,
    "Traitement de référence de l’amblyopie unilatérale ?",
    ["Occlusion du bon œil"],
    ["Pansement sur la peau", "Correction optique d’abord"],
    "Prise en charge",
    "On corrige la réfraction puis on cache l’œil sain pour faire travailler l’œil amblyope.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Occlusion du bon œil", "Chirurgie d’emblée", "Occlusion de l’œil faible", "Collyre antibiotique")))
C(Carte("v70-052-03", "052-02", "mecanismes", "Strabisme", "unique", 5,
    "Collyre utilisé avant la mesure de réfraction chez l’enfant ?",
    ["Cyclopentolate"],
    ["Accommodation bloquée", "Pupille dilatée"],
    "Mécanisme",
    "L’accommodation fausse la réfraction de l’enfant : examen sous cyclopentolate ou atropine.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Cyclopentolate", "Timolol", "Latanoprost", "Fluorescéine")))
C(Carte("v70-052-04", "052-02", "signes", "Strabisme", "unique", 5,
    "Nourrisson qui pleure quand on cache un œil et pas l’autre : que suspecter ?",
    ["Amblyopie"],
    ["Défense à l’occlusion", "Asymétrie"],
    "Sémiologie",
    "La défense asymétrique à l’occlusion révèle que l’œil laissé libre voit mal.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Amblyopie", "Conjonctivite", "Daltonisme", "Astigmatisme")))
C(Carte("v70-052-05", "052-02", "signes", "Strabisme", "unique", 5,
    "Épicanthus donnant une fausse impression de strabisme : quel test tranche ?",
    ["Reflets cornéens"],
    ["Lampe devant l’enfant", "Éclat centré sur chaque pupille"],
    "Exploration",
    "Dans le pseudo-strabisme par épicanthus, les reflets sont symétriques et le test de l’écran est normal.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Reflets cornéens", "Test de Schirmer", "Test d’Ishihara", "Tonométrie")))
C(Carte("v70-052-06", "052-02", "signes", "Strabisme", "unique", 5,
    "Torticolis permanent d’un enfant qui disparaît œil fermé : quelle origine ?",
    ["Oculaire"],
    ["Paralysie du IV", "Compensation d’une diplopie"],
    "Sémiologie",
    "L’enfant incline la tête pour éviter la diplopie d’une paralysie du nerf trochléaire.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Oculaire", "Vestibulaire", "Osseuse", "Infectieuse")))
C(Carte("v70-052-07", "052-02", "sante-publique", "Strabisme", "unique", 4,
    "Examen ophtalmologique systématique recommandé en présence d’un parent amblyope : âge ?",
    ["Avant 1 an"],
    ["Strabisme familial", "Forte amétropie familiale"],
    "Repère",
    "Antécédent familial de strabisme ou d’amétropie forte, prématurité : examen spécialisé avec réfraction avant 1 an.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Avant 1 an", "Vers 6 ans", "À la puberté", "Aucun examen")))
C(Carte("v70-052-08", "052-04", "etiologies", "Amblyopie", "unique", 5,
    "Opacité cristallinienne bilatérale d’un nourrisson : pourquoi opérer vite ?",
    ["Amblyopie par privation"],
    ["Rétine non stimulée", "Avant 2-3 mois"],
    "Étiologie",
    "Une cataracte congénitale obturante doit être opérée dans les premières semaines pour éviter une amblyopie irréversible.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Amblyopie par privation", "Glaucome aigu", "Infection", "Rétinoblastome")))
C(Carte("v70-052-09", "052-04", "etiologies", "Amblyopie", "unique", 4,
    "Cause la plus fréquente d’amblyopie avec yeux droits ?",
    ["Anisométropie"],
    ["Différence de réfraction", "Aucun signe visible"],
    "Étiologie",
    "Quand un œil est beaucoup plus hypermétrope, son image floue est négligée : amblyopie sans strabisme.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Anisométropie", "Cataracte", "Daltonisme", "Rétinopathie")))
C(Carte("v70-052-10", "052-05", "maladies", "Strabisme", "unique", 5,
    "Strabisme convergent précoce à grand angle avant 6 mois : quel nom ?",
    ["Ésotropie infantile"],
    ["Nystagmus latent", "Fixation croisée"],
    "Diagnostic",
    "L’ésotropie infantile précoce est à grand angle, peu influencée par les lunettes, traitée par chirurgie ou toxine.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Ésotropie infantile", "Ésotropie accommodative", "Exotropie intermittente", "Pseudo-strabisme")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-052-11", "052-02", "seuils", "Amblyopie", "unique", 6,
    "Écart d’acuité entre les deux yeux qui définit une amblyopie : combien ?",
    ["2 dixièmes ou plus"],
    ["Après correction optique", "Test à l’âge verbal"],
    "Nombre",
    "Une différence d’au moins 2 lignes malgré la correction fait parler d’amblyopie.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+2 dixièmes ou plus", "1 dixième exactement", "5 dixièmes ou plus", "8 dixièmes ou plus")))
C(Carte("v70-052-12", "052-02", "prises-en-charge", "Dépistage visuel", "unique", 6,
    "Enfant dont un parent est strabique, sans signe : quand mesurer la réfraction ?",
    ["Vers 1 an"],
    ["Sous cycloplégique", "Groupe à risque"],
    "Délai",
    "Un antécédent familial de strabisme ou de forte amétropie justifie un examen à 12-15 mois.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Vers 1 an", "Vers 4 ans", "Vers 8 ans", "À la puberté")))
C(Carte("v70-052-13", "052-04", "sante-publique", "Amblyopie", "unique", 5,
    "Amblyopie : quelle fréquence dans la population ?",
    ["2 à 3 %"],
    ["Première cause de baisse visuelle de l’enfant", "Dépistage"],
    "Proportion",
    "Fréquente et réversible si elle est traitée tôt.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+2 à 3 %", "0,01 %", "10 à 15 %", "30 %")))
C(Carte("v70-052-14", "052-05", "maladies", "Strabisme de l’enfant", "unique", 7,
    "Œil qui n’abducte pas depuis la naissance, sans diplopie, fente rétrécie : quel syndrome ?",
    ["Syndrome de Duane"],
    ["Rétraction du globe en adduction", "Congénital"],
    "Diagnostic",
    "Le muscle droit latéral est innervé à tort par le III : rétraction du globe en adduction.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Syndrome de Duane", "Paralysie acquise du VI", "Myasthénie", "Syndrome de Horner")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-052-15", "052-01", "imagerie", "Vision binoculaire", "unique", 6,
    "Quel test explore la vision du relief chez l’enfant ?",
    ["Test de Lang"],
    ["Carte sans lunettes", "Dépistage de l’amblyopie"],
    "Exploration",
    "L’enfant montre ou suit les images en relief.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Test de Lang", "Test d’Ishihara", "Test de Schirmer", "Test d’Amsler")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-052-16", "052-04", "sante-publique", "Amblyopie", "unique", 6,
    "Amblyopie : à quel âge le traitement perd-il l’essentiel de son effet ?",
    ["Après 8 à 10 ans"],
    ["Période de plasticité cérébrale", "Dépister tôt"],
    "Repère",
    "L’occlusion de l’œil sain est le traitement de base.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Après 8 à 10 ans", "Après 6 mois", "Après 3 ans", "Après 20 ans")))
C(Carte("v70-052-17", "052-05", "signes", "Strabisme", "unique", 6,
    "Avant 6 mois, quel strabisme est physiologique ?",
    ["Intermittent"],
    ["Coordination immature", "Reflets cornéens"],
    "Sémiologie",
    "S’il est permanent, un avis est demandé sans attendre.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Intermittent", "Constant", "Divergent fixe", "Vertical")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-052-18", "052-02", "signes", "Strabisme", "unique", 7,
    "Strabisme divergent intermittent : quand apparaît-il surtout ?",
    ["Fatigue ou vision lointaine"],
    ["Œil fermé au soleil", "Exotropie"],
    "Sémiologie",
    "À distinguer d’une paralysie du III.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Fatigue ou vision lointaine", "Lecture prolongée", "Regard vers le bas", "Au réveil seulement")))
C(Carte("v70-052-19", "052-02", "prises-en-charge", "Strabisme", "unique", 7,
    "Strabisme accommodatif de l’enfant : quel traitement suffit parfois ?",
    ["Lunettes d’hypermétrope"],
    ["Port permanent", "Correction totale"],
    "Prise en charge",
    "Réfraction sous cycloplégie.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Lunettes d’hypermétrope", "Injection de corticoïde", "Lentilles teintées", "Jeux de console")))
C(Carte("v70-052-20", "052-02", "methodologie", "Strabisme", "unique", 7,
    "Bébé non verbal : quel test mesure l’acuité visuelle ?",
    ["Regard préférentiel"],
    ["Cartons à rayures", "Bébé-vision"],
    "Exploration",
    "Cartons de Teller.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Regard préférentiel", "Échelle de Monoyer", "Test d’Ishihara", "Champ visuel de Goldmann")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-052-21", "052-01", "signes", "Strabisme", "unique", 7,
    "Dépistage du strabisme à la lampe : que regarder ?",
    ["Reflet cornéen"],
    ["Symétrie sur les pupilles", "Test de Hirschberg"],
    "Sémiologie",
    "Puis test de l’écran.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Reflet cornéen", "Réflexe photomoteur consensuel", "Réflexe de clignement", "Réflexe oculocéphalique")))
C(Carte("v70-052-22", "052-02", "signes", "Strabisme", "unique", 7,
    "Strabisme : que dépister avec un prisme ou le test de Lang ?",
    ["Vision du relief"],
    ["Binocularité", "Enfant dès 6 mois"],
    "Exploration",
    "Images cachées à points.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Vision du relief", "Couleurs", "Champ visuel", "Pression oculaire")))
C(Carte("v71-052-01", "052-03", "mecanismes", "Le muscle qui triche", "unique", 4,
    "Quel est l’effet recherché du cyclopentolate avant la réfraction ?",
    ["Supprimer l’accommodation"],
    ["Muscle ciliaire paralysé", "Vision floue transitoire"],
    "Effet",
    "L’enfant masque sinon une partie de son hypermétropie.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Supprimer l’accommodation", "Rétrécir la pupille", "Anesthésier la cornée", "Abaisser la pression oculaire")))
C(Carte("v71-052-02", "052-03", "etiologies", "Il louche en lisant", "unique", 3,
    "Strabisme convergent accommodatif : quel défaut optique corriger ?",
    ["Hypermétropie"],
    ["Lunettes à verres convexes", "Accommodation excessive"],
    "Défaut",
    "La correction totale peut suffire à redresser l’œil.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Hypermétropie", "Myopie", "Presbytie", "Astigmatisme myopique")))
C(Carte("v71-052-03", "052-03", "prises-en-charge", "Derrière un œil qui louche", "unique", 4,
    "Strabisme récent : pourquoi regarder la rétine sans tarder ?",
    ["Éliminer une cause organique"],
    ["Rétinoblastome", "Cataracte congénitale"],
    "But",
    "Un reflet blanc dans la pupille impose un avis urgent.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Éliminer une cause organique", "Mesurer l’angle de déviation", "Choisir la couleur du cache", "Prévoir la date opératoire")))
C(Carte("v71-052-04", "052-03", "imagerie", "Deux gouttes avant de mesurer", "unique", 4,
    "Enfant qui louche : quelle mesure objective précède la prescription de lunettes ?",
    ["Skiascopie sous cycloplégie"],
    ["Collyre deux fois avant l’examen", "Correction optique totale"],
    "Mesure",
    "Elle se fait à tout âge, même chez le nourrisson.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Skiascopie sous cycloplégie", "Lecture de l’échelle de Monoyer", "Mesure de la pression oculaire", "Champ visuel automatisé")))
C(Carte("v71-052-05", "052-04", "complications", "L’œil qui n’apprend pas", "unique", 3,
    "Ptosis masquant la pupille depuis la naissance : quelle conséquence visuelle ?",
    ["Amblyopie par privation"],
    ["Cortex visuel non stimulé", "Fenêtre des premiers mois"],
    "Conséquence",
    "Chaque semaine compte avant trois mois.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Amblyopie par privation", "Myopie bénigne", "Daltonisme acquis", "Presbytie précoce")))
C(Carte("v71-052-06", "052-04", "sante-publique", "Un par classe", "unique", 3,
    "Ville de 1 000 enfants : quelle proportion voit mal d’un œil malgré des yeux sains ?",
    ["2 à 3 %"],
    ["Vingt à trente enfants", "Dépistage dès la maternelle"],
    "Fréquence",
    "Le dépistage avant 3 ans change le pronostic.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+2 à 3 %", "0,1 %", "15 à 20 %", "30 à 40 %")))
C(Carte("v71-052-07", "052-04", "seuils", "La fenêtre se referme", "unique", 3,
    "Baisse fonctionnelle découverte tard : quand le cache devient-il presque inutile ?",
    ["Après 8 à 10 ans"],
    ["Plasticité cérébrale", "Traiter avant 6 ans"],
    "Âge",
    "L’essentiel se joue avant 6 ans.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Après 8 à 10 ans", "Après 1 an", "Après 2 à 3 ans", "Après 4 à 5 ans")))
C(Carte("v71-052-08", "052-02", "seuils", "Passé ce délai", "unique", 1,
    "Œil qui dévie par moments chez un bébé : à partir de quand consulter ?",
    ["4 mois"],
    ["Normal auparavant", "Permanent : sans attendre"],
    "Âge",
    "Un œil qui tourne en permanence se montre plus tôt.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+4 mois", "15 jours", "2 ans", "5 ans")))
C(Carte("v71-052-09", "052-02", "maladies", "L’œil de chat", "unique", 1,
    "Reflet blanc de la pupille sur une photo au flash : que redouter ?",
    ["Rétinoblastome"],
    ["Avant 5 ans", "Avis sous une semaine"],
    "Diagnostic",
    "Il se recherche avant 5 ans, au fond d’œil dilaté.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Rétinoblastome", "Glaucome congénital", "Conjonctivite", "Uvéite")))
C(Carte("v71-052-10", "052-02", "signes", "De dedans en dehors", "unique", 2,
    "Test de l’écran : l’œil libéré part vers la tempe. Quel trouble ?",
    ["Strabisme convergent"],
    ["Ésotropie", "Hypermétropie fréquente"],
    "Trouble",
    "Il accompagne souvent une hypermétropie.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Strabisme convergent", "Exophorie", "Nystagmus latent", "Hétérophorie verticale")))
C(Carte("v71-052-11", "052-02", "signes", "Deux petites lumières", "unique", 1,
    "Lampe tenue devant un bébé, reflets décentrés d’un seul côté : que suspecter ?",
    ["Strabisme"],
    ["Épicanthus : reflets centrés", "Test d’Hirschberg"],
    "Trouble",
    "L’épicanthus, lui, laisse les reflets centrés.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Strabisme", "Cataracte", "Astigmatisme", "Anisocorie")))
C(Carte("v71-052-12", "052-02", "imagerie", "Regarder derrière l’iris", "unique", 1,
    "Enfant qui louche depuis peu : quel examen écarte une tumeur ou une cicatrice rétinienne ?",
    ["Fond d’œil"],
    ["Dilatation préalable", "Lueur pupillaire"],
    "Examen",
    "Il se fait après dilatation de la pupille.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Fond d’œil", "Champ visuel", "Topographie cornéenne", "Audiogramme")))
C(Carte("v71-052-13", "052-02", "seuils", "Une fenêtre qui se ferme", "unique", 2,
    "Rééduquer un œil faible : quand la plasticité cérébrale devient-elle insuffisante ?",
    ["Après 6-8 ans"],
    ["Occlusion précoce", "Dépistage à la maternelle"],
    "Âge",
    "L’occlusion y perd l’essentiel de son effet.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Après 6-8 ans", "Après 6 mois", "Après 2 ans", "Après 18 ans")))
C(Carte("v71-052-14", "052-02", "prises-en-charge", "Un pansement contre-intuitif", "unique", 1,
    "Œil paresseux d’un côté : que faire porter à l’enfant ?",
    ["Occlusion du bon œil"],
    ["Correction optique d’abord", "Avant 6 ans"],
    "Traitement",
    "Elle force le cerveau à utiliser l’œil faible.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Occlusion du bon œil", "Occlusion de l’œil faible", "Collyre antibiotique", "Lentille colorée")))
C(Carte("v71-052-15", "052-02", "medicaments", "Paralyser l’accommodation", "unique", 3,
    "Lunettes d’un enfant de 4 ans : quel collyre instiller avant de les prescrire ?",
    ["Cyclopentolate"],
    ["Atropine en alternative", "Accommodation bloquée"],
    "Collyre",
    "Son alternative est l’atropine.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Cyclopentolate", "Pilocarpine", "Timolol", "Dexaméthasone associée")))
C(Carte("v71-052-16", "052-02", "etiologies", "La tête penchée", "unique", 2,
    "Enfant à la tête inclinée, redressée quand on cache un œil : quelle origine ?",
    ["Oculaire"],
    ["Paralysie du IV", "Vision double évitée"],
    "Origine",
    "L’enfant évite ainsi une vision double.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Oculaire", "Musculaire du cou", "Osseuse cervicale", "Otologique")))
C(Carte("v71-052-17", "052-02", "signes", "Un mouvement de reprise", "unique", 2,
    "Test de l’écran anormal : que voit l’examinateur en posant le cache ?",
    ["Œil découvert qui bouge"],
    ["Reprise de fixation", "Louchement manifeste"],
    "Réaction",
    "Il reprend ainsi la fixation.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Œil découvert qui bouge", "Pupille qui se dilate lentement", "Paupière qui cligne", "Larmoiement")))
C(Carte("v71-052-18", "052-02", "seuils", "Le carnet de santé à jour", "unique", 2,
    "Frère aîné amblyope : quand montrer le cadet à l’ophtalmologiste ?",
    ["Avant 1 an"],
    ["Facteur de risque familial", "Dépistage orienté"],
    "Âge",
    "Un antécédent chez les parents ou la fratrie suffit.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Avant 1 an", "À l’entrée au CP", "Vers 3 ans", "Après 5 ans")))
C(Carte("v71-052-19", "052-02", "seuils", "Une différence à la lecture", "unique", 3,
    "Acuité inégale d’un côté à l’autre : à partir de quel écart nommer une amblyopie ?",
    ["2 dixièmes ou plus"],
    ["Échelle adaptée à l’âge", "Malgré la correction"],
    "Écart",
    "Il se mesure avec la meilleure correction optique.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+2 dixièmes ou plus", "Un demi-dixième", "5 dixièmes ou plus", "8 dixièmes ou plus")))
C(Carte("v71-052-20", "052-02", "seuils", "Des gouttes à la crèche", "unique", 3,
    "Mère opérée d’un strabisme : à quel âge contrôler la réfraction du bébé ?",
    ["Vers 1 an"],
    ["Sous cycloplégie", "Même sans symptôme"],
    "Âge",
    "Elle se fait sous cycloplégie même sans symptôme.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Vers 1 an", "À la naissance", "Vers 6 ans", "À l’adolescence")))
C(Carte("v71-052-21", "052-02", "signes", "Le soir et au loin", "unique", 2,
    "Un œil part parfois vers l’extérieur : dans quelles circonstances le remarque-t-on ?",
    ["Fatigue ou vision lointaine"],
    ["Exotropie", "Ferme un œil au soleil"],
    "Circonstances",
    "L’enfant ferme souvent un œil au soleil.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Fatigue ou vision lointaine", "Lecture prolongée d’un livre", "Réveil du matin", "Lumière tamisée")))
C(Carte("v71-052-22", "052-02", "prises-en-charge", "Une paire et tout s’aligne", "unique", 2,
    "Enfant de 3 ans qui louche en dedans en regardant de près : que prescrire d’abord ?",
    ["Lunettes d’hypermétrope"],
    ["Correction totale", "Accommodation relâchée"],
    "Traitement",
    "Elles relâchent l’accommodation.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Lunettes d’hypermétrope", "Lunettes de myope", "Chirurgie des muscles", "Prisme permanent")))
C(Carte("v71-052-23", "052-02", "signes", "Des rayures sur un carton gris", "unique", 2,
    "Nourrisson de 8 mois : par quelle épreuve chiffrer ce qu’il voit ?",
    ["Regard préférentiel"],
    ["Cartons rayés", "Avant la parole"],
    "Épreuve",
    "Il utilise des cartons rayés de plus en plus fins.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Regard préférentiel", "Lettres de Monoyer", "Planches d’Ishihara", "Échelle de Parinaud")))
C(Carte("v71-052-24", "052-02", "signes", "Une étoile qui flotte", "unique", 2,
    "Le test de Lang demande à l’enfant de montrer des images cachées : qu’explore-t-il ?",
    ["Vision du relief"],
    ["Binocularité", "Absente si un œil est ignoré"],
    "Fonction",
    "Elle suppose que les deux yeux travaillent ensemble.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Vision du relief", "Vision des couleurs", "Champ périphérique", "Vision nocturne")))
C(Carte("v71-052-25", "052-05", "maladies", "Un très grand angle", "unique", 3,
    "Bébé de 4 mois, deux yeux fortement en dedans, regard croisé : quel diagnostic ?",
    ["Ésotropie infantile"],
    ["Avant 6 mois", "Chirurgie des muscles droits internes"],
    "Diagnostic",
    "Le traitement est surtout chirurgical.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Ésotropie infantile", "Épicanthus", "Exotropie intermittente", "Nystagmus latent isolé")))
C(Carte("v71-052-26", "052-05", "maladies", "Un nerf jamais formé", "unique", 3,
    "Rétraction du globe quand l’œil va vers le nez, abduction nulle depuis toujours : quel syndrome ?",
    ["Syndrome de Duane"],
    ["Absence du noyau abducens", "Pas de vision double"],
    "Syndrome",
    "L’enfant n’a pas de vision double.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Syndrome de Duane", "Syndrome de Marcus Gunn", "Syndrome de Horner congénital", "Syndrome de Möbius bilatéral")))
C(Carte("v71-052-27", "052-05", "sante-publique", "Il louche de temps en temps", "unique", 1,
    "À 2 mois, quelle déviation de l’œil est normale ?",
    ["Intermittente"],
    ["Vision binoculaire immature", "Avis si persistance après 6 mois"],
    "Caractère",
    "Une déviation constante doit être vue sans attendre.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Intermittente", "Permanente", "Fixée sur un œil", "Verticale constante")))
C(Carte("v71-052-28", "052-05", "maladies", "Des lunettes et tout s’aligne", "unique", 2,
    "Hypermétrope de 3 ans, œil en dedans, droit avec ses verres : quel strabisme ?",
    ["Strabisme accommodatif"],
    ["Hypermétropie", "Correction optique totale"],
    "Type",
    "On prescrit la correction optique totale.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Strabisme accommodatif", "Strabisme paralytique", "Strabisme divergent intermittent", "Strabisme par cataracte")))
C(Carte("v71-052-29", "052-05", "complications", "Une tumeur derrière un nerf", "unique", 1,
    "Enfant de 7 ans, vomissements matinaux, œil dévié en dedans depuis peu : quelle atteinte ?",
    ["Paralysie du VI"],
    ["Hypertension intracrânienne", "Imagerie cérébrale en urgence"],
    "Atteinte",
    "L’imagerie cérébrale est urgente.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Paralysie du VI", "Paralysie du IV", "Paralysie du III complète", "Myasthénie oculaire")))
C(Carte("v71-052-30", "052-05", "etiologies", "Un reflet blanc sur la photo", "unique", 1,
    "Nourrisson de 11 mois qui louche, pupille blanche au flash : quelle tumeur redouter ?",
    ["Rétinoblastome"],
    ["Fond d’œil sans délai", "Gène RB1"],
    "Tumeur",
    "Le fond d’œil se fait sans délai.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Rétinoblastome", "Mélanome choroïdien", "Neuroblastome orbitaire", "Gliome du nerf optique")))
C(Carte("v71-052-31", "052-01", "signes", "Deux points brillants", "unique", 6,
    "Test de Hirschberg : que compare-t-on entre les deux yeux ?",
    ["Le reflet cornéen"],
    ["Lampe à 30 cm", "Centrage"],
    "Repère",
    "Un décalage nasal traduit une divergence, temporal une convergence.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Le reflet cornéen", "La taille des pupilles", "La couleur de l’iris", "La tension oculaire")))
C(Carte("v71-052-32", "052-06", "imagerie", "Un œil qui ne va plus dehors", "unique", 6,
    "Paralysie acquise du VI chez l’enfant : quel examen ?",
    ["IRM cérébrale"],
    ["Tumeur du tronc", "HTIC"],
    "Examen",
    "Un gliome du tronc peut débuter ainsi.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+IRM cérébrale", "Scanner des sinus", "Échographie oculaire", "Électrorétinogramme")))
C(Carte("v71-052-33", "052-06", "signes", "Après les gouttes qui dilatent", "unique", 6,
    "Quel examen dilaté recherche un rétinoblastome derrière un strabisme ?",
    ["Fond d’œil"],
    ["Rétine", "Reflet blanc"],
    "Examen",
    "Il est obligatoire devant tout strabisme de l’enfant.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Fond d’œil", "Champ visuel", "Tonométrie", "Test des couleurs")))
C(Carte("v71-052-34", "052-01", "mecanismes", "Deux yeux, une image", "unique", 6,
    "Strabisme intermittent d’un nourrisson : normal avant quel âge de la vision binoculaire ?",
    ["4 à 6 mois"],
    ["Fusion des images", "Tout strabisme ensuite est suspect"],
    "Âge",
    "Un strabisme constant est anormal à tout âge.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+4 à 6 mois", "1 à 2 semaines", "18 à 24 mois", "5 à 6 ans")))
C(Carte("v71-052-35", "052-01", "scores", "Une étoile, un chat, une voiture", "unique", 6,
    "Planche à stéréogrammes sans lunettes : quel test de l’enfant ?",
    ["Test de Lang"],
    ["Dès 6 mois", "Vision stéréoscopique"],
    "Test",
    "Le réussir rend un strabisme très improbable.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Test de Lang", "Test d’Ishihara", "Test d’Amsler", "Test de Schirmer")))
C(Carte("v71-052-36", "052-01", "complications", "L’œil que le cerveau oublie", "unique", 6,
    "Œil dévié en permanence avant six ans : quelle baisse de vision s’installe ?",
    ["Amblyopie fonctionnelle"],
    ["Occlusion du bon œil", "Réversible avant 6 ans"],
    "Baisse de vision",
    "Plus la rééducation est tardive, moins elle est efficace.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Amblyopie fonctionnelle", "Cécité corticale", "Presbytie précoce", "Hémianopsie latérale")))
C(Carte("v71-052-37", "052-02", "signes", "Une lampe à 40 cm", "unique", 6,
    "Lampe devant les yeux d’un nourrisson : quel aspect est normal ?",
    ["Reflets cornéens centrés et symétriques"],
    ["Test de Hirschberg", "Avant 6 mois"],
    "Aspect",
    "Un décalage fait suspecter un strabisme.",
    ("HAS · Propositions portant sur le dépistage individuel chez l’enfant de 28 jours à 6 ans, 2005 ; examens obligatoires de l’enfant", "https://www.has-sante.fr"), saisie=unique("+Reflets cornéens centrés et symétriques", "Reflet décalé vers le nez", "Reflet blanc dans une pupille", "Reflet absent d’un côté")))
C(Carte("v71-052-38", "052-06", "prises-en-charge", "Des lunettes d’abord", "unique", 5,
    "Amblyopie strabique : quelle première étape avant l’occlusion ?",
    ["Correction optique totale"],
    ["Sous cycloplégique", "Port permanent"],
    "Étape",
    "La chirurgie vient en dernier, une fois la vision récupérée.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Item 52, strabisme et amblyopie", "https://www.sfo-online.fr"), saisie=unique("+Correction optique totale", "Chirurgie des muscles", "Toxine botulique", "Rééducation orthoptique seule")))
