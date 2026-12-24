"""Item 300 · Tumeurs du col utérin et du corps utérin."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNGOF = ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr")
HAS = ("HAS · Évolution des recommandations de dépistage du cancer du col de l’utérus, 2019", "https://www.has-sante.fr")
INCA = ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr")
VAC = ("HAS · Vaccination contre les papillomavirus : élargissement du rattrapage jusqu’à 26 ans révolus, 2025", "https://www.has-sante.fr/jcms/p_3605114/")
ESGO = ("ESGO/ESTRO/ESP · Guidelines for the management of patients with endometrial carcinoma, Int J Gynecol Cancer 2021", "https://doi.org/10.1136/ijgc-2020-002230")

LOT = Lot(items=[300], theme={300: "gyn"}, icone={300: "uterus"}, etiquette={300: "Cancers de l’utérus"})
C = LOT.cartes.append

C(Carte("colu-col-epid", "300-01", "sante-publique", "Épidémiologie du cancer du col", "truefalse", 2,
    "Cancer du col en France : vrai ou faux ?",
    ["Environ 3 000 cas et 1 100 décès par an, pic vers 50 ans, incidence en baisse"],
    ["Dépistage", "Femme jeune"],
    "Épidémiologie",
    "Environ 3 000 nouveaux cas et 1 100 décès par an en France ; âge moyen au diagnostic autour de 50 ans. L’incidence et la mortalité ont baissé grâce au dépistage cytologique, mais la couverture du dépistage reste insuffisante (environ 60 %), surtout chez les femmes en situation de précarité. Il est beaucoup plus fréquent dans les pays à revenu faible.",
    INCA, saisie=vrai_faux("V Environ 3 000 cas sont diagnostiqués chaque année | Environ 30 000 cas sont diagnostiqués chaque année", "V L’incidence a baissé grâce au dépistage | L’incidence a augmenté malgré le dépistage", "F Il est plus fréquent que le cancer de l’endomètre en France | Il est moins fréquent que le cancer de l’endomètre en France", "V Le dépistage reste insuffisamment suivi | Le dépistage est suivi par la grande majorité des femmes")))
C(Carte("colu-hpv", "300-02", "mecanismes", "HPV et cofacteurs", "multi", 1,
    "Facteurs impliqués dans la carcinogenèse du col ?",
    ["HPV oncogène persistant (16, 18), tabac, immunodépression"],
    ["Clairance virale absente", "Zone de jonction"],
    "HPV",
    "Le cancer du col est causé par une infection persistante par un papillomavirus humain oncogène (HPV 16 et 18 surtout), transmis sexuellement. La plupart des infections sont éliminées en 1 à 2 ans ; la persistance mène à des lésions précancéreuses (CIN, lésions malpighiennes intraépithéliales) en 10 à 15 ans. Cofacteurs : tabac, immunodépression (VIH, greffe), multiparité, contraception orale prolongée, autres IST, précocité des rapports.",
    CNGOF, saisie=multiple("+Infection persistante par HPV 16 ou 18", "+Tabagisme", "+Immunodépression", "+Infection par le VIH", "Obésité", "Nulliparité")))
C(Carte("colu-histo", "300-03", "maladies", "Histologie du cancer du col", "single", 1,
    "Type histologique le plus fréquent du cancer du col ?",
    ["Carcinome épidermoïde"],
    ["Exocol", "Adénocarcinome en hausse"],
    "Histologie",
    "Le carcinome épidermoïde (malpighien), développé à partir de l’exocol et de la zone de jonction, représente environ 80 % des cancers du col ; l’adénocarcinome (endocol), environ 15 à 20 %, est en augmentation relative et moins bien dépisté par la cytologie.",
    INCA, saisie=unique("+Carcinome épidermoïde", "Adénocarcinome endométrioïde", "Sarcome", "Carcinome à cellules claires")))
C(Carte("colu-vaccin", "300-04", "medicaments", "Vaccination contre le HPV", "multi", 1,
    "Vaccination contre le HPV en France ?",
    ["Filles et garçons 11-14 ans, 2 doses, rattrapage, ne remplace pas le dépistage"],
    ["Âge idéal", "Nonavalent"],
    "Vaccination",
    "Vaccination recommandée chez les filles et les garçons de 11 à 14 ans (2 doses à 6 mois d’intervalle), avant les premiers rapports sexuels, avec rattrapage au-delà (3 doses à partir de 15 ans ; rattrapage étendu en 2025 jusqu’à 26 ans révolus chez toutes les femmes et tous les hommes, auparavant limité à 19 ans sauf chez les hommes ayant des relations avec des hommes). Vaccin nonavalent. Proposée au collège. Elle ne dispense pas du dépistage.",
    VAC, saisie=multiple("+Filles et garçons de 11 à 14 ans", "+Deux doses avant 15 ans", "+Avant les premiers rapports sexuels", "+Le dépistage reste nécessaire", "Réservée aux filles", "Contre-indiquée après le premier rapport")))
C(Carte("colu-depistage", "300-05", "sante-publique", "Dépistage du cancer du col", "match", 1,
    "Associe chaque tranche d’âge au test de dépistage recommandé.",
    ["25-29 ans : cytologie tous les 3 ans ; 30-65 ans : test HPV tous les 5 ans"],
    ["HAS 2019", "Dépistage organisé"],
    "Dépistage",
    "Dépistage organisé (HAS 2019) : de 25 à 29 ans, examen cytologique, deux à un an d’intervalle puis tous les 3 ans si normaux ; de 30 à 65 ans, test HPV-HR tous les 5 ans (débuté 3 ans après la dernière cytologie normale). Test HPV positif : cytologie réflexe sur le même prélèvement. Pas de dépistage avant 25 ans ; l’auto-prélèvement vaginal est proposé aux femmes non dépistées.",
    HAS, saisie=appariement(("De 25 à 29 ans", "Cytologie tous les 3 ans"), ("De 30 à 65 ans", "Test HPV tous les 5 ans"), ("Avant 25 ans", "Pas de dépistage"))))
C(Carte("colu-ancien", "300-05", "sante-publique", "Ancienne règle ou règle actuelle", "sort", 2,
    "Ancienne règle ou règle actuelle du dépistage du col ?",
    ["Ancienne : frottis tous les 3 ans de 25 à 65 ans ; actuelle : test HPV dès 30 ans"],
    ["HAS 2019", "Litige"],
    "Époque",
    "Avant 2019, le dépistage reposait sur un frottis cervico-utérin tous les 3 ans de 25 à 65 ans. Depuis la recommandation HAS de 2019 : cytologie de 25 à 29 ans, puis test HPV-HR tous les 5 ans de 30 à 65 ans, plus sensible. Les annales et sources anciennes citent parfois encore l’ancienne règle.",
    HAS, saisie=tri("Ancienne règle", "Règle actuelle", a=["Frottis tous les 3 ans jusqu’à 65 ans", "Cytologie en première intention à 40 ans"], b=["Test HPV tous les 5 ans dès 30 ans", "Cytologie réflexe si test HPV positif", "Auto-prélèvement pour les non-dépistées"])))
C(Carte("colu-hpv-pos", "300-05", "sante-publique", "Test HPV positif", "single", 2,
    "Femme de {32-60} ans, test HPV positif : examen suivant ?",
    ["Cytologie réflexe sur le même prélèvement"],
    ["Tri des femmes positives", "Colposcopie si anormale"],
    "Triage",
    "Un test HPV-HR positif est suivi d’une cytologie réflexe sur le même prélèvement : si elle est anormale (ASC-US ou plus), colposcopie ; si elle est normale, nouveau test HPV à un an. La colposcopie guide les biopsies des zones anormales après application d’acide acétique et de lugol.",
    HAS, saisie=unique("+Cytologie réflexe", "Conisation d’emblée", "Hystérectomie", "IRM pelvienne injectée")))
C(Carte("colu-col-decouverte", "300-06", "signes", "Circonstances de découverte du cancer du col", "multi", 1,
    "Circonstances de découverte d’un cancer du col ?",
    ["Dépistage, métrorragies provoquées post-coïtales, leucorrhées, douleurs"],
    ["Saignement au contact", "Forme avancée"],
    "Découverte",
    "Le cancer du col est découvert au dépistage (forme infraclinique) ou devant des métrorragies provoquées, notamment post-coïtales, des leucorrhées rosées ou malodorantes ; à un stade avancé : douleurs pelviennes, troubles urinaires ou rectaux, œdème d’un membre inférieur, insuffisance rénale par compression urétérale.",
    CNGOF, saisie=multiple("+Dépistage", "+Métrorragies post-coïtales", "+Leucorrhées rosées", "+Insuffisance rénale obstructive", "Galactorrhée", "Bouffées de chaleur")))
C(Carte("colu-col-clinique", "300-07", "signes", "Diagnostic clinique du cancer du col", "multi", 2,
    "Diagnostic clinique d’un cancer du col invasif ?",
    ["Spéculum : lésion bourgeonnante saignant au contact ; toucher : induration ; biopsie"],
    ["Bilan locorégional", "Extension latérale"],
    "Examen",
    "Au spéculum : lésion ulcéro-bourgeonnante ou infiltrante du col, friable, saignant au contact. Au toucher vaginal : col induré ; le toucher rectal apprécie l’envahissement des paramètres. Le diagnostic est histologique : biopsie de la lésion (pas de frottis sur une lésion visible). Classification FIGO.",
    CNGOF, saisie=multiple("+Lésion bourgeonnante saignant au contact", "+Biopsie de la lésion", "+Toucher rectal pour les paramètres", "Frottis sur la lésion visible pour confirmer", "Échographie pelvienne", "Dosage du CA 125 diagnostique")))
C(Carte("colu-col-irm", "300-08", "imagerie", "Bilan d’extension du cancer du col", "multi", 2,
    "Bilan d’extension d’un cancer du col invasif ?",
    ["IRM pelvienne, TEP-scanner si localement avancé, SCC"],
    ["Paramètres", "Ganglions lomboaortiques"],
    "Extension",
    "Bilan d’extension : IRM pelvienne (taille tumorale, paramètres, vagin, vessie, rectum, ganglions pelviens) ; TEP-scanner au FDG pour les formes localement avancées (ganglions lomboaortiques, métastases) ; dosage du marqueur SCC pour le suivi des carcinomes épidermoïdes. Examen sous anesthésie selon l’équipe.",
    INCA, saisie=multiple("+IRM pelvienne", "+TEP-scanner si forme avancée", "+Marqueur SCC", "Hystéroscopie diagnostique", "Mammographie", "Coloscopie")))
C(Carte("colu-endo-epid", "300-09", "sante-publique", "Épidémiologie du cancer de l’endomètre", "truefalse", 2,
    "Cancer de l’endomètre en France : vrai ou faux ?",
    ["Premier cancer gynécologique pelvien, environ 8 000 cas par an, femme ménopausée"],
    ["Bon pronostic", "Diagnostic précoce"],
    "Épidémiologie",
    "Le cancer de l’endomètre est le premier cancer gynécologique pelvien en France (environ 8 000 cas par an), touchant surtout la femme ménopausée (âge moyen autour de 68 ans). Souvent diagnostiqué tôt grâce aux métrorragies post-ménopausiques, il a un bon pronostic global. Pas de dépistage organisé, sauf syndrome de Lynch.",
    INCA, saisie=vrai_faux("V C’est le premier cancer gynécologique pelvien | C’est un cancer gynécologique rare", "V Il touche surtout la femme ménopausée | Il touche surtout la femme jeune", "F Il fait l’objet d’un dépistage organisé | Il ne fait pas l’objet d’un dépistage organisé", "V Il est souvent découvert à un stade précoce | Il est le plus souvent découvert à un stade métastatique")))
C(Carte("colu-endo-fdr", "300-10", "etiologies", "Facteurs de risque du cancer de l’endomètre", "multi", 1,
    "Facteurs de risque du cancer de l’endomètre ?",
    ["Obésité, œstrogènes sans progestatif, tamoxifène, nulliparité, Lynch, diabète"],
    ["Hyperœstrogénie", "Protecteurs"],
    "Risque",
    "Facteurs liés à une hyperœstrogénie relative : obésité (aromatisation périphérique), traitement œstrogénique seul sans progestatif, tamoxifène, nulliparité, puberté précoce et ménopause tardive, syndrome des ovaires polykystiques, tumeur ovarienne sécrétante, diabète et HTA. Facteur génétique : syndrome de Lynch. Facteurs protecteurs : contraception œstroprogestative, multiparité, tabac (paradoxalement).",
    CNGOF, saisie=multiple("+Obésité", "+Tamoxifène", "+Œstrogènes sans progestatif", "+Syndrome de Lynch", "+Nulliparité", "Contraception œstroprogestative", "Multiparité")))
C(Carte("colu-endo-histo", "300-11", "maladies", "Types histologiques de l’endomètre", "sort", 3,
    "Cancer de l’endomètre de type 1 ou de type 2 ?",
    ["Type 1 : endométrioïde, hormonodépendant, bon pronostic ; type 2 : séreux, cellules claires, agressif"],
    ["Hyperœstrogénie", "Classification moléculaire"],
    "Type",
    "Type 1 (environ 80 %) : adénocarcinome endométrioïde, hormonodépendant, sur hyperplasie atypique, femme obèse, bon pronostic. Type 2 : carcinome séreux ou à cellules claires, non hormonodépendant, femme plus âgée et mince, sur atrophie, agressif. La classification moléculaire (POLE, MMRd, p53) affine désormais le pronostic.",
    ESGO, saisie=tri("Type 1", "Type 2", a=["Adénocarcinome endométrioïde", "Hormonodépendant", "Femme obèse"], b=["Carcinome séreux", "Carcinome à cellules claires", "Mutation de p53"])))
C(Carte("colu-endo-decouverte", "300-12", "signes", "Métrorragies post-ménopausiques", "single", 1,
    "Métrorragies chez une femme ménopausée : cancer à éliminer ?",
    ["Cancer de l’endomètre"],
    ["Échographie endovaginale", "Biopsie"],
    "Ménopause",
    "Toute métrorragie post-ménopausique est un cancer de l’endomètre jusqu’à preuve du contraire (environ 10 % des cas). Plus rarement : leucorrhées, pyométrie, découverte sur un frottis anormal (cellules glandulaires) ou à un stade avancé (douleurs, masse).",
    CNGOF, saisie=unique("+Cancer de l’endomètre", "Cancer de l’ovaire", "Cancer du sein", "Cancer du vagin")))
C(Carte("colu-endo-diag", "300-13", "signes", "Diagnostic du cancer de l’endomètre", "order", 2,
    "Classe les étapes du diagnostic devant des métrorragies post-ménopausiques.",
    ["Examen au spéculum, échographie endovaginale, biopsie d’endomètre, hystéroscopie si besoin"],
    ["Épaisseur endométriale", "Diagnostic histologique"],
    "Étapes",
    "Examen clinique au spéculum (éliminer une lésion du col ou du vagin) et toucher vaginal, puis échographie pelvienne endovaginale (épaisseur endométriale : une épaisseur inférieure à 4 mm rend le cancer peu probable), puis biopsie d’endomètre à la pipelle, et hystéroscopie avec biopsies dirigées si biopsie non contributive ou suspicion persistante. Le diagnostic est histologique.",
    CNGOF, saisie=ordre("Examen au spéculum et toucher vaginal", "Échographie endovaginale", "Biopsie d’endomètre à la pipelle", "Hystéroscopie avec biopsies si besoin")))
C(Carte("colu-endo-epaisseur", "300-13", "seuils", "Épaisseur endométriale", "slider", 2,
    "Épaisseur endométriale post-ménopausique sous laquelle le cancer est peu probable (mm) ?",
    ["4 mm"],
    ["Femme sans traitement hormonal", "Échographie endovaginale"],
    "Épaisseur",
    "Chez une femme ménopausée sans traitement hormonal, une épaisseur endométriale inférieure à 4 mm en échographie endovaginale rend un cancer peu probable ; au-delà, ou si les saignements persistent, biopsie d’endomètre et hystéroscopie.",
    CNGOF, saisie=curseur("Épaisseur (mm)", 4, 1, 15, 1, "mm")))
C(Carte("colu-endo-imagerie", "300-14", "imagerie", "Imagerie du cancer de l’endomètre", "single", 2,
    "Examen de référence du bilan locorégional d’un cancer de l’endomètre ?",
    ["IRM pelvienne"],
    ["Infiltration myométriale", "Col"],
    "Imagerie",
    "Après l’échographie endovaginale de première intention, l’IRM pelvienne est l’examen de référence du bilan locorégional : infiltration du myomètre (plus ou moins de 50 %), atteinte du col, ganglions pelviens et lomboaortiques. Scanner thoraco-abdominal ou TEP-scanner pour les formes à haut risque ou avancées.",
    ESGO, saisie=unique("+IRM pelvienne", "Scanner pelvien", "Échographie abdominale", "Scintigraphie osseuse")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "colu-hpv": "edn-300-02-v58",
    "colu-col-epid": "lot-300-01",
    "colu-histo": "lot-300-03",
    "colu-vaccin": "lot-300-04",
    "colu-depistage": "lot-300-05",
    "colu-col-decouverte": "lot-300-06",
    "colu-col-clinique": "lot-300-07",
    "colu-col-irm": "lot-300-08",
    "colu-endo-epid": "lot-300-09",
    "colu-endo-fdr": "lot-300-10",
    "colu-endo-histo": "lot-300-11",
    "colu-endo-decouverte": "lot-300-12",
    "colu-endo-diag": "lot-300-13",
    "colu-endo-imagerie": "lot-300-14"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("colu-v-col-dec", "300-06", "signes", "Découverte du cancer du col", "single", 6,
    "Saignements après les rapports sexuels : cancer à évoquer ?",
    ["Cancer du col utérin"],
    ["Post-coïtal", "HPV", "Spéculum"],
    "Saignement provoqué",
    "Circonstances de découverte du cancer du col : dépistage (test HPV, frottis), métrorragies provoquées (post-coïtales), leucorrhées, douleurs pelviennes, signes urinaires ou rectaux à un stade avancé, découverte d’une lésion à l’examen au spéculum.",
    INCA, saisie=unique("+Cancer du col utérin", "Cancer épithélial de l’ovaire", "Cancer du sein", "Cancer de la vulve")))
C(Carte("colu-v-col-clin", "300-07", "signes", "Diagnostic clinique du cancer du col", "truefalse", 6,
    "Diagnostic clinique du cancer du col invasif : vrai ou faux ?",
    ["Lésion qui saigne, biopsie"],
    ["Contact", "Histologie", "Induration"],
    "Spéculum et toucher",
    "Spéculum : lésion bourgeonnante, ulcérée ou infiltrante, saignant au contact. Toucher vaginal et rectal : col induré, extension aux paramètres et à la paroi. Le diagnostic est histologique (biopsie de la lésion visible ; colposcopie si lésion non visible).",
    CNGOF, saisie=vrai_faux("V Au spéculum, la lésion saigne au contact | Au spéculum, la lésion ne saigne pas au contact",
                            "V Le diagnostic repose sur la biopsie | Le diagnostic repose sur le frottis",
                            "F Le col infiltré reste souple au toucher | Le col infiltré est induré au toucher")))
C(Carte("colu-v-endo", "300-12", "signes", "Découverte du cancer de l’endomètre", "truefalse", 6,
    "Cancer du corps utérin : vrai ou faux ?",
    ["Métrorragies post-ménopausiques, échographie, biopsie"],
    ["Ménopause", "Épaisseur", "Pipelle"],
    "Circonstances",
    "Le cancer de l’endomètre se révèle surtout par des métrorragies post-ménopausiques, à explorer systématiquement : échographie endovaginale (épaisseur de l’endomètre), biopsie d’endomètre (pipelle) ou hystéroscopie avec biopsies.",
    CNGOF, saisie=vrai_faux("V Une métrorragie post-ménopausique impose une exploration | Une métrorragie post-ménopausique se surveille simplement",
                            "V L’échographie mesure l’épaisseur de l’endomètre | L’échographie mesure l’épaisseur du myomètre",
                            "F Une biopsie endométriale est contre-indiquée | Une biopsie endométriale est indiquée")))
C(Carte("colu-v-tamox", "300-10", "etiologies", "Facteurs de risque du cancer de l’endomètre", "single", 6,
    "Traitement augmentant le risque de cancer de l’endomètre ?",
    ["Tamoxifène"],
    ["Hormonothérapie", "Sein", "Agoniste partiel"],
    "Effet œstrogénique",
    "Facteurs de risque du cancer de l’endomètre : hyperœstrogénie (obésité, œstrogènes sans progestatif, nulliparité, ménopause tardive, SOPK), tamoxifène, diabète, HTA, syndrome de Lynch. La contraception œstroprogestative est protectrice.",
    CNGOF, saisie=unique("+Tamoxifène", "Œstroprogestatif", "Stérilet au cuivre", "Macroprogestatif")))
C(Carte("colu-w-col-dec", "300-06", "signes", "Cancer du col", "single", 6,
    "Cancer du col débutant : circonstance de découverte la plus fréquente ?",
    ["Dépistage"],
    ["Asymptomatique", "Test HPV", "Frottis"],
    "Stade précoce",
    "Cancer du col : souvent découvert au dépistage (asymptomatique) ; sinon métrorragies provoquées (post-coïtales), leucorrhées, puis douleurs pelviennes, signes urinaires ou rectaux aux stades avancés.",
    INCA, saisie=unique("+Dépistage", "Douleur pelvienne", "Œdème des membres inférieurs", "Insuffisance rénale par compression urétérale")))
C(Carte("colu-w-col-clin", "300-07", "signes", "Cancer du col", "single", 6,
    "Cancer du col invasif : aspect au spéculum ?",
    ["Lésion bourgeonnante saignant au contact"],
    ["Friable", "Ulcération", "Col"],
    "Aspect macroscopique",
    "Cancer du col invasif : lésion bourgeonnante, ulcérée ou infiltrante, friable, saignant au contact. Biopsie pour preuve histologique (carcinome épidermoïde ≈ 80 %). Toucher vaginal et rectal pour l’extension (paramètres).",
    CNGOF, saisie=unique("+Lésion bourgeonnante saignant au contact", "Col normal", "Ectropion", "Kyste de Naboth isolé sur un col lisse et rosé")))
C(Carte("colu-w-endo-dec", "300-12", "signes", "Cancer de l’endomètre", "single", 6,
    "Cancer de l’endomètre : quel symptôme le révèle le plus souvent ?",
    ["Métrorragies post-ménopausiques"],
    ["Ménopause", "Saignement", "Femme âgée"],
    "Symptôme d’alerte",
    "Cancer de l’endomètre : métrorragies post-ménopausiques (≈ 90 % des cas), plus rarement leucorrhées, pyométrie. Toute métrorragie après la ménopause impose une échographie endovaginale et, si besoin, une biopsie.",
    CNGOF, saisie=unique("+Métrorragies post-ménopausiques", "Dyspareunie", "Douleur lombaire", "Frottis cervico-utérin anormal lors du dépistage")))
C(Carte("colu-w-endo-fdr", "300-10", "etiologies", "Facteurs de risque", "single", 6,
    "Cancer de l’endomètre : facteur de risque principal ?",
    ["Obésité"],
    ["Œstrogènes", "Tissu adipeux", "Aromatisation"],
    "Hyperœstrogénie",
    "Facteurs de risque (hyperœstrogénie) : obésité, diabète, nulliparité, puberté précoce, ménopause tardive, œstrogènes sans progestatif, tamoxifène, syndrome de Lynch, SOPK. Contraception œstroprogestative : protectrice.",
    CNGOF, saisie=unique("+Obésité", "Multiparité", "Contraception œstroprogestative", "Tabagisme actif")))
C(Carte("colu-w-endo-clin", "300-13", "methodologie", "Cancer de l’endomètre", "single", 6,
    "Cancer de l’endomètre suspecté : examen de preuve ?",
    ["Biopsie à la pipelle"],
    ["Histologie", "Pipelle", "Hystéroscopie"],
    "Diagnostic positif",
    "Diagnostic : échographie endovaginale (épaisseur endométriale), puis biopsie de l’endomètre (pipelle de Cornier, ou hystéroscopie avec biopsies dirigées). Bilan locorégional par IRM pelvienne.",
    CNGOF, saisie=unique("+Biopsie à la pipelle", "Frottis cervico-utérin", "CA-125", "Échographie abdominale par voie sus-pubienne")))
C(Carte("colu-w-vacc", "300-04", "sante-publique", "Prévention", "single", 6,
    "Vaccin HPV : génotypes ciblés par le Gardasil 9 ?",
    ["Neuf, dont 16 et 18"],
    ["Oncogènes", "Prévention", "Valences"],
    "Composition",
    "Gardasil 9 : 9 génotypes (6, 11, 16, 18, 31, 33, 45, 52, 58), couvrant ≈ 90 % des cancers du col. Recommandé à 11-14 ans pour filles et garçons. Il ne remplace pas le dépistage.",
    VAC, saisie=unique("+Neuf, dont 16 et 18", "Deux, 6 et 11", "Quatre, sans le 18", "Le génotype 16, sans autre valence")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("colu-y-cl1", "300-13", "signes", "Signe révélateur", "single", 4,
    "Femme ménopausée sans traitement hormonal : signe devant faire évoquer un cancer de l’endomètre ?",
    ["Métrorragies"],
    ["Saignement", "Ménopause", "Alerte"],
    "Circonstance",
    "Toute métrorragie post-ménopausique, chez une femme sans traitement hormonal, impose d’éliminer un cancer de l’endomètre : spéculum (lésion du col), échographie endovaginale, biopsie de l’endomètre.",
    CNGOF, saisie=unique("+Métrorragies", "Bouffées de chaleur nocturnes", "Leucorrhées blanches sans odeur", "Sécheresse vaginale")))
C(Carte("colu-y-cl2", "300-13", "imagerie", "Épaisseur endométriale", "truefalse", 5,
    "Échographie endovaginale en post-ménopause : vrai ou faux ?",
    ["Vrai"],
    ["Millimètres", "Probabilité", "Persistance"],
    "Interprétation",
    "Une épaisseur endométriale < 4 mm rend un cancer peu probable ; si la suspicion persiste ou si les saignements récidivent, biopsie voire hystéroscopie avec biopsies dirigées. Le diagnostic est histologique.",
    CNGOF, saisie=vrai_faux("V Une épaisseur < 4 mm rend un cancer peu probable | Une épaisseur < 4 mm impose une hystérectomie",
                            "V Des saignements persistants imposent une biopsie | Des saignements persistants n’imposent rien si l’échographie est normale",
                            "V Le diagnostic est histologique | Le diagnostic repose sur l’échographie")))
C(Carte("colu-y-cl3", "300-13", "imagerie", "Bilan locorégional", "single", 5,
    "Cancer de l’endomètre prouvé : examen du bilan locorégional ?",
    ["IRM pelvienne"],
    ["Myomètre", "Pelvis", "Extension"],
    "Bilan",
    "Bilan locorégional par IRM pelvienne (infiltration du myomètre, du col, ganglions) ; le scanner thoraco-abdomino-pelvien ou la TEP complètent selon le risque.",
    ESGO, saisie=unique("+IRM pelvienne", "Échographie mammaire bilatérale", "Hystérosalpingographie", "Colposcopie avec biopsie du col")))
C(Carte("colu-y-cl4", "300-13", "prises-en-charge", "Biopsie non contributive", "single", 5,
    "Biopsie endométriale non contributive, suspicion persistante : examen suivant ?",
    ["Hystéroscopie avec prélèvements dirigés"],
    ["Cavité", "Vision directe", "Optique"],
    "Recours",
    "Si la biopsie à la pipelle est non contributive et que la suspicion persiste, on réalise une hystéroscopie avec biopsies dirigées (ou curetage).",
    CNGOF, saisie=unique("+Hystéroscopie avec prélèvements dirigés", "Simple surveillance clinique à un an", "Frottis cervico-utérin de dépistage", "Dosage du CA 125 sérique")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("colu-z-cd1", "300-06", "signes", "Stade avancé", "multi", 5,
    "Cancer du col avancé : signes possibles ?",
    ["Douleurs pelviennes", "Troubles urinaires", "Œdème d’un membre inférieur"],
    ["Bassin", "Vessie", "Jambe"],
    "Extension",
    "À un stade avancé : douleurs pelviennes, troubles urinaires ou rectaux, œdème d’un membre inférieur (compression veineuse ou lymphatique), insuffisance rénale par compression urétérale.",
    INCA, saisie=multiple("+Douleurs pelviennes", "+Troubles urinaires", "+Œdème d’un membre inférieur", "Galactorrhée", "Bouffées de chaleur isolées")))
C(Carte("colu-z-cd2", "300-06", "signes", "Circonstances", "truefalse", 5,
    "Circonstances de découverte du cancer du col : vrai ou faux ?",
    ["Vrai"],
    ["Rapports", "Spéculum", "Asymptomatique"],
    "Découverte",
    "Le cancer du col est découvert par le dépistage (forme infraclinique), par des métrorragies provoquées post-coïtales, des leucorrhées, ou par une lésion à l’examen au spéculum.",
    HAS, saisie=vrai_faux("V Les métrorragies post-coïtales sont évocatrices | Les métrorragies post-coïtales sont banales",
                          "V Le dépistage découvre des formes infracliniques | Le dépistage ne découvre que des formes avancées",
                          "V Une lésion peut être vue au spéculum | L’examen au spéculum est inutile")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("colu-s-fdr1", "300-10", "etiologies", "SOPK", "single", 5,
    "Syndrome des ovaires polykystiques : cancer gynécologique favorisé ?",
    ["Cancer de l’endomètre"],
    ["Anovulation", "Hyperœstrogénie", "Progestérone"],
    "Facteurs",
    "Cancer de l’endomètre : facteurs liés à une hyperœstrogénie relative (obésité, œstrogènes sans progestatif, tamoxifène, nulliparité, puberté précoce, ménopause tardive, SOPK), diabète, HTA, syndrome de Lynch.",
    INCA, saisie=unique("+Cancer de l’endomètre", "Cancer du col", "Cancer épidermoïde de la vulve", "Cancer du vagin")))
C(Carte("colu-s-fdr2", "300-10", "etiologies", "Lynch", "single", 6,
    "Syndrome héréditaire exposant au cancer de l’endomètre ?",
    ["Syndrome de Lynch"],
    ["MMR", "Côlon", "Instabilité"],
    "Génétique",
    "Le syndrome de Lynch (déficit du système MMR) expose aux cancers colorectal et de l’endomètre ; le cancer de l’endomètre peut en être le premier cancer.",
    ESGO, saisie=unique("+Syndrome de Lynch", "Mutation BRCA1", "Syndrome de Li-Fraumeni", "Polypose adénomateuse familiale")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("colu-h-dec1", "300-12", "signes", "Endomètre : frottis", "truefalse", 5,
    "Circonstances de découverte du cancer de l’endomètre : vrai ou faux ?",
    ["Frottis avec cellules glandulaires atypiques"],
    ["Ménopause", "Échographie"],
    "Découverte",
    "Principale circonstance : métrorragies post-ménopausiques. Plus rarement : découverte sur un frottis anormal (cellules glandulaires), leucorrhées, échographie, bilan d’un syndrome de Lynch. Pas de dépistage organisé.",
    INCA, saisie=vrai_faux("V Un syndrome de Lynch justifie une surveillance de l’endomètre | Un syndrome de Lynch n’expose pas l’endomètre",
                          "V Des leucorrhées peuvent révéler le cancer | Des leucorrhées excluent le cancer",
                          "F Un dépistage organisé existe en France | Aucun dépistage organisé n’existe en France")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("colu-e-colpo1", "300-05", "imagerie", "Colposcopie : acide acétique", "single", 4,
    "Colposcopie : produit appliqué pour repérer les zones anormales ?",
    ["Acide acétique"],
    ["Blanc", "Biopsie", "Lugol"],
    "Produit",
    "La colposcopie guide les biopsies des zones anormales après application d’acide acétique (zones blanches) et de Lugol (zones iodo-négatives).",
    CNGOF, saisie=unique("+Acide acétique", "Bleu de méthylène", "Fluorescéine", "Éosine")))
C(Carte("colu-e-hpv30", "300-05", "seuils", "Premier test HPV", "single", 5,
    "Femme de 30 ans, dernière cytologie normale à 28 ans : date du premier test HPV ?",
    ["À 31 ans"],
    ["Délai", "Après cytologie", "HAS 2019"],
    "Date",
    "Depuis la recommandation HAS de 2019, le test HPV dès 30 ans est débuté 3 ans après la dernière cytologie normale, puis tous les 5 ans si négatif.",
    HAS, saisie=unique("+À 31 ans", "À 30 ans immédiatement", "À 35 ans", "À 40 ans")))
C(Carte("colu-e-histo1", "300-07", "maladies", "Cancer du col : histologie", "single", 3,
    "Cancer du col utérin : type histologique le plus fréquent ?",
    ["Carcinome épidermoïde"],
    ["80 %", "HPV", "Biopsie"],
    "Histologie",
    "Cancer du col : carcinome épidermoïde ≈ 80 %, adénocarcinome ≈ 15-20 % ; biopsie pour preuve histologique ; classification FIGO.",
    INCA, saisie=unique("+Carcinome épidermoïde", "Adénocarcinome", "Sarcome", "Lymphome")))
C(Carte("colu-e-figo1", "300-07", "scores", "Cancer du col : stadification", "single", 4,
    "Cancer du col invasif : classification de stadification ?",
    ["FIGO"],
    ["IRM", "Extension", "Paramètres"],
    "Classification",
    "Le cancer du col est stadifié par la classification FIGO (avec IRM pelvienne et TEP selon le stade).",
    ESGO, saisie=unique("+FIGO", "Gleason", "Breslow", "Ann Arbor")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("colu-b-hpv1", "300-04", "sante-publique", "Schéma HPV 11-14 ans", "single", 4,
    "Vaccin HPV entre 11 et 14 ans : schéma ?",
    ["2 doses à 6 mois"],
    ["Nonavalent", "Collège"],
    "Schéma",
    "Vaccin nonavalent (≈ 90 % des cancers du col) : 2 doses à 6 mois d’intervalle entre 11 et 14 ans, filles et garçons, proposé au collège ; rattrapage en 3 doses, étendu en 2025 jusqu’à 26 ans révolus (auparavant limité à 19 ans, sauf chez les hommes ayant des relations avec des hommes).",
    VAC, saisie=unique("+2 doses à 6 mois", "1 dose unique", "3 doses à M0, M2, M6", "Dose de rappel décennale")))
C(Carte("colu-b-hpv2", "300-04", "sante-publique", "Rattrapage HPV", "single", 4,
    "Rattrapage HPV (2025) : âge limite ?",
    ["26 ans révolus"],
    ["Extension", "3 doses"],
    "Âge",
    "Depuis 2025, le rattrapage HPV est étendu jusqu’à 26 ans révolus (auparavant 19 ans, sauf HSH).",
    HAS, saisie=unique("+26 ans révolus", "19 ans révolus", "14 ans révolus", "45 ans révolus")))
C(Carte("colu-b-hpv3", "300-04", "sante-publique", "Couverture du nonavalent", "single", 5,
    "Vaccin nonavalent : part des cancers du col couverts ?",
    ["≈ 90 %"],
    ["Génotypes", "Oncogènes"],
    "Proportion",
    "Le vaccin nonavalent couvre les génotypes responsables d’environ 90 % des cancers du col ; le dépistage reste nécessaire.",
    INCA, saisie=unique("+≈ 90 %", "≈ 30 %", "≈ 50 %", "≈ 10 %")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("colu-n-endo1", "300-14", "imagerie", "Imagerie du cancer de l’endomètre", "order", 5,
    "Cancer de l’endomètre : ordre de l’imagerie",
    ["Ordre"],
    ["Myomètre", "Extension"],
    "Stratégie",
    "Échographie endovaginale de première intention, puis IRM pelvienne (infiltration du myomètre plus ou moins de 50 %, atteinte du col, ganglions), puis scanner thoraco-abdominal ; TEP-scanner pour les formes à haut risque.",
    ESGO, saisie=ordre("Échographie endovaginale", "IRM pelvienne", "Scanner thoraco-abdominal")))
C(Carte("colu-n-endo2", "300-14", "imagerie", "IRM de l’endomètre", "single", 5,
    "Cancer de l’endomètre : apport de l’IRM ?",
    ["Infiltration du myomètre"],
    ["Profondeur", "Col"],
    "Apport",
    "L’IRM évalue l’infiltration myométriale (< ou ≥ 50 %), l’atteinte du col et les ganglions pelviens.",
    ESGO, saisie=unique("+Infiltration du myomètre", "Métastases pulmonaires", "Statut des récepteurs", "Mutation BRCA")))
C(Carte("colu-n-col1", "300-08", "imagerie", "IRM du cancer du col", "multiple", 5,
    "Cancer du col : l’IRM précise ?",
    ["Taille tumorale", "Paramètres", "Ganglions"],
    ["Bilan", "Extension"],
    "Apports",
    "Bilan d’extension du cancer du col : IRM pelvienne (taille tumorale, paramètres, vagin, ganglions), TEP-scanner pour les ganglions lomboaortiques si stade avancé ; examen sous anesthésie selon l’équipe ; marqueur SCC pour le suivi des carcinomes épidermoïdes.",
    INCA, saisie=multiple("+Taille tumorale", "+Paramètres", "+Ganglions", "Statut HPV", "Récepteurs hormonaux")))
C(Carte("colu-n-col2", "300-08", "biologie", "Marqueur du cancer du col", "single", 5,
    "Carcinome épidermoïde du col : marqueur de suivi ?",
    ["SCC"],
    ["Épidermoïde", "Surveillance"],
    "Marqueur",
    "Le marqueur SCC (squamous cell carcinoma antigen) est utile pour le suivi des carcinomes épidermoïdes.",
    INCA, saisie=unique("+SCC", "CA 125", "ACE", "CA 15-3")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("colu-r-his1", "300-03", "maladies", "Histologie du cancer du col", "match", 4,
    "Associer type histologique et caractéristique",
    ["Associer"],
    ["Exocol", "Cytologie"],
    "Types",
    "Carcinome épidermoïde : environ 80 % des cancers du col, développé à partir de l’exocol et de la zone de jonction ; adénocarcinome : environ 15 à 20 %, endocol, moins bien dépisté par la cytologie, en augmentation relative.",
    CNGOF, saisie=appariement(("Carcinome épidermoïde", "≈ 80 %"), ("Adénocarcinome", "≈ 15 à 20 %"), ("Endocol", "Moins bien dépisté"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("colu-t-hpv1", "300-02", "mecanismes", "HPV et cancer du col", "truefalse", 4,
    "HPV et col utérin : vrai ou faux ?",
    ["Évaluer"],
    ["Persistance", "Oncogène"],
    "Physiopathologie",
    "Le cancer du col est causé par une infection persistante par un papillomavirus humain oncogène (16, 18), transmis sexuellement ; la plupart des infections sont éliminées en 1 à 2 ans ; la persistance mène à des lésions précancéreuses (lésions malpighiennes intraépithéliales). Cofacteurs : tabac, immunodépression, contraception orale prolongée, multiparité.",
    INCA, saisie=vrai_faux("V Infections éliminées en 1 à 2 ans le plus souvent | Infections persistantes en majorité", "V Tabac : cofacteur | Tabac : facteur protecteur", "V Transmission sexuelle | Transmission alimentaire")))
C(Carte("colu-t-hpv2", "300-02", "etiologies", "Cofacteurs du cancer du col", "multiple", 4,
    "Cancer du col : cofacteurs de l’HPV ?",
    ["Tabac", "Immunodépression", "Contraception orale prolongée"],
    ["Persistance", "Oncogène"],
    "Physiopathologie",
    "Cofacteurs : tabac, immunodépression (VIH), contraception orale prolongée, multiparité, autres IST.",
    INCA, saisie=multiple("+Tabac", "+Immunodépression", "+Contraception orale prolongée", "Vaccination HPV", "Préservatif")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("colu-i-his1", "300-11", "maladies", "Cancer de l’endomètre : types", "match", 4,
    "Type de cancer de l’endomètre et caractéristique : appariez.",
    ["Appariement"],
    ["Estrogènes", "Moléculaire"],
    "Histologie",
    "Type 1, endométrioïde (environ 80 %) : estrogénodépendant, sur hyperplasie atypique, bon pronostic. Type 2, non endométrioïde (séreux, à cellules claires) : sur atrophie, femme plus âgée, agressif. La classification moléculaire (POLE, MMRd, p53) affine désormais le pronostic.",
    ESGO, saisie=appariement(("Adénocarcinome endométrioïde", "Hyperplasie atypique"), ("Carcinome séreux", "Endomètre atrophique"), ("Mutation POLE", "Excellent pronostic"), ("Anomalie de p53", "Mauvais pronostic"))))
C(Carte("colu-i-his2", "300-11", "maladies", "Cancer de l’endomètre le plus fréquent", "unique", 3,
    "Type histologique le plus fréquent du cancer de l’endomètre ?",
    ["Adénocarcinome endométrioïde"],
    ["Estrogénodépendant", "Hyperplasie"],
    "Fréquence",
    "L’adénocarcinome endométrioïde représente environ 80 % des cancers de l’endomètre ; il survient sur hyperplasie atypique, favorisé par l’hyperestrogénie (obésité, nulliparité, tamoxifène).",
    ESGO, saisie=unique("+Adénocarcinome endométrioïde", "Carcinome séreux", "Sarcome du stroma endométrial", "Carcinome épidermoïde à cellules claires")))
C(Carte("colu-i-his3", "300-11", "maladies", "Classification moléculaire", "vrai_faux", 5,
    "Cancer de l’endomètre : vrai ou faux ?",
    ["Vrai/Faux"],
    ["POLE", "p53"],
    "Moléculaire",
    "La classification moléculaire affine désormais le pronostic : POLE muté (excellent), déficit MMR, p53 anormal (mauvais), sans profil spécifique. Les carcinomes séreux surviennent sur atrophie.",
    ESGO, saisie=vrai_faux("V Classification moléculaire pronostique | Classification moléculaire sans valeur pronostique", "V Carcinome séreux sur atrophie | Carcinome séreux sur hyperplasie", "V Type endométrioïde le plus fréquent | Type séreux le plus fréquent")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("colu-a-epi1", "300-09", "sante-publique", "Cancer de l’endomètre", "truefalse", 3,
    "Épidémiologie du cancer de l’endomètre : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ménopause", "Pronostic"],
    "Épidémiologie",
    "Âge moyen autour de 68 ans, rare avant 40 ans sauf syndrome de Lynch ; souvent diagnostiqué tôt grâce aux métrorragies post-ménopausiques, d’où un bon pronostic global.",
    INCA, saisie=vrai_faux("V Âge moyen autour de 68 ans | Âge moyen autour de 38 ans", "V Avant 40 ans : penser au syndrome de Lynch | Avant 40 ans : penser au syndrome de Turner", "V Diagnostic souvent précoce | Diagnostic souvent tardif")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("colu-c-fdr2", "300-10", "etiologies", "Protection contre le cancer de l’endomètre", "unique", 3,
    "Cancer de l’endomètre : facteur protecteur ?",
    ["Contraception œstroprogestative"],
    ["Hormones", "Utérus"],
    "Protection",
    "La contraception œstroprogestative est protectrice (apport progestatif), comme la multiparité.",
    INCA, saisie=unique("+Contraception œstroprogestative", "Tamoxifène", "Obésité", "Nulliparité")))
C(Carte("colu-c-fdr3", "300-10", "mecanismes", "Obésité et endomètre", "unique", 3,
    "Obésité et cancer de l’endomètre : mécanisme ?",
    ["Aromatisation périphérique"],
    ["Hyperœstrogénie", "Tissu adipeux"],
    "Mécanisme",
    "Le tissu adipeux convertit les androgènes en œstrogènes par aromatisation périphérique : hyperœstrogénie relative non compensée par la progestérone après la ménopause.",
    INCA, saisie=unique("+Aromatisation périphérique", "Hyperprolactinémie", "Hypercorticisme", "Carence en vitamine D")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("colu-n2-dec1", "300-06", "signes", "Cancer du col : découverte", "multiple", 2,
    "Circonstances de découverte d’un cancer du col utérin ?",
    ["Frottis anormal", "Métrorragies provoquées", "Leucorrhées malodorantes", "Douleurs pelviennes"],
    ["Col", "Saignement"],
    "Découverte",
    "Souvent asymptomatique, découvert au dépistage (frottis anormal). Sinon : métrorragies provoquées (rapports), leucorrhées malodorantes, puis à un stade avancé douleurs pelviennes, signes vésicaux ou rectaux, compression veineuse ou lymphatique (œdème), insuffisance rénale obstructive.",
    CNGOF, saisie=multiple("+Frottis anormal", "+Métrorragies provoquées", "+Leucorrhées malodorantes", "+Douleurs pelviennes", "Galactorrhée", "Bouffées de chaleur")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("colu-w2-hpv1", "300-04", "sante-publique", "Vaccin HPV", "unique", 1,
    "Vaccin HPV utilisé en France ?",
    ["Gardasil 9"],
    ["Col", "Prévention"],
    "Valence",
    "Vaccin nonavalent (Gardasil 9) : 9 génotypes, dont 16 et 18, responsables de la majorité des cancers du col et d’autres cancers HPV-induits. Proposé au collège aux filles et aux garçons de 11 à 14 ans (2 doses), rattrapage élargi depuis 2025.",
    VAC, saisie=unique("+Gardasil 9", "Cervarix bivalent", "BCG", "Vaccin pneumococcique")))
C(Carte("colu-w2-hpv2", "300-04", "sante-publique", "Calendrier vaccinal HPV", "truefalse", 2,
    "Vaccination HPV : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Col", "Prévention"],
    "Calendrier",
    "Vaccination HPV recommandée aux filles et aux garçons de 11 à 14 ans (2 doses à 6 mois d’intervalle), 3 doses à partir de 15 ans ; proposée au collège en 5e depuis 2023. Le rattrapage, auparavant limité à 19 ans (26 ans chez les hommes ayant des relations avec des hommes), est élargi jusqu’à 26 ans depuis 2025.",
    VAC, saisie=vrai_faux("V Garçons et filles de 11 à 14 ans | Filles de 11 à 14 ans, pas les garçons", "V Deux doses avant 15 ans | Trois doses avant 15 ans", "V Rattrapage élargi jusqu’à 26 ans | Rattrapage limité à 15 ans")))
C(Carte("colu-w2-end1", "300-14", "imagerie", "IRM du cancer de l’endomètre", "unique", 2,
    "Cancer de l’endomètre : imagerie du bilan locorégional ?",
    ["IRM pelvienne"],
    ["Utérus", "Extension"],
    "Myomètre",
    "Après l’échographie endovaginale de première intention et la biopsie, l’IRM pelvienne évalue l’infiltration du myomètre (moins ou plus de 50 %), l’atteinte du col et les ganglions pelviens et lomboaortiques. TEP-scanner pour les formes à haut risque ou avancées.",
    CNGOF, saisie=unique("+IRM pelvienne", "Échographie abdominale", "Hystérographie", "Scanner cérébral")))
C(Carte("colu-w2-end2", "300-14", "imagerie", "Apports de l’IRM pelvienne", "multiple", 2,
    "Cancer de l’endomètre : apports de l’IRM pelvienne ?",
    ["Infiltration du myomètre", "Atteinte du col", "Adénopathies pelviennes"],
    ["Utérus", "Stade"],
    "Invasion",
    "IRM pelvienne : profondeur d’infiltration myométriale (< ou ≥ 50 %), atteinte du col, extension annexielle, adénopathies pelviennes et lomboaortiques. Elle ne cherche pas les métastases à distance (scanner ou TEP-scanner).",
    CNGOF, saisie=multiple("+Infiltration du myomètre", "+Atteinte du col", "+Adénopathies pelviennes", "Métastases pulmonaires", "Fractures de fatigue")))
C(Carte("colu-w2-irm1", "300-08", "imagerie", "Bilan locorégional du cancer du col", "unique", 2,
    "Cancer du col : examen clé du bilan locorégional ?",
    ["IRM pelvienne"],
    ["Col", "Paramètres"],
    "Volume",
    "Bilan du cancer du col : IRM pelvienne (taille, extension aux paramètres, vagin, vessie, rectum, ganglions), TEP-scanner pour les formes localement avancées (ganglions lomboaortiques, métastases), examen sous anesthésie selon l’équipe.",
    CNGOF, saisie=unique("+IRM pelvienne", "Colposcopie", "Hystéroscopie", "Scanner cérébral")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("colu-x2-his1", "300-03", "maladies", "Types histologiques du cancer du col", "truefalse", 2,
    "Cancer du col, histologie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Col", "HPV"],
    "Histologie",
    "Carcinome épidermoïde : environ 80 % des cancers du col, développé à partir de l’exocol (zone de jonction). Adénocarcinome : à partir de l’endocol, plus difficile à dépister par cytologie, en augmentation relative.",
    CNGOF, saisie=vrai_faux("V Épidermoïde ≈ 80 % | Épidermoïde ≈ 20 %", "V Adénocarcinome en augmentation relative | Adénocarcinome en diminution relative", "V Adénocarcinome de l’endocol | Adénocarcinome de l’exocol")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("colu-z2-aro1", "300-10", "mecanismes", "Obésité et cancer de l’endomètre", "unique", 2,
    "Obésité post-ménopausique : origine des œstrogènes en excès ?",
    ["Aromatisation dans le tissu adipeux"],
    ["Utérus", "Hormone"],
    "Aromatase",
    "Le tissu adipeux convertit les androgènes en œstrogènes par aromatisation périphérique : hyperœstrogénie relative non compensée par la progestérone après la ménopause. Autres facteurs liés à l’hyperœstrogénie : SOPK, tumeur ovarienne sécrétante, œstrogènes seuls, tamoxifène ; syndrome de Lynch (expose aussi aux cancers colorectal et de l’ovaire).",
    CNGOF, saisie=unique("+Aromatisation dans le tissu adipeux", "Sécrétion ovarienne accrue", "Sécrétion surrénalienne de cortisol", "Production hépatique")))
C(Carte("colu-z2-hyp1", "300-10", "etiologies", "Hyperœstrogénie et endomètre", "multiple", 2,
    "Situations d’hyperœstrogénie favorisant le cancer de l’endomètre ?",
    ["Tumeur de la granulosa", "Syndrome des ovaires polykystiques", "Ménopause tardive"],
    ["Utérus", "Hormone"],
    "Hyperœstrogénie",
    "Facteurs liés à une hyperœstrogénie relative : obésité, syndrome des ovaires polykystiques (anovulation), tumeur ovarienne sécrétante (granulosa), œstrogènes sans progestatif, tamoxifène, nulliparité, ménopause tardive.",
    CNGOF, saisie=multiple("+Tumeur de la granulosa", "+Syndrome des ovaires polykystiques", "+Ménopause tardive", "Multiparité", "Contraception progestative")))

# --- couverture 2026-12 (vague 36) ---

# --- couverture 2026-12 (vague 38) ---
C(Carte("colu-f3-end1", "300-10", "signes", "Cancer de l’endomètre : révélation", "unique", 1,
    "Cancer de l’endomètre : circonstance de découverte principale ?",
    ["Métrorragies post-ménopausiques"],
    ["Utérus", "Ménopause"],
    "Découverte",
    "Cancer de l’endomètre : facteurs de risque (obésité par aromatisation périphérique, œstrogènes sans progestatif, nulliparité, ménopause tardive, diabète, SOPK, tamoxifène, syndrome de Lynch ; contraception œstroprogestative protectrice) ; révélé par des métrorragies post-ménopausiques (90 %) ; échographie endovaginale (endomètre épaissi) puis biopsie d’endomètre.",
    CNGOF, saisie=unique("+Métrorragies post-ménopausiques", "Douleurs pelviennes chroniques avec dyspareunie", "Masse abdominale palpée", "Ascite")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("colu-i3-bil1", "300-08", "imagerie", "Cancer du col : bilan d’extension", "multiple", 3,
    "Cancer du col utérin : bilan d’extension ?",
    ["IRM pelvienne", "TEP-scanner si forme localement avancée", "Marqueur SCC pour le suivi"],
    ["Utérus", "Cancer"],
    "Extension",
    "Bilan d’extension du cancer du col : IRM pelvienne (extension locale et ganglions pelviens), TEP-scanner au FDG pour les formes localement avancées (ganglions lomboaortiques, métastases) ; examen sous anesthésie selon l’équipe ; marqueur SCC (squamous cell carcinoma antigen) pour le suivi des carcinomes épidermoïdes.",
    INCA, saisie=multiple("+IRM pelvienne", "+TEP-scanner si forme localement avancée", "+Marqueur SCC pour le suivi", "Mammographie", "Coloscopie systématique")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("colu-l3-fdr1", "300-10", "etiologies", "Cancer de l’endomètre : facteurs de risque", "multiple", 2,
    "Cancer de l’endomètre : facteurs de risque ?",
    ["Obésité", "Syndrome de Lynch", "Tamoxifène"],
    ["Utérus", "Œstrogènes"],
    "Facteurs",
    "Facteurs liés à une hyperœstrogénie relative non compensée par la progestérone : obésité (le tissu adipeux convertit les androgènes en œstrogènes par aromatisation périphérique), nulliparité, puberté précoce, ménopause tardive, SOPK, tumeur ovarienne sécrétante, tamoxifène, œstrogènes seuls après la ménopause ; diabète, HTA ; syndrome de Lynch (expose aux cancers colorectal et de l’endomètre) ; métrorragies post-ménopausiques : échographie puis biopsie d’endomètre.",
    CNGOF, saisie=multiple("+Obésité", "+Syndrome de Lynch", "+Tamoxifène", "Contraception œstroprogestative", "Multiparité")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("colu-o3-fdr1", "300-10", "etiologies", "Cancer de l’endomètre : facteurs de risque", "multiple", 2,
    "Cancer du corps utérin : facteurs de risque ?",
    ["Obésité", "Tamoxifène", "Syndrome de Lynch", "Nulliparité"],
    ["Utérus", "Œstrogènes"],
    "Facteurs",
    "Facteurs liés à une hyperœstrogénie relative non compensée par la progestérone : obésité (le tissu adipeux convertit les androgènes en œstrogènes par aromatisation périphérique), nulliparité, puberté précoce, ménopause tardive, SOPK, tumeur ovarienne sécrétante, traitement œstrogénique seul, tamoxifène ; diabète, HTA ; syndrome de Lynch (qui expose aussi aux cancers colorectal) ; diagnostic : échographie puis biopsie d’endomètre.",
    INCA, saisie=multiple("+Obésité", "+Tamoxifène", "+Syndrome de Lynch", "+Nulliparité", "Multiparité", "Contraception œstroprogestative prolongée")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("colu-q3-mec1", "300-10", "etiologies", "Cancer de l’endomètre : mécanismes des facteurs de risque", "match", 2,
    "Cancer de l’endomètre : relier chaque facteur de risque à son mécanisme",
    ["Appariement"],
    ["Utérus", "Hormones"],
    "Facteurs",
    "Facteurs de risque du cancer du corps utérin : hyperœstrogénie relative non compensée par la progestérone après la ménopause (obésité par aromatisation périphérique des androgènes, tumeur ovarienne sécrétante de la granulosa, traitement œstrogénique seul, tamoxifène par effet agoniste sur l’endomètre, nulliparité, ménopause tardive), diabète, syndrome de Lynch (qui expose aussi aux cancers colorectal et de l’ovaire).",
    CNGOF, saisie=appariement(("Obésité", "Aromatisation des androgènes en œstrogènes"), ("Tumeur de la granulosa", "Sécrétion ovarienne d’œstrogènes"), ("Tamoxifène", "Effet agoniste sur l’endomètre"), ("Syndrome de Lynch", "Prédisposition génétique"))))

# --- couverture 2026-12 (vague 51) ---
C(Carte("colu-s3-cyt1", "300-05", "prises-en-charge", "Dépistage du col avant 30 ans", "unique", 2,
    "Dépistage du col à 25 ans : rythme des deux premières cytologies ?",
    ["À un an d’intervalle"],
    ["Col", "Dépistage"],
    "Rythme",
    "Dépistage du cancer du col (HAS 2019) : de 25 à 29 ans, deux cytologies à un an d’intervalle puis à 3 ans si normales ; de 30 à 65 ans, test HPV tous les 5 ans si négatif ; colposcopie si anomalie, avec acide acétique et Lugol (zones iodo-négatives) pour guider les biopsies.",
    HAS, saisie=unique("+À un an d’intervalle", "Test HPV tous les 5 ans d’emblée", "Cytologie annuelle tout au long de la vie", "Une seule cytologie puis arrêt définitif")))
C(Carte("colu-s3-cpr1", "300-06", "signes", "Cancer du col avancé : compressions", "truefalse", 2,
    "Cancer du col avancé : signes d’extension locorégionale, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Col", "Extension"],
    "Extension",
    "Circonstances de découverte du cancer du col : souvent asymptomatique (dépistage), métrorragies provoquées ; à un stade avancé, douleurs pelviennes, signes vésicaux ou rectaux, compression veineuse ou lymphatique (œdème d’un membre inférieur), compression urétérale avec insuffisance rénale.",
    INCA, saisie=vrai_faux("V Œdème d’un membre inférieur possible | Œdème d’un membre inférieur sans lien avec le cancer", "V Signes rectaux possibles | Rectum épargné par l’extension", "V Compression urétérale possible | Uretères épargnés par l’extension")))
C(Carte("colu-s3-adk1", "300-07", "sante-publique", "Cancer du col : adénocarcinomes", "unique", 2,
    "Cancer du col utérin : part des adénocarcinomes ?",
    ["Environ 15 à 20 %"],
    ["Col", "Histologie"],
    "Proportion",
    "Cancer du col invasif : diagnostic clinique au spéculum (lésion bourgeonnante, ulcérée, saignant au contact) et au toucher vaginal ; biopsie pour preuve histologique : carcinome épidermoïde ≈ 80 %, adénocarcinome ≈ 15-20 % ; stadification FIGO avec IRM pelvienne.",
    INCA, saisie=unique("+Environ 15 à 20 %", "Environ 1 % des cas", "Environ 50 % des cas", "Plus de 90 % des cas")))
C(Carte("colu-s3-pyo1", "300-12", "signes", "Cancer de l’endomètre : pyométrie", "unique", 2,
    "Femme âgée, rétention purulente utérine derrière un col sténosé : cancer à éliminer ?",
    ["Cancer de l’endomètre"],
    ["Utérus", "Pus"],
    "Cancer",
    "Cancer du corps utérin : principale circonstance de découverte, les métrorragies post-ménopausiques ; plus rarement leucorrhées, pyométrie (rétention purulente intra-utérine) ou découverte à un stade avancé ; tout saignement après la ménopause impose une échographie pelvienne et une biopsie d’endomètre.",
    CNGOF, saisie=unique("+Cancer de l’endomètre", "Cancer de l’ovaire", "Cancer de la vulve évolué", "Cancer du sein controlatéral")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("colu-t3-lyn1", "300-10", "etiologies", "Syndrome de Lynch : cancers", "multiple", 2,
    "Syndrome de Lynch chez la femme : cancers à risque augmenté ?",
    ["Endomètre", "Côlon", "Ovaire"],
    ["Génétique", "Utérus"],
    "Cancers",
    "Facteurs de risque du cancer du corps utérin : facteurs liés à une hyperœstrogénie relative non compensée par la progestérone (obésité, nulliparité, puberté précoce, ménopause tardive, SOPK, tamoxifène, œstrogènes seuls après la ménopause), diabète, HTA ; le syndrome de Lynch expose aux cancers colorectal, de l’endomètre, de l’ovaire et des voies urinaires.",
    INCA, saisie=multiple("+Endomètre", "+Côlon", "+Ovaire", "Col utérin", "Sein")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("colu-u3-age1", "300-01", "sante-publique", "Cancer du col : HPV", "unique", 2,
    "Cancer du col de l’utérus : cause nécessaire ?",
    ["Infection persistante à HPV oncogène"],
    ["Col", "Virus"],
    "Cause",
    "Épidémiologie du cancer du col en France : ≈ 3 000 nouveaux cas et ≈ 1 100 décès par an ; incidence en baisse grâce au dépistage ; infection persistante par un HPV oncogène (16, 18) nécessaire ; facteurs associés : tabac, immunodépression ; dépistage organisé de 25 à 65 ans, vaccination HPV.",
    INCA, saisie=unique("+Infection persistante à HPV oncogène", "Contraception orale", "Herpès génital", "Mycose vaginale récidivante non traitée")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-300-01", "300-05", "prises-en-charge", "Dépistage du col", "unique", 4,
    "Test HPV négatif à 40 ans : quand refaire un dépistage ?",
    ["5 ans"],
    ["30 à 65 ans", "Auto-prélèvement possible"],
    "Délai",
    "Après 30 ans : test HPV tous les 5 ans si négatif.",
    ("HAS · Évolution des recommandations de dépistage du cancer du col de l’utérus, 2019", "https://www.has-sante.fr"), saisie=unique("+5 ans", "6 mois", "1 an", "10 ans")))
C(Carte("v70-300-02", "300-05", "prises-en-charge", "Dépistage du col", "unique", 5,
    "HPV positif mais cytologie normale : que faire ?",
    ["Refaire le test HPV à 1 an"],
    ["Portage souvent transitoire", "Contrôle"],
    "Prise en charge",
    "HPV positif et cytologie normale : nouveau test HPV à 12 mois ; colposcopie s’il persiste.",
    ("HAS · Évolution des recommandations de dépistage du cancer du col de l’utérus, 2019", "https://www.has-sante.fr"), saisie=unique("+Refaire le test HPV à 1 an", "Hystérectomie d’emblée", "Colposcopie dans la semaine", "Refaire le test à 5 ans")))
C(Carte("v70-300-03", "300-06", "signes", "Cancer du col", "unique", 4,
    "Cancer du col évolué : quelle complication urinaire le révèle ?",
    ["Insuffisance rénale obstructive"],
    ["Uretères enserrés", "Hydronéphrose"],
    "Sémiologie",
    "L’envahissement des paramètres comprime les uretères.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+Insuffisance rénale obstructive", "Incontinence d’effort banale", "Lithiase vésicale", "Polyurie nocturne")))
C(Carte("v70-300-04", "300-07", "signes", "Cancer du col", "unique", 5,
    "Cancer du col : quel geste clinique évalue l’envahissement des paramètres ?",
    ["Toucher rectal"],
    ["Examen bimanuel", "Sous anesthésie parfois"],
    "Sémiologie",
    "Le toucher rectal apprécie l’infiltration des paramètres et de la cloison.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Toucher rectal", "Palpation inguinale", "Percussion du pubis", "Mesure du ventre")))
C(Carte("v70-300-05", "300-07", "signes", "Cancer du col", "unique", 5,
    "Cancer du col : à quel âge moyen le diagnostique-t-on ?",
    ["Environ 50 ans"],
    ["HPV acquis tôt", "Latence longue"],
    "Repère",
    "Âge moyen ≈ 51-53 ans ; le CIN survient vers 30 ans.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Environ 50 ans", "Environ 20 ans", "Environ 75 ans", "Environ 85 ans")))
C(Carte("v70-300-06", "300-12", "etiologies", "Cancer de l’endomètre", "unique", 4,
    "Cancer de l’endomètre : quel facteur de risque métabolique ?",
    ["Obésité"],
    ["Œstrogènes du tissu adipeux", "Diabète"],
    "Étiologie",
    "Hyperœstrogénie relative : obésité, diabète, nulliparité, ménopause tardive.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Obésité", "Maigreur constitutionnelle", "Hyperthyroïdie", "Goutte")))
C(Carte("v70-300-07", "300-12", "signes", "Cancer de l’endomètre", "unique", 5,
    "Femme ménopausée : à partir de quelle épaisseur d’endomètre biopsier ?",
    ["Plus de 4 mm"],
    ["Échographie", "Métrorragies"],
    "Seuil",
    "Endomètre ≤ 4 mm : cancer très improbable ; au-delà : biopsie.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Plus de 4 mm", "Plus de 1 mm", "Plus de 15 mm", "Plus de 20 mm")))
C(Carte("v70-300-08", "300-12", "signes", "Cancer de l’endomètre", "unique", 4,
    "Quelle contraception réduit le risque de cancer de l’endomètre ?",
    ["Pilule œstroprogestative"],
    ["Progestatif", "Risque réduit durablement"],
    "Sémiologie",
    "Contraception orale : risque réduit d’environ 30 à 50 %.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Pilule œstroprogestative", "Diaphragme et spermicide", "Préservatif masculin", "Retrait")))
C(Carte("v70-300-09", "300-13", "signes", "Cancer de l’endomètre", "unique", 5,
    "Biopsie d’endomètre en consultation : avec quel instrument ?",
    ["Pipelle de Cormier"],
    ["Sans anesthésie", "Canule souple"],
    "Sémiologie",
    "La pipelle prélève sans anesthésie ; négative, elle n’exclut pas un cancer.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Pipelle de Cormier", "Ventouse obstétricale", "Sonde de Foley", "Pince de Kocher")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-300-10", "300-05", "mecanismes", "Cancer du col", "unique", 4,
    "Quels HPV causent 70 % des cancers du col ?",
    ["16 et 18"],
    ["Haut risque oncogène", "Présents dans le vaccin"],
    "Seuil",
    "6 et 11 donnent les condylomes.",
    ("HAS · Évolution des recommandations de dépistage du cancer du col de l’utérus, 2019", "https://www.has-sante.fr"), saisie=unique("+16 et 18", "6 et 11", "42 et 43", "5 et 8")))
C(Carte("v70-300-11", "300-06", "sante-publique", "Cancer du col", "unique", 5,
    "Quel comportement toxique favorise le cancer du col avec l’HPV ?",
    ["Tabagisme"],
    ["Persistance virale", "Immunodépression aussi"],
    "Santé publique",
    "Le VIH et les traitements immunosuppresseurs augmentent aussi le risque.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+Tabagisme", "Alcool", "Café", "Cannabis oral")))
C(Carte("v70-300-12", "300-07", "imagerie", "Cancer du col", "unique", 6,
    "Cancer invasif du col : quelle imagerie locale ?",
    ["IRM pelvienne"],
    ["Paramètres", "Taille tumorale"],
    "Repère",
    "TEP-scanner pour les ganglions dès le stade IB3.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+IRM pelvienne", "Échographie abdominale", "Mammographie", "Scanner cérébral")))
C(Carte("v70-300-13", "300-13", "medicaments", "Cancer de l’endomètre", "unique", 6,
    "Cancer de l’endomètre localisé : quel traitement ?",
    ["Hystérectomie totale"],
    ["Annexectomie bilatérale", "Ganglion sentinelle"],
    "Repère",
    "Curiethérapie ou radiothérapie selon le groupe à risque.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Hystérectomie totale", "Curetage seul", "Chimiothérapie seule", "Conisation")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-300-14", "300-05", "sante-publique", "Dépistage du col", "unique", 6,
    "Vaccination HPV complète : que faire du dépistage du col ?",
    ["Le maintenir"],
    ["Types non couverts", "Dès 25 ans"],
    "Santé publique",
    "Le vaccin protège contre environ 90 % des cancers du col.",
    ("HAS · Évolution des recommandations de dépistage du cancer du col de l’utérus, 2019", "https://www.has-sante.fr"), saisie=unique("+Le maintenir", "L’arrêter", "Le commencer à 40 ans", "Le faire tous les 10 ans")))
C(Carte("v70-300-15", "300-05", "sante-publique", "Dépistage du col", "unique", 7,
    "Dépistage du col : quelle modalité pour les femmes non participantes ?",
    ["Autoprélèvement vaginal"],
    ["Kit envoyé", "Recherche d’HPV"],
    "Santé publique",
    "Un test positif impose ensuite une cytologie par un professionnel.",
    ("HAS · Évolution des recommandations de dépistage du cancer du col de l’utérus, 2019", "https://www.has-sante.fr"), saisie=unique("+Autoprélèvement vaginal", "Prise de sang", "Test urinaire à domicile", "Mammographie")))
C(Carte("v70-300-16", "300-06", "complications", "Cancer du col", "unique", 7,
    "Cancer du col évolué, douleur du flanc : quel mécanisme ?",
    ["Compression urétérale"],
    ["Paramètre envahi", "Hydronéphrose"],
    "Complication",
    "Une insuffisance rénale obstructive peut être révélatrice.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+Compression urétérale", "Rupture tubaire", "Fracture costale", "Calcul vésiculaire")))
C(Carte("v70-300-17", "300-07", "signes", "Cancer du col", "unique", 7,
    "Cancer du col : quelle structure explore-t-on au toucher rectal ?",
    ["Les paramètres"],
    ["Base des ligaments larges", "Stade IIB si envahis"],
    "Anatomie",
    "L’examen est parfois fait sous anesthésie.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Les paramètres", "Les ovaires", "L’appendice", "Le rein")))
C(Carte("v70-300-18", "300-07", "germes", "Cancer du col", "unique", 7,
    "Adénocarcinome du col : quel HPV y est surreprésenté ?",
    ["HPV 18"],
    ["Siège endocervical", "Frottis moins sensible"],
    "Microbiologie",
    "Le type 16 domine dans les carcinomes épidermoïdes.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+HPV 18", "HPV 6", "HPV 11", "HPV 1")))
C(Carte("v70-300-19", "300-12", "etiologies", "Cancer de l’endomètre", "unique", 7,
    "Traitement hormonal de ménopause par estrogènes seuls : quel cancer augmente ?",
    ["Endomètre"],
    ["Utérus en place", "Progestatif obligatoire"],
    "Étiologie",
    "La femme hystérectomisée peut prendre des estrogènes seuls.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Endomètre", "Col", "Vulve", "Trompe")))
C(Carte("v70-300-20", "300-13", "signes", "Cancer de l’endomètre", "unique", 7,
    "Cancer de l’endomètre au stade I : que trouve le spéculum ?",
    ["Un col normal"],
    ["Sang venant de l’orifice", "Utérus parfois augmenté"],
    "Sémiologie",
    "L’examen clinique est donc souvent peu contributif.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Un col normal", "Une masse ulcérée", "Une fistule", "Une plaque blanche")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-300-21", "300-12", "signes", "Cancer de l’endomètre", "unique", 5,
    "Femme sous tamoxifène : quel signe doit la faire consulter ?",
    ["Métrorragie"],
    ["Effet œstrogénique sur l’utérus", "Même minime"],
    "Sémiologie",
    "Pas d’échographie systématique sans symptôme.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Métrorragie", "Bouffée de chaleur", "Sécheresse", "Crampe")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-300-22", "300-06", "signes", "Cancer du col", "unique", 7,
    "Cancer du col évolué : quelle triade signe l’atteinte de la paroi pelvienne ?",
    ["Sciatique, œdème, urétéro-hydronéphrose"],
    ["Un seul côté", "Stade IIIB"],
    "Sémiologie",
    "IRM et TEP précisent l’extension.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+Sciatique, œdème, urétéro-hydronéphrose", "Fièvre, ictère, douleur", "Céphalée, sueurs, palpitations", "Toux, dyspnée, hémoptysie")))
C(Carte("v70-300-23", "300-12", "etiologies", "Cancer de l’endomètre", "unique", 7,
    "Tumeur ovarienne sécrétante et endomètre épais : quelle hormone en cause ?",
    ["Œstrogènes"],
    ["Granulosa", "Sans contrepoids"],
    "Biologie",
    "Même mécanisme dans l’obésité et l’anovulation.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Œstrogènes", "Progestérone", "Prolactine", "Mélatonine")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-300-24", "300-13", "signes", "Cancer de l’endomètre", "unique", 7,
    "Cancer de l’endomètre : que montre l’examen au spéculum ?",
    ["Col sain, sang endo-utérin"],
    ["Utérus un peu gros", "Métrorragies"],
    "Exploration",
    "Le saignement vient de la cavité.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Col sain, sang endo-utérin", "Col bourgeonnant", "Vagin ulcéré", "Leucorrhées mousseuses")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-300-25", "300-01", "signes", "Cancer du col", "unique", 7,
    "Cancer du col : quel symptôme révélateur classique ?",
    ["Saignement après les rapports"],
    ["Indolore", "Biopsie sous colposcopie"],
    "Sémiologie",
    "Douleur : forme avancée.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+Saignement après les rapports", "Aménorrhée", "Prurit vulvaire", "Dysurie")))
C(Carte("v70-300-26", "300-02", "mecanismes", "HPV", "unique", 7,
    "HPV : quelles protéines virales transforment la cellule ?",
    ["E6 et E7"],
    ["Inactivent p53 et Rb", "Génome intégré"],
    "Biologie",
    "L1 : base du vaccin.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+E6 et E7", "L1 et L2", "gp120", "Hémagglutinine")))
C(Carte("v70-300-27", "300-08", "sante-publique", "Cancer du col", "unique", 7,
    "Cancer du col : quelle taille limite sépare IB2 de IB3 ?",
    ["4 cm"],
    ["FIGO 2018", "IRM"],
    "Seuil",
    "IB1 : < 2 cm.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+4 cm", "1 cm", "7 cm", "10 cm")))
C(Carte("v70-300-28", "300-08", "signes", "Cancer du col", "unique", 7,
    "Cancer du col avec hydronéphrose : quel stade FIGO ?",
    ["IIIB"],
    ["Paroi pelvienne", "Radiochimiothérapie"],
    "Sémiologie",
    "IVA : vessie, rectum.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+IIIB", "IA", "IIA", "IVB")))
C(Carte("v71-300-01", "300-01", "etiologies", "Agent causal", "unique", 4,
    "Quel virus persistant explique presque tous les cancers du col ?",
    ["HPV oncogène"],
    ["Rapports sexuels", "16 et 18"],
    "Virus",
    "L’infection guérit seule neuf fois sur dix en deux ans. Seule la persistance conduit au cancer.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+HPV oncogène", "HSV-2", "VIH", "CMV")))
C(Carte("v71-300-02", "300-01", "signes", "Métrorragies provoquées", "unique", 3,
    "Spéculum sur un col bourgeonnant : quel symptôme a fait consulter ?",
    ["Saignement après les rapports"],
    ["Provoqué", "Col au spéculum"],
    "Symptôme",
    "Tout saignement de ce type impose de voir le col, quel que soit le dernier frottis.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+Saignement après les rapports", "Aménorrhée", "Douleur des seins", "Brûlure urinaire")))
C(Carte("v71-300-03", "300-05", "mecanismes", "Zone qui blanchit", "unique", 5,
    "Quel produit blanchit une dysplasie du col ?",
    ["Acide acétique"],
    ["Dilué à 3-5 %", "Première étape de la colposcopie"],
    "Produit",
    "La biopsie vise la zone blanche la plus marquée.",
    ("HAS · Évolution des recommandations de dépistage du cancer du col de l’utérus, 2019", "https://www.has-sante.fr"), saisie=unique("+Acide acétique", "Lugol", "Bleu de méthylène", "Fluorescéine")))
C(Carte("v71-300-04", "300-05", "imagerie", "Sans spéculum", "unique", 4,
    "Comment dépister Chlamydia ou HPV sans examen gynécologique ?",
    ["Autoprélèvement vaginal"],
    ["Fait par la femme", "Aussi performant pour l’HPV"],
    "Moyen",
    "Un kit peut être envoyé à celles qui ne se font pas dépister.",
    ("HAS · Évolution des recommandations de dépistage du cancer du col de l’utérus, 2019", "https://www.has-sante.fr"), saisie=unique("+Autoprélèvement vaginal", "Prise de sang", "Échographie", "Palper abdominal")))
C(Carte("v71-300-05", "300-05", "germes", "Vaccin bivalent", "unique", 5,
    "Quels HPV contenait le vaccin bivalent ?",
    ["16 et 18"],
    ["Haut risque", "Sept cancers du col sur dix"],
    "Types",
    "Le vaccin actuel en couvre neuf, dont 6 et 11.",
    ("HAS · Évolution des recommandations de dépistage du cancer du col de l’utérus, 2019", "https://www.has-sante.fr"), saisie=unique("+16 et 18", "6 et 11", "31 et 33", "42 et 44")))
C(Carte("v71-300-06", "300-12", "etiologies", "Trop d’œstrogènes venus de la graisse", "unique", 1,
    "Cancer de l’endomètre : quel trouble nutritionnel l’explique dans quatre cas sur dix ?",
    ["Obésité"],
    ["Aromatase du tissu gras", "Diabète souvent associé"],
    "Facteur",
    "Le tissu gras fabrique des œstrogènes par l’aromatase.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Obésité", "Dénutrition", "Carence en fer", "Hypocholestérolémie")))
C(Carte("v71-300-07", "300-12", "seuils", "Une ligne trop épaisse", "unique", 1,
    "Saignement après la ménopause : quelle mesure de la muqueuse fait biopsier ?",
    ["Plus de 4 mm"],
    ["Échographie endovaginale", "Sans traitement hormonal"],
    "Seuil",
    "Une muqueuse plus fine rassure, sauf récidive.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Plus de 4 mm", "Plus de 1 mm", "Plus de 15 mm", "Plus de 20 mm")))
C(Carte("v71-300-08", "300-12", "etiologies", "Protégée pour des années", "unique", 2,
    "Quel contraceptif courant divise par deux le risque de cancer du corps utérin ?",
    ["Pilule œstroprogestative"],
    ["Protection durable après l’arrêt", "Ovaire aussi"],
    "Contraception",
    "La protection dure des années après l’arrêt.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Pilule œstroprogestative", "Stérilet au cuivre", "Préservatif", "Spermicides")))
C(Carte("v71-300-09", "300-12", "mecanismes", "Une hormone de trop", "unique", 2,
    "Tumeur de la granulosa et métrorragies après 60 ans : quelle hormone épaissit la muqueuse ?",
    ["Œstrogènes"],
    ["Inhibine élevée", "Biopsie de l’endomètre"],
    "Hormone",
    "L’inhibine est un marqueur de cette tumeur.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Œstrogènes", "Progestérone", "Androgènes", "Prolactine")))
C(Carte("v71-300-10", "300-08", "imagerie", "Mesurer et voir les paramètres", "unique", 1,
    "Cancer du col : quelle imagerie juge la taille et les paramètres ?",
    ["IRM pelvienne"],
    ["Séquences T2", "Ganglions à part"],
    "Imagerie",
    "Le PET-scan complète pour les ganglions.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+IRM pelvienne", "Échographie abdominale", "Urographie intraveineuse", "Scanner sans injection")))
C(Carte("v71-300-11", "300-08", "seuils", "Une taille qui change tout", "unique", 2,
    "Cancer du col confiné : à partir de quelle taille proposer la radiochimiothérapie ?",
    ["4 cm"],
    ["Stade IB3", "Chirurgie en dessous"],
    "Taille",
    "En dessous, la chirurgie reste possible.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+4 cm", "1 cm", "2 cm", "8 cm")))
C(Carte("v71-300-12", "300-08", "scores", "Un rein qui se dilate", "unique", 2,
    "Tumeur du col et uretère comprimé : quel stade FIGO ?",
    ["IIIB"],
    ["Paroi pelvienne atteinte", "Néphrostomie possible"],
    "Stade",
    "L’extension à la paroi pelvienne donne le même stade.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+IIIB", "IB", "IIA", "IVB")))
C(Carte("v71-300-13", "300-13", "seuils", "Une ligne fine rassure", "unique", 2,
    "Métrorragie après la ménopause, muqueuse utérine mesurée par voie vaginale : quelle limite rassure ?",
    ["4 mm"],
    ["Femme sans traitement hormonal", "Biopsie au-delà"],
    "Limite",
    "Au-delà, on fait une biopsie.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+4 mm", "1 mm", "10 mm", "20 mm")))
C(Carte("v71-300-14", "300-13", "signes", "Du sang qui n’a plus lieu d’être", "unique", 1,
    "Tumeur du corps utérin : quel symptôme précoce la révèle neuf fois sur dix ?",
    ["Métrorragies"],
    ["Post-ménopause", "Explorer dès le premier épisode"],
    "Symptôme",
    "Tout saignement après la ménopause s’explore.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Métrorragies", "Constipation", "Leucorrhées vertes", "Douleur lombaire")))
C(Carte("v71-300-15", "300-13", "imagerie", "Regarder et prélever", "unique", 2,
    "Pipelle négative mais saignements qui récidivent à 66 ans : quelle étape ?",
    ["Hystéroscopie avec biopsies dirigées"],
    ["Vision directe de la cavité", "Polype possible"],
    "Étape",
    "La pipelle peut manquer une lésion focale.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Hystéroscopie avec biopsies dirigées", "Surveillance annuelle simple", "Traitement progestatif d’épreuve", "Frottis de contrôle")))
C(Carte("v71-300-16", "300-13", "imagerie", "Une paille de trois millimètres", "unique", 3,
    "Fine canule souple aspirant la muqueuse utérine, sans anesthésie : quel nom ?",
    ["Pipelle de Cormier"],
    ["Consultation", "Spéculum en place"],
    "Instrument",
    "Un résultat négatif n’élimine pas tout.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Pipelle de Cormier", "Pince de Pozzi", "Spatule d’Ayre", "Curette de Novak rigide")))
C(Carte("v71-300-17", "300-13", "medicaments", "Retirer l’organe et ses annexes", "unique", 1,
    "Stade I, risque faible, patiente opérable : quelle chirurgie du corps utérin ?",
    ["Hystérectomie totale"],
    ["Avec annexectomie bilatérale", "Cœlioscopie"],
    "Chirurgie",
    "On étudie le ganglion sentinelle.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Hystérectomie totale", "Conisation", "Myomectomie", "Curetage seul")))
C(Carte("v71-300-18", "300-13", "signes", "Rien à voir à l’entrée", "unique", 2,
    "Adénocarcinome utérin limité au corps : quel aspect a l’exocol à l’examen ?",
    ["Un col normal"],
    ["Saignement venant de la cavité", "Frottis souvent négatif"],
    "Aspect",
    "Un col rassurant n’exclut donc pas la maladie.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Un col normal", "Un col bourgeonnant", "Un col ulcéré", "Un col violacé")))
C(Carte("v71-300-19", "300-13", "biologie", "Sans tissu, pas de diagnostic", "unique", 1,
    "Muqueuse utérine à 14 mm après la ménopause : quel examen affirme la malignité ?",
    ["Biopsie de l’endomètre"],
    ["Pipelle ou hystéroscopie", "Histologie"],
    "Examen",
    "L’imagerie seule ne suffit pas.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Biopsie de l’endomètre", "Frottis cervical", "Dosage du CA 125", "Hystérosalpingographie")))
C(Carte("v71-300-20", "300-13", "imagerie", "Jusqu’où va la tumeur", "unique", 2,
    "Adénocarcinome endométrioïde confirmé : quelle imagerie mesure l’envahissement du muscle utérin ?",
    ["IRM pelvienne"],
    ["Infiltration du myomètre", "Adénopathies iliaques"],
    "Imagerie",
    "L’infiltration du myomètre guide le curage.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+IRM pelvienne", "Hystérographie", "Scintigraphie osseuse", "Radiographie du bassin")))
C(Carte("v71-300-21", "300-06", "signes", "Après l’amour, du sang", "unique", 1,
    "Métrorragies provoquées par les rapports : quelle tumeur rechercher en premier ?",
    ["Cancer du col utérin"],
    ["Frottis et colposcopie", "HPV 16 et 18"],
    "Tumeur",
    "Le frottis ne suffit pas devant une lésion visible.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+Cancer du col utérin", "Cancer de l’ovaire", "Cancer du corps utérin", "Cancer vulvaire")))
C(Carte("v71-300-22", "300-06", "sante-publique", "Trouvé avant tout symptôme", "unique", 1,
    "Lésion micro-invasive du col, femme sans plainte : comment l’a-t-on le plus souvent découverte ?",
    ["Dépistage"],
    ["Test HPV ou frottis", "25 à 65 ans"],
    "Circonstance",
    "Il concerne les femmes de 25 à 65 ans.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+Dépistage", "Douleurs pelviennes", "Amaigrissement", "Hématurie")))
C(Carte("v71-300-23", "300-06", "sante-publique", "Le complice du virus", "unique", 2,
    "HPV persistant et col utérin : quelle habitude de vie favorise l’évolution cancéreuse ?",
    ["Tabagisme"],
    ["Doublement du risque", "Immunité locale affaiblie"],
    "Cofacteur",
    "L’arrêt favorise l’élimination du virus.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+Tabagisme", "Café", "Sédentarité", "Régime végétarien")))
C(Carte("v71-300-24", "300-06", "signes", "Trois signes, une paroi envahie", "unique", 3,
    "Récidive pelvienne latérale d’un cancer cervical : quels trois signes réunis ?",
    ["Sciatique, œdème, urétéro-hydronéphrose"],
    ["Membre inférieur du même côté", "Stade III au moins"],
    "Triade",
    "Nerf, veine et uretère sont comprimés ensemble.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+Sciatique, œdème, urétéro-hydronéphrose", "Ascite, ictère, prurit", "Toux, dyspnée, hémoptysie", "Céphalées, vomissements, diplopie")))
C(Carte("v71-300-25", "300-13", "signes", "D’où vient ce filet rouge", "unique", 3,
    "Spéculum en place à 70 ans : quel constat désigne la cavité comme source ?",
    ["Col sain, sang endo-utérin"],
    ["Orifice cervical qui saigne", "Vulve et vagin indemnes"],
    "Constat",
    "Le toucher vaginal estime ensuite la taille de l’utérus.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Col sain, sang endo-utérin", "Col érodé, sang de contact", "Vagin atrophique, sang pariétal", "Col bourgeonnant, sang au toucher")))
C(Carte("v71-300-26", "300-06", "complications", "Les uretères pris en étau", "unique", 3,
    "Tumeur cervicale étendue aux paramètres : quelle conséquence urinaire peut l’inaugurer ?",
    ["Insuffisance rénale obstructive"],
    ["Dilatation urétérale bilatérale", "Dérivation urinaire"],
    "Complication",
    "Elle peut imposer une dérivation avant le traitement.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+Insuffisance rénale obstructive", "Syndrome néphrotique", "Néphropathie diabétique", "Tubulopathie toxique")))
C(Carte("v71-300-27", "300-04", "prises-en-charge", "Plus que les deux principaux", "unique", 2,
    "Combien de papillomavirus le vaccin français vise-t-il ?",
    ["Neuf, dont 16 et 18"],
    ["Condylomes aussi évités", "Sept types oncogènes"],
    "Génotypes",
    "Le dépistage du col reste nécessaire.",
    ("HAS · Vaccination contre les papillomavirus : élargissement du rattrapage jusqu’à 26 ans révolus, 2025", "https://www.has-sante.fr/jcms/p_3605114/"), saisie=unique("+Neuf, dont 16 et 18", "Deux, dont 6 et 11", "Quatre, dont 31 et 33", "Vingt, dont 1 et 2")))
C(Carte("v71-300-28", "300-04", "prises-en-charge", "Au collège", "unique", 1,
    "Collégienne de 12 ans : quel schéma vaccinal contre le papillomavirus ?",
    ["2 doses à 6 mois"],
    ["Avant 15 ans", "Garçons et filles"],
    "Schéma",
    "À partir de 15 ans, trois doses sont nécessaires.",
    ("HAS · Vaccination contre les papillomavirus : élargissement du rattrapage jusqu’à 26 ans révolus, 2025", "https://www.has-sante.fr/jcms/p_3605114/"), saisie=unique("+2 doses à 6 mois", "1 dose unique", "3 doses à 1 mois", "4 doses à 1 an")))
C(Carte("v71-300-29", "300-04", "seuils", "Encore temps", "unique", 2,
    "Étudiante jamais vaccinée contre le HPV : jusqu’à quel âge la rattraper ?",
    ["26 ans révolus"],
    ["Trois doses nécessaires", "Hommes et femmes"],
    "Limite",
    "La réponse immunitaire est meilleure avant les premiers rapports.",
    ("HAS · Vaccination contre les papillomavirus : élargissement du rattrapage jusqu’à 26 ans révolus, 2025", "https://www.has-sante.fr/jcms/p_3605114/"), saisie=unique("+26 ans révolus", "17 ans révolus", "21 ans révolus", "45 ans révolus")))
C(Carte("v71-300-30", "300-04", "sante-publique", "Pourquoi garder le frottis", "unique", 2,
    "Gardasil 9 : quelle part des cancers du col peut-il éviter ?",
    ["≈ 90 %"],
    ["Dépistage maintenu quand même", "Sept types oncogènes inclus"],
    "Part",
    "Les génotypes non couverts justifient le dépistage.",
    ("HAS · Vaccination contre les papillomavirus : élargissement du rattrapage jusqu’à 26 ans révolus, 2025", "https://www.has-sante.fr/jcms/p_3605114/"), saisie=unique("+≈ 90 %", "≈ 10 %", "≈ 40 %", "≈ 60 %")))
C(Carte("v71-300-31", "300-04", "medicaments", "Le nom sur la boîte", "unique", 1,
    "Quel vaccin nonavalent est injecté dans les collèges français ?",
    ["Gardasil 9"],
    ["Intramusculaire dans le deltoïde", "Remplace le quadrivalent"],
    "Vaccin",
    "Il protège aussi des condylomes et des cancers de l’anus.",
    ("HAS · Vaccination contre les papillomavirus : élargissement du rattrapage jusqu’à 26 ans révolus, 2025", "https://www.has-sante.fr/jcms/p_3605114/"), saisie=unique("+Gardasil 9", "Cervarix", "Priorix", "Infanrix hexa")))
C(Carte("v71-300-32", "300-07", "maladies", "Né à la jonction", "unique", 1,
    "HPV 16 et jonction squamocylindrique : quel cancer du col en naît surtout ?",
    ["Carcinome épidermoïde"],
    ["Huit cas sur dix", "Lésions CIN préalables"],
    "Type",
    "La dysplasie met souvent plus de dix ans à devenir invasive.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Carcinome épidermoïde", "Adénocarcinome endocervical", "Sarcome du stroma", "Lymphome du col")))
C(Carte("v71-300-33", "300-07", "scores", "Le bon classement", "unique", 1,
    "Tumeur du col avec atteinte des paramètres : quelle classification dit « stade IIB » ?",
    ["FIGO"],
    ["Gynécologues et obstétriciens", "Stades I à IV"],
    "Classification",
    "Depuis 2018, elle intègre l’imagerie et les ganglions.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+FIGO", "Gleason", "Breslow", "Ann Arbor")))
C(Carte("v71-300-34", "300-07", "sante-publique", "La forme glandulaire", "unique", 2,
    "Cancers du col nés du canal endocervical : quelle proportion environ ?",
    ["Environ 15 à 20 %"],
    ["Frottis moins performant", "Part en hausse"],
    "Proportion",
    "L’HPV 18 y est plus fréquent.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Environ 15 à 20 %", "Environ 1 %", "Environ 50 %", "Environ 80 %")))
C(Carte("v71-300-35", "300-07", "sante-publique", "Une femme encore jeune", "unique", 2,
    "Cancer invasif du col : autour de quel âge moyen survient-il ?",
    ["Environ 50 ans"],
    ["Après des années de dysplasie", "Avant le cancer de l’endomètre"],
    "Âge",
    "Le dépistage va de 25 à 65 ans.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Environ 50 ans", "Environ 25 ans", "Environ 70 ans", "Environ 85 ans")))
C(Carte("v71-300-36", "300-07", "imagerie", "Voir les paramètres", "unique", 1,
    "Tumeur du col de 3 cm : quel examen la mesure et précise son extension locale ?",
    ["IRM pelvienne"],
    ["Coupes sagittales T2", "Sans irradiation"],
    "Examen",
    "Elle remonte jusqu’aux ganglions lombo-aortiques.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+IRM pelvienne", "Radiographie du bassin", "Hystérosalpingographie", "Colposcopie")))
C(Carte("v71-300-37", "300-07", "signes", "Sur les côtés du col", "unique", 2,
    "Cancer du col : quel tissu latéral envahi oriente vers la radiochimiothérapie ?",
    ["Les paramètres"],
    ["Toucher rectal", "Stade IIB"],
    "Tissu",
    "L’uretère les traverse, d’où le risque d’hydronéphrose.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Les paramètres", "Les trompes", "Les ligaments ronds", "Les grandes lèvres")))
C(Carte("v71-300-38", "300-07", "germes", "Le second du podium", "unique", 2,
    "Tumeur glandulaire du col : quel papillomavirus rechercher en priorité ?",
    ["HPV 18"],
    ["Second type oncogène", "Visé par le vaccin"],
    "Type",
    "Avec le type 16, il cause environ 70 % des cancers du col.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+HPV 18", "HPV 6", "HPV 11", "HPV 1")))
C(Carte("v71-300-39", "300-01", "sante-publique", "Plus rare qu’à l’étage du dessus", "unique", 2,
    "Cancer du col en France : quel cancer gynécologique est plus fréquent que lui ?",
    ["Le cancer de l’endomètre"],
    ["Femme ménopausée", "Métrorragies"],
    "Cancer",
    "Le col vient aussi après l’ovaire.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+Le cancer de l’endomètre", "Le cancer de la vulve", "Le cancer du vagin", "Le cancer de la trompe")))
C(Carte("v71-300-40", "300-01", "sante-publique", "Trois sur cinq seulement", "unique", 2,
    "Cancer du col en France : quel point faible explique les cas restants ?",
    ["Un dépistage insuffisamment suivi"],
    ["Précarité", "Environ 60 %"],
    "Point faible",
    "L’incidence a pourtant baissé grâce au dépistage.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+Un dépistage insuffisamment suivi", "Un frottis peu fiable", "Un vaccin retiré", "Un virus plus agressif")))
C(Carte("v71-300-41", "300-05", "sante-publique", "Après le vaccin", "unique", 6,
    "Femme vaccinée contre les HPV avant 14 ans : que devient son frottis dès 25 ans ?",
    ["Le maintenir"],
    ["Tous les HPV ne sont pas couverts", "Même calendrier"],
    "Conduite",
    "Le test HPV remplace la cytologie à partir de 30 ans.",
    ("HAS · Évolution des recommandations de dépistage du cancer du col de l’utérus, 2019", "https://www.has-sante.fr"), saisie=unique("+Le maintenir", "Le supprimer", "Le faire une seule fois", "Le repousser à 40 ans")))
C(Carte("v71-300-42", "300-02", "mecanismes", "Un frein qui lâche", "unique", 6,
    "HPV oncogène : quelle protéine cellulaire E6 fait-elle dégrader ?",
    ["p53"],
    ["E7 inactive Rb", "Cycle cellulaire libéré"],
    "Cible",
    "Seuls les types à haut risque agissent ainsi.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+p53", "Bcl-2", "HER2", "BRCA1")))
C(Carte("v71-300-43", "300-02", "mecanismes", "Deux freins sabotés", "unique", 7,
    "HPV : quelles protéines virales bloquent p53 et Rb ?",
    ["E6 et E7"],
    ["Cycle libéré", "p16 surexprimée"],
    "Oncoprotéines",
    "La cellule entre alors en division sans contrôle.",
    ("Institut national du cancer · Cancer du col de l’utérus, cancer de l’endomètre", "https://www.e-cancer.fr"), saisie=unique("+E6 et E7", "E1 et E2", "L1 et L2", "E4 et E5")))
C(Carte("v71-300-44", "300-07", "signes", "Le doigt sent la pierre", "unique", 6,
    "Diagnostic clinique du cancer du col invasif : quel toucher du col infiltré ?",
    ["Induré"],
    ["Saignement au contact", "Biopsie du bourgeon"],
    "Consistance",
    "Le toucher rectal explore les paramètres.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Induré", "Souple", "Pulsatile", "Fluctuant")))
C(Carte("v71-300-45", "300-07", "prises-en-charge", "Le bourgeon suffit", "unique", 6,
    "Lésion bourgeonnante du col au spéculum : que faire pour affirmer le cancer ?",
    ["Une biopsie"],
    ["Sans attendre la colposcopie", "Anatomopathologie"],
    "Geste",
    "Un frottis peut être faussement rassurant.",
    ("Collège national des gynécologues et obstétriciens français · Référentiel de gynécologie, item 300", "https://www.cngof.fr"), saisie=unique("+Une biopsie", "Un frottis de contrôle", "Une hystérectomie d’emblée", "Un test HPV")))
