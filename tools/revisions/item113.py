"""Item 113 · Hémangiomes et malformations vasculaires cutanées."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEDEF = ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org")
HAS = ("HAS · Propranolol (Hemangiol) dans l’hémangiome infantile ; ISSVA · Classification des anomalies vasculaires (2018)", "https://www.has-sante.fr")

LOT = Lot(items=[113], theme={113: "derm"}, icone={113: "skin"}, etiquette={113: "Hémangiomes et malformations vasculaires"})
C = LOT.cartes.append

C(Carte("hgio-definition", "113-01", "maladies", "Hémangiome et malformation vasculaire", "sort", 2,
    "Classez chaque caractéristique : hémangiome ou malformation vasculaire ?",
    ["Hémangiome : prolifération puis involution"],
    ["Tumeur", "Présente à la naissance"],
    "Tumeur ou malformation",
    "Classification ISSVA : tumeurs vasculaires (hémangiome infantile, la plus fréquente : prolifération de cellules endothéliales, absente ou à peine visible à la naissance, croissance rapide les premiers mois, puis régression spontanée lente) et malformations vasculaires (anomalies de développement des vaisseaux présentes dès la naissance, croissant proportionnellement à l’enfant, sans régression : capillaires (angiome plan), veineuses, lymphatiques, artério-veineuses). Le marqueur GLUT1 est positif dans l’hémangiome infantile seulement.",
    HAS, saisie=tri("Hémangiome", "Malformation vasculaire", a=["Croissance rapide les premiers mois", "Régression spontanée", "GLUT1 positif"], b=["Présente dès la naissance", "Croît avec l’enfant", "Aucune régression"])))
C(Carte("hgio-histoire", "113-01", "maladies", "Histoire naturelle de l’hémangiome", "order", 2,
    "Ordonnez l’histoire naturelle de l’hémangiome infantile.",
    ["Apparition dans les premières semaines"],
    ["Croissance", "Involution"],
    "Trois phases",
    "Histoire naturelle : apparition dans les premiers jours ou semaines de vie (parfois tache prémonitoire), phase de croissance rapide surtout entre 1 et 3 mois et jusqu’à 6-9 mois, stabilisation, puis involution lente sur plusieurs années (jusqu’à 4-7 ans), laissant parfois une peau fripée ou un résidu fibro-adipeux. Fréquent : ≈ 5-10 % des nourrissons, filles, prématurés et petits poids de naissance surtout.",
    CEDEF, saisie=ordre("Apparition dans les premières semaines", "Croissance rapide jusqu’à 6-9 mois", "Stabilisation", "Involution lente sur des années")))
C(Carte("hgio-clinique", "113-02", "signes", "Signes cliniques de l’hémangiome", "match", 2,
    "Associez chaque forme d’hémangiome à son aspect.",
    ["Superficiel → rouge vif « fraise »"],
    ["Sous-cutané", "Mixte"],
    "Aspect selon la profondeur",
    "Hémangiome superficiel (tubéreux) : nodule ou plaque rouge vif, en relief, framboisé, ferme, chaud ; hémangiome sous-cutané (profond) : tuméfaction bleutée ou couleur peau normale, élastique, apparaissant un peu plus tard ; mixte : composante superficielle et profonde. Diagnostic clinique, échographie-Doppler si doute (masse hypervascularisée à flux rapide pendant la croissance).",
    CEDEF, saisie=appariement(("Hémangiome superficiel", "Rouge vif, framboisé"), ("Hémangiome sous-cutané", "Tuméfaction bleutée"), ("Hémangiome mixte", "Composantes superficielle et profonde"), ("Hémangiome en involution", "Blanchiment grisâtre central"))))
C(Carte("hgio-differentiel", "113-03", "maladies", "Diagnostics différentiels de l’hémangiome", "multi", 3,
    "Diagnostics différentiels d’un hémangiome du nourrisson ?",
    ["Malformation veineuse"],
    ["Lésion bourgeonnante", "Sarcome"],
    "Doute = imagerie, biopsie",
    "Diagnostics différentiels : malformations vasculaires (veineuse, lymphatique, capillaire), hémangiomes congénitaux (RICH, NICH : présents à la naissance, GLUT1 négatifs), granulome pyogénique (botriomycome, enfant plus grand), angiome en touffe et hémangioendothéliome kaposiforme (risque de phénomène de Kasabach-Merritt : thrombopénie de consommation), tumeurs malignes (fibrosarcome, rhabdomyosarcome) : biopsie en cas de doute ou d’évolution atypique.",
    CEDEF, saisie=multiple("+Malformation veineuse", "+Granulome pyogénique", "+Rhabdomyosarcome", "Tache mongolique fixe", "Nævus achromique")))
C(Carte("hgio-risque", "113-04", "complications", "Hémangiomes à risque", "match", 3,
    "Associez chaque localisation d’hémangiome à son risque.",
    ["Périoculaire → amblyopie"],
    ["Région « barbe »", "Lombosacrée"],
    "Localisations à risque",
    "Localisations à risque : périoculaire (amblyopie par occlusion ou astigmatisme), région de la barbe (hémangiome sous-glottique associé : stridor, détresse respiratoire), nez et lèvre (préjudice esthétique, ulcération), lombosacrée médiane (dysraphisme spinal, malformations urogénitales : syndrome LUMBAR, IRM), segmentaire étendu du visage (syndrome PHACE : anomalies cérébrales, artérielles, cardiaques, oculaires), hémangiomes multiples (≥ 5 : rechercher des hémangiomes hépatiques, risque d’insuffisance cardiaque et d’hypothyroïdie).",
    CEDEF, saisie=appariement(("Périoculaire", "Amblyopie"), ("Région de la barbe", "Atteinte sous-glottique"), ("Lombosacrée médiane", "Dysraphisme spinal"), ("Segmentaire du visage", "Syndrome PHACE"), ("Multiples (≥ 5)", "Hémangiomes hépatiques"))))
C(Carte("hgio-ulceration", "113-04", "complications", "Complications de l’hémangiome", "multi", 2,
    "Complications des hémangiomes infantiles ?",
    ["Ulcération"],
    ["Zones de friction", "Cicatrice"],
    "Complication la plus fréquente",
    "Complications : ulcération (la plus fréquente, en zone de frottement : siège, lèvre, plis ; douloureuse, risque de saignement et d’infection, cicatrice), retentissement fonctionnel (visuel, respiratoire, alimentaire), préjudice esthétique (nez, lèvre, résidu après involution), insuffisance cardiaque à haut débit (hémangiomes hépatiques volumineux). Traitement des formes compliquées : propranolol oral, efficace et de première intention (bilan cardiovasculaire préalable, surveillance des hypoglycémies et du bronchospasme).",
    CEDEF, saisie=multiple("+Ulcération douloureuse", "+Amblyopie", "+Séquelle esthétique", "Transformation maligne fréquente", "Calcifications systématiques")))
C(Carte("hgio-propranolol", "113-04", "medicaments", "Propranolol de l’hémangiome", "single", 2,
    "Traitement de première intention d’un hémangiome compliqué ?",
    ["Propranolol oral"],
    ["Bêtabloquant", "Avant 5 mois"],
    "Hemangiol",
    "Le propranolol oral (Hemangiol, AMM) est le traitement de première intention des hémangiomes compliqués ou à risque (menace vitale ou fonctionnelle, ulcération douloureuse, risque de séquelle esthétique), débuté idéalement pendant la phase de croissance, avant 5 mois, pour au moins 6 mois. Précautions : examen cardiovasculaire, prise pendant les repas (hypoglycémie), arrêt si bronchiolite ou jeûne. Les corticoïdes généraux ne sont plus utilisés en première intention.",
    HAS, saisie=unique("+Propranolol oral", "Corticothérapie générale", "Exérèse chirurgicale précoce", "Laser")))
C(Carte("hgio-angiome-plan", "113-05", "maladies", "Angiome plan", "multi", 2,
    "Caractéristiques d’un angiome plan ?",
    ["Tache rouge plane dès la naissance"],
    ["Anomalie vasculaire congénitale", "Pas de régression"],
    "Malformation capillaire",
    "L’angiome plan (malformation capillaire) est une tache rouge rosé à violacée, plane, non palpable, présente dès la naissance, s’effaçant partiellement à la vitropression, sans régression (contrairement à la tache saumonée médiane du front ou de la nuque, qui s’atténue). Diagnostic clinique. Formes syndromiques : angiome plan du territoire V1 (front, paupière supérieure) : syndrome de Sturge-Weber (angiome leptoméningé : épilepsie, glaucome) ; angiome d’un membre avec hypertrophie : syndrome de Klippel-Trenaunay. Traitement : laser à colorant pulsé.",
    CEDEF, saisie=multiple("+Présent dès la naissance", "+Plan, non palpable", "+Ne régresse pas", "Croissance rapide puis involution", "Associé à une épilepsie dans la plupart des cas")))
C(Carte("hgio-sturge", "113-05", "complications", "Syndrome de Sturge-Weber", "single", 3,
    "Angiome plan frontal et palpébral (V1) : risque à rechercher ?",
    ["Syndrome de Sturge-Weber"],
    ["Épilepsie", "Glaucome"],
    "Territoire V1",
    "Un angiome plan du territoire du nerf ophtalmique (V1 : front, paupière supérieure) doit faire rechercher un syndrome de Sturge-Weber : angiomatose leptoméningée (épilepsie, déficit, retard), glaucome congénital (examen ophtalmologique avec pression intraoculaire), IRM cérébrale injectée.",
    CEDEF, saisie=unique("+Syndrome de Sturge-Weber", "Syndrome PHACE", "Syndrome LUMBAR", "Kasabach-Merritt")))
C(Carte("hgio-veineuse", "113-06", "complications", "Complications des malformations veineuses", "multi", 3,
    "Complications d’une malformation veineuse ?",
    ["Thromboses douloureuses (phlébolithes)"],
    ["CIVL", "Volume"],
    "Consommation",
    "Malformation veineuse : tuméfaction bleutée, molle, dépressible, augmentant en position déclive ou à l’effort, présente dès la naissance. Complications : douleurs par thromboses locales (phlébolithes, calcifications visibles en imagerie), coagulation intravasculaire localisée (D-dimères élevés, fibrinogène bas, risque hémorragique en chirurgie), déformation et gêne fonctionnelle, atteinte musculaire ou articulaire (hémarthrose). Diagnostic : échographie-Doppler (flux lent), IRM. Traitement : contention, sclérothérapie, chirurgie, sirolimus.",
    CEDEF, saisie=multiple("+Thromboses douloureuses", "+Coagulation intravasculaire localisée", "+Déformation du membre", "Régression spontanée à 5 ans", "Insuffisance cardiaque fréquente")))
C(Carte("hgio-mav", "113-07", "complications", "Complications des malformations artério-veineuses", "multi", 3,
    "Complications d’une malformation artério-veineuse cutanée ?",
    ["Insuffisance cardiaque à haut débit"],
    ["Peau en regard", "Saignement"],
    "Flux rapide",
    "Malformation artério-veineuse : lésion chaude, battante, avec thrill et souffle, à flux rapide en Doppler ; elle peut rester quiescente puis évoluer (puberté, grossesse, traumatisme, exérèse partielle) selon la classification de Schöbinger : expansion, douleur, ulcération et nécrose cutanée, hémorragies, puis insuffisance cardiaque à haut débit. Traitement en centre spécialisé : embolisation et chirurgie.",
    CEDEF, saisie=multiple("+Insuffisance cardiaque à haut débit", "+Ulcération et nécrose", "+Hémorragies", "Involution spontanée", "Lésion froide sans souffle")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "hgio-definition": "edn-113-01-v56",
    "hgio-clinique": "edn-113-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 19) ---
C(Carte("hgio-i-cpl2", "113-04", "complications", "Hémangiome hépatique multiple", "unique", 5,
    "Hémangiomes hépatiques multiples du nourrisson : complication ?",
    ["Insuffisance cardiaque à haut débit"],
    ["Shunt", "Échographie"],
    "Viscéral",
    "Hémangiomes multiples (≥ 5 cutanés) : échographie hépatique. Les hémangiomes hépatiques diffus exposent à l’insuffisance cardiaque à haut débit et à l’hypothyroïdie (désiodase).",
    CEDEF, saisie=unique("+Insuffisance cardiaque à haut débit", "Insuffisance rénale aiguë fonctionnelle", "Hémorragie digestive", "Pancréatite aiguë")))
C(Carte("hgio-i-cpl3", "113-04", "prises-en-charge", "Hémangiome : propranolol", "vrai_faux", 4,
    "Propranolol dans l’hémangiome : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Croissance", "Involution"],
    "Bêtabloquant",
    "Propranolol débuté idéalement pendant la phase de croissance. Les corticoïdes généraux ne sont plus en première intention. Après involution, un résidu (télangiectasies, tissu fibro-adipeux) est fréquent.",
    CEDEF, saisie=vrai_faux("V Début idéal en phase de croissance | Début idéal après involution", "F Corticoïdes généraux en première intention | Corticoïdes généraux en seconde ligne", "V Résidu fréquent après involution | Résidu rare après involution")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("hgio-l-cli1", "113-02", "signes", "Hémangiome : formes cliniques", "match", 3,
    "Forme d’hémangiome et aspect : appariez.",
    ["Appariement"],
    ["Nourrisson", "Vasculaire"],
    "Formes",
    "Hémangiome superficiel (tubéreux) : nodule ou plaque rouge vif, en relief, framboisé. Sous-cutané (profond) : tuméfaction bleutée ou couleur peau normale, élastique, apparaissant un peu plus tard. Mixte : les deux composantes. Diagnostic clinique ; échographie-Doppler si doute (masse hypervascularisée à flux rapide pendant la croissance).",
    CEDEF, saisie=appariement(("Superficiel", "Rouge vif framboisé"), ("Profond", "Bleuté ou couleur peau normale"), ("Mixte", "Deux composantes"))))
C(Carte("hgio-l-cli2", "113-02", "imagerie", "Hémangiome : imagerie", "unique", 3,
    "Hémangiome douteux : examen ?",
    ["Échographie-Doppler"],
    ["Nourrisson", "Flux"],
    "Examen",
    "Le diagnostic d’hémangiome est clinique ; en cas de doute (forme profonde), l’échographie-Doppler montre une masse hypervascularisée à flux rapide pendant la phase de croissance.",
    CEDEF, saisie=unique("+Échographie-Doppler", "Biopsie cutanée", "Scanner injecté", "Artériographie")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("hgio-a-dd1", "113-03", "maladies", "Diagnostics différentiels de l’hémangiome", "match", 3,
    "Lésion vasculaire et caractéristique : appariez.",
    ["Appariement"],
    ["Nourrisson", "Métabolisme"],
    "Différentiels",
    "Hémangiome infantile : absent ou peu visible à la naissance, GLUT1 positif. Hémangiomes congénitaux : présents à la naissance, GLUT1 négatifs. Angiome en touffe et hémangioendothéliome kaposiforme : enfant plus grand, risque de phénomène de Kasabach-Merritt. Malformations vasculaires : croissance proportionnelle à l’enfant.",
    CEDEF, saisie=appariement(("Hémangiome infantile", "GLUT1 positif"), ("Hémangiome congénital", "Présent à la naissance"), ("Hémangioendothéliome kaposiforme", "Kasabach-Merritt"))))
C(Carte("hgio-a-dd2", "113-03", "complications", "Kasabach-Merritt", "unique", 3,
    "Phénomène de Kasabach-Merritt : tumeur en cause ?",
    ["Hémangioendothéliome kaposiforme"],
    ["Thrombopénie", "Coagulopathie"],
    "Complication",
    "Le phénomène de Kasabach-Merritt (thrombopénie profonde et coagulopathie de consommation) complique l’hémangioendothéliome kaposiforme ou l’angiome en touffe, pas l’hémangiome infantile commun.",
    CEDEF, saisie=unique("+Hémangioendothéliome kaposiforme", "Hémangiome infantile commun", "Angiome plan", "Tache saumonée")))
C(Carte("hgio-a-dd3", "113-03", "maladies", "Hémangiome congénital", "truefalse", 3,
    "Hémangiome congénital : vrai ou faux ?",
    ["Évaluer"],
    ["Naissance", "Marqueur"],
    "Différentiel",
    "Les hémangiomes congénitaux sont présents à la naissance, complètement formés, GLUT1 négatifs, sans phase de croissance postnatale, contrairement à l’hémangiome infantile (GLUT1 positif).",
    CEDEF, saisie=vrai_faux("V Présent dès la naissance | Apparaît à 2 mois", "V GLUT1 négatif | GLUT1 positif", "V Pas de croissance postnatale | Croissance rapide postnatale")))
C(Carte("hgio-a-ap1", "113-05", "maladies", "Angiome plan", "truefalse", 3,
    "Angiome plan : vrai ou faux ?",
    ["Évaluer"],
    ["Vitropression", "Malformation"],
    "Diagnostic",
    "L’angiome plan est une malformation capillaire : tache rouge plane présente dès la naissance, s’effaçant partiellement à la vitropression, persistante, contrairement à la tache saumonée médiane du front qui s’atténue.",
    CEDEF, saisie=vrai_faux("V Effacement partiel à la vitropression | Teinte inchangée à la vitropression", "V Persiste avec l’âge | Régresse spontanément", "V Tache saumonée frontale régressive | Tache saumonée frontale persistante")))
C(Carte("hgio-a-ap2", "113-05", "complications", "Angiome plan syndromique", "match", 3,
    "Angiome plan et examen à prévoir : appariez.",
    ["Appariement"],
    ["Syndrome", "Territoire"],
    "Formes associées",
    "Angiome plan du territoire du nerf ophtalmique (V1) : syndrome de Sturge-Weber, examen ophtalmologique avec pression intraoculaire (glaucome) et IRM cérébrale. Angiome d’un membre avec hypertrophie : syndrome de Klippel-Trenaunay, mesure des membres.",
    CEDEF, saisie=appariement(("Territoire du nerf ophtalmique", "Pression intraoculaire"), ("Membre hypertrophié", "Klippel-Trenaunay"), ("Tache saumonée frontale", "Simple surveillance"))))
C(Carte("hgio-a-mv2", "113-06", "signes", "Malformation veineuse : clinique", "truefalse", 3,
    "Malformation veineuse : vrai ou faux ?",
    ["Évaluer"],
    ["Bleutée", "Imagerie"],
    "Clinique",
    "Tuméfaction bleutée, molle, compressible, augmentant en position déclive ; des calcifications (phlébolithes) sont visibles en imagerie ; elle ne régresse pas.",
    CEDEF, saisie=vrai_faux("V Augmente en position déclive | Diminue en position déclive", "V Phlébolithes visibles | Calcifications inconnues", "V Ne régresse pas | Régresse vers 5 ans")))
C(Carte("hgio-a-mv3", "113-06", "biologie", "Coagulopathie de la malformation veineuse", "unique", 3,
    "Malformation veineuse étendue : marqueur biologique de coagulopathie ?",
    ["D-dimères élevés"],
    ["Thrombose", "Chirurgie"],
    "Biologie",
    "Une malformation veineuse étendue s’accompagne d’une coagulopathie intravasculaire localisée (D-dimères élevés, fibrinogène parfois bas), majorant le risque hémorragique en chirurgie.",
    CEDEF, saisie=unique("+D-dimères élevés", "Plaquettes très élevées", "Troponine élevée", "Lipase élevée")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("hgio-c-mav1", "113-07", "complications", "Malformation artério-veineuse", "truefalse", 4,
    "Malformation artério-veineuse cutanée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Flux rapide", "Évolution"],
    "Complications",
    "Lésion chaude, battante, à flux rapide en Doppler ; elle peut rester quiescente puis évoluer (puberté, grossesse, traumatisme, exérèse partielle) vers ulcération, hémorragie, insuffisance cardiaque à haut débit ; traitement en centre spécialisé.",
    CEDEF, saisie=vrai_faux("V Flux rapide en Doppler | Flux lent en Doppler", "V Exérèse partielle aggravante | Exérèse partielle curative", "V Insuffisance cardiaque à haut débit possible | Insuffisance cardiaque à bas débit typique")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("hgio-ov1-surv", "113-01", "prises-en-charge", "Petit hémangiome non compliqué", "unique", 3,
    "Hémangiome infantile de 1 cm du tronc, non compliqué : conduite ?",
    ["Surveillance simple"],
    ["Involution", "Pas de traitement"],
    "Histoire naturelle",
    "Hémangiome infantile : apparaît dans les premières semaines, grossit surtout pendant les premiers mois puis involue lentement en plusieurs années ; une petite lésion non compliquée hors zone à risque relève d’une simple surveillance ; propranolol oral en cas de complication (ulcération), de localisation à risque (péri-oculaire, sous-glottique, lèvre, nez) ou de risque esthétique.",
    CEDEF, saisie=unique("+Surveillance simple", "Propranolol oral", "Exérèse chirurgicale", "Laser à colorant pulsé")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-113-01", "113-04", "medicaments", "Hémangiome", "unique", 7,
    "Propranolol du nourrisson : quel risque si jeûne ?",
    ["Hypoglycémie"],
    ["Donner pendant le repas", "Suspendre si vomissements"],
    "Traitement",
    "Bradycardie, bronchospasme.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Hypoglycémie", "Hyperglycémie", "Hyperkaliémie", "Hypothyroïdie")))
C(Carte("v70-113-02", "113-04", "signes", "Hémangiome", "unique", 7,
    "Hémangiome segmentaire du visage : quel syndrome rechercher ?",
    ["PHACE"],
    ["Fosse postérieure, artères, cœur, œil", "IRM"],
    "Sémiologie",
    "Prédominance féminine.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+PHACE", "Sturge-Weber", "Kasabach-Merritt", "Klippel-Trenaunay")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-113-03", "113-01", "sante-publique", "Hémangiome", "unique", 7,
    "Hémangiome infantile : jusqu’à quel âge grossit-il surtout ?",
    ["5 à 6 mois"],
    ["Absent ou discret à la naissance", "Régression ensuite"],
    "Repère",
    "Involution jusqu’à 4-7 ans.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+5 à 6 mois", "3 jours", "2 semaines", "12 ans")))
C(Carte("v70-113-04", "113-03", "sante-publique", "Hémangiome", "unique", 7,
    "Tuméfaction vasculaire présente à la naissance, qui grandit avec l’enfant : quel type ?",
    ["Malformation"],
    ["Ne régresse jamais", "Doppler"],
    "Santé publique",
    "Hémangiome : après J15.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Malformation", "Hémangiome infantile", "Granulome pyogénique", "Angiosarcome")))
C(Carte("v70-113-05", "113-06", "complications", "Malformation veineuse", "unique", 7,
    "Malformation veineuse douloureuse et dure par épisodes : quel accident ?",
    ["Thrombose locale"],
    ["Phlébolithes", "D-dimères élevés"],
    "Complication",
    "HBPM quelques semaines.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Thrombose locale", "Nécrose aseptique", "Infection", "Cancérisation")))
C(Carte("v71-113-01", "113-01", "etiologies", "Hémangiome infantile", "unique", 6,
    "Hémangiome infantile : quels nouveau-nés sont les plus exposés ?",
    ["Prématurés de petit poids"],
    ["Terrain", "Filles plus touchées"],
    "Terrain",
    "Le risque augmente quand le poids de naissance baisse. Les filles sont trois fois plus touchées que les garçons.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Prématurés de petit poids", "Nés après terme", "Macrosomes", "Nés par césarienne")))
C(Carte("v71-113-02", "113-04", "complications", "Hémangiome lombosacré", "unique", 7,
    "Hémangiome lombosacré médian du nouveau-né : quelle imagerie demander ?",
    ["Échographie médullaire"],
    ["Dysraphisme", "Avant 4 à 6 mois"],
    "Imagerie",
    "Un hémangiome médian de la région lombosacrée peut révéler un dysraphisme. L’échographie est possible avant l’ossification des arcs, l’IRM complète.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Échographie médullaire", "Cystographie", "Radiographie du bassin", "Scintigraphie osseuse")))
C(Carte("v71-113-03", "113-04", "complications", "Hémangiomes multiples", "unique", 7,
    "Cinq hémangiomes cutanés ou plus chez un nourrisson : quelle échographie demander ?",
    ["Échographie hépatique"],
    ["Diffusion viscérale", "Avant 6 mois"],
    "Organe",
    "À partir de cinq lésions cutanées, on cherche des localisations hépatiques, exposant à l’insuffisance cardiaque et à l’hypothyroïdie.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Échographie hépatique", "Échographie des hanches", "Échographie transfontanellaire", "Échographie testiculaire")))
C(Carte("v71-113-04", "113-04", "medicaments", "Propranolol de l’hémangiome", "unique", 7,
    "Propranolol du nourrisson : quelle infection respiratoire le fait suspendre ?",
    ["Bronchiolite sifflante"],
    ["Arrêt temporaire", "Saison froide"],
    "Infection",
    "Le bêtabloquant aggrave le bronchospasme : arrêt pendant une bronchiolite avec gêne respiratoire, reprise après guérison.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Bronchiolite sifflante", "Rhinopharyngite simple", "Otite moyenne", "Angine virale")))
C(Carte("v71-113-05", "113-04", "medicaments", "Propranolol de l’hémangiome", "unique", 7,
    "Hémangiome compliqué : quelle durée habituelle de propranolol ?",
    ["6 mois"],
    ["Phase de croissance", "Deux prises par jour"],
    "Durée",
    "Traitement de 6 mois en général, à 3 mg/kg/j en deux prises. Plus court, il expose à une reprise de croissance.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+6 mois", "10 jours", "3 semaines", "3 ans")))
C(Carte("v71-113-06", "113-05", "medicaments", "Angiome plan du visage", "unique", 6,
    "Angiome plan du visage : quel traitement peut l’atténuer ?",
    ["Laser à colorant pulsé"],
    ["Dermatologie", "Plusieurs séances"],
    "Technique",
    "Le laser à colorant pulsé éclaircit la tache en plusieurs séances. Le propranolol n’agit que sur l’hémangiome.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Laser à colorant pulsé", "Propranolol oral", "Dermocorticoïde fort", "Cryothérapie")))
C(Carte("v71-113-07", "113-05", "maladies", "Angiome plan d’un membre", "unique", 8,
    "Angiome plan, varices et hypertrophie d’un membre : quel syndrome ?",
    ["Klippel-Trenaunay"],
    ["Membre inférieur", "Malformation complexe"],
    "Syndrome",
    "Angiome plan, varices et hypertrophie osseuse ou des tissus mous. L’enfant est suivi pour une inégalité de longueur.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Klippel-Trenaunay", "PHACE", "Kasabach-Merritt", "Rendu-Osler")))
C(Carte("v71-113-08", "113-06", "imagerie", "Malformation veineuse", "unique", 6,
    "Malformation veineuse : quel examen précise son étendue en profondeur ?",
    ["IRM"],
    ["Hypersignal T2", "Bilan préthérapeutique"],
    "Imagerie",
    "L’IRM montre l’extension aux muscles et aux articulations. L’échographie-Doppler confirme d’abord le flux lent.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+IRM", "Radiographie standard", "Scintigraphie osseuse", "Électromyogramme")))
C(Carte("v71-113-09", "113-07", "signes", "Malformation à haut débit", "unique", 6,
    "Tuméfaction cutanée chaude, battante, avec thrill : quelle malformation ?",
    ["Malformation artérioveineuse"],
    ["Haut débit", "Souffle"],
    "Type",
    "Chaleur, battements et souffle traduisent un haut débit. La malformation veineuse est froide, dépressible et gonfle en position déclive.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Malformation artérioveineuse", "Malformation veineuse", "Lymphangiome kystique", "Angiome plan")))
C(Carte("v71-113-10", "113-04", "medicaments", "Un bêtabloquant pour une fraise", "unique", 1,
    "Hémangiome qui gêne l’ouverture d’un œil : quel traitement ?",
    ["Propranolol oral"],
    ["Entre 5 semaines et 5 mois", "Glycémie"],
    "Traitement",
    "La première prise se fait sous surveillance.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Propranolol oral", "Corticoïde nasal", "Laser au dioxyde de carbone", "Aciclovir oral")))
C(Carte("v71-113-11", "113-04", "complications", "Pas de biberon, pas de comprimé", "unique", 2,
    "Nourrisson sous bêtabloquant qui ne mange plus : quel trouble craindre ?",
    ["Hypoglycémie"],
    ["Gastro-entérite", "Sauter la prise"],
    "Risque",
    "Il se donne pendant ou juste après un repas.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Hypoglycémie", "Hyperkaliémie sévère", "Hypercalcémie", "Hyperthermie")))
C(Carte("v71-113-12", "113-04", "maladies", "Un visage et un cerveau", "unique", 3,
    "Grand hémangiome en « barbe » ou du front : quel acronyme évoquer ?",
    ["PHACE"],
    ["Fosse postérieure, artères, cœur, œil", "IRM"],
    "Syndrome",
    "Les artères cérébrales anormales font discuter le propranolol.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+PHACE", "CHARGE", "VACTERL", "LUMBAR")))
C(Carte("v71-113-13", "113-04", "complications", "Un foie plein de vaisseaux", "unique", 3,
    "Hémangiomatose du foie à 6 semaines : quelle conséquence sur la pompe ?",
    ["Insuffisance cardiaque à haut débit"],
    ["Shunts", "Souffle hépatique"],
    "Conséquence",
    "Une hypothyroïdie de consommation peut s’y associer.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Insuffisance cardiaque à haut débit", "Bloc auriculoventriculaire", "Péricardite constrictive", "Endocardite infectieuse")))
C(Carte("v71-113-14", "113-04", "imagerie", "Une fraise au bas du dos", "unique", 2,
    "Hémangiome médian de la région lombaire d’un nouveau-né : quelle imagerie simple ?",
    ["Échographie médullaire"],
    ["Dysraphisme", "Avant ossification"],
    "Imagerie",
    "Après trois mois, l’IRM devient l’examen de choix.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Échographie médullaire", "Radiographie du bassin", "Scintigraphie osseuse", "Écho-Doppler des jambes")))
C(Carte("v71-113-15", "113-04", "medicaments", "Au moins un semestre", "unique", 2,
    "Propranolol débuté à 2 mois pour un hémangiome : combien de temps le donner ?",
    ["6 mois"],
    ["Phase de croissance couverte", "Rebond si arrêt précoce"],
    "Durée",
    "Une reprise de croissance survient une fois sur cinq.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+6 mois", "3 semaines", "5 ans", "10 jours")))
C(Carte("v71-113-16", "113-05", "maladies", "Une tache sur la paupière", "unique", 2,
    "Épilepsie, angiome leptoméningé : quel syndrome ?",
    ["Syndrome de Sturge-Weber"],
    ["Épilepsie", "Angiome leptoméningé"],
    "Syndrome",
    "Un fond d’œil et une IRM sont discutés tôt.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Syndrome de Sturge-Weber", "Syndrome de Klippel-Trenaunay", "Syndrome de Marfan", "Syndrome de Protée")))
C(Carte("v71-113-17", "113-05", "medicaments", "Éclaircir la tache", "unique", 2,
    "Tache « lie de vin » de la joue : quelle technique la fait pâlir ?",
    ["Laser à colorant pulsé"],
    ["Oxyhémoglobine ciblée", "Plusieurs séances"],
    "Technique",
    "Le résultat est souvent partiel et meilleur chez l’enfant.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Laser à colorant pulsé", "Cryothérapie répétée", "Radiothérapie superficielle", "Peeling à l’acide")))
C(Carte("v71-113-18", "113-02", "imagerie", "Quand l’œil ne suffit pas", "unique", 2,
    "Masse sous-cutanée bleutée à 2 mois, diagnostic incertain : quel examen d’abord ?",
    ["Échographie-Doppler"],
    ["Flux rapide", "Sans irradiation"],
    "Examen",
    "Un aspect atypique fait discuter IRM et biopsie.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Échographie-Doppler", "Biopsie d’emblée", "Radiographie standard", "Scintigraphie")))
C(Carte("v71-113-19", "113-06", "biologie", "Un caillot qui consomme", "unique", 3,
    "Grande malformation veineuse du membre : quel dosage reflète la coagulation locale ?",
    ["D-dimères élevés"],
    ["Coagulopathie localisée", "Avant chirurgie"],
    "Marqueur",
    "Une héparine préventive se discute avant un geste.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+D-dimères élevés", "Facteur VIII effondré", "Plaquettes très hautes", "TP allongé isolément")))
C(Carte("v71-113-20", "113-06", "complications", "Une boule qui durcit", "unique", 2,
    "Malformation veineuse soudain sensible et indurée : que s’y passe-t-il ?",
    ["Thrombose locale"],
    ["Phlébolithes", "AINS et compression"],
    "Accident",
    "Les calcifications rondes se voient à la radio.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Thrombose locale", "Infection à pyogènes", "Dégénérescence maligne", "Hémorragie artérielle")))
C(Carte("v71-113-21", "113-04", "imagerie", "Compter les fraises", "unique", 2,
    "Huit petits hémangiomes cutanés à 2 mois : quel organe échographier ?",
    ["Échographie hépatique"],
    ["À partir de cinq", "Forme multifocale"],
    "Examen",
    "Les lésions peuvent rester sans aucun symptôme.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Échographie hépatique", "Échographie pelvienne", "Échographie thyroïdienne", "Échographie testiculaire")))
C(Carte("v71-113-22", "113-04", "prises-en-charge", "Suspendre un temps", "unique", 2,
    "Nourrisson sous propranolol qui siffle et tousse : quelle infection fait arrêter ?",
    ["Bronchiolite sifflante"],
    ["Spasme possible", "Hiver"],
    "Infection",
    "On reprend le traitement après la guérison respiratoire.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Bronchiolite sifflante", "Rhinopharyngite simple", "Otite séreuse", "Conjonctivite virale")))
C(Carte("v71-113-23", "113-01", "prises-en-charge", "Ne rien faire, mais regarder", "unique", 1,
    "Petit hémangiome du dos à 3 mois, sans gêne : que proposer ?",
    ["Surveillance simple"],
    ["Régression spontanée", "Photos de suivi"],
    "Conduite",
    "La plupart ont disparu vers 4 ou 5 ans.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Surveillance simple", "Exérèse chirurgicale", "Propranolol oral", "Embolisation")))
C(Carte("v71-113-24", "113-01", "sante-publique", "Après, il blanchit", "unique", 2,
    "Croissance d’un hémangiome : à quel âge le plus gros est-il fait ?",
    ["5 à 6 mois"],
    ["Puis plateau", "Involution lente"],
    "Âge",
    "Les formes profondes grandissent un peu plus longtemps.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+5 à 6 mois", "5 à 6 jours", "5 à 6 ans", "2 à 3 semaines")))
C(Carte("v71-113-25", "113-01", "sante-publique", "Nés trop tôt", "unique", 2,
    "Hémangiomes infantiles : quel terrain de naissance les favorise ?",
    ["Prématurés de petit poids"],
    ["Fille", "Anomalie placentaire"],
    "Terrain",
    "Les filles sont trois fois plus touchées.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Prématurés de petit poids", "Garçons nés après terme", "Enfants macrosomes", "Nés par césarienne programmée")))
C(Carte("v71-113-26", "113-03", "maladies", "Là dès le premier jour", "unique", 2,
    "Lésion vasculaire visible à la naissance et sans régression : quelle nature ?",
    ["Malformation"],
    ["Croissance proportionnelle", "Pas d’involution"],
    "Nature",
    "La classification de l’ISSVA oppose tumeurs et malformations.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Malformation", "Hémangiome infantile", "Tumeur maligne", "Ecchymose")))
C(Carte("v71-113-27", "113-07", "signes", "Le doigt perçoit un frémissement", "unique", 2,
    "Masse chaude qui bat et vibre sous le doigt : quel type de lésion ?",
    ["Malformation artérioveineuse"],
    ["Haut débit", "Aggravation à la puberté"],
    "Lésion",
    "Une chirurgie partielle peut la faire flamber.",
    ("CEDEF · Référentiel de dermatologie, item 113 Hémangiomes et malformations vasculaires", "https://www.sfdermato.org"), saisie=unique("+Malformation artérioveineuse", "Malformation lymphatique", "Kyste sébacé", "Hémangiome involué")))
