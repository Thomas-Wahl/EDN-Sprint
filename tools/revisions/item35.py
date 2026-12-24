"""Item 35 · Anomalies du cycle menstruel. Métrorragies."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNGOF = ("CNGOF · Référentiel de gynécologie, item 35 Anomalies du cycle menstruel, métrorragies", "https://cngof.fr")
FIGO = ("FIGO 2018 · Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms (PALM-COEIN). Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666")
CNGOF_SUA = ("CNGOF · Recommandations pour la pratique clinique, ménométrorragies (2008) et saignements utérins anormaux", "https://cngof.fr")

LOT = Lot(items=[35], theme={35: "gyn"}, icone={35: "uterus"}, etiquette={35: "Cycle menstruel"})
C = LOT.cartes.append

C(Carte("cyme-spm-def", "35-01", "maladies", "Définition du syndrome prémenstruel", "single", 1,
    "Comment définit-on le syndrome prémenstruel ?",
    ["Symptômes lutéaux disparaissant avec les règles"],
    ["Chronologie", "Cyclique"],
    "Syndrome prémenstruel",
    "Le syndrome prémenstruel associe des symptômes physiques (mastodynies, ballonnement, prise de poids, céphalées) et psychiques (irritabilité, anxiété, humeur dépressive) survenant de façon cyclique pendant la phase lutéale (quelques jours à 2 semaines avant les règles), cédant au début des règles, avec un intervalle libre en phase folliculaire, retentissant sur la vie quotidienne. Le trouble dysphorique prémenstruel (DSM-5) en est la forme sévère à prédominance psychique. Un calendrier des symptômes sur 2 cycles aide au diagnostic.",
    CNGOF, saisie=unique("+Symptômes lutéaux cédant aux règles", "Douleurs survenant pendant les règles", "Symptômes permanents aggravés pendant les règles", "Saignements entre les règles")))
C(Carte("cyme-spm-physio", "35-02", "mecanismes", "Physiopathologie du syndrome prémenstruel", "single", 3,
    "Quel mécanisme principal explique le syndrome prémenstruel ?",
    ["Sensibilité anormale aux variations hormonales"],
    ["Taux normaux", "Sérotonine"],
    "Physiopathologie",
    "Les taux hormonaux sont normaux : le syndrome prémenstruel résulte d’une sensibilité anormale du système nerveux central aux fluctuations cycliques des stéroïdes sexuels (progestérone et son métabolite l’alloprégnanolone, estrogènes), impliquant la sérotonine et le GABA. D’où l’efficacité des inhibiteurs de la recapture de la sérotonine et des traitements supprimant l’ovulation (estroprogestatifs en continu), et l’absence de symptômes en l’absence d’ovulation (grossesse, ménopause). Les dosages hormonaux sont inutiles.",
    CNGOF, saisie=unique("+Sensibilité aux fluctuations hormonales", "Carence absolue en progestérone", "Hyperestrogénie absolue", "Sécrétion hormonale pulsatile anormale")))
C(Carte("cyme-spm-favorisants", "35-03", "etiologies", "Facteurs favorisant le syndrome prémenstruel", "multi", 2,
    "Quelles situations favorisent ou aggravent un syndrome prémenstruel ?",
    ["Préménopause, post-partum, stress, troubles anxio-dépressifs"],
    ["Préménopause", "Psychiatrique"],
    "Situations favorisantes",
    "Situations favorisant ou aggravant le syndrome prémenstruel : périménopause (cycles irréguliers, fluctuations hormonales importantes), post-partum et arrêt d’une contraception hormonale, stress, antécédents de troubles anxieux ou dépressifs (personnels ou familiaux), antécédent de dépression du post-partum, traumatismes et violences, tabagisme, surpoids. Une dépression ou un trouble anxieux non cyclique aggravé en prémenstruel (exacerbation prémenstruelle) doit être distingué.",
    CNGOF, saisie=multiple("+Périménopause", "+Post-partum", "+Antécédent de dépression", "+Stress", "Grossesse en cours", "Ménopause confirmée sans traitement")))
C(Carte("cyme-cycle-normal", "35-04", "seuils", "Cycle menstruel normal", "truefalse", 1,
    "Cycle menstruel normal (FIGO) : vrai ou faux ?",
    ["Cycle 24 à 38 jours, règles ≤ 8 jours"],
    ["Durée", "Volume"],
    "Cycle normal",
    "Cycle normal (FIGO 2018) : fréquence de 24 à 38 jours (28 jours en moyenne), variation d’un cycle à l’autre inférieure à 7-9 jours, durée des règles de 8 jours au plus (3 à 6 jours en moyenne), volume ressenti comme normal (classiquement < 80 mL). Phase folliculaire de durée variable, phase lutéale stable d’environ 14 jours (ovulation 14 jours avant les règles suivantes). Les cycles sont plus irréguliers dans les deux ans suivant la ménarche et en périménopause.",
    FIGO, saisie=vrai_faux("V Un cycle de 35 jours est normal | Un cycle de 40 jours est normal", "V La phase lutéale dure environ 14 jours | La phase lutéale dure environ 3 jours", "V Des règles de 6 jours sont normales | Des règles de 10 jours sont normales", "F Un cycle de 21 jours est normal | Un cycle de 24 jours est normal", "F L’ovulation survient au 14e jour du cycle | L’ovulation survient environ 14 jours avant les règles suivantes")))
C(Carte("cyme-consequences", "35-05", "complications", "Conséquences des troubles du cycle", "match", 2,
    "Associez chaque trouble du cycle à sa conséquence clinique.",
    ["Ménorragies → anémie ferriprive"],
    ["Fer", "Endomètre"],
    "Conséquences cliniques",
    "Ménorragies : carence martiale et anémie ferriprive (ferritine). Anovulation chronique avec spanioménorrhée (SOPK) : hyperestrogénie relative non compensée par la progestérone, d’où risque d’hyperplasie et de cancer de l’endomètre ; infertilité. Aménorrhée avec hypoestrogénie (aménorrhée hypothalamique, insuffisance ovarienne) : ostéoporose, risque cardiovasculaire, troubles sexuels. Saignements irréguliers : retentissement social, sexuel et professionnel.",
    CNGOF, saisie=appariement(("Ménorragies abondantes", "Anémie ferriprive"), ("Anovulation chronique du SOPK", "Hyperplasie de l’endomètre"), ("Aménorrhée hypothalamique prolongée", "Ostéoporose"))))
C(Carte("cyme-metrorragies", "35-06", "etiologies", "Causes de métrorragies", "multi", 1,
    "Quelles causes évoquer devant des métrorragies chez une femme en âge de procréer ?",
    ["Grossesse, cancer, polype, contraception, infection"],
    ["β-hCG", "PALM-COEIN"],
    "Causes de métrorragies",
    "Toujours éliminer d’abord une grossesse (GEU, fausse couche). Causes (classification FIGO PALM-COEIN) : lésions structurelles, polype, adénomyose, léiomyome (fibrome sous-muqueux), malignité et hyperplasie (cancer de l’endomètre, cancer du col : saignements post-coïtaux) ; causes non structurelles, coagulopathie, dysovulation, cause endométriale (endométrite, infection à Chlamydia), iatrogénie (contraception hormonale, anticoagulants, DIU), non classées. Après la ménopause, tout saignement est un cancer de l’endomètre jusqu’à preuve du contraire.",
    FIGO, saisie=multiple("+Grossesse extra-utérine", "+Cancer du col utérin", "+Polype endométrial", "+Contraception progestative", "+Cervicite à Chlamydia", "Kyste fonctionnel de l’ovaire asymptomatique")))
C(Carte("cyme-menorragies", "35-07", "etiologies", "Causes de ménorragies", "multi", 1,
    "Quelles causes rechercher devant des ménorragies ?",
    ["Fibrome, adénomyose, DIU cuivre, Willebrand"],
    ["Organique", "Hémostase"],
    "Causes de ménorragies",
    "Ménorragies (règles abondantes ou prolongées) : causes organiques, fibrome sous-muqueux ou interstitiel, adénomyose (multipare, > 40 ans, dysménorrhée), polype, hyperplasie ou cancer de l’endomètre ; DIU au cuivre ; troubles de l’hémostase (maladie de Willebrand, à évoquer devant des ménorragies dès la ménarche, épistaxis, saignements après extraction dentaire), traitements anticoagulants ou antiagrégants ; causes fonctionnelles (dysovulation, périménopause) ; hypothyroïdie.",
    CNGOF_SUA, saisie=multiple("+Fibrome sous-muqueux", "+Adénomyose", "+DIU au cuivre", "+Maladie de Willebrand", "Hyperprolactinémie", "Syndrome de Turner")))
C(Carte("cyme-amen-primaire", "35-08", "etiologies", "Aménorrhée primaire", "match", 2,
    "Associez chaque tableau d’aménorrhée primaire à son diagnostic.",
    ["Absence d’utérus, caryotype 46,XX → MRKH"],
    ["Caryotype", "Utérus"],
    "Aménorrhée primaire",
    "Aménorrhée primaire (absence de règles à 15 ans, ou 3 ans après le début du développement mammaire) : avec développement pubertaire normal, causes anatomiques (syndrome de Mayer-Rokitansky-Küster-Hauser : agénésie utéro-vaginale, caryotype 46,XX ; imperforation hyménéale : douleurs pelviennes cycliques, hématocolpos ; insensibilité aux androgènes : 46,XY, pilosité absente). Sans développement pubertaire : hypogonadisme hypergonadotrope (syndrome de Turner, 45,X) ou hypogonadotrope (retard pubertaire simple, syndrome de Kallmann avec anosmie, anorexie mentale, tumeur hypophysaire).",
    CNGOF, saisie=appariement(("Agénésie utéro-vaginale, caryotype 46,XX", "Syndrome de Mayer-Rokitansky-Küster-Hauser"), ("Douleurs pelviennes cycliques, hématocolpos", "Imperforation hyménéale"), ("Petite taille, FSH élevée, 45,X", "Syndrome de Turner"), ("Anosmie, FSH et LH basses", "Syndrome de Kallmann"))))
C(Carte("cyme-amen-secondaire", "35-09", "etiologies", "Aménorrhée secondaire", "multi", 1,
    "Quelles sont les principales causes d’aménorrhée secondaire ?",
    ["Grossesse, SOPK, hypothalamique, hyperprolactinémie, IOP"],
    ["Première hypothèse", "Cause utérine"],
    "Aménorrhée secondaire",
    "Aménorrhée secondaire (absence de règles depuis plus de 3 mois chez une femme antérieurement réglée) : grossesse (première cause, toujours l’éliminer), SOPK, aménorrhée hypothalamique fonctionnelle (stress, perte de poids, anorexie mentale, sport intensif), hyperprolactinémie (adénome, médicaments : neuroleptiques, métoclopramide), insuffisance ovarienne prématurée, synéchies utérines après curetage (syndrome d’Asherman), syndrome de Sheehan après hémorragie du post-partum, hypothyroïdie, ménopause.",
    CNGOF, saisie=multiple("+Grossesse", "+Syndrome des ovaires polykystiques", "+Hyperprolactinémie sous neuroleptiques", "+Synéchies utérines après curetage", "Fibrome sous-séreux", "Kyste fonctionnel de l’ovaire régressif")))
C(Carte("cyme-spanio", "35-10", "etiologies", "Causes de spanioménorrhée", "single", 1,
    "Cause la plus fréquente de spanioménorrhée chez la femme jeune ?",
    ["Syndrome des ovaires polykystiques"],
    ["Hyperandrogénie", "Anovulation"],
    "Spanioménorrhée",
    "La spanioménorrhée (cycles longs, plus de 35-38 jours, moins de 9 cycles par an) traduit une dysovulation. Cause la plus fréquente : syndrome des ovaires polykystiques (critères de Rotterdam : 2 sur 3, troubles de l’ovulation, hyperandrogénie clinique ou biologique, aspect échographique ou AMH élevée), après élimination des autres causes. Autres : hyperprolactinémie, cause hypothalamique fonctionnelle, dysthyroïdie, hyperplasie congénitale des surrénales non classique, insuffisance ovarienne débutante, périménopause.",
    CNGOF, saisie=unique("+Ovaires polykystiques", "Syndrome de Turner", "Syndrome d’Asherman", "Adénomyose")))
C(Carte("cyme-bilan-amen", "35-11", "biologie", "Bilan d’une aménorrhée", "order", 2,
    "Classez les étapes du bilan d’une aménorrhée secondaire.",
    ["β-hCG, puis prolactine, FSH, estradiol, TSH"],
    ["Grossesse", "Hormonal"],
    "Bilan des aménorrhées",
    "Étape 1 : β-hCG (éliminer une grossesse). Étape 2 : bilan hormonal de base, prolactine, FSH, LH, estradiol, TSH ; testostérone (et 17-OH-progestérone) si hyperandrogénie ; AMH selon le contexte. Étape 3 : échographie pelvienne (morphologie utérine et ovarienne, compte folliculaire). Étape 4 : orientation selon les résultats : IRM hypothalamo-hypophysaire si hyperprolactinémie ou hypogonadisme hypogonadotrope, caryotype si FSH élevée (IOP), hystéroscopie si synéchies suspectées. Le test aux progestatifs est de moins en moins utilisé.",
    CNGOF, saisie=ordre("Dosage des β-hCG", "Prolactine, FSH, estradiol et TSH", "Échographie pelvienne", "Examens orientés selon les résultats")))
C(Carte("cyme-bilan-sua", "35-12", "imagerie", "Bilan des saignements utérins", "multi", 1,
    "Quels examens réaliser devant des ménométrorragies ?",
    ["β-hCG, NFS-ferritine, échographie endovaginale, frottis"],
    ["Imagerie pelvienne", "Hystéroscopie"],
    "Bilan des saignements utérins",
    "Bilan : β-hCG (éliminer une grossesse), NFS et ferritine (retentissement), bilan d’hémostase orienté (maladie de Willebrand si ménorragies depuis la ménarche ou antécédents hémorragiques), TSH selon le contexte, examen au spéculum et dépistage du cancer du col (frottis ou test HPV) à jour, échographie pelvienne sus-pubienne et endovaginale (fibrome, polype, épaisseur de l’endomètre, adénomyose), hystéroscopie diagnostique (lésions intracavitaires), biopsie de l’endomètre si âge > 45 ans ou facteurs de risque de cancer de l’endomètre. IRM pelvienne en seconde intention.",
    CNGOF_SUA, saisie=multiple("+Dosage des β-hCG", "+NFS et ferritine", "+Échographie pelvienne endovaginale", "+Frottis ou test HPV à jour", "Scanner abdomino-pelvien en première intention", "IRM cérébrale")))
C(Carte("cyme-urgence", "35-13", "prises-en-charge", "Urgences devant un saignement utérin", "multi", 1,
    "Quelles situations de saignement utérin sont des urgences ?",
    ["Instabilité hémodynamique, grossesse extra-utérine, anémie sévère"],
    ["Choc", "GEU"],
    "Situations d’urgence",
    "Urgences : saignement abondant avec retentissement hémodynamique (tachycardie, hypotension, malaise) ou anémie sévère mal tolérée, saignement au cours d’une grossesse (GEU, fausse couche hémorragique, au troisième trimestre placenta prævia ou hématome rétroplacentaire), saignement du post-partum. Conduite : évaluer les constantes, deux voies veineuses, β-hCG, NFS, groupe-rhésus-RAI, hémostase, échographie ; transfusion si besoin ; hémostase médicale (acide tranexamique, progestatifs ou estroprogestatifs) ou chirurgicale selon la cause.",
    CNGOF_SUA, saisie=multiple("+Saignement abondant avec tachycardie et hypotension", "+Métrorragies avec β-hCG positives et douleur", "+Anémie à 6 g/dL mal tolérée", "+Saignement au 3e trimestre de grossesse", "Spotting sous microprogestatif", "Saignement de privation après arrêt de pilule")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "cyme-spm-def": "edn-035-01-v58",
    "cyme-cycle-normal": "edn-035-04-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("cyme-v-urg", "035-13", "prises-en-charge", "Saignements utérins graves", "single", 5,
    "Ménorragies abondantes, PA 80/50, pouls 130 : priorité ?",
    ["Réanimation hémodynamique"],
    ["Choc", "Remplissage", "Transfusion"],
    "Avant l’enquête",
    "Saignement utérin avec instabilité hémodynamique : urgence ; voies veineuses, remplissage, groupe-RAI, transfusion si besoin, hCG (éliminer une GEU ou une fausse couche), puis hémostase (acide tranexamique, traitement hormonal, geste endo-utérin). L’enquête étiologique (PALM-COEIN) vient ensuite.",
    CNGOF, saisie=unique("+Réanimation hémodynamique", "Échographie pelvienne programmée", "Biopsie d’endomètre", "Progestatif oral à domicile")))
C(Carte("cyme-w-urg", "035-13", "signes", "Saignements utérins graves", "single", 6,
    "Métrorragies chez une femme en âge de procréer : urgence à éliminer en premier ?",
    ["Grossesse extra-utérine"],
    ["hCG", "Douleur", "Hémopéritoine"],
    "Contexte gravidique",
    "Urgences devant un saignement utérin : grossesse (GEU, fausse couche hémorragique), retentissement hémodynamique, anémie mal tolérée. Toujours doser les hCG.",
    CNGOF, saisie=unique("+Grossesse extra-utérine", "Polype endométrial", "Fibrome sous-séreux", "Hyperplasie de l’endomètre sous œstrogènes")))
C(Carte("cyme-w-bil", "035-12", "imagerie", "Bilan des saignements utérins", "single", 6,
    "Ménométrorragies, hCG négatives : imagerie de première intention ?",
    ["Échographie pelvienne"],
    ["Endovaginale", "Endomètre", "Myomes"],
    "Imagerie simple",
    "Bilan : hCG, NFS-ferritine, bilan d’hémostase si ménorragies depuis la puberté ; échographie pelvienne endovaginale ± hystérosonographie ; hystéroscopie et biopsie d’endomètre selon l’âge.",
    CNGOF_SUA, saisie=unique("+Échographie pelvienne", "Scanner abdominal", "IRM pelvienne", "Hystérosalpingographie de première intention")))
C(Carte("cyme-w-metro", "035-06", "etiologies", "Causes de métrorragies", "single", 6,
    "Métrorragies post-ménopausiques : cause à éliminer en priorité ?",
    ["Cancer de l’endomètre"],
    ["Biopsie", "Ménopause", "Épaisseur"],
    "Cause maligne",
    "Métrorragies après la ménopause : cancer de l’endomètre jusqu’à preuve du contraire (échographie, biopsie d’endomètre, hystéroscopie). Autres causes : atrophie, polype, THM, cancer du col.",
    CNGOF, saisie=unique("+Cancer de l’endomètre", "Grossesse extra-utérine", "Syndrome prémenstruel", "Endométriose ovarienne")))
C(Carte("cyme-w-meno", "035-07", "etiologies", "Causes de ménorragies", "single", 6,
    "Ménorragies depuis les premières règles, épistaxis : cause à évoquer ?",
    ["Maladie de Willebrand"],
    ["Hémostase", "Antécédents familiaux", "Saignements"],
    "Trouble de la coagulation",
    "Ménorragies : causes organiques (myomes sous-muqueux, adénomyose, polypes, hyperplasie), troubles de l’hémostase (Willebrand, anticoagulants), DIU au cuivre, dysfonctionnelles.",
    CNGOF_SUA, saisie=unique("+Maladie de Willebrand", "Endométriose", "Syndrome prémenstruel", "Insuffisance ovarienne prématurée")))
C(Carte("cyme-w-spm", "035-01", "signes", "Syndrome prémenstruel", "single", 6,
    "Syndrome prémenstruel : moment de disparition des symptômes ?",
    ["Début des règles"],
    ["Phase lutéale", "Cyclique", "Récurrent"],
    "Chronologie",
    "Syndrome prémenstruel : symptômes physiques et psychiques en phase lutéale (5 à 7 jours avant les règles), disparaissant au début des règles, récurrents, avec retentissement.",
    CNGOF, saisie=unique("+Début des règles", "Ovulation", "Milieu de phase lutéale", "Fin de la phase folliculaire")))
C(Carte("cyme-w-cycle", "035-04", "seuils", "Cycle menstruel normal", "single", 6,
    "Cycle menstruel normal (FIGO) : durée habituelle des règles ?",
    ["≤ 8 jours"],
    ["Saignement", "FIGO", "Menstruations"],
    "Durée",
    "FIGO 2018 : cycle de 24 à 38 jours, règles ≤ 8 jours, variation entre cycles ≤ 7-9 jours ; abondance jugée sur le retentissement.",
    FIGO, saisie=unique("+≤ 8 jours", "≤ 2 jours", "≤ 14 jours", "≤ 21 jours")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("cyme-u-urg1", "035-13", "prises-en-charge", "Saignement utérin abondant", "multi", 5,
    "Saignement utérin abondant avec instabilité : mesures immédiates ?",
    ["Deux voies veineuses", "Groupe et RAI", "hCG", "Remplissage"],
    ["Choc", "Transfusion", "Grossesse"],
    "Urgence",
    "Saignement abondant avec retentissement hémodynamique : deux voies veineuses, remplissage, bilan (NFS, hémostase, groupe, RAI), hCG ; selon la cause, geste endo-utérin, embolisation ou chirurgie.",
    CNGOF_SUA, saisie=multiple("+Deux voies veineuses", "+Groupe et RAI", "+hCG", "+Remplissage", "Hystérosalpingographie", "Frottis cervical")))
C(Carte("cyme-u-urg2", "035-13", "maladies", "Saignements et grossesse", "match", 5,
    "Associe le contexte à l’urgence hémorragique évoquée.",
    ["1er trimestre : GEU ou fausse couche ; 3e : prævia"],
    ["Terme", "Âge gestationnel", "Accouchement"],
    "Selon le terme",
    "Urgences hémorragiques : GEU et fausse couche hémorragique au premier trimestre, placenta prævia et hématome rétroplacentaire au troisième trimestre, hémorragie du post-partum après l’accouchement.",
    CNGOF, saisie=appariement(("Premier trimestre, utérus vide", "Grossesse extra-utérine"), ("Troisième trimestre, saignement indolore", "Placenta prævia"), ("Après l’accouchement", "Hémorragie du post-partum"))))

# --- couverture 2026-12 (vague 8) ---
C(Carte("cyme-h-men1", "035-07", "etiologies", "Ménorragies : Willebrand", "multi", 5,
    "Arguments pour un trouble de l’hémostase devant des ménorragies ?",
    ["Début dès la ménarche", "Saignement après extraction dentaire", "Épistaxis répétées"],
    ["Willebrand", "Hémostase"],
    "Étiologie",
    "Causes de ménorragies : fibrome sous-muqueux, adénomyose, polype, DIU au cuivre, anticoagulants, troubles de l’hémostase (maladie de Willebrand à évoquer devant des ménorragies dès la ménarche, saignements après extraction dentaire, épistaxis), hypothyroïdie.",
    FIGO, saisie=multiple("+Début dès la ménarche", "+Saignement après extraction dentaire", "+Épistaxis répétées", "Dysménorrhée secondaire", "Cycles de 35 jours")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("cyme-f-bil1", "035-12", "biologie", "Ménorragies : Willebrand", "single", 6,
    "Ménorragies depuis la ménarche chez une adolescente : bilan à prévoir ?",
    ["Bilan d’hémostase"],
    ["Puberté", "Coagulation"],
    "Bilan",
    "Bilan des saignements utérins anormaux : β-hCG, NFS-ferritine, échographie pelvienne endovaginale, frottis à jour ; bilan d’hémostase (maladie de Willebrand) si ménorragies depuis la puberté ; biopsie d’endomètre si facteurs de risque de cancer de l’endomètre.",
    CNGOF_SUA, saisie=unique("+Bilan d’hémostase", "Bilan d’imagerie par IRM", "Hystéroscopie", "Dosage de la prolactine")))
C(Carte("cyme-f-mt1", "035-06", "etiologies", "Saignements post-coïtaux", "single", 5,
    "Saignements post-coïtaux : cause à éliminer en priorité ?",
    ["Cancer du col"],
    ["Rapport", "Frottis"],
    "Étiologie",
    "Métrorragies : éliminer d’abord une grossesse ; classification FIGO PALM-COEIN (polype, adénomyose, léiomyome, malignité ; coagulopathie, ovulation, endomètre, iatrogène, non classé) ; saignements post-coïtaux : cancer du col, cervicite, ectropion.",
    FIGO, saisie=unique("+Cancer du col", "Fibrome sous-séreux", "Kyste fonctionnel", "Cancer de l’ovaire")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("cyme-b-spm1", "035-01", "maladies", "Syndrome prémenstruel", "single", 4,
    "Syndrome prémenstruel : moment de survenue ?",
    ["Phase lutéale"],
    ["Cyclique", "Avant les règles"],
    "Phase",
    "Syndrome prémenstruel : symptômes physiques et psychiques survenant de façon cyclique pendant la phase lutéale (quelques jours à 2 semaines avant les règles), disparaissant avec les règles, avec un intervalle libre en phase folliculaire. Un calendrier des symptômes sur 2 cycles aide au diagnostic. Le trouble dysphorique prémenstruel en est la forme sévère à prédominance psychique.",
    CNGOF, saisie=unique("+Phase lutéale", "Phase folliculaire", "Pendant les règles", "Autour de l’ovulation")))
C(Carte("cyme-b-spm2", "035-01", "maladies", "Trouble dysphorique prémenstruel", "single", 5,
    "Forme sévère du syndrome prémenstruel à prédominance psychique ?",
    ["Trouble dysphorique prémenstruel"],
    ["DSM-5", "Humeur"],
    "Nom",
    "Le trouble dysphorique prémenstruel (DSM-5) est la forme sévère, avec irritabilité, labilité, humeur dépressive.",
    CNGOF, saisie=unique("+Trouble dysphorique prémenstruel", "Dépression du post-partum", "Trouble bipolaire de type II", "Anxiété prémenstruelle isolée")))
C(Carte("cyme-b-spm3", "035-01", "maladies", "Diagnostic du SPM", "single", 5,
    "Syndrome prémenstruel : outil diagnostique ?",
    ["Calendrier des symptômes sur 2 cycles"],
    ["Prospectif", "Intervalle libre"],
    "Outil",
    "Un calendrier prospectif sur 2 cycles montre la survenue lutéale et l’intervalle libre en phase folliculaire.",
    CNGOF, saisie=unique("+Calendrier des symptômes sur 2 cycles", "Dosages hormonaux sur 2 cycles", "Échographie pelvienne", "IRM hypophysaire")))
C(Carte("cyme-b-spm4", "035-01", "maladies", "Intervalle libre", "single", 5,
    "Syndrome prémenstruel : phase sans symptômes ?",
    ["Folliculaire"],
    ["Après les règles", "Intervalle"],
    "Phase",
    "Les symptômes disparaissent avec les règles ; intervalle libre en phase folliculaire.",
    CNGOF, saisie=unique("+Folliculaire", "Lutéale", "Prémenstruelle", "Périovulatoire")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("cyme-r-cyc1", "035-04", "seuils", "Cycle menstruel normal", "match", 5,
    "Cycle normal (FIGO 2018) : associer paramètre et valeur",
    ["Associer"],
    ["FIGO", "Ménarche"],
    "Normes",
    "Cycle normal : durée 24 à 38 jours ; variation d’un cycle à l’autre inférieure à 7-9 jours ; règles ≤ 8 jours ; volume ressenti comme normal (abondance jugée sur le retentissement). Phase folliculaire de durée variable, phase lutéale ≈ 14 jours. Cycles plus irréguliers dans les deux ans suivant la ménarche.",
    FIGO, saisie=appariement(("Durée du cycle", "24 à 38 jours"), ("Durée des règles", "≤ 8 jours"), ("Phase lutéale", "≈ 14 jours"), ("Variabilité", "< 7-9 jours"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("cyme-t-bil1", "035-11", "imagerie", "Bilan d’aménorrhée", "order", 4,
    "Bilan d’aménorrhée : ordre ?",
    ["Éliminer une grossesse", "Bilan hormonal de base", "Imagerie ciblée"],
    ["Prolactine", "IRM"],
    "Démarche",
    "Étape 1 : éliminer une grossesse (hCG) ; puis bilan hormonal de base (FSH, LH, estradiol, prolactine, TSH, ± testostérone) ; puis imagerie ciblée : IRM hypothalamo-hypophysaire si hyperprolactinémie, hystéroscopie si synéchies suspectées. Le test aux progestatifs est de moins en moins utilisé.",
    CNGOF, saisie=ordre("Éliminer une grossesse", "Bilan hormonal de base", "Imagerie ciblée")))
C(Carte("cyme-t-spm1", "035-03", "etiologies", "Syndrome prémenstruel", "multiple", 4,
    "Facteurs aggravant le syndrome prémenstruel ?",
    ["Arrêt d’une contraception hormonale", "Cycles irréguliers", "Périménopause"],
    ["Fluctuations", "Exacerbation"],
    "Facteurs favorisants",
    "Situations favorisant ou aggravant le syndrome prémenstruel : fluctuations hormonales importantes (périménopause, post-partum), arrêt d’une contraception hormonale, cycles irréguliers, stress ; exacerbation prémenstruelle d’une pathologie psychiatrique.",
    CNGOF, saisie=multiple("+Arrêt d’une contraception hormonale", "+Cycles irréguliers", "+Périménopause", "Grossesse en cours", "Ménopause ancienne")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("cyme-o-spa1", "035-10", "etiologies", "Spanioménorrhée : causes", "multiple", 4,
    "Spanioménorrhée : causes ?",
    ["SOPK", "Bloc en 21-hydroxylase non classique", "Aménorrhée hypothalamique fonctionnelle", "Insuffisance ovarienne débutante"],
    ["Cycles longs", "Oligoménorrhée"],
    "Cycles espacés",
    "Spanioménorrhée = cycles > 35-38 jours. Causes : SOPK (la plus fréquente), bloc en 21-hydroxylase non classique, hyperprolactinémie, dysthyroïdie, cause hypothalamique fonctionnelle, insuffisance ovarienne prématurée débutante.",
    CNGOF, saisie=multiple("+SOPK", "+Bloc en 21-hydroxylase non classique", "+Aménorrhée hypothalamique fonctionnelle", "+Insuffisance ovarienne débutante", "Fibrome sous-séreux", "Kyste fonctionnel isolé")))
C(Carte("cyme-o-spa2", "035-10", "seuils", "Définition de la spanioménorrhée", "unique", 3,
    "Spanioménorrhée : durée des cycles ?",
    ["> 35-38 jours"],
    ["Oligoménorrhée", "FIGO"],
    "Définition",
    "Cycle normal : 24-38 jours (FIGO). Spanioménorrhée (oligoménorrhée) : cycles > 35-38 jours ; polyménorrhée : < 24 jours.",
    FIGO, saisie=unique("+> 35-38 jours", "< 24 jours", "> 60 jours", "> 90 jours")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("cyme-i-ams1", "035-09", "etiologies", "Aménorrhée secondaire : causes", "multiple", 4,
    "Aménorrhée secondaire : causes ?",
    ["Grossesse", "Hyperprolactinémie", "Syndrome de Sheehan", "Insuffisance ovarienne prématurée"],
    ["Trois mois", "Gonadotrope"],
    "Étiologies",
    "Aménorrhée secondaire = absence de règles depuis plus de 3 mois chez une femme antérieurement réglée. Grossesse : première cause à éliminer. Puis hypothalamique fonctionnelle (perte de poids, sport, stress), hyperprolactinémie, SOPK, insuffisance ovarienne prématurée, syndrome de Sheehan après hémorragie du post-partum, synéchies utérines.",
    CNGOF, saisie=multiple("+Grossesse", "+Hyperprolactinémie", "+Syndrome de Sheehan", "+Insuffisance ovarienne prématurée", "Ménorragies fonctionnelles", "Fibrome sous-séreux")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("cyme-l-spm1", "035-02", "mecanismes", "Physiopathologie du syndrome prémenstruel", "truefalse", 4,
    "Syndrome prémenstruel : mécanisme, vrai ou faux ?",
    ["Évaluer"],
    ["Lutéal", "Cycle"],
    "Mécanisme",
    "Le syndrome prémenstruel résulte d’une sensibilité anormale du système nerveux central (sérotonine, GABA) aux fluctuations cycliques des stéroïdes sexuels. Les taux hormonaux sont normaux et les dosages hormonaux sont inutiles. D’où l’efficacité des ISRS et des traitements supprimant l’ovulation, et l’absence de symptômes en l’absence d’ovulation.",
    CNGOF, saisie=vrai_faux("V Taux hormonaux normaux | Hyperœstrogénie constatée au dosage", "V ISRS efficaces | ISRS inefficaces", "V Absent sans ovulation | Persiste sans ovulation")))
C(Carte("cyme-l-spm2", "035-02", "mecanismes", "Traitements du syndrome prémenstruel", "multiple", 4,
    "Syndrome prémenstruel : traitements efficaces ?",
    ["Inhibiteurs de recapture de la sérotonine", "Contraception bloquant l’ovulation", "Agonistes de la GnRH"],
    ["Lutéal", "Psychiatrie"],
    "Traitements",
    "L’efficacité des ISRS (même en phase lutéale seule) et des traitements supprimant l’ovulation (contraception estroprogestative en continu, agonistes de la GnRH en dernier recours) confirme le rôle des fluctuations hormonales sur un système nerveux central sensible.",
    CNGOF, saisie=multiple("+Inhibiteurs de recapture de la sérotonine", "+Contraception bloquant l’ovulation", "+Agonistes de la GnRH", "Dosages hormonaux répétés", "Œstrogènes en phase lutéale")))
C(Carte("cyme-l-ame1", "035-08", "maladies", "Aménorrhée primaire : définition", "unique", 3,
    "Aménorrhée primaire : définition ?",
    ["Pas de règles à 15 ans"],
    ["Puberté", "Ménarche"],
    "Définition",
    "Aménorrhée primaire : absence de règles à 15 ans, ou 3 ans après le début du développement mammaire. Avec développement pubertaire normal, on évoque des causes anatomiques (imperforation hyménéale, syndrome de MRKH) ou une insensibilité aux androgènes ; sans puberté, un retard pubertaire simple ou un hypogonadisme.",
    CNGOF, saisie=unique("+Pas de règles à 15 ans", "Pas de règles à 12 ans", "Pas de règles à 18 ans", "Pas de règles pendant 3 mois")))
C(Carte("cyme-l-ame2", "035-08", "etiologies", "Aménorrhée primaire avec puberté normale", "multiple", 4,
    "Aménorrhée primaire, puberté normale : causes ?",
    ["Imperforation hyménéale", "Syndrome de MRKH", "Insensibilité aux androgènes"],
    ["Seins développés", "Anatomie"],
    "Causes",
    "Avec développement pubertaire normal (seins présents) : causes anatomiques (imperforation hyménéale, cloison vaginale, syndrome de Mayer-Rokitansky-Küster-Hauser) ou insensibilité aux androgènes (caryotype XY). Sans développement pubertaire : retard pubertaire simple, hypogonadisme hypo- ou hypergonadotrope (Turner).",
    CNGOF, saisie=multiple("+Imperforation hyménéale", "+Syndrome de MRKH", "+Insensibilité aux androgènes", "Retard pubertaire simple", "Syndrome de Turner")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("cyme-a-csq1", "035-05", "complications", "Conséquences des troubles du cycle", "multiple", 3,
    "Anovulation chronique : conséquences ?",
    ["Hyperplasie endométriale", "Carence martiale", "Infertilité"],
    ["Progestérone", "Saignements"],
    "Conséquences",
    "Les troubles du cycle exposent à une hyperestrogénie relative non compensée par la progestérone (hyperplasie, cancer de l’endomètre), à des saignements irréguliers avec carence martiale, à l’infertilité ; l’insuffisance ovarienne expose aussi à l’ostéoporose, au risque cardiovasculaire et aux troubles sexuels.",
    CNGOF, saisie=multiple("+Hyperplasie endométriale", "+Carence martiale", "+Infertilité", "Polyglobulie", "Hypercalcémie")))
C(Carte("cyme-a-csq2", "035-05", "complications", "Insuffisance ovarienne : risques", "multiple", 3,
    "Hypoestrogénie prolongée : risques ?",
    ["Ostéoporose", "Risque cardiovasculaire", "Troubles sexuels"],
    ["Aménorrhée", "Ovaire"],
    "Hypoestrogénie",
    "L’insuffisance ovarienne (hypoestrogénie) expose à l’ostéoporose, à une hausse du risque cardiovasculaire et à des troubles sexuels (sécheresse vaginale).",
    CNGOF, saisie=multiple("+Ostéoporose", "+Risque cardiovasculaire", "+Troubles sexuels", "Cancer de l’endomètre", "Polyglobulie")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("cyme-p-urg1", "035-13", "prises-en-charge", "Saignement utérin grave", "order", 3,
    "Saignement utérin abondant : ordonnez la prise en charge.",
    ["Évaluer les constantes", "Voie veineuse et bilan", "Acide tranexamique", "Hémostase selon la cause"],
    ["Hémorragie", "Urgence"],
    "Démarche",
    "Évaluer les constantes (choc), voie veineuse, NFS, groupe, hCG, transfusion si besoin ; hémostase médicale (acide tranexamique, progestatifs ou œstrogènes) puis geste endo-utérin ou chirurgical selon la cause.",
    CNGOF_SUA, saisie=ordre("Évaluer les constantes", "Voie veineuse et bilan", "Acide tranexamique", "Hémostase selon la cause")))
C(Carte("cyme-p-urg2", "035-13", "medicaments", "Antifibrinolytique", "unique", 3,
    "Saignement utérin abondant : antifibrinolytique de première ligne ?",
    ["Acide tranexamique"],
    ["Hémorragie", "Hémostase"],
    "Traitement",
    "L’acide tranexamique est l’hémostatique médical de première ligne des saignements utérins abondants, avant un geste endo-utérin ou chirurgical selon la cause.",
    CNGOF_SUA, saisie=unique("+Acide tranexamique", "Vitamine K injectable", "Héparine de bas poids moléculaire", "Desmopressine en continu")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("cyme-n2-cau1", "035-06", "etiologies", "PALM-COEIN", "match", 4,
    "Lettre de PALM-COEIN et cause : appariez.",
    ["Appariement"],
    ["Utérus", "Classification"],
    "FIGO",
    "Classification FIGO PALM-COEIN : causes structurelles (Polype, Adénomyose, Léiomyome, Malignité) et non structurelles (Coagulopathie, dysfonction Ovulatoire, Endométriale, Iatrogène, Non classée). Toujours éliminer d’abord une grossesse.",
    FIGO, saisie=appariement(("P", "Polype"), ("A", "Adénomyose"), ("L", "Léiomyome"), ("C", "Coagulopathie"))))
C(Carte("cyme-n2-cau2", "035-07", "etiologies", "Causes de ménorragies", "multiple", 3,
    "Règles abondantes : causes ?",
    ["Fibrome sous-muqueux", "Maladie de Willebrand", "Traitement anticoagulant", "Adénomyose"],
    ["Utérus", "Règles"],
    "Étiologies",
    "Causes organiques (fibrome sous-muqueux, polype, adénomyose, cancer de l’endomètre), troubles de l’hémostase (Willebrand), traitements anticoagulants, dispositif intra-utérin au cuivre ; causes fonctionnelles.",
    CNGOF, saisie=multiple("+Fibrome sous-muqueux", "+Maladie de Willebrand", "+Traitement anticoagulant", "+Adénomyose", "Ménopause installée", "Anorexie mentale")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("cyme-q2-bil1", "035-12", "biologie", "Bilan des saignements utérins", "multiple", 3,
    "Saignements utérins anormaux : bilan initial ?",
    ["β-hCG", "NFS et ferritine", "Échographie pelvienne", "Bilan de Willebrand si ménorragies depuis la ménarche"],
    ["Utérus", "Bilan"],
    "Bilan",
    "Éliminer une grossesse (β-hCG), NFS-ferritine, échographie pelvienne, bilan d’hémostase (Willebrand) si ménorragies depuis la ménarche ou antécédents hémorragiques. Biopsie d’endomètre si âge > 45 ans ou facteurs de risque de cancer de l’endomètre.",
    CNGOF, saisie=multiple("+β-hCG", "+NFS et ferritine", "+Échographie pelvienne", "+Bilan de Willebrand si ménorragies depuis la ménarche", "IRM pelvienne d’emblée", "CA-125")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("cyme-u2-spm1", "035-01", "signes", "Syndrome prémenstruel", "unique", 2,
    "Syndrome prémenstruel : survenue des symptômes au cours du cycle ?",
    ["Phase lutéale, cédant avec les règles"],
    ["Cyclique", "Calendrier"],
    "Chronologie",
    "Syndrome prémenstruel : symptômes physiques (mastodynies, ballonnement, prise de poids) et psychiques (irritabilité, humeur dépressive) survenant de façon cyclique pendant la phase lutéale, quelques jours à 2 semaines avant les règles (souvent 5 à 7 jours), et disparaissant au début des règles. Un calendrier prospectif sur 2 cycles confirme la survenue lutéale.",
    CNGOF, saisie=unique("+Phase lutéale, cédant avec les règles", "Phase folliculaire, après les règles", "Pendant la durée des règles", "Période ovulatoire, sur 24 à 48 heures")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("cyme-x2-bil1", "035-11", "biologie", "Bilan d’une aménorrhée", "multiple", 2,
    "Aménorrhée secondaire : bilan de première étape ?",
    ["β-hCG", "Prolactine", "FSH et œstradiol"],
    ["Cycle", "Hormones"],
    "Étape 1",
    "Étape 1 : β-hCG, FSH, LH, œstradiol, prolactine, TSH (± testostérone, 17-OH-progestérone si hyperandrogénie). Étape 2 selon le résultat : IRM hypothalamo-hypophysaire si hyperprolactinémie ou hypogonadisme central, hystéroscopie si synéchies suspectées. Le test aux progestatifs est de moins en moins utilisé.",
    CNGOF, saisie=multiple("+β-hCG", "+Prolactine", "+FSH et œstradiol", "Hystéroscopie", "Cœlioscopie")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("cyme-y2-spm1", "035-03", "etiologies", "Facteurs aggravants du syndrome prémenstruel", "multiple", 2,
    "Situations aggravant un syndrome prémenstruel ?",
    ["Préménopause", "Stress", "Post-partum"],
    ["Cycle", "Humeur"],
    "Aggravation",
    "Favorisent ou aggravent : fluctuations hormonales importantes (préménopause, post-partum, arrêt de contraception), stress, troubles anxio-dépressifs ; l’exacerbation prémenstruelle d’une pathologie psychiatrique doit être distinguée du syndrome prémenstruel.",
    CNGOF, saisie=multiple("+Préménopause", "+Stress", "+Post-partum", "Grossesse en cours", "Ménopause confirmée")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("cyme-z2-plm1", "035-06", "etiologies", "Classification PALM-COEIN", "match", 2,
    "Associer chaque cause de saignement à son groupe PALM-COEIN.",
    ["Appariement"],
    ["Saignement", "Utérus"],
    "FIGO",
    "Classification FIGO PALM-COEIN : lésions structurelles PALM (polype, adénomyose, léiomyome, malignité) et causes non structurelles COEIN (coagulopathie, ovulation, endomètre, iatrogène, non classées). Toujours éliminer d’abord une grossesse (fausse couche, GEU) ; métrorragies après la ménopause : cancer de l’endomètre ; saignements post-coïtaux : cancer du col.",
    FIGO, saisie=appariement(("Fibrome sous-muqueux", "Groupe L"), ("Maladie de Willebrand", "Groupe C"), ("Anovulation", "Groupe O"), ("Dispositif intra-utérin", "Groupe I"))))

# --- couverture 2026-12 (vague 34) ---
C(Carte("cyme-b3-cau1", "035-07", "etiologies", "Ménorragies : causes", "multiple", 2,
    "Règles abondantes : causes organiques ?",
    ["Adénomyose", "Polype endométrial", "DIU au cuivre"],
    ["Règles", "Utérus"],
    "Organiques",
    "Ménorragies : causes organiques (fibrome sous-muqueux, adénomyose, polype, hyperplasie et cancer de l’endomètre, DIU au cuivre), troubles de l’hémostase (Willebrand, anticoagulants), causes fonctionnelles (anovulation, hypothyroïdie).",
    CNGOF, saisie=multiple("+Adénomyose", "+Polype endométrial", "+DIU au cuivre", "Implant à l’étonogestrel", "Pilule œstroprogestative")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("cyme-c3-bio1", "035-12", "biologie", "Saignements utérins : biopsie", "unique", 2,
    "Saignements utérins anormaux : indication de la biopsie d’endomètre ?",
    ["Âge > 45 ans ou facteurs de risque"],
    ["Utérus", "Saignement"],
    "Biopsie",
    "Bilan des saignements utérins anormaux : éliminer une grossesse (hCG), NFS-ferritine, bilan d’hémostase si antécédents hémorragiques, examen au spéculum, dépistage du cancer du col à jour, échographie pelvienne ; biopsie de l’endomètre si âge > 45 ans ou facteurs de risque de cancer de l’endomètre.",
    CNGOF_SUA, saisie=unique("+Âge > 45 ans ou facteurs de risque", "Patiente de 20 ans sans facteur", "Femme ménopausée sans saignement", "Après échec d’un traitement de 2 ans par progestatif")))
C(Carte("cyme-c3-urg1", "035-13", "prises-en-charge", "Hémorragie utérine grave : traitement", "order", 2,
    "Saignement utérin abondant avec instabilité : ordonnez.",
    ["Ordre"],
    ["Hémorragie", "Utérus"],
    "Urgence",
    "Saignement utérin abondant : évaluer les constantes, deux voies veineuses, bilan (hCG, NFS, groupe, hémostase), remplissage et transfusion si besoin, acide tranexamique, traitement hormonal puis geste endo-utérin si échec ; l’enquête étiologique vient ensuite.",
    CNGOF_SUA, saisie=ordre("Évaluer les constantes", "Voies veineuses et bilan", "Acide tranexamique", "Geste endo-utérin si échec")))
C(Carte("cyme-c3-spm1", "035-01", "signes", "Syndrome prémenstruel : symptômes", "multiple", 2,
    "Syndrome prémenstruel : symptômes ?",
    ["Mastodynies", "Prise de poids", "Irritabilité"],
    ["Cycle", "Humeur"],
    "Symptômes",
    "Syndrome prémenstruel : symptômes physiques et psychiques survenant de façon cyclique pendant la phase lutéale (quelques jours à 2 semaines avant les règles, souvent 5 à 7 jours), disparaissant avec les règles : mastodynies, ballonnement, prise de poids, céphalées, irritabilité, humeur dépressive ; calendrier prospectif sur 2 cycles.",
    CNGOF, saisie=multiple("+Mastodynies", "+Prise de poids", "+Irritabilité", "Fièvre cyclique", "Hémoptysie")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("cyme-d3-span1", "035-10", "etiologies", "Spanioménorrhée : causes", "multiple", 3,
    "Spanioménorrhée : causes possibles ?",
    ["Hyperprolactinémie", "Hyperplasie congénitale des surrénales non classique", "Dysthyroïdie"],
    ["Cycle", "Ovulation"],
    "Causes",
    "Spanioménorrhée : cycles > 35-38 jours (moins de 9 cycles par an), elle traduit une dysovulation ; cause la plus fréquente : SOPK (après élimination des autres causes) ; autres : hyperprolactinémie, dysthyroïdie, hyperplasie congénitale des surrénales non classique, insuffisance ovarienne débutante, aménorrhée hypothalamique.",
    CNGOF, saisie=multiple("+Hyperprolactinémie", "+Hyperplasie congénitale des surrénales non classique", "+Dysthyroïdie", "Endométriose", "Fibrome sous-séreux")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("cyme-e3-bil1", "035-11", "biologie", "Aménorrhée : bilan hormonal", "multiple", 2,
    "Aménorrhée secondaire, β-hCG négatifs : dosages de première intention ?",
    ["Prolactine", "FSH", "TSH"],
    ["Cycle", "Hormones"],
    "Dosages",
    "Bilan d’une aménorrhée secondaire : éliminer une grossesse (β-hCG), puis prolactine, FSH, LH, estradiol, TSH ; testostérone et 17-OH-progestérone si hyperandrogénie ; échographie pelvienne ; test aux progestatifs selon le contexte ; IRM hypothalamo-hypophysaire si hyperprolactinémie ou hypogonadisme hypogonadotrope.",
    CNGOF, saisie=multiple("+Prolactine", "+FSH", "+TSH", "Cortisol libre urinaire", "Dosage de l’ACTH")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("cyme-f3-age1", "035-06", "etiologies", "Métrorragies : causes selon l’âge", "match", 2,
    "Âge et cause typique de métrorragies : appariez.",
    ["Appariement"],
    ["Femme", "Saignement"],
    "Âge",
    "Causes de métrorragies : selon l’âge : nouveau-née (crise génitale par chute des œstrogènes maternels), puberté (cycles anovulatoires, trouble de l’hémostase : Willebrand), âge de procréer (grossesse d’abord, polypes, fibromes, contraception), périménopause (insuffisance lutéale, hyperplasie), post-ménopause (cancer de l’endomètre à éliminer, atrophie).",
    CNGOF, saisie=appariement(("Nouveau-née", "Crise génitale"), ("Adolescente", "Cycles anovulatoires"), ("Post-ménopause", "Cancer de l’endomètre"))))

# --- couverture 2026-12 (vague 39) ---
C(Carte("cyme-g3-palm1", "035-07", "etiologies", "Saignements anormaux : classification PALM-COEIN", "match", 3,
    "Classification FIGO PALM-COEIN : lettre et cause : appariez.",
    ["Appariement"],
    ["Utérus", "Classification"],
    "FIGO",
    "Classification FIGO des saignements utérins anormaux PALM-COEIN : causes structurelles (Polype, Adénomyose, Léiomyome, Malignité-hyperplasie) et non structurelles (Coagulopathie, dysfonction Ovulatoire, Endomètre, Iatrogène, Non classé).",
    FIGO, saisie=appariement(("P", "Polype"), ("A", "Adénomyose"), ("L", "Léiomyome"), ("C", "Coagulopathie"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("cyme-i3-bil1", "035-12", "biologie", "Saignements utérins : bilan", "multiple", 2,
    "Saignements utérins anormaux : bilan ?",
    ["β-hCG", "Échographie pelvienne", "Bilan de Willebrand si ménorragies depuis la ménarche"],
    ["Utérus", "Saignement"],
    "Bilan",
    "Saignements utérins : éliminer une grossesse (β-hCG), NFS-ferritine, examen au spéculum, dépistage du cancer du col ; échographie pelvienne (épaisseur de l’endomètre, myomes) ; hystéroscopie diagnostique pour les lésions intracavitaires ; biopsie d’endomètre si facteurs de risque de cancer de l’endomètre ; maladie de Willebrand si ménorragies depuis la ménarche.",
    CNGOF, saisie=multiple("+β-hCG", "+Échographie pelvienne", "+Bilan de Willebrand si ménorragies depuis la ménarche", "Scanner cérébral", "Électromyogramme")))
C(Carte("cyme-i3-spm1", "035-01", "maladies", "Syndrome prémenstruel", "truefalse", 2,
    "Syndrome prémenstruel : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cycle", "Humeur"],
    "SPM",
    "Syndrome prémenstruel : symptômes physiques et psychiques survenant de façon cyclique pendant la phase lutéale (quelques jours à 2 semaines avant les règles, souvent 5 à 7 jours), disparaissant avec les règles, retentissant sur la vie quotidienne ; un calendrier prospectif des symptômes sur 2 cycles aide au diagnostic ; le trouble dysphorique prémenstruel en est la forme sévère à prédominance psychique (humeur dépressive).",
    CNGOF, saisie=vrai_faux("V Survenue en phase lutéale | Survenue en phase folliculaire", "V Calendrier prospectif sur 2 cycles | Dosage hormonal unique", "F Persistance après les règles | Disparition avec les règles")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("cyme-j3-bil1", "035-11", "biologie", "Aménorrhée secondaire : bilan", "order", 2,
    "Aménorrhée secondaire : remettre la démarche dans l’ordre",
    ["Ordre"],
    ["Cycle", "Hormones"],
    "Bilan",
    "Bilan d’une aménorrhée secondaire : étape 1 hCG, puis FSH, LH, estradiol, prolactine, TSH ; étape 2 selon le résultat : IRM hypothalamo-hypophysaire si hyperprolactinémie, 17-OH-progestérone et testostérone si hyperandrogénie, hystéroscopie si synéchies suspectées ; le test aux progestatifs est de moins en moins utilisé.",
    CNGOF, saisie=ordre("Dosage d’hCG", "FSH, LH, estradiol, prolactine, TSH", "Imagerie ciblée selon le résultat")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("cyme-k3-spa1", "035-10", "etiologies", "Spanioménorrhée : causes", "truefalse", 2,
    "Spanioménorrhée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cycle", "Ovulation"],
    "Cycles longs",
    "Spanioménorrhée = cycles > 35-38 jours (moins de 9 cycles par an), elle traduit une dysovulation ; cause la plus fréquente : SOPK (critères de Rotterdam, après élimination des autres causes) ; autres : hyperprolactinémie, dysthyroïdie, aménorrhée hypothalamique débutante, hyperplasie congénitale des surrénales non classique, insuffisance ovarienne débutante.",
    CNGOF, saisie=vrai_faux("V Cycles de plus de 35-38 jours | Cycles de moins de 21 jours", "V SOPK : cause la plus fréquente | Tumeur ovarienne : cause la plus fréquente", "F Traduit une ovulation normale | Traduit une dysovulation")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("cyme-l3-met1", "035-06", "etiologies", "Métrorragies : causes", "match", 2,
    "Associer chaque situation de métrorragies à la cause à évoquer",
    ["Appariement"],
    ["Saignement", "Utérus"],
    "Causes",
    "Métrorragies : toujours éliminer d’abord une grossesse (hCG) ; classification FIGO PALM-COEIN : lésions structurelles PALM (polype, adénomyose, léiomyome, malignité) et causes non structurelles COEIN (coagulopathie, ovulation, endomètre, iatrogène, non classées) ; saignements post-coïtaux : col (cancer, ectropion) ; métrorragies après la ménopause : cancer de l’endomètre jusqu’à preuve du contraire ; nouveau-né : crise génitale par chute des œstrogènes maternels.",
    CNGOF, saisie=appariement(("Ménopause", "Cancer de l’endomètre"), ("Femme en âge de procréer", "Grossesse"), ("Saignement post-coïtal", "Lésion du col"), ("Nouveau-née", "Crise génitale"))))
C(Carte("cyme-l3-men1", "035-07", "etiologies", "Ménorragies : causes", "multiple", 2,
    "Ménorragies : causes à rechercher ?",
    ["Fibrome sous-muqueux", "Maladie de Willebrand", "DIU au cuivre"],
    ["Règles", "Utérus"],
    "Causes",
    "Classification FIGO des saignements utérins anormaux PALM-COEIN ; causes organiques : fibromes sous-muqueux, polypes, adénomyose, cancer de l’endomètre ; troubles de l’hémostase (maladie de Willebrand : saignements après extraction dentaire, règles abondantes dès la puberté) ; iatrogènes : dispositif intra-utérin au cuivre, anticoagulants ; causes fonctionnelles (anovulation).",
    CNGOF, saisie=multiple("+Fibrome sous-muqueux", "+Maladie de Willebrand", "+DIU au cuivre", "DIU au lévonorgestrel", "Pilule progestative")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("cyme-o3-men1", "035-07", "etiologies", "Ménorragies : classification PALM-COEIN", "match", 2,
    "Associer chaque cause de saignement utérin anormal à son groupe PALM-COEIN",
    ["Appariement"],
    ["Utérus", "Saignement"],
    "PALM-COEIN",
    "Classification FIGO des saignements utérins anormaux PALM-COEIN : causes organiques (Polype, Adénomyose, Léiomyome, Malignité : cancer de l’endomètre, hyperplasie) ; causes non structurelles (Coagulopathie : troubles de l’hémostase comme la maladie de Willebrand, règles abondantes dès la puberté, saignements après extraction dentaire ; trouble Ovulatoire ; Endométrial ; Iatrogène : dispositif intra-utérin au cuivre, anticoagulants ; Non classé).",
    FIGO, saisie=appariement(("Fibrome sous-muqueux", "Léiomyome"), ("Willebrand", "Coagulopathie"), ("DIU au cuivre", "Iatrogène"), ("Hyperplasie atypique", "Malignité"))))
C(Carte("cyme-o3-met1", "035-06", "etiologies", "Métrorragies : causes selon l’âge", "match", 2,
    "Associer chaque situation de métrorragies à sa cause",
    ["Appariement"],
    ["Saignement", "Utérus"],
    "Causes",
    "Toujours éliminer d’abord une grossesse (GEU, fausse couche, môle) ; classification FIGO PALM-COEIN : lésions structurelles PALM (polype, adénomyose, fibrome sous-muqueux, malignité) et causes non structurelles COEIN ; saignements post-coïtaux : cancer du col, ectropion, cervicite ; post-ménopause : cancer de l’endomètre jusqu’à preuve du contraire ; nouveau-né : crise génitale par chute des œstrogènes maternels.",
    CNGOF, saisie=appariement(("Nouveau-née de 5 jours", "Crise génitale"), ("Saignement après rapport", "Lésion du col"), ("Femme ménopausée", "Cancer de l’endomètre à éliminer"), ("Retard de règles", "Grossesse"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("cyme-q3-nne1", "035-06", "etiologies", "Saignement vaginal de la nouveau-née", "unique", 2,
    "Nouveau-née de 5 jours, saignement vaginal minime : cause ?",
    ["Crise génitale hormonale"],
    ["Nouveau-né", "Saignement"],
    "Cause",
    "Métrorragies selon l’âge : nouveau-née (crise génitale par chute des œstrogènes maternels, bénigne), enfant (corps étranger, sévices), adolescente (anovulation, trouble de l’hémostase), femme en âge de procréer (grossesse d’abord), post-ménopause (cancer de l’endomètre) ; classification FIGO PALM-COEIN : lésions structurelles PALM et causes non structurelles COEIN.",
    CNGOF, saisie=unique("+Crise génitale hormonale", "Sévices sexuels", "Tumeur vaginale", "Trouble de l’hémostase congénital")))
C(Carte("cyme-q3-palm1", "035-07", "etiologies", "Ménorragies : PALM-COEIN", "truefalse", 2,
    "Ménorragies : classer fibrome, adénomyose et trouble de l’hémostase dans PALM-COEIN, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Utérus", "Règles"],
    "Classification",
    "Classification FIGO des saignements utérins anormaux PALM-COEIN : causes organiques structurelles (Polype, Adénomyose, Léiomyome, Malignité) et causes non structurelles ou fonctionnelles (Coagulopathie, troubles Ovulatoires, Endométriales, Iatrogènes, Non classées) ; règles abondantes dès la puberté : rechercher un trouble de l’hémostase (Willebrand).",
    FIGO, saisie=vrai_faux("V Fibrome = cause structurelle | Fibrome = cause non structurelle", "V Trouble de l’hémostase = cause non structurelle | Trouble de l’hémostase = cause structurelle", "V Adénomyose = cause structurelle | Adénomyose = cause non structurelle")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("cyme-r3-palm1", "035-06", "etiologies", "PALM-COEIN : causes structurelles", "multiple", 2,
    "Saignements utérins anormaux : causes structurelles du groupe PALM ?",
    ["Polype", "Adénomyose", "Léiomyome", "Malignité"],
    ["Utérus", "FIGO"],
    "PALM",
    "Classification FIGO PALM-COEIN des saignements utérins anormaux : lésions structurelles PALM (polype, adénomyose, léiomyome, malignité et hyperplasie) et causes non structurelles COEIN (coagulopathie, dysfonction ovulatoire, endométriale, iatrogène, non classée) ; chez la nouveau-née, crise génitale par chute des œstrogènes maternels.",
    CNGOF, saisie=multiple("+Polype", "+Adénomyose", "+Léiomyome", "+Malignité", "Coagulopathie", "Dysfonction ovulatoire")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-035-01", "035-04", "mecanismes", "Cycle menstruel", "unique", 4,
    "Pic hormonal qui déclenche l’ovulation ?",
    ["LH"],
    ["24 à 36 h avant", "Rétrocontrôle positif des œstrogènes"],
    "Mécanisme",
    "L’œstradiol élevé déclenche le pic de LH ; l’ovulation suit 24 à 36 heures après.",
    ("FIGO 2018 · Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms (PALM-COEIN). Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666"), saisie=unique("+LH", "FSH", "Prolactine", "Progestérone")))
C(Carte("v70-035-02", "035-04", "biologie", "Cycle menstruel", "unique", 5,
    "Quel dosage en milieu de phase lutéale confirme une ovulation ?",
    ["Progestérone"],
    ["Vers J21", "Corps jaune"],
    "Biologie",
    "Une progestérone élevée une semaine avant les règles signe la présence d’un corps jaune.",
    ("FIGO 2018 · Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms (PALM-COEIN). Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666"), saisie=unique("+Progestérone", "Testostérone", "AMH", "Prolactine")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-035-03", "035-04", "mecanismes", "Cycle menstruel", "unique", 7,
    "Cycle menstruel : quelle phase explique ses variations de durée ?",
    ["Folliculaire"],
    ["Première partie du cycle", "10 à 20 jours"],
    "Mécanisme",
    "L’autre phase reste fixe, 14 jours.",
    ("FIGO 2018 · Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms (PALM-COEIN). Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666"), saisie=unique("+Folliculaire", "Prémenstruelle", "Menstruelle", "Sécrétoire")))
C(Carte("v70-035-04", "035-04", "signes", "Cycle menstruel", "unique", 7,
    "Combien de temps après le début du pic de LH survient l’ovulation ?",
    ["36 heures environ"],
    ["Glaire filante", "Tests urinaires"],
    "Délai",
    "Pic d’estradiol juste avant.",
    ("FIGO 2018 · Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms (PALM-COEIN). Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666"), saisie=unique("+36 heures environ", "2 heures", "7 jours", "14 jours")))
C(Carte("v70-035-05", "035-12", "imagerie", "Saignements utérins", "unique", 7,
    "Polype endométrial suspecté : quelle échographie le montre le mieux ?",
    ["Hystérosonographie"],
    ["Sérum dans la cavité", "Première partie de cycle"],
    "Imagerie",
    "Hystéroscopie pour confirmer et traiter.",
    ("CNGOF · Recommandations pour la pratique clinique, ménométrorragies (2008) et saignements utérins anormaux", "https://cngof.fr"), saisie=unique("+Hystérosonographie", "Échographie rénale", "Doppler artériel", "Échographie abdominale")))
C(Carte("v70-035-06", "035-12", "signes", "Saignements utérins", "unique", 7,
    "Règles abondantes : quel score chiffre le saignement ?",
    ["Higham"],
    ["> 100 : ménorragie", "Protections comptées"],
    "Évaluation",
    "80 mL par cycle.",
    ("CNGOF · Recommandations pour la pratique clinique, ménométrorragies (2008) et saignements utérins anormaux", "https://cngof.fr"), saisie=unique("+Higham", "Bishop", "Ferriman", "Nugent")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-035-07", "035-03", "sante-publique", "Troubles du cycle", "unique", 7,
    "Syndrome prémenstruel : à quel moment cesse-t-il ?",
    ["Avec l’arrivée des règles"],
    ["Phase lutéale", "Tension mammaire, irritabilité"],
    "Santé publique",
    "Calendrier sur deux cycles.",
    ("CNGOF · Référentiel de gynécologie, item 35 Anomalies du cycle menstruel, métrorragies", "https://cngof.fr"), saisie=unique("+Avec l’arrivée des règles", "À l’ovulation", "En milieu de phase folliculaire", "Jamais")))
C(Carte("v70-035-08", "035-05", "complications", "Troubles du cycle", "unique", 7,
    "Aménorrhée prolongée de la sportive : quelle conséquence osseuse ?",
    ["Fracture de fatigue"],
    ["Hypoestrogénie", "Déficit énergétique"],
    "Complication",
    "Triade de l’athlète.",
    ("CNGOF · Référentiel de gynécologie, item 35 Anomalies du cycle menstruel, métrorragies", "https://cngof.fr"), saisie=unique("+Fracture de fatigue", "Ostéophytose", "Maladie de Paget", "Hyperostose")))
C(Carte("v71-035-01", "035-09", "etiologies", "Hypophyse après hémorragie", "unique", 6,
    "Quel syndrome supprime règles et lait après une hémorragie de la délivrance ?",
    ["Syndrome de Sheehan"],
    ["Nécrose de l’hypophyse", "Cortisol à doser"],
    "Syndrome",
    "L’hydrocortisone passe avant l’hormone thyroïdienne.",
    ("CNGOF · Référentiel de gynécologie, item 35 Anomalies du cycle menstruel, métrorragies", "https://cngof.fr"), saisie=unique("+Syndrome de Sheehan", "Syndrome d’Asherman", "Syndrome de Turner", "Syndrome de Rokitansky")))
C(Carte("v71-035-02", "035-09", "biologie", "Médicament et lait", "unique", 4,
    "Quelle hormone élevée arrête les règles sous neuroleptique ?",
    ["Prolactine"],
    ["Galactorrhée", "Dopamine bloquée"],
    "Hormone",
    "Éliminer d’abord une grossesse.",
    ("CNGOF · Référentiel de gynécologie, item 35 Anomalies du cycle menstruel, métrorragies", "https://cngof.fr"), saisie=unique("+Prolactine", "TSH", "Progestérone", "Testostérone")))
C(Carte("v71-035-03", "035-04", "seuils", "Règles qui n’en finissent pas", "unique", 2,
    "Au-delà de quelle durée parle-t-on de règles prolongées ?",
    ["8 jours"],
    ["Définition internationale", "Avec ou sans abondance"],
    "Durée",
    "En dessous, la durée est normale.",
    ("FIGO 2018 · Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms (PALM-COEIN). Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666"), saisie=unique("+8 jours", "2 jours", "4 jours", "15 jours")))
C(Carte("v71-035-04", "035-04", "biologie", "Plateau thermique", "unique", 1,
    "Quelle hormone élève la température après l’ovulation ?",
    ["Progestérone"],
    ["Corps jaune", "Second plateau"],
    "Hormone",
    "Le décalage est d’environ 0,3 à 0,5 °C.",
    ("FIGO 2018 · Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms (PALM-COEIN). Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666"), saisie=unique("+Progestérone", "Œstradiol", "FSH", "Testostérone")))
C(Carte("v71-035-05", "035-04", "mecanismes", "Cycles de quarante jours", "unique", 2,
    "Cycles longs mais ovulatoires : quelle phase est allongée ?",
    ["Folliculaire"],
    ["L’autre dure environ 14 jours", "Très variable"],
    "Phase",
    "La phase lutéale varie peu, autour de 14 jours.",
    ("FIGO 2018 · Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms (PALM-COEIN). Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666"), saisie=unique("+Folliculaire", "Lutéale", "Menstruelle", "Sécrétoire tardive")))
C(Carte("v71-035-06", "035-04", "seuils", "De la piqûre à la ponction", "unique", 3,
    "Déclenchement par hCG en FIV : après quel délai ponctionner les follicules ?",
    ["36 heures environ"],
    ["Avant l’ovulation", "Horaire strict"],
    "Délai",
    "La ponction précède de peu l’ovulation.",
    ("FIGO 2018 · Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms (PALM-COEIN). Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666"), saisie=unique("+36 heures environ", "6 heures environ", "12 heures environ", "5 jours environ")))
C(Carte("v71-035-07", "035-12", "biologie", "Des règles de famille", "unique", 1,
    "Ménorragies et épistaxis chez une adolescente : quel bilan ?",
    ["Bilan d’hémostase"],
    ["Facteur Willebrand", "Antécédents familiaux"],
    "Bilan",
    "La maladie de Willebrand est la cause constitutionnelle la plus fréquente.",
    ("CNGOF · Recommandations pour la pratique clinique, ménométrorragies (2008) et saignements utérins anormaux", "https://cngof.fr"), saisie=unique("+Bilan d’hémostase", "Bilan thyroïdien complet", "Caryotype", "Sérologies")))
C(Carte("v71-035-08", "035-12", "imagerie", "Du sérum dans la cavité", "unique", 2,
    "Quel examen décolle les parois de l’utérus pour voir un polype ?",
    ["Hystérosonographie"],
    ["Sérum physiologique", "Sonde endovaginale"],
    "Examen",
    "L’hystéroscopie permet ensuite l’ablation.",
    ("CNGOF · Recommandations pour la pratique clinique, ménométrorragies (2008) et saignements utérins anormaux", "https://cngof.fr"), saisie=unique("+Hystérosonographie", "Hystérosalpingographie", "Colposcopie", "Coelioscopie")))
C(Carte("v71-035-09", "035-12", "scores", "Compter les protections", "unique", 2,
    "Combien de tampons, combien de caillots : quel score remplit la patiente ?",
    ["Higham"],
    ["Plus de 100 points", "Remplissage à domicile"],
    "Score",
    "Au-delà de 100, on parle de ménorragies.",
    ("CNGOF · Recommandations pour la pratique clinique, ménométrorragies (2008) et saignements utérins anormaux", "https://cngof.fr"), saisie=unique("+Higham", "Bishop", "Apgar", "Kupperman")))
C(Carte("v71-035-10", "035-09", "biologie", "Du lait sans bébé", "unique", 1,
    "Aménorrhée et galactorrhée : quelle hormone doser ?",
    ["Prolactine"],
    ["Neuroleptique", "IRM si élevée"],
    "Hormone",
    "Au-delà de 200 ng/mL, un macroadénome est probable.",
    ("CNGOF · Référentiel de gynécologie, item 35 Anomalies du cycle menstruel, métrorragies", "https://cngof.fr"), saisie=unique("+Prolactine", "Progestérone en phase lutéale", "Ocytocine", "Testostérone")))
C(Carte("v71-035-11", "035-01", "signes", "Le jour où tout cesse", "unique", 1,
    "Syndrome prémenstruel : quel événement met fin à l’irritabilité ?",
    ["Début des règles"],
    ["Intervalle libre ensuite", "Calendrier sur deux cycles"],
    "Événement",
    "Un intervalle libre suit cet événement.",
    ("CNGOF · Référentiel de gynécologie, item 35 Anomalies du cycle menstruel, métrorragies", "https://cngof.fr"), saisie=unique("+Début des règles", "Ovulation du cycle suivant", "Rapport sexuel", "Milieu du cycle")))
C(Carte("v71-035-12", "035-01", "maladies", "Quand l’humeur domine", "unique", 2,
    "Irritabilité cyclique invalidante décrite par le DSM-5 : quel diagnostic ?",
    ["Trouble dysphorique prémenstruel"],
    ["ISRS efficaces", "Deux cycles notés"],
    "Diagnostic",
    "Un ISRS y est efficace.",
    ("CNGOF · Référentiel de gynécologie, item 35 Anomalies du cycle menstruel, métrorragies", "https://cngof.fr"), saisie=unique("+Trouble dysphorique prémenstruel", "Trouble bipolaire à cycles rapides", "Cyclothymie", "Dépression saisonnière")))
C(Carte("v71-035-13", "035-01", "signes", "Un intervalle libre", "unique", 2,
    "Calendrier prémenstruel : quelle phase du cycle doit rester sans plainte ?",
    ["Folliculaire"],
    ["Première moitié", "Sinon autre cause"],
    "Phase",
    "Une gêne à ce moment fait chercher une autre cause.",
    ("CNGOF · Référentiel de gynécologie, item 35 Anomalies du cycle menstruel, métrorragies", "https://cngof.fr"), saisie=unique("+Folliculaire", "Lutéale tardive", "Ovulatoire et lutéale", "Sécrétoire")))
C(Carte("v71-035-14", "035-13", "prises-en-charge", "D’abord remplir", "unique", 1,
    "Règles hémorragiques avec 78/40 et marbrures : que faire avant de chercher la cause ?",
    ["Réanimation hémodynamique"],
    ["Deux voies veineuses", "Groupe et RAI"],
    "Priorité",
    "Elle précède tout examen étiologique.",
    ("CNGOF · Recommandations pour la pratique clinique, ménométrorragies (2008) et saignements utérins anormaux", "https://cngof.fr"), saisie=unique("+Réanimation hémodynamique", "Hystéroscopie", "Pose d’un stérilet", "Échographie pelvienne détaillée")))
C(Carte("v71-035-15", "035-13", "maladies", "Le test avant tout", "unique", 1,
    "Saignement et douleur latérale à 30 ans : quelle urgence vitale chercher d’abord ?",
    ["Grossesse extra-utérine"],
    ["hCG systématique", "Échographie"],
    "Urgence",
    "Un dosage d’hCG systématique y conduit.",
    ("CNGOF · Recommandations pour la pratique clinique, ménométrorragies (2008) et saignements utérins anormaux", "https://cngof.fr"), saisie=unique("+Grossesse extra-utérine", "Polype du col hémorragique", "Endométriose", "Vaginite")))
C(Carte("v71-035-16", "035-03", "signes", "Un calendrier qui parle", "unique", 1,
    "Irritabilité et seins tendus chaque mois : quand ces symptômes disparaissent-ils ?",
    ["Avec l’arrivée des règles"],
    ["Phase lutéale", "Agenda sur deux cycles"],
    "Moment",
    "Ils occupent la phase lutéale.",
    ("CNGOF · Référentiel de gynécologie, item 35 Anomalies du cycle menstruel, métrorragies", "https://cngof.fr"), saisie=unique("+Avec l’arrivée des règles", "Au milieu du cycle", "À l’ovulation", "Après la ménopause seulement")))
C(Carte("v71-035-17", "035-13", "prises-en-charge", "Deux tuyaux d’abord", "unique", 5,
    "Femme en choc hémorragique d’origine génitale : quel accès vasculaire poser ?",
    ["Deux voies veineuses"],
    ["Gros calibre", "Groupe, RAI, hCG prélevés"],
    "Accès",
    "Le remplissage commence sans attendre les résultats.",
    ("CNGOF · Recommandations pour la pratique clinique, ménométrorragies (2008) et saignements utérins anormaux", "https://cngof.fr"), saisie=unique("+Deux voies veineuses", "Une voie sous-cutanée", "Un cathéter artériel seul", "Une sonde gastrique")))
C(Carte("v71-035-18", "035-13", "maladies", "Rien dans l’utérus", "unique", 5,
    "Aménorrhée, malaise, échographie avec utérus vide : quelle urgence hémorragique ?",
    ["Grossesse extra-utérine"],
    ["hCG positives", "Hémopéritoine possible"],
    "Urgence",
    "Au troisième trimestre, un saignement indolore évoque un placenta prævia.",
    ("CNGOF · Recommandations pour la pratique clinique, ménométrorragies (2008) et saignements utérins anormaux", "https://cngof.fr"), saisie=unique("+Grossesse extra-utérine", "Fibrome", "Placenta prævia", "Atonie utérine")))
C(Carte("v71-035-19", "035-13", "maladies", "Du rouge sans douleur", "unique", 5,
    "32 SA, saignement rouge et indolore, utérus souple : quelle cause ?",
    ["Placenta prævia"],
    ["Pas de toucher vaginal", "Échographie d’abord"],
    "Cause",
    "Un utérus dur et douloureux oriente vers l’hématome rétroplacentaire.",
    ("CNGOF · Recommandations pour la pratique clinique, ménométrorragies (2008) et saignements utérins anormaux", "https://cngof.fr"), saisie=unique("+Placenta prævia", "Hématome rétroplacentaire", "Rupture utérine", "Bouchon muqueux")))
