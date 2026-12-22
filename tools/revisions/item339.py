"""Item 339 · Syndromes coronariens aigus."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

ESC = ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191")
UDMI = ("Quatrième définition universelle de l’infarctus", "https://doi.org/10.1093/eurheartj/ehy462")

LOT = Lot(items=[339], theme={339: "cardio"}, icone={339: "heart"}, etiquette={339: "Syndromes coronariens aigus"})
C = LOT.cartes.append

C(Carte("sca-idm-def", "339-01", "maladies", "Définition de l’infarctus du myocarde", "recall", 3,
    "Nécrose myocardique d’origine ischémique avec cinétique de troponine ?",
    ["Infarctus du myocarde", "Infarctus", "IDM"],
    ["Élévation et/ou baisse de la troponine", "Au moins une valeur > 99e percentile", "Avec signes d’ischémie"],
    "Définition universelle",
    "L’infarctus associe une cinétique de troponine (au moins une valeur > 99e percentile) et des signes d’ischémie (clinique, ECG, imagerie).",
    UDMI, precisions=[P("Seuil de positivité de la troponine ?", ["99e percentile", "99e percentile de la normale", "99e centile"])]))
C(Carte("sca-st-def", "339-02", "maladies", "SCA avec sus-décalage de ST", "diagnosis", 2,
    "Douleur thoracique avec sus-décalage persistant de ST : quel diagnostic ?",
    ["SCA ST+", "STEMI", "Infarctus avec sus-décalage de ST", "SCA avec sus-décalage de ST"],
    ["Occlusion coronaire aiguë", "Reperfusion en urgence", "Ne pas attendre la troponine"],
    "Urgence absolue",
    "Le SCA ST+ traduit une occlusion coronaire complète : reperfusion immédiate sans attendre la troponine.",
    ESC, precisions=[P("Équivalent ST+ à traiter pareil ?", saisie=unique("+Bloc de branche gauche nouveau", "Bloc de branche droit ancien", "Ondes T négatives isolées"))]))
C(Carte("sca-st-seuil", "339-06", "seuils", "Seuil du sus-décalage de ST", "value", 5,
    "Sus-décalage du point J significatif en V2-V3 chez l’homme de plus de 40 ans ?",
    ["2 mm", "0,2 mV"],
    ["1 mm dans les autres dérivations", "Deux dérivations contiguës", "Seuils selon âge et sexe"],
    "Critère ECG",
    "Sus-décalage du point J ≥ 1 mm dans 2 dérivations contiguës, sauf V2-V3 : ≥ 2 mm chez l’homme ≥ 40 ans, 2,5 mm < 40 ans, 1,5 mm chez la femme.",
    UDMI, saisie=curseur("Sus-décalage", 2, 0.5, 4, 0.5, "mm")))
C(Carte("sca-territoires", "339-06", "imagerie", "Territoires ECG de l’infarctus", "match", 4,
    "Associe chaque territoire à ses dérivations ECG.",
    ["Antérieur : V1-V4 ; latéral : D1, aVL, V5-V6 ; inférieur : D2, D3, aVF"],
    ["Miroir à rechercher", "V7-V9 pour le postérieur", "V3R-V4R pour le ventricule droit"],
    "Localisation",
    "Antéroseptal V1-V4, latéral D1-aVL-V5-V6, inférieur D2-D3-aVF, basal (postérieur) V7-V9, ventricule droit V3R-V4R.",
    ESC, saisie=appariement(("Antéroseptal", "V1 à V4"), ("Latéral", "D1, aVL, V5, V6"),
                            ("Inférieur", "D2, D3, aVF"), ("Basal", "V7 à V9"))))
C(Carte("sca-douleur", "339-05", "signes", "Douleur angineuse typique", "signs", 2,
    "Quelles caractéristiques font une douleur angineuse typique ?",
    ["Rétrosternale, constrictive, irradiant vers mâchoire et bras"],
    ["Plus de 20 minutes au repos dans le SCA", "Non modifiée par la respiration", "Atypique chez le diabétique et la femme"],
    "Douleur thoracique",
    "Douleur rétrosternale, en barre, constrictive, irradiant aux mâchoires et aux bras, non positionnelle, prolongée au repos dans le SCA.",
    ESC, saisie=multiple("+Rétrosternale en barre", "+Constrictive", "+Irradiation mâchoire ou bras gauche",
                         "Augmentée à l’inspiration profonde", "Reproduite à la palpation")))
C(Carte("sca-ecg-delai", "339-07", "seuils", "ECG en 10 minutes", "time", 2,
    "Délai maximal pour réaliser l’ECG devant une douleur thoracique ?",
    ["10 minutes", "10 min"],
    ["Dès le premier contact médical", "À répéter si normal"],
    "Premier contact",
    "Un ECG 12 dérivations est réalisé et interprété dans les 10 minutes suivant le premier contact médical.",
    ESC, saisie=curseur("Délai", 10, 5, 60, 5, "minutes"),
    precisions=[P("Numéro à appeler en extrahospitalier ?", ["15", "SAMU", "Centre 15"])]))
C(Carte("sca-reperfusion", "339-10", "prises-en-charge", "Angioplastie primaire", "procedure", 3,
    "SCA ST+ de moins de 12 heures : reperfusion de référence ?",
    ["Angioplastie primaire", "Angioplastie coronaire", "ICP primaire"],
    ["Si réalisable dans les 120 minutes", "Sinon fibrinolyse", "Voie radiale"],
    "Reperfusion",
    "L’angioplastie primaire est la reperfusion de référence si elle peut être faite dans les 120 minutes après le diagnostic ; sinon fibrinolyse.",
    ESC, precisions=[P("Délai maximal diagnostic-passage du guide ?", saisie=curseur("Délai", 120, 30, 240, 30, "minutes"))]))
C(Carte("sca-fibrinolyse", "339-10", "prises-en-charge", "Fibrinolyse préhospitalière", "truefalse", 5,
    "Fibrinolyse d’un SCA ST+ : vrai ou faux ?",
    ["Si angioplastie impossible en 120 min ; puis coronarographie"],
    ["Ténectéplase", "Contre-indications hémorragiques"],
    "Alternative",
    "La fibrinolyse (ténectéplase) est proposée si l’angioplastie ne peut être faite en 120 min ; coronarographie ensuite dans les 2 à 24 h, en urgence si échec.",
    ESC, saisie=vrai_faux("V Indiquée si angioplastie impossible en 120 minutes | Indiquée même si une angioplastie est possible en 30 minutes", "V Suivie d’une coronarographie | Dispensant de coronarographie",
                          "F Réservée aux SCA sans sus-décalage | Réservée aux SCA avec sus-décalage persistant", "F Possible malgré un AVC hémorragique récent | Contre-indiquée après un AVC hémorragique")))
C(Carte("sca-dapt", "339-11", "medicaments", "Double antiagrégation plaquettaire", "signs", 3,
    "Quels antithrombotiques associer à la phase aiguë d’un SCA ?",
    ["Aspirine, inhibiteur de P2Y12, anticoagulant"],
    ["Prasugrel ou ticagrélor", "Héparine non fractionnée ou énoxaparine", "DAPT 12 mois"],
    "Antithrombotiques",
    "Aspirine + inhibiteur de P2Y12 (prasugrel ou ticagrélor de préférence) + anticoagulation parentérale à la phase aiguë ; double antiagrégation 12 mois.",
    ESC, saisie=multiple("+Aspirine", "+Inhibiteur de P2Y12", "+Anticoagulant parentéral", "AINS", "Fibrinolytique systématique"),
    precisions=[P("Durée standard de la double antiagrégation ?", saisie=curseur("Durée", 12, 1, 24, 1, "mois"))]))
C(Carte("sca-troponine", "339-02", "biologie", "Troponine dans le SCA non ST+", "exam", 2,
    "Dosage qui distingue infarctus non ST+ et angor instable ?",
    ["Troponine", "Troponine hypersensible", "Troponine US"],
    ["Algorithme 0 h / 1 h", "Cinétique"],
    "SCA non ST+",
    "La troponine hypersensible, dosée à H0 et H1 (ou H2), distingue l’infarctus sans sus-décalage de l’angor instable.",
    ESC, precisions=[P("Délai du second dosage dans l’algorithme rapide ?", saisie=curseur("Délai", 1, 1, 6, 1, "heure"))]))
C(Carte("sca-nst-risque", "339-11", "prises-en-charge", "Coronarographie selon le risque", "sort", 6,
    "SCA non ST+ : range chaque situation selon le délai de coronarographie.",
    ["Immédiate : choc, douleur réfractaire ; < 24 h : infarctus confirmé"],
    ["Très haut risque : < 2 h", "Haut risque : < 24 h", "GRACE > 140"],
    "Stratégie invasive",
    "Très haut risque (choc, instabilité, douleur réfractaire, arythmie grave) : coronarographie immédiate (< 2 h) ; haut risque (infarctus confirmé, ST dynamique, GRACE > 140) : < 24 h.",
    ESC, saisie=tri("Immédiate (< 2 h)", "Précoce (< 24 h)", a=["Choc cardiogénique", "Douleur réfractaire", "Arythmie ventriculaire"],
                    b=["Infarctus non ST+ confirmé", "Modifications dynamiques de ST", "Score GRACE > 140"])))
C(Carte("sca-complications", "339-11", "complications", "Complications de l’infarctus", "match", 5,
    "Associe chaque complication de l’infarctus à sa période typique.",
    ["Arythmie ventriculaire : premières heures ; péricardite tardive : semaines"],
    ["Rupture septale ou pariétale", "Insuffisance mitrale ischémique", "Syndrome de Dressler"],
    "Complications",
    "FV et TV dans les premières heures, ruptures mécaniques (septale, pilier, paroi) vers J3-J7, anévrisme ventriculaire et péricardite tardive (Dressler) en semaines.",
    ESC, saisie=appariement(("Fibrillation ventriculaire", "Premières heures"), ("Rupture septale", "Première semaine"),
                            ("Syndrome de Dressler", "Plusieurs semaines"))))
C(Carte("sca-prevention", "339-12", "prises-en-charge", "Prévention secondaire après SCA", "signs", 3,
    "Quel traitement au long cours après un SCA ?",
    ["Antiagrégant, statine forte dose, bêtabloquant, IEC"],
    ["LDL < 0,55 g/L", "Programme d’effort encadré", "Facteurs de risque"],
    "Prévention secondaire",
    "Aspirine (± P2Y12 12 mois), statine forte dose, bêtabloquant et IEC selon la FEVG, réadaptation cardiaque, arrêt du tabac. Cible de LDL : < 0,55 g/L (1,4 mmol/L) selon l’ESC 2019 et 2023 ; la HAS (2017) retient < 0,70 g/L (1,8 mmol/L) au très haut risque. Les annales mélangent les deux : lire la source citée dans l’énoncé.",
    ESC, saisie=multiple("+Antiagrégant plaquettaire", "+Statine à forte dose", "+Réadaptation cardiaque", "+Arrêt du tabac",
                         "Anticoagulant oral", "AINS au long cours"),
    precisions=[P("Cible de LDL-cholestérol selon l’ESC 2023 ?", saisie=curseur("LDL", 0.55, 0.3, 1.6, 0.05, "g/L"))]))
C(Carte("sca-ordre", "339-11", "prises-en-charge", "Filière du SCA ST+", "order", 4,
    "Ordonne la prise en charge d’un SCA ST+.",
    ["Appel du 15 → ECG → antithrombotiques → salle de cathétérisme"],
    ["Pas de passage aux urgences", "Admission directe en salle", "USIC ensuite"],
    "Filière",
    "Appel du 15, ECG dans les 10 minutes, aspirine et anticoagulant, transfert direct en salle de cathétérisme, puis USIC.",
    ESC, saisie=ordre("Appel du 15", "ECG 12 dérivations", "Aspirine et anticoagulant", "Angioplastie primaire", "USIC")))
C(Carte("sca-o2", "339-11", "seuils", "Oxygène dans le SCA si SpO2 < 90 %", "value", 4,
    "SCA : saturation en dessous de laquelle on administre de l’oxygène ?",
    ["90 %", "SpO2 < 90 %"],
    ["Pas de bénéfice si saturation normale", "Morphine si douleur intense"],
    "Traitements adjuvants",
    "L’oxygène n’est indiqué qu’en cas d’hypoxémie (SpO2 < 90 %) ; pas de bénéfice chez le patient normoxique. Ancienne règle abandonnée : le schéma « MONA » (morphine, oxygène, nitrés, aspirine systématiques) ; la morphine n’est plus systématique (ESC 2023).",
    ESC, saisie=curseur("SpO2 en dessous de laquelle on oxygène", 90, 80, 98, 1, "%")))

C(Carte("sca-ancien", "339-11", "prises-en-charge", "Anciennes règles du SCA", "sort", 3,
    "SCA : ancienne règle ou règle actuelle ?",
    ["Actuelle : oxygène seulement si SpO2 < 90 %"],
    ["Schéma MONA abandonné", "ESC 2023"],
    "Ancienne ou actuelle",
    "Le schéma « MONA » systématique est abandonné : oxygène seulement si SpO2 < 90 %, morphine seulement si douleur intense (ESC 2023).",
    ESC, saisie=tri("Ancienne règle", "Règle actuelle", a=["Oxygène systématique", "Morphine systématique"],
                    b=["Oxygène si SpO2 < 90 %", "Morphine si douleur intense"])))
C(Carte("sca2-epid", "339-03", "sante-publique", "Épidémiologie des SCA", "truefalse", 2,
    "Épidémiologie des SCA en France : vrai ou faux ?",
    ["Environ 100 000 infarctus/an, mortalité en baisse"],
    ["Mortalité hospitalière d’environ 5 %", "Décès préhospitaliers"],
    "Mortalité",
    "La maladie coronarienne est une cause majeure de décès. En France, environ 100 000 infarctus du myocarde par an ; la mortalité hospitalière est d’environ 5 % (plus élevée dans le ST+ et chez la femme âgée), avec de nombreux décès préhospitaliers (mort subite par trouble du rythme). La mortalité a fortement baissé grâce à la reperfusion précoce.",
    ESC, saisie=vrai_faux("V La mortalité a diminué grâce à la reperfusion | La mortalité a augmenté malgré la reperfusion", "V Une part des décès survient avant l’hôpital | Les décès surviennent à l’hôpital", "F Le SCA est devenu rare en France | Le SCA reste fréquent en France", "V La mort subite est souvent rythmique | La mort subite est rarement rythmique")))
C(Carte("sca2-physio", "339-04", "mecanismes", "Physiopathologie de l’ischémie coronaire", "match", 2,
    "Associe chaque situation coronaire à son mécanisme.",
    ["Thrombus occlusif, non occlusif, sténose fixe"],
    ["Rupture ou érosion de plaque", "Déséquilibre apports-besoins"],
    "Thrombus",
    "SCA : rupture ou érosion d’une plaque d’athérome avec activation plaquettaire et thrombose. Thrombus occlusif : ischémie transmurale, sus-décalage de ST. Thrombus non occlusif ou embolies distales : SCA sans sus-décalage. Angor stable : sténose fixe responsable d’un déséquilibre entre apports et besoins en oxygène à l’effort. Infarctus de type 2 : déséquilibre sans thrombose (anémie, tachycardie).",
    ESC, saisie=appariement(("Thrombus occlusif", "Sus-décalage de ST"), ("Thrombus non occlusif", "SCA sans sus-décalage"), ("Sténose fixe", "Angor stable d’effort"), ("Anémie sévère", "Infarctus de type 2"))))
C(Carte("sca2-coro", "339-08", "imagerie", "Coronarographie et coroscanner", "match", 2,
    "Associe chaque situation à l’examen coronaire adapté.",
    ["Coronarographie : diagnostic et traitement ; coroscanner : exclusion"],
    ["Délai dans le ST+", "Probabilité faible à intermédiaire"],
    "Invasif ou non",
    "La coronarographie est l’examen de référence, diagnostique et thérapeutique (angioplastie) : en urgence dans le ST+ (moins de 120 min après le diagnostic), immédiate (moins de 2 h) dans le ST- à très haut risque, dans les 24 h si haut risque. Le coroscanner sert à exclure une maladie coronaire chez un patient à probabilité faible à intermédiaire (douleur thoracique avec troponine non contributive, angor stable).",
    ESC, saisie=appariement(("SCA avec sus-décalage de ST", "Coronarographie en urgence"), ("Douleur atypique à faible probabilité", "Coroscanner"), ("ST- avec choc cardiogénique", "Coronarographie immédiate"))))
C(Carte("sca2-15", "339-09", "prises-en-charge", "Appeler le 15 devant une douleur thoracique", "truefalse", 1,
    "Douleur thoracique évoquant un SCA à domicile : vrai ou faux ?",
    ["Appel immédiat du 15, pas de transport par ses propres moyens"],
    ["Plus de 20 minutes", "SMUR, ECG sur place"],
    "Centre 15",
    "Toute douleur thoracique évocatrice de SCA, notamment de plus de 20 minutes ou résistante à la trinitrine, impose l’appel immédiat du SAMU-Centre 15 : ECG sur place par le SMUR, orientation directe vers une salle de coronarographie. Le patient ne doit pas se rendre par ses propres moyens aux urgences ni chez son médecin.",
    ESC, saisie=vrai_faux("V Le 15 est appelé immédiatement | Le médecin traitant est appelé en premier", "F Le patient conduit jusqu’aux urgences | Le patient ne conduit pas jusqu’aux urgences", "V L’ECG est fait sur place | L’ECG attend l’arrivée à l’hôpital", "F On attend que la douleur passe | On n’attend pas que la douleur passe")))

LOT.combos += [
    ("Reconnaître le SCA", ["sca-douleur", "sca-ecg-delai", "sca-st-def", "sca-st-seuil", "sca-territoires"]),
    ("Définitions", ["sca-idm-def", "sca-troponine", "sca-nst-risque"]),
    ("Traiter le ST+", ["sca-ordre", "sca-reperfusion", "sca-fibrinolyse", "sca-dapt", "sca-o2"]),
    ("Après l’infarctus", ["sca-complications", "sca-prevention"]),
]

# --- variantes 2026-12 ---
C(Carte("sca-v-atypique", "339-05", "signes", "Présentations atypiques du SCA", "multi", 5,
    "SCA : terrains et présentations atypiques à connaître ?",
    ["Femme, diabétique, sujet âgé : épigastralgie, dyspnée"],
    ["Sans douleur typique", "Neuropathie", "Grand âge"],
    "Atypies",
    "Les présentations atypiques sont plus fréquentes chez la femme, le diabétique (neuropathie) et le sujet âgé : douleur épigastrique, dyspnée isolée, malaise, fatigue, confusion, douleur limitée à la mâchoire ou aux bras. L’ECG s’impose devant toute douleur thoracique ou symptôme évocateur sur ces terrains.",
    ESC, saisie=multiple("+Douleur épigastrique", "+Dyspnée isolée", "+Malaise chez le diabétique", "+Confusion du sujet âgé", "Douleur reproduite à la palpation", "Douleur positionnelle en coup de poignard")))
C(Carte("sca-v-troponine", "339-07", "biologie", "Cinétique de la troponine", "truefalse", 6,
    "Troponine ultrasensible dans le SCA : vrai ou faux ?",
    ["Cinétique sur deux dosages rapprochés"],
    ["Algorithme 0 h/1 h", "99e percentile", "Autres causes"],
    "Interprétation",
    "La troponine hypersensible s’interprète par sa cinétique (algorithme 0 h/1 h ou 0 h/2 h de l’ESC). Une élévation au-dessus du 99e percentile n’est pas spécifique du SCA : myocardite, embolie pulmonaire, insuffisance rénale, sepsis, tachycardie. Un sus-décalage du ST persistant ne doit pas attendre la troponine.",
    ESC, saisie=vrai_faux("V Une élévation peut se voir dans l’embolie pulmonaire | Une élévation exclut l’embolie pulmonaire",
                          "V Le ST+ persistant n’attend pas la troponine | Le ST+ persistant attend la troponine",
                          "F Un dosage unique normal à l’arrivée suffit | Un second dosage rapproché est nécessaire",
                          "F Une troponine élevée signe un infarctus | Une troponine élevée n’est pas spécifique de l’infarctus")))
C(Carte("sca-v2-15-gestes", "339-09", "prises-en-charge", "Douleur thoracique à domicile", "multi", 5,
    "Douleur thoracique évoquant un SCA à domicile : bons réflexes ?",
    ["Appeler le 15, rester au repos"],
    ["Régulation", "Transport", "Défibrillateur"],
    "Premiers gestes",
    "Devant une douleur thoracique évoquant un SCA : appeler immédiatement le SAMU-Centre 15 (pas de transport par ses propres moyens, pas de passage chez le médecin traitant), rester au repos, ne pas manger ni boire, prendre de l’aspirine sur conseil du régulateur, avoir un défibrillateur accessible. Le SMUR réalise l’ECG et oriente vers une salle de cathétérisme.",
    ESC, saisie=multiple("+Appeler le 15", "+Rester au repos", "+Attendre le SMUR", "Conduire jusqu’aux urgences", "Attendre le lendemain", "Consulter son médecin traitant d’abord")))
C(Carte("sca-v2-15-vf", "339-09", "prises-en-charge", "Appel du 15 et SCA", "truefalse", 5,
    "Suspicion de SCA en ville : vrai ou faux ?",
    ["SAMU-Centre 15 sans délai"],
    ["SMUR", "ECG", "Orientation"],
    "Filière",
    "L’appel au 15 permet l’envoi d’un SMUR, l’ECG sur place, le traitement initial et l’orientation directe vers une salle de coronarographie (gain de temps sur la reperfusion), en évitant le passage par les urgences. Le risque principal des premières heures est la fibrillation ventriculaire.",
    ESC, saisie=vrai_faux("V Le SMUR peut orienter directement en salle de coronarographie | Le patient passe par les urgences avant la salle",
                          "V La fibrillation ventriculaire menace les premières heures | Le risque rythmique est faible au début",
                          "F Le patient doit venir par ses propres moyens | Le patient ne doit pas venir par ses propres moyens")))
C(Carte("sca-v2-revasc", "339-10", "prises-en-charge", "Modalités de revascularisation", "match", 6,
    "Associe chaque situation coronaire à la revascularisation habituelle.",
    ["ST+ < 12 h : angioplastie ; tritronculaire diabétique : pontage"],
    ["Délai", "Anatomie", "Heart Team"],
    "Choix",
    "SCA ST+ < 12 h : angioplastie primaire si délai < 120 min, sinon fibrinolyse puis coronarographie. SCA non ST+ : coronarographie selon le risque (< 2 h si très haut risque, < 24 h si haut risque). Atteinte pluritronculaire complexe ou tronc commun, surtout chez le diabétique : pontage aortocoronarien discuté en Heart Team.",
    ESC, saisie=appariement(("SCA ST+ de 3 heures", "Angioplastie primaire"), ("Tritronculaire chez un diabétique", "Pontage aortocoronarien"), ("Angioplastie impossible avant 120 min", "Fibrinolyse"))))
C(Carte("sca-v2-douleur-vf", "339-05", "signes", "Douleur angineuse", "truefalse", 5,
    "Douleur angineuse typique : vrai ou faux ?",
    ["Rétrosternale, constrictive, irradiante"],
    ["Mâchoire", "Effort", "Trinitrine"],
    "Caractéristiques",
    "Douleur angineuse typique : rétrosternale, en barre, constrictive, irradiant vers la mâchoire, le cou, les épaules ou les bras (gauche surtout). Dans l’angor stable, elle survient à l’effort et cède au repos ou à la trinitrine en quelques minutes ; dans le SCA, elle est prolongée (> 20 min), de repos, résistante à la trinitrine.",
    ESC, saisie=vrai_faux("V Une irradiation à la mâchoire est possible | Une irradiation à la mâchoire écarte l’angor",
                          "V La douleur du SCA résiste à la trinitrine | La douleur du SCA cède à la trinitrine",
                          "F Une douleur punctiforme reproduite à la palpation est typique | Une douleur reproduite à la palpation est atypique")))
C(Carte("sca-v2-miroir", "339-06", "signes", "Signes ECG du SCA", "single", 6,
    "Sus-décalage ST en D2, D3, aVF avec sous-décalage en D1, aVL. Territoire ?",
    ["Inférieur"],
    ["Coronaire droite", "Miroir", "Dérivations"],
    "Localisation",
    "Territoires : antérieur (V1-V4, IVA), latéral haut (D1, aVL) et bas (V5-V6, circonflexe), inférieur (D2, D3, aVF, coronaire droite le plus souvent), postérieur (V7-V9, miroir en V1-V3), VD (V3R, V4R). Le sous-décalage en miroir dans les dérivations opposées confirme l’origine ischémique. Un BBG nouveau ou un rythme électro-entraîné compliquent la lecture.",
    ESC, saisie=unique("+Inférieur", "Antérieur étendu", "Latéral haut", "Septal")))
C(Carte("sca-v2-def", "339-01", "maladies", "Définition de l’infarctus", "truefalse", 6,
    "Infarctus du myocarde : vrai ou faux ?",
    ["Troponine en hausse ou baisse + ischémie"],
    ["99e percentile", "Cinétique", "Type 2"],
    "Définition universelle",
    "L’infarctus (4e définition universelle) associe une élévation et/ou une baisse de la troponine avec au moins une valeur > 99e percentile, et des signes d’ischémie (symptômes, modifications ECG, onde Q, imagerie, thrombus coronaire). Type 1 : rupture de plaque. Type 2 : déséquilibre apport-besoin (anémie, tachycardie, choc). Une troponine élevée stable sans cinétique évoque une atteinte myocardique chronique.",
    UDMI, saisie=vrai_faux("V Un infarctus de type 2 vient d’un déséquilibre apport-besoin | Un infarctus de type 2 vient d’une rupture de plaque",
                           "V Une cinétique de la troponine est nécessaire | Une troponine stable suffit",
                           "F Une troponine élevée et stable définit l’infarctus | Une troponine élevée et stable évoque une atteinte chronique")))
C(Carte("sca-v2-ecg-indic", "339-07", "biologie", "ECG et troponine dans le SCA", "truefalse", 6,
    "Douleur thoracique, ECG initial normal : vrai ou faux ?",
    ["ECG répété et troponine à H0-H1"],
    ["Algorithme", "Répétition", "V7-V9"],
    "Ne pas conclure",
    "Un ECG normal n’élimine pas un SCA : le répéter (en cas de récidive douloureuse, et à 3 h), réaliser V7-V9 et V3R-V4R si besoin, doser la troponine ultrasensible à H0 et H1 (ou H2) selon l’algorithme ESC. ECG dans les 10 minutes du premier contact médical.",
    ESC, saisie=vrai_faux("V Les dérivations V7-V9 peuvent démasquer un infarctus postérieur | Les dérivations V7-V9 servent au territoire antérieur",
                          "V L’ECG est répété en cas de récidive douloureuse | L’ECG est fait une fois",
                          "F Un ECG normal élimine un SCA | Un ECG normal n’élimine pas un SCA")))
C(Carte("sca-w-15-transport", "339-09", "prises-en-charge", "Appel du SAMU", "single", 6,
    "Douleur thoracique évocatrice d’un SCA à domicile : transport ?",
    ["SMUR médicalisé"],
    ["Régulation", "Défibrillateur", "Mobile"],
    "Équipe médicale",
    "Devant une douleur évocatrice de SCA, appel immédiat du 15 : le transport est médicalisé (SMUR), avec ECG sur place, défibrillateur et orientation directe vers une salle de coronarographie si ST+.",
    ESC, saisie=unique("+SMUR médicalisé", "Voiture personnelle", "Taxi conventionné", "Rendez-vous au cabinet du cardiologue le lendemain")))
C(Carte("sca-w-15-delai-vf", "339-09", "prises-en-charge", "Appel du SAMU", "truefalse", 6,
    "Premiers gestes d’un SCA en ville : vrai ou faux ?",
    ["Appel du 15 sans délai"],
    ["Repos", "Défibrillation", "Régulation"],
    "Chaîne de survie",
    "Le patient (ou l’entourage) appelle le 15 dès la douleur ; il reste au repos, ne conduit pas. Le risque de mort subite par trouble du rythme est maximal dans la première heure.",
    ESC, saisie=vrai_faux("V Le risque de fibrillation ventriculaire est maximal au début | Le risque de fibrillation ventriculaire est maximal au 7e jour",
                          "V Le patient reste au repos | Le patient se rend aux urgences en conduisant",
                          "V Le médecin traitant appelle le 15 | Le médecin traitant programme un ECG d’effort")))
C(Carte("sca-w-revasc-fibrino", "339-10", "medicaments", "Fibrinolyse", "single", 6,
    "SCA ST+ de 2 h, angioplastie possible en 3 h seulement : stratégie ?",
    ["Fibrinolyse préhospitalière"],
    ["Délai", "Thrombolytique", "Ténectéplase"],
    "Reperfusion rapide",
    "Si l’angioplastie primaire ne peut être réalisée dans les 120 minutes suivant le diagnostic, une fibrinolyse (ténectéplase) est faite sans délai, suivie d’une coronarographie (2 à 24 h, ou immédiate si échec).",
    ESC, saisie=unique("+Fibrinolyse préhospitalière", "Pontage aorto-coronarien", "Traitement médical sans reperfusion", "Attente de l’angioplastie même à 3 heures")))
C(Carte("sca-w-revasc-pontage", "339-10", "prises-en-charge", "Revascularisation coronaire", "single", 6,
    "Coronaropathie tritronculaire chez un diabétique : revascularisation habituelle ?",
    ["Pontage aorto-coronarien"],
    ["Chirurgie", "Greffons", "Heart team"],
    "Lésions diffuses",
    "En cas d’atteinte tritronculaire, surtout chez le diabétique, ou d’atteinte complexe du tronc commun, le pontage aorto-coronarien est en général préféré à l’angioplastie (décision en heart team).",
    ESC, saisie=unique("+Pontage aorto-coronarien", "Fibrinolyse", "Angioplastie au ballon sans stent", "Traitement médical exclusif par trinitrine")))
C(Carte("sca-w-douleur-atyp", "339-05", "signes", "Présentations atypiques du SCA", "single", 6,
    "Femme âgée diabétique, dyspnée et épigastralgies isolées : diagnostic à éliminer ?",
    ["SCA"],
    ["ECG", "Atypique", "Terrain"],
    "Forme trompeuse",
    "Chez la femme, le diabétique et le sujet âgé, le SCA peut se présenter par une dyspnée, des épigastralgies, des nausées, un malaise ou une asthénie : ECG systématique.",
    ESC, saisie=unique("+SCA", "Gastrite", "Crise d’angoisse", "Reflux gastro-œsophagien simple")))
C(Carte("sca-w-douleur-repos", "339-05", "signes", "Douleur angineuse", "single", 6,
    "Douleur constrictive au repos de plus de 20 minutes, résistante à la trinitrine : évoque ?",
    ["SCA"],
    ["Durée", "Repos", "Dérivés nitrés"],
    "Ischémie prolongée",
    "Une douleur angineuse de repos prolongée (> 20 min), non soulagée par la trinitrine, évoque un SCA ; l’angor d’effort stable cède en quelques minutes au repos ou à la trinitrine.",
    ESC, saisie=unique("+SCA", "Angor stable", "Douleur pariétale", "Péricardite chronique constrictive")))
C(Carte("sca-w-ecg-bbg", "339-06", "signes", "ECG du SCA", "single", 6,
    "Douleur angineuse avec bloc de branche gauche nouveau : conduite ?",
    ["Comme un ST+"],
    ["Équivalent", "Reperfusion", "Bloc"],
    "Urgence coronaire",
    "Un bloc de branche gauche (ou droit) nouveau ou présumé nouveau avec douleur évocatrice est un équivalent de ST+ : stratégie de reperfusion en urgence.",
    ESC, saisie=unique("+Comme un ST+", "ECG de contrôle à 24 h", "Épreuve d’effort", "Holter ECG sur 24 heures en ambulatoire")))
C(Carte("sca-w-ecg-posterieur", "339-06", "signes", "ECG du SCA", "single", 6,
    "Sous-décalage ST en V1-V3 avec douleur angineuse : dérivations à enregistrer ?",
    ["V7, V8, V9"],
    ["Postérieur", "Miroir", "Dos"],
    "Territoire caché",
    "Un sous-décalage de V1 à V3 peut être le miroir d’un infarctus postérieur (basal) : enregistrer V7-V9 ; un sus-décalage ≥ 0,5 mm y affirme un ST+. Pour le ventricule droit : V3R, V4R.",
    ESC, saisie=unique("+V7, V8, V9", "D1, aVL", "aVR et V1", "V3R et V4R chez un patient sans atteinte inférieure")))
C(Carte("sca-w-def-type2", "339-01", "maladies", "Définition de l’infarctus", "single", 6,
    "Infarctus par déséquilibre apport-besoin en oxygène, sans rupture de plaque : type ?",
    ["Type 2"],
    ["Anémie", "Tachycardie", "Hypoxémie"],
    "Mécanisme fonctionnel",
    "Infarctus de type 1 : rupture ou érosion de plaque avec thrombose. Type 2 : déséquilibre entre apports et besoins en oxygène (anémie, tachyarythmie, hypotension, hypoxémie), sans rupture de plaque.",
    UDMI, saisie=unique("+Type 2", "Type 1", "Type 4a", "Type 5 après pontage")))
C(Carte("sca-w-def-lesion", "339-01", "biologie", "Définition de l’infarctus", "single", 6,
    "Troponine élevée stable, sans signe d’ischémie : qualification ?",
    ["Lésion myocardique chronique"],
    ["Cinétique", "Insuffisance rénale", "Plateau"],
    "Pas d’ischémie",
    "Une troponine au-dessus du 99e percentile définit une lésion myocardique. Aiguë si elle varie, chronique si elle est stable. L’infarctus exige en plus des signes d’ischémie (clinique, ECG, imagerie).",
    UDMI, saisie=unique("+Lésion myocardique chronique", "Infarctus de type 1", "Angor instable", "Infarctus de type 2 secondaire à une anémie")))
C(Carte("sca-w-ecg-repete", "339-07", "methodologie", "ECG et SCA", "single", 6,
    "Douleur thoracique récidivante, ECG initial normal : conduite ?",
    ["ECG répétés"],
    ["Évolution", "Crise", "Comparaison"],
    "Dynamique",
    "Un ECG normal n’élimine pas un SCA : répéter l’ECG (surtout lors d’une récidive douloureuse) et doser la troponine ultrasensible à H0 puis H1 ou H2.",
    ESC, saisie=unique("+ECG répétés", "Retour à domicile", "Épreuve d’effort immédiate", "Scintigraphie myocardique dans les trois mois")))
C(Carte("sca-w-def-nst", "339-02", "maladies", "SCA non ST+", "single", 6,
    "Douleur angineuse, ECG sans sus-décalage, troponine en hausse : diagnostic ?",
    ["Infarctus non ST+"],
    ["Cinétique", "Sous-décalage", "Troponine"],
    "Nécrose sans sus-décalage",
    "SCA non ST+ : sans sus-décalage persistant. Avec élévation et cinétique de troponine : infarctus non ST+ ; troponine normale : angor instable.",
    ESC, saisie=unique("+Infarctus non ST+", "Angor instable", "SCA ST+", "Angor stable d’effort avec épreuve positive")))
C(Carte("sca-w-def-ai", "339-02", "maladies", "Angor instable", "single", 6,
    "Angor de repos récent, ECG sans sus-décalage, troponine normale : diagnostic ?",
    ["Angor instable"],
    ["Ischémie", "Nécrose absente", "Repos"],
    "Pas de nécrose",
    "L’angor instable est un SCA non ST+ sans élévation de troponine : ischémie sans nécrose. Avec la troponine ultrasensible, il devient rare.",
    ESC, saisie=unique("+Angor instable", "Infarctus non ST+", "Infarctus ST+", "Infarctus de type 2 sur tachycardie")))
C(Carte("sca-w-epid", "339-03", "sante-publique", "Épidémiologie du SCA", "single", 6,
    "Mortalité hospitalière d’un infarctus ST+ aujourd’hui en France ?",
    ["Environ 5 %"],
    ["Registres", "Baisse", "Reperfusion"],
    "Progrès thérapeutiques",
    "Environ 100 000 infarctus par an en France ; la mortalité hospitalière du ST+ est d’environ 5 %, en forte baisse grâce à la reperfusion et aux traitements, mais la mortalité préhospitalière reste importante.",
    ESC, saisie=unique("+Environ 5 %", "Environ 50 %", "Moins de 0,1 %", "Environ 30 % des patients hospitalisés")))
C(Carte("sca-w-angor-tt", "339-12", "medicaments", "Angor stable", "single", 6,
    "Angor stable : traitement antiangineux de première intention ?",
    ["Bêtabloquant"],
    ["Fréquence", "Effort", "Consommation"],
    "Bradycardisant",
    "Angor stable : bêtabloquant (ou inhibiteur calcique) en première intention, trinitrine sublinguale en crise, aspirine, statine, contrôle des facteurs de risque ; revascularisation si symptômes persistants.",
    ESC, saisie=unique("+Bêtabloquant", "AINS", "Digoxine", "Diurétique de l’anse à forte dose")))
C(Carte("sca-w-coroscanner", "339-08", "imagerie", "Coroscanner", "single", 6,
    "Douleur thoracique, probabilité faible à intermédiaire de coronaropathie : examen ?",
    ["Coroscanner"],
    ["Valeur prédictive négative", "Non invasif", "Injection"],
    "Exclusion",
    "Le coroscanner, non invasif, a une excellente valeur prédictive négative : utile si la probabilité est faible à intermédiaire. La coronarographie est invasive, diagnostique et thérapeutique.",
    ESC, saisie=unique("+Coroscanner", "Coronarographie", "Angioplastie diagnostique", "Échographie transœsophagienne avec épreuve")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("sca-x-ec1", "339-06", "imagerie", "ECG du SCA ST+", "truefalse", 5,
    "ECG du SCA ST+ : vrai ou faux ?",
    ["Vrai"],
    ["Miroir", "Femme", "Seuil"],
    "Critères",
    "Sus-décalage ST ≥ 1 mm dans 2 dérivations contiguës, sauf V2-V3 : ≥ 2 mm chez l’homme de plus de 40 ans, ≥ 2,5 mm avant 40 ans, ≥ 1,5 mm chez la femme. Le sous-décalage en miroir confirme l’origine ischémique.",
    ESC, saisie=vrai_faux("V Le seuil en V2-V3 est de 1,5 mm chez la femme | Le seuil en V2-V3 est de 3 mm chez la femme",
                         "V Le miroir conforte l’origine ischémique | Le miroir élimine l’origine ischémique",
                         "V Deux dérivations contiguës sont nécessaires | Une dérivation isolée suffit")))
C(Carte("sca-x-ec2", "339-06", "seuils", "Seuil du sus-décalage ST", "range", 5,
    "Sus-décalage ST significatif en V2-V3 chez la femme (mm) ?",
    ["1,5"],
    ["Point J", "Dérivations", "Sexe"],
    "Seuil",
    "En V2-V3 : ≥ 1,5 mm chez la femme, ≥ 2 mm chez l’homme de plus de 40 ans, ≥ 2,5 mm avant 40 ans ; ≥ 1 mm dans les autres dérivations.",
    ESC, saisie=curseur("Sus-décalage (mm)", 1.5, 0.5, 4, 0.5, "mm")))
C(Carte("sca-x-ec3", "339-06", "imagerie", "Infarctus du ventricule droit", "single", 6,
    "SCA ST+ inférieur avec hypotension : dérivations à ajouter ?",
    ["V3R et V4R"],
    ["Droit", "Coronaire droite", "Remplissage"],
    "Extension",
    "Un SCA inférieur (coronaire droite le plus souvent) impose de chercher une extension au ventricule droit (V3R-V4R) et postérieure (V7-V9). Infarctus du VD : éviter les dérivés nitrés, remplissage prudent.",
    ESC, saisie=unique("+V3R et V4R", "aVR et V1 seulement", "D1 et aVL", "V5 et V6")))
C(Carte("sca-x-ec4", "339-06", "imagerie", "Pièges de l’ECG", "multi", 5,
    "Anomalies gênant le diagnostic ECG de SCA ST+ ?",
    ["Bloc de branche gauche", "Rythme électro-entraîné", "Hypertrophie ventriculaire gauche"],
    ["Pacemaker", "QRS larges", "Repolarisation"],
    "Interprétation",
    "Bloc de branche gauche, rythme électro-entraîné et hypertrophie ventriculaire gauche compliquent la lecture du segment ST. Avec une douleur évocatrice, un BBG ou un rythme électro-entraîné fait discuter une reperfusion en urgence.",
    ESC, saisie=multiple("+Bloc de branche gauche", "+Rythme électro-entraîné", "+Hypertrophie ventriculaire gauche", "Rythme sinusal à 70/min", "Axe normal")))
C(Carte("sca-x-ec5", "339-06", "prises-en-charge", "Équivalent de ST+", "single", 5,
    "Équivalent de ST+ à l’ECG : conséquence thérapeutique ?",
    ["Reperfusion en urgence"],
    ["Angioplastie", "Délai", "Thrombolyse"],
    "Stratégie",
    "Bloc de branche gauche présumé nouveau avec douleur évocatrice, infarctus postérieur (sous-décalage V1-V3 avec sus-décalage V7-V9) : équivalents de ST+, stratégie de reperfusion en urgence.",
    ESC, saisie=unique("+Reperfusion en urgence", "Troponine à H3 avant décision", "Épreuve d’effort le lendemain", "Coronarographie programmée à un mois")))
C(Carte("sca-x-ec6", "339-06", "imagerie", "Territoire latéral haut", "single", 6,
    "Sus-décalage ST en D1 et aVL : territoire ?",
    ["Latéral haut"],
    ["Circonflexe", "Diagonale", "Miroir inférieur"],
    "Territoires",
    "Territoires : antérieur V1-V4 (antéroseptal V1-V3, apical V4), latéral haut D1-aVL, latéral bas V5-V6, inférieur D2-D3-aVF, postérieur V7-V9, ventricule droit V3R-V4R.",
    ESC, saisie=unique("+Latéral haut", "Inférieur", "Antéroseptal", "Ventricule droit")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("sca-u-def1", "339-02", "maladies", "SCA ST+", "single", 5,
    "SCA ST+ : mécanisme et conduite ?",
    ["Occlusion complète, reperfusion immédiate"],
    ["Thrombus", "Délai", "Coronarographie"],
    "Définition",
    "Le SCA ST+ traduit une occlusion coronaire complète : reperfusion immédiate (angioplastie primaire ou thrombolyse) sans attendre la troponine ; le SCA non ST+ traduit une occlusion incomplète, la troponine distingue l’infarctus sans sus-décalage de l’angor instable.",
    ESC, saisie=unique("+Occlusion complète, reperfusion immédiate", "Occlusion partielle, troponine à H3 d’abord", "Spasme, dérivés nitrés et surveillance", "Péricardite, AINS")))
C(Carte("sca-u-def2", "339-02", "biologie", "Angor instable", "single", 5,
    "Douleur de repos, ECG sans sus-décalage, troponine élevée avec cinétique : diagnostic ?",
    ["Infarctus sans sus-décalage de ST"],
    ["Nécrose", "Cinétique", "Ischémie"],
    "Avec nécrose",
    "L’angor instable correspond à une ischémie sans nécrose (troponine normale, dosée à H0 puis H1 ou H2) ; une troponine élevée signe un infarctus sans sus-décalage de ST.",
    UDMI, saisie=unique("+Infarctus sans sus-décalage de ST", "Angor instable", "Infarctus avec sus-décalage de ST", "Angor stable d’effort")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("sca-s-rev1", "339-10", "prises-en-charge", "Après fibrinolyse", "single", 5,
    "SCA ST+ fibrinolysé avec succès : suite de la prise en charge ?",
    ["Coronarographie dans les 2 à 24 h"],
    ["Transfert", "Stratégie", "Angioplastie"],
    "Revascularisation",
    "L’angioplastie primaire est la reperfusion de référence si elle peut être faite dans les 120 minutes après le diagnostic ; sinon fibrinolyse, suivie d’un transfert pour coronarographie dans les 2 à 24 h (immédiate si échec) ; pontage aortocoronarien discuté en Heart Team pour les lésions pluritronculaires complexes.",
    ESC, saisie=unique("+Coronarographie dans les 2 à 24 h", "Surveillance clinique sans coronarographie", "Coronarographie à 3 mois", "Épreuve d’effort à J2")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("sca-h-ang1", "339-12", "medicaments", "Angor stable : prévention", "multi", 5,
    "Angor stable : traitements de prévention des événements ?",
    ["Aspirine faible dose", "Statine", "Contrôle des facteurs de risque"],
    ["Athérome", "Pronostic"],
    "Long cours",
    "Au long cours : antiangineux (bêtabloquant ou inhibiteur calcique en 1re intention, dérivés nitrés à la demande) et prévention des événements : aspirine faible dose, statine, IEC selon le terrain, contrôle des facteurs de risque, réadaptation.",
    ESC, saisie=multiple("+Aspirine faible dose", "+Statine", "+Contrôle des facteurs de risque", "Anticoagulant oral au long cours", "Dérivé nitré à libération prolongée")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("sca-g-ttt1", "339-11", "seuils", "SCA ST+ : délai", "single", 6,
    "SCA ST+ : délai maximal entre diagnostic et passage du guide pour préférer l’angioplastie ?",
    ["120 minutes"],
    ["Reperfusion", "Fibrinolyse"],
    "Stratégie",
    "SCA ST+ < 12 h : angioplastie primaire si délai diagnostic-passage du guide ≤ 120 min, sinon fibrinolyse dans les 10 min puis coronarographie ; double antiagrégation 12 mois, anticoagulant à la phase aiguë, oxygène seulement si SpO2 < 90 %.",
    ESC, saisie=unique("+120 minutes", "30 minutes", "240 minutes", "60 minutes")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("sca-e-type1", "339-01", "maladies", "Infarctus de type 1", "single", 4,
    "Infarctus par rupture ou érosion de plaque avec thrombose : type ?",
    ["Type 1"],
    ["Athérome", "Définition universelle", "Coronaire"],
    "Type",
    "4e définition universelle : infarctus = élévation et/ou baisse de la troponine avec au moins une valeur > 99e percentile + signe d’ischémie ; type 1 : rupture ou érosion de plaque avec thrombose ; type 2 : déséquilibre apport-besoin.",
    UDMI, saisie=unique("+Type 1", "Type 2", "Type 3", "Type 4a")))
C(Carte("sca-e-p99", "339-01", "seuils", "Troponine : seuil", "single", 4,
    "Infarctus : seuil de troponine d’au moins une valeur ?",
    ["> 99e percentile"],
    ["Cinétique", "Limite supérieure", "Population"],
    "Seuil",
    "L’infarctus associe une élévation et/ou une baisse de la troponine avec au moins une valeur > 99e percentile de la limite supérieure de référence, et des signes d’ischémie.",
    UDMI, saisie=unique("+> 99e percentile", "> 50e percentile", "> 10 fois la normale", "> 1 µg/L")))
C(Carte("sca2-e-icp1", "339-08", "seuils", "STEMI : délai d’angioplastie", "single", 4,
    "STEMI : délai maximal entre diagnostic et angioplastie primaire ?",
    ["120 minutes"],
    ["Fibrinolyse", "Reperfusion", "Transfert"],
    "Délai",
    "STEMI : angioplastie primaire si réalisable moins de 120 min après le diagnostic, sinon fibrinolyse ; le coroscanner a une excellente valeur prédictive négative en cas de douleur thoracique avec troponine non contributive.",
    ESC, saisie=unique("+120 minutes", "12 heures", "15 minutes", "48 heures")))
C(Carte("sca2-e-vpn1", "339-08", "imagerie", "Coroscanner : force", "single", 4,
    "Coroscanner : qualité diagnostique principale ?",
    ["Excellente valeur prédictive négative"],
    ["Exclusion", "Probabilité faible", "Sténose"],
    "Qualité",
    "Le coroscanner a une excellente valeur prédictive négative : il exclut une coronaropathie chez les patients à probabilité faible à intermédiaire.",
    ESC, saisie=unique("+Excellente valeur prédictive négative", "Geste thérapeutique possible", "Absence d’irradiation", "Mesure de la FFR")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("sca-d-urg1", "339-09", "prises-en-charge", "Appeler le 15", "single", 4,
    "Douleur thoracique de plus de 20 min, résistante à la trinitrine : premier geste ?",
    ["Appeler le SAMU-Centre 15"],
    ["Régulation", "Reperfusion"],
    "Alerte",
    "Douleur thoracique évocatrice (notamment de plus de 20 minutes, résistante à la trinitrine) : appeler le SAMU-Centre 15, ne pas se rendre seul aux urgences ; le SMUR fait l’ECG, oriente directement en salle de cathétérisme en évitant le passage par les urgences : gain de temps sur la reperfusion. Prendre de l’aspirine sur conseil du régulateur. Le risque de mort subite par trouble du rythme est maximal dans la première heure.",
    ESC, saisie=unique("+Appeler le SAMU-Centre 15", "Prendre rendez-vous chez le cardiologue", "Se rendre aux urgences en voiture", "Attendre l’effet d’une seconde trinitrine")))
C(Carte("sca-d-urg2", "339-09", "maladies", "Mort subite", "single", 5,
    "Infarctus : période de risque maximal de mort subite ?",
    ["Première heure"],
    ["Fibrillation ventriculaire", "Rythme"],
    "Moment",
    "Le risque de mort subite par fibrillation ventriculaire est maximal dans la première heure : d’où l’appel immédiat du 15.",
    ESC, saisie=unique("+Première heure", "Troisième jour d’hospitalisation", "Deuxième semaine après l’infarctus", "Premier mois de rééducation")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("sca-b-ang1", "339-05", "signes", "Angor stable", "single", 4,
    "Angor d’effort stable : durée de la douleur au repos ?",
    ["Quelques minutes"],
    ["Trinitrine", "Effort"],
    "Durée",
    "L’angor d’effort stable survient à l’effort et cède en quelques minutes au repos et à la trinitrine en quelques minutes. Une douleur prolongée au repos évoque un SCA. Présentations atypiques (sujet âgé, diabétique, femme) : dyspnée, épigastralgie, malaise, symptôme évocateur sur ces terrains. L’ECG s’impose devant toute douleur thoracique.",
    ESC, saisie=unique("+Quelques minutes", "Plus de 30 minutes", "Plusieurs heures", "Une nuit entière")))
C(Carte("sca-b-ang2", "339-05", "signes", "Présentation atypique", "single", 4,
    "Diabétique âgé avec épigastralgie isolée : examen immédiat ?",
    ["ECG"],
    ["Atypique", "Ischémie"],
    "Examen",
    "Chez le sujet âgé, diabétique ou la femme, une épigastralgie, une dyspnée ou un malaise peuvent révéler un SCA : ECG systématique.",
    ESC, saisie=unique("+ECG", "Lipase", "Échographie abdominale", "Fibroscopie")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("sca-n-tro1", "339-07", "biologie", "Algorithme de troponine", "single", 5,
    "Troponine ultrasensible : algorithme ESC privilégié ?",
    ["0 h/1 h"],
    ["Cinétique", "Exclusion"],
    "Algorithme",
    "ECG interprété dans les 10 minutes suivant le premier contact médical ; troponine ultrasensible selon l’algorithme 0 h/1 h (ou 0 h/2 h) de l’ESC. Élévation hors SCA : insuffisance rénale, myocardite, embolie pulmonaire, sepsis, tachycardie.",
    ESC, saisie=unique("+0 h/1 h", "0 h/12 h", "0 h/24 h", "0 h/48 h")))
C(Carte("sca-n-tro2", "339-07", "biologie", "Troponine élevée hors SCA", "multiple", 5,
    "Troponine élevée : causes non coronariennes ?",
    ["Insuffisance rénale", "Myocardite", "Embolie pulmonaire", "Tachycardie"],
    ["Cinétique", "Non ischémique"],
    "Causes",
    "Élévation de troponine sans SCA : insuffisance rénale, myocardite, embolie pulmonaire, sepsis, tachyarythmie, insuffisance cardiaque, AVC ; la cinétique aide.",
    UDMI, saisie=multiple("+Insuffisance rénale", "+Myocardite", "+Embolie pulmonaire", "+Tachycardie", "Hypothyroïdie fruste", "Anémie ferriprive légère")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("sca-r-phy1", "339-04", "mecanismes", "Physiopathologie de l’ischémie coronaire", "match", 5,
    "Associer syndrome coronarien et mécanisme",
    ["Associer"],
    ["Coronaire", "Ischémie"],
    "Physiopathologie",
    "Angor stable : sténose fixe responsable d’un déséquilibre entre apports et besoins en oxygène à l’effort (tachycardie) ; SCA : rupture ou érosion d’une plaque d’athérome avec activation plaquettaire et thrombose ; ST+ : occlusion complète, ischémie transmurale ; ST- : thrombus non occlusif, embolies distales.",
    ESC, saisie=appariement(("Angor stable", "Sténose fixe"), ("SCA ST+", "Occlusion complète"), ("SCA non ST", "Thrombus non occlusif"), ("Rupture de plaque", "Activation plaquettaire"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("sca-o-epi1", "339-03", "sante-publique", "Épidémiologie du SCA", "truefalse", 3,
    "Syndrome coronarien aigu : vrai ou faux ?",
    ["Évaluer"],
    ["Mortalité", "Préhospitalier"],
    "Épidémiologie",
    "La maladie coronarienne est une cause majeure de décès, avec de nombreux décès préhospitaliers (mort subite) ; la mortalité hospitalière a fortement baissé grâce à la reperfusion et aux traitements ; elle reste plus élevée chez la femme âgée (présentations atypiques, retard).",
    ESC, saisie=vrai_faux("V Nombreux décès préhospitaliers | Décès surtout après la sortie", "V Mortalité hospitalière en baisse | Mortalité hospitalière en hausse", "V Pronostic moins bon chez la femme âgée | Pronostic meilleur chez la femme âgée")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("sca-c-pec1", "339-11", "prises-en-charge", "SCA ST+ : oxygène", "truefalse", 3,
    "SCA ST+ en préhospitalier : vrai ou faux ?",
    ["Vrai/Faux"],
    ["SAMU", "Infarctus"],
    "Traitement",
    "Le schéma « MONA » systématique est abandonné : l’oxygène n’est indiqué qu’en cas d’hypoxémie (SpO2 < 90 %) ; reperfusion par angioplastie primaire, sinon fibrinolyse dans les 10 min ; double antiagrégation 12 mois, ticagrélor ou prasugrel de préférence.",
    ESC, saisie=vrai_faux("V Oxygène si hypoxémie | Oxygène dès l’arrivée du SMUR", "V Fibrinolyse dans les 10 min si choisie | Fibrinolyse dans les 2 h si choisie", "V Double antiagrégation 12 mois | Double antiagrégation 3 mois")))
C(Carte("sca-c-rev1", "339-10", "prises-en-charge", "Délais de coronarographie du SCA sans ST", "match", 4,
    "SCA sans sus-ST : niveau de risque et délai de coronarographie.",
    ["Appariement"],
    ["Coronaires", "Risque"],
    "Délai",
    "SCA sans sus-ST : très haut risque (choc, instabilité) < 2 h ; haut risque (troponine, modifications de ST) < 24 h ; sinon stratégie sélective guidée par l’ischémie.",
    ESC, saisie=appariement(("Très haut risque", "Moins de 2 h"), ("Haut risque", "Moins de 24 h"), ("Risque faible", "Stratégie sélective"))))
C(Carte("sca-c-rev2", "339-10", "prises-en-charge", "Pontage aortocoronarien", "unique", 4,
    "Lésions pluritronculaires complexes : revascularisation discutée ?",
    ["Pontage en Heart Team"],
    ["Coronaires", "Chirurgie"],
    "Stratégie",
    "Le pontage aortocoronarien est discuté en Heart Team pour les lésions pluritronculaires complexes ou une atteinte complexe du tronc commun ; l’angioplastie primaire reste la reperfusion de référence du ST+ si faite dans les 120 min.",
    ESC, saisie=unique("+Pontage en Heart Team", "Fibrinolyse isolée", "Traitement médical d’emblée", "Angioplastie du tronc distal")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("sca-p-ang1", "339-12", "seuils", "Cible de LDL du coronarien", "unique", 4,
    "Coronarien à très haut risque : cible de LDL-cholestérol (ESC) ?",
    ["Moins de 0,55 g/L"],
    ["Lipides", "Coronaires"],
    "Cible",
    "L’ESC fixe au très haut risque un LDL < 0,55 g/L (1,4 mmol/L) avec baisse ≥ 50 % ; certains référentiels français retiennent < 0,70 g/L : les annales mélangent les deux, lire la source citée dans l’énoncé.",
    ESC, saisie=unique("+Moins de 0,55 g/L", "Moins de 1,30 g/L", "Moins de 1,90 g/L", "Moins de 1,60 g/L")))
C(Carte("sca-p-ang2", "339-12", "medicaments", "Angor stable : traitement au long cours", "multiple", 3,
    "Angor stable : traitement de fond ?",
    ["Aspirine à faible dose", "Statine à forte dose", "Bêtabloquant antiangineux"],
    ["Coronaires", "Prévention"],
    "Traitement",
    "Aspirine à faible dose au long cours (± inhibiteur de P2Y12 selon le contexte après stent), statine à forte dose (LDL < 0,55 g/L), bêtabloquant ou inhibiteur calcique antiangineux, trinitrine en cas de crise, contrôle des facteurs de risque, réadaptation.",
    ESC, saisie=multiple("+Aspirine à faible dose", "+Statine à forte dose", "+Bêtabloquant antiangineux", "Anticoagulant curatif au long cours", "AINS en continu")))

# --- couverture 2026-12 (vague 28) ---

# --- couverture 2026-12 (vague 34) ---
C(Carte("sca-b3-cor1", "339-08", "imagerie", "Coronarographie : indications", "multiple", 2,
    "Coronarographie : indications ?",
    ["STEMI dans les délais", "ST- à très haut risque", "Angor stable avec ischémie étendue"],
    ["Coronaire", "Angioplastie"],
    "Indications",
    "Coronarographie : diagnostique et thérapeutique (angioplastie) : STEMI (angioplastie primaire si délai < 120 min, sinon fibrinolyse), dans le ST- à très haut risque (immédiate) ou haut risque (< 24 h), angor stable avec ischémie ; coroscanner : excellente valeur prédictive négative, probabilité faible à intermédiaire, douleur thoracique avec troponine non contributive.",
    ESC, saisie=multiple("+STEMI dans les délais", "+ST- à très haut risque", "+Angor stable avec ischémie étendue", "Probabilité faible de coronaropathie", "Douleur pariétale reproductible")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("sca-f3-lt1", "339-12", "medicaments", "Post-SCA : traitement au long cours", "multiple", 2,
    "Après syndrome coronarien aigu : traitements au long cours ?",
    ["Aspirine à vie", "Statine forte dose", "Réadaptation cardiaque"],
    ["Coronaire", "Prévention"],
    "Traitement",
    "Après SCA : double antiagrégation plaquettaire 12 mois (aspirine + ticagrélor ou prasugrel), statine forte dose (LDL < 0,55 g/L et baisse ≥ 50 %), bêtabloquant si FEVG altérée, IEC, réadaptation cardiaque, arrêt du tabac ; aspirine à vie.",
    ESC, saisie=multiple("+Aspirine à vie", "+Statine forte dose", "+Réadaptation cardiaque", "Anticoagulant oral au long cours", "AINS au long cours")))
C(Carte("sca-f3-rev1", "339-10", "prises-en-charge", "SCA ST+ : délai d’angioplastie", "unique", 3,
    "SCA ST+ : délai maximal diagnostic-ponction pour préférer l’angioplastie ?",
    ["120 minutes"],
    ["Coronaire", "Reperfusion"],
    "Délai",
    "SCA avec sus-décalage du ST < 12 h : angioplastie primaire si délai diagnostic-passage du guide ≤ 120 min ; sinon fibrinolyse dans les 10 min suivant le diagnostic puis coronarographie dans les 2-24 h (immédiate si échec) ; au-delà de 12 h : angioplastie si symptômes persistants ou instabilité.",
    ESC, saisie=unique("+120 minutes", "30 minutes", "6 heures", "24 heures après le début")))
C(Carte("sca-f3-ecg1", "339-06", "signes", "SCA ST+ : territoire inférieur", "unique", 2,
    "Sus-décalage du ST en D2, D3, aVF : territoire ?",
    ["Inférieur"],
    ["ECG", "Territoire"],
    "Territoire",
    "Topographie ECG de l’infarctus : antérieur (V1-V4), latéral haut (D1, aVL), latéral bas (V5-V6), inférieur (D2, D3, aVF, souvent coronaire droite), postérieur (miroir V1-V3, sus-décalage V7-V9), ventricule droit (V3R, V4R) ; miroir en D1-aVL pour l’inférieur.",
    ESC, saisie=unique("+Inférieur", "Antéro-septal", "Latéral haut", "Postérieur strict")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("sca-g3-typ1", "339-01", "maladies", "Infarctus de type 2", "multiple", 3,
    "Infarctus de type 2 : situations favorisantes ?",
    ["Anémie sévère", "Tachyarythmie rapide", "Hypoxémie"],
    ["Cœur", "Ischémie"],
    "Type 2",
    "Infarctus du myocarde : élévation et/ou baisse de troponine (> 99e percentile) avec ischémie ; type 1 : rupture ou érosion de plaque avec thrombose ; type 2 : déséquilibre entre apports et besoins en oxygène (anémie, tachyarythmie, hypotension, hypoxémie, spasme, sepsis) ; lésion myocardique non ischémique : myocardite, insuffisance rénale.",
    ESC, saisie=multiple("+Anémie sévère", "+Tachyarythmie rapide", "+Hypoxémie", "Rupture de plaque coronaire", "Thrombose sur plaque")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("sca-h3-coro1", "339-08", "imagerie", "Coronarographie et coroscanner", "truefalse", 2,
    "Coronarographie et coroscanner : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cœur", "Artères"],
    "Imagerie",
    "Coronarographie : diagnostique et thérapeutique ; ST+ : angioplastie primaire si réalisable moins de 120 min après le diagnostic, sinon fibrinolyse ; NSTEMI : < 2 h si très haut risque, < 24 h si haut risque ; le coroscanner a une excellente valeur prédictive négative en cas de douleur thoracique avec troponine non contributive.",
    ESC, saisie=vrai_faux("V Coroscanner : excellente valeur prédictive négative | Coroscanner : excellente valeur prédictive positive", "V Angioplastie primaire si délai < 120 min | Angioplastie primaire si délai < 12 h après le diagnostic", "F Coronarographie purement diagnostique | Coronarographie aussi thérapeutique")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("sca-l3-rev1", "339-10", "prises-en-charge", "SCA : revascularisation", "truefalse", 2,
    "Revascularisation coronaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Coronaire", "Stent"],
    "Revascularisation",
    "SCA ST+ : angioplastie primaire si délai diagnostic-passage du guide ≤ 120 min ; sinon fibrinolyse dans les 10 min suivant le diagnostic puis coronarographie (de sauvetage si échec, systématique dans les 2-24 h si succès) ; SCA sans ST+ : stratégie invasive immédiate, précoce (< 24 h) selon le risque, sinon sélective guidée par l’ischémie ; pontage aortocoronarien discuté en Heart Team pour les lésions pluritronculaires complexes ou atteinte complexe du tronc commun.",
    ESC, saisie=vrai_faux("V Angioplastie primaire si ≤ 120 min | Angioplastie primaire si ≤ 6 h", "V Fibrinolyse dans les 10 min suivant le diagnostic | Fibrinolyse dans les 2 h suivant le diagnostic", "F Pontage discuté pour les lésions monotronculaires simples | Pontage discuté pour les lésions pluritronculaires complexes")))
C(Carte("sca-l3-ang1", "339-12", "medicaments", "Angor stable : long cours", "multiple", 2,
    "Angor stable : traitement au long cours ?",
    ["Aspirine à faible dose", "Statine de forte intensité", "Trinitrine sublinguale en cas de crise"],
    ["Coronaire", "Chronique"],
    "Long cours",
    "Coronaropathie chronique : contrôle des facteurs de risque (arrêt du tabac, activité physique), aspirine à faible dose (± inhibiteur de P2Y12 selon le contexte après stent, double antiagrégation plaquettaire 6 à 12 mois), statine avec objectif LDL < 0,55 g/L (1,4 mmol/L) au très haut risque selon l’ESC (certains référentiels français retiennent < 0,70 g/L), bêtabloquant ou inhibiteur calcique antiangineux, trinitrine sublinguale en cas de crise.",
    ESC, saisie=multiple("+Aspirine à faible dose", "+Statine de forte intensité", "+Trinitrine sublinguale en cas de crise", "Anticoagulant oral au long cours", "AINS au long cours")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("sca-m3-ecg1", "339-06", "signes", "SCA ST+ : ECG", "truefalse", 2,
    "Topographie et pièges ECG de l’infarctus : vrai ou faux ?",
    ["Vrai/Faux"],
    ["ECG", "Infarctus"],
    "Topographie",
    "Topographie ECG : antérieur V1-V4 (IVA), latéral DI-aVL-V5-V6 (circonflexe), inférieur DII-DIII-aVF (coronaire droite le plus souvent) ; un infarctus inférieur impose de chercher une extension au ventricule droit (V3R, V4R) : éviter les dérivés nitrés, remplissage ; un sous-décalage de V1 à V3 peut être le miroir d’un infarctus postérieur (V7-V9) ; un bloc de branche gauche présumé nouveau avec douleur évocatrice est traité comme un ST+ ; BBG ancien, hypertrophie ventriculaire gauche compliquent la lecture du segment ST.",
    ESC, saisie=vrai_faux("V Inférieur : chercher l’extension au VD | Inférieur : chercher l’extension au septum", "V Sous-décalage V1-V3 : miroir postérieur | Sous-décalage V1-V3 : péricardite", "F Extension VD : dérivés nitrés recommandés | Extension VD : dérivés nitrés évités")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("sca-o3-ang1", "339-12", "medicaments", "Angor stable : traitement au long cours", "truefalse", 2,
    "Coronaropathie stable : traitement au long cours, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Coronaire", "Prévention"],
    "Long cours",
    "Angor stable : aspirine au long cours (± inhibiteur de P2Y12 selon le contexte après stent : double antiagrégation 6 mois en général), statine avec objectif LDL < 0,55 g/L (ESC, très haut risque ; certains référentiels français retiennent < 0,70 g/L), IEC si HTA, diabète ou dysfonction VG, bêtabloquant ou inhibiteur calcique anti-angineux, trinitrine en cas de crise, réadaptation cardiaque, contrôle des facteurs de risque.",
    ESC, saisie=vrai_faux("V Aspirine au long cours | Aspirine 1 an seulement", "V LDL < 0,55 g/L selon l’ESC | LDL < 1,6 g/L suffisant", "F Trinitrine contre-indiquée en crise | Trinitrine utile en crise")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("sca-q3-fon1", "339-12", "medicaments", "Angor stable : traitement de fond", "match", 2,
    "Angor stable : relier chaque objectif au traitement de fond",
    ["Appariement"],
    ["Coronaires", "Long cours"],
    "Traitement",
    "Angor stable : traitement anti-angineux (bêtabloquant ou inhibiteur calcique anti-angineux en première intention, dérivés nitrés à la demande) ; prévention des événements : aspirine faible dose à vie, statine (LDL-cholestérol < 0,55 g/L selon l’ESC, certains référentiels français retiennent < 0,70 g/L), contrôle des facteurs de risque ; après stent : double antiagrégation plaquettaire environ 6 mois.",
    ESC, saisie=appariement(("Soulager l’angor", "Bêtabloquant ou inhibiteur calcique"), ("Prévenir la thrombose", "Aspirine faible dose"), ("Abaisser le LDL-cholestérol", "Statine"), ("Après pose d’un stent", "Double antiagrégation transitoire"))))

# --- couverture 2026-12 (vague 50) ---
C(Carte("sca-r3-del1", "339-10", "seuils", "SCA ST+ : fenêtre de revascularisation", "unique", 2,
    "SCA ST+ : délai depuis le début des symptômes pour une reperfusion d’urgence ?",
    ["12 heures"],
    ["Coronaire", "Reperfusion"],
    "Délai",
    "SCA avec sus-décalage du ST : reperfusion en urgence si symptômes depuis moins de 12 heures ; angioplastie primaire si elle peut être faite en moins de 120 minutes du diagnostic, sinon fibrinolyse ; SCA sans sus-ST : stratégie invasive immédiate, précoce ou sélective guidée par l’ischémie selon le risque ; pontage en cas de pluritronculaire ou d’atteinte complexe du tronc commun.",
    ESC, saisie=unique("+12 heures", "48 heures", "6 heures", "72 heures")))
C(Carte("sca-r3-dapt1", "339-12", "medicaments", "Après SCA : durée de la bithérapie", "unique", 2,
    "Après un SCA : durée habituelle de la double antiagrégation plaquettaire ?",
    ["12 mois"],
    ["Coronaire", "Antiagrégants"],
    "Durée",
    "Stratégie au long cours après un SCA : aspirine à vie ± P2Y12 12 mois (double antiagrégation), bêtabloquant, IEC, statine forte dose (LDL < 0,55 g/L selon l’ESC ; certains référentiels français retiennent < 0,70 g/L), réadaptation cardiaque, arrêt du tabac ; angor stable : bêtabloquant ou inhibiteur calcique anti-angineux en première intention.",
    ESC, saisie=unique("+12 mois", "1 mois seulement", "5 ans", "À vie")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("sca-s3-def1", "339-01", "signes", "Infarctus : critères associés", "multiple", 2,
    "Infarctus du myocarde : critères associés à l’élévation de troponine ?",
    ["Symptômes ischémiques", "Modifications ECG ischémiques", "Nouvelle onde Q", "Nouvelle anomalie de contraction"],
    ["Troponine", "Ischémie"],
    "Définition",
    "4e définition universelle : l’infarctus associe une élévation et/ou une baisse de la troponine avec au moins une valeur au-dessus du 99e percentile et au moins un critère d’ischémie : symptômes, modifications ECG ischémiques, nouvelle onde Q, anomalie de contraction segmentaire nouvelle à l’imagerie, thrombus coronaire ; type 1 : rupture ou érosion de plaque avec thrombose.",
    ESC, saisie=multiple("+Symptômes ischémiques", "+Modifications ECG ischémiques", "+Nouvelle onde Q", "+Nouvelle anomalie de contraction", "CRP élevée", "Hyperleucocytose isolée")))
C(Carte("sca-s3-thr1", "339-11", "seuils", "SCA ST− très haut risque : délai", "unique", 2,
    "SCA sans sus-décalage à très haut risque : délai de la coronarographie ?",
    ["Moins de 2 heures"],
    ["Coronaire", "Délai"],
    "Délai",
    "Stratégie du SCA : le schéma « MONA » systématique est abandonné (oxygène sans bénéfice chez le patient normoxique) ; aspirine et inhibiteur de P2Y12 (ticagrélor de préférence ou prasugrel) ; SCA sans sus-décalage : très haut risque (choc, instabilité, douleur réfractaire) : coronarographie en moins de 2 heures, haut risque : en moins de 24 heures.",
    ESC, saisie=unique("+Moins de 2 heures", "Moins de 24 heures", "Moins de 72 heures", "Dans le mois")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("sca-t3-cat1", "339-09", "prises-en-charge", "SCA ST+ : orientation SAMU", "unique", 2,
    "SCA avec sus-décalage pris en charge par le SAMU : orientation ?",
    ["Salle de cathétérisme directement"],
    ["Coronaire", "SAMU"],
    "Orientation",
    "Douleur thoracique évocatrice d’un SCA, notamment de plus de 20 minutes : appeler le SAMU-Centre 15, prendre de l’aspirine sur conseil du régulateur ; ECG au domicile ; transport médicalisé directement en salle de cathétérisme en évitant le passage par les urgences : gain de temps sur la reperfusion.",
    ESC, saisie=unique("+Salle de cathétérisme directement", "Urgences de l’hôpital le plus proche", "Cabinet du médecin traitant", "Consultation de cardiologie de ville")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("sca-ov1-coro", "339-10", "prises-en-charge", "SCA non ST+ instable : examen en urgence", "unique", 3,
    "SCA sans sus-décalage avec choc cardiogénique : examen invasif dans les 2 heures ?",
    ["Coronarographie"],
    ["Très haut risque", "Stratégie invasive"],
    "Délai",
    "SCA sans sus-décalage persistant du ST : stratégie invasive immédiate (moins de 2 heures) si très haut risque (instabilité hémodynamique ou choc, douleur réfractaire, arythmie grave, complication mécanique, insuffisance cardiaque aiguë, sus-décalage intermittent), précoce (moins de 24 heures) si haut risque (troponine positive, modifications dynamiques du ST, GRACE > 140) ; les tests d’ischémie non invasifs n’ont pas leur place en phase instable.",
    ESC, saisie=unique("+Coronarographie", "Scintigraphie myocardique", "Échocardiographie d’effort", "Coroscanner")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("sca-ov4-ant1", "339-06", "signes", "Sus-décalage de V1 à V6 et latéral haut : antérieur étendu", "unique", 7,
    "Sus-décalage ST de V1 à V6, en D1 et aVL : territoire ?",
    ["Antérieur étendu"],
    ["Occlusion proximale de l’IVA", "Précordiales et latéral haut"],
    "Toutes les précordiales",
    "Topographie du sus-décalage de ST : antéroseptal V1-V3, apical V4, latéral bas V5-V6, latéral haut D1-aVL, antérieur étendu de V1 à V6 avec D1 et aVL (occlusion proximale de l’interventriculaire antérieure), inférieur D2-D3-aVF, postérieur V7-V9 (miroir en V1-V3), ventricule droit V3R-V4R. Un sous-décalage en miroir conforte le diagnostic.",
    ESC, saisie=unique("+Antérieur étendu", "Inférieur", "Ventricule droit", "Postérieur")))
C(Carte("sca-ov4-vd1", "339-11", "medicaments", "Infarctus du ventricule droit : pas de dérivés nitrés", "unique", 6,
    "SCA ST+ inférieur, PAS à {80-90} mmHg, poumons clairs : à éviter ?",
    ["Dérivés nitrés"],
    ["Extension au ventricule droit", "Précharge-dépendance"],
    "Hypotension sans œdème pulmonaire",
    "Infarctus inférieur avec hypotension, poumons clairs et turgescence jugulaire : extension au ventricule droit (sus-décalage en V3R-V4R). Le ventricule droit dépend de la précharge : éviter les dérivés nitrés et les diurétiques, qui peuvent effondrer la pression ; remplissage prudent et reperfusion en urgence par angioplastie primaire.",
    ESC, saisie=unique("+Dérivés nitrés", "Remplissage vasculaire", "Aspirine", "Angioplastie primaire")))
C(Carte("sca-ov4-sauv1", "339-10", "prises-en-charge", "Échec de fibrinolyse : angioplastie de sauvetage", "unique", 6,
    "Fibrinolyse il y a {60-90} min, douleur persistante, ST inchangé : conduite ?",
    ["Angioplastie de sauvetage"],
    ["Échec de la fibrinolyse", "Régression de ST < 50 %"],
    "Douleur et sus-décalage persistants",
    "Après fibrinolyse, l’efficacité s’évalue à 60-90 minutes : la persistance de la douleur et une régression du sus-décalage de ST inférieure à 50 % signent l’échec et imposent une angioplastie de sauvetage immédiate. En cas de succès, coronarographie dans les 2 à 24 heures. Une seconde fibrinolyse n’est pas recommandée.",
    ESC, saisie=unique("+Angioplastie de sauvetage", "Nouvelle fibrinolyse", "Coronarographie sous 24 h", "Surveillance et réévaluation")))
C(Carte("sca-ov4-nst1", "339-11", "prises-en-charge", "Infarctus sans sus-décalage stable : coronarographie dans les 24 h", "unique", 6,
    "Infarctus sans sus-décalage, hémodynamique stable, sans douleur : coronarographie ?",
    ["Moins de 24 heures"],
    ["Haut risque", "Cinétique de troponine"],
    "Infarctus confirmé, patient stable",
    "SCA sans sus-décalage de ST : stratégie invasive selon le risque (ESC 2023). Très haut risque (choc, douleur réfractaire, arythmie grave, insuffisance cardiaque aiguë, complication mécanique) : coronarographie immédiate, en moins de 2 heures. Haut risque (infarctus confirmé par la cinétique de troponine, modifications dynamiques de ST, score GRACE > 140) : coronarographie précoce dans les 24 heures. Faible risque : stratégie sélective guidée par la recherche d’ischémie.",
    ESC, saisie=unique("+Moins de 24 heures", "Moins de 2 heures", "Dans les 72 heures", "Après un test d’ischémie")))
C(Carte("sca-ov4-ang1", "339-05", "maladies", "Angor d’effort stable", "unique", 7,
    "Douleur thoracique d’effort depuis {3-6} mois, cédant au repos : diagnostic ?",
    ["Angor stable"],
    ["Douleur constrictive", "Quelques minutes"],
    "Cède au repos ou à la trinitrine",
    "Angor stable : douleur rétrosternale constrictive déclenchée par l’effort (marche rapide, montée, froid, repas), cédant en quelques minutes au repos ou à la trinitrine, de profil inchangé depuis des semaines ou des mois. Un angor récent, qui s’aggrave (crescendo) ou survient au repos est instable : c’est un SCA. L’angor de Prinzmetal (spasme) survient au repos, souvent en fin de nuit.",
    ESC, saisie=unique("+Angor stable", "Angor instable", "Angor de Prinzmetal", "Péricardite aiguë")))
C(Carte("sca-ov4-crsc1", "339-02", "maladies", "Angor crescendo : angor instable", "unique", 7,
    "Douleurs d’effort en crescendo depuis {5-15} jours, troponine normale : diagnostic ?",
    ["Angor instable"],
    ["Aggravation récente", "Sans nécrose"],
    "Crescendo, troponine normale",
    "Angor instable : SCA sans sus-décalage de ST et sans élévation de la troponine. Formes : angor de repos prolongé, angor de novo récent, angor crescendo (aggravation d’un angor stable : crises plus fréquentes, plus longues ou pour des efforts moindres). Une troponine ultrasensible normale le distingue de l’infarctus sans sus-décalage ; hospitalisation en cardiologie.",
    ESC, saisie=unique("+Angor instable", "Angor stable", "Infarctus non ST+", "Angor de Prinzmetal")))
C(Carte("sca-ov4-type2", "339-01", "maladies", "Infarctus de type 2 sur anémie", "unique", 6,
    "Anémie à {5,5-7,0} g/dL, angor, troponine en hausse : diagnostic ?",
    ["Infarctus de type 2"],
    ["Déséquilibre apport-besoin", "Sans rupture de plaque"],
    "Anémie sévère",
    "Infarctus de type 2 : nécrose myocardique par déséquilibre entre apports et besoins en oxygène, sans rupture de plaque (anémie sévère, tachyarythmie, hypoxémie, hypotension, spasme). Diagnostic : élévation de la troponine avec cinétique et signes d’ischémie. Traitement : celui de la cause (ici transfusion) ; le traitement antithrombotique du type 1 n’est pas systématique. Une troponine élevée et stable sans ischémie définit une lésion myocardique chronique.",
    UDMI, saisie=unique("+Infarctus de type 2", "Infarctus de type 1", "Lésion myocardique chronique", "Myocardite aiguë")))
C(Carte("sca-ov4-tro1", "339-07", "biologie", "Troponine ultrasensible normale précoce : redoser", "unique", 8,
    "Douleur thoracique depuis {1-2} h, troponine ultrasensible normale, ECG normal : conduite ?",
    ["Nouveau dosage à 1 h"],
    ["Algorithme 0 h/1 h", "Douleur récente"],
    "Début il y a moins de 3 h",
    "Troponine ultrasensible : algorithme 0 h/1 h (ou 0 h/2 h) de l’ESC. Une valeur initiale normale ne suffit pas à exclure un infarctus quand la douleur a débuté moins de 3 heures avant : nouveau dosage à 1 heure (ou 2 heures) et interprétation de la variation, ECG répétés. L’exclusion sur un seul dosage n’est possible qu’avec une valeur très basse et une douleur de plus de 3 heures.",
    ESC, saisie=unique("+Nouveau dosage à 1 h", "Retour à domicile", "Coronarographie immédiate", "Épreuve d’effort immédiate")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-339-01", "339-02", "maladies", "Syndrome coronarien", "unique", 5,
    "Infarctus de type 2 : quel mécanisme ?",
    ["Déséquilibre apport-besoin"],
    ["Anémie, tachycardie, choc", "Sans thrombose"],
    "Diagnostic",
    "Type 1 : athérothrombose ; type 2 : déséquilibre entre apport et demande.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Déséquilibre apport-besoin", "Rupture de plaque", "Embolie septique", "Thrombose d’un stent ancien")))
C(Carte("v70-339-02", "339-02", "maladies", "Syndrome coronarien", "unique", 5,
    "Sus-décalage en dérivations précordiales : quel seuil en V2-V3 chez l’homme de plus de 40 ans ?",
    ["2 mm"],
    ["Deux dérivations contiguës", "1 mm ailleurs"],
    "Repère",
    "≥ 2 mm en V2-V3 (2,5 avant 40 ans, 1,5 chez la femme), 1 mm ailleurs.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+2 mm", "0,1 mm", "0,5 mm", "8 mm")))
C(Carte("v70-339-03", "339-03", "sante-publique", "Syndrome coronarien", "unique", 4,
    "Combien d’infarctus du myocarde par an en France ?",
    ["Environ 80 000"],
    ["Un par six minutes", "Hospitalisations"],
    "Nombre",
    "≈ 80 000 par an ; mortalité ≈ 10 % à un an.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Environ 80 000", "Environ 2 000", "Environ 10 000", "Environ 1 million")))
C(Carte("v70-339-04", "339-03", "sante-publique", "Syndrome coronarien", "unique", 5,
    "Infarctus chez la femme jeune : quel facteur de risque évitable domine ?",
    ["Tabac"],
    ["Contraception", "Avant 50 ans"],
    "Santé publique",
    "Tabac, surtout associé à une contraception œstroprogestative.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Tabac", "Sédentarité isolée", "Alcool", "Café")))
C(Carte("v70-339-05", "339-05", "signes", "Syndrome coronarien", "unique", 4,
    "Douleur coronaire : que fait la pression sur le thorax ?",
    ["Aucun changement"],
    ["Non reproductible", "Paroi indemne"],
    "Sémiologie",
    "Une douleur reproduite à la palpation évoque une cause pariétale.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Aucun changement", "Elle la supprime", "Elle la double", "Elle la déplace")))
C(Carte("v70-339-06", "339-05", "signes", "Syndrome coronarien", "unique", 4,
    "Angor : quelle réponse à la trinitrine sublinguale ?",
    ["Soulagement en moins de 3 minutes"],
    ["Test diagnostique", "PA surveillée"],
    "Sémiologie",
    "Trinitrosensibilité évocatrice mais non spécifique (spasme œsophagien).",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Soulagement en moins de 3 minutes", "Aucun effet avant une heure", "Aggravation dans les minutes qui suivent", "Amélioration après 30 minutes")))
C(Carte("v70-339-07", "339-05", "signes", "Syndrome coronarien", "unique", 5,
    "Infarctus inférieur : quels signes digestifs accompagnent la douleur ?",
    ["Nausées, vomissements"],
    ["Réflexe vagal", "Bradycardie"],
    "Sémiologie",
    "Épigastralgie, nausées, hoquet, bradycardie.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Nausées, vomissements", "Constipation, rectorragies", "Ictère, prurit", "Diarrhée, ténesme")))
C(Carte("v70-339-08", "339-05", "signes", "Syndrome coronarien", "unique", 5,
    "Infarctus inférieur : quelle atteinte cherche-t-on si hypotension et jugulaires turgescentes ?",
    ["Ventricule droit"],
    ["V3R-V4R", "Poumons clairs"],
    "Sémiologie",
    "Extension au ventricule droit : remplissage, pas de nitrés.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Ventricule droit", "Valve aortique", "Oreillette gauche", "Septum haut")))
C(Carte("v70-339-09", "339-07", "imagerie", "Syndrome coronarien", "unique", 4,
    "Sus-décalage de V1 à V4 : quelle artère est en cause ?",
    ["Interventriculaire antérieure"],
    ["Septum et apex", "Gros territoire"],
    "Anatomie",
    "IVA : V1-V4 ; circonflexe : latéral ; droite : inférieur.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Interventriculaire antérieure", "Coronaire droite", "Circonflexe", "Marginale")))
C(Carte("v70-339-10", "339-07", "imagerie", "Syndrome coronarien", "unique", 5,
    "Sous-décalage de V1 à V3 : quel infarctus rechercher ?",
    ["Postérieur"],
    ["Miroir", "V7 à V9"],
    "Imagerie",
    "Image en miroir : enregistrer V7, V8, V9.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Postérieur", "Auriculaire", "Latéral haut", "Du septum")))
C(Carte("v70-339-11", "339-07", "imagerie", "Syndrome coronarien", "unique", 5,
    "Douleur thoracique et ST+ : quel trouble de conduction récent vaut un ST+ ?",
    ["Bloc de branche gauche"],
    ["Symptômes ischémiques", "Critères de Sgarbossa"],
    "Imagerie",
    "Un BBG (ou BBD) avec clinique d’ischémie persistante impose la coronarographie immédiate.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Bloc de branche gauche", "Bloc sino-auriculaire", "Bloc incomplet droit ancien", "Hémibloc isolé")))
C(Carte("v70-339-12", "339-07", "imagerie", "Syndrome coronarien", "unique", 4,
    "Douleur thoracique aux urgences : délai maximal du premier ECG ?",
    ["10 minutes"],
    ["Premier contact médical", "Interprété aussitôt"],
    "Échéance",
    "ECG réalisé et lu dans les 10 minutes.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+10 minutes", "45 minutes", "3 heures", "6 heures")))
C(Carte("v70-339-13", "339-09", "prises-en-charge", "Syndrome coronarien", "unique", 4,
    "Douleur thoracique chez soi : pourquoi ne pas venir en voiture ?",
    ["Risque d’arrêt cardiaque en route"],
    ["Défibrillateur", "SMUR"],
    "Prise en charge",
    "Fibrillation ventriculaire possible à tout moment : SMUR avec défibrillateur.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Risque d’arrêt cardiaque en route", "Manque de places", "Aggravation de l’angoisse en voiture", "Attente plus courte")))
C(Carte("v70-339-14", "339-09", "prises-en-charge", "Syndrome coronarien", "unique", 4,
    "En attendant le SMUR : quel médicament donner au patient non allergique ?",
    ["Aspirine"],
    ["150 à 300 mg", "Sur avis du 15"],
    "Prise en charge",
    "Aspirine 150-300 mg à croquer, sur consigne du régulateur.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Aspirine", "Ibuprofène", "Morphine orale", "Bêtabloquant")))
C(Carte("v70-339-15", "339-09", "prises-en-charge", "Syndrome coronarien", "unique", 4,
    "Infarctus au cabinet : quel matériel approcher du patient ?",
    ["Défibrillateur"],
    ["Mort subite", "Scope"],
    "Prise en charge",
    "Première heure : risque maximal de FV.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Défibrillateur", "Débitmètre de pointe", "Dermatoscope", "Pèse-personne")))
C(Carte("v70-339-16", "339-09", "prises-en-charge", "Syndrome coronarien", "unique", 5,
    "Suspicion de SCA : quelle voie d’injection est proscrite ?",
    ["Intramusculaire"],
    ["Hématome", "CPK faussées"],
    "Prise en charge",
    "Hématome sous antithrombotique ou fibrinolyse.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Intramusculaire", "Sublinguale", "Intraveineuse", "Orale")))
C(Carte("v70-339-17", "339-09", "sante-publique", "Syndrome coronarien", "unique", 4,
    "Quel délai des patients retarde le plus la reperfusion ?",
    ["L’appel des secours"],
    ["Éducation", "Campagnes publiques"],
    "Santé publique",
    "Le délai entre la douleur et l’appel est le plus long : éduquer.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+L’appel des secours", "La lecture de l’ECG", "Le transport", "La pose du stent")))
C(Carte("v70-339-18", "339-09", "prises-en-charge", "Syndrome coronarien", "unique", 4,
    "Infarctus ST+ pris par le SMUR : par quel service ne pas passer ?",
    ["Les urgences"],
    ["Admission directe", "Gain de temps"],
    "Acteur",
    "Admission directe en salle de cathétérisme.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Les urgences", "La cardiologie", "La réanimation", "Le cathétérisme")))
C(Carte("v70-339-19", "339-11", "medicaments", "Syndrome coronarien", "unique", 4,
    "Angioplastie impossible avant 2 heures : quel traitement de reperfusion ?",
    ["Fibrinolyse"],
    ["Dans les 10 minutes", "Avant la 12e heure"],
    "Repère",
    "Ténectéplase dans les 10 minutes, puis transfert systématique.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Fibrinolyse", "Pontage programmé", "Bêtabloquant", "Nitrés IV")))
C(Carte("v70-339-20", "339-11", "medicaments", "Syndrome coronarien", "unique", 5,
    "Fibrinolyse d’un infarctus : comment juger l’échec ?",
    ["ST abaissé de moins de 50 %"],
    ["60 à 90 minutes", "Angioplastie de sauvetage"],
    "Cadre légal",
    "Régression du ST < 50 % à 60-90 min : angioplastie de sauvetage.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+ST abaissé de moins de 50 %", "Troponine encore positive", "Persistance d’une fatigue", "Apparition d’extrasystoles")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-339-21", "339-03", "sante-publique", "Infarctus", "unique", 5,
    "Douleur thoracique qui dure, à domicile : quel numéro composer ?",
    ["15"],
    ["SAMU", "Ne pas conduire soi-même"],
    "Seuil",
    "Médicalisation et ECG préhospitalier gagnent du temps sur la reperfusion.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+15", "18", "114", "116117")))
C(Carte("v70-339-22", "339-03", "sante-publique", "Infarctus", "unique", 5,
    "Infarctus : quel sexe est pris en charge plus tard ?",
    ["Femmes"],
    ["Signes atypiques", "Retard à l’appel"],
    "Santé publique",
    "Fatigue, dyspnée et nausées trompent patients et soignants.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Femmes", "Hommes jeunes", "Hommes diabétiques", "Sportifs réguliers")))
C(Carte("v70-339-23", "339-04", "mecanismes", "Angor", "unique", 6,
    "Angor de Prinzmetal : quel mécanisme ?",
    ["Spasme coronaire"],
    ["Fin de nuit", "Sus-décalage transitoire"],
    "Repère",
    "Traitement : inhibiteur calcique et nitrés ; éviter les bêtabloquants.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Spasme coronaire", "Plaque rompue", "Embolie", "Dissection")))
C(Carte("v70-339-24", "339-07", "imagerie", "Infarctus", "unique", 6,
    "Quelle anomalie ECG persiste après un infarctus transmural ?",
    ["Onde Q"],
    ["> 40 ms", "Nécrose"],
    "Imagerie",
    "Un ST encore élevé après 3 semaines évoque un anévrisme.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Onde Q", "Onde T ample", "Onde J", "PR court")))
C(Carte("v70-339-25", "339-10", "prises-en-charge", "Syndrome coronarien aigu", "unique", 5,
    "Coronarographie : quelle voie artérielle privilégier ?",
    ["Radiale"],
    ["Moins de saignements", "Lever précoce"],
    "Prise en charge",
    "Elle réduit hémorragies et mortalité par rapport à la voie fémorale.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Radiale", "Fémorale", "Humérale", "Carotide")))
C(Carte("v70-339-26", "339-11", "complications", "Infarctus", "unique", 7,
    "Souffle systolique nouveau et choc trois jours après un infarctus : quelle cause ?",
    ["Rupture septale ou de pilier"],
    ["Complication mécanique", "Échographie urgente"],
    "Complication",
    "Chirurgie en urgence ; la rupture de paroi libre donne une tamponnade.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Rupture septale ou de pilier", "Rétrécissement aortique", "Péricardite", "Embolie")))
C(Carte("v70-339-27", "339-11", "complications", "Infarctus", "unique", 6,
    "Fièvre et douleur pleurale trois semaines après un infarctus : quel syndrome ?",
    ["Dressler"],
    ["Péricardite tardive", "Auto-immune"],
    "Complication",
    "Traitement par aspirine et colchicine.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Dressler", "Boerhaave", "Goodpasture", "Barlow")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-339-28", "339-01", "mecanismes", "Infarctus du myocarde", "unique", 7,
    "Infarctus dans les 48 h suivant une angioplastie : quel type ?",
    ["Type 4"],
    ["Troponine > 5 fois le 99e percentile", "Signe ischémique associé"],
    "Mécanisme",
    "Le type 5 concerne la chirurgie de pontage.",
    ("Quatrième définition universelle de l’infarctus", "https://doi.org/10.1093/eurheartj/ehy462"), saisie=unique("+Type 4", "Type 1", "Type 2", "Type 3")))
C(Carte("v70-339-29", "339-01", "mecanismes", "Infarctus du myocarde", "unique", 7,
    "Mort subite avec signes ischémiques avant tout dosage : quel type ?",
    ["Type 3"],
    ["Pas de troponine", "Autopsie"],
    "Biologie",
    "Le diagnostic repose sur le contexte et l’ECG.",
    ("Quatrième définition universelle de l’infarctus", "https://doi.org/10.1093/eurheartj/ehy462"), saisie=unique("+Type 3", "Type 1", "Type 2", "Type 5")))
C(Carte("v70-339-30", "339-02", "maladies", "Syndromes coronariens", "unique", 7,
    "SCA avec coronaires normales et apex ballonisé : quel diagnostic ?",
    ["Takotsubo"],
    ["Émotion forte", "Femme ménopausée"],
    "Repère",
    "Récupération habituelle en quelques semaines.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Takotsubo", "Péricardite", "Dissection aortique", "Embolie")))
C(Carte("v70-339-31", "339-02", "signes", "Syndromes coronariens", "unique", 7,
    "Sus-décalage ST qui cède sous trinitrine, sans lésion : quel angor ?",
    ["Vasospastique"],
    ["Seconde moitié de nuit", "Tabac"],
    "Sémiologie",
    "Prinzmetal : inhibiteurs calciques, pas de bêtabloquant.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Vasospastique", "D’effort stable", "Syphilitique", "Microvasculaire")))
C(Carte("v70-339-32", "339-05", "signes", "Douleur angineuse", "unique", 7,
    "Douleur d’effort : quelle classe CCS si gêne aux gestes de la vie courante ?",
    ["Classe III"],
    ["Canadian Cardiovascular Society", "Un étage"],
    "Sémiologie",
    "La classe IV gêne au repos.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Classe III", "Classe IIa", "Classe II", "Classe IV")))
C(Carte("v70-339-33", "339-05", "signes", "Douleur angineuse", "unique", 6,
    "Dissection aortique : quelle irradiation la sépare de l’angor ?",
    ["Dorsale et migratrice"],
    ["Déchirement", "Asymétrie tensionnelle"],
    "Sémiologie",
    "L’antiagrégant serait alors dangereux.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Dorsale et migratrice", "Mâchoire", "Bras gauche", "Poignet")))
C(Carte("v70-339-34", "339-07", "imagerie", "ECG et douleur thoracique", "unique", 7,
    "Infarctus à la première heure : quel aspect prend l’onde T ?",
    ["Ample et pointue"],
    ["Avant l’onde de Pardee", "Territoire coronaire"],
    "Imagerie",
    "Elle ne dure que quelques minutes.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Ample et pointue", "Plate", "Négative et étroite", "Bifide")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-339-35", "339-05", "signes", "Angor", "unique", 7,
    "Angor : que fait habituellement la main du patient pour montrer sa douleur ?",
    ["Poing serré sur le sternum"],
    ["Signe de Levine", "Constriction diffuse"],
    "Sémiologie",
    "Une douleur au doigt évoque la paroi.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Poing serré sur le sternum", "Un doigt sur la côte", "Main sur la hanche", "Paume sur l’épigastre")))
C(Carte("v70-339-36", "339-06", "imagerie", "Infarctus", "unique", 7,
    "Infarctus : que signifie un sus-décalage de ST en aVR avec sous-décalage diffus ?",
    ["Tronc commun ou tritronculaire"],
    ["Au moins six dérivations", "Coronarographie urgente"],
    "Imagerie",
    "Équivalent de très haut risque.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Tronc commun ou tritronculaire", "Péricardite", "Hyperkaliémie", "Repolarisation précoce")))
C(Carte("v70-339-37", "339-07", "imagerie", "Douleur thoracique", "unique", 7,
    "ECG de douleur thoracique : quand le refaire si le premier est normal ?",
    ["Toutes les 15 à 30 minutes"],
    ["Première heure", "Ajouter V7-V9, V3R-V4R"],
    "Délai",
    "Comparer à un tracé ancien.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Toutes les 15 à 30 minutes", "Après 6 heures", "Après une semaine", "Après 12 heures")))
C(Carte("v70-339-38", "339-09", "sante-publique", "Infarctus", "unique", 7,
    "Douleur thoracique : quel numéro européen joint aussi les secours ?",
    ["112"],
    ["Gratuit partout en Europe", "Relie au 15 ou au 18"],
    "Seuil",
    "114 par SMS pour les sourds.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+112", "115", "119", "116 117")))
C(Carte("v70-339-39", "339-09", "prises-en-charge", "Infarctus", "unique", 7,
    "En attendant le SMUR pour une douleur coronaire : quelle position ?",
    ["Demi-assise au repos"],
    ["Ne pas marcher", "Vêtements desserrés"],
    "Geste",
    "Allongé si malaise.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Demi-assise au repos", "Debout", "À plat ventre", "Jambes très surélevées")))
C(Carte("v70-339-40", "339-10", "medicaments", "Infarctus", "unique", 7,
    "Angioplastie avec stent : que signifie « stent actif » ?",
    ["Libère un antiprolifératif"],
    ["Moins de resténose", "Évérolimus ou zotarolimus"],
    "Traitement",
    "Double antiagrégation associée.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Libère un antiprolifératif", "Émet un signal radio", "Se dissout en un mois", "Se gonfle à distance")))
C(Carte("v70-339-41", "339-10", "complications", "Infarctus", "unique", 7,
    "Après coronarographie par le poignet : quelle complication locale chercher ?",
    ["Occlusion de l’artère radiale"],
    ["Pouls au poignet", "Test de Barbeau"],
    "Repère",
    "Souvent asymptomatique.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Occlusion de l’artère radiale", "Thrombose poplitée", "Hernie inguinale", "Fistule rénale")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-339-42", "339-01", "biologie", "Infarctus du myocarde", "unique", 7,
    "Infarctus de type 1 : quel phénomène sur la plaque ?",
    ["Rupture ou érosion"],
    ["Thrombus", "Troponine en hausse"],
    "Biologie",
    "Type 2 : déséquilibre sans thrombose.",
    ("Quatrième définition universelle de l’infarctus", "https://doi.org/10.1093/eurheartj/ehy462"), saisie=unique("+Rupture ou érosion", "Calcification stable", "Régression", "Fibrose ancienne")))
C(Carte("v70-339-43", "339-02", "signes", "Syndrome coronarien aigu", "unique", 7,
    "Sus-décalage : dans combien de dérivations contiguës au moins ?",
    ["2"],
    ["Même territoire", "Point J"],
    "Nombre",
    "≥ 1 mm en frontal, ≥ 2 mm en V2-V3.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+2", "1", "4", "6")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-339-44", "339-05", "signes", "Angor", "unique", 7,
    "Classe CCS 4 : quand survient la douleur ?",
    ["Au repos"],
    ["Moindre effort", "Canadian Cardiovascular Society"],
    "Sémiologie",
    "Traité comme un angor instable.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Au repos", "À la course", "Après deux étages", "À la marche rapide")))
C(Carte("v70-339-45", "339-06", "imagerie", "SCA ST+", "unique", 7,
    "ECG d’infarctus : quel miroir accompagne un ST+ inférieur ?",
    ["Sous-décalage en D1 et aVL"],
    ["Dérivations opposées", "Très spécifique"],
    "Imagerie",
    "Absent dans la péricardite.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Sous-décalage en D1 et aVL", "Sus-décalage en V1 à V6", "PR allongé", "QT court")))
C(Carte("v70-339-46", "339-07", "signes", "Douleur thoracique", "unique", 7,
    "Onde T ample, pointue et symétrique en antérieur dès les premières minutes : que penser ?",
    ["Ischémie débutante"],
    ["Avant le sus-décalage", "Refaire l’ECG"],
    "Sémiologie",
    "Vérifier aussi la kaliémie.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Ischémie débutante", "Péricardite", "Hypothermie", "Embolie pulmonaire")))
C(Carte("v70-339-47", "339-09", "signes", "Syndrome coronarien", "unique", 7,
    "Infarctus : chez qui la douleur est-elle souvent atypique ?",
    ["Femme, diabétique, sujet âgé"],
    ["Dyspnée ou malaise seuls", "Retard au 15"],
    "Acteur",
    "ECG au moindre doute.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Femme, diabétique, sujet âgé", "Homme de 50 ans fumeur", "Sportif", "Obèse jeune")))
C(Carte("v70-339-48", "339-11", "medicaments", "SCA ST+", "unique", 7,
    "Fibrinolyse d’un infarctus : quel médicament en bolus IV ?",
    ["Ténectéplase"],
    ["Dose selon le poids", "Demi-dose après 75 ans"],
    "Traitement",
    "Coronarographie ensuite entre 2 et 24 h.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Ténectéplase", "Bivalirudine", "Tirofiban", "Protamine")))
C(Carte("v70-339-49", "339-11", "medicaments", "SCA ST+", "unique", 7,
    "Angioplastie primaire : quel inhibiteur P2Y12 éviter après un AVC ?",
    ["Prasugrel"],
    ["Surtout si > 75 ans ou < 60 kg", "Risque hémorragique"],
    "Traitement",
    "Le ticagrélor reste possible hors hémorragie cérébrale.",
    ("ESC 2023 · Syndromes coronariens aigus", "https://doi.org/10.1093/eurheartj/ehad191"), saisie=unique("+Prasugrel", "Aspirine", "Tirofiban", "Ticagrélor")))
