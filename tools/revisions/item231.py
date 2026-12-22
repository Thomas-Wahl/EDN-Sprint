"""Item 231 · Électrocardiogramme : indications et interprétations."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

CNEC = ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr")
PACE = ("ESC 2021 · Stimulation cardiaque et resynchronisation", "https://doi.org/10.1093/eurheartj/ehab364")
SVT = ("ESC 2019 · Tachycardies supraventriculaires", "https://doi.org/10.1093/eurheartj/ehz467")
FA = ("ESC 2024 · Fibrillation atriale", "https://doi.org/10.1093/eurheartj/ehae176")
VA = ("ESC 2022 · Arythmies ventriculaires et mort subite", "https://doi.org/10.1093/eurheartj/ehac262")
SCA = ("ESC 2023 · Syndromes coronaires aigus", "https://doi.org/10.1093/eurheartj/ehad191")
UDMI = ("Quatrième définition universelle de l’infarctus (2018)", "https://doi.org/10.1093/eurheartj/ehy462")
PERI = ("ESC 2015 · Maladies du péricarde", "https://doi.org/10.1093/eurheartj/ehv318")

LOT = Lot(items=[231], theme={231: "cardio"}, icone={231: "heart"}, etiquette={231: "ECG"})
C = LOT.cartes.append

C(Carte("ekg-indic", "231-01", "prises-en-charge", "Indications de l’ECG", "multi", 2,
    "Situations imposant un ECG sans délai ?",
    ["Douleur thoracique, syncope, palpitations, dyspnée, dyskaliémie"],
    ["ECG en moins de 10 minutes", "Examen simple et réalisable partout"],
    "Urgences",
    "L’ECG 12 dérivations est indiqué devant toute douleur thoracique (dans les 10 minutes), syncope ou malaise, palpitations, dyspnée, dyskaliémie, intoxication par un cardiotrope, et avant certains traitements allongeant le QT.",
    CNEC, saisie=multiple("+Douleur thoracique", "+Syncope", "+Hyperkaliémie", "+Intoxication aux antidépresseurs tricycliques",
                          "Entorse de cheville chez un sujet de 20 ans", "Rhinopharyngite")))
C(Carte("ekg-normal", "231-02", "signes", "ECG normal", "match", 2,
    "Associe chaque mesure à sa valeur normale chez l’adulte",
    ["PR 120-200 ms, QRS < 120 ms"],
    ["Rythme sinusal", "Lecture systématique"],
    "Valeurs normales",
    "Rythme sinusal 60-100/min ; PR 120 à 200 ms ; QRS < 120 ms (< 100 ms normalement) ; axe entre −30° et +90° ; QTc < 440 ms chez l’homme, < 460 ms chez la femme.",
    CNEC, saisie=appariement(("PR", "120 à 200 ms"), ("QRS", "< 120 ms"), ("Axe", "−30° à +90°"), ("Fréquence sinusale", "60 à 100/min"))))
C(Carte("ekg-lecture", "231-02", "methodologie", "Lecture systématique de l’ECG", "order", 2,
    "Ordonne la lecture systématique d’un ECG",
    ["Rythme, fréquence, axe, P, PR, QRS, ST-T, QT"],
    ["Vérifier étalonnage 10 mm/mV, 25 mm/s", "Toujours la même séquence"],
    "Méthode",
    "Vérifier l’identité, la vitesse (25 mm/s) et l’étalonnage (10 mm/mV), puis rythme, fréquence, axe, onde P, PR, QRS, segment ST et onde T, intervalle QT.",
    CNEC, saisie=ordre("Rythme et fréquence", "Axe", "Onde P et PR", "QRS", "ST et onde T", "QT")))
C(Carte("ekg-sinus", "231-02", "signes", "Rythme sinusal", "multi", 1,
    "Critères d’un rythme sinusal ?",
    ["P avant chaque QRS, positive en DII"],
    ["Axe de l’onde P", "Conduction auriculo-ventriculaire"],
    "Sinusal",
    "Rythme sinusal : chaque QRS est précédé d’une onde P de morphologie constante, positive en DI, DII et aVF (négative en aVR), avec un PR fixe.",
    CNEC, saisie=multiple("+Onde P avant chaque QRS", "+P positive en DII", "+PR constant", "P négative en DII", "QRS larges")))
C(Carte("ekg-gravite", "231-03", "signes", "Signes ECG de gravité", "multi", 3,
    "Signes ECG de gravité imposant une prise en charge urgente ?",
    ["Sus-décalage ST, BAV haut degré, TV, QRS larges"],
    ["Menace vitale", "Scope et réanimation à proximité"],
    "Gravité",
    "Sont graves : sus-décalage persistant de ST, BAV de haut degré ou complet, pauses, tachycardie à QRS larges, torsades, FV, QT très long, signes d’hyperkaliémie, bradycardie extrême.",
    CNEC, saisie=multiple("+Sus-décalage persistant du ST", "+BAV complet", "+Tachycardie à QRS larges", "+QRS élargis avec ondes T amples",
                          "Arythmie sinusale respiratoire", "Bloc incomplet droit isolé"), precisions=[P("Délai maximal de l’ECG devant une douleur thoracique ?", ["10 minutes", "10 min"])]))
C(Carte("ekg-hoa", "231-04", "signes", "Hypertrophies atriales", "match", 4,
    "Associe chaque aspect de l’onde P à l’hypertrophie",
    ["P > 2,5 mm en DII : atrium droit"],
    ["Onde P en DII et V1", "Valvulopathie mitrale, cœur pulmonaire"],
    "Onde P",
    "Hypertrophie atriale droite : P ample (> 2,5 mm) et pointue en DII. Hypertrophie atriale gauche : P large (> 120 ms), bifide en DII, partie négative profonde en V1.",
    CNEC, saisie=appariement(("P ample et pointue en DII", "Atrium droit"), ("P large et bifide en DII", "Atrium gauche"), ("P biphasique à composante négative en V1", "Atrium gauche (V1)"))))
C(Carte("ekg-hvd", "231-05", "signes", "Hypertrophie ventriculaire droite", "multi", 4,
    "Signes ECG d’hypertrophie ventriculaire droite ?",
    ["Axe droit, R > S en V1"],
    ["Hypertension pulmonaire, cœur pulmonaire", "Ondes T négatives droites"],
    "Ventricule droit",
    "HVD : déviation axiale droite (> +110°), R > S en V1 (R/S > 1), S profond en V6, troubles de repolarisation en V1-V3.",
    CNEC, saisie=multiple("+Axe droit au-delà de +110°", "+Rapport R/S > 1 en V1", "+S profond en V6", "Indice de Sokolow > 35 mm", "Axe gauche à −60°")))
C(Carte("ekg-hvg", "231-06", "scores", "Indice de Sokolow-Lyon", "range", 2,
    "Seuil de l’indice de Sokolow-Lyon d’hypertrophie ventriculaire gauche ?",
    ["35 mm"],
    ["SV1 + RV5 ou RV6", "HTA, rétrécissement aortique"],
    "Sokolow",
    "Sokolow-Lyon : S en V1 + R en V5 ou V6 > 35 mm. Cornell : RaVL + SV3 > 28 mm (homme), > 20 mm (femme). Sensibilité faible : l’échocardiographie confirme.",
    CNEC, saisie=curseur("SV1 + RV5", 35, 20, 50, 5, "mm"), precisions=[P("Examen qui confirme l’hypertrophie ?", ["Échocardiographie", "Échographie cardiaque", "ETT"])]))
C(Carte("ekg-hvg2", "231-06", "etiologies", "Causes d’HVG électrique", "multi", 2,
    "Causes d’hypertrophie ventriculaire gauche à l’ECG ?",
    ["HTA, rétrécissement aortique, cardiomyopathie hypertrophique"],
    ["Surcharge barométrique", "Ondes T négatives latérales"],
    "Surcharge",
    "L’HVG traduit surtout une surcharge de pression : HTA, rétrécissement aortique, cardiomyopathie hypertrophique, coarctation ; aussi l’insuffisance aortique (surcharge de volume) et le cœur d’athlète.",
    CNEC, saisie=multiple("+HTA", "+Rétrécissement aortique", "+Cardiomyopathie hypertrophique", "Embolie pulmonaire", "Rétrécissement mitral")))
C(Carte("ekg-brd", "231-07", "signes", "Blocs de branche complets", "sort", 3,
    "Range chaque signe : bloc de branche droit ou gauche ?",
    ["BBD : rSR’ en V1 ; BBG : R exclusif en V6"],
    ["QRS ≥ 120 ms", "BBG récent : rechercher un SCA"],
    "Morphologie V1-V6",
    "Bloc complet : QRS ≥ 120 ms. BBD : rSR’ en V1, S large en DI et V6. BBG : QS ou rS en V1, R exclusif crocheté en DI, aVL et V6, sans onde q latérale.",
    CNEC, saisie=tri("Bloc de branche droit", "Bloc de branche gauche", a=["Aspect rSR’ en V1", "S large et empâtée en V6"],
                     b=["R exclusif crocheté en V6", "QS en V1", "Absence de q en DI et V6"])))
C(Carte("ekg-hb", "231-07", "signes", "Hémiblocs et blocs bifasciculaires", "match", 4,
    "Associe chaque aspect au trouble conductif",
    ["Axe < −45° : hémibloc antérieur gauche"],
    ["QRS fins", "Bifasciculaire = BBD + hémibloc"],
    "Axe",
    "Hémibloc antérieur gauche : axe au-delà de −45°, QRS < 120 ms. Hémibloc postérieur gauche : axe au-delà de +110°, sans cause d’HVD. BBD + hémibloc : bloc bifasciculaire, à risque de BAV.",
    CNEC, saisie=appariement(("Axe à −60°, QRS fins", "Hémibloc antérieur gauche"), ("Axe à +120° sans HVD", "Hémibloc postérieur gauche"),
                             ("rSR’ en V1 et axe à −60°", "Bloc bifasciculaire"))))
C(Carte("ekg-bbinc", "231-08", "signes", "Bloc incomplet de branche", "single", 4,
    "Durée des QRS dans un bloc de branche incomplet ?",
    ["Entre 100 et 120 ms"],
    ["Morphologie de bloc", "Souvent bénin"],
    "QRS 100-120",
    "Bloc incomplet : morphologie de bloc avec QRS entre 100 et 120 ms. Le bloc incomplet droit est fréquent et banal chez le sujet jeune. Un bloc fonctionnel (aberration) n’apparaît qu’à fréquence rapide.",
    CNEC, saisie=unique("+Entre 100 et 120 ms", "Moins de 80 ms", "Plus de 140 ms", "Plus de 200 ms")))
C(Carte("ekg-bav", "231-09", "signes", "Blocs atrioventriculaires", "match", 2,
    "Associe chaque aspect au degré de BAV",
    ["PR > 200 ms fixe : BAV 1"],
    ["Rythme sinusal", "Rapport P/QRS"],
    "Degré",
    "BAV 1 : PR > 200 ms, toutes les P conduites. BAV 2 Mobitz I : allongement progressif du PR jusqu’à une P bloquée. Mobitz II : P bloquée sans allongement du PR. BAV 3 : dissociation complète.",
    CNEC, saisie=appariement(("PR à 260 ms, chaque P conduite", "BAV 1"), ("PR qui s’allonge puis P bloquée", "BAV 2 Mobitz I"),
                             ("P bloquée sans allongement du PR", "BAV 2 Mobitz II"), ("P et QRS dissociés", "BAV 3"))))
C(Carte("ekg-bav-grav", "231-09", "prises-en-charge", "BAV de haut degré", "recall", 3,
    "Traitement définitif d’un BAV complet symptomatique ?",
    ["Stimulateur cardiaque", "Pacemaker", "Pace-maker", "Stimulation cardiaque définitive"],
    ["Après élimination d’une cause réversible", "Isoprénaline ou électroentraînement en attente"],
    "Dispositif implantable définitif",
    "BAV 3 ou Mobitz II : risque de syncope et de mort subite. En urgence : atropine, isoprénaline, stimulation temporaire ; éliminer hyperkaliémie, intoxication, SCA inférieur ; puis stimulateur définitif.",
    PACE, precisions=[P("Médicament de première intention d’une bradycardie mal tolérée ?", ["Atropine"])]))
C(Carte("ekg-bav-tdr", "231-10", "signes", "BAV en fibrillation atriale", "single", 5,
    "FA à rythme ventriculaire lent et parfaitement régulier : diagnostic ?",
    ["BAV complet associé"],
    ["Échappement régulier", "Surdosage en digitaliques possible"],
    "Régularité",
    "En FA, la réponse ventriculaire est irrégulière ; une fréquence lente et régulière traduit un BAV complet avec rythme d’échappement (penser au surdosage digitalique ou en bradycardisant).",
    PACE, saisie=unique("+BAV complet associé", "FA paroxystique banale", "Flutter 2/1", "Tachycardie sinusale")))
C(Carte("ekg-dsa", "231-11", "maladies", "Dysfonction sinusale", "multi", 3,
    "Aspects ECG de dysfonction sinusale ?",
    ["Bradycardie sinusale, pauses, bloc sino-atrial, bradycardie-tachycardie"],
    ["Sujet âgé", "Holter si intermittent"],
    "Nœud sinusal",
    "La dysfonction sinusale associe bradycardie sinusale inappropriée, pauses ou arrêts sinusaux, blocs sino-atriaux, et parfois alternance avec des tachyarythmies atriales (maladie de l’oreillette).",
    PACE, saisie=multiple("+Pause sinusale", "+Bloc sino-atrial", "+Alternance bradycardie et FA", "PR long fixe", "Onde delta")))
C(Carte("ekg-dsa-meca", "231-12", "mecanismes", "Mécanismes de la dysfonction sinusale", "sort", 5,
    "Range chaque cause : dysfonction sinusale intrinsèque ou extrinsèque ?",
    ["Intrinsèque : dégénérative ; extrinsèque : médicaments, vagal"],
    ["Fibrose du nœud sinusal", "Causes réversibles à corriger"],
    "Origine",
    "Intrinsèque : fibrose dégénérative du sujet âgé, ischémie, amylose. Extrinsèque : bêtabloquants, inhibiteurs calciques bradycardisants, digitaliques, hypothyroïdie, hypertonie vagale, hyperkaliémie.",
    PACE, saisie=tri("Intrinsèque", "Extrinsèque", a=["Fibrose dégénérative", "Amylose cardiaque"],
                     b=["Bêtabloquant", "Hypothyroïdie", "Hypertonie vagale"])))
C(Carte("ekg-tachy-sin", "231-13", "signes", "Tachycardie sinusale ou supraventriculaire", "truefalse", 3,
    "Vrai ou faux sur les tachycardies régulières à QRS fins",
    ["Sinusale : début progressif, P normale"],
    ["Rechercher l’onde P", "Manœuvre vagale révélatrice"],
    "Onde P",
    "Tachycardie sinusale : début et fin progressifs, P sinusale avant chaque QRS, rarement > 150/min au repos. Une fréquence fixe à 150/min doit faire évoquer un flutter 2/1 ; un début brutal, une tachycardie jonctionnelle.",
    SVT, saisie=vrai_faux("V Une tachycardie sinusale a un début progressif | Une tachycardie sinusale a un début brutal", "V Une fréquence fixe à 150/min évoque un flutter 2/1 | Une fréquence fixe à 150/min élimine un flutter",
                          "F Une tachycardie jonctionnelle débute progressivement | Une tachycardie jonctionnelle débute brutalement", "V Une tachycardie sinusale impose d’en chercher la cause | Une tachycardie sinusale se passe d’enquête étiologique")))
C(Carte("ekg-fa", "231-14", "signes", "Fibrillation atriale", "multi", 1,
    "Signes ECG de fibrillation atriale ?",
    ["Absence d’onde P, RR irrégulier"],
    ["Activité atriale anarchique", "QRS fins habituellement"],
    "Irrégulière",
    "FA : absence d’onde P remplacée par une trémulation (ondes f), intervalles RR irréguliers, QRS fins sauf bloc ou aberration. Diagnostic posé sur un ECG ou ≥ 30 s de tracé.",
    FA, saisie=multiple("+Absence d’onde P", "+RR irréguliers", "+Trémulation de la ligne de base", "Ondes en dents de scie à 300/min", "PR constant"),
    precisions=[P("Durée minimale de tracé pour retenir une FA ?", ["30 secondes", "30 s"])]))
C(Carte("ekg-flutter", "231-15", "signes", "Flutter atrial", "recall", 2,
    "Aspect des ondes atriales du flutter commun en DII, DIII, aVF ?",
    ["Dents de scie", "Aspect en dents de scie", "Ondes F en dents de scie"],
    ["Activité atriale à 300/min", "Conduction souvent 2/1 : 150/min"],
    "Pas de retour à la ligne isoélectrique",
    "Flutter commun : ondes F en dents de scie, négatives en DII, DIII, aVF, sans retour à la ligne de base, à environ 300/min ; conduction 2/1 (QRS à 150/min) ou variable.",
    SVT, precisions=[P("Fréquence ventriculaire d’un flutter 2/1 ?", ["150/min", "150"])]))
C(Carte("ekg-jonct", "231-16", "maladies", "Tachycardie jonctionnelle", "multi", 2,
    "Caractéristiques d’une tachycardie jonctionnelle (maladie de Bouveret) ?",
    ["Début brutal, régulière, QRS fins, 180-200/min"],
    ["Sujet jeune", "Réentrée intranodale"],
    "Bouveret",
    "Tachycardie jonctionnelle : début et fin brutaux, régulière, QRS fins, 150 à 250/min, P rétrogrades souvent invisibles ; cède aux manœuvres vagales ou à l’adénosine.",
    SVT, saisie=multiple("+Début brutal", "+Régulière", "+QRS fins", "Irrégulière", "Début progressif")))
C(Carte("ekg-vagal", "231-17", "prises-en-charge", "Manœuvres vagales", "sort", 3,
    "Effet des manœuvres vagales ou de l’adénosine : range chaque tachycardie",
    ["Arrêt : réentrée nodale ; ralentissement : flutter, FA"],
    ["Valsalva modifié", "Sous scope"],
    "Diagnostic et traitement",
    "Les manœuvres vagales (Valsalva modifié, massage sinocarotidien) et l’adénosine arrêtent une tachycardie jonctionnelle par réentrée, et démasquent un flutter ou une tachycardie atriale en ralentissant la conduction nodale.",
    SVT, saisie=tri("Réduction", "Ralentissement démasquant les ondes atriales", a=["Réentrée intranodale", "Réentrée par voie accessoire (orthodromique)"],
                    b=["Flutter atrial", "Tachycardie atriale"])))
C(Carte("ekg-esv", "231-18", "signes", "Extrasystoles", "sort", 3,
    "Range chaque aspect : extrasystole atriale ou ventriculaire ?",
    ["ESA : P prématurée, QRS fin ; ESV : QRS large"],
    ["Prématurité", "Repos compensateur"],
    "Largeur du QRS",
    "ESA : onde P prématurée de morphologie différente, QRS fin. ESV : QRS large prématuré non précédé d’une P, repos compensateur. Rechercher cardiopathie et dyskaliémie si ESV nombreuses.",
    CNEC, saisie=tri("Extrasystole atriale", "Extrasystole ventriculaire", a=["P prématurée de forme différente", "QRS fin prématuré"],
                     b=["QRS large prématuré", "Repos compensateur complet", "Bigéminisme à QRS larges"])))
C(Carte("ekg-tv", "231-19", "signes", "Tachycardie ventriculaire", "multi", 2,
    "Arguments ECG en faveur d’une tachycardie ventriculaire ?",
    ["QRS larges, dissociation AV, captures, fusions"],
    ["Toute tachycardie à QRS larges = TV jusqu’à preuve du contraire", "Cardiopathie ischémique"],
    "QRS larges",
    "TV : tachycardie régulière à QRS larges (≥ 120 ms), dissociation atrioventriculaire, complexes de capture et de fusion, concordance des QRS précordiaux. Toute tachycardie à QRS larges est une TV jusqu’à preuve du contraire.",
    VA, saisie=multiple("+Dissociation atrioventriculaire", "+Complexes de capture", "+Complexes de fusion", "Ondes en dents de scie", "QRS fins"),
    precisions=[P("TV sans pouls : premier geste après le massage ?", ["Choc électrique externe", "Défibrillation", "CEE"])]))
C(Carte("ekg-fv", "231-20", "signes", "Fibrillation ventriculaire", "recall", 1,
    "Activité électrique anarchique sans QRS identifiable chez un patient inconscient ?",
    ["Fibrillation ventriculaire", "FV"],
    ["Arrêt cardiaque", "Rythme choquable"],
    "Anarchique",
    "FV : oscillations rapides, irrégulières, sans QRS identifiable ; arrêt circulatoire. Massage cardiaque et défibrillation immédiate.",
    VA, precisions=[P("Traitement immédiat ?", ["Défibrillation", "Choc électrique externe", "CEE"])]))
C(Carte("ekg-tdp", "231-21", "maladies", "Torsades de pointes", "multi", 3,
    "Torsades de pointes : éléments du diagnostic et du traitement ?",
    ["QT long, QRS changeant d’axe, magnésium"],
    ["Hypokaliémie, bradycardie, médicaments", "Rotation autour de la ligne de base"],
    "QT long",
    "Torsades de pointes : TV polymorphe à QRS dont l’axe tourne autour de la ligne de base, sur QT long. Traitement : sulfate de magnésium IV, correction de la kaliémie, arrêt des médicaments allongeant le QT, accélération de la fréquence.",
    VA, saisie=multiple("+QT allongé", "+Sulfate de magnésium IV", "+Correction de l’hypokaliémie", "Amiodarone en première intention", "Bêtabloquant IV")))
C(Carte("ekg-kali", "231-22", "signes", "Dyskaliémies", "sort", 2,
    "Range chaque signe ECG : hyperkaliémie ou hypokaliémie ?",
    ["Hyper : T amples, QRS larges ; hypo : U, T plates"],
    ["Urgence si signes ECG", "Corrélation imparfaite avec la kaliémie"],
    "Onde T",
    "Hyperkaliémie : T amples, pointues, symétriques, puis allongement de PR, disparition de P, QRS larges, bradycardie, FV. Hypokaliémie : T plates, sous-décalage ST, onde U, allongement du QT apparent, torsades.",
    CNEC, saisie=tri("Hyperkaliémie", "Hypokaliémie", a=["Ondes T amples et pointues", "Élargissement des QRS", "Disparition de l’onde P"],
                     b=["Onde U", "Ondes T aplaties", "Torsades de pointes"]),
    precisions=[P("Premier traitement d’une hyperkaliémie avec QRS larges ?", ["Gluconate de calcium", "Sels de calcium", "Chlorure de calcium"])]))
C(Carte("ekg-qt", "231-23", "seuils", "QT long", "range", 3,
    "Seuil de QTc pathologique chez l’homme ?",
    ["440 ms"],
    ["Correction de Bazett", "Risque de torsades au-delà de 500 ms"],
    "QTc",
    "QTc (Bazett : QT/√RR) allongé au-delà de 440 ms chez l’homme et 460 ms chez la femme ; risque majeur de torsades au-delà de 500 ms. Causes : médicaments, hypokaliémie, hypomagnésémie, hypocalcémie, QT long congénital.",
    VA, saisie=curseur("QTc", 440, 380, 520, 20, "ms"), precisions=[P("QTc au-delà duquel le risque de torsades est majeur ?", ["500 ms", "500"])]))
C(Carte("ekg-qt-cause", "231-23", "etiologies", "Causes d’allongement du QT", "multi", 3,
    "Causes d’allongement acquis du QT ?",
    ["Hypokaliémie, hypocalcémie, médicaments, bradycardie"],
    ["Liste CredibleMeds", "Macrolides, antipsychotiques, antiarythmiques"],
    "Acquis",
    "QT long acquis : hypokaliémie, hypomagnésémie, hypocalcémie, bradycardie, médicaments (antiarythmiques de classe Ia et III, macrolides, fluoroquinolones, antipsychotiques, méthadone, hydroxychloroquine, ondansétron).",
    VA, saisie=multiple("+Hypokaliémie", "+Hypocalcémie", "+Érythromycine IV", "+Hydroxychloroquine", "Hypercalcémie", "Hyperkaliémie")))
C(Carte("ekg-peri", "231-24", "signes", "Péricardite aiguë", "multi", 3,
    "Signes ECG de péricardite aiguë ?",
    ["Sus-décalage ST diffus concave, sous-décalage PR"],
    ["Sans image en miroir", "Évolution en 4 stades"],
    "Topographie",
    "Péricardite : sus-décalage ST diffus, concave vers le haut, sans image en miroir (sauf aVR et V1), sous-décalage de PR, puis négativation des T. Microvoltage si épanchement abondant.",
    PERI, saisie=multiple("+Sus-décalage ST diffus concave", "+Sous-décalage du PR", "+Absence de miroir", "Onde Q de nécrose", "Sus-décalage convexe localisé avec miroir")))
C(Carte("ekg-sca", "231-25", "signes", "SCA avec sus-décalage du ST", "range", 2,
    "Sus-décalage ST minimal en V2-V3 chez l’homme de plus de 40 ans ?",
    ["2 mm"],
    ["Deux dérivations contiguës", "1 mm dans les autres dérivations"],
    "Seuil ST",
    "SCA ST+ : sus-décalage du point J dans ≥ 2 dérivations contiguës, ≥ 1 mm hors V2-V3 ; en V2-V3 ≥ 2 mm chez l’homme ≥ 40 ans, ≥ 2,5 mm avant 40 ans, ≥ 1,5 mm chez la femme. Un BBG présumé nouveau a la même valeur.",
    UDMI, saisie=curseur("Sus-décalage en V2-V3", 2, 0.5, 4, 0.5, "mm")))
C(Carte("ekg-sca-terr", "231-25", "signes", "Territoires de l’infarctus", "match", 2,
    "Associe chaque territoire à ses dérivations",
    ["Inférieur : DII, DIII, aVF"],
    ["Miroir dans le territoire opposé", "Ajouter V7-V9 et V3R-V4R"],
    "Dérivations",
    "Antérieur : V1-V4 ; latéral haut : DI, aVL ; latéral bas : V5-V6 ; inférieur : DII, DIII, aVF ; postérieur (basal) : V7-V9 (miroir en V1-V3) ; ventricule droit : V3R, V4R.",
    SCA, saisie=appariement(("DII, DIII, aVF", "Inférieur"), ("V1 à V4", "Antérieur"), ("DI, aVL", "Latéral haut"), ("V7 à V9", "Postérieur"), ("V3R, V4R", "Ventricule droit"))))
C(Carte("ekg-sca-nst", "231-25", "signes", "SCA sans sus-décalage", "truefalse", 3,
    "Vrai ou faux sur l’ECG du syndrome coronaire aigu",
    ["Un ECG normal n’élimine pas un SCA"],
    ["ECG répétés", "Troponine hypersensible"],
    "Normal possible",
    "Un ECG normal n’élimine pas un SCA ; il faut répéter l’ECG et doser la troponine. Le SCA non ST+ peut montrer un sous-décalage ST ou des T négatives. L’onde Q est un signe de nécrose constituée.",
    SCA, saisie=vrai_faux("V Un ECG normal n’élimine pas un SCA | Un ECG normal élimine un SCA", "V Un sous-décalage ST peut traduire un SCA sans sus-décalage | Un sous-décalage ST élimine un SCA",
                          "F Un BBG ancien connu a la valeur d’un sus-décalage | Un BBG ancien connu gêne l’interprétation du segment ST", "V L’onde Q traduit une nécrose constituée | L’onde Q traduit une ischémie réversible")))
C(Carte("ekg-wpw", "231-26", "maladies", "Wolff-Parkinson-White", "multi", 4,
    "Aspect ECG d’une pré-excitation ventriculaire ?",
    ["PR court, onde delta, QRS élargi"],
    ["Voie accessoire", "Risque de FA pré-excitée"],
    "Empâtement initial",
    "Pré-excitation : PR court (< 120 ms), onde delta empâtant le début du QRS, QRS élargi, troubles secondaires de la repolarisation. Une FA pré-excitée peut dégénérer en FV : éviter les ralentisseurs nodaux.",
    SVT, saisie=multiple("+PR court", "+Onde delta", "+QRS élargi", "PR long", "Onde U"),
    precisions=[P("Traitement curatif de la voie accessoire ?", ["Ablation par radiofréquence", "Ablation", "Radiofréquence"])]))
C(Carte("ekg-pace", "231-27", "signes", "Électroentraînement", "match", 5,
    "Associe chaque aspect au mode de stimulation",
    ["Spicule puis QRS large : stimulation ventriculaire"],
    ["Spicule de stimulation", "Stimulation ventriculaire droite = aspect de BBG"],
    "Spicule",
    "Stimulation atriale : spicule suivi d’une onde P. Stimulation ventriculaire (VD) : spicule suivi d’un QRS large à type de BBG. Double chambre : deux spicules (atrial puis ventriculaire) séparés du délai AV programmé.",
    PACE, saisie=appariement(("Spicule puis onde P", "Atriale"), ("Spicule puis QRS large type BBG", "Ventriculaire"), ("Deux spicules successifs", "Séquentielle double chambre"))))
C(Carte("ekg-holter", "231-28", "imagerie", "Holter ECG", "multi", 3,
    "Indications d’un Holter ECG des 24 heures ?",
    ["Palpitations, malaises, recherche de FA"],
    ["Symptômes quotidiens", "Moniteur implantable si rares"],
    "Enregistrement continu",
    "Holter ECG (24 à 72 h) : symptômes fréquents (palpitations, lipothymies), recherche de FA après AVC, évaluation de la fréquence en FA, ESV. Si symptômes rares : Holter longue durée ou moniteur implantable.",
    CNEC, saisie=multiple("+Palpitations quotidiennes", "+Recherche de FA après AVC", "+Évaluation de la fréquence en FA", "Syncope annuelle isolée", "Douleur thoracique aiguë en cours")))

LOT.combos += [
    ("Conduction", ["ekg-bav", "ekg-bav-grav", "ekg-hb", "ekg-brd"]),
    ("Tachycardies", ["ekg-tachy-sin", "ekg-fa", "ekg-flutter", "ekg-jonct", "ekg-tv"]),
    ("Repolarisation", ["ekg-kali", "ekg-qt", "ekg-peri", "ekg-sca"]),
]

# --- variantes 2026-12 ---
C(Carte("ekg-v-grav", "231-03", "signes", "Signes de gravité de l’ECG", "single", 6,
    "Syncope, ECG : ondes P non suivies de QRS, échappement à 30/min : diagnostic ?",
    ["Bloc auriculoventriculaire complet"],
    ["Dissociation", "Conduction", "Bradycardie"],
    "Indication de stimulation",
    "Signes ECG de gravité : sus-décalage ST, BAV de haut degré (BAV complet : dissociation auriculoventriculaire, échappement lent), tachycardie ventriculaire, QRS larges avec hyperkaliémie, QT long avec torsades, pauses. Le BAV complet symptomatique impose une stimulation (isoprénaline, entraînement externe, puis pacemaker).",
    CNEC, saisie=unique("+Bloc auriculoventriculaire complet", "Bloc sino-auriculaire du 2e degré", "Bloc de branche droit isolé", "Bradycardie sinusale physiologique")))
C(Carte("ekg-w-ind", "231-01", "signes", "Indications de l’ECG", "single", 6,
    "Syncope : examen à réaliser d’emblée chez tous les patients ?",
    ["ECG 12 dérivations"],
    ["Repos", "Trouble conductif", "Premier examen"],
    "Examen simple",
    "ECG indiqué sans délai : douleur thoracique, syncope, palpitations, dyspnée, dyskaliémie, intoxication, AVC, bilan préopératoire selon le terrain, médicaments allongeant le QT.",
    CNEC, saisie=unique("+ECG 12 dérivations", "EEG", "Scanner cérébral sans injection", "Doppler des troncs supra-aortiques")))
C(Carte("ekg-w-sinus", "231-11", "signes", "Dysfonction sinusale", "single", 6,
    "ECG : absence brutale d’onde P, pause non multiple du cycle de base ?",
    ["Arrêt sinusal"],
    ["Pause", "Absence d’onde P", "Automatisme"],
    "Durée non multiple",
    "Dysfonction sinusale : bradycardie sinusale inappropriée, bloc sino-atrial (pause multiple du cycle), arrêt sinusal (pause non multiple), syndrome tachycardie-bradycardie.",
    PACE, saisie=unique("+Arrêt sinusal", "BAV du 2e degré", "Bloc de branche gauche", "Extrasystole ventriculaire non conduite")))
C(Carte("ekg-w-tsv", "231-13", "signes", "Tachycardie sinusale ou supraventriculaire", "single", 6,
    "Tachycardie régulière à 150/min, QRS fins : diagnostic à évoquer en premier ?",
    ["Flutter atrial 2/1"],
    ["Fréquence fixe", "Ondes F", "Manœuvre vagale"],
    "Fréquence évocatrice",
    "Tachycardie régulière à QRS fins à 150/min : évoquer un flutter atrial 2/1 ; les manœuvres vagales ou l’adénosine ralentissent la conduction et démasquent les ondes F.",
    SVT, saisie=unique("+Flutter atrial 2/1", "Tachycardie ventriculaire", "Fibrillation atriale", "Fibrillation ventriculaire à petites mailles")))
C(Carte("ekg-w-fa", "231-14", "signes", "Fibrillation atriale", "single", 6,
    "Fibrillation atriale : aspect des intervalles RR ?",
    ["Irréguliers"],
    ["Ondes f", "Absence d’onde P", "Arythmie complète"],
    "Rythme ventriculaire",
    "FA : absence d’onde P, trémulation de la ligne de base (ondes f), intervalles RR irréguliers (arythmie complète), QRS habituellement fins.",
    FA, saisie=unique("+Irréguliers", "Fixes et réguliers", "Allongés progressivement", "Réguliers avec une pause compensatoire")))
C(Carte("ekg-w-flut", "231-15", "signes", "Flutter atrial", "single", 6,
    "Flutter atrial commun : fréquence des ondes F ?",
    ["300/min"],
    ["Dents de scie", "DII DIII aVF", "Macroréentrée"],
    "Fréquence atriale",
    "Flutter commun : activité atriale régulière à 300/min en dents de scie négatives en DII, DIII, aVF, sans retour à la ligne isoélectrique ; conduction 2/1 (150/min) le plus souvent.",
    CNEC, saisie=unique("+300/min", "100/min", "150/min", "600/min")))
C(Carte("ekg-w-jonc", "231-16", "prises-en-charge", "Tachycardies jonctionnelles", "single", 6,
    "Tachycardie jonctionnelle bien tolérée : premier geste ?",
    ["Manœuvres vagales"],
    ["Valsalva", "Nœud atrioventriculaire", "Réduction"],
    "Geste simple",
    "Maladie de Bouveret : manœuvres vagales (Valsalva modifiée), puis adénosine ou vérapamil IV ; ablation par radiofréquence en cas de récidives.",
    SVT, saisie=unique("+Manœuvres vagales", "Choc électrique externe", "Amiodarone IV", "Pose d’un stimulateur cardiaque double chambre")))
C(Carte("ekg-w-esv", "231-18", "signes", "Extrasystoles", "single", 6,
    "Extrasystole ventriculaire : aspect du QRS ?",
    ["Large, prématuré"],
    ["Sans onde P", "Repos compensateur", "> 120 ms"],
    "Morphologie",
    "ESV : QRS prématuré, large (> 120 ms), non précédé d’onde P, avec repos compensateur. ESA : onde P prématurée de morphologie différente, QRS fin.",
    CNEC, saisie=unique("+Large, prématuré", "Fin, retardé", "Précédé d’une onde P", "Fin avec onde P prématurée de morphologie différente")))
C(Carte("ekg-w-tv", "231-19", "signes", "Tachycardie ventriculaire", "single", 6,
    "Tachycardie à QRS larges : signe ECG affirmant une origine ventriculaire ?",
    ["Dissociation atrioventriculaire"],
    ["Ondes P indépendantes", "Capture", "Fusion"],
    "Critère diagnostique",
    "TV : tachycardie régulière à QRS larges ; dissociation AV, complexes de capture et de fusion affirment l’origine ventriculaire. Toute tachycardie à QRS larges est une TV jusqu’à preuve du contraire.",
    VA, saisie=unique("+Dissociation atrioventriculaire", "Ondes f", "Onde delta", "Dents de scie")))
C(Carte("ekg-w-fv", "231-20", "prises-en-charge", "Fibrillation ventriculaire", "single", 6,
    "Fibrillation ventriculaire : traitement immédiat ?",
    ["Défibrillation"],
    ["Choc électrique", "Arrêt cardiaque", "Massage"],
    "Urgence vitale",
    "FV : activité électrique anarchique sans QRS identifiable, arrêt circulatoire ; réanimation cardiopulmonaire et défibrillation le plus tôt possible.",
    VA, saisie=unique("+Défibrillation", "Atropine IV", "Manœuvres vagales", "Stimulation cardiaque transcutanée")))
C(Carte("ekg-w-kal", "231-22", "signes", "Dyskaliémies", "single", 6,
    "Hyperkaliémie : premier signe ECG ?",
    ["Ondes T amples et pointues"],
    ["Symétriques", "Potassium", "Repolarisation"],
    "Signe précoce",
    "Hyperkaliémie : ondes T amples, pointues, symétriques, puis aplatissement des P, élargissement des QRS, BAV, sinusoïde, FV. Hypokaliémie : ondes U, T aplaties, sous-décalage ST, QT(U) long.",
    CNEC, saisie=unique("+Ondes T amples et pointues", "Ondes U", "Sous-décalage ST", "QT allongé")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("ekg-z-qt", "231-03", "medicaments", "Torsades de pointes", "single", 5,
    "QT très long avec torsades de pointes : traitement immédiat ?",
    ["Sulfate de magnésium IV"],
    ["Repolarisation", "Ion", "Bolus"],
    "QT long",
    "Un QT très long avec torsades de pointes est un signe ECG de gravité : sulfate de magnésium IV, correction de l’hypokaliémie, arrêt des médicaments allongeant le QT, accélération de la fréquence si besoin.",
    VA, saisie=unique("+Sulfate de magnésium IV", "Amiodarone IV en bolus rapide", "Sotalol per os à dose progressive", "Flécaïnide IV en perfusion lente")))
C(Carte("ekg-z-brady", "231-03", "signes", "Bradycardie grave", "multi", 5,
    "ECG : signes de gravité d’une bradycardie ?",
    ["BAV complet", "Échappement lent à QRS larges", "Pauses prolongées"],
    ["Conduction", "Syncope", "Stimulation"],
    "Bradycardie",
    "Signes ECG de gravité d’une bradycardie : bradycardie extrême, BAV complet ou de haut degré, échappement lent à QRS larges, pauses prolongées ; le BAV complet symptomatique impose une stimulation.",
    PACE, saisie=multiple("+BAV complet", "+Échappement lent à QRS larges", "+Pauses prolongées", "BAV du premier degré isolé", "Bloc de branche droit incomplet")))
C(Carte("ekg-z-bav", "231-03", "prises-en-charge", "BAV complet symptomatique", "truefalse", 5,
    "BAV complet avec syncope : vrai ou faux ?",
    ["Urgence, stimulation"],
    ["Isoprénaline", "Entraînement", "Pacemaker"],
    "BAV complet",
    "Un BAV complet symptomatique est une urgence : isoprénaline ou électro-entraînement en attendant la stimulation définitive ; un échappement lent à QRS larges est un signe de gravité.",
    PACE, saisie=vrai_faux("V Une stimulation cardiaque est urgente | Une surveillance ambulatoire suffit",
                           "V Un échappement ventriculaire lent est un signe de gravité | Un échappement ventriculaire lent est rassurant",
                           "V L’isoprénaline peut servir en attendant l’entraînement | L’isoprénaline est contre-indiquée dans le BAV complet")))
C(Carte("ekg-z-hyperk", "231-03", "signes", "Hyperkaliémie à l’ECG", "single", 5,
    "ECG : ondes T pointues, QRS élargis, bradycardie : urgence ?",
    ["Hyperkaliémie sévère"],
    ["Potassium", "Gluconate", "Ionogramme"],
    "Trouble ionique",
    "Ondes T amples et pointues, puis allongement de PR, élargissement des QRS et bradycardie : hyperkaliémie menaçante, à traiter sans attendre (sel de calcium IV, insuline-glucose).",
    CNEC, saisie=unique("+Hyperkaliémie sévère", "Hypokaliémie profonde", "Hypercalcémie modérée", "Péricardite aiguë débutante")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("ekg-s-qt1", "231-23", "signes", "QT long chez la femme", "single", 5,
    "Seuil de QTc pathologique chez la femme ?",
    ["460 ms"],
    ["Sexe", "Correction", "Bazett"],
    "Seuil",
    "QTc allongé si > 440 ms chez l’homme et > 460 ms chez la femme ; risque majeur de torsades de pointes au-delà de 500 ms ; QT long congénital ou acquis (hypokaliémie, hypocalcémie, médicaments, bradycardie).",
    CNEC, saisie=unique("+460 ms", "300 ms", "400 ms", "600 ms")))
C(Carte("ekg-s-qt2", "231-23", "complications", "Torsades", "single", 5,
    "QTc au-delà duquel le risque de torsades de pointes est majeur ?",
    ["500 ms"],
    ["Arythmie", "Seuil", "Mort subite"],
    "Risque",
    "Au-delà de 500 ms, le QTc expose à un risque majeur de torsades de pointes : arrêt des médicaments allongeant le QT, correction de la kaliémie et de la magnésémie.",
    CNEC, saisie=unique("+500 ms", "350 ms", "420 ms", "380 ms")))
C(Carte("ekg-s-qt3", "231-23", "etiologies", "QT long congénital", "single", 6,
    "Syncope à l’effort chez un adolescent, QTc 520 ms sans médicament : diagnostic ?",
    ["QT long congénital"],
    ["Canalopathie", "Famille", "Génétique"],
    "Étiologie",
    "Un QT long sans cause acquise chez un sujet jeune avec syncope d’effort ou antécédent familial de mort subite évoque un QT long congénital (canalopathie) : bêtabloquant, enquête familiale.",
    CNEC, saisie=unique("+QT long congénital", "Syndrome de WPW", "Malaise vagal", "Hypoglycémie")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("ekg-q-hvg1", "231-06", "signes", "Indice de Cornell", "single", 6,
    "HVG : seuil de l’indice de Cornell chez l’homme ?",
    ["RaVL + SV3 > 28 mm"],
    ["Sexe", "Voltage", "Dérivations"],
    "Critères",
    "HVG électrique : indice de Sokolow-Lyon (SV1 + RV5 ou RV6 > 35 mm), indice de Cornell (RaVL + SV3 > 28 mm chez l’homme, > 20 mm chez la femme), troubles de repolarisation secondaires ; l’HVG traduit surtout une surcharge de pression (HTA, rétrécissement aortique) ou une cardiomyopathie hypertrophique.",
    CNEC, saisie=unique("+RaVL + SV3 > 28 mm", "SV1 + RV5 > 20 mm", "RV1 > 7 mm en V1", "QRS > 120 ms")))
C(Carte("ekg-q-hvg2", "231-06", "mecanismes", "Surcharge de pression", "single", 5,
    "HVG électrique : mécanisme hémodynamique le plus fréquent ?",
    ["Surcharge de pression"],
    ["HTA", "Rétrécissement", "Post-charge"],
    "Mécanisme",
    "L’HVG traduit surtout une surcharge de pression du ventricule gauche (HTA, rétrécissement aortique), plus rarement une cardiomyopathie hypertrophique.",
    CNEC, saisie=unique("+Surcharge de pression", "Surcharge du ventricule droit", "Péricardite chronique", "Hypokaliémie chronique")))
C(Carte("ekg-q-tv1", "231-19", "signes", "TV : règle de prudence", "single", 5,
    "Tachycardie régulière à QRS larges mal caractérisée : conduite diagnostique ?",
    ["La considérer comme une TV"],
    ["Prudence", "Vérapamil", "Preuve"],
    "Règle",
    "Toute tachycardie à QRS larges (≥ 120 ms) est une TV jusqu’à preuve du contraire ; arguments : dissociation atrioventriculaire, complexes de capture ou de fusion, concordance des QRS précordiaux.",
    VA, saisie=unique("+La considérer comme une TV", "Tachycardie jonctionnelle", "Injecter du vérapamil", "Surveiller simplement")))
C(Carte("ekg-q-tv2", "231-19", "signes", "Concordance", "single", 6,
    "Tachycardie à QRS larges, tous les QRS précordiaux positifs : orientation ?",
    ["Tachycardie ventriculaire"],
    ["V1 à V6", "Même sens", "Origine"],
    "ECG",
    "La concordance des QRS précordiaux (tous positifs ou tous négatifs de V1 à V6) est un argument fort en faveur d’une TV.",
    VA, saisie=unique("+Tachycardie ventriculaire", "Tachycardie sinusale avec bloc de branche", "Flutter atrial à conduction 2/1", "Tachycardie jonctionnelle")))
C(Carte("ekg-q-bav1", "231-09", "signes", "Mobitz 2", "single", 5,
    "Onde P bloquée brutalement sans allongement préalable du PR : diagnostic ?",
    ["BAV 2 Mobitz 2"],
    ["Infranodal", "Pacemaker", "Gravité"],
    "BAV",
    "BAV 1 : PR > 200 ms fixe ; Mobitz 1 (Luciani-Wenckebach) : allongement progressif du PR jusqu’à une P bloquée ; Mobitz 2 : P bloquée sans allongement préalable du PR (infranodal, risque de syncope et de mort subite) ; BAV 3 : dissociation complète ; éliminer hyperkaliémie et causes médicamenteuses.",
    PACE, saisie=unique("+BAV 2 Mobitz 2", "BAV 2 Mobitz 1", "BAV du premier degré", "Bloc sino-atrial")))
C(Carte("ekg-q-bav2", "231-09", "etiologies", "Causes réversibles", "single", 5,
    "BAV complet récent : causes réversibles à éliminer avant le stimulateur ?",
    ["Hyperkaliémie et médicaments"],
    ["Ionogramme", "Bêtabloquant", "Digitalique"],
    "Démarche",
    "Avant d’implanter un stimulateur, éliminer une cause réversible de BAV : hyperkaliémie, médicaments bradycardisants (bêtabloquants, inhibiteurs calciques, digitaliques), infarctus inférieur, maladie de Lyme.",
    PACE, saisie=unique("+Hyperkaliémie et médicaments", "Hyperthyroïdie et anémie", "Hypoglycémie et fièvre", "Asthme et allergie")))
C(Carte("ekg-q-jonc1", "231-16", "signes", "Fréquence", "single", 5,
    "Tachycardie jonctionnelle : fréquence habituelle ?",
    ["150 à 250/min"],
    ["Régulière", "QRS fins", "Brutale"],
    "ECG",
    "Tachycardie jonctionnelle (maladie de Bouveret) : début et fin brutaux, régulière, QRS fins, 150 à 250/min ; manœuvres vagales puis adénosine (ou ATP) ; ablation par radiofréquence en cas de récidives.",
    SVT, saisie=unique("+150 à 250/min", "40 à 60/min au repos", "60 à 100/min", "Plus de 400/min")))
C(Carte("ekg-q-jonc2", "231-16", "medicaments", "Adénosine", "single", 5,
    "Tachycardie jonctionnelle résistant aux manœuvres vagales : médicament IV ?",
    ["Adénosine"],
    ["Nœud AV", "Bolus", "Demi-vie courte"],
    "Traitement",
    "Après échec des manœuvres vagales, l’adénosine (ou ATP) en bolus IV rapide bloque transitoirement le nœud atrioventriculaire et réduit la tachycardie jonctionnelle ; ablation si récidives.",
    SVT, saisie=unique("+Adénosine", "Atropine IV", "Adrénaline", "Lidocaïne")))
C(Carte("ekg-q-fv1", "231-20", "signes", "FV et arrêt", "single", 5,
    "Fibrillation ventriculaire : conséquence hémodynamique ?",
    ["Arrêt circulatoire"],
    ["Pouls", "Conscience", "Inefficace"],
    "Clinique",
    "La fibrillation ventriculaire (activité électrique anarchique, oscillations rapides sans QRS identifiable) entraîne un arrêt circulatoire immédiat : RCP et défibrillation la plus précoce possible.",
    VA, saisie=unique("+Arrêt circulatoire", "Hypertension", "Bradycardie", "Malaise vagal")))
C(Carte("ekg-q-fv2", "231-20", "etiologies", "Cause de FV", "single", 5,
    "Fibrillation ventriculaire de l’adulte : cause la plus fréquente ?",
    ["Ischémie myocardique aiguë"],
    ["Coronaire", "Infarctus", "Mort subite"],
    "Étiologie",
    "La FV, première cause de mort subite de l’adulte, est le plus souvent liée à une ischémie myocardique aiguë ; autres causes : cardiomyopathies, canalopathies, dyskaliémies.",
    VA, saisie=unique("+Ischémie myocardique aiguë", "Hyperthyroïdie", "Anémie", "Embolie pulmonaire")))
C(Carte("ekg-q-kal1", "231-22", "signes", "Hyperkaliémie évoluée", "single", 5,
    "Hyperkaliémie : signes ECG après les ondes T amples ?",
    ["Allongement de PR puis QRS larges"],
    ["Conduction", "Sinusoïde", "Gravité"],
    "Évolution",
    "Hyperkaliémie : ondes T amples, pointues, symétriques, puis allongement de PR, disparition de P, élargissement des QRS, aspect sinusoïdal, FV ; hypokaliémie : ondes U, T plates, sous-décalage ST, allongement du QT apparent.",
    CNEC, saisie=unique("+Allongement de PR puis QRS larges", "Ondes U puis T plates", "Sus-décalage de ST diffus", "Onde delta")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("ekg-j-ind1", "231-01", "methodologie", "ECG et QT", "single", 5,
    "Avant un médicament allongeant le QT : examen à réaliser ?",
    ["ECG de référence"],
    ["Torsades", "Repolarisation", "Avant traitement"],
    "Indication",
    "Indications de l’ECG : douleur thoracique, syncope, palpitations, dyspnée, dyskaliémie, intoxication, bilan préopératoire selon le terrain, avant certains traitements allongeant le QT (antiarythmiques, neuroleptiques, macrolides).",
    CNEC, saisie=unique("+ECG de référence", "Échocardiographie", "Holter tensionnel", "Radiographie thoracique")))
C(Carte("ekg-j-ind2", "231-01", "methodologie", "ECG et dyskaliémie", "single", 4,
    "Kaliémie à 6,8 mmol/L : examen immédiat ?",
    ["ECG"],
    ["Retentissement", "Cardiaque", "Gravité"],
    "Indication",
    "Toute dyskaliémie significative impose un ECG immédiat pour apprécier le retentissement cardiaque.",
    CNEC, saisie=unique("+ECG", "Échographie rénale", "Scanner abdominal", "Holter")))
C(Carte("ekg-j-nl1", "231-02", "seuils", "QTc normal", "single", 5,
    "QTc normal chez la femme : limite supérieure ?",
    ["460 ms"],
    ["Bazett", "Repolarisation", "Sexe"],
    "Valeur",
    "ECG normal : rythme sinusal 60-100/min, PR 120-200 ms, QRS < 120 ms, axe entre −30° et +90°, QTc < 440 ms chez l’homme, < 460 ms chez la femme ; vérifier l’identité, l’étalonnage et la vitesse de déroulement.",
    CNEC, saisie=unique("+460 ms", "300 ms", "380 ms", "600 ms")))
C(Carte("ekg-j-nl2", "231-02", "seuils", "Axe normal", "single", 5,
    "ECG de l’adulte : axe électrique normal du QRS ?",
    ["Entre −30° et +90°"],
    ["Frontal", "DI", "aVF"],
    "Valeur",
    "L’axe du QRS normal se situe entre −30° et +90° ; au-delà de −45° : hémibloc antérieur gauche ; au-delà de +110° : hémibloc postérieur gauche ou surcharge droite.",
    CNEC, saisie=unique("+Entre −30° et +90°", "Entre +90° et +180°", "Entre −90° et −30°", "Entre −180° et −90°")))
C(Carte("ekg-j-flu1", "231-15", "signes", "Flutter : conduction", "single", 4,
    "Flutter commun avec conduction 2/1 : fréquence ventriculaire ?",
    ["150/min"],
    ["Rapport", "Régulier", "Tachycardie"],
    "Fréquence",
    "Flutter commun : activité atriale régulière à 300/min en dents de scie négatives en DII, DIII, aVF, sans retour à la ligne de base ; conduction 2/1 → fréquence ventriculaire 150/min.",
    CNEC, saisie=unique("+150/min", "75/min", "300/min", "450/min")))
C(Carte("ekg-j-flu2", "231-15", "signes", "Flutter : ligne de base", "truefalse", 5,
    "ECG du flutter commun : vrai ou faux ?",
    ["Aspect en dents de scie"],
    ["Oreillettes", "Isoélectrique"],
    "ECG",
    "Le flutter commun montre des ondes F régulières en dents de scie, sans retour à la ligne isoélectrique, négatives en DII, DIII, aVF.",
    SVT, saisie=vrai_faux("V Pas de retour à la ligne isoélectrique | Retour à la ligne isoélectrique entre les ondes F",
                          "V Ondes F négatives en DII, DIII, aVF | Ondes F positives en DII, DIII, aVF",
                          "F L’activité atriale est irrégulière | L’activité atriale est régulière")))
C(Carte("ekg-j-bb1", "231-07", "signes", "Bloc bifasciculaire", "single", 6,
    "BBD associé à un hémibloc antérieur gauche : nom ?",
    ["Bloc bifasciculaire"],
    ["Deux branches", "Conduction", "Risque"],
    "Trouble conductif",
    "BBD : QRS ≥ 120 ms, rSR’ en V1 ; BBG : QRS ≥ 120 ms, R exclusif en V6 sans onde q latérale ; hémibloc antérieur gauche : axe < −45° ; postérieur gauche : axe au-delà de +110° ; BBD + hémibloc = bloc bifasciculaire.",
    PACE, saisie=unique("+Bloc bifasciculaire", "BAV du 1er degré isolé", "Bloc alternant", "Bloc sino-atrial du 2e degré")))
C(Carte("ekg-j-bb2", "231-07", "signes", "BBG : onde q", "single", 6,
    "BBG complet : aspect en V6 ?",
    ["R exclusif sans onde q"],
    ["Septum", "Latéral", "Activation"],
    "ECG",
    "Le BBG complet donne un QRS ≥ 120 ms avec onde R exclusive en V6 (sans onde q septale) et QS en V1.",
    PACE, saisie=unique("+R exclusif sans onde q", "rSR’ en V6", "Onde S profonde", "Onde delta")))
C(Carte("ekg-j-ds1", "231-11", "signes", "Bloc sino-atrial", "single", 6,
    "Pause égale à deux cycles sinusaux : diagnostic ?",
    ["Bloc sino-atrial"],
    ["Multiple", "Cycle", "Sinus"],
    "ECG",
    "Dysfonction sinusale : bradycardie sinusale, arrêt sinusal (pause non multiple du cycle), bloc sino-atrial (pause multiple du cycle), syndrome bradycardie-tachycardie (maladie de l’oreillette).",
    PACE, saisie=unique("+Bloc sino-atrial", "Arrêt sinusal prolongé", "BAV 2 Mobitz 1", "Extrasystole bloquée")))
C(Carte("ekg-j-ds2", "231-11", "signes", "Bradycardie-tachycardie", "single", 5,
    "Alternance de FA rapide et de pauses sinusales : syndrome ?",
    ["Bradycardie-tachycardie"],
    ["Maladie de l’oreillette", "Pacemaker", "Alternance"],
    "Syndrome",
    "Le syndrome bradycardie-tachycardie (maladie de l’oreillette) associe tachyarythmies atriales et pauses sinusales, souvent à l’arrêt de la tachycardie.",
    PACE, saisie=unique("+Bradycardie-tachycardie", "Wolff-Parkinson-White", "QT long congénital", "Brugada")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("ekg-h-fa1", "231-14", "signes", "FA : trémulation", "truefalse", 5,
    "ECG de fibrillation atriale : vrai ou faux ?",
    ["Trémulation de la ligne de base"],
    ["Ondes f", "Irrégularité"],
    "ECG",
    "FA : absence d’onde P remplacée par une trémulation (ondes f), RR irréguliers, QRS fins sauf bloc de branche ou préexcitation. Diagnostic posé sur un ECG (12 dérivations ou tracé ≥ 30 s).",
    FA, saisie=vrai_faux("V Les QRS sont fins en l’absence de bloc | Les QRS sont larges en l’absence de bloc",
                          "V Un tracé de 30 secondes suffit au diagnostic | Un tracé de 30 secondes ne suffit pas au diagnostic",
                          "F Les intervalles RR sont réguliers | Les intervalles RR sont irréguliers")))
C(Carte("ekg-h-esv1", "231-18", "signes", "ESV : repos compensateur", "single", 5,
    "Extrasystole ventriculaire : pause qui la suit ?",
    ["Repos compensateur complet"],
    ["QRS large", "Prématuré"],
    "ECG",
    "ESV : QRS prématuré large, non précédé d’une onde P, suivi d’un repos compensateur complet. ESA : onde P prématurée de morphologie différente, QRS fin, repos non compensateur. Rechercher une cardiopathie et une dyskaliémie si ESV nombreuses.",
    CNEC, saisie=unique("+Repos compensateur complet", "Pause non compensatrice courte", "Pause brève non mesurable", "Pause suivie d’une onde P rétrograde")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("ekg-d-sca1", "231-25", "signes", "Sus-décalage ST", "single", 4,
    "STEMI chez l’homme de {42-70} ans : seuil de sus-décalage en V2-V3 ?",
    ["≥ 2 mm"],
    ["Point J", "Contiguës"],
    "Seuil",
    "STEMI : sus-décalage du point J dans ≥ 2 dérivations contiguës : ≥ 1 mm hors V2-V3 ; en V2-V3 ≥ 2 mm chez l’homme ≥ 40 ans, ≥ 2,5 mm avant 40 ans, ≥ 1,5 mm chez la femme. Miroir (sous-décalage en V1-V3 dans l’infarctus postérieur). Un BBG présumé nouveau a la même valeur. Sans sus-décalage : doser la troponine (SCA ST−).",
    SCA, saisie=unique("+≥ 2 mm", "≥ 0,5 mm", "≥ 5 mm", "≥ 1 mm")))
C(Carte("ekg-d-sca2", "231-25", "signes", "Infarctus postérieur", "single", 5,
    "Sous-décalage ST en V1-V3 avec grande onde R : diagnostic à évoquer ?",
    ["Infarctus postérieur"],
    ["Miroir", "V7-V9"],
    "Territoire",
    "Un sous-décalage en V1-V3 peut être le miroir d’un infarctus postérieur : enregistrer V7-V9.",
    SCA, saisie=unique("+Infarctus postérieur", "Péricardite aiguë", "Hypokaliémie", "Repolarisation précoce")))
C(Carte("ekg-d-tsv1", "231-13", "signes", "Tachycardie sinusale", "single", 4,
    "Tachycardie sinusale de l’adulte au repos : fréquence habituelle ?",
    ["Rarement > 150/min"],
    ["Onde P", "Progressive"],
    "Fréquence",
    "Tachycardie sinusale : ondes P sinusales avant chaque QRS, rarement > 150/min au repos, début et fin progressifs, cause (fièvre, anémie, hypovolémie…). Les manœuvres vagales ou l’adénosine ralentissent la conduction nodale : elles réduisent une tachycardie jonctionnelle et démasquent les ondes F du flutter.",
    CNEC, saisie=unique("+Rarement > 150/min", "Habituellement > 220/min", "Stable à 300/min", "Variable, > 250/min")))
C(Carte("ekg-d-tsv2", "231-13", "signes", "Manœuvre vagale", "single", 5,
    "Tachycardie régulière à 150/min : effet des manœuvres vagales sur un flutter ?",
    ["Démasque les ondes F"],
    ["Ralentissement", "Conduction nodale"],
    "Effet",
    "Les manœuvres vagales ou l’adénosine ralentissent la conduction nodale : elles réduisent une tachycardie jonctionnelle et démasquent l’activité auriculaire d’un flutter.",
    CNEC, saisie=unique("+Démasque les ondes F", "Réduit l’arythmie", "Élargit les QRS", "Accélère l’arythmie")))
C(Carte("ekg-d-tsv3", "231-13", "prises-en-charge", "Adénosine", "single", 5,
    "Tachycardie jonctionnelle : médicament qui la réduit ?",
    ["Adénosine"],
    ["Nœud AV", "Bolus"],
    "Molécule",
    "L’adénosine bloque transitoirement le nœud auriculo-ventriculaire et réduit les tachycardies jonctionnelles.",
    CNEC, saisie=unique("+Adénosine", "Atropine", "Isoprénaline", "Dobutamine")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("ekg-m-vag1", "231-17", "prises-en-charge", "Manœuvres vagales", "truefalse", 4,
    "Manœuvres vagales : vrai ou faux ?",
    ["Évaluer"],
    ["Valsalva", "Sinus carotidien"],
    "Rythme",
    "Les manœuvres vagales réduisent les tachycardies jonctionnelles (réentrée nodale) ; Valsalva modifié (jambes surélevées) plus efficace ; massage sinocarotidien unilatéral après auscultation des carotides ; dans un flutter elles ralentissent transitoirement et démasquent les ondes F sans réduire.",
    SVT, saisie=vrai_faux("V Valsalva modifié : jambes surélevées après l’effort | Valsalva modifié : patient debout après l’effort", "V Flutter : ralentissement transitoire démasquant les ondes F | Flutter : réduction durable en rythme sinusal", "V Massage carotidien précédé d’une auscultation des carotides | Massage carotidien sans auscultation préalable des carotides", "V Tachycardie jonctionnelle : réduction possible | Tachycardie jonctionnelle : effet limité au ralentissement")))
C(Carte("ekg-m-per1", "231-24", "signes", "Péricardite : évolution ECG", "order", 5,
    "Péricardite : ordonner les stades ECG",
    ["Ordonner"],
    ["Holzapfel", "Évolution"],
    "Stades",
    "Stades : I sus-décalage ST concave diffus sans miroir avec sous-décalage PQ ; II retour de ST à la ligne de base ; III négativation des T ; IV normalisation. Microvoltage si épanchement abondant.",
    PERI, saisie=ordre("Sus-décalage ST diffus", "Retour de ST à la ligne de base", "Négativation des ondes T", "Normalisation")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("ekg-r-bbd1", "231-08", "signes", "Blocs incomplets et fonctionnels", "truefalse", 5,
    "Blocs de branche : vrai ou faux ?",
    ["Évaluer"],
    ["Fréquence", "Jeune"],
    "ECG",
    "Le bloc incomplet droit (QRS < 120 ms, rSr’ en V1) est fréquent et banal chez le sujet jeune ; un bloc fonctionnel (aberration de conduction) n’apparaît qu’à fréquence rapide.",
    CNEC, saisie=vrai_faux("V Bloc incomplet droit banal chez le jeune | Bloc incomplet droit pathologique chez le jeune", "V Bloc fonctionnel à fréquence rapide | Bloc fonctionnel à fréquence lente", "V Bloc incomplet : QRS < 120 ms | Bloc incomplet : QRS ≥ 120 ms")))
C(Carte("ekg-r-sin1", "231-12", "etiologies", "Dysfonction sinusale extrinsèque", "multiple", 4,
    "Causes extrinsèques de dysfonction sinusale ?",
    ["Bêtabloquants", "Inhibiteurs calciques bradycardisants", "Hyperkaliémie", "Hypothyroïdie"],
    ["Iatrogène", "Réversible"],
    "Mécanismes",
    "Dysfonction sinusale intrinsèque (dégénérative, maladie de l’oreillette) ou extrinsèque : médicaments (bêtabloquants, inhibiteurs calciques bradycardisants, digitaliques, antiarythmiques), hyperkaliémie, hypothyroïdie, hypothermie, ischémie, hypertonie vagale.",
    PACE, saisie=multiple("+Bêtabloquants", "+Inhibiteurs calciques bradycardisants", "+Hyperkaliémie", "+Hypothyroïdie", "Hyperthyroïdie", "Fièvre")))
C(Carte("ekg-r-pace1", "231-27", "signes", "Stimulation cardiaque à l’ECG", "match", 5,
    "Associer aspect ECG et mode de stimulation",
    ["Associer"],
    ["Spike", "Délai AV"],
    "Électroentraînement",
    "Stimulation atriale : spike suivi d’une onde P ; ventriculaire : spike suivi d’un QRS large (aspect de bloc gauche si sonde dans le VD) ; séquentielle : deux spikes séparés du délai AV programmé.",
    PACE, saisie=appariement(("Spike puis onde P", "Atriale"), ("Spike puis QRS large", "Ventriculaire"), ("Deux spikes", "Séquentielle"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("ekg-t-hya1", "231-04", "signes", "Hypertrophies atriales", "match", 4,
    "ECG : hypertrophie atriale ?",
    ["Appariement"],
    ["Onde P", "V1"],
    "ECG",
    "Hypertrophie atriale droite : P ample > 2,5 mm en DII, pointue. Hypertrophie atriale gauche : P large > 120 ms, bifide en DII, partie négative profonde en V1.",
    CNEC, saisie=appariement(("P > 2,5 mm en DII", "Atriale droite"), ("P bifide > 120 ms", "Atriale gauche"), ("P ample et large", "Biatriale"))))
C(Carte("ekg-t-bav1", "231-10", "signes", "FA lente régulière", "single", 5,
    "FA avec réponse ventriculaire lente et régulière : évoquer ?",
    ["BAV complet"],
    ["Digitalique", "Échappement"],
    "ECG",
    "En FA, la réponse ventriculaire est irrégulière ; une fréquence lente et régulière traduit un BAV complet avec rythme d’échappement : penser au surdosage digitalique ou aux traitements bradycardisants.",
    CNEC, saisie=unique("+BAV complet", "Flutter atrial 2/1", "Tachycardie sinusale", "Extrasystoles")))
C(Carte("ekg-t-bav2", "231-10", "etiologies", "BAV sous digitaliques", "multiple", 5,
    "FA régularisée lente : causes à rechercher ?",
    ["Surdosage digitalique", "Bêta-bloquant", "Hyperkaliémie"],
    ["Bradycardisant", "Régulière"],
    "ECG",
    "FA lente régulière = BAV complet : surdosage digitalique, bêta-bloquants, inhibiteurs calciques bradycardisants, hyperkaliémie, dégénérescence du tissu de conduction.",
    CNEC, saisie=multiple("+Surdosage digitalique", "+Bêta-bloquant", "+Hyperkaliémie", "Hyperthyroïdie", "Fièvre")))
C(Carte("ekg-t-wpw1", "231-26", "signes", "Wolff-Parkinson-White", "multiple", 4,
    "Wolff-Parkinson-White : signes ECG ?",
    ["PR < 120 ms", "Onde delta", "QRS élargi"],
    ["Repolarisation", "Accessoire"],
    "ECG",
    "Pré-excitation : PR court < 120 ms, onde delta, QRS élargis, troubles secondaires de la repolarisation. Une FA pré-excitée peut dégénérer en FV : éviter les ralentisseurs nodaux (digitaliques, vérapamil, adénosine) ; ablation de la voie accessoire.",
    SVT, saisie=multiple("+PR < 120 ms", "+Onde delta", "+QRS élargi", "PR > 200 ms", "Onde J d’Osborn")))
C(Carte("ekg-t-wpw2", "231-26", "medicaments", "FA pré-excitée", "single", 5,
    "FA pré-excitée : classe à éviter ?",
    ["Ralentisseurs nodaux"],
    ["Fibrillation ventriculaire", "Accessoire"],
    "Traitement",
    "Une FA pré-excitée peut dégénérer en FV : éviter les ralentisseurs nodaux (digitaliques, vérapamil, diltiazem, adénosine) ; choc électrique si instable, sinon flécaïnide ou ibutilide.",
    SVT, saisie=unique("+Ralentisseurs nodaux", "Choc électrique", "Flécaïnide", "Anticoagulants")))
C(Carte("ekg-t-hol1", "231-28", "imagerie", "Holter et monitoring", "match", 4,
    "Symptômes rythmiques : enregistrement adapté ?",
    ["Appariement"],
    ["Symptômes", "Rythme"],
    "Examens",
    "Holter ECG 24 à 72 h : symptômes quotidiens (palpitations, lipothymies). Holter longue durée ou patch (7-30 jours) : symptômes hebdomadaires. Moniteur implantable : syncopes rares inexpliquées.",
    CNEC, saisie=appariement(("Palpitations quotidiennes", "Holter 24 à 72 h"), ("Symptômes hebdomadaires", "Holter longue durée"), ("Syncopes rares", "Moniteur implantable"))))

# --- couverture 2026-12 (vague 23) ---
C(Carte("ekg-p-hvg1", "231-06", "scores", "HVG à l’ECG", "truefalse", 3,
    "HVG électrique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["ECG", "Ventricule"],
    "Critères",
    "L’HVG traduit surtout une surcharge de pression du ventricule gauche (HTA, rétrécissement aortique) ; critères de voltage : indice de Sokolow-Lyon, indice de Cornell ; troubles de repolarisation secondaires ; sensibilité faible de l’ECG, l’échocardiographie confirme.",
    CNEC, saisie=vrai_faux("V Sensibilité faible de l’ECG | Sensibilité excellente de l’ECG", "V Surtout surcharge de pression | Surtout surcharge du ventricule droit", "V Échocardiographie pour confirmer | ECG suffisant pour confirmer")))
C(Carte("ekg-p-fv1", "231-20", "signes", "Fibrillation ventriculaire", "unique", 3,
    "ECG : oscillations rapides anarchiques sans QRS identifiable ?",
    ["Fibrillation ventriculaire"],
    ["ECG", "Arrêt cardiaque"],
    "Diagnostic",
    "Fibrillation ventriculaire : activité électrique anarchique sans QRS identifiable, première cause de mort subite de l’adulte ; réanimation cardiopulmonaire, massage et défibrillation la plus précoce possible.",
    VA, saisie=unique("+Fibrillation ventriculaire", "Fibrillation atriale rapide", "Flutter atrial 2/1", "Torsade de pointes")))
C(Carte("ekg-p-fv2", "231-20", "prises-en-charge", "Prise en charge de la FV", "order", 3,
    "Fibrillation ventriculaire : ordonnez les gestes.",
    ["Appel et massage cardiaque", "Défibrillation précoce", "Reprise immédiate du massage"],
    ["ECG", "Réanimation"],
    "Réanimation",
    "Reconnaître l’arrêt, appeler, débuter le massage cardiaque ; défibrillation la plus précoce possible ; reprise immédiate du massage pour 2 minutes avant nouvelle analyse.",
    VA, saisie=ordre("Appel et massage cardiaque", "Défibrillation précoce", "Reprise immédiate du massage")))
C(Carte("ekg-p-jon1", "231-16", "medicaments", "Tachycardie jonctionnelle : réduction", "order", 3,
    "Maladie de Bouveret : ordonnez la réduction.",
    ["Manœuvre de Valsalva modifiée", "Adénosine IV en bolus rapide", "Ablation si récidives"],
    ["ECG", "Nœud atrioventriculaire"],
    "Traitement",
    "Tachycardie jonctionnelle (maladie de Bouveret, P rétrogrades souvent invisibles) : manœuvres vagales (Valsalva modifiée), puis adénosine en bolus IV rapide qui bloque transitoirement le nœud atrioventriculaire ; ablation par radiofréquence en cas de récidives.",
    SVT, saisie=ordre("Manœuvre de Valsalva modifiée", "Adénosine IV en bolus rapide", "Ablation si récidives")))
C(Carte("ekg-p-qt1", "231-23", "etiologies", "QT long", "multiple", 3,
    "QT long acquis : causes ?",
    ["Hypokaliémie", "Hypomagnésémie", "Antiarythmiques de classe Ia"],
    ["ECG", "Repolarisation"],
    "Étiologies",
    "Causes acquises : hypokaliémie, hypomagnésémie, hypocalcémie, antiarythmiques de classe Ia et III, macrolides, neuroleptiques ; correction de la kaliémie. Un QT long sans cause acquise chez un sujet jeune avec syncope d’effort ou antécédent familial de mort subite évoque un QT long congénital (enquête familiale).",
    UDMI, saisie=multiple("+Hypokaliémie", "+Hypomagnésémie", "+Antiarythmiques de classe Ia", "Hypercalcémie", "Hyperthyroïdie")))
C(Carte("ekg-p-qt2", "231-23", "maladies", "QT long congénital", "unique", 4,
    "Sujet jeune, syncope d’effort, QT long sans cause : diagnostic ?",
    ["QT long congénital"],
    ["ECG", "Famille"],
    "Diagnostic",
    "Un QT long sans cause acquise chez un sujet jeune avec syncope d’effort ou antécédent familial de mort subite évoque un QT long congénital : enquête familiale, bêtabloquant.",
    UDMI, saisie=unique("+QT long congénital", "Syndrome de Wolff-Parkinson-White", "Syncope vasovagale", "Cardiomyopathie dilatée")))

# --- couverture 2026-12 (vague 24) ---

# --- couverture 2026-12 (vague 25) ---
C(Carte("ekg-q2-esv1", "231-18", "signes", "Extrasystole ventriculaire", "multiple", 2,
    "ECG : critères d’une extrasystole ventriculaire ?",
    ["QRS large > 120 ms", "QRS prématuré", "Non précédé d’onde P", "Repos compensateur"],
    ["Ventricule", "Tracé"],
    "ESV",
    "ESV : complexe QRS prématuré, large (> 120 ms), non précédé d’onde P, suivi d’un repos compensateur. Rechercher une cardiopathie, une dyskaliémie si ESV nombreuses. ESA : onde P prématurée de morphologie différente, QRS fin.",
    CNEC, saisie=multiple("+QRS large > 120 ms", "+QRS prématuré", "+Non précédé d’onde P", "+Repos compensateur", "Onde P prématurée anormale", "PR court avec onde delta")))
C(Carte("ekg-q2-tv1", "231-19", "signes", "Tachycardie ventriculaire", "truefalse", 3,
    "Tachycardie à QRS larges : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ventricule", "Tracé"],
    "TV",
    "Tachycardie régulière à QRS larges (≥ 120 ms) = TV jusqu’à preuve du contraire, surtout sur cardiopathie. Arguments forts : dissociation atrioventriculaire, complexes de capture et de fusion, concordance des QRS précordiaux (tous positifs ou tous négatifs de V1 à V6).",
    VA, saisie=vrai_faux("V Dissociation AV : argument de TV | Dissociation AV : argument de TSV", "V QRS larges : TV par défaut | QRS larges : TSV par défaut", "V Concordance précordiale : TV | Concordance précordiale : bloc de branche")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("ekg-r2-bav1", "231-09", "signes", "BAV : identifier", "match", 3,
    "Associer chaque type de BAV à son aspect ECG.",
    ["Appariement"],
    ["Conduction", "Tracé"],
    "BAV",
    "BAV 1 : PR > 200 ms, toutes les P conduites. BAV 2 Mobitz 1 (Luciani-Wenckebach) : allongement progressif du PR jusqu’à une P bloquée. Mobitz 2 : P bloquée sans allongement préalable. BAV 3 : dissociation atrioventriculaire complète. Éliminer une cause réversible (bêtabloquants, inhibiteurs calciques, hyperkaliémie, infarctus inférieur) ; risque de syncope et de mort subite.",
    CNEC, saisie=appariement(("BAV 1", "PR > 200 ms"), ("Mobitz 1", "Allongement progressif du PR"), ("Mobitz 2", "P bloquée inopinée"), ("BAV 3", "Dissociation complète"))))
C(Carte("ekg-r2-kal1", "231-22", "signes", "ECG des dyskaliémies", "multiple", 3,
    "Signes ECG d’une hyperkaliémie ?",
    ["Ondes T amples et pointues", "Élargissement du QRS", "Bradycardie", "Aspect sinusoïdal"],
    ["Potassium", "Tracé"],
    "Dyskaliémie",
    "Hyperkaliémie : ondes T amples, pointues et symétriques, puis allongement du PR, disparition de l’onde P, élargissement du QRS, bradycardie, aspect sinusoïdal, fibrillation ventriculaire. Hypokaliémie : sous-décalage ST, ondes T aplaties, onde U, allongement du QT, torsades de pointes.",
    UDMI, saisie=multiple("+Ondes T amples et pointues", "+Élargissement du QRS", "+Bradycardie", "+Aspect sinusoïdal", "Onde U", "Sous-décalage ST")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("ekg-s2-blc1", "231-07", "signes", "Blocs de branche et hémiblocs", "match", 3,
    "Associer chaque trouble de conduction à son critère ECG.",
    ["Appariement"],
    ["Conduction", "Tracé"],
    "Blocs",
    "Bloc de branche complet : QRS ≥ 120 ms ; droit : rSR’ en V1 ; gauche : QRS exclusivement positifs en V6, aspect QS ou rS en V1. Hémibloc antérieur gauche : axe au-delà de -45°. Hémibloc postérieur gauche : axe au-delà de +110°. Bloc bifasciculaire : BBD + hémibloc.",
    CNEC, saisie=appariement(("Hémibloc antérieur gauche", "Axe au-delà de -45°"), ("Hémibloc postérieur gauche", "Axe au-delà de +110°"), ("Bloc de branche droit", "rSR’ en V1"))))
C(Carte("ekg-s2-fa1", "231-14", "signes", "FA à l’ECG", "truefalse", 2,
    "FA : RR, ondes P et QRS larges, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rythme", "Tracé"],
    "FA",
    "Fibrillation atriale : absence d’onde P, trémulation de la ligne de base (ondes f), intervalles RR irrégulièrement irréguliers (arythmie complète), QRS fins sauf bloc de branche, aberration ou préexcitation (QRS larges très rapides). Diagnostic sur ECG 12 dérivations ou tracé d’au moins 30 secondes.",
    FA, saisie=vrai_faux("V RR irrégulièrement irréguliers | RR parfaitement réguliers", "V Absence d’onde P | Ondes P avant chaque QRS", "V QRS larges si préexcitation | QRS larges exclus en FA")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("ekg-u2-st1", "231-25", "seuils", "Sus-décalage du segment ST", "match", 3,
    "Associer chaque situation à son seuil de sus-décalage du point J.",
    ["Appariement"],
    ["Électrocardiogramme", "Infarctus"],
    "Critères",
    "SCA avec sus-décalage : sus-décalage du point J dans ≥ 2 dérivations contiguës, ≥ 2 mm chez l’homme ≥ 40 ans (≥ 2,5 mm avant 40 ans) en V2-V3, ≥ 1,5 mm chez la femme en V2-V3, ≥ 1 mm hors V2-V3. Un BBG présumé nouveau a la même valeur. Sans sus-décalage : sous-décalage, des T négatives, ou ECG normal : doser la troponine.",
    SCA, saisie=appariement(("Femme en V2-V3", "≥ 1,5 mm"), ("Homme de 50 ans en V2-V3", "≥ 2 mm"), ("Hors V2-V3", "≥ 1 mm"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("ekg-w2-tdp1", "231-21", "medicaments", "Torsades de pointes", "truefalse", 3,
    "Torsades de pointes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["QT long", "Rythme"],
    "Traitement",
    "Torsades de pointes : TV polymorphe à QRS dont l’axe tourne autour de la ligne de base, sur QT long, souvent spontanément résolutive mais risque de FV. Traitement : sulfate de magnésium IV, correction de l’hypokaliémie, arrêt des médicaments allongeant le QT, accélération de la fréquence (isoprénaline, entraînement électrosystolique). Choc électrique si FV.",
    VA, saisie=vrai_faux("V Sulfate de magnésium IV | Amiodarone IV en première intention", "V Accélérer la fréquence cardiaque | Ralentir la fréquence par bêtabloquant", "V Survient sur QT long | Survient sur QT court")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("ekg-x2-hyp1", "231-04", "signes", "Hypertrophies atriales à l’ECG", "match", 2,
    "Associer chaque hypertrophie à son signe ECG.",
    ["Appariement"],
    ["ECG", "Oreillette"],
    "Onde P",
    "Hypertrophie atriale gauche : P large (> 120 ms) bifide en DII, partie négative profonde en V1. Hypertrophie atriale droite : P ample (> 2,5 mm) en DII. Hypertrophie ventriculaire gauche : indice de Sokolow-Lyon (SV1 + RV5) > 35 mm.",
    CNEC, saisie=appariement(("Atriale gauche", "P large et bifide"), ("Atriale droite", "P ample en DII"), ("Ventriculaire gauche", "Sokolow supérieur à 35 mm"))))
C(Carte("ekg-x2-wpw1", "231-26", "signes", "Wolff-Parkinson-White", "truefalse", 2,
    "Wolff-Parkinson-White : vrai ou faux ?",
    ["Vrai/Faux"],
    ["ECG", "Pré-excitation"],
    "Voie accessoire",
    "WPW : PR court, onde delta, QRS élargi, troubles secondaires de la repolarisation. Une FA pré-excitée peut dégénérer en FV : choc électrique si instable, sinon flécaïnide ; éviter les bradycardisants nodaux. Traitement définitif : ablation de la voie accessoire.",
    SVT, saisie=vrai_faux("V PR court | PR long", "V FA pré-excitée : flécaïnide si stable | FA pré-excitée : vérapamil", "V Ablation de la voie accessoire | Stimulateur cardiaque")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("ekg-z2-jon1", "231-16", "signes", "ECG de la tachycardie jonctionnelle", "truefalse", 2,
    "Tachycardie jonctionnelle (Bouveret) : ECG, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Palpitations", "Rythme"],
    "ECG",
    "Maladie de Bouveret : tachycardie régulière à QRS fins, 150-250/min, début et fin brutaux ; ondes P rétrogrades souvent invisibles ou juste après le QRS ; manœuvres vagales puis adénosine IV qui réduit la tachycardie jonctionnelle.",
    CNEC, saisie=vrai_faux("V QRS fins | QRS larges de routine", "V Ondes P souvent invisibles | Ondes P sinusales avant chaque QRS", "V Rythme régulier | Rythme irrégulier")))
C(Carte("ekg-z2-fv1", "231-20", "prises-en-charge", "Après un choc électrique", "unique", 2,
    "FV choquée : que faire immédiatement après le choc ?",
    ["Reprendre le massage 2 minutes"],
    ["Arrêt", "Défibrillation"],
    "Séquence",
    "Fibrillation ventriculaire : première cause de mort subite de l’adulte ; réanimation cardiopulmonaire, défibrillation, puis reprise immédiate du massage pour 2 minutes avant nouvelle analyse du rythme.",
    VA, saisie=unique("+Reprendre le massage 2 minutes", "Vérifier le pouls 1 minute", "Analyser à nouveau le rythme sans attendre", "Attendre le retour du pouls")))
C(Carte("ekg-z2-ind1", "231-01", "seuils", "Délai de l’ECG dans la douleur thoracique", "unique", 1,
    "Douleur thoracique : délai pour réaliser l’ECG ?",
    ["Dans les 10 minutes"],
    ["Électrocardiogramme", "Douleur"],
    "Délai",
    "ECG sans délai : douleur thoracique (dans les 10 minutes suivant le premier contact médical), syncope, palpitations, dyspnée, dyskaliémie significative ; avant certains traitements allongeant le QT ; bilan préopératoire selon le terrain.",
    SCA, saisie=unique("+Dans les 10 minutes", "Dans les 2 heures", "Sous 24 heures", "Après le premier dosage de troponine")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("ekg-a3-esv1", "231-18", "biologie", "ESV nombreuses : bilan", "multiple", 2,
    "Extrasystoles ventriculaires nombreuses : que rechercher ?",
    ["Dyskaliémie", "Cardiopathie sous-jacente", "Hyperthyroïdie"],
    ["ECG", "Prématuré"],
    "Bilan",
    "Extrasystoles : ESA (P prématurée, QRS fin), ESV (QRS large prématuré sans P, repos compensateur complet). Rechercher cardiopathie (échocardiographie), dyskaliémie si ESV nombreuses, excitants, hyperthyroïdie.",
    CNEC, saisie=multiple("+Dyskaliémie", "+Cardiopathie sous-jacente", "+Hyperthyroïdie", "Carence en vitamine B12", "Hypertriglycéridémie")))
C(Carte("ekg-a3-qt1", "231-23", "medicaments", "QT long : médicaments", "multiple", 2,
    "Médicaments allongeant le QT ?",
    ["Fluoroquinolones", "Macrolides", "Méthadone"],
    ["Torsades", "Repolarisation"],
    "Médicaments",
    "Causes acquises de QT long : hypokaliémie, hypocalcémie, hypomagnésémie, bradycardie, médicaments (antiarythmiques classe Ia et III, macrolides, fluoroquinolones, antipsychotiques, méthadone, hydroxychloroquine, ondansétron). QTc > 500 ms : risque majeur de torsades ; correction de la kaliémie. Sujet jeune, syncope d’effort ou antécédent familial de mort subite : QT long congénital, enquête familiale.",
    VA, saisie=multiple("+Fluoroquinolones", "+Macrolides", "+Méthadone", "Amoxicilline", "Paracétamol")))
C(Carte("ekg-a3-axe1", "231-02", "signes", "Hémibloc antérieur gauche", "unique", 3,
    "Axe du QRS au-delà de −45° : diagnostic ?",
    ["Hémibloc antérieur gauche"],
    ["ECG", "Axe"],
    "Diagnostic",
    "Lecture systématique : identité, étalonnage, vitesse de déroulement, rythme, fréquence, axe (normal entre −30° et +90°), P, PR (120-200 ms), QRS (< 120 ms), ST-T, QTc (< 440 ms chez l’homme, < 460 ms chez la femme). Axe au-delà de −45° : hémibloc antérieur gauche.",
    CNEC, saisie=unique("+Hémibloc antérieur gauche", "Hémibloc postérieur gauche", "Hypertrophie ventriculaire droite", "Bloc de branche droit isolé")))
C(Carte("ekg-a3-bav1", "231-09", "etiologies", "BAV : causes réversibles", "multiple", 2,
    "BAV : causes réversibles à éliminer ?",
    ["Hyperkaliémie", "Infarctus inférieur", "Inhibiteurs calciques"],
    ["Conduction", "Bloc"],
    "Causes",
    "BAV : 1er degré (PR > 200 ms fixe), 2e degré Luciani-Wenckebach ou Mobitz 2, 3e degré (dissociation complète). Éliminer une cause réversible : hyperkaliémie, médicaments bradycardisants (bêtabloquants, inhibiteurs calciques, digoxine, amiodarone), infarctus inférieur, maladie de Lyme. Risque de syncope et de mort subite : stimulateur si persistant.",
    PACE, saisie=multiple("+Hyperkaliémie", "+Infarctus inférieur", "+Inhibiteurs calciques", "Hypokaliémie modérée", "Anémie ferriprive")))
C(Carte("ekg-a3-flu1", "231-15", "signes", "Flutter : dérivations", "unique", 2,
    "Flutter commun : dérivations montrant le mieux les dents de scie ?",
    ["DII, DIII, aVF"],
    ["Oreillettes", "ECG"],
    "Dérivations",
    "Flutter commun : activité atriale régulière en dents de scie, négative en DII, DIII, aVF, à environ 300/min ; conduction 2/1 : fréquence ventriculaire 150/min ; toute tachycardie régulière à 150/min doit faire chercher un flutter.",
    CNEC, saisie=unique("+DII, DIII, aVF", "DI et aVL", "V5 et V6", "aVR, en positif franc")))
C(Carte("ekg-a3-tv1", "231-19", "signes", "TV : concordance précordiale", "truefalse", 3,
    "QRS larges, arguments pour une TV : vrai ou faux ?",
    ["Vrai/Faux"],
    ["ECG", "Tachycardie"],
    "Arguments",
    "Arguments pour une TV : dissociation atrioventriculaire, complexes de capture ou de fusion, QRS très larges, concordance des QRS précordiaux (tous positifs ou tous négatifs de V1 à V6) ; surtout sur cardiopathie ; une tachycardie à QRS larges mal caractérisée est considérée comme une TV.",
    VA, saisie=vrai_faux("V Dissociation AV : argument fort pour une TV | Dissociation AV : argument pour une TSV", "V Concordance précordiale : TV | Concordance précordiale : bloc de branche", "V Doute : traiter comme une TV | Doute : traiter comme une TSV")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("ekg-b3-corn1", "231-06", "seuils", "Indice de Cornell : femme", "unique", 3,
    "Indice de Cornell : seuil d’HVG chez la femme ?",
    ["> 20 mm"],
    ["ECG", "HVG"],
    "Femme",
    "HVG électrique : critères de voltage, indice de Sokolow-Lyon (SV1 + RV5 ou RV6 > 35 mm), indice de Cornell (RaVL + SV3 > 28 mm chez l’homme, > 20 mm chez la femme) ; troubles de repolarisation secondaires (onde T négative asymétrique en latéral) ; surcharge de pression (HTA, rétrécissement aortique) ou cardiomyopathie hypertrophique.",
    CNEC, saisie=unique("+> 20 mm", "> 28 mm", "> 35 mm", "> 45 mm")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("ekg-c3-sino1", "231-11", "signes", "Dysfonction sinusale : ECG", "multiple", 2,
    "Maladie de l’oreillette : aspects ECG ?",
    ["Bloc sino-atrial", "Arrêt sinusal", "Syndrome bradycardie-tachycardie"],
    ["ECG", "Rythme"],
    "Aspects",
    "Dysfonction sinusale (maladie de l’oreillette) : bradycardie sinusale inappropriée, blocs sino-atriaux (pause multiple du cycle, souvent deux fois), arrêt sinusal (pause non multiple), syndrome bradycardie-tachycardie (alternance de FA ou flutter rapide et de pauses) ; diagnostic par ECG et Holter.",
    PACE, saisie=multiple("+Bloc sino-atrial", "+Arrêt sinusal", "+Syndrome bradycardie-tachycardie", "Bloc de branche droit", "Onde delta")))
C(Carte("ekg-c3-ado1", "231-13", "medicaments", "Adénosine : mécanisme", "unique", 2,
    "Adénosine dans une tachycardie régulière : mécanisme d’action ?",
    ["Bloc transitoire du nœud AV"],
    ["ECG", "Tachycardie"],
    "Mécanisme",
    "Tachycardie régulière à QRS fins : sinusale (début et fin progressifs, P normales, cause : fièvre, hypovolémie…, rarement > 150/min au repos) ; jonctionnelle (début et fin brutaux) ; flutter (150/min) ; les manœuvres vagales et l’adénosine ralentissent la conduction nodale : elles réduisent une tachycardie jonctionnelle et démasquent un flutter ; l’adénosine bloque transitoirement le nœud auriculo-ventriculaire.",
    SVT, saisie=unique("+Bloc transitoire du nœud AV", "Blocage des canaux sodiques ventriculaires", "Stimulation bêta-adrénergique", "Allongement du QT durable")))
C(Carte("ekg-c3-fapre1", "231-14", "signes", "FA : QRS larges", "unique", 3,
    "FA à QRS larges très rapides et irréguliers : diagnostic à évoquer ?",
    ["FA pré-excitée"],
    ["ECG", "Voie accessoire"],
    "Diagnostic",
    "Fibrillation atriale : absence d’onde P, trémulation de la ligne de base (ondes f), RR irréguliers (arythmie complète) ; QRS fins sauf bloc de branche ou pré-excitation (FA pré-excitée : QRS larges très rapides, irréguliers, d’aspect variable, risque de fibrillation ventriculaire).",
    FA, saisie=unique("+FA pré-excitée", "Tachycardie sinusale", "Flutter atrial 2/1", "Tachycardie jonctionnelle")))
C(Carte("ekg-c3-hvd1", "231-05", "signes", "HVD : causes", "multiple", 3,
    "Hypertrophie ventriculaire droite : causes ?",
    ["Hypertension pulmonaire", "Rétrécissement mitral", "Sténose pulmonaire"],
    ["ECG", "Cœur droit"],
    "Causes",
    "HVD à l’ECG : déviation axiale droite, R > S en V1, S profond en V5-V6, troubles de repolarisation en V1-V3, hypertrophie atriale droite ; causes : hypertension pulmonaire (BPCO, embolie pulmonaire chronique, HTAP), rétrécissement mitral, cardiopathies congénitales (sténose pulmonaire, Fallot).",
    CNEC, saisie=multiple("+Hypertension pulmonaire", "+Rétrécissement mitral", "+Sténose pulmonaire", "Rétrécissement aortique", "Hypertension artérielle systémique")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("ekg-d3-hypok1", "231-22", "signes", "Hypokaliémie : ECG", "multiple", 2,
    "Hypokaliémie : signes ECG ?",
    ["Onde U", "Onde T aplatie", "Sous-décalage ST"],
    ["ECG", "Potassium"],
    "Signes",
    "Signes ECG de l’hypokaliémie : sous-décalage du segment ST, onde T aplatie ou négative, onde U visible (> 1 mm), allongement de l’intervalle QU, troubles du rythme (extrasystoles, torsades de pointes, surtout sous digitaliques) ; hyperkaliémie : T amples et pointues, allongement de PR, QRS larges, BAV, rythme sinusoïdal.",
    CNEC, saisie=multiple("+Onde U", "+Onde T aplatie", "+Sous-décalage ST", "Onde T ample et pointue", "QRS larges sinusoïdaux")))
C(Carte("ekg-d3-post1", "231-25", "imagerie", "Infarctus postérieur", "multiple", 3,
    "Infarctus postérieur : signes ECG ?",
    ["Sous-décalage ST en V1-V3", "Sus-décalage ST en V7-V9", "Grande onde R en V1-V2"],
    ["ECG", "Coronaire"],
    "Signes",
    "Infarctus postérieur (basal) : sous-décalage ST en V1-V3 avec grande onde R et onde T positive (image en miroir), sus-décalage ST en V7-V9 (dérivations postérieures à enregistrer) ; seuil de sus-décalage en V7-V9 : ≥ 0,5 mm (≥ 1 mm chez l’homme < 40 ans) ; un ECG normal n’élimine pas un SCA.",
    CNEC, saisie=multiple("+Sous-décalage ST en V1-V3", "+Sus-décalage ST en V7-V9", "+Grande onde R en V1-V2", "Sus-décalage ST en DII DIII aVF", "Onde Q en DI aVL")))
C(Carte("ekg-d3-tdp1", "231-21", "prises-en-charge", "Torsades de pointes : traitement", "multiple", 2,
    "Torsades de pointes : traitement ?",
    ["Sulfate de magnésium IV", "Correction de l’hypokaliémie", "Isoprénaline"],
    ["ECG", "Rythme"],
    "Traitement",
    "Torsades de pointes : tachycardie ventriculaire polymorphe à QRS changeant d’axe et d’amplitude, sur QT long (hypokaliémie, hypomagnésémie, bradycardie, médicaments allongeant le QT) ; traitement : sulfate de magnésium IV, correction de la kaliémie, arrêt des médicaments en cause, accélération de la fréquence (isoprénaline, entraînement électrosystolique) ; choc électrique si fibrillation ventriculaire.",
    CNEC, saisie=multiple("+Sulfate de magnésium IV", "+Correction de l’hypokaliémie", "+Isoprénaline", "Amiodarone IV", "Sotalol")))
C(Carte("ekg-d3-peri1", "231-24", "signes", "Péricardite : ECG", "order", 2,
    "Péricardite aiguë : stades ECG dans l’ordre ?",
    ["Ordre"],
    ["ECG", "Péricarde"],
    "Stades",
    "Évolution ECG de la péricardite aiguë (Holzmann) : stade 1 sus-décalage ST diffus concave vers le haut sans image en miroir avec sous-décalage de PR ; stade 2 retour du ST à la ligne de base et aplatissement des T ; stade 3 négativation des ondes T ; stade 4 normalisation ; ni onde Q ni miroir, contrairement au SCA.",
    CNEC, saisie=ordre("Sus-décalage ST diffus", "Retour de ST à la ligne de base", "Négativation des ondes T", "Normalisation")))
C(Carte("ekg-d3-faba1", "231-10", "signes", "FA et BAV complet", "unique", 2,
    "FA à rythme ventriculaire lent et régulier : mécanisme ?",
    ["BAV complet avec échappement"],
    ["ECG", "Rythme"],
    "Mécanisme",
    "Une FA à réponse ventriculaire lente et parfaitement régulière doit faire évoquer un BAV complet associé avec échappement jonctionnel ou ventriculaire ; causes : surdosage digitalique ou en bradycardisants, dégénérescence du tissu de conduction, hyperkaliémie.",
    CNEC, saisie=unique("+BAV complet avec échappement", "Flutter atrial à conduction 2/1", "Retour en rythme sinusal", "Tachycardie jonctionnelle réciproque")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("ekg-e3-oad1", "231-04", "signes", "Hypertrophie atriale gauche", "unique", 2,
    "ECG : onde P bifide de plus de 120 ms en DII ?",
    ["Hypertrophie atriale gauche"],
    ["Électrocardiogramme", "Oreillette"],
    "Diagnostic",
    "Hypertrophies atriales : atriale droite : onde P ample, pointue, > 2,5 mm en DII ; atriale gauche : onde P élargie (> 120 ms), bifide en DII, négative et ample en V1 (composante terminale) ; biatriale : association des deux.",
    CNEC, saisie=unique("+Hypertrophie atriale gauche", "Hypertrophie atriale droite", "Bloc auriculo-ventriculaire", "Rythme jonctionnel")))
C(Carte("ekg-e3-bbd1", "231-08", "signes", "Bloc de branche droit complet", "unique", 2,
    "Bloc de branche droit complet : aspect en V1 ?",
    ["Aspect rSR' en M"],
    ["Électrocardiogramme", "Conduction"],
    "Aspect",
    "Blocs de branche : complet si QRS ≥ 120 ms, incomplet entre 100 et 120 ms ; bloc de branche droit : rSR' en V1 (aspect en M), S large en DI et V6 ; bloc de branche gauche : QRS large, aspect QS ou rS en V1, R exclusif crocheté en V6 ; bloc fonctionnel : aberration de conduction lors d’une tachycardie.",
    CNEC, saisie=unique("+Aspect rSR' en M", "Aspect QS large", "Onde delta", "Onde epsilon isolée")))
C(Carte("ekg-e3-sin1", "231-12", "signes", "Dysfonction sinusale : formes", "match", 2,
    "Forme de dysfonction sinusale et ECG : appariez.",
    ["Appariement"],
    ["Électrocardiogramme", "Rythme"],
    "Formes",
    "Dysfonction sinusale : bradycardie sinusale inappropriée, pauses sinusales, blocs sino-atriaux, maladie de l’oreillette (syndrome tachycardie-bradycardie avec pauses à l’arrêt des accès de fibrillation atriale), incompétence chronotrope ; causes intrinsèques (dégénérative) ou extrinsèques (bêtabloquants, hypothyroïdie, hyperkaliémie, hypertonie vagale).",
    CNEC, saisie=appariement(("Pause à l’arrêt d’un accès de fibrillation", "Syndrome tachycardie-bradycardie"), ("Pause égale à deux cycles PP", "Bloc sino-atrial"), ("Fréquence insuffisante à l’effort", "Incompétence chronotrope"))))

# --- couverture 2026-12 (vague 38) ---
C(Carte("ekg-f3-fv1", "231-20", "prises-en-charge", "FV : adrénaline et amiodarone", "unique", 3,
    "FV réfractaire après 3 chocs : antiarythmique ?",
    ["Amiodarone 300 mg"],
    ["Cœur", "Arrêt"],
    "Médicament",
    "Fibrillation ventriculaire : activité électrique anarchique sans QRS identifiable, arrêt circulatoire ; prise en charge : massage cardiaque, défibrillation précoce, reprise immédiate du massage 2 minutes après chaque choc ; après le 3e choc : adrénaline 1 mg puis toutes les 3-5 min et amiodarone 300 mg IV (150 mg après le 5e choc) ; cause fréquente : ischémie myocardique.",
    SCA, saisie=unique("+Amiodarone 300 mg", "Atropine 3 mg", "Vérapamil 5 mg", "Digoxine 0,5 mg en bolus lent")))
C(Carte("ekg-f3-ind1", "231-01", "methodologie", "ECG : médicaments à surveiller", "multiple", 2,
    "Médicaments imposant un ECG avant ou pendant le traitement ?",
    ["Méthadone", "Sotalol", "Hydroxychloroquine"],
    ["Cœur", "Médicament"],
    "Médicaments",
    "Indications de l’ECG : douleur thoracique (dans les 10 minutes), syncope, palpitations, dyspnée, troubles ioniques (kaliémie), bilan préopératoire selon le terrain, intoxications (tricycliques), suivi de médicaments allongeant le QT ou bradycardisants : antiarythmiques (amiodarone, sotalol), antipsychotiques, méthadone, macrolides, hydroxychloroquine, lithium, bêtabloquants, digoxine.",
    CNEC, saisie=multiple("+Méthadone", "+Sotalol", "+Hydroxychloroquine", "Paracétamol", "Amoxicilline")))
C(Carte("ekg-f3-flut1", "231-15", "prises-en-charge", "Flutter : traitement curatif", "unique", 2,
    "Flutter atrial commun récidivant : traitement de référence ?",
    ["Ablation de l’isthme cavo-tricuspide"],
    ["Oreillette", "Rythme"],
    "Traitement",
    "Flutter atrial commun : macro-réentrée dans l’oreillette droite autour de l’anneau tricuspide (isthme cavo-tricuspide), ondes F en dents de scie négatives en DII, DIII, aVF à 300/min, conduction 2/1 (150/min) ; anticoagulation selon CHA2DS2-VA comme la FA ; traitement de référence : ablation par radiofréquence de l’isthme cavo-tricuspide (succès > 90 %).",
    FA, saisie=unique("+Ablation de l’isthme cavo-tricuspide", "Digoxine au long cours", "Amiodarone à vie", "Stimulateur cardiaque double chambre")))
C(Carte("ekg-f3-wpw1", "231-16", "signes", "Wolff-Parkinson-White : ECG", "multiple", 2,
    "Pré-excitation ventriculaire (WPW) : signes ECG en rythme sinusal ?",
    ["PR court", "Onde delta", "QRS élargi"],
    ["Cœur", "Voie accessoire"],
    "Signes",
    "Tachycardies jonctionnelles : réentrée intranodale (maladie de Bouveret) ou par voie accessoire (Wolff-Parkinson-White) ; ECG de WPW en rythme sinusal : PR court (< 120 ms), onde delta (empâtement initial du QRS), QRS élargi, troubles secondaires de la repolarisation ; risque : FA pré-excitée rapide (éviter les freinateurs nodaux) ; traitement : ablation de la voie accessoire.",
    SVT, saisie=multiple("+PR court", "+Onde delta", "+QRS élargi", "PR allongé au-delà de 200 ms", "Bloc de branche gauche complet")))
C(Carte("ekg-f3-axe1", "231-02", "signes", "ECG : fréquence cardiaque", "unique", 1,
    "ECG à 25 mm/s : 3 grands carreaux entre deux QRS ?",
    ["100/min"],
    ["Électrocardiogramme", "Fréquence"],
    "Fréquence",
    "Lecture d’un ECG : rythme (sinusal : P positive en DII précédant chaque QRS), fréquence (300 divisé par le nombre de grands carreaux entre deux QRS à 25 mm/s), axe (−30° à +90°), onde P, PR (120-200 ms), QRS (< 120 ms), ST, onde T, QTc (< 450 ms homme, < 460-470 ms femme).",
    CNEC, saisie=unique("+100/min", "50/min", "150/min", "300/min")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("ekg-g3-hvd1", "231-06", "signes", "Hypertrophie ventriculaire droite", "multiple", 3,
    "ECG : signes d’hypertrophie ventriculaire droite ?",
    ["Axe droit", "Onde R ample en V1", "S profondes en V5-V6"],
    ["ECG", "Ventricule"],
    "HVD",
    "Hypertrophie ventriculaire droite : axe droit (> 90-110°), grande onde R en V1 (R/S > 1), S profondes en V5-V6, troubles de repolarisation en V1-V3, hypertrophie atriale droite (P > 2,5 mm en D2) ; causes : hypertension pulmonaire, cœur pulmonaire chronique, rétrécissement mitral, cardiopathies congénitales.",
    CNEC, saisie=multiple("+Axe droit", "+Onde R ample en V1", "+S profondes en V5-V6", "Indice de Sokolow supérieur à 35 mm", "Déviation axiale gauche")))
C(Carte("ekg-g3-esv1", "231-18", "signes", "Extrasystoles ventriculaires : gravité", "multiple", 3,
    "Extrasystoles ventriculaires : critères de gravité ?",
    ["Polymorphes", "Phénomène R sur T", "Majorées à l’effort"],
    ["ECG", "Rythme"],
    "Gravité",
    "Extrasystoles ventriculaires : critères de gravité : polymorphes, en salves (doublets, triplets, TV non soutenue), phénomène R/T, survenue à l’effort ou augmentation à l’effort, cardiopathie sous-jacente (infarctus, FEVG altérée), très nombreuses (> 10-15 % des battements : cardiomyopathie rythmique) ; bilan : kaliémie, échocardiographie, Holter.",
    CNEC, saisie=multiple("+Polymorphes", "+Phénomène R sur T", "+Majorées à l’effort", "Disparaissant à l’effort", "Isolées monomorphes")))
C(Carte("ekg-g3-pace1", "231-11", "prises-en-charge", "Dysfonction sinusale : traitement", "unique", 2,
    "Dysfonction sinusale symptomatique sans cause réversible : traitement ?",
    ["Stimulateur cardiaque"],
    ["ECG", "Bradycardie"],
    "Traitement",
    "Dysfonction sinusale (maladie de l’oreillette) : bradycardie sinusale, pauses, bloc sino-atrial, syndrome bradycardie-tachycardie ; rechercher une cause réversible (médicaments bradycardisants, hypothyroïdie, hyperkaliémie) ; si symptomatique et sans cause réversible : stimulateur cardiaque (double chambre).",
    PACE, saisie=unique("+Stimulateur cardiaque", "Bêtabloquant", "Amiodarone par voie orale au long cours", "Digoxine")))
C(Carte("ekg-g3-tdp1", "231-23", "prises-en-charge", "Torsades de pointes : traitement", "multiple", 3,
    "Torsades de pointes : traitement d’urgence ?",
    ["Sulfate de magnésium IV", "Correction de la kaliémie", "Arrêt des médicaments allongeant le QT"],
    ["ECG", "Arythmie"],
    "Traitement",
    "Torsades de pointes (QT long) : sulfate de magnésium IV, correction de l’hypokaliémie, arrêt des médicaments allongeant le QT, accélération de la fréquence (isoprénaline ou entraînement électrosystolique) si QT long acquis bradycardie-dépendant ; choc électrique si dégénérescence en fibrillation ventriculaire.",
    VA, saisie=multiple("+Sulfate de magnésium IV", "+Correction de la kaliémie", "+Arrêt des médicaments allongeant le QT", "Amiodarone IV", "Sotalol IV")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("ekg-h3-bav1", "231-09", "signes", "BAV : degrés", "match", 2,
    "Associer chaque BAV à son aspect ECG",
    ["Appariement"],
    ["Cœur", "ECG"],
    "BAV",
    "BAV 1er degré : PR allongé > 200 ms ; 2e degré Luciani-Wenckebach : allongement progressif de PR jusqu’à l’onde P bloquée ; Mobitz 2 : onde P bloquée sans allongement préalable ; 3e degré : dissociation atrioventriculaire complète ; risque de syncope et de mort subite ; atropine puis stimulateur ; éliminer une cause réversible (hyperkaliémie, médicaments, maladie de Lyme).",
    PACE, saisie=appariement(("1er degré", "PR > 200 ms"), ("Luciani-Wenckebach", "Allongement progressif de PR"), ("Mobitz 2", "P bloquée sans allongement préalable"), ("3e degré", "Dissociation atrioventriculaire complète"))))
C(Carte("ekg-h3-bav2", "231-09", "etiologies", "BAV : causes réversibles", "multiple", 2,
    "BAV : causes réversibles à éliminer ?",
    ["Hyperkaliémie", "Maladie de Lyme", "Bêtabloquant"],
    ["Cœur", "ECG"],
    "Causes",
    "BAV : éliminer une cause réversible : hyperkaliémie, médicaments bradycardisants, infarctus inférieur, maladie de Lyme ; traitement : atropine, isoprénaline, puis stimulateur définitif.",
    PACE, saisie=multiple("+Hyperkaliémie", "+Maladie de Lyme", "+Bêtabloquant", "Hypercholestérolémie", "Hypocalcémie isolée")))
C(Carte("ekg-h3-bb1", "231-07", "signes", "Blocs de branche : ECG", "match", 3,
    "Associer chaque trouble de conduction intraventriculaire à son aspect",
    ["Appariement"],
    ["Cœur", "ECG"],
    "Blocs",
    "BBG complet : QRS ≥ 120 ms avec onde R exclusive en V6 sans onde q latérale ; BBD complet : QRS ≥ 120 ms, aspect rsR’ en V1 ; hémibloc antérieur gauche : axe < −45° ; bloc bifasciculaire : BBD + hémibloc.",
    PACE, saisie=appariement(("BBG complet", "R exclusif en V6"), ("BBD complet", "rsR’ en V1"), ("Hémibloc antérieur gauche", "Axe < −45°"), ("Bloc bifasciculaire", "BBD avec hémibloc"))))
C(Carte("ekg-h3-tsv1", "231-13", "signes", "Tachycardie régulière : manœuvres", "truefalse", 2,
    "Tachycardie régulière à QRS fins : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cœur", "ECG"],
    "Adénosine",
    "Tachycardie sinusale : rarement > 150/min au repos, cause à chercher (fièvre, hypovolémie…) ; les manœuvres vagales et l’adénosine (qui bloque transitoirement le nœud AV) ralentissent la conduction nodale : elles réduisent une tachycardie jonctionnelle et démasquent l’activité auriculaire d’un flutter.",
    SVT, saisie=vrai_faux("V Adénosine démasque l’activité d’un flutter | Adénosine réduit définitivement un flutter", "V Sinusale rarement > 150/min au repos | Sinusale souvent > 200/min au repos", "F Adénosine accélère la conduction nodale | Adénosine bloque transitoirement le nœud AV")))
C(Carte("ekg-h3-fa1", "231-14", "signes", "Fibrillation atriale : ECG", "multiple", 2,
    "Fibrillation atriale : aspect ECG ?",
    ["Arythmie complète", "Trémulation d’aspect variable", "QRS larges très rapides si pré-excitation"],
    ["Cœur", "ECG"],
    "FA",
    "Fibrillation atriale : absence d’onde P, trémulation de la ligne de base d’aspect variable, QRS irréguliers (arythmie complète) ; QRS larges si aberration ou bloc ; FA avec pré-excitation : QRS larges très rapides, risque de fibrillation ventriculaire.",
    FA, saisie=multiple("+Arythmie complète", "+Trémulation d’aspect variable", "+QRS larges très rapides si pré-excitation", "Ondes P régulières", "Intervalle PR fixe")))
C(Carte("ekg-h3-tv1", "231-19", "signes", "Tachycardie ventriculaire : ECG", "multiple", 3,
    "Tachycardie ventriculaire : arguments ECG ?",
    ["Complexes de capture", "Complexes de fusion", "QRS tous négatifs de V1 à V6"],
    ["Cœur", "ECG"],
    "TV",
    "TV : tachycardie à QRS larges (≥ 120 ms), régulière, surtout sur cardiopathie ; dissociation atrioventriculaire ; complexes de capture et de fusion affirment l’origine ventriculaire ; concordance des QRS (tous positifs ou tous négatifs de V1 à V6).",
    VA, saisie=multiple("+Complexes de capture", "+Complexes de fusion", "+QRS tous négatifs de V1 à V6", "QRS fins à 80 ms", "Ondes P précédant chaque QRS")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("ekg-i3-hvd1", "231-05", "signes", "HVD : ECG et causes", "multiple", 3,
    "Hypertension pulmonaire : anomalies attendues sur l’ECG ?",
    ["Déviation axiale droite", "Troubles de repolarisation en V1-V3", "Hypertrophie atriale droite"],
    ["Cœur", "ECG"],
    "HVD",
    "HVD : déviation axiale droite, grande onde R en V1 (R/S > 1), troubles de repolarisation en V1-V3, hypertrophie atriale droite ; causes : hypertension pulmonaire, embolie pulmonaire chronique, rétrécissement mitral, cardiopathies congénitales, BPCO.",
    PACE, saisie=multiple("+Déviation axiale droite", "+Troubles de repolarisation en V1-V3", "+Hypertrophie atriale droite", "Onde Q en DII DIII aVF", "Indice de Sokolow positif")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("ekg-j3-bav1", "231-10", "signes", "FA et BAV associé", "truefalse", 3,
    "Fibrillation atriale avec bloc associé : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cœur", "ECG"],
    "BAV",
    "En FA, la réponse ventriculaire est irrégulière ; une fréquence lente parfaitement régulière doit faire évoquer un BAV complet associé avec échappement jonctionnel ; causes : traitements bradycardisants (bêtabloquants, inhibiteurs calciques bradycardisants, digitaliques : penser au surdosage digitalique), dégénérescence du tissu de conduction.",
    CNEC, saisie=vrai_faux("V FA lente et régulière : BAV complet associé | FA lente et régulière : simple FA", "V Surdosage digitalique possible | Digitaliques sans effet sur la conduction", "F Réponse ventriculaire régulière en FA habituelle | Réponse ventriculaire irrégulière en FA habituelle")))
C(Carte("ekg-j3-tdp1", "231-21", "signes", "Torsades de pointes", "truefalse", 2,
    "TV polymorphe sur QT long, aspect et traitement : vrai ou faux ?",
    ["Vrai/Faux"],
    ["ECG", "QT"],
    "Torsades",
    "Torsades de pointes : tachycardie ventriculaire polymorphe à QRS dont l’axe tourne autour de la ligne de base, sur QT long ; souvent spontanément résolutive mais risque de FV ; traitement : sulfate de magnésium IV, correction de l’hypokaliémie, arrêt des médicaments allongeant le QT, isoprénaline ou stimulation si bradycardie, choc électrique si fibrillation ventriculaire.",
    CNEC, saisie=vrai_faux("V Axe des QRS tournant autour de la ligne de base | Axe des QRS fixe", "V Sulfate de magnésium IV | Amiodarone en première intention", "F Survient sur QT court | Survient sur QT long")))
C(Carte("ekg-j3-peri1", "231-24", "signes", "Péricardite : évolution ECG", "order", 2,
    "Péricardite aiguë : remettre les stades ECG dans l’ordre",
    ["Ordre"],
    ["ECG", "Péricarde"],
    "Holzmann",
    "Évolution ECG de la péricardite aiguë (Holzmann) : stade 1 sus-décalage ST diffus concave vers le haut sans image en miroir avec sous-décalage de PR ; stade 2 retour de ST à la ligne isoélectrique et aplatissement des T ; stade 3 ondes T négatives ; stade 4 normalisation ; ni onde Q ni miroir, contrairement au SCA ; microvoltage si épanchement abondant.",
    CNEC, saisie=ordre("Sus-décalage ST diffus concave", "Retour de ST à la ligne de base, T plates", "Ondes T négatives", "Normalisation")))
C(Carte("ekg-j3-wpw1", "231-26", "signes", "Wolff-Parkinson-White", "truefalse", 3,
    "Pré-excitation ventriculaire, ECG et conduite : vrai ou faux ?",
    ["Vrai/Faux"],
    ["ECG", "Faisceau"],
    "Pré-excitation",
    "Pré-excitation : PR court, onde delta, QRS élargi, troubles secondaires de la repolarisation ; en FA pré-excitée, éviter les ralentisseurs nodaux (digitaliques, vérapamil, adénosine) ; choc électrique si instable ; traitement définitif : ablation de la voie accessoire par radiofréquence.",
    CNEC, saisie=vrai_faux("V PR court avec onde delta | PR long avec onde delta", "V Ablation par radiofréquence | Stimulateur cardiaque définitif", "F Digitaliques recommandés en FA pré-excitée | Digitaliques à éviter en FA pré-excitée")))
C(Carte("ekg-j3-pace1", "231-27", "signes", "Électroentraînement", "match", 2,
    "Associer chaque stimulation à son aspect ECG",
    ["Appariement"],
    ["ECG", "Stimulateur"],
    "Pacemaker",
    "Stimulation atriale : spike (spicule) suivi d’une onde P ; ventriculaire : spike suivi d’un QRS large, aspect de bloc gauche si sonde dans le VD ; séquentielle (double chambre) : deux spikes séparés du délai AV programmé.",
    PACE, saisie=appariement(("Atriale", "Spike suivi d’une onde P"), ("Ventriculaire", "Spike suivi d’un QRS large"), ("Séquentielle", "Deux spikes séparés du délai AV"))))

# --- couverture 2026-12 (vague 44) ---
C(Carte("ekg-l3-ind1", "231-01", "prises-en-charge", "ECG : indications", "multiple", 2,
    "Indications d’un ECG sans délai ?",
    ["Douleur thoracique", "Hyperkaliémie significative", "Intoxication par un cardiotrope"],
    ["Cœur", "Tracé"],
    "Indications",
    "ECG indiqué sans délai : douleur thoracique (dans les 10 minutes suivant le premier contact médical), syncope, palpitations, dyspnée, dyskaliémie significative (retentissement cardiaque), intoxication par un cardiotrope ; aussi : suivi de médicaments allongeant le QT et avant certains traitements allongeant le QT, bilan préopératoire selon le terrain.",
    SCA, saisie=multiple("+Douleur thoracique", "+Hyperkaliémie significative", "+Intoxication par un cardiotrope", "Lombalgie commune", "Conjonctivite")))
C(Carte("ekg-l3-fv1", "231-20", "signes", "Fibrillation ventriculaire", "truefalse", 2,
    "Fibrillation ventriculaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cœur", "Arrêt"],
    "FV",
    "Fibrillation ventriculaire : activité électrique anarchique, oscillations rapides sans QRS identifiable ; entraîne un arrêt circulatoire immédiat ; première cause de mort subite de l’adulte (ischémie) ; réanimation cardiopulmonaire, choc électrique externe puis reprise immédiate du massage pour 2 minutes avant nouvelle analyse du rythme ; adrénaline 1 mg et amiodarone 300 mg après le 3e choc, 150 mg après le 5e choc.",
    VA, saisie=vrai_faux("V Pas de QRS identifiable | QRS larges réguliers identifiables", "V Massage 2 minutes après chaque choc | Pouls recherché après chaque choc", "F Amiodarone 150 mg après le 1er choc | Amiodarone 300 mg après le 3e choc")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("ekg-m3-qt1", "231-23", "signes", "QT long", "truefalse", 2,
    "Allongement du QT : vrai ou faux ?",
    ["Vrai/Faux"],
    ["ECG", "Syncope"],
    "QT long",
    "QT corrigé long (> 440 ms chez l’homme, > 460 ms chez la femme), risque majeur de torsades de pointes au-delà de 500 ms ; causes acquises de QT long : médicaments (antiarythmiques, macrolides, antipsychotiques, méthadone), hypokaliémie, hypomagnésémie, hypocalcémie, bradycardie ; un QT long sans cause acquise chez un sujet jeune avec syncope d’effort ou antécédent familial de mort subite évoque un QT long congénital : enquête familiale ; torsades : magnésium IV, correction de la kaliémie, accélération de la fréquence (isoprénaline, entraînement électrosystolique), choc électrique si dégénérescence en fibrillation ventriculaire.",
    VA, saisie=vrai_faux("V Hypokaliémie allongeant le QT | Hyperkaliémie allongeant le QT", "V Torsades : accélérer la fréquence | Torsades : ralentir la fréquence", "F Hypercalcémie allongeant le QT | Hypocalcémie allongeant le QT")))
C(Carte("ekg-m3-nor1", "231-02", "seuils", "ECG normal", "truefalse", 2,
    "Interprétation d’un ECG normal : vrai ou faux ?",
    ["Vrai/Faux"],
    ["ECG", "Normal"],
    "Normes",
    "Lecture : vérifier l’identité, l’étalonnage et la vitesse de déroulement (25 mm/s) ; fréquence = 300 divisé par le nombre de grands carreaux entre deux QRS ; rythme sinusal 60-100/min : chaque QRS est précédé d’une onde P de morphologie constante ; PR 120-200 ms ; QRS < 120 ms ; axe entre −30° et +90° (déviation gauche au-delà de −30°, hémibloc antérieur au-delà de −45°) ; QTc < 440 ms chez l’homme, < 460 ms chez la femme.",
    VA, saisie=vrai_faux("V PR entre 120 et 200 ms | PR entre 50 et 100 ms", "V Fréquence : 300 / grands carreaux | Fréquence : 100 / grands carreaux", "F QRS normal jusqu’à 160 ms | QRS normal < 120 ms")))
C(Carte("ekg-m3-flu1", "231-15", "signes", "Flutter atrial", "truefalse", 2,
    "Flutter atrial : vrai ou faux ?",
    ["Vrai/Faux"],
    ["ECG", "Oreillette"],
    "Flutter",
    "Flutter atrial commun : macro-réentrée dans l’oreillette droite autour de l’anneau tricuspide ; ondes F en dents de scie négatives en DII, DIII, aVF à 300/min ; conduction 2/1 → fréquence ventriculaire 150/min (ou variable) : toute tachycardie régulière à 150/min doit faire chercher un flutter ; anticoagulation selon CHA2DS2-VA comme la FA ; ablation par radiofréquence de l’isthme cavo-tricuspide : traitement de référence, succès > 90 %.",
    FA, saisie=vrai_faux("V Conduction 2/1 : 150/min | Conduction 2/1 : 300/min", "V Ablation de l’isthme cavo-tricuspide | Ablation de la voie lente nodale", "F Anticoagulation inutile | Anticoagulation comme la FA")))
C(Carte("ekg-m3-hvg1", "231-06", "signes", "HVG électrique", "truefalse", 2,
    "Hypertrophie ventriculaire gauche à l’ECG : vrai ou faux ?",
    ["Vrai/Faux"],
    ["ECG", "Ventricule"],
    "HVG",
    "HVG : critères de voltage : indice de Sokolow-Lyon (SV1 + RV5 ou RV6 > 35 mm), indice de Cornell (RaVL + SV3 > 28 mm chez l’homme, > 20 mm chez la femme) ; troubles de repolarisation secondaires (onde T négative asymétrique en latéral) ; causes : HTA, rétrécissement aortique, plus rarement une cardiomyopathie hypertrophique ; HVD : axe > 90-110°, R ample en V1.",
    VA, saisie=vrai_faux("V Sokolow : SV1 + RV5 > 35 mm | Sokolow : SV1 + RV5 > 15 mm", "V T négative asymétrique en latéral | T pointue symétrique en latéral", "F Cornell homme : RaVL + SV3 > 10 mm | Cornell homme : RaVL + SV3 > 28 mm")))
C(Carte("ekg-m3-tj1", "231-16", "prises-en-charge", "Tachycardies jonctionnelles", "order", 2,
    "Tachycardie jonctionnelle bien tolérée : remettre la réduction dans l’ordre",
    ["Ordre"],
    ["ECG", "Tachycardie"],
    "Réduction",
    "Tachycardie jonctionnelle (maladie de Bouveret) : tachycardie régulière à QRS fins, onde P rétrograde juste après le QRS ; réduction : manœuvres vagales d’abord, puis adénosine en bolus IV rapide qui bloque transitoirement le nœud atrioventriculaire, puis ralentisseur nodal (si pas de pré-excitation), choc électrique si mauvaise tolérance ; WPW : éviter les freinateurs nodaux, ablation de la voie accessoire.",
    SVT, saisie=ordre("Manœuvres vagales", "Adénosine IV en bolus rapide", "Ralentisseur nodal IV", "Ablation à distance")))
C(Carte("ekg-m3-esv1", "231-18", "signes", "Extrasystoles ventriculaires", "truefalse", 2,
    "Extrasystoles ventriculaires : vrai ou faux ?",
    ["Vrai/Faux"],
    ["ECG", "Battement"],
    "Extrasystoles",
    "ESV : QRS large prématuré sans onde P, repos compensateur ; rechercher une cardiopathie (échocardiographie, FEVG altérée), une dyskaliémie si ESV nombreuses, des excitants (café, alcool) ; critères de gravité : cardiopathie sous-jacente, ESV très nombreuses (> 10-15 % des battements : risque de cardiomyopathie rythmique), polymorphes, en salves, phénomène R/T.",
    VA, saisie=vrai_faux("V Rechercher une cardiopathie | Bilan inutile chez le cardiaque", "V Plus de 10-15 % des battements : risque de cardiomyopathie | Plus de 10-15 % des battements : sans conséquence", "F Dyskaliémie sans rapport | Dyskaliémie à rechercher")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("ekg-n3-sin1", "231-11", "signes", "Dysfonction sinusale : ECG", "multiple", 2,
    "Dysfonction sinusale : aspects ECG possibles ?",
    ["Bradycardie sinusale inappropriée", "Pauses sinusales", "Bloc sino-atrial", "Alternance avec fibrillation atriale"],
    ["Oreillette", "Rythme lent"],
    "ECG",
    "La dysfonction sinusale (maladie de l’oreillette) associe bradycardie sinusale inappropriée, pauses sinusales, blocs sino-atriaux et parfois alternance avec des tachyarythmies atriales (syndrome bradycardie-tachycardie) ; rechercher une cause réversible (médicaments bradycardisants, hypothyroïdie, hyperkaliémie) avant de discuter un stimulateur cardiaque si symptômes.",
    PACE, saisie=multiple("+Bradycardie sinusale inappropriée", "+Pauses sinusales", "+Bloc sino-atrial", "+Alternance avec fibrillation atriale", "Allongement isolé du PR", "Onde delta")))
C(Carte("ekg-n3-tv1", "231-19", "signes", "Tachycardie ventriculaire : ECG", "truefalse", 2,
    "Tachycardie ventriculaire : critères ECG, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ventricule", "Tachycardie"],
    "TV",
    "TV : tachycardie régulière à QRS larges (≥ 120 ms) ; arguments : dissociation atrioventriculaire, complexes de capture et de fusion, concordance des QRS en précordiales (tous positifs ou tous négatifs de V1 à V6), axe hyper-gauche ; survient surtout sur cardiopathie (cicatrice d’infarctus) ; toute tachycardie à QRS larges est une TV jusqu’à preuve du contraire.",
    VA, saisie=vrai_faux("V QRS ≥ 120 ms | QRS < 100 ms", "V Dissociation atrioventriculaire | Onde P avant chaque QRS", "F Concordance précordiale en faveur d’une TSV | Concordance précordiale en faveur d’une TV")))
C(Carte("ekg-n3-hvd1", "231-05", "signes", "Hypertrophie ventriculaire droite : ECG", "multiple", 2,
    "Hypertrophie ventriculaire droite : signes ECG ?",
    ["Déviation axiale droite", "Grande onde R en V1", "Onde S profonde en V6", "Onde P ample en DII"],
    ["Ventricule droit", "ECG"],
    "HVD",
    "Signes ECG d’HVD : déviation axiale droite (> 90-110°), grande onde R en V1 (R/S > 1), onde S profonde en V5-V6, troubles de repolarisation en V1-V3, souvent hypertrophie atriale droite (P > 2,5 mm en DII) ; causes : hypertension pulmonaire, embolie pulmonaire chronique, BPCO, rétrécissement mitral, cardiopathies congénitales.",
    CNEC, saisie=multiple("+Déviation axiale droite", "+Grande onde R en V1", "+Onde S profonde en V6", "+Onde P ample en DII", "Indice de Sokolow positif", "Onde Q de nécrose en V1-V3")))
C(Carte("ekg-n3-bav1", "231-10", "signes", "BAV associé à un trouble du rythme", "truefalse", 2,
    "BAV associé à une fibrillation ou un flutter atrial : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Conduction", "Arythmie"],
    "BAV et arythmie",
    "En fibrillation atriale, une fréquence lente parfaitement régulière doit faire évoquer un BAV complet associé avec échappement jonctionnel ou ventriculaire ; causes : dégénérescence du tissu de conduction, traitements bradycardisants (bêtabloquants, inhibiteurs calciques bradycardisants, digitaliques, amiodarone), hyperkaliémie ; en flutter, une conduction 2/1 donne une fréquence ≈ 150/min.",
    CNEC, saisie=vrai_faux("V FA régulière lente : BAV complet | FA régulière lente : conduction normale", "V Digitaliques en cause possible | Digitaliques sans effet sur la conduction", "F Flutter 2/1 : fréquence ≈ 75/min | Flutter 2/1 : fréquence ≈ 150/min")))
C(Carte("ekg-n3-tdp1", "231-21", "prises-en-charge", "Torsades de pointes : conduite", "multiple", 2,
    "Torsades de pointes : mesures thérapeutiques ?",
    ["Sulfate de magnésium IV", "Correction de l’hypokaliémie", "Arrêt des médicaments allongeant le QT", "Entraînement électrosystolique"],
    ["QT", "Arythmie"],
    "Torsades",
    "Torsades de pointes : tachycardie ventriculaire polymorphe à QRS changeant d’axe sur QT long, souvent spontanément résolutive mais risque de FV ; traitement : sulfate de magnésium IV, correction d’une hypokaliémie, arrêt des médicaments allongeant le QT, accélération de la fréquence (isoprénaline ou entraînement électrosystolique), choc électrique si fibrillation ventriculaire.",
    VA, saisie=multiple("+Sulfate de magnésium IV", "+Correction de l’hypokaliémie", "+Arrêt des médicaments allongeant le QT", "+Entraînement électrosystolique", "Amiodarone IV", "Sotalol IV")))
C(Carte("ekg-n3-peri1", "231-24", "signes", "Péricardite : stades ECG", "order", 2,
    "Classer les 4 stades ECG successifs de la péricardite",
    ["Ordre"],
    ["Péricarde", "ECG"],
    "Évolution",
    "Évolution ECG de la péricardite aiguë : stade 1 sus-décalage ST diffus concave vers le haut sans image en miroir avec sous-décalage de PR ; stade 2 retour du ST à la ligne de base et aplatissement des T ; stade 3 ondes T négatives diffuses ; stade 4 normalisation ; ni onde Q ni miroir, contrairement au SCA ; microvoltage si épanchement abondant.",
    PERI, saisie=ordre("Sus-décalage ST diffus concave", "Retour du ST et T aplaties", "Ondes T négatives", "Normalisation")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("ekg-o3-ind1", "231-01", "prises-en-charge", "Indications de l’ECG", "multiple", 2,
    "ECG indiqué sans délai : situations ?",
    ["Douleur thoracique", "Hyperkaliémie", "Syncope", "Intoxication aux tricycliques"],
    ["ECG", "Urgence"],
    "Indications",
    "ECG sans délai : douleur thoracique (dans les 10 minutes suivant le premier contact médical), dyspnée, syncope, palpitations, dyskaliémie significative (retentissement cardiaque), intoxication (tricycliques), AVC ; programmé : bilan préopératoire selon le terrain, suivi de médicaments allongeant le QT et avant certains traitements, HTA, bilan d’aptitude.",
    CNEC, saisie=multiple("+Douleur thoracique", "+Hyperkaliémie", "+Syncope", "+Intoxication aux tricycliques", "Lombalgie mécanique", "Entorse de cheville")))
C(Carte("ekg-o3-flu1", "231-15", "signes", "Flutter atrial : ECG", "truefalse", 2,
    "Flutter atrial commun : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Oreillette", "ECG"],
    "Flutter",
    "Flutter commun : macro-réentrée dans l’oreillette droite autour de l’anneau tricuspide (isthme cavotricuspide), ondes F en dents de scie négatives en DII, DIII, aVF à ≈ 300/min, conduction 2/1 donnant une fréquence ventriculaire ≈ 150/min ; toute tachycardie régulière à 150/min doit faire chercher un flutter ; anticoagulation comme la FA ; ablation de l’isthme cavotricuspide = traitement de référence (succès > 90 %).",
    FA, saisie=vrai_faux("V Ondes F négatives en DII, DIII, aVF | Ondes F positives en DII, DIII, aVF", "V Ablation de l’isthme cavotricuspide | Ablation des veines pulmonaires", "F Pas d’anticoagulation | Anticoagulation comme la FA")))
C(Carte("ekg-o3-bt1", "231-11", "maladies", "Syndrome bradycardie-tachycardie", "truefalse", 2,
    "Syndrome bradycardie-tachycardie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Oreillette", "Pauses"],
    "Maladie de l’oreillette",
    "La maladie de l’oreillette associe dysfonction sinusale (bradycardie, pauses, blocs sino-atriaux) et accès de tachyarythmies atriales (FA, flutter rapide) : les pauses surviennent typiquement à l’arrêt de la tachycardie (syncope) ; traitement : stimulateur cardiaque, qui permet ensuite les ralentisseurs, et anticoagulation selon le CHA2DS2-VA ; rechercher une cause réversible.",
    PACE, saisie=vrai_faux("V Pause à l’arrêt de la tachycardie | Pause au début de la tachycardie", "V Stimulateur puis ralentisseurs | Ralentisseurs sans stimulateur", "F Anticoagulation inutile | Anticoagulation selon le score")))
C(Carte("ekg-o3-fv1", "231-20", "signes", "Fibrillation ventriculaire", "truefalse", 2,
    "Fibrillation ventriculaire : aspect ECG et conduite immédiate, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ventricule", "Arrêt cardiaque"],
    "FV",
    "Fibrillation ventriculaire : activité électrique anarchique avec oscillations rapides sans QRS identifiable, qui entraîne un arrêt circulatoire immédiat ; première cause de mort subite de l’adulte, le plus souvent liée à une ischémie myocardique aiguë ; traitement : réanimation cardiopulmonaire et choc électrique externe le plus tôt possible, puis reprise immédiate du massage pour 2 minutes avant nouvelle analyse du rythme.",
    VA, saisie=vrai_faux("V Pas de QRS identifiable | QRS larges réguliers", "V Massage repris aussitôt après le choc | Pouls vérifié avant de reprendre", "F Rythme non choquable | Rythme choquable")))
C(Carte("ekg-o3-nl1", "231-02", "signes", "ECG normal : valeurs", "match", 2,
    "Associer chaque paramètre de l’ECG à sa valeur normale",
    ["Appariement"],
    ["ECG", "Normes"],
    "Normes",
    "ECG normal : vérifier l’identité, l’étalonnage et la vitesse de déroulement (25 mm/s) ; rythme sinusal 60-100/min, chaque QRS est précédé d’une onde P de morphologie constante ; fréquence = 300 divisé par le nombre de grands carreaux entre deux QRS ; PR 120-200 ms ; QRS < 120 ms ; QTc < 440 ms chez l’homme et < 460 ms chez la femme ; axe entre -30° et +90° (au-delà de +110° : déviation droite, surcharge droite).",
    CNEC, saisie=appariement(("PR", "120 à 200 ms"), ("QRS", "< 120 ms"), ("QTc de l’homme", "< 440 ms"), ("Axe du QRS", "-30° à +90°"))))

# --- couverture 2026-12 (vague 48) ---
C(Carte("ekg-p3-cat1", "231-23", "prises-en-charge", "QT long : conduite à tenir", "multiple", 2,
    "QT long découvert sur un ECG : conduite à tenir ?",
    ["Doser kaliémie et magnésémie", "Arrêter les médicaments allongeant le QT", "Enquête familiale si forme congénitale suspectée"],
    ["ECG", "Repolarisation"],
    "Conduite",
    "Devant un QT long : rechercher et corriger une cause acquise (hypokaliémie, hypomagnésémie, hypocalcémie, bradycardie, médicaments : antiarythmiques, macrolides, fluoroquinolones, antipsychotiques) ; arrêter les médicaments allongeant le QT ; QT long sans cause chez un sujet jeune avec syncope d’effort ou antécédent familial de mort subite : QT long congénital, enquête familiale ; torsades : sulfate de magnésium, entraînement électrosystolique, choc électrique si fibrillation ventriculaire.",
    CNEC, saisie=multiple("+Doser kaliémie et magnésémie", "+Arrêter les médicaments allongeant le QT", "+Enquête familiale si forme congénitale suspectée", "Introduire de l’amiodarone en prévention", "Prescrire un macrolide prophylactique")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("ekg-q3-ind1", "231-01", "prises-en-charge", "ECG : indications ciblées", "truefalse", 2,
    "ECG : dyskaliémie, bilan préopératoire et médicaments allongeant le QT, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cœur", "Indications"],
    "Indications",
    "ECG indiqué sans délai : douleur thoracique (dans les 10 minutes suivant le premier contact médical), syncope, palpitations, dyspnée, toute dyskaliémie significative (pour apprécier le retentissement cardiaque) ; avant et pendant certains traitements allongeant le QT ; bilan préopératoire selon le terrain et la chirurgie.",
    CNEC, saisie=vrai_faux("V Dyskaliémie significative : ECG immédiat | Dyskaliémie : ECG inutile si asymptomatique", "V ECG préopératoire selon le terrain | ECG préopératoire pour tous", "V Suivi ECG sous médicament allongeant le QT | Aucun suivi ECG sous ces médicaments")))
C(Carte("ekg-q3-flu2", "231-15", "mecanismes", "Flutter commun : circuit", "unique", 2,
    "Flutter atrial commun : siège du circuit de réentrée ?",
    ["Autour de l’anneau tricuspide"],
    ["ECG", "Oreillette"],
    "Mécanisme",
    "Flutter atrial commun : macro-réentrée dans l’oreillette droite autour de l’anneau tricuspide (isthme cavo-tricuspide) ; ondes F en dents de scie à 300/min en D2, D3, aVF ; conduction 2/1 (FC 150/min) ou variable : toute tachycardie régulière à 150/min doit faire chercher un flutter ; ablation de l’isthme (succès > 90 %).",
    SVT, saisie=unique("+Autour de l’anneau tricuspide", "Autour des veines pulmonaires", "Dans le nœud atrioventriculaire", "Dans le faisceau de His")))
C(Carte("ekg-q3-axe1", "231-02", "seuils", "ECG : axe droit", "unique", 2,
    "ECG de l’adulte : seuil de déviation axiale droite du QRS ?",
    ["110 degrés"],
    ["ECG", "Axe"],
    "Axe",
    "Interprétation d’un ECG : vérifier l’identité, la vitesse de déroulement (25 mm/s) et l’étalonnage ; fréquence = 300 divisé par le nombre de grands carreaux entre deux QRS à 25 mm/s ; rythme sinusal ; axe normal du QRS entre −30° et +90° (déviation gauche au-delà de −30°, déviation droite au-delà de +110° selon les référentiels français) ; PR, QRS, ST, QT.",
    CNEC, saisie=unique("+110 degrés", "150 degrés", "60 degrés", "180 degrés")))
C(Carte("ekg-q3-tdp1", "231-23", "prises-en-charge", "Torsades dégénérées en FV", "unique", 2,
    "Torsades de pointes dégénérant en fibrillation ventriculaire : traitement immédiat ?",
    ["Choc électrique externe"],
    ["Rythme", "Arrêt cardiaque"],
    "Urgence",
    "QT long : corriger une cause acquise (hypokaliémie, hypomagnésémie, médicaments) ; torsades de pointes : sulfate de magnésium IV, correction de la kaliémie, accélération de la fréquence (isoprénaline, entraînement électrosystolique) ; choc électrique si dégénérescence en fibrillation ventriculaire ; antécédent familial de mort subite : QT long congénital.",
    VA, saisie=unique("+Choc électrique externe", "Sulfate de magnésium IV", "Isoprénaline IV", "Massage carotidien")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("ekg-r3-syn1", "231-01", "imagerie", "Syncope : ECG", "unique", 2,
    "Syncope : indication de l’ECG 12 dérivations ?",
    ["Systématique"],
    ["Malaise", "Rythme"],
    "Indication",
    "Indications de l’ECG sans délai : douleur thoracique (dans les 10 minutes suivant le premier contact médical), syncope ou palpitations, dyspnée, dyskaliémie, intoxication ; ECG avant et pendant certains traitements allongeant le QT ; dans l’HTA pour apprécier le retentissement cardiaque.",
    CNEC, saisie=unique("+Systématique", "Si récidive seulement", "Si âge > 65 ans", "Jamais en première intention")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("ekg-ov4-hk1", "231-22", "biologie", "Ondes T amples : kaliémie", "unique", 5,
    "Sous {IEC|spironolactone}, ECG : ondes T amples et pointues : dosage urgent ?",
    ["Kaliémie"],
    ["Potassium", "Repolarisation"],
    "Ondes T",
    "Ondes T amples, pointues et symétriques : premier signe ECG d’hyperkaliémie, suivi d’un allongement du PR, d’un élargissement des QRS, d’un aspect sinusoïdal, de bradycardie puis d’arrêt cardiaque. Doser la kaliémie en urgence sans retarder le traitement si l’ECG est anormal ; causes : insuffisance rénale, IEC, ARA2, spironolactone, AINS.",
    CNEC, saisie=unique("+Kaliémie", "Troponine", "Calcémie", "Magnésémie")))
C(Carte("ekg-ov4-hpk1", "231-22", "biologie", "Hypokaliémie : signes ECG", "unique", 5,
    "Sous thiazidique, ECG : ondes U, ondes T aplaties : trouble ionique ?",
    ["Hypokaliémie"],
    ["Diurétique", "Repolarisation"],
    "Onde U",
    "Hypokaliémie : ondes T aplaties ou négatives, onde U ample, sous-décalage ST, allongement apparent du QT (QU), extrasystoles, risque de torsades de pointes ; causes fréquentes : diurétiques thiazidiques ou de l’anse, vomissements, diarrhées. Hypocalcémie : QT long par allongement du ST ; hypercalcémie : QT court.",
    CNEC, saisie=unique("+Hypokaliémie", "Hyperkaliémie", "Hypocalcémie", "Hypercalcémie")))
C(Carte("ekg-ov4-peri1", "231-24", "maladies", "Péricardite aiguë : ECG", "unique", 4,
    "Douleur thoracique, sus-décalage ST diffus concave sans miroir : diagnostic ?",
    ["Péricardite aiguë"],
    ["Repolarisation", "Diffus"],
    "Sans miroir",
    "Péricardite aiguë : douleur thoracique positionnelle (majorée en décubitus, soulagée penché en avant), frottement ; ECG : sus-décalage ST diffus, concave vers le haut, sans miroir ni onde Q, sous-décalage du PR. L’infarctus donne un sus-décalage systématisé, convexe, avec miroir. Traitement : aspirine ou AINS associés à la colchicine.",
    PERI, saisie=unique("+Péricardite aiguë", "Infarctus du myocarde", "Repolarisation précoce", "Embolie pulmonaire")))
C(Carte("ekg-ov4-mob1", "231-09", "maladies", "BAV 2 Mobitz 1", "unique", 5,
    "Malaises, PR qui s’allonge jusqu’à une onde P bloquée : diagnostic ?",
    ["BAV 2 Mobitz 1"],
    ["PR", "Onde P"],
    "Allongement progressif",
    "BAV du 2e degré Mobitz 1 (Luciani-Wenckebach) : allongement progressif du PR jusqu’à une onde P bloquée, puis le cycle reprend ; souvent nodal, de bon pronostic. Mobitz 2 : onde P bloquée brutalement sans allongement préalable du PR, infranodal, risque de BAV complet, indication de stimulateur. BAV 1 : PR > 200 ms, toutes les P conduites.",
    PACE, saisie=unique("+BAV 2 Mobitz 1", "BAV 2 Mobitz 2", "BAV du premier degré", "BAV complet")))
C(Carte("ekg-ov4-flu1", "231-15", "maladies", "Flutter commun : reconnaissance", "unique", 4,
    "Palpitations, dents de scie négatives en DII, DIII, aVF : diagnostic ?",
    ["Flutter atrial commun"],
    ["Ondes F", "300/min"],
    "Dents de scie",
    "Flutter atrial commun : macroréentrée autour de l’anneau tricuspide, activité atriale régulière à 300/min en dents de scie négatives en DII, DIII, aVF, sans retour à la ligne isoélectrique, souvent conduite en 2/1 (fréquence ventriculaire 150/min). Anticoagulation comme pour la FA ; traitement des récidives : ablation de l’isthme cavo-tricuspide.",
    SVT, saisie=unique("+Flutter atrial commun", "Fibrillation atriale", "Tachycardie jonctionnelle", "Tachycardie sinusale")))
C(Carte("ekg-ov4-tv1", "231-19", "prises-en-charge", "TV mal tolérée : choc", "unique", 5,
    "Tachycardie ventriculaire, PA {60-75}/{35-45} mmHg, marbrures : traitement ?",
    ["Choc électrique externe"],
    ["Tolérance", "Hémodynamique"],
    "Mal tolérée",
    "Tachycardie ventriculaire mal tolérée (hypotension, signes de choc, douleur, insuffisance cardiaque, troubles de conscience) : choc électrique externe synchronisé sous brève anesthésie ; bien tolérée : amiodarone IV possible. Sans pouls : réanimation cardiopulmonaire et défibrillation comme une FV. Manœuvres vagales et adénosine concernent les tachycardies à QRS fins.",
    VA, saisie=unique("+Choc électrique externe", "Amiodarone IV", "Manœuvres vagales", "Adénosine IV")))
C(Carte("ekg-ov4-hvg1", "231-06", "maladies", "HVG électrique", "unique", 5,
    "HTA, indice de Sokolow-Lyon à {38-45} mm : anomalie ?",
    ["Hypertrophie ventriculaire gauche"],
    ["Voltage", "Surcharge"],
    "Plus de 35 mm",
    "Hypertrophie ventriculaire gauche électrique : indice de Sokolow-Lyon (S en V1 + R en V5 ou V6) > 35 mm, ou indice de Cornell > 28 mm chez l’homme et > 20 mm chez la femme, souvent avec troubles de repolarisation de surcharge ; causes : HTA, rétrécissement aortique, cardiomyopathie hypertrophique. L’échocardiographie est plus sensible.",
    CNEC, saisie=unique("+Hypertrophie ventriculaire gauche", "Hypertrophie ventriculaire droite", "Bloc de branche gauche", "Hypertrophie atriale gauche")))
C(Carte("ekg-ov4-wpw1", "231-26", "maladies", "WPW : reconnaissance", "unique", 6,
    "Palpitations, PR court, onde delta, QRS élargis : diagnostic ?",
    ["Wolff-Parkinson-White"],
    ["Voie accessoire", "PR"],
    "Onde delta",
    "Pré-excitation ventriculaire (Wolff-Parkinson-White) : voie accessoire atrioventriculaire ; PR court < 120 ms, onde delta, QRS élargi, troubles secondaires de repolarisation. Risques : tachycardie réciprocante et FA pré-excitée très rapide (ralentisseurs nodaux contre-indiqués). Traitement : ablation de la voie accessoire.",
    SVT, saisie=unique("+Wolff-Parkinson-White", "Bloc de branche gauche", "Syndrome de Brugada", "Syndrome du QT long")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-231-01", "231-03", "imagerie", "Gravité à l’ECG", "unique", 7,
    "ECG : tachycardie à QRS larges dont l’axe tourne, quel trouble ?",
    ["Torsades de pointes"],
    ["QT long", "Hypokaliémie"],
    "Imagerie",
    "Magnésium, puis accélération de la fréquence.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Torsades de pointes", "Fibrillation atriale", "Tachycardie sinusale", "BAV 2")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-231-02", "231-17", "prises-en-charge", "Tachycardie", "unique", 7,
    "Massage carotidien : que vérifier avant ?",
    ["Absence de souffle"],
    ["Un côté à la fois", "Risque d’AVC"],
    "Prise en charge",
    "Éviter aussi après un AVC récent.",
    ("ESC 2019 · Tachycardies supraventriculaires", "https://doi.org/10.1093/eurheartj/ehz467"), saisie=unique("+Absence de souffle", "Absence de goitre", "Vaccination", "Tension aux deux bras")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-231-03", "231-07", "imagerie", "ECG", "unique", 7,
    "Bloc de branche complet : quelle largeur de QRS au minimum ?",
    ["0,12 s"],
    ["Trois petits carreaux", "Incomplet en dessous"],
    "Durée",
    "Entre 0,10 et 0,12 s : incomplet.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+0,12 s", "0,08 s", "0,20 s", "0,04 s")))
C(Carte("v70-231-04", "231-07", "etiologies", "ECG", "unique", 7,
    "Bloc de branche gauche nouveau et douleur thoracique : que suspecter ?",
    ["Occlusion coronaire"],
    ["Critères de Sgarbossa", "Urgence immédiate"],
    "Étiologie",
    "Équivalent de sus-décalage si critères présents.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Occlusion coronaire", "Péricardite", "Hyperkaliémie seule", "Myocardite ancienne")))
C(Carte("v70-231-05", "231-14", "imagerie", "ECG", "unique", 7,
    "Fibrillation atriale : dans quelle dérivation voit-on mieux la trémulation ?",
    ["V1"],
    ["Oreillette droite proche", "Ondes f"],
    "Imagerie",
    "Aussi en DII, DIII, aVF.",
    ("ESC 2024 · Fibrillation atriale", "https://doi.org/10.1093/eurheartj/ehae176"), saisie=unique("+V1", "V6", "aVR", "DI")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-231-06", "231-05", "signes", "ECG", "unique", 7,
    "HVD : quel rapport R/S en V1 ?",
    ["> 1"],
    ["Axe droit", "S profonde en V6"],
    "Seuil",
    "Aussi infarctus postérieur.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+> 1", "< 0,1", "Nul", "Égal à 0,2")))
C(Carte("v70-231-07", "231-28", "signes", "ECG", "unique", 7,
    "Palpitations quotidiennes : quel examen enregistre le rythme sur 24 heures ?",
    ["Holter"],
    ["Symptômes fréquents", "Journal du patient"],
    "Exploration",
    "Rares : moniteur implantable.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Holter", "Moniteur implantable", "Tilt-test", "ECG unique")))
