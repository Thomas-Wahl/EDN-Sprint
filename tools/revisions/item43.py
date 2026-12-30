"""Item 43 · Hémorragie génitale chez la femme."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNGOF = ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr")
COLL = ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 43", "https://www.cngof.fr")
FIGO = ("Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms and classification of causes. Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666")
EMA = ("EMA · Ulipristal acetate 5 mg (Esmya) : restriction aux femmes non éligibles à la chirurgie, 2021", "https://www.ema.europa.eu")

LOT = Lot(items=[43], theme={43: "gyn"}, icone={43: "uterus"}, etiquette={43: "Hémorragie génitale"})
C = LOT.cartes.append

C(Carte("hgen-origine", "43-01", "signes", "Origine du saignement à l’examen", "multi", 1,
    "Premiers gestes d’examen devant une hémorragie génitale ?",
    ["Constantes, examen au spéculum, toucher vaginal, recherche d’une grossesse"],
    ["Examen gynécologique", "Origine endo-utérine"],
    "Examen",
    "Examen : tolérance hémodynamique (pouls, PA, pâleur), examen au spéculum pour confirmer l’origine génitale (et non urinaire ou rectale), préciser le siège (vulve, vagin, col ou saignement provenant de l’orifice cervical, donc endo-utérin) et voir une lésion cervicale ; toucher vaginal combiné au palper abdominal (volume et régularité de l’utérus, masse annexielle, douleur) ; β-hCG systématique en période d’activité génitale.",
    COLL, saisie=multiple("+Examen au spéculum", "+Toucher vaginal", "+Prise du pouls et de la PA", "+Recherche d’une grossesse", "Toucher rectal", "Fond d’œil")))
C(Carte("hgen-quantifier", "43-01", "scores", "Quantifier le saignement", "single", 2,
    "Outil pour quantifier des ménorragies ?",
    ["Score de Higham (pictogramme)"],
    ["Score > 100", "Anémie ferriprive"],
    "Quantification",
    "Le score de Higham (pictogramme des protections hygiéniques, PBAC) quantifie les pertes : un score > 100 correspond à une ménorragie (pertes > 80 mL par cycle). Le retentissement est jugé sur la tolérance, l’hémoglobine et la ferritine. Vocabulaire : ménorragie (règles abondantes ou prolongées), métrorragie (saignement en dehors des règles), ménométrorragie (association).",
    CNGOF, saisie=unique("+Score de Higham", "Score de Glasgow", "Score de Bishop", "Score de Manning")))
C(Carte("hgen-causes", "43-02", "etiologies", "Causes d’hémorragie génitale selon l’âge", "match", 2,
    "Associe chaque terrain à la cause la plus probable du saignement.",
    ["Grossesse débutante : GEU, fausse couche ; adolescente : anovulation ; ménopausée : cancer de l’endomètre"],
    ["β-hCG", "Âge"],
    "Étiologies",
    "Toujours éliminer une grossesse (fausse couche, grossesse extra-utérine, môle). Selon l’âge : adolescente, cycles anovulatoires, trouble de l’hémostase (von Willebrand) ; période d’activité génitale, polypes, myomes, adénomyose, contraception (spotting), infection (endométrite), dysovulation ; périménopause, dysovulation, hyperplasie de l’endomètre, myomes ; ménopause, cancer de l’endomètre jusqu’à preuve du contraire, atrophie, traitement hormonal, polype. Le cancer du col donne des métrorragies provoquées (rapports).",
    FIGO, saisie=appariement(("Femme de 28 ans, retard de règles", "Grossesse extra-utérine à éliminer"), ("Adolescente de 14 ans, cycles irréguliers", "Cycles anovulatoires"), ("Femme ménopausée de 65 ans", "Cancer de l’endomètre à éliminer"), ("Saignement après les rapports", "Lésion du col utérin"))))
C(Carte("hgen-organique", "43-03", "etiologies", "Causes organiques ou fonctionnelles", "sort", 2,
    "Range chaque cause de saignement utérin : organique ou fonctionnelle ?",
    ["Organique : polype, adénomyose, myome, cancer ; fonctionnelle : dysovulation, trouble de l’hémostase, iatrogène"],
    ["PALM-COEIN", "FIGO"],
    "Organique ou fonctionnelle",
    "Classification FIGO PALM-COEIN des saignements utérins anormaux. Causes organiques (structurelles, PALM) : polype, adénomyose, léiomyome (myome), malignité et hyperplasie. Causes fonctionnelles (non structurelles, COEIN) : coagulopathie, dysfonction ovulatoire, endométriale, iatrogène (anticoagulants, contraception, DIU), non classée. Le diagnostic de cause fonctionnelle n’est retenu qu’après élimination d’une cause organique.",
    FIGO, saisie=tri("Cause organique", "Cause fonctionnelle", a=["Polype endométrial", "Adénomyose", "Myome sous-muqueux", "Hyperplasie atypique"], b=["Cycles anovulatoires", "Maladie de von Willebrand", "Anticoagulant"])))
C(Carte("hgen-bio", "43-04", "biologie", "Premiers examens biologiques", "multi", 1,
    "Premiers examens biologiques devant une hémorragie génitale abondante ?",
    ["β-hCG, hémogramme, ferritine, groupe-RAI, hémostase"],
    ["Von Willebrand", "Adolescente"],
    "Biologie",
    "Examens de première intention : β-hCG plasmatique (systématique en période d’activité génitale), hémogramme (anémie, thrombopénie), ferritine, groupe sanguin et RAI si saignement abondant, bilan d’hémostase (TP, TCA, fibrinogène) ; recherche d’une maladie de von Willebrand en cas de ménorragies dès la puberté ou d’antécédents hémorragiques. Bilan thyroïdien et prolactine seulement en cas de troubles du cycle évocateurs.",
    CNGOF, saisie=multiple("+β-hCG", "+Hémogramme", "+Ferritine", "+Groupe sanguin et RAI", "CA-125", "Testostérone")))
C(Carte("hgen-imagerie", "43-05", "imagerie", "Imagerie d’une hémorragie génitale", "match", 2,
    "Associe chaque examen d’imagerie à son indication.",
    ["Échographie pelvienne : première intention ; hystérosonographie : lésion endocavitaire ; IRM : cartographie"],
    ["Endovaginale", "Endomètre > 4 mm"],
    "Imagerie",
    "Échographie pelvienne par voie sus-pubienne et endovaginale : examen de première intention (endomètre, myomes, adénomyose, annexes) ; chez la femme ménopausée, une épaisseur endométriale > 4 mm impose une exploration histologique. Hystérosonographie (injection de sérum dans la cavité) : précise une lésion endocavitaire (polype, myome sous-muqueux). IRM pelvienne : cartographie des myomes avant traitement, adénomyose, bilan d’extension d’un cancer.",
    CNGOF, saisie=appariement(("Échographie pelvienne endovaginale", "Examen de première intention"), ("Hystérosonographie", "Lésion endocavitaire"), ("IRM pelvienne", "Cartographie des myomes"), ("Endomètre de 8 mm après la ménopause", "Exploration histologique"))))
C(Carte("hgen-prelevements", "43-06", "prises-en-charge", "Prélèvements cytologiques et histologiques", "truefalse", 2,
    "Prélèvements devant un saignement utérin : vrai ou faux ?",
    ["Biopsie d’endomètre après 45 ans ou ménopause ; frottis : dépistage, pas diagnostic"],
    ["Pipelle de Cornier", "Hystéroscopie"],
    "Prélèvements",
    "Le frottis (cytologie ou test HPV) est un outil de dépistage du cancer du col chez une femme asymptomatique : devant une lésion cervicale visible, on fait une biopsie (colposcopie). La biopsie d’endomètre (pipelle de Cornier, en consultation) est indiquée en cas de saignement après la ménopause, après 45 ans, ou avant 45 ans avec facteurs de risque (obésité, anovulation chronique, syndrome de Lynch) ou échec du traitement. L’hystéroscopie diagnostique avec biopsies dirigées précise les lésions endocavitaires.",
    CNGOF, saisie=vrai_faux("V Une lésion cervicale visible se biopsie | Une lésion cervicale visible se surveille sans biopsie", "V La pipelle de Cornier prélève l’endomètre en consultation | La pipelle de Cornier exige une anesthésie générale", "F Le frottis suffit à explorer une lésion du col visible | Une lésion du col visible impose une biopsie, pas un frottis", "V Un saignement post-ménopausique impose une exploration de l’endomètre | Un saignement post-ménopausique se surveille sans exploration")))
C(Carte("hgen-myomes", "43-07", "prises-en-charge", "Traitement des myomes", "match", 3,
    "Associe chaque situation de myome au traitement adapté.",
    ["Asymptomatique : abstention ; sous-muqueux type 0-1 : résection hystéroscopique ; désir de grossesse : myomectomie"],
    ["Classification FIGO", "Embolisation"],
    "Myomes",
    "Myome asymptomatique : abstention et surveillance. Ménorragies : traitement médical (acide tranexamique, AINS, DIU au lévonorgestrel si cavité non déformée, progestatifs), analogues de la GnRH en préopératoire (réduction du volume, correction de l’anémie). Chirurgie : résection hystéroscopique d’un myome sous-muqueux (type 0 ou 1) ; myomectomie par cœlioscopie ou laparotomie si désir de grossesse ; hystérectomie si pas de désir de grossesse et échec ; embolisation des artères utérines en alternative. Ancienne règle : l’ulipristal acétate 5 mg, largement prescrit, est désormais restreint (hépatotoxicité, EMA 2021).",
    CNGOF, saisie=appariement(("Myome interstitiel asymptomatique", "Surveillance"), ("Myome sous-muqueux type 0", "Résection hystéroscopique"), ("Myomes multiples, désir de grossesse", "Myomectomie"), ("Myomes symptomatiques, pas de désir de grossesse", "Hystérectomie ou embolisation"))))
C(Carte("hgen-adenomyose", "43-08", "prises-en-charge", "Traitement de l’adénomyose", "multi", 3,
    "Traitements de l’adénomyose symptomatique ?",
    ["DIU au lévonorgestrel, progestatifs, analogues de la GnRH, hystérectomie"],
    ["Endométriose interne", "Traitement radical"],
    "Adénomyose",
    "L’adénomyose (présence d’endomètre dans le myomètre) donne ménorragies et dysménorrhée, avec un utérus augmenté de volume. Traitement médical : DIU au lévonorgestrel, progestatifs (diénogest, macroprogestatifs), contraception œstroprogestative en continu, AINS et acide tranexamique, analogues de la GnRH (temporaires, avec add-back). Traitement chirurgical conservateur difficile (endométrectomie pour les formes superficielles) ; l’hystérectomie est le seul traitement radical quand le projet parental est achevé.",
    COLL, saisie=multiple("+DIU au lévonorgestrel", "+Progestatif", "+Analogue de la GnRH", "+Hystérectomie", "Œstrogènes", "Antibiothérapie prolongée")))
C(Carte("hgen-pec", "43-09", "prises-en-charge", "Prise en charge d’une hémorragie génitale abondante", "order", 2,
    "Classe la prise en charge d’une ménorragie abondante mal tolérée.",
    ["Évaluer la tolérance, voie veineuse et bilan, β-hCG, traitement hémostatique, traitement de la cause"],
    ["Acide tranexamique", "Fer"],
    "Prise en charge",
    "Hémorragie génitale abondante : évaluer la tolérance hémodynamique, voie veineuse, bilan (hémogramme, groupe-RAI, hémostase, β-hCG), transfusion si besoin ; traitement hémostatique médical (acide tranexamique, progestatifs ou œstroprogestatifs à forte dose), puis traitement de la cause (chirurgie hystéroscopique, curetage hémostatique rarement, embolisation, hystérectomie d’hémostase exceptionnelle) ; correction de la carence martiale (fer oral ou intraveineux).",
    CNGOF, saisie=ordre("Évaluer la tolérance hémodynamique", "Voie veineuse et bilan avec β-hCG", "Traitement hémostatique médical", "Traitement de la cause", "Correction de la carence martiale")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "hgen-causes": "edn-043-02-v58",
    "hgen-pec": "edn-043-09-v58",
    "hgen-origine": "lot-043-01",
    "hgen-organique": "lot-043-03",
    "hgen-bio": "lot-043-04",
    "hgen-imagerie": "lot-043-05",
    "hgen-prelevements": "lot-043-06",
    "hgen-myomes": "lot-043-07",
    "hgen-adenomyose": "lot-043-08"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("hgen-v-hcg", "043-04", "biologie", "Biologie d’une hémorragie génitale", "single", 5,
    "Femme en âge de procréer, métrorragies : premier dosage biologique ?",
    ["β-hCG"],
    ["Grossesse", "Éliminer", "Plasmatique"],
    "Avant tout autre",
    "Premiers examens devant une hémorragie génitale : β-hCG (grossesse, GEU, fausse couche), NFS et ferritine (anémie), groupe-Rhésus-RAI si abondante, hémostase si suspicion de maladie de Willebrand (adolescente, antécédents). Selon le contexte : TSH, prolactine.",
    CNGOF, saisie=unique("+β-hCG", "Ferritine", "FSH", "CA-125")))
C(Carte("hgen-v-hysteroscopie", "043-05", "imagerie", "Imagerie d’une hémorragie génitale", "single", 6,
    "Ménométrorragies, échographie : épaississement focal de l’endomètre. Examen suivant ?",
    ["Hystéroscopie"],
    ["Cavité", "Polype", "Biopsie dirigée"],
    "Voir la cavité",
    "Échographie pelvienne (sus-pubienne et endovaginale) en première intention. Hystérosonographie ou hystéroscopie pour une lésion intracavitaire (polype, myome sous-muqueux), avec biopsie ou résection. IRM pelvienne pour cartographier des myomes ou une adénomyose.",
    COLL, saisie=unique("+Hystéroscopie", "IRM pelvienne", "Scanner abdominal", "Cœlioscopie")))
C(Carte("hgen-v-endometre", "043-02", "etiologies", "Causes d’hémorragie génitale", "single", 6,
    "Métrorragies chez une femme ménopausée : cause à éliminer ?",
    ["Cancer de l’endomètre"],
    ["Biopsie", "Épaisseur", "Après les règles"],
    "Terrain",
    "Causes selon le terrain : grossesse (GEU, fausse couche), adolescente (anovulation, trouble de l’hémostase), femme en activité génitale (myome, polype, adénomyose, contraception), périménopause (anovulation, lésion organique), ménopause (cancer de l’endomètre jusqu’à preuve du contraire, atrophie, THS).",
    COLL, saisie=unique("+Cancer de l’endomètre", "Anovulation", "Myome utérin sous-séreux", "Endométriose")))
C(Carte("hgen-v-fonct", "043-03", "etiologies", "Causes organiques ou fonctionnelles", "truefalse", 6,
    "Causes organiques et fonctionnelles de saignement utérin : vrai ou faux ?",
    ["Organique d’abord, fonctionnelle par élimination"],
    ["Ovulation", "Lésion", "Exclusion"],
    "Classification PALM-COEIN",
    "Classification FIGO PALM-COEIN : causes organiques (polype, adénomyose, léiomyome, malignité) et non structurelles (coagulopathie, troubles de l’ovulation, endomètre, iatrogène, non classées). Une cause fonctionnelle (anovulation) ne se retient qu’après avoir éliminé une cause organique.",
    FIGO, saisie=vrai_faux("V L’anovulation de l’adolescente est une cause fonctionnelle | L’anovulation de l’adolescente est une cause organique",
                           "V Un polype endométrial est une cause organique | Un polype endométrial est une cause fonctionnelle",
                           "F Une cause fonctionnelle se retient d’emblée | Une cause fonctionnelle se retient après élimination d’une cause organique")))
C(Carte("hgen-w-bio-hcg", "043-04", "biologie", "Bilan d’une hémorragie génitale", "single", 6,
    "Femme en âge de procréer, saignement génital : examen biologique indispensable ?",
    ["βhCG"],
    ["Grossesse", "Âge de procréer", "Premier"],
    "À éliminer d’abord",
    "Hémorragie génitale chez une femme en âge de procréer : βhCG systématiquement en premier (grossesse extra-utérine, fausse couche), NFS (anémie), bilan d’hémostase si ménorragies depuis la puberté, groupe-rhésus-RAI si abondante.",
    CNGOF, saisie=unique("+βhCG", "CA-125", "TSH", "Prolactine et bilan hormonal complet")))
C(Carte("hgen-w-bio-hemo", "043-04", "biologie", "Bilan d’une hémorragie génitale", "single", 6,
    "Ménorragies depuis les premières règles : bilan biologique à ajouter ?",
    ["Bilan d’hémostase"],
    ["Willebrand", "Puberté", "Constitutionnel"],
    "Cause générale",
    "Ménorragies depuis la ménarche : rechercher un trouble de l’hémostase (maladie de Willebrand en tête) : TP, TCA, fibrinogène, dosage du facteur Willebrand. NFS et ferritine pour l’anémie.",
    CNGOF, saisie=unique("+Bilan d’hémostase", "CA-125", "Sérologie Chlamydia", "Dosage de l’hormone antimüllérienne")))
C(Carte("hgen-w-img-echo", "043-05", "imagerie", "Imagerie d’une hémorragie génitale", "single", 6,
    "Hémorragie génitale : imagerie de première intention ?",
    ["Échographie pelvienne"],
    ["Voie endovaginale", "Utérus", "Endomètre"],
    "Premier examen",
    "Imagerie de première intention : échographie pelvienne sus-pubienne et endovaginale (endomètre, myomes, adénomyose, ovaires). Hystérosonographie ou hystéroscopie pour une lésion intracavitaire ; IRM pelvienne en seconde intention.",
    COLL, saisie=unique("+Échographie pelvienne", "IRM pelvienne", "Scanner abdominopelvien", "Hystérosalpingographie de première intention")))
C(Carte("hgen-w-img-endo", "043-05", "seuils", "Imagerie d’une hémorragie génitale", "single", 6,
    "Femme ménopausée sans THS qui saigne : épaisseur endométriale anormale ?",
    ["> 4 mm"],
    ["Échographie", "Endomètre", "Cancer"],
    "Seuil de la ménopause",
    "Métrorragies post-ménopausiques : échographie endovaginale ; un endomètre > 4 mm (sans traitement hormonal) impose une exploration histologique (biopsie, hystéroscopie) pour éliminer un cancer de l’endomètre.",
    COLL, saisie=unique("+> 4 mm", "> 12 mm", "> 20 mm", "Pas de seuil, l’épaisseur ne compte pas")))
C(Carte("hgen-w-causes", "043-02", "etiologies", "Causes d’hémorragie génitale", "single", 6,
    "Métrorragies post-coïtales : cause à éliminer en priorité ?",
    ["Cancer du col"],
    ["Frottis", "Spéculum", "HPV"],
    "Saignement au contact",
    "Saignement post-coïtal : examen au spéculum, recherche d’une lésion du col (cancer, ectropion, polype, cervicite). Classification PALM-COEIN des saignements utérins anormaux.",
    COLL, saisie=unique("+Cancer du col", "Adénomyose", "Dysovulation", "Kyste fonctionnel de l’ovaire")))
C(Carte("hgen-w-fonct", "043-03", "etiologies", "Causes fonctionnelles", "single", 6,
    "Adolescente, ménorragies, bilan normal : cause la plus fréquente ?",
    ["Anovulation"],
    ["Fonctionnelle", "Axe immature", "Progestérone"],
    "Cause fonctionnelle",
    "Causes fonctionnelles : anovulation (adolescente, périménopause, SOPK), carence en progestérone, dysrégulation endométriale. Diagnostic d’élimination après exclusion des causes organiques (PALM : polype, adénomyose, léiomyome, malignité).",
    FIGO, saisie=unique("+Anovulation", "Cancer de l’endomètre", "Fibrome sous-muqueux", "Polype de l’endomètre chez la femme âgée")))
C(Carte("hgen-w-clin-ut", "043-01", "signes", "Examen clinique", "single", 6,
    "Examen d’une hémorragie génitale : geste qui confirme l’origine endo-utérine ?",
    ["Spéculum"],
    ["Orifice cervical", "Vagin", "Col"],
    "Visualiser l’origine",
    "Examen clinique : retentissement (pouls, tension, pâleur), spéculum pour voir le saignement sortir de l’orifice cervical et éliminer une origine vaginale, cervicale, urinaire ou rectale, puis toucher vaginal (taille de l’utérus, masse).",
    CNGOF, saisie=unique("+Spéculum", "Toucher rectal", "Palpation abdominale", "Échographie pelvienne par voie sus-pubienne")))
C(Carte("hgen-w-clin-qte", "043-01", "seuils", "Examen clinique", "single", 6,
    "Score de Higham : seuil définissant des ménorragies ?",
    ["> 100"],
    ["Pictogramme", "Garnitures", "Quantifier"],
    "Seuil du score",
    "Le score de Higham (pictogramme des garnitures et caillots) quantifie les pertes : un score > 100 correspond à des pertes > 80 mL par cycle, définissant les ménorragies.",
    CNGOF, saisie=unique("+> 100", "> 10", "> 50", "> 500 points sur un cycle complet")))
C(Carte("hgen-w-adeno", "043-08", "medicaments", "Adénomyose", "single", 6,
    "Adénomyose symptomatique sans désir de grossesse : traitement médical de 1re intention ?",
    ["DIU au lévonorgestrel"],
    ["Progestatif", "Intra-utérin", "Contraception"],
    "Traitement local",
    "Adénomyose : traitement médical d’abord (DIU au lévonorgestrel, progestatifs, contraception œstroprogestative, analogues de la GnRH en préopératoire) ; chirurgie (hystérectomie) en cas d’échec et sans désir de grossesse.",
    COLL, saisie=unique("+DIU au lévonorgestrel", "Hystérectomie d’emblée", "Œstrogènes sans progestatif", "Anti-inflammatoires au long cours en continu")))
C(Carte("hgen-w-pec", "043-09", "prises-en-charge", "Prise en charge", "single", 6,
    "Ménorragies fonctionnelles abondantes : traitement non hormonal d’urgence ?",
    ["Acide tranexamique"],
    ["Antifibrinolytique", "Saignement", "Pendant les règles"],
    "Non hormonal",
    "Hémorragie génitale fonctionnelle : acide tranexamique (antifibrinolytique), AINS, progestatifs ou DIU au lévonorgestrel ; correction de l’anémie (fer, transfusion si mal tolérée). Hémorragie grave : réanimation, curetage hémostatique, embolisation.",
    CNGOF, saisie=unique("+Acide tranexamique", "Héparine", "Œstrogènes sans progestatif au long cours", "Vitamine K injectable à forte dose")))
C(Carte("hgen-w-histo", "043-06", "methodologie", "Prélèvements", "single", 6,
    "Femme de {48-60} ans, métrorragies : prélèvement endométrial de première intention ?",
    ["Aspiration à la pipelle"],
    ["Ambulatoire", "Cavité", "Histologie"],
    "Geste simple au cabinet",
    "Prélèvements : frottis cervico-utérin (dépistage, pas diagnostic d’un saignement), biopsie de l’endomètre à la pipelle de Cornier en consultation, hystéroscopie avec biopsies dirigées ou curetage si lésion focale ou biopsie non contributive.",
    CNGOF, saisie=unique("+Aspiration à la pipelle", "Frottis cervico-utérin", "Résection chirurgicale de l’endomètre", "Ponction de liquide péritonéal sous échographie")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("hgen-x-sp1", "043-01", "signes", "Examen d’une hémorragie génitale", "match", 5,
    "Associe chaque temps d’examen à ce qu’il établit.",
    ["Spéculum : origine endo-utérine"],
    ["Col", "Vagin", "Corps"],
    "Examen gynécologique",
    "Spéculum : voir le saignement sortir de l’orifice cervical (donc endo-utérin), éliminer une origine vaginale et voir une lésion cervicale. Toucher vaginal combiné au palper abdominal : taille, régularité et mobilité de l’utérus, masse annexielle.",
    CNGOF, saisie=appariement(("Spéculum", "Sang sortant de l’orifice cervical"), ("Toucher vaginal et palper", "Régularité de l’utérus"), ("Constantes", "Tolérance hémodynamique"))))
C(Carte("hgen-x-sp2", "043-01", "signes", "Examen d’une hémorragie génitale", "order", 5,
    "Hémorragie génitale : ordonne l’examen clinique.",
    ["Tolérance hémodynamique"],
    ["Gravité", "Siège", "Utérus"],
    "Séquence",
    "Devant une hémorragie génitale : évaluer la tolérance hémodynamique, quantifier le saignement (pictogramme de Higham), préciser le siège au spéculum, puis toucher vaginal combiné au palper abdominal ; β-hCG en période d’activité génitale.",
    CNGOF, saisie=ordre("Tolérance hémodynamique", "Quantifier le saignement", "Examen au spéculum", "Toucher vaginal et palper abdominal")))
C(Carte("hgen-x-hi1", "043-01", "seuils", "Score de Higham", "single", 5,
    "Score de Higham > 100 : volume de pertes correspondant par cycle ?",
    ["> 80 mL"],
    ["Pictogramme", "Protections", "Ménorragies"],
    "Quantification",
    "Le score de Higham (pictogramme des protections hygiéniques) quantifie les ménorragies : un score > 100 correspond à des pertes > 80 mL par cycle. Le retentissement est jugé sur la tolérance (anémie, ferritine).",
    CNGOF, saisie=unique("+> 80 mL", "> 20 mL", "> 300 mL", "> 1 litre")))
C(Carte("hgen-x-vo1", "043-01", "signes", "Vocabulaire des saignements", "match", 4,
    "Saignements génitaux : associe chaque terme à sa définition.",
    ["Métrorragies : en dehors des règles"],
    ["Cycle", "Menstruations", "Abondance"],
    "Définitions",
    "Ménorragies : règles abondantes ou prolongées. Métrorragies : saignement d’origine utérine en dehors des règles. Ménométrorragies : association des deux.",
    CNGOF, saisie=appariement(("Ménorragies", "Règles abondantes ou prolongées"), ("Métrorragies", "Saignement en dehors des règles"), ("Ménométrorragies", "Association des deux"))))
C(Carte("hgen-x-hc1", "043-01", "biologie", "Hémorragie génitale", "truefalse", 4,
    "Hémorragie génitale chez une femme jeune : vrai ou faux ?",
    ["Faux"],
    ["Grossesse", "Âge", "Dosage"],
    "Réflexe",
    "En période d’activité génitale, toute hémorragie génitale impose un dosage de β-hCG pour éliminer une grossesse (fausse couche, grossesse extra-utérine), même si la patiente se dit sous contraception.",
    CNGOF, saisie=vrai_faux("F La β-hCG est inutile sous contraception | La β-hCG est dosée même sous contraception",
                         "V La grossesse extra-utérine est à éliminer | La grossesse extra-utérine est hors de propos",
                         "V La tolérance hémodynamique s’évalue d’emblée | La tolérance hémodynamique s’évalue après l’échographie")))
C(Carte("hgen-x-bi1", "043-04", "biologie", "Bilan d’une hémorragie génitale", "single", 5,
    "Adolescente, ménorragies depuis la ménarche : maladie à rechercher en tête ?",
    ["Maladie de Willebrand"],
    ["Hémostase", "Puberté", "Facteur"],
    "Trouble de l’hémostase",
    "Des ménorragies dès la ménarche ou des antécédents hémorragiques font rechercher un trouble de l’hémostase, maladie de Willebrand en tête (TCA, dosage du facteur Willebrand et du facteur VIII).",
    CNGOF, saisie=unique("+Maladie de Willebrand", "Maladie de Glanzmann", "Thrombopénie immunologique chronique", "Déficit en facteur XII")))
C(Carte("hgen-x-bi2", "043-04", "biologie", "Bilan d’une hémorragie génitale", "sort", 5,
    "Range chaque examen : systématique ou selon le contexte ?",
    ["β-hCG"],
    ["Première intention", "Orientation"],
    "Prescription raisonnée",
    "Examens de première intention : β-hCG (en période d’activité génitale), hémogramme, ferritine ; groupe ABO-Rh et RAI si saignement abondant ; hémostase si suspicion de maladie de Willebrand ; prolactine seulement en cas de troubles du cycle évocateurs.",
    CNGOF, saisie=tri("Première intention", "Selon le contexte", a=("β-hCG", "Hémogramme", "Ferritine"), b=("Prolactine", "Facteur Willebrand", "Groupe et RAI"))))
C(Carte("hgen-x-bi3", "043-04", "biologie", "Bilan d’une hémorragie génitale", "truefalse", 5,
    "Bilan d’une hémorragie génitale : vrai ou faux ?",
    ["Vrai"],
    ["Abondance", "Transfusion", "Cycle"],
    "Indications",
    "Groupe ABO-Rh et RAI si saignement abondant (transfusion possible) ; dosage de la prolactine seulement en cas de troubles du cycle évocateurs ; ferritine pour juger le retentissement martial.",
    CNGOF, saisie=vrai_faux("V Les RAI se demandent si le saignement est abondant | Les RAI sont inutiles même si le saignement est abondant",
                         "V La prolactine se dose si troubles du cycle | La prolactine se dose chez chaque patiente",
                         "V La ferritine évalue le retentissement martial | La ferritine évalue l’origine du saignement")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("hgen-s-cau1", "043-02", "etiologies", "PALM-COEIN", "single", 6,
    "Classification des saignements utérins anormaux en causes structurelles et non structurelles ?",
    ["PALM-COEIN"],
    ["FIGO", "Polype", "Coagulopathie"],
    "Classification",
    "Classification FIGO PALM-COEIN des saignements utérins anormaux : causes structurelles (Polype, Adénomyose, Léiomyome, Malignité) et non structurelles (Coagulopathie, Ovulatoire, Endomètre, Iatrogène, Non classée) ; toujours éliminer une grossesse en période d’activité génitale.",
    FIGO, saisie=unique("+PALM-COEIN", "TNM", "BI-RADS", "Classification de Lugano")))
C(Carte("hgen-s-cau2", "043-02", "etiologies", "Activité génitale", "single", 5,
    "Saignement génital chez une femme en période d’activité génitale : premier examen ?",
    ["Dosage des hCG"],
    ["Grossesse", "Fausse couche", "GEU"],
    "Démarche",
    "En période d’activité génitale, tout saignement génital impose d’éliminer une grossesse (hCG) : fausse couche, grossesse extra-utérine ; puis causes organiques et fonctionnelles.",
    CNGOF, saisie=unique("+Dosage des hCG", "Hystéroscopie", "Biopsie d’endomètre", "IRM pelvienne")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("hgen-e-oep1", "043-09", "medicaments", "Hémorragie : traitement hormonal", "single", 5,
    "Ménorragie abondante sans lésion organique, sans contre-indication : traitement hormonal d’urgence ?",
    ["Œstroprogestatif à forte dose"],
    ["Hémostase", "Endomètre", "Court"],
    "Hormonothérapie",
    "Hémorragie génitale abondante fonctionnelle : acide tranexamique, progestatifs ou œstroprogestatifs à forte dose ; curetage hémostatique rarement nécessaire, transfusion selon tolérance.",
    CNGOF, saisie=unique("+Œstroprogestatif à forte dose", "Androgène", "Analogue de la GnRH", "Clomifène")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("hgen-d-adeno1", "043-08", "prises-en-charge", "Traitement radical de l’adénomyose", "single", 4,
    "Adénomyose invalidante, projet parental achevé : traitement radical ?",
    ["Hystérectomie"],
    ["Définitif", "Utérus"],
    "Radical",
    "Adénomyose (endomètre dans le myomètre, utérus augmenté, ménorragies, dysménorrhée) : traitement médical d’abord (DIU au lévonorgestrel, progestatifs, œstroprogestatif en continu, analogues de la GnRH) ; le traitement conservateur chirurgical est difficile ; l’hystérectomie est le seul traitement radical quand le projet parental est achevé.",
    CNGOF, saisie=unique("+Hystérectomie", "Myomectomie par cœlioscopie", "Endométrectomie isolée", "Embolisation des artères ovariennes")))
C(Carte("hgen-d-adeno2", "043-08", "maladies", "Adénomyose : définition", "single", 4,
    "Présence d’endomètre au sein du myomètre : nom ?",
    ["Adénomyose"],
    ["Myomètre", "Ménorragies"],
    "Dedans",
    "Adénomyose : présence d’endomètre dans le myomètre, utérus globalement augmenté de volume, ménorragies et dysménorrhée. Diagnostic par échographie et IRM.",
    CNGOF, saisie=unique("+Adénomyose", "Endométriose péritonéale", "Fibrome interstitiel", "Hyperplasie endométriale")))
C(Carte("hgen-d-img1", "043-05", "imagerie", "Hystérosonographie", "single", 4,
    "Échographie avec injection de sérum dans la cavité utérine : nom ?",
    ["Hystérosonographie"],
    ["Cavité", "Contraste liquide"],
    "Sérum",
    "Hémorragie génitale : échographie pelvienne en première intention ; hystérosonographie (sérum dans la cavité) pour une lésion endocavitaire (polype, myome sous-muqueux) ; hystéroscopie avec biopsie ; IRM pour l’adénomyose et le bilan d’extension d’un cancer.",
    COLL, saisie=unique("+Hystérosonographie", "Hystérosalpingographie", "Hystéroscopie diagnostique", "Échographie Doppler")))
C(Carte("hgen-d-img2", "043-05", "imagerie", "Métrorragies post-ménopausiques", "single", 5,
    "Métrorragies post-ménopausiques : cancer à éliminer en priorité ?",
    ["Cancer de l’endomètre"],
    ["Épaisseur", "Biopsie"],
    "Ménopause",
    "Métrorragies post-ménopausiques : éliminer un cancer de l’endomètre (échographie : épaisseur > 4 mm sans traitement hormonal anormale, puis biopsie ou hystéroscopie). IRM pour le bilan d’extension.",
    COLL, saisie=unique("+Cancer de l’endomètre", "Cancer de l’ovaire", "Cancer du col", "Cancer de la vulve")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("myo-m-trt1", "043-07", "prises-en-charge", "Traitement des myomes", "match", 5,
    "Myomes symptomatiques : associer situation et traitement",
    ["Associer"],
    ["Ménorragies", "Fertilité"],
    "Traitements",
    "Traitement médical des ménorragies : acide tranexamique, DIU au lévonorgestrel si cavité non déformée ; analogues de la GnRH en préopératoire (correction de l’anémie, réduction du volume) ; l’ulipristal acétate 5 mg est restreint (hépatotoxicité). Chirurgie : myomectomie si désir de grossesse, hystérectomie sinon ; embolisation des artères utérines en alternative.",
    CNGOF, saisie=appariement(("Cavité non déformée", "DIU au lévonorgestrel"), ("Avant chirurgie", "Analogue de la GnRH"), ("Désir de grossesse", "Myomectomie"), ("Refus de chirurgie", "Embolisation"))))
C(Carte("myo-m-trt2", "043-07", "medicaments", "Ulipristal et myomes", "single", 5,
    "Ulipristal acétate 5 mg : risque ayant restreint son usage ?",
    ["Hépatique"],
    ["Transaminases", "EMA"],
    "Risque",
    "L’ulipristal acétate 5 mg a vu son usage restreint (EMA) après des atteintes hépatiques graves.",
    EMA, saisie=unique("+Hépatique", "Thromboembolique veineux", "Cardiaque rythmique", "Rénal")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("hgen-r-figo1", "043-03", "etiologies", "PALM-COEIN", "match", 5,
    "Saignements utérins anormaux : associer lettre PALM-COEIN et cause",
    ["Associer"],
    ["FIGO", "Structurel"],
    "Classification",
    "Classification FIGO : causes structurelles PALM (polype, adénomyose, léiomyome, malignité) ; non structurelles COEIN (coagulopathie, dysfonction ovulatoire avec carence en progestérone, endomètre, iatrogène, non classée).",
    FIGO, saisie=appariement(("L", "Léiomyome"), ("O", "Dysfonction ovulatoire"), ("C", "Coagulopathie"), ("M", "Malignité"), ("I", "Iatrogène"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("hgen-i-pre1", "043-06", "imagerie", "Saignement post-ménopausique : prélèvements", "multiple", 4,
    "Métrorragies post-ménopausiques : place des prélèvements ?",
    ["Échographie pelvienne d’abord", "Hystéroscopie avec biopsies dirigées", "Biopsie d’endomètre à la pipette"],
    ["Endomètre", "Cancer"],
    "Prélèvements",
    "Métrorragies post-ménopausiques : échographie (épaisseur endométriale), biopsie d’endomètre à la pipette, hystéroscopie diagnostique avec biopsies dirigées (lésions endocavitaires), curetage si lésion focale. Avant la ménopause : biopsie après 45 ans ou avant 45 ans avec facteurs de risque (obésité, anovulation chronique). Le frottis est un outil de dépistage du cancer du col chez une femme asymptomatique, pas du cancer de l’endomètre.",
    CNGOF, saisie=multiple("+Échographie pelvienne d’abord", "+Hystéroscopie avec biopsies dirigées", "+Biopsie d’endomètre à la pipette", "Frottis cervical pour l’endomètre", "Dosage du CA 125")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("hgen-c-eti1", "043-02", "etiologies", "Hémorragie génitale selon l’âge", "match", 3,
    "Terrain et cause d’hémorragie génitale à évoquer : appariez.",
    ["Appariement"],
    ["Saignement", "Âge"],
    "Étiologies",
    "Femme en activité génitale : éliminer une grossesse (GEU, fausse couche), puis causes organiques (fibrome, polype). Post-ménopause : cancer de l’endomètre jusqu’à preuve du contraire. Saignement post-coïtal : col (cancer, ectropion). Adolescente : trouble de l’hémostase (Willebrand). Femme sous traitement hormonal : saignement fonctionnel.",
    CNGOF, saisie=appariement(("Post-ménopause", "Cancer de l’endomètre"), ("Saignement post-coïtal", "Lésion du col"), ("Adolescente", "Trouble de l’hémostase"), ("Activité génitale", "Grossesse"))))
C(Carte("hgen-c-eti2", "043-02", "etiologies", "Ménorragies de l’adolescente", "unique", 3,
    "Ménorragies dès les premières règles : cause à rechercher ?",
    ["Maladie de Willebrand"],
    ["Adolescente", "Hémostase"],
    "Étiologie",
    "Des ménorragies dès la ménarche font rechercher un trouble de l’hémostase, en premier lieu la maladie de Willebrand.",
    CNGOF, saisie=unique("+Maladie de Willebrand", "Fibrome utérin sous-muqueux", "Cancer du col", "Endométriose")))
C(Carte("hgen-c-eti3", "043-02", "etiologies", "Hémorragie génitale : démarche", "order", 3,
    "Femme en activité génitale qui saigne : ordre d’élimination ?",
    ["Grossesse", "Causes organiques", "Causes fonctionnelles"],
    ["Saignement", "Démarche"],
    "Démarche",
    "Toujours éliminer une grossesse en période d’activité génitale, puis rechercher une cause organique (fibrome, polype, cancer, trouble de l’hémostase), enfin une cause fonctionnelle (diagnostic d’élimination).",
    CNGOF, saisie=ordre("Grossesse", "Causes organiques", "Causes fonctionnelles")))
C(Carte("hgen-c-eti4", "043-02", "etiologies", "Causes iatrogènes de saignement", "multiple", 2,
    "Saignements génitaux : causes iatrogènes ?",
    ["Anticoagulants", "Traitement hormonal", "DIU au cuivre"],
    ["Médicaments", "Saignement"],
    "Iatrogénie",
    "Anticoagulants, traitement hormonal (pilule, progestatifs, traitement de la ménopause, tamoxifène) et DIU au cuivre sont des causes iatrogènes de saignements génitaux.",
    CNGOF, saisie=multiple("+Anticoagulants", "+Traitement hormonal", "+DIU au cuivre", "Paracétamol", "Vitamine D")))

# --- couverture 2026-12 (vague 26) ---

# --- couverture 2026-12 (vague 27) ---
C(Carte("hgen-s2-pec1", "043-09", "prises-en-charge", "Hémorragie génitale : prise en charge", "truefalse", 3,
    "Hémorragie génitale fonctionnelle abondante : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Utérus", "Saignement"],
    "Traitement",
    "Hémorragie génitale abondante fonctionnelle : traitement médical d’abord (acide tranexamique, progestatifs, œstroprogestatifs), fer, transfusion si mal tolérée ; curetage hémostatique rarement nécessaire, hystérectomie d’hémostase exceptionnelle. Cause organique (polype, myome sous-muqueux) : chirurgie hystéroscopique.",
    CNGOF, saisie=vrai_faux("V Traitement médical d’abord | Hystérectomie d’emblée", "V Myome sous-muqueux : hystéroscopie | Myome sous-muqueux : abstention", "V Acide tranexamique possible | Acide tranexamique contre-indiqué")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("hgen-u2-adm1", "043-08", "prises-en-charge", "Traitement de l’adénomyose", "truefalse", 3,
    "Adénomyose et son traitement : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Myomètre", "Ménorragies"],
    "Endomètre ectopique",
    "Adénomyose : présence d’endomètre dans le myomètre, utérus globalement augmenté de volume, ménorragies et dysménorrhée. Traitement médical d’abord : DIU au lévonorgestrel, progestatifs, contraception œstroprogestative en continu, agonistes de la GnRH. Traitement chirurgical conservateur difficile ; l’hystérectomie est le traitement radical si le désir de grossesse est accompli.",
    CNGOF, saisie=vrai_faux("V DIU au lévonorgestrel en première ligne | Hystérectomie en première ligne", "V Chirurgie conservatrice difficile | Exérèse localisée simple comme un myome", "V Utérus globalement augmenté | Utérus de taille normale")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("hgen-a3-hem1", "043-04", "biologie", "Hémorragie génitale : examens", "multiple", 2,
    "Hémorragie génitale abondante : premiers examens biologiques ?",
    ["βhCG", "NFS", "Groupe-rhésus-RAI"],
    ["Saignement", "Femme"],
    "Bilan",
    "Premiers examens : βhCG systématique en période d’activité génitale (GEU), NFS, groupe-rhésus-RAI, ferritine ; bilan d’hémostase (Willebrand) si antécédents hémorragiques ou ménorragies depuis la ménarche.",
    CNGOF, saisie=multiple("+βhCG", "+NFS", "+Groupe-rhésus-RAI", "CA-125", "Prolactine")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("hgen-d3-ade1", "043-08", "medicaments", "Adénomyose : traitement", "multiple", 3,
    "Adénomyose symptomatique : traitements possibles ?",
    ["DIU au lévonorgestrel", "Acide tranexamique", "Œstroprogestatif en continu"],
    ["Utérus", "Saignement"],
    "Traitements",
    "Adénomyose : présence d’endomètre dans le myomètre, donne ménorragies et dysménorrhée ; traitement médical d’abord : DIU au lévonorgestrel, contraception œstroprogestative en continu, progestatifs, acide tranexamique et AINS pendant les règles, agonistes de la GnRH ; endométrectomie pour les formes superficielles, hystérectomie en dernier recours si projet parental achevé.",
    CNGOF, saisie=multiple("+DIU au lévonorgestrel", "+Acide tranexamique", "+Œstroprogestatif en continu", "Myomectomie", "Œstrogènes seuls")))
C(Carte("hgen-d3-grave1", "043-09", "prises-en-charge", "Hémorragie génitale grave", "multiple", 2,
    "Hémorragie génitale abondante fonctionnelle : prise en charge ?",
    ["Acide tranexamique", "Évaluation de la tolérance", "Transfusion si mal tolérée"],
    ["Saignement", "Urgence"],
    "Prise en charge",
    "Hémorragie génitale abondante fonctionnelle : évaluation de la tolérance, voie veineuse, NFS, hémostase, groupe, transfusion si mal tolérée ; acide tranexamique, œstrogènes à forte dose ou œstroprogestatifs ; curetage hémostatique rarement nécessaire ; hémorragie grave : prise en charge en urgence, transfusion si besoin.",
    FIGO, saisie=multiple("+Acide tranexamique", "+Évaluation de la tolérance", "+Transfusion si mal tolérée", "Curetage hémostatique en première intention", "AINS à forte dose prolongés seuls")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("hgen-e3-myo1", "043-07", "prises-en-charge", "Myomes : traitement", "match", 2,
    "Situation de myome et traitement : appariez.",
    ["Appariement"],
    ["Utérus", "Fibrome"],
    "Traitements",
    "Myomes : asymptomatiques : abstention ; sous-muqueux type 0-1 avec ménorragies : résection hystéroscopique ; interstitiels ou sous-séreux symptomatiques avec désir de grossesse : myomectomie ; sans désir de grossesse : embolisation des artères utérines ou hystérectomie ; traitement médical : analogues de la GnRH avant chirurgie (anémie), acide tranexamique, progestatifs.",
    CNGOF, saisie=appariement(("Myome asymptomatique", "Abstention"), ("Sous-muqueux type 0 avec ménorragies", "Résection hystéroscopique"), ("Symptomatique avec désir de grossesse", "Myomectomie"), ("Avant chirurgie avec anémie", "Analogue de la GnRH"))))

# --- couverture 2026-12 (vague 39) ---
C(Carte("hgen-g3-ferr1", "043-04", "biologie", "Hémorragie génitale : carence martiale", "unique", 1,
    "Ménorragies chroniques : dosage évaluant les réserves en fer ?",
    ["Ferritine"],
    ["Saignement", "Fer"],
    "Fer",
    "Hémorragie génitale : β-hCG (grossesse), NFS (anémie microcytaire), ferritine (carence martiale), groupe et RAI si abondante, bilan d’hémostase (Willebrand si ménorragies dès la ménarche), TSH selon le contexte.",
    COLL, saisie=unique("+Ferritine", "Fer sérique isolé", "Haptoglobine", "Bilirubine libre")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("hgen-i3-adeno1", "043-08", "prises-en-charge", "Adénomyose : traitement", "truefalse", 2,
    "Adénomyose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Utérus", "Règles"],
    "Traitement",
    "Adénomyose : présence d’endomètre dans le myomètre, donne ménorragies et dysménorrhée ; diagnostic par échographie (IRM) ; traitement médical d’abord (AINS pendant les règles, progestatifs, DIU au lévonorgestrel) ; endométrectomie pour les formes superficielles ; l’hystérectomie est le seul traitement radical quand le projet parental est achevé.",
    CNGOF, saisie=vrai_faux("V Endomètre dans le myomètre | Endomètre dans le péritoine", "V Traitement médical d’abord | Chirurgie d’emblée", "F Hystérectomie en première intention chez la jeune femme | Hystérectomie si projet parental achevé")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("hgen-s3-hcg1", "043-04", "biologie", "Hémorragie génitale : dosage systématique", "unique", 2,
    "Hémorragie génitale en période d’activité génitale : dosage systématique ?",
    ["hCG"],
    ["Saignement", "Grossesse"],
    "Femme en âge de procréer",
    "Premiers examens devant une hémorragie génitale : hCG, systématique en période d’activité génitale ; NFS-plaquettes et ferritine ; groupe-Rhésus-RAI si saignement abondant ; des antécédents hémorragiques font rechercher un trouble de l’hémostase (maladie de Willebrand chez l’adolescente).",
    CNGOF, saisie=unique("+hCG", "Ferritine", "TSH", "Prolactine")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("hgen-t3-spe1", "043-02", "signes", "Saignement génital : examen", "unique", 2,
    "Saignement génital : examen clinique indispensable pour en préciser l’origine ?",
    ["Mise en place du spéculum"],
    ["Utérus", "Saignement"],
    "Examen",
    "Hémorragie génitale : éliminer d’abord une grossesse, puis rechercher une cause organique (polype, fibrome, cancer, infection), enfin une cause fonctionnelle ; examen au spéculum (origine cervicale ou endo-utérine) et toucher vaginal ; des ménorragies dès la ménarche font rechercher un trouble de l’hémostase.",
    CNGOF, saisie=unique("+Mise en place du spéculum", "Échographie abdominale seule", "Toucher rectal", "Palpation mammaire")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("hgen-ov1-surv", "043-07", "prises-en-charge", "Myome asymptomatique", "unique", 3,
    "Myome utérin asymptomatique de 3 cm découvert fortuitement : conduite ?",
    ["Surveillance simple"],
    ["Pas de traitement", "Asymptomatique"],
    "Indication thérapeutique",
    "Myome utérin : pas de traitement s’il est asymptomatique, sauf cas particuliers (myome sous-muqueux et désir de grossesse) ; traitement seulement en cas de symptômes (ménorragies, douleurs, compression) : médical (acide tranexamique, progestatifs, agonistes de la GnRH en préopératoire), chirurgical (myomectomie, hystérectomie) ou embolisation.",
    CNGOF, saisie=unique("+Surveillance simple", "Myomectomie", "Hystérectomie", "Progestatif")))

# --- questions nouvelles v69 ---
C(Carte("v69-043-01", "043-03", "etiologies", "Saignement de la préménopause", "unique", 5,
    "Vers 48 ans, cycles longs puis règles abondantes, utérus normal : quelle cause ?",
    ["Anovulation"],
    ["Bilan d’imagerie normal", "Progestérone insuffisante"],
    "Origine hormonale",
    "En préménopause, l’absence d’ovulation prive l’endomètre de progestérone : il s’épaissit sous œstrogènes puis saigne. C’est une cause fonctionnelle, retenue après avoir éliminé une lésion.",
    ("Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms and classification of causes. Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666"), saisie=unique("+Anovulation", "Adénomyose", "Polype endométrial", "Myome sous-muqueux")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-043-01", "043-03", "etiologies", "Hémorragie génitale", "unique", 5,
    "Ménorragies et dysménorrhée secondaire après 40 ans, utérus globuleux : cause bénigne ?",
    ["Adénomyose"],
    ["Glandes dans le myomètre", "IRM évocatrice"],
    "Étiologie",
    "L’adénomyose associe ménorragies, douleurs et utérus augmenté de volume et sensible ; échographie ou IRM.",
    ("Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms and classification of causes. Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666"), saisie=unique("+Adénomyose", "Atrophie endométriale", "Kyste ovarien", "Cervicite")))
C(Carte("v70-043-02", "043-05", "imagerie", "Hémorragie génitale", "unique", 5,
    "Myome saignant : quel type est vu et retiré par hystéroscopie ?",
    ["Sous-muqueux"],
    ["Déforme la cavité", "Ménorragies"],
    "Imagerie",
    "Les myomes sous-muqueux (FIGO 0-2) déforment la cavité et saignent ; ils se résèquent par hystéroscopie.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 43", "https://www.cngof.fr"), saisie=unique("+Sous-muqueux", "Sous-séreux", "Pédiculé externe", "Intraligamentaire")))
C(Carte("v70-043-03", "043-05", "imagerie", "Hémorragie génitale", "unique", 5,
    "Myome de l’utérus à l’échographie : aspect typique ?",
    ["Masse hypoéchogène ronde"],
    ["Contours nets", "Cône d’ombre"],
    "Imagerie",
    "Le myome est un nodule solide hypoéchogène bien limité, à vascularisation périphérique.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 43", "https://www.cngof.fr"), saisie=unique("+Masse hypoéchogène ronde", "Image kystique pure", "Flocons de neige", "Masse hyperéchogène étoilée")))
C(Carte("v70-043-04", "043-05", "prises-en-charge", "Hémorragie génitale", "unique", 5,
    "Métrorragies après la ménopause, muqueuse utérine épaisse : comment affirmer le diagnostic ?",
    ["Biopsie d’endomètre"],
    ["Hystéroscopie associée", "Cancer à éliminer"],
    "Prise en charge",
    "L’épaisseur endométriale > 4 mm impose une preuve histologique, par biopsie à la pipelle ou hystéroscopie-curetage.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 43", "https://www.cngof.fr"), saisie=unique("+Biopsie d’endomètre", "Frottis cervical", "Dosage de l’œstradiol", "IRM seule")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-043-05", "043-03", "etiologies", "Hémorragies génitales", "unique", 4,
    "Ménorragies fonctionnelles : par quel moyen les affirme-t-on ?",
    ["Élimination des causes organiques"],
    ["Échographie normale", "Adolescence, périménopause"],
    "Étiologie",
    "Diagnostic d’élimination : échographie, bilan d’hémostase, hCG.",
    ("Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms and classification of causes. Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666"), saisie=unique("+Élimination des causes organiques", "Normalité du frottis cervical", "Dosage de FSH", "Test aux progestatifs")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-043-06", "043-01", "signes", "Hémorragie génitale", "unique", 3,
    "Saignement déclenché par les rapports sexuels : quelle origine rechercher ?",
    ["Col de l’utérus"],
    ["Contact", "Spéculum"],
    "Sémiologie",
    "Des métrorragies provoquées évoquent une cervicite, un ectropion ou un cancer du col.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Col de l’utérus", "Ovaire", "Trompe", "Muqueuse vésicale")))
C(Carte("v70-043-07", "043-01", "signes", "Hémorragie génitale", "unique", 4,
    "Règles trop abondantes et prolongées : d’où vient le saignement ?",
    ["Corps de l’utérus"],
    ["Ménorragies", "Caillots"],
    "Sémiologie",
    "Les ménorragies viennent de la cavité : myome, polype, adénomyose, trouble de l’hémostase.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Corps de l’utérus", "Col de l’utérus", "Glande de Bartholin", "Urètre")))
C(Carte("v70-043-08", "043-06", "imagerie", "Saignement post-ménopausique", "unique", 6,
    "Saignement après la ménopause, endomètre à 2 mm : quelle cause probable ?",
    ["Atrophie"],
    ["Muqueuse très fine", "Carence en œstrogènes"],
    "Imagerie",
    "Sous 4 mm, un cancer de l’endomètre est très improbable ; biopsie seulement si récidive.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Atrophie", "Cancer de l’endomètre", "Hyperplasie", "Myome sous-muqueux")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-043-09", "043-03", "methodologie", "Hémorragie génitale", "unique", 5,
    "PALM-COEIN : que désigne la lettre P ?",
    ["Polype"],
    ["Causes structurelles", "Classification FIGO"],
    "Méthode",
    "PALM regroupe les lésions visibles, COEIN les autres.",
    ("Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms and classification of causes. Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666"), saisie=unique("+Polype", "Placenta", "Prolactine", "Papillomavirus")))
C(Carte("v70-043-10", "043-03", "scores", "Ménorragies", "unique", 6,
    "Score de Higham : à partir de combien les règles sont-elles trop abondantes ?",
    ["100"],
    ["Protections comptées", "Auto-questionnaire"],
    "Seuil",
    "Il compte protections et caillots selon leur imbibition.",
    ("Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms and classification of causes. Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666"), saisie=unique("+100", "10", "30", "500")))
C(Carte("v70-043-11", "043-05", "imagerie", "Imagerie pelvienne", "unique", 6,
    "Mesure de l’endomètre avant la ménopause : quel moment du cycle ?",
    ["Juste après les règles"],
    ["Muqueuse fine", "Polypes mieux vus"],
    "Imagerie",
    "En fin de cycle, l’épaisseur physiologique masque les lésions.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 43", "https://www.cngof.fr"), saisie=unique("+Juste après les règles", "Juste avant les règles", "À l’ovulation", "Peu importe")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-043-12", "043-01", "signes", "Hémorragie génitale", "unique", 7,
    "Femme jeune qui saigne : quelle origine urinaire ou digestive écarter ?",
    ["Hématurie et rectorragie"],
    ["Sang vu sur le papier", "Spéculum"],
    "Sémiologie",
    "Interroger sur le moment : miction, selle ou permanent.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Hématurie et rectorragie", "Glycosurie et stéatorrhée", "Otorragie et épistaxis", "Hémoptysie et hématémèse")))
C(Carte("v70-043-13", "043-03", "methodologie", "Hémorragie génitale", "unique", 7,
    "COEIN : quelle cause de saignement désigne la lettre E ?",
    ["Endométriale"],
    ["Trouble local de l’hémostase", "Diagnostic d’élimination"],
    "Méthode",
    "C : coagulopathie ; O : ovulatoire ; I : iatrogène ; N : non classée.",
    ("Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms and classification of causes. Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666"), saisie=unique("+Endométriale", "Ectopique", "Endocrinienne", "Embolique")))
C(Carte("v70-043-14", "043-04", "biologie", "Hémorragie génitale", "unique", 6,
    "Ménorragies, hémoglobine normale : que peut révéler la ferritine ?",
    ["Carence sans anémie"],
    ["Fatigue", "Stade précoce"],
    "Biologie",
    "Traiter dès ce stade.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Carence sans anémie", "Hémophilie", "Fibrome", "Hypothyroïdie")))
C(Carte("v70-043-15", "043-05", "imagerie", "Hémorragie génitale", "unique", 8,
    "Saignement après curetage, zone très vascularisée au Doppler : quelle lésion ?",
    ["Malformation artérioveineuse"],
    ["Flux turbulent", "Curetage dangereux"],
    "Imagerie",
    "Embolisation si elle persiste.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 43", "https://www.cngof.fr"), saisie=unique("+Malformation artérioveineuse", "Polype", "Adénomyose", "Endométrite")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-043-16", "043-09", "medicaments", "Hémorragie génitale", "unique", 7,
    "Ménorragies chroniques sans lésion : quel dispositif au long cours ?",
    ["DIU au lévonorgestrel"],
    ["Réduit le flux de 80 à 90 %", "Cinq ans ou plus"],
    "Traitement",
    "Alternative à l’endométrectomie.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+DIU au lévonorgestrel", "DIU au cuivre", "Anneau de silicone vide", "Diaphragme")))
C(Carte("v71-043-01", "043-03", "maladies", "L’endomètre dans le muscle", "unique", 1,
    "Endomètre dans le myomètre après 40 ans : quelle maladie ?",
    ["Adénomyose"],
    ["Utérus globuleux", "Dysménorrhée secondaire"],
    "Maladie",
    "L’IRM montre une zone jonctionnelle épaissie.",
    ("Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms and classification of causes. Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666"), saisie=unique("+Adénomyose", "Endométrite", "Léiomyome", "Hyperplasie simple")))
C(Carte("v71-043-02", "043-03", "maladies", "Une masse sur un pied", "unique", 1,
    "Lésion molle et pédiculée de la cavité utérine qui saigne : laquelle ?",
    ["Polype"],
    ["Hystéroscopie", "Centré par un vaisseau"],
    "Lésion",
    "On le retire sous hystéroscopie.",
    ("Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms and classification of causes. Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666"), saisie=unique("+Polype", "Kyste", "Fibrome sous-séreux", "Synéchie")))
C(Carte("v71-043-03", "043-03", "seuils", "Compter les tampons", "unique", 1,
    "Tampons et serviettes comptés : quel score marque des règles hémorragiques ?",
    ["100"],
    ["Score de Higham", "Environ 80 mL de sang"],
    "Score",
    "Il correspond à plus de 80 mL perdus.",
    ("Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms and classification of causes. Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666"), saisie=unique("+100", "10", "30", "500")))
C(Carte("v71-043-04", "043-03", "mecanismes", "Hémostase locale défaillante", "unique", 3,
    "Ménorragies, bilan normal, cycles réguliers : quelle cause du COEIN ?",
    ["Endométriale"],
    ["Acide tranexamique", "Diagnostic d’élimination"],
    "Cause",
    "C’est un défaut local d’hémostase.",
    ("Munro MG et al. The two FIGO systems for normal and abnormal uterine bleeding symptoms and classification of causes. Int J Gynaecol Obstet 2018;143:393-408", "https://doi.org/10.1002/ijgo.12666"), saisie=unique("+Endométriale", "Coagulopathique", "Ovulatoire", "Iatrogène")))
C(Carte("v71-043-05", "043-05", "imagerie", "Entrer dans la cavité", "unique", 1,
    "Quel examen retire un polype de l’endomètre sous contrôle de la vue ?",
    ["Hystéroscopie"],
    ["Optique fine", "Ambulatoire"],
    "Examen",
    "Elle permet aussi de biopsier.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 43", "https://www.cngof.fr"), saisie=unique("+Hystéroscopie", "Hystérosalpingographie", "Laparoscopie", "Cystoscopie")))
C(Carte("v71-043-06", "043-05", "imagerie", "La sonde d’abord", "unique", 1,
    "Métrorragies : quel examen d’imagerie, sus-pubien puis endovaginal ?",
    ["Échographie pelvienne"],
    ["Sans irradiation", "Mesure de l’endomètre"],
    "Imagerie",
    "Elle mesure l’endomètre et cherche fibromes et polypes.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 43", "https://www.cngof.fr"), saisie=unique("+Échographie pelvienne", "Scanner abdominal injecté", "Radiographie du bassin", "Scintigraphie")))
C(Carte("v71-043-07", "043-05", "imagerie", "Le fibrome qui pousse dans la cavité", "unique", 2,
    "Quel type de fibrome gêne l’implantation de l’embryon ?",
    ["Sous-muqueux"],
    ["Infertilité", "Résection par voie naturelle"],
    "Type",
    "Il est aussi le plus gênant pour la fertilité.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 43", "https://www.cngof.fr"), saisie=unique("+Sous-muqueux", "Sous-séreux pédiculé", "Intramural fundique", "Cervical")))
C(Carte("v71-043-08", "043-05", "seuils", "Une ligne trop épaisse", "unique", 1,
    "Quelle épaisseur rassure ou inquiète après la ménopause ?",
    ["> 4 mm"],
    ["Métrorragies", "Cancer à écarter"],
    "Seuil",
    "Un endomètre plus fin rend le cancer très improbable.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 43", "https://www.cngof.fr"), saisie=unique("+> 4 mm", "> 12 mm", "> 18 mm", "> 1 mm")))
C(Carte("v71-043-09", "043-05", "complications", "Un nid de vaisseaux", "unique", 3,
    "Métrorragies cataclysmiques après une fausse couche aspirée : quelle lésion vasculaire ?",
    ["Malformation artérioveineuse"],
    ["Vitesses élevées au Doppler", "Embolisation"],
    "Lésion",
    "Un curetage serait dangereux.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 43", "https://www.cngof.fr"), saisie=unique("+Malformation artérioveineuse", "Hémangiome du foie", "Varices pelviennes", "Dissection")))
C(Carte("v71-043-10", "043-07", "medicaments", "Un médicament sous surveillance", "unique", 2,
    "Ulipristal contre les fibromes : quel bilan sanguin surveiller, pour quel risque ?",
    ["Hépatique"],
    ["Greffes rapportées", "Transaminases mensuelles"],
    "Organe exposé",
    "Des greffes ont été rapportées.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Hépatique", "Rénal", "Cardiaque", "Hématologique")))
C(Carte("v71-043-11", "043-07", "prises-en-charge", "Une découverte sans conséquence", "unique", 1,
    "Fibrome de petite taille trouvé par hasard : quelle prise en charge ?",
    ["Surveillance simple"],
    ["Aucun symptôme", "Pas de traitement"],
    "Conduite",
    "Aucun traitement n’est justifié sans symptôme.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Surveillance simple", "Hystérectomie", "Embolisation", "Analogue de la GnRH")))
C(Carte("v71-043-12", "043-04", "biologie", "Des règles depuis toujours abondantes", "unique", 2,
    "Règles hémorragiques dès la ménarche : quel bilan demander avec la NFS ?",
    ["Bilan d’hémostase"],
    ["TCA, TP, facteur VIII", "Antécédents familiaux"],
    "Bilan",
    "Il comprend le dosage du facteur VIII.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Bilan d’hémostase", "Bilan thyroïdien complet", "Bilan lipidique", "Bilan hépatique")))
C(Carte("v71-043-13", "043-04", "maladies", "Une affaire de famille", "unique", 1,
    "Règles abondantes, ecchymoses faciles, mère atteinte : quelle maladie de l’hémostase ?",
    ["Maladie de Willebrand"],
    ["Transmission dominante", "Desmopressine"],
    "Maladie",
    "La desmopressine est souvent efficace.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Maladie de Willebrand", "Déficit en protéine C", "Hémophilie A", "Maladie de Rendu-Osler")))
C(Carte("v71-043-14", "043-04", "biologie", "Les réserves d’abord", "unique", 1,
    "Règles abondantes : quel dosage s’effondre avant l’hémoglobine ?",
    ["Ferritine"],
    ["Reflet des stocks", "Faussée par l’inflammation"],
    "Dosage",
    "L’inflammation l’élève faussement.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Ferritine", "Vitamine B12", "Haptoglobine", "Transferrine")))
C(Carte("v71-043-15", "043-04", "biologie", "Avant que la NFS ne bouge", "unique", 2,
    "Ferritine basse, NFS normale chez une femme réglée : quelle situation ?",
    ["Carence sans anémie"],
    ["Fatigue", "Fer oral utile"],
    "Situation",
    "Un traitement par fer améliore la fatigue.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Carence sans anémie", "Thalassémie mineure", "Surcharge martiale", "Inflammation chronique")))
C(Carte("v71-043-16", "043-02", "scores", "Neuf lettres pour classer", "unique", 2,
    "Polype, adénomyose, léiomyome d’un côté, coagulation, ovulation de l’autre : quel acronyme ?",
    ["PALM-COEIN"],
    ["FIGO", "Utérus lésé ou non"],
    "Classification",
    "La FIGO l’a établie en 2011.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+PALM-COEIN", "BI-RADS", "RIFLE", "POP-Q")))
C(Carte("v71-043-17", "043-02", "biologie", "Une question avant toutes les autres", "unique", 1,
    "Métrorragies à 30 ans, même sous pilule : que faire en premier au laboratoire ?",
    ["Dosage des hCG"],
    ["GEU, fausse couche", "Même sous contraception"],
    "Examen",
    "La contraception ne dispense pas de ce test.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Dosage des hCG", "FSH et LH", "Ferritine", "CA 125")))
C(Carte("v71-043-18", "043-02", "etiologies", "Depuis les toutes premières règles", "unique", 1,
    "Règles hémorragiques à 12 ans, gingivorragies, père qui saigne aussi : quelle cause ?",
    ["Maladie de Willebrand"],
    ["Dominant autosomique", "Temps d’occlusion allongé"],
    "Maladie",
    "C’est la plus fréquente des maladies hémorragiques constitutionnelles.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Maladie de Willebrand", "Fibrome utérin", "Endométriose", "Hypothyroïdie")))
C(Carte("v71-043-19", "043-02", "signes", "Voir d’où vient le sang", "unique", 1,
    "Vagin, col ou cavité utérine : comment reconnaître la source d’un saignement ?",
    ["Examen au spéculum"],
    ["Col visualisé", "Frottis possible dans le même temps"],
    "Examen",
    "Il montre aussi un col suspect.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Examen au spéculum", "Bandelette urinaire", "Palpation du foie", "Toucher rectal")))
C(Carte("v71-043-20", "043-09", "medicaments", "Cinq ans de tranquillité", "unique", 1,
    "Règles trop abondantes depuis deux ans, utérus normal, contraception souhaitée : que poser ?",
    ["DIU au lévonorgestrel"],
    ["Endomètre atrophié", "Pertes réduites de plus de 80 %"],
    "Dispositif",
    "Il réduit les pertes de plus de 80 %.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+DIU au lévonorgestrel", "DIU au cuivre", "Pessaire", "Anneau vaginal sans hormone")))
C(Carte("v71-043-21", "043-09", "medicaments", "Arrêter le saignement ce soir", "unique", 2,
    "Règles hémorragiques, Hb à 8, échographie normale : quel hormonal en attaque ?",
    ["Œstroprogestatif à forte dose"],
    ["Éliminer grossesse et contre-indication vasculaire", "Fer associé"],
    "Traitement",
    "On élimine d’abord grossesse et contre-indication vasculaire.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Œstroprogestatif à forte dose", "DIU au cuivre", "Agoniste de la GnRH", "Clomifène")))
C(Carte("v71-043-22", "043-01", "scores", "Des dessins plutôt que des mots", "unique", 1,
    "Autoquestionnaire illustré de tampons et de serviettes : quel outil ?",
    ["Score de Higham"],
    ["Rempli pendant les règles", "Points selon l’imprégnation"],
    "Outil",
    "La patiente le remplit elle-même pendant ses règles.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Score de Higham", "Score de Bishop", "Score de Ferriman", "Score d’Apgar")))
C(Carte("v71-043-23", "043-01", "seuils", "Un total qui fait agir", "unique", 2,
    "Quel total du tableau de Higham fait demander ferritine et échographie pelvienne ?",
    ["> 100"],
    ["Carence en fer à chercher", "Fibrome ou polype"],
    "Total",
    "Au-delà, les pertes dépassent la limite normale du cycle.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+> 100", "> 10", "> 30", "> 60")))
C(Carte("v71-043-24", "043-01", "seuils", "Quand les règles débordent", "unique", 2,
    "Règles trop abondantes : quel volume perdu par cycle les définit ?",
    ["> 80 mL"],
    ["Anémie ferriprive fréquente", "Normale autour de 35"],
    "Volume",
    "Des règles normales représentent environ 35 mL.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+> 80 mL", "> 20 mL", "> 40 mL", "> 500 mL")))
C(Carte("v71-043-25", "043-01", "signes", "Le sang vient-il bien de là ?", "unique", 2,
    "Tache rouge sur la protection : quelles deux fausses métrorragies éliminer ?",
    ["Hématurie et rectorragie"],
    ["Spéculum", "Toucher anorectal et bandelette"],
    "Origines",
    "L’examen au spéculum confirme la provenance utérine.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Hématurie et rectorragie", "Épistaxis et gingivorragie", "Leucorrhée et glaire", "Hémoptysie et méléna")))
C(Carte("v71-043-26", "043-06", "prises-en-charge", "Une canule fine au cabinet", "unique", 6,
    "Muqueuse utérine épaissie après la ménopause : quel geste de consultation ?",
    ["Biopsie à la pipelle"],
    ["Sans anesthésie", "Faux négatifs"],
    "Geste",
    "Une hystéroscopie complète un résultat négatif.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Biopsie à la pipelle", "Frottis cervical", "Colposcopie", "Cœlioscopie")))
C(Carte("v71-043-27", "043-06", "mecanismes", "Sans œstrogènes", "unique", 6,
    "Carence hormonale prolongée : que devient la muqueuse utérine ?",
    ["Atrophie"],
    ["Moins de 4 mm", "Cause fréquente de saignement"],
    "Évolution",
    "C’est la première cause de saignement après 60 ans.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Atrophie", "Hyperplasie", "Décidualisation", "Ossification")))
C(Carte("v71-043-28", "043-05", "imagerie", "Quand la muqueuse est fine", "unique", 6,
    "Échographie d’une femme de 44 ans avec ménorragies : quand mesurer l’endomètre ?",
    ["Juste après les règles"],
    ["Muqueuse au plus mince", "Polype mieux visible"],
    "Moment",
    "En phase lutéale, l’épaisseur physiologique gêne.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 43", "https://www.cngof.fr"), saisie=unique("+Juste après les règles", "La veille des règles", "Au milieu du cycle", "Une semaine après l’ovulation")))
C(Carte("v71-043-29", "043-01", "signes", "Sous contraception aussi", "unique", 4,
    "Hémorragie génitale d’une femme jeune : quelle urgence écarter, même sous contraception ?",
    ["La grossesse extra-utérine"],
    ["β-hCG puis échographie", "Tolérance hémodynamique"],
    "Urgence",
    "La β-hCG se dose même si une contraception est suivie.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+La grossesse extra-utérine", "Le fibrome sous-séreux", "Le cancer de l’endomètre", "La vaginose bactérienne")))
C(Carte("v71-043-30", "043-01", "maladies", "Entre les règles", "unique", 4,
    "Saignements génitaux survenant en dehors des règles : quel terme employer ?",
    ["Métrorragies"],
    ["Sans rapport avec le cycle", "Grossesse à éliminer"],
    "Terme",
    "Les ménorragies sont des règles trop abondantes ou trop longues.",
    ("CNGOF · Ménométrorragies, recommandations 2008 ; prise en charge des myomes 2011, actualisation 2022", "https://www.cngof.fr"), saisie=unique("+Métrorragies", "Ménorragies", "Dysménorrhées", "Spanioménorrhées")))
