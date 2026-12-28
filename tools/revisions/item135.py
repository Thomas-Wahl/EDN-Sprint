"""Item 135 · Thérapeutiques antalgiques, médicamenteuses et non médicamenteuses."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

CSP = ("Code de la santé publique, art. L1110-5 · Légifrance", "https://www.legifrance.gouv.fr")
DOUL = ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org")
SFETD = ("SFETD 2020 · Recommandations douleur neuropathique", "https://doi.org/10.1016/j.douler.2020.04.003")
NEUPSIG = ("NeuPSIG 2015 · Pharmacotherapy for neuropathic pain", "https://doi.org/10.1016/S1474-4422(14)70251-0")
ANSM = ("ANSM · Médicaments antalgiques et sécurité", "https://ansm.sante.fr")
HAS_MEOPA = ("HAS · Mélange équimolaire oxygène-protoxyde d’azote", "https://www.has-sante.fr")
SFAR = ("SFAR · Anesthésiques locaux et toxicité systémique", "https://sfar.org")

LOT = Lot(items=[135], theme={135: "neuro"}, icone={135: "drug"}, etiquette={135: "Antalgiques"})
C = LOT.cartes.append

C(Carte("alg-droit", "135-01", "sante-publique", "Droit au soulagement", "truefalse", 1,
    "Droit du patient à être soulagé : vrai ou faux ?",
    ["Loi du 4 mars 2002, douleur prévenue, évaluée, traitée"],
    ["Code de la santé publique", "CLUD"],
    "Loi de 2002",
    "Loi du 4 mars 2002 (article L1110-5 du Code de la santé publique) : toute personne a le droit de recevoir des soins visant à soulager sa douleur, qui doit être en toute circonstance prévenue, évaluée, prise en compte et traitée. Les établissements ont un comité de lutte contre la douleur (CLUD) ; la traçabilité de l’évaluation est un indicateur de qualité. La loi Claeys-Leonetti (2016) encadre la sédation en fin de vie.",
    CSP, saisie=vrai_faux("V La douleur doit être prévenue et évaluée | La douleur n’a pas à être évaluée", "V C’est un droit inscrit dans la loi | Ce n’est qu’une recommandation sans valeur légale", "F Le soulagement dépend de l’accord de la famille | Le soulagement ne dépend pas de l’accord de la famille",
                          "V L’évaluation de la douleur doit être tracée | L’évaluation de la douleur n’a pas à être tracée")))
C(Carte("alg-eval", "135-02", "prises-en-charge", "Échelles d’évaluation", "match", 1,
    "Associe chaque échelle de douleur à sa population.",
    ["EN, Algoplus, EVENDOL, EDIN"],
    ["Auto-évaluation en priorité", "Hétéro-évaluation si non communicant"],
    "Population",
    "Auto-évaluation dès que possible : EVA (0 à 100 mm), échelle numérique (0 à 10), échelle verbale simple. Hétéro-évaluation si communication impossible : Algoplus (sujet âgé, douleur aiguë), Doloplus et ECPA (sujet âgé, douleur chronique), EVENDOL (enfant de moins de 7 ans), FLACC, EDIN (nouveau-né). Réévaluer après chaque intervention.",
    DOUL, saisie=appariement(("Adulte communicant", "Échelle numérique"), ("Sujet âgé non communicant, douleur aiguë", "Algoplus"),
                             ("Enfant de 4 ans aux urgences", "EVENDOL"), ("Nouveau-né", "EDIN"))))
C(Carte("alg-reeval", "135-02", "prises-en-charge", "Évaluer un traitement antalgique", "multi", 2,
    "Éléments d’évaluation d’un traitement antalgique ?",
    ["Intensité, soulagement, effets indésirables, fonction"],
    ["Comparabilité", "Retentissement"],
    "Réévaluation",
    "Évaluer un traitement antalgique : intensité avec la même échelle avant et après (délai adapté au pic d’action), soulagement perçu, effets indésirables (sédation, constipation, nausées), consommation d’interdoses, retentissement fonctionnel (sommeil, activité). Objectif usuel : EN ≤ 3 ou douleur jugée acceptable par le patient.",
    DOUL, saisie=multiple("+Intensité avec la même échelle", "+Effets indésirables", "Groupe sanguin", "+Sommeil et activité", "Dosage plasmatique",
                          "Avis de la famille")))
C(Carte("alg-paliers", "135-03", "medicaments", "Paliers OMS", "match", 1,
    "Associe chaque antalgique à son palier OMS.",
    ["Palier 1 : paracétamol ; 2 : tramadol ; 3 : morphine"],
    ["Choix selon l’intensité", "Pas d’obligation de passer par chaque palier"],
    "Palier",
    "Paliers OMS des douleurs par excès de nociception : palier 1 non opioïdes (paracétamol, AINS, aspirine) ; palier 2 opioïdes faibles (codéine, tramadol, opium) ; palier 3 opioïdes forts (morphine, oxycodone, fentanyl, hydromorphone). Le palier se choisit selon l’intensité : une douleur intense justifie d’emblée un palier 3.",
    DOUL, saisie=appariement(("Paracétamol", "Palier 1"), ("Tramadol", "Palier 2"), ("Oxycodone", "Palier 3"))))
C(Carte("alg-nocic", "135-03", "prises-en-charge", "Stratégie nociceptive", "truefalse", 1,
    "Traitement d’une douleur nociceptive : vrai ou faux ?",
    ["Selon l’intensité, horaires fixes, voie orale, interdoses"],
    ["Prévenir les effets indésirables", "Réévaluer"],
    "Selon l’intensité",
    "Principes : traiter la cause, choisir l’antalgique selon l’intensité (palier 3 d’emblée si douleur intense), préférer la voie orale, prises à horaires fixes pour une douleur continue avec interdoses pour les pics, prévenir les effets indésirables (laxatif avec opioïde), associer les traitements non médicamenteux, réévaluer.",
    DOUL, saisie=vrai_faux("V Une douleur intense peut recevoir un palier 3 d’emblée | Une douleur intense impose de passer par les paliers 1 puis 2", "V Les prises sont à horaires fixes | Les prises se font seulement à la demande", "F On attend que la douleur réapparaisse pour la prise suivante | Les prises sont faites avant la réapparition de la douleur",
                           "V Un laxatif accompagne un opioïde | Un laxatif est inutile avec un opioïde")))
C(Carte("alg-neuro", "135-04", "medicaments", "Douleur neuropathique", "multi", 1,
    "Traitements de première intention de la douleur neuropathique ?",
    ["Duloxétine, gabapentine, amitriptyline"],
    ["DN4 ≥ 4", "Paliers 1 inefficaces"],
    "Antidépresseurs et antiépileptiques",
    "Douleur neuropathique (DN4 ≥ 4/10) : première intention par IRSNa (duloxétine, venlafaxine), gabapentine ou antidépresseurs tricycliques (amitriptyline), emplâtre de lidocaïne ou TENS si douleur localisée. Le paracétamol et les AINS sont inefficaces. Opioïdes forts en 3e ligne. Divergence : la prégabaline est de première ligne pour NeuPSIG (2015) mais de deuxième ligne pour la SFETD (2020).",
    SFETD, saisie=multiple("+Duloxétine", "+Gabapentine", "+Amitriptyline", "Paracétamol", "Morphine en première intention", "Ibuprofène")))
C(Carte("alg-dn4", "135-04", "seuils", "Questionnaire DN4", "range", 1,
    "Score DN4 évocateur d’une douleur neuropathique ?",
    ["4 sur 10"],
    ["Brûlure, décharges, allodynie", "Interrogatoire et examen"],
    "Seuil validé",
    "Le DN4 comprend 10 items (7 à l’interrogatoire : brûlure, froid douloureux, décharges électriques, fourmillements, picotements, engourdissement, démangeaisons ; 3 à l’examen : hypoesthésie au tact, à la piqûre, allodynie au frottement). Un score ≥ 4/10 évoque une douleur neuropathique.",
    DOUL, saisie=curseur("Score", 4, 0, 10, 1, "points")))
C(Carte("alg-neuro-ligne", "135-04", "medicaments", "Lignes thérapeutiques", "sort", 3,
    "Range chaque traitement de la douleur neuropathique selon la SFETD 2020.",
    ["Première : duloxétine, gabapentine ; ultérieure : opioïdes forts"],
    ["Divergence sur la prégabaline", "Opioïdes relégués"],
    "SFETD 2020",
    "SFETD 2020 : première ligne : IRSNa (duloxétine, venlafaxine), gabapentine, antidépresseurs tricycliques, emplâtre de lidocaïne et TENS pour les douleurs focales. Lignes suivantes : prégabaline, tramadol, capsaïcine 8 %, associations, puis opioïdes forts et toxine botulique. NeuPSIG 2015 place la prégabaline en première ligne.",
    SFETD, saisie=tri("Première ligne", "Ligne ultérieure", a=["Duloxétine", "Gabapentine", "Amitriptyline"], b=["Tramadol", "Morphine", "Capsaïcine 8 %"])))

C(Carte("alg-paracetamol", "135-05", "medicaments", "Prescription du paracétamol", "single", 1,
    "Dose maximale de paracétamol chez un adulte de 70 kg sans facteur de risque ?",
    ["4 g par jour"],
    ["Moins si facteur de risque", "Intervalle de 4 à 6 heures"],
    "Dose usuelle maximale",
    "Paracétamol : 1 g toutes les 6 heures (intervalle minimal 4 heures), maximum 4 g par jour chez l’adulte. Réduire à 3 g (60 mg/kg/j) si poids < 50 kg ou dénutrition, à 2 g si insuffisance hépatocellulaire légère à modérée ou alcoolisme chronique (RCP 2024). Risque principal du surdosage : hépatite cytolytique (antidote : N-acétylcystéine). Attention aux associations contenant du paracétamol.",
    ANSM, saisie=unique("+4 g par jour", "2 g par jour", "6 g par jour", "8 g par jour"),
    precisions=[P("Antidote du surdosage en paracétamol ?", ["N-acétylcystéine", "acétylcystéine", "NAC"])]))
C(Carte("alg-ains", "135-05", "medicaments", "Contre-indications des AINS", "multi", 1,
    "Contre-indications des AINS ?",
    ["Ulcère évolutif, insuffisance rénale, insuffisance cardiaque sévère, grossesse ≥ 24 SA"],
    ["Durée la plus courte", "Dose minimale efficace"],
    "Terrain à risque",
    "Contre-indications des AINS : ulcère gastroduodénal évolutif ou antécédent d’hémorragie digestive, insuffisance rénale sévère, insuffisance hépatique ou cardiaque sévère, grossesse à partir de 24 SA (toxicité rénale et cardiaque fœtale), allergie. Précautions : sujet âgé, anticoagulants, IEC et diurétiques (insuffisance rénale), durée la plus courte à la dose minimale efficace.",
    ANSM, saisie=multiple("+Ulcère gastroduodénal évolutif", "Grossesse de 12 SA", "+Insuffisance rénale sévère", "+Insuffisance cardiaque sévère", "Arthrose", "Hypothyroïdie")))
C(Carte("alg-nefopam", "135-05", "medicaments", "Néfopam", "multi", 3,
    "Contre-indications du néfopam ?",
    ["Glaucome à angle fermé, adénome prostatique, épilepsie"],
    ["Propriétés anticholinergiques", "Antalgique non opioïde"],
    "Effets atropiniques",
    "Le néfopam est un antalgique central non opioïde, utilisé surtout en postopératoire. Il a des effets atropiniques (tachycardie, rétention urinaire, sécheresse buccale, sueurs) : contre-indiqué en cas de glaucome à angle fermé, d’adénome prostatique avec rétention, de convulsions ou d’épilepsie. Il ne déprime pas la respiration.",
    ANSM, saisie=multiple("+Glaucome à angle fermé", "+Rétention urinaire sur adénome", "+Épilepsie", "Asthme", "Insuffisance respiratoire")))

C(Carte("alg-codeine", "135-06", "medicaments", "Codéine", "truefalse", 2,
    "Prescription de codéine : vrai ou faux ?",
    ["Prodrogue, CYP2D6, interdite avant 12 ans"],
    ["Métaboliseurs ultrarapides", "Sur ordonnance"],
    "CYP2D6",
    "La codéine est une prodrogue transformée en morphine par le CYP2D6 : les métaboliseurs ultrarapides risquent un surdosage, les lents n’ont pas d’effet. Elle est contre-indiquée avant 12 ans, après amygdalectomie ou adénoïdectomie avant 18 ans, et pendant l’allaitement. Elle n’est délivrée que sur ordonnance depuis 2017.",
    ANSM, saisie=vrai_faux("V Elle est transformée en morphine par le CYP2D6 | Elle est transformée en morphine par le CYP3A4", "V Elle est contre-indiquée avant 12 ans | Elle est autorisée dès 2 ans", "F Elle est en vente libre | Elle est délivrée sur ordonnance", "V Elle est évitée pendant l’allaitement | Elle est recommandée pendant l’allaitement")))
C(Carte("alg-tramadol", "135-06", "medicaments", "Tramadol", "multi", 2,
    "Effets indésirables spécifiques du tramadol ?",
    ["Convulsions, syndrome sérotoninergique, hypoglycémie, hyponatrémie"],
    ["Double mécanisme", "Prescription limitée à 12 semaines"],
    "Interactions",
    "Le tramadol est un opioïde faible avec une action inhibitrice de la recapture de la sérotonine et de la noradrénaline. Effets indésirables : nausées, vertiges, constipation, convulsions (abaisse le seuil épileptogène), syndrome sérotoninergique avec les ISRS, hypoglycémie, hyponatrémie, dépendance. Durée de prescription limitée à 12 semaines (ANSM 2020).",
    ANSM, saisie=multiple("+Convulsions", "+Syndrome sérotoninergique", "+Hypoglycémie", "Hyperkaliémie", "Thrombopénie"),
    precisions=[P("Durée maximale de prescription du tramadol ?", ["12 semaines", "3 mois"])]))
C(Carte("alg-morphine", "135-07", "medicaments", "Prescription de la morphine", "truefalse", 1,
    "Prescription de morphine orale : vrai ou faux ?",
    ["Ordonnance sécurisée, 28 jours, laxatif, interdoses"],
    ["Titration", "Libération prolongée et immédiate"],
    "Ordonnance sécurisée",
    "La morphine (stupéfiant) se prescrit sur ordonnance sécurisée, en toutes lettres, pour 28 jours maximum par voie orale (7 jours en injectable hors pompe). Titration par morphine à libération immédiate, puis forme à libération prolongée toutes les 12 heures avec interdoses de libération immédiate (environ 1/10 à 1/6 de la dose quotidienne). Laxatif systématique.",
    ANSM, saisie=vrai_faux("V Elle se prescrit sur ordonnance sécurisée | Elle se prescrit sur ordonnance simple", "V La durée maximale par voie orale est de 28 jours | La durée maximale par voie orale est de 7 jours", "F Le laxatif est réservé aux patients constipés | Le laxatif est systématique",
                           "V Des interdoses sont prévues | Les interdoses sont interdites")))
C(Carte("alg-conversion", "135-07", "medicaments", "Équivalences de la morphine", "match", 2,
    "Associe chaque voie à la dose équivalente à 60 mg de morphine orale.",
    ["IV : 20 mg ; SC : 30 mg"],
    ["Ratio oral/IV de 3", "Oxycodone 2 fois plus puissante"],
    "Ratios",
    "Équivalences : morphine orale/IV = 3 (60 mg oral = 20 mg IV), orale/sous-cutanée = 2 (60 mg oral = 30 mg SC), oxycodone orale 2 fois plus puissante que la morphine orale (60 mg morphine = 30 mg oxycodone). La rotation des opioïdes utilise ces ratios en réduisant la dose de 25 à 50 %.",
    DOUL, saisie=appariement(("Morphine IV", "20 mg"), ("Morphine sous-cutanée", "30 mg"), ("Oxycodone orale", "30 mg par oxycodone"))))
C(Carte("alg-surdosage", "135-07", "complications", "Surdosage en opioïdes", "multi", 1,
    "Signes de surdosage en morphine ?",
    ["Somnolence, bradypnée, myosis"],
    ["Sédation précède la dépression respiratoire", "Naloxone titrée"],
    "Sédation",
    "Surdosage : somnolence (qui précède la dépression respiratoire), bradypnée (< 10/min), myosis serré, hypoxie, confusion. Traitement : stimuler, oxygène, naloxone IV titrée par petits bolus jusqu’à la reprise d’une fréquence respiratoire correcte (durée d’action courte, risque de réapparition). Facteurs favorisants : insuffisance rénale, sujet âgé, association à des sédatifs.",
    ANSM, saisie=multiple("+Somnolence", "+Bradypnée", "+Myosis", "Mydriase", "Tachypnée", "Diarrhée"),
    precisions=[P("Antidote du surdosage en morphine ?", ["naloxone", "Narcan"])]))
C(Carte("alg-opio-ei", "135-07", "medicaments", "Effets indésirables des opioïdes", "sort", 2,
    "Range chaque effet des opioïdes : persistant ou transitoire ?",
    ["Constipation persistante ; nausées et somnolence transitoires"],
    ["Pas de tolérance à la constipation", "Laxatif systématique"],
    "Tolérance",
    "La constipation est constante et persistante (pas de tolérance) : laxatif systématique dès le début. Les nausées et la somnolence apparaissent en début de traitement et diminuent en quelques jours. Autres : rétention urinaire, prurit, confusion, dépression respiratoire en surdosage.",
    DOUL, saisie=tri("Persistant", "Transitoire en général", a=["Constipation", "Myosis"], b=["Nausées", "Somnolence initiale"])))

C(Carte("alg-multimodal", "135-08", "prises-en-charge", "Analgésie multimodale", "single", 2,
    "Principe de l’analgésie multimodale ?",
    ["Associer des antalgiques de mécanismes différents"],
    ["Épargne morphinique", "Moins d’effets indésirables"],
    "Synergie",
    "L’analgésie multimodale associe des antalgiques de mécanismes différents (paracétamol, AINS, opioïde, kétamine, anesthésie locorégionale, néfopam) pour obtenir une synergie, réduire les doses de chacun, en particulier de morphine (épargne morphinique), et donc leurs effets indésirables. Elle est la règle en postopératoire.",
    DOUL, saisie=unique("+Associer des mécanismes différents", "Associer deux opioïdes forts", "Augmenter la dose d’un antalgique", "Alterner les voies d’administration")))
C(Carte("alg-ad", "135-09", "medicaments", "Antidépresseurs à visée antalgique", "truefalse", 2,
    "Amitriptyline à visée antalgique : vrai ou faux ?",
    ["Faible dose, le soir, titration lente"],
    ["Effet indépendant de l’humeur", "Contre-indications atropiniques"],
    "Faible dose",
    "Les tricycliques (amitriptyline) se prescrivent à faible dose (10 à 25 mg le soir), augmentée progressivement ; l’effet antalgique est indépendant de l’effet antidépresseur et survient en quelques semaines. Contre-indications : glaucome à angle fermé, adénome prostatique, infarctus récent, troubles de conduction (ECG avant si facteur de risque). La duloxétine (60 mg/j) est une alternative avec moins d’effets atropiniques.",
    DOUL, saisie=vrai_faux("V La dose initiale est faible | La dose initiale est la dose antidépressive pleine", "V L’effet antalgique ne dépend pas de la dépression | L’effet antalgique exige une dépression associée", "F Elle est sans danger en cas de glaucome à angle fermé | Elle est contre-indiquée en cas de glaucome à angle fermé",
                           "V Un ECG est fait si facteur de risque cardiaque | Un ECG est inutile")))
C(Carte("alg-ae", "135-10", "medicaments", "Antiépileptiques à visée antalgique", "multi", 2,
    "Modalités de prescription de la gabapentine et de la prégabaline ?",
    ["Titration, adaptation rénale, sédation, mésusage"],
    ["Prégabaline : ordonnance sécurisée", "Vertiges et prise de poids"],
    "Élimination urinaire",
    "Gabapentine et prégabaline : titration progressive, dose adaptée à la fonction rénale (élimination rénale), effets indésirables : somnolence, vertiges, prise de poids, œdèmes. Risque de mésusage et de dépendance : la prégabaline se prescrit sur ordonnance sécurisée depuis 2021 (durée de 6 mois maximum). Ne pas arrêter brutalement.",
    ANSM, saisie=multiple("+Titration progressive", "+Adaptation à la fonction rénale", "+Risque de somnolence", "Absence de mésusage", "Dose maximale d’emblée", "Arrêt brutal recommandé")))
C(Carte("alg-myorelax", "135-11", "medicaments", "Myorelaxants", "truefalse", 3,
    "Myorelaxants : vrai ou faux ?",
    ["Efficacité limitée, thiocolchicoside restreint"],
    ["Génotoxicité", "Femme en âge de procréer"],
    "Thiocolchicoside",
    "Les myorelaxants ont une efficacité limitée dans la lombalgie aiguë. Le thiocolchicoside est restreint (7 jours par voie orale, 5 jours IM) en raison d’un risque génotoxique : contre-indiqué pendant la grossesse, l’allaitement et chez la femme en âge de procréer sans contraception. Le tétrazépam a été retiré (toxidermies graves). Le baclofène traite la spasticité.",
    ANSM, saisie=vrai_faux("V Le thiocolchicoside est limité à 7 jours par voie orale | Le thiocolchicoside est autorisé 3 mois par voie orale", "V Le thiocolchicoside est contre-indiqué pendant la grossesse | Le thiocolchicoside est autorisé pendant la grossesse", "F Le tétrazépam est le myorelaxant de référence | Le tétrazépam est retiré du marché",
                           "V Le baclofène traite la spasticité | Le baclofène est sans effet sur la spasticité")))
C(Carte("alg-antispasmo", "135-12", "medicaments", "Antispasmodiques", "match", 2,
    "Associe chaque antispasmodique à sa caractéristique.",
    ["Phloroglucinol, tiémonium, trimébutine"],
    ["Muscle lisse", "Anticholinergique"],
    "Mécanisme",
    "Antispasmodiques : phloroglucinol (musculotrope, bien toléré, utilisable pendant la grossesse), tiémonium et butylscopolamine (anticholinergiques : contre-indiqués en cas de glaucome à angle fermé et de rétention urinaire), trimébutine (régulateur de la motricité digestive, troubles fonctionnels intestinaux). Ils complètent les antalgiques dans les douleurs viscérales (coliques, dysménorrhée).",
    ANSM, saisie=appariement(("Phloroglucinol", "Musculotrope utilisable pendant la grossesse"), ("Tiémonium", "Anticholinergique"),
                             ("Trimébutine", "Régulateur de la motricité digestive"))))
C(Carte("alg-al", "135-13", "medicaments", "Anesthésiques locaux", "multi", 2,
    "Signes précoces d’une toxicité systémique des anesthésiques locaux ?",
    ["Paresthésies péribuccales, goût métallique, acouphènes"],
    ["Puis convulsions et troubles du rythme", "Émulsion lipidique"],
    "Signes neurologiques",
    "Toxicité systémique (surdosage, injection intravasculaire) : signes neurologiques d’abord (paresthésies péribuccales, goût métallique, acouphènes, vertiges, puis convulsions), puis cardiaques (troubles du rythme et de conduction, arrêt). Prévention : dose maximale (lidocaïne environ 3 mg/kg, plus avec adrénaline), aspiration avant injection. Traitement : arrêt, oxygène, émulsion lipidique IV à 20 %.",
    SFAR, saisie=multiple("+Paresthésies péribuccales", "+Goût métallique", "+Acouphènes", "Hypersalivation", "Bradypnée isolée"),
    precisions=[P("Traitement spécifique de la toxicité des anesthésiques locaux ?", ["émulsion lipidique", "intralipides", "Intralipide 20 %"])]))
C(Carte("alg-emla", "135-13", "medicaments", "Crème anesthésiante", "truefalse", 2,
    "Crème lidocaïne-prilocaïne : vrai ou faux ?",
    ["60 minutes sous pansement occlusif"],
    ["Méthémoglobinémie chez le nourrisson", "Ponctions de l’enfant"],
    "Délai d’action",
    "La crème lidocaïne-prilocaïne s’applique 60 minutes avant le geste sous pansement occlusif (ponction veineuse, vaccin, ponction lombaire). Risque de méthémoglobinémie chez le nouveau-né et le nourrisson (respecter les doses). Elle ne s’applique pas sur une plaie.",
    ANSM, saisie=vrai_faux("V Elle s’applique environ 1 heure avant le geste | Elle s’applique environ 1 minute avant le geste", "V Elle expose à une méthémoglobinémie chez le nourrisson | Elle est sans risque de méthémoglobinémie chez le nourrisson", "F Elle agit en 2 minutes | Elle agit en 1 heure environ",
                           "F Elle s’applique sur une plaie ouverte | Elle s’applique sur une peau saine")))
C(Carte("alg-alr", "135-14", "prises-en-charge", "Indications de l’anesthésie locorégionale", "match", 2,
    "Associe chaque situation à la technique d’anesthésie locale adaptée.",
    ["Bloc iliofascial, péridurale, bloc digital, infiltration"],
    ["Fracture du col fémoral", "Analgésie obstétricale"],
    "Situation",
    "Indications : infiltration locale (suture de plaie, ponction), bloc digital (plaie de doigt, panaris), bloc iliofascial ou fémoral (fracture du col du fémur aux urgences, épargne morphinique chez le sujet âgé), péridurale (analgésie du travail obstétrical, postopératoire), blocs périphériques en chirurgie et postopératoire, emplâtre de lidocaïne (douleur post-zostérienne).",
    SFAR, saisie=appariement(("Fracture du col du fémur aux urgences", "Bloc iliofascial"), ("Travail obstétrical", "Péridurale"),
                             ("Plaie de la pulpe d’un doigt", "Bloc digital"), ("Douleur post-zostérienne localisée", "Emplâtre de lidocaïne"))))
C(Carte("alg-meopa", "135-15", "medicaments", "MEOPA", "multi", 2,
    "Contre-indications du MEOPA ?",
    ["Pneumothorax, occlusion, trauma crânien, HTIC, plongée récente"],
    ["Diffusion dans les cavités gazeuses", "Déficit en vitamine B12"],
    "Cavités gazeuses closes",
    "Le MEOPA (50 % O₂, 50 % protoxyde d’azote) diffuse dans les cavités gazeuses closes. Contre-indications : pneumothorax, emphysème, occlusion intestinale, embolie gazeuse, plongée récente, traumatisme crânien avec troubles de conscience, HTIC, chirurgie ophtalmique récente avec gaz, besoin d’oxygène supérieur à 50 %, déficit en vitamine B12 non traité.",
    HAS_MEOPA, saisie=multiple("+Pneumothorax", "+Occlusion intestinale", "+Traumatisme crânien avec troubles de conscience", "Contusion d’un genou", "Enfant de 6 ans", "Ponction veineuse")))
C(Carte("alg-meopa-usage", "135-15", "medicaments", "MEOPA : usage et mésusage", "truefalse", 2,
    "Protoxyde d’azote : vrai ou faux ?",
    ["Action rapide et réversible, soins courts, mésusage neurologique"],
    ["Carence fonctionnelle en B12", "Sclérose combinée de la moelle"],
    "Vitamine B12",
    "Le MEOPA est analgésique, anxiolytique et sédatif conscient : action en 3 minutes, réversible en quelques minutes à l’arrêt. Indications : soins douloureux courts (ponctions, pansements, réduction de fracture, enfant), obstétrique. Effets indésirables : nausées, euphorie, paresthésies. Le mésusage récréatif (ballons, cartouches) inactive la vitamine B12 : sclérose combinée de la moelle, neuropathie, anémie mégaloblastique.",
    HAS_MEOPA, saisie=vrai_faux("V Son action commence en quelques minutes | Son action commence après une heure", "V Le patient reste conscient | Le patient est endormi", "F Son effet persiste plusieurs heures après l’arrêt | Son effet disparaît en quelques minutes après l’arrêt",
                                "V Son mésusage peut causer une atteinte médullaire | Son mésusage est sans risque neurologique")))
C(Carte("alg-nonmed", "135-16", "prises-en-charge", "Moyens non médicamenteux", "sort", 2,
    "Range chaque moyen non médicamenteux : physique ou psychocorporel ?",
    ["Physique : froid, TENS ; psychocorporel : hypnose, relaxation"],
    ["Activité physique adaptée", "Distraction chez l’enfant"],
    "Nature",
    "Moyens physiques : froid, chaleur, immobilisation, kinésithérapie, activité physique adaptée, neurostimulation transcutanée (TENS). Moyens psychocorporels : hypnose, relaxation, méditation de pleine conscience, thérapies cognitivo-comportementales, distraction (enfant). Ils s’associent aux médicaments, surtout dans la douleur chronique.",
    DOUL, saisie=tri("Physique", "Psychocorporel", a=["Application de froid", "Neurostimulation transcutanée", "Kinésithérapie"],
                     b=["Hypnose", "Relaxation", "Thérapie cognitivo-comportementale"])))
C(Carte("alg-etp", "135-17", "prises-en-charge", "Éducation au traitement antalgique", "multi", 2,
    "Messages d’éducation pour un patient sous opioïde fort ?",
    ["Horaires, interdoses, laxatif, conduite, signes de surdosage"],
    ["Carnet de suivi", "Rapporter les médicaments inutilisés"],
    "Signes de surdosage",
    "Éducation : comprendre la différence entre traitement de fond et interdoses, respecter les horaires, prendre le laxatif, reconnaître la somnolence comme signe d’alerte, éviter alcool et sédatifs, prudence pour la conduite, noter la douleur et les prises dans un carnet, ne pas cumuler plusieurs médicaments contenant du paracétamol, rapporter les médicaments inutilisés à la pharmacie.",
    DOUL, saisie=multiple("+Distinguer traitement de fond et interdoses", "+Prendre le laxatif chaque jour", "+Signaler une somnolence inhabituelle", "Associer l’alcool",
                          "Doubler la dose en cas d’oubli", "Arrêter le laxatif en l’absence de selles")))
C(Carte("alg-placebo", "135-18", "mecanismes", "Effet placebo", "multi", 3,
    "Mécanismes de l’effet placebo antalgique ?",
    ["Attente, conditionnement, opioïdes endogènes"],
    ["Bloqué par la naloxone", "Effet nocebo"],
    "Croyances du patient",
    "L’effet placebo repose sur l’attente du patient (information, relation de soin), le conditionnement (expériences antérieures) et la libération de substances endogènes (endorphines, effet en partie bloqué par la naloxone ; dopamine). Il accompagne tout traitement actif. L’effet nocebo (attentes négatives) aggrave douleur et effets indésirables.",
    DOUL, saisie=multiple("+Attente du patient", "+Conditionnement", "+Libération d’opioïdes endogènes", "Effet pharmacologique du placebo lui-même", "Simulation du patient")))

LOT.combos += [("Antalgiques en pratique", ["alg-paliers", "alg-paracetamol", "alg-morphine", "alg-surdosage", "alg-neuro"]),
               ("Autres armes contre la douleur", ["alg-multimodal", "alg-alr", "alg-meopa", "alg-nonmed", "alg-etp"])]

# --- variantes 2026-12 ---
C(Carte("alg-v-droit", "135-01", "sante-publique", "Droit au soulagement de la douleur", "single", 6,
    "Loi qui reconnaît à toute personne le droit d’être soulagée de sa douleur ?",
    ["Loi du 4 mars 2002"],
    ["Droits des malades", "Kouchner", "Code de la santé"],
    "Article L1110-5",
    "La loi du 4 mars 2002 (droits des malades) reconnaît le droit de toute personne à recevoir des soins visant à soulager sa douleur : celle-ci doit être prévenue, évaluée, prise en compte et traitée (article L1110-5 du Code de la santé publique).",
    CSP, saisie=unique("+Loi du 4 mars 2002", "Loi Evin de 1991", "Loi Veil de 1975", "Loi Huriet-Sérusclat")))
C(Carte("alg-v-multi", "135-08", "medicaments", "Analgésie multimodale", "truefalse", 6,
    "Analgésie multimodale : vrai ou faux ?",
    ["Mécanismes différents, épargne morphinique"],
    ["Combinaison", "Opioïdes", "Cibles"],
    "Synergie",
    "Analgésie multimodale : association d’antalgiques et de techniques agissant par des mécanismes différents (paracétamol, AINS, néfopam, kétamine, anesthésie locorégionale), pour une synergie d’action et une épargne en opioïdes, avec moins d’effets indésirables.",
    DOUL, saisie=vrai_faux("V L’association paracétamol-AINS est multimodale | L’association de deux AINS est multimodale",
                           "V Elle vise à réduire la consommation d’opioïdes | Elle vise à augmenter la consommation d’opioïdes",
                           "F Deux molécules de même mécanisme sont multimodales | Des mécanismes différents définissent la multimodalité")))
C(Carte("alg-v-spasmo", "135-12", "medicaments", "Antispasmodiques", "single", 6,
    "Antispasmodique musculotrope le plus prescrit en France ?",
    ["Phloroglucinol"],
    ["Muscle lisse", "Colique", "Sans effet atropinique"],
    "Musculotrope",
    "Antispasmodiques : musculotropes (phloroglucinol, mébévérine), anticholinergiques ou atropiniques (tiémonium, butylscopolamine : contre-indiqués si glaucome par fermeture de l’angle, adénome prostatique), régulateurs de la motricité (trimébutine). Indications : coliques, douleurs spasmodiques digestives, urinaires, gynécologiques.",
    ANSM, saisie=unique("+Phloroglucinol", "Tiémonium", "Butylscopolamine", "Trimébutine")))
C(Carte("alg-w-droit", "135-01", "sante-publique", "Droit au soulagement", "single", 6,
    "Code de la santé publique : soulagement de la douleur, nature ?",
    ["Droit du patient"],
    ["Loi", "Obligation de moyens", "Évaluation"],
    "Statut",
    "Article L1110-5 du CSP : toute personne a le droit de recevoir des soins visant à soulager sa douleur ; celle-ci doit être en toute circonstance prévenue, prise en compte, évaluée et traitée. Le médecin a une obligation de moyens.",
    CSP, saisie=unique("+Droit du patient", "Recommandation facultative", "Option tarifaire", "Choix laissé à l’établissement")))
C(Carte("alg-w-multi", "135-08", "mecanismes", "Analgésie multimodale", "single", 6,
    "Analgésie multimodale : bénéfice principal ?",
    ["Épargne morphinique"],
    ["Synergie", "Moins d’effets indésirables", "Associations"],
    "Objectif",
    "Analgésie multimodale : association d’antalgiques de mécanismes différents (paracétamol, AINS, néfopam, kétamine, anesthésie locorégionale) pour une synergie et une épargne en opioïdes, avec moins d’effets indésirables.",
    DOUL, saisie=unique("+Épargne morphinique", "Augmenter les doses d’opioïdes", "Supprimer la surveillance", "Remplacer l’évaluation de la douleur")))
C(Carte("alg-w-spasm", "135-12", "medicaments", "Antispasmodiques", "single", 6,
    "Antispasmodique à éviter dans le glaucome à angle fermé ?",
    ["Antispasmodique anticholinergique"],
    ["Atropinique", "Rétention", "Œil"],
    "Contre-indication",
    "Antispasmodiques : musculotropes (phloroglucinol, sans effet atropinique, utilisable largement) ou anticholinergiques (tiémonium, scopolamine) contre-indiqués en cas de glaucome à angle fermé et d’obstacle urétroprostatique.",
    ANSM, saisie=unique("+Antispasmodique anticholinergique", "Phloroglucinol", "Paracétamol", "Antispasmodique musculotrope")))
C(Carte("alg-w-eval", "135-02", "scores", "Évaluation d’un antalgique", "single", 6,
    "Échelle d’évaluation de la douleur de l’adulte communicant ?",
    ["Échelle numérique"],
    ["Zéro à dix", "Autoévaluation", "Intensité"],
    "Autoévaluation",
    "Évaluation : autoévaluation chez le patient communicant (échelle numérique 0-10, EVA, échelle verbale simple), hétéroévaluation sinon (Algoplus, Doloplus, EVENDOL chez l’enfant). Réévaluation régulière de l’efficacité et des effets indésirables.",
    DOUL, saisie=unique("+Échelle numérique", "Algoplus", "Échelle de Glasgow", "Score de Richmond de sédation")))
C(Carte("alg-w-noci", "135-03", "prises-en-charge", "Douleur nociceptive", "single", 6,
    "Douleur nociceptive intense (EN 8) : stratégie initiale ?",
    ["Opioïde fort en titration"],
    ["Palier 3", "Morphine", "Intensité"],
    "Selon l’intensité",
    "Douleur nociceptive : choisir le palier selon l’intensité ; faible (EN < 4) : paracétamol, AINS ; modérée : palier 2 ou associations ; intense (EN ≥ 7) : opioïde fort d’emblée avec titration ; toujours associer des mesures non médicamenteuses.",
    DOUL, saisie=unique("+Opioïde fort en titration", "Paracétamol en monothérapie", "Attendre l’évolution", "Antidépresseur tricyclique à faible dose")))
C(Carte("alg-w-pal2", "135-06", "medicaments", "Antalgiques de palier 2", "single", 6,
    "Tramadol : effet indésirable spécifique ?",
    ["Hypoglycémie"],
    ["Sérotoninergique", "Glycémie", "Sujet âgé"],
    "Particularité",
    "Tramadol : nausées, vertiges, somnolence, constipation, et effets spécifiques : hypoglycémie, hyponatrémie, convulsions, syndrome sérotoninergique (avec ISRS). Codéine : métabolisme variable (CYP2D6), contre-indiquée chez l’enfant de moins de 12 ans et après amygdalectomie.",
    ANSM, saisie=unique("+Hypoglycémie", "Hyperkaliémie", "Thrombopénie", "Hypercalcémie")))
C(Carte("alg-w-local", "135-13", "seuils", "Anesthésiques locaux", "single", 6,
    "Toxicité systémique des anesthésiques locaux : premier signe ?",
    ["Goût métallique, paresthésies péribuccales"],
    ["Neurologique", "Surdosage", "Prodromes"],
    "Signe d’alerte",
    "Toxicité des anesthésiques locaux : signes neurologiques (goût métallique, paresthésies péribuccales, acouphènes, convulsions) puis cardiaques (troubles du rythme, arrêt). Prévention : doses maximales, aspiration, injection lente ; traitement : émulsion lipidique.",
    SFAR, saisie=unique("+Goût métallique, paresthésies péribuccales", "Bradycardie isolée", "Hypertension", "Éruption cutanée urticarienne généralisée et prurit")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("alg-x-pa1", "135-05", "medicaments", "Paracétamol", "match", 5,
    "Associe chaque situation à la règle de prescription du paracétamol.",
    ["Adulte de 70 kg : 4 g/j"],
    ["Poids", "Foie", "Alcool"],
    "Posologie",
    "Paracétamol : 1 g toutes les 6 heures, intervalle minimal 4 heures, maximum 4 g/j chez l’adulte ; 60 mg/kg/j sans dépasser 3 g/j si poids < 50 kg ou dénutrition ; 2 g/j si insuffisance hépatocellulaire légère à modérée ou alcoolisme chronique (RCP 2024).",
    ANSM, saisie=appariement(("Adulte de 70 kg sans risque", "4 g par jour"), ("Adulte de 45 kg", "3 g par jour au plus"), ("Alcoolisme chronique", "2 g par jour"), ("Intervalle minimal", "4 heures"))))
C(Carte("alg-x-pa2", "135-05", "medicaments", "Paracétamol", "multi", 5,
    "Paracétamol : situations imposant de réduire la dose maximale ?",
    ["Poids < 50 kg", "Alcoolisme chronique", "Dénutrition", "Insuffisance hépatique"],
    ["Glutathion", "Foie", "Corpulence"],
    "Terrain à risque",
    "Réduire à 3 g/j si poids < 50 kg ou dénutrition, à 2 g/j si insuffisance hépatocellulaire ou alcoolisme chronique ; attention aux associations contenant du paracétamol. Risque principal du surdosage : hépatite cytolytique (antidote : N-acétylcystéine).",
    ANSM, saisie=multiple("+Poids < 50 kg", "+Alcoolisme chronique", "Obésité", "+Insuffisance hépatique", "Hypertension artérielle", "Âge de 40 ans")))
C(Carte("alg-x-pa3", "135-05", "complications", "Paracétamol", "truefalse", 5,
    "Paracétamol : vrai ou faux ?",
    ["Vrai"],
    ["Surdosage", "Associations", "Foie"],
    "Sécurité",
    "Le risque principal du surdosage en paracétamol est l’hépatite cytolytique, parfois fulminante (antidote : N-acétylcystéine). Les associations contenant du paracétamol (avec codéine, tramadol, médicaments du rhume) exposent à un surdosage involontaire.",
    ANSM, saisie=vrai_faux("V Le surdosage expose à une hépatite cytolytique | Le surdosage expose à une insuffisance rénale isolée",
                         "V Les associations exposent au surdosage involontaire | Les associations protègent du surdosage",
                         "V La N-acétylcystéine est l’antidote | La naloxone est l’antidote")))
C(Carte("alg-x-ai1", "135-05", "medicaments", "AINS", "multi", 5,
    "Antalgie par AINS : situations qui l’interdisent ?",
    ["Antécédent d’hémorragie digestive", "Insuffisance rénale sévère", "Grossesse ≥ 24 SA", "Insuffisance cardiaque sévère"],
    ["Estomac", "Rein", "Fœtus", "Cœur"],
    "Contre-indications",
    "Contre-indications des AINS : ulcère évolutif ou antécédent d’hémorragie digestive, insuffisance rénale, hépatique ou cardiaque sévère, grossesse à partir de 24 SA, allergie. Ils se prescrivent à la dose minimale efficace pour la durée la plus courte.",
    ANSM, saisie=multiple("+Antécédent d’hémorragie digestive", "+Insuffisance rénale sévère", "Grossesse de 10 SA", "+Insuffisance cardiaque sévère", "Hypothyroïdie", "Âge de 50 ans")))
C(Carte("alg-x-ai2", "135-05", "medicaments", "AINS", "single", 4,
    "Règle générale de prescription des AINS ?",
    ["Dose minimale, durée la plus courte"],
    ["Iatrogénie", "Prudence", "Temps"],
    "Bon usage",
    "Les AINS se prescrivent à la dose minimale efficace, pour la durée la plus courte, après vérification des contre-indications (digestives, rénales, cardiaques, grossesse) et des interactions (anticoagulants, IEC, diurétiques).",
    ANSM, saisie=unique("+Dose minimale, durée la plus courte", "Dose maximale d’emblée", "Traitement continu au long cours", "Association de deux AINS pour synergie")))
C(Carte("alg-x-ne1", "135-05", "medicaments", "Néfopam", "truefalse", 5,
    "Néfopam : vrai ou faux ?",
    ["Vrai"],
    ["Mécanisme", "Postopératoire", "Effets atropiniques"],
    "Caractéristiques",
    "Le néfopam est un antalgique central non opioïde, utilisé surtout en postopératoire ; ses effets atropiniques le contre-indiquent en cas de glaucome à angle fermé, de risque de rétention urinaire (adénome prostatique) et d’épilepsie.",
    SFAR, saisie=vrai_faux("V C’est un antalgique central non opioïde | C’est un opioïde fort",
                         "V Il est surtout utilisé en postopératoire | Il est surtout utilisé dans la migraine",
                         "V Le glaucome à angle fermé le contre-indique | Le glaucome à angle fermé est une indication")))
C(Carte("alg-x-pa4", "135-05", "medicaments", "Paracétamol", "single", 4,
    "Adulte sans facteur de risque : posologie usuelle du paracétamol ?",
    ["1 g toutes les 6 heures"],
    ["Rythme", "Gramme", "Prises"],
    "Posologie",
    "Paracétamol chez l’adulte : 1 g toutes les 6 heures (intervalle minimal 4 heures), maximum 4 g/j sans facteur de risque.",
    ANSM, saisie=unique("+1 g toutes les 6 heures", "500 mg par jour", "2 g matin et soir", "1 g une fois par semaine au coucher")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("alg-z-ne1", "135-04", "medicaments", "Lignes de traitement", "truefalse", 5,
    "Douleur neuropathique : vrai ou faux ?",
    ["Vrai"],
    ["IRSNa", "Recommandations", "Localisée"],
    "Stratégie",
    "Première intention (SFETD 2020) : IRSNa (duloxétine), gabapentine, antidépresseurs tricycliques ; NeuPSIG 2015 place aussi la prégabaline en première ligne ; TENS ou emplâtre de lidocaïne si douleur localisée.",
    SFETD, saisie=vrai_faux("V La duloxétine est un traitement de première intention | La duloxétine est contre-indiquée dans la douleur neuropathique",
                            "V L’emplâtre de lidocaïne convient à une douleur localisée | L’emplâtre de lidocaïne convient à une douleur diffuse des quatre membres",
                            "V Les tricycliques sont utilisés | Les tricycliques aggravent la douleur neuropathique")))
C(Carte("alg-z-ne2", "135-04", "scores", "DN4", "single", 4,
    "Questionnaire DN4 : nombre total d’items ?",
    ["10"],
    ["Interrogatoire", "Examen", "Seuil 4"],
    "Outil",
    "Le DN4 comprend 10 items (7 à l’interrogatoire, 3 à l’examen) ; un score ≥ 4/10 évoque une douleur neuropathique.",
    SFETD, saisie=unique("+10", "4", "7", "20")))
C(Carte("alg-z-ne3", "135-04", "medicaments", "Traitement local", "single", 5,
    "Douleur neuropathique post-zostérienne localisée : traitement local ?",
    ["Emplâtre de lidocaïne"],
    ["Peau", "Anesthésique", "Topique"],
    "Local",
    "Pour une douleur neuropathique localisée (post-zostérienne), on peut utiliser un emplâtre de lidocaïne, la capsaïcine haute concentration ou la neurostimulation transcutanée (TENS).",
    SFETD, saisie=unique("+Emplâtre de lidocaïne", "Morphine à libération prolongée", "Paracétamol à forte dose", "Corticoïde intra-articulaire")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("alg-u-ev1", "135-02", "scores", "Évaluation de la douleur", "truefalse", 5,
    "Évaluer un traitement antalgique : vrai ou faux ?",
    ["Auto-évaluation, réévaluation régulière"],
    ["Échelle", "Patient", "Suivi"],
    "Mesure",
    "Évaluer un traitement antalgique : auto-évaluation dès que possible (EVA, échelle numérique, échelle verbale simple), hétéro-évaluation si communication impossible (Algoplus, Doloplus, EVENDOL) ; réévaluer après chaque intervention (efficacité et effets indésirables).",
    DOUL, saisie=vrai_faux("V L’auto-évaluation est privilégiée dès que possible | L’hétéro-évaluation est privilégiée chez le patient communicant",
                           "V La douleur est réévaluée après chaque intervention | La douleur est réévaluée une fois par semaine",
                           "V L’hétéro-évaluation sert si la communication est impossible | L’hétéro-évaluation est interdite chez l’adulte")))
C(Carte("alg-u-ev2", "135-02", "scores", "Hétéro-évaluation", "single", 5,
    "Patient âgé non communicant, douleur aiguë : échelle d’évaluation ?",
    ["Algoplus"],
    ["Hétéro-évaluation", "Comportement", "Sujet âgé"],
    "Échelle",
    "Chez le sujet âgé non communicant, la douleur aiguë s’évalue par hétéro-évaluation (Algoplus ; Doloplus pour la douleur chronique).",
    DOUL, saisie=unique("+Algoplus", "Échelle visuelle analogique", "Échelle numérique", "Questionnaire DN4")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("alg-s-p3a", "135-07", "medicaments", "Surdosage", "single", 5,
    "Surdosage morphinique avec bradypnée : antidote et mode d’administration ?",
    ["Naloxone IV titrée"],
    ["Antagoniste", "Petits bolus", "Fréquence respiratoire"],
    "Antidote",
    "Surdosage en morphine (somnolence, bradypnée, myosis) : naloxone IV titrée par petits bolus jusqu’à la reprise d’une fréquence respiratoire correcte, sans lever totalement l’analgésie ; surveillance prolongée (demi-vie courte de la naloxone).",
    SFETD, saisie=unique("+Naloxone IV titrée", "Flumazénil IV en bolus unique", "N-acétylcystéine", "Glucagon")))
C(Carte("alg-s-p3b", "135-07", "medicaments", "Rotation des opioïdes", "single", 6,
    "Rotation des opioïdes : ajustement de la dose équianalgésique calculée ?",
    ["Réduire de 25 à 50 %"],
    ["Tolérance croisée", "Ratios", "Sécurité"],
    "Rotation",
    "La rotation des opioïdes utilise les ratios d’équianalgésie en réduisant la dose de 25 à 50 % (tolérance croisée incomplète) ; titration par forme à libération immédiate puis libération prolongée toutes les 12 heures avec interdoses.",
    SFETD, saisie=unique("+Réduire de 25 à 50 %", "Augmenter de 100 %", "Garder identique", "Augmenter de 200 %")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("alg-q-al1", "135-13", "medicaments", "Intralipide", "single", 6,
    "Toxicité systémique des anesthésiques locaux : antidote ?",
    ["Émulsion lipidique IV"],
    ["Lipides", "Cardiotoxicité", "20 %"],
    "Antidote",
    "Toxicité systémique des anesthésiques locaux : prodromes (goût métallique, paresthésies péribuccales, acouphènes), puis convulsions et troubles du rythme ; traitement : arrêt de l’injection, oxygène, émulsion lipidique IV à 20 % ; prévention par aspiration avant injection, doses maximales, adrénaline.",
    SFAR, saisie=unique("+Émulsion lipidique IV", "Flumazénil", "Naloxone", "Atropine en bolus intraveineux")))
C(Carte("alg-q-al2", "135-13", "methodologie", "Test d’aspiration", "single", 5,
    "Anesthésie locale : geste prévenant l’injection intravasculaire ?",
    ["Aspiration avant injection"],
    ["Seringue", "Vaisseau", "Prévention"],
    "Geste",
    "L’aspiration avant chaque injection, l’injection lente et fractionnée et le respect des doses maximales préviennent la toxicité systémique.",
    SFAR, saisie=unique("+Aspiration avant injection", "Injection rapide en bolus", "Garrot", "Application de glace pilée locale")))
C(Carte("alg-q-sp1", "135-12", "medicaments", "Antispasmodiques : indications", "multi", 4,
    "Indications des antispasmodiques ?",
    ["Colique néphrétique", "Troubles fonctionnels intestinaux", "Douleurs biliaires"],
    ["Viscéral", "Spasme", "Muscle lisse"],
    "Indications",
    "Les antispasmodiques (musculotropes : phloroglucinol, trimébutine ; anticholinergiques : tiémonium) complètent les antalgiques dans les douleurs viscérales (coliques, troubles fonctionnels intestinaux) ; les anticholinergiques sont contre-indiqués en cas de glaucome à angle fermé et de rétention urinaire.",
    ANSM, saisie=multiple("+Colique néphrétique", "+Troubles fonctionnels intestinaux", "+Douleurs biliaires", "Lombalgie commune", "Céphalée de tension")))
C(Carte("alg-q-sp2", "135-12", "medicaments", "Anticholinergiques : CI", "single", 5,
    "Antispasmodique anticholinergique : contre-indication urologique ?",
    ["Rétention urinaire"],
    ["Prostate", "Atropinique", "Vessie"],
    "Contre-indication",
    "Les antispasmodiques anticholinergiques sont contre-indiqués en cas de glaucome à angle fermé et de risque de rétention urinaire (adénome prostatique).",
    ANSM, saisie=unique("+Rétention urinaire", "Incontinence d’effort", "Lithiase rénale", "Pyélonéphrite")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("alg-j-dr1", "135-01", "methodologie", "Douleur : obligation des soignants", "truefalse", 5,
    "Droit d’être soulagé de sa douleur : vrai ou faux ?",
    ["Prévenue, évaluée, prise en compte, traitée"],
    ["L1110-5", "Code de la santé publique"],
    "Droit",
    "L’article L1110-5 du Code de la santé publique (loi du 4 mars 2002) reconnaît à toute personne le droit de recevoir des soins visant à soulager sa douleur, qui doit être en toute circonstance prévenue, évaluée, prise en compte et traitée.",
    CSP, saisie=vrai_faux("V La douleur doit être évaluée | L’évaluation de la douleur reste facultative",
                          "V Ce droit figure dans le Code de la santé publique | Ce droit figure dans le Code pénal",
                          "F Il ne s’applique qu’en soins palliatifs | Il s’applique à toute personne soignée")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("alg-h-p2", "135-06", "medicaments", "Palier 2 : durée", "truefalse", 5,
    "Antalgiques de palier 2 : vrai ou faux ?",
    ["Prescription limitée à 12 semaines"],
    ["Ordonnance", "Sérotonine"],
    "Règles",
    "Codéine : prodrogue métabolisée par le CYP2D6 (métaboliseurs ultrarapides : surdosage), contre-indiquée avant 12 ans ; tramadol : opioïde faible inhibant la recapture de la sérotonine (convulsions, hypoglycémie, hyponatrémie, syndrome sérotoninergique). Depuis 2020, durée de prescription limitée à 12 semaines.",
    ANSM, saisie=vrai_faux("V Le tramadol peut provoquer des convulsions | Le tramadol abaisse le risque de convulsions",
                          "V Les métaboliseurs ultrarapides du CYP2D6 risquent un surdosage en morphine | Les métaboliseurs ultrarapides du CYP2D6 risquent une inefficacité",
                          "F Le tramadol peut s’associer sans risque à un ISRS | L’association tramadol et ISRS expose au syndrome sérotoninergique")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("alg-f-mm1", "135-08", "methodologie", "Analgésie multimodale : ALR", "single", 6,
    "Analgésie multimodale postopératoire : technique à associer aux antalgiques ?",
    ["Anesthésie locorégionale"],
    ["Bloc", "Nerf"],
    "Association",
    "Analgésie multimodale : associer des antalgiques et techniques de mécanismes différents (paracétamol, AINS, néfopam, kétamine, anesthésie locorégionale, infiltrations) pour obtenir une synergie, réduire les doses de chacun et les effets indésirables (épargne morphinique).",
    SFAR, saisie=unique("+Anesthésie locorégionale", "Morphine à forte dose", "Benzodiazépine", "Corticoïde inhalé")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("alg-b-plac1", "135-18", "prises-en-charge", "Effet placebo et naloxone", "single", 5,
    "Effet placebo antalgique : molécule qui le bloque en partie ?",
    ["Naloxone"],
    ["Opioïdes endogènes", "Antagoniste"],
    "Pharmacologie",
    "L’effet placebo antalgique met en jeu les opioïdes endogènes : il est en partie bloqué par la naloxone. Il dépend des attentes, du conditionnement (expériences antérieures) et de la relation de soin, et accompagne tout traitement actif.",
    DOUL, saisie=unique("+Naloxone", "Flumazénil", "Atropine", "Néostigmine")))
C(Carte("alg-b-plac2", "135-18", "prises-en-charge", "Effet nocebo", "single", 4,
    "Attentes négatives qui aggravent la douleur : nom ?",
    ["Effet nocebo"],
    ["Anxiété", "Information"],
    "Terme",
    "L’effet nocebo : des attentes négatives (information anxiogène, mauvaises expériences) aggravent la douleur et les effets indésirables ressentis.",
    DOUL, saisie=unique("+Effet nocebo", "Effet placebo", "Hyperalgésie aux opioïdes", "Tolérance")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("alg-n-gab1", "135-10", "prises-en-charge", "Prégabaline", "single", 4,
    "Prégabaline : ordonnance particulière depuis 2021 ?",
    ["Sécurisée"],
    ["Mésusage", "6 mois"],
    "Ordonnance",
    "Depuis 2021, la prégabaline se prescrit sur ordonnance sécurisée, durée maximale 6 mois (mésusage). Antiépileptiques antalgiques : prégabaline, gabapentine ; effets indésirables : somnolence, vertiges, prise de poids ; ne pas arrêter brutalement.",
    ANSM, saisie=unique("+Sécurisée", "Bizone avec ALD", "Hospitalière initiale", "Ordonnance simple non renouvelable")))
C(Carte("alg-n-gab2", "135-10", "prises-en-charge", "Gabapentinoïdes", "truefalse", 4,
    "Gabapentinoïdes antalgiques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Neuropathique", "Titration"],
    "Prescription",
    "Gabapentine et prégabaline : douleurs neuropathiques, titration progressive, somnolence, vertiges, prise de poids ; arrêt progressif.",
    NEUPSIG, saisie=vrai_faux("V Ils peuvent faire prendre du poids | Ils font perdre du poids", "V L’arrêt doit être progressif | L’arrêt peut être brutal", "V La gabapentine est un antiépileptique antalgique | La gabapentine est un opioïde faible")))
C(Carte("alg-n-nm1", "135-16", "prises-en-charge", "Antalgie non médicamenteuse", "multiple", 4,
    "Douleur : moyens non médicamenteux ?",
    ["Activité physique adaptée", "Pleine conscience", "Distraction", "Froid"],
    ["Associer", "Chronique"],
    "Moyens",
    "Moyens non médicamenteux : activité physique adaptée, méditation de pleine conscience, TCC, hypnose, distraction, immobilisation en aigu, froid ou chaud, TENS ; ils s’associent aux médicaments, surtout dans la douleur chronique.",
    SFETD, saisie=multiple("+Activité physique adaptée", "+Pleine conscience", "+Distraction", "+Froid", "Repos strict au lit prolongé", "Immobilisation du membre")))
C(Carte("alg-n-etp1", "135-17", "prises-en-charge", "Éducation aux antalgiques", "multiple", 4,
    "Éducation au traitement antalgique : messages ?",
    ["Pas de double paracétamol", "Somnolence = alerte", "Éviter l’alcool", "Carnet de douleur"],
    ["Patient", "Opioïdes"],
    "Messages",
    "Éducation : ne pas cumuler plusieurs médicaments contenant du paracétamol, reconnaître la somnolence comme signe d’alerte, éviter l’alcool, noter la douleur et les prises dans un carnet, rapporter les médicaments inutilisés à la pharmacie.",
    SFETD, saisie=multiple("+Pas de double paracétamol", "+Somnolence = alerte", "+Éviter l’alcool", "+Carnet de douleur", "Doubler la dose si douleur", "Garder les restes chez soi")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("alg-r-noc1", "135-03", "medicaments", "Paliers OMS", "match", 4,
    "Associer antalgique et palier OMS",
    ["Associer"],
    ["OMS", "Antalgie"],
    "Stratégie",
    "Traiter la cause, associer les traitements non médicamenteux, prévenir les effets indésirables ; palier 1 : paracétamol, AINS, aspirine ; palier 2 : tramadol, codéine ; palier 3 : morphine, oxycodone, hydromorphone, fentanyl.",
    SFETD, saisie=appariement(("Aspirine", "Palier 1"), ("Tramadol", "Palier 2"), ("Hydromorphone", "Palier 3"), ("Codéine", "Opioïde faible"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("alg-t-alr1", "135-14", "medicaments", "Indications de l’anesthésie locorégionale", "multiple", 4,
    "Anesthésie locale ou locorégionale : indications ?",
    ["Gestes de ponction", "Analgésie postopératoire", "Fracture du col fémoral"],
    ["Épargne", "Blocs"],
    "Indications",
    "Indications : gestes de ponction et sutures (anesthésie locale), blocs périphériques en chirurgie, analgésie postopératoire, analgésie du travail (péridurale), fracture du col fémoral (bloc iliofascial) avec épargne morphinique chez le sujet âgé.",
    SFAR, saisie=multiple("+Gestes de ponction", "+Analgésie postopératoire", "+Fracture du col fémoral", "Migraine chronique", "Douleur thoracique aiguë")))
C(Carte("alg-t-alr2", "135-14", "medicaments", "Bloc iliofascial", "single", 4,
    "Fracture du col fémoral du sujet âgé : analgésie à privilégier ?",
    ["Bloc iliofascial"],
    ["Épargne morphinique", "Urgences"],
    "Anesthésie locorégionale",
    "Bloc iliofascial dès les urgences : analgésie efficace avec épargne morphinique, moins de confusion chez le sujet âgé.",
    SFAR, saisie=unique("+Bloc iliofascial", "Morphine IV", "AINS forte dose", "Bloc interscalénique")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("alg-o-ad1", "135-09", "medicaments", "Amitriptyline antalgique", "multiple", 4,
    "Amitriptyline à visée antalgique : modalités ?",
    ["10 à 25 mg le soir", "Augmentation progressive", "Effet en quelques semaines"],
    ["Neuropathique", "Atropinique"],
    "Tricyclique",
    "Amitriptyline : débuter à 10-25 mg le soir, augmenter progressivement ; effet antalgique en quelques semaines, à doses inférieures aux doses antidépressives. Contre-indications : glaucome à angle fermé, adénome prostatique, infarctus récent, troubles de conduction. Duloxétine : alternative avec moins d’effets atropiniques.",
    NEUPSIG, saisie=multiple("+10 à 25 mg le soir", "+Augmentation progressive", "+Effet en quelques semaines", "150 mg dès le premier jour", "Effet en quelques heures")))
C(Carte("alg-o-ad2", "135-09", "medicaments", "Tricycliques : contre-indications", "multiple", 4,
    "Antidépresseur tricyclique : contre-indications ?",
    ["Glaucome à angle fermé", "Adénome prostatique", "Infarctus récent"],
    ["Atropinique", "Conduction"],
    "Contre-indications",
    "Effets atropiniques et cardiaques : contre-indiqués en cas de glaucome à angle fermé, d’adénome prostatique (rétention), d’infarctus récent ou de troubles de conduction.",
    ANSM, saisie=multiple("+Glaucome à angle fermé", "+Adénome prostatique", "+Infarctus récent", "Asthme", "Hypothyroïdie")))
C(Carte("alg-o-myo1", "135-11", "medicaments", "Thiocolchicoside", "multiple", 4,
    "Thiocolchicoside : restrictions ?",
    ["Durée limitée", "Contre-indiqué pendant l’allaitement", "Contraception chez la femme en âge de procréer"],
    ["Génotoxique", "Myorelaxant"],
    "Myorelaxants",
    "Thiocolchicoside : risque génotoxique (aneuploïdie) : 7 jours per os, 5 jours IM au maximum ; contre-indiqué pendant la grossesse, l’allaitement et chez la femme en âge de procréer sans contraception. Méphénésine retirée (toxidermies graves, abus).",
    ANSM, saisie=multiple("+Durée limitée", "+Contre-indiqué pendant l’allaitement", "+Contraception chez la femme en âge de procréer", "Traitement de fond de la lombalgie", "Préféré pendant la grossesse")))
C(Carte("alg-o-myo2", "135-11", "seuils", "Durée du thiocolchicoside IM", "unique", 4,
    "Thiocolchicoside IM : durée maximale ?",
    ["5 jours"],
    ["Génotoxique", "Injectable"],
    "Durée",
    "Thiocolchicoside : 7 jours maximum per os, 5 jours maximum par voie IM, en raison d’un risque génotoxique.",
    ANSM, saisie=unique("+5 jours", "1 jour", "1 mois", "3 mois")))
C(Carte("alg-o-meo2", "135-15", "complications", "Mésusage du protoxyde d’azote", "unique", 4,
    "Usage récréatif répété de protoxyde d’azote : complication neurologique ?",
    ["Sclérose combinée de la moelle"],
    ["Ballons", "Cobalamine"],
    "Mésusage",
    "Le protoxyde d’azote inactive la vitamine B12 : en usage récréatif répété, risque de sclérose combinée de la moelle (atteinte cordonale postérieure et pyramidale) et de neuropathie ; traitement : arrêt et vitamine B12.",
    ANSM, saisie=unique("+Sclérose combinée de la moelle", "Syndrome de Guillain-Barré", "Myasthénie", "Sclérose latérale amyotrophique")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("alg-c-p3a", "135-07", "medicaments", "Titration morphinique", "order", 3,
    "Morphine orale : schéma d’instauration ?",
    ["Titration en libération immédiate", "Calcul de la dose quotidienne", "Libération prolongée toutes les 12 h", "Interdoses de libération immédiate"],
    ["Opioïde", "Palier 3"],
    "Schéma",
    "Titration par morphine à libération immédiate, calcul de la dose des 24 h, puis forme à libération prolongée toutes les 12 heures avec interdoses de libération immédiate d’environ 1/10 à 1/6 de la dose quotidienne ; prescription sécurisée, 28 jours (7 jours en injectable hors pompe).",
    DOUL, saisie=ordre("Titration en libération immédiate", "Calcul de la dose quotidienne", "Libération prolongée toutes les 12 h", "Interdoses de libération immédiate")))
C(Carte("alg-c-p3b", "135-07", "seuils", "Interdose de morphine", "unique", 3,
    "Interdose de morphine à libération immédiate : fraction de la dose quotidienne ?",
    ["1/10 à 1/6"],
    ["Accès douloureux", "Opioïde"],
    "Calcul",
    "L’interdose représente environ 1/10 à 1/6 de la dose quotidienne de morphine.",
    DOUL, saisie=unique("+1/10 à 1/6", "1/2", "1/50", "Le double")))
C(Carte("alg-c-p3c", "135-07", "medicaments", "Surdosage morphinique", "truefalse", 3,
    "Surdosage en morphine : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Bradypnée", "Antidote"],
    "Antidote",
    "Signes : somnolence puis bradypnée, myosis. Naloxone IV titrée par petits bolus jusqu’à la reprise d’une fréquence respiratoire correcte (sans lever l’analgésie). Nausées et somnolence apparaissent en début de traitement et s’atténuent ; la constipation persiste et se prévient.",
    CSP, saisie=vrai_faux("V Naloxone titrée par petits bolus | Naloxone en un bolus massif", "V Somnolence précède la bradypnée | Bradypnée précède la somnolence", "V Constipation persistante | Constipation transitoire")))
C(Carte("alg-c-p3d", "135-07", "medicaments", "Durée de prescription des opioïdes", "match", 3,
    "Forme de morphine et durée maximale de prescription : appariez.",
    ["Appariement"],
    ["Stupéfiant", "Ordonnance"],
    "Réglementation",
    "Ordonnance sécurisée : morphine orale 28 jours ; formes injectables 7 jours hors pompe (28 jours avec système actif de perfusion) ; fentanyl transdermique 28 jours.",
    CSP, saisie=appariement(("Morphine orale", "28 jours"), ("Injectable hors pompe", "7 jours"), ("Injectable avec pompe", "28 jours avec pompe"))))

# --- couverture 2026-12 (vague 24) ---
C(Carte("alg-n2-neu1", "135-04", "medicaments", "Traitement de la douleur neuropathique", "multiple", 3,
    "Douleur neuropathique : traitements de première ligne ?",
    ["Gabapentine ou prégabaline", "Duloxétine", "Amitriptyline"],
    ["Douleur", "Nerf"],
    "Traitement",
    "Première ligne : gabapentinoïdes (NeuPSIG 2015 place la prégabaline en première ligne ; recommandations françaises plus récentes nuancées), IRSNa (duloxétine), tricycliques ; patchs de lidocaïne ou capsaïcine haute concentration pour les douleurs localisées ; les AINS sont inefficaces. Dépistage par DN4 (≥ 4/10 ; 7 items à l’interrogatoire : brûlure, froid douloureux, décharges électriques…).",
    NEUPSIG, saisie=multiple("+Gabapentine ou prégabaline", "+Duloxétine", "+Amitriptyline", "Ibuprofène au long cours", "Paracétamol en continu")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("alg-q2-spa1", "135-12", "medicaments", "Antispasmodiques", "truefalse", 3,
    "Antispasmodiques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Viscères", "Spasme"],
    "Prescription",
    "Ils complètent les antalgiques dans les douleurs viscérales (colique). Musculotropes (phloroglucinol) : bien tolérés, sans effet atropinique. Anticholinergiques (butylscopolamine) : contre-indiqués en cas de glaucome par fermeture de l’angle et d’obstacle urétroprostatique (adénome prostatique).",
    SFETD, saisie=vrai_faux("V Phloroglucinol sans effet atropinique | Phloroglucinol très atropinique", "V Butylscopolamine : risque si adénome prostatique | Butylscopolamine : indiquée si adénome prostatique", "V Complément des antalgiques | Remplacent les antalgiques")))
C(Carte("alg-q2-al1", "135-13", "complications", "Toxicité des anesthésiques locaux", "order", 3,
    "Toxicité systémique des anesthésiques locaux : ordonnez les signes.",
    ["Ordre"],
    ["Anesthésie", "Surdosage"],
    "Chronologie",
    "Signes neurologiques d’abord (goût métallique, paresthésies péribuccales, acouphènes), puis convulsions, puis signes cardiaques (troubles du rythme, arrêt). Aspiration avant injection, injection lente et respect des doses maximales préviennent la toxicité ; traitement : émulsion lipidique IV.",
    SFAR, saisie=ordre("Goût métallique", "Acouphènes", "Convulsions", "Troubles du rythme")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("alg-r2-drt1", "135-01", "sante-publique", "Droit au soulagement de la douleur", "truefalse", 2,
    "Douleur : obligation de moyens et CLUD, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Loi", "Patient"],
    "Droits",
    "Le Code de la santé publique (loi du 4 mars 2002) reconnaît à toute personne le droit de recevoir des soins visant à soulager sa douleur. Le médecin a une obligation de moyens. Les établissements ont un comité de lutte contre la douleur (CLUD) et la traçabilité de l’évaluation est un indicateur de qualité. La loi Claeys-Leonetti encadre la sédation en fin de vie.",
    CSP, saisie=vrai_faux("V Obligation de moyens | Obligation de résultat", "V Comité de lutte contre la douleur | Pas d’instance dédiée", "V Évaluation tracée dans le dossier | Évaluation orale suffisante")))

# --- couverture 2026-12 (vague 29) ---

# --- couverture 2026-12 (vague 30) ---
C(Carte("alg-x2-nm1", "135-16", "prises-en-charge", "Moyens non médicamenteux antalgiques", "multiple", 2,
    "Moyens non médicamenteux contre la douleur ?",
    ["Neurostimulation transcutanée", "Hypnose", "Kinésithérapie"],
    ["Douleur", "Rééducation"],
    "Moyens",
    "Moyens non médicamenteux : immobilisation en aigu, froid ou chaud, kinésithérapie, neurostimulation transcutanée, hypnose, relaxation, TCC ; ils s’associent aux médicaments, surtout dans la douleur chronique.",
    DOUL, saisie=multiple("+Neurostimulation transcutanée", "+Hypnose", "+Kinésithérapie", "Repos strict prolongé", "Corset porté jour et nuit")))
C(Carte("alg-x2-pla1", "135-18", "mecanismes", "Effet placebo et nocebo", "truefalse", 2,
    "Effet placebo en douleur : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Douleur", "Attente"],
    "Mécanismes",
    "Effet placebo : il accompagne tout traitement actif, lié aux attentes, au conditionnement, à la relation de soin et aux expériences antérieures (opioïdes endogènes). Effet nocebo : une information anxiogène aggrave la douleur et les effets indésirables ressentis.",
    DOUL, saisie=vrai_faux("V Présent avec un traitement actif | Absent avec un traitement actif", "V Nocebo : information anxiogène | Nocebo : information rassurante", "V Relation de soin impliquée | Relation de soin sans influence")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("alg-z2-dn4", "135-04", "signes", "Items du DN4", "multiple", 2,
    "DN4 : items de l’interrogatoire ?",
    ["Froid douloureux", "Décharges électriques", "Brûlure"],
    ["Douleur", "Nerf"],
    "Questionnaire",
    "DN4 : 10 items dont 7 à l’interrogatoire (brûlure, froid douloureux, décharges électriques, fourmillements, picotements, engourdissements, démangeaisons) et 3 à l’examen (hypoesthésie au tact, à la piqûre, allodynie au frottement) ; score ≥ 4/10 évocateur. Les AINS sont inefficaces.",
    NEUPSIG, saisie=multiple("+Froid douloureux", "+Décharges électriques", "+Brûlure", "Douleur à la pression osseuse", "Raideur du matin")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("alg-a3-dose1", "135-13", "seuils", "Lidocaïne : dose maximale", "unique", 3,
    "Lidocaïne sans adrénaline : dose maximale approximative ?",
    ["3 mg/kg"],
    ["Anesthésique", "Toxicité"],
    "Dose",
    "Toxicité systémique des anesthésiques locaux : signes neurologiques d’abord (goût métallique, paresthésies péribuccales, acouphènes, convulsions) puis cardiaques ; l’aspiration avant injection, l’injection lente et le respect des doses maximales (lidocaïne environ 3 mg/kg sans adrénaline) préviennent la toxicité ; traitement : émulsion lipidique IV.",
    SFAR, saisie=unique("+3 mg/kg", "0,3 mg/kg", "30 mg/kg", "10 mg/kg par heure")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("alg-b3-droit1", "135-01", "sante-publique", "Droit au soulagement : traçabilité", "truefalse", 2,
    "Loi et soulagement de la douleur : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Douleur", "Loi"],
    "Droit",
    "Loi du 4 mars 2002 relative aux droits des malades : toute personne a le droit de recevoir des soins visant à soulager sa douleur, prévenue, évaluée, prise en compte et traitée ; obligation de moyens ; CLUD dans les établissements ; la traçabilité de l’évaluation est un indicateur de qualité. La loi Claeys-Leonetti encadre la sédation en fin de vie.",
    CSP, saisie=vrai_faux("V Évaluation tracée | Évaluation orale suffisante", "V Obligation de moyens | Obligation de résultat", "V Sédation encadrée par Claeys-Leonetti | Sédation encadrée par la loi Évin")))
C(Carte("alg-b3-tram1", "135-06", "medicaments", "Tramadol : seuil épileptogène", "multiple", 2,
    "Tramadol : effets indésirables propres à cette molécule ?",
    ["Convulsions", "Syndrome sérotoninergique", "Hypoglycémie"],
    ["Opioïde", "Antalgique"],
    "Effets",
    "Le tramadol est un opioïde faible avec une action inhibitrice de la recapture de la sérotonine et de la noradrénaline : il abaisse le seuil épileptogène (convulsions), expose au syndrome sérotoninergique et à l’hypoglycémie. Codéine : prodrogue (CYP2D6, métaboliseurs ultrarapides à risque, les lents n’ont pas d’effet), contre-indiquée avant 12 ans et après amygdalectomie ou adénoïdectomie avant 18 ans.",
    ANSM, saisie=multiple("+Convulsions", "+Syndrome sérotoninergique", "+Hypoglycémie", "Hyperkaliémie", "Thrombopénie")))
C(Carte("alg-b3-mult1", "135-08", "prises-en-charge", "Analgésie multimodale : principe", "unique", 2,
    "Analgésie multimodale : intérêt d’associer des mécanismes différents ?",
    ["Synergie et épargne morphinique"],
    ["Postopératoire", "Antalgiques"],
    "Intérêt",
    "Analgésie multimodale : associer des antalgiques de mécanismes différents pour une synergie d’action et réduire les doses de chacun, et donc leurs effets indésirables (épargne morphinique) ; elle est la règle en postopératoire (paracétamol, AINS, néfopam, kétamine, anesthésie locorégionale).",
    SFAR, saisie=unique("+Synergie et épargne morphinique", "Remplacer la morphine", "Raccourcir l’anesthésie", "Supprimer la surveillance postopératoire")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("alg-d3-edu1", "135-17", "prises-en-charge", "Opioïdes : éducation", "multiple", 2,
    "Patient sous opioïde fort : messages éducatifs ?",
    ["Laxatif associé", "Signaler une somnolence", "Interdose en cas d’accès douloureux"],
    ["Antalgique", "Éducation"],
    "Messages",
    "Éducation au traitement antalgique : prise à horaires fixes, interdoses en cas d’accès, laxatif systématiquement associé aux opioïdes, prudence pour la conduite, reconnaître somnolence et bradypnée (surdosage), ne pas cumuler plusieurs médicaments contenant du paracétamol, rapporter les médicaments inutilisés à la pharmacie.",
    SFETD, saisie=multiple("+Laxatif associé", "+Signaler une somnolence", "+Interdose en cas d’accès douloureux", "Arrêt brutal dès amélioration", "Doubler la dose sans avis")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("alg-e3-nmed1", "135-16", "prises-en-charge", "Douleur : non médicamenteux", "match", 2,
    "Moyen non médicamenteux et catégorie : appariez.",
    ["Appariement"],
    ["Douleur", "Soins"],
    "Catégories",
    "Prise en charge non médicamenteuse de la douleur : moyens physiques (froid, chaleur, neurostimulation transcutanée TENS, kinésithérapie, activité physique adaptée), psychocorporels (hypnose, relaxation, sophrologie, méditation de pleine conscience), psychothérapies (TCC), éducation thérapeutique.",
    SFETD, saisie=appariement(("TENS", "Physique"), ("Hypnose", "Psychocorporel"), ("TCC", "Psychothérapie"), ("Cryothérapie", "Physique par le froid"))))

# --- couverture 2026-12 (vague 39) ---
C(Carte("alg-g3-neu1", "135-04", "medicaments", "Douleur neuropathique : prégabaline", "multiple", 3,
    "Gabapentinoïdes : précautions d’emploi ?",
    ["Adapter à la fonction rénale", "Titration progressive", "Risque de mésusage"],
    ["Neuropathie", "Médicaments"],
    "Précautions",
    "Gabapentine et prégabaline (douleur neuropathique) : titration progressive, adaptation à la fonction rénale, effets indésirables (somnolence, vertiges, prise de poids, œdèmes), risque de mésusage et de dépendance, dépression respiratoire avec opioïdes ; arrêt progressif.",
    NEUPSIG, saisie=multiple("+Adapter à la fonction rénale", "+Titration progressive", "+Risque de mésusage", "Prise unique hebdomadaire", "Doublement rapide de dose")))
C(Carte("alg-g3-droit1", "135-01", "sante-publique", "Douleur : structures hospitalières", "unique", 2,
    "Établissement de santé : instance chargée de la politique de lutte contre la douleur ?",
    ["CLUD"],
    ["Douleur", "Hôpital"],
    "Instance",
    "Droit au soulagement de la douleur (loi du 4 mars 2002, article L1110-5 du CSP) : douleur prévenue, évaluée, prise en compte et traitée ; dans les établissements : CLUD (comité de lutte contre la douleur), structures douleur chronique (consultations, centres) ; obligation de moyens.",
    CSP, saisie=unique("+CLUD", "CLIN", "CME", "CDU")))
C(Carte("alg-g3-p21", "135-06", "medicaments", "Codéine : métaboliseurs", "unique", 3,
    "Codéine : population à risque de toxicité morphinique ?",
    ["Métaboliseurs ultrarapides du CYP2D6"],
    ["Antalgique", "Pharmacogénétique"],
    "Risque",
    "Codéine : prodrogue transformée en morphine par le CYP2D6 ; métaboliseurs ultrarapides : risque de surdosage morphinique (dépression respiratoire) ; contre-indiquée avant 12 ans, après amygdalectomie chez l’enfant, chez la femme allaitante ; tramadol : convulsions, hypoglycémie, syndrome sérotoninergique.",
    ANSM, saisie=unique("+Métaboliseurs ultrarapides du CYP2D6", "Métaboliseurs lents du CYP2D6", "Patients obèses non diabétiques", "Patients sous inhibiteurs de la pompe à protons")))
C(Carte("alg-g3-mm1", "135-08", "medicaments", "Analgésie multimodale : molécules", "multiple", 2,
    "Analgésie multimodale postopératoire : molécules associables ?",
    ["Paracétamol", "AINS", "Kétamine à faible dose"],
    ["Douleur", "Postopératoire"],
    "Molécules",
    "Analgésie multimodale : association d’antalgiques de mécanismes différents (paracétamol, AINS, néfopam, kétamine à faible dose, lidocaïne IV, gabapentinoïdes, anesthésie locorégionale) pour une synergie et une épargne morphinique (moins de nausées, d’iléus, de sédation).",
    SFAR, saisie=multiple("+Paracétamol", "+AINS", "+Kétamine à faible dose", "Benzodiazépine à forte dose", "Association de deux AINS")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("alg-i3-meopa1", "135-15", "medicaments", "MEOPA : contre-indications", "multiple", 3,
    "Gaz antalgique 50/50 : situations où il est contre-indiqué ?",
    ["Pneumothorax", "Chirurgie ophtalmique récente avec gaz", "Déficit en vitamine B12 non traité"],
    ["Gaz", "Douleur"],
    "MEOPA",
    "MEOPA (50 % protoxyde d’azote, 50 % oxygène) : diffuse dans les cavités gazeuses closes (contre-indiqué en cas de pneumothorax, occlusion, emphysème, chirurgie ophtalmique récente avec gaz, embolie gazeuse), besoin d’oxygène supérieur à 50 %, traumatisme crânien avec troubles de conscience, déficit en vitamine B12 non traité (le protoxyde d’azote inactive la vitamine B12 : risque de sclérose combinée de la moelle).",
    HAS_MEOPA, saisie=multiple("+Pneumothorax", "+Chirurgie ophtalmique récente avec gaz", "+Déficit en vitamine B12 non traité", "Âge inférieur à 4 ans", "Douleur de soins chez l’enfant")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("alg-l3-neu1", "135-04", "prises-en-charge", "Douleur neuropathique : stratégie", "truefalse", 2,
    "DN4 et traitement de première ligne de la douleur neuropathique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nerf", "Brûlure"],
    "Neuropathique",
    "Diagnostic : questionnaire DN4, score ≥ 4/10 (dont 3 items d’examen : hypoesthésie au tact, à la piqûre, allodynie au frottement) ; traitement de première ligne : gabapentinoïdes (prégabaline en première ligne selon NeuPSIG 2015, recommandations françaises plus récentes nuancées), antidépresseurs tricycliques ou IRSN (duloxétine), topiques (lidocaïne, capsaïcine) ; les AINS sont inefficaces ; opioïdes en dernière ligne (dépression respiratoire, mésusage).",
    NEUPSIG, saisie=vrai_faux("V DN4 ≥ 4/10 | DN4 ≥ 8/10", "V Duloxétine en première ligne | Duloxétine contre-indiquée", "F AINS efficaces | AINS inefficaces")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("alg-m3-p2", "135-06", "medicaments", "Antalgiques de palier 2", "truefalse", 2,
    "Tramadol et codéine, pièges de prescription : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Douleur", "Opioïde faible"],
    "Palier 2",
    "Palier 2 : tramadol (opioïde faible avec une action inhibitrice de la recapture de la sérotonine : abaisse le seuil épileptogène, hypoglycémie, hyponatrémie, syndrome sérotoninergique), codéine (métabolisée en morphine par le CYP2D6 : les métaboliseurs ultrarapides sont exposés au surdosage, les lents n’ont pas d’effet ; contre-indiquée avant 12 ans et après amygdalectomie ou adénoïdectomie avant 18 ans), poudre d’opium ; effets indésirables : nausées, constipation, somnolence.",
    ANSM, saisie=vrai_faux("V Tramadol : abaisse le seuil épileptogène | Tramadol : anticonvulsivant", "V Codéine : effet nul chez les métaboliseurs lents | Codéine : effet majoré chez les métaboliseurs lents", "F Codéine autorisée après amygdalectomie chez l’enfant | Codéine contre-indiquée après amygdalectomie chez l’enfant")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("alg-n3-meo1", "135-15", "medicaments", "MEOPA : contre-indications", "multiple", 2,
    "MEOPA : contre-indications ?",
    ["Pneumothorax", "Besoin en oxygène supérieur à 50 %", "Traumatisme crânien avec trouble de conscience", "Occlusion intestinale"],
    ["Gaz", "Antalgie"],
    "Contre-indications",
    "Le MEOPA (50 % protoxyde d’azote, 50 % oxygène) diffuse dans les cavités gazeuses closes : contre-indiqué si pneumothorax, embolie gazeuse, occlusion, accident de plongée, chirurgie oculaire récente avec gaz ; aussi si besoin d’oxygène supérieur à 50 %, traumatisme crânien avec troubles de conscience, HTIC ; le protoxyde d’azote inactive la vitamine B12 (risque de sclérose combinée de la moelle avec atteinte cordonale postérieure en usage récréatif répété).",
    HAS_MEOPA, saisie=multiple("+Pneumothorax", "+Besoin en oxygène supérieur à 50 %", "+Traumatisme crânien avec trouble de conscience", "+Occlusion intestinale", "Âge supérieur à 1 mois", "Douleur de soins chez l’enfant")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("alg-o3-neu1", "135-04", "medicaments", "Douleur neuropathique : stratégie", "match", 2,
    "Associer chaque traitement de la douleur neuropathique à sa place",
    ["Appariement"],
    ["Nerf", "Antalgie"],
    "Stratégie",
    "Diagnostic par le DN4 (dont 3 items d’examen : hypoesthésie au tact, à la piqûre, allodynie au frottement) ; première ligne : antidépresseurs (amitriptyline, duloxétine), gabapentinoïdes (NeuPSIG 2015 place la prégabaline en première ligne ; recommandations françaises plus récentes nuancées) ; capsaïcine haute concentration et lidocaïne emplâtre pour les douleurs localisées ; tramadol, opioïdes forts en dernier recours (dépression respiratoire avec opioïdes, surtout associés aux gabapentinoïdes) ; neurostimulation.",
    NEUPSIG, saisie=appariement(("Duloxétine", "Première ligne"), ("Capsaïcine haute concentration", "Douleur localisée"), ("Opioïdes forts", "Dernier recours"), ("Prégabaline", "Première ligne selon NeuPSIG"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("alg-q3-dn41", "135-04", "scores", "DN4 : items d’examen", "unique", 2,
    "Questionnaire DN4 : nombre d’items relevant de l’examen clinique ?",
    ["3"],
    ["Douleur", "Neurologie"],
    "DN4",
    "DN4 : 10 items, dont 7 d’interrogatoire (brûlure, froid douloureux, décharges électriques, fourmillements, picotements, engourdissement, démangeaisons) et 3 items d’examen (hypoesthésie au tact, hypoesthésie à la piqûre, allodynie au frottement) ; douleur neuropathique probable si score ≥ 4/10 ; traitements : gabapentinoïdes, antidépresseurs (duloxétine, amitriptyline), topiques ; recommandations françaises plus récentes nuancées ; prudence avec les opioïdes (dépression respiratoire).",
    DOUL, saisie=unique("+3", "7", "10", "4")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("alg-r3-dn4e1", "135-04", "signes", "DN4 : items d’examen", "multiple", 2,
    "Questionnaire DN4 : signes recherchés à l’examen clinique ?",
    ["Hypoesthésie au tact", "Hypoesthésie à la piqûre", "Allodynie au frottement"],
    ["Neuropathie", "Examen"],
    "DN4",
    "DN4 : 10 items, 7 d’interrogatoire (brûlure, froid douloureux, décharges électriques, fourmillements, picotements, engourdissement, démangeaisons) et 3 d’examen (hypoesthésie au tact, hypoesthésie à la piqûre, allodynie au frottement) ; douleur neuropathique probable si score ≥ 4/10 ; traitements de première ligne : gabapentinoïdes, antidépresseurs (dépression respiratoire avec opioïdes associés).",
    SFETD, saisie=multiple("+Hypoesthésie au tact", "+Hypoesthésie à la piqûre", "+Allodynie au frottement", "Réflexes ostéotendineux vifs", "Amyotrophie")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("alg-t3-sdc1", "135-01", "sante-publique", "Douleur chronique : recours", "unique", 2,
    "Douleur chronique rebelle : structure spécialisée de recours ?",
    ["Centre pluridisciplinaire labellisé (SDC)"],
    ["Douleur", "Recours"],
    "Structure",
    "Droit à être soulagé de sa douleur (code de la santé publique) : obligation de moyens ; CLUD dans les établissements ; la traçabilité de l’évaluation est un indicateur de qualité ; structures douleur chronique (consultations et centres labellisés, 2016) pour les douleurs rebelles.",
    SFETD, saisie=unique("+Centre pluridisciplinaire labellisé (SDC)", "Structure d’hospitalisation à domicile", "Service d’urgence", "Centre antipoison et de toxicovigilance")))
C(Carte("alg-t3-cod1", "135-06", "medicaments", "Codéine : contre-indication", "unique", 2,
    "Codéine : contre-indication chez l’enfant ?",
    ["Après amygdalectomie avant 18 ans"],
    ["Enfant", "Opioïde"],
    "Contre-indication",
    "Antalgiques de palier 2 : codéine (contre-indiquée avant 12 ans et après amygdalectomie ou adénoïdectomie avant 18 ans, métaboliseurs ultrarapides), tramadol (opioïde faible avec une action inhibitrice de la recapture de la sérotonine et de la noradrénaline : syndrome sérotoninergique, convulsions, hypoglycémie) ; effets indésirables opioïdes ; ANSM 2020 (tramadol : prescription limitée).",
    ANSM, saisie=unique("+Après amygdalectomie avant 18 ans", "Amygdalite sans opération", "Fièvre isolée", "Asthme léger")))
C(Carte("alg-t3-nal1", "135-07", "complications", "Naloxone : risque après réveil", "unique", 2,
    "Surdosage morphinique traité par naloxone : risque après la reprise respiratoire ?",
    ["Nouvelle bradypnée"],
    ["Morphine", "Antidote"],
    "Risque",
    "Palier 3 : la somnolence apparaît en début de traitement et précède la dépression respiratoire ; surdosage : naloxone IV titrée par petits bolus jusqu’à la reprise d’une fréquence respiratoire correcte, puis relais en perfusion et surveillance, car sa durée d’action courte expose à une récidive de la dépression respiratoire.",
    ANSM, saisie=unique("+Nouvelle bradypnée", "Hypertension artérielle maligne retardée", "Allergie croisée", "Syndrome sérotoninergique")))
C(Carte("alg-t3-lido1", "135-08", "medicaments", "Multimodale : adjuvant IV", "unique", 2,
    "Analgésie multimodale postopératoire : adjuvant intraveineux possible ?",
    ["Lidocaïne IV"],
    ["Chirurgie", "Douleur"],
    "Adjuvant",
    "Analgésie multimodale : associer des antalgiques de mécanismes différents (paracétamol, AINS, néfopam, kétamine, lidocaïne IV, anesthésie locorégionale) pour réduire les doses de chacun et donc leurs effets indésirables (épargne morphinique) ; elle est la règle en postopératoire.",
    SFAR, saisie=unique("+Lidocaïne IV", "Halopéridol", "Furosémide", "Digoxine intraveineuse")))
C(Carte("alg-t3-al1", "135-13", "prises-en-charge", "Anesthésiques locaux : prévention", "multiple", 2,
    "Anesthésiques locaux : mesures prévenant la toxicité systémique ?",
    ["Respect des doses maximales", "Test d’aspiration avant injection", "Injection lente fractionnée"],
    ["Anesthésie", "Toxicité"],
    "Prévention",
    "Toxicité systémique des anesthésiques locaux : signes neurologiques d’abord (goût métallique, paresthésies péribuccales, acouphènes, convulsions) puis cardiaques (troubles du rythme, arrêt) ; le test d’aspiration, l’injection lente fractionnée et le respect des doses maximales préviennent la toxicité systémique ; traitement : émulsion lipidique.",
    SFAR, saisie=multiple("+Respect des doses maximales", "+Test d’aspiration avant injection", "+Injection lente fractionnée", "Injection rapide en bolus unique", "Association systématique de morphine")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-135-01", "135-02", "scores", "Évaluation de la douleur", "unique", 5,
    "Seuil de l’échelle numérique imposant un traitement antalgique rapide ?",
    ["> 3/10"],
    ["Douleur modérée", "Objectif de soulagement"],
    "Repère",
    "0-3 faible ; 4-6 modérée ; 7-10 intense ; l’objectif est ≤ 3.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+> 3/10", "> 0/10", "> 7/10", "10/10")))
C(Carte("v70-135-02", "135-02", "scores", "Évaluation de la douleur", "unique", 5,
    "Grille d’hétéroévaluation d’une douleur chronique du sujet âgé dément ?",
    ["Doloplus"],
    ["Dix items sur 30", "Comportement"],
    "Repère",
    "Algoplus pour l’aigu, Doloplus ou ECPA pour le chronique chez le non-communicant.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+Doloplus", "DN4", "Glasgow", "EVENDOL")))
C(Carte("v70-135-03", "135-03", "medicaments", "Antalgiques", "unique", 5,
    "Morphine : effet indésirable qui ne s’atténue pas avec le temps ?",
    ["Constipation"],
    ["Laxatif systématique", "Pas de tolérance"],
    "Pharmacologie",
    "Nausées et somnolence cèdent en quelques jours ; la constipation persiste : laxatif d’emblée.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+Constipation", "Nausées", "Somnolence", "Vertiges")))
C(Carte("v70-135-04", "135-12", "medicaments", "Antispasmodiques", "unique", 5,
    "Colique néphrétique : le phloroglucinol remplace-t-il l’AINS ?",
    ["Non, efficacité non démontrée"],
    ["Kétoprofène", "Traitement de référence"],
    "Principe",
    "L’AINS est le traitement de référence ; l’antispasmodique n’a pas montré de bénéfice.",
    ("ANSM · Médicaments antalgiques et sécurité", "https://ansm.sante.fr"), saisie=unique("+Non, efficacité non démontrée", "Non, toxique pour le rein", "Oui, en IV", "Oui, à forte dose")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-135-05", "135-03", "prises-en-charge", "Douleur", "unique", 4,
    "Douleur par excès de nociception : quel dérivé associer pour l’inflammation ?",
    ["AINS"],
    ["Antalgie multimodale", "Rein et estomac"],
    "Prise en charge",
    "AINS : composante inflammatoire, durée courte.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+AINS", "Gabapentine", "Amitriptyline", "Kétamine")))
C(Carte("v70-135-06", "135-03", "prises-en-charge", "Douleur", "unique", 4,
    "Morphine orale remplacée par la voie sous-cutanée : quel calcul de dose ?",
    ["Diviser par 2"],
    ["Équianalgésie", "IV : diviser par 3"],
    "Prise en charge",
    "Oral → SC : ÷2 ; oral → IV : ÷3.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+Diviser par 2", "Multiplier par 3", "Garder la même dose", "Diviser par 10")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-135-07", "135-02", "seuils", "Antalgiques", "unique", 5,
    "Antalgique jugé efficace : quelle baisse minimale de la douleur ?",
    ["30 %"],
    ["Même échelle", "Fonction améliorée"],
    "Proportion",
    "Au moins 30 % dans la douleur chronique, avec meilleure activité et sommeil.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+30 %", "5 %", "90 %", "100 %")))
C(Carte("v70-135-08", "135-08", "medicaments", "Analgésie multimodale", "unique", 7,
    "Dexaméthasone à l’induction : quel bénéfice en plus de l’analgésie ?",
    ["Moins de vomissements"],
    ["Dose unique", "Prévention"],
    "Traitement",
    "Elle prolonge aussi les blocs nerveux ; surveiller la glycémie du diabétique.",
    ("SFAR · Anesthésiques locaux et toxicité systémique", "https://sfar.org"), saisie=unique("+Moins de vomissements", "Moins d’hyperglycémie", "Réveil plus rapide", "Coagulation meilleure")))
C(Carte("v70-135-09", "135-12", "medicaments", "Antispasmodiques", "unique", 5,
    "Râles agoniques en fin de vie : quel antispasmodique réduit les sécrétions ?",
    ["Scopolamine"],
    ["Effet anticholinergique", "Patch ou sous-cutané"],
    "Traitement",
    "Elle limite les sécrétions nouvelles ; arrêter l’hydratation excessive.",
    ("ANSM · Médicaments antalgiques et sécurité", "https://ansm.sante.fr"), saisie=unique("+Scopolamine", "Phloroglucinol", "Trimébutine", "Mébévérine")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-135-10", "135-03", "medicaments", "Douleur nociceptive", "unique", 6,
    "Codéine sans effet chez certains : quelle enzyme est déficiente ?",
    ["CYP2D6"],
    ["Transformation en morphine", "Métaboliseurs lents"],
    "Biologie",
    "Les métaboliseurs ultrarapides risquent un surdosage.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+CYP2D6", "CYP3A4", "G6PD", "Thiopurine méthyltransférase")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-135-11", "135-01", "methodologie", "Douleur", "unique", 6,
    "Personne en fin de vie : quelle loi ouvre la sédation profonde jusqu’au décès ?",
    ["Claeys-Leonetti"],
    ["2 février 2016", "Souffrance réfractaire"],
    "Cadre légal",
    "Décision collégiale, tracée au dossier.",
    ("Code de la santé publique, art. L1110-5 · Légifrance", "https://www.legifrance.gouv.fr"), saisie=unique("+Claeys-Leonetti", "Veil", "Évin", "Huriet-Sérusclat")))
C(Carte("v70-135-12", "135-02", "signes", "Douleur", "unique", 6,
    "Échelle verbale simple de la douleur : que fait le patient ?",
    ["Il choisit un mot"],
    ["De « absente » à « extrême »", "Cinq niveaux"],
    "Évaluation",
    "Utile si les chiffres sont mal compris.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+Il choisit un mot", "Il place un curseur", "Il colorie un corps", "Il donne une note sur 100")))
C(Carte("v70-135-13", "135-03", "medicaments", "Douleur", "unique", 7,
    "Morphine LP 30 mg matin et soir : quelle interdose ?",
    ["10 mg"],
    ["Un dixième à un sixième de la dose du jour", "Libération immédiate"],
    "Quantité",
    "Toutes les 4 heures au besoin, puis réajuster le fond.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+10 mg", "2 mg", "30 mg", "60 mg")))
C(Carte("v70-135-14", "135-06", "medicaments", "Douleur", "unique", 7,
    "Tramadol : durée maximale d’une ordonnance en France ?",
    ["12 semaines"],
    ["Risque de dépendance", "Arrêté de 2020"],
    "Repère",
    "Depuis mars 2025 : ordonnance sécurisée, comme la codéine.",
    ("ANSM · Médicaments antalgiques et sécurité", "https://ansm.sante.fr"), saisie=unique("+12 semaines", "7 jours", "12 mois", "1 an renouvelable")))
C(Carte("v70-135-15", "135-08", "medicaments", "Douleur", "unique", 7,
    "Kétamine à faible dose au bloc : quel récepteur bloque-t-elle ?",
    ["NMDA"],
    ["Antihyperalgésique", "Moins de douleur chronique"],
    "Traitement",
    "Utile chez le patient déjà sous opioïdes.",
    ("SFAR · Anesthésiques locaux et toxicité systémique", "https://sfar.org"), saisie=unique("+NMDA", "Mu", "GABA-A", "5-HT3")))
C(Carte("v70-135-16", "135-12", "medicaments", "Douleur", "unique", 7,
    "Spasmes viscéraux de l’occlusion maligne : quel antisécrétoire ajouter ?",
    ["Octréotide"],
    ["Soins palliatifs", "Voie sous-cutanée"],
    "Traitement",
    "Alternative : butylscopolamine.",
    ("ANSM · Médicaments antalgiques et sécurité", "https://ansm.sante.fr"), saisie=unique("+Octréotide", "Oméprazole seul", "Lopéramide", "Sucralfate")))
C(Carte("v70-135-17", "135-13", "medicaments", "Douleur", "unique", 6,
    "Crème lidocaïne-prilocaïne : quel risque chez le nouveau-né ?",
    ["Méthémoglobinémie"],
    ["Respecter dose et surface", "Cyanose grise"],
    "Traitement",
    "Antidote : bleu de méthylène.",
    ("SFAR · Anesthésiques locaux et toxicité systémique", "https://sfar.org"), saisie=unique("+Méthémoglobinémie", "Agranulocytose", "Surdité", "Hypoglycémie")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-135-18", "135-09", "medicaments", "Antalgiques", "unique", 7,
    "Douleur neuropathique : quel tricyclique d’abord ?",
    ["Amitriptyline"],
    ["10 à 25 mg le soir", "ECG chez l’âgé"],
    "Traitement",
    "Ou duloxétine, gabapentine.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+Amitriptyline", "Imipramine forte dose", "Moclobémide", "Trazodone")))
C(Carte("v70-135-19", "135-16", "sante-publique", "Antalgiques", "unique", 7,
    "Neurostimulation transcutanée : quel mécanisme ?",
    ["Contrôle de la porte"],
    ["Fibres tactiles A-bêta", "Corne postérieure"],
    "Santé publique",
    "Pacemaker : prudence.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+Contrôle de la porte", "Échauffement profond", "Placebo seul", "Paralysie musculaire")))
C(Carte("v71-135-01", "135-01", "sante-publique", "Loi et douleur", "unique", 5,
    "Quelle loi oblige à évaluer et à traiter toute douleur ?",
    ["Loi du 4 mars 2002"],
    ["Loi Kouchner", "Information, dossier"],
    "Loi",
    "Le texte figure dans le Code de la santé publique (article L. 1110-5).",
    ("Code de la santé publique, art. L1110-5 · Légifrance", "https://www.legifrance.gouv.fr"), saisie=unique("+Loi du 4 mars 2002", "Loi du 22 avril 2005", "Loi du 5 juillet 2011", "Loi du 17 janvier 1975")))
C(Carte("v71-135-02", "135-01", "sante-publique", "Comité de la douleur", "unique", 4,
    "Quel comité de l’hôpital organise la lutte contre la douleur ?",
    ["CLUD"],
    ["Protocoles, formation", "Tous les métiers"],
    "Comité",
    "Le CLIN s’occupe des infections, le CLAN de la nutrition.",
    ("Code de la santé publique, art. L1110-5 · Légifrance", "https://www.legifrance.gouv.fr"), saisie=unique("+CLUD", "CLIN", "CLAN", "CME")))
C(Carte("v71-135-03", "135-02", "scores", "Dix comportements", "unique", 5,
    "Quelle échelle de douleur observe dix items chez le sujet âgé dément ?",
    ["Doloplus"],
    ["Douleur chronique", "Positif dès 5 sur 30"],
    "Échelle",
    "Algoplus sert plutôt pour la douleur aiguë.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+Doloplus", "DN4", "EVENDOL", "QDSA")))
C(Carte("v71-135-04", "135-02", "scores", "Mots plutôt que chiffres", "unique", 2,
    "Que choisit le patient sur une échelle verbale simple ?",
    ["Un mot"],
    ["Absente, faible, modérée, intense", "Sujet âgé"],
    "Réponse",
    "Elle dépanne quand l’échelle numérique est mal comprise.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+Un mot", "Un chiffre", "Un visage", "Une durée")))
C(Carte("v71-135-05", "135-02", "seuils", "Baisse qui compte", "unique", 5,
    "Quelle baisse d’intensité fait juger un antalgique utile ?",
    ["30 %"],
    ["De 7 à 5 environ", "Sommeil, activité"],
    "Baisse",
    "Une baisse de moitié est un bon résultat dans la douleur chronique.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+30 %", "3 %", "8 %", "95 %")))
C(Carte("v71-135-06", "135-02", "seuils", "Quand traiter vite", "unique", 3,
    "Douleur en fin de vie : à partir de quelle note agir sans attendre ?",
    ["> 3/10"],
    ["Échelle numérique", "Réévaluer après 30 à 60 minutes"],
    "Note",
    "On vise une douleur acceptable pour le patient.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+> 3/10", "> 1/10", "> 6/10", "> 8/10")))
C(Carte("v71-135-07", "135-02", "signes", "Pas de chiffre, une phrase", "unique", 2,
    "Comment répond un malade à l’EVS pour décrire sa douleur ?",
    ["Il choisit un mot"],
    ["Absente, faible, modérée, intense", "Alternative à l’EN"],
    "Réponse",
    "Elle convient aux patients gênés par les chiffres.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+Il choisit un mot", "Il déplace un curseur", "Il donne une note sur dix", "Il montre un visage dessiné")))
C(Carte("v71-135-08", "135-06", "medicaments", "Une ordonnance qui expire", "unique", 4,
    "Combien de temps une prescription de tramadol peut-elle couvrir au plus ?",
    ["12 semaines"],
    ["Risque de dépendance", "Ordonnance sécurisée"],
    "Durée",
    "Au-delà, une nouvelle ordonnance est nécessaire.",
    ("ANSM · Médicaments antalgiques et sécurité", "https://ansm.sante.fr"), saisie=unique("+12 semaines", "28 jours", "7 jours", "12 mois, comme un traitement chronique")))
C(Carte("v71-135-09", "135-06", "medicaments", "Une amygdale en moins", "unique", 4,
    "Dans quelle situation la codéine est-elle proscrite chez l’adolescent ?",
    ["Après amygdalectomie avant 18 ans"],
    ["Métaboliseur ultrarapide CYP2D6", "Dépression respiratoire"],
    "Situation",
    "Des décès ont été décrits en cas d’apnées du sommeil.",
    ("ANSM · Médicaments antalgiques et sécurité", "https://ansm.sante.fr"), saisie=unique("+Après amygdalectomie avant 18 ans", "Fracture du poignet", "Règles douloureuses", "Migraine avec aura avant 16 ans")))
C(Carte("v71-135-10", "135-05", "seuils", "Pas plus de quatre", "unique", 1,
    "Paracétamol : plafond quotidien d’un adulte en bonne santé ?",
    ["4 g par jour"],
    ["3 g en automédication", "Moins si dénutri"],
    "Plafond",
    "On descend à 3 g ou moins chez le sujet fragile.",
    ("ANSM · Médicaments antalgiques et sécurité", "https://ansm.sante.fr"), saisie=unique("+4 g par jour", "10 g par jour", "8 g par jour", "500 mg par jour")))
C(Carte("v71-135-11", "135-05", "prises-en-charge", "Peu et pas longtemps", "unique", 1,
    "Ibuprofène pour une entorse : quel principe de prescription ?",
    ["Dose minimale, durée la plus courte"],
    ["Rein", "Estomac"],
    "Principe",
    "Un seul AINS à la fois.",
    ("ANSM · Médicaments antalgiques et sécurité", "https://ansm.sante.fr"), saisie=unique("+Dose minimale, durée la plus courte", "Forte dose, durée illimitée", "Dose croissante, trois mois", "Prise à jeun, dose unique mensuelle")))
C(Carte("v71-135-12", "135-05", "medicaments", "Un comprimé, puis on attend", "unique", 1,
    "Paracétamol pour une grippe à 30 ans : quelle prescription écrire ?",
    ["1 g toutes les 6 heures"],
    ["Intervalle de 4 heures au moins", "Quatre prises"],
    "Posologie",
    "Un intervalle de quatre heures reste le minimum.",
    ("ANSM · Médicaments antalgiques et sécurité", "https://ansm.sante.fr"), saisie=unique("+1 g toutes les 6 heures", "1 g toutes les 2 heures", "3 g en une prise", "100 mg toutes les 12 heures")))
C(Carte("v71-135-13", "135-03", "medicaments", "Titrer jusqu’au soulagement", "unique", 1,
    "Fracture ouverte, EN à 9 : quelle stratégie antalgique ?",
    ["Opioïde fort en titration"],
    ["Bolus répétés", "Sédation et respiration surveillées"],
    "Stratégie",
    "On surveille sédation et fréquence respiratoire.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+Opioïde fort en titration", "Paracétamol seul", "Antidépresseur à faible dose", "Anti-inflammatoire en gel")))
C(Carte("v71-135-14", "135-03", "complications", "Pas d’accoutumance ici", "unique", 1,
    "Opioïde au long cours : quel effet impose un laxatif d’emblée ?",
    ["Constipation"],
    ["Pas de tolérance", "Récepteurs intestinaux"],
    "Effet",
    "Nausées et somnolence s’estompent, pas elle.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+Constipation", "Prurit", "Somnolence", "Nausées")))
C(Carte("v71-135-15", "135-03", "medicaments", "Coup de pouce contre l’inflammation", "unique", 1,
    "Douleur osseuse ou articulaire : quelle classe ajouter aux antalgiques ?",
    ["AINS"],
    ["Rein, estomac, cœur", "Durée courte"],
    "Classe",
    "Rein, estomac et cœur limitent son usage.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+AINS", "Triptan", "Gabapentinoïde", "Benzodiazépine")))
C(Carte("v71-135-16", "135-03", "medicaments", "Bouche impossible", "unique", 2,
    "Quel rapport applique-t-on quand un malade ne peut plus avaler sa morphine ?",
    ["Diviser par 2"],
    ["Biodisponibilité orale faible", "Voie IV : par 3"],
    "Calcul",
    "La voie intraveineuse demande de diviser par trois.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+Diviser par 2", "Multiplier par 3", "Garder la même dose", "Diviser par 10")))
C(Carte("v71-135-17", "135-03", "mecanismes", "Métaboliseur lent", "unique", 2,
    "Métaboliseur lent : quelle enzyme n’active pas la codéine ?",
    ["CYP2D6"],
    ["Pas de morphine formée", "Ultrarapide : surdosage"],
    "Enzyme",
    "Chez les ultrarapides, le risque est le surdosage.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+CYP2D6", "CYP3A5", "UGT1A1", "TPMT")))
C(Carte("v71-135-18", "135-10", "sante-publique", "Une ordonnance infalsifiable", "unique", 1,
    "Prégabaline : pourquoi le pharmacien refuse-t-il une simple feuille à en-tête ?",
    ["Sécurisée"],
    ["Six mois au maximum", "Mésusage"],
    "Ordonnance",
    "La prescription est limitée à six mois.",
    ("ANSM · Médicaments antalgiques et sécurité", "https://ansm.sante.fr"), saisie=unique("+Sécurisée", "Bizone", "Renouvelable un an", "Réservée à l’hôpital")))
C(Carte("v71-135-19", "135-07", "medicaments", "Une dose de sécurité", "unique", 2,
    "Passer de morphine à oxycodone : comment corriger la dose calculée ?",
    ["Réduire de 25 à 50 %"],
    ["Tolérance croisée incomplète", "Interdoses prévues"],
    "Ajustement",
    "La tolérance croisée est incomplète.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+Réduire de 25 à 50 %", "Doubler", "Garder sans changement", "Augmenter de 80 %")))
C(Carte("v71-135-20", "135-07", "seuils", "Le dixième au moins", "unique", 1,
    "120 mg de morphine LP par jour : quelle fraction pour chaque dose de secours ?",
    ["1/10 à 1/6"],
    ["Libération immédiate", "Une heure d’intervalle"],
    "Fraction",
    "Au-delà de quatre par jour, on augmente le fond.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+1/10 à 1/6", "1/2", "1/50 à 1/30", "1/3 à 1/2")))
C(Carte("v71-135-21", "135-07", "complications", "Un antidote trop bref", "unique", 2,
    "Naloxone en bolus unique, patient réveillé : pourquoi le surveiller des heures ?",
    ["Récidive de la dépression respiratoire"],
    ["Demi-vie plus courte que celle de la morphine", "Perfusion continue"],
    "Risque",
    "Un relais en perfusion continue est souvent nécessaire.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+Récidive de la dépression respiratoire", "Allergie tardive", "Hépatite cytolytique à la naloxone", "Hypertension portale")))
C(Carte("v71-135-22", "135-08", "mecanismes", "Trois fois peu", "unique", 1,
    "Paracétamol, AINS et bloc nerveux réunis : quelle logique ?",
    ["Associer des mécanismes différents"],
    ["Épargne morphinique", "Moins de nausées"],
    "Logique",
    "Le besoin de morphine diminue.",
    ("SFAR · Anesthésiques locaux et toxicité systémique", "https://sfar.org"), saisie=unique("+Associer des mécanismes différents", "Doubler les doses d’une même classe", "Retarder la prise orale", "Réduire les coûts")))
C(Carte("v71-135-23", "135-08", "prises-en-charge", "Un bloc bien placé", "unique", 1,
    "Prothèse de genou : quelle technique épargne la morphine en plus des comprimés ?",
    ["Anesthésie locorégionale"],
    ["Bloc du canal des adducteurs", "Lever précoce"],
    "Technique",
    "Elle facilite le lever précoce.",
    ("SFAR · Anesthésiques locaux et toxicité systémique", "https://sfar.org"), saisie=unique("+Anesthésie locorégionale", "Anesthésie générale prolongée", "Hypnose seule", "Cryothérapie")))
C(Carte("v71-135-24", "135-08", "medicaments", "Dans la veine cette fois", "unique", 3,
    "Chirurgie colique : quel anesthésique local passe en perfusion contre la douleur ?",
    ["Lidocaïne IV"],
    ["Reprise du transit plus rapide", "Monitorage du rythme"],
    "Produit",
    "Elle accélère la reprise du transit.",
    ("SFAR · Anesthésiques locaux et toxicité systémique", "https://sfar.org"), saisie=unique("+Lidocaïne IV", "Bupivacaïne IV", "Ropivacaïne IV", "Procaïne orale")))
C(Carte("v71-135-25", "135-08", "medicaments", "Deux bénéfices en un", "unique", 2,
    "Corticoïde en dose unique au bloc : quel bénéfice hors antalgie ?",
    ["Moins de vomissements"],
    ["Score d’Apfel", "Glycémie à surveiller"],
    "Bénéfice",
    "Le score d’Apfel aide à le décider.",
    ("SFAR · Anesthésiques locaux et toxicité systémique", "https://sfar.org"), saisie=unique("+Moins de vomissements", "Glycémie abaissée au réveil", "Cicatrisation plus rapide", "Moins de sang perdu")))
C(Carte("v71-135-26", "135-08", "mecanismes", "Contre la sensibilisation", "unique", 2,
    "Hyperalgésie due aux opioïdes : quel récepteur la kétamine freine-t-elle ?",
    ["NMDA"],
    ["Récepteur du glutamate", "Faibles doses"],
    "Récepteur",
    "C’est un récepteur du glutamate.",
    ("SFAR · Anesthésiques locaux et toxicité systémique", "https://sfar.org"), saisie=unique("+NMDA", "GABA-A", "Mu", "5-HT3")))
C(Carte("v71-135-27", "135-12", "medicaments", "Un grand classique", "unique", 1,
    "Douleurs de règles ou de colon irritable : quel musculotrope prescrit-on le plus ?",
    ["Phloroglucinol"],
    ["Sans effet atropinique", "Lyophilisat"],
    "Molécule",
    "Il n’a pas d’effet atropinique.",
    ("ANSM · Médicaments antalgiques et sécurité", "https://ansm.sante.fr"), saisie=unique("+Phloroglucinol", "Butylscopolamine injectable", "Tiémonium", "Oxybutynine")))
C(Carte("v71-135-28", "135-12", "medicaments", "Bouche sèche", "unique", 2,
    "Bouche sèche et vision floue après un traitement de colique : quelle catégorie ?",
    ["Antispasmodique anticholinergique"],
    ["Pupille dilatée", "Constipation"],
    "Catégorie",
    "Il dilate aussi la pupille.",
    ("ANSM · Médicaments antalgiques et sécurité", "https://ansm.sante.fr"), saisie=unique("+Antispasmodique anticholinergique", "Antispasmodique musculotrope", "Antalgique de palier 1", "Anti-inflammatoire")))
C(Carte("v71-135-29", "135-12", "complications", "Une vessie qui se bloque", "unique", 1,
    "Adénome de prostate et scopolamine : quel accident redouter ?",
    ["Rétention urinaire"],
    ["Globe vésical", "Détrusor relâché"],
    "Accident",
    "Le détrusor se relâche.",
    ("ANSM · Médicaments antalgiques et sécurité", "https://ansm.sante.fr"), saisie=unique("+Rétention urinaire", "Colique néphrétique fébrile", "Hématurie", "Incontinence d’effort")))
C(Carte("v71-135-30", "135-12", "medicaments", "Un réflexe à revoir", "unique", 2,
    "Calcul urétéral douloureux : un antispasmodique suffit-il à soulager ?",
    ["Non, efficacité non démontrée"],
    ["AINS d’abord", "Morphine en relais"],
    "Réponse",
    "Les AINS gardent la première place.",
    ("ANSM · Médicaments antalgiques et sécurité", "https://ansm.sante.fr"), saisie=unique("+Non, efficacité non démontrée", "Oui, en première intention", "Non, il bloque le calcul", "Oui, par voie rectale")))
C(Carte("v71-135-31", "135-12", "medicaments", "Un patch derrière l’oreille", "unique", 2,
    "Encombrement des derniers jours : quel anticholinergique assèche les voies aériennes ?",
    ["Scopolamine"],
    ["Voie sous-cutanée ou patch", "Râles entendus par les proches"],
    "Molécule",
    "Elle existe en patch contre le mal des transports.",
    ("ANSM · Médicaments antalgiques et sécurité", "https://ansm.sante.fr"), saisie=unique("+Scopolamine", "Ipratropium nébulisé", "Midazolam", "Acétylcystéine")))
C(Carte("v71-135-32", "135-12", "medicaments", "Tarir à la source", "unique", 3,
    "Carcinose et vomissements : quel analogue de la somatostatine réduit les sécrétions digestives ?",
    ["Octréotide"],
    ["Voie sous-cutanée", "Éviter la sonde nasogastrique"],
    "Molécule",
    "Elle peut éviter une sonde nasogastrique.",
    ("ANSM · Médicaments antalgiques et sécurité", "https://ansm.sante.fr"), saisie=unique("+Octréotide", "Métoclopramide à forte dose", "Lopéramide", "Oméprazole")))
C(Carte("v71-135-33", "135-16", "mecanismes", "Fermer la porte", "unique", 2,
    "Électrodes sur la peau d’une zone douloureuse : quelle théorie explique le soulagement ?",
    ["Contrôle de la porte"],
    ["Grosses fibres Aβ", "Corne postérieure de la moelle"],
    "Mécanisme",
    "Les grosses fibres Aβ freinent le message de la douleur.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+Contrôle de la porte", "Effet placebo pur", "Sommation temporelle", "Blocage des canaux sodiques")))
C(Carte("v71-135-34", "135-04", "scores", "Les doigts et le pinceau", "unique", 2,
    "Hypoesthésie au tact, à la piqûre, frottement douloureux : combien de points examine-t-on au DN4 ?",
    ["3"],
    ["Sept autres à l’interrogatoire", "Positif dès quatre points"],
    "Nombre d’items",
    "Les sept autres viennent de l’interrogatoire.",
    ("SFETD 2020 · Recommandations douleur neuropathique", "https://doi.org/10.1016/j.douler.2020.04.003"), saisie=unique("+3", "1", "7", "10")))
C(Carte("v71-135-35", "135-14", "medicaments", "Endormir la hanche", "unique", 2,
    "Femme de 91 ans, hanche cassée, confuse à la morphine : quelle technique antalgique proposer ?",
    ["Bloc iliofascial"],
    ["Anesthésique local sous l’aine", "Épargne morphinique"],
    "Technique",
    "Il réduit le besoin de morphine et la confusion.",
    ("SFAR · Anesthésiques locaux et toxicité systémique", "https://sfar.org"), saisie=unique("+Bloc iliofascial", "Rachianesthésie prolongée d’une semaine", "Patch de fentanyl", "Hypnose seule")))
C(Carte("v71-135-36", "135-18", "mecanismes", "Bloquer l’attente", "unique", 3,
    "Sucre présenté comme antalgique, il soulage : quelle molécule réduit cet effet ?",
    ["Naloxone"],
    ["Endorphines en jeu", "Antagoniste opioïde"],
    "Molécule",
    "Elle bloque les récepteurs des endorphines.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+Naloxone", "Caféine", "Flumazénil", "Atropine")))
C(Carte("v71-135-37", "135-18", "mecanismes", "La notice qui rend malade", "unique", 2,
    "Il lit « nausées fréquentes », il vomit dès la première gélule de lactose : quel phénomène ?",
    ["Effet nocebo"],
    ["Attente négative", "Mots du prescripteur"],
    "Phénomène",
    "Les mots du prescripteur y contribuent.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+Effet nocebo", "Allergie vraie", "Surdosage", "Effet rebond")))
C(Carte("v71-135-38", "135-09", "medicaments", "Vingt-cinq milligrammes le soir", "unique", 2,
    "Polyneuropathie diabétique brûlante, sommeil haché : quel tricyclique débuter à petite dose ?",
    ["Amitriptyline"],
    ["ECG après 65 ans", "Bouche sèche, constipation"],
    "Molécule",
    "Elle donne bouche sèche et constipation.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+Amitriptyline", "Fluoxétine", "Clomipramine à forte dose", "Miansérine")))
C(Carte("v71-135-39", "135-17", "prises-en-charge", "Dormir trop, un signal", "unique", 2,
    "Éducation au traitement antalgique : quel symptôme est une alerte ?",
    ["La somnolence"],
    ["Surdosage", "Fréquence respiratoire"],
    "Symptôme",
    "Elle précède la dépression respiratoire.",
    ("SFETD 2020 · Recommandations douleur neuropathique", "https://doi.org/10.1016/j.douler.2020.04.003"), saisie=unique("+La somnolence", "La constipation", "La bouche sèche", "La sueur légère")))
C(Carte("v71-135-40", "135-17", "prises-en-charge", "Deux boîtes, un seul produit", "unique", 1,
    "Éducation au traitement antalgique : quelle erreur banale abîme le foie ?",
    ["Le double paracétamol"],
    ["Dafalgan et codoliprane", "4 g par jour"],
    "Erreur",
    "On évite aussi l’alcool.",
    ("SFETD 2020 · Recommandations douleur neuropathique", "https://doi.org/10.1016/j.douler.2020.04.003"), saisie=unique("+Le double paracétamol", "Le jeûne nocturne", "Le repas tardif", "Le café du matin")))
C(Carte("v71-135-41", "135-01", "sante-publique", "Écrit dans le Code", "unique", 2,
    "Où figure le droit d’être soulagé de sa douleur ?",
    ["Code de la santé publique"],
    ["Loi de 2002", "Article L.1110-5"],
    "Texte",
    "La douleur doit être prévenue, évaluée, prise en compte et traitée.",
    ("Code de la santé publique, art. L1110-5 · Légifrance", "https://www.legifrance.gouv.fr"), saisie=unique("+Code de la santé publique", "Code du travail", "Code civil", "Code de la route")))
C(Carte("v71-135-42", "135-01", "sante-publique", "Laisser une trace", "unique", 2,
    "Douleur d’un patient hospitalisé : que doit devenir son évaluation ?",
    ["Elle doit être tracée"],
    ["Dossier", "Indicateur de qualité"],
    "Obligation",
    "Elle ne dépend de l’accord d’aucun tiers.",
    ("Code de la santé publique, art. L1110-5 · Légifrance", "https://www.legifrance.gouv.fr"), saisie=unique("+Elle doit être tracée", "Elle doit être tue", "Elle doit être validée par la famille", "Elle doit être répétée une fois par an")))
C(Carte("v71-135-43", "135-03", "seuils", "Un sixième de la dose", "unique", 7,
    "Morphine à 60 mg par jour dans un cancer : quelle dose de secours ?",
    ["10 mg"],
    ["Libération immédiate", "Un dixième à un sixième"],
    "Dose",
    "Plus de quatre prises par jour font augmenter le fond.",
    ("Collège des enseignants de la douleur (CNEUD) · Référentiel", "https://www.sfetd-douleur.org"), saisie=unique("+10 mg", "1 mg", "25 mg", "40 mg")))
C(Carte("v71-135-44", "135-13", "medicaments", "Le flacon blanc du bloc", "unique", 6,
    "Convulsion juste après un bloc nerveux : quel antidote garder dans la salle ?",
    ["Émulsion lipidique"],
    ["Bolus de 1,5 mL/kg", "Concentration de 20 %"],
    "Antidote",
    "Il capte l’anesthésique hors du myocarde.",
    ("SFAR · Anesthésiques locaux et toxicité systémique", "https://sfar.org"), saisie=unique("+Émulsion lipidique", "Naloxone", "Flumazénil", "Sugammadex")))
C(Carte("v71-135-45", "135-11", "seuils", "Une cure très brève", "unique", 4,
    "Coltramyl injectable : quel plafond de durée fixe le RCP ?",
    ["5 jours"],
    ["Risque d’aneuploïdie", "4 mg toutes les 12 heures"],
    "Plafond",
    "Par voie orale, le maximum est de 7 jours.",
    ("ANSM · Médicaments antalgiques et sécurité", "https://ansm.sante.fr"), saisie=unique("+5 jours", "1 jour", "14 jours", "30 jours")))
C(Carte("v71-135-46", "135-11", "medicaments", "Une femme et un myorelaxant", "unique", 4,
    "Thiocolchicoside : quelles précautions chez une jeune femme ?",
    ["Contraception, arrêt pendant l’allaitement"],
    ["Aneuploïdie redoutée", "Cure brève"],
    "Précautions",
    "La même prudence vaut un temps chez l’homme.",
    ("ANSM · Médicaments antalgiques et sécurité", "https://ansm.sante.fr"), saisie=unique("+Contraception, arrêt pendant l’allaitement", "Régime sans sel, arrêt du sport", "Éviction du soleil, port de gants", "Dose doublée, prise au coucher")))
C(Carte("v71-135-47", "135-01", "sante-publique", "Souffrir n’est pas une fatalité", "unique", 6,
    "Être soulagé quand on souffre : quel statut juridique depuis 2002 ?",
    ["Droit du patient"],
    ["Information et évaluation", "CLUD"],
    "Statut",
    "Le code dit : prévenue, évaluée, prise en compte et traitée.",
    ("Code de la santé publique, art. L1110-5 · Légifrance", "https://www.legifrance.gouv.fr"), saisie=unique("+Droit du patient", "Faveur du médecin", "Option payante", "Recommandation sans valeur légale")))
C(Carte("v71-135-48", "135-08", "medicaments", "Deux portes d’entrée", "unique", 6,
    "Paracétamol et AINS prescrits ensemble : comment qualifier cette analgésie ?",
    ["Multimodale"],
    ["Mécanismes différents", "Épargne morphinique"],
    "Terme",
    "Deux AINS ensemble n’apporteraient que des risques.",
    ("SFAR · Anesthésiques locaux et toxicité systémique", "https://sfar.org"), saisie=unique("+Multimodale", "Préemptive", "Contrôlée par le patient", "Locorégionale")))
C(Carte("v71-135-49", "135-14", "medicaments", "Ni morphine ni masque", "unique", 4,
    "Anesthésie locorégionale : quel bénéfice en apporte-t-elle après une chirurgie ?",
    ["Analgésie postopératoire"],
    ["Épargne en opioïdes", "Cathéter périnerveux possible"],
    "Bénéfice",
    "Un bloc iliofascial soulage aussi une fracture du col fémoral.",
    ("SFAR · Anesthésiques locaux et toxicité systémique", "https://sfar.org"), saisie=unique("+Analgésie postopératoire", "Hémostase définitive", "Prévention des escarres", "Cicatrisation accélérée")))
C(Carte("v71-135-50", "135-13", "seuils", "Un calcul avant de piquer", "unique", 3,
    "Lidocaïne non adrénalinée : quelle limite par kilo respecter ?",
    ["3 mg/kg"],
    ["Environ 7 mg/kg avec adrénaline", "Risque convulsif et cardiaque"],
    "Limite",
    "Un goût métallique et des bourdonnements annoncent la toxicité.",
    ("SFAR · Anesthésiques locaux et toxicité systémique", "https://sfar.org"), saisie=unique("+3 mg/kg", "15 mg/kg", "0,1 mg/kg", "30 mg/kg")))
