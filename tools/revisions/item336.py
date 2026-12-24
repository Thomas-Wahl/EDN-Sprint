"""Item 336 · Coma non traumatique chez l’adulte et chez l’enfant."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

CEN = ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr")
REA = ("Collège national des enseignants de réanimation (CeMIR) · Coma non traumatique de l’adulte ; SFMU-SRLF", "https://www.srlf.org")
PED = ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, coma de l’enfant", "https://www.sfpediatrie.com")
ME = ("Code de la santé publique, articles R1232-1 à R1232-4 · Constat de la mort encéphalique ; Agence de la biomédecine", "https://www.agence-biomedecine.fr")

LOT = Lot(items=[336], theme={336: "neuro"}, icone={336: "brain"}, etiquette={336: "Coma non traumatique"})
C = LOT.cartes.append

C(Carte("coma-def", "336-01", "signes", "Définition du coma", "single", 1,
    "Comment définit-on le coma ?",
    ["Altération de la vigilance non réversible par la stimulation"],
    ["Éveil", "Glasgow ≤ 8"],
    "Définition",
    "Le coma est une altération de la vigilance (éveil) et de la conscience que les stimulations ne permettent pas de corriger : le patient a les yeux fermés et ne répond pas de façon adaptée. En pratique, un score de Glasgow inférieur ou égal à 8 définit un coma. Il se distingue de la somnolence (éveil possible par stimulation), du mutisme akinétique, du locked-in syndrome (conscience préservée, communication par les mouvements verticaux des yeux) et des manifestations psychogènes.",
    CEN, saisie=unique("+Vigilance altérée non réversible à la stimulation", "Somnolence réversible à l’appel", "Confusion avec agitation", "Tétraplégie avec conscience préservée")))
C(Carte("coma-meca", "336-02", "mecanismes", "Mécanismes du coma", "match", 2,
    "Associe chaque mécanisme de coma à un exemple.",
    ["Atteinte diffuse des hémisphères : hypoglycémie ; tronc cérébral : AVC du tronc ; engagement : hématome"],
    ["Substance réticulée", "Engagement"],
    "Mécanismes",
    "La vigilance dépend de la substance réticulée activatrice ascendante du tronc cérébral et de ses projections sur les deux hémisphères. Un coma survient en cas d’atteinte diffuse et bilatérale des hémisphères (causes toxiques, métaboliques, anoxiques, infectieuses), d’atteinte directe du tronc cérébral (AVC du tronc, thrombose basilaire, hémorragie du tronc), ou de lésion hémisphérique expansive comprimant le tronc par engagement (hématome, tumeur, œdème).",
    CEN, saisie=appariement(("Atteinte diffuse des hémisphères", "Hypoglycémie"), ("Atteinte directe du tronc cérébral", "Thrombose du tronc basilaire"), ("Compression du tronc par engagement", "Volumineux hématome hémisphérique"))))
C(Carte("coma-glasgow", "336-03", "scores", "Score de Glasgow", "single", 1,
    "Yeux ouverts à la douleur, sons incompréhensibles, retrait à la douleur : score ?",
    ["8"],
    ["Y + V + M", "Meilleure réponse"],
    "Glasgow Coma Scale",
    "Score de Glasgow : ouverture des yeux (Y, 1 à 4 : spontanée 4, au bruit 3, à la douleur 2, aucune 1), réponse verbale (V, 1 à 5 : orientée 5, confuse 4, inappropriée 3, incompréhensible 2, aucune 1), réponse motrice (M, 1 à 6 : obéit 6, orientée 5, évitement ou retrait 4, flexion stéréotypée 3, extension stéréotypée 2, aucune 1). Ici Y2 + V2 + M4 = 8. Le score va de 3 à 15 ; on note la meilleure réponse motrice. Un score pédiatrique adapte la réponse verbale avant 2 ans.",
    CEN, saisie=unique("+8", "6", "9", "10")))
C(Carte("coma-glasgow-enfant", "336-03", "scores", "Glasgow chez l’enfant", "truefalse", 2,
    "Évaluation d’un coma chez le jeune enfant : vrai ou faux ?",
    ["Score de Glasgow pédiatrique adapté avant 2 ans"],
    ["Réponse verbale adaptée", "Cri"],
    "Glasgow pédiatrique",
    "Chez l’enfant de moins de 2 ans, le score de Glasgow est adapté : la réponse verbale est remplacée par le cri, le babillage, les sourires et la poursuite oculaire (5 : babille, sourit, suit du regard ; 1 : aucune réponse), et la réponse motrice tient compte des mouvements spontanés. L’échelle AVPU (Alert, Voice, Pain, Unresponsive) est utilisée pour un tri rapide. Le seuil de 8 garde la même valeur pour définir le coma.",
    PED, saisie=vrai_faux("V La réponse verbale est adaptée avant 2 ans | La réponse verbale est cotée comme chez l’adulte avant 2 ans", "V L’échelle AVPU permet un tri rapide | L’échelle AVPU ne sert pas au tri", "V Un score inférieur ou égal à 8 définit le coma chez l’enfant | Un score de 12 définit le coma chez l’enfant", "F Le score de Glasgow est inutilisable avant 6 ans | Le score de Glasgow est utilisable avec une adaptation pédiatrique", "F La réponse verbale est cotée comme chez l’adulte | La réponse verbale est adaptée à l’âge")))
C(Carte("coma-examen", "336-04", "signes", "Examen neurologique du patient comateux", "multi", 1,
    "Quels éléments recueillir à l’examen neurologique d’un patient comateux ?",
    ["Glasgow, pupilles, réflexes du tronc, signes de localisation, signes méningés, respiration"],
    ["Examen oculaire", "Profondeur du coma"],
    "Examen neurologique",
    "Examen du comateux : score de Glasgow, taille, symétrie et réactivité des pupilles, réflexes du tronc cérébral (photomoteur, cornéen, oculocéphalique, toux), signes de localisation (asymétrie motrice ou du tonus, signe de Babinski, déviation conjuguée du regard), réponses motrices stéréotypées (flexion : décortication ; extension : décérébration), signes méningés, rythme respiratoire, fond d’œil, recherche de mouvements anormaux (crise). Il est répété pour suivre l’évolution.",
    CEN, saisie=multiple("+Taille et réactivité des pupilles", "+Réflexe cornéen", "+Asymétrie motrice", "+Raideur de nuque", "+Rythme respiratoire", "Mesure de la force musculaire contre résistance")))
C(Carte("coma-orientation", "336-05", "signes", "Éléments d’orientation", "match", 1,
    "Associe chaque élément d’orientation au diagnostic évoqué.",
    ["Myosis serré : opiacés ; hémiplégie : lésion focale ; purpura fébrile : méningocoque"],
    ["Myosis", "Témoins"],
    "Orientation",
    "L’anamnèse (entourage, témoins, secours) précise le mode d’installation, les antécédents (diabète, épilepsie, cirrhose, psychiatrie), les traitements et toxiques accessibles, l’environnement (plusieurs victimes et chauffage : CO). Examen : glycémie capillaire, température, purpura, signes méningés, signes de localisation, pupilles (myosis serré bilatéral : opiacés ; mydriase bilatérale : anticholinergiques, tricycliques, anoxie), odeur de l’haleine (alcool, acétone), traces d’injection, ictère et astérixis (encéphalopathie hépatique), morsure de langue (crise).",
    CEN, saisie=appariement(("Myosis serré bilatéral", "Intoxication aux opiacés"), ("Hémiplégie avec déviation du regard", "Lésion cérébrale focale"), ("Fièvre et purpura", "Méningococcémie"), ("Plusieurs victimes dans un logement chauffé", "Intoxication au monoxyde de carbone"))))
C(Carte("coma-me", "336-06", "signes", "Critères de mort encéphalique", "multi", 2,
    "Quels critères cliniques définissent la mort encéphalique en France ?",
    ["Coma aréactif, abolition des réflexes du tronc, absence de ventilation spontanée"],
    ["Capnie", "Paraclinique obligatoire"],
    "Mort encéphalique",
    "Le constat de mort encéphalique repose sur trois critères cliniques simultanés : absence totale de conscience et d’activité motrice spontanée, abolition de tous les réflexes du tronc cérébral, absence de ventilation spontanée vérifiée par une épreuve d’hypercapnie (PaCO2 supérieure à 60 mmHg). Chez un patient ventilé, la confirmation est obligatoire par deux EEG nuls et aréactifs de 30 minutes à 4 heures d’intervalle, ou par une angiographie ou un angioscanner montrant l’arrêt de la circulation encéphalique, en l’absence d’hypothermie et de sédation.",
    ME, saisie=multiple("+Coma aréactif", "+Abolition de tous les réflexes du tronc", "+Absence de ventilation spontanée à l’épreuve d’hypercapnie", "+Confirmation par EEG ou angioscanner", "Mydriase unilatérale réactive", "Persistance de mouvements respiratoires spontanés")))
C(Carte("coma-hypoglycemie", "336-07", "signes", "Signes d’hypoglycémie", "sort", 1,
    "Signe neuroglucopénique ou adrénergique ?",
    ["Neuroglucopénique : confusion, coma, convulsions ; adrénergique : sueurs, tremblements"],
    ["Glycémie capillaire", "Coma agité"],
    "Hypoglycémie",
    "Signes adrénergiques (réaction autonome) : sueurs, tremblements, palpitations, pâleur, faim, anxiété. Signes neuroglucopéniques : troubles du comportement, confusion, troubles visuels, déficit focal parfois trompeur (pseudo-AVC), convulsions, coma souvent agité avec sueurs et signe de Babinski bilatéral. Toute altération de la conscience impose une glycémie capillaire immédiate.",
    REA, saisie=tri("Neuroglucopénique", "Adrénergique", a=["Confusion", "Convulsions", "Hémiparésie transitoire"], b=["Sueurs profuses", "Tremblements", "Palpitations"])))
C(Carte("coma-urgence", "336-08", "prises-en-charge", "Urgences extrêmes devant un coma", "multi", 1,
    "Quelles situations de coma imposent une action immédiate ?",
    ["Engagement, hypoglycémie, état de mal, purpura fulminans, détresse vitale"],
    ["Engagement", "Infection fulminante"],
    "Urgences extrêmes",
    "Urgences extrêmes : détresse respiratoire ou circulatoire, signes d’engagement cérébral (mydriase unilatérale aréactive, troubles neurovégétatifs : bradycardie, HTA, troubles respiratoires), hypoglycémie, état de mal épileptique, purpura fulminans, hypertension intracrânienne, hypothermie ou hyperthermie majeures, intoxication grave (CO, tricycliques). Chez l’enfant, s’y ajoutent la méningite, la maltraitance (bébé secoué) et les maladies métaboliques.",
    REA, saisie=multiple("+Mydriase unilatérale aréactive", "+Hypoglycémie", "+État de mal épileptique", "+Purpura fulminans", "Myosis bilatéral réactif après sédation connue", "Ronflement nocturne sans trouble de vigilance")))
C(Carte("coma-examens", "336-09", "biologie", "Examens complémentaires en urgence", "order", 2,
    "Classe les examens d’un coma sans cause évidente par ordre de réalisation.",
    ["Glycémie capillaire, bilan sanguin et gaz du sang, scanner cérébral, ponction lombaire"],
    ["Glycémie d’abord", "Imagerie avant PL"],
    "Examens en urgence",
    "Glycémie capillaire immédiate ; bilan sanguin : ionogramme, calcémie, urée, créatinine, NFS, hémostase, bilan hépatique, gaz du sang avec lactates, carboxyhémoglobine, alcoolémie, recherche de toxiques orientée, hémocultures si fièvre, bêta-hCG ; ECG ; scanner cérébral sans injection en l’absence de cause métabolique ou toxique évidente, et avant toute ponction lombaire si signes de localisation ou suspicion d’hypertension intracrânienne ; ponction lombaire si fièvre ou syndrome méningé (antibiothérapie immédiate en cas de purpura) ; EEG si suspicion d’état de mal non convulsif.",
    REA, saisie=ordre("Glycémie capillaire", "Bilan sanguin et gaz du sang", "Scanner cérébral sans injection", "Ponction lombaire si fièvre", "EEG si suspicion d’état de mal non convulsif")))
C(Carte("coma-irm", "336-10", "imagerie", "IRM en urgence", "multi", 2,
    "Dans quelles situations une IRM cérébrale en urgence est-elle indiquée devant un coma ?",
    ["Thrombose basilaire, encéphalite, thrombophlébite, scanner normal inexpliqué"],
    ["Tronc cérébral", "Encéphalite"],
    "Indications de l’IRM",
    "L’IRM, plus sensible que le scanner, est indiquée en urgence devant un coma inexpliqué malgré un scanner normal, une suspicion d’AVC du tronc cérébral ou de thrombose basilaire (thrombectomie possible), une encéphalite (herpétique), une thrombophlébite cérébrale, une encéphalopathie postérieure réversible, et chez l’enfant une encéphalomyélite aiguë disséminée.",
    CEN, saisie=multiple("+Suspicion de thrombose basilaire", "+Suspicion d’encéphalite herpétique", "+Suspicion de thrombophlébite cérébrale", "+Coma inexpliqué malgré un scanner normal", "Hypoglycémie corrigée avec réveil complet", "Coma éthylique avec alcoolémie élevée et scanner normal qui s’améliore")))
C(Carte("coma-tdm-hemorragie", "336-11", "imagerie", "Scanner d’une hémorragie intracrânienne", "match", 2,
    "Associe chaque aspect scanographique à l’hémorragie correspondante.",
    ["Lentille biconvexe : extradural ; croissant : sous-dural ; citernes : sous-arachnoïdien"],
    ["Hyperdensité", "Sang frais"],
    "Hémorragie au scanner",
    "Au scanner sans injection, le sang frais est spontanément hyperdense. Hématome intraparenchymateux : hyperdensité arrondie dans le parenchyme (HTA : noyaux gris ; angiopathie amyloïde : lobaire). Hémorragie sous-arachnoïdienne : hyperdensité des citernes de la base, des sillons et des scissures (rupture d’anévrisme). Hématome sous-dural aigu : hyperdensité en croissant, étendue sur l’hémisphère. Hématome extradural : lentille biconvexe, souvent traumatique.",
    CEN, saisie=appariement(("Hyperdensité des citernes de la base", "Hémorragie sous-arachnoïdienne"), ("Hyperdensité en croissant le long de l’hémisphère", "Hématome sous-dural"), ("Hyperdensité en lentille biconvexe", "Hématome extradural"), ("Hyperdensité des noyaux gris chez un hypertendu", "Hématome intraparenchymateux"))))
C(Carte("coma-tdm-engagement", "336-12", "imagerie", "Effet de masse et engagement", "multi", 2,
    "Quels signes scanographiques témoignent d’un effet de masse ?",
    ["Déviation de la ligne médiane, compression ventriculaire, effacement des sillons et citernes"],
    ["Structures déplacées", "Espaces liquidiens comprimés"],
    "Effet de masse",
    "Signes d’effet de masse : effacement des sillons corticaux, compression d’un ventricule latéral, déviation de la ligne médiane (septum pellucidum), dilatation du ventricule controlatéral, effacement des citernes de la base. Engagements : sous-falcoriel (sous la faux du cerveau), temporal ou uncal (compression du III : mydriase homolatérale), des amygdales cérébelleuses dans le trou occipital (troubles respiratoires, arrêt cardiorespiratoire). Ils imposent un avis neurochirurgical urgent.",
    CEN, saisie=multiple("+Déviation de la ligne médiane", "+Compression d’un ventricule latéral", "+Effacement des citernes de la base", "+Effacement des sillons corticaux", "Dilatation symétrique des sillons", "Élargissement des citernes de la base")))
C(Carte("coma-causes", "336-13", "etiologies", "Causes de coma non traumatique", "sort", 1,
    "Cause de coma plutôt toxique ou métabolique, ou plutôt neurologique lésionnelle ?",
    ["Toxique ou métabolique : sans signe focal ; lésionnelle : signes de localisation"],
    ["Signes de localisation", "Pupilles réactives"],
    "Étiologies",
    "Causes toxiques et métaboliques (coma sans signe de localisation, pupilles en général réactives) : intoxications médicamenteuses, alcool, CO, hypoglycémie, hyponatrémie, hypercalcémie, encéphalopathies hépatique, urémique ou hypercapnique, hypothermie, Gayet-Wernicke. Causes neurologiques lésionnelles : AVC ischémique ou hémorragique, hémorragie méningée, méningoencéphalite, état de mal épileptique, tumeur, thrombophlébite. Chez l’enfant : méningite et encéphalite, intoxication accidentelle, hypoglycémie, acidocétose, maladie héréditaire du métabolisme, état de mal, invagination intestinale (léthargie), syndrome hémolytique et urémique.",
    REA, saisie=tri("Toxique ou métabolique", "Neurologique lésionnelle", a=["Intoxication aux benzodiazépines", "Hyponatrémie profonde", "Encéphalopathie hépatique"], b=["Hémorragie méningée", "Thrombose basilaire", "Hématome cérébral"])))
C(Carte("coma-pec", "336-14", "prises-en-charge", "Prise en charge initiale et hypoglycémie", "multi", 1,
    "Quelles mesures initiales devant un coma avec glycémie capillaire à 1,8 mmol/L ?",
    ["PLS ou intubation, glucosé IV, glucagon sans voie veineuse, vitamine B1"],
    ["Resucrage intraveineux", "Alternative intramusculaire"],
    "Prise en charge initiale",
    "Prise en charge symptomatique : liberté des voies aériennes, position latérale de sécurité, oxygène, intubation si Glasgow ≤ 8 ou détresse, voie veineuse, correction des agressions cérébrales secondaires (hypoxie, hypotension, hypercapnie, hyperthermie, dysnatrémie). Hypoglycémie chez l’adulte : glucosé à 30 % IV (30 à 50 mL), relais par glucosé à 10 %, ou glucagon 1 mg IM ou SC en l’absence de voie veineuse (inefficace si épuisement du glycogène : alcool, jeûne) ; vitamine B1 associée chez l’alcoolique ou le dénutri, sans retarder le sucre. Chez l’enfant : glucosé à 10 % 2 à 3 mL/kg IV. Antidotes selon le contexte (naloxone pour les opiacés).",
    REA, saisie=multiple("+Glucosé à 30 % IV", "+Glucagon IM si pas de voie veineuse", "+Vitamine B1 chez l’alcoolique", "+Liberté des voies aériennes", "Attendre la glycémie veineuse du laboratoire", "Insuline rapide IV")))
C(Carte("coma-complications", "336-15", "complications", "Complications du coma et mesures associées", "match", 2,
    "Associe chaque complication du coma à sa mesure.",
    ["Inhalation : protection des voies aériennes ; rhabdomyolyse : hydratation ; HTIC : osmothérapie"],
    ["Inhalation", "Points d’appui"],
    "Mesures associées",
    "Complications et mesures : inhalation et pneumopathie (position latérale, intubation, aspiration), rhabdomyolyse et compressions prolongées (hydratation, surveillance des CPK et de la kaliémie, recherche d’un syndrome des loges), escarres (matelas, changements de position), hypertension intracrânienne (tête surélevée à 30°, osmothérapie par mannitol ou sérum salé hypertonique, avis neurochirurgical), crises (benzodiazépines), kératite (protection oculaire), maladie thromboembolique (prophylaxie), hypothermie (réchauffement).",
    REA, saisie=appariement(("Pneumopathie d’inhalation", "Protection des voies aériennes"), ("Rhabdomyolyse", "Hydratation et surveillance de la kaliémie"), ("Hypertension intracrânienne", "Osmothérapie et tête surélevée"), ("Kératite d’exposition", "Protection oculaire"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "coma-hypoglycemie": "edn-336-07-v58",
    "coma-def": "lot-336-01",
    "coma-meca": "lot-336-02",
    "coma-glasgow": "lot-336-03",
    "coma-examen": "lot-336-04",
    "coma-orientation": "lot-336-05",
    "coma-urgence": "lot-336-08",
    "coma-examens": "lot-336-09",
    "coma-irm": "lot-336-10",
    "coma-causes": "lot-336-13",
    "coma-pec": "lot-336-14",
    "coma-complications": "lot-336-15"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("coma-w-urg", "336-08", "signes", "Urgences extrêmes du coma", "single", 6,
    "Coma avec mydriase unilatérale aréactive : urgence ?",
    ["Engagement cérébral"],
    ["Temporal", "Troisième paire", "Hernie"],
    "Hernie cérébrale",
    "Urgences extrêmes : engagement (mydriase unilatérale, Cushing), détresse respiratoire ou hémodynamique, hypoglycémie, état de mal épileptique, purpura fulminans, méningite, hypothermie, intoxication grave.",
    REA, saisie=unique("+Engagement cérébral", "Intoxication aux opiacés", "Hypoglycémie", "Encéphalopathie hépatique")))
C(Carte("coma-w-hypo-tt", "336-14", "medicaments", "Correction de l’hypoglycémie", "single", 6,
    "Coma hypoglycémique sans voie veineuse : traitement ?",
    ["Glucagon IM"],
    ["Sous-cutané", "Injection", "Diabétique sous insuline"],
    "Alternative",
    "Hypoglycémie avec troubles de conscience : glucosé 30 % IV (adulte 1 à 2 ampoules) puis perfusion de G10 % ; sans voie veineuse : glucagon 1 mg IM ou SC (inefficace si sulfamides, alcool, dénutrition).",
    REA, saisie=unique("+Glucagon IM", "Insuline rapide", "Sucre par la bouche", "Hydrocortisone IV")))
C(Carte("coma-w-exam", "336-04", "signes", "Examen neurologique du coma", "single", 6,
    "Coma : réflexe du tronc témoignant de l’intégrité du mésencéphale ?",
    ["Réflexe photomoteur"],
    ["Pupille", "Lumière", "Troisième paire"],
    "Réflexe pupillaire",
    "Examen du coma : Glasgow, pupilles (taille, symétrie, photomoteur), réflexes du tronc (cornéen, oculocéphalique, toux), signes de localisation, syndrome méningé, respiration.",
    CEN, saisie=unique("+Réflexe photomoteur", "Réflexe rotulien", "Réflexe achilléen", "Réflexe cutané plantaire")))
C(Carte("coma-w-orient", "336-05", "signes", "Orientation devant un coma", "single", 6,
    "Coma avec myosis serré et bradypnée : orientation ?",
    ["Intoxication aux opiacés"],
    ["Naloxone", "Pupilles", "Dépression respiratoire"],
    "Toxidrome",
    "Orientation : myosis + bradypnée = opiacés ; mydriase + convulsions = antidépresseurs tricycliques ; coma calme hypotonique = benzodiazépines ; signes de localisation = lésion structurelle.",
    REA, saisie=unique("+Intoxication aux opiacés", "Intoxication aux tricycliques", "Hypoglycémie", "Intoxication à la cocaïne")))
C(Carte("coma-w-hypo-sign", "336-07", "signes", "Signes de l’hypoglycémie", "single", 6,
    "Hypoglycémie : signe adrénergique ?",
    ["Sueurs"],
    ["Tremblements", "Palpitations", "Système sympathique"],
    "Signe végétatif",
    "Hypoglycémie : signes adrénergiques (sueurs, tremblements, palpitations, faim, anxiété) puis neuroglucopéniques (confusion, troubles du comportement, déficit, convulsions, coma).",
    REA, saisie=unique("+Sueurs", "Confusion", "Convulsions", "Déficit moteur hémicorporel")))
C(Carte("coma-w-examen", "336-09", "imagerie", "Examens complémentaires urgents du coma", "single", 6,
    "Coma inexpliqué : premier examen d’imagerie en urgence ?",
    ["Scanner cérébral sans injection"],
    ["Hémorragie", "Effet de masse", "Rapide"],
    "Imagerie",
    "Coma : glycémie capillaire immédiate, ionogramme, gaz du sang, toxiques, éthanol ; scanner cérébral sans injection en urgence si cause non évidente ; PL si suspicion de méningite (après imagerie si signe de localisation) ; EEG.",
    REA, saisie=unique("+Scanner cérébral sans injection", "Radiographie de crâne", "Échographie transcrânienne", "Angiographie cérébrale conventionnelle")))
C(Carte("coma-w-cause", "336-13", "etiologies", "Causes de coma non traumatique", "single", 6,
    "Coma non traumatique de l’adulte : cause la plus fréquente ?",
    ["Toxique"],
    ["Intoxication", "Médicaments", "Alcool"],
    "Catégorie",
    "Causes de coma non traumatique : toxiques (les plus fréquentes), métaboliques (hypoglycémie, hyponatrémie, encéphalopathie hépatique), vasculaires (AVC), infectieuses (méningo-encéphalite), épileptiques.",
    REA, saisie=unique("+Toxique", "Tumorale", "Psychiatrique", "Génétique")))
C(Carte("coma-w-def", "336-01", "signes", "Définition du coma", "single", 6,
    "Coma : score de Glasgow habituellement retenu ?",
    ["≤ 8"],
    ["Conscience", "Éveil", "Protection des voies aériennes"],
    "Seuil",
    "Coma : altération de la conscience non réversible par stimulation, sans ouverture des yeux ; Glasgow ≤ 8 (indication habituelle d’intubation pour protéger les voies aériennes).",
    CEN, saisie=unique("+≤ 8", "≤ 14", "≤ 12", "≤ 3")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("coma-s-urg1", "336-08", "signes", "Triade de Cushing", "single", 6,
    "Coma avec HTA, bradycardie et irrégularité respiratoire : signification ?",
    ["Engagement imminent"],
    ["Hypertension intracrânienne", "Tronc", "Neurovégétatif"],
    "Urgence extrême",
    "Urgences extrêmes du coma : engagement cérébral (mydriase unilatérale, troubles neurovégétatifs : HTA, bradycardie, troubles respiratoires = réaction de Cushing), hypoglycémie, état de mal épileptique, purpura fulminans, détresse respiratoire ou circulatoire.",
    CEN, saisie=unique("+Engagement imminent", "Crise d’angoisse", "Malaise vagal", "Hypoglycémie modérée")))
C(Carte("coma-s-urg2", "336-08", "prises-en-charge", "Premier geste", "single", 5,
    "Tout coma non expliqué : premier examen biologique au lit ?",
    ["Glycémie capillaire"],
    ["Doigt", "Resucrage", "Immédiat"],
    "Premier geste",
    "Devant tout coma, la glycémie capillaire est le premier geste (hypoglycémie : resucrage IV immédiat) ; puis évaluation des fonctions vitales, recherche d’un engagement, d’un purpura, d’une crise.",
    CEN, saisie=unique("+Glycémie capillaire", "Ionogramme sanguin", "Bilan hépatique complet avec lipase", "Hémocultures")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("coma-q-or1", "336-05", "signes", "Coma tricycliques", "single", 5,
    "Coma avec mydriase, convulsions et QRS élargis : intoxication évoquée ?",
    ["Antidépresseurs tricycliques"],
    ["Stabilisant de membrane", "Anticholinergique", "ECG"],
    "Toxique",
    "Orientation d’un coma : myosis serré + bradypnée = opiacés ; mydriase + convulsions + QRS larges = antidépresseurs tricycliques ; coma calme hypotonique = benzodiazépines ; signes focaux = lésion cérébrale ; l’entourage précise le mode d’installation.",
    ME, saisie=unique("+Antidépresseurs tricycliques", "Benzodiazépines", "Opiacés", "Monoxyde de carbone en milieu clos")))
C(Carte("coma-q-or2", "336-05", "signes", "Coma benzodiazépines", "single", 4,
    "Coma calme, hypotonique, sans signe de localisation : intoxication évoquée ?",
    ["Benzodiazépines"],
    ["Antidote", "Flumazénil", "Sédatif"],
    "Toxique",
    "Le coma calme hypotonique sans signe de localisation évoque une intoxication aux benzodiazépines (antidote : flumazénil, à utiliser avec prudence).",
    ME, saisie=unique("+Benzodiazépines", "Cocaïne", "Antidépresseurs tricycliques", "Neuroleptiques cachectisants")))
C(Carte("coma-q-hy1", "336-14", "medicaments", "Glucosé IV", "single", 5,
    "Coma hypoglycémique de l’enfant : dose de glucosé à 10 % IV ?",
    ["2 à 3 mL/kg"],
    ["Bolus", "Pédiatrie", "Resucrage"],
    "Dose",
    "Coma hypoglycémique : glucosé IV (adulte 1 à 2 ampoules de glucosé à 30 % ; enfant glucosé à 10 % 2 à 3 mL/kg), ou glucagon IM sans voie veineuse ; puis perfusion de glucosé et correction des agressions cérébrales secondaires.",
    PED, saisie=unique("+2 à 3 mL/kg", "0,2 mL/kg", "20 mL/kg", "50 mL/kg en bolus")))
C(Carte("coma-q-hy2", "336-14", "medicaments", "Glucagon : limite", "single", 6,
    "Glucagon inefficace : situation typique en cause ?",
    ["Hypoglycémie aux sulfamides"],
    ["Glycogène", "Insulinosécrétion", "Hypoglycémiant"],
    "Limite",
    "Le glucagon est inefficace quand les réserves de glycogène sont épuisées (jeûne, alcool, insuffisance hépatique) et contre-indiqué sous sulfamides hypoglycémiants, dont il stimule la sécrétion d’insuline.",
    REA, saisie=unique("+Hypoglycémie aux sulfamides", "Hypoglycémie insulinique du diabète de type 1", "Hypoglycémie après effort", "Hypoglycémie du sportif diabétique")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("coma-j-hy1", "336-07", "signes", "Hypoglycémie : déficit focal", "single", 5,
    "Hémiplégie brutale chez un diabétique sous insuline : premier geste ?",
    ["Glycémie capillaire"],
    ["Simulateur", "Bedside", "Sucre"],
    "Geste",
    "Signes de l’hypoglycémie : adrénergiques (sueurs, palpitations, tremblements, faim) et neuroglucopéniques (confusion, troubles du comportement, convulsions, coma, déficit focal parfois trompeur) ; toute altération de la conscience impose une glycémie capillaire immédiate ; correction par sucre oral si conscient, glucosé IV ou glucagon sinon.",
    ME, saisie=unique("+Glycémie capillaire", "IRM cérébrale", "Thrombolyse", "Électroencéphalogramme")))
C(Carte("coma-j-hy2", "336-07", "medicaments", "Resucrage oral", "single", 4,
    "Hypoglycémie chez un patient conscient : correction ?",
    ["15 g de sucre par voie orale"],
    ["Morceaux", "Conscient", "Oral"],
    "Correction",
    "Chez un patient conscient, on donne 15 g de glucides d’absorption rapide (3 morceaux de sucre), puis une collation, en contrôlant la glycémie 15 minutes après.",
    ME, saisie=unique("+15 g de sucre par voie orale", "Glucagon IM", "Glucosé à 30 % IV", "Insuline rapide en sous-cutané")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("coma-g-ex1", "336-04", "signes", "Coma : pupille unilatérale", "single", 6,
    "Coma, mydriase aréactive unilatérale : mécanisme à craindre ?",
    ["Engagement temporal"],
    ["Nerf III", "Hernie"],
    "Gravité",
    "Examen du coma : score de Glasgow, pupilles (taille, symétrie, réflexe photomoteur), réflexes du tronc (cornéen, oculocéphalique), signes de localisation, réponses motrices (décortication, décérébration), syndrome méningé ; mydriase unilatérale aréactive = engagement temporal.",
    CEN, saisie=unique("+Engagement temporal", "Intoxication aux opiacés", "Encéphalopathie hépatique", "Hypoglycémie profonde")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("coma-e-pup1", "336-13", "signes", "Coma métabolique : pupilles", "single", 4,
    "Coma toxique ou métabolique : état habituel des pupilles ?",
    ["Réactives"],
    ["Symétriques", "Sans signe focal", "Réflexe"],
    "Pupilles",
    "Coma toxique ou métabolique : sans signe focal, pupilles en général réactives et symétriques ; signes focaux ou mydriase aréactive unilatérale évoquent une lésion structurelle. Chez l’enfant, penser aussi aux maladies héréditaires du métabolisme.",
    CEN, saisie=unique("+Réactives", "Mydriase fixe unilatérale", "Anisocorie aréactive", "Mydriase bilatérale fixe")))
C(Carte("coma-e-mhm1", "336-13", "etiologies", "Coma du nourrisson", "single", 6,
    "Nourrisson, coma avec hyperammoniémie après un jeûne : cause ?",
    ["Maladie héréditaire du métabolisme"],
    ["Cycle de l’urée", "Ammoniémie", "Décompensation"],
    "Cause",
    "Chez l’enfant, une maladie héréditaire du métabolisme (déficit du cycle de l’urée, acidurie organique) est une cause de coma à évoquer devant une hyperammoniémie ou une acidose inexpliquée.",
    PED, saisie=unique("+Maladie héréditaire du métabolisme", "Méningite tuberculeuse", "Hydrocéphalie", "Épilepsie absence")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("coma-d-def1", "336-01", "maladies", "Coma : définition", "single", 4,
    "Coma : définition ?",
    ["Altération de l’éveil non corrigée par stimulation"],
    ["Glasgow", "Conscience"],
    "Définition",
    "Coma : altération de l’éveil et de la conscience que les stimulations ne permettent pas de corriger ; le patient ne répond pas de façon adaptée ; score de Glasgow inférieur ou égal à 8 (indication habituelle d’intubation pour protéger les voies aériennes). Différencier de l’obnubilation (éveil possible par stimulation), du locked-in syndrome (conscience intacte, communication par les mouvements verticaux des yeux), de l’état végétatif.",
    CEN, saisie=unique("+Altération de l’éveil non corrigée par stimulation", "Somnolence corrigée par la voix", "Confusion avec agitation", "Paralysie des quatre membres")))
C(Carte("coma-d-def2", "336-01", "maladies", "Locked-in", "single", 5,
    "Locked-in syndrome : moyen de communication ?",
    ["Mouvements verticaux des yeux"],
    ["Protubérance", "Tétraplégie"],
    "Communication",
    "Lésion protubérantielle : tétraplégie, conscience intacte ; communication par les mouvements verticaux des yeux et le clignement.",
    CEN, saisie=unique("+Mouvements verticaux des yeux", "Parole", "Mouvements de la main", "Hochements de tête")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("coma-b-exa1", "336-09", "biologie", "Premier examen du coma", "single", 4,
    "Coma : examen immédiat au lit ?",
    ["Glycémie capillaire"],
    ["Hypoglycémie", "Resucrage"],
    "Examen",
    "Coma : glycémie capillaire immédiate ; ionogramme, calcémie, gaz du sang, alcoolémie, recherche de toxiques orientée ; scanner cérébral en urgence ; ponction lombaire (après imagerie si signe de localisation ou suspicion d’hypertension intracrânienne) si syndrome méningé ou fièvre ; antibiothérapie immédiate en cas de purpura ; EEG si suspicion d’état de mal. Imagerie discutée si cause toxique évidente.",
    REA, saisie=unique("+Glycémie capillaire", "Scanner cérébral", "EEG", "Ponction lombaire")))
C(Carte("coma-b-exa2", "336-09", "biologie", "Ponction lombaire et coma", "single", 4,
    "Coma fébrile avec signe de localisation : ordre des examens ?",
    ["Imagerie avant ponction lombaire"],
    ["Engagement", "Antibiotiques"],
    "Ordre",
    "Signe de localisation ou suspicion d’hypertension intracrânienne : imagerie avant la ponction lombaire, avec antibiothérapie et dexaméthasone débutées avant l’imagerie.",
    CEN, saisie=unique("+Imagerie avant ponction lombaire", "Ponction lombaire immédiate", "EEG en premier", "Attendre l’avis neurologique")))
C(Carte("coma-b-gcs1", "336-03", "scores", "Glasgow moteur", "single", 4,
    "Glasgow : flexion stéréotypée (décortication) ?",
    ["M3"],
    ["Moteur", "Anormale"],
    "Score",
    "Glasgow (3 à 15) : yeux 1-4, verbal 1-5, moteur 1-6 ; on note la meilleure réponse motrice. Flexion stéréotypée (décortication) = 3, extension stéréotypée (décérébration) = 2. Coma si ≤ 8. Chez l’enfant, score adapté (réponse verbale selon l’âge, la réponse motrice tient compte des mouvements spontanés) ; le seuil de 8 garde la même valeur.",
    REA, saisie=unique("+M3", "M2", "M4", "M5")))
C(Carte("coma-b-gcs2", "336-03", "scores", "Extension stéréotypée", "single", 4,
    "Glasgow : extension stéréotypée (décérébration) ?",
    ["M2"],
    ["Moteur", "Gravité"],
    "Score",
    "L’extension stéréotypée (décérébration) vaut 2 ; la flexion stéréotypée 3 ; l’évitement 4 ; l’orientation 5 ; l’obéissance 6.",
    REA, saisie=unique("+M2", "M3", "M1", "M4")))
C(Carte("coma-b-gcs3", "336-03", "scores", "Glasgow pédiatrique", "single", 5,
    "Glasgow pédiatrique : seuil de coma ?",
    ["≤ 8"],
    ["Enfant", "Adapté"],
    "Seuil",
    "Le score de Glasgow pédiatrique adapte la réponse verbale à l’âge ; le seuil de 8 garde la même valeur pour définir le coma.",
    PED, saisie=unique("+≤ 8", "≤ 12", "≤ 5", "≤ 10")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("coma-r-me1", "336-06", "maladies", "Mort encéphalique", "truefalse", 5,
    "Confirmer une mort encéphalique : vrai ou faux ?",
    ["Évaluer"],
    ["Tronc", "Apnée"],
    "Critères",
    "Trois critères cliniques simultanés : absence totale de conscience et d’activité motrice spontanée, abolition de tous les réflexes du tronc cérébral, absence de ventilation spontanée (épreuve d’hypercapnie, PaCO2 supérieure à 60 mmHg). Confirmation obligatoire par deux EEG nuls et aréactifs de 30 minutes à au moins 4 heures d’intervalle, ou par un angioscanner montrant l’arrêt de la circulation encéphalique.",
    ME, saisie=vrai_faux("V Épreuve d’hypercapnie : PaCO2 > 60 mmHg | Épreuve d’hypercapnie : PaCO2 > 30 mmHg", "V Deux EEG à au moins 4 h d’intervalle | Un EEG unique de 5 minutes", "V Angioscanner : arrêt circulatoire encéphalique | Angioscanner : hémorragie encéphalique")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("coma-i-cpl1", "336-15", "prises-en-charge", "Coma : mesures associées", "match", 5,
    "Complication du coma et mesure : appariez.",
    ["Appariement"],
    ["Réanimation", "Prévention"],
    "Mesures",
    "Inhalation : position latérale de sécurité, intubation si GCS ≤ 8. HTIC : tête surélevée à 30°, sérum salé hypertonique ou mannitol, avis neurochirurgical. Compressions prolongées (rhabdomyolyse) : recherche d’un syndrome des loges, hydratation. Escarres : changements de position, matelas adapté.",
    REA, saisie=appariement(("Inhalation", "Position latérale"), ("HTIC", "Sérum salé hypertonique"), ("Compression prolongée", "Recherche de syndrome des loges"), ("Escarres", "Changements de position"))))
C(Carte("coma-i-cpl2", "336-15", "complications", "Coma prolongé au sol", "multiple", 4,
    "Coma découvert au sol après plusieurs heures : complications à rechercher ?",
    ["Rhabdomyolyse", "Syndrome des loges", "Hypothermie", "Pneumopathie d’inhalation"],
    ["CPK", "Compression"],
    "Au sol",
    "Après une immobilisation prolongée : compressions prolongées avec rhabdomyolyse (CPK, kaliémie, insuffisance rénale), syndrome des loges, escarres, hypothermie, pneumopathie d’inhalation, déshydratation.",
    REA, saisie=multiple("+Rhabdomyolyse", "+Syndrome des loges", "+Hypothermie", "+Pneumopathie d’inhalation", "Hypercalcémie", "Polyglobulie")))
C(Carte("coma-i-irm1", "336-10", "imagerie", "Coma : IRM en urgence", "multiple", 5,
    "Coma : indications de l’IRM en urgence ?",
    ["Encéphalite", "Thrombose veineuse cérébrale", "Encéphalopathie postérieure réversible", "Encéphalomyélite aiguë disséminée chez l’enfant"],
    ["Scanner normal", "Diffusion"],
    "IRM",
    "Après un scanner non contributif : IRM en urgence pour un AVC du tronc ou de la fosse postérieure, une encéphalite, une thrombose veineuse cérébrale, une encéphalopathie postérieure réversible (PRES), une encéphalopathie de Gayet-Wernicke, et chez l’enfant une encéphalomyélite aiguë disséminée.",
    CEN, saisie=multiple("+Encéphalite", "+Thrombose veineuse cérébrale", "+Encéphalopathie postérieure réversible", "+Encéphalomyélite aiguë disséminée chez l’enfant", "Intoxication aux benzodiazépines", "Hypoglycémie corrigée")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("coma-l-eng1", "336-12", "imagerie", "Effet de masse et engagements", "match", 3,
    "Engagement et signe scanographique : appariez.",
    ["Appariement"],
    ["Neurochirurgie", "Hypertension intracrânienne"],
    "Engagements",
    "Signes d’effet de masse : déviation de la ligne médiane et du septum pellucidum, effacement des sillons et du ventricule homolatéral, dilatation du ventricule controlatéral. Engagement sous-falcoriel : cingulum sous la faux du cerveau. Engagement temporal : uncus dans la fente de Bichat. Engagement amygdalien : amygdales cérébelleuses dans le trou occipital. Ils imposent un avis neurochirurgical urgent.",
    REA, saisie=appariement(("Sous-falcoriel", "Sous la faux du cerveau"), ("Temporal", "Uncus dans la fente de Bichat"), ("Amygdalien", "Trou occipital"))))
C(Carte("coma-l-eng2", "336-12", "imagerie", "Signes d’effet de masse", "multiple", 3,
    "Scanner cérébral : signes d’effet de masse ?",
    ["Déviation du septum pellucidum", "Dilatation du ventricule controlatéral", "Effacement des sillons"],
    ["Cerveau", "Ligne médiane"],
    "Signes",
    "Signes d’effet de masse : déviation de la ligne médiane et du septum pellucidum, effacement des sillons et des citernes, compression du ventricule homolatéral et dilatation du ventricule controlatéral (blocage du foramen de Monro).",
    CEN, saisie=multiple("+Déviation du septum pellucidum", "+Dilatation du ventricule controlatéral", "+Effacement des sillons", "Élargissement des sillons", "Ventricules symétriques")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("coma-a-tdm1", "336-11", "imagerie", "Hémorragie intracrânienne au scanner", "truefalse", 3,
    "Scanner cérébral sans injection : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sang", "Densité"],
    "Sémiologie",
    "Au scanner sans injection, le sang frais est spontanément hyperdense : hématome intraparenchymateux arrondi (HTA, angiopathie amyloïde) ou hémorragie méningée dans les citernes et les scissures (rupture d’anévrisme).",
    CEN, saisie=vrai_faux("V Sang frais hyperdense | Sang frais hypodense", "V Anévrisme : sang dans les scissures | Anévrisme : sang en lentille sous la voûte", "V Angiopathie amyloïde : hématome lobaire | Angiopathie amyloïde : infarctus lacunaire")))
C(Carte("coma-a-mec1", "336-02", "mecanismes", "Mécanismes du coma", "multiple", 3,
    "Coma : lésions ou dysfonctions pouvant le provoquer ?",
    ["Substance réticulée du tronc", "Atteinte bihémisphérique diffuse"],
    ["Vigilance", "Éveil"],
    "Mécanismes",
    "La vigilance dépend de la substance réticulée activatrice ascendante du tronc cérébral et de ses projections sur les deux hémisphères : coma par lésion du tronc ou atteinte bihémisphérique diffuse (causes toxiques, métaboliques, anoxiques, infectieuses). Une lésion corticale unilatérale ne suffit pas.",
    CEN, saisie=multiple("+Substance réticulée du tronc", "+Atteinte bihémisphérique diffuse", "Lésion corticale unilatérale limitée", "Atteinte de la moelle cervicale basse")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("coma-c-ori1", "336-05", "signes", "Orientation devant un coma", "multiple", 3,
    "Coma : éléments d’orientation au premier examen ?",
    ["Glycémie capillaire", "Signes de localisation", "Odeur de l’haleine", "Traces d’injection"],
    ["Conscience", "Examen"],
    "Anamnèse",
    "L’entourage précise le mode d’installation et les toxiques accessibles ; glycémie capillaire immédiate ; signes de localisation = lésion structurelle ; odeur de l’haleine (alcool, cétose), traces d’injection.",
    CEN, saisie=multiple("+Glycémie capillaire", "+Signes de localisation", "+Odeur de l’haleine", "+Traces d’injection", "Ponction lombaire en premier", "Électromyogramme")))
C(Carte("coma-c-ori2", "336-05", "signes", "Coma avec signe de localisation", "unique", 3,
    "Coma avec hémiplégie : orientation ?",
    ["Lésion structurelle cérébrale"],
    ["Conscience", "Focal"],
    "Sémiologie",
    "Un signe de localisation oriente vers une lésion structurelle (AVC, hématome, tumeur) ; un coma toxique ou métabolique est classiquement sans signe de localisation (hors hypoglycémie, qui peut en donner).",
    CEN, saisie=unique("+Lésion structurelle cérébrale", "Intoxication aux benzodiazépines", "Coma éthylique pur", "Encéphalopathie hépatique")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("coma-p-urg1", "336-08", "prises-en-charge", "Urgences extrêmes du coma", "multiple", 3,
    "Coma : urgences extrêmes à identifier d’emblée ?",
    ["Hypoglycémie", "Engagement cérébral", "Détresse respiratoire"],
    ["Conscience", "Urgence"],
    "Priorités",
    "Évaluation des fonctions vitales puis glycémie capillaire (resucrage IV immédiat) ; signes d’engagement : mydriase unilatérale, troubles neurovégétatifs (HTA, bradycardie, troubles respiratoires = réaction de Cushing) traduisant une hypertension intracrânienne ; purpura fulminans ; état de mal.",
    REA, saisie=multiple("+Hypoglycémie", "+Engagement cérébral", "+Détresse respiratoire", "Hypercholestérolémie", "Hyperuricémie")))
C(Carte("coma-p-urg2", "336-08", "signes", "Réaction de Cushing", "unique", 4,
    "Coma avec HTA, bradycardie et troubles respiratoires : signification ?",
    ["Engagement par hypertension intracrânienne"],
    ["Conscience", "Crâne"],
    "Sémiologie",
    "La triade HTA, bradycardie, troubles respiratoires (réaction de Cushing) traduit une hypertension intracrânienne avec engagement imminent : urgence neurochirurgicale.",
    CEN, saisie=unique("+Engagement par hypertension intracrânienne", "Intoxication aux bêtabloquants", "Hypothyroïdie sévère", "Malaise vagal")))
C(Carte("coma-p-hyp1", "336-14", "medicaments", "Hypoglycémie et coma", "truefalse", 3,
    "Hypoglycémie avec troubles de conscience : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sucre", "Urgence"],
    "Traitement",
    "Resucrage IV par glucosé à 30 %, relais par glucosé à 10 % ; glucagon IM/SC si pas de voie veineuse, mais inefficace quand les réserves de glycogène sont épuisées (alcool, jeûne, insuffisance hépatique) ; position latérale de sécurité, correction des agressions cérébrales secondaires.",
    ME, saisie=vrai_faux("V Relais par glucosé à 10 % | Relais par sérum physiologique", "V Glucagon inefficace si glycogène épuisé | Glucagon efficace quelle que soit la cause", "V Position latérale de sécurité | Décubitus ventral")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("coma-n2-hypo1", "336-07", "prises-en-charge", "Resucrage d’une hypoglycémie", "truefalse", 2,
    "Hypoglycémie chez un patient conscient : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Glucose", "Sucre"],
    "Resucrage",
    "Toute altération de la conscience impose une glycémie capillaire immédiate. Patient conscient : 15 g de glucides d’absorption rapide (3 morceaux de sucre, 150 mL de jus), contrôle de la glycémie 15 minutes après, puis collation. Signes : réaction autonome (sueurs, tremblements), neuroglucopénie (confusion, déficit focal parfois trompeur).",
    CEN, saisie=vrai_faux("V 15 g de glucides rapides | 50 g de glucides lents", "V Contrôle glycémique 15 min après | Contrôle glycémique 2 h après", "V Déficit focal possible | Déficit focal : élimine l’hypoglycémie")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("coma-r2-exa1", "336-04", "signes", "Examen du patient comateux", "multiple", 3,
    "Éléments de l’examen neurologique d’un patient dans le coma ?",
    ["Score de Glasgow", "Pupilles", "Réflexes du tronc cérébral", "Signes de localisation"],
    ["Coma", "Examen"],
    "Examen",
    "Examen du comateux : score de Glasgow, pupilles (taille, symétrie, réflexe photomoteur), déviation conjuguée du regard, réflexes du tronc cérébral (cornéen, oculocéphalique), réponses motrices stéréotypées (décortication, décérébration), signes de localisation, raideur méningée, recherche de mouvements anormaux. Il est répété pour suivre l’évolution.",
    CEN, saisie=multiple("+Score de Glasgow", "+Pupilles", "+Réflexes du tronc cérébral", "+Signes de localisation", "Test de Romberg", "Épreuve doigt-nez")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("coma-s2-gcs1", "336-03", "scores", "Score de Glasgow", "match", 2,
    "Associer chaque réponse motrice à son score de Glasgow.",
    ["Appariement"],
    ["Coma", "Motricité"],
    "Glasgow",
    "Score de Glasgow de 3 à 15 (yeux 1-4, verbal 1-5, moteur 1-6) ; on note la meilleure réponse motrice : obéit 6, orientée 5, évitement 4, flexion stéréotypée 3, extension stéréotypée 2, aucune 1. Coma si GCS ≤ 8. Chez l’enfant, score adapté (verbal selon l’âge) ; le seuil de 8 garde la même valeur.",
    CEN, saisie=appariement(("Obéit aux ordres", "6"), ("Flexion stéréotypée", "3"), ("Extension stéréotypée", "2"), ("Localise la douleur", "5"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("coma-w2-bil1", "336-09", "biologie", "Examens urgents devant un coma", "multiple", 2,
    "Coma inexpliqué : examens en urgence ?",
    ["Glycémie capillaire", "Scanner cérébral", "Ionogramme et calcémie"],
    ["Conscience", "Urgence"],
    "Bilan",
    "Devant un coma : glycémie capillaire immédiate, ionogramme, calcémie, fonction rénale, gaz du sang, recherche de toxiques orientée, scanner cérébral (sauf cause toxique ou métabolique évidente), ponction lombaire si fièvre après imagerie si HTIC suspectée.",
    CEN, saisie=multiple("+Glycémie capillaire", "+Scanner cérébral", "+Ionogramme et calcémie", "IRM médullaire", "Électromyogramme")))
C(Carte("coma-w2-gcs1", "336-01", "seuils", "Glasgow et intubation", "unique", 2,
    "Score de Glasgow faisant habituellement intuber ?",
    ["≤ 8"],
    ["Conscience", "Voies aériennes"],
    "Seuil",
    "Coma : absence d’éveil, ne répond pas de façon adaptée aux stimulations. Un score de Glasgow inférieur ou égal à 8 est une indication habituelle d’intubation pour protéger les voies aériennes.",
    CEN, saisie=unique("+≤ 8", "≤ 12", "≤ 14", "≤ 4")))
C(Carte("coma-w2-dif1", "336-01", "signes", "Diagnostics différentiels du coma", "match", 3,
    "Associer chaque état à sa description.",
    ["Appariement"],
    ["Vigilance", "Tronc"],
    "Distinction",
    "Coma : absence d’éveil, yeux fermés, aucune réponse adaptée. Locked-in syndrome : conscience conservée, communication par verticalité oculaire (lésion protubérantielle). Mutisme akinétique : éveil sans initiative motrice. Somnolence : éveil obtenu par une stimulation simple.",
    CEN, saisie=appariement(("Coma", "Yeux fermés, pas d’éveil"), ("Locked-in syndrome", "Conscience conservée, regard vertical"), ("Mutisme akinétique", "Éveil sans initiative motrice"), ("Somnolence", "Éveil par stimulation simple"))))

# --- couverture 2026-12 (vague 32) ---
C(Carte("coma-z2-met1", "336-05", "signes", "Coma métabolique", "unique", 2,
    "Coma métabolique : signe neurologique attendu ?",
    ["Absence de signe de localisation"],
    ["Coma", "Conscience"],
    "Orientation",
    "Un coma métabolique (hypoglycémie, encéphalopathie hépatique, hyponatrémie) est classiquement sans signe de localisation ; l’entourage précise le mode d’installation, les toxiques accessibles ; morsure de langue orientant vers une crise convulsive.",
    CEN, saisie=unique("+Absence de signe de localisation", "Hémiplégie franche", "Mydriase unilatérale fixe et aréactive", "Signe de Babinski unilatéral")))
C(Carte("coma-z2-cus1", "336-08", "signes", "Triade de Cushing", "unique", 2,
    "Coma : triade HTA, bradycardie, troubles respiratoires ?",
    ["Triade de Cushing"],
    ["Coma", "Engagement"],
    "Triade",
    "HTA, bradycardie et troubles respiratoires = réaction de Cushing, témoin d’une hypertension intracrânienne avec engagement imminent. Urgences extrêmes du coma : engagement, hypoglycémie (resucrage IV immédiat), état de mal, troubles neurovégétatifs ou hyperthermie majeures ; évaluation des fonctions vitales.",
    CEN, saisie=unique("+Triade de Cushing", "Triade de Beck", "Syndrome de Claude Bernard-Horner", "Triade de Charcot")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("coma-a3-pup1", "336-13", "signes", "Coma : mydriase unilatérale", "unique", 2,
    "Coma avec mydriase aréactive unilatérale : orientation ?",
    ["Lésion structurelle avec engagement"],
    ["Pupilles", "Conscience"],
    "Orientation",
    "Causes de coma non traumatique : toxiques (les plus fréquentes), métaboliques (hypoglycémie, hyponatrémie, encéphalopathie hépatique, Gayet-Wernicke), infectieuses, état de mal épileptique, vasculaires et tumorales. Pupilles réactives : plutôt toxique ou métabolique ; signes de localisation ou mydriase aréactive unilatérale évoquent une lésion structurelle (engagement). Chez l’enfant, une maladie héréditaire du métabolisme (déficit du cycle de l’urée) est une cause de coma à évoquer devant une hyperammoniémie.",
    CEN, saisie=unique("+Lésion structurelle avec engagement", "Intoxication aux opiacés", "Hypoglycémie profonde sous insuline rapide", "Encéphalopathie hépatique")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("coma-c3-sulf1", "336-14", "medicaments", "Hypoglycémie aux sulfamides", "unique", 3,
    "Hypoglycémie aux sulfamides : pourquoi éviter le glucagon ?",
    ["Il stimule la sécrétion d’insuline"],
    ["Glucose", "Sulfamide"],
    "Raison",
    "Hypoglycémie avec troubles de conscience : glucosé 30 % IV (enfant : glucosé 10 % 2-3 mL/kg), puis perfusion de glucosé ; glucagon IM ou intranasal sans voie veineuse ; le glucagon est inefficace ou délétère dans l’hypoglycémie aux sulfamides, dont il stimule la sécrétion d’insuline ; prise en charge symptomatique : PLS ou intubation, correction des agressions cérébrales secondaires, sans retarder le sucre.",
    REA, saisie=unique("+Il stimule la sécrétion d’insuline", "Il est allergisant", "Il provoque une hyperkaliémie", "Il est contre-indiqué chez le diabétique")))
C(Carte("coma-c3-neu1", "336-07", "signes", "Hypoglycémie : pièges neurologiques", "multiple", 2,
    "Hypoglycémie : manifestations neuroglucopéniques possibles ?",
    ["Troubles visuels", "Signe de Babinski bilatéral", "Troubles du comportement"],
    ["Glucose", "Neurologie"],
    "Manifestations",
    "Hypoglycémie : signes adrénergiques (réaction autonome : sueurs, tremblements, palpitations, faim) puis neuroglucopéniques (troubles du comportement, confusion, troubles visuels, déficit focal, convulsions, coma, signe de Babinski bilatéral) ; toute altération de la conscience impose une glycémie capillaire immédiate ; correction orale chez le patient conscient (15 g de sucre, 3 morceaux de sucre).",
    CEN, saisie=multiple("+Troubles visuels", "+Signe de Babinski bilatéral", "+Troubles du comportement", "Sueurs profuses", "Tremblement")))
C(Carte("coma-c3-pl1", "336-09", "biologie", "Coma fébrile : ponction lombaire", "unique", 3,
    "Coma fébrile avec purpura : conduite ?",
    ["Antibiothérapie immédiate"],
    ["Coma", "Méningite"],
    "Conduite",
    "Examens d’un coma : glycémie capillaire immédiate, ionogramme, calcémie, gaz du sang, recherche de toxiques orientée ; scanner cérébral sans injection (imagerie discutée si cause toxique évidente) ; ponction lombaire si fièvre, après imagerie si HTIC suspectée ; antibiothérapie immédiate en cas de purpura ; antibiotiques et dexaméthasone débutées avant l’imagerie si la ponction est différée.",
    CEN, saisie=unique("+Antibiothérapie immédiate", "Scanner puis attente des résultats", "Ponction lombaire avant le traitement", "IRM cérébrale avant antibiotique")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("coma-d3-tronc1", "336-04", "signes", "Coma : réflexes du tronc", "match", 3,
    "Réflexe du tronc et niveau exploré : appariez.",
    ["Appariement"],
    ["Coma", "Tronc cérébral"],
    "Réflexes",
    "Examen neurologique du coma : Glasgow, pupilles (taille, symétrie, réflexe photomoteur), réflexes du tronc étagés (fronto-orbiculaire : jonction diencéphalo-mésencéphalique ; photomoteur : mésencéphale ; cornéen : protubérance ; oculo-céphalique : protubérance ; oculo-cardiaque : bulbe), réponse motrice, signes de localisation, ventilation, raideur méningée.",
    CEN, saisie=appariement(("Photomoteur", "Mésencéphale"), ("Cornéen", "Protubérance"), ("Oculo-cardiaque", "Bulbe"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("coma-e3-me1", "336-06", "methodologie", "Mort encéphalique : confirmation", "multiple", 2,
    "Mort encéphalique : examens de confirmation possibles ?",
    ["Deux EEG nuls et aréactifs", "Angioscanner cérébral", "Épreuve d’hypercapnie"],
    ["Cerveau", "Décès"],
    "Examens",
    "Constat de mort encéphalique en France : coma aréactif, abolition de tous les réflexes du tronc cérébral, absence de ventilation spontanée (épreuve d’hypercapnie) ; confirmation par deux EEG nuls et aréactifs de 30 minutes à 4 h d’intervalle ou une angiographie cérébrale (angioscanner) montrant l’arrêt de la circulation encéphalique ; procès-verbal signé.",
    ME, saisie=multiple("+Deux EEG nuls et aréactifs", "+Angioscanner cérébral", "+Épreuve d’hypercapnie", "IRM de diffusion", "Radiographie du crâne")))
C(Carte("coma-e3-cpl1", "336-15", "prises-en-charge", "Coma : prévention des complications", "multiple", 2,
    "Patient comateux : mesures préventives ?",
    ["Protection oculaire", "Prévention des escarres", "Prophylaxie thromboembolique"],
    ["Conscience", "Réanimation"],
    "Mesures",
    "Mesures associées des complications du coma : protection des voies aériennes (PLS, intubation si Glasgow ≤ 8, inhalation), prévention des escarres (matelas, retournements), prophylaxie thromboembolique, protection oculaire (kératite d’exposition), sonde gastrique, hydratation et nutrition, rhabdomyolyse (hydratation), hypothermie.",
    REA, saisie=multiple("+Protection oculaire", "+Prévention des escarres", "+Prophylaxie thromboembolique", "Sédation profonde de principe", "Alimentation orale forcée")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("coma-f3-or1", "336-05", "signes", "Coma : signes de localisation", "unique", 3,
    "Coma avec mydriase aréactive unilatérale : hypothèse prioritaire ?",
    ["Engagement temporal"],
    ["Coma", "Pupilles"],
    "Orientation",
    "Coma : examen des pupilles : mydriase aréactive unilatérale = engagement temporal (compression du III) jusqu’à preuve du contraire, urgence neurochirurgicale ; myosis serré bilatéral : opiacés ou lésion protubérantielle ; mydriase bilatérale : anoxie, intoxication anticholinergique.",
    CEN, saisie=unique("+Engagement temporal", "Intoxication aux opiacés", "Coma hypoglycémique simple", "Encéphalopathie hépatique")))
C(Carte("coma-f3-urg1", "336-08", "prises-en-charge", "Coma : gestes immédiats", "multiple", 2,
    "Coma inexpliqué : gestes immédiats ?",
    ["Glycémie capillaire", "Liberté des voies aériennes", "Thiamine si alcoolisme"],
    ["Coma", "Urgence"],
    "Gestes",
    "Coma : urgence : liberté des voies aériennes et position latérale de sécurité, glycémie capillaire immédiate (glucosé si hypoglycémie), thiamine si alcoolisme ou dénutrition, naloxone si suspicion d’opiacés, intubation si GCS ≤ 8 ou détresse, scanner cérébral, recherche d’une méningite (antibiothérapie sans délai si purpura ou fièvre).",
    REA, saisie=multiple("+Glycémie capillaire", "+Liberté des voies aériennes", "+Thiamine si alcoolisme", "Ponction lombaire avant tout", "IRM médullaire")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("coma-g3-meta1", "336-13", "etiologies", "Coma métabolique : causes", "multiple", 2,
    "Causes métaboliques de coma non traumatique ?",
    ["Hyponatrémie", "Encéphalopathie hépatique", "Hypercapnie"],
    ["Coma", "Métabolisme"],
    "Causes",
    "Coma non traumatique de l’adulte : toxiques (première cause : alcool, benzodiazépines, opiacés, CO), métaboliques (hypoglycémie, hyponatrémie, hypercalcémie, encéphalopathie hépatique, urémique, hypercapnie, acidocétose, hypothyroïdie), infectieux (méningite, encéphalite), vasculaires, épileptiques (état de mal non convulsif).",
    CEN, saisie=multiple("+Hyponatrémie", "+Encéphalopathie hépatique", "+Hypercapnie", "Hyperkaliémie isolée", "Hyperthyroïdie infraclinique")))
C(Carte("coma-g3-gcs1", "336-04", "scores", "Score de Glasgow : réponse motrice", "match", 2,
    "Réponse motrice et cotation du Glasgow : appariez.",
    ["Appariement"],
    ["Coma", "Score"],
    "Glasgow",
    "Score de Glasgow : yeux (1-4), verbal (1-5), moteur (1-6) : obéit à l’ordre 6, localise la douleur 5, évitement (flexion adaptée) 4, flexion stéréotypée (décortication) 3, extension stéréotypée (décérébration) 2, aucune 1 ; score de 3 à 15 ; coma si ≤ 8.",
    CEN, saisie=appariement(("Obéit à l’ordre", "6"), ("Localise la douleur", "5"), ("Décortication", "3"), ("Décérébration", "2"))))
C(Carte("coma-g3-hyp1", "336-14", "prises-en-charge", "Hypoglycémie aux sulfamides", "multiple", 3,
    "Hypoglycémie aux sulfamides : particularités de prise en charge ?",
    ["Surveillance prolongée", "Perfusion glucosée continue", "Éviter le glucagon"],
    ["Glycémie", "Iatrogénie"],
    "Sulfamides",
    "Coma hypoglycémique : glucosé 30 % IV (adulte) ou 10 % (enfant 2-3 mL/kg), glucagon IM si pas de voie veineuse (inefficace si épuisement du glycogène : alcool, jeûne, et à éviter avec les sulfamides qui stimulent l’insuline) ; sulfamides : hospitalisation, perfusion glucosée prolongée, surveillance ≥ 24-48 h (demi-vie longue).",
    REA, saisie=multiple("+Surveillance prolongée", "+Perfusion glucosée continue", "+Éviter le glucagon", "Retour à domicile après resucrage", "Seconde dose de sulfamide le soir")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("coma-h3-ex1", "336-09", "imagerie", "Coma : examens urgents", "multiple", 3,
    "Coma fébrile : séquence des examens en urgence ?",
    ["Antibiothérapie avant imagerie si ponction différée", "EEG si état de mal non convulsif suspecté", "Ponction lombaire après imagerie si HTIC"],
    ["Cerveau", "Fièvre"],
    "Examens",
    "Coma : imagerie cérébrale sauf cause toxique évidente ; ponction lombaire si fièvre, après imagerie si HTIC suspectée ; antibiothérapie et dexaméthasone débutées avant l’imagerie si la ponction est différée ; antibiothérapie immédiate en cas de purpura ; EEG si suspicion d’état de mal non convulsif ; recherche de toxiques orientée.",
    CEN, saisie=multiple("+Antibiothérapie avant imagerie si ponction différée", "+EEG si état de mal non convulsif suspecté", "+Ponction lombaire après imagerie si HTIC", "Ponction lombaire avant l’imagerie en cas d’HTIC", "Attendre la fin de l’imagerie pour tout traitement")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("coma-j3-hypo1", "336-07", "prises-en-charge", "Hypoglycémie : correction", "truefalse", 1,
    "Hypoglycémie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sucre", "Conscience"],
    "Hypoglycémie",
    "Toute altération de la conscience impose une glycémie capillaire immédiate ; signes : réaction autonome (sueurs, tremblements, palpitations, faim) puis neuroglucopénie, coma souvent agité avec sueurs ; correction par sucre oral si conscient (15 g, 3 morceaux de sucre) puis une collation, sinon glucosé IV ou glucagon.",
    REA, saisie=vrai_faux("V Glycémie capillaire devant toute altération de conscience | Glycémie réservée au diabète connu", "V Sucre oral si conscient | Glucagon même si conscient", "F Coma hypoglycémique calme et sec | Coma souvent agité avec sueurs")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("coma-l3-ori1", "336-05", "signes", "Coma : orientation", "match", 2,
    "Associer chaque élément d’un coma à son orientation",
    ["Appariement"],
    ["Conscience", "Coma"],
    "Orientation",
    "Orientation d’un coma : l’entourage précise le mode d’installation, les antécédents, les toxiques accessibles ; morsure de langue et perte d’urines : crise convulsive ; coma calme hypotonique sans signe de localisation : benzodiazépines ; mydriase + convulsions + QRS larges : antidépresseurs tricycliques ; myosis serré et bradypnée : opioïdes ; astérixis : encéphalopathie hépatique ; le flumazénil est à utiliser avec prudence.",
    CEN, saisie=appariement(("Morsure latérale de langue", "Crise convulsive"), ("Coma calme hypotonique", "Benzodiazépines"), ("Mydriase et QRS larges", "Tricycliques"), ("Myosis serré et bradypnée", "Opioïdes"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("coma-m3-urg1", "336-08", "prises-en-charge", "Coma : urgences extrêmes", "order", 2,
    "Coma : remettre les premiers gestes dans l’ordre",
    ["Ordre"],
    ["Coma", "Urgence"],
    "Premiers gestes",
    "Devant un coma : liberté des voies aériennes et position latérale de sécurité puis évaluation des fonctions vitales (ventilation, hémodynamique) ; glycémie capillaire et resucrage IV immédiat si hypoglycémie ; naloxone si suspicion d’opiacés ; antibiothérapie sans délai si purpura fébrile ; mydriase unilatérale, HTA, bradycardie et troubles respiratoires (réaction de Cushing) traduisent une hypertension intracrânienne avec engagement imminent.",
    REA, saisie=ordre("Libérer les voies aériennes", "Évaluer ventilation et circulation", "Glycémie capillaire", "Examen neurologique")))
C(Carte("coma-m3-neu1", "336-04", "signes", "Coma : examen neurologique", "match", 2,
    "Associer chaque signe du coma à sa signification",
    ["Appariement"],
    ["Coma", "Pupille"],
    "Examen",
    "Examen neurologique du coma : score de Glasgow (meilleure réponse motrice : obéit à l’ordre 6), pupilles (mydriase unilatérale aréactive = engagement temporal, myosis serré : opiacés ou lésion protubérantielle), réflexes du tronc cérébral, déviation conjuguée du regard (vers la lésion hémisphérique), réponses motrices stéréotypées (décortication : jonction diencéphalo-mésencéphalique ; décérébration), recherche de mouvements anormaux, signes méningés ; il est répété pour suivre l’évolution.",
    CEN, saisie=appariement(("Mydriase unilatérale aréactive", "Engagement temporal"), ("Flexion stéréotypée", "Décortication"), ("Extension stéréotypée", "Décérébration"), ("Obéit à l’ordre", "Réponse motrice 6"))))
C(Carte("coma-m3-hypo1", "336-14", "prises-en-charge", "Coma hypoglycémique", "truefalse", 2,
    "Resucrage du patient hypoglycémique inconscient : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sucre", "Coma"],
    "Resucrage",
    "Hypoglycémie avec troubles de conscience : resucrage IV immédiat sans retarder le sucre : adulte 1 à 2 ampoules de glucosé à 30 % IV puis perfusion de glucosé à 10 % ; enfant glucosé à 10 % 2 à 3 mL/kg IV ; glucagon IM ou SC si pas d’accès veineux (inefficace si alcool ou jeûne) ; sulfamides hypoglycémiants : surveillance ≥ 24-48 h ; prise en charge symptomatique : correction des agressions cérébrales secondaires, antidotes selon le contexte.",
    REA, saisie=vrai_faux("V Adulte : glucosé à 30 % IV | Adulte : glucosé à 5 % IV", "V Sulfamides : surveillance prolongée | Sulfamides : sortie après resucrage", "F Glucagon efficace après jeûne prolongé | Glucagon inefficace après jeûne prolongé")))
C(Carte("coma-m3-eti1", "336-13", "etiologies", "Coma non traumatique : causes", "match", 2,
    "Associer chaque coma non traumatique à son élément d’orientation",
    ["Appariement"],
    ["Coma", "Cause"],
    "Étiologies",
    "Causes de coma non traumatique : toxiques, métaboliques (hypoglycémie, encéphalopathie de Gayet-Wernicke, hépatique), infectieuses, vasculaires, état de mal épileptique ; chez l’enfant penser aussi aux maladies héréditaires du métabolisme (déficit du cycle de l’urée : coma à évoquer devant une hyperammoniémie) et à l’invagination intestinale (coma du nourrisson) ; signes de localisation ou mydriase aréactive unilatérale évoquent une lésion structurelle.",
    PED, saisie=appariement(("Hyperammoniémie de l’enfant", "Déficit du cycle de l’urée"), ("Alcoolique dénutri", "Gayet-Wernicke"), ("Mydriase unilatérale aréactive", "Lésion structurelle"), ("Nourrisson hypotonique avec rectorragies", "Invagination intestinale"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("coma-o3-ext1", "336-08", "complications", "Coma : urgences extrêmes", "match", 2,
    "Associer chaque signe chez un comateux à l’urgence extrême",
    ["Appariement"],
    ["Coma", "Urgence"],
    "Urgences extrêmes",
    "Urgences extrêmes du coma : position latérale de sécurité et voies aériennes puis évaluation des fonctions vitales ; hypoglycémie (resucrage), purpura fébrile (antibiothérapie sans délai), opiacés (naloxone si suspicion d’opiacés : myosis, bradypnée) ; mydriase unilatérale avec troubles neurovégétatifs (HTA, bradycardie, troubles respiratoires = réaction de Cushing) traduit une hypertension intracrânienne avec engagement imminent ; état de mal épileptique.",
    REA, saisie=appariement(("Purpura et fièvre", "Ceftriaxone immédiate"), ("Myosis serré et bradypnée", "Naloxone"), ("Mydriase unilatérale, HTA, bradycardie", "Engagement cérébral"), ("Glycémie capillaire basse", "Resucrage IV"))))
C(Carte("coma-o3-ori1", "336-05", "signes", "Coma : orientation clinique", "match", 2,
    "Associer chaque signe chez un comateux à l’orientation étiologique",
    ["Appariement"],
    ["Coma", "Examen"],
    "Orientation",
    "Éléments d’orientation : l’entourage précise le mode d’installation, les antécédents et les toxiques accessibles ; morsure de langue orientant vers une crise convulsive ; mydriase aréactive unilatérale = engagement temporal ; myosis serré (opiacés), astérixis et ictère (encéphalopathie hépatique), haleine cétonique (acidocétose), signes de localisation (AVC) ; tout coma est d’origine toxique ou métabolique jusqu’à preuve du contraire s’il n’y a pas de signe de localisation ; le flumazénil est à utiliser avec prudence.",
    CEN, saisie=appariement(("Morsure latérale de langue", "Crise convulsive"), ("Mydriase aréactive unilatérale", "Engagement temporal"), ("Ictère et astérixis", "Encéphalopathie hépatique"), ("Haleine cétonique", "Acidocétose"))))
C(Carte("coma-o3-cau1", "336-13", "etiologies", "Coma non traumatique : causes", "match", 2,
    "Associer chaque contexte de coma non traumatique à sa cause",
    ["Appariement"],
    ["Coma", "Causes"],
    "Causes",
    "Causes de coma non traumatique : toxiques (première cause chez l’adulte), métaboliques (hypoglycémie, hyponatrémie, encéphalopathie hépatique, hypercapnie), vasculaires (AVC, hémorragie méningée), infectieuses (méningo-encéphalite), état de mal épileptique ; chez l’enfant penser aussi aux maladies héréditaires du métabolisme (acidurie organique devant une acidose inexpliquée ; déficit du cycle de l’urée : hyperammoniémie), syndrome hémolytique et urémique, maltraitance.",
    REA, saisie=appariement(("Nourrisson, acidose inexpliquée", "Acidurie organique"), ("Hyperammoniémie chez l’enfant", "Déficit du cycle de l’urée"), ("Adulte, boîtes de médicaments vides", "Intoxication"), ("Fièvre et confusion puis coma", "Méningo-encéphalite"))))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("coma-ov1-gl", "336-03", "scores", "Coma : score de profondeur", "unique", 3,
    "Coma : score évaluant ouverture des yeux, réponses verbale et motrice ?",
    ["Glasgow"],
    ["3 à 15", "Intubation si ≤ 8"],
    "Profondeur",
    "Score de Glasgow : ouverture des yeux (1 à 4), réponse verbale (1 à 5), réponse motrice (1 à 6), total de 3 à 15 ; coma si ≤ 8, seuil classique d’intubation pour protéger les voies aériennes ; le NIHSS évalue le déficit d’un AVC, l’échelle de Rankin le handicap, l’échelle de Ramsay la sédation.",
    CEN, saisie=unique("+Glasgow", "NIHSS", "Rankin", "Ramsay")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-336-01", "336-01", "signes", "Coma", "unique", 7,
    "Glasgow : combien de points pour une flexion adaptée, orientée, à la douleur ?",
    ["5"],
    ["Localise la stimulation", "Réponse motrice"],
    "Score",
    "6 : obéit à l’ordre.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+5", "1", "2", "6")))
C(Carte("v70-336-02", "336-01", "signes", "Coma", "unique", 7,
    "Coma : quelle posture signe une souffrance mésencéphalique ?",
    ["Décérébration"],
    ["Extension-pronation", "Moteur coté 2"],
    "Sémiologie",
    "Décortication : membres supérieurs fléchis.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+Décérébration", "Décortication", "Opisthotonos", "Chien de fusil")))
C(Carte("v70-336-03", "336-06", "signes", "Mort encéphalique", "unique", 7,
    "Mort encéphalique : quelle PaCO2 atteindre à l’épreuve d’hypercapnie ?",
    ["> 60 mmHg"],
    ["Aucun mouvement ventilatoire", "Débranché du respirateur"],
    "Seuil",
    "Oxygène maintenu.",
    ("Code de la santé publique, articles R1232-1 à R1232-4 · Constat de la mort encéphalique ; Agence de la biomédecine", "https://www.agence-biomedecine.fr"), saisie=unique("+> 60 mmHg", "> 20 mmHg", "> 40 mmHg", "< 30 mmHg")))
C(Carte("v70-336-04", "336-10", "imagerie", "Coma", "unique", 7,
    "Coma, scanner normal, accident basilaire suspect : quelle imagerie ?",
    ["IRM avec séquence de diffusion"],
    ["Signes oculomoteurs", "Thrombectomie possible"],
    "Repère",
    "Angioscanner immédiat sinon.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+IRM avec séquence de diffusion", "Scintigraphie", "Échographie", "PET-scan")))
C(Carte("v70-336-05", "336-15", "sante-publique", "Coma", "unique", 7,
    "HTIC : quelle inclinaison de la tête du lit ?",
    ["30°"],
    ["Tête droite", "Éviter la compression jugulaire"],
    "Seuil",
    "PAM préservée.",
    ("Collège national des enseignants de réanimation (CeMIR) · Coma non traumatique de l’adulte ; SFMU-SRLF", "https://www.srlf.org"), saisie=unique("+30°", "0°", "90°", "−15°")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-336-06", "336-12", "signes", "Engagement cérébral", "unique", 7,
    "Engagement temporal : quel signe oculaire ?",
    ["Mydriase homolatérale"],
    ["IIIe nerf comprimé", "Osmothérapie"],
    "Sémiologie",
    "Bilatérale : pronostic sombre.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+Mydriase homolatérale", "Myosis bilatéral", "Nystagmus", "Exophtalmie")))
C(Carte("v71-336-01", "336-07", "signes", "L’alarme de l’adrénaline", "unique", 1,
    "Glycémie qui chute : quel signe mouille le front du diabétique ?",
    ["Sueurs"],
    ["Tremblement et faim", "Masqué en partie par les bêtabloquants"],
    "Signe",
    "Un bêtabloquant masque les palpitations plus que ce signe.",
    ("Collège national des enseignants de réanimation (CeMIR) · Coma non traumatique de l’adulte ; SFMU-SRLF", "https://www.srlf.org"), saisie=unique("+Sueurs", "Urines foncées", "Larmes", "Salive épaisse")))
C(Carte("v71-336-02", "336-07", "biologie", "Avant l’IRM, un doigt piqué", "unique", 1,
    "Suspicion d’AVC chez un patient sous sulfamide : quelle mesure passe avant l’imagerie ?",
    ["Glycémie capillaire"],
    ["Trente secondes", "Déficit réversible"],
    "Mesure",
    "Un resucrage peut faire disparaître le déficit.",
    ("Collège national des enseignants de réanimation (CeMIR) · Coma non traumatique de l’adulte ; SFMU-SRLF", "https://www.srlf.org"), saisie=unique("+Glycémie capillaire", "INR au doigt", "Dosage de l’alcoolémie", "Calcémie")))
C(Carte("v71-336-03", "336-07", "medicaments", "Trois morceaux suffisent", "unique", 1,
    "Il tremble mais parle et déglutit : que donner contre 0,55 g/L ?",
    ["15 g de sucre à avaler"],
    ["Contrôle au quart d’heure", "Puis pain ou biscuit"],
    "Correction",
    "On ajoute ensuite un sucre lent.",
    ("Collège national des enseignants de réanimation (CeMIR) · Coma non traumatique de l’adulte ; SFMU-SRLF", "https://www.srlf.org"), saisie=unique("+15 g de sucre à avaler", "Glucagon intramusculaire", "Perfusion de G30", "Repas complet dans une heure")))
C(Carte("v71-336-04", "336-05", "etiologies", "Un poison pour le cœur", "unique", 2,
    "Coma agité, pupilles dilatées, QRS à 140 ms : quelle classe a été avalée ?",
    ["Antidépresseurs tricycliques"],
    ["Bicarbonate molaire", "Effet stabilisant de membrane"],
    "Classe",
    "Le bicarbonate de sodium traite les troubles de conduction.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+Antidépresseurs tricycliques", "Benzodiazépines", "Inhibiteurs de la recapture de la sérotonine", "Opiacés")))
C(Carte("v71-336-05", "336-05", "etiologies", "Un sommeil de plomb", "unique", 1,
    "Coma calme et hyporéflexique, ECG normal, flumazénil efficace : quelle classe ?",
    ["Benzodiazépines"],
    ["Zolpidem apparenté", "Dépression respiratoire si alcool"],
    "Classe",
    "L’alcool aggrave la dépression respiratoire.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+Benzodiazépines", "Antidépresseurs tricycliques", "Salicylés", "Amphétamines")))
C(Carte("v71-336-06", "336-05", "etiologies", "Un côté qui ne bouge pas", "unique", 1,
    "Coma, un seul hémicorps répond à la douleur : quel type de cause ?",
    ["Lésion structurelle cérébrale"],
    ["Scanner immédiat", "Hématome ou infarctus"],
    "Type de cause",
    "Le scanner est fait sans délai.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+Lésion structurelle cérébrale", "Trouble métabolique simple", "Coma psychogène", "Intoxication médicamenteuse")))
C(Carte("v71-336-07", "336-05", "signes", "Un examen symétrique", "unique", 2,
    "Coma hyponatrémique ou urémique : que montre l’examen moteur ?",
    ["Absence de signe de localisation"],
    ["Myoclonies possibles", "Pupilles réactives"],
    "Résultat",
    "Les myoclonies et l’astérixis sont possibles.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+Absence de signe de localisation", "Hémiplégie flasque", "Mydriase unilatérale", "Déviation des yeux et de la tête")))
C(Carte("v71-336-08", "336-05", "complications", "Une pupille qui s’élargit", "unique", 1,
    "Traumatisé comateux, pupille droite dilatée et fixe : quelle complication ?",
    ["Engagement temporal"],
    ["Compression du III", "Osmothérapie"],
    "Complication",
    "Le mannitol gagne du temps avant la chirurgie.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+Engagement temporal", "Intoxication à l’atropine", "Glaucome aigu", "Mort encéphalique")))
C(Carte("v71-336-09", "336-15", "prises-en-charge", "Le lit comme traitement", "unique", 1,
    "Hypertension intracrânienne : comment orienter le buste du patient ventilé ?",
    ["30°"],
    ["Tête dans l’axe", "Retour veineux facilité"],
    "Angle",
    "Le retour veineux jugulaire est facilité.",
    ("Collège national des enseignants de réanimation (CeMIR) · Coma non traumatique de l’adulte ; SFMU-SRLF", "https://www.srlf.org"), saisie=unique("+30°", "0°", "75°", "90°")))
C(Carte("v71-336-10", "336-05", "etiologies", "Des pupilles en tête d’épingle", "unique", 1,
    "Coma, pupilles punctiformes, six respirations par minute : quelle cause toxique ?",
    ["Intoxication aux opiacés"],
    ["Naloxone", "Hypoventilation"],
    "Cause",
    "La naloxone lève le coma en quelques minutes.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+Intoxication aux opiacés", "Intoxication à la cocaïne", "Intoxication aux amphétamines", "Intoxication à l’atropine")))
C(Carte("v71-336-11", "336-09", "prises-en-charge", "Quelques minutes comptent", "unique", 1,
    "Purpura fulminans vu au domicile : que faire avant l’arrivée du SMUR ?",
    ["Antibiothérapie immédiate"],
    ["Ceftriaxone IV ou IM", "Appel du 15"],
    "Geste",
    "Une C3G injectable convient, même en IM.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+Antibiothérapie immédiate", "Ponction lombaire au cabinet", "Corticoïde oral", "Surveillance horaire")))
C(Carte("v71-336-12", "336-14", "medicaments", "Une piqûre dans la cuisse", "unique", 1,
    "Diabétique inconscient à 0,30 g/L, aucune veine : quel produit injecter ?",
    ["Glucagon IM"],
    ["Kit au réfrigérateur", "Resucrer au réveil"],
    "Traitement",
    "On le resucre dès qu’il se réveille.",
    ("Collège national des enseignants de réanimation (CeMIR) · Coma non traumatique de l’adulte ; SFMU-SRLF", "https://www.srlf.org"), saisie=unique("+Glucagon IM", "Insuline SC", "Adrénaline IM", "Vitamine B1 IM")))
C(Carte("v71-336-13", "336-14", "seuils", "Sucrer un enfant par la veine", "unique", 3,
    "Enfant inconscient, 0,35 g/L, perfusion posée : quel volume de glucosé à 10 % ?",
    ["2 à 3 mL/kg"],
    ["IV lente, relais continu", "Éviter le glucosé à 30 %"],
    "Volume",
    "On évite les solutions trop concentrées.",
    ("Collège national des enseignants de réanimation (CeMIR) · Coma non traumatique de l’adulte ; SFMU-SRLF", "https://www.srlf.org"), saisie=unique("+2 à 3 mL/kg", "0,2 mL/kg", "10 mL/kg", "20 mL/kg")))
C(Carte("v71-336-14", "336-14", "medicaments", "Un antidote qui échoue", "unique", 3,
    "Glucagon sans effet chez un diabétique de type 2 âgé : quel antidiabétique l’explique ?",
    ["Hypoglycémie aux sulfamides"],
    ["Rein insuffisant", "Hospitalisation prolongée"],
    "Situation",
    "L’hypoglycémie peut récidiver longtemps.",
    ("Collège national des enseignants de réanimation (CeMIR) · Coma non traumatique de l’adulte ; SFMU-SRLF", "https://www.srlf.org"), saisie=unique("+Hypoglycémie aux sulfamides", "Hypoglycémie à la metformine", "Hypoglycémie à l’acarbose", "Hypoglycémie aux gliflozines")))
C(Carte("v71-336-15", "336-14", "mecanismes", "Le contraire de l’effet voulu", "unique", 3,
    "Coma sous glibenclamide : pourquoi une injection de glucagon serait-elle une mauvaise idée ?",
    ["Il stimule la sécrétion d’insuline"],
    ["Pancréas encore actif", "Glucosé IV à préférer"],
    "Raison",
    "Le pancréas du diabétique de type 2 répond encore.",
    ("Collège national des enseignants de réanimation (CeMIR) · Coma non traumatique de l’adulte ; SFMU-SRLF", "https://www.srlf.org"), saisie=unique("+Il stimule la sécrétion d’insuline", "Il bloque le glycogène du foie", "Il provoque une acidose", "Il abaisse la kaliémie")))
C(Carte("v71-336-16", "336-13", "etiologies", "La première cause", "unique", 1,
    "Adulte jeune trouvé inconscient, sans traumatisme : quelle origine en premier ?",
    ["Toxique"],
    ["Plaquettes vides", "Hypotonie, réflexes faibles"],
    "Origine",
    "L’alcool et les psychotropes sont les plus souvent en cause.",
    ("Collège national des enseignants de réanimation (CeMIR) · Coma non traumatique de l’adulte ; SFMU-SRLF", "https://www.srlf.org"), saisie=unique("+Toxique", "Infectieuse", "Tumorale", "Endocrinienne")))
C(Carte("v71-336-17", "336-13", "signes", "Un tronc qui fonctionne", "unique", 2,
    "Coma hypoglycémique : comment sont les pupilles ?",
    ["Réactives"],
    ["Tronc cérébral intact", "Pas de déficit focal"],
    "Pupilles",
    "Certains toxiques font exception, comme les opiacés ou les tricycliques.",
    ("Collège national des enseignants de réanimation (CeMIR) · Coma non traumatique de l’adulte ; SFMU-SRLF", "https://www.srlf.org"), saisie=unique("+Réactives", "Fixes et dilatées", "Inégales", "Déformées")))
C(Carte("v71-336-18", "336-13", "etiologies", "Le jeûne révélateur", "unique", 3,
    "Ammoniémie à 400 chez un bébé somnolent : que craindre ?",
    ["Maladie héréditaire du métabolisme"],
    ["Cycle de l’urée ou acides organiques", "Frère décédé inexpliqué"],
    "Cause",
    "On arrête les protéines et on perfuse du glucosé.",
    ("Collège national des enseignants de réanimation (CeMIR) · Coma non traumatique de l’adulte ; SFMU-SRLF", "https://www.srlf.org"), saisie=unique("+Maladie héréditaire du métabolisme", "Intoxication au monoxyde", "Hématome sous-dural", "Méningite bactérienne")))
C(Carte("v71-336-19", "336-13", "signes", "Une seule pupille", "unique", 2,
    "Coma et pupille droite large et fixe : quelle orientation ?",
    ["Lésion structurelle avec engagement"],
    ["Scanner immédiat", "III comprimé"],
    "Orientation",
    "L’osmothérapie gagne du temps avant le bloc.",
    ("Collège national des enseignants de réanimation (CeMIR) · Coma non traumatique de l’adulte ; SFMU-SRLF", "https://www.srlf.org"), saisie=unique("+Lésion structurelle avec engagement", "Intoxication aux opiacés", "Coma postcritique simple", "Encéphalopathie hépatique")))
C(Carte("v71-336-20", "336-08", "biologie", "Un doigt piqué d’abord", "unique", 1,
    "Personne inconsciente au sol : quel dosage faire en trente secondes ?",
    ["Glycémie capillaire"],
    ["Correction immédiate", "Avant tout scanner"],
    "Dosage",
    "La thiamine précède le glucose chez le buveur chronique.",
    ("Collège national des enseignants de réanimation (CeMIR) · Coma non traumatique de l’adulte ; SFMU-SRLF", "https://www.srlf.org"), saisie=unique("+Glycémie capillaire", "Gaz du sang", "Alcoolémie", "Ammoniémie")))
C(Carte("v71-336-21", "336-08", "signes", "Le cerveau pousse", "unique", 2,
    "Pression qui monte, pouls qui ralentit, respiration irrégulière : quel nom ?",
    ["Réaction de Cushing"],
    ["Engagement imminent", "Mannitol"],
    "Nom",
    "Elle est tardive : il ne faut pas l’attendre pour traiter.",
    ("Collège national des enseignants de réanimation (CeMIR) · Coma non traumatique de l’adulte ; SFMU-SRLF", "https://www.srlf.org"), saisie=unique("+Réaction de Cushing", "Réflexe vagal", "Réaction de Jarisch-Herxheimer", "Phénomène de Raynaud")))
C(Carte("v71-336-22", "336-11", "maladies", "Le sang des plis", "unique", 3,
    "Sujet de 78 ans, hématome lobaire occipital, microsaignements corticaux : quelle maladie ?",
    ["Angiopathie amyloïde"],
    ["Hémosidérose", "Démence associée"],
    "Maladie",
    "Les anticoagulants y sont discutés avec prudence.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+Angiopathie amyloïde", "Angiome caverneux", "Rupture d’anévrisme", "Thrombose veineuse superficielle")))
C(Carte("v71-336-23", "336-11", "imagerie", "La lentille blanche", "unique", 2,
    "Hyperdensité en lentille biconvexe : quelle hémorragie correspondante ?",
    ["Un hématome extradural"],
    ["Artère méningée moyenne", "Intervalle libre"],
    "Lésion",
    "C’est une urgence neurochirurgicale.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+Un hématome extradural", "Un hygrome", "Un empyème sous-dural", "Un infarctus hémorragique")))
C(Carte("v71-336-24", "336-11", "imagerie", "Profond et hypertendu", "unique", 2,
    "Hyperdensité au scanner chez un hypertendu : où siège l’hémorragie intraparenchymateuse typique ?",
    ["Dans les noyaux gris"],
    ["Artères perforantes", "Capsule interne"],
    "Siège",
    "Un siège lobaire du sujet âgé évoque plutôt l’amylose.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+Dans les noyaux gris", "Dans le cortex occipital", "Dans le vermis seul", "Dans l’hypophyse")))
C(Carte("v71-336-25", "336-11", "imagerie", "Le blanc qui remplit les sillons", "unique", 2,
    "Rupture d’anévrisme : où voit-on le sang au scanner sans injection ?",
    ["Dans les scissures"],
    ["Céphalée en coup de tonnerre", "Citernes"],
    "Siège",
    "La sensibilité dépasse 98 % dans les six premières heures.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+Dans les scissures", "Dans la diploé", "Dans le tissu sous-cutané", "Dans les sinus maxillaires")))
C(Carte("v71-336-26", "336-04", "signes", "Un nerf écrasé", "unique", 6,
    "Coma avec III comprimé d’un côté : quel mécanisme ?",
    ["Engagement temporal"],
    ["Uncus", "Osmothérapie"],
    "Mécanisme",
    "Le signe est du côté de la lésion.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+Engagement temporal", "Engagement amygdalien", "Hypoglycémie", "Crise épileptique")))
C(Carte("v71-336-27", "336-04", "signes", "Le dernier à partir", "unique", 6,
    "FOUR score et coma : quel réflexe pupillaire teste le tronc ?",
    ["Réflexe photomoteur"],
    ["Nerfs II et III", "Dernier à résister aux toxiques"],
    "Réflexe",
    "Sa conservation oriente vers une cause métabolique.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+Réflexe photomoteur", "Réflexe rotulien", "Réflexe nauséeux", "Réflexe cutané plantaire")))
C(Carte("v71-336-28", "336-10", "imagerie", "Le tronc sur l’image", "unique", 7,
    "Coma brutal et scanner sans anomalie : que demander pour voir une ischémie du pont ?",
    ["IRM avec séquence de diffusion"],
    ["Angioscanner des troncs aussi", "Reperfusion possible"],
    "Imagerie",
    "Le scanner est peu sensible dans la fosse postérieure.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+IRM avec séquence de diffusion", "Radiographie du crâne", "Échographie transfontanellaire", "Scintigraphie cérébrale")))
C(Carte("v71-336-29", "336-01", "scores", "La main monte au cou", "unique", 7,
    "Glasgow : la main chasse le stimulus, quel score moteur ?",
    ["5"],
    ["Franchit la ligne médiane", "Côté le meilleur"],
    "Score",
    "Un simple retrait vaut un point de moins.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+5", "3", "4", "6")))
C(Carte("v71-336-30", "336-01", "signes", "Bras tendus vers l’intérieur", "unique", 7,
    "Extension et rotation interne des membres à la douleur : quelle posture ?",
    ["Décérébration"],
    ["M2", "Lésion sous le noyau rouge"],
    "Posture",
    "Le pronostic est plus sombre que celui d’une réponse en flexion.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+Décérébration", "Décortication", "Chien de fusil", "Catalepsie")))
C(Carte("v71-336-31", "336-03", "scores", "Les bras se replient", "unique", 4,
    "Glasgow : décortication au pincement, quelle réponse M ?",
    ["M3"],
    ["Flexion stéréotypée", "Poignets fléchis"],
    "Cotation",
    "L’extension stéréotypée se cote un point de moins.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+M3", "M5", "M4", "M1")))
C(Carte("v71-336-32", "336-03", "scores", "Bras tendus, poignets tournés", "unique", 4,
    "Glasgow : décérébration au pincement, quelle réponse M ?",
    ["M2"],
    ["Extension et pronation", "Tronc cérébral souffrant"],
    "Cotation",
    "La flexion stéréotypée se cote un point de plus.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+M2", "M4", "M5", "M6")))
C(Carte("v71-336-33", "336-03", "scores", "La main vient chercher", "unique", 4,
    "Glasgow : la main localise la douleur, quelle réponse M ?",
    ["M5"],
    ["Geste dirigé", "Passe la clavicule"],
    "Cotation",
    "Le simple retrait en flexion se cote un point de moins.",
    ("Collège des enseignants de neurologie · Référentiel, item 336 Coma non traumatique", "https://www.cen-neurologie.fr"), saisie=unique("+M5", "M3", "M2", "M4")))
