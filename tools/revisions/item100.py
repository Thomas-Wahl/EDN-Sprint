"""Item 100 · Céphalée inhabituelle aiguë et chronique."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

CEN = ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr")
SFEMC = ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001")
ICHD = ("International Headache Society · ICHD-3, Cephalalgia 2018", "https://ichd-3.org")

LOT = Lot(items=[100], theme={100: "neuro"}, icone={100: "brain"}, etiquette={100: "Céphalées"})
C = LOT.cartes.append

C(Carte("ceph-demarche", "100-01", "signes", "Démarche devant une céphalée", "multi", 1,
    "Éléments clés de l’interrogatoire d’une céphalée ?",
    ["Mode d’installation, ancienneté, caractère inhabituel, signes associés"],
    ["Primaire ou secondaire", "Examen"],
    "Interrogatoire",
    "L’interrogatoire distingue céphalée aiguë récente (installation brutale ou rapide), récente d’aggravation progressive, et chronique ancienne (épisodique ou quotidienne), et repère le caractère inhabituel. Il précise le contexte (effort, post-partum, traitement anticoagulant, traumatisme, entourage), les signes associés (fièvre, signes neurologiques, troubles visuels). Examen : neurologique, température, pression artérielle, raideur de nuque, artères temporales, œil, fond d’œil.",
    CEN, saisie=multiple("+Mode d’installation", "Couleur des cheveux", "+Caractère inhabituel", "+Signes associés", "Groupe sanguin", "Latéralité manuelle")))
C(Carte("ceph-drapeaux", "100-01", "signes", "Signes d’alarme", "multi", 1,
    "Signes d’alarme devant une céphalée ?",
    ["Brutale, progressive récente, fièvre, signes neurologiques, après 50 ans, immunodépression"],
    ["Céphalée secondaire", "Imagerie"],
    "Alarme",
    "Signes d’alarme imposant une recherche de céphalée secondaire : début brutal (coup de tonnerre), céphalée récente d’aggravation progressive, premier épisode ou changement de caractère, fièvre ou raideur de nuque, signes neurologiques focaux, confusion, crise, œdème papillaire, début après 50 ans, déclenchement par l’effort ou la toux, cancer ou immunodépression, post-partum, anticoagulants.",
    CEN, saisie=multiple("+Début en coup de tonnerre", "+Aggravation progressive récente", "+Fièvre avec raideur de nuque", "Début avant 20 ans", "Céphalée identique aux crises habituelles", "Antécédents familiaux de migraine")))
C(Carte("ceph-urgences", "100-02", "maladies", "Céphalées aiguës urgentes", "match", 1,
    "Associe chaque céphalée aiguë à son signe orientant.",
    ["Coup de tonnerre : hémorragie méningée ; fièvre et raideur : méningite ; Claude Bernard-Horner : dissection ; post-partum et crises : TVC"],
    ["Céphalée récente ou inhabituelle", "Scanner"],
    "Urgence",
    "Hémorragie méningée : céphalée brutale en coup de tonnerre. Méningite : fièvre, raideur de nuque, photophobie. Dissection d’une artère cervicale : douleur cervicale et céphalée avec syndrome de Claude Bernard-Horner, signes ischémiques. Thrombose veineuse cérébrale : céphalée progressive ou brutale, crises, déficit, post-partum ou contraception. Glaucome aigu : œil rouge douloureux, mydriase. Intoxication au CO : céphalées collectives, hiver, chauffage.",
    CEN, saisie=appariement(("Céphalée en coup de tonnerre", "Hémorragie méningée"), ("Fièvre et raideur de nuque", "Méningite"), ("Cervicalgie et syndrome de Claude Bernard-Horner", "Dissection carotidienne"), ("Post-partum, crise épileptique", "Thrombose veineuse cérébrale"), ("Céphalées de toute la famille l’hiver", "Intoxication au monoxyde de carbone"))))
C(Carte("ceph-glaucome", "100-02", "maladies", "Glaucome aigu", "single", 2,
    "Céphalée brutale, œil rouge douloureux, mydriase aréactive, vomissements : diagnostic ?",
    ["Glaucome aigu par fermeture de l’angle"],
    ["Hypertonie oculaire", "Urgence ophtalmologique"],
    "Œil",
    "Le glaucome aigu par fermeture de l’angle associe douleur oculaire et céphalée intense, nausées et vomissements (piège digestif), œil rouge avec cercle périkératique, mydriase aréactive, baisse visuelle, globe dur. Urgence : hypotonisants (acétazolamide, collyres), puis iridotomie au laser.",
    CEN, saisie=unique("+Glaucome aigu par fermeture", "Migraine avec aura", "Algie vasculaire", "Hémorragie méningée")))
C(Carte("ceph-aigue-causes", "100-03", "etiologies", "Causes de céphalée aiguë", "sort", 2,
    "Céphalée aiguë : cause vasculaire ou non vasculaire ?",
    ["Vasculaires : HSA, dissection, TVC, SVCR, AVC ; non vasculaires : méningite, CO, glaucome, sinusite"],
    ["Coup de tonnerre", "Imagerie vasculaire"],
    "Mécanisme",
    "Causes vasculaires : hémorragie méningée, dissection des artères cervicales, thrombose veineuse cérébrale, syndrome de vasoconstriction cérébrale réversible (coups de tonnerre répétés, post-partum, vasoactifs, cannabis), hématome intracérébral, apoplexie hypophysaire, encéphalopathie hypertensive. Causes non vasculaires : méningite et encéphalite, intoxication au CO, glaucome aigu, sinusite aiguë, première crise de migraine.",
    CEN, saisie=tri("Vasculaire", "Non vasculaire", a=["Hémorragie méningée", "Dissection de l’artère vertébrale", "Vasoconstriction cérébrale réversible", "Thrombose veineuse cérébrale"], b=["Méningite bactérienne", "Intoxication au monoxyde de carbone", "Sinusite aiguë frontale", "Glaucome aigu"])))
C(Carte("ceph-svcr", "100-03", "maladies", "Vasoconstriction cérébrale réversible", "single", 3,
    "Coups de tonnerre répétés en une semaine, post-partum, scanner normal : diagnostic ?",
    ["Syndrome de vasoconstriction cérébrale réversible"],
    ["Vasoactifs, cannabis", "Angiographie en collier de perles"],
    "SVCR",
    "Le syndrome de vasoconstriction cérébrale réversible donne des céphalées en coup de tonnerre récidivantes sur quelques jours à semaines, déclenchées par l’effort, l’orgasme ou la toux, souvent en post-partum ou après des vasoactifs (triptans, décongestionnants, ISRS, cannabis). Sténoses artérielles diffuses en collier de perles, réversibles en moins de 3 mois. Complications : hémorragie de la convexité, AVC, PRES.",
    CEN, saisie=unique("+Vasoconstriction réversible", "Migraine sans aura", "Céphalée de tension", "Algie vasculaire de la face")))
C(Carte("ceph-chroniques", "100-04", "maladies", "Céphalées primaires chroniques", "match", 1,
    "Associe chaque céphalée primaire à ses caractéristiques.",
    ["Migraine : pulsatile, unilatérale, 4-72 h ; tension : en étau, bilatérale ; AVF : orbitaire, 15-180 min, larmoiement"],
    ["ICHD-3", "Durée des crises"],
    "Type",
    "Migraine sans aura : crises de 4 à 72 heures, unilatérales, pulsatiles, modérées à sévères, aggravées par l’effort, avec nausées ou photophonophobie. Céphalée de tension : bilatérale, en pression ou en étau, légère à modérée, non aggravée par l’effort, sans nausée. Algie vasculaire de la face : douleur orbitaire strictement unilatérale, atroce, de 15 à 180 minutes, avec larmoiement, rhinorrhée, ptosis homolatéraux, agitation, en périodes. Névralgie du trijumeau : décharges électriques de quelques secondes, zone gâchette.",
    ICHD, saisie=appariement(("Pulsatile unilatérale de 4 à 72 heures avec nausées", "Migraine"), ("Bilatérale en étau, non aggravée par l’effort", "Céphalée de tension"), ("Orbitaire atroce de 45 minutes avec larmoiement", "Algie vasculaire de la face"), ("Décharges électriques de quelques secondes", "Névralgie du trijumeau"))))
C(Carte("ceph-abus", "100-04", "maladies", "Céphalée par abus médicamenteux", "multi", 2,
    "Céphalée par abus médicamenteux : critères et prise en charge ?",
    ["Céphalée ≥ 15 j/mois, antalgiques ou triptans ≥ 10-15 j/mois, sevrage"],
    ["Céphalée chronique quotidienne", "Prévention des rechutes"],
    "Abus",
    "Céphalée au moins 15 jours par mois chez un céphalalgique (migraineux le plus souvent) prenant des traitements de crise de façon excessive depuis plus de 3 mois : triptans, opioïdes ou associations au moins 10 jours par mois, antalgiques simples au moins 15 jours par mois. Traitement : éducation, sevrage des médicaments en cause (ambulatoire ou hospitalier) et traitement de fond.",
    SFEMC, saisie=multiple("+Céphalée au moins 15 jours par mois", "Triptans au moins 2 jours par mois", "+Sevrage du médicament en excès", "+Traitement de fond associé", "Augmentation des doses d’antalgiques", "Ajout de codéine")))
C(Carte("ceph-progressive", "100-05", "etiologies", "Céphalées d’aggravation progressive", "match", 2,
    "Associe chaque céphalée progressive à son contexte évocateur.",
    ["Processus expansif : HTIC ; hématome sous-dural chronique : âgé, anticoagulant ; HTIC idiopathique : femme jeune obèse ; Horton : > 50 ans"],
    ["Hypertension intracrânienne", "Fond d’œil"],
    "Contexte",
    "Processus expansif intracrânien : céphalées matinales, vomissements en jet, diplopie par atteinte du VI, œdème papillaire, signes focaux. Hématome sous-dural chronique : sujet âgé, chutes, alcool, anticoagulants. Hypertension intracrânienne idiopathique : femme jeune obèse, œdème papillaire, imagerie normale, pression du LCS élevée. Maladie de Horton : après 50 ans, céphalée temporale, claudication de la mâchoire, syndrome inflammatoire. Hypotension du LCS : céphalée orthostatique après ponction lombaire.",
    CEN, saisie=appariement(("Céphalée matinale, vomissements, œdème papillaire", "Processus expansif"), ("Homme de 80 ans sous anticoagulant, chutes", "Hématome sous-dural chronique"), ("Femme jeune obèse, imagerie normale", "Hypertension intracrânienne idiopathique"), ("Céphalée temporale, 75 ans, CRP élevée", "Maladie de Horton"), ("Céphalée debout après ponction lombaire", "Hypotension du LCS"))))
C(Carte("ceph-htic", "100-05", "signes", "Hypertension intracrânienne", "multi", 1,
    "Signes d’hypertension intracrânienne ?",
    ["Céphalées matinales, vomissements en jet, diplopie par VI, œdème papillaire"],
    ["Fond d’œil", "Ponction lombaire contre-indiquée avant imagerie"],
    "HTIC",
    "Syndrome d’hypertension intracrânienne : céphalées progressives, matinales, aggravées par la toux et le décubitus, vomissements en jet soulageant la céphalée, diplopie horizontale par atteinte du VI, éclipses visuelles et œdème papillaire au fond d’œil, puis troubles de vigilance. Imagerie en urgence ; ponction lombaire contre-indiquée avant l’imagerie si processus expansif suspecté.",
    CEN, saisie=multiple("Céphalées soulagées en position couchée", "+Vomissements en jet", "+Diplopie par atteinte du VI", "+Œdème papillaire", "Photophobie isolée", "Larmoiement homolatéral")))
C(Carte("ceph-pl", "100-06", "prises-en-charge", "Ponction lombaire et hospitalisation", "truefalse", 2,
    "Ponction lombaire devant une céphalée aiguë : vrai ou faux ?",
    ["Si méningite suspectée ; si HSA suspectée avec scanner normal ; après imagerie si signes focaux"],
    ["Contre-indications", "Pertinence"],
    "Ponction lombaire",
    "La ponction lombaire est indiquée en urgence si une méningite est suspectée (sans imagerie préalable en l’absence de signes de focalisation, de troubles de conscience sévères ou de crise), et si une hémorragie méningée est suspectée avec un scanner normal. Elle est différée après imagerie en cas de signes d’hypertension intracrânienne ou focaux. Toute céphalée aiguë inhabituelle avec signe d’alarme justifie une hospitalisation pour bilan.",
    CEN, saisie=vrai_faux("V Une suspicion de méningite impose la ponction lombaire | Une suspicion de méningite contre-indique la ponction lombaire", "V Un scanner normal n’élimine pas l’hémorragie méningée | Un scanner normal élimine l’hémorragie méningée", "F La ponction précède l’imagerie en cas d’œdème papillaire | L’imagerie précède la ponction en cas d’œdème papillaire", "V Une céphalée brutale inhabituelle justifie l’hospitalisation | Une céphalée brutale inhabituelle se traite en ambulatoire")))
C(Carte("ceph-urgence-migraine", "100-07", "medicaments", "Crise migraineuse aux urgences", "multi", 2,
    "Traitement d’une crise migraineuse sévère aux urgences ?",
    ["AINS injectable, triptan sous-cutané, antiémétique ; pas d’opioïdes"],
    ["Diagnostic certain", "État de mal migraineux"],
    "Urgences",
    "Crise migraineuse sévère, diagnostic certain : AINS injectable (kétoprofène), sumatriptan sous-cutané si pas de contre-indication, antiémétique (métoclopramide), hydratation, repos au calme. Éviter les opioïdes (inefficaces, risque d’abus). État de mal migraineux (plus de 72 heures) : hospitalisation, arrêt des traitements en excès, antiémétique, parfois corticoïdes.",
    SFEMC, saisie=multiple("+Kétoprofène injectable", "+Sumatriptan sous-cutané", "+Métoclopramide", "Morphine en première intention", "Ponction lombaire", "Aspirine et triptan pendant 10 jours")))
C(Carte("ceph-avf-urgence", "100-07", "medicaments", "Crise d’algie vasculaire de la face", "multi", 2,
    "Traitement d’une crise d’algie vasculaire de la face ?",
    ["Oxygène à haut débit, sumatriptan sous-cutané"],
    ["15 minutes", "Masque haute concentration"],
    "AVF",
    "Crise d’algie vasculaire de la face : oxygénothérapie pure au masque haute concentration (12 à 15 L/min pendant 15 minutes) et/ou sumatriptan 6 mg sous-cutané. Les antalgiques et triptans oraux sont trop lents. Traitement de fond en période : vérapamil (ECG), corticoïdes transitoires ; lithium dans les formes chroniques.",
    CEN, saisie=multiple("+Oxygène à haut débit", "+Sumatriptan sous-cutané", "Paracétamol oral", "Triptan oral", "Morphine")))
C(Carte("ceph-imagerie", "100-08", "imagerie", "Imagerie des céphalées", "sort", 2,
    "Devant une céphalée : imagerie indiquée ou non ?",
    ["Indiquée : céphalée brutale, progressive, signes d’alarme ; non : migraine typique à examen normal"],
    ["Scanner sans injection", "IRM"],
    "Imagerie",
    "Céphalée brutale : scanner cérébral sans injection en urgence, puis angioscanner ou IRM selon le contexte. Céphalée récente progressive ou avec signes d’alarme : IRM (ou scanner injecté). Céphalée primaire typique (migraine, céphalée de tension) avec examen normal : pas d’imagerie. Chez l’enfant, même logique : imagerie si signes neurologiques, réveils nocturnes avec vomissements, cassure de croissance, céphalée récente progressive, âge inférieur à 3 ans.",
    CEN, saisie=tri("Imagerie indiquée", "Pas d’imagerie", a=["Céphalée en coup de tonnerre", "Céphalée progressive depuis un mois avec œdème papillaire", "Enfant réveillé la nuit par des céphalées avec vomissements"], b=["Migraine typique ancienne à examen normal", "Céphalée de tension épisodique", "Crise identique aux précédentes"])))
C(Carte("ceph-migraine-crise", "100-09", "medicaments", "Traitement de crise de la migraine", "truefalse", 1,
    "Traitement de crise de la migraine : vrai ou faux ?",
    ["AINS ou triptan pris tôt ; moins de 10 jours par mois ; pas d’opioïdes"],
    ["Triptan dès la céphalée", "Contre-indications vasculaires"],
    "Crise",
    "Traitement de crise : AINS (ibuprofène, kétoprofène) ou aspirine en première intention, triptan si échec ou d’emblée si crises sévères, pris au début de la céphalée (pas pendant l’aura pour les triptans). Triptans contre-indiqués en cas de maladie coronaire, d’AVC ou d’HTA non contrôlée. Limiter les prises (moins de 10 jours par mois pour les triptans) pour éviter l’abus médicamenteux ; éviter opioïdes et associations codéinées. Agenda des crises.",
    SFEMC, saisie=vrai_faux("V Le traitement est plus efficace pris tôt | Le traitement est plus efficace pris tard", "V Le triptan est contre-indiqué en cas de coronaropathie | Le triptan est recommandé en cas de coronaropathie", "F Les opioïdes sont recommandés en première intention | Les opioïdes sont déconseillés dans la migraine", "V Un agenda des crises est utile | Un agenda des crises est inutile")))
C(Carte("ceph-migraine-fond", "100-09", "medicaments", "Traitement de fond de la migraine", "multi", 2,
    "Traitements de fond de première intention de la migraine ?",
    ["Propranolol, métoprolol, amitriptyline, topiramate, candésartan"],
    ["Au moins 3-4 crises par mois", "Anticorps anti-CGRP en seconde ligne"],
    "Fond",
    "Un traitement de fond est proposé si les crises sont fréquentes (environ 3 à 4 par mois ou plus), invalidantes ou si la consommation de traitements de crise augmente. Première intention : bêtabloquants (propranolol, métoprolol), amitriptyline, topiramate (contraception, tératogène), candésartan, flunarizine. Anticorps anti-CGRP en cas d’échec d’au moins deux traitements. Mesures associées : hygiène de vie, relaxation, gestion des facteurs déclenchants.",
    SFEMC, saisie=multiple("+Propranolol", "+Amitriptyline", "+Topiramate", "Amlodipine", "Sumatriptan quotidien", "Tramadol au long cours")))
C(Carte("ceph-tension-ttt", "100-09", "prises-en-charge", "Céphalée de tension", "multi", 2,
    "Prise en charge d’une céphalée de tension ?",
    ["Antalgique simple ou AINS ponctuel, relaxation ; amitriptyline si chronique"],
    ["Facteurs psychologiques", "Abus médicamenteux"],
    "Tension",
    "Céphalée de tension épisodique : paracétamol, aspirine ou AINS ponctuels, en limitant la fréquence. Forme chronique : prise en charge non médicamenteuse (relaxation, biofeedback, thérapies cognitivo-comportementales, physiothérapie), recherche d’anxiété ou de dépression, amitriptyline en traitement de fond, prévention de l’abus médicamenteux.",
    CEN, saisie=multiple("+Paracétamol ponctuel", "Repos au lit prolongé", "+Amitriptyline si forme chronique", "+Dépistage d’une dépression", "Triptan", "Opioïde quotidien")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "ceph-urgences": "edn-100-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("ceph-v-pl", "100-06", "prises-en-charge", "Ponction lombaire et céphalée aiguë", "single", 6,
    "Céphalée en coup de tonnerre, scanner normal à 10 h du début. Examen suivant ?",
    ["Ponction lombaire"],
    ["Xanthochromie", "Sang", "Méninges"],
    "Hémorragie méningée",
    "Céphalée aiguë brutale : hospitalisation, scanner cérébral sans injection en urgence ; s’il est normal, ponction lombaire (pigments, xanthochromie) pour une hémorragie méningée, et angio-imagerie selon le contexte (dissection, SVCR, thrombose veineuse). PL aussi si méningite suspectée.",
    CEN, saisie=unique("+Ponction lombaire", "Retour à domicile", "EEG", "Radio des sinus")))
C(Carte("ceph-v-img", "100-08", "imagerie", "Imagerie devant une céphalée", "truefalse", 6,
    "Imagerie devant une céphalée : vrai ou faux ?",
    ["Imagerie si signe d’alerte"],
    ["Inhabituelle", "Migraine", "Déficit"],
    "Drapeaux rouges",
    "Imagerie (IRM ou scanner) indiquée devant une céphalée brutale, récente et progressive, inhabituelle, avec signe neurologique focal, fièvre, après 50 ans, chez l’immunodéprimé ou le patient cancéreux. Une migraine ou une céphalée de tension typiques ne nécessitent pas d’imagerie.",
    SFEMC, saisie=vrai_faux("V Une céphalée progressive inhabituelle justifie une imagerie | Une céphalée progressive inhabituelle se passe d’imagerie",
                            "V Une migraine typique se passe d’imagerie | Une migraine typique impose une imagerie",
                            "F Une céphalée avec signe focal se surveille | Une céphalée avec signe focal impose une imagerie")))
C(Carte("ceph-w-pl1", "100-06", "methodologie", "Ponction lombaire", "single", 6,
    "Suspicion d’hémorragie méningée : aspect du LCS spécifique ?",
    ["Xanthochromie"],
    ["Pigments", "Surnageant", "Hémoglobine dégradée"],
    "Couleur",
    "Céphalée brutale : scanner cérébral sans injection en urgence ; s’il est normal (sensibilité décroissante après 6 h), ponction lombaire (au moins 6-12 h après le début : xanthochromie, pigments) ou IRM avec angio-IRM.",
    CEN, saisie=unique("+Xanthochromie", "Glycorachie basse", "Liquide trouble", "Liquide clair et limpide, eau de roche")))
C(Carte("ceph-w-pl2", "100-06", "prises-en-charge", "Hospitalisation", "single", 6,
    "Céphalée fébrile avec raideur méningée : examen avant la ponction lombaire si signes focaux ?",
    ["Imagerie cérébrale"],
    ["Engagement", "Masse", "Contre-indication"],
    "Sécurité de la ponction",
    "Céphalée fébrile avec syndrome méningé : ponction lombaire en urgence, précédée d’une imagerie cérébrale seulement en cas de signes de localisation, troubles de vigilance (Glasgow ≤ 11) ou crises épileptiques ; antibiothérapie sans délai si l’imagerie retarde la ponction.",
    CEN, saisie=unique("+Imagerie cérébrale", "Fond d’œil", "Électroencéphalogramme", "Radiographie des sinus de la face")))
C(Carte("ceph-w-img", "100-08", "imagerie", "Imagerie", "single", 6,
    "Migraine typique, examen neurologique normal : imagerie ?",
    ["Non indiquée"],
    ["Critères ICHD", "Primaire", "Rassurer"],
    "Pertinence",
    "Céphalée primaire typique (migraine, céphalée de tension) avec examen normal : pas d’imagerie. Imagerie (IRM de préférence, scanner en urgence) si signe d’alarme : début brutal, aggravation progressive, signes neurologiques, fièvre, âge > 50 ans, immunodépression, changement de caractère.",
    SFEMC, saisie=unique("+Non indiquée", "IRM cérébrale de principe", "Scanner cérébral de principe", "Angio-IRM pour éliminer un anévrisme")))
C(Carte("ceph-w-urg1", "100-02", "signes", "Céphalées urgentes", "single", 6,
    "Céphalée brutale maximale d’emblée : diagnostic à éliminer ?",
    ["Hémorragie méningée"],
    ["Coup de tonnerre", "Anévrisme", "Scanner"],
    "Urgence vitale",
    "Céphalée en coup de tonnerre : hémorragie méningée (anévrisme) en premier, puis syndrome de vasoconstriction cérébrale réversible, dissection artérielle, thrombose veineuse cérébrale, apoplexie hypophysaire, AVC hémorragique.",
    CEN, saisie=unique("+Hémorragie méningée", "Migraine sans aura", "Céphalée de tension", "Sinusite")))
C(Carte("ceph-w-urg2", "100-02", "signes", "Céphalées urgentes", "single", 6,
    "Céphalée, cervicalgie et Claude Bernard-Horner après un traumatisme cervical : diagnostic ?",
    ["Dissection carotidienne"],
    ["Ptosis", "Myosis", "Paroi artérielle"],
    "Cause vasculaire",
    "Dissection de l’artère carotide interne : céphalée ou cervicalgie unilatérale, syndrome de Claude Bernard-Horner (ptosis, myosis), acouphène pulsatile, paralysie des nerfs crâniens bas, risque d’AVC ischémique. Diagnostic : angio-IRM ou angioscanner.",
    CEN, saisie=unique("+Dissection carotidienne", "Migraine avec aura", "Glaucome aigu", "Névralgie d’Arnold")))
C(Carte("ceph-w-ttt", "100-07", "medicaments", "Traitement aux urgences", "single", 6,
    "Algie vasculaire de la face en crise : traitement ?",
    ["Oxygène haut débit"],
    ["Masque", "15 minutes", "Triptan sous-cutané"],
    "Traitement de crise",
    "Crise d’algie vasculaire de la face : oxygène pur au masque à haut débit (12-15 L/min) pendant 15 minutes et/ou sumatriptan sous-cutané. Migraine sévère aux urgences : AINS ou triptan, antiémétique, éviter les opioïdes.",
    SFEMC, saisie=unique("+Oxygène haut débit", "Morphine IV", "Paracétamol par voie orale", "Corticoïdes IV d’emblée")))
C(Carte("ceph-w-diag", "100-01", "methodologie", "Diagnostic", "single", 6,
    "Céphalée : élément clé de l’interrogatoire pour orienter ?",
    ["Mode d’installation"],
    ["Brutal", "Progressif", "Profil évolutif"],
    "Chronologie",
    "Interrogatoire d’une céphalée : mode d’installation (brutal, rapide, progressif), ancienneté (aiguë, récente, chronique), profil évolutif, caractéristiques (siège, type, intensité), facteurs déclenchants, signes associés, antécédents et médicaments (abus).",
    CEN, saisie=unique("+Mode d’installation", "Groupe sanguin", "Profession", "Couleur des yeux")))
C(Carte("ceph-w-aig", "100-03", "etiologies", "Céphalée aiguë", "single", 6,
    "Céphalée aiguë fébrile avec raideur de nuque : diagnostic ?",
    ["Méningite"],
    ["Syndrome méningé", "Ponction lombaire", "Photophobie"],
    "Cause infectieuse",
    "Causes de céphalée aiguë : hémorragie méningée, méningite ou méningoencéphalite (fièvre, raideur), glaucome aigu (œil rouge), dissection, thrombose veineuse, HTA maligne, intoxication au CO, première crise de migraine.",
    CEN, saisie=unique("+Méningite", "Migraine", "Céphalée de tension", "Névralgie du trijumeau")))
C(Carte("ceph-w-prog", "100-05", "etiologies", "Céphalée d’aggravation progressive", "single", 6,
    "Céphalée progressive matinale avec vomissements en jet : syndrome ?",
    ["Hypertension intracrânienne"],
    ["Œdème papillaire", "Processus expansif", "Imagerie"],
    "Syndrome",
    "Céphalée récente d’aggravation progressive : hypertension intracrânienne (céphalées matinales, vomissements, troubles visuels, œdème papillaire) par processus expansif (tumeur, abcès, hématome sous-dural chronique), thrombose veineuse cérébrale, hypertension intracrânienne idiopathique ; artérite à cellules géantes après 50 ans.",
    CEN, saisie=unique("+Hypertension intracrânienne", "Migraine chronique sans aura", "Céphalée de tension", "Céphalée par abus médicamenteux")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("ceph-y-ur1", "100-02", "maladies", "Glaucome aigu", "multi", 4,
    "Céphalée par glaucome aigu par fermeture de l’angle : signes ?",
    ["Œil rouge douloureux", "Cercle périkératique", "Mydriase aréactive", "Baisse visuelle"],
    ["Œil", "Pupille", "Vision"],
    "Piège digestif",
    "Glaucome aigu par fermeture de l’angle : céphalée, œil rouge douloureux avec cercle périkératique, mydriase aréactive, baisse visuelle ; nausées et vomissements (piège digestif). Traitement hypotonisant puis iridotomie au laser.",
    CEN, saisie=multiple("+Œil rouge douloureux", "+Cercle périkératique", "+Mydriase aréactive", "Acuité visuelle conservée", "Myosis serré", "Écoulement purulent")))
C(Carte("ceph-y-ur2", "100-02", "maladies", "Céphalée en coup de tonnerre", "multi", 5,
    "Céphalée en coup de tonnerre : causes à rechercher ?",
    ["Hémorragie méningée", "Syndrome de vasoconstriction cérébrale réversible", "Dissection artérielle", "Apoplexie hypophysaire"],
    ["Brutal", "Artères", "Hypophyse"],
    "Coup de tonnerre",
    "Céphalée en coup de tonnerre : hémorragie méningée d’abord, puis syndrome de vasoconstriction cérébrale réversible, dissection artérielle cervicale, thrombose veineuse cérébrale, apoplexie hypophysaire.",
    CEN, saisie=multiple("+Hémorragie méningée", "+Syndrome de vasoconstriction cérébrale réversible", "+Dissection artérielle", "Névralgie d’Arnold", "Céphalée de tension", "Migraine sans aura habituelle")))
C(Carte("ceph-y-ur3", "100-02", "signes", "Dissection cervicale", "truefalse", 5,
    "Dissection d’une artère cervicale : vrai ou faux ?",
    ["Vrai"],
    ["Cou", "Nerfs", "Oreille"],
    "Signes locaux",
    "Dissection carotidienne : céphalée ou cervicalgie, Claude Bernard-Horner, acouphène pulsatile, paralysie des nerfs crâniens bas ; risque d’infarctus cérébral.",
    CEN, saisie=vrai_faux("V Un acouphène pulsatile est possible | Une surdité brusque bilatérale est typique",
                         "V Une paralysie des nerfs crâniens bas est possible | Une paralysie faciale périphérique bilatérale est typique",
                         "V Un Claude Bernard-Horner est évocateur | Une mydriase homolatérale est évocatrice")))
C(Carte("ceph-y-dg1", "100-01", "signes", "Céphalée : contexte à préciser", "multi", 5,
    "Céphalée récente : contextes faisant rechercher une cause secondaire ?",
    ["Post-partum", "Traitement anticoagulant", "Immunodépression", "Premier épisode après 50 ans"],
    ["Terrain", "Grossesse", "Âge"],
    "Contexte",
    "Signes d’alarme imposant une recherche de céphalée secondaire : début brutal, céphalée progressive récente, premier épisode après 50 ans, fièvre, signes neurologiques, post-partum, anticoagulant, immunodépression, cancer.",
    CEN, saisie=multiple("+Post-partum", "+Traitement anticoagulant", "Activité sportive régulière", "+Premier épisode après 50 ans", "Migraine connue inchangée", "Céphalée de tension ancienne")))
C(Carte("ceph-y-dg2", "100-01", "signes", "Examen d’une céphalée", "multi", 4,
    "Céphalée : éléments de l’examen clinique ?",
    ["Pression artérielle", "Palpation des artères temporales", "Fond d’œil", "Raideur de nuque"],
    ["Tension", "Horton", "Papille"],
    "Examen",
    "Examen d’une céphalée : pression artérielle, température, raideur de nuque, examen neurologique, palpation des artères temporales après 50 ans, fond d’œil (œdème papillaire d’HTIC), troubles visuels.",
    CEN, saisie=multiple("+Pression artérielle", "Palpation des artères fémorales", "+Fond d’œil", "+Raideur de nuque", "Toucher rectal", "Palpation thyroïdienne isolée")))
C(Carte("ceph-y-dg3", "100-01", "signes", "Céphalée aiguë ou chronique", "truefalse", 4,
    "Démarche devant une céphalée : vrai ou faux ?",
    ["Vrai"],
    ["Ancienneté", "Profil", "Imagerie"],
    "Interrogatoire",
    "L’interrogatoire distingue céphalée aiguë récente (cause secondaire à éliminer), céphalée chronique ancienne (primaire le plus souvent) et céphalée chronique récente progressive (HTIC à craindre).",
    CEN, saisie=vrai_faux("V Une céphalée progressive récente fait craindre une HTIC | Une céphalée progressive récente est de tension par définition",
                         "V Une céphalée ancienne stéréotypée est souvent primaire | Une céphalée ancienne stéréotypée impose une IRM en urgence",
                         "V Une céphalée brutale inhabituelle est une urgence | Une céphalée brutale inhabituelle relève d’un antalgique simple")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("ceph-z-ur1", "100-07", "medicaments", "Algie vasculaire en crise", "truefalse", 5,
    "Crise d’algie vasculaire de la face : vrai ou faux ?",
    ["Vrai"],
    ["Masque", "Injection", "Lenteur"],
    "Traitement",
    "Crise d’algie vasculaire de la face : oxygénothérapie pure au masque haute concentration (12-15 L/min) pendant 15 minutes et/ou sumatriptan sous-cutané ; les triptans oraux sont trop lents.",
    SFEMC, saisie=vrai_faux("V L’oxygène est donné au masque haute concentration | L’oxygène est donné à 1 L/min aux lunettes",
                            "V Le sumatriptan sous-cutané est efficace | Le sumatriptan est contre-indiqué dans l’algie vasculaire",
                            "V Les triptans oraux sont trop lents | Les triptans oraux sont le traitement le plus rapide")))
C(Carte("ceph-z-ur2", "100-07", "medicaments", "Migraine aux urgences", "single", 5,
    "Crise migraineuse sévère aux urgences : classe à éviter ?",
    ["Opioïdes"],
    ["Dépendance", "Abus médicamenteux", "Recommandation"],
    "Traitement",
    "Crise migraineuse sévère : AINS injectable, triptan sous-cutané, antiémétique (métoclopramide) ; éviter les opioïdes ; arrêt des traitements en excès en cas de céphalée par abus médicamenteux.",
    SFEMC, saisie=unique("+Opioïdes", "AINS injectable", "Triptan sous-cutané", "Métoclopramide IV")))
C(Carte("ceph-z-pl1", "100-06", "prises-en-charge", "Ponction lombaire et imagerie", "truefalse", 5,
    "Céphalée aiguë et ponction lombaire : vrai ou faux ?",
    ["Vrai"],
    ["Focalisation", "Antibiotique", "Délai"],
    "Indications",
    "Suspicion de méningite : PL sans imagerie préalable en l’absence de signes de focalisation ; imagerie seulement en cas de signes de localisation ou d’hypertension intracrânienne ; antibiothérapie sans délai si l’imagerie retarde la ponction. Suspicion d’HSA : scanner cérébral sans injection en urgence (sensibilité décroissante après 6 h), PL si normal.",
    CEN, saisie=vrai_faux("V Sans signe de focalisation, la PL se fait sans imagerie | Une imagerie précède la PL quel que soit l’examen neurologique",
                          "V L’antibiothérapie ne doit pas attendre l’imagerie | L’antibiothérapie attend le résultat du scanner",
                          "V La sensibilité du scanner pour l’HSA baisse après 6 h | La sensibilité du scanner augmente avec le temps")))
C(Carte("ceph-z-pl2", "100-06", "prises-en-charge", "Hospitalisation", "multi", 5,
    "Céphalée aiguë : situations imposant l’hospitalisation ?",
    ["Céphalée en coup de tonnerre", "Fièvre avec raideur méningée", "Signes de focalisation"],
    ["Brutal", "Méninges", "Déficit"],
    "Orientation",
    "Hospitalisation devant une céphalée brutale (coup de tonnerre), un syndrome méningé fébrile, des signes de focalisation, d’hypertension intracrânienne ou des troubles de conscience.",
    CEN, saisie=multiple("+Céphalée en coup de tonnerre", "+Fièvre avec raideur méningée", "+Signes de focalisation", "Migraine typique connue soulagée", "Céphalée de tension habituelle")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("ceph-u-trip", "100-09", "medicaments", "Triptans et aura", "single", 5,
    "Migraine avec aura : moment de prise du triptan ?",
    ["Au début de la céphalée"],
    ["Aura", "Délai", "Efficacité"],
    "Moment de prise",
    "Le traitement de crise est pris au début de la céphalée ; pour les triptans, pas pendant l’aura (inefficaces) mais dès le début de la douleur ; triptan d’emblée si crises sévères.",
    SFEMC, saisie=unique("+Au début de la céphalée", "Dès le début de l’aura visuelle", "Après 6 heures de céphalée", "La veille, en prévention")))
C(Carte("ceph-u-fond", "100-09", "medicaments", "Traitement de fond", "truefalse", 5,
    "Céphalées primaires, traitement de fond : vrai ou faux ?",
    ["Si crises fréquentes, anti-CGRP en recours"],
    ["Fréquence", "Échecs", "Biothérapie"],
    "Fond",
    "Un traitement de fond est proposé si les crises sont fréquentes ou invalidantes ou en cas d’abus médicamenteux ; anticorps anti-CGRP en cas d’échec d’au moins deux traitements de fond.",
    SFEMC, saisie=vrai_faux("V Il est proposé si les crises sont fréquentes | Il est proposé dès la première crise",
                            "V Les anti-CGRP viennent après échec d’au moins deux traitements | Les anti-CGRP sont le premier choix",
                            "V Un abus médicamenteux peut le justifier | Un abus médicamenteux le contre-indique")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("ceph-q-aig1", "100-03", "imagerie", "SVCR : artériographie", "single", 6,
    "SVCR : aspect artériel typique en angio-imagerie ?",
    ["Sténoses en collier de perles"],
    ["Réversible", "Vasoconstriction", "Segmentaire"],
    "Imagerie",
    "Causes de céphalée aiguë : HSA, dissection, TVC, syndrome de vasoconstriction cérébrale réversible (coups de tonnerre répétés, post-partum, vasoactifs ; sténoses artérielles diffuses en collier de perles), AVC, méningite, glaucome aigu, première crise de migraine.",
    CEN, saisie=unique("+Sténoses en collier de perles", "Anévrisme sacciforme", "Occlusion carotidienne", "Malformation artérioveineuse")))
C(Carte("ceph-q-aig2", "100-03", "etiologies", "Dissection", "single", 5,
    "Céphalée ou cervicalgie brutale avec Claude Bernard-Horner : diagnostic ?",
    ["Dissection carotidienne"],
    ["Paroi", "Cou", "Myosis"],
    "Cause",
    "Une douleur cervicale ou céphalée unilatérale brutale avec syndrome de Claude Bernard-Horner évoque une dissection de l’artère carotide interne.",
    CEN, saisie=unique("+Dissection carotidienne", "Migraine avec aura typique", "Algie vasculaire de la face", "Glaucome aigu")))
C(Carte("ceph-q-aig3", "100-03", "etiologies", "Glaucome aigu", "single", 5,
    "Céphalée aiguë avec œil rouge douloureux et baisse visuelle : cause ?",
    ["Glaucome aigu par fermeture de l’angle"],
    ["Pression", "Mydriase", "Ophtalmologie"],
    "Cause",
    "Le glaucome aigu par fermeture de l’angle donne une céphalée ou douleur orbitaire brutale, œil rouge, baisse visuelle, mydriase aréactive, nausées.",
    CEN, saisie=unique("+Glaucome aigu par fermeture de l’angle", "Conjonctivite virale", "Migraine ophtalmique", "Sinusite frontale aiguë")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("ceph-r-agg1", "100-05", "etiologies", "Céphalée progressive", "match", 5,
    "Associer céphalée d’aggravation progressive et cause",
    ["Associer"],
    ["Toux", "Vigilance"],
    "Étiologies",
    "Processus expansif : céphalées aggravées par la toux et le décubitus, vomissements, puis troubles de vigilance ; hématome sous-dural chronique ; thrombose veineuse cérébrale ; artérite à cellules géantes après 50 ans : claudication de la mâchoire, syndrome inflammatoire ; hypertension intracrânienne idiopathique.",
    CEN, saisie=appariement(("Claudication de la mâchoire", "Artérite à cellules géantes"), ("Aggravation à la toux", "Processus expansif"), ("Post-partum et déficit", "Thrombose veineuse cérébrale"), ("Sujet âgé sous anticoagulant", "Hématome sous-dural"))))
C(Carte("ceph-r-im1", "100-08", "imagerie", "Céphalée brutale : imagerie", "order", 4,
    "Céphalée brutale : ordonner les examens",
    ["Ordonner"],
    ["Urgence", "Méninges"],
    "Imagerie",
    "Céphalée aiguë inhabituelle : scanner cérébral sans injection en urgence (hémorragie méningée), ponction lombaire si scanner normal, puis angioscanner si hémorragie ; IRM selon le contexte. Enfant : même logique ; imagerie si cassure de croissance, âge inférieur à 3 ans, signes neurologiques.",
    SFEMC, saisie=ordre("Scanner sans injection", "Ponction lombaire si normal", "Angioscanner")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("ceph-i-chr1", "100-04", "maladies", "Céphalées chroniques : profils", "match", 5,
    "Céphalée et caractéristique : appariez.",
    ["Appariement"],
    ["Chronique", "Épisodique"],
    "Profils",
    "Abus médicamenteux : traitements de crise pris de façon excessive depuis plus de 3 mois. Céphalée de tension : légère à modérée, en étau, sans aggravation à l’effort. Algie vasculaire : ptosis et larmoiement homolatéraux. Névralgie du trijumeau : zone gâchette. Migraine : modérée à sévère, photophonophobie.",
    ICHD, saisie=appariement(("Abus médicamenteux", "Traitements de crise depuis plus de 3 mois"), ("Céphalée de tension", "Intensité légère à modérée"), ("Algie vasculaire de la face", "Ptosis homolatéral"), ("Névralgie du trijumeau", "Zone gâchette"))))
C(Carte("ceph-i-chr2", "100-04", "seuils", "Abus médicamenteux : seuil", "unique", 5,
    "Céphalée par abus de triptans : seuil mensuel ?",
    ["10 jours par mois ou plus"],
    ["Plus de 3 mois", "Chronique"],
    "Triptans",
    "Céphalée par abus médicamenteux : céphalée ≥ 15 jours par mois chez un patient céphalalgique, prenant ses traitements de crise de façon excessive depuis plus de 3 mois : ≥ 10 jours/mois pour triptans, opioïdes, ergotés ou associations ; ≥ 15 jours/mois pour paracétamol ou AINS.",
    ICHD, saisie=unique("+10 jours par mois ou plus", "4 jours par mois ou plus", "20 jours par mois ou plus", "2 jours par semaine ou plus")))
C(Carte("ceph-i-chr3", "100-04", "signes", "Migraine chronique", "vrai_faux", 5,
    "Céphalées chroniques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Quinze jours", "Intensité"],
    "Distinction",
    "Migraine : douleur modérée à sévère, aggravée par l’effort, avec nausées ou photophonophobie. Céphalée de tension : légère à modérée, en étau, non aggravée par l’effort.",
    ICHD, saisie=vrai_faux("V Tension : intensité légère à modérée | Tension : intensité sévère", "V Migraine aggravée par l’effort | Migraine soulagée par l’effort", "F Tension avec photophonophobie franche | Tension sans photophonophobie franche")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("ceph-p-aig1", "100-03", "maladies", "Céphalée aiguë : causes", "match", 4,
    "Céphalée aiguë et contexte : appariez.",
    ["Appariement"],
    ["Tête", "Contexte"],
    "Étiologie",
    "Coups de tonnerre répétés, post-partum ou vasoconstricteurs, réversibles en moins de 3 mois : syndrome de vasoconstriction cérébrale réversible. Douleur orbitaire brutale avec œil rouge et mydriase : glaucome aigu par fermeture de l’angle. Céphalée avec déficit focal : hématome intracérébral. Céphalée pulsatile avec aura, antécédents familiaux : première crise de migraine.",
    CEN, saisie=appariement(("Coups de tonnerre répétés", "Vasoconstriction réversible"), ("Douleur orbitaire et œil rouge", "Glaucome aigu"), ("Céphalée avec déficit focal", "Hématome intracérébral"))))
C(Carte("ceph-p-aig2", "100-03", "maladies", "Vasoconstriction cérébrale réversible", "truefalse", 4,
    "Syndrome de vasoconstriction cérébrale réversible : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tête", "Artères"],
    "Clinique",
    "Coups de tonnerre répétés sur quelques jours, favorisés par le post-partum et les vasoconstricteurs ; sténoses artérielles réversibles en moins de 3 mois.",
    CEN, saisie=vrai_faux("V Coups de tonnerre répétés | Céphalée unique progressive", "V Favorisé par le post-partum | Protégé par le post-partum", "V Réversible en moins de 3 mois | Sténoses définitives")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("ceph-a3-pl1", "100-06", "prises-en-charge", "Ponction lombaire : imagerie préalable", "multiple", 2,
    "Méningite suspectée : situations imposant une imagerie avant la ponction lombaire ?",
    ["Signes de localisation", "Crises épileptiques", "Troubles de conscience sévères"],
    ["Céphalée", "LCS"],
    "Préalable",
    "Céphalée aiguë grave : hospitalisation, scanner cérébral sans injection en urgence et angio-imagerie selon le contexte (hémorragie méningée, thrombose veineuse, dissection). Méningite : ponction lombaire précédée d’une imagerie seulement en cas de signes de localisation, de crises épileptiques, de troubles de conscience sévères ou de signes d’hypertension intracrânienne.",
    SFEMC, saisie=multiple("+Signes de localisation", "+Crises épileptiques", "+Troubles de conscience sévères", "Fièvre à 40 °C", "Purpura des membres")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("ceph-b3-avf1", "100-07", "medicaments", "Algie vasculaire : oxygène", "unique", 2,
    "Crise d’algie vasculaire de la face : modalités de l’oxygène ?",
    ["12-15 L/min pendant 15 minutes"],
    ["Orbite", "Crise"],
    "Oxygène",
    "Crise migraineuse sévère aux urgences : repos au calme, AINS injectable, triptan, antiémétique ; éviter les opioïdes. Algie vasculaire de la face (diagnostic certain) : oxygène pur au masque haut débit (12-15 L/min) pendant 15 minutes et/ou sumatriptan sous-cutané. Traitement de fond en période ; arrêt des traitements en excès en cas de céphalée par abus médicamenteux.",
    SFEMC, saisie=unique("+12-15 L/min pendant 15 minutes", "2 L/min aux lunettes", "6 L/min pendant 2 heures", "Oxygène hyperbare en caisson dédié")))
C(Carte("ceph-b3-fond1", "100-09", "prises-en-charge", "Migraine : indication du traitement de fond", "unique", 2,
    "Migraine : fréquence des crises justifiant un traitement de fond ?",
    ["Environ 3 à 4 crises par mois"],
    ["Migraine", "Prévention"],
    "Seuil",
    "Traitement de crise : AINS ou triptan pris tôt (pas pendant l’aura pour les triptans), moins de 8-10 jours de prise par mois ; traitement de fond si crises fréquentes (environ 3 à 4 par mois) ou invalidantes : propranolol, métoprolol, amitriptyline, topiramate ; prise en charge non médicamenteuse (relaxation, TCC), gestion des facteurs déclenchants. Céphalée de tension épisodique : antalgique ponctuel.",
    SFEMC, saisie=unique("+Environ 3 à 4 crises par mois", "Une crise par an", "Une crise par trimestre", "Plus de 20 crises par mois, quotidiennes")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("ceph-c3-dis1", "100-02", "prises-en-charge", "Dissection cervicale : risque", "unique", 2,
    "Dissection d’une artère cervicale : complication à prévenir ?",
    ["Infarctus cérébral"],
    ["Céphalée", "Artère"],
    "Risque",
    "Céphalées aiguës nécessitant une prise en charge urgente : hémorragie méningée (coup de tonnerre), dissection d’une artère cervicale (céphalée, cervicalgie, Claude Bernard-Horner : risque d’AVC ischémique, d’infarctus cérébral), glaucome aigu par fermeture de l’angle (œil rouge, mydriase, vomissements, piège digestif ; traitement hypotonisant puis iridotomie au laser), méningite, HTIC, Horton.",
    CEN, saisie=unique("+Infarctus cérébral", "Hémorragie méningée", "Glaucome aigu", "Méningite purulente")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("ceph-g3-hsa1", "100-07", "imagerie", "Céphalée brutale : imagerie", "unique", 2,
    "Céphalée en coup de tonnerre : premier examen ?",
    ["Scanner cérébral sans injection"],
    ["Céphalée", "Urgence"],
    "Examen",
    "Céphalée brutale (coup de tonnerre) : hémorragie sous-arachnoïdienne jusqu’à preuve du contraire ; scanner cérébral sans injection en urgence (sensibilité maximale les premières heures), ponction lombaire si scanner normal (pigments, à distance de 6-12 h) ; angioscanner ; autres causes : dissection, SVCR, thrombose veineuse, apoplexie hypophysaire.",
    SFEMC, saisie=unique("+Scanner cérébral sans injection", "IRM programmée sous 8 jours", "Électroencéphalogramme de veille et sommeil", "Radiographie des sinus")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("ceph-h3-urg1", "100-02", "maladies", "Céphalée aiguë : causes urgentes", "match", 3,
    "Associer chaque céphalée urgente à son indice",
    ["Appariement"],
    ["Tête", "Urgence"],
    "Urgences",
    "Céphalées aiguës urgentes : hémorragie sous-arachnoïdienne (coup de tonnerre) ; glaucome aigu par fermeture de l’angle : douleur oculaire, œil rouge, mydriase, piège digestif (nausées) ; dissection artérielle cervicale : cervicalgie, Claude Bernard-Horner, risque d’AVC ischémique (angio-IRM) ; syndrome de vasoconstriction cérébrale réversible : céphalées en coup de tonnerre récurrentes.",
    CEN, saisie=appariement(("Glaucome aigu", "Œil rouge et mydriase"), ("Dissection cervicale", "Claude Bernard-Horner"), ("Vasoconstriction cérébrale réversible", "Coups de tonnerre récurrents"), ("Hémorragie méningée", "Coup de tonnerre unique"))))
C(Carte("ceph-h3-glau1", "100-02", "prises-en-charge", "Glaucome aigu : traitement", "order", 3,
    "Glaucome aigu par fermeture de l’angle : ordonner la prise en charge",
    ["Ordre"],
    ["Œil", "Urgence"],
    "Glaucome",
    "Glaucome aigu par fermeture de l’angle : douleur oculaire, œil rouge, baisse visuelle, nausées (piège digestif) ; traitement hypotonisant (acétazolamide, collyres, mannitol) puis iridotomie au laser bilatérale.",
    CEN, saisie=ordre("Traitement hypotonisant en urgence", "Iridotomie au laser de l’œil atteint", "Iridotomie préventive de l’œil adelphe")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("ceph-l3-urg1", "100-07", "prises-en-charge", "Céphalées aux urgences : traitement", "multiple", 2,
    "Céphalée aux urgences : conduites adaptées ?",
    ["Scanner sans injection si céphalée brutale", "Ponction lombaire si scanner normal", "Oxygène 12-15 L/min dans l’algie vasculaire"],
    ["Tête", "Urgences"],
    "Urgences",
    "Céphalée brutale : hémorragie sous-arachnoïdienne jusqu’à preuve du contraire : scanner sans injection (sensibilité maximale les premières heures), ponction lombaire si scanner normal ; crise migraineuse sévère : AINS ou triptan, antiémétique ; algie vasculaire : oxygène 12-15 L/min au masque pendant 15 minutes et/ou sumatriptan sous-cutané ; céphalée par abus médicamenteux : arrêt des traitements en excès ; la morphine n’est pas recommandée dans la migraine.",
    CEN, saisie=multiple("+Scanner sans injection si céphalée brutale", "+Ponction lombaire si scanner normal", "+Oxygène 12-15 L/min dans l’algie vasculaire", "Morphine dans la crise migraineuse", "Ponction lombaire avant le scanner")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("ceph-o3-urg1", "100-07", "prises-en-charge", "Céphalée brutale aux urgences", "order", 2,
    "Céphalée brutale aux urgences : remettre la démarche dans l’ordre",
    ["Ordre"],
    ["Tête", "Urgence"],
    "Céphalée brutale",
    "Céphalée brutale en coup de tonnerre : hémorragie sous-arachnoïdienne jusqu’à preuve du contraire ; scanner cérébral sans injection en urgence (sensibilité maximale les premières heures), ponction lombaire si scanner normal à distance de 6-12 h (xanthochromie), puis angio-scanner ou angio-IRM selon le résultat ; antalgiques non anticoagulants.",
    CEN, saisie=ordre("Scanner cérébral sans injection", "Ponction lombaire si scanner normal", "Recherche de pigments sanguins", "Angio-scanner si hémorragie")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("ceph-q3-pl1", "100-07", "prises-en-charge", "Coup de tonnerre : délai de la ponction lombaire", "unique", 2,
    "Céphalée en coup de tonnerre, scanner normal : quand faire la ponction lombaire ?",
    ["6 à 12 h après le début"],
    ["Tête", "Urgence"],
    "Délai",
    "Céphalée brutale en coup de tonnerre : hémorragie sous-arachnoïdienne jusqu’à preuve du contraire ; scanner cérébral sans injection (sensibilité maximale les premières heures) ; s’il est normal, ponction lombaire à distance de 6-12 h du début (recherche de xanthochromie) ; crise migraineuse sévère : AINS injectable, triptan sous-cutané, antiémétique ; céphalée par abus médicamenteux : arrêt des traitements en excès.",
    CEN, saisie=unique("+6 à 12 h après le début", "Immédiatement", "Après 72 h", "Inutile si scanner normal")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("ceph-r3-abu1", "100-07", "prises-en-charge", "Céphalée par abus médicamenteux : traitement", "unique", 2,
    "Céphalée par abus médicamenteux : mesure thérapeutique principale ?",
    ["Sevrage de l’antalgique"],
    ["Antalgiques", "Chronicité"],
    "Traitement",
    "Céphalée par abus médicamenteux (prise d’antalgiques ou de triptans plus de 10 à 15 jours par mois) : le traitement repose sur l’arrêt des traitements en excès (sevrage), associé à un traitement de fond de la céphalée primaire sous-jacente ; aux urgences, toute céphalée brutale reste une hémorragie sous-arachnoïdienne jusqu’à preuve du contraire.",
    CEN, saisie=unique("+Sevrage de l’antalgique", "Augmentation des triptans", "Opioïdes au long cours", "Ponction lombaire évacuatrice")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("ceph-s3-ang1", "100-06", "etiologies", "Céphalée aiguë : causes vasculaires", "multiple", 2,
    "Céphalée aiguë à scanner normal : causes vasculaires recherchées par angio-imagerie ?",
    ["Thrombose veineuse cérébrale", "Dissection artérielle cervicale", "Vasoconstriction cérébrale réversible"],
    ["Céphalée", "Vaisseaux"],
    "Angio-imagerie",
    "Céphalée aiguë inhabituelle : hospitalisation, scanner cérébral sans injection en urgence puis ponction lombaire si normal (elle est différée après imagerie en cas de signes d’hypertension intracrânienne) ; angio-imagerie selon le contexte à la recherche d’une thrombose veineuse cérébrale, d’une dissection artérielle cervicale, d’un syndrome de vasoconstriction cérébrale réversible ou d’un anévrisme.",
    CEN, saisie=multiple("+Thrombose veineuse cérébrale", "+Dissection artérielle cervicale", "+Vasoconstriction cérébrale réversible", "Migraine sans aura", "Céphalée de tension")))
C(Carte("ceph-s3-ten1", "100-09", "medicaments", "Céphalée de tension : crise", "unique", 2,
    "Céphalée de tension épisodique : traitement de crise ?",
    ["Paracétamol ou AINS"],
    ["Tête", "Crise"],
    "Traitement",
    "Céphalées primaires : migraine (triptan dès le début de la céphalée, pas pendant l’aura ; traitement de fond si crises fréquentes), céphalée de tension épisodique (paracétamol ou AINS, limiter la prise pour éviter l’abus médicamenteux), prise en charge non médicamenteuse et gestion des facteurs déclenchants.",
    SFEMC, saisie=unique("+Paracétamol ou AINS", "Triptan en première intention", "Tramadol systématique", "Dérivé de l’ergot de seigle")))
C(Carte("ceph-s3-pap1", "100-01", "signes", "Céphalée et œdème papillaire", "unique", 2,
    "Céphalée avec œdème papillaire au fond d’œil : orientation ?",
    ["Hypertension intracrânienne"],
    ["Tête", "Œil"],
    "Orientation",
    "L’interrogatoire distingue céphalée aiguë récente et céphalée chronique ; signes d’alarme imposant une recherche de céphalée secondaire : début brutal, fièvre, signes neurologiques, œdème papillaire d’HTIC, âge > 50 ans, cancer ou immunodépression ; toute céphalée inhabituelle fait chercher une cause secondaire à éliminer.",
    CEN, saisie=unique("+Hypertension intracrânienne", "Migraine avec aura", "Céphalée de tension épisodique", "Algie vasculaire de la face")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("ceph-t3-enf1", "100-08", "imagerie", "Céphalée de l’enfant et croissance", "unique", 2,
    "Céphalées chroniques de l’enfant avec cassure de la courbe de croissance : conduite ?",
    ["IRM cérébrale"],
    ["Enfant", "Tête"],
    "Conduite",
    "Imagerie devant une céphalée : céphalée brutale, scanner sans injection puis angioscanner si hémorragie ; IRM selon le contexte devant des signes d’alarme ; chez l’enfant, même logique, imagerie si cassure de croissance, signes neurologiques ou d’HTIC ; pas d’imagerie pour une migraine typique.",
    CEN, saisie=unique("+IRM cérébrale", "Traitement antimigraineux de fond", "Bilan orthophonique", "Surveillance")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-100-01", "100-01", "signes", "Céphalée", "unique", 5,
    "Céphalée posturale, pire debout, soulagée couché : mécanisme ?",
    ["Hypotension du LCS"],
    ["Brèche durale", "Ponction récente"],
    "Sémiologie",
    "Repos, hydratation, caféine puis blood-patch.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Hypotension du LCS", "Hypertension intracrânienne", "Sinusite", "Migraine")))
C(Carte("v70-100-02", "100-01", "maladies", "Céphalée", "unique", 5,
    "Femme jeune obèse, œdème papillaire, IRM normale : diagnostic ?",
    ["HTIC idiopathique"],
    ["Éclipses visuelles", "Pression du LCS > 25 cm d’eau"],
    "Repère",
    "Perte de poids, acétazolamide et surveillance visuelle ; éliminer une thrombose veineuse.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+HTIC idiopathique", "Tumeur frontale", "Méningite chronique", "Névrite optique")))
C(Carte("v70-100-03", "100-05", "etiologies", "Céphalée progressive", "unique", 5,
    "Alcoolique anticoagulé, céphalées et ralentissement depuis 3 semaines : cause ?",
    ["Hématome sous-dural chronique"],
    ["Chute parfois oubliée", "Croissant hypodense"],
    "Étiologie",
    "Le sous-dural chronique du sujet âgé ou alcoolique : scanner, évacuation par trou de trépan.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Hématome sous-dural chronique", "Hématome extradural", "Hémorragie méningée", "Migraine")))
C(Carte("v70-100-04", "100-05", "etiologies", "Céphalée progressive", "unique", 5,
    "Céphalée récente, claudication de la mâchoire à 75 ans : examen de confirmation ?",
    ["Biopsie temporale"],
    ["CRP élevée", "Ne pas retarder les corticoïdes"],
    "Exploration",
    "La maladie de Horton se traite sans attendre la biopsie ou l’écho-Doppler (halo).",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Biopsie temporale", "Scanner cérébral", "Fond d’œil", "Ponction lombaire")))
C(Carte("v70-100-05", "100-06", "biologie", "Céphalée", "unique", 5,
    "Ponction lombaire : que faire pour distinguer piqûre et hémorragie méningée ?",
    ["Épreuve des 3 tubes"],
    ["Éclaircissement progressif", "Xanthochromie"],
    "Biologie",
    "Un liquide qui s’éclaircit évoque une piqûre vasculaire ; uniformément rouge et xanthochrome, une hémorragie.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Épreuve des 3 tubes", "Culture prolongée", "Glycorachie", "Pression sanguine")))
C(Carte("v70-100-06", "100-08", "imagerie", "Céphalée", "unique", 5,
    "Céphalée de l’enfant : signe de l’examen imposant une imagerie rapide ?",
    ["Ataxie"],
    ["Tumeur de la fosse postérieure", "Vomissements matinaux"],
    "Exploration",
    "Ataxie, torticolis, vomissements matinaux et œdème papillaire évoquent une tumeur de la fosse postérieure.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Ataxie", "Photophobie", "Pâleur", "Fatigue")))
C(Carte("v70-100-07", "100-08", "imagerie", "Céphalée", "unique", 5,
    "Céphalée à l’effort ou au rapport sexuel, brutale : que rechercher ?",
    ["Hémorragie méningée"],
    ["Première crise", "Angioscanner"],
    "Imagerie",
    "Une céphalée coïtale inaugurale est une hémorragie méningée ou un SVCR jusqu’à preuve du contraire.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Hémorragie méningée", "Thrombophlébite faciale", "Sinusite", "Migraine")))
C(Carte("v70-100-08", "100-09", "medicaments", "Céphalée", "unique", 5,
    "Bêtabloquant et migraine : lequel a l’AMM en traitement de fond ?",
    ["Propranolol"],
    ["Aussi métoprolol", "Contre-indiqué si asthme"],
    "Repère",
    "Propranolol et métoprolol sont utilisés en première intention.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Propranolol", "Bisoprolol", "Sotalol", "Nébivolol")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-100-09", "100-05", "etiologies", "Céphalées", "unique", 4,
    "Femme jeune sous pilule, céphalée progressive et crise : quelle cause ?",
    ["Thrombose veineuse cérébrale"],
    ["Veinographie", "Anticoagulants"],
    "Étiologie",
    "Céphalée, crise, œdème papillaire : IRM avec veinographie.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Thrombose veineuse cérébrale", "Anévrisme intracrânien rompu", "Migraine avec aura", "Sinusite sphénoïdale")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-100-10", "100-05", "complications", "Céphalée progressive", "unique", 7,
    "Céphalées et éclipses visuelles : quelle complication craindre ?",
    ["Cécité"],
    ["Œdème papillaire", "Hypertension intracrânienne"],
    "Repère",
    "L’atrophie optique suit un œdème papillaire prolongé.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Cécité", "Surdité", "Vertige", "Diplopie définitive")))
C(Carte("v70-100-11", "100-06", "imagerie", "Céphalée aiguë", "unique", 7,
    "Céphalée brutale, scanner normal, LCR normal : quelle imagerie faire ?",
    ["Angioscanner"],
    ["Dissection ou vasoconstriction", "Vaisseaux cervicaux inclus"],
    "Repère",
    "L’IRM avec angio-IRM peut aussi répondre.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Angioscanner", "Panoramique dentaire", "Scintigraphie", "Doppler des membres")))
C(Carte("v70-100-12", "100-08", "imagerie", "Céphalée chronique", "unique", 7,
    "Céphalée chronique avec papilles gonflées : quelle imagerie ?",
    ["IRM avec veinographie"],
    ["Processus expansif", "Thrombose veineuse"],
    "Repère",
    "Sans cause : ponction lombaire avec mesure de pression.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+IRM avec veinographie", "Potentiels évoqués", "Scanner des sinus", "Radiographie cervicale")))
C(Carte("v70-100-13", "100-08", "prises-en-charge", "Céphalée", "unique", 5,
    "Céphalée aiguë inhabituelle avec fièvre : où se passe le bilan ?",
    ["Aux urgences"],
    ["Méningite possible", "Examen neurologique"],
    "Exploration",
    "Toute céphalée récente et inhabituelle est secondaire jusqu’à preuve du contraire.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Aux urgences", "En ville sous huit jours", "En cure", "En téléconsultation")))
C(Carte("v70-100-14", "100-09", "medicaments", "Céphalée de tension", "unique", 6,
    "Céphalée de tension chronique : quel traitement de fond ?",
    ["Amitriptyline"],
    ["Tricyclique", "Faible dose le soir"],
    "Repère",
    "La relaxation est une aide validée.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Amitriptyline", "Sumatriptan", "Vérapamil", "Indométacine")))
C(Carte("v70-100-15", "100-09", "medicaments", "Migraine", "unique", 6,
    "Triptan : quel antécédent l’interdit ?",
    ["Infarctus"],
    ["Vasoconstriction", "AVC également"],
    "Traitement",
    "Hypertension non contrôlée et artériopathie sont aussi des contre-indications.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Infarctus", "Asthme", "Ulcère guéri", "Épilepsie")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-100-16", "100-01", "seuils", "Céphalées", "unique", 7,
    "Céphalées chroniques quotidiennes : combien de jours par mois ?",
    ["15 jours"],
    ["Depuis plus de 3 mois", "Abus d’antalgiques"],
    "Durée",
    "Deux grandes causes : migraine chronique et céphalée de tension.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+15 jours", "3 jours", "8 jours", "28 jours")))
C(Carte("v70-100-17", "100-02", "maladies", "Céphalées", "unique", 6,
    "Mal de tête de plusieurs occupants d’un logement chauffé au poêle : quelle cause ?",
    ["Intoxication au CO"],
    ["Hiver", "Vertiges, nausées"],
    "Diagnostic",
    "Aérer, évacuer, oxygène, HbCO.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Intoxication au CO", "Méningite", "Migraine familiale", "Hypertension artérielle")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-100-18", "100-06", "prises-en-charge", "Céphalée", "unique", 7,
    "Céphalée et fièvre au retour des tropiques : quel examen avant la ponction lombaire ?",
    ["Frottis sanguin"],
    ["Retour depuis moins de trois mois", "Résultat en 2 heures"],
    "Exploration",
    "Goutte épaisse associée.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Frottis sanguin", "Électroencéphalogramme", "Fond d’œil seul", "Test à la grippe seul")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-100-19", "100-02", "signes", "Céphalées secondaires", "unique", 7,
    "Céphalée et baisse de la vue pendant la grossesse : que mesurer d’abord ?",
    ["Pression artérielle"],
    ["Prééclampsie sévère", "Phosphènes"],
    "Sémiologie",
    "Puis protéinurie.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Pression artérielle", "Glycémie", "Bandelette nasale", "Fréquence cardiaque")))
C(Carte("v70-100-20", "100-06", "imagerie", "Céphalées secondaires", "unique", 7,
    "Ponction lombaire : quand le LCR devient-il jaunâtre après une hémorragie ?",
    ["Après 6 à 12 heures"],
    ["Dégradation de l’hémoglobine", "Spectrophotométrie"],
    "Délai",
    "Disparaît en deux à trois semaines.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Après 6 à 12 heures", "Immédiatement", "Après 5 minutes", "Après 6 mois")))
C(Carte("v70-100-21", "100-06", "imagerie", "Céphalées secondaires", "unique", 7,
    "Suspicion d’HTIC avec signes focaux : dans quel ordre examiner ?",
    ["Imagerie avant ponction"],
    ["Risque d’engagement", "Antibiotique si fébrile"],
    "Repère",
    "Pas de retard thérapeutique.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Imagerie avant ponction", "Ponction avant imagerie", "Ponction seule", "EEG d’abord")))
C(Carte("v70-100-22", "100-08", "imagerie", "Céphalées secondaires", "unique", 7,
    "Migraine connue : quel changement justifie une IRM ?",
    ["Modification du rythme"],
    ["Aggravation récente", "Résistance"],
    "Imagerie",
    "Aussi si signe neurologique.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Modification du rythme", "Même crise que d’habitude", "Crise au réveil d’un dimanche", "Crise calmée par triptan")))
C(Carte("v70-100-23", "100-09", "complications", "Céphalées primaires", "unique", 7,
    "Algie vasculaire de la face : quel traitement de fond en première intention ?",
    ["Vérapamil"],
    ["ECG avant et pendant", "Doses élevées"],
    "Traitement",
    "Crise : oxygène ou sumatriptan injectable.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Vérapamil", "Propranolol", "Amitriptyline", "Topiramate seul")))
C(Carte("v71-100-01", "100-02", "maladies", "Mal à l’œil, mal au ventre", "unique", 2,
    "Halos colorés, œil dur et vomissements : quelle urgence ophtalmologique ?",
    ["Glaucome aigu par fermeture"],
    ["Pression > 50 mmHg", "Semi-mydriase"],
    "Urgence",
    "Un anticholinergique peut la déclencher.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Glaucome aigu par fermeture", "Kératite virale", "Uvéite antérieure", "Décollement de rétine")))
C(Carte("v71-100-02", "100-02", "maladies", "Le pire en une seconde", "unique", 1,
    "Coup de tonnerre et raideur : quel diagnostic éliminer par scanner ?",
    ["Hémorragie méningée"],
    ["Rupture d’anévrisme", "Scanner sans injection"],
    "Diagnostic",
    "Après six heures, un scanner normal impose une ponction.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Hémorragie méningée", "Migraine sans aura", "Algie vasculaire de la face", "Sinusite sphénoïdale")))
C(Carte("v71-100-03", "100-02", "maladies", "La paupière tombe après le ski", "unique", 3,
    "Ptosis, myosis et cou douloureux : quelle lésion artérielle ?",
    ["Dissection carotidienne"],
    ["Sujet jeune", "Hématome pariétal"],
    "Lésion",
    "L’IRM en T1 avec saturation de graisse montre l’hématome.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Dissection carotidienne", "Anévrisme de l’aorte", "Artérite temporale", "Thrombose veineuse cérébrale")))
C(Carte("v71-100-04", "100-02", "complications", "Protéger le cerveau", "unique", 3,
    "Vaisseau du cou disséqué : quel accident l’antithrombotique veut-il éviter ?",
    ["Infarctus cérébral"],
    ["Embolie d’aval", "Trois à six mois"],
    "Accident",
    "Il survient surtout dans les premiers jours.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Infarctus cérébral", "Hydrocéphalie", "Rupture dans les sinus", "Méningite aseptique")))
C(Carte("v71-100-05", "100-02", "etiologies", "Le chat aussi est malade", "unique", 2,
    "Maux de tête en famille l’hiver, soulagés dehors : quelle cause ?",
    ["Intoxication au CO"],
    ["HbCO", "Oxygène au masque"],
    "Cause",
    "La SpO2 peut rester faussement normale.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Intoxication au CO", "Grippe saisonnière", "Allergie aux acariens", "Sinusite collective")))
C(Carte("v71-100-06", "100-02", "prises-en-charge", "Des mouches à sept mois", "unique", 1,
    "Enceinte de 33 SA, phosphènes : quelle mesure faire en premier ?",
    ["Pression artérielle"],
    ["Bandelette urinaire", "Pré-éclampsie"],
    "Mesure",
    "Une valeur de 160/110 ou plus est une urgence.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Pression artérielle", "Glycémie capillaire", "Acuité visuelle", "Hauteur utérine")))
C(Carte("v71-100-07", "100-06", "prises-en-charge", "Mesurer et soulager", "unique", 2,
    "Hypertension intracrânienne idiopathique : quel geste mesure la pression et soulage ?",
    ["Ponction lombaire"],
    ["Imagerie veineuse avant", "Position allongée"],
    "Geste",
    "Une thrombose veineuse doit être écartée avant.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Ponction lombaire", "Trépanation frontale", "Infiltration occipitale", "Blood-patch")))
C(Carte("v71-100-08", "100-06", "biologie", "Le tube après centrifugation", "unique", 2,
    "Surnageant jaune du LCR après centrifugation : quel terme ?",
    ["Xanthochromie"],
    ["Bilirubine", "Hémorragie ancienne"],
    "Terme",
    "Elle distingue une hémorragie vraie d’une piqûre traumatique.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Xanthochromie", "Turbidité purulente", "Chylorachie", "Hypoglycorachie")))
C(Carte("v71-100-09", "100-06", "imagerie", "À la recherche de l’anévrisme", "unique", 1,
    "Hémorragie méningée confirmée : quel examen localise l’anévrisme en premier ?",
    ["Angioscanner"],
    ["Produit de contraste", "Polygone de Willis"],
    "Imagerie",
    "L’artériographie vient ensuite pour traiter.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Angioscanner", "Doppler des carotides", "Scintigraphie cérébrale", "Radiographie du crâne")))
C(Carte("v71-100-10", "100-06", "biologie", "Le parasite avant tout", "unique", 1,
    "Quel examen confirme un paludisme chez un voyageur céphalalgique ?",
    ["Frottis sanguin"],
    ["Goutte épaisse associée", "Résultat en deux heures"],
    "Examen",
    "Le résultat est attendu en moins de deux heures.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Frottis sanguin", "Ponction de moelle osseuse", "Coproculture", "Sérologie de la dengue")))
C(Carte("v71-100-11", "100-06", "biologie", "De plus en plus clair", "unique", 1,
    "LCR rouge qui s’éclaircit pendant le recueil : quel test le montre ?",
    ["Épreuve des 3 tubes"],
    ["Piqûre traumatique", "Comparaison visuelle"],
    "Test",
    "Une coloration uniforme fait craindre une hémorragie.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Épreuve des 3 tubes", "Test à la bandelette", "Manœuvre de Queckenstedt", "Cytologie après centrifugation")))
C(Carte("v71-100-12", "100-03", "maladies", "Des taches et un mal de tête", "unique", 1,
    "Céphalée fébrile et purpura : quelle infection redouter ?",
    ["Méningite"],
    ["Ceftriaxone immédiate", "Photophobie"],
    "Infection",
    "Le purpura extensif impose l’antibiotique avant tout transport.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Méningite", "Sinusite sphénoïdale", "Grippe", "Dengue classique")))
C(Carte("v71-100-13", "100-03", "maladies", "Un AVC après la nuque tordue", "unique", 2,
    "AVC du sujet jeune après un traumatisme du cou : quelle cause artérielle ?",
    ["Dissection carotidienne"],
    ["Hématome de paroi", "Myosis et ptosis"],
    "Cause",
    "L’IRM montre un hématome en croissant.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Dissection carotidienne", "Artérite de Takayasu", "Athérome débutant", "Fibrillation atriale")))
C(Carte("v71-100-14", "100-03", "maladies", "Des halos autour des lampes", "unique", 1,
    "Quelle urgence oculaire peut passer pour une migraine ou une gastro-entérite ?",
    ["Glaucome aigu par fermeture de l’angle"],
    ["Acétazolamide", "Halos colorés"],
    "Diagnostic",
    "C’est une urgence thérapeutique de quelques heures.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Glaucome aigu par fermeture de l’angle", "Uvéite antérieure aiguë", "Kératite herpétique", "Conjonctivite")))
C(Carte("v71-100-15", "100-01", "maladies", "Le disque optique gonfle", "unique", 1,
    "Céphalée du matin, vomissements, papilles floues : quel mécanisme ?",
    ["Hypertension intracrânienne"],
    ["Éclipses visuelles", "Imagerie avant ponction"],
    "Mécanisme",
    "Une imagerie précède toute ponction lombaire.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Hypertension intracrânienne", "Migraine sans aura", "Sinusite chronique", "Névralgie d’Arnold")))
C(Carte("v71-100-16", "100-01", "maladies", "Mal debout, bien couché", "unique", 1,
    "Céphalée après une péridurale, disparaissant allongé : quel mécanisme ?",
    ["Hypotension du LCS"],
    ["Brèche durale", "Blood-patch"],
    "Mécanisme",
    "Un blood-patch la traite si elle dure.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Hypotension du LCS", "Hémorragie sous-durale aiguë", "Vasospasme", "Méningite aseptique")))
C(Carte("v71-100-17", "100-01", "maladies", "Des éclipses au lever", "unique", 2,
    "Prise de poids, éclipses visuelles, aucune tumeur ni thrombose : quel diagnostic ?",
    ["HTIC idiopathique"],
    ["Acétazolamide", "Perte de poids"],
    "Diagnostic",
    "La vue est menacée : l’acétazolamide et la perte de poids la protègent.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+HTIC idiopathique", "Méningiome du sillon olfactif", "Hydrocéphalie", "Névrite optique")))
C(Carte("v71-100-18", "100-01", "seuils", "Un jour sur deux", "unique", 1,
    "Abus d’antalgiques : à partir de combien de jours mensuels parler de céphalée chronique ?",
    ["15 jours"],
    ["Plus de trois mois", "Sevrage"],
    "Seuil",
    "Le sevrage des antalgiques est la première étape.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+15 jours", "5 jours", "25 jours", "8 jours")))
C(Carte("v71-100-19", "100-08", "imagerie", "Aucune image à prescrire", "unique", 1,
    "Migraine sans aura typique depuis dix ans : quelle place pour l’imagerie ?",
    ["Non indiquée"],
    ["Diagnostic clinique", "Examen normal"],
    "Place",
    "Le diagnostic est clinique.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Non indiquée", "Systématique chaque année", "Obligatoire avant un triptan", "Réservée au scanner")))
C(Carte("v71-100-20", "100-08", "imagerie", "La courbe et la tête", "unique", 2,
    "Enfant qui ne grandit plus et souffre de maux de tête : quel examen ?",
    ["IRM cérébrale"],
    ["Craniopharyngiome à craindre", "Champ visuel"],
    "Examen",
    "Un craniopharyngiome est à craindre.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+IRM cérébrale", "EEG", "Radiographie du crâne", "Potentiels évoqués")))
C(Carte("v71-100-21", "100-08", "maladies", "Un coup de tonnerre intime", "unique", 2,
    "Céphalée maximale en une minute pendant l’orgasme : quelle urgence écarter ?",
    ["Hémorragie méningée"],
    ["Scanner puis ponction", "Anévrisme"],
    "Urgence",
    "Un premier épisode est exploré comme une rupture.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Hémorragie méningée", "Migraine avec aura", "Névralgie du nerf d’Arnold", "Sinusite")))
C(Carte("v71-100-22", "100-08", "imagerie", "Voir aussi les sinus", "unique", 2,
    "Maux de tête chroniques et œdème papillaire bilatéral : quelle imagerie complète ?",
    ["IRM avec veinographie"],
    ["Thrombose veineuse", "HTIC idiopathique ensuite"],
    "Examen",
    "Elle écarte une thrombose veineuse cérébrale.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+IRM avec veinographie", "Radiographie des sinus", "Scanner sans injection seul", "Écho-Doppler cervical")))
C(Carte("v71-100-23", "100-08", "prises-en-charge", "Pas au cabinet", "unique", 1,
    "Mal de tête inhabituel à 39 °C : où adresser le patient ?",
    ["Aux urgences"],
    ["Ponction possible", "Méningite à écarter"],
    "Lieu",
    "Une méningite doit être écartée le jour même.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Aux urgences", "Chez l’ophtalmologue", "En consultation à un mois", "Au laboratoire de ville")))
C(Carte("v71-100-24", "100-08", "imagerie", "Quand la routine change", "unique", 2,
    "Migraineuse depuis l’adolescence : quel fait nouveau fait demander une IRM ?",
    ["Modification du rythme"],
    ["Caractère inhabituel", "Début après 50 ans aussi"],
    "Fait nouveau",
    "Tout caractère inhabituel fait réévaluer le diagnostic.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Modification du rythme", "Crise pendant les règles", "Soulagement par triptan", "Nausées habituelles")))
C(Carte("v71-100-25", "100-08", "signes", "Il marche de travers", "unique", 2,
    "Céphalées de l’enfant : quel trouble de la marche fait craindre une tumeur ?",
    ["Ataxie"],
    ["Fosse postérieure", "Élargissement du polygone"],
    "Signe",
    "La fosse postérieure est le siège le plus fréquent.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Ataxie", "Boiterie de hanche", "Pieds plats", "Marche sur la pointe")))
C(Carte("v71-100-26", "100-05", "maladies", "Pire au réveil", "unique", 1,
    "Mal de tête aggravé couché et par la toux, œdème papillaire : quel syndrome ?",
    ["Hypertension intracrânienne"],
    ["VI bilatéral possible", "Ponction après l’imagerie"],
    "Syndrome",
    "Elle peut atteindre le VI sans valeur localisatrice.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Hypertension intracrânienne", "Syndrome méningé", "Hypotension du liquide cérébrospinal", "Algie vasculaire")))
C(Carte("v71-100-27", "100-05", "etiologies", "Le choc oublié", "unique", 2,
    "Homme de 78 ans, chute il y a un mois, céphalées et lenteur : que suspecter ?",
    ["Hématome sous-dural chronique"],
    ["Atrophie cérébrale", "Traumatisme minime"],
    "Cause",
    "Le traumatisme est souvent minime ou oublié.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Hématome sous-dural chronique", "Hémorragie méningée", "Hématome extradural temporal", "Méningite tuberculeuse")))
C(Carte("v71-100-28", "100-05", "imagerie", "Un petit fragment d’artère", "unique", 2,
    "Suspicion de maladie de Horton : quel prélèvement confirme l’inflammation granulomateuse ?",
    ["Biopsie temporale"],
    ["Cellules géantes", "Corticoïdes sans attendre"],
    "Prélèvement",
    "Elle ne doit pas retarder les corticoïdes.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Biopsie temporale", "Ponction lombaire", "Biopsie cutanée", "Myélogramme")))
C(Carte("v71-100-29", "100-05", "etiologies", "Après l’accouchement", "unique", 2,
    "Accouchée de dix jours, céphalées croissantes puis convulsion : quelle cause vasculaire ?",
    ["Thrombose veineuse cérébrale"],
    ["Œdème papillaire", "Signe du delta"],
    "Cause",
    "Elle se traite par héparine même en cas d’infarctus hémorragique.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Thrombose veineuse cérébrale", "Dissection vertébrale", "Migraine cataméniale", "Hématome extradural")))
C(Carte("v71-100-30", "100-05", "complications", "Le nerf optique étranglé", "unique", 2,
    "Œdème papillaire négligé : quelle séquelle définitive redouter ?",
    ["Cécité"],
    ["Atrophie optique", "Champ visuel rétréci"],
    "Séquelle",
    "L’atrophie optique en est le mécanisme.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Cécité", "Surdité", "Anosmie", "Aphasie")))
C(Carte("v71-100-31", "100-09", "medicaments", "Attendre que la tête fasse mal", "unique", 2,
    "Zigzags lumineux depuis dix minutes, pas encore mal : quand avaler le triptan ?",
    ["Au début de la céphalée"],
    ["Inefficace pendant l’aura", "Précocement, mais pas trop"],
    "Moment",
    "Pris pendant l’aura, il est inefficace.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Au début de la céphalée", "Dès le premier zigzag", "Le lendemain matin", "Au pic, après deux heures")))
C(Carte("v71-100-32", "100-09", "medicaments", "Un étau du vendredi soir", "unique", 1,
    "Serrement bilatéral modéré après une semaine d’écran : quel médicament ?",
    ["Paracétamol ou AINS"],
    ["Sans nausée ni phonophobie", "Moins de dix jours par mois"],
    "Traitement",
    "Il faut éviter l’abus au-delà de dix à quinze jours par mois.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Paracétamol ou AINS", "Triptan", "Opioïde faible", "Vérapamil")))
C(Carte("v71-100-33", "100-09", "medicaments", "Quand la douleur revient chaque nuit", "unique", 2,
    "Crises orbitaires de vingt minutes, larmes, toutes les nuits à 2 h : quel médicament préventif ?",
    ["Vérapamil"],
    ["ECG avant et pendant", "Inhibiteur calcique"],
    "Prévention",
    "Un ECG surveille l’espace PR.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Vérapamil", "Propranolol", "Carbamazépine", "Morphine")))
C(Carte("v71-100-34", "100-09", "seuils", "Trop de jours perdus", "unique", 2,
    "Migraineuse : à partir de quel rythme lui proposer une prévention quotidienne ?",
    ["3 à 4 crises par mois"],
    ["Handicap pris en compte", "Consommation de triptans"],
    "Seuil",
    "Le handicap et les prises comptent aussi.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+3 à 4 crises par mois", "Une crise par an", "Une crise par trimestre", "Plus de 20 crises par mois")))
C(Carte("v71-100-35", "100-09", "medicaments", "Artères à risque, triptan exclu", "unique", 1,
    "Sumatriptan prescrit pour une migraine : quel passé cardiaque l’interdit ?",
    ["Infarctus"],
    ["Vasoconstriction coronaire", "Ni AVC, ni artérite"],
    "Antécédent",
    "Il resserre les coronaires.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Infarctus", "Extrasystoles bénignes", "Souffle innocent", "Péricardite virale")))
C(Carte("v71-100-36", "100-07", "medicaments", "Le mauvais choix", "unique", 1,
    "Migraine violente aux urgences : quelle famille d’antalgiques n’a pas sa place ?",
    ["Opioïdes"],
    ["Abus et chronicisation", "Moins efficaces"],
    "Classe",
    "Ils réduisent aussi la réponse ultérieure aux triptans.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Opioïdes", "AINS", "Triptans", "Antiémétiques")))
C(Carte("v71-100-37", "100-07", "medicaments", "Un masque pour la face", "unique", 2,
    "Algie vasculaire de la face : quel débit d’oxygène, combien de temps ?",
    ["12-15 L/min pendant 15 minutes"],
    ["Masque haute concentration", "Assis"],
    "Modalités",
    "Le sumatriptan sous-cutané est l’autre traitement de crise.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+12-15 L/min pendant 15 minutes", "2 L/min pendant 1 heure", "6 L/min pendant 2 minutes", "4 L/min toute la nuit")))
C(Carte("v71-100-38", "100-07", "imagerie", "Vite un scanner", "unique", 1,
    "Pire mal de tête de sa vie, apparu en une minute : quelle imagerie d’emblée ?",
    ["Scanner cérébral sans injection"],
    ["Sang spontanément blanc", "Sensible dans les six heures"],
    "Examen",
    "Un angioscanner est souvent réalisé dans le même temps.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Scanner cérébral sans injection", "Radiographie du crâne", "Écho-Doppler cervical seul", "Scintigraphie osseuse")))
C(Carte("v71-100-39", "100-07", "prises-en-charge", "Arrêter pour aller mieux", "unique", 1,
    "Migraineuse sous triptan presque chaque jour : quelle mesure est la clé ?",
    ["Sevrage de l’antalgique"],
    ["Rebond de quelques jours", "Traitement de fond associé"],
    "Mesure",
    "L’amélioration se juge après deux mois.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+Sevrage de l’antalgique", "Doublement des doses", "Ajout de codéine", "Changement de lunettes")))
C(Carte("v71-100-40", "100-04", "seuils", "Compter les jours", "unique", 2,
    "Triptan : à partir de combien de prises mensuelles l’abus est-il défini ?",
    ["10 jours par mois ou plus"],
    ["Depuis plus de trois mois", "Quinze pour le paracétamol"],
    "Seuil",
    "Un agenda des crises permet le compte.",
    ("International Headache Society · ICHD-3, Cephalalgia 2018", "https://ichd-3.org"), saisie=unique("+10 jours par mois ou plus", "2 jours par mois ou plus", "25 jours par mois ou plus", "4 jours par mois ou plus")))
C(Carte("v71-100-41", "100-07", "biologie", "Laisser jaunir le LCR", "unique", 3,
    "Imagerie normale, céphalée explosive ce matin : quand piquer pour voir le pigment ?",
    ["6 à 12 h après"],
    ["Xanthochromie", "Bilirubine"],
    "Moment",
    "Trop tôt, on ne distingue pas une piqûre traumatique.",
    ("SFEMC · Recommandations pour la prise en charge de la migraine de l’adulte, Rev Neurol 2021", "https://doi.org/10.1016/j.neurol.2021.07.001"), saisie=unique("+6 à 12 h après", "Dans la première demi-heure", "3 à 4 semaines après", "2 mois après")))
C(Carte("v71-100-42", "100-06", "seuils", "Le jaune a besoin de temps", "unique", 7,
    "Scanner normal, hémorragie méningée possible : quel moment pour ponctionner ?",
    ["Après 6 à 12 heures"],
    ["Bilirubine", "Spectrophotométrie"],
    "Moment",
    "Trop tôt, on ne distingue pas saignement et piqûre traumatique.",
    ("Collège des enseignants de neurologie · Référentiel, item 100", "https://www.cen-neurologie.fr"), saisie=unique("+Après 6 à 12 heures", "Dans les 10 premières minutes", "Après 3 semaines", "Après 2 mois")))
