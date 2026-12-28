"""Item 124 · Ménopause, insuffisance ovarienne prématurée, andropause, déficit androgénique lié à l’âge."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

CNGOF = ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr")
ESHRE = ("ESHRE 2024 · Guideline on premature ovarian insufficiency (actualisation de 2016)", "https://www.eshre.eu")
CEEDMM = ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 124 ; SFE-AFU, déficit androgénique lié à l’âge", "https://www.sfendocrino.org")
HASOP = ("HAS 2006-2023 · Traitements de l’ostéoporose et dépistage organisé du cancer du sein", "https://www.has-sante.fr")

LOT = Lot(items=[124], theme={124: "gyn"}, icone={124: "uterus"}, etiquette={124: "Ménopause et andropause"})
C = LOT.cartes.append

C(Carte("meno-def", "124-01", "maladies", "Ménopause et périménopause", "match", 1,
    "Associe chaque terme à sa définition.",
    ["Ménopause : arrêt définitif des règles ; périménopause : transition avec cycles irréguliers"],
    ["12 mois", "Diagnostic rétrospectif"],
    "Définitions",
    "La ménopause est l’arrêt définitif des menstruations lié à la disparition de l’activité folliculaire ovarienne ; son diagnostic est rétrospectif, après 12 mois d’aménorrhée. La périménopause est la période de transition qui précède la ménopause (irrégularités des cycles, alternance d’hyper et d’hypoœstrogénie) et s’étend jusqu’à 12 mois après les dernières règles. La postménopause suit.",
    CNGOF, saisie=appariement(("Ménopause", "Arrêt définitif des règles"), ("Périménopause", "Transition avec cycles irréguliers"), ("Postménopause", "Période après la ménopause"))))
C(Carte("meno-age", "124-02", "seuils", "Âge de la ménopause naturelle", "single", 2,
    "Âge moyen de la ménopause naturelle en France ?",
    ["51 ans"],
    ["Tabac", "Ménopause précoce"],
    "Épidémiologie",
    "L’âge moyen de la ménopause naturelle est d’environ 51 ans en France ; elle survient entre 45 et 55 ans chez la plupart des femmes. Entre 40 et 45 ans, on parle de ménopause précoce ; avant 40 ans, d’insuffisance ovarienne prématurée. Le tabac avance la ménopause d’un à deux ans ; l’âge de la ménopause de la mère est un facteur prédictif.",
    CNGOF, saisie=unique("+51 ans", "45 ans", "48 ans", "55 ans")))
C(Carte("meno-iop", "124-03", "maladies", "Insuffisance ovarienne prématurée", "truefalse", 2,
    "Bilan d’une insuffisance ovarienne prématurée : vrai ou faux ?",
    ["Avant 40 ans, aménorrhée et FSH > 25 UI/L"],
    ["Turner", "X fragile"],
    "Définition et diagnostic",
    "L’insuffisance ovarienne prématurée (IOP) associe, avant 40 ans, une aménorrhée ou une oligoménorrhée d’au moins 4 mois et une FSH supérieure à 25 UI/L. ESHRE 2016 exigeait deux dosages à au moins 4 semaines d’intervalle ; l’actualisation ESHRE 2024 admet un seul dosage élevé dans un contexte évocateur (l’AMH basse aide en cas de doute). Bilan étiologique : caryotype (Turner, mosaïques), recherche de prémutation FMR1 (X fragile), anticorps (anti-21-hydroxylase, thyroïde), antécédents de chimiothérapie, radiothérapie ou chirurgie ovarienne. Des grossesses spontanées restent possibles dans environ 5 % des cas.",
    ESHRE, saisie=vrai_faux("V L’IOP se définit avant 40 ans | L’IOP se définit avant 50 ans", "V Un caryotype fait partie du bilan | Le caryotype est inutile", "V La prémutation FMR1 est recherchée | La prémutation FMR1 est sans rapport avec l’IOP", "F Une grossesse spontanée est impossible | Une grossesse spontanée reste possible", "F Le diagnostic repose sur une estradiolémie élevée | Le diagnostic repose sur une FSH élevée")))
C(Carte("meno-diag", "124-04", "signes", "Diagnostic de la ménopause", "single", 1,
    "Femme de {50-56} ans, aménorrhée de 12 mois, bouffées de chaleur : examen hormonal nécessaire ?",
    ["Aucun, le diagnostic est clinique"],
    ["Âge et aménorrhée suffisent", "Doute"],
    "Après 50 ans",
    "Chez une femme de plus de 45 ans, une aménorrhée de 12 mois associée ou non à des signes climatériques suffit au diagnostic : aucun dosage n’est nécessaire. En cas de doute (hystérectomie, contraception progestative ou DIU hormonal masquant les règles, aménorrhée atypique), on peut doser FSH (élevée) et estradiol (bas), ou réaliser un test aux progestatifs (absence d’hémorragie de privation). Les dosages sont peu fiables en périménopause en raison des fluctuations.",
    CNGOF, saisie=unique("+Aucun, diagnostic clinique", "FSH et estradiol", "AMH", "Test aux progestatifs")))
C(Carte("meno-climat", "124-05", "signes", "Syndrome climatérique", "multi", 1,
    "Quels symptômes composent le syndrome climatérique ?",
    ["Bouffées de chaleur, sueurs nocturnes, troubles du sommeil, irritabilité, sécheresse vaginale"],
    ["Vasomoteurs", "Syndrome génito-urinaire"],
    "Syndrome climatérique",
    "Le syndrome climatérique associe : bouffées de chaleur et sueurs nocturnes (symptômes vasomoteurs, les plus fréquents), troubles du sommeil, asthénie, irritabilité, anxiété, troubles de l’humeur et de la concentration, arthralgies, baisse de la libido, et syndrome génito-urinaire de la ménopause (sécheresse vaginale, dyspareunie, brûlures, impériosités, infections urinaires récidivantes). Son intensité est très variable.",
    CNGOF, saisie=multiple("+Bouffées de chaleur", "+Sueurs nocturnes", "+Troubles du sommeil", "+Sécheresse vaginale", "Mastodynies", "Galactorrhée")))
C(Carte("meno-bdc", "124-06", "signes", "Bouffées de chaleur typiques ou atypiques", "sort", 2,
    "Bouffée de chaleur typique de la ménopause ou atypique à explorer ?",
    ["Atypique : palpitations, hypotension, diarrhée, flush prolongé"],
    ["Carcinoïde", "Phéochromocytome"],
    "Bouffées de chaleur",
    "Typique : sensation brutale de chaleur partant du thorax et montant vers le cou et le visage, avec rougeur puis sueurs, durant quelques minutes, plus fréquente la nuit, déclenchée par la chaleur, le stress, l’alcool. Atypique : flush prolongé, accompagné de palpitations, de céphalées, d’hypertension ou d’hypotension, de diarrhée, de bronchospasme, ou survenant chez un homme ou une femme non ménopausée ; il faut rechercher une hyperthyroïdie, un phéochromocytome, une tumeur neuroendocrine (carcinoïde), une mastocytose ou une cause médicamenteuse.",
    CNGOF, saisie=tri("Typique", "Atypique", a=["Chaleur montant du thorax au visage", "Durée de 2 minutes", "Suivie de sueurs nocturnes"], b=["Flush avec diarrhée", "Accès avec palpitations et HTA", "Flush avec bronchospasme"])))
C(Carte("meno-oestro", "124-07", "signes", "Hypoœstrogénie et hyperœstrogénie", "sort", 1,
    "Signe d’hypoœstrogénie ou d’hyperœstrogénie ?",
    ["Hypo : bouffées de chaleur, sécheresse vaginale ; hyper : mastodynies, ménorragies"],
    ["Périménopause", "Insuffisance lutéale"],
    "Signes",
    "Hypoœstrogénie (ménopause) : bouffées de chaleur, sueurs, sécheresse et atrophie vulvovaginale, dyspareunie, troubles urinaires, sécheresse cutanée. Hyperœstrogénie relative (périménopause, par insuffisance lutéale avec œstrogènes encore produits) : mastodynies, gonflement abdominal, prise de poids, irritabilité, syndrome prémenstruel majoré, ménorragies et ménométrorragies, cycles courts.",
    CNGOF, saisie=tri("Hypoœstrogénie", "Hyperœstrogénie", a=["Bouffées de chaleur", "Sécheresse vaginale", "Dyspareunie"], b=["Mastodynies", "Ménorragies", "Gonflement abdominal prémenstruel"])))
C(Carte("meno-effets", "124-08", "complications", "Effets de la ménopause dans le temps", "match", 2,
    "Associe chaque délai à l’effet de la carence œstrogénique.",
    ["Court terme : syndrome climatérique ; moyen terme : atrophie génito-urinaire ; long terme : ostéoporose, risque cardiovasculaire"],
    ["Ostéoporose", "Athérosclérose"],
    "Effets",
    "Court terme : syndrome climatérique (bouffées de chaleur, sueurs, troubles du sommeil et de l’humeur). Moyen terme : syndrome génito-urinaire (atrophie vulvovaginale, dyspareunie, infections urinaires), atrophie cutanée. Long terme : perte osseuse accélérée et ostéoporose (fractures), augmentation du risque cardiovasculaire (perte de la protection œstrogénique, modification du profil lipidique), modifications de la répartition des graisses.",
    CNGOF, saisie=appariement(("Court terme", "Bouffées de chaleur"), ("Moyen terme", "Atrophie vulvovaginale"), ("Long terme", "Ostéoporose fracturaire"))))
C(Carte("meno-thm", "124-09", "medicaments", "Principes du traitement hormonal de la ménopause", "truefalse", 2,
    "Traitement hormonal de la ménopause : vrai ou faux ?",
    ["Œstrogène, de préférence transdermique, plus progestatif si utérus"],
    ["Transdermique", "Progestérone naturelle"],
    "Principes du THM",
    "Le THM associe un œstrogène (17-bêta-estradiol, de préférence par voie transdermique qui n’augmente pas le risque thromboembolique veineux) et, chez la femme non hystérectomisée, un progestatif (progestérone naturelle micronisée ou dydrogestérone, moins associées au risque de cancer du sein) pour protéger l’endomètre. Il est indiqué en cas de troubles climatériques altérant la qualité de vie, à la dose minimale efficace, avec réévaluation au moins annuelle de la balance bénéfice-risque ; il peut prévenir l’ostéoporose chez une femme à risque fracturaire en début de ménopause.",
    CNGOF, saisie=vrai_faux("V La voie transdermique limite le risque thromboembolique veineux | La voie transdermique augmente le risque thromboembolique veineux", "V Un progestatif est associé si l’utérus est en place | Un progestatif est inutile si l’utérus est en place", "V La balance bénéfice-risque est réévaluée chaque année | Le THM est prescrit sans réévaluation", "F Le THM est recommandé à toutes les femmes ménopausées | Le THM n’est pas recommandé à toutes les femmes ménopausées", "F Les œstrogènes seuls suffisent chez une femme non hystérectomisée | Un progestatif doit s’associer aux œstrogènes chez une femme non hystérectomisée")))
C(Carte("meno-avant-thm", "124-10", "biologie", "Bilan avant THM", "multi", 2,
    "Quels examens réaliser avant de débuter un THM ?",
    ["Examen clinique et des seins, mammographie, dépistage du col, bilan lipidique et glycémie"],
    ["Imagerie du sein", "Pas de FSH"],
    "Bilan préthérapeutique",
    "Avant un THM : interrogatoire (antécédents personnels et familiaux de cancer du sein, thromboses, maladie cardiovasculaire), examen clinique complet avec pression artérielle, poids et examen des seins, mammographie récente (moins d’un an), dépistage du cancer du col à jour, bilan lipidique et glycémie à jeun. Ni dosage hormonal ni échographie pelvienne systématiques ; ostéodensitométrie selon les facteurs de risque.",
    CNGOF, saisie=multiple("+Examen clinique des seins", "+Mammographie récente", "+Dépistage du cancer du col à jour", "+Bilan lipidique et glycémie", "Dosage de la FSH", "Densitométrie osseuse systématique")))
C(Carte("meno-ci", "124-11", "medicaments", "Contre-indications du THM", "multi", 2,
    "Quelles sont les contre-indications du THM ?",
    ["Cancer du sein, accident thromboembolique, maladie artérielle, saignement inexpliqué"],
    ["Hormonosensibilité", "Thrombose artérielle"],
    "Contre-indications",
    "Contre-indications : cancer du sein (actuel ou antécédent) et autres cancers hormonodépendants, antécédent d’accident thromboembolique veineux (pour la voie orale ; la voie transdermique se discute avec prudence), maladie artérielle (infarctus, AVC, artériopathie), saignement génital inexpliqué, hépatopathie sévère évolutive, HTA non contrôlée, porphyrie. Un antécédent de cancer de l’endomètre ou de méningiome (progestatifs) impose un avis spécialisé.",
    CNGOF, saisie=multiple("+Antécédent de cancer du sein", "+Antécédent d’AVC ischémique", "+Saignement génital inexpliqué", "+Hépatopathie sévère", "Hypercholestérolémie traitée", "Bouffées de chaleur sévères")))
C(Carte("meno-balance", "124-12", "prises-en-charge", "Balance bénéfice-risque du THM", "sort", 2,
    "Effet du THM : bénéfice ou risque ?",
    ["Bénéfices : bouffées de chaleur, os ; risques : cancer du sein, thromboses, AVC"],
    ["WHI", "IOP"],
    "Balance bénéfice-risque",
    "Bénéfices : disparition des symptômes vasomoteurs et génito-urinaires, prévention de la perte osseuse et des fractures, réduction du risque de cancer colorectal. Risques : cancer du sein (surtout avec certains progestatifs de synthèse et après 5 ans), thrombose veineuse (voie orale), AVC, maladie coronaire si le traitement débute tardivement (après 60 ans ou plus de 10 ans après la ménopause). En cas d’IOP, le THM est recommandé au moins jusqu’à l’âge habituel de la ménopause (environ 51 ans), car il compense une carence précoce sans augmenter les risques au-delà de ceux de femmes du même âge. Alternatives : antidépresseurs ISRS ou IRSN, gabapentine, fézolinétant pour les bouffées de chaleur ; lubrifiants, hydratants ou œstrogènes locaux pour la sécheresse ; bisphosphonates pour l’os.",
    CNGOF, saisie=tri("Bénéfice", "Risque", a=["Moins de bouffées de chaleur", "Moins de fractures", "Moins de sécheresse vaginale"], b=["Cancer du sein", "Thrombose veineuse par voie orale", "AVC ischémique"])))
C(Carte("meno-hygiene", "124-13", "prises-en-charge", "Mesures hygiénodiététiques", "multi", 2,
    "Quels conseils donner à une femme ménopausée ?",
    ["Activité physique, calcium et vitamine D, arrêt du tabac, dépistages"],
    ["Os", "Cardiovasculaire"],
    "Mesures éducatives",
    "Conseils : activité physique régulière (en charge pour l’os, endurance pour le cœur), apports calciques suffisants (environ 1 g/j, surtout alimentaires) et vitamine D, arrêt du tabac, limitation de l’alcool, contrôle du poids, alimentation équilibrée, prévention des chutes, dépistage des facteurs de risque cardiovasculaire, participation au dépistage organisé du cancer du sein (mammographie tous les 2 ans de 50 à 74 ans) et du col.",
    HASOP, saisie=multiple("+Activité physique régulière", "+Apports calciques suffisants", "+Arrêt du tabac", "+Mammographie de dépistage", "Régime sans laitage", "Reprise du tabac")))
C(Carte("meno-metrorragie", "124-14", "prises-en-charge", "Métrorragie post-ménopausique", "single", 1,
    "Métrorragie chez une femme ménopausée sans THM : premier examen ?",
    ["Échographie pelvienne endovaginale"],
    ["Cancer de l’endomètre", "Épaisseur > 4 mm"],
    "Métrorragie post-ménopausique",
    "Toute métrorragie après la ménopause doit être explorée pour éliminer un cancer de l’endomètre (environ 10 % des cas). Examen clinique (spéculum, col, frottis si besoin), échographie pelvienne endovaginale (épaisseur de l’endomètre ; au-delà de 4 mm sans THM, exploration), biopsie d’endomètre (pipelle de Cornier) et hystéroscopie diagnostique avec biopsies. Une atrophie endométriale est la cause la plus fréquente, mais c’est un diagnostic d’élimination.",
    CNGOF, saisie=unique("+Échographie endovaginale", "Dosage de la FSH", "Scanner abdominopelvien injecté", "Surveillance simple")))
C(Carte("meno-andro-def", "124-15", "maladies", "Déficit androgénique lié à l’âge", "single", 1,
    "Comment définit-on le déficit androgénique lié à l’âge ?",
    ["Symptômes évocateurs et testostérone basse confirmée"],
    ["Clinique et biologie", "Pas universel"],
    "Définition",
    "Le déficit androgénique lié à l’âge (DALA, « andropause ») est un syndrome clinique et biologique de l’homme vieillissant associant des symptômes évocateurs (surtout sexuels) et une testostéronémie basse confirmée. Contrairement à la ménopause, il n’est ni universel ni brutal : la fonction testiculaire décline progressivement et seule une minorité d’hommes présente un déficit symptomatique.",
    CEEDMM, saisie=unique("+Symptômes évocateurs et testostérone basse confirmée", "Arrêt brutal de la fonction testiculaire à 50 ans", "Testostérone basse isolée sans symptôme", "Dysfonction érectile isolée")))
C(Carte("meno-testicule", "124-16", "mecanismes", "Fonction testiculaire et âge", "truefalse", 2,
    "Évolution de la fonction testiculaire avec l’âge : vrai ou faux ?",
    ["Baisse progressive de la testostérone, hausse de la SHBG"],
    ["SHBG", "Testostérone biodisponible"],
    "Physiopathologie",
    "Avec l’âge, la testostérone totale baisse progressivement (environ 1 % par an après 40 ans) tandis que la SHBG augmente : la testostérone libre et biodisponible diminue donc davantage. L’atteinte est mixte, testiculaire et hypothalamo-hypophysaire, et aggravée par l’obésité, le diabète, les maladies chroniques et certains médicaments. La spermatogenèse est relativement préservée : la paternité reste possible.",
    CEEDMM, saisie=vrai_faux("V La testostérone baisse progressivement avec l’âge | La testostérone augmente avec l’âge", "V La SHBG augmente avec l’âge | La SHBG diminue avec l’âge", "V L’obésité aggrave le déficit | L’obésité protège du déficit", "F La spermatogenèse s’arrête après 60 ans | La spermatogenèse persiste après 60 ans", "F Le déclin est brutal comme à la ménopause | Le déclin est progressif, sans arrêt brutal")))
C(Carte("meno-andro-diag", "124-17", "biologie", "Diagnostic du déficit androgénique", "multi", 1,
    "Quels éléments permettent de poser le diagnostic de déficit androgénique lié à l’âge ?",
    ["Baisse de libido, dysfonction érectile, testostérone matinale basse à deux reprises"],
    ["Rythme circadien", "Origine centrale ou testiculaire"],
    "Diagnostic",
    "Clinique : symptômes sexuels (baisse de la libido, diminution des érections matinales, dysfonction érectile), plus spécifiques que l’asthénie, la baisse de l’humeur ou la perte de force musculaire. Biologie : testostérone totale dosée le matin (avant 11 h), à jeun, basse à deux reprises ; LH pour distinguer une origine testiculaire (LH élevée) d’une origine centrale (LH basse ou normale : prolactine, ferritine, IRM hypophysaire selon le contexte) ; SHBG ou testostérone biodisponible si valeur limite.",
    CEEDMM, saisie=multiple("+Baisse de la libido", "+Diminution des érections matinales", "+Testostérone matinale basse à deux reprises", "+Dosage de la LH", "Testostérone dosée l’après-midi", "Polyglobulie")))
C(Carte("meno-andro-dd", "124-18", "etiologies", "Diagnostics différentiels du DALA", "multi", 2,
    "Quels diagnostics différentiels évoquer devant un déficit androgénique chez un homme âgé ?",
    ["Hypogonadisme organique, hyperprolactinémie, dépression, hypothyroïdie, médicaments, obésité"],
    ["Hypogonadisme organique", "Iatrogénie"],
    "Diagnostics différentiels",
    "Avant de retenir un DALA, on élimine : un hypogonadisme organique (tumeur hypophysaire, hyperprolactinémie, hémochromatose, syndrome de Klinefelter), une cause médicamenteuse (opioïdes, corticoïdes, analogues de la GnRH, spironolactone), une dépression, une hypothyroïdie, une obésité ou un diabète (baisse de la SHBG), un syndrome d’apnées du sommeil, une maladie chronique (insuffisance rénale, cirrhose), l’alcoolisme.",
    CEEDMM, saisie=multiple("+Hyperprolactinémie", "+Hémochromatose", "+Traitement par opioïdes", "+Dépression", "+Hypothyroïdie", "Hypertrophie bénigne de la prostate")))
C(Carte("meno-andro-effets", "124-19", "complications", "Conséquences d’un déficit androgénique non traité", "multi", 2,
    "Quelles conséquences d’un déficit androgénique non traité ?",
    ["Ostéoporose, sarcopénie, masse grasse accrue, anémie, troubles sexuels et de l’humeur"],
    ["Os", "Muscle"],
    "Conséquences",
    "Un déficit androgénique non traité expose à : troubles sexuels (libido, érection), asthénie et humeur dépressive, perte de masse et de force musculaires (sarcopénie), augmentation de la masse grasse abdominale et de l’insulinorésistance, ostéoporose (fractures), anémie modérée. La substitution n’est proposée qu’en cas de déficit symptomatique confirmé, après élimination des contre-indications (cancer de la prostate, polyglobulie, apnées sévères non traitées).",
    CEEDMM, saisie=multiple("+Ostéoporose", "+Sarcopénie", "+Anémie modérée", "+Augmentation de la masse grasse", "Polyglobulie", "Hypertrophie musculaire")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "meno-def": "edn-124-01-v58",
    "meno-climat": "edn-124-05-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("meno-w-dg", "124-04", "signes", "Diagnostic de la ménopause", "single", 6,
    "Femme de {50-56} ans, aménorrhée de 12 mois, bouffées de chaleur : diagnostic ?",
    ["Ménopause clinique"],
    ["Sans dosage", "Âge", "Aménorrhée"],
    "Diagnostic",
    "Ménopause : diagnostic clinique rétrospectif (aménorrhée ≥ 12 mois après 45-50 ans) avec syndrome climatérique ; aucun dosage hormonal nécessaire. Dosages (FSH, œstradiol) si doute ou hystérectomie.",
    CNGOF, saisie=unique("+Ménopause clinique", "Grossesse", "Hyperprolactinémie", "Insuffisance ovarienne prématurée")))
C(Carte("meno-w-clim", "124-05", "signes", "Syndrome climatérique", "single", 6,
    "Syndrome climatérique : symptôme le plus fréquent ?",
    ["Bouffées vasomotrices"],
    ["Chaleur", "Sueurs nocturnes", "Visage"],
    "Symptôme vasomoteur",
    "Syndrome climatérique : bouffées vasomotrices, sueurs nocturnes, troubles du sommeil, irritabilité, sécheresse vaginale, dyspareunie, arthralgies, troubles urinaires.",
    CNGOF, saisie=unique("+Bouffées vasomotrices", "Céphalées", "Hirsutisme", "Galactorrhée provoquée bilatérale")))
C(Carte("meno-w-hypo", "124-07", "signes", "Hypo- et hyperœstrogénie", "single", 6,
    "Signe d’hyperœstrogénie relative en périménopause ?",
    ["Mastodynies"],
    ["Seins", "Tension", "Ménorragies"],
    "Signe mammaire",
    "Périménopause : hyperœstrogénie relative (mastodynies, ménorragies, prise de poids, irritabilité) puis hypoœstrogénie (bouffées de chaleur, sécheresse vaginale, atrophie).",
    CNGOF, saisie=unique("+Mastodynies", "Sécheresse vaginale", "Bouffées de chaleur", "Atrophie vulvaire")))
C(Carte("meno-w-metro", "124-14", "imagerie", "Métrorragies post-ménopausiques", "single", 6,
    "Métrorragies post-ménopausiques sans THM : seuil échographique d’épaisseur endométriale anormal ?",
    ["> 4 mm"],
    ["Endovaginale", "Endomètre", "Biopsie"],
    "Seuil",
    "Métrorragies post-ménopausiques : échographie endovaginale ; endomètre > 4 mm (sans THM) impose une biopsie ou une hystéroscopie pour éliminer un cancer de l’endomètre.",
    CNGOF, saisie=unique("+> 4 mm", "> 15 mm", "> 20 mm", "> 30 mm")))
C(Carte("meno-w-andro-dg", "124-17", "biologie", "Diagnostic de l’andropause", "single", 6,
    "Déficit androgénique lié à l’âge : dosage de confirmation ?",
    ["Testostérone totale matinale"],
    ["Deux dosages", "Matin", "À jeun"],
    "Biologie",
    "Déficit androgénique lié à l’âge : symptômes (baisse de libido, dysfonction érectile, asthénie) + testostérone totale basse à 2 reprises, prélevée le matin à jeun ; LH, prolactine pour l’orientation.",
    CEEDMM, saisie=unique("+Testostérone totale matinale", "PSA", "Cortisol", "TSH et T4 libre couplées le matin")))
C(Carte("meno-w-peri", "124-01", "maladies", "Définition de la périménopause", "single", 6,
    "Périménopause : définition ?",
    ["Transition hormonale avant la ménopause"],
    ["Deux à quatre ans", "Irrégularité", "Fluctuations"],
    "Phase intermédiaire",
    "Périménopause : période de transition (2 à 4 ans) avec irrégularités menstruelles et fluctuations hormonales, jusqu’à 12 mois après les dernières règles. Ménopause : arrêt définitif des règles ≥ 12 mois.",
    CNGOF, saisie=unique("+Transition hormonale avant la ménopause", "Arrêt des règles avant 40 ans", "Première année après la ménopause", "Âge moyen de survenue des premières règles")))
C(Carte("meno-w-andro-def", "124-15", "maladies", "Définition de l’andropause", "single", 6,
    "Déficit androgénique lié à l’âge : définition ?",
    ["Symptômes et testostérone basse"],
    ["Association", "Homme âgé", "Clinique et biologique"],
    "Critères",
    "Déficit androgénique lié à l’âge : association de symptômes évocateurs et d’une testostéronémie basse ; à distinguer de la baisse physiologique progressive de la testostérone avec l’âge.",
    CEEDMM, saisie=unique("+Symptômes et testostérone basse", "Arrêt brutal de la spermatogenèse", "Testostérone basse isolée", "Âge supérieur à 50 ans")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("meno-q-and1", "124-17", "biologie", "Andropause : LH", "single", 6,
    "Testostérone basse : dosage distinguant origine testiculaire et centrale ?",
    ["LH"],
    ["Hypophyse", "Gonadotrophine", "Rétrocontrôle"],
    "Orientation",
    "Déficit androgénique lié à l’âge : baisse de libido, dysfonction érectile, fatigue, perte de force musculaire ; confirmation par testostérone totale matinale à deux reprises (biodisponible si valeur limite) ; LH pour distinguer une origine testiculaire (LH élevée) ou centrale (LH basse ou normale).",
    CEEDMM, saisie=unique("+LH", "TSH", "Prolactine", "Cortisol")))
C(Carte("meno-q-and2", "124-17", "signes", "Andropause : signes", "multi", 4,
    "Signes évocateurs de déficit androgénique lié à l’âge ?",
    ["Baisse de libido", "Dysfonction érectile", "Perte de force musculaire"],
    ["Hypogonadisme", "Homme âgé", "Sexualité"],
    "Clinique",
    "Le déficit androgénique se manifeste par une baisse de libido, une dysfonction érectile, une fatigue, une perte de force et de masse musculaire, une ostéoporose.",
    CEEDMM, saisie=multiple("+Baisse de libido", "+Dysfonction érectile", "+Perte de force musculaire", "Bouffées de chaleur avec aménorrhée", "Gynécomastie douloureuse aiguë")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("meno-h-met1", "124-14", "etiologies", "Métrorragie post-ménopausique", "single", 5,
    "Métrorragie après la ménopause : cause la plus fréquente ?",
    ["Atrophie endométriale"],
    ["Endomètre fin", "Exploration"],
    "Étiologie",
    "Toute métrorragie après la ménopause doit être explorée (échographie endovaginale, biopsie ou hystéroscopie si endomètre > 4 mm) pour éliminer un cancer de l’endomètre, même si l’atrophie en est la cause la plus fréquente.",
    CNGOF, saisie=unique("+Atrophie endométriale", "Cancer de l’endomètre", "Polype cervical", "Fibrome sous-muqueux")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("meno-g-hypo1", "124-07", "signes", "Hypoœstrogénie : signe", "single", 5,
    "Femme ménopausée : signe clinique d’hypoœstrogénie ?",
    ["Sécheresse vaginale"],
    ["Carence", "Atrophie"],
    "Signe",
    "Hypoœstrogénie : bouffées vasomotrices, sueurs nocturnes, sécheresse vaginale, dyspareunie, troubles de l’humeur ; hyperœstrogénie relative (périménopause) : mastodynies, ménorragies, syndrome prémenstruel, prise de poids.",
    CNGOF, saisie=unique("+Sécheresse vaginale", "Mastodynies", "Ménorragies", "Gonflement abdominal")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("meno-f-dg1", "124-04", "biologie", "Ménopause : dosages", "single", 5,
    "Femme de {45-49} ans, cycles irréguliers : intérêt d’un dosage de FSH ?",
    ["Peu fiable, fluctuations"],
    ["Périménopause", "Variabilité"],
    "Biologie",
    "Ménopause : diagnostic clinique devant une aménorrhée ≥ 12 mois après 45-50 ans associée à des signes climatériques ; dosages inutiles, peu fiables en périménopause en raison des fluctuations hormonales ; utiles si hystérectomie ou doute (FSH élevée, œstradiol bas).",
    CNGOF, saisie=unique("+Peu fiable, fluctuations", "Confirme le diagnostic", "Indispensable avant THM", "Prédit la date exacte")))
C(Carte("meno-f-cli1", "124-05", "complications", "Syndrome génito-urinaire", "single", 6,
    "Cystites récidivantes et sécheresse intime après 50 ans : syndrome ?",
    ["Syndrome génito-urinaire de la ménopause"],
    ["Atrophie", "Œstrogènes"],
    "Syndrome",
    "Syndrome climatérique : bouffées vasomotrices, sueurs nocturnes, troubles du sommeil et de l’humeur, arthralgies ; syndrome génito-urinaire de la ménopause : sécheresse vaginale, dyspareunie, urgenturies, infections urinaires récidivantes (œstrogènes locaux).",
    CNGOF, saisie=unique("+Syndrome génito-urinaire de la ménopause", "Syndrome de la vessie douloureuse", "Prolapsus", "Lichen scléreux")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("meno-n-def1", "124-01", "maladies", "Diagnostic de ménopause", "single", 4,
    "Ménopause : après combien de mois d’aménorrhée ?",
    ["12 mois"],
    ["Rétrospectif", "Arrêt folliculaire"],
    "Délai",
    "La ménopause est l’arrêt définitif des règles par épuisement folliculaire ; le diagnostic est rétrospectif, après 12 mois d’aménorrhée après 50 ans environ.",
    CNGOF, saisie=unique("+12 mois", "3 mois consécutifs", "6 mois d’aménorrhée", "24 mois sans règles")))
C(Carte("meno-n-def2", "124-01", "maladies", "Périménopause", "truefalse", 4,
    "Périménopause : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Transition", "Cycles"],
    "Hormones",
    "La périménopause associe des cycles irréguliers et une alternance d’hyperœstrogénie relative et d’hypoœstrogénie ; elle s’étend jusqu’à 12 mois après les dernières règles.",
    CNGOF, saisie=vrai_faux("V Elle alterne hyper- et hypoœstrogénie | Elle comporte une hypoœstrogénie stable", "V Elle s’étend jusqu’à 12 mois après les dernières règles | Elle cesse dès les dernières règles", "F Le diagnostic de ménopause se pose dès la première aménorrhée | Le diagnostic de ménopause est rétrospectif")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("meno-m-and1", "124-15", "maladies", "Déficit androgénique lié à l’âge", "truefalse", 5,
    "Baisse de testostérone de l’homme âgé : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Testostérone", "Vieillissement"],
    "Notions",
    "Le déficit androgénique lié à l’âge est un syndrome clinique et biologique de l’homme vieillissant associant des symptômes évocateurs (baisse de libido, dysfonction érectile, fatigue) et une testostérone basse confirmée ; la fonction testiculaire décline progressivement, mais seule une minorité d’hommes présente un déficit symptomatique, à distinguer de la baisse physiologique progressive de la testostérone avec l’âge.",
    CEEDMM, saisie=vrai_faux("V Seule une minorité d’hommes a un déficit symptomatique | La majorité des hommes âgés ont un déficit symptomatique", "V Le diagnostic associe symptômes et testostérone basse | Le diagnostic repose sur l’âge", "V La baisse de testostérone est progressive | La baisse de testostérone est brutale vers 50 ans")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("meno-r-thm1", "124-12", "medicaments", "THM : bénéfices et risques", "match", 5,
    "Associer situation et effet du THM",
    ["Associer"],
    ["Fenêtre", "Ménopause"],
    "Balance",
    "Bénéfices : disparition des symptômes vasomoteurs, prévention de la perte osseuse. Risques : cancer du sein (surtout avec certains progestatifs de synthèse), thrombose (voie orale), maladie coronaire si le traitement débute tardivement (plus de 10 ans après la ménopause). Insuffisance ovarienne prématurée : THM recommandé jusqu’à l’âge habituel de la ménopause, il compense une carence sans augmenter les risques au-delà de ceux des femmes du même âge.",
    HASOP, saisie=appariement(("Bouffées de chaleur", "Disparition"), ("Début 12 ans après la ménopause", "Risque coronaire"), ("Insuffisance ovarienne prématurée", "Recommandé"), ("Voie orale", "Thrombose"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("meno-t-thm1", "124-10", "biologie", "Bilan avant THM", "truefalse", 4,
    "Avant un traitement hormonal de la ménopause : vrai ou faux ?",
    ["Évaluer"],
    ["Antécédents", "Mammographie"],
    "Bilan",
    "Avant THM : examen clinique complet avec pression artérielle et examen des seins, antécédents personnels et familiaux de cancer du sein, maladie cardiovasculaire, thrombose ; mammographie à jour, frottis, bilan lipidique et glycémie, ostéodensitométrie selon les facteurs de risque. Ni dosage hormonal ni échographie pelvienne systématiques.",
    CNGOF, saisie=vrai_faux("V Pas de dosage hormonal systématique | Dosage FSH indispensable", "V Mammographie à jour | Mammographie inutile", "V Pression artérielle mesurée | Examen clinique facultatif")))
C(Carte("meno-t-hyg1", "124-13", "prises-en-charge", "Hygiène de vie à la ménopause", "multiple", 3,
    "Ménopause : conseils hygiéno-diététiques ?",
    ["Activité physique", "Limitation de l’alcool", "Contrôle du poids", "Apports calciques suffisants"],
    ["Dépistage", "Prévention"],
    "Éducation",
    "Mesures : activité physique, alimentation équilibrée avec apports calciques et vitamine D suffisants, contrôle du poids, arrêt du tabac, limitation de l’alcool ; dépistage des facteurs de risque cardiovasculaire ; participation au dépistage organisé du cancer du sein (mammographie tous les 2 ans de 50 à 74 ans).",
    CNGOF, saisie=multiple("+Activité physique", "+Limitation de l’alcool", "+Contrôle du poids", "+Apports calciques suffisants", "Régime sans calcium", "Repos prolongé")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("meno-o-ci1", "124-11", "prises-en-charge", "Contre-indications du THM", "multiple", 4,
    "THM : contre-indications ?",
    ["Cancer du sein", "Antécédent d’infarctus", "Maladie thromboembolique veineuse", "HTA non contrôlée"],
    ["Ménopause", "Œstrogènes"],
    "Contre-indications",
    "Contre-indications : cancer du sein ou de l’endomètre, antécédent d’accident thromboembolique (pour la voie orale ; la voie transdermique se discute avec prudence et impose un avis spécialisé), infarctus, AVC, HTA non contrôlée, hépatopathie sévère, saignement génital inexpliqué.",
    CNGOF, saisie=multiple("+Cancer du sein", "+Antécédent d’infarctus", "+Maladie thromboembolique veineuse", "+HTA non contrôlée", "Bouffées de chaleur invalidantes", "Ostéopénie")))
C(Carte("meno-o-bdc1", "124-06", "signes", "Bouffées de chaleur atypiques", "multiple", 4,
    "Bouffées de chaleur : éléments atypiques imposant un bilan ?",
    ["Femme non ménopausée", "Homme", "Diarrhée associée", "Tachycardie permanente"],
    ["Hyperthyroïdie", "Carcinoïde"],
    "Atypiques",
    "Typique : sensation brutale de chaleur partant du thorax vers le visage, quelques minutes, plus fréquente la nuit, suivie de sueurs. Atypique (homme, femme non ménopausée, diarrhée, flush prolongé) : rechercher une hyperthyroïdie, un syndrome carcinoïde, un phéochromocytome, une cause médicamenteuse.",
    CEEDMM, saisie=multiple("+Femme non ménopausée", "+Homme", "+Diarrhée associée", "+Tachycardie permanente", "Survenue nocturne", "Durée de quelques minutes")))
C(Carte("meno-o-bdc2", "124-06", "signes", "Bouffée de chaleur typique", "truefalse", 3,
    "Bouffée de chaleur de la ménopause : vrai ou faux ?",
    ["Évaluer"],
    ["Vasomoteur", "Sueurs"],
    "Typique",
    "Bouffée typique : sensation brutale de chaleur partant du thorax et montant vers le visage, durant quelques minutes, plus fréquente la nuit, suivie de sueurs et parfois de frissons.",
    CNGOF, saisie=vrai_faux("V Part du thorax vers le visage | Part des pieds vers le thorax", "V Dure quelques minutes | Dure plusieurs heures", "V Plus fréquente la nuit | Plus fréquente au réveil seulement")))
C(Carte("meno-o-dala1", "124-18", "maladies", "Déficit androgénique lié à l’âge : différentiels", "multiple", 4,
    "Avant de retenir un DALA, éliminer ?",
    ["Syndrome d’apnées du sommeil", "Tumeur hypophysaire", "Syndrome de Klinefelter", "Traitement par analogue de la GnRH"],
    ["Testostérone", "Andropause"],
    "Différentiels",
    "Avant de retenir un déficit androgénique lié à l’âge : éliminer un hypogonadisme organique (tumeur hypophysaire, hyperprolactinémie, hémochromatose, syndrome de Klinefelter), une cause iatrogène (analogues de la GnRH, opioïdes, corticoïdes), un syndrome d’apnées du sommeil, une dépression, une obésité ; interpréter la testostérone selon la SHBG (baisse de la SHBG dans l’obésité).",
    CEEDMM, saisie=multiple("+Syndrome d’apnées du sommeil", "+Tumeur hypophysaire", "+Syndrome de Klinefelter", "+Traitement par analogue de la GnRH", "Hypertrophie bénigne de prostate", "Hypothyroïdie")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("meno-i-thm1", "124-09", "medicaments", "THM : principes", "multiple", 4,
    "Traitement hormonal de la ménopause : principes ?",
    ["17-bêta-estradiol", "Voie transdermique préférée", "Progestérone naturelle micronisée", "Dose minimale efficace"],
    ["Endomètre", "Climatère"],
    "THM",
    "THM : indiqué en cas de troubles climatériques altérant la qualité de vie ; 17-bêta-estradiol, de préférence transdermique (moins de risque thromboembolique), associé à un progestatif (progestérone naturelle micronisée ou dydrogestérone) pour protéger l’endomètre si utérus en place ; dose minimale efficace, réévaluation annuelle.",
    CNGOF, saisie=multiple("+17-bêta-estradiol", "+Voie transdermique préférée", "+Progestérone naturelle micronisée", "+Dose minimale efficace", "Éthinylestradiol oral", "Estrogène sans progestatif si utérus en place")))
C(Carte("meno-i-thm2", "124-09", "medicaments", "THM : indications", "multiple", 4,
    "THM : indications ?",
    ["Bouffées de chaleur altérant la qualité de vie", "Prévention de l’ostéoporose en début de ménopause", "Insuffisance ovarienne prématurée", "Syndrome génito-urinaire gênant"],
    ["Climatère", "Fracture"],
    "Indications",
    "THM indiqué pour les troubles climatériques altérant la qualité de vie ; il peut prévenir l’ostéoporose chez une femme à risque fracturaire en début de ménopause ; indispensable dans l’insuffisance ovarienne prématurée jusqu’à l’âge de la ménopause. Contre-indiqué en cas de cancer du sein.",
    HASOP, saisie=multiple("+Bouffées de chaleur altérant la qualité de vie", "+Prévention de l’ostéoporose en début de ménopause", "+Insuffisance ovarienne prématurée", "+Syndrome génito-urinaire gênant", "Antécédent de cancer du sein", "Prévention cardiovasculaire après 70 ans")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("meno-l-epi1", "124-02", "seuils", "Âge de la ménopause", "truefalse", 3,
    "Ménopause naturelle : vrai ou faux ?",
    ["Évaluer"],
    ["Ovaire", "Âge"],
    "Épidémiologie",
    "La ménopause naturelle survient entre 45 et 55 ans chez la plupart des femmes (âge moyen ≈ 51 ans). Avant 40 ans, on parle d’insuffisance ovarienne prématurée ; entre 40 et 45 ans, de ménopause précoce. Le tabac avance la ménopause d’un à deux ans ; l’âge de la ménopause de la mère est un facteur prédictif.",
    CNGOF, saisie=vrai_faux("V Tabac : ménopause plus précoce | Tabac : ménopause plus tardive", "V Âge maternel prédictif | Âge maternel sans valeur", "V Entre 45 et 55 ans le plus souvent | Entre 35 et 40 ans le plus souvent")))
C(Carte("meno-l-epi2", "124-02", "seuils", "Insuffisance ovarienne prématurée", "match", 3,
    "Âge de survenue et terme : appariez.",
    ["Appariement"],
    ["Ovaire", "Âge"],
    "Définitions",
    "Avant 40 ans : insuffisance ovarienne prématurée. Entre 40 et 45 ans : ménopause précoce. Entre 45 et 55 ans : ménopause physiologique (moyenne ≈ 51 ans).",
    ESHRE, saisie=appariement(("Avant 40 ans", "Insuffisance ovarienne prématurée"), ("40 à 45 ans", "Ménopause précoce"), ("45 à 55 ans", "Ménopause physiologique"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("meno-a-iop1", "124-03", "maladies", "Insuffisance ovarienne prématurée", "truefalse", 3,
    "Ménopause précoce : causes et traitement, vrai ou faux ?",
    ["Évaluer"],
    ["FSH", "ESHRE"],
    "Diagnostic",
    "L’IOP associe, avant 40 ans, une oligoménorrhée ou aménorrhée d’au moins 4 mois et une FSH élevée (> 25 UI/L). ESHRE 2016 exigeait deux dosages à au moins 4 semaines d’intervalle ; l’actualisation ESHRE 2024 admet un seul dosage élevé dans un contexte évocateur. L’AMH basse aide en cas de doute. Bilan : caryotype, prémutation FMR1, anticorps anti-21-hydroxylase.",
    ESHRE, saisie=vrai_faux("V Avant 40 ans | Avant 50 ans", "V Un dosage de FSH admis par ESHRE 2024 | Trois dosages de FSH exigés par ESHRE 2024", "V Trouble du cycle d’au moins 4 mois | Trouble du cycle d’au moins 2 ans")))
C(Carte("meno-a-tst1", "124-16", "mecanismes", "Fonction testiculaire et âge", "truefalse", 3,
    "Vieillissement testiculaire : vrai ou faux ?",
    ["Évaluer"],
    ["Testostérone", "SHBG"],
    "Physiologie",
    "La testostérone totale baisse d’environ 1 % par an après 40 ans ; la SHBG augmente, la testostérone biodisponible diminue donc davantage. L’atteinte est mixte, testiculaire et hypothalamo-hypophysaire. La spermatogenèse est relativement préservée : la paternité reste possible.",
    CEEDMM, saisie=vrai_faux("V Baisse d’environ 1 % par an | Baisse d’environ 20 % par an", "V Paternité possible | Paternité exclue après 60 ans", "V SHBG augmentée | SHBG effondrée")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("meno-p-met1", "124-14", "imagerie", "Métrorragies post-ménopausiques", "order", 3,
    "Métrorragies après la ménopause : ordonnez la démarche.",
    ["Examen clinique", "Échographie pelvienne", "Hystéroscopie avec biopsies"],
    ["Utérus", "Saignement"],
    "Démarche",
    "Toute métrorragie post-ménopausique doit être explorée : examen clinique (spéculum, frottis si besoin), échographie pelvienne (épaisseur endométriale), puis hystéroscopie diagnostique avec biopsies (ou pipelle de Cornier) pour éliminer un cancer de l’endomètre.",
    CNGOF, saisie=ordre("Examen clinique", "Échographie pelvienne", "Hystéroscopie avec biopsies")))
C(Carte("meno-p-met2", "124-14", "maladies", "Cancer à éliminer", "unique", 3,
    "Métrorragies après la ménopause : cancer à éliminer en priorité ?",
    ["Cancer de l’endomètre"],
    ["Utérus", "Saignement"],
    "Diagnostic",
    "Toute métrorragie chez une femme ménopausée doit faire éliminer un cancer de l’endomètre (échographie, biopsie à la pipelle de Cornier, hystéroscopie).",
    CNGOF, saisie=unique("+Cancer de l’endomètre", "Cancer de l’ovaire", "Cancer du sein", "Cancer de la vessie")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("meno-q2-dia1", "124-04", "signes", "Diagnostic de ménopause", "truefalse", 2,
    "Diagnostic de ménopause : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ovaire", "Aménorrhée"],
    "Diagnostic",
    "Diagnostic clinique : aménorrhée de 12 mois chez une femme de plus de 45 ans, associée ou non à des signes climatériques ; aucun dosage hormonal nécessaire. Si contraception masquant les règles (DIU hormonal, pilule) : test aux progestatifs (absence d’hémorragie de privation) ou dosages.",
    CNGOF, saisie=vrai_faux("V Aménorrhée de 12 mois | Aménorrhée de 3 mois", "V Pas de dosage hormonal | Dosage de FSH indispensable", "V Test aux progestatifs négatif | Test aux progestatifs positif")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("meno-s2-oes1", "124-07", "signes", "Hypo- et hyperœstrogénie", "match", 3,
    "Associer chaque signe à l’hypo- ou à l’hyperœstrogénie relative.",
    ["Appariement"],
    ["Hormones", "Périménopause"],
    "Signes",
    "Hypoœstrogénie : bouffées vasomotrices, sueurs nocturnes, atrophie vulvovaginale (sécheresse, dyspareunie), troubles urinaires. Hyperœstrogénie relative (périménopause, par insuffisance lutéale avec œstrogènes encore produits) : mastodynies, syndrome prémenstruel majoré, ménorragies, prise de poids, cycles courts.",
    CNGOF, saisie=appariement(("Bouffées de chaleur", "Hypoœstrogénie"), ("Sécheresse vaginale", "Atrophie par carence"), ("Mastodynies", "Hyperœstrogénie relative"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("meno-u2-cli1", "124-05", "signes", "Syndrome climatérique", "multiple", 2,
    "Symptômes du syndrome climatérique ?",
    ["Bouffées vasomotrices", "Sueurs nocturnes", "Sécheresse vaginale", "Baisse de la libido"],
    ["Ménopause", "Œstrogènes"],
    "Carence",
    "Le syndrome climatérique associe bouffées vasomotrices et sueurs nocturnes (les plus fréquents), troubles du sommeil, asthénie, troubles de l’humeur, sécheresse vaginale (traitée par œstrogènes locaux), baisse de la libido, arthralgies. Son intensité est très variable.",
    CNGOF, saisie=multiple("+Bouffées vasomotrices", "+Sueurs nocturnes", "+Sécheresse vaginale", "+Baisse de la libido", "Galactorrhée", "Hypertrichose")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("meno-y2-dala1", "124-18", "biologie", "Déficit androgénique lié à l’âge", "truefalse", 3,
    "Testostérone de l’homme âgé, comment doser : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Testostérone", "Homme"],
    "Interprétation",
    "Avant de retenir un DALA : testostérone totale matinale à jeun contrôlée, interprétée selon la SHBG (testostérone libre calculée : baisse de la SHBG dans l’obésité) ; éliminer une cause secondaire : hypogonadisme hypogonadotrope (prolactine, IRM), maladie chronique, insuffisance rénale, médicaments (opioïdes, corticoïdes), dépression.",
    CEEDMM, saisie=vrai_faux("V Dosage matinal à jeun | Dosage le soir", "V Interprétation selon la SHBG | SHBG sans intérêt", "V Obésité : SHBG basse | Obésité : SHBG haute")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("meno-b3-dalla1", "124-17", "biologie", "Déficit androgénique : prélèvement", "unique", 2,
    "Testostérone pour un déficit androgénique : conditions du prélèvement ?",
    ["Le matin, à jeun"],
    ["Homme", "Libido"],
    "Conditions",
    "Déficit androgénique lié à l’âge : symptômes sexuels (baisse de libido, dysfonction érectile, plus spécifiques que l’asthénie) et testostérone totale basse prélevée le matin à jeun, contrôlée ; testostérone biodisponible si valeur limite ; LH pour distinguer une origine testiculaire ou centrale ; IRM hypophysaire selon le contexte.",
    CEEDMM, saisie=unique("+Le matin, à jeun", "Le soir au coucher", "Après un repas", "À n’importe quelle heure")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("meno-c3-atr1", "124-14", "etiologies", "Métrorragies post-ménopausiques : causes", "multiple", 2,
    "Métrorragies après la ménopause : causes ?",
    ["Atrophie endométriale", "Polype endométrial", "Hyperplasie de l’endomètre"],
    ["Ménopause", "Saignement"],
    "Causes",
    "Toute métrorragie post-ménopausique doit être explorée : examen clinique, frottis si besoin, échographie pelvienne (endomètre > 4 mm : biopsie à la pipelle de Cornier ou hystéroscopie) ; causes : atrophie endométriale (la plus fréquente, mais c’est un diagnostic d’élimination), cancer de l’endomètre (environ 10 % des cas), polype, hyperplasie, THM, cancer du col.",
    CNGOF, saisie=multiple("+Atrophie endométriale", "+Polype endométrial", "+Hyperplasie de l’endomètre", "Ovulation tardive", "Hyperthyroïdie")))
C(Carte("meno-c3-fsh1", "124-04", "biologie", "Ménopause : dosages utiles", "multiple", 3,
    "Ménopause : situations où un dosage hormonal est utile ?",
    ["Hystérectomie", "DIU hormonal masquant les règles", "Aménorrhée avant 40 ans"],
    ["Ménopause", "Hormones"],
    "Dosages",
    "Diagnostic de ménopause : clinique chez une femme de plus de 50 ans avec aménorrhée de 12 mois, associée ou non à des signes climatériques suffit au diagnostic ; dosages (FSH, œstradiol) utiles si hystérectomie, DIU hormonal masquant les règles, contraception œstroprogestative, ou test aux progestatifs (absence d’hémorragie de privation) ; FSH peu fiable en périménopause.",
    CEEDMM, saisie=multiple("+Hystérectomie", "+DIU hormonal masquant les règles", "+Aménorrhée avant 40 ans", "Aménorrhée de 12 mois à 55 ans", "Bouffées de chaleur typiques à 52 ans")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("meno-d3-and1", "124-15", "maladies", "Déficit androgénique lié à l’âge", "truefalse", 3,
    "Hypogonadisme de l’homme âgé : diagnostic, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Testostérone", "Homme âgé"],
    "Définition",
    "Déficit androgénique lié à l’âge (« andropause », terme impropre) : syndrome clinique et biologique de l’homme vieillissant associant des symptômes évocateurs (baisse de libido, dysfonction érectile, fatigue) et une testostérone basse confirmée ; contrairement à la ménopause, la fonction testiculaire décline progressivement et inconstamment.",
    CEEDMM, saisie=vrai_faux("V Symptômes et testostérone basse | Symptômes seuls suffisent", "V Déclin progressif | Arrêt brutal comme la ménopause", "F Touche la majorité des hommes âgés | Touche une minorité d’hommes âgés")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("meno-e3-dala1", "124-18", "maladies", "DALA : différentiels", "multiple", 2,
    "Déficit androgénique de l’homme âgé : causes à éliminer ?",
    ["Hyperprolactinémie", "Syndrome d’apnées du sommeil", "Traitement opioïde"],
    ["Testostérone", "Homme âgé"],
    "Causes",
    "Avant de retenir un déficit androgénique lié à l’âge : éliminer un hypogonadisme organique (hyperprolactinémie, tumeur hypophysaire, hémochromatose, Klinefelter), des causes fonctionnelles (obésité, syndrome d’apnées du sommeil, diabète, maladie chronique), une dépression, une iatrogénie (opioïdes, corticoïdes) ; dosage matinal de testostérone à contrôler.",
    CNGOF, saisie=multiple("+Hyperprolactinémie", "+Syndrome d’apnées du sommeil", "+Traitement opioïde", "Hypercalcémie", "Myopie")))
C(Carte("meno-e3-eff1", "124-08", "complications", "Ménopause : délais des effets", "match", 2,
    "Délai après la ménopause et effet : appariez.",
    ["Appariement"],
    ["Ménopause", "Œstrogènes"],
    "Effets",
    "Effets de la carence œstrogénique : court terme : syndrome climatérique (bouffées de chaleur, sueurs nocturnes, troubles du sommeil et de l’humeur) ; moyen terme : syndrome génito-urinaire (sécheresse vaginale, dyspareunie, infections urinaires) ; long terme : ostéoporose (fractures), augmentation du risque cardiovasculaire.",
    CNGOF, saisie=appariement(("Court terme", "Bouffées de chaleur"), ("Moyen terme", "Sécheresse vaginale"), ("Long terme", "Ostéoporose"))))

# --- couverture 2026-12 (vague 40) ---
C(Carte("meno-h3-and1", "124-17", "biologie", "Andropause : bilan", "multiple", 3,
    "Suspicion d’andropause : bilan hormonal ?",
    ["Testostérone totale le matin à jeun", "Dosage à 2 reprises", "LH pour situer l’origine"],
    ["Homme", "Âge"],
    "Bilan",
    "Andropause (déficit androgénique lié à l’âge) : symptômes sexuels (plus spécifiques que l’asthénie) et testostérone totale basse prélevée le matin à jeun, à 2 reprises ; testostérone biodisponible si valeur limite ; LH pour distinguer une origine testiculaire d’une origine centrale ; IRM hypophysaire selon le contexte.",
    CEEDMM, saisie=multiple("+Testostérone totale le matin à jeun", "+Dosage à 2 reprises", "+LH pour situer l’origine", "Testostérone dosée le soir", "Dosage de la prolactine seule")))
C(Carte("meno-h3-and2", "124-17", "signes", "Andropause : symptômes", "truefalse", 3,
    "Déficit androgénique lié à l’âge : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Homme", "Âge"],
    "Symptômes",
    "Déficit androgénique lié à l’âge : les symptômes sexuels (baisse de libido, des érections matinales) sont plus spécifiques que l’asthénie ; testostérone biodisponible si valeur limite.",
    CEEDMM, saisie=vrai_faux("V Symptômes sexuels plus spécifiques que l’asthénie | Asthénie plus spécifique que les symptômes sexuels", "V Testostérone biodisponible si valeur limite | Testostérone biodisponible en première intention", "F Diagnostic sur un dosage isolé | Diagnostic sur deux dosages concordants")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("meno-i3-est1", "124-07", "signes", "Hypo ou hyperœstrogénie", "match", 3,
    "Associer chaque signe à l’état œstrogénique correspondant",
    ["Appariement"],
    ["Femme", "Hormones"],
    "Œstrogènes",
    "Hypoœstrogénie (ménopause) : bouffées de chaleur, sueurs nocturnes, atrophie vulvovaginale, troubles urinaires ; hyperœstrogénie relative (périménopause, insuffisance lutéale avec œstrogènes encore produits) : mastodynies, syndrome prémenstruel majoré, gonflement abdominal, prise de poids, ménorragies, cycles courts.",
    CNGOF, saisie=appariement(("Atrophie vulvovaginale", "Hypoœstrogénie de la ménopause"), ("Mastodynies", "Hyperœstrogénie relative de périménopause"), ("Cycles courts", "Insuffisance lutéale"))))
C(Carte("meno-i3-metr1", "124-14", "prises-en-charge", "Métrorragie post-ménopausique", "order", 2,
    "Métrorragie post-ménopausique : ordonner l’exploration",
    ["Ordre"],
    ["Utérus", "Ménopause"],
    "Exploration",
    "Toute métrorragie post-ménopausique doit être explorée (cancer de l’endomètre dans environ 10 % des cas) : examen au spéculum (frottis si besoin), échographie endovaginale (épaisseur endométriale), biopsie à la pipelle de Cornier, puis hystéroscopie diagnostique avec biopsies ; l’atrophie est fréquente mais c’est un diagnostic d’élimination.",
    CNGOF, saisie=ordre("Examen au spéculum", "Échographie endovaginale", "Biopsie à la pipelle de Cornier", "Hystéroscopie avec biopsies")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("meno-k3-dala1", "124-19", "complications", "Déficit androgénique lié à l’âge", "truefalse", 3,
    "Déficit androgénique de l’homme âgé : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Testostérone", "Âge"],
    "Substitution",
    "Un déficit androgénique non traité expose à troubles sexuels, baisse de masse et de force musculaires, augmentation de la masse grasse abdominale, ostéoporose, asthénie ; la substitution n’est proposée qu’en cas de déficit symptomatique confirmé (testostérone basse à deux reprises), après élimination des contre-indications : cancer de la prostate ou du sein, polyglobulie, apnées sévères non traitées, insuffisance cardiaque sévère.",
    CEEDMM, saisie=vrai_faux("V Masse grasse abdominale augmentée | Masse grasse abdominale diminuée", "V Substitution si déficit symptomatique confirmé | Substitution de principe après 60 ans", "F Apnées sévères non traitées sans importance | Apnées sévères non traitées : contre-indication")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-124-01", "124-05", "sante-publique", "Ménopause", "unique", 5,
    "Bouffées de chaleur : durée moyenne dans la vie d’une femme ?",
    ["Environ 7 ans"],
    ["Variable", "Souvent sous-estimée"],
    "Repère",
    "L’étude SWAN retrouve une durée médiane d’environ 7 ans.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Environ 7 ans", "6 mois", "1 an", "25 ans")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-124-02", "124-04", "biologie", "Ménopause", "unique", 7,
    "Femme de 51 ans hystérectomisée : quel dosage aide au diagnostic de ménopause ?",
    ["FSH"],
    ["Bouffées de chaleur d’abord", "Répéter"],
    "Biologie",
    "L’aménorrhée ne peut plus servir de repère.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+FSH", "Prolactine", "Testostérone", "TSH")))
C(Carte("v70-124-03", "124-05", "maladies", "Ménopause", "unique", 7,
    "Bouffées de chaleur avec cycles réguliers : quelle cause endocrine éliminer ?",
    ["Hyperthyroïdie"],
    ["Tachycardie, amaigrissement", "TSH"],
    "Diagnostic",
    "Phéochromocytome et tumeur carcinoïde sont plus rares.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Hyperthyroïdie", "Hypothyroïdie", "Diabète insipide", "Hypogonadisme masculin")))
C(Carte("v70-124-04", "124-07", "mecanismes", "Périménopause", "unique", 7,
    "Seins tendus et cycles courts : quelle hormone manque ?",
    ["Progestérone"],
    ["Corps jaune déficient", "Hyperœstrogénie relative"],
    "Biologie",
    "Les bouffées de chaleur traduisent au contraire une carence en œstrogènes.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Progestérone", "Œstradiol", "Testostérone", "Prolactine")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-124-05", "124-04", "biologie", "Ménopause", "unique", 7,
    "Ménopause sous DIU hormonal : quel élément du diagnostic manque ?",
    ["Aménorrhée interprétable"],
    ["Règles déjà absentes", "Symptômes et FSH"],
    "Biologie",
    "Doser à deux reprises si utile.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Aménorrhée interprétable", "Âge", "Bouffées de chaleur", "Test de grossesse")))
C(Carte("v70-124-06", "124-05", "signes", "Ménopause", "unique", 7,
    "Bouffée de chaleur : quelle durée habituelle d’un accès ?",
    ["Quelques minutes"],
    ["Visage et thorax", "Sueurs puis frissons"],
    "Sémiologie",
    "Surtout la nuit.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Quelques minutes", "Quelques secondes", "Une heure", "Une journée")))
C(Carte("v70-124-07", "124-07", "signes", "Ménopause", "unique", 7,
    "Hyperœstrogénie sous traitement hormonal : quel signe fait baisser la dose ?",
    ["Seins tendus"],
    ["Gonflement, jambes lourdes", "Métrorragies possibles"],
    "Sémiologie",
    "Bouffées persistantes : dose trop faible.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Seins tendus", "Peau sèche", "Prurit vulvaire", "Insomnie")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-124-08", "124-01", "biologie", "Ménopause", "unique", 7,
    "Ménopause après 50 ans : quel dosage est nécessaire ?",
    ["Aucun"],
    ["Clinique : douze mois sans règles", "Sauf hystérectomie"],
    "Biologie",
    "FSH utile avant 45 ans.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Aucun", "FSH", "Estradiol", "AMH")))
C(Carte("v70-124-09", "124-01", "sante-publique", "Ménopause", "unique", 7,
    "Ménopause : quel âge définit une insuffisance ovarienne prématurée ?",
    ["Avant 40 ans"],
    ["FSH > 25 UI/L deux fois", "Traitement hormonal jusqu’à 51 ans"],
    "Repère",
    "Caryotype, X fragile.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Avant 40 ans", "Avant 50 ans", "Avant 30 ans", "Avant 55 ans")))
C(Carte("v70-124-10", "124-06", "signes", "Ménopause", "unique", 7,
    "Bouffées de chaleur avec diarrhée et tachycardie : quelle cause chercher ?",
    ["Tumeur carcinoïde"],
    ["5-HIAA urinaires", "Phéochromocytome aussi"],
    "Sémiologie",
    "Mastocytose également.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Tumeur carcinoïde", "Tumeur hypophysaire", "Hypothyroïdie", "Migraine")))
C(Carte("v70-124-11", "124-09", "medicaments", "Ménopause", "unique", 7,
    "THM après hystérectomie : que peut-on retirer du traitement ?",
    ["Le progestatif"],
    ["Plus d’endomètre à protéger", "Œstradiol seul"],
    "Repère",
    "Sauf endométriose.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Le progestatif", "L’œstrogène", "La voie cutanée", "Le calcium")))
C(Carte("v70-124-12", "124-10", "sante-publique", "Ménopause", "unique", 7,
    "Avant un THM : quel événement veineux faut-il rechercher ?",
    ["Phlébite ou embolie"],
    ["Interrogatoire personnel et familial", "Voie cutanée si doute"],
    "Santé publique",
    "Contre-indique la voie orale.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Phlébite ou embolie", "Varicosités", "Hémorroïdes", "Lymphœdème")))
C(Carte("v70-124-13", "124-12", "sante-publique", "Ménopause", "unique", 7,
    "THM : dans quelle fenêtre après la ménopause le débuter ?",
    ["Moins de 10 ans"],
    ["Bénéfice cardiovasculaire possible", "Avant 60 ans"],
    "Délai",
    "Réévaluer chaque année.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Moins de 10 ans", "Plus de 15 ans", "Après 70 ans", "Moins de 6 mois")))
C(Carte("v70-124-14", "124-18", "biologie", "Déficit androgénique", "unique", 7,
    "Homme âgé, libido en baisse : à quel moment doser la testostérone ?",
    ["Le matin, deux fois"],
    ["Avant 11 h", "Variation circadienne"],
    "Biologie",
    "Avec SHBG.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 124 ; SFE-AFU, déficit androgénique lié à l’âge", "https://www.sfendocrino.org"), saisie=unique("+Le matin, deux fois", "Le soir, une fois", "Après un repas", "La nuit")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-124-15", "124-02", "sante-publique", "Ménopause", "unique", 7,
    "Insuffisance ovarienne prématurée : quelle fréquence chez la femme ?",
    ["≈ 1 %"],
    ["Avant 40 ans", "FSH > 25 à deux reprises"],
    "Santé publique",
    "THM jusqu’à l’âge naturel.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+≈ 1 %", "≈ 10 %", "≈ 25 %", "≈ 0,001 %")))
C(Carte("v70-124-16", "124-08", "medicaments", "Ménopause", "unique", 7,
    "Sécheresse vaginale isolée après 55 ans : quel traitement ?",
    ["Œstrogène local"],
    ["Ovule ou crème", "Peu de passage sanguin"],
    "Repère",
    "Lubrifiant en complément.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Œstrogène local", "THM systémique", "Progestérone orale", "Corticoïde local")))
C(Carte("v71-124-01", "124-18", "biologie", "Deuxième dosage", "unique", 5,
    "Testostérone basse une fois : que faut-il faire avant de traiter ?",
    ["Redoser le matin"],
    ["Pic matinal", "Deux prélèvements"],
    "Conduite",
    "Une infection aiguë ou une nuit blanche abaisse le taux.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 124 ; SFE-AFU, déficit androgénique lié à l’âge", "https://www.sfendocrino.org"), saisie=unique("+Redoser le matin", "Traiter aussitôt", "Doser le soir", "Biopsie du testicule")))
C(Carte("v71-124-02", "124-12", "seuils", "La fenêtre favorable", "unique", 3,
    "Traitement hormonal : jusqu’à quelle ancienneté de la ménopause le commencer ?",
    ["Moins de 10 ans"],
    ["Avant 60 ans", "Risque coronaire"],
    "Ancienneté",
    "Commencé plus tard, il augmente le risque coronaire.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Moins de 10 ans", "Moins de 30 ans", "Moins de 25 ans", "Moins de 20 ans")))
C(Carte("v71-124-03", "124-18", "prises-en-charge", "Un chiffre à vérifier", "unique", 2,
    "Testostérone basse sur un premier prélèvement : quelle étape avant tout traitement ?",
    ["Redoser le matin"],
    ["Variations d’un jour à l’autre", "LH ensuite"],
    "Étape",
    "Un tiers des hommes a une valeur normale au second dosage.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 124 ; SFE-AFU, déficit androgénique lié à l’âge", "https://www.sfendocrino.org"), saisie=unique("+Redoser le matin", "Prescrire un gel d’emblée", "Biopsier la prostate", "Doser les œstrogènes seuls")))
C(Carte("v71-124-04", "124-18", "biologie", "Un dosage à la bonne heure", "unique", 1,
    "Hypogonadisme suspecté : comment programmer le dosage de testostérone ?",
    ["Le matin, deux fois"],
    ["Avant 10 heures", "À distance d’une maladie aiguë"],
    "Moment",
    "La sécrétion culmine au réveil et varie d’un jour à l’autre.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 124 ; SFE-AFU, déficit androgénique lié à l’âge", "https://www.sfendocrino.org"), saisie=unique("+Le matin, deux fois", "Le soir, une seule fois", "À minuit", "Après un repas, une fois par an")))
C(Carte("v71-124-05", "124-14", "imagerie", "Un saignement à explorer", "unique", 1,
    "Saignement après la ménopause : quel examen mesure l’endomètre ?",
    ["Échographie endovaginale"],
    ["Cancer de l’endomètre", "Biopsie ensuite"],
    "Examen",
    "Un endomètre épais impose un prélèvement.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Échographie endovaginale", "Hystérosalpingographie", "Colposcopie", "Scanner pelvien")))
C(Carte("v71-124-06", "124-14", "seuils", "Une muqueuse trop épaisse", "unique", 2,
    "Biopsie à la pipelle : quelle épaisseur la justifie ?",
    ["> 4 mm"],
    ["Biopsie à la pipelle", "Hystéroscopie"],
    "Seuil",
    "En dessous, le risque de cancer est inférieur à 1 %.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+> 4 mm", "> 1 mm", "> 15 mm", "> 25 mm")))
C(Carte("v71-124-07", "124-09", "medicaments", "Plus d’endomètre à protéger", "unique", 2,
    "Ménopause et utérus retiré : quelle hormone n’a plus d’utilité ?",
    ["Le progestatif"],
    ["Œstrogène seul", "Risque mammaire moindre"],
    "Hormone",
    "Son seul rôle était de protéger l’endomètre.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Le progestatif", "L’œstradiol", "La lévothyroxine", "L’insuline")))
C(Carte("v71-124-08", "124-02", "sante-publique", "Un an sans règles", "unique", 1,
    "Dernières règles spontanées des Françaises : à quel âge en moyenne ?",
    ["51 ans"],
    ["Diagnostic après douze mois", "Tabac : plus tôt"],
    "Âge",
    "Avant 40 ans, on parle d’insuffisance ovarienne prématurée.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+51 ans", "42 ans", "58 ans", "63 ans")))
C(Carte("v71-124-09", "124-02", "sante-publique", "Trop jeune pour s’arrêter", "unique", 2,
    "Ovaires épuisés avant 40 ans : quelle proportion de femmes est concernée ?",
    ["≈ 1 %"],
    ["FSH > 25 UI/L deux fois", "Caryotype"],
    "Fréquence",
    "Un THM est prescrit jusqu’à l’âge habituel de la ménopause.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+≈ 1 %", "≈ 10 %", "≈ 0,01 %", "≈ 20 %")))
C(Carte("v71-124-10", "124-05", "maladies", "Sec en bas", "unique", 2,
    "Dyspareunie, brûlures et cystites à répétition après 55 ans : quel nom regroupe ces troubles ?",
    ["Syndrome génito-urinaire de la ménopause"],
    ["Muqueuse pâle", "Œstrogène local"],
    "Syndrome",
    "Il s’aggrave avec le temps, contrairement aux bouffées.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Syndrome génito-urinaire de la ménopause", "Syndrome des ovaires polykystiques", "Syndrome de la vessie douloureuse", "Syndrome prémenstruel")))
C(Carte("v71-124-11", "124-05", "sante-publique", "Des années de chaleur", "unique", 2,
    "Patiente gênée par ses bouffées : combien d’années durent-elles en moyenne ?",
    ["Environ 7 ans"],
    ["Très variable", "Plus long si début précoce"],
    "Durée",
    "Une femme sur cinq n’en a jamais.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Environ 7 ans", "Environ 6 mois", "Environ 25 ans", "Environ 15 ans")))
C(Carte("v71-124-12", "124-05", "etiologies", "Des règles encore là", "unique", 2,
    "Femme de 38 ans réglée, bouffées, tremblements, cœur rapide : quelle cause ?",
    ["Hyperthyroïdie"],
    ["TSH", "Amaigrissement"],
    "Cause",
    "Un cycle régulier n’est pas en faveur d’une ménopause.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Hyperthyroïdie", "Hypothyroïdie", "Hyperparathyroïdie", "Hyperprolactinémie")))
C(Carte("v71-124-13", "124-05", "signes", "Ça monte puis ça passe", "unique", 1,
    "Bouffée de chaleur : combien de temps dure chaque accès ?",
    ["Quelques minutes"],
    ["Thorax puis visage", "Sueurs puis frisson"],
    "Durée",
    "La nuit, il réveille et fatigue.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Quelques minutes", "Quelques secondes", "Plusieurs heures", "Une journée entière")))
C(Carte("v71-124-14", "124-17", "biologie", "Un dosage bien programmé", "unique", 2,
    "Andropause suspectée : quand prélever la testostérone ?",
    ["Le matin, à jeun"],
    ["Pic physiologique", "À répéter une fois"],
    "Conditions",
    "Un seul résultat bas ne suffit pas.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 124 ; SFE-AFU, déficit androgénique lié à l’âge", "https://www.sfendocrino.org"), saisie=unique("+Le matin, à jeun", "Le soir, après le dîner", "À midi, après l’effort", "La nuit, au coucher")))
C(Carte("v71-124-15", "124-07", "mecanismes", "Une moitié du cycle qui manque", "unique", 2,
    "Périménopause, mastodynies et règles rapprochées : quelle hormone fait défaut ?",
    ["Progestérone"],
    ["Insuffisance du corps jaune", "Traitement en seconde partie de cycle"],
    "Hormone",
    "Les cycles deviennent souvent sans ovulation.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Progestérone", "Œstradiol", "Testostérone", "Prolactine")))
C(Carte("v71-124-16", "124-07", "signes", "Une dose à baisser", "unique", 2,
    "Patiente sous THM : quelle plainte mammaire traduit un surdosage œstrogénique ?",
    ["Seins tendus"],
    ["Réduire le gel", "Avec ballonnements"],
    "Plainte",
    "Des bouffées persistantes traduisent l’inverse.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Seins tendus", "Seins indolores et mous", "Écoulement sanglant unilatéral", "Rétraction du mamelon")))
C(Carte("v71-124-17", "124-06", "etiologies", "Rouge, diarrhée et cœur rapide", "unique", 3,
    "Accès de rougeur du visage avec selles liquides : quelle tumeur évoquer ?",
    ["Tumeur carcinoïde"],
    ["5-HIAA urinaires", "Foie métastatique"],
    "Tumeur",
    "La valve tricuspide peut s’épaissir.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Tumeur carcinoïde", "Tumeur germinale", "Tumeur desmoïde", "Tumeur stromale")))
C(Carte("v71-124-18", "124-10", "prises-en-charge", "Une question avant l’ordonnance", "unique", 1,
    "THM envisagé : quel antécédent de caillot fait écarter la voie orale ?",
    ["Phlébite ou embolie"],
    ["Contre-indication", "Thrombophilie"],
    "Antécédent",
    "Une histoire familiale précoce fait aussi réfléchir.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Phlébite ou embolie", "Varicosités ou couperose", "Crampes ou jambes lourdes", "Lumbago ou sciatique")))
C(Carte("v71-124-19", "124-08", "medicaments", "Traiter là où ça gêne", "unique", 1,
    "Atrophie vulvovaginale sans bouffées : quel traitement choisir ?",
    ["Œstrogène local"],
    ["Crème ou ovule", "Peu de passage sanguin"],
    "Traitement",
    "Un lubrifiant peut suffire dans les formes légères.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Œstrogène local", "Œstrogène injectable", "Progestatif oral", "Androgène en gel")))
C(Carte("v71-124-20", "124-01", "mecanismes", "Trop, puis trop peu", "unique", 2,
    "Périménopause : comment évoluent les œstrogènes ?",
    ["Hyper- et hypoœstrogénie en alternance"],
    ["Cycles irréguliers", "Bouffées, mastodynies"],
    "Évolution",
    "C’est pourquoi les dosages hormonaux ne servent à rien.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Hyper- et hypoœstrogénie en alternance", "Effondrement en un jour", "Stabilité parfaite", "Augmentation sans arrêt")))
C(Carte("v71-124-21", "124-01", "sante-publique", "Un an après le dernier tampon", "unique", 2,
    "Périménopause : jusqu’à quand s’étend-elle ?",
    ["12 mois après les dernières règles"],
    ["Diagnostic rétrospectif", "Contraception"],
    "Fin",
    "Elle débute avec les premières irrégularités.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+12 mois après les dernières règles", "Le jour des dernières règles", "6 semaines après les règles", "5 ans après la ménopause")))
C(Carte("v71-124-22", "124-18", "medicaments", "Le traitement du cancer explique tout", "unique", 2,
    "DALA : quelle cause iatrogène éliminer avant ?",
    ["Un analogue de la GnRH"],
    ["Cancer de la prostate", "Castration chimique"],
    "Cause",
    "Un SAOS peut aussi abaisser la testostérone.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 124 ; SFE-AFU, déficit androgénique lié à l’âge", "https://www.sfendocrino.org"), saisie=unique("+Un analogue de la GnRH", "Un antihistaminique", "Un vaccin", "Un collyre bêtabloquant")))
C(Carte("v71-124-23", "124-18", "biologie", "Tôt et sans petit-déjeuner", "unique", 1,
    "Testostérone de l’homme âgé : quelles conditions de prélèvement ?",
    ["Dosage matinal à jeun"],
    ["Entre 8 h et 11 h", "À répéter"],
    "Conditions",
    "L’interprétation tient compte de la SHBG.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 124 ; SFE-AFU, déficit androgénique lié à l’âge", "https://www.sfendocrino.org"), saisie=unique("+Dosage matinal à jeun", "Dosage vespéral après repas", "Dosage après un effort", "Dosage à toute heure")))
C(Carte("v71-124-24", "124-04", "signes", "Un critère hors service", "unique", 6,
    "Stérilet au lévonorgestrel à 51 ans : quel signe de ménopause devient muet ?",
    ["L’aménorrhée, non interprétable"],
    ["Endomètre atrophié", "Dosage FSH"],
    "Critère",
    "Un dosage de FSH et d’estradiol peut alors aider.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+L’aménorrhée, non interprétable", "Les bouffées de chaleur", "L’âge", "Le poids")))
C(Carte("v71-124-25", "124-11", "medicaments", "Avant de prescrire des hormones", "unique", 4,
    "THM par voie orale : quel antécédent vasculaire la contre-indique ?",
    ["Maladie thromboembolique veineuse"],
    ["Premier passage hépatique", "Facteurs de coagulation modifiés"],
    "Antécédent",
    "Un cancer du sein ou un infarctus l’excluent aussi.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Maladie thromboembolique veineuse", "Varices des jambes", "Hypotension orthostatique", "Syndrome de Raynaud")))
C(Carte("v71-124-26", "124-01", "biologie", "Un an sans règles", "unique", 7,
    "52 ans, treize mois sans règles : quel examen confirme la ménopause ?",
    ["Aucun"],
    ["Diagnostic clinique", "Bouffées de chaleur"],
    "Examen",
    "Avant 45 ans ou en cas de doute, on dose la FSH.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Aucun", "FSH répétée", "Progestérone du matin", "AMH")))
C(Carte("v71-124-27", "124-01", "seuils", "Trop tôt pour s’arrêter", "unique", 7,
    "FSH deux fois supérieure à 25 UI/L : avant quel âge parler d’insuffisance ovarienne ?",
    ["Avant 40 ans"],
    ["Quatre mois d’aménorrhée", "Traitement hormonal jusqu’à 51 ans"],
    "Âge",
    "L’os et le cœur souffrent du manque d’œstrogènes.",
    ("CNGOF-GEMVi 2021 · Recommandations pour la pratique clinique : prise en charge de la femme ménopausée", "https://www.cngof.fr"), saisie=unique("+Avant 40 ans", "Avant 30 ans", "Avant 50 ans", "Avant 55 ans")))
C(Carte("v71-124-28", "124-03", "biologie", "Une règle allégée", "unique", 5,
    "Ménopause précoce : quelle biologie suffit au diagnostic selon l’ESHRE 2024 ?",
    ["Un seul dosage de FSH"],
    ["Plus de 25 UI/L", "Cycles troublés quatre mois"],
    "Critère",
    "On le répète seulement en cas de doute.",
    ("ESHRE 2024 · Guideline on premature ovarian insufficiency (actualisation de 2016)", "https://www.eshre.eu"), saisie=unique("+Un seul dosage de FSH", "Deux dosages d’estradiol", "Un test à la progestérone", "Trois mesures de prolactine")))
C(Carte("v71-124-29", "124-03", "etiologies", "Un oncle, un gène", "unique", 5,
    "Bilan d’une insuffisance ovarienne prématurée : quelle anomalie génétique est recherchée ?",
    ["Prémutation FMR1"],
    ["X fragile", "Conseil génétique"],
    "Anomalie",
    "Les descendants sont exposés au syndrome de l’X fragile.",
    ("ESHRE 2024 · Guideline on premature ovarian insufficiency (actualisation de 2016)", "https://www.eshre.eu"), saisie=unique("+Prémutation FMR1", "Mutation HFE", "Mutation BRCA2", "Mutation CFTR")))
