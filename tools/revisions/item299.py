"""Item 299 · Tumeurs intracrâniennes."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEN = ("Collège des enseignants de neurologie · Référentiel, item 299 Tumeurs intracrâniennes", "https://www.cen-neurologie.fr")
OMS = ("OMS · Classification des tumeurs du système nerveux central, 5e édition (Louis 2021), doi:10.1093/neuonc/noab106", "https://doi.org/10.1093/neuonc/noab106")

LOT = Lot(items=[299], theme={299: "neuro"}, icone={299: "brain"}, etiquette={299: "Tumeurs intracrâniennes"})
C = LOT.cartes.append

C(Carte("ticr-types", "299-01", "maladies", "Types de tumeurs intracrâniennes", "single", 1,
    "Tumeurs intracrâniennes les plus fréquentes chez l’adulte ?",
    ["Métastases cérébrales"],
    ["Plus fréquentes que les primitives", "Primitive"],
    "Origine extracérébrale",
    "Chez l’adulte, les tumeurs intracrâniennes les plus fréquentes sont les métastases cérébrales (environ 20 à 40 % des patients atteints de cancer), devant les tumeurs primitives (méningiomes, gliomes). Localisations : intra-axiales (parenchyme cérébral, sus- ou sous-tentorielles) ou extra-axiales (méninges, nerfs crâniens, région sellaire). Chez l’enfant, les tumeurs primitives prédominent, souvent dans la fosse postérieure (médulloblastome, astrocytome pilocytique).",
    CEN, saisie=unique("+Métastases cérébrales", "Glioblastomes", "Méningiomes", "Lymphomes cérébraux")))
C(Carte("ticr-primitives", "299-02", "maladies", "Tumeurs primitives intracrâniennes", "sort", 2,
    "Tumeur primitive du système nerveux central ou de ses annexes ?",
    ["Méningiome : annexes"],
    ["Parenchyme", "Enveloppes"],
    "Origine",
    "Tumeurs primitives intracrâniennes : développées à partir des cellules du système nerveux central lui-même (gliomes : astrocytomes, oligodendrogliomes, épendymomes ; tumeurs embryonnaires comme le médulloblastome ; lymphomes primitifs du SNC) ou de ses annexes (méninges : méningiomes ; nerfs crâniens : schwannome vestibulaire ; hypophyse : adénomes hypophysaires ; craniopharyngiome). Elles s’opposent aux métastases, d’origine extra-cérébrale.",
    CEN, saisie=tri("Système nerveux central", "Annexes", a=["Glioblastome", "Oligodendrogliome", "Médulloblastome"], b=["Méningiome", "Schwannome vestibulaire", "Adénome hypophysaire"])))
C(Carte("ticr-histologie", "299-03", "maladies", "Types histologiques des gliomes", "match", 3,
    "Associez chaque tumeur à sa caractéristique moléculaire.",
    ["Glioblastome → IDH non muté"],
    ["IDH", "Codélétion 1p/19q"],
    "Classification OMS 2021",
    "Classification OMS 2021, intégrée (histologie et biologie moléculaire) : glioblastome (IDH non muté, grade 4, tumeur primitive maligne la plus fréquente de l’adulte), astrocytome IDH muté (grades 2 à 4), oligodendrogliome IDH muté avec codélétion 1p/19q (grades 2 ou 3), méningiome (le plus souvent bénin, grade 1), médulloblastome (tumeur embryonnaire de l’enfant), lymphome primitif du SNC (lymphome B diffus à grandes cellules). Divergence : les référentiels antérieurs à 2021 parlent encore de « glioblastome IDH muté », aujourd’hui appelé astrocytome IDH muté de grade 4.",
    OMS, saisie=appariement(("Glioblastome", "IDH non muté"), ("Oligodendrogliome", "Codélétion 1p/19q"), ("Astrocytome de grade 4", "IDH muté"))))
C(Carte("ticr-epidemio", "299-04", "sante-publique", "Épidémiologie des tumeurs primitives", "truefalse", 3,
    "Vrai ou faux sur l’épidémiologie des tumeurs cérébrales primitives ?",
    ["Méningiome : tumeur primitive la plus fréquente"],
    ["Femme", "Radiothérapie"],
    "Méningiome",
    "Tumeurs primitives : incidence d’environ 15 à 20 pour 100 000 par an. Le méningiome est la plus fréquente (environ un tiers, femme de plus de 50 ans, favorisé par l’irradiation et certains progestatifs : acétate de cyprotérone, de nomégestrol, de chlormadinone), puis les gliomes (glioblastome, pic vers 60 ans). Seul facteur de risque environnemental établi : radiothérapie encéphalique antérieure. Chez l’enfant, les tumeurs cérébrales sont les tumeurs solides les plus fréquentes et la première cause de décès par cancer.",
    CEN, saisie=vrai_faux("V Le méningiome est la tumeur primitive la plus fréquente | Le glioblastome est la tumeur primitive la plus fréquente", "V L’irradiation encéphalique est un facteur de risque | L’irradiation encéphalique protège des tumeurs", "F Le téléphone portable est un facteur de risque établi | Le téléphone portable n’est pas un facteur de risque établi", "F Le méningiome prédomine chez l’homme jeune | Le méningiome prédomine chez la femme")))
C(Carte("ticr-clinique", "299-05", "signes", "Tableaux cliniques évocateurs", "multi", 1,
    "Tableaux cliniques devant faire évoquer une tumeur intracrânienne ?",
    ["Crise d’épilepsie inaugurale de l’adulte"],
    ["Installation lente", "HTIC"],
    "Trois syndromes",
    "Une tumeur intracrânienne se révèle par : une crise d’épilepsie (surtout focale, toute première crise de l’adulte impose une imagerie), un déficit neurologique focal d’installation progressive (« en tache d’huile »), un syndrome d’hypertension intracrânienne (céphalées matinales, vomissements, troubles visuels, œdème papillaire), des troubles cognitifs ou du comportement (tumeur frontale), plus rarement un tableau pseudo-vasculaire brutal (saignement intratumoral).",
    CEN, saisie=multiple("+Crise d’épilepsie inaugurale", "+Déficit d’installation progressive", "+Hypertension intracrânienne", "+Troubles du comportement", "Fièvre isolée", "Lombalgie")))
C(Carte("ticr-imagerie", "299-06", "imagerie", "Stratégie d’imagerie", "order", 2,
    "Ordonnez l’exploration d’une suspicion de tumeur intracrânienne de l’adulte.",
    ["IRM cérébrale avec injection"],
    ["Imagerie de référence", "Biopsie"],
    "IRM",
    "Examen de référence : IRM cérébrale avec injection de gadolinium (séquences T1, T2, FLAIR, diffusion, perfusion, spectroscopie), qui précise le nombre, la localisation, la prise de contraste, l’œdème et l’effet de masse. Le scanner cérébral avec injection est réalisé en urgence ou si l’IRM est contre-indiquée. Diagnostic de certitude : histologique et moléculaire, par exérèse chirurgicale ou biopsie stéréotaxique, après discussion en réunion de concertation pluridisciplinaire. En cas de suspicion de lymphome, éviter les corticoïdes avant la biopsie.",
    CEN, saisie=ordre("Scanner en urgence si besoin", "IRM cérébrale injectée", "Réunion de concertation pluridisciplinaire", "Exérèse ou biopsie stéréotaxique")))
C(Carte("ticr-metastase", "299-07", "imagerie", "Recherche du cancer primitif", "multi", 1,
    "Bilan à la recherche du primitif devant une métastase cérébrale ?",
    ["Scanner thoraco-abdomino-pelvien"],
    ["Poumon", "Cancers fréquents"],
    "Primitifs fréquents",
    "Les cancers primitifs les plus souvent responsables de métastases cérébrales sont le poumon (première cause), le sein, le mélanome, le rein et le côlon. Recherche systématique : interrogatoire (tabac, antécédents de cancer), examen clinique complet (seins, peau, aires ganglionnaires, testicules, toucher rectal), scanner thoraco-abdomino-pelvien injecté, mammographie chez la femme, éventuellement TEP-scanner au FDG. En l’absence de primitif, biopsie de la lésion la plus accessible.",
    CEN, saisie=multiple("+Scanner thoraco-abdomino-pelvien", "+Examen cutané complet", "+Mammographie", "+Palpation des seins et des testicules", "Ponction lombaire", "Électromyogramme")))
C(Carte("ticr-urgences", "299-08", "complications", "HTIC et épilepsie sur tumeur", "truefalse", 2,
    "Vrai ou faux sur l’HTIC d’un patient porteur de tumeur cérébrale ?",
    ["Céphalées matinales et vomissements en jet"],
    ["Engagement", "Œdème papillaire"],
    "Signes",
    "Hypertension intracrânienne : céphalées matinales, majorées par la toux et le décubitus, vomissements en jet soulageant la céphalée, troubles visuels (éclipses, diplopie par atteinte du VI, non localisatrice), œdème papillaire au fond d’œil, troubles de vigilance. Signes d’engagement (urgence vitale) : temporal (mydriase aréactive homolatérale, troubles de conscience), amygdalien (torticolis, troubles respiratoires et cardiaques). Une crise d’épilepsie chez un patient tumoral peut révéler une progression ou un saignement. La ponction lombaire est contre-indiquée.",
    CEN, saisie=vrai_faux("V Une mydriase aréactive évoque un engagement temporal | Une mydriase aréactive évoque un engagement amygdalien", "V L’œdème papillaire est un signe d’HTIC | L’œdème papillaire exclut une HTIC", "F La ponction lombaire est recommandée pour mesurer la pression | La ponction lombaire est contre-indiquée", "F La paralysie du VI localise la tumeur | La paralysie du VI n’a pas de valeur localisatrice")))
C(Carte("ticr-pec", "299-09", "prises-en-charge", "Traitement de l’HTIC et de l’épilepsie", "multi", 2,
    "Traitements de l’HTIC liée à l’œdème péritumoral ?",
    ["Corticothérapie"],
    ["Œdème vasogénique", "Antiépileptique"],
    "Corticoïdes",
    "HTIC sur tumeur : position demi-assise, corticothérapie (méthylprednisolone ou dexaméthasone, efficace sur l’œdème vasogénique péritumoral), osmothérapie (mannitol) en cas d’engagement, traitement neurochirurgical (exérèse, dérivation ventriculaire si hydrocéphalie). Éviter les corticoïdes avant la biopsie d’un lymphome suspecté. Épilepsie : traitement antiépileptique après une première crise (lévétiracétam de préférence, peu d’interactions avec les chimiothérapies) ; pas de traitement prophylactique en l’absence de crise.",
    CEN, saisie=multiple("+Corticothérapie", "+Position demi-assise", "+Mannitol en cas d’engagement", "+Dérivation ventriculaire si hydrocéphalie", "Antiépileptique prophylactique", "Hyperhydratation hypotonique")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "ticr-pec": "edn-299-09-v58",
    "ticr-types": "lot-299-01",
    "ticr-primitives": "lot-299-02",
    "ticr-histologie": "lot-299-03",
    "ticr-epidemio": "lot-299-04",
    "ticr-clinique": "lot-299-05",
    "ticr-imagerie": "lot-299-06",
    "ticr-metastase": "lot-299-07",
    "ticr-urgences": "lot-299-08"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("ticr-w-htic", "299-08", "signes", "HTIC et tumeur intracrânienne", "single", 6,
    "Céphalées matinales, vomissements en jet, œdème papillaire : syndrome ?",
    ["Hypertension intracrânienne"],
    ["Fond d’œil", "Effet de masse", "Céphalées du réveil"],
    "Pression",
    "HTIC : céphalées matinales, vomissements soulageant la céphalée, troubles visuels, œdème papillaire, paralysie du VI. Tumeur cérébrale : aussi épilepsie (crises focales), déficit progressif. IRM cérébrale.",
    CEN, saisie=unique("+Hypertension intracrânienne", "Migraine avec aura", "Méningite", "Céphalée de tension chronique quotidienne")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("ticr-e-prim1", "299-07", "etiologies", "Métastase cérébrale : primitif", "single", 3,
    "Métastase cérébrale : primitif le plus fréquent ?",
    ["Poumon"],
    ["Tabac", "Scanner thoracique", "Première cause"],
    "Primitif",
    "Les cancers primitifs les plus souvent responsables de métastases cérébrales sont le poumon (première cause), le sein, le mélanome, le rein et le côlon ; bilan : scanner thoraco-abdomino-pelvien, puis biopsie de la lésion la plus accessible.",
    CEN, saisie=unique("+Poumon", "Prostate", "Thyroïde", "Utérus")))
C(Carte("ticr-e-bio1", "299-07", "prises-en-charge", "Métastase cérébrale : preuve", "single", 4,
    "Métastase cérébrale de primitif inconnu : prélèvement à privilégier ?",
    ["Lésion la plus accessible"],
    ["Histologie", "Biopsie", "Bilan d’extension"],
    "Prélèvement",
    "La preuve histologique est obtenue par biopsie de la lésion la plus accessible (primitif ou métastase extracérébrale avant la lésion cérébrale).",
    CEN, saisie=unique("+Lésion la plus accessible", "Lésion cérébrale d’emblée", "Moelle osseuse", "Liquide cérébrospinal")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("ticr-b-tab1", "299-05", "signes", "HTIC tumorale", "multiple", 4,
    "Hypertension intracrânienne tumorale : signes ?",
    ["Céphalées matinales", "Vomissements", "Œdème papillaire"],
    ["Progressif", "Fond d’œil"],
    "HTIC",
    "Tableaux évocateurs de tumeur intracrânienne : HTIC (céphalées matinales, vomissements, œdème papillaire), crise d’épilepsie (toute première crise de l’adulte impose une imagerie), déficit focal progressif « en tache d’huile », troubles cognitifs ou du comportement (tumeur frontale) ; plus rarement un tableau pseudo-vasculaire brutal (hémorragie intratumorale).",
    CEN, saisie=multiple("+Céphalées matinales", "+Vomissements", "+Œdème papillaire", "Photophobie fébrile", "Céphalée en coup de tonnerre isolée")))
C(Carte("ticr-b-tab2", "299-05", "signes", "Déficit en tache d’huile", "single", 4,
    "Déficit neurologique d’installation progressive sur semaines : profil ?",
    ["En tache d’huile"],
    ["Tumeur", "Extension"],
    "Profil",
    "Un déficit focal d’aggravation progressive « en tache d’huile » évoque un processus expansif ; un début brutal évoque un AVC (ou une hémorragie intratumorale).",
    CEN, saisie=unique("+En tache d’huile", "Ictal", "Ascendant", "Rémittent")))
C(Carte("ticr-b-tab3", "299-05", "signes", "Tumeur frontale", "single", 5,
    "Apathie et désinhibition progressives à 60 ans : localisation tumorale ?",
    ["Frontale"],
    ["Comportement", "Lobe"],
    "Localisation",
    "Les tumeurs frontales se révèlent souvent par des troubles du comportement ou cognitifs (apathie, désinhibition), longtemps pris pour une dépression.",
    CEN, saisie=unique("+Frontale", "Occipitale", "Cérébelleuse", "Hypophysaire")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("ticr-t-typ1", "299-01", "maladies", "Tumeurs intracrâniennes", "truefalse", 4,
    "Tumeurs intracrâniennes : vrai ou faux ?",
    ["Évaluer"],
    ["Métastases", "Extra-axiales"],
    "Types",
    "Métastases cérébrales : tumeurs intracrâniennes les plus fréquentes chez l’adulte (environ 20 à 40 % des patients atteints de cancer) ; chez l’enfant, les tumeurs primitives prédominent. Intra-axiales (gliomes, lymphomes, métastases) ou extra-axiales (méningiomes, schwannomes des nerfs crâniens, adénomes de la région sellaire).",
    CEN, saisie=vrai_faux("V Métastases les plus fréquentes chez l’adulte | Gliomes les plus fréquents chez l’adulte", "V Méningiome extra-axial | Méningiome intra-axial", "V Primitives prédominantes chez l’enfant | Métastases prédominantes chez l’enfant")))
C(Carte("ticr-t-typ2", "299-01", "maladies", "Localisation des tumeurs", "match", 4,
    "Tumeur : localisation ?",
    ["Appariement"],
    ["Axe", "Parenchyme"],
    "Types",
    "Intra-axiales : gliome, lymphome, métastase. Extra-axiales : méningiome, schwannome vestibulaire (nerfs crâniens), adénome hypophysaire (région sellaire).",
    CEN, saisie=appariement(("Gliome", "Intra-axiale"), ("Méningiome", "Extra-axiale"), ("Adénome hypophysaire", "Région sellaire"), ("Schwannome vestibulaire", "Angle pontocérébelleux"))))
C(Carte("ticr-t-def1", "299-02", "maladies", "Tumeurs primitives du SNC", "multiple", 4,
    "Tumeurs primitives intracrâniennes ?",
    ["Gliomes", "Méningiomes", "Lymphomes primitifs du SNC", "Schwannomes"],
    ["Métastases", "Annexes"],
    "Définition",
    "Tumeurs primitives intracrâniennes : développées à partir des cellules du système nerveux central lui-même (gliomes, lymphomes primitifs du SNC) ou de ses annexes (méninges : méningiomes ; nerfs crâniens : schwannomes ; hypophyse). Elles s’opposent aux métastases, d’origine extra-cérébrale.",
    OMS, saisie=multiple("+Gliomes", "+Méningiomes", "+Lymphomes primitifs du SNC", "+Schwannomes", "Métastases de mélanome", "Métastases de cancer du sein")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("ticr-i-htic1", "299-08", "signes", "Tumeur cérébrale : HTIC", "multiple", 4,
    "HTIC chez un patient avec tumeur cérébrale : signes ?",
    ["Céphalées majorées par la toux", "Vomissements", "Diplopie par atteinte du VI", "Troubles de vigilance"],
    ["Urgence vitale", "Engagement"],
    "HTIC",
    "HTIC : céphalées matinales majorées par la toux, vomissements, troubles visuels (œdème papillaire), diplopie par atteinte du VI, troubles de vigilance (urgence vitale, risque d’engagement). Une crise d’épilepsie chez un patient tumoral peut révéler une progression.",
    CEN, saisie=multiple("+Céphalées majorées par la toux", "+Vomissements", "+Diplopie par atteinte du VI", "+Troubles de vigilance", "Raideur méningée fébrile", "Hypertonie extrapyramidale")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("ticr-l-img1", "299-06", "imagerie", "Imagerie d’une tumeur intracrânienne", "truefalse", 3,
    "Tumeur intracrânienne de l’adulte : imagerie, vrai ou faux ?",
    ["Évaluer"],
    ["Encéphale", "Gadolinium"],
    "Stratégie",
    "Examen de référence : IRM cérébrale avec injection de gadolinium, qui précise le nombre, le siège, la prise de contraste, l’œdème et l’effet de masse ; scanner injecté si l’IRM est contre-indiquée ou en urgence. La preuve histologique (biopsie stéréotaxique ou exérèse) est nécessaire ; éviter les corticoïdes avant la biopsie si un lymphome est suspecté.",
    CEN, saisie=vrai_faux("V IRM avec gadolinium en référence | Scanner sans injection en référence", "V Corticoïdes évités avant biopsie si lymphome | Corticoïdes indispensables avant biopsie", "V Scanner si IRM contre-indiquée | Pas d’imagerie si IRM contre-indiquée")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("ticr-a-his1", "299-03", "biologie", "Tumeurs cérébrales OMS 2021", "match", 4,
    "Tumeur cérébrale et trait : appariez.",
    ["Appariement"],
    ["Cerveau", "Classification"],
    "OMS 2021",
    "Glioblastome IDH non muté : tumeur primitive maligne la plus fréquente de l’adulte. Astrocytome IDH muté : grades 2 à 4. Médulloblastome : tumeur embryonnaire de l’enfant. Lymphome cérébral : B diffus à grandes cellules.",
    OMS, saisie=appariement(("Glioblastome", "Primitive maligne fréquente de l’adulte"), ("Médulloblastome", "Embryonnaire de l’enfant"), ("Lymphome cérébral", "B diffus à grandes cellules"), ("Astrocytome IDH muté", "Grades 2 à 4"))))
C(Carte("ticr-a-his2", "299-03", "biologie", "Glioblastome et IDH", "unique", 4,
    "OMS 2021 : glioblastome, statut IDH ?",
    ["Non muté"],
    ["Gliome", "Moléculaire"],
    "Définition",
    "Depuis l’OMS 2021, le glioblastome est par définition IDH non muté ; l’ancien « glioblastome IDH muté » devient astrocytome IDH muté de grade 4.",
    OMS, saisie=unique("+Non muté", "Muté", "Codélété 1p/19q", "Variable selon l’âge")))
C(Carte("ticr-a-htic1", "299-09", "prises-en-charge", "Corticoïdes et tumeur cérébrale", "truefalse", 4,
    "Tumeur cérébrale, HTIC et crises : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œdème", "Comitialité"],
    "Prise en charge",
    "Corticoïdes efficaces sur l’œdème vasogénique péritumoral, mais à éviter avant la biopsie d’un lymphome suspecté. Antiépileptique après une première crise ; pas de traitement prophylactique en l’absence de crise. Traitement neurochirurgical de la cause.",
    CEN, saisie=vrai_faux("V Antiépileptique après une première crise | Antiépileptique préventif sans crise", "V Corticoïdes différés si lymphome suspecté | Corticoïdes avant biopsie si lymphome suspecté", "V Corticoïdes réduisent l’œdème vasogénique | Corticoïdes réduisent l’œdème cytotoxique")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("ticr-w2-pri1", "299-07", "prises-en-charge", "Métastase cérébrale sans primitif", "multiple", 2,
    "Métastase cérébrale sans primitif connu : recherche du primitif ?",
    ["Scanner thoraco-abdomino-pelvien", "Palpation des seins", "Examen cutané complet"],
    ["Cerveau", "Bilan"],
    "Origine",
    "Devant une métastase cérébrale révélatrice : interrogatoire (antécédents de cancer, tabac), examen clinique complet (seins, peau à la recherche d’un mélanome, aires ganglionnaires, testicules, toucher rectal), scanner thoraco-abdomino-pelvien, puis TEP-scanner si négatif. Preuve histologique par biopsie de la lésion la plus accessible.",
    CEN, saisie=multiple("+Scanner thoraco-abdomino-pelvien", "+Palpation des seins", "+Examen cutané complet", "Artériographie cérébrale", "Ponction lombaire")))
C(Carte("ticr-w2-his1", "299-07", "prises-en-charge", "Primitif d’une métastase cérébrale", "truefalse", 2,
    "Métastase cérébrale révélatrice : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cerveau", "Cancer"],
    "Primitif",
    "Le cancer bronchique est la première cause de métastases cérébrales, devant le sein et le mélanome. La preuve histologique est obtenue par biopsie de la lésion la plus accessible (souvent extracérébrale). Le TEP-scanner aide quand le bilan conventionnel est négatif.",
    CEN, saisie=vrai_faux("V Poumon première cause | Prostate première cause", "V Biopsie de la lésion la plus accessible | Biopsie cérébrale d’emblée en première intention", "V TEP-scanner utile si bilan négatif | TEP-scanner contre-indiqué dans ce contexte")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("ticr-x2-tab1", "299-05", "signes", "Tableaux de tumeur intracrânienne", "truefalse", 2,
    "Tumeur intracrânienne, présentation : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cerveau", "Tumeur"],
    "Installation",
    "Tableaux : HTIC, crise d’épilepsie (toute première crise de l’adulte impose une imagerie), déficit focal d’aggravation progressive « en tache d’huile », troubles cognitifs ou du comportement (lobe frontal, longtemps pris pour une dépression) ; plus rarement tableau pseudo-vasculaire brutal par saignement intratumoral. Un début brutal évoque plutôt un AVC.",
    CEN, saisie=vrai_faux("V Déficit en tache d’huile | Déficit maximal d’emblée", "V Première crise de l’adulte : imagerie | Première crise de l’adulte : EEG sans imagerie", "V Tumeur frontale prise pour une dépression | Tumeur frontale sans trouble du comportement")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("ticr-e3-def1", "299-02", "maladies", "Tumeurs intracrâniennes : fréquences", "unique", 2,
    "Tumeur primitive intracrânienne la plus fréquente de l’adulte ?",
    ["Méningiome"],
    ["Cerveau", "Tumeur"],
    "Fréquence",
    "Tumeurs primitives intracrâniennes : du système nerveux central (gliomes : glioblastome, oligodendrogliome, astrocytome ; lymphomes primitifs ; médulloblastome chez l’enfant) et de ses annexes (méningiomes : tumeur primitive la plus fréquente de l’adulte, bénigne en majorité ; schwannomes ; adénomes hypophysaires) ; classification OMS histomoléculaire (IDH, 1p/19q).",
    OMS, saisie=unique("+Méningiome", "Glioblastome", "Médulloblastome", "Lymphome primitif cérébral")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("ticr-u3-glio1", "299-04", "maladies", "Tumeur gliale maligne de l’adulte", "unique", 2,
    "Adulte : tumeur gliale maligne primitive la plus fréquente ?",
    ["Glioblastome"],
    ["Cerveau", "Tumeur"],
    "Tumeur",
    "Épidémiologie des tumeurs intracrâniennes primitives : méningiome, tumeur primitive la plus fréquente (bénigne, femme) ; glioblastome, tumeur gliale maligne la plus fréquente de l’adulte ; chez l’enfant, tumeurs de la fosse postérieure (médulloblastome) ; seul facteur de risque établi : irradiation encéphalique.",
    CEN, saisie=unique("+Glioblastome", "Médulloblastome", "Méningiome", "Craniopharyngiome")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-299-01", "299-08", "complications", "Tumeur cérébrale", "unique", 5,
    "Métastases cérébrales : quel primitif est le plus fréquent ?",
    ["Bronche"],
    ["Lésions multiples", "Jonction gris-blanc"],
    "Complication",
    "Suivent le sein et le mélanome.",
    ("Collège des enseignants de neurologie · Référentiel, item 299 Tumeurs intracrâniennes", "https://www.cen-neurologie.fr"), saisie=unique("+Bronche", "Côlon", "Prostate", "Thyroïde")))
C(Carte("v70-299-02", "299-08", "medicaments", "Tumeur cérébrale", "unique", 5,
    "Œdème autour d’une tumeur cérébrale : quel médicament ?",
    ["Corticoïde"],
    ["Dexaméthasone", "Effet en 24 à 48 heures"],
    "Traitement",
    "Mannitol si engagement ; antiépileptique seulement après une crise.",
    ("Collège des enseignants de neurologie · Référentiel, item 299 Tumeurs intracrâniennes", "https://www.cen-neurologie.fr"), saisie=unique("+Corticoïde", "Furosémide au long cours", "Bêtabloquant", "AINS")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-299-03", "299-02", "sante-publique", "Tumeurs intracrâniennes", "unique", 7,
    "Méningiome : quel type de médicament favorise sa croissance ?",
    ["Progestatifs au long cours"],
    ["Cyprotérone, nomégestrol", "IRM de surveillance"],
    "Risque",
    "Régresse souvent à l’arrêt.",
    ("OMS · Classification des tumeurs du système nerveux central, 5e édition (Louis 2021), doi:10.1093/neuonc/noab106", "https://doi.org/10.1093/neuonc/noab106"), saisie=unique("+Progestatifs au long cours", "Insuline", "Corticoïdes", "Thyroxine")))
C(Carte("v70-299-04", "299-05", "signes", "Tumeurs intracrâniennes", "unique", 7,
    "Tumeur de l’angle pontocérébelleux : quel premier signe ?",
    ["Surdité unilatérale progressive"],
    ["Schwannome vestibulaire", "Acouphènes"],
    "Sémiologie",
    "Instabilité plus que vertige.",
    ("Collège des enseignants de neurologie · Référentiel, item 299 Tumeurs intracrâniennes", "https://www.cen-neurologie.fr"), saisie=unique("+Surdité unilatérale progressive", "Hémiplégie", "Diplopie", "Paralysie faciale brutale")))
C(Carte("v70-299-05", "299-07", "etiologies", "Tumeurs intracrâniennes", "unique", 7,
    "Métastase cérébrale qui saigne : quel primitif ?",
    ["Mélanome"],
    ["Rein, choriocarcinome aussi", "Examen cutané"],
    "Étiologie",
    "Prostate : cerveau rarement.",
    ("Collège des enseignants de neurologie · Référentiel, item 299 Tumeurs intracrâniennes", "https://www.cen-neurologie.fr"), saisie=unique("+Mélanome", "Prostate", "Sein", "Estomac")))
C(Carte("v70-299-06", "299-08", "signes", "Tumeurs cérébrales", "unique", 7,
    "Tumeur du lobe frontal : quel type de crise révélatrice de l’aire motrice ?",
    ["Bravais-jacksonienne"],
    ["Marche des secousses", "Déficit post-critique"],
    "Sémiologie",
    "IRM injectée.",
    ("Collège des enseignants de neurologie · Référentiel, item 299 Tumeurs intracrâniennes", "https://www.cen-neurologie.fr"), saisie=unique("+Bravais-jacksonienne", "Syncope convulsivante", "Spasme en flexion", "Crise gélastique")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-299-07", "299-06", "imagerie", "Tumeurs cérébrales", "unique", 7,
    "Pourquoi différer les corticoïdes devant un lymphome cérébral possible ?",
    ["Biopsie faussée"],
    ["Fonte transitoire de la tumeur", "Sauf urgence"],
    "Imagerie",
    "Lésion périventriculaire homogène.",
    ("Collège des enseignants de neurologie · Référentiel, item 299 Tumeurs intracrâniennes", "https://www.cen-neurologie.fr"), saisie=unique("+Biopsie faussée", "Risque d’AVC", "Hémorragie", "Infection certaine")))
C(Carte("v71-299-01", "299-06", "imagerie", "Glioblastome à l’IRM", "unique", 6,
    "Glioblastome : quel aspect après injection à l’IRM ?",
    ["Rehaussement en anneau"],
    ["Nécrose centrale", "Œdème autour"],
    "Aspect",
    "Un anneau irrégulier entoure un centre nécrotique, au sein d’un œdème. L’abcès donne aussi un anneau, avec une diffusion restreinte au centre.",
    ("Collège des enseignants de neurologie · Référentiel, item 299 Tumeurs intracrâniennes", "https://www.cen-neurologie.fr"), saisie=unique("+Rehaussement en anneau", "Absence de rehaussement", "Rehaussement méningé diffus", "Prise nodulaire homogène")))
C(Carte("v71-299-02", "299-03", "medicaments", "Glioblastome", "unique", 6,
    "Glioblastome opéré : quelle chimiothérapie s’associe à la radiothérapie ?",
    ["Témozolomide"],
    ["Voie orale", "Protocole de Stupp"],
    "Molécule",
    "Protocole de Stupp : irradiation avec témozolomide, puis six cycles de témozolomide.",
    ("OMS · Classification des tumeurs du système nerveux central, 5e édition (Louis 2021), doi:10.1093/neuonc/noab106", "https://doi.org/10.1093/neuonc/noab106"), saisie=unique("+Témozolomide", "Cisplatine", "Méthotrexate", "Doxorubicine")))
C(Carte("v71-299-03", "299-03", "mecanismes", "Glioblastome", "unique", 8,
    "Glioblastome : la méthylation de quel gène prédit l’efficacité du témozolomide ?",
    ["MGMT"],
    ["Réparation de l’ADN", "Promoteur"],
    "Gène",
    "Quand le promoteur de MGMT est méthylé, l’enzyme de réparation manque et le témozolomide agit mieux.",
    ("OMS · Classification des tumeurs du système nerveux central, 5e édition (Louis 2021), doi:10.1093/neuonc/noab106", "https://doi.org/10.1093/neuonc/noab106"), saisie=unique("+MGMT", "BRAF", "EGFR", "TP53")))
C(Carte("v71-299-04", "299-03", "complications", "Glioblastome", "unique", 7,
    "Glioblastome traité : quelle est la médiane de survie ?",
    ["Environ 15 mois"],
    ["Résection puis radiochimiothérapie", "Récidive locale"],
    "Pronostic",
    "La médiane de survie est d’environ 15 mois malgré résection, irradiation et témozolomide. La récidive est presque constante.",
    ("OMS · Classification des tumeurs du système nerveux central, 5e édition (Louis 2021), doi:10.1093/neuonc/noab106", "https://doi.org/10.1093/neuonc/noab106"), saisie=unique("+Environ 15 mois", "Environ 1 mois", "Environ 6 ans", "Environ 10 ans")))
C(Carte("v71-299-05", "299-02", "prises-en-charge", "Méningiome", "unique", 6,
    "Petit méningiome asymptomatique de découverte fortuite : quelle conduite ?",
    ["Surveillance par IRM"],
    ["Croissance lente", "Tumeur souvent bénigne"],
    "Conduite",
    "Une IRM de contrôle puis un suivi espacé suffisent. On opère si la tumeur grossit ou devient gênante.",
    ("OMS · Classification des tumeurs du système nerveux central, 5e édition (Louis 2021), doi:10.1093/neuonc/noab106", "https://doi.org/10.1093/neuonc/noab106"), saisie=unique("+Surveillance par IRM", "Exérèse d’emblée", "Radiothérapie", "Corticothérapie")))
C(Carte("v71-299-06", "299-03", "etiologies", "Lymphome cérébral", "unique", 6,
    "Lymphome primitif du cerveau : quelle infection virale chronique y prédispose ?",
    ["VIH"],
    ["Immunodépression", "EBV dans la tumeur"],
    "Virus",
    "L’immunodépression profonde, surtout au stade sida, favorise ce lymphome lié à l’EBV. Il est très sensible aux corticoïdes.",
    ("OMS · Classification des tumeurs du système nerveux central, 5e édition (Louis 2021), doi:10.1093/neuonc/noab106", "https://doi.org/10.1093/neuonc/noab106"), saisie=unique("+VIH", "VHC", "Papillomavirus", "HTLV-1")))
C(Carte("v71-299-07", "299-01", "maladies", "Angle ponto-cérébelleux", "unique", 5,
    "Angle ponto-cérébelleux : quelle tumeur la plus fréquente ?",
    ["Schwannome vestibulaire"],
    ["Surdité unilatérale", "Bénigne"],
    "Tumeur",
    "Elle naît du nerf vestibulaire et donne une surdité progressive. Bilatérale, elle évoque une neurofibromatose de type 2.",
    ("Collège des enseignants de neurologie · Référentiel, item 299 Tumeurs intracrâniennes", "https://www.cen-neurologie.fr"), saisie=unique("+Schwannome vestibulaire", "Médulloblastome", "Craniopharyngiome", "Glioblastome")))
C(Carte("v71-299-08", "299-01", "imagerie", "Lymphome cérébral", "unique", 8,
    "Lymphome cérébral primitif : quel siège habituel ?",
    ["Autour des ventricules"],
    ["Rehaussement homogène", "Immunodépression"],
    "Siège",
    "Il touche la substance blanche profonde et le corps calleux. Il faut éviter les corticoïdes avant la biopsie.",
    ("Collège des enseignants de neurologie · Référentiel, item 299 Tumeurs intracrâniennes", "https://www.cen-neurologie.fr"), saisie=unique("+Autour des ventricules", "Selle turcique", "Os du crâne", "Angle ponto-cérébelleux")))
C(Carte("v71-299-09", "299-01", "maladies", "Tumeurs de l’enfant", "unique", 6,
    "Tumeur maligne du vermis chez l’enfant : laquelle ?",
    ["Médulloblastome"],
    ["Fosse postérieure", "Dissémination dans le LCR"],
    "Tumeur",
    "Elle comble le quatrième ventricule et donne une hydrocéphalie. On explore aussi la moelle par IRM.",
    ("Collège des enseignants de neurologie · Référentiel, item 299 Tumeurs intracrâniennes", "https://www.cen-neurologie.fr"), saisie=unique("+Médulloblastome", "Méningiome", "Craniopharyngiome", "Métastase")))
C(Carte("v71-299-10", "299-01", "sante-publique", "Tumeurs du cerveau", "unique", 4,
    "D’où viennent la plupart des tumeurs cérébrales de l’adulte ?",
    ["Métastases"],
    ["Poumon, sein, mélanome", "Multiples"],
    "Tumeurs",
    "Elles sont au bord de la substance blanche, entourées d’un gros œdème.",
    ("Collège des enseignants de neurologie · Référentiel, item 299 Tumeurs intracrâniennes", "https://www.cen-neurologie.fr"), saisie=unique("+Métastases", "Gliomes", "Méningiomes", "Médulloblastomes")))
C(Carte("v71-299-11", "299-01", "maladies", "Tumeur du VIII", "unique", 5,
    "Quelle tumeur occupe le plus souvent l’angle pontocérébelleux ?",
    ["Schwannome vestibulaire"],
    ["Surdité d’un seul côté", "IRM injectée"],
    "Tumeur",
    "Le méningiome vient en second.",
    ("Collège des enseignants de neurologie · Référentiel, item 299 Tumeurs intracrâniennes", "https://www.cen-neurologie.fr"), saisie=unique("+Schwannome vestibulaire", "Médulloblastome", "Métastase", "Épendymome")))
C(Carte("v71-299-12", "299-01", "maladies", "Lymphome du cerveau", "unique", 8,
    "Quelle zone profonde du cerveau envahit un lymphome primitif ?",
    ["Autour des ventricules"],
    ["Corticoïdes à éviter avant biopsie", "VIH, EBV"],
    "Siège",
    "Il fond sous corticoïdes, ce qui fait rater le diagnostic.",
    ("Collège des enseignants de neurologie · Référentiel, item 299 Tumeurs intracrâniennes", "https://www.cen-neurologie.fr"), saisie=unique("+Autour des ventricules", "Dans le cervelet", "Sous le crâne", "Dans l’hypophyse")))
C(Carte("v71-299-13", "299-01", "maladies", "Cervelet de l’enfant", "unique", 5,
    "Quelle tumeur du cervelet de l’enfant se dissémine par le LCS ?",
    ["Médulloblastome"],
    ["Vomissements du matin", "Métastases dans le LCS"],
    "Tumeur",
    "L’astrocytome pilocytique, lui, est bénin et kystique.",
    ("Collège des enseignants de neurologie · Référentiel, item 299 Tumeurs intracrâniennes", "https://www.cen-neurologie.fr"), saisie=unique("+Médulloblastome", "Astrocytome pilocytique", "Neuroblastome", "Méningiome")))
C(Carte("v71-299-14", "299-02", "etiologies", "Une IRM à cause d’une boîte", "unique", 2,
    "IRM cérébrale demandée avant de poursuivre un traitement hormonal : lequel ?",
    ["Progestatifs au long cours"],
    ["Acétate de cyprotérone, nomégestrol", "Attestation annuelle"],
    "Classe",
    "Le risque dépend de la dose cumulée.",
    ("OMS · Classification des tumeurs du système nerveux central, 5e édition (Louis 2021), doi:10.1093/neuonc/noab106", "https://doi.org/10.1093/neuonc/noab106"), saisie=unique("+Progestatifs au long cours", "Corticoïdes au long cours", "Insuline au long cours", "Lévothyroxine au long cours")))
C(Carte("v71-299-15", "299-02", "prises-en-charge", "Une tache calcifiée sans histoire", "unique", 1,
    "Méningiome calcifié d’un centimètre chez un octogénaire : quelle attitude ?",
    ["Surveillance par IRM"],
    ["Sans symptôme ni œdème", "Croissance lente"],
    "Attitude",
    "La plupart grossissent très lentement.",
    ("OMS · Classification des tumeurs du système nerveux central, 5e édition (Louis 2021), doi:10.1093/neuonc/noab106", "https://doi.org/10.1093/neuonc/noab106"), saisie=unique("+Surveillance par IRM", "Exérèse en urgence", "Radiothérapie de tout l’encéphale", "Chimiothérapie orale")))
C(Carte("v71-299-16", "299-08", "signes", "De la main vers le bras", "unique", 7,
    "Secousses gagnant la main, le bras puis la face : quelle crise ?",
    ["Bravais-jacksonienne"],
    ["Marche motrice", "Gyrus précentral"],
    "Crise",
    "Elle révèle volontiers une lésion corticale.",
    ("Collège des enseignants de neurologie · Référentiel, item 299 Tumeurs intracrâniennes", "https://www.cen-neurologie.fr"), saisie=unique("+Bravais-jacksonienne", "Absence typique", "Myoclonique juvénile", "Temporale interne")))
C(Carte("v71-299-17", "299-05", "signes", "Un nerf qui s’éteint", "unique", 7,
    "Schwannome vestibulaire : quel symptôme ouvre l’histoire ?",
    ["Surdité unilatérale progressive"],
    ["Acouphène du même côté", "IRM des conduits"],
    "Symptôme",
    "Une atteinte bilatérale évoque une neurofibromatose de type 2.",
    ("Collège des enseignants de neurologie · Référentiel, item 299 Tumeurs intracrâniennes", "https://www.cen-neurologie.fr"), saisie=unique("+Surdité unilatérale progressive", "Surdité bilatérale brusque", "Paralysie faciale brutale", "Vertige rotatoire en crises")))
C(Carte("v71-299-18", "299-07", "etiologies", "Une métastase rouge", "unique", 7,
    "Lésions cérébrales hémorragiques multiples : quel cancer de la peau évoquer ?",
    ["Mélanome"],
    ["Hypersignal T1 spontané", "Mutation BRAF"],
    "Cancer",
    "Rein, thyroïde et choriocarcinome saignent aussi volontiers.",
    ("Collège des enseignants de neurologie · Référentiel, item 299 Tumeurs intracrâniennes", "https://www.cen-neurologie.fr"), saisie=unique("+Mélanome", "Carcinome basocellulaire", "Carcinome épidermoïde", "Lymphome cutané")))
