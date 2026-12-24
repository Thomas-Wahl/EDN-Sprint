"""Item 74 · Prescription et surveillance des psychotropes."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

PSY = ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr")
PHARMA = ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org")
HAS = ("HAS · Quelle place pour les benzodiazépines dans l’anxiété ? (2018) ; dans l’insomnie ? (2015)", "https://www.has-sante.fr")
ANSM = ("ANSM · État des lieux de la consommation des benzodiazépines en France ; valproate et grossesse", "https://ansm.sante.fr")

LOT = Lot(items=[74], theme={74: "psy"}, icone={74: "drug"}, etiquette={74: "Psychotropes"})
C = LOT.cartes.append

C(Carte("psyt-classes", "74-01", "medicaments", "Classes de psychotropes", "match", 1,
    "Associe chaque molécule à sa classe de psychotrope.",
    ["Antipsychotique, antidépresseur, anxiolytique, hypnotique, thymorégulateur, psychostimulant"],
    ["Classification de Delay et Deniker", "Six classes"],
    "Classes",
    "Les psychotropes agissent sur le psychisme. Classes : antipsychotiques (neuroleptiques), antidépresseurs, anxiolytiques (benzodiazépines surtout), hypnotiques, thymorégulateurs (régulateurs de l’humeur), psychostimulants. Exemples : rispéridone, sertraline, oxazépam, zolpidem, lithium, méthylphénidate.",
    PHARMA, saisie=appariement(("Rispéridone", "Antipsychotique"), ("Sertraline", "Antidépresseur"), ("Oxazépam", "Anxiolytique"), ("Zolpidem", "Hypnotique"), ("Lithium", "Thymorégulateur"), ("Méthylphénidate", "Psychostimulant"))))
C(Carte("psyt-epid", "74-02", "sante-publique", "Consommation de psychotropes en France", "truefalse", 3,
    "Consommation de psychotropes en France : vrai ou faux ?",
    ["Forte consommation de benzodiazépines, surtout chez la femme âgée, durées trop longues"],
    ["Mésusage", "Chutes"],
    "Épidémiologie",
    "La France est l’un des pays européens qui consomment le plus de psychotropes, en particulier de benzodiazépines (environ 1 Français sur 7 en reçoit au moins une fois par an), avec une consommation plus élevée chez les femmes et les personnes âgées, souvent au-delà des durées recommandées. Chez le sujet âgé, mésusage fréquent : benzodiazépines au long cours (chutes, confusion), antipsychotiques prescrits dans les troubles du comportement de la démence.",
    ANSM, saisie=vrai_faux("V La consommation de benzodiazépines est plus forte chez la femme âgée | La consommation de benzodiazépines est plus forte chez l’homme jeune", "V Les durées de prescription dépassent souvent les recommandations | Les durées de prescription respectent le plus souvent les recommandations", "F La France est parmi les plus faibles consommateurs d’Europe | La France est parmi les plus forts consommateurs d’Europe", "V Les benzodiazépines augmentent le risque de chute du sujet âgé | Les benzodiazépines diminuent le risque de chute du sujet âgé")))
C(Carte("psyt-ap-classes", "74-03", "medicaments", "Classes d’antipsychotiques", "sort", 1,
    "Range chaque antipsychotique : première ou deuxième génération ?",
    ["Halopéridol, chlorpromazine : 1re génération ; rispéridone, olanzapine, aripiprazole, clozapine : 2e"],
    ["Typique", "Atypique"],
    "Générations",
    "Antipsychotiques de première génération (typiques, neuroleptiques classiques) : halopéridol, chlorpromazine, cyamémazine, loxapine, lévomépromazine. Deuxième génération (atypiques) : rispéridone, olanzapine, aripiprazole, quétiapine, amisulpride, clozapine (réservée aux schizophrénies résistantes). Les atypiques donnent moins d’effets extrapyramidaux mais plus d’effets métaboliques.",
    PHARMA, saisie=tri("Première génération", "Deuxième génération", a=["Halopéridol", "Chlorpromazine", "Loxapine"], b=["Rispéridone", "Olanzapine", "Aripiprazole", "Clozapine"])))
C(Carte("psyt-ap-indic", "74-04", "prises-en-charge", "Indications et contre-indications des antipsychotiques", "multi", 2,
    "Indications reconnues des antipsychotiques ?",
    ["Schizophrénie, épisode maniaque, dépression avec caractéristiques psychotiques, agitation"],
    ["Démence", "QT long"],
    "Indications",
    "Indications : schizophrénie et troubles psychotiques, épisode maniaque ou mixte et prévention des rechutes du trouble bipolaire, dépression avec caractéristiques psychotiques (associés à un antidépresseur), agitation aiguë, certains troubles du comportement sévères. Non-indications : insomnie, anxiété banale, troubles du comportement de la démence en dehors d’une situation sévère et de courte durée (surmortalité, AVC). Contre-indications : QT long, maladie de Parkinson (sauf clozapine faible dose), antécédent de syndrome malin, glaucome à angle fermé et adénome prostatique pour les molécules anticholinergiques.",
    PSY, saisie=multiple("+Schizophrénie", "+Épisode maniaque", "+Dépression avec caractéristiques psychotiques", "Insomnie chronique", "Anxiété d’intensité modérée", "Prévention des chutes")))
C(Carte("psyt-ap-usage", "74-05", "prises-en-charge", "Bon usage des antipsychotiques", "multi", 2,
    "Surveillance d’un antipsychotique de deuxième génération ?",
    ["Poids, périmètre abdominal, glycémie, bilan lipidique, PA, ECG"],
    ["Syndrome métabolique", "Sujet âgé"],
    "Bon usage",
    "Bon usage : monothérapie à la dose minimale efficace, titration progressive, éducation du patient ; bilan avant traitement puis surveillance métabolique (poids et IMC, périmètre abdominal, PA, glycémie à jeun, bilan lipidique) à 1, 3 mois puis tous les ans ; ECG (QT) ; prolactine si signes. Chez le sujet âgé et dément : éviter, sinon faible dose, durée courte et réévaluation (risque d’AVC et de décès). Chez l’enfant : prise de poids plus marquée.",
    PSY, saisie=multiple("+Poids et périmètre abdominal", "+Glycémie à jeun", "+Bilan lipidique", "+ECG", "Fond d’œil mensuel", "Dosage plasmatique")))
C(Carte("psyt-ap-ei", "74-06", "complications", "Effets indésirables des antipsychotiques", "match", 2,
    "Associe chaque effet indésirable de l’antipsychotique à sa conduite.",
    ["Syndrome malin : arrêt et réanimation ; dystonie aiguë : anticholinergique"],
    ["Hyperthermie", "Agranulocytose"],
    "Effets indésirables",
    "Effets extrapyramidaux : dystonie aiguë (correcteur anticholinergique injectable), syndrome parkinsonien, akathisie, dyskinésies tardives. Syndrome malin des neuroleptiques (hyperthermie, rigidité, troubles de conscience, dysautonomie, CPK élevées) : arrêt immédiat, réanimation, dantrolène. Clozapine : agranulocytose, hémogramme hebdomadaire les 18 premières semaines. Allongement du QT et torsades de pointes (interactions avec macrolides, antiarythmiques, hypokaliémie). Syndrome métabolique, hyperprolactinémie, sédation, hypotension orthostatique.",
    PHARMA, saisie=appariement(("Syndrome malin des neuroleptiques", "Arrêt immédiat et réanimation"), ("Dystonie aiguë", "Correcteur anticholinergique injectable"), ("Clozapine", "Hémogramme hebdomadaire"), ("QT allongé", "Éviter les macrolides associés"))))
C(Carte("psyt-ap-urgence", "74-07", "prises-en-charge", "Agitation aiguë : prescription d’urgence", "order", 2,
    "Classe les étapes de la prise en charge d’une agitation psychotique.",
    ["Mesures relationnelles, traitement oral proposé, puis voie IM, contention en dernier recours"],
    ["Loxapine", "Surveillance"],
    "Urgence",
    "Agitation aiguë : d’abord rechercher une cause organique et toxique, mesures relationnelles (désescalade verbale, environnement calme) ; proposer un traitement oral (benzodiazépine ou antipsychotique, par exemple loxapine) ; en cas de refus et de danger, voie intramusculaire (loxapine, halopéridol ± benzodiazépine) ; isolement ou contention en dernier recours, sur décision médicale, tracés. Surveillance : conscience, fréquence respiratoire, PA, température, ECG si possible.",
    PSY, saisie=ordre("Désescalade verbale et environnement calme", "Proposition d’un traitement oral", "Injection intramusculaire si refus et danger", "Contention en dernier recours", "Surveillance clinique rapprochée")))
C(Carte("psyt-ad-classes", "74-08", "medicaments", "Classes d’antidépresseurs", "match", 1,
    "Associe chaque antidépresseur à sa classe.",
    ["ISRS, IRSNa, imipraminiques, IMAO, mirtazapine"],
    ["Escitalopram", "Clomipramine"],
    "Classes",
    "Inhibiteurs sélectifs de la recapture de la sérotonine (ISRS) : sertraline, escitalopram, fluoxétine, paroxétine. Inhibiteurs de la recapture de la sérotonine et de la noradrénaline (IRSNa) : venlafaxine, duloxétine. Tricycliques ou imipraminiques : clomipramine, amitriptyline. IMAO : moclobémide. Autres : mirtazapine, miansérine (noradrénergiques et sérotoninergiques spécifiques), agomélatine, vortioxétine. Première intention : ISRS, IRSNa ou mirtazapine.",
    PHARMA, saisie=appariement(("Escitalopram", "ISRS"), ("Venlafaxine", "IRSNa"), ("Clomipramine", "Imipraminique"), ("Moclobémide", "IMAO"))))
C(Carte("psyt-ad-indic", "74-09", "prises-en-charge", "Indications des antidépresseurs", "sort", 1,
    "Range chaque situation : antidépresseur indiqué ou non ?",
    ["Indiqué : EDC modéré à sévère, TOC, anxiété généralisée ; non : deuil normal, EDC léger"],
    ["Psychothérapie", "Bipolaire"],
    "Indications",
    "Indications : épisode dépressif caractérisé modéré à sévère (léger : psychothérapie en première intention), troubles anxieux (anxiété généralisée, trouble panique, phobie sociale, stress post-traumatique), TOC, certaines douleurs neuropathiques (tricycliques, IRSNa). Non-indications : deuil normal, tristesse réactionnelle, insomnie isolée. Contre-indications : association IMAO non sélectif ; tricycliques : glaucome à angle fermé, adénome prostatique, infarctus récent. Trouble bipolaire : pas en monothérapie (virage maniaque).",
    PSY, saisie=tri("Antidépresseur indiqué", "Pas d’antidépresseur", a=["Épisode dépressif caractérisé sévère", "Trouble obsessionnel compulsif", "Trouble anxieux généralisé"], b=["Deuil normal récent", "Dépression bipolaire en monothérapie", "Insomnie isolée"])))
C(Carte("psyt-ad-usage", "74-10", "prises-en-charge", "Bon usage des antidépresseurs", "truefalse", 2,
    "Antidépresseurs, règles de bon usage : vrai ou faux ?",
    ["Délai d’action 2 à 4 semaines, traitement 6 mois à 1 an après rémission, arrêt progressif"],
    ["Levée d’inhibition", "Adolescent"],
    "Bon usage",
    "Monothérapie, dose efficace atteinte progressivement ; délai d’action de 2 à 4 semaines (prévenir le patient, risque suicidaire de levée d’inhibition en début de traitement, surtout chez l’adolescent et le jeune adulte : surveillance rapprochée) ; évaluer l’efficacité à 4-8 semaines ; poursuivre 6 mois à 1 an après la rémission ; arrêt progressif sur plusieurs semaines (syndrome de sevrage). Enfant et adolescent : psychothérapie d’abord, fluoxétine si nécessaire. Sujet âgé : doses initiales réduites, natrémie (hyponatrémie).",
    PSY, saisie=vrai_faux("V L’effet antidépresseur apparaît après 2 à 4 semaines | L’effet antidépresseur apparaît dès le premier jour", "V Le traitement est poursuivi 6 mois à 1 an après la rémission | Le traitement s’arrête dès la rémission", "F L’arrêt doit être brutal pour éviter la dépendance | L’arrêt doit être progressif", "V Le risque suicidaire est surveillé en début de traitement | Le risque suicidaire est nul en début de traitement")))
C(Carte("psyt-ad-ei", "74-11", "complications", "Effets indésirables des antidépresseurs", "match", 2,
    "Associe chaque antidépresseur à son effet indésirable caractéristique.",
    ["ISRS : hyponatrémie, syndrome sérotoninergique ; tricycliques : anticholinergique, cardiotoxique"],
    ["Tramadol", "Sujet âgé"],
    "Effets indésirables",
    "ISRS et IRSNa : troubles digestifs, céphalées, dysfonction sexuelle, hyponatrémie (SIADH, sujet âgé), saignements (avec anticoagulants, AINS), allongement du QT (citalopram, escitalopram), syndrome sérotoninergique (avec tramadol, triptans, IMAO, lithium), virage maniaque. IRSNa : HTA. Tricycliques : effets anticholinergiques (constipation, rétention urinaire, confusion), hypotension orthostatique, cardiotoxicité (QRS larges en surdosage). Mirtazapine : prise de poids, sédation.",
    PHARMA, saisie=appariement(("ISRS chez une femme de 85 ans", "Hyponatrémie"), ("ISRS associé au tramadol", "Syndrome sérotoninergique"), ("Surdosage en amitriptyline", "Élargissement des QRS"), ("Venlafaxine à forte dose", "Hypertension artérielle"))))
C(Carte("psyt-anx-classes", "74-12", "medicaments", "Classes d’anxiolytiques", "multi", 1,
    "Molécules anxiolytiques ?",
    ["Benzodiazépines, hydroxyzine, buspirone, prégabaline"],
    ["Demi-vie", "Benzodiazépines"],
    "Classes",
    "Anxiolytiques : benzodiazépines (demi-vie courte : oxazépam, alprazolam, lorazépam ; longue : diazépam, bromazépam, clorazépate, prazépam), hydroxyzine (antihistaminique), buspirone, prégabaline (anxiété généralisée), étifoxine. Les ISRS et IRSNa sont le traitement de fond des troubles anxieux, les benzodiazépines restant un traitement de courte durée.",
    PHARMA, saisie=multiple("+Oxazépam", "+Hydroxyzine", "+Buspirone", "+Diazépam", "Lithium", "Méthylphénidate")))
C(Carte("psyt-anx-indic", "74-13", "prises-en-charge", "Indications des benzodiazépines anxiolytiques", "multi", 2,
    "Contre-indications des benzodiazépines ?",
    ["Insuffisance respiratoire sévère, apnées du sommeil, myasthénie, insuffisance hépatique sévère"],
    ["Respiration", "Sujet âgé"],
    "Contre-indications",
    "Indications : anxiété aiguë intense ou invalidante, en traitement de courte durée ; sevrage alcoolique ; état de mal épileptique ; crise d’angoisse. Non-indication : traitement de fond des troubles anxieux (ISRS et psychothérapie). Contre-indications : insuffisance respiratoire sévère, syndrome d’apnées du sommeil non appareillé, myasthénie, insuffisance hépatique sévère, allergie. Prudence chez le sujet âgé (préférer une demi-vie courte comme l’oxazépam, à demi-dose) et pendant la grossesse.",
    HAS, saisie=multiple("+Insuffisance respiratoire sévère", "+Apnées du sommeil non appareillées", "+Myasthénie", "+Insuffisance hépatique sévère", "Hypertension artérielle", "Diabète de type 2")))
C(Carte("psyt-anx-duree", "74-14", "seuils", "Durée maximale des benzodiazépines anxiolytiques", "slider", 1,
    "Durée maximale de prescription d’une benzodiazépine anxiolytique, en semaines ?",
    ["12 semaines"],
    ["Sevrage compris", "Réévaluation"],
    "Durée",
    "Une benzodiazépine anxiolytique est prescrite pour 12 semaines au maximum, sevrage compris (hypnotiques : 4 semaines ; triazolam 2 semaines). Prescription à la dose minimale efficace, information sur la durée et les risques dès la première prescription, réévaluation régulière, arrêt progressif sur plusieurs semaines. Chez le sujet âgé, demi-dose et molécules à demi-vie courte sans métabolite actif.",
    HAS, saisie=curseur("Durée maximale", 12, 1, 52, 1, "semaines")))
C(Carte("psyt-anx-ei", "74-15", "complications", "Effets indésirables des benzodiazépines", "multi", 1,
    "Effets indésirables des benzodiazépines ?",
    ["Sédation, troubles mnésiques, chutes, dépendance, dépression respiratoire"],
    ["Flumazénil", "Association à risque"],
    "Effets indésirables",
    "Benzodiazépines : sédation, somnolence, troubles de la vigilance (conduite automobile), amnésie antérograde, confusion et chutes chez le sujet âgé (fractures), réactions paradoxales (agitation), tolérance, dépendance et syndrome de sevrage (anxiété, insomnie, convulsions en cas d’arrêt brutal), dépression respiratoire, majorée par l’association aux opioïdes, à l’alcool, aux autres dépresseurs du système nerveux central. Antidote : flumazénil (prudence : convulsions).",
    PHARMA, saisie=multiple("+Amnésie antérograde", "+Chutes chez le sujet âgé", "+Dépendance", "+Dépression respiratoire avec les opioïdes", "Hypertension artérielle", "Prise de poids massive")))
C(Carte("psyt-anx-urgence", "74-16", "prises-en-charge", "Anxiolytique en urgence", "single", 2,
    "Attaque de panique aux urgences, échec de la réassurance : traitement ?",
    ["Benzodiazépine per os, demi-vie courte"],
    ["Voie orale", "Cause organique"],
    "Urgence",
    "Crise d’angoisse aiguë : éliminer une cause organique (ECG, glycémie selon le contexte), isoler le patient, réassurance et contrôle respiratoire. En cas d’échec : benzodiazépine par voie orale (alprazolam, lorazépam ou oxazépam) ou hydroxyzine ; la voie intramusculaire n’est pas préférable (absorption irrégulière des benzodiazépines). Puis orientation vers une prise en charge de fond (ISRS, thérapie cognitive et comportementale) si troubles récurrents.",
    PSY, saisie=unique("+Benzodiazépine per os, demi-vie courte", "Halopéridol intramusculaire", "Antidépresseur tricyclique intraveineux", "Bêtabloquant intraveineux")))
C(Carte("psyt-hyp-classes", "74-17", "medicaments", "Classes d’hypnotiques", "multi", 2,
    "Molécules commercialisées comme hypnotiques en France ?",
    ["Zolpidem, zopiclone, benzodiazépines hypnotiques, mélatonine"],
    ["Z-drogues", "Antihistaminiques"],
    "Classes",
    "Hypnotiques : apparentés aux benzodiazépines (zolpidem, zopiclone, dits Z-drugs), benzodiazépines hypnotiques (lormétazépam, loprazolam, estazolam), antihistaminiques H1 (doxylamine, alimémazine), mélatonine à libération prolongée (sujet de plus de 55 ans, enfants avec troubles du neurodéveloppement). Le zolpidem est prescrit sur ordonnance sécurisée.",
    PHARMA, saisie=multiple("+Zolpidem", "+Zopiclone", "+Mélatonine à libération prolongée", "+Lormétazépam", "Halopéridol", "Lithium")))
C(Carte("psyt-hyp-indic", "74-18", "prises-en-charge", "Indications des hypnotiques", "single", 2,
    "Traitement de première intention de l’insomnie chronique de l’adulte ?",
    ["Thérapie cognitive et comportementale de l’insomnie"],
    ["Hygiène du sommeil", "Restriction du temps au lit"],
    "Indications",
    "Insomnie chronique : thérapie cognitive et comportementale de l’insomnie (restriction du temps passé au lit, contrôle du stimulus) et règles d’hygiène du sommeil en première intention. Les hypnotiques ne sont indiqués que dans l’insomnie occasionnelle ou transitoire sévère, à la dose la plus faible et pour une durée maximale de 4 semaines. Contre-indications : celles des benzodiazépines (insuffisance respiratoire, apnées du sommeil, myasthénie). Éviter chez le sujet âgé.",
    HAS, saisie=unique("+TCC de l’insomnie", "Zolpidem au long cours", "Antipsychotique sédatif", "Benzodiazépine à demi-vie longue")))
C(Carte("psyt-hyp-usage", "74-19", "seuils", "Durée maximale des hypnotiques", "slider", 1,
    "Durée maximale de prescription d’un hypnotique, en semaines ?",
    ["4 semaines"],
    ["Sevrage compris", "Ordonnance sécurisée"],
    "Durée",
    "Hypnotiques (zolpidem, zopiclone, benzodiazépines hypnotiques) : 4 semaines au maximum, sevrage compris (triazolam : 2 semaines) ; prise au coucher, dose minimale efficace, information sur la dépendance et le sevrage, réévaluation. Chez le sujet âgé : éviter, demi-dose si nécessaire. Le zolpidem est prescrit sur ordonnance sécurisée depuis 2017.",
    HAS, saisie=curseur("Durée maximale", 4, 1, 24, 1, "semaines")))
C(Carte("psyt-hyp-ei", "74-20", "complications", "Effets indésirables des hypnotiques", "truefalse", 2,
    "Effets indésirables des hypnotiques : vrai ou faux ?",
    ["Somnolence le matin, chutes, comportements automatiques nocturnes, dépendance"],
    ["Somnambulisme", "Alcool"],
    "Effets indésirables",
    "Hypnotiques : somnolence résiduelle le lendemain (conduite automobile), troubles de mémoire, chutes chez le sujet âgé, comportements complexes pendant le sommeil (somnambulisme, conduite automatique, surtout avec le zolpidem), tolérance, dépendance, insomnie de rebond à l’arrêt brutal, potentialisation par l’alcool et les autres dépresseurs (dépression respiratoire). Antihistaminiques : effets anticholinergiques chez le sujet âgé.",
    PHARMA, saisie=vrai_faux("V Le zolpidem peut entraîner des comportements automatiques nocturnes | Le zolpidem n’entraîne pas de comportement automatique", "V L’alcool potentialise la dépression respiratoire | L’alcool protège de la dépression respiratoire", "F Les hypnotiques n’entraînent pas de dépendance | Les hypnotiques peuvent entraîner une dépendance", "V L’arrêt brutal expose à une insomnie de rebond | L’arrêt brutal est sans risque de rebond")))
C(Carte("psyt-thymo-classes", "74-21", "medicaments", "Thymorégulateurs", "multi", 1,
    "Molécules thymorégulatrices ?",
    ["Lithium, valproate, carbamazépine, lamotrigine, certains antipsychotiques"],
    ["Trouble bipolaire", "Antiépileptiques"],
    "Classes",
    "Thymorégulateurs : sels de lithium (référence), anticonvulsivants (valproate et valpromide, carbamazépine, lamotrigine dans la prévention des épisodes dépressifs), certains antipsychotiques de deuxième génération ayant une indication dans le trouble bipolaire (aripiprazole, quétiapine, olanzapine, rispéridone).",
    PHARMA, saisie=multiple("+Lithium", "+Valproate", "+Lamotrigine", "+Quétiapine", "Zolpidem", "Fluoxétine")))
C(Carte("psyt-thymo-indic", "74-22", "prises-en-charge", "Bilan avant lithium", "multi", 2,
    "Bilan à réaliser avant d’instaurer le lithium ?",
    ["Créatininémie, ionogramme, TSH, calcémie, ECG, test de grossesse"],
    ["Rein", "Thyroïde"],
    "Bilan pré-thérapeutique",
    "Indications : traitement curatif de l’épisode maniaque et prévention des rechutes du trouble bipolaire, potentialisation d’un antidépresseur. Contre-indications du lithium : insuffisance rénale, déplétion sodée, régime désodé, insuffisance cardiaque, grossesse (premier trimestre, cardiopathie d’Ebstein, relative), associations à éviter (diurétiques, IEC/ARA2, AINS). Valproate : contre-indiqué chez la femme en âge de procréer sauf échec des alternatives et programme de prévention des grossesses. Bilan avant lithium : créatininémie et DFG, ionogramme, TSH, calcémie, glycémie, ECG, β-hCG chez la femme, poids.",
    PSY, saisie=multiple("+Créatininémie", "+TSH", "+ECG", "+Test de grossesse", "Électroencéphalogramme", "Échographie cardiaque")))
C(Carte("psyt-thymo-ei", "74-23", "complications", "Surdosage et effets du lithium", "match", 2,
    "Associe chaque situation sous thymorégulateur à sa complication.",
    ["Lithium + AINS : surdosage ; lithium au long cours : hypothyroïdie ; valproate : tératogène"],
    ["Lithémie", "Tremblement"],
    "Effets indésirables",
    "Lithium : marge thérapeutique étroite (lithémie cible 0,5 à 0,8 mmol/L), surdosage favorisé par la déshydratation, le régime sans sel, les AINS, diurétiques, IEC et ARA2 : tremblement grossier, troubles digestifs, confusion, ataxie, convulsions. Au long cours : hypothyroïdie, diabète insipide néphrogénique, insuffisance rénale chronique, hyperparathyroïdie. Valproate : tératogénicité (spina bifida, troubles du neurodéveloppement), hépatotoxicité, pancréatite, thrombopénie, prise de poids. Carbamazépine : inducteur enzymatique, hyponatrémie, toxidermies graves. Lamotrigine : syndrome de Stevens-Johnson (titration lente).",
    PHARMA, saisie=appariement(("Lithium associé à un AINS", "Surdosage en lithium"), ("Lithium au long cours", "Hypothyroïdie"), ("Valproate pendant la grossesse", "Malformations et troubles du neurodéveloppement"), ("Lamotrigine augmentée trop vite", "Syndrome de Stevens-Johnson"))))
C(Carte("psyt-stim-classes", "74-24", "medicaments", "Psychostimulants", "single", 2,
    "Psychostimulant de référence dans le TDAH en France ?",
    ["Méthylphénidate"],
    ["Stupéfiant", "Ordonnance sécurisée"],
    "Classes",
    "Psychostimulants : méthylphénidate (TDAH, forme immédiate ou prolongée), modafinil (narcolepsie), atomoxétine (non stimulant, TDAH), amphétamines (non commercialisées en France hors cas particuliers), caféine. Le méthylphénidate est un stupéfiant : ordonnance sécurisée, durée maximale de 28 jours, prescription initiale annuelle par un neurologue, un psychiatre ou un pédiatre, en ville ou à l’hôpital (à l’hôpital seulement avant septembre 2021), renouvellements possibles par tout médecin.",
    PHARMA, saisie=unique("+Méthylphénidate", "Modafinil", "Caféine", "Fluoxétine")))
C(Carte("psyt-stim-indic", "74-25", "prises-en-charge", "Indications des psychostimulants", "match", 2,
    "Associe chaque psychostimulant à son indication.",
    ["Méthylphénidate : TDAH ; modafinil : narcolepsie"],
    ["Après 6 ans", "Mesures éducatives"],
    "Indications",
    "Méthylphénidate : trouble déficit de l’attention avec ou sans hyperactivité (TDAH) chez l’enfant de plus de 6 ans et chez l’adulte, après échec des mesures non médicamenteuses seules (psychoéducation, guidance parentale, aménagements scolaires), dans une prise en charge globale ; narcolepsie (seconde intention). Modafinil, pitolisant, oxybate de sodium : narcolepsie et somnolence diurne excessive. Contre-indications du méthylphénidate : troubles cardiovasculaires sévères, HTA non contrôlée, hyperthyroïdie, glaucome, troubles psychotiques ou bipolaires non stabilisés, anorexie mentale.",
    PSY, saisie=appariement(("Méthylphénidate", "TDAH après 6 ans"), ("Modafinil", "Narcolepsie"), ("Atomoxétine", "TDAH, molécule non stimulante"))))
C(Carte("psyt-stim-ei", "74-26", "complications", "Surveillance du méthylphénidate", "multi", 2,
    "Surveillance d’un enfant sous méthylphénidate ?",
    ["Poids, taille, appétit, sommeil, PA, fréquence cardiaque"],
    ["Carnet de santé", "Fenêtres thérapeutiques"],
    "Effets indésirables",
    "Méthylphénidate : baisse de l’appétit et perte de poids, ralentissement de la croissance (courbe staturo-pondérale), insomnie d’endormissement, céphalées, douleurs abdominales, tachycardie et élévation de la PA, irritabilité, tics, rarement symptômes psychotiques. Mésusage et détournement possibles. Surveillance : poids, taille, PA et fréquence cardiaque à chaque renouvellement, sommeil, humeur ; fenêtres thérapeutiques à discuter. Interactions : IMAO (crise hypertensive).",
    PHARMA, saisie=multiple("+Poids et taille sur la courbe", "+Pression artérielle", "+Fréquence cardiaque", "+Qualité du sommeil", "Lithémie", "Fond d’œil")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "psyt-classes": "lot-074-01",
    "psyt-epid": "lot-074-02",
    "psyt-ap-classes": "lot-074-03",
    "psyt-ap-indic": "lot-074-04",
    "psyt-ap-usage": "lot-074-05",
    "psyt-ap-ei": "lot-074-06",
    "psyt-ap-urgence": "lot-074-07",
    "psyt-ad-classes": "lot-074-08",
    "psyt-ad-indic": "lot-074-09",
    "psyt-ad-usage": "lot-074-10",
    "psyt-ad-ei": "lot-074-11",
    "psyt-anx-classes": "lot-074-12",
    "psyt-anx-indic": "lot-074-13",
    "psyt-anx-duree": "lot-074-14",
    "psyt-anx-ei": "lot-074-15",
    "psyt-anx-urgence": "lot-074-16",
    "psyt-hyp-classes": "lot-074-17",
    "psyt-hyp-indic": "lot-074-18",
    "psyt-hyp-usage": "lot-074-19",
    "psyt-hyp-ei": "lot-074-20",
    "psyt-thymo-classes": "lot-074-21",
    "psyt-thymo-indic": "lot-074-22",
    "psyt-thymo-ei": "lot-074-23",
    "psyt-stim-classes": "lot-074-24",
    "psyt-stim-indic": "lot-074-25",
    "psyt-stim-ei": "lot-074-26"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("psyt-w-urg", "74-07", "medicaments", "Antipsychotiques en urgence", "single", 6,
    "Agitation psychotique sévère : voie d’administration d’un antipsychotique si refus oral ?",
    ["Intramusculaire"],
    ["Injection", "Sédation", "Surveillance"],
    "Voie parentérale",
    "Agitation : privilégier la voie orale ; si refus ou danger, antipsychotique (loxapine, halopéridol) ou benzodiazépine par voie IM, avec surveillance (conscience, PA, FR, ECG pour le QT).",
    PSY, saisie=unique("+Intramusculaire", "Intraveineuse lente", "Sublinguale", "Intrarectale")))
C(Carte("psyt-w-ad-ci", "74-09", "medicaments", "Antidépresseurs : indications", "single", 6,
    "Antidépresseur tricyclique : contre-indication absolue ?",
    ["Glaucome à angle fermé"],
    ["Anticholinergique", "Mydriase", "Pression oculaire"],
    "Effet atropinique",
    "Tricycliques : contre-indiqués si glaucome à angle fermé, adénome prostatique avec rétention, infarctus récent, troubles de conduction ; IMAO non sélectifs associés.",
    PHARMA, saisie=unique("+Glaucome à angle fermé", "Hypertension artérielle", "Asthme", "Diabète de type 2 équilibré")))
C(Carte("psyt-w-ad-ei", "74-11", "medicaments", "Antidépresseurs : effets indésirables", "single", 6,
    "ISRS associé au tramadol : complication grave à craindre ?",
    ["Syndrome sérotoninergique"],
    ["Hyperthermie", "Myoclonies", "Agitation"],
    "Interaction",
    "Syndrome sérotoninergique : agitation, confusion, hyperthermie, sueurs, myoclonies, hyperréflexie, diarrhée ; association ISRS avec tramadol, triptans, IMAO, lithium, millepertuis.",
    PHARMA, saisie=unique("+Syndrome sérotoninergique", "Syndrome malin des neuroleptiques", "Hypoglycémie", "Agranulocytose immunoallergique")))
C(Carte("psyt-w-bzd-ci", "74-13", "medicaments", "Anxiolytiques : contre-indications", "single", 6,
    "Benzodiazépines : contre-indication respiratoire ?",
    ["Insuffisance respiratoire sévère"],
    ["Dépression respiratoire", "Hypercapnie", "BPCO"],
    "Terrain",
    "Benzodiazépines contre-indiquées : insuffisance respiratoire sévère, syndrome d’apnées du sommeil, insuffisance hépatique sévère, myasthénie, hypersensibilité.",
    PHARMA, saisie=unique("+Insuffisance respiratoire sévère", "Hypertension artérielle", "Asthme contrôlé", "Rhinite allergique saisonnière persistante")))
C(Carte("psyt-w-bzd-bu", "74-14", "medicaments", "Anxiolytiques : bon usage", "single", 6,
    "Benzodiazépine chez le sujet âgé : molécule à privilégier ?",
    ["Demi-vie courte"],
    ["Oxazépam", "Accumulation", "Chutes"],
    "Pharmacocinétique",
    "Sujet âgé : préférer une benzodiazépine à demi-vie courte sans métabolite actif (oxazépam), à demi-dose, durée la plus courte ; risque de chutes, confusion, troubles cognitifs.",
    HAS, saisie=unique("+Demi-vie courte", "Demi-vie longue", "Forte dose", "Prescription continue sur plusieurs années")))
C(Carte("psyt-w-bzd-ei", "74-15", "medicaments", "Anxiolytiques : effets indésirables", "single", 6,
    "Arrêt brutal d’une benzodiazépine prise au long cours : risque grave ?",
    ["Crise convulsive"],
    ["Sevrage", "Rebond", "Décroissance progressive"],
    "Syndrome de sevrage",
    "Sevrage en benzodiazépines : anxiété rebond, insomnie, tremblements, confusion, convulsions ; arrêt progressif sur plusieurs semaines. Autres effets : sédation, amnésie, chutes, dépendance.",
    ANSM, saisie=unique("+Crise convulsive", "Hypoglycémie", "Hyperkaliémie", "Insuffisance rénale aiguë fonctionnelle")))
C(Carte("psyt-w-bzd-urg", "74-16", "medicaments", "Anxiolytiques en urgence", "single", 6,
    "Surdosage grave en benzodiazépines avec coma : antidote ?",
    ["Flumazénil"],
    ["Antagoniste", "Récepteur GABA-A", "Courte durée"],
    "Antidote",
    "Flumazénil : antagoniste des benzodiazépines, IV, en titration ; demi-vie courte (resédation possible) ; prudence si co-ingestion de proconvulsivants (tricycliques) ou dépendance (convulsions).",
    PHARMA, saisie=unique("+Flumazénil", "Naloxone", "N-acétylcystéine", "Glucagon")))
C(Carte("psyt-w-hyp-ind", "74-18", "medicaments", "Hypnotiques : indications", "single", 6,
    "Hypnotique : indication reconnue ?",
    ["Insomnie occasionnelle sévère"],
    ["Courte durée", "Transitoire", "Retentissement"],
    "Situation",
    "Hypnotiques (zolpidem, zopiclone, benzodiazépines) : insomnie occasionnelle ou transitoire sévère, durée ≤ 4 semaines sevrage compris. Insomnie chronique : TCC-I en première intention.",
    HAS, saisie=unique("+Insomnie occasionnelle sévère", "Insomnie chronique isolée", "Syndrome d’apnées du sommeil", "Somnolence diurne excessive avec endormissements")))
C(Carte("psyt-w-hyp-bu", "74-19", "medicaments", "Hypnotiques : bon usage", "single", 6,
    "Prescription de zolpidem : règle réglementaire particulière ?",
    ["Ordonnance sécurisée"],
    ["Stupéfiants", "Chevauchement", "Usage détourné"],
    "Réglementation",
    "Zolpidem : prescription sur ordonnance sécurisée (règles proches des stupéfiants), durée ≤ 4 semaines ; information sur la somnolence et la conduite, éviter l’alcool.",
    ANSM, saisie=unique("+Ordonnance sécurisée", "Prescription libre", "Ordonnance bizone", "Prescription hospitalière réservée")))
C(Carte("psyt-w-hyp-ei", "74-20", "medicaments", "Hypnotiques : effets indésirables", "single", 6,
    "Hypnotique : effet indésirable responsable de fractures chez le sujet âgé ?",
    ["Chutes"],
    ["Sédation", "Myorelaxation", "Nuit"],
    "Conséquence traumatique",
    "Hypnotiques : somnolence résiduelle, chutes (fractures du col), amnésie antérograde, comportements automatiques nocturnes (zolpidem), dépendance, interaction avec l’alcool et les dépresseurs du SNC.",
    HAS, saisie=unique("+Chutes", "Hypertension", "Hyperglycémie", "Prise de poids importante")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("psyt-f-ad1", "074-11", "complications", "Antidépresseur : virage", "single", 6,
    "Sous antidépresseur, euphorie, logorrhée et réduction du sommeil : complication ?",
    ["Virage maniaque"],
    ["Humeur", "Bipolarité"],
    "Effet indésirable",
    "Antidépresseurs : effets fréquents (troubles digestifs, dysfonction sexuelle, céphalées, levée d’inhibition), graves (virage maniaque révélant un trouble bipolaire, syndrome sérotoninergique, hyponatrémie, allongement du QT) ; interactions : IMAO, tramadol, triptans.",
    PSY, saisie=unique("+Virage maniaque", "Syndrome sérotoninergique", "Hyponatrémie", "Hyperthyroïdie")))
C(Carte("psyt-f-anx1", "074-16", "methodologie", "Anxiolytique en urgence : préalable", "single", 5,
    "Crise d’angoisse aiguë aux urgences : étape avant tout anxiolytique ?",
    ["Éliminer une cause organique"],
    ["Examen", "Diagnostic différentiel"],
    "Démarche",
    "Crise d’angoisse aiguë : éliminer une cause organique, réassurance dans un lieu calme, puis benzodiazépine per os de demi-vie courte si échec ; puis orientation vers une prise en charge de fond.",
    HAS, saisie=unique("+Éliminer une cause organique", "Injection IM d’emblée", "Hospitalisation sous contrainte", "Débuter un ISRS")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("psyt-e-hyp1", "074-19", "medicaments", "Hypnotique chez le sujet âgé", "single", 4,
    "Hypnotique chez le sujet âgé : posologie ?",
    ["Demi-dose"],
    ["Chutes", "Élimination", "Âge"],
    "Posologie",
    "Bon usage des hypnotiques : dose minimale efficace, durée ≤ 4 semaines sevrage compris, demi-dose chez le sujet âgé (risque de chutes, confusion) ; zolpidem sur ordonnance sécurisée.",
    ANSM, saisie=unique("+Demi-dose", "Dose double", "Dose adulte", "Dose de charge")))
C(Carte("psyt-e-urg1", "074-07", "prises-en-charge", "Agitation : avant le traitement", "single", 4,
    "Agitation aiguë : démarche avant tout traitement sédatif ?",
    ["Rechercher une cause organique"],
    ["Glycémie", "Confusion", "Examen"],
    "Démarche",
    "Agitation aiguë : d’abord rechercher une cause organique (glycémie, hypoxie, sevrage, confusion), approche relationnelle, privilégier la voie orale puis IM si refus.",
    PSY, saisie=unique("+Rechercher une cause organique", "Contention", "Injection IM", "Isolement")))
C(Carte("psyt-e-bzd1", "074-15", "medicaments", "Benzodiazépines et opioïdes", "single", 5,
    "Benzodiazépine associée à un opioïde : risque majoré ?",
    ["Dépression respiratoire"],
    ["Interaction", "Dépresseurs", "Surdosage"],
    "Risque",
    "Les benzodiazépines potentialisent les autres dépresseurs du système nerveux central (alcool, opioïdes) : risque de dépression respiratoire ; arrêt progressif sur plusieurs semaines.",
    ANSM, saisie=unique("+Dépression respiratoire", "Syndrome sérotoninergique", "Hypertension", "Hyperthermie")))
C(Carte("psyt-e-bzd2", "074-15", "medicaments", "Arrêt des benzodiazépines", "single", 4,
    "Benzodiazépine au long cours : modalité d’arrêt ?",
    ["Progressive sur plusieurs semaines"],
    ["Sevrage", "Rebond", "Convulsions"],
    "Modalité",
    "Arrêt des benzodiazépines : diminution progressive sur plusieurs semaines (voire mois) pour éviter le sevrage (anxiété rebond, insomnie, convulsions).",
    HAS, saisie=unique("+Progressive sur plusieurs semaines", "Brutale", "Relais par antipsychotique", "Sur 48 heures")))
C(Carte("psyt-e-hyp2", "074-18", "prises-en-charge", "Insomnie : TCC", "single", 5,
    "TCC de l’insomnie : technique comportementale clé ?",
    ["Restriction du temps au lit"],
    ["Sommeil", "Conditionnement", "Efficacité"],
    "Technique",
    "Insomnie chronique : TCC de l’insomnie (restriction du temps passé au lit, contrôle du stimulus) et règles d’hygiène du sommeil en première intention ; hypnotique seulement en cure courte ≤ 4 semaines.",
    HAS, saisie=unique("+Restriction du temps au lit", "Sieste prolongée", "Coucher précoce", "Lecture au lit")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("psyt-d-bzd1", "074-14", "medicaments", "Arrêt des benzodiazépines", "single", 4,
    "Benzodiazépine prise depuis 3 mois : modalité d’arrêt ?",
    ["Arrêt progressif sur plusieurs semaines"],
    ["Sevrage", "Paliers"],
    "Décroissance",
    "Bon usage : dose minimale efficace, durée courte (anxiolytique 12 semaines sevrage compris, hypnotique 4 semaines, triazolam 2 semaines), information sur les risques dès la première prescription, réévaluation régulière, arrêt progressif sur plusieurs semaines. Sujet âgé : demi-vie courte (oxazépam), risque de chutes et de confusion.",
    PSY, saisie=unique("+Arrêt progressif sur plusieurs semaines", "Arrêt brutal", "Relais par un hypnotique", "Doublement puis arrêt")))
C(Carte("psyt-d-bzd2", "074-14", "medicaments", "Triazolam", "single", 5,
    "Triazolam : durée maximale de prescription ?",
    ["2 semaines"],
    ["Hypnotique", "Courte"],
    "Exception",
    "Durées maximales : anxiolytiques 12 semaines, hypnotiques 4 semaines, triazolam 2 semaines (sevrage compris).",
    ANSM, saisie=unique("+2 semaines", "4 semaines", "12 semaines", "6 mois")))
C(Carte("psyt-d-bzd3", "074-13", "medicaments", "Indications des benzodiazépines", "multi", 4,
    "Indications reconnues des benzodiazépines ?",
    ["Anxiété aiguë intense, sevrage alcoolique, état de mal épileptique"],
    ["Courte durée", "Urgence"],
    "Pour quoi",
    "Indications : anxiété aiguë intense en traitement de courte durée, prévention et traitement du sevrage alcoolique, état de mal épileptique. Non-indication : traitement de fond des troubles anxieux (ISRS, psychothérapie). Contre-indications : insuffisance respiratoire sévère, apnées du sommeil, myasthénie, insuffisance hépatique sévère.",
    PSY, saisie=multiple("+Sevrage alcoolique", "+État de mal épileptique", "+Anxiété aiguë intense", "Traitement de fond du TAG", "Dépression caractérisée")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("psyt-b-ad1", "074-09", "prises-en-charge", "Indications des antidépresseurs", "multi", 4,
    "Indications des antidépresseurs ?",
    ["Dépression caractérisée, TOC, TSPT, phobie sociale, douleurs neuropathiques"],
    ["Anxiété", "Douleur"],
    "AMM",
    "Antidépresseurs : indications : épisode dépressif caractérisé (modéré à sévère ; léger : psychothérapie en première intention), troubles anxieux (anxiété généralisée, trouble panique, phobie sociale, TOC, stress post-traumatique), certaines douleurs neuropathiques (tricycliques, IRSNa). Non indiqués : tristesse réactionnelle, deuil normal, trouble bipolaire en monothérapie. Contre-indications : association IMAO non sélectif ; tricycliques : glaucome par fermeture de l’angle, adénome prostatique avec rétention, infarctus récent.",
    ANSM, saisie=multiple("+Trouble obsessionnel compulsif", "+Phobie sociale", "+Douleurs neuropathiques", "Deuil normal", "Épisode dépressif léger en première intention")))
C(Carte("psyt-b-ad2", "074-09", "prises-en-charge", "Tricycliques : contre-indications", "multi", 5,
    "Antidépresseurs tricycliques : contre-indications ?",
    ["Glaucome par fermeture de l’angle, adénome avec rétention, infarctus récent"],
    ["Anticholinergique", "Cœur"],
    "Contre-indication",
    "Effet anticholinergique et cardiotoxique : glaucome par fermeture de l’angle, adénome prostatique avec rétention, infarctus récent, association IMAO non sélectif.",
    ANSM, saisie=multiple("+Glaucome par fermeture de l’angle", "+Adénome prostatique avec rétention", "+Infarctus récent", "Hypertension artérielle contrôlée", "Asthme")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("psyc-m-anx1", "074-12", "medicaments", "Anxiolytiques", "match", 5,
    "Associer molécule et classe",
    ["Associer"],
    ["Anxiété", "Demi-vie"],
    "Classes",
    "Traitement de fond des troubles anxieux : ISRS et IRSNa (escitalopram, venlafaxine) ; benzodiazépines (alprazolam, demi-vie courte ; diazépam, longue) en traitement de courte durée ; hydroxyzine (antihistaminique) ; prégabaline dans l’anxiété généralisée.",
    PHARMA, saisie=appariement(("Alprazolam", "Benzodiazépine"), ("Hydroxyzine", "Antihistaminique"), ("Venlafaxine", "IRSNa"), ("Prégabaline", "Gabapentinoïde"))))
C(Carte("psyc-m-anx2", "074-12", "medicaments", "Fond des troubles anxieux", "single", 5,
    "Trouble anxieux généralisé : traitement de fond ?",
    ["ISRS"],
    ["Antidépresseur", "Durée"],
    "Classe",
    "Les ISRS et IRSNa sont le traitement de fond des troubles anxieux ; les benzodiazépines restent un traitement de courte durée.",
    HAS, saisie=unique("+ISRS", "Benzodiazépine au long cours", "Lithium", "Méthylphénidate")))
C(Carte("psyc-m-hyp1", "074-17", "medicaments", "Hypnotiques", "multiple", 5,
    "Hypnotiques : molécules ?",
    ["Zolpidem", "Zopiclone", "Loprazolam", "Mélatonine"],
    ["Z-drugs", "Sommeil"],
    "Molécules",
    "Hypnotiques : apparentés benzodiazépines dits Z-drugs (zolpidem, sur ordonnance sécurisée ; zopiclone), benzodiazépines hypnotiques (loprazolam, lormétazépam, estazolam), mélatonine (sujet de plus de 55 ans, enfants avec troubles du neurodéveloppement). Durée maximale 4 semaines.",
    ANSM, saisie=multiple("+Zolpidem", "+Zopiclone", "+Loprazolam", "+Mélatonine", "Méthylphénidate", "Lithium")))
C(Carte("psyc-m-hyp2", "074-17", "medicaments", "Zolpidem", "single", 5,
    "Zolpidem : type d’ordonnance ?",
    ["Sécurisée"],
    ["Mésusage", "Z-drug"],
    "Ordonnance",
    "Le zolpidem est prescrit sur ordonnance sécurisée (mésusage), durée maximale 4 semaines.",
    ANSM, saisie=unique("+Sécurisée", "Simple renouvelable 1 an", "Bizone", "Hospitalière initiale")))
C(Carte("psyc-m-thy1", "074-21", "medicaments", "Thymorégulateurs", "multiple", 5,
    "Thymorégulateurs ?",
    ["Lithium", "Valproate", "Lamotrigine", "Aripiprazole"],
    ["Bipolaire", "Prévention"],
    "Molécules",
    "Thymorégulateurs : lithium (référence), anticonvulsivants (valproate, carbamazépine, lamotrigine dans la prévention des épisodes dépressifs), certains antipsychotiques de deuxième génération ayant une indication dans le trouble bipolaire (aripiprazole, quétiapine, olanzapine).",
    PHARMA, saisie=multiple("+Lithium", "+Valproate", "+Lamotrigine", "+Aripiprazole", "Alprazolam", "Zolpidem")))
C(Carte("psyc-m-thy2", "074-21", "medicaments", "Lamotrigine", "single", 5,
    "Lamotrigine : indication préférentielle dans le trouble bipolaire ?",
    ["Prévenir la dépression"],
    ["Pôle", "Rechute"],
    "Indication",
    "La lamotrigine est utilisée dans la prévention des épisodes dépressifs du trouble bipolaire, peu efficace sur la manie.",
    PHARMA, saisie=unique("+Prévenir la dépression", "Traiter la manie aiguë", "Sevrage alcoolique", "Insomnie")))
C(Carte("psyc-m-sti1", "074-24", "medicaments", "Prescription du méthylphénidate", "multiple", 5,
    "Méthylphénidate : règles de prescription ?",
    ["Ordonnance sécurisée", "28 jours maximum", "Initiale annuelle par un spécialiste"],
    ["Stupéfiant", "Renouvellement"],
    "Règles",
    "Psychostimulants (méthylphénidate ; amphétamines non commercialisées en France hors cas particuliers) : stupéfiant, ordonnance sécurisée, durée maximale de 28 jours, prescription initiale annuelle par un neurologue, un psychiatre ou un pédiatre, en ville ou à l’hôpital (à l’hôpital seulement avant septembre 2021), renouvellements possibles par tout médecin.",
    ANSM, saisie=multiple("+Ordonnance sécurisée", "+28 jours maximum", "+Initiale annuelle par un spécialiste", "Renouvellement 1 an", "Vente libre")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("psyt-r-ad1", "074-08", "medicaments", "Classes d’antidépresseurs", "match", 4,
    "Associer molécule et classe d’antidépresseur",
    ["Associer"],
    ["Recapture", "Classe"],
    "Classes",
    "ISRS (première intention) : sertraline, fluoxétine, paroxétine, escitalopram ; IRSNa : venlafaxine, duloxétine ; noradrénergiques et sérotoninergiques spécifiques : mirtazapine ; tricycliques : clomipramine, amitriptyline ; IMAO ; autres : agomélatine, vortioxétine.",
    PSY, saisie=appariement(("Sertraline", "ISRS"), ("Venlafaxine", "IRSNa"), ("Mirtazapine", "NaSSA"), ("Clomipramine", "Tricyclique"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("psyt-o-ap1", "074-05", "medicaments", "Antipsychotiques chez le sujet âgé", "multiple", 4,
    "Antipsychotique chez le patient âgé dément : règles ?",
    ["Monothérapie à faible dose", "Titration progressive", "Réévaluation à 3 mois", "Surveillance métabolique"],
    ["Démence", "AVC"],
    "Bon usage",
    "Chez le sujet âgé dément : éviter si possible (surmortalité, AVC) ; sinon monothérapie à faible dose, titration progressive, durée la plus courte avec réévaluation à 3 mois ; surveillance métabolique (poids, glycémie, lipides), ECG ; prise de poids plus marquée chez l’enfant.",
    HAS, saisie=multiple("+Monothérapie à faible dose", "+Titration progressive", "+Réévaluation à 3 mois", "+Surveillance métabolique", "Association de deux antipsychotiques", "Dose adulte d’emblée")))
C(Carte("psyt-o-li1", "074-22", "medicaments", "Valproate et femme en âge de procréer", "unique", 4,
    "Valproate chez la femme en âge de procréer ?",
    ["Seulement après échec des alternatives"],
    ["Tératogène", "Programme"],
    "Valproate",
    "Valproate et dérivés : contre-indiqués chez la femme en âge de procréer sauf échec ou intolérance des alternatives, avec programme de prévention des grossesses (contraception, accord de soins annuel). Risque malformatif (spina bifida) et neurodéveloppemental.",
    ANSM, saisie=unique("+Seulement après échec des alternatives", "Première intention si bipolarité", "Libre avec contraception orale", "Préféré au lithium chez la jeune femme")))
C(Carte("psyt-o-li2", "074-22", "medicaments", "Lithium : indications", "multiple", 3,
    "Lithium : indications ?",
    ["Épisode maniaque", "Prévention des rechutes bipolaires", "Potentialisation d’un antidépresseur"],
    ["Thymorégulateur", "Suicide"],
    "Indications",
    "Lithium : traitement curatif de l’épisode maniaque, prévention des rechutes du trouble bipolaire (effet antisuicide), potentialisation d’un antidépresseur dans la dépression résistante. Contre-indications : insuffisance rénale, déshydratation, régime sans sel, cardiopathie instable.",
    PHARMA, saisie=multiple("+Épisode maniaque", "+Prévention des rechutes bipolaires", "+Potentialisation d’un antidépresseur", "Insomnie d’endormissement", "Trouble anxieux généralisé")))
C(Carte("psyt-o-li3", "074-23", "seuils", "Lithémie cible", "unique", 4,
    "Lithémie cible en entretien (mmol/L) ?",
    ["0,5 à 0,8"],
    ["Marge thérapeutique", "Dosage"],
    "Lithémie",
    "Lithémie résiduelle à 12 h : 0,5 à 0,8 mmol/L en entretien (jusqu’à 1,2 en phase aiguë) ; marge thérapeutique étroite ; surdosage favorisé par la déshydratation, les AINS, les diurétiques thiazidiques et les IEC ; tremblement grossier = signe de surdosage.",
    PHARMA, saisie=unique("+0,5 à 0,8", "0,05 à 0,08", "2 à 3", "5 à 8")))
C(Carte("psyt-o-li4", "074-23", "complications", "Lithium : effets indésirables", "multiple", 4,
    "Lithium : effets indésirables ?",
    ["Diabète insipide néphrogénique", "Hypothyroïdie", "Hyperparathyroïdie", "Tremblement fin"],
    ["Rein", "Thyroïde"],
    "Tolérance",
    "Lithium : tremblement fin (grossier si surdosage), polyuro-polydipsie et diabète insipide néphrogénique, insuffisance rénale chronique, hypothyroïdie, hyperparathyroïdie, prise de poids ; tératogène (cardiopathie d’Ebstein).",
    PHARMA, saisie=multiple("+Diabète insipide néphrogénique", "+Hypothyroïdie", "+Hyperparathyroïdie", "+Tremblement fin", "Hyperkaliémie", "Agranulocytose")))
C(Carte("psyt-o-mph1", "074-25", "medicaments", "Méthylphénidate : indications", "multiple", 4,
    "Méthylphénidate : cadre de prescription dans le TDAH ?",
    ["Après échec des mesures non médicamenteuses", "Dans une prise en charge globale", "Avec guidance parentale"],
    ["Enfant", "Psychostimulant"],
    "TDAH",
    "Méthylphénidate : TDAH de l’enfant de 6 ans et plus après échec des mesures non médicamenteuses seules, dans une prise en charge globale (guidance parentale, aménagements scolaires) ; autres psychostimulants : somnolence diurne excessive (narcolepsie). Contre-indiqué si troubles cardiovasculaires sévères.",
    HAS, saisie=multiple("+Après échec des mesures non médicamenteuses", "+Dans une prise en charge globale", "+Avec guidance parentale", "Dès 3 ans en première intention", "Cardiopathie sévère associée")))
C(Carte("psyt-o-mph2", "074-26", "complications", "Méthylphénidate : effets indésirables", "multiple", 3,
    "Méthylphénidate : effets indésirables ?",
    ["Insomnie d’endormissement", "Baisse de l’appétit", "Douleurs abdominales", "Ralentissement de la croissance"],
    ["Courbe", "Fenêtre"],
    "Tolérance",
    "Fréquents : insomnie d’endormissement, baisse de l’appétit, douleurs abdominales, céphalées ; ralentissement de la croissance (surveiller la courbe staturo-pondérale, fenêtres thérapeutiques à discuter) ; tachycardie, HTA ; rarement symptômes psychotiques.",
    ANSM, saisie=multiple("+Insomnie d’endormissement", "+Baisse de l’appétit", "+Douleurs abdominales", "+Ralentissement de la croissance", "Prise de poids", "Hypotension")))
C(Carte("psyt-o-cls1", "074-01", "medicaments", "Classes de psychotropes", "match", 3,
    "Molécule et classe de psychotrope : appariez.",
    ["Appariement"],
    ["Psychisme", "Classes"],
    "Classes",
    "Psychotropes : antipsychotiques (neuroleptiques), antidépresseurs, régulateurs de l’humeur, anxiolytiques (benzodiazépines surtout), hypnotiques, psychostimulants.",
    PHARMA, saisie=appariement(("Halopéridol", "Antipsychotique"), ("Sertraline", "Antidépresseur"), ("Lithium", "Régulateur de l’humeur"), ("Oxazépam", "Anxiolytique"), ("Méthylphénidate", "Psychostimulant"))))
C(Carte("psyt-o-cls2", "074-03", "medicaments", "Antipsychotiques typiques et atypiques", "match", 4,
    "Antipsychotique et famille : appariez.",
    ["Appariement"],
    ["Génération", "Extrapyramidal"],
    "Familles",
    "Typiques (1re génération) : halopéridol, cyamémazine, lévomépromazine (phénothiazines sédatives). Atypiques (2e génération) : olanzapine, rispéridone, aripiprazole ; clozapine réservée aux schizophrénies résistantes. Les atypiques donnent moins d’effets extrapyramidaux mais plus d’effets métaboliques.",
    PHARMA, saisie=appariement(("Cyamémazine", "Typique sédatif"), ("Halopéridol", "Typique incisif"), ("Olanzapine", "Atypique"), ("Clozapine", "Atypique des formes résistantes"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("psyt-i-hyp1", "074-20", "complications", "Hypnotiques : effets indésirables", "multiple", 3,
    "Hypnotiques : effets indésirables ?",
    ["Amnésie antérograde", "Somnolence résiduelle le lendemain", "Comportements complexes pendant le sommeil", "Chutes"],
    ["Conduite", "Dépendance"],
    "Tolérance",
    "Benzodiazépines et apparentés : amnésie antérograde, troubles de mémoire, somnolence résiduelle le lendemain (conduite automobile), chutes, comportements complexes pendant le sommeil (somnambulisme sous zolpidem), dépendance ; antihistaminiques : effets anticholinergiques chez le sujet âgé.",
    PHARMA, saisie=multiple("+Amnésie antérograde", "+Somnolence résiduelle le lendemain", "+Comportements complexes pendant le sommeil", "+Chutes", "Hypertension artérielle", "Hyperglycémie")))
C(Carte("psyt-i-ap1", "074-04", "medicaments", "Antipsychotiques : indications et contre-indications", "match", 4,
    "Situation et statut d’un antipsychotique : appariez.",
    ["Appariement"],
    ["Prescription", "Démence"],
    "Usage",
    "Indications : schizophrénie, épisode maniaque, prévention des rechutes du trouble bipolaire, certains troubles du comportement sévères. Non-indication : troubles du comportement de la démence en dehors d’une situation sévère. Contre-indications : QT long, antécédent de syndrome malin, maladie de Parkinson (sauf clozapine faible dose), glaucome à angle fermé et adénome prostatique pour les molécules anticholinergiques.",
    HAS, saisie=appariement(("Épisode maniaque", "Indication"), ("Agitation modérée de la démence", "Non-indication"), ("Antécédent de syndrome malin", "Contre-indication"), ("Parkinson et hallucinations", "Clozapine faible dose"))))

# --- couverture 2026-12 (vague 20) ---
C(Carte("psyt-l-ei1", "074-06", "medicaments", "Effets indésirables des antipsychotiques", "match", 3,
    "Effet indésirable et surveillance : appariez.",
    ["Appariement"],
    ["Neuroleptiques", "Tolérance"],
    "Effets",
    "Clozapine : agranulocytose → hémogramme hebdomadaire les 18 premières semaines, mensuel jusqu’à 1 an, puis espacé (ANSM 2025). Allongement du QT : torsades de pointes → ECG. Syndrome malin : hyperthermie, rigidité, troubles de conscience → CPK. Effets extrapyramidaux (dyskinésies aiguës, akathisie, dyskinésies tardives) ; hypotension orthostatique ; prise de poids.",
    ANSM, saisie=appariement(("Agranulocytose sous clozapine", "Hémogramme hebdomadaire"), ("Torsades de pointes", "ECG avec QTc"), ("Syndrome malin", "Dosage des CPK"), ("Syndrome métabolique", "Glycémie et lipides"))))
C(Carte("psyt-l-ei2", "074-06", "medicaments", "Clozapine : surveillance", "unique", 4,
    "Clozapine : hémogramme hebdomadaire pendant combien de temps ?",
    ["18 semaines"],
    ["Neutrophiles", "Résistance"],
    "Durée",
    "Sous clozapine, l’hémogramme est hebdomadaire les 18 premières semaines, mensuel jusqu’à 1 an, toutes les 12 semaines la 2e année, puis annuel en l’absence de neutropénie (ANSM 2025 ; risque d’agranulocytose).",
    ANSM, saisie=unique("+18 semaines", "2 semaines", "1 an", "6 semaines")))
C(Carte("psyt-l-ei3", "074-06", "medicaments", "Effets extrapyramidaux", "truefalse", 3,
    "Effets indésirables des antipsychotiques : vrai ou faux ?",
    ["Évaluer"],
    ["Neuroleptiques", "Tolérance"],
    "Effets",
    "Effets extrapyramidaux : dyskinésies aiguës (précoces), syndrome parkinsonien, akathisie, dyskinésies tardives (après des mois, parfois irréversibles). Autres : hypotension orthostatique, allongement du QT avec torsades de pointes, hyperprolactinémie, syndrome malin avec troubles de conscience.",
    PSY, saisie=vrai_faux("V Dyskinésies tardives parfois irréversibles | Dyskinésies tardives réversibles en quelques jours", "V Hypotension orthostatique fréquente | Hypertension orthostatique fréquente", "V Troubles de conscience dans le syndrome malin | Conscience normale dans le syndrome malin")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("psyt-a-ad1", "074-10", "medicaments", "Antidépresseurs : bon usage", "truefalse", 3,
    "Prescrire un antidépresseur : vrai ou faux ?",
    ["Évaluer"],
    ["Âge", "Arrêt"],
    "Bon usage",
    "Dose efficace atteinte progressivement ; évaluer l’efficacité à 4-8 semaines ; arrêt progressif (syndrome de sevrage). Chez l’enfant et l’adolescent : psychothérapie d’abord, fluoxétine si besoin, surveillance du risque suicidaire (comme chez le jeune adulte). Chez le sujet âgé : doses initiales réduites.",
    PSY, saisie=vrai_faux("V Efficacité jugée à 4-8 semaines | Efficacité jugée à 3 jours", "V Psychothérapie d’abord chez l’adolescent | Antidépresseur d’abord chez l’adolescent", "V Doses initiales réduites chez l’âgé | Doses initiales doublées chez l’âgé")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("psyt-c-epi1", "074-02", "medicaments", "Consommation de psychotropes", "truefalse", 3,
    "Psychotropes : qui en consomme, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Âgé", "Prescription"],
    "Épidémiologie",
    "Environ 1 Français sur 7 en reçoit au moins une fois par an, avec une consommation plus élevée chez les femmes et les personnes âgées ; mésusage fréquent : benzodiazépines au long cours, antipsychotiques prescrits dans les troubles du comportement de la démence.",
    PHARMA, saisie=vrai_faux("V ≈ 1 Français sur 7 par an | ≈ 1 Français sur 70 par an", "V Plus fréquent chez les femmes | Plus fréquent chez les hommes", "V Benzodiazépines au long cours : mésusage | Benzodiazépines au long cours : usage recommandé")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("psyt-n2-ad1", "074-11", "medicaments", "Effets indésirables des antidépresseurs", "match", 3,
    "Classe d’antidépresseur et effet indésirable typique : appariez.",
    ["Appariement"],
    ["Humeur", "Tolérance"],
    "Pharmacologie",
    "ISRS : troubles digestifs, dysfonction sexuelle, hyponatrémie, syndrome sérotoninergique. Tricycliques : effets anticholinergiques (rétention urinaire, glaucome), cardiotoxicité. Mirtazapine : prise de poids, sédation. Tous : virage maniaque révélant un trouble bipolaire, levée d’inhibition.",
    PHARMA, saisie=appariement(("ISRS", "Dysfonction sexuelle"), ("Tricyclique", "Rétention urinaire"), ("Mirtazapine", "Prise de poids"))))
C(Carte("psyt-n2-ad2", "074-11", "complications", "Virage maniaque", "unique", 3,
    "Euphorie et logorrhée 2 semaines après un ISRS : signification ?",
    ["Trouble bipolaire révélé"],
    ["Humeur", "Manie"],
    "Effet grave",
    "Un virage maniaque sous antidépresseur révèle un trouble bipolaire : arrêt de l’antidépresseur, traitement thymorégulateur.",
    HAS, saisie=unique("+Trouble bipolaire révélé", "Efficacité optimale du traitement", "Syndrome de sevrage", "Hyponatrémie")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("psyt-q2-urg1", "074-16", "medicaments", "Anxiolytique en urgence", "truefalse", 3,
    "Crise d’angoisse aiguë aux urgences : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Angoisse", "Voie"],
    "Urgence",
    "Réassurance d’abord ; si besoin, benzodiazépine par voie orale (absorption intramusculaire irrégulière : la voie IM n’est pas préférable). Prudence si insuffisance respiratoire ou co-ingestion. Puis orientation vers une prise en charge de fond.",
    PHARMA, saisie=vrai_faux("V Voie orale privilégiée | Voie intramusculaire privilégiée", "V Absorption IM irrégulière | Absorption IM plus rapide", "V Orientation vers un suivi | Pas de suivi après la crise")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("psyt-r2-agi1", "074-07", "medicaments", "Agitation aiguë : antipsychotique", "truefalse", 3,
    "Agitation aiguë psychotique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Psychose", "Urgence"],
    "Urgence",
    "Approche relationnelle d’abord ; privilégier la voie orale si le patient l’accepte (par exemple loxapine), sinon intramusculaire (loxapine, halopéridol ± benzodiazépine). ECG (QT), surveillance de la vigilance et des constantes ; contention en dernier recours.",
    HAS, saisie=vrai_faux("V Voie orale si acceptée | Voie IM d’emblée en règle", "V ECG pour le QT | ECG inutile", "V Contention en dernier recours | Contention en premier recours")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("psyt-s2-hyp1", "074-19", "medicaments", "Hypnotiques : bon usage", "truefalse", 2,
    "Prescription d’un hypnotique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sommeil", "Prescription"],
    "Bon usage",
    "Hypnotiques (benzodiazépines et apparentés) : dose minimale efficace, durée maximale 4 semaines sevrage compris, prise au coucher, information sur la somnolence et la dépendance ; zolpidem soumis à des règles proches des stupéfiants (ordonnance sécurisée). Sujet âgé : demi-dose, risque de chute et de confusion.",
    HAS, saisie=vrai_faux("V Durée ≤ 4 semaines | Durée ≤ 12 mois", "V Prise au coucher | Prise au réveil", "V Sujet âgé : demi-dose | Sujet âgé : double dose")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("psyt-u2-bzd1", "074-13", "medicaments", "Anxiolytiques chez le sujet âgé", "truefalse", 3,
    "Benzodiazépines anxiolytiques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Anxiété", "Personne âgée"],
    "Bon usage",
    "Benzodiazépines : indiquées pour l’anxiété aiguë ou la crise d’angoisse, en traitement court ; elles ne sont pas un traitement de fond des troubles anxieux (antidépresseurs, psychothérapie). Contre-indications : insuffisance respiratoire sévère, apnées du sommeil non traitées, insuffisance hépatique sévère, myasthénie. Prudence chez le sujet âgé : préférer une demi-vie courte comme l’oxazépam (chutes, confusion).",
    PSY, saisie=vrai_faux("V Oxazépam préféré chez le sujet âgé | Demi-vie longue préférée chez le sujet âgé", "V Pas en traitement de fond | Traitement de fond de l’anxiété généralisée", "V Myasthénie : contre-indication | Myasthénie : indication")))
C(Carte("psyt-u2-hyp1", "074-18", "medicaments", "Hypnotiques : bon usage", "unique", 2,
    "Hypnotique pour insomnie : durée maximale de prescription, sevrage compris ?",
    ["4 semaines"],
    ["Sommeil", "Benzodiazépine"],
    "Durée",
    "Insomnie : thérapie cognitivo-comportementale (contrôle du stimulus, restriction du temps au lit) et règles d’hygiène du sommeil en première intention. Hypnotique seulement en cure courte, à la dose la plus faible, durée ≤ 4 semaines sevrage compris. Contre-indications : insuffisance respiratoire sévère, apnées du sommeil, myasthénie, insuffisance hépatique sévère.",
    HAS, saisie=unique("+4 semaines", "12 semaines", "8 semaines", "6 mois")))
C(Carte("psyt-u2-bu1", "074-14", "medicaments", "Anxiolytiques : règles de prescription", "multiple", 2,
    "Règles de bon usage d’une benzodiazépine anxiolytique ?",
    ["Dose minimale efficace", "Durée maximale de 12 semaines, sevrage compris", "Information sur les risques dès la première prescription", "Réévaluation régulière"],
    ["Ordonnance", "Dépendance"],
    "Règles",
    "Bon usage : dose minimale efficace, durée limitée (anxiolytique 12 semaines, hypnotique 4 semaines, sevrage compris), information sur les risques dès la première prescription (dépendance, chutes, troubles cognitifs), réévaluation régulière, arrêt progressif. Le sujet âgé est le plus exposé aux chutes.",
    HAS, saisie=multiple("+Dose minimale efficace", "+Durée maximale de 12 semaines, sevrage compris", "+Information sur les risques dès la première prescription", "+Réévaluation régulière", "Arrêt brutal en fin de traitement", "Associer deux benzodiazépines")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("psyt-w2-psy1", "074-24", "medicaments", "Psychostimulants", "truefalse", 3,
    "Méthylphénidate : vrai ou faux ?",
    ["Vrai/Faux"],
    ["TDAH", "Stupéfiant"],
    "Prescription",
    "Psychostimulants : méthylphénidate (forme immédiate ou à libération prolongée), modafinil (narcolepsie) ; amphétamines non commercialisées en France hors cas particuliers. Méthylphénidate : stupéfiant, ordonnance sécurisée, durée maximale de 28 jours, prescription initiale annuelle par un neurologue, un psychiatre ou un pédiatre, en ville ou à l’hôpital (à l’hôpital seulement avant septembre 2021), renouvellements possibles par tout médecin.",
    ANSM, saisie=vrai_faux("V Prescription limitée à 28 jours | Prescription limitée à 6 mois", "V Renouvellement par le médecin traitant | Renouvellement réservé à l’hôpital à chaque fois", "V Formes immédiate et prolongée | Forme injectable")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("psyt-x2-hyp1", "074-17", "medicaments", "Hypnotiques", "truefalse", 2,
    "Prescrire un hypnotique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sommeil", "Insomnie"],
    "Durée",
    "Hypnotiques : benzodiazépines (estazolam, loprazolam), apparentés dits Z-drugs (zolpidem, zopiclone), antihistaminiques H1 ; durée maximale 4 semaines. Mélatonine : sujet de plus de 55 ans, enfants avec troubles du neurodéveloppement.",
    ANSM, saisie=vrai_faux("V Durée maximale 4 semaines | Durée maximale 6 mois", "V Zolpidem : apparenté aux benzodiazépines | Zolpidem : antihistaminique", "V Mélatonine après 55 ans | Mélatonine avant 18 ans en première intention")))
C(Carte("psyt-x2-lit1", "074-22", "medicaments", "Contre-indications du lithium", "multiple", 2,
    "Contre-indications du lithium ?",
    ["Insuffisance rénale", "Régime désodé", "Insuffisance cardiaque"],
    ["Thymorégulateur", "Rein"],
    "Prudence",
    "Contre-indications du lithium : insuffisance rénale, insuffisance cardiaque, déplétion sodée, régime désodé, association aux diurétiques, IEC, AINS (à éviter), grossesse au 1er trimestre (relative). Bilan préalable : fonction rénale, TSH, calcémie, ECG, β-hCG.",
    PSY, saisie=multiple("+Insuffisance rénale", "+Régime désodé", "+Insuffisance cardiaque", "Hypertension artérielle traitée par amlodipine", "Migraine")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("psyt-y2-lit1", "074-23", "seuils", "Lithémie cible", "unique", 2,
    "Lithémie résiduelle cible en traitement d’entretien ?",
    ["0,5 à 0,8 mmol/L"],
    ["Thymorégulateur", "Dosage"],
    "Cible",
    "Lithium : marge thérapeutique étroite ; lithémie résiduelle à 12 h de 0,5 à 0,8 mmol/L en entretien, jusqu’à 1,2 en phase aiguë. Surdosage favorisé par la déshydratation, le régime désodé, les AINS, diurétiques, IEC. Effets : tremblement, polyurie, hypothyroïdie, prise de poids.",
    PSY, saisie=unique("+0,5 à 0,8 mmol/L", "2 à 3 mmol/L", "0,05 à 0,1 mmol/L", "5 à 8 mmol/L")))
C(Carte("psyt-y2-psy1", "074-25", "medicaments", "Psychostimulants", "truefalse", 2,
    "Psychostimulants : vrai ou faux ?",
    ["Vrai/Faux"],
    ["TDAH", "Narcolepsie"],
    "Indications",
    "Méthylphénidate : TDAH de l’enfant (après 6 ans) et de l’adulte, en seconde intention après les mesures non médicamenteuses (aménagements scolaires, guidance) ; modafinil, pitolisant, oxybate de sodium : somnolence diurne excessive de la narcolepsie. Contre-indiqué si troubles cardiovasculaires sévères.",
    PSY, saisie=vrai_faux("V TDAH en seconde intention | TDAH avant les mesures éducatives", "V Narcolepsie : indication | Insomnie : indication", "V Troubles cardiovasculaires sévères : contre-indication | Troubles cardiovasculaires : indication")))
C(Carte("psyt-y2-ap1", "074-05", "medicaments", "Antipsychotiques chez le sujet âgé", "truefalse", 2,
    "Antipsychotiques chez le sujet âgé dément : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Démence", "Neuroleptique"],
    "Bon usage",
    "Chez le sujet âgé dément : éviter si possible (surmortalité, AVC, chutes, sédation), faible dose, durée courte, réévaluation ; contre-indiqués dans la démence à corps de Lewy. Chez l’enfant : prise de poids plus marquée. Surveillance métabolique, ECG, prolactine si signes, éducation du patient.",
    ANSM, saisie=vrai_faux("V Surmortalité chez le dément | Mortalité réduite chez le dément", "V Durée courte et réévaluée | Traitement au long cours de principe", "V Prise de poids plus marquée chez l’enfant | Prise de poids moindre chez l’enfant")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("psyt-a3-bzd1", "074-15", "medicaments", "Benzodiazépines : effets indésirables", "multiple", 2,
    "Benzodiazépines : effets indésirables cognitifs et comportementaux ?",
    ["Réactions paradoxales", "Troubles mnésiques", "Chutes"],
    ["Anxiolytique", "Sédation"],
    "Effets",
    "Benzodiazépines : sédation, troubles mnésiques, chutes, réactions paradoxales (agitation), dépendance et syndrome de sevrage (convulsions) ; potentialisent les autres dépresseurs du SNC (alcool, opioïdes : dépression respiratoire) ; prudence pour la conduite automobile.",
    PHARMA, saisie=multiple("+Réactions paradoxales", "+Troubles mnésiques", "+Chutes", "Hypertension artérielle", "Syndrome sérotoninergique")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("psyt-b3-vir1", "074-11", "complications", "Antidépresseur : levée d’inhibition", "unique", 2,
    "Début d’antidépresseur : risque lié à la levée d’inhibition ?",
    ["Passage à l’acte suicidaire"],
    ["Dépression", "Traitement"],
    "Risque",
    "Effets fréquents des antidépresseurs (ISRS : nausées, hyponatrémie, troubles sexuels ; tricycliques : anticholinergiques, cardiotoxicité). Levée d’inhibition en début de traitement : risque suicidaire majoré ; virage maniaque : arrêt de l’antidépresseur et traitement thymorégulateur ; syndrome sérotoninergique avec tramadol.",
    PHARMA, saisie=unique("+Passage à l’acte suicidaire", "Syndrome malin", "Agranulocytose", "Hypoglycémie sévère nocturne prolongée")))
C(Carte("psyt-b3-pan1", "074-16", "prises-en-charge", "Crise d’angoisse : première étape", "order", 2,
    "Crise d’angoisse aiguë aux urgences : ordonnez la prise en charge.",
    ["Ordre"],
    ["Panique", "Urgences"],
    "Étapes",
    "Crise d’angoisse aiguë : éliminer une cause organique (ECG, glycémie selon le contexte), réassurance dans un lieu calme, benzodiazépine orale si échec (prudence si insuffisance respiratoire), puis orientation vers une prise en charge de fond.",
    HAS, saisie=ordre("Éliminer une cause organique", "Réassurance au calme", "Benzodiazépine si échec", "Orientation de fond")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("psyt-c3-ci1", "074-18", "medicaments", "Hypnotiques : contre-indications", "multiple", 2,
    "Hypnotiques (Z-drugs) : contre-indications ?",
    ["Insuffisance respiratoire sévère", "Apnées du sommeil non traitées", "Myasthénie"],
    ["Psychotrope", "Médicament"],
    "Contre-indications",
    "Insomnie chronique : TCC (contrôle du stimulus, restriction du temps au lit) et règles d’hygiène du sommeil en première intention ; hypnotiques : insomnie occasionnelle ou transitoire sévère, à la dose la plus faible, 4 semaines maximum sevrage compris. Contre-indications (celles des benzodiazépines) : insuffisance respiratoire sévère, syndrome d’apnées du sommeil non appareillé, insuffisance hépatique sévère, myasthénie.",
    ANSM, saisie=multiple("+Insuffisance respiratoire sévère", "+Apnées du sommeil non traitées", "+Myasthénie", "Hypertension artérielle", "Diabète équilibré")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("psyt-d3-zolp1", "074-19", "medicaments", "Zolpidem : prescription", "multiple", 2,
    "Hypnotique : règles de prescription ?",
    ["4 semaines maximum", "Ordonnance sécurisée pour le zolpidem", "Information sur la somnolence"],
    ["Sommeil", "Prescription"],
    "Règles",
    "Hypnotiques (benzodiazépines hypnotiques, zolpidem, zopiclone) : durée maximale 4 semaines (sevrage compris), zolpidem soumis à des règles proches des stupéfiants (ordonnance sécurisée), dose minimale efficace, demi-dose chez le sujet âgé ; information sur la dépendance, information sur la somnolence (conduite), éviter l’alcool.",
    ANSM, saisie=multiple("+4 semaines maximum", "+Ordonnance sécurisée pour le zolpidem", "+Information sur la somnolence", "Renouvellement illimité", "Association systématique à l’alcool")))
C(Carte("psyt-d3-anx1", "074-12", "medicaments", "Anxiolytiques : classes", "match", 2,
    "Molécule à visée anxiolytique et classe : appariez.",
    ["Appariement"],
    ["Anxiété", "Médicament"],
    "Classes",
    "Anxiolytiques : benzodiazépines (demi-vie courte ou longue, traitement de courte durée), hydroxyzine (antihistaminique), buspirone, prégabaline dans l’anxiété généralisée ; ISRS et IRSNa sont le traitement de fond des troubles anxieux, les benzodiazépines restant un traitement de courte durée.",
    PSY, saisie=appariement(("Alprazolam", "Benzodiazépine"), ("Hydroxyzine", "Antihistaminique"), ("Escitalopram", "ISRS"), ("Venlafaxine", "IRSNa"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("psyt-e3-thy1", "074-21", "medicaments", "Thymorégulateurs : classes", "match", 2,
    "Thymorégulateur et classe : appariez.",
    ["Appariement"],
    ["Humeur", "Médicament"],
    "Classes",
    "Thymorégulateurs : sels de lithium (référence) ; antiépileptiques : valproate et divalproate, carbamazépine, lamotrigine (prévention des épisodes dépressifs) ; antipsychotiques de 2e génération à propriétés thymorégulatrices : aripiprazole, quétiapine, olanzapine, rispéridone.",
    PHARMA, saisie=appariement(("Lithium", "Sel minéral"), ("Lamotrigine", "Antiépileptique"), ("Quétiapine", "Antipsychotique de 2e génération"))))
C(Carte("psyt-e3-int1", "074-23", "medicaments", "Lithium : interactions", "multiple", 2,
    "Médicaments augmentant la lithiémie ?",
    ["AINS", "IEC", "Diurétique thiazidique"],
    ["Lithium", "Interaction"],
    "Interactions",
    "Lithium : marge thérapeutique étroite (cible 0,5 à 0,8 mmol/L en entretien) ; augmentation de la lithiémie : AINS, IEC, ARA2, diurétiques thiazidiques, déshydratation, régime désodé ; effets indésirables : tremblement, polyurie-polydipsie (diabète insipide néphrogénique), hypothyroïdie, hyperparathyroïdie, prise de poids, néphropathie au long cours ; surdosage : confusion, ataxie, diarrhée.",
    ANSM, saisie=multiple("+AINS", "+IEC", "+Diurétique thiazidique", "Paracétamol", "Amoxicilline")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("psyt-g3-isrs1", "074-11", "medicaments", "ISRS : effets indésirables", "multiple", 2,
    "ISRS : effets indésirables fréquents ?",
    ["Dysfonctions sexuelles", "Nausées", "Hyponatrémie"],
    ["Antidépresseur", "Tolérance"],
    "Effets",
    "ISRS : effets indésirables : nausées, troubles digestifs (début), céphalées, insomnie ou somnolence, dysfonctions sexuelles, hyponatrémie (sujet âgé, SIADH), saignements (avec antiagrégants, AINS), syndrome sérotoninergique (associations), allongement du QT (citalopram, escitalopram), levée d’inhibition ; syndrome d’arrêt si arrêt brutal.",
    ANSM, saisie=multiple("+Dysfonctions sexuelles", "+Nausées", "+Hyponatrémie", "Hypotension orthostatique majeure", "Hypertrichose")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("psyt-h3-bzd1", "074-15", "medicaments", "Benzodiazépines : effets indésirables", "multiple", 2,
    "Benzodiazépines : risques à connaître ?",
    ["Dépression respiratoire majorée avec les opioïdes", "Convulsions en cas d’arrêt brutal", "Anxiété rebond au sevrage"],
    ["Sédatif", "Sommeil"],
    "Risques",
    "Benzodiazépines : potentialisent les autres dépresseurs du SNC (alcool, opioïdes : dépression respiratoire majorée) ; prudence pour la conduite automobile ; dépendance ; syndrome de sevrage (anxiété rebond, convulsions en cas d’arrêt brutal) ; arrêt progressif sur plusieurs semaines.",
    HAS, saisie=multiple("+Dépression respiratoire majorée avec les opioïdes", "+Convulsions en cas d’arrêt brutal", "+Anxiété rebond au sevrage", "Hypertension artérielle maligne", "Hyperglycémie")))
C(Carte("psyt-h3-bzd2", "074-15", "prises-en-charge", "Benzodiazépines : arrêt", "unique", 2,
    "Benzodiazépine prise depuis des mois : modalité d’arrêt ?",
    ["Arrêt progressif sur plusieurs semaines"],
    ["Anxiété", "Sevrage"],
    "Arrêt",
    "Arrêt d’une benzodiazépine au long cours : arrêt progressif sur plusieurs semaines (voire mois) pour éviter le syndrome de sevrage et les convulsions.",
    HAS, saisie=unique("+Arrêt progressif sur plusieurs semaines", "Arrêt immédiat le jour même", "Relais immédiat par un autre anxiolytique", "Arrêt brutal sous couvert d’un antidépresseur")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("psyt-i3-agi1", "074-07", "medicaments", "Agitation aiguë : antipsychotiques", "order", 2,
    "Agitation aiguë : ordonner la prise en charge",
    ["Ordre"],
    ["Agitation", "Urgence"],
    "Urgence",
    "Agitation aiguë : approche relationnelle d’abord, rechercher une cause organique, proposer un traitement oral (par exemple loxapine), puis IM si refus (halopéridol ± benzodiazépine), contention sur décision médicale en dernier recours ; surveillance (conscience, fréquence respiratoire).",
    HAS, saisie=ordre("Approche relationnelle", "Recherche d’une cause organique", "Traitement oral proposé", "Injection intramusculaire si refus")))
C(Carte("psyt-i3-urg1", "074-16", "medicaments", "Anxiété aiguë : anxiolytiques en urgence", "truefalse", 2,
    "Anxiolytiques en urgence : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Anxiété", "Urgence"],
    "Urgence",
    "Crise d’angoisse aiguë : approche relationnelle d’abord, éliminer une cause organique (glycémie selon le contexte) ; puis benzodiazépine per os de demi-vie courte si échec ; prudence si insuffisance respiratoire (contrôle respiratoire) ou co-ingestion ; puis orientation vers une prise en charge de fond (thérapie cognitive, antidépresseur si troubles récurrents).",
    HAS, saisie=vrai_faux("V Benzodiazépine de demi-vie courte | Benzodiazépine de demi-vie longue en IV", "V Prudence si insuffisance respiratoire | Indication préférentielle si insuffisance respiratoire", "F Benzodiazépine avant l’approche relationnelle | Approche relationnelle d’abord")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("psyt-j3-hyp1", "074-18", "medicaments", "Hypnotiques : bon usage", "truefalse", 2,
    "Hypnotiques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sommeil", "Âgé"],
    "Hypnotiques",
    "Insomnie : TCC de l’insomnie (contrôle du stimulus, restriction du temps au lit) et règles d’hygiène du sommeil en première intention ; hypnotique seulement en cure courte ≤ 4 semaines sevrage compris, à la dose la plus faible ; contre-indications : celles des benzodiazépines (insuffisance respiratoire sévère, SAOS non appareillé, myasthénie, insuffisance hépatique sévère) ; éviter chez le sujet âgé (chutes).",
    HAS, saisie=vrai_faux("V Durée ≤ 4 semaines sevrage compris | Durée ≤ 6 mois sevrage compris", "V Contrôle du stimulus en première intention | Hypnotique en première intention", "F Recommandés chez le sujet âgé | Déconseillés chez le sujet âgé")))
C(Carte("psyt-j3-li1", "074-22", "medicaments", "Lithium et valproate : contre-indications", "truefalse", 3,
    "Thymorégulateurs : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Humeur", "Grossesse"],
    "Lithium",
    "Contre-indications du lithium : insuffisance rénale, déplétion sodée (régime désodé, diurétiques), insuffisance cardiaque, premier trimestre de grossesse (cardiopathie d’Ebstein) ; associations à éviter : AINS, IEC, diurétiques ; valproate contre-indiqué chez la femme en âge de procréer sauf échec des alternatives (accord de soins annuel) ; indications : traitement curatif de l’épisode maniaque et prévention des rechutes.",
    ANSM, saisie=vrai_faux("V Lithium déconseillé au premier trimestre | Lithium recommandé au premier trimestre", "V Valproate : accord de soins annuel chez la femme | Valproate sans formalité chez la femme", "F Régime désodé conseillé sous lithium | Déplétion sodée à éviter sous lithium")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("psyt-k3-mph1", "074-26", "medicaments", "Méthylphénidate : effets indésirables", "multiple", 2,
    "Méthylphénidate : effets indésirables et surveillance ?",
    ["Baisse de l’appétit", "Ralentissement de la croissance", "Hausse de la fréquence cardiaque"],
    ["Enfant", "Attention"],
    "Psychostimulant",
    "Méthylphénidate : baisse de l’appétit, insomnie, céphalées, douleurs abdominales, tachycardie et hausse de PA, ralentissement de croissance (surveiller la courbe staturo-pondérale), rarement symptômes psychotiques ; fréquence cardiaque et PA à chaque renouvellement ; interaction IMAO (crise hypertensive) ; mésusage et détournement possibles ; fenêtres thérapeutiques à discuter.",
    ANSM, saisie=multiple("+Baisse de l’appétit", "+Ralentissement de la croissance", "+Hausse de la fréquence cardiaque", "Prise de poids importante", "Bradycardie profonde")))
C(Carte("psyt-k3-li2", "074-23", "medicaments", "Lithium : effets indésirables", "truefalse", 2,
    "Lithium : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Humeur", "Rein"],
    "Lithémie",
    "Lithium : marge thérapeutique étroite ; lithémie résiduelle à 12 h (0,5-0,8 mmol/L, jusqu’à 1,2 en phase aiguë) ; surdosage favorisé par la déshydratation, les AINS, IEC, diurétiques ; effets : tremblement, prise de poids, hypothyroïdie, diabète insipide néphrogénique, insuffisance rénale ; valproate : tératogène (spina bifida), hépatotoxique ; lamotrigine : syndrome de Stevens-Johnson.",
    ANSM, saisie=vrai_faux("V Lithémie résiduelle à 12 h | Lithémie au pic à 1 h", "V Diabète insipide néphrogénique | Diabète sucré de type 1", "F Marge thérapeutique large | Marge thérapeutique étroite")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("psyt-m3-ad1", "074-11", "medicaments", "Antidépresseurs : effets indésirables", "truefalse", 2,
    "Antidépresseurs : effets indésirables et interactions, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Dépression", "Médicament"],
    "Effets indésirables",
    "Effets fréquents des antidépresseurs (ISRS) : troubles digestifs, céphalées, troubles sexuels, hyponatrémie chez le sujet âgé ; levée d’inhibition en début de traitement : risque suicidaire majoré (surtout avant 25 ans) ; virage maniaque : arrêt de l’antidépresseur et traitement thymorégulateur ; syndrome sérotoninergique (association ISRS avec tramadol, triptans, IMAO, linézolide) ; syndrome d’arrêt si arrêt brutal : arrêt progressif.",
    ANSM, saisie=vrai_faux("V Levée d’inhibition en début de traitement | Levée d’inhibition après 1 an", "V ISRS et tramadol : syndrome sérotoninergique | ISRS et tramadol : syndrome malin des neuroleptiques", "F Arrêt brutal recommandé | Arrêt progressif recommandé")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("psyt-o3-ad1", "074-11", "medicaments", "Antidépresseurs : effets indésirables", "match", 2,
    "Associer chaque antidépresseur à un effet indésirable caractéristique",
    ["Appariement"],
    ["Antidépresseur", "Tolérance"],
    "Effets indésirables",
    "Effets fréquents des antidépresseurs : ISRS (troubles digestifs, céphalées, dysfonction sexuelle, hyponatrémie du sujet âgé, risque hémorragique avec anticoagulants, citalopram/escitalopram : allongement du QT, syndrome sérotoninergique) ; tricycliques (effets anticholinergiques, hypotension orthostatique, cardiotoxicité) ; IRSNA (HTA) ; mirtazapine (sédation, prise de poids) ; risque suicidaire majoré en début de traitement chez le jeune ; levée d’inhibition.",
    PSY, saisie=appariement(("Citalopram", "Allongement du QT"), ("Amitriptyline", "Rétention urinaire"), ("Venlafaxine à forte dose", "HTA"), ("Mirtazapine", "Prise de poids"))))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-074-01", "074-01", "medicaments", "Psychotropes", "unique", 5,
    "Aripiprazole : à quelle classe appartient-il ?",
    ["Antipsychotique"],
    ["Agoniste partiel D2", "Peu de prise de poids"],
    "Traitement",
    "L’aripiprazole est un antipsychotique de seconde génération, agoniste partiel dopaminergique.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Antipsychotique", "Antidépresseur", "Anxiolytique", "Psychostimulant")))
C(Carte("v70-074-02", "074-08", "medicaments", "Antidépresseurs", "unique", 5,
    "Antidépresseur efficace aussi sur la douleur neuropathique ?",
    ["Duloxétine"],
    ["IRSNa", "Neuropathie diabétique"],
    "Traitement",
    "La duloxétine et l’amitriptyline sont efficaces dans les douleurs neuropathiques, indépendamment de l’humeur.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Duloxétine", "Sertraline", "Mirtazapine", "Agomélatine")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-074-03", "074-03", "medicaments", "Psychotropes", "unique", 4,
    "Quel antipsychotique est réservé aux schizophrénies résistantes ?",
    ["Clozapine"],
    ["Deux échecs", "NFS hebdomadaire"],
    "Traitement",
    "Clozapine : après deux échecs, risque d’agranulocytose.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Clozapine", "Rispéridone", "Aripiprazole", "Amisulpride")))
C(Carte("v70-074-04", "074-20", "medicaments", "Psychotropes", "unique", 4,
    "Zolpidem : quel trouble du comportement nocturne impose l’arrêt ?",
    ["Somnambulisme"],
    ["Conduite ou repas sans souvenir", "Amnésie"],
    "Traitement",
    "Comportements complexes pendant le sommeil : arrêt définitif.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Somnambulisme", "Énurésie nocturne", "Bruxisme", "Cauchemars répétés")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-074-05", "074-09", "medicaments", "Antidépresseurs", "unique", 6,
    "Miansérine : quel risque sanguin impose un arrêt si fièvre ?",
    ["Agranulocytose"],
    ["Angine", "NFS en urgence"],
    "Traitement",
    "Elle est donc peu utilisée.",
    ("ANSM · État des lieux de la consommation des benzodiazépines en France ; valproate et grossesse", "https://ansm.sante.fr"), saisie=unique("+Agranulocytose", "Polyglobulie", "Thrombocytose", "Hémophilie acquise")))
C(Carte("v70-074-06", "074-13", "medicaments", "Anxiolytiques", "unique", 7,
    "Anxiolytique sans dépendance ni sédation, actif en deux semaines : lequel ?",
    ["Buspirone"],
    ["Agoniste 5-HT1A", "Anxiété généralisée"],
    "Traitement",
    "Effet retardé, à annoncer au patient.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+Buspirone", "Lorazépam", "Alprazolam", "Clorazépate")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-074-07", "074-07", "medicaments", "Psychotropes", "unique", 7,
    "Olanzapine intramusculaire : quelle association éviter ?",
    ["Benzodiazépine injectable"],
    ["Dépression respiratoire", "Hypotension"],
    "Traitement",
    "Attendre au moins une heure.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+Benzodiazépine injectable", "Paracétamol", "Vitamine B1", "Eau sucrée")))
C(Carte("v70-074-08", "074-07", "medicaments", "Psychotropes", "unique", 7,
    "Sédation d’une agitation par loxapine : quelle voie sauf refus ?",
    ["Orale"],
    ["Alliance préservée", "Injection en second"],
    "Traitement",
    "Surveiller vigilance, tension, respiration.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+Orale", "Intraveineuse", "Intrathécale", "Sous-cutanée")))
C(Carte("v70-074-09", "074-20", "medicaments", "Hypnotiques", "unique", 7,
    "Zopiclone : quel effet indésirable gustatif ?",
    ["Goût amer"],
    ["Au réveil", "Bénin"],
    "Pharmacologie",
    "Fréquent et sans gravité.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Goût amer", "Goût sucré", "Agueusie définitive", "Brûlure buccale")))
C(Carte("v70-074-10", "074-20", "sante-publique", "Hypnotiques", "unique", 7,
    "Hypnotique : quel pictogramme porte la boîte pour la conduite ?",
    ["Niveau 3"],
    ["Fond rouge", "« Ne pas conduire »"],
    "Santé publique",
    "Attendre au moins huit heures.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Niveau 3", "Niveau 0", "Niveau 1", "Niveau 2")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-074-11", "074-01", "medicaments", "Psychotropes", "unique", 7,
    "Classification de Delay et Deniker : où range-t-on les neuroleptiques ?",
    ["Psycholeptiques"],
    ["Sédatifs du psychisme", "Avec hypnotiques et anxiolytiques"],
    "Évaluation",
    "Antidépresseurs : psychoanaleptiques.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Psycholeptiques", "Hallucinogènes", "Psychodysleptiques", "Normothymiques")))
C(Carte("v70-074-12", "074-03", "complications", "Psychotropes", "unique", 7,
    "Antipsychotique et prolactine élevée : lequel en provoque le plus ?",
    ["Rispéridone"],
    ["Aménorrhée, galactorrhée", "Voie tubéro-infundibulaire"],
    "Complication",
    "Aripiprazole : baisse la prolactine.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Rispéridone", "Aripiprazole", "Clozapine", "Quétiapine")))
C(Carte("v70-074-13", "074-05", "sante-publique", "Antipsychotiques", "unique", 7,
    "Antipsychotique : à quels mois recontrôler glycémie et lipides ?",
    ["3 mois puis chaque année"],
    ["Poids mensuel au début", "Syndrome métabolique"],
    "Durée",
    "ECG aussi.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+3 mois puis chaque année", "Jamais", "Tous les 5 ans", "Chaque semaine à vie")))
C(Carte("v70-074-14", "074-08", "medicaments", "Psychotropes", "unique", 7,
    "Antidépresseur qui ouvre l’appétit et fait dormir : lequel ?",
    ["Mirtazapine"],
    ["Prise au coucher", "Utile si amaigrissement"],
    "Traitement",
    "Antagoniste alpha-2.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Mirtazapine", "Fluoxétine", "Sertraline", "Venlafaxine")))
C(Carte("v70-074-15", "074-09", "medicaments", "Psychotropes", "unique", 7,
    "Antidépresseur chez le sujet âgé : quel ion surveiller ?",
    ["Sodium"],
    ["SIADH", "Deux à quatre premières semaines"],
    "Traitement",
    "Surtout ISRS avec thiazidique.",
    ("ANSM · État des lieux de la consommation des benzodiazépines en France ; valproate et grossesse", "https://ansm.sante.fr"), saisie=unique("+Sodium", "Calcium", "Magnésium", "Phosphore")))
C(Carte("v70-074-16", "074-13", "medicaments", "Psychotropes", "unique", 7,
    "Hydroxyzine : quel risque cardiaque ?",
    ["Allongement du QT"],
    ["50 mg/j au plus chez l’âgé", "Hypokaliémie"],
    "Traitement",
    "Contre-indiquée si QT long connu.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+Allongement du QT", "Raccourcissement du PR", "Péricardite", "Valvulopathie")))
C(Carte("v70-074-17", "074-14", "medicaments", "Psychotropes", "unique", 7,
    "Benzodiazépine et cirrhose : quelle molécule préférer ?",
    ["Oxazépam"],
    ["Glucuronoconjugaison", "Pas de métabolite actif"],
    "Traitement",
    "Lorazépam également.",
    ("HAS · Quelle place pour les benzodiazépines dans l’anxiété ? (2018) ; dans l’insomnie ? (2015)", "https://www.has-sante.fr"), saisie=unique("+Oxazépam", "Diazépam", "Clobazam", "Prazépam")))
C(Carte("v70-074-18", "074-17", "mecanismes", "Psychotropes", "unique", 7,
    "Hypnotiques « Z » : sur quel récepteur agissent-ils ?",
    ["GABA-A"],
    ["Site des benzodiazépines", "Zolpidem, zopiclone"],
    "Mécanisme",
    "Flumazénil : antagoniste.",
    ("ANSM · État des lieux de la consommation des benzodiazépines en France ; valproate et grossesse", "https://ansm.sante.fr"), saisie=unique("+GABA-A", "Dopamine D2", "NMDA", "Histamine H2")))
C(Carte("v70-074-19", "074-20", "complications", "Psychotropes", "unique", 7,
    "Benzodiazépines et sujet âgé : quel risque double la nuit ?",
    ["Fracture du col fémoral"],
    ["Chute, lever nocturne", "Demi-vie longue"],
    "Complication",
    "Arrêt progressif bénéfique à tout âge.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Fracture du col fémoral", "Infarctus", "Rupture d’anévrisme", "Embolie")))
C(Carte("v70-074-20", "074-21", "medicaments", "Psychotropes", "unique", 7,
    "Lamotrigine : quel risque impose une titration lente ?",
    ["Syndrome de Lyell"],
    ["Éruption : arrêt immédiat", "Valproate double le taux"],
    "Traitement",
    "Paliers de deux semaines.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Syndrome de Lyell", "Insuffisance rénale", "Rhabdomyolyse", "Cataracte")))
C(Carte("v70-074-21", "074-24", "medicaments", "Psychotropes", "unique", 7,
    "Méthylphénidate : quelles constantes surveiller chez l’enfant ?",
    ["Pression, pouls, poids, taille"],
    ["À chaque ajustement puis semestriel", "Perte d’appétit"],
    "Traitement",
    "ECG si antécédent familial.",
    ("ANSM · État des lieux de la consommation des benzodiazépines en France ; valproate et grossesse", "https://ansm.sante.fr"), saisie=unique("+Pression, pouls, poids, taille", "Glycémie, HbA1c", "Créatinine, urée", "Audition, vision")))
C(Carte("v70-074-22", "074-26", "complications", "Psychostimulants", "unique", 7,
    "Méthylphénidate : quel antécédent cardiaque impose un avis spécialisé ?",
    ["Cardiopathie ou mort subite familiale"],
    ["ECG", "HTA"],
    "Complication",
    "Glaucome, tics sévères aussi.",
    ("ANSM · État des lieux de la consommation des benzodiazépines en France ; valproate et grossesse", "https://ansm.sante.fr"), saisie=unique("+Cardiopathie ou mort subite familiale", "Extrasystole unique", "Souffle innocent", "Hypotension vagale")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-074-23", "074-02", "sante-publique", "Psychotropes", "unique", 7,
    "France : quelle classe de psychotropes est la plus consommée ?",
    ["Anxiolytiques"],
    ["Benzodiazépines", "Femmes âgées surtout"],
    "Santé publique",
    "Prescription : 12 semaines au plus.",
    ("ANSM · État des lieux de la consommation des benzodiazépines en France ; valproate et grossesse", "https://ansm.sante.fr"), saisie=unique("+Anxiolytiques", "Antipsychotiques", "Lithium", "Psychostimulants")))
C(Carte("v71-074-01", "074-06", "complications", "Clozapine et cœur", "unique", 8,
    "Clozapine : quelle complication cardiaque inflammatoire survient surtout au premier mois ?",
    ["Myocardite"],
    ["Premières semaines de traitement", "CRP élevée"],
    "Complication",
    "Rare mais parfois mortelle, surtout dans les premières semaines : arrêt définitif de la clozapine et avis cardiologique.",
    ("ANSM · État des lieux de la consommation des benzodiazépines en France ; valproate et grossesse", "https://ansm.sante.fr"), saisie=unique("+Myocardite", "Endocardite", "Dissection aortique", "Embolie graisseuse")))
C(Carte("v71-074-02", "074-14", "medicaments", "Hydroxyzine", "unique", 7,
    "Hydroxyzine : quelle anomalie de l’ECG la contre-indique ?",
    ["QT long"],
    ["Torsades de pointes", "Anxiolytique"],
    "Anomalie",
    "Elle allonge la repolarisation. On l’évite aussi chez le sujet âgé, pour ses effets anticholinergiques.",
    ("HAS · Quelle place pour les benzodiazépines dans l’anxiété ? (2018) ; dans l’insomnie ? (2015)", "https://www.has-sante.fr"), saisie=unique("+QT long", "Bloc de branche droit", "PR court", "Onde U isolée")))
C(Carte("v71-074-03", "074-14", "medicaments", "Zolpidem", "unique", 5,
    "Zolpidem : quelle durée maximale de prescription ?",
    ["28 jours"],
    ["Ordonnance sécurisée", "Hypnotique"],
    "Durée",
    "La dose s’écrit en toutes lettres sur ordonnance sécurisée depuis 2017, à cause du mésusage.",
    ("HAS · Quelle place pour les benzodiazépines dans l’anxiété ? (2018) ; dans l’insomnie ? (2015)", "https://www.has-sante.fr"), saisie=unique("+28 jours", "7 jours", "12 semaines", "6 mois")))
C(Carte("v71-074-04", "074-14", "complications", "Benzodiazépine de l’enfant", "unique", 7,
    "Benzodiazépine chez l’enfant ou le sujet âgé : quelle réaction inattendue ?",
    ["Agitation paradoxale"],
    ["Désinhibition", "Dose et terrain"],
    "Réaction",
    "Irritabilité, agressivité et désinhibition imposent l’arrêt. Augmenter la dose aggraverait le tableau.",
    ("HAS · Quelle place pour les benzodiazépines dans l’anxiété ? (2018) ; dans l’insomnie ? (2015)", "https://www.has-sante.fr"), saisie=unique("+Agitation paradoxale", "Hypertension maligne", "Mutisme définitif", "Hyperthermie")))
C(Carte("v71-074-05", "074-10", "medicaments", "ISRS et grossesse", "unique", 7,
    "Début de grossesse : quel ISRS éviter à cause d’un risque de malformation cardiaque ?",
    ["Paroxétine"],
    ["Premier trimestre", "Projet de grossesse"],
    "Molécule",
    "La sertraline est souvent préférée. On ne stoppe pas brutalement un traitement efficace.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+Paroxétine", "Sertraline", "Escitalopram", "Citalopram")))
C(Carte("v71-074-06", "074-10", "complications", "Arrêt d’un antidépresseur", "unique", 5,
    "Antidépresseur arrêté brutalement, vertiges et décharges électriques : que se passe-t-il ?",
    ["Syndrome d’arrêt"],
    ["Deux à quatre jours", "Demi-vie courte"],
    "Diagnostic",
    "On reprend la dose puis on baisse par paliers. Paroxétine et venlafaxine sont les plus concernées.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+Syndrome d’arrêt", "Syndrome sérotoninergique", "Rechute dépressive", "Virage maniaque")))
C(Carte("v71-074-07", "074-17", "medicaments", "Prescrire un hypnotique", "unique", 5,
    "Somnifères apparentés aux benzodiazépines : lequel exige une ordonnance sécurisée ?",
    ["Zolpidem"],
    ["Depuis 2017", "28 jours au plus"],
    "Réponse",
    "L’arrêté de 2017 vise le mésusage et l’usage détourné. La dose s’écrit en toutes lettres.",
    ("ANSM · État des lieux de la consommation des benzodiazépines en France ; valproate et grossesse", "https://ansm.sante.fr"), saisie=unique("+Zolpidem", "Zopiclone", "Lormétazépam", "Loprazolam")))
C(Carte("v71-074-08", "074-17", "mecanismes", "Cible des hypnotiques", "unique", 6,
    "Zolpidem et diazépam partagent un même récepteur : lequel ?",
    ["GABA-A"],
    ["Canal chlore", "Flumazénil"],
    "Récepteur",
    "Ce sont des modulateurs allostériques : ils renforcent l’effet du GABA. Le flumazénil les antagonise.",
    ("ANSM · État des lieux de la consommation des benzodiazépines en France ; valproate et grossesse", "https://ansm.sante.fr"), saisie=unique("+GABA-A", "NMDA", "Histamine H1", "Mélatonine MT1")))
C(Carte("v71-074-09", "074-14", "medicaments", "Vieux et anxieux", "unique", 4,
    "Quel critère de durée d’action choisir pour une benzodiazépine après 75 ans ?",
    ["Demi-vie courte"],
    ["Chutes, accumulation", "Demi-dose"],
    "Critère",
    "Oxazépam ou alprazolam plutôt que diazépam, pour douze semaines au plus.",
    ("HAS · Quelle place pour les benzodiazépines dans l’anxiété ? (2018) ; dans l’insomnie ? (2015)", "https://www.has-sante.fr"), saisie=unique("+Demi-vie courte", "Demi-vie longue", "Effet retard", "Forme injectable")))
C(Carte("v71-074-10", "074-14", "medicaments", "Fin de traitement", "unique", 4,
    "Comment se séparer d’un tranquillisant pris depuis trois mois ?",
    ["Arrêt progressif sur plusieurs semaines"],
    ["Rebond, convulsions", "Paliers de 25 %"],
    "Méthode",
    "Un arrêt brutal expose à l’insomnie de rebond et aux crises convulsives.",
    ("HAS · Quelle place pour les benzodiazépines dans l’anxiété ? (2018) ; dans l’insomnie ? (2015)", "https://www.has-sante.fr"), saisie=unique("+Arrêt progressif sur plusieurs semaines", "Arrêt du jour au lendemain", "Arrêt après doublement de dose", "Arrêt en trois jours")))
C(Carte("v71-074-11", "074-14", "medicaments", "Foie malade", "unique", 7,
    "Quelle benzodiazépine se passe du CYP450 et convient à un foie cirrhotique ?",
    ["Oxazépam"],
    ["Glucuronidation seule", "Encéphalopathie"],
    "Molécule",
    "Lorazépam a le même profil. On réduit quand même la dose.",
    ("HAS · Quelle place pour les benzodiazépines dans l’anxiété ? (2018) ; dans l’insomnie ? (2015)", "https://www.has-sante.fr"), saisie=unique("+Oxazépam", "Diazépam", "Clorazépate", "Prazépam")))
C(Carte("v71-074-12", "074-14", "medicaments", "Anxiolytique et ECG", "unique", 6,
    "Quel anxiolytique antihistaminique allonge le QT ?",
    ["Hydroxyzine"],
    ["Torsade de pointes", "100 mg par jour au plus"],
    "Anxiolytique",
    "On évite aussi de l’associer au citalopram, et chez le sujet âgé.",
    ("HAS · Quelle place pour les benzodiazépines dans l’anxiété ? (2018) ; dans l’insomnie ? (2015)", "https://www.has-sante.fr"), saisie=unique("+Hydroxyzine", "Buspirone", "Oxazépam", "Étifoxine")))
C(Carte("v71-074-13", "074-14", "medicaments", "Somnifère limité", "unique", 4,
    "Combien de jours au maximum prescrit-on le zolpidem ?",
    ["28 jours"],
    ["Ordonnance sécurisée", "En toutes lettres"],
    "Durée",
    "Il suit une partie des règles des stupéfiants depuis 2017.",
    ("HAS · Quelle place pour les benzodiazépines dans l’anxiété ? (2018) ; dans l’insomnie ? (2015)", "https://www.has-sante.fr"), saisie=unique("+28 jours", "7 jours", "90 jours", "180 jours")))
C(Carte("v71-074-14", "074-14", "complications", "Calmant qui excite", "unique", 5,
    "Quel effet inverse un tranquillisant provoque-t-il parfois chez l’enfant ?",
    ["Agitation paradoxale"],
    ["Âges extrêmes", "Arrêt du produit"],
    "Effet",
    "On ne renforce surtout pas la dose. L’alcool favorise cette réaction.",
    ("HAS · Quelle place pour les benzodiazépines dans l’anxiété ? (2018) ; dans l’insomnie ? (2015)", "https://www.has-sante.fr"), saisie=unique("+Agitation paradoxale", "Somnolence", "Hypotonie", "Bradypnée")))
C(Carte("v71-074-15", "074-17", "sante-publique", "Ordonnance spéciale", "unique", 3,
    "Quel papier faut-il pour prescrire du zolpidem ?",
    ["Ordonnance sécurisée"],
    ["Dose en toutes lettres", "28 jours"],
    "Papier",
    "Le mésusage et le trafic ont motivé cette règle.",
    ("ANSM · État des lieux de la consommation des benzodiazépines en France ; valproate et grossesse", "https://ansm.sante.fr"), saisie=unique("+Ordonnance sécurisée", "Ordonnance simple", "Ordonnance bizone", "Ordonnance d’exception")))
C(Carte("v71-074-16", "074-17", "medicaments", "Hypnotique réglementé", "unique", 4,
    "Quel hypnotique suit une partie des règles des stupéfiants ?",
    ["Zolpidem"],
    ["Depuis 2017", "Effet en trente minutes"],
    "Hypnotique",
    "La zopiclone reste sur ordonnance ordinaire, pour 28 jours aussi.",
    ("ANSM · État des lieux de la consommation des benzodiazépines en France ; valproate et grossesse", "https://ansm.sante.fr"), saisie=unique("+Zolpidem", "Zopiclone", "Doxylamine", "Mélatonine")))
C(Carte("v71-074-17", "074-10", "medicaments", "Arrêt brutal", "unique", 4,
    "Quels symptômes suivent l’arrêt sec d’un antidépresseur ?",
    ["Vertiges et décharges électriques"],
    ["Syndrome d’arrêt", "Paroxétine, venlafaxine"],
    "Symptômes",
    "On réduit par paliers pendant plusieurs semaines.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+Vertiges et décharges électriques", "Fièvre et raideur", "Surdité et fièvre", "Ictère et prurit")))
C(Carte("v71-074-18", "074-10", "medicaments", "Cœur du fœtus", "unique", 6,
    "Quel antidépresseur est lié à des cardiopathies fœtales au premier trimestre ?",
    ["Paroxétine"],
    ["Préférer la sertraline", "Risque faible"],
    "Antidépresseur",
    "Ne pas l’arrêter brutalement : relais avec le psychiatre.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+Paroxétine", "Sertraline", "Citalopram", "Fluvoxamine")))
C(Carte("v71-074-19", "074-05", "seuils", "Un rythme pour le sang", "unique", 4,
    "Olanzapine débutée en janvier : à quel rythme refaire glycémie et lipides ?",
    ["3 mois puis chaque année"],
    ["Poids chaque mois", "Syndrome métabolique"],
    "Rythme",
    "Le poids, lui, est suivi chaque mois au début.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+3 mois puis chaque année", "Chaque semaine pendant six mois", "Tous les cinq ans", "Seulement en cas de prise de poids")))
C(Carte("v71-074-20", "074-26", "medicaments", "Écouter le cœur d’abord", "unique", 4,
    "TDAH, psychostimulant envisagé : quel élément d’interrogatoire impose un avis spécialisé ?",
    ["Cardiopathie ou mort subite familiale"],
    ["Tension et pouls", "ECG"],
    "Élément",
    "Le pouls et la tension sont suivis ensuite.",
    ("ANSM · État des lieux de la consommation des benzodiazépines en France ; valproate et grossesse", "https://ansm.sante.fr"), saisie=unique("+Cardiopathie ou mort subite familiale", "Souffle innocent connu de la mère", "Asthme dans la fratrie", "Hypertension du grand-père")))
C(Carte("v71-074-21", "074-09", "complications", "Angine sous antidépresseur", "unique", 3,
    "Mirtazapine et angine fébrile : quelle complication sanguine rare ?",
    ["Agranulocytose"],
    ["Hémogramme en urgence", "Arrêt immédiat"],
    "Complication",
    "L’hémogramme en urgence tranche.",
    ("ANSM · État des lieux de la consommation des benzodiazépines en France ; valproate et grossesse", "https://ansm.sante.fr"), saisie=unique("+Agranulocytose", "Polyglobulie", "Thrombocytose", "Éosinophilie isolée")))
C(Carte("v71-074-22", "074-09", "biologie", "Confuse depuis l’IRS", "unique", 1,
    "Confusion à 80 ans après deux semaines d’IRS : que doser ?",
    ["Sodium"],
    ["SIADH", "Diurétique associé aggravant"],
    "Dosage",
    "Le SIADH apparaît dans les premières semaines.",
    ("ANSM · État des lieux de la consommation des benzodiazépines en France ; valproate et grossesse", "https://ansm.sante.fr"), saisie=unique("+Sodium", "Magnésium", "Phosphore", "Zinc sérique")))
C(Carte("v71-074-23", "074-16", "medicaments", "Un réveil sous surveillance", "unique", 1,
    "Quel antagoniste réveille d’une sédation au midazolam ?",
    ["Flumazénil"],
    ["Convulsions possibles", "Demi-vie courte"],
    "Antidote",
    "Son effet passe plus vite que celui du sédatif.",
    ("HAS · Quelle place pour les benzodiazépines dans l’anxiété ? (2018) ; dans l’insomnie ? (2015)", "https://www.has-sante.fr"), saisie=unique("+Flumazénil", "Naloxone", "Sugammadex", "Atropine")))
C(Carte("v71-074-24", "074-14", "medicaments", "Un tracé avant l’ordonnance", "unique", 2,
    "Hydroxyzine : quel ECG interdit de la prescrire ?",
    ["QT long"],
    ["Torsades de pointes", "Dose maximale de 100 mg"],
    "Anomalie",
    "Des torsades de pointes peuvent survenir.",
    ("HAS · Quelle place pour les benzodiazépines dans l’anxiété ? (2018) ; dans l’insomnie ? (2015)", "https://www.has-sante.fr"), saisie=unique("+QT long", "Bloc de branche droit", "Onde Q ancienne et isolée", "PR court")))
C(Carte("v71-074-25", "074-14", "medicaments", "Un anti-H1 contre l’angoisse", "unique", 1,
    "Quel anxiolytique non benzodiazépinique est aussi un anti-H1 ?",
    ["Hydroxyzine"],
    ["Sans dépendance", "Effets atropiniques"],
    "Médicament",
    "Il n’entraîne pas de dépendance mais allonge le QT.",
    ("HAS · Quelle place pour les benzodiazépines dans l’anxiété ? (2018) ; dans l’insomnie ? (2015)", "https://www.has-sante.fr"), saisie=unique("+Hydroxyzine", "Buspirone", "Étifoxine", "Propranolol, bêtabloquant non sélectif")))
C(Carte("v71-074-26", "074-10", "complications", "Par paliers", "unique", 2,
    "Quel syndrome prévient-on en diminuant la paroxétine par paliers ?",
    ["Syndrome d’arrêt"],
    ["Demi-vie courte", "Quelques jours"],
    "Syndrome",
    "Les antidépresseurs à demi-vie courte y exposent le plus.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+Syndrome d’arrêt", "Syndrome malin", "Syndrome sérotoninergique", "Syndrome anticholinergique")))
C(Carte("v71-074-27", "074-10", "signes", "Deux sensations bien connues", "unique", 2,
    "Syndrome de discontinuation des ISRS : quels deux symptômes sont typiques ?",
    ["Vertiges et décharges électriques"],
    ["Deux à quatre jours", "Pas de dépendance"],
    "Symptômes",
    "Ils régressent en une à deux semaines ou à la reprise du traitement.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+Vertiges et décharges électriques", "Hyperthermie et rigidité", "Myosis et bradypnée", "Soif et polyurie")))
C(Carte("v71-074-28", "074-11", "complications", "Trop vite trop gai", "unique", 1,
    "Antidépresseur chez un bipolaire méconnu : quelle complication thymique ?",
    ["Virage maniaque"],
    ["Sommeil réduit sans fatigue", "Arrêt de l’antidépresseur"],
    "Complication",
    "Il impose l’arrêt de l’antidépresseur.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Virage maniaque", "Syndrome malin", "Rechute dépressive", "Syndrome de sevrage")))
C(Carte("v71-074-29", "074-11", "maladies", "L’antidépresseur qui dévoile", "unique", 2,
    "Accès maniaque sous sertraline : quel diagnostic de fond retenir ?",
    ["Trouble bipolaire révélé"],
    ["Antécédents familiaux", "Thymorégulateur à discuter"],
    "Diagnostic",
    "Le DSM-5 l’admet si les symptômes persistent après l’arrêt.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Trouble bipolaire révélé", "Trouble borderline certain", "Schizophrénie débutante", "Trouble panique")))
C(Carte("v71-074-30", "074-11", "complications", "L’élan avant l’humeur", "unique", 1,
    "Énergie revenue avant le moral, première quinzaine d’antidépresseur : quel danger ?",
    ["Passage à l’acte suicidaire"],
    ["Réévaluation précoce", "Moins de 25 ans surtout"],
    "Danger",
    "On revoit le patient dans la première semaine.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Passage à l’acte suicidaire", "Catatonie", "Dépendance physique", "Anorexie mentale")))
C(Carte("v71-074-31", "074-20", "complications", "Le tapis de la chambre", "unique", 1,
    "Zolpidem à 84 ans, lever nocturne pour uriner : quel accident prévenir ?",
    ["Chutes"],
    ["Hypotonie et confusion", "Fracture du poignet ou de la hanche"],
    "Accident",
    "Le risque est maximal la nuit et au début du traitement.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Chutes", "Convulsions", "Hémorragies", "Brûlures")))
C(Carte("v71-074-32", "074-20", "complications", "Le frigo vidé en dormant", "unique", 2,
    "Repas ou promenade nocturnes sans souvenir sous hypnotique : quel trouble ?",
    ["Somnambulisme"],
    ["Amnésie au réveil", "Alcool aggravant"],
    "Trouble",
    "Il impose l’arrêt définitif de l’hypnotique.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Somnambulisme", "Narcolepsie", "Insomnie de rebond", "Terreur nocturne")))
C(Carte("v71-074-33", "074-20", "medicaments", "Un café qui a mauvais goût", "unique", 2,
    "Bouche métallique le matin sous Imovane : quel effet indésirable ?",
    ["Goût amer"],
    ["Dysgueusie bénigne", "Plainte fréquente"],
    "Effet",
    "Il disparaît à l’arrêt du traitement.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Goût amer", "Bouche sèche", "Langue noire", "Perte de l’odorat")))
C(Carte("v71-074-34", "074-20", "sante-publique", "Un triangle rouge", "unique", 2,
    "Conduite et somnifère : quel degré affiche le pictogramme rouge de la boîte ?",
    ["Niveau 3"],
    ["Ne pas conduire", "Avis médical avant de reprendre"],
    "Degré",
    "Il signifie : « attention, danger, ne pas conduire ».",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Niveau 3", "Niveau 1", "Niveau 2", "Niveau 5")))
C(Carte("v71-074-35", "074-20", "complications", "Une chute qui coûte cher", "unique", 2,
    "Lorazépam au coucher à 86 ans : quel accident osseux grave peut suivre un lever nocturne ?",
    ["Fracture du col fémoral"],
    ["Mortalité élevée à un an", "Demi-vie allongée"],
    "Accident",
    "La déprescription progressive réduit ce risque.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Fracture du col fémoral", "Entorse de la cheville", "Fracture de fatigue", "Rupture du tendon d’Achille")))
C(Carte("v71-074-36", "074-13", "medicaments", "Lent mais propre", "unique", 3,
    "Agoniste partiel 5-HT1A contre l’anxiété généralisée : quelle molécule ?",
    ["Buspirone"],
    ["Pas de sevrage", "Effet retardé"],
    "Molécule",
    "Elle n’entraîne pas de sevrage.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+Buspirone", "Alprazolam", "Méprobamate", "Clonazépam")))
C(Carte("v71-074-37", "074-13", "complications", "Un ECG avant l’Atarax", "unique", 2,
    "Antihistaminique anxiolytique chez une femme de 80 ans sous amiodarone : quel danger ?",
    ["Allongement du QT"],
    ["Torsades de pointes", "Dose maximale réduite"],
    "Risque",
    "Il expose aux torsades de pointes.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+Allongement du QT", "Bloc de branche isolé", "HTA maligne", "Péricardite")))
C(Carte("v71-074-38", "074-01", "medicaments", "Un nom en -piprazole", "unique", 2,
    "Agoniste partiel de la dopamine, peu de prise de poids : quelle classe ?",
    ["Antipsychotique"],
    ["Agoniste partiel dopaminergique", "Peu de prise de poids"],
    "Classe",
    "Il est agoniste partiel de la dopamine.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Antipsychotique", "Antidépresseur", "Anxiolytique", "Hypnotique")))
C(Carte("v71-074-39", "074-01", "methodologie", "Ralentir, stimuler, dévier", "unique", 3,
    "Classification de Delay et Deniker : quel groupe réunit hypnotiques, tranquillisants et neuroleptiques ?",
    ["Psycholeptiques"],
    ["Activité mentale ralentie", "Classification de 1957"],
    "Groupe",
    "Ils ralentissent l’activité mentale.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+Psycholeptiques", "Psychoanaleptiques", "Psychodysleptiques", "Normothymiques")))
C(Carte("v71-074-40", "074-12", "medicaments", "Inquiet de tout, traité au long cours", "unique", 1,
    "Inquiétudes permanentes depuis des mois : quelle classe en traitement de fond ?",
    ["ISRS"],
    ["Effet en 2 à 4 semaines", "Six à douze mois"],
    "Classe",
    "L’effet demande deux à quatre semaines.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, psychotropes", "https://pharmacomedicale.org"), saisie=unique("+ISRS", "Benzodiazépine au long cours", "Lithium", "Neuroleptique sédatif")))
C(Carte("v71-074-41", "074-06", "seuils", "Une prise de sang par semaine", "unique", 2,
    "Clozapine et risque d’agranulocytose : quelle durée de surveillance rapprochée au début ?",
    ["18 semaines"],
    ["Puis tous les mois", "Carnet de suivi"],
    "Durée",
    "Le rythme devient ensuite mensuel.",
    ("ANSM · État des lieux de la consommation des benzodiazépines en France ; valproate et grossesse", "https://ansm.sante.fr"), saisie=unique("+18 semaines", "4 semaines", "6 mois", "2 ans")))
C(Carte("v71-074-42", "074-06", "complications", "Le cœur s’enflamme en trois semaines", "unique", 3,
    "Fièvre, douleur thoracique et troponine élevée au 15e jour de clozapine : quelle complication ?",
    ["Myocardite"],
    ["CRP et troponine hebdomadaires", "Arrêt définitif"],
    "Complication",
    "Elle impose l’arrêt définitif.",
    ("ANSM · État des lieux de la consommation des benzodiazépines en France ; valproate et grossesse", "https://ansm.sante.fr"), saisie=unique("+Myocardite", "Embolie graisseuse", "Dissection aortique", "Endocardite infectieuse")))
C(Carte("v71-074-43", "074-18", "prises-en-charge", "Mieux dormir sans comprimé", "unique", 1,
    "Mauvais sommeil depuis des mois : quelle prise en charge avant tout médicament ?",
    ["TCC de l’insomnie"],
    ["Six à huit séances", "Effet durable"],
    "Prise en charge",
    "Son effet dure plus longtemps que celui des hypnotiques.",
    ("HAS · Quelle place pour les benzodiazépines dans l’anxiété ? (2018) ; dans l’insomnie ? (2015)", "https://www.has-sante.fr"), saisie=unique("+TCC de l’insomnie", "Benzodiazépine au long cours", "Mélatonine à vie", "Sieste prolongée")))
C(Carte("v71-074-44", "074-18", "medicaments", "Quelques nuits seulement", "unique", 2,
    "Zolpidem : dans quelle situation sa prescription se justifie-t-elle ?",
    ["Insomnie occasionnelle sévère"],
    ["Durée la plus courte", "Moins de quatre semaines"],
    "Situation",
    "La durée ne dépasse jamais quatre semaines.",
    ("HAS · Quelle place pour les benzodiazépines dans l’anxiété ? (2018) ; dans l’insomnie ? (2015)", "https://www.has-sante.fr"), saisie=unique("+Insomnie occasionnelle sévère", "Insomnie chronique légère", "Apnées du sommeil", "Jambes sans repos")))
C(Carte("v71-074-45", "074-18", "prises-en-charge", "Moins au lit pour mieux y dormir", "unique", 3,
    "Insomniaque neuf heures au lit, cinq de sommeil : quelle consigne en thérapie ?",
    ["Restriction du temps au lit"],
    ["Agenda du sommeil", "Efficience à remonter"],
    "Consigne",
    "On élargit la fenêtre quand l’efficience dépasse 85 %.",
    ("HAS · Quelle place pour les benzodiazépines dans l’anxiété ? (2018) ; dans l’insomnie ? (2015)", "https://www.has-sante.fr"), saisie=unique("+Restriction du temps au lit", "Sieste de compensation", "Grasse matinée", "Coucher plus tôt")))
C(Carte("v71-074-46", "074-07", "prises-en-charge", "Quand la bouche se ferme", "unique", 1,
    "Patient violent qui recrache les comprimés : par quelle voie le sédater ?",
    ["Intramusculaire"],
    ["Loxapine ou olanzapine", "Surveillance de la conscience"],
    "Voie",
    "L’entretien et le cadre passent avant toute injection.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+Intramusculaire", "Sous-cutanée", "Rectale", "Transdermique")))
C(Carte("v71-074-47", "074-07", "prises-en-charge", "Avant la seringue", "unique", 1,
    "Agité amené par la police : que faire avant de prescrire un sédatif ?",
    ["Rechercher une cause organique"],
    ["Glycémie, saturation, température", "Alcool et toxiques"],
    "Démarche",
    "Une hypoglycémie peut mimer un accès psychotique.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+Rechercher une cause organique", "Appeler le juge", "Attendre l’épuisement", "Isoler sans examen")))
C(Carte("v71-074-48", "074-07", "medicaments", "Le cocktail interdit", "unique", 3,
    "Quel produit parentéral ne pas ajouter à l’olanzapine intramusculaire ?",
    ["Benzodiazépine injectable"],
    ["Dépression respiratoire", "Hypotension sévère"],
    "Association",
    "Un délai d’au moins une heure est demandé entre les deux.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+Benzodiazépine injectable", "Paracétamol injectable", "Sérum glucosé", "Vitamine B1 injectable")))
C(Carte("v71-074-49", "074-07", "prises-en-charge", "Négocier d’abord", "unique", 1,
    "Agité qui accepte de coopérer : quelle voie proposer pour la loxapine ?",
    ["Orale"],
    ["Solution buvable", "Alliance préservée"],
    "Voie",
    "L’effet apparaît en une à deux heures.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+Orale", "Intraveineuse", "Intramusculaire", "Sous-cutanée")))
C(Carte("v71-074-50", "074-22", "medicaments", "Ajouter pour renforcer", "unique", 3,
    "Dépression résistante : quel rôle peut jouer le lithium ?",
    ["La potentialisation d’un antidépresseur"],
    ["Deux échecs", "Lithiémie"],
    "Rôle",
    "Ses autres indications sont l’accès maniaque et la prévention des rechutes.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+La potentialisation d’un antidépresseur", "Le sevrage d’une benzodiazépine", "Le traitement d’une phobie", "L’induction du sommeil")))
C(Carte("v71-074-51", "074-22", "prises-en-charge", "Avant la première gélule", "unique", 2,
    "Femme de 30 ans, lithium envisagé : quel examen lié à la tératogénicité ?",
    ["Un test de grossesse"],
    ["Cardiopathie d’Ebstein", "Contraception"],
    "Examen",
    "Créatininémie, TSH, calcémie et ECG complètent le bilan.",
    ("Collège national des universitaires en psychiatrie (CNUP) · Référentiel de psychiatrie, item 74", "https://www.asso-aesp.fr"), saisie=unique("+Un test de grossesse", "Une mammographie", "Un frottis cervical", "Un dosage de FSH")))
