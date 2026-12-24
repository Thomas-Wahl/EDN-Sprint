"""Item 341 · Hémorragie méningée."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEN = ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr")
SFAR = ("SFAR, SFNR, ANARLF · Prise en charge de l’hémorragie sous-arachnoïdienne anévrysmale grave, Anaesth Crit Care Pain Med 2023", "https://sfar.org")
ESO = ("European Stroke Organisation · Guidelines for the management of intracranial aneurysms and subarachnoid haemorrhage, Cerebrovasc Dis 2013", "https://doi.org/10.1159/000346087")

LOT = Lot(items=[341], theme={341: "neuro"}, icone={341: "brain"}, etiquette={341: "Hémorragie méningée"})
C = LOT.cartes.append

C(Carte("hmen-def", "341-01", "maladies", "Définition de l’hémorragie méningée", "single", 1,
    "Où se situe le sang dans une hémorragie méningée ?",
    ["Espace sous-arachnoïdien"],
    ["Liquide cérébrospinal", "Citernes"],
    "Espace",
    "L’hémorragie méningée, ou sous-arachnoïdienne, est l’irruption de sang dans l’espace sous-arachnoïdien où circule le liquide cérébrospinal. Elle est traumatique (cause la plus fréquente globalement) ou spontanée, non traumatique, due dans environ 85 % des cas à la rupture d’un anévrisme intracrânien.",
    CEN, saisie=unique("+Espace sous-arachnoïdien", "Espace extradural", "Espace sous-dural", "Parenchyme cérébral")))
C(Carte("hmen-spont-trauma", "341-01", "maladies", "Spontanée ou traumatique", "sort", 2,
    "Hémorragie méningée spontanée ou traumatique ?",
    ["Spontanée : anévrisme ; traumatique : contusion, souvent associée"],
    ["Contexte", "Anévrisme"],
    "Mécanisme",
    "Spontanée : rupture d’anévrisme (85 %), hémorragie périmésencéphalique non anévrismale, malformation artérioveineuse, dissection, syndrome de vasoconstriction cérébrale réversible. Traumatique : après traumatisme crânien, souvent associée à des contusions, un hématome sous-dural ou extradural ; elle ne nécessite pas d’exploration anévrismale sauf doute sur la chronologie (malaise puis chute).",
    CEN, saisie=tri("Spontanée", "Traumatique", a=["Rupture d’anévrisme", "Malformation artérioveineuse", "Vasoconstriction cérébrale réversible"], b=["Chute avec contusions frontales", "Accident de la voie publique", "Hématome sous-dural associé"])))
C(Carte("hmen-causes", "341-02", "etiologies", "Causes d’hémorragie méningée", "match", 2,
    "Associe chaque aspect à la cause d’hémorragie méningée.",
    ["Citernes de la base : anévrisme ; périmésencéphalique : non anévrismale ; convexité : SVCR, amyloïde"],
    ["Topographie", "Âge"],
    "Cause",
    "Sang diffus dans les citernes de la base et les vallées sylviennes : rupture d’anévrisme. Sang limité autour du mésencéphale avec angiographie normale : hémorragie périmésencéphalique non anévrismale, bénigne. Hémorragie de la convexité : syndrome de vasoconstriction cérébrale réversible chez le sujet jeune (céphalées en coup de tonnerre répétées), angiopathie amyloïde chez le sujet âgé, thrombose veineuse cérébrale.",
    CEN, saisie=appariement(("Sang diffus des citernes de la base", "Rupture d’anévrisme"), ("Sang autour du mésencéphale, angiographie normale", "Périmésencéphalique non anévrismale"), ("Convexité, femme jeune, céphalées répétées", "Vasoconstriction cérébrale réversible"), ("Convexité, sujet de 80 ans", "Angiopathie amyloïde"))))
C(Carte("hmen-fdr", "341-02", "etiologies", "Facteurs favorisants", "multi", 2,
    "Facteurs favorisant les anévrismes intracrâniens et leur rupture ?",
    ["HTA, tabac, alcool, antécédents familiaux, polykystose rénale"],
    ["Femme", "Collagénoses"],
    "Risque",
    "Facteurs de formation et de rupture des anévrismes : HTA, tabagisme, consommation excessive d’alcool, sexe féminin, antécédents familiaux (deux apparentés du premier degré atteints : dépistage), polykystose rénale autosomique dominante, maladies du tissu conjonctif (Ehlers-Danlos vasculaire), coarctation de l’aorte, cocaïne et sympathomimétiques.",
    ESO, saisie=multiple("+Hypertension artérielle", "+Tabagisme", "+Polykystose rénale autosomique dominante", "+Antécédents familiaux d’anévrisme", "Hypercholestérolémie isolée", "Asthme")))
C(Carte("hmen-clinique", "341-03", "signes", "Présentation clinique", "multi", 1,
    "Signes typiques d’une hémorragie méningée anévrismale ?",
    ["Céphalée brutale en coup de tonnerre, syndrome méningé, vomissements"],
    ["Coup de tonnerre", "Contexte apyrétique"],
    "Clinique",
    "Céphalée brutale, intense, inhabituelle, maximale en moins d’une minute (en coup de tonnerre), souvent à l’effort, avec vomissements, raideur de nuque, photophobie, parfois perte de connaissance, crise d’épilepsie, troubles de conscience, signes focaux (paralysie du III). Le syndrome méningé peut manquer les premières heures. Une céphalée sentinelle peut précéder la rupture.",
    CEN, saisie=multiple("+Céphalée maximale en moins d’une minute", "+Vomissements", "+Raideur de nuque", "+Perte de connaissance initiale", "Fièvre élevée inaugurale", "Céphalée progressive sur une semaine")))
C(Carte("hmen-wfns", "341-03", "scores", "Gravité clinique", "single", 2,
    "Quel score évalue la gravité clinique d’une hémorragie méningée ?",
    ["Score WFNS"],
    ["Glasgow et déficit", "Pronostic"],
    "Score",
    "Le score WFNS (World Federation of Neurosurgical Societies), de I à V, repose sur le score de Glasgow et la présence d’un déficit moteur ; il est corrélé au pronostic. Les grades IV et V définissent l’hémorragie grave. L’échelle de Fisher, radiologique, évalue la quantité de sang au scanner et le risque de vasospasme.",
    SFAR, saisie=unique("+Score WFNS", "Score NIHSS", "Score ABCD2", "Score de Rankin")))
C(Carte("hmen-strategie", "341-04", "imagerie", "Stratégie diagnostique", "order", 1,
    "Classe les examens devant une céphalée en coup de tonnerre.",
    ["Scanner sans injection, ponction lombaire si normal, angioscanner"],
    ["Urgence", "Sensibilité décroissante"],
    "Stratégie",
    "Scanner cérébral sans injection en urgence. S’il est normal ou douteux avec une forte suspicion, ponction lombaire (au mieux après 6 à 12 heures pour voir la xanthochromie). Une fois l’hémorragie confirmée, angioscanner cérébral à la recherche de l’anévrisme, puis artériographie. L’IRM (FLAIR, T2*) est une alternative au scanner, plus sensible au-delà de quelques jours.",
    CEN, saisie=ordre("Scanner cérébral sans injection", "Ponction lombaire si scanner normal", "Angioscanner cérébral", "Artériographie cérébrale")))
C(Carte("hmen-scanner-delai", "341-04", "imagerie", "Sensibilité du scanner", "truefalse", 2,
    "Scanner dans l’hémorragie méningée : vrai ou faux ?",
    ["Très sensible les premières heures, sensibilité baisse ensuite"],
    ["Ponction lombaire", "Heures écoulées"],
    "Délai",
    "Le scanner sans injection a une sensibilité proche de 100 % dans les 6 premières heures, puis elle diminue (environ 50 % après une semaine) car le sang se dilue et se résorbe. Un scanner normal à distance du début ne permet pas d’éliminer une hémorragie méningée : ponction lombaire ou IRM.",
    CEN, saisie=vrai_faux("V La sensibilité est maximale les premières heures | La sensibilité augmente avec le délai", "F Un scanner normal à J5 élimine le diagnostic | Un scanner normal à J5 n’élimine pas le diagnostic", "V Une ponction lombaire suit un scanner normal si suspicion | La ponction lombaire est inutile après un scanner normal", "F Le scanner doit être injecté d’emblée | Le scanner est fait d’abord sans injection")))
C(Carte("hmen-scanner-signes", "341-05", "imagerie", "Signes scanographiques", "multi", 1,
    "Signes d’hémorragie méningée au scanner sans injection ?",
    ["Hyperdensité des citernes, vallées sylviennes, sillons"],
    ["Spontanément hyperdense", "Complications"],
    "Sang frais",
    "Le sang frais est spontanément hyperdense : hyperdensité des citernes de la base, des vallées sylviennes, de la scissure interhémisphérique et des sillons corticaux, parfois des ventricules. Rechercher hématome associé, dilatation ventriculaire (hydrocéphalie aiguë) et, par la répartition du sang, la localisation probable de l’anévrisme.",
    CEN, saisie=multiple("+Hyperdensité des citernes de la base", "+Hyperdensité des vallées sylviennes", "+Sang intraventriculaire", "+Dilatation ventriculaire", "Hypodensité des citernes", "Prise de contraste méningée")))
C(Carte("hmen-lcs", "341-06", "biologie", "LCS de l’hémorragie méningée", "sort", 1,
    "Hémorragie méningée ou ponction traumatique ?",
    ["Méningée : uniformément rouge, incoagulable, xanthochromie ; traumatique : s’éclaircit"],
    ["Trois tubes", "Surnageant"],
    "LCS",
    "Hémorragie méningée : LCS uniformément rosé ou rouge dans les trois tubes successifs, incoagulable, surnageant xanthochromique après centrifugation (pigments bilirubinés à partir de 12 heures et pendant environ 2 semaines), érythrophages. Ponction traumatique : sang qui s’éclaircit d’un tube à l’autre, coagulable, surnageant clair.",
    CEN, saisie=tri("Hémorragie méningée", "Ponction traumatique", a=["Même teinte dans les trois tubes", "Surnageant xanthochromique", "Sang incoagulable"], b=["Éclaircissement du premier au troisième tube", "Surnageant clair", "Caillot dans le tube"])))
C(Carte("hmen-xantho", "341-06", "biologie", "Xanthochromie", "slider", 3,
    "Délai minimal d’apparition de la xanthochromie (heures) ?",
    ["12 heures"],
    ["Pigments biliaires", "Spectrophotométrie"],
    "Heures",
    "La xanthochromie (teinte jaune du surnageant) résulte de la dégradation de l’hémoglobine en bilirubine ; elle apparaît vers la 12e heure et persiste environ 2 semaines. Une ponction faite trop tôt peut être difficile à distinguer d’une ponction traumatique.",
    CEN, saisie=curseur("Délai (heures)", 12, 1, 48, 1, "heures")))
C(Carte("hmen-tdm-lecture", "341-07", "imagerie", "Lecture d’un scanner", "single", 1,
    "Scanner sans injection : hyperdensité en étoile des citernes de la base. Diagnostic ?",
    ["Hémorragie sous-arachnoïdienne"],
    ["Céphalée brutale", "Pentagone de Willis"],
    "Image",
    "Une hyperdensité spontanée dessinant les citernes de la base en étoile (pentagone), étendue aux vallées sylviennes, est l’aspect typique d’une hémorragie sous-arachnoïdienne anévrismale. Un hématome sous-dural donne un croissant hyperdense contre la voûte ; un hématome extradural une lentille biconvexe.",
    CEN, saisie=unique("+Hémorragie méningée", "Hématome sous-dural aigu", "Hématome extradural", "Méningite bactérienne débutante")))
C(Carte("hmen-tdm-diff", "341-07", "imagerie", "Hémorragies intracrâniennes au scanner", "match", 2,
    "Associe chaque aspect scanographique à l’hémorragie.",
    ["Citernes : sous-arachnoïdienne ; croissant : sous-dural ; lentille : extradural"],
    ["Aspect de la collection", "Topographie"],
    "Forme",
    "Hémorragie sous-arachnoïdienne : hyperdensité moulant les citernes, scissures et sillons. Hématome sous-dural aigu : croissant hyperdense concave en dedans, franchissant les sutures. Hématome extradural : lentille biconvexe ne franchissant pas les sutures. Hématome intraparenchymateux : masse hyperdense dans le cerveau.",
    CEN, saisie=appariement(("Hyperdensité des citernes et sillons", "Sous-arachnoïdienne"), ("Croissant hyperdense", "Hématome sous-dural"), ("Lentille biconvexe", "Hématome extradural"), ("Masse hyperdense intracérébrale", "Hématome intraparenchymateux"))))
C(Carte("hmen-etio-bilan", "341-08", "imagerie", "Bilan étiologique", "truefalse", 2,
    "Bilan étiologique d’une hémorragie méningée spontanée : vrai ou faux ?",
    ["Angioscanner puis artériographie, à répéter si négative"],
    ["Anévrisme", "Périmésencéphalique"],
    "Angiographie",
    "L’angioscanner cérébral est réalisé en urgence. L’artériographie cérébrale reste l’examen de référence, et permet souvent le traitement endovasculaire dans le même temps. Si elle est normale et que le sang n’a pas une topographie périmésencéphalique, elle est répétée à une à deux semaines (anévrisme masqué par le vasospasme ou thrombosé).",
    CEN, saisie=vrai_faux("V L’artériographie est l’examen de référence | L’IRM est l’examen de référence", "V Une artériographie normale est répétée si sang diffus | Une artériographie normale n’est pas répétée", "F L’angioscanner est inutile si le scanner montre du sang | L’angioscanner recherche l’anévrisme si le scanner montre du sang", "V L’artériographie peut être thérapeutique | L’artériographie n’est que diagnostique")))
C(Carte("hmen-urgence", "341-09", "prises-en-charge", "Urgence de l’hémorragie méningée", "multi", 1,
    "Pourquoi l’hémorragie méningée est-elle une urgence vitale ?",
    ["Resaignement précoce, hydrocéphalie, mortalité élevée"],
    ["Risque précoce", "Orientation spécialisée"],
    "Urgence",
    "Mortalité d’environ un tiers, dont une partie avant l’hôpital. Le risque de resaignement est maximal dans les premières 24 heures et grève lourdement le pronostic : transfert immédiat vers un centre disposant de neurochirurgie et de neuroradiologie interventionnelle, pour sécuriser l’anévrisme au plus vite. Hydrocéphalie aiguë et hypertension intracrânienne menacent aussi d’emblée.",
    SFAR, saisie=multiple("+Resaignement surtout dans les premières 24 heures", "+Hydrocéphalie aiguë", "+Mortalité élevée", "+Transfert en centre neurochirurgical", "Risque infectieux méningé", "Évolution bénigne")))
C(Carte("hmen-symptom", "341-10", "prises-en-charge", "Traitement symptomatique initial", "multi", 1,
    "Traitement symptomatique initial d’une hémorragie méningée anévrismale ?",
    ["Antalgiques, antiémétiques, nimodipine, contrôle tensionnel, repos"],
    ["Pas d’aspirine", "Soins intensifs"],
    "Symptomatique",
    "Hospitalisation en soins intensifs neurovasculaires ou réanimation, repos au lit, antalgiques (paracétamol, morphiniques ; pas d’aspirine ni d’AINS), antiémétiques, nimodipine orale (prévention du vasospasme, pendant 21 jours), contrôle de la pression artérielle avant sécurisation de l’anévrisme, arrêt et antagonisation des anticoagulants, normovolémie et natrémie surveillée, antiépileptique seulement en cas de crise, prévention mécanique de la thrombose veineuse.",
    SFAR, saisie=multiple("+Nimodipine", "+Paracétamol et morphiniques", "+Antiémétiques", "+Antagonisation des anticoagulants", "Aspirine", "Restriction hydrique")))
C(Carte("hmen-nimodipine", "341-10", "medicaments", "Nimodipine", "single", 2,
    "Objectif de la nimodipine dans l’hémorragie méningée anévrismale ?",
    ["Prévenir l’ischémie liée au vasospasme"],
    ["21 jours", "Inhibiteur calcique"],
    "Complication à J4-J14",
    "La nimodipine, inhibiteur calcique, administrée par voie orale pendant 21 jours, améliore le pronostic en réduisant l’ischémie cérébrale retardée liée au vasospasme. Surveiller l’hypotension artérielle, à éviter.",
    ESO, saisie=unique("+Prévenir l’ischémie liée au vasospasme", "Abaisser la pression intracrânienne", "Prévenir les crises d’épilepsie", "Occlure l’anévrisme")))
C(Carte("hmen-etio-ttt", "341-11", "prises-en-charge", "Traitement de l’anévrisme", "single", 2,
    "Méthode privilégiée pour exclure un anévrisme rompu quand elle est possible ?",
    ["Embolisation endovasculaire par coils"],
    ["Clip chirurgical", "Dans les 24-72 heures"],
    "Exclusion",
    "L’anévrisme rompu est exclu le plus tôt possible (dans les 24 à 72 heures) pour prévenir le resaignement. L’embolisation endovasculaire par coils est privilégiée quand elle est techniquement possible (meilleur pronostic fonctionnel dans l’essai ISAT) ; sinon clip neurochirurgical, notamment en cas d’hématome à évacuer. Décision collégiale neurochirurgien et neuroradiologue.",
    ESO, saisie=unique("+Embolisation endovasculaire par coils", "Clip chirurgical", "Surveillance et traitement à 3 mois", "Fibrinolyse")))
C(Carte("hmen-complic", "341-12", "complications", "Complications évolutives", "match", 2,
    "Associe chaque complication à sa période de survenue habituelle.",
    ["Resaignement : premières heures ; hydrocéphalie aiguë : précoce ; vasospasme : J4-J14"],
    ["Calendrier", "Doppler transcrânien"],
    "Délai",
    "Resaignement : surtout dans les premières 24 heures, avant exclusion de l’anévrisme. Hydrocéphalie aiguë : précoce, par obstruction des voies du LCS (dérivation ventriculaire externe). Vasospasme et ischémie cérébrale retardée : entre le 4e et le 14e jour, surveillés par doppler transcrânien et examen neurologique. Hydrocéphalie chronique : à distance, par défaut de résorption.",
    SFAR, saisie=appariement(("Resaignement", "Premières 24 heures"), ("Vasospasme", "Du 4e au 14e jour"), ("Hydrocéphalie chronique", "Plusieurs semaines après"))))
C(Carte("hmen-complic-autres", "341-12", "complications", "Complications systémiques", "multi", 3,
    "Complications générales d’une hémorragie méningée grave ?",
    ["Hyponatrémie, cardiomyopathie de stress, œdème pulmonaire neurogénique, crises"],
    ["Natrémie", "ECG"],
    "Systémique",
    "Complications générales : hyponatrémie (sécrétion inappropriée d’ADH ou perte de sel cérébrale, à ne pas traiter par restriction hydrique pendant la période de vasospasme), troubles de la repolarisation et cardiomyopathie de stress (tako-tsubo), œdème pulmonaire neurogénique, crises d’épilepsie, hyperthermie, infections. Séquelles cognitives fréquentes à long terme.",
    SFAR, saisie=multiple("+Hyponatrémie", "+Cardiomyopathie de stress", "+Œdème pulmonaire neurogénique", "+Crises d’épilepsie", "Hyperkaliémie majeure", "Thrombopénie profonde")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "hmen-clinique": "hsa-tableau",
    "hmen-strategie": "hsa-scanner",
    "hmen-scanner-signes": "hsa-citernes",
    "hmen-def": "edn-341-01-v58",
    "hmen-causes": "lot-341-02",
    "hmen-lcs": "lot-341-06",
    "hmen-etio-bilan": "lot-341-08",
    "hmen-urgence": "lot-341-09",
    "hmen-symptom": "lot-341-10",
    "hmen-etio-ttt": "lot-341-11",
    "hmen-complic": "lot-341-12"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("hmen-v-resaign", "341-09", "complications", "Urgence de l’hémorragie méningée", "single", 5,
    "Hémorragie méningée anévrismale : complication précoce la plus redoutée ?",
    ["Resaignement"],
    ["Anévrisme", "24 heures", "Sécurisation"],
    "Exclusion rapide",
    "L’hémorragie méningée est une urgence vitale : resaignement maximal dans les premières 24 heures (mortalité élevée), d’où la sécurisation précoce de l’anévrisme (embolisation ou clip). Autres complications : hydrocéphalie aiguë, vasospasme (J4-J14), hyponatrémie, épilepsie.",
    SFAR, saisie=unique("+Resaignement", "Vasospasme artériel retardé", "Hyponatrémie par perte de sel", "Crise d’épilepsie secondaire")))
C(Carte("hmen-v-scan", "341-05", "imagerie", "Scanner de l’hémorragie méningée", "truefalse", 5,
    "Scanner sans injection et hémorragie méningée : vrai ou faux ?",
    ["Hyperdensité des espaces sous-arachnoïdiens"],
    ["Citernes", "Densité", "Délai"],
    "Spontanément hyperdense",
    "Au scanner sans injection, le sang récent est spontanément hyperdense dans les citernes de la base, les vallées sylviennes et les sillons corticaux. La sensibilité est maximale dans les 6 premières heures puis diminue : un scanner normal avec forte suspicion impose une ponction lombaire.",
    CEN, saisie=vrai_faux("V Le sang récent est hyperdense sans injection | Le sang récent est hypodense sans injection",
                          "V La sensibilité du scanner diminue avec le délai | La sensibilité du scanner augmente avec le délai",
                          "V Un scanner normal avec forte suspicion impose une ponction lombaire | Un scanner normal avec forte suspicion permet le retour à domicile")))
C(Carte("hmen-w-urg1", "341-09", "prises-en-charge", "Urgence de l’hémorragie méningée", "single", 6,
    "Hémorragie méningée anévrismale : délai de sécurisation de l’anévrisme ?",
    ["Dans les 24 à 72 heures"],
    ["Resaignement", "Embolisation", "Précoce"],
    "Prévention du resaignement",
    "Hémorragie méningée : urgence vitale (resaignement, hydrocéphalie, vasospasme). Prise en charge en centre neurovasculaire, traitement de l’anévrisme le plus tôt possible (embolisation endovasculaire en première intention ou clip chirurgical), idéalement dans les 24-72 h.",
    ESO, saisie=unique("+Dans les 24 à 72 heures", "Après 3 semaines", "Après 6 mois", "Si resaignement")))
C(Carte("hmen-w-urg2", "341-09", "complications", "Urgence de l’hémorragie méningée", "single", 6,
    "Hémorragie méningée, aggravation à J7 avec déficit focal : complication ?",
    ["Vasospasme"],
    ["Doppler transcrânien", "Ischémie retardée", "J4-J14"],
    "Complication retardée",
    "Complications : resaignement (précoce, mortalité élevée), hydrocéphalie aiguë (dérivation ventriculaire), vasospasme avec ischémie cérébrale retardée (J4-J14, prévenu par la nimodipine), hyponatrémie, troubles cardiaques, crises.",
    SFAR, saisie=unique("+Vasospasme", "Resaignement", "Méningite", "Thrombose veineuse cérébrale")))
C(Carte("hmen-w-tdm", "341-05", "imagerie", "Scanner sans injection", "single", 6,
    "Hémorragie méningée : sensibilité du scanner dans les 6 premières heures ?",
    ["Proche de 100 %"],
    ["Délai", "Hyperdensité", "Décroissance"],
    "Performance",
    "Scanner cérébral sans injection : hyperdensité spontanée des espaces sous-arachnoïdiens (citernes de la base, vallées sylviennes, sillons) ; sensibilité proche de 100 % dans les 6 premières heures, puis décroissante (≈ 50 % à J7).",
    CEN, saisie=unique("+Proche de 100 %", "≈ 50 %", "≈ 20 %", "≈ 5 %")))
C(Carte("hmen-w-ttt", "341-10", "medicaments", "Traitement initial", "single", 6,
    "Hémorragie méningée anévrismale : médicament prévenant l’ischémie retardée ?",
    ["Nimodipine"],
    ["Inhibiteur calcique", "Oral", "21 jours"],
    "Prévention",
    "Traitement symptomatique : repos, antalgiques (paracétamol, morphiniques), antiémétiques, contrôle tensionnel (PAS < 160 mmHg avant sécurisation), nimodipine orale 21 jours, maintien de la normovolémie et de la natrémie, prévention des crises si besoin ; pas d’antiagrégant.",
    SFAR, saisie=unique("+Nimodipine", "Aspirine", "Héparine curative", "Mannitol de principe")))
C(Carte("hmen-w-clin", "341-03", "signes", "Présentation clinique", "single", 6,
    "Hémorragie méningée : céphalée typique ?",
    ["Brutale, maximale d’emblée"],
    ["Coup de tonnerre", "Effort", "Inhabituelle"],
    "Mode d’installation",
    "Hémorragie méningée : céphalée brutale, intense, inhabituelle, maximale en moins d’une minute (coup de tonnerre), vomissements, syndrome méningé (parfois retardé), troubles de vigilance, crises, signes focaux (III : anévrisme de la communicante postérieure).",
    CEN, saisie=unique("+Brutale, maximale d’emblée", "Progressive sur des semaines", "Pulsatile unilatérale", "Matinale et cédant au lever")))
C(Carte("hmen-w-strat", "341-04", "imagerie", "Stratégie d’exploration", "single", 6,
    "Hémorragie méningée confirmée au scanner : examen suivant ?",
    ["Angioscanner cérébral"],
    ["Anévrisme", "Vaisseaux", "Artériographie"],
    "Recherche de la cause",
    "Stratégie : scanner sans injection ; si normal et suspicion forte, ponction lombaire. Hémorragie confirmée : angioscanner (ou angio-IRM) pour rechercher un anévrisme, puis artériographie cérébrale (référence, et traitement endovasculaire).",
    ESO, saisie=unique("+Angioscanner cérébral", "Électroencéphalogramme", "Doppler des troncs supra-aortiques", "IRM médullaire")))
C(Carte("hmen-w-lcs", "341-06", "biologie", "Liquide cérébrospinal", "single", 6,
    "Argument pour une hémorragie méningée plutôt qu’une ponction traumatique ?",
    ["Xanthochromie du surnageant"],
    ["Pigments", "Bilirubine", "Centrifugation"],
    "Interprétation du LCS",
    "LCS de l’hémorragie méningée : liquide uniformément rosé dans les 3 tubes, ne coagulant pas, surnageant xanthochromique après centrifugation (dès 6-12 h, pigments biliaires). Ponction traumatique : éclaircissement progressif d’un tube à l’autre, surnageant clair.",
    CEN, saisie=unique("+Xanthochromie du surnageant", "Éclaircissement entre les tubes", "Caillot dans le tube", "Surnageant clair après centrifugation")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("hmen-y-ur1", "341-09", "complications", "Complications précoces", "multi", 4,
    "Hémorragie méningée : complications menaçant d’emblée ?",
    ["Resaignement", "Hydrocéphalie aiguë", "Hypertension intracrânienne"],
    ["Anévrisme", "Ventricules", "Pression"],
    "Urgence vitale",
    "L’hémorragie méningée est une urgence vitale : mortalité élevée, dont une partie avant l’hôpital ; resaignement précoce, hydrocéphalie aiguë et hypertension intracrânienne menacent d’emblée ; vasospasme avec ischémie cérébrale retardée ensuite.",
    CEN, saisie=multiple("+Resaignement", "+Hydrocéphalie aiguë", "+Hypertension intracrânienne", "Syndrome du canal carpien", "Névralgie d’Arnold")))
C(Carte("hmen-y-ur2", "341-09", "prises-en-charge", "Sécurisation de l’anévrisme", "single", 5,
    "Anévrisme rompu : technique de sécurisation de première intention ?",
    ["Embolisation endovasculaire"],
    ["Neuroradiologie", "Coils", "Cathéter"],
    "Traitement",
    "Prise en charge en centre neurovasculaire disposant de neuroradiologie interventionnelle ; traitement de l’anévrisme le plus tôt possible, par embolisation endovasculaire en première intention (chirurgie si inaccessible).",
    ESO, saisie=unique("+Embolisation endovasculaire", "Thrombolyse intraveineuse", "Ponctions lombaires", "Anticoagulation curative")))
C(Carte("hmen-y-ur3", "341-09", "complications", "Ischémie retardée", "truefalse", 5,
    "Vasospasme après hémorragie méningée : vrai ou faux ?",
    ["Vrai"],
    ["Jours", "Ischémie", "Pronostic"],
    "Vasospasme",
    "Le vasospasme survient surtout entre J4 et J14 ; l’ischémie cérébrale retardée qu’il entraîne grève lourdement le pronostic.",
    ESO, saisie=vrai_faux("V Il survient surtout entre J4 et J14 | Il survient surtout dans la première heure",
                         "V Il grève lourdement le pronostic | Il est sans conséquence sur le pronostic",
                         "V Il entraîne une ischémie cérébrale retardée | Il entraîne une hémorragie cérébrale retardée")))
C(Carte("hmen-y-tt1", "341-10", "medicaments", "Nimodipine", "truefalse", 5,
    "Nimodipine dans l’hémorragie méningée anévrismale : vrai ou faux ?",
    ["Vrai"],
    ["Durée", "Voie", "Tension"],
    "Neuroprotection",
    "Nimodipine orale pendant 21 jours : améliore le pronostic en réduisant l’ischémie cérébrale retardée liée au vasospasme ; surveiller l’hypotension artérielle.",
    ESO, saisie=vrai_faux("V Elle se donne pendant 21 jours | Elle se donne pendant 21 heures",
                         "V Elle se donne par voie orale | Elle se donne par voie intrathécale",
                         "V Elle expose à l’hypotension | Elle expose à l’hypertension")))
C(Carte("hmen-y-tt2", "341-10", "seuils", "Pression artérielle avant sécurisation", "range", 5,
    "Hémorragie méningée avant sécurisation : PAS maximale visée (mmHg) ?",
    ["160"],
    ["Resaignement", "Anévrisme", "Antihypertenseur"],
    "Contrôle tensionnel",
    "Contrôle de la pression artérielle avant sécurisation de l’anévrisme : PAS < 160 mmHg, en évitant l’hypotension.",
    ESO, saisie=curseur("PAS (mmHg)", 160, 100, 220, 10, "mmHg")))
C(Carte("hmen-y-tt3", "341-10", "prises-en-charge", "Mesures symptomatiques", "multi", 5,
    "Hémorragie méningée : mesures symptomatiques initiales ?",
    ["Soins intensifs neurovasculaires", "Prévention mécanique de la thrombose", "Antiépileptique seulement si crise"],
    ["Surveillance", "Veines", "Convulsions"],
    "Symptomatique",
    "Hospitalisation en soins intensifs neurovasculaires, antalgiques, antiémétiques, nimodipine, contrôle tensionnel, prévention mécanique de la thrombose veineuse, antiépileptique seulement en cas de crise.",
    SFAR, saisie=multiple("+Soins intensifs neurovasculaires", "+Prévention mécanique de la thrombose", "+Antiépileptique seulement si crise", "Anticoagulation curative précoce", "Aspirine à forte dose")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("hmen-z-cl1", "341-03", "scores", "Scores de gravité", "match", 5,
    "Associez le score de l’hémorragie méningée à ce qu’il évalue.",
    ["WFNS : Glasgow et déficit moteur", "Fisher : quantité de sang au scanner"],
    ["Clinique", "Imagerie", "Neurochirurgie"],
    "Scores",
    "Le score WFNS (World Federation of Neurosurgical Societies) repose sur le score de Glasgow et la présence d’un déficit moteur ; le score de Fisher évalue la quantité de sang au scanner (risque de vasospasme).",
    SFAR, saisie=appariement(("Score WFNS", "Glasgow et déficit moteur"), ("Score de Fisher", "Quantité de sang au scanner"), ("Score de Glasgow", "Niveau de conscience"))))
C(Carte("hmen-z-cl2", "341-03", "signes", "Formes trompeuses", "truefalse", 5,
    "Hémorragie méningée : vrai ou faux ?",
    ["Vrai"],
    ["Délai", "Avertissement", "Nuque"],
    "Pièges",
    "Le syndrome méningé peut manquer les premières heures ; une céphalée sentinelle peut précéder la rupture ; toute céphalée brutale impose un scanner cérébral sans injection, puis ponction lombaire s’il est normal.",
    CEN, saisie=vrai_faux("V Le syndrome méningé peut manquer au début | Le syndrome méningé est présent dès la première minute",
                          "V Une céphalée sentinelle peut précéder la rupture | Une céphalée sentinelle écarte un anévrisme",
                          "V Un scanner normal impose une ponction lombaire | Un scanner normal élimine le diagnostic")))
C(Carte("hmen-z-cl3", "341-03", "imagerie", "Diagnostic", "order", 5,
    "Céphalée brutale en coup de tonnerre : ordre des examens ?",
    ["Scanner cérébral sans injection", "Ponction lombaire si scanner normal", "Angioscanner pour l’anévrisme"],
    ["Sang", "LCS", "Vaisseaux"],
    "Séquence",
    "Scanner cérébral sans injection en urgence ; s’il est normal, ponction lombaire (xanthochromie) ; une fois l’hémorragie confirmée, angioscanner ou artériographie à la recherche de l’anévrisme.",
    CEN, saisie=ordre("Scanner cérébral sans injection", "Ponction lombaire si scanner normal", "Angioscanner cérébral")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("hmen-j-def1", "341-01", "etiologies", "HM traumatique", "single", 5,
    "Hémorragie méningée post-traumatique certaine : exploration anévrismale ?",
    ["Pas nécessaire"],
    ["Chronologie", "Contusion", "Traumatisme"],
    "Conduite",
    "L’hémorragie méningée est l’irruption de sang dans l’espace sous-arachnoïdien ; spontanée, elle est due le plus souvent à une rupture d’anévrisme ; traumatique, elle accompagne des contusions et ne nécessite pas d’exploration anévrismale sauf doute sur la chronologie (malaise ayant causé la chute).",
    CEN, saisie=unique("+Pas nécessaire", "Artériographie en urgence", "IRM médullaire", "Doppler transcrânien quotidien")))
C(Carte("hmen-j-def2", "341-01", "etiologies", "HM spontanée : cause", "single", 3,
    "Hémorragie méningée spontanée : cause principale ?",
    ["Rupture d’anévrisme"],
    ["Artériel", "Polygone de Willis", "Sac"],
    "Cause",
    "La rupture d’un anévrisme intracrânien est la cause de 85 % des hémorragies méningées spontanées.",
    CEN, saisie=unique("+Rupture d’anévrisme", "Hypertension artérielle", "Tumeur cérébrale", "Angiopathie amyloïde")))
C(Carte("hmen-j-str1", "341-04", "imagerie", "Scanner douteux", "single", 5,
    "Céphalée en coup de tonnerre, scanner normal à 10 h : examen suivant ?",
    ["Ponction lombaire"],
    ["LCS", "Xanthochromie", "Sensibilité"],
    "Stratégie",
    "Stratégie : scanner cérébral sans injection en urgence ; si normal ou douteux avec une forte suspicion, ponction lombaire, au mieux après 6 à 12 heures pour voir la xanthochromie ; si hémorragie confirmée, angioscanner cérébral.",
    CEN, saisie=unique("+Ponction lombaire", "Retour à domicile", "EEG", "Doppler cervical")))
C(Carte("hmen-j-lcs1", "341-06", "biologie", "Épreuve des trois tubes", "single", 5,
    "Ponction traumatique : évolution de la coloration sur les tubes successifs ?",
    ["Éclaircissement progressif"],
    ["Trois tubes", "Hématies", "Décroissance"],
    "Distinction",
    "Hémorragie méningée : LCS uniformément rouge dans les tubes successifs, incoagulable, xanthochromie (pigments bilirubinés à partir de 12 heures) ; ponction traumatique : éclaircissement progressif, surnageant clair ; une ponction faite trop tôt peut être difficile à distinguer.",
    CEN, saisie=unique("+Éclaircissement progressif", "Coloration uniforme", "Coloration croissante", "Coagulation")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("hmen-g-tdm1", "341-07", "imagerie", "HSA : scanner normal", "single", 6,
    "Céphalée en coup de tonnerre, scanner sans injection normal à 10 h : suite ?",
    ["Ponction lombaire"],
    ["Délai", "Sensibilité"],
    "Second temps",
    "La sensibilité du scanner sans injection baisse avec le délai (proche de 100 % les 6 premières heures puis diminue) : si scanner normal et suspicion d’HSA, ponction lombaire (xanthochromie, pigments) ; angioscanner pour rechercher l’anévrisme.",
    CEN, saisie=unique("+Ponction lombaire", "Retour à domicile avec antalgiques", "EEG de veille standard", "Scanner de contrôle à J7")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("hmen-b-anv1", "341-11", "prises-en-charge", "Exclusion de l’anévrisme rompu", "single", 4,
    "Anévrisme rompu : délai d’exclusion ?",
    ["24 à 72 heures"],
    ["Resaignement", "Précoce"],
    "Délai",
    "L’anévrisme rompu est exclu le plus tôt possible, dans les 24 à 72 heures, pour prévenir le resaignement : embolisation endovasculaire en première intention (meilleur pronostic fonctionnel dans l’essai ISAT), sinon clip neurochirurgical, après décision collégiale neurochirurgien-neuroradiologue.",
    ESO, saisie=unique("+24 à 72 heures", "Après 3 semaines de repos", "Après 6 mois", "Pas d’exclusion")))
C(Carte("hmen-b-anv2", "341-11", "prises-en-charge", "Embolisation ou clip", "single", 4,
    "Anévrisme rompu : technique de première intention ?",
    ["Embolisation"],
    ["ISAT", "Endovasculaire"],
    "Technique",
    "L’essai ISAT a montré un meilleur pronostic fonctionnel de l’embolisation endovasculaire (coils) par rapport au clip, réservé aux anévrismes non embolisables.",
    CEN, saisie=unique("+Embolisation", "Clip neurochirurgical", "Ligature carotidienne", "Radiochirurgie")))
C(Carte("hmen-b-anv3", "341-11", "prises-en-charge", "But de l’exclusion", "single", 5,
    "Exclusion précoce d’un anévrisme rompu : complication prévenue ?",
    ["Resaignement"],
    ["Mortalité", "Premiers jours"],
    "Objectif",
    "Le resaignement, maximal dans les premiers jours, est très grave : l’exclusion précoce le prévient. Le vasospasme, lui, est prévenu par la nimodipine.",
    SFAR, saisie=unique("+Resaignement", "Vasospasme", "Hydrocéphalie chronique", "Hyponatrémie")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("hmen-r-exp1", "341-08", "imagerie", "Hémorragie méningée : bilan étiologique", "truefalse", 5,
    "Hémorragie méningée, recherche d’anévrisme : vrai ou faux ?",
    ["Évaluer"],
    ["Périmésencéphalique", "Vasospasme"],
    "Exploration",
    "Angioscanner cérébral en urgence ; artériographie, qui permet souvent le traitement endovasculaire dans le même temps ; si elle est négative et que le sang n’a pas une topographie périmésencéphalique, elle est répétée à une à deux semaines (anévrisme masqué par le vasospasme ou thrombosé).",
    CEN, saisie=vrai_faux("V Artériographie répétée si sang non périmésencéphalique | Artériographie répétée si sang périmésencéphalique", "V Anévrisme masqué par le vasospasme possible | Anévrisme visible dès la première artériographie quel que soit le vasospasme", "V Traitement endovasculaire dans le même temps | Traitement endovasculaire différé de 3 mois")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("hmen-t-cmp1", "341-12", "complications", "Complications de l’hémorragie méningée", "match", 4,
    "Hémorragie méningée : complication et délai ?",
    ["Appariement"],
    ["Évolution", "Anévrisme"],
    "Complications",
    "Resaignement : précoce, avant exclusion de l’anévrisme. Hydrocéphalie aiguë : dérivation ventriculaire externe. Vasospasme et ischémie cérébrale retardée : J4-J14, surveillés par doppler transcrânien, prévenus par la nimodipine. Hyponatrémie (perte de sel), à ne pas traiter par restriction hydrique pendant la période de vasospasme. Séquelles cognitives fréquentes à long terme.",
    CEN, saisie=appariement(("Avant exclusion de l’anévrisme", "Resaignement"), ("J4 à J14", "Vasospasme"), ("Dilatation ventriculaire", "Dérivation externe"))))
C(Carte("hmen-t-cmp2", "341-12", "biologie", "Hyponatrémie et hémorragie méningée", "single", 5,
    "Hémorragie méningée avec hyponatrémie : traitement à éviter ?",
    ["Restriction hydrique"],
    ["Vasospasme", "Sel"],
    "Complications",
    "L’hyponatrémie de l’hémorragie méningée est souvent liée à une perte de sel : ne pas la traiter par restriction hydrique pendant la période de vasospasme (risque d’ischémie) ; apports sodés.",
    CEN, saisie=unique("+Restriction hydrique", "Apports sodés", "Sérum salé isotonique", "Fludrocortisone orale")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("hmen-i-eti1", "341-02", "etiologies", "Hémorragie méningée : causes", "match", 4,
    "Aspect de l’hémorragie méningée et cause : appariez.",
    ["Appariement"],
    ["Céphalée", "Scanner"],
    "Étiologies",
    "Rupture d’anévrisme : cause principale (≈ 85 %), sang dans les citernes de la base et les vallées sylviennes. Hémorragie périmésencéphalique non anévrismale : bon pronostic. Hémorragie de la convexité : syndrome de vasoconstriction cérébrale réversible, angiopathie amyloïde, thrombose veineuse cérébrale. Traumatisme : cause la plus fréquente toutes causes confondues.",
    CEN, saisie=appariement(("Citernes et vallées sylviennes", "Rupture d’anévrisme"), ("Sang périmésencéphalique isolé", "Origine non anévrismale"), ("Convexité chez une femme jeune", "Vasoconstriction réversible"), ("Contexte de chute", "Traumatisme"))))
C(Carte("hmen-i-eti2", "341-02", "etiologies", "Anévrismes intracrâniens : facteurs", "multiple", 4,
    "Anévrisme intracrânien : facteurs de risque de rupture ou de formation ?",
    ["Tabagisme", "HTA", "Consommation excessive d’alcool", "Deux apparentés du premier degré atteints"],
    ["Conjonctif", "Polykystose"],
    "Facteurs",
    "Facteurs favorisants : tabagisme, HTA, consommation excessive d’alcool, sexe féminin, antécédents familiaux (deux apparentés du premier degré atteints → dépistage), polykystose rénale autosomique dominante, maladies du tissu conjonctif (Ehlers-Danlos vasculaire), cocaïne.",
    CEN, saisie=multiple("+Tabagisme", "+HTA", "+Consommation excessive d’alcool", "+Deux apparentés du premier degré atteints", "Hypothyroïdie", "Asthme")))
C(Carte("hmen-i-eti3", "341-02", "etiologies", "Hémorragie méningée et terrain", "multiple", 5,
    "Maladies associées aux anévrismes intracrâniens ?",
    ["Polykystose rénale autosomique dominante", "Ehlers-Danlos vasculaire", "Coarctation de l’aorte", "Dysplasie fibromusculaire"],
    ["Dépistage", "Angio-IRM"],
    "Terrain",
    "Maladies associées : polykystose rénale autosomique dominante, maladies du tissu conjonctif (Ehlers-Danlos vasculaire, Marfan), coarctation de l’aorte, dysplasie fibromusculaire ; dépistage par angio-IRM selon le contexte familial.",
    CEN, saisie=multiple("+Polykystose rénale autosomique dominante", "+Ehlers-Danlos vasculaire", "+Coarctation de l’aorte", "+Dysplasie fibromusculaire", "Maladie de Basedow", "Sclérose en plaques")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("hmen-n2-tdm1", "341-07", "imagerie", "Scanner de l’hémorragie méningée", "truefalse", 3,
    "Scanner sans injection et hémorragie sous-arachnoïdienne : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Citernes", "Imagerie"],
    "Scanner",
    "Hyperdensité spontanée dessinant les citernes de la base en étoile, étendue aux vallées sylviennes. Sensibilité proche de 100 % les 6 premières heures, baisse avec le délai : ponction lombaire si scanner normal et suspicion forte. Puis angioscanner pour rechercher l’anévrisme.",
    CEN, saisie=vrai_faux("V Hyperdensité spontanée | Hypodensité spontanée", "V Sensibilité baisse avec le délai | Sensibilité croît avec le délai", "V Angioscanner pour l’anévrisme | IRM de diffusion pour l’anévrisme")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("hmen-q2-pl1", "341-04", "biologie", "Hémorragie méningée : PL", "truefalse", 3,
    "Ponction lombaire dans l’hémorragie méningée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["LCR", "Céphalée"],
    "PL",
    "PL si scanner normal ou douteux avec une forte suspicion, au mieux après 6 à 12 heures pour voir la xanthochromie (pigments) ; liquide uniformément rosé, incoagulable. La sensibilité du scanner diminue avec le temps (environ 50 % après une semaine) ; l’IRM (FLAIR, T2*) est plus sensible au-delà de quelques jours. Une fois l’hémorragie confirmée : angioscanner.",
    CEN, saisie=vrai_faux("V Xanthochromie après 6 à 12 h | Xanthochromie dès la 1re heure", "V Scanner moins sensible après 1 semaine | Scanner plus sensible après 1 semaine", "V Liquide incoagulable | Liquide qui coagule dans les tubes")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("hmen-r2-sym1", "341-10", "prises-en-charge", "Hémorragie méningée : traitement initial", "truefalse", 3,
    "Traitement symptomatique de l’hémorragie méningée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Anévrisme", "Urgence"],
    "Symptomatique",
    "Traitement symptomatique initial : repos, antalgiques (pas d’aspirine ni d’AINS), nimodipine (améliore le pronostic en réduisant l’ischémie cérébrale retardée liée au vasospasme ; surveiller l’hypotension artérielle), contrôle de la pression artérielle avant sécurisation de l’anévrisme, natrémie surveillée, prévention des crises si besoin.",
    CEN, saisie=vrai_faux("V Nimodipine | Aspirine", "V Contrôle tensionnel avant sécurisation | Hypertension laissée libre", "V Natrémie surveillée | Natrémie sans intérêt")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("hmen-s2-lcr1", "341-06", "biologie", "LCS de l’hémorragie méningée", "truefalse", 3,
    "LCS dans l’hémorragie méningée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ponction", "Bilirubine"],
    "LCS",
    "Si le scanner est normal : ponction lombaire. Liquide uniformément rosé dans les 3 tubes, incoagulable ; xanthochromie (pigments bilirubinés) à partir de 12 heures, résultant de la dégradation de l’hémoglobine en bilirubine, persistant environ 2 semaines. Une ponction faite trop tôt peut être difficile à distinguer d’une ponction traumatique.",
    CEN, saisie=vrai_faux("V Uniformément rosé dans les 3 tubes | Éclaircissement du 1er au 3e tube", "V Xanthochromie dès 12 h | Xanthochromie dès 5 minutes", "V Pigments pendant ≈ 2 semaines | Pigments pendant ≈ 2 heures")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("hmen-w2-exc1", "341-11", "prises-en-charge", "Traitement de l’anévrisme rompu", "truefalse", 2,
    "Anévrisme intracrânien rompu : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Méninges", "Hémorragie"],
    "Exclusion",
    "L’anévrisme rompu est exclu le plus tôt possible (idéalement dans les 24-72 h) pour prévenir le resaignement. L’essai ISAT a montré un meilleur pronostic fonctionnel de l’embolisation endovasculaire, privilégiée si possible, sinon clip neurochirurgical (notamment en cas d’hématome à évacuer), après décision collégiale.",
    CEN, saisie=vrai_faux("V Exclusion au plus tôt | Exclusion différée à J15", "V Embolisation privilégiée si possible | Clip privilégié dans la plupart des cas", "V Décision collégiale neurochirurgien-neuroradiologue | Décision par l’urgentiste")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("hmen-x2-cpl1", "341-12", "complications", "Complications de l’hémorragie méningée", "match", 2,
    "Associer chaque complication de l’hémorragie méningée à son mécanisme.",
    ["Appariement"],
    ["Méninges", "Anévrisme"],
    "Mécanisme",
    "Complications : resaignement (exclusion précoce), hydrocéphalie aiguë par obstruction des voies du LCS ou chronique par défaut de résorption, vasospasme avec ischémie cérébrale retardée (J4-J14, surveillés par doppler transcrânien et examen neurologique), hyponatrémie. Séquelles cognitives fréquentes à long terme.",
    CEN, saisie=appariement(("Hydrocéphalie aiguë", "Obstruction des voies du LCS"), ("Hydrocéphalie chronique", "Défaut de résorption"), ("Ischémie retardée", "Vasospasme"))))

# --- couverture 2026-12 (vague 34) ---
C(Carte("hmen-b3-wfns1", "341-03", "scores", "WFNS", "unique", 2,
    "Score WFNS de l’hémorragie méningée : éléments ?",
    ["Glasgow et déficit moteur"],
    ["Hémorragie", "Score"],
    "Éléments",
    "Hémorragie méningée : céphalée brutale en coup de tonnerre, maximale d’emblée, vomissements, syndrome méningé, crise d’épilepsie, troubles de vigilance ; score WFNS (World Federation of Neurosurgical Societies, fondé sur le Glasgow et le déficit moteur), les grades IV-V définissent l’hémorragie grave ; scanner sans injection puis angioscanner ou artériographie à la recherche de l’anévrisme une fois l’hémorragie confirmée ; paralysie du III : anévrisme de la communicante postérieure.",
    CEN, saisie=unique("+Glasgow et déficit moteur", "Volume du saignement au scanner", "Âge et tension artérielle", "Taille de l’anévrisme")))
C(Carte("hmen-b3-trau1", "341-01", "etiologies", "Hémorragie méningée traumatique", "unique", 2,
    "Hémorragie méningée : cause la plus fréquente toutes origines confondues ?",
    ["Traumatisme crânien"],
    ["Hémorragie", "Cause"],
    "Fréquente",
    "L’hémorragie méningée est l’irruption de sang dans l’espace sous-arachnoïdien où circule le liquide cérébrospinal ; traumatique (cause la plus fréquente globalement, après traumatisme crânien) ou spontanée (rupture d’anévrisme dans 85 %) ; se demander si un malaise ayant causé la chute ne révèle pas une hémorragie spontanée.",
    CEN, saisie=unique("+Traumatisme crânien", "Rupture d’anévrisme", "Malformation artérioveineuse", "Angiopathie amyloïde")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("hmen-d3-tdm1", "341-07", "imagerie", "HSA : scanner", "truefalse", 2,
    "Scanner sans injection et HSA : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Céphalée", "Scanner"],
    "Scanner",
    "Hémorragie sous-arachnoïdienne : scanner cérébral sans injection en urgence : hyperdensité spontanée des citernes de la base, des sillons et des scissures ; sensibilité proche de 100 % dans les 6 premières heures, puis décroissante ; si scanner normal et suspicion forte : ponction lombaire (au moins 6 à 12 h après le début : xanthochromie) ; hématome sous-dural : croissant hyperdense.",
    CEN, saisie=vrai_faux("V Sensibilité maximale les premières heures | Sensibilité maximale après une semaine", "V Ponction lombaire si normal et suspicion | Arrêt du bilan si normal", "F Hyperdensité en croissant | Hyperdensité des citernes")))
C(Carte("hmen-d3-eti1", "341-08", "imagerie", "HSA : bilan étiologique", "order", 2,
    "HSA spontanée : bilan étiologique dans l’ordre ?",
    ["Ordre"],
    ["Céphalée", "Anévrisme"],
    "Ordre",
    "Bilan étiologique d’une hémorragie méningée spontanée : angioscanner cérébral en urgence (recherche d’anévrisme), artériographie cérébrale (examen de référence, en vue du traitement endovasculaire), répétée à distance (≈ 2 semaines) si négative ; IRM cérébrale et médullaire si bilan toujours négatif.",
    CEN, saisie=ordre("Angioscanner cérébral", "Artériographie cérébrale", "Artériographie répétée à distance", "IRM cérébrale et médullaire")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("hmen-h3-pl1", "341-04", "biologie", "Hémorragie méningée : ponction lombaire", "truefalse", 3,
    "Ponction lombaire et hémorragie méningée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Méninges", "LCR"],
    "PL",
    "Hémorragie méningée : scanner en premier ; ponction lombaire si scanner normal ou douteux avec une forte suspicion : liquide uniformément rosé, incoagulable, xanthochromie (plus sensible au-delà de quelques jours) ; la sensibilité du scanner est maximale précocement puis elle diminue car le sang se dilue ; une fois l’hémorragie confirmée : angioscanner puis artériographie cérébrale.",
    CEN, saisie=vrai_faux("V PL si scanner normal et forte suspicion | PL avant le scanner", "V Liquide uniformément rosé | Liquide qui s’éclaircit dans les tubes successifs", "F Scanner plus sensible au-delà de quelques jours | Sensibilité du scanner qui diminue avec le temps")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("hmen-i3-def1", "341-01", "maladies", "Hémorragie méningée : définition", "truefalse", 2,
    "Hémorragie sous-arachnoïdienne : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cerveau", "Sang"],
    "Définition",
    "L’hémorragie méningée est l’irruption de sang dans l’espace sous-arachnoïdien où circule le liquide cérébrospinal ; traumatique (cause la plus fréquente globalement : elle ne nécessite pas d’exploration anévrismale sauf doute sur la chronologie : se demander si un malaise ayant causé la chute ne révèle pas une hémorragie spontanée) ou spontanée (rupture d’anévrisme surtout, dissection).",
    CEN, saisie=vrai_faux("V Traumatique : cause la plus fréquente | Anévrismale : cause la plus fréquente globalement", "V Sang dans l’espace sous-arachnoïdien | Sang dans l’espace extradural", "F Exploration anévrismale si traumatisme évident | Exploration si doute sur un malaise initial")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("hmen-k3-urg1", "341-09", "prises-en-charge", "Hémorragie méningée : urgence", "truefalse", 2,
    "Hémorragie méningée anévrismale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Céphalée", "Anévrisme"],
    "Resaignement",
    "Le risque de resaignement est maximal dans les premières 24 heures (dont une partie avant l’hôpital) : transfert immédiat vers un centre disposant de neurochirurgie et de neuroradiologie interventionnelle pour sécuriser l’anévrisme au plus vite (embolisation ou clip chirurgical) ; dérivation ventriculaire si hydrocéphalie ; nimodipine.",
    CEN, saisie=vrai_faux("V Resaignement maximal dans les 24 premières heures | Resaignement maximal après 1 mois", "V Traitement de l’anévrisme le plus tôt possible | Traitement de l’anévrisme après 3 semaines", "F Prise en charge locale sans transfert | Transfert en centre neurovasculaire")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("hmen-t3-dve1", "341-09", "prises-en-charge", "Hémorragie méningée et hydrocéphalie", "unique", 2,
    "Hémorragie méningée avec hydrocéphalie aiguë : traitement ?",
    ["Drain externe par le crâne"],
    ["Méninges", "Ventricules"],
    "Traitement",
    "Hémorragie méningée : urgence vitale (une partie des décès survient avant l’hôpital) ; transfert en centre de neuroradiologie interventionnelle pour sécuriser l’anévrisme au plus vite (embolisation, ou clip chirurgical) ; dérivation ventriculaire si hydrocéphalie ; nimodipine pour prévenir le vasospasme.",
    CEN, saisie=unique("+Drain externe par le crâne", "Ponctions lombaires évacuatrices répétées", "Mannitol intraveineux seul", "Corticoïdes")))
C(Carte("hmen-t3-aco1", "341-05", "imagerie", "Hémorragie méningée : localisation", "unique", 2,
    "Hémorragie méningée prédominant dans la scissure interhémisphérique : anévrisme probable ?",
    ["Communicante antérieure"],
    ["Méninges", "Scanner"],
    "Localisation",
    "Scanner sans injection : hyperdensité des citernes de la base, des sillons, de la scissure interhémisphérique ; la répartition oriente vers la localisation probable de l’anévrisme (scissure interhémisphérique : communicante antérieure ; vallée sylvienne : cérébrale moyenne) ; rechercher hématome associé, hydrocéphalie aiguë.",
    CEN, saisie=unique("+Communicante antérieure", "Communicante postérieure", "Artère basilaire", "Artère cérébrale moyenne")))

# --- questions nouvelles v69 ---
C(Carte("v69-341-01", "341-05", "imagerie", "Premières cornes dilatées", "unique", 7,
    "Hémorragie méningée : quelles cornes ventriculaires se dilatent en premier ?",
    ["Temporales"],
    ["Hydrocéphalie débutante", "À regarder sur tout scanner"],
    "Signe précoce",
    "La dilatation des cornes temporales est le signe le plus précoce d’hydrocéphalie aiguë : dérivation ventriculaire externe si la conscience baisse.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Temporales", "Frontales", "Occipitales", "Quatrième ventricule")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-341-01", "341-03", "signes", "Hémorragie méningée", "unique", 4,
    "Hémorragie méningée : quelle paralysie oculaire localise l’anévrisme ?",
    ["Paralysie du III"],
    ["Communicante postérieure", "Mydriase"],
    "Sémiologie",
    "III extrinsèque et mydriase : anévrisme de la communicante postérieure.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Paralysie du III", "Paralysie du VII", "Paralysie du XII", "Paralysie du VIII")))
C(Carte("v70-341-02", "341-04", "imagerie", "Hémorragie méningée", "unique", 4,
    "Hémorragie méningée sans anévrisme à l’angioscanner : examen suivant ?",
    ["Artériographie cérébrale"],
    ["Quatre axes", "À répéter"],
    "Exploration",
    "Angiographie conventionnelle, éventuellement répétée à 1-2 semaines.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Artériographie cérébrale", "Scintigraphie osseuse", "Scintigraphie cérébrale", "Échographie cervicale")))
C(Carte("v70-341-03", "341-04", "imagerie", "Hémorragie méningée", "unique", 5,
    "Ponction lombaire après scanner normal : à quel délai du début pour la xanthochromie ?",
    ["12 heures"],
    ["Bilirubine", "Spectrophotométrie"],
    "Échéance",
    "La bilirubine apparaît après 6 à 12 heures.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+12 heures", "10 minutes", "1 heure", "2 mois")))
C(Carte("v70-341-04", "341-05", "imagerie", "Hémorragie méningée", "unique", 5,
    "Sang autour du tronc sans anévrisme : quelle forme bénigne ?",
    ["Périmésencéphalique"],
    ["Citernes prépontiques", "Bon pronostic"],
    "Imagerie",
    "Origine veineuse probable ; pronostic excellent.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Périmésencéphalique", "Sous-durale chronique", "Extradurale", "Lobaire")))
C(Carte("v70-341-05", "341-05", "imagerie", "Hémorragie méningée", "unique", 4,
    "Hémorragie méningée : sang dans la scissure de Sylvius, quelle artère ?",
    ["Cérébrale moyenne"],
    ["Bifurcation", "Vallée sylvienne"],
    "Anatomie",
    "Le siège du sang prédit l’anévrisme rompu.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Cérébrale moyenne", "Vertébrale", "Basilaire", "Communicante antérieure")))
C(Carte("v70-341-06", "341-06", "biologie", "Hémorragie méningée", "unique", 5,
    "LCR hémorragique et rapport globules rouges sur blancs de 700 : que signifie-t-il ?",
    ["Sang seul, sans infection"],
    ["Proportion sanguine", "Rose uniforme"],
    "Biologie",
    "Rapport ≈ 700-1 000 comme dans le sang : pas de méningite associée.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Sang seul, sans infection", "Méningite purulente", "Sclérose en plaques", "Méningite virale à lymphocytes")))
C(Carte("v70-341-07", "341-06", "biologie", "Hémorragie méningée", "unique", 4,
    "Hémorragie méningée : combien de tubes prélever à la ponction ?",
    ["Trois"],
    ["Épreuve comparative", "Coagulation absente"],
    "Biologie",
    "Épreuve des trois tubes : coloration identique dans chacun.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Trois", "Un seul", "Huit", "Douze")))
C(Carte("v70-341-08", "341-07", "imagerie", "Hémorragie méningée", "unique", 5,
    "Hémorragie méningée : comment apparaissent les ventricules en cas de complication précoce ?",
    ["Dilatés"],
    ["Hydrocéphalie", "Dérivation externe"],
    "Imagerie",
    "Hydrocéphalie aiguë : cornes temporales dilatées ; dérivation ventriculaire externe.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Dilatés", "Collabés", "Calcifiés", "Absents")))
C(Carte("v70-341-09", "341-10", "medicaments", "Hémorragie méningée", "unique", 4,
    "Anévrisme rompu : dans quel délai le sécuriser ?",
    ["24 à 72 heures"],
    ["Coils ou clip", "Resaignement"],
    "Échéance",
    "Le plus tôt possible, idéalement dans les 24 heures.",
    ("SFAR, SFNR, ANARLF · Prise en charge de l’hémorragie sous-arachnoïdienne anévrysmale grave, Anaesth Crit Care Pain Med 2023", "https://sfar.org"), saisie=unique("+24 à 72 heures", "3 semaines", "3 mois", "7 à 10 jours")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-341-10", "341-03", "sante-publique", "Hémorragie méningée", "unique", 6,
    "Quelle maladie rénale héréditaire expose aux anévrismes cérébraux ?",
    ["Polykystose"],
    ["Autosomique dominante", "Dépistage si antécédent"],
    "Santé publique",
    "Dépistage par angio-IRM si antécédent familial de rupture.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Polykystose", "Néphronophtise", "Berger", "Cystinose")))
C(Carte("v70-341-11", "341-10", "complications", "Hémorragie méningée", "unique", 6,
    "Hémorragie méningée : quel trouble ionique est fréquent les premiers jours ?",
    ["Hyponatrémie"],
    ["Perte de sel", "Ne pas restreindre l’eau"],
    "Complication",
    "La restriction hydrique favoriserait l’ischémie retardée.",
    ("SFAR, SFNR, ANARLF · Prise en charge de l’hémorragie sous-arachnoïdienne anévrysmale grave, Anaesth Crit Care Pain Med 2023", "https://sfar.org"), saisie=unique("+Hyponatrémie", "Hyperkaliémie", "Hypercalcémie", "Hypermagnésémie")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-341-12", "341-01", "sante-publique", "Hémorragie méningée", "unique", 7,
    "Hémorragie méningée anévrismale : quel âge moyen de survenue ?",
    ["Vers 55 ans"],
    ["Femme plus touchée", "Tabac et HTA"],
    "Repère",
    "Environ 6 à 9 cas pour 100 000 par an.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Vers 55 ans", "Vers 15 ans", "Vers 20 ans", "Vers 85 ans")))
C(Carte("v70-341-13", "341-04", "imagerie", "Hémorragie méningée", "unique", 7,
    "Céphalée brutale, scanner normal avant 6 heures : que vaut ce résultat ?",
    ["Il exclut presque l’hémorragie"],
    ["Lecture par un expert", "Scanner récent"],
    "Imagerie",
    "Au-delà de 6 heures, la ponction lombaire reste nécessaire.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Il exclut presque l’hémorragie", "Il n’a aucune valeur", "Il se trompe une fois sur deux", "Il faut le refaire à 7 jours")))
C(Carte("v70-341-14", "341-05", "imagerie", "Hémorragie méningée", "unique", 7,
    "Hémorragie méningée : quel score radiologique prédit le vasospasme ?",
    ["Fisher"],
    ["Épaisseur du caillot", "Sang ventriculaire"],
    "Évaluation",
    "Le score WFNS, lui, est clinique.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Fisher", "ASPECTS", "Hunt et Hess", "Marshall")))
C(Carte("v70-341-15", "341-06", "signes", "Hémorragie méningée", "unique", 7,
    "Liquide rosé dans les trois tubes : quelle analyse cherche les pigments ?",
    ["Spectrophotométrie"],
    ["Bilirubine", "Tube à l’abri de la lumière"],
    "Biologie",
    "Elle reste positive environ deux semaines.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Spectrophotométrie", "Bandes oligoclonales", "Glycorachie", "Électrophorèse")))
C(Carte("v70-341-16", "341-07", "imagerie", "Hémorragie méningée", "unique", 7,
    "Scanner d’hémorragie méningée : quelle citerne en étoile devient blanche ?",
    ["Suprasellaire"],
    ["Polygone de Willis", "Étoile à cinq branches"],
    "Imagerie",
    "L’étoile blanche dessine les citernes de la base.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Suprasellaire", "Cérébello-médullaire", "Quadrigéminale", "Ambiante seule")))
C(Carte("v70-341-17", "341-09", "complications", "Hémorragie méningée", "unique", 7,
    "Hémorragie méningée : quel écho-examen surveille le vasospasme ?",
    ["Doppler transcrânien"],
    ["Vitesses de l’artère cérébrale moyenne", "Quotidien"],
    "Exploration",
    "Confirmation par angioscanner ou artériographie.",
    ("SFAR, SFNR, ANARLF · Prise en charge de l’hémorragie sous-arachnoïdienne anévrysmale grave, Anaesth Crit Care Pain Med 2023", "https://sfar.org"), saisie=unique("+Doppler transcrânien", "Échocardiographie", "Doppler rénal", "Échographie orbitaire seule")))
C(Carte("v70-341-18", "341-10", "prises-en-charge", "Hémorragie méningée", "unique", 7,
    "Rupture d’anévrisme non traitée : quelle systolique viser ?",
    ["Moins de 160 mmHg"],
    ["Prévenir le resaignement", "Nicardipine IV"],
    "Seuil",
    "Après l’embolisation, on tolère des chiffres plus élevés.",
    ("SFAR, SFNR, ANARLF · Prise en charge de l’hémorragie sous-arachnoïdienne anévrysmale grave, Anaesth Crit Care Pain Med 2023", "https://sfar.org"), saisie=unique("+Moins de 160 mmHg", "Moins de 100 mmHg", "Moins de 200 mmHg", "Aucun objectif")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-341-19", "341-03", "signes", "Hémorragie méningée", "unique", 8,
    "Hémorragie méningée avec sang dans le vitré : quel syndrome ?",
    ["Terson"],
    ["Pression intracrânienne brutale", "Baisse visuelle"],
    "Sémiologie",
    "Signe de gravité, à chercher au fond d’œil.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Terson", "Sturge-Weber", "Horner", "Parinaud")))
C(Carte("v70-341-20", "341-04", "imagerie", "Hémorragie méningée", "unique", 8,
    "Hémorragie méningée diffuse, artériographie normale : quand la refaire ?",
    ["Après 1 à 2 semaines"],
    ["Anévrisme thrombosé ou spasmé", "Sang très abondant"],
    "Délai",
    "Inutile si le sang est périmésencéphalique isolé.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Après 1 à 2 semaines", "Après 6 mois", "Après 2 ans", "Jamais")))
C(Carte("v70-341-21", "341-05", "imagerie", "Hémorragie méningée", "unique", 6,
    "Sang limité aux sillons de la convexité après une chute : quelle cause ?",
    ["Traumatisme"],
    ["Près d’une contusion", "Citernes de la base claires"],
    "Imagerie",
    "Sans chute, penser à l’angiopathie amyloïde ou au SVCR.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Traumatisme", "Malformation de Galien", "AVC du tronc", "Méningite")))
C(Carte("v70-341-22", "341-06", "biologie", "Hémorragie méningée", "unique", 7,
    "Hémorragie méningée : que devient la protéinorachie ?",
    ["Élevée"],
    ["Globules lysés", "Pression haute"],
    "Biologie",
    "Environ 1 g/L de protéines pour 100 000 hématies.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Élevée", "Effondrée", "Indosable", "Toujours normale")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-341-23", "341-08", "imagerie", "Hémorragie méningée", "unique", 7,
    "Hémorragie périmésencéphalique, artériographie normale : quel pronostic ?",
    ["Excellent"],
    ["Sang devant le tronc cérébral", "10 % des formes"],
    "Imagerie",
    "Vasospasme et resaignement y sont rares.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Excellent", "Récidive certaine", "Mort subite", "Démence rapide")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-341-24", "341-10", "medicaments", "Hémorragie méningée", "unique", 7,
    "Hémorragie méningée : quel antalgique éviter ?",
    ["Aspirine"],
    ["Effet antiplaquettaire", "Avant de traiter l’anévrisme"],
    "Traitement",
    "AINS également.",
    ("SFAR, SFNR, ANARLF · Prise en charge de l’hémorragie sous-arachnoïdienne anévrysmale grave, Anaesth Crit Care Pain Med 2023", "https://sfar.org"), saisie=unique("+Aspirine", "Paracétamol", "Morphine", "Tramadol")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-341-25", "341-11", "complications", "Hémorragie méningée", "unique", 7,
    "Hémorragie méningée : quand craindre le vasospasme ?",
    ["J4 à J14"],
    ["Nimodipine", "Déficit retardé"],
    "Complication",
    "Doppler transcrânien.",
    ("European Stroke Organisation · Guidelines for the management of intracranial aneurysms and subarachnoid haemorrhage, Cerebrovasc Dis 2013", "https://doi.org/10.1159/000346087"), saisie=unique("+J4 à J14", "H1 à H6", "J0 seulement", "J30 à J60")))
C(Carte("v70-341-26", "341-12", "complications", "Hémorragie méningée", "unique", 7,
    "Hémorragie méningée, somnolence à J2, hydrocéphalie au scanner : quel geste ?",
    ["Dérivation ventriculaire externe"],
    ["Hydrocéphalie aiguë", "Sang dans les citernes"],
    "Complication",
    "Surveiller l’infection.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Dérivation ventriculaire externe", "Ponction lombaire répétée", "Craniectomie", "Embolisation veineuse")))
C(Carte("v71-341-01", "341-06", "mecanismes", "Jaune du LCS", "unique", 6,
    "Combien d’heures faut-il pour que le LCS jaunisse après une hémorragie méningée ?",
    ["12 heures"],
    ["Dégradation de l’hémoglobine", "Surnageant"],
    "Délai",
    "Une ponction trop précoce manque donc les pigments.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+12 heures", "30 minutes", "3 jours", "10 jours")))
C(Carte("v71-341-02", "341-06", "signes", "Tubes de LCS", "unique", 4,
    "Combien de tubes recueille-t-on pour reconnaître une piqûre traumatique ?",
    ["Trois"],
    ["Couleur comparée", "Numérotés"],
    "Nombre",
    "Dans la piqûre, le dernier est plus clair ; dans l’hémorragie, tous se ressemblent.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Trois", "Un", "Six", "Dix")))
C(Carte("v71-341-03", "341-06", "biologie", "Chercher les pigments", "unique", 7,
    "Quelle technique de laboratoire dose la bilirubine du LCS ?",
    ["Spectrophotométrie"],
    ["Surnageant à l’abri de la lumière", "Après douze heures"],
    "Technique",
    "L’œil nu passe à côté des faibles quantités.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Spectrophotométrie", "Électrophorèse", "Cytométrie", "PCR")))
C(Carte("v71-341-04", "341-06", "signes", "Tubes qui s’éclaircissent", "unique", 4,
    "LCS rouge puis de plus en plus clair au fil des tubes : que conclure ?",
    ["Ponction traumatique"],
    ["Vaisseau piqué", "Surnageant incolore"],
    "Conclusion",
    "Un caillot dans le tube va dans le même sens.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Ponction traumatique", "Hémorragie méningée", "Méningite", "Hémorragie ancienne")))
C(Carte("v71-341-05", "341-06", "biologie", "Surnageant clair", "unique", 6,
    "LCS sanglant sans xanthochromie : quelle explication ?",
    ["Ponction traumatique"],
    ["Trois tubes de plus en plus clairs", "Vaisseau piqué"],
    "Explication",
    "Le pigment jaune demande environ douze heures pour apparaître.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Ponction traumatique", "Hémorragie méningée", "Méningite bactérienne", "Thrombose veineuse")))
C(Carte("v71-341-06", "341-05", "imagerie", "Sang dans la vallée", "unique", 6,
    "Hématome temporal et sang sylvien : sur quelle artère siège l’anévrisme ?",
    ["Cérébrale moyenne"],
    ["Bifurcation", "Hémiparésie"],
    "Artère",
    "Sa bifurcation se prête souvent mieux à la chirurgie.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Cérébrale moyenne", "Cérébrale postérieure", "Basilaire", "Péricalleuse")))
C(Carte("v71-341-07", "341-05", "maladies", "Bon pronostic", "unique", 7,
    "Artériographie normale, sang limité devant le tronc : quelle hémorragie ?",
    ["Périmésencéphalique"],
    ["Évolution favorable", "Origine veineuse supposée"],
    "Forme",
    "Le risque de récidive est presque nul.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Périmésencéphalique", "Anévrismale", "Traumatique", "Tumorale")))
C(Carte("v71-341-08", "341-05", "scores", "Épaisseur de sang", "unique", 6,
    "Quel score radiologique cote l’épaisseur du sang méningé ?",
    ["Fisher"],
    ["Quatre grades", "Vasospasme entre J4 et J14"],
    "Score",
    "La nimodipine est donnée à tous.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Fisher", "WFNS", "Hunt et Hess", "Glasgow")))
C(Carte("v71-341-09", "341-05", "imagerie", "Six premières heures", "unique", 5,
    "Scanner à deux heures d’un coup de tonnerre : quelle sensibilité ?",
    ["Environ 100 %"],
    ["Machine moderne, lecteur entraîné", "Baisse ensuite"],
    "Sensibilité",
    "Passé six heures, on complète par une ponction lombaire.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Environ 100 %", "Environ 50 %", "Proche de 70 %", "Environ 30 %")))
C(Carte("v71-341-10", "341-05", "imagerie", "Sang entre les hémisphères", "unique", 7,
    "Sang entre les deux hémisphères : quelle artère porte l’anévrisme ?",
    ["Communicante antérieure"],
    ["Première localisation", "Troubles frontaux"],
    "Artère",
    "Sa rupture laisse souvent des troubles de mémoire.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Communicante antérieure", "Basilaire", "Vertébrale", "Cérébrale postérieure")))
C(Carte("v71-341-11", "341-09", "complications", "Déficit au septième jour", "unique", 4,
    "Une semaine après une rupture d’anévrisme, l’aphasie apparaît : quelle complication ?",
    ["Vasospasme"],
    ["Entre J4 et J14", "Nimodipine"],
    "Complication",
    "On remonte la pression artérielle une fois l’anévrisme exclu.",
    ("SFAR, SFNR, ANARLF · Prise en charge de l’hémorragie sous-arachnoïdienne anévrysmale grave, Anaesth Crit Care Pain Med 2023", "https://sfar.org"), saisie=unique("+Vasospasme", "Resaignement", "Thrombophlébite", "Méningite")))
C(Carte("v71-341-12", "341-09", "prises-en-charge", "Fermer la brèche", "unique", 4,
    "Anévrisme rompu : quelle technique évite souvent la craniotomie ?",
    ["Embolisation endovasculaire"],
    ["Coils", "Essai ISAT"],
    "Technique",
    "La chirurgie garde sa place, surtout en cas d’hématome.",
    ("SFAR, SFNR, ANARLF · Prise en charge de l’hémorragie sous-arachnoïdienne anévrysmale grave, Anaesth Crit Care Pain Med 2023", "https://sfar.org"), saisie=unique("+Embolisation endovasculaire", "Radiochirurgie", "Thrombolyse", "Thrombectomie")))
C(Carte("v71-341-13", "341-09", "imagerie", "Écouter les artères", "unique", 5,
    "Quel examen au lit cherche un vasospasme jour après jour ?",
    ["Doppler transcrânien"],
    ["Vitesses accélérées", "Fenêtre temporale"],
    "Examen",
    "Une accélération conduit à l’angioscanner.",
    ("SFAR, SFNR, ANARLF · Prise en charge de l’hémorragie sous-arachnoïdienne anévrysmale grave, Anaesth Crit Care Pain Med 2023", "https://sfar.org"), saisie=unique("+Doppler transcrânien", "Électroencéphalogramme", "IRM quotidienne", "Fond d’œil")))
C(Carte("v71-341-14", "341-09", "prises-en-charge", "Ventricules bloqués", "unique", 4,
    "Comment évacuer le LCS bloqué par des caillots ?",
    ["Dérivation ventriculaire externe"],
    ["Cathéter frontal", "Mesure de la pression"],
    "Geste",
    "L’état peut s’améliorer en quelques heures.",
    ("SFAR, SFNR, ANARLF · Prise en charge de l’hémorragie sous-arachnoïdienne anévrysmale grave, Anaesth Crit Care Pain Med 2023", "https://sfar.org"), saisie=unique("+Dérivation ventriculaire externe", "Ponction lombaire répétée", "Craniectomie", "Trou de trépan pariétal")))
C(Carte("v71-341-15", "341-10", "medicaments", "Comprimés pendant trois semaines", "unique", 4,
    "Pourquoi donner de la nimodipine après une rupture d’anévrisme ?",
    ["Prévenir l’ischémie liée au vasospasme"],
    ["Voie orale de préférence", "21 jours"],
    "Objectif",
    "Elle améliore le pronostic fonctionnel sans agir sur l’HTA.",
    ("SFAR, SFNR, ANARLF · Prise en charge de l’hémorragie sous-arachnoïdienne anévrysmale grave, Anaesth Crit Care Pain Med 2023", "https://sfar.org"), saisie=unique("+Prévenir l’ischémie liée au vasospasme", "Éviter le resaignement précoce", "Traiter une hydrocéphalie débutante", "Prévenir les crises d’épilepsie")))
C(Carte("v71-341-16", "341-10", "prises-en-charge", "Fermer avant que ça ressaigne", "unique", 4,
    "HSA : sous quel délai l’embolisation ou le clip doit-il avoir lieu ?",
    ["24 à 72 heures"],
    ["Risque de resaignement maximal au début", "Avant la phase de vasospasme"],
    "Délai",
    "La décision est prise avec neurochirurgien et neuroradiologue.",
    ("SFAR, SFNR, ANARLF · Prise en charge de l’hémorragie sous-arachnoïdienne anévrysmale grave, Anaesth Crit Care Pain Med 2023", "https://sfar.org"), saisie=unique("+24 à 72 heures", "6 à 8 jours", "10 à 15 jours", "3 à 4 semaines")))
C(Carte("v71-341-17", "341-10", "biologie", "Ionogramme quotidien", "unique", 4,
    "Quelle anomalie du ionogramme guette-t-on après une rupture d’anévrisme ?",
    ["Hyponatrémie"],
    ["Perte rénale de sel ou SIADH", "Aggrave l’œdème cérébral"],
    "Ion",
    "On évite la restriction hydrique, qui favorise l’ischémie.",
    ("SFAR, SFNR, ANARLF · Prise en charge de l’hémorragie sous-arachnoïdienne anévrysmale grave, Anaesth Crit Care Pain Med 2023", "https://sfar.org"), saisie=unique("+Hyponatrémie", "Hypernatrémie", "Hyperkaliémie", "Hypercalcémie")))
C(Carte("v71-341-18", "341-10", "medicaments", "Céphalée à soulager sans risque", "unique", 3,
    "Quel comprimé contre le mal de tête est proscrit en cas d’HSA ?",
    ["Aspirine"],
    ["Effet sur les plaquettes", "Sac non sécurisé"],
    "Produit",
    "On soulage avec du paracétamol, puis un opioïde si besoin.",
    ("SFAR, SFNR, ANARLF · Prise en charge de l’hémorragie sous-arachnoïdienne anévrysmale grave, Anaesth Crit Care Pain Med 2023", "https://sfar.org"), saisie=unique("+Aspirine", "Paracétamol", "Tramadol", "Morphine")))
C(Carte("v71-341-19", "341-08", "maladies", "Sans anévrisme, sans crainte", "unique", 4,
    "Sang autour du tronc cérébral et artères normales : quel avenir pour le malade ?",
    ["Excellent"],
    ["Origine veineuse supposée", "Vie normale"],
    "Pronostic",
    "Aucune récidive n’est attendue.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Excellent", "Récidive dans la moitié des cas", "Décès une fois sur deux", "Handicap constant")))
C(Carte("v71-341-20", "341-04", "biologie", "Le temps du jaune", "unique", 2,
    "Liquide xanthochromique : combien de temps faut-il à la bilirubine pour apparaître ?",
    ["12 heures"],
    ["Spectrophotométrie", "Dégradation de l’hémoglobine"],
    "Délai",
    "L’hémoglobine doit être dégradée en bilirubine.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+12 heures", "30 minutes", "3 jours", "2 semaines")))
C(Carte("v71-341-21", "341-04", "imagerie", "Une fenêtre de six heures", "unique", 3,
    "Coup de tonnerre, scanner précoce normal lu par un radiologue : que conclure ?",
    ["Il exclut presque l’hémorragie"],
    ["Sensibilité proche de 100 %", "Appareil récent"],
    "Conclusion",
    "La sensibilité baisse ensuite avec les heures.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Il exclut presque l’hémorragie", "Il ne vaut rien", "Il impose une artériographie", "Il prouve une migraine")))
C(Carte("v71-341-22", "341-04", "imagerie", "Deuxième lecture des artères", "unique", 3,
    "Sang diffus dans les citernes, aucun anévrisme vu : quand répéter l’examen des artères ?",
    ["Après 1 à 2 semaines"],
    ["Vasospasme ou thrombus masquant", "Périmésencéphalique : non"],
    "Délai",
    "Un spasme a pu cacher l’anévrisme.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Après 1 à 2 semaines", "Le lendemain", "Après 6 mois", "Après 2 ans")))
C(Carte("v71-341-23", "341-09", "seuils", "Avant que ça ressaigne", "unique", 2,
    "Anévrisme rompu : dans quelle fenêtre l’occlure pour prévenir le resaignement ?",
    ["Dans les 24 à 72 heures"],
    ["Coils ou clip", "Resaignement précoce"],
    "Fenêtre",
    "Le risque de resaignement est maximal le premier jour.",
    ("SFAR, SFNR, ANARLF · Prise en charge de l’hémorragie sous-arachnoïdienne anévrysmale grave, Anaesth Crit Care Pain Med 2023", "https://sfar.org"), saisie=unique("+Dans les 24 à 72 heures", "Après 7 à 10 jours", "Après 3 à 4 semaines", "Dans les 6 mois")))
C(Carte("v71-341-24", "341-05", "imagerie", "Le premier signe d’un blocage", "unique", 2,
    "Hydrocéphalie débutante : quelles cornes regarder d’abord au scanner ?",
    ["Temporales"],
    ["Presque virtuelles à l’état normal", "Somnolence"],
    "Cornes",
    "Leur élargissement précède celui du reste des ventricules.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Temporales", "Frontales", "Occipitales", "Postérieures de la moelle")))
C(Carte("v71-341-25", "341-05", "etiologies", "Avant l’anévrisme", "unique", 1,
    "Sang sous-arachnoïdien, toutes circonstances confondues : quelle cause est la plus fréquente ?",
    ["Traumatisme"],
    ["Sillons de la convexité", "Citernes libres"],
    "Cause",
    "L’anévrisme est la première cause des formes spontanées.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Traumatisme", "Anévrisme rompu", "Angiopathie amyloïde", "Malformation artérioveineuse")))
C(Carte("v71-341-26", "341-07", "complications", "L’eau ne s’écoule plus", "unique", 2,
    "Somnolence quelques heures après une rupture d’anévrisme : comment sont les ventricules ?",
    ["Dilatés"],
    ["Dérivation externe", "Caillot dans les voies du LCR"],
    "Aspect",
    "Une dérivation ventriculaire externe se pose en urgence.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Dilatés", "Effacés", "Calcifiés", "Asymétriques et effacés")))
C(Carte("v71-341-27", "341-07", "imagerie", "Au-dessus de la selle", "unique", 3,
    "Polygone de Willis : dans quelle citerne le sang dessine-t-il une étoile ?",
    ["Suprasellaire"],
    ["Base du crâne", "Près du chiasma optique"],
    "Citerne",
    "Elle contient le polygone de Willis et le chiasma optique.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Suprasellaire", "Cérébello-médullaire", "Quadrigéminale", "Lombaire")))
C(Carte("v71-341-28", "341-07", "imagerie", "Une étoile blanche", "unique", 1,
    "Sillons et base du crâne spontanément blancs au scanner : quel diagnostic ?",
    ["Hémorragie méningée"],
    ["Angioscanner à la suite", "Coup de tonnerre"],
    "Diagnostic",
    "Un angioscanner recherche l’anévrisme dans la foulée.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Hémorragie méningée", "Hématome extradural", "Infarctus sylvien", "Méningiome")))
C(Carte("v71-341-29", "341-11", "prises-en-charge", "Fermer avant que ça recommence", "unique", 2,
    "Coils ou clip, avant la période du vasospasme : quel délai ?",
    ["24 à 72 heures"],
    ["Coils ou clip", "Avant la période du vasospasme"],
    "Délai",
    "L’embolisation est souvent préférée à la chirurgie.",
    ("European Stroke Organisation · Guidelines for the management of intracranial aneurysms and subarachnoid haemorrhage, Cerebrovasc Dis 2013", "https://doi.org/10.1159/000346087"), saisie=unique("+24 à 72 heures", "8 à 10 jours", "2 à 3 semaines", "3 à 6 mois")))
C(Carte("v71-341-30", "341-11", "complications", "Le second coup de tonnerre", "unique", 2,
    "Hémorragie méningée consciente, puis coma brutal dès la sixième heure : quelle cause ?",
    ["Resaignement"],
    ["Mortalité très élevée", "Maximum le premier jour"],
    "Cause",
    "Le risque est maximal dans les vingt-quatre premières heures.",
    ("European Stroke Organisation · Guidelines for the management of intracranial aneurysms and subarachnoid haemorrhage, Cerebrovasc Dis 2013", "https://doi.org/10.1159/000346087"), saisie=unique("+Resaignement", "Vasospasme", "Hyponatrémie", "Méningite nosocomiale")))
C(Carte("v71-341-31", "341-11", "seuils", "Des artères sous surveillance", "unique", 2,
    "Nimodipine et Doppler transcrânien répété : quelle période surveille-t-on surtout ?",
    ["J4 à J14"],
    ["Déficit fluctuant", "Vélocités accélérées"],
    "Période",
    "Le spasme artériel peut causer un infarctus cérébral retardé.",
    ("European Stroke Organisation · Guidelines for the management of intracranial aneurysms and subarachnoid haemorrhage, Cerebrovasc Dis 2013", "https://doi.org/10.1159/000346087"), saisie=unique("+J4 à J14", "J1 à J2", "J21 à J30", "Après J45")))
C(Carte("v71-341-32", "341-06", "biologie", "Aucun tube ne s’éclaircit", "unique", 2,
    "Hémorragie méningée : quel aspect du LCS au recueil ?",
    ["Uniformément rosé dans les 3 tubes"],
    ["Pas de caillot", "Xanthochromie après 12 h"],
    "Aspect",
    "Une piqûre traumatique s’éclaircit au fil des tubes.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Uniformément rosé dans les 3 tubes", "Trouble dans le premier tube", "Clair puis purulent", "Eau de roche")))
C(Carte("v71-341-33", "341-01", "sante-publique", "Au milieu de la vie", "unique", 7,
    "Rupture d’anévrisme intracrânien : quel âge est le plus typique ?",
    ["Vers 55 ans"],
    ["Prédominance féminine", "Tabac"],
    "Âge",
    "Les infarctus cérébraux surviennent en moyenne vingt ans plus tard.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Vers 55 ans", "Vers 15 ans", "Vers 30 ans", "Vers 80 ans")))
C(Carte("v71-341-34", "341-03", "signes", "Du sang derrière l’iris", "unique", 8,
    "Coma, rupture d’anévrisme, fond d’œil masqué par du sang : quel éponyme ?",
    ["Le syndrome de Terson"],
    ["Hémorragie du vitré", "Gravité"],
    "Éponyme",
    "Une vitrectomie se discute si le sang persiste.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Le syndrome de Terson", "Le syndrome de Horner", "Le syndrome d’Adie", "Le syndrome de Kearns-Sayre")))
C(Carte("v71-341-35", "341-03", "signes", "Un coup de tonnerre", "unique", 6,
    "Sang dans les citernes : comment le patient raconte-t-il le début de la douleur ?",
    ["Brutal, maximal d’emblée"],
    ["Explosive", "Vomissements"],
    "Début",
    "Elle atteint son pic en moins d’une minute.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Brutal, maximal d’emblée", "Progressif sur deux jours", "Pulsatile après une aura", "En éclairs répétés")))
C(Carte("v71-341-36", "341-03", "etiologies", "Des kystes et des artères", "unique", 6,
    "Anévrismes familiaux, HTA à 30 ans, gros reins : quelle maladie de fond ?",
    ["Une polykystose rénale"],
    ["PKD1", "Foie kystique"],
    "Maladie",
    "Un dépistage par IRM se propose en cas d’antécédent familial de rupture.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Une polykystose rénale", "Une néphropathie diabétique", "Un syndrome d’Alport", "Une néphronophtise")))
C(Carte("v71-341-37", "341-06", "biologie", "Un liquide enrichi par le sang", "unique", 7,
    "Sang dans l’espace sous-arachnoïdien : comment évoluent les protéines du LCR ?",
    ["Élevées"],
    ["Xanthochromie", "Pression haute"],
    "Protéinorachie",
    "La glycorachie reste normale.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Élevées", "Abaissées", "Nulles", "Normales")))
C(Carte("v71-341-38", "341-01", "imagerie", "Une cause évidente", "unique", 5,
    "Sang méningé après une chute prouvée : faut-il une artériographie ?",
    ["Pas nécessaire"],
    ["Vallées sylviennes convexes", "Mécanisme certain"],
    "Place",
    "Un doute sur le malaise initial change la réponse.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Pas nécessaire", "Obligatoire dans l’heure", "À répéter à J7", "Réservée aux enfants")))
C(Carte("v71-341-39", "341-03", "signes", "Une paupière qui tombe", "unique", 4,
    "HSA avec ptosis et mydriase d’un côté : quel nerf crânien l’anévrisme comprime-t-il ?",
    ["Le III"],
    ["Communicante postérieure", "Signe localisateur"],
    "Nerf",
    "Une paralysie du VI peut n’être qu’un effet de l’hypertension intracrânienne.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Le III", "Le VI", "Le VII", "Le XII")))
C(Carte("v71-341-40", "341-03", "signes", "Le coup de semonce", "unique", 5,
    "Avant une rupture d’anévrisme : quel symptôme bref a pu être négligé ?",
    ["Céphalée sentinelle"],
    ["Brutale, régressive", "Jours ou semaines avant"],
    "Symptôme",
    "Une céphalée brutale, même passée, impose une imagerie.",
    ("Collège des enseignants de neurologie · Référentiel, item 341", "https://www.cen-neurologie.fr"), saisie=unique("+Céphalée sentinelle", "Vertige positionnel", "Acouphène", "Amnésie de l’enfance")))
C(Carte("v71-341-41", "341-09", "medicaments", "La plomberie bouchée", "unique", 4,
    "Hydrocéphalie aiguë après HSA : quel geste neurochirurgical en urgence ?",
    ["Dérivation ventriculaire externe"],
    ["Caillots bloquant le LCS", "Mesure aussi la PIC"],
    "Geste",
    "L’anévrisme est ensuite exclu par coil ou clip.",
    ("SFAR, SFNR, ANARLF · Prise en charge de l’hémorragie sous-arachnoïdienne anévrysmale grave, Anaesth Crit Care Pain Med 2023", "https://sfar.org"), saisie=unique("+Dérivation ventriculaire externe", "Craniectomie des deux côtés", "Ponction de la fontanelle", "Drainage lombaire à domicile")))
