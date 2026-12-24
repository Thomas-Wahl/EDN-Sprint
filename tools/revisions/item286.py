"""Item 286 · Diarrhée aiguë et déshydratation chez le nourrisson, l’enfant et l’adulte."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

PILLY = ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com")
CDU = ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 286, diarrhée aiguë", "https://www.snfge.org")
ESPGHAN = ("ESPGHAN/ESPID · Evidence-based guidelines for the management of acute gastroenteritis in children in Europe, 2014", "https://doi.org/10.1097/MPG.0000000000000375")
ESCMID = ("ESCMID 2021 · Update of treatment guidance document for Clostridioides difficile infection. Clin Microbiol Infect 2021;27:S1-21", "https://doi.org/10.1016/j.cmi.2021.09.038")
HAS = ("HAS · Recommandation vaccinale contre les rotavirus, 2022", "https://www.has-sante.fr")

LOT = Lot(items=[286], theme={286: "ped"}, icone={286: "stomach"}, etiquette={286: "Diarrhée aiguë"})
C = LOT.cartes.append

C(Carte("diar-def", "286-01", "signes", "Définition d’une diarrhée aiguë", "single", 1,
    "Définition d’une diarrhée aiguë ?",
    ["Au moins 3 selles molles ou liquides par jour depuis moins de 14 jours"],
    ["Nourrisson", "Chronique > 4 semaines"],
    "Définition",
    "La diarrhée aiguë est l’émission d’au moins 3 selles molles ou liquides par jour (ou d’une fréquence et d’une consistance anormales pour l’individu), évoluant depuis moins de 14 jours. Au-delà de 4 semaines, elle est chronique. Chez le nourrisson, c’est la modification brutale du nombre et de la consistance des selles par rapport à l’habitude (le nourrisson allaité a normalement des selles fréquentes et molles).",
    CDU, saisie=unique("+≥ 3 selles molles par jour depuis < 14 jours", "Une selle liquide isolée", "Selles molles depuis plus de 2 mois", "Au moins 10 selles liquides par jour")))
C(Carte("diar-dysenterie", "286-02", "signes", "Syndrome dysentérique", "multi", 1,
    "Éléments du syndrome dysentérique ?",
    ["Selles glairosanglantes afécales, épreintes, ténesme, faux besoins, fièvre"],
    ["Colite invasive", "Shigella"],
    "Dysenterie",
    "Le syndrome dysentérique traduit une atteinte invasive du côlon : selles nombreuses, peu abondantes, glaireuses, sanglantes, parfois afécales, épreintes (douleurs coliques), ténesme (contracture douloureuse de l’anus), faux besoins, souvent fièvre. Causes : Shigella, Campylobacter, Salmonella, E. coli entérohémorragique, amibiase, Clostridioides difficile, mais aussi MICI et colite ischémique.",
    CDU, saisie=multiple("+Selles glairosanglantes", "+Épreintes", "+Ténesme", "+Faux besoins", "Selles aqueuses abondantes sans fièvre", "Stéatorrhée")))
C(Carte("diar-epid", "286-03", "sante-publique", "Incidence des diarrhées aiguës", "truefalse", 2,
    "Épidémiologie des diarrhées aiguës : vrai ou faux ?",
    ["Très fréquentes, surtout virales, millions de cas par an en France, pic hivernal"],
    ["Réseau Sentinelles", "Mortalité mondiale"],
    "Épidémiologie",
    "Les diarrhées aiguës sont très fréquentes : plusieurs millions d’épisodes par an en France, avec des épidémies hivernales de gastroentérites virales (norovirus, rotavirus) suivies par le réseau Sentinelles ; un jeune enfant fait en moyenne un à deux épisodes par an. La majorité guérit spontanément en quelques jours. Dans le monde, elles restent une cause majeure de mortalité chez l’enfant de moins de 5 ans, par déshydratation.",
    PILLY, saisie=vrai_faux("V Elles sont surtout d’origine virale | Elles sont surtout d’origine parasitaire", "V Elles ont un pic hivernal | Elles ont un pic estival", "F Elles sont rares en France | Elles sont fréquentes en France", "V Elles restent une cause majeure de décès de l’enfant dans le monde | Elles ne sont plus une cause de décès de l’enfant dans le monde")))
C(Carte("diar-mecanisme", "286-04", "mecanismes", "Orientation vers le mécanisme", "sort", 2,
    "Range chaque élément : diarrhée toxinique ou invasive ?",
    ["Toxinique : aqueuse, abondante, sans fièvre ; invasive : fièvre, sang, glaires, douleurs"],
    ["Cholériforme", "Dysentérique"],
    "Mécanisme",
    "Diarrhée toxinique ou sécrétoire (cholériforme) : selles aqueuses, abondantes, sans sang, peu ou pas de fièvre, risque de déshydratation (choléra, E. coli entérotoxinogène de la turista, toxines préformées : staphylocoque, Bacillus cereus). Diarrhée invasive : fièvre, douleurs abdominales, selles glairosanglantes (dysenterie : Shigella, Campylobacter, Salmonella, E. coli entérohémorragique, amibe). L’interrogatoire recherche : délai depuis un repas suspect, voyage, cas groupés, prise d’antibiotiques, terrain.",
    CDU, saisie=tri("Mécanisme toxinique", "Mécanisme invasif", a=["Selles aqueuses très abondantes", "Absence de fièvre", "Turista à E. coli entérotoxinogène"], b=["Selles glairosanglantes", "Fièvre à 39 °C", "Shigellose"])))
C(Carte("diar-antibiotiques", "286-05", "complications", "Diarrhée des antibiotiques", "match", 2,
    "Associe chaque catégorie de diarrhée des antibiotiques à sa caractéristique.",
    ["Diarrhée simple : bénigne, résolutive à l’arrêt ; colite à C. difficile : toxines, pseudomembranes"],
    ["Dysbiose", "Klebsiella oxytoca"],
    "Diarrhée des antibiotiques",
    "Deux catégories : la diarrhée simple (la plus fréquente) liée à la perturbation du microbiote, bénigne, sans fièvre, qui cède à l’arrêt de l’antibiotique ; et la colite à Clostridioides difficile, par toxines A et B, de gravité variable (colite pseudomembraneuse, mégacôlon toxique, perforation), pouvant survenir jusqu’à 2 à 3 mois après l’antibiotique (fluoroquinolones, céphalosporines, clindamycine, amoxicilline-acide clavulanique). Plus rare : colite hémorragique à Klebsiella oxytoca après une pénicilline.",
    ESCMID, saisie=appariement(("Diarrhée simple des antibiotiques", "Bénigne, cède à l’arrêt du traitement"), ("Colite à Clostridioides difficile", "Toxines A et B, pseudomembranes"), ("Colite hémorragique après amoxicilline", "Klebsiella oxytoca"))))
C(Carte("diar-nosocomiale", "286-06", "germes", "Diarrhée aiguë nosocomiale", "truefalse", 2,
    "Diarrhée nosocomiale : vrai ou faux ?",
    ["Après 72 h d’hospitalisation ; C. difficile au premier plan ; précautions contact, lavage des mains à l’eau et au savon"],
    ["Spores", "Norovirus"],
    "Nosocomiale",
    "Une diarrhée est dite nosocomiale si elle débute plus de 72 heures après l’admission. Clostridioides difficile en est la première cause infectieuse chez l’adulte (recherche de toxines ou de gène de toxine dans les selles), devant les norovirus (épidémies en services et EHPAD). Mesures : précautions complémentaires contact, chambre individuelle, lavage des mains à l’eau et au savon avant la friction hydroalcoolique (les solutions hydroalcooliques sont inefficaces sur les spores), désinfection à l’eau de Javel. Causes non infectieuses : médicaments, nutrition entérale, laxatifs.",
    PILLY, saisie=vrai_faux("V Elle débute plus de 72 heures après l’admission | Elle débute dans les 24 premières heures de l’admission", "V Clostridioides difficile en est la première cause infectieuse | Clostridioides difficile en est une cause rare", "F La friction hydroalcoolique détruit les spores | Le lavage des mains au savon est nécessaire contre les spores", "V Des précautions contact sont mises en place | Les précautions standard suffisent")))
C(Carte("diar-examens", "286-07", "biologie", "Indications des examens complémentaires", "multi", 2,
    "Indications d’une coproculture devant une diarrhée aiguë de l’adulte ?",
    ["Syndrome dysentérique, fièvre élevée, signes de gravité, immunodépression, TIAC, persistance au-delà de 3 jours"],
    ["Pas en routine", "Toxines de C. difficile"],
    "Examens",
    "La plupart des diarrhées aiguës ne justifient aucun examen. Coproculture (ou PCR multiplex) si : syndrome dysentérique, fièvre élevée, signes de gravité ou déshydratation, terrain fragile (immunodépression, valvulopathie, prothèse vasculaire, sujet âgé), diarrhée persistant plus de 3 jours malgré le traitement symptomatique, cas groupés (TIAC), retour de zone tropicale (avec examen parasitologique). Recherche de C. difficile après antibiotiques dans les 3 mois ou hospitalisation. Bilan sanguin (ionogramme, créatinine, hémogramme, hémocultures) si gravité. Endoscopie exceptionnelle.",
    PILLY, saisie=multiple("+Syndrome dysentérique", "+Immunodépression", "+Cas groupés après un repas", "+Diarrhée persistant après 3 jours", "Diarrhée aqueuse depuis 24 heures sans fièvre chez un adulte sain", "Diarrhée aiguë simple")))
C(Carte("diar-tiac", "286-08", "germes", "Germes des intoxications alimentaires", "match", 2,
    "Associe chaque germe de TIAC à son tableau typique.",
    ["Staphylocoque : 1-6 h, vomissements ; C. perfringens : 8-24 h ; Salmonella : 12-48 h, fièvre ; Campylobacter : volailles"],
    ["Déclaration obligatoire", "Incubation"],
    "TIAC",
    "Une TIAC (au moins 2 cas groupés d’une symptomatologie digestive rapportée à une même origine alimentaire) est à déclaration obligatoire. Staphylococcus aureus : toxine préformée, incubation courte (1 à 6 heures), vomissements, pas de fièvre (pâtisseries, plats manipulés). Clostridium perfringens : 8 à 24 heures, diarrhée, douleurs, pas de fièvre (viandes en sauce, restauration collective). Bacillus cereus : riz réchauffé. Salmonella : 12 à 48 heures, fièvre, diarrhée (œufs, volailles). Campylobacter : 2 à 5 jours, fièvre, dysenterie (volailles).",
    PILLY, saisie=appariement(("Vomissements 2 heures après une pâtisserie", "Staphylococcus aureus"), ("Diarrhée 12 heures après un plat en sauce de cantine", "Clostridium perfringens"), ("Fièvre et diarrhée 24 heures après une mayonnaise maison", "Salmonella"), ("Dysenterie fébrile après un poulet mal cuit", "Campylobacter"))))
C(Carte("diar-deshydratation", "286-09", "complications", "Déshydratation globale", "multi", 1,
    "Signes et conséquences d’une déshydratation globale ?",
    ["Perte de poids, pli cutané, muqueuses sèches, tachycardie, hypotension, oligurie, insuffisance rénale fonctionnelle"],
    ["Sujet âgé", "Nourrisson"],
    "Déshydratation",
    "La déshydratation globale (extracellulaire et intracellulaire) est la complication majeure, surtout aux âges extrêmes. Signes : perte de poids, pli cutané persistant, sécheresse des muqueuses, yeux creux, soif, tachycardie, hypotension, oligurie, troubles de conscience. Conséquences : insuffisance rénale aiguë fonctionnelle, choc hypovolémique, troubles ioniques (hypokaliémie, hyper- ou hyponatrémie, acidose métabolique), thromboses, chutes et confusion chez le sujet âgé.",
    CDU, saisie=multiple("+Perte de poids", "+Pli cutané persistant", "+Oligurie", "+Insuffisance rénale fonctionnelle", "Hypertension artérielle", "Polyurie")))
C(Carte("diar-ttt", "286-10", "prises-en-charge", "Traitement d’une diarrhée aiguë de l’adulte", "truefalse", 1,
    "Traitement d’une diarrhée aiguë de l’adulte : vrai ou faux ?",
    ["Réhydratation orale, alimentation conservée, lopéramide sauf fièvre ou sang, antibiotiques si invasive grave"],
    ["Azithromycine", "Pas d’antibiotique si EHEC"],
    "Traitement adulte",
    "Traitement : réhydratation orale (solutés de réhydratation ou eau, boissons sucrées et salées), poursuite d’une alimentation adaptée, antisécrétoire (racécadotril) ou ralentisseur du transit (lopéramide) sauf en cas de fièvre élevée ou de syndrome dysentérique (risque de colectasie). Antibiothérapie seulement si syndrome dysentérique, fièvre élevée, terrain à risque ou forme grave : azithromycine ou fluoroquinolone selon le germe suspecté et la zone de voyage ; pas d’antibiotique pour une diarrhée à E. coli entérohémorragique (risque de syndrome hémolytique et urémique). Hospitalisation si déshydratation sévère.",
    PILLY, saisie=vrai_faux("V La réhydratation orale est le premier traitement | Les antibiotiques sont le premier traitement", "V Le lopéramide est évité en cas de syndrome dysentérique | Le lopéramide est recommandé en cas de syndrome dysentérique", "F Une antibiothérapie est systématique | Une antibiothérapie n’est pas systématique", "F Il faut un jeûne strict de 48 heures | L’alimentation est maintenue")))
C(Carte("diar-cdiff", "286-11", "medicaments", "Traitement de l’infection à C. difficile", "match", 3,
    "Associe chaque situation d’infection à C. difficile au traitement de référence.",
    ["Premier épisode : fidaxomicine ou vancomycine orale ; récidives multiples : transplantation de microbiote fécal"],
    ["Arrêt de l’antibiotique", "Métronidazole"],
    "Clostridioides difficile",
    "Infection à Clostridioides difficile : arrêter si possible l’antibiotique en cause, éviter les ralentisseurs du transit, précautions contact. Premier épisode : fidaxomicine (préférée par les recommandations européennes 2021, moins de récidives) ou vancomycine orale pendant 10 jours ; le métronidazole n’est plus le traitement de première intention (ancienne règle). Première récidive : fidaxomicine, ou ajout du bezlotoxumab selon disponibilité. Récidives multiples : transplantation de microbiote fécal. Forme fulminante : vancomycine orale à forte dose, avis chirurgical (colectomie).",
    ESCMID, saisie=appariement(("Premier épisode", "Fidaxomicine ou vancomycine orale"), ("Récidives multiples", "Transplantation de microbiote fécal"), ("Mégacôlon toxique", "Avis chirurgical urgent"), ("Antibiotique en cours non indispensable", "Arrêt de l’antibiotique"))))
C(Carte("diar-enfant-causes", "286-12", "germes", "Causes et examens chez l’enfant", "multi", 2,
    "Diarrhée aiguë liquidienne de l’enfant : affirmations exactes ?",
    ["Surtout virale (rotavirus, norovirus) ; aucun examen sauf gravité, sang, fièvre élevée ou terrain"],
    ["Biologie si forme sévère", "Coproculture si sang"],
    "Enfant",
    "Chez le nourrisson et l’enfant, la diarrhée aiguë est le plus souvent virale (rotavirus, norovirus, adénovirus, astrovirus) ; causes bactériennes : Salmonella, Campylobacter, Shigella, E. coli (dont entérohémorragique), Yersinia. Penser aussi à une cause extradigestive (otite, infection urinaire, méningite) ou chirurgicale (invagination, appendicite). Aucun examen n’est nécessaire en l’absence de gravité. Ionogramme sanguin et créatinine si déshydratation sévère ou réhydratation intraveineuse ; coproculture si sang dans les selles, fièvre élevée, immunodépression, retour de voyage, cas groupés.",
    ESPGHAN, saisie=multiple("+Le rotavirus est une cause fréquente", "+Un ionogramme est fait en cas de déshydratation sévère", "+Une coproculture est indiquée si les selles sont sanglantes", "+Une infection urinaire peut donner une diarrhée", "Une coproculture est indiquée d’emblée", "Les causes bactériennes sont majoritaires")))
C(Carte("diar-enfant-urgence", "286-13", "signes", "Situations d’urgence chez l’enfant", "multi", 1,
    "Situations imposant une hospitalisation d’un enfant diarrhéique ?",
    ["Perte de poids ≥ 10 %, choc, troubles de conscience, vomissements incoercibles, échec du SRO, nourrisson jeune"],
    ["Pesée", "Contexte familial"],
    "Urgence",
    "Évaluer la gravité par la perte de poids (poids antérieur récent) : déshydratation sévère si perte ≥ 10 %. Signes d’urgence : signes de choc (tachycardie, temps de recoloration allongé, marbrures, hypotension tardive), troubles de conscience, convulsions (dysnatrémie), vomissements incoercibles ou échec de la réhydratation orale, nourrisson de moins de 2 à 3 mois, débit de selles très important, comorbidités, contexte familial ne permettant pas une surveillance. Hospitalisation dans ces cas.",
    ESPGHAN, saisie=multiple("+Perte de poids de 12 %", "+Temps de recoloration de 4 secondes", "+Vomissements incoercibles", "+Somnolence", "Perte de poids de 2 % avec enfant joueur", "Selles liquides depuis 24 heures avec bonne prise de SRO")))
C(Carte("diar-enfant-pec", "286-14", "prises-en-charge", "Prise en charge de la diarrhée de l’enfant", "truefalse", 1,
    "Prise en charge d’une diarrhée aiguë du nourrisson : vrai ou faux ?",
    ["SRO dès le début par petites quantités, poursuite de l’allaitement, réalimentation précoce, perfusion si ≥ 10 %"],
    ["Lait habituel", "Pas de lopéramide"],
    "Prise en charge",
    "Le soluté de réhydratation orale (SRO) est donné dès les premières selles liquides, en petites quantités fréquentes (une cuillère ou quelques millilitres toutes les quelques minutes), à volonté ; l’allaitement maternel est poursuivi ; la réalimentation est précoce (après 4 heures de réhydratation), avec le lait habituel (pas de lait sans lactose systématique). Réhydratation intraveineuse (ou par sonde nasogastrique) si déshydratation sévère (≥ 10 %), choc ou échec de la voie orale. Le racécadotril est possible ; le lopéramide est contre-indiqué chez le jeune enfant ; les antibiotiques sont exceptionnels.",
    ESPGHAN, saisie=vrai_faux("V Le SRO est donné dès les premières selles liquides | Le SRO attend les signes de déshydratation sévère", "V L’allaitement maternel est poursuivi | L’allaitement maternel est suspendu", "F Un lait sans lactose est systématique | Un lait sans lactose n’est pas systématique", "F Le lopéramide est le traitement de première intention | Le lopéramide est contre-indiqué chez le nourrisson")))
C(Carte("diar-enfant-suivi", "286-15", "prises-en-charge", "Suivi et prévention chez l’enfant", "multi", 2,
    "Éléments du suivi et de la prévention d’une gastroentérite de l’enfant ?",
    ["Pesée, surveillance des signes d’alerte, reconsulter si aggravation, hygiène des mains, vaccin rotavirus"],
    ["Recommandation 2022", "Collectivité"],
    "Suivi",
    "Suivi : pesée régulière, surveillance des selles, de la prise de SRO, des vomissements et du comportement, information des parents sur les signes devant faire reconsulter (refus de boire, somnolence, selles très fréquentes, sang). Prévention : lavage des mains, hygiène des changes, éviction de collectivité non obligatoire hors certaines bactéries (Shigella, E. coli entérohémorragique). La vaccination contre le rotavirus est recommandée en France pour tous les nourrissons depuis 2022 (schéma à débuter dès 6 semaines, à terminer avant 6 ou 8 mois selon le vaccin) ; elle ne l’était pas auparavant.",
    HAS, saisie=multiple("+Pesée régulière", "+Lavage des mains", "+Vaccination contre le rotavirus", "+Explication des signes d’alerte aux parents", "Coproculture de contrôle", "Antibiotique préventif pour la fratrie")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "diar-def": "edn-286-01-v58",
    "diar-dysenterie": "edn-286-02-v58",
    "diar-mecanisme": "lot-286-04",
    "diar-antibiotiques": "lot-286-05",
    "diar-nosocomiale": "lot-286-06",
    "diar-examens": "lot-286-07",
    "diar-deshydratation": "lot-286-09",
    "diar-enfant-causes": "lot-286-12",
    "diar-enfant-urgence": "lot-286-13",
    "diar-enfant-pec": "lot-286-14",
    "diar-enfant-suivi": "lot-286-15"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("diar-w-urg", "286-13", "signes", "Urgences de la diarrhée de l’enfant", "single", 6,
    "Nourrisson diarrhéique : perte de poids définissant une déshydratation sévère ?",
    ["≥ 10 %"],
    ["Poids", "Pli cutané", "Hospitalisation"],
    "Seuil",
    "Déshydratation : légère < 5 %, modérée 5-9 %, sévère ≥ 10 % (troubles hémodynamiques, conscience) ; hospitalisation si ≥ 10 %, échec de la réhydratation orale, âge < 2 mois, terrain.",
    ESPGHAN, saisie=unique("+≥ 10 %", "≥ 1 %", "≥ 3 %", "≥ 30 %")))
C(Carte("diar-w-pec", "286-10", "prises-en-charge", "Prise en charge de la diarrhée aiguë", "single", 6,
    "Diarrhée aiguë de l’adulte sans gravité : antibiothérapie ?",
    ["Non indiquée"],
    ["Spontanément résolutive", "Hydratation", "Virale"],
    "Principe",
    "Diarrhée aiguë non grave : réhydratation, alimentation adaptée, racécadotril possible ; pas d’antibiotique sauf syndrome dysentérique, fièvre élevée, terrain fragile, Shigella, choléra, ou forme sévère.",
    PILLY, saisie=unique("+Non indiquée", "Fluoroquinolone 5 jours", "Amoxicilline 7 jours", "Métronidazole en traitement probabiliste")))
C(Carte("diar-w-cdiff", "286-11", "medicaments", "Diarrhée des antibiotiques", "single", 6,
    "Infection à Clostridioides difficile, premier épisode non sévère : traitement ?",
    ["Fidaxomicine"],
    ["Macrocyclique", "Récidive", "Oral"],
    "Antibiotique",
    "C. difficile : arrêt de l’antibiotique déclenchant si possible ; fidaxomicine (ou vancomycine orale) 10 jours ; métronidazole seulement si ces molécules sont indisponibles ; bezlotoxumab ou TMF pour les récidives.",
    ESCMID, saisie=unique("+Fidaxomicine", "Lopéramide à forte dose", "Amoxicilline", "Ciprofloxacine par voie orale")))
C(Carte("diar-w-sro", "286-14", "prises-en-charge", "Réhydratation de l’enfant", "single", 6,
    "Diarrhée aiguë du nourrisson, déshydratation modérée : traitement de première intention ?",
    ["Soluté de réhydratation orale"],
    ["Hypo-osmolaire", "Petites quantités", "Fréquentes"],
    "Voie digestive",
    "Déshydratation légère à modérée : SRO hypo-osmolaire en petites quantités fréquentes ; poursuite de l’allaitement, réalimentation précoce ; voie IV ou entérale si échec ou forme sévère.",
    ESPGHAN, saisie=unique("+Soluté de réhydratation orale", "Eau pure", "Coca-Cola dégazéifié", "Jus de pomme dilué")))
C(Carte("diar-w-meca", "286-04", "signes", "Orientation vers le mécanisme", "single", 6,
    "Diarrhée glairosanglante fébrile avec ténesme : mécanisme ?",
    ["Invasif"],
    ["Dysenterie", "Côlon", "Ulcérations"],
    "Atteinte muqueuse",
    "Diarrhée invasive (Shigella, Campylobacter, Salmonella, E. coli entéro-invasif) : fièvre, sang et glaires, douleurs, ténesme. Toxinique ou sécrétoire : diarrhée liquide abondante, sans fièvre (choléra, ECET).",
    PILLY, saisie=unique("+Invasif", "Toxinique", "Osmotique", "Moteur")))
C(Carte("diar-w-atb", "286-05", "medicaments", "Diarrhée des antibiotiques", "single", 6,
    "Diarrhée sous antibiotique : forme la plus fréquente ?",
    ["Diarrhée bénigne sans germe identifié"],
    ["Dysbiose", "Spontanément résolutive", "Arrêt"],
    "Forme simple",
    "Diarrhée des antibiotiques : forme simple (dysbiose, la plus fréquente, bénigne) et colite à C. difficile (10-25 %) ; plus rarement colite hémorragique à Klebsiella oxytoca.",
    PILLY, saisie=unique("+Diarrhée bénigne sans germe identifié", "Colite pseudomembraneuse", "Colite hémorragique", "Mégacôlon toxique")))
C(Carte("diar-w-copro", "286-07", "biologie", "Examens complémentaires de la diarrhée", "single", 6,
    "Diarrhée aiguë : indication de la coproculture ?",
    ["Syndrome dysentérique"],
    ["Sang", "Fièvre", "Gravité"],
    "Situation",
    "Coproculture : syndrome dysentérique, fièvre élevée, forme grave, immunodépression, TIAC, retour de voyage, diarrhée persistant > 3 jours ; recherche de C. difficile si antibiothérapie récente ou hospitalisation.",
    PILLY, saisie=unique("+Syndrome dysentérique", "Diarrhée virale estivale", "Diarrhée de moins de 24 h", "Gastroentérite familiale hivernale")))
C(Carte("diar-w-tiac", "286-08", "germes", "Germes des intoxications alimentaires", "single", 6,
    "Vomissements 2 heures après une pâtisserie à la crème, sans fièvre : germe ?",
    ["Staphylococcus aureus"],
    ["Toxine préformée", "Incubation courte", "Crème"],
    "Toxine thermostable",
    "TIAC : incubation < 4 h, vomissements sans fièvre : S. aureus (toxine préformée) ; 8-24 h : Clostridium perfringens, Bacillus cereus ; 12-48 h avec fièvre : Salmonella ; 2-5 j : Campylobacter.",
    PILLY, saisie=unique("+Staphylococcus aureus", "Salmonella", "Campylobacter jejuni", "Clostridium botulinum")))
C(Carte("diar-w-def", "286-01", "signes", "Définition de la diarrhée aiguë", "single", 6,
    "Diarrhée aiguë : durée maximale d’évolution ?",
    ["< 14 jours"],
    ["Selles", "Fréquence", "Consistance"],
    "Durée",
    "Diarrhée : ≥ 3 selles molles à liquides par jour ; aiguë si < 14 jours, persistante 14-30 jours, chronique > 4 semaines.",
    PILLY, saisie=unique("+< 14 jours", "< 2 jours", "< 3 mois au total", "< 6 semaines")))
C(Carte("diar-w-dys", "286-02", "signes", "Syndrome dysentérique", "single", 6,
    "Syndrome dysentérique : bactérie invasive typique ?",
    ["Shigella"],
    ["Bacille", "Invasion colique", "Entérobactérie"],
    "Bactérie",
    "Syndrome dysentérique : émissions glairosanglantes fréquentes, ténesme, épreintes, faux besoins ; atteinte colique invasive (Shigella, Campylobacter, amibe, MICI, colite ischémique).",
    PILLY, saisie=unique("+Shigella", "Vibrio cholerae", "Rotavirus", "Staphylococcus aureus entérotoxinogène")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("diar-q-urg1", "286-13", "signes", "Hospitalisation : âge", "single", 5,
    "Diarrhée aiguë du nourrisson : âge imposant une évaluation hospitalière ?",
    ["Moins de 3 mois"],
    ["Jeune âge", "Vulnérabilité", "Réserves"],
    "Terrain",
    "Situations d’urgence : déshydratation ≥ 10 %, choc, troubles de conscience, vomissements incoercibles ou échec de la réhydratation orale, nourrisson de moins de 2 à 3 mois, débit de selles très important, contexte familial ne permettant pas une surveillance.",
    ESPGHAN, saisie=unique("+Moins de 3 mois", "Moins de 2 ans", "Moins de 6 ans", "Moins de 12 ans")))
C(Carte("diar-q-urg2", "286-13", "methodologie", "Surveillance impossible", "truefalse", 5,
    "Diarrhée aiguë de l’enfant, hospitalisation : vrai ou faux ?",
    ["Critères d’hospitalisation"],
    ["Famille", "Orientation"],
    "Décision",
    "Un contexte familial ne permettant pas une surveillance fiable, l’échec de la réhydratation orale et un débit de selles très important justifient l’hospitalisation.",
    ESPGHAN, saisie=vrai_faux("V Un entourage incapable de surveiller justifie l’hospitalisation | Un entourage incapable de surveiller ne change pas la décision",
                              "V L’échec de la réhydratation orale justifie l’hospitalisation | L’échec de la réhydratation orale autorise le retour à domicile",
                              "F Une perte de poids de 3 % impose l’hospitalisation | Une perte de poids de 3 % autorise une prise en charge ambulatoire")))
C(Carte("diar-q-mec1", "286-04", "mecanismes", "Toxines préformées", "single", 5,
    "Vomissements 2 heures après un repas suspect : mécanisme ?",
    ["Toxines préformées"],
    ["Délai court", "Staphylocoque", "Bacillus cereus"],
    "Mécanisme",
    "Orientation du mécanisme : délai depuis un repas suspect (court = toxines préformées : staphylocoque doré, Bacillus cereus), diarrhée aqueuse abondante sans fièvre = toxinique (risque de déshydratation), fièvre, sang, glaires, ténesme = invasif.",
    PILLY, saisie=unique("+Toxines préformées", "Invasion de la muqueuse colique", "Malabsorption chronique", "Colite inflammatoire")))
C(Carte("diar-q-mec2", "286-04", "signes", "Diarrhée cholériforme", "single", 4,
    "Diarrhée aqueuse très abondante, sans fièvre ni sang : mécanisme ?",
    ["Toxinique"],
    ["Sécrétoire", "Entérotoxine", "Déshydratation"],
    "Mécanisme",
    "Une diarrhée aqueuse, abondante, sans fièvre ni sang évoque un mécanisme toxinique (sécrétoire), exposant surtout à la déshydratation.",
    PILLY, saisie=unique("+Toxinique", "Invasif", "Inflammatoire", "Osmotique pure")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("diar-h-atb1", "286-05", "germes", "Diarrhée des antibiotiques : délai", "single", 5,
    "Colite à Clostridioides difficile : délai possible après l’antibiotique ?",
    ["Jusqu’à 2 à 3 mois"],
    ["Toxine", "Microbiote"],
    "Délai",
    "Deux catégories : diarrhée simple (fréquente, bénigne, liée à la perturbation du microbiote, résolutive à l’arrêt) et colite à Clostridioides difficile (fièvre, douleurs, pseudomembranes), pouvant survenir jusqu’à 2 à 3 mois après l’antibiotique.",
    ESCMID, saisie=unique("+Jusqu’à 2 à 3 mois", "Moins de 24 heures", "Pendant la prise seulement", "Après 1 an de traitement")))
C(Carte("diar-h-ex1", "286-07", "biologie", "Diarrhée aiguë : examens", "truefalse", 5,
    "Diarrhée aiguë de l’adulte : vrai ou faux ?",
    ["La plupart ne justifient aucun examen"],
    ["Coproculture", "Clostridioides"],
    "Indications",
    "Pas d’examen dans la plupart des cas. Coproculture : syndrome dysentérique, fièvre élevée, signes de gravité, immunodépression, retour de voyage, TIAC. Recherche de C. difficile si antibiotiques dans les 3 mois ou hospitalisation. Examen parasitologique si diarrhée prolongée ou retour de zone tropicale.",
    PILLY, saisie=vrai_faux("V Une prise d’antibiotique dans les 3 mois fait chercher C. difficile | Une prise d’antibiotique dans les 3 mois n’oriente pas",
                          "V Un syndrome dysentérique justifie une coproculture | Un syndrome dysentérique ne justifie pas de coproculture",
                          "F Une diarrhée hydrique de 24 h impose une coproculture | Une diarrhée hydrique de 24 h ne justifie pas de coproculture")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("diar-g-cd1", "286-11", "medicaments", "C. difficile : récidive", "single", 6,
    "Infection à C. difficile, récidives multiples : traitement ?",
    ["Transplantation de microbiote fécal"],
    ["Selles", "Récidive"],
    "Traitement",
    "Arrêter si possible l’antibiotique en cause, pas de ralentisseur du transit. Premier épisode : fidaxomicine (préférée par les recommandations européennes 2021) ou vancomycine orale ; récidives multiples : transplantation de microbiote fécal.",
    ESCMID, saisie=unique("+Transplantation de microbiote fécal", "Métronidazole IV prolongé", "Lopéramide à forte dose", "Probiotiques")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("diar-d-dys1", "286-02", "signes", "Syndrome dysentérique", "multi", 4,
    "Syndrome dysentérique : signes ?",
    ["Selles glairosanglantes, épreintes, ténesme"],
    ["Côlon", "Invasif"],
    "Sémiologie",
    "Le syndrome dysentérique traduit une atteinte invasive du côlon : émissions glairosanglantes fréquentes, douleurs coliques, épreintes, ténesme (contracture douloureuse de l’anus), souvent fièvre. Causes : Shigella, Salmonella, Campylobacter, E. coli entérohémorragique, amibe, MICI, colite ischémique.",
    PILLY, saisie=multiple("+Émissions glairosanglantes", "+Épreintes", "+Ténesme", "Selles aqueuses abondantes sans sang", "Stéatorrhée")))
C(Carte("diar-d-dys2", "286-02", "signes", "Ténesme", "single", 5,
    "Ténesme : définition ?",
    ["Contracture douloureuse de l’anus"],
    ["Rectum", "Faux besoin"],
    "Terme",
    "Ténesme : contracture douloureuse du sphincter anal ; épreintes : douleurs coliques précédant l’exonération.",
    PILLY, saisie=unique("+Contracture douloureuse de l’anus", "Douleur épigastrique postprandiale", "Brûlure rétrosternale", "Douleur de la fosse iliaque droite")))
C(Carte("diar-d-pec1", "286-10", "prises-en-charge", "Diarrhée invasive de l’adulte", "single", 4,
    "Diarrhée glairosanglante fébrile de l’adulte : antibiothérapie probabiliste ?",
    ["Azithromycine ou fluoroquinolone"],
    ["Invasive", "Germe suspecté"],
    "Molécule",
    "Diarrhée aiguë : réhydratation (SRO, boissons sucrées et salées), poursuite d’une alimentation adaptée, racécadotril ou ralentisseur du transit (lopéramide hors syndrome dysentérique) ; antibiotique si syndrome dysentérique ou terrain fragile : azithromycine ou fluoroquinolone selon le germe suspecté ; pas d’antibiotique si E. coli entérohémorragique suspecté (risque de syndrome hémolytique et urémique). Hospitalisation si déshydratation sévère.",
    PILLY, saisie=unique("+Azithromycine ou fluoroquinolone", "Amoxicilline", "Vancomycine IV", "Fosfomycine")))
C(Carte("diar-d-pec2", "286-10", "prises-en-charge", "EHEC", "single", 5,
    "Diarrhée sanglante à E. coli entérohémorragique : antibiotique ?",
    ["Non, risque de SHU"],
    ["Shigatoxine", "Rein"],
    "Danger",
    "Les antibiotiques augmentent la libération de shigatoxine et le risque de syndrome hémolytique et urémique.",
    PILLY, saisie=unique("+Non, risque de SHU", "Oui, ciprofloxacine", "Oui, amoxicilline", "Non, sauf si fièvre")))
C(Carte("diar-d-pec3", "286-10", "prises-en-charge", "Alimentation", "single", 5,
    "Diarrhée aiguë de l’adulte : alimentation ?",
    ["Poursuivie, adaptée"],
    ["Jeûne", "Boissons"],
    "Régime",
    "L’alimentation est poursuivie, adaptée ; boissons sucrées et salées.",
    PILLY, saisie=unique("+Poursuivie, adaptée", "Jeûne de 48 heures", "Lait entier à volonté", "Régime riche en fibres")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("diar-b-dsh1", "286-09", "complications", "Déshydratation globale", "multiple", 4,
    "Diarrhée aiguë : signes de déshydratation globale ?",
    ["Yeux creux", "Pli cutané", "Soif", "Troubles de conscience"],
    ["Perte de poids", "Âges extrêmes"],
    "Signes",
    "La déshydratation globale est la complication majeure de la diarrhée aiguë, surtout aux âges extrêmes : perte de poids, soif, yeux creux, pli cutané, muqueuses sèches, oligurie, troubles de conscience, jusqu’au choc hypovolémique et à l’insuffisance rénale aiguë.",
    ESPGHAN, saisie=multiple("+Yeux creux", "+Pli cutané", "+Soif", "+Troubles de conscience", "Œdèmes des chevilles", "Hypertension artérielle")))
C(Carte("diar-b-dsh2", "286-09", "complications", "Terrains à risque de déshydratation", "single", 4,
    "Diarrhée aiguë : terrains les plus exposés à la déshydratation ?",
    ["Âges extrêmes"],
    ["Nourrisson", "Sujet âgé"],
    "Terrain",
    "Le nourrisson et le sujet âgé sont les plus exposés à la déshydratation et au choc hypovolémique.",
    PILLY, saisie=unique("+Âges extrêmes", "Adulte jeune sportif", "Adolescent", "Femme enceinte au 1er trimestre")))
C(Carte("diar-b-dsh3", "286-09", "prises-en-charge", "Prévention de la déshydratation", "single", 5,
    "Nourrisson diarrhéique : prévention de la déshydratation ?",
    ["Soluté de réhydratation orale"],
    ["SRO", "Fractionné"],
    "Traitement",
    "Le soluté de réhydratation orale, donné en petites quantités fractionnées, prévient et traite la déshydratation légère à modérée.",
    ESPGHAN, saisie=unique("+Soluté de réhydratation orale", "Eau pure à volonté", "Sodas dégazés", "Lait dilué de moitié")))
C(Carte("diar-b-def2", "286-01", "maladies", "Diarrhée du nourrisson allaité", "single", 5,
    "Nourrisson allaité, 6 selles molles par jour, bon poids : conclusion ?",
    ["Selles normales"],
    ["Allaitement", "Habitude"],
    "Piège",
    "Le nourrisson allaité a normalement des selles fréquentes et molles : la diarrhée se juge par rapport à l’habitude de l’individu.",
    ESPGHAN, saisie=unique("+Selles normales", "Diarrhée aiguë", "Intolérance au lactose", "Allergie aux protéines du lait")))
C(Carte("diar-b-def3", "286-01", "maladies", "Diarrhée persistante", "single", 4,
    "Diarrhée depuis 3 semaines : terme ?",
    ["Persistante"],
    ["14-30 jours", "Intermédiaire"],
    "Terme",
    "Diarrhée persistante : 14 à 30 jours ; chronique au-delà de 4 semaines.",
    PILLY, saisie=unique("+Persistante", "Aiguë", "Chronique", "Récidivante")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("diar-m-tiac1", "286-08", "germes", "TIAC : germe selon l’incubation", "match", 5,
    "Associer germe de TIAC et contexte",
    ["Associer"],
    ["Incubation", "Toxine"],
    "Germes",
    "Staphylocoque doré : toxine préformée, incubation courte (1-6 h), vomissements, plats manipulés ; Clostridium perfringens : plats préparés à l’avance en restauration collective (8-24 h) ; Salmonella : œufs, fièvre (12-48 h) ; Campylobacter : volaille ; Yersinia : porc. TIAC = au moins 2 cas groupés rapportés à une même origine alimentaire ; déclaration obligatoire.",
    PILLY, saisie=appariement(("Staphylocoque doré", "Vomissements en 2 h"), ("Clostridium perfringens", "Restauration collective"), ("Salmonella", "Œufs crus"), ("Campylobacter", "Volaille"), ("Yersinia", "Porc"))))
C(Carte("diar-m-tiac2", "286-08", "sante-publique", "TIAC : définition", "single", 4,
    "Nombre minimal de cas groupés définissant une TIAC ?",
    ["2"],
    ["Repas", "Déclaration"],
    "Définition",
    "TIAC : au moins 2 cas groupés d’une symptomatologie similaire, en général digestive, rapportée à une même origine alimentaire ; déclaration obligatoire à l’ARS.",
    HAS, saisie=unique("+2", "5", "10", "3")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("diar-t-ped1", "286-12", "etiologies", "Diarrhée aiguë de l’enfant", "truefalse", 4,
    "Diarrhée aiguë du nourrisson : vrai ou faux ?",
    ["Évaluer"],
    ["Virale", "Extradigestive"],
    "Hypothèses",
    "Chez le nourrisson, surtout virale (rotavirus, norovirus, adénovirus) ; causes bactériennes si sang, fièvre élevée, retour de voyage (coproculture) ; penser aussi à une cause extradigestive (infection urinaire, otite, méningite). Pas d’examen si forme simple ; ionogramme si réhydratation intraveineuse ou déshydratation sévère.",
    ESPGHAN, saisie=vrai_faux("V Surtout virale | Surtout bactérienne", "V Coproculture si sang ou retour de voyage | Coproculture pour chaque diarrhée", "V Cause extradigestive possible | Cause digestive par définition")))
C(Carte("diar-t-ped2", "286-12", "biologie", "Examens dans la diarrhée de l’enfant", "single", 4,
    "Gastroentérite du nourrisson : ionogramme si ?",
    ["Réhydratation intraveineuse"],
    ["Déshydratation", "Sévère"],
    "Examens",
    "Ionogramme sanguin si déshydratation sévère ou réhydratation intraveineuse ; sinon aucun examen.",
    ESPGHAN, saisie=unique("+Réhydratation intraveineuse", "Diarrhée de 24 h", "Fièvre à 38 °C", "Vomissement isolé")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("diar-o-sro1", "286-14", "prises-en-charge", "Réhydratation orale de l’enfant", "truefalse", 3,
    "Déshydratation légère à modérée de l’enfant : vrai ou faux ?",
    ["Évaluer"],
    ["Vomissements", "Sonde"],
    "SRO",
    "Déshydratation légère à modérée : SRO hypo-osmolaire en petites quantités fréquentes (quelques millilitres toutes les quelques minutes si vomissements), à volonté ; réévaluation après 4 heures de réhydratation ; échec de la voie orale : sonde nasogastrique ou voie IV ; réalimentation précoce.",
    ESPGHAN, saisie=vrai_faux("V Petites quantités fréquentes | Grands volumes espacés", "V Sonde nasogastrique si échec oral | Perfusion d’emblée à chaque fois", "V Réévaluation après 4 heures | Réévaluation après 4 jours")))
C(Carte("diar-o-sro2", "286-14", "prises-en-charge", "Enfant qui vomit : réhydratation", "unique", 3,
    "Nourrisson déshydraté à 5 % qui vomit : modalité ?",
    ["SRO par petites gorgées fréquentes"],
    ["Vomissements", "Hypo-osmolaire"],
    "Vomissements",
    "Les vomissements ne contre-indiquent pas la réhydratation orale : quelques millilitres de SRO toutes les quelques minutes, puis augmentation progressive ; sonde nasogastrique ou IV si échec.",
    HAS, saisie=unique("+SRO par petites gorgées fréquentes", "Jeûne strict de 24 heures avant de boire", "Eau pure à volonté", "Soda dégazéifié")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("diar-l-rot1", "286-15", "prises-en-charge", "Vaccination contre le rotavirus", "truefalse", 3,
    "Rotavirus et diarrhée du nourrisson : vrai ou faux ?",
    ["Évaluer"],
    ["Nourrisson", "Vaccin"],
    "Suivi",
    "La vaccination contre le rotavirus est recommandée en France pour tous les nourrissons depuis 2022 : vaccin oral, schéma à débuter dès 6 semaines, terminé avant 6 ou 8 mois selon le vaccin. Reconsulter si selles très fréquentes, vomissements, refus de boire, somnolence. Éviction de collectivité non obligatoire hors certaines bactéries (STEC, shigelle).",
    HAS, saisie=vrai_faux("V Recommandée depuis 2022 | Non recommandée en France", "V Débuter dès 6 semaines | Débuter à 12 mois", "V Reconsulter si refus de boire | Refus de boire sans gravité")))
C(Carte("diar-l-epi1", "286-03", "seuils", "Épidémiologie des diarrhées aiguës", "truefalse", 3,
    "Diarrhées aiguës : fréquence chez l’enfant, vrai ou faux ?",
    ["Évaluer"],
    ["Gastro-entérite", "Hiver"],
    "Épidémiologie",
    "Les diarrhées aiguës sont très fréquentes, surtout virales en hiver (norovirus, rotavirus), suivies par le réseau Sentinelles ; un jeune enfant fait en moyenne un à deux épisodes par an. La majorité guérit spontanément en quelques jours ; la gravité tient surtout au risque de mort par déshydratation chez le nourrisson et le sujet âgé, et dans les pays à faibles ressources.",
    HAS, saisie=vrai_faux("V Guérison spontanée en quelques jours | Guérison spontanée rare", "V 1 à 2 épisodes par an chez le jeune enfant | 10 à 20 épisodes par an chez le jeune enfant", "V Surveillance par le réseau Sentinelles | Pas de surveillance épidémiologique")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("diar-a-nos1", "286-06", "prises-en-charge", "Clostridioides difficile à l’hôpital", "multiple", 3,
    "Diarrhée à Clostridioides difficile hospitalière : mesures ?",
    ["Chambre individuelle", "Eau de Javel", "Lavage des mains"],
    ["Contact", "Spores"],
    "Hygiène",
    "Diarrhée nosocomiale : C. difficile surtout (recherche de toxines ou de gène de toxine dans les selles). Précautions contact : chambre individuelle, lavage des mains à l’eau et au savon (spores), désinfection à l’eau de Javel ; risque d’épidémies en services.",
    PILLY, saisie=multiple("+Chambre individuelle", "+Eau de Javel", "+Lavage des mains", "Friction hydroalcoolique suffisante", "Isolement respiratoire")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("diar-n2-hosp1", "286-13", "prises-en-charge", "Gastro-entérite de l’enfant : hospitaliser", "multiple", 3,
    "Diarrhée aiguë du nourrisson : critères d’hospitalisation ?",
    ["Perte de poids ≥ 10 %", "Échec de la réhydratation orale", "Surveillance familiale peu fiable", "Débit de selles très important"],
    ["Déshydratation", "Nourrisson"],
    "Gravité",
    "Évaluer la perte de poids (poids antérieur récent) : légère < 5 %, modérée 5-9 %, sévère ≥ 10 %. Hospitalisation si déshydratation sévère, troubles de conscience, échec ou impossibilité de la SRO (vomissements), débit de selles très important, âge < 2 mois, contexte familial ne permettant pas une surveillance fiable. L’hypotension est tardive.",
    ESPGHAN, saisie=multiple("+Perte de poids ≥ 10 %", "+Échec de la réhydratation orale", "+Surveillance familiale peu fiable", "+Débit de selles très important", "Fièvre à 38,5 °C bien tolérée", "Perte de poids de 3 %")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("diar-r2-atb1", "286-05", "maladies", "Diarrhée des antibiotiques", "truefalse", 3,
    "Diarrhée associée aux antibiotiques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Microbiote", "Antibiotique"],
    "Deux catégories",
    "Deux catégories : diarrhée bénigne liée à la perturbation du microbiote (fréquente, 10-25 % avec l’amoxicilline-acide clavulanique), cédant à l’arrêt ; colite à Clostridioides difficile, de gravité variable jusqu’au mégacôlon toxique, à rechercher (toxines) si diarrhée significative.",
    PILLY, saisie=vrai_faux("V Forme bénigne la plus fréquente | Forme bénigne exceptionnelle", "V C. difficile : mégacôlon possible | C. difficile : évolution bénigne en règle", "V Amoxicilline-clavulanate en cause | Amoxicilline-clavulanate sans risque")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("diar-s2-cdi1", "286-11", "medicaments", "Clostridioides difficile : traitement", "truefalse", 3,
    "Traitement d’une infection à Clostridioides difficile : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Côlon", "Antibiotique"],
    "Recommandations",
    "Infection à Clostridioides difficile : arrêter si possible l’antibiotique en cause, éviter les ralentisseurs du transit, précautions contact ; fidaxomicine (préférée par les recommandations européennes 2021) ou vancomycine orale 10 jours ; le métronidazole n’est plus le traitement de première intention, seulement si ces molécules sont indisponibles. Récidives multiples : transplantation de microbiote fécal.",
    ESCMID, saisie=vrai_faux("V Fidaxomicine ou vancomycine orale | Métronidazole en première intention", "V Éviter le lopéramide | Lopéramide recommandé", "V Récidives : microbiote fécal | Récidives : colectomie d’emblée")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("diar-w2-int1", "286-04", "germes", "Diarrhée aiguë : interrogatoire", "match", 3,
    "Associer chaque élément d’interrogatoire au germe évoqué.",
    ["Appariement"],
    ["Repas", "Selles"],
    "Interrogatoire",
    "L’interrogatoire recherche : délai depuis un repas suspect (vomissements en 1-6 h : staphylocoque doré, Bacillus cereus ; diarrhée fébrile 12-48 h : salmonelle), prise d’antibiotiques (Clostridioides difficile), voyage, cas groupés, terrain (immunodépression), risque de déshydratation (âges extrêmes).",
    PILLY, saisie=appariement(("Vomissements 2 h après un repas", "Staphylocoque doré"), ("Antibiothérapie récente", "Clostridioides difficile"), ("Riz réchauffé", "Bacillus cereus"))))
C(Carte("diar-w2-des1", "286-09", "complications", "Déshydratation et diarrhée", "truefalse", 2,
    "Déshydratation au cours d’une diarrhée aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Eau", "Perte de poids"],
    "Complication",
    "La déshydratation globale est la complication majeure de la diarrhée aiguë : le nourrisson et le sujet âgé sont les plus exposés à la déshydratation (perte de poids, pli cutané, sécheresse des muqueuses, choc hypovolémique, insuffisance rénale fonctionnelle, acidose métabolique, dysnatrémie). Le soluté de réhydratation orale, donné en petites quantités fractionnées, traite la déshydratation légère à modérée.",
    ESPGHAN, saisie=vrai_faux("V SRO en petites quantités fractionnées | SRO en grands volumes rapides", "V Nourrisson et sujet âgé les plus exposés | Adulte jeune le plus exposé", "V Acidose métabolique possible | Alcalose métabolique typique")))
C(Carte("diar-w2-def1", "286-01", "seuils", "Définition de la diarrhée aiguë", "truefalse", 2,
    "Diarrhée aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Selles", "Durée"],
    "Définition",
    "Diarrhée : émission d’au moins 3 selles molles ou liquides par jour, ou modification brutale du nombre et de la consistance des selles par rapport à l’habitude : la diarrhée se juge par rapport à l’habitude de l’individu. Aiguë < 2 semaines, persistante 2-4 semaines, chronique au-delà de 4 semaines.",
    PILLY, saisie=vrai_faux("V Au moins 3 selles molles par jour | Au moins 8 selles molles par jour", "V Chronique au-delà de 4 semaines | Chronique au-delà de 4 jours", "V Jugée par rapport à l’habitude | Jugée sur un nombre fixe identique pour chacun")))
C(Carte("diar-w2-dys1", "286-02", "signes", "Syndrome dysentérique", "multiple", 2,
    "Syndrome dysentérique : caractéristiques ?",
    ["Selles glairo-sanglantes", "Épreintes (douleurs coliques précédant l’exonération)", "Ténesme", "Atteinte colique invasive"],
    ["Côlon", "Selles"],
    "Invasif",
    "Le syndrome dysentérique traduit une atteinte invasive du côlon : selles glairo-sanglantes, épreintes (douleurs coliques précédant l’exonération), ténesme, faux besoins, fièvre. Causes : Shigella, Campylobacter, salmonelle, E. coli entérohémorragique, amibe, Clostridioides difficile, MICI, colite ischémique.",
    PILLY, saisie=multiple("+Selles glairo-sanglantes", "+Épreintes (douleurs coliques précédant l’exonération)", "+Ténesme", "+Atteinte colique invasive", "Selles aqueuses abondantes sans sang", "Atteinte exclusive du grêle proximal")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("diar-a3-ev1", "286-13", "signes", "Déshydratation modérée du nourrisson", "unique", 2,
    "Nourrisson diarrhéique : perte de poids définissant une déshydratation modérée ?",
    ["5 à 9 %"],
    ["Diarrhée", "Poids"],
    "Modérée",
    "Déshydratation estimée par la perte de poids (poids antérieur récent) : légère < 5 %, modérée 5-9 %, sévère ≥ 10 % ; signes de choc (tachycardie, TRC allongé, hypotension tardive). Hospitalisation si déshydratation sévère, échec de la réhydratation orale, âge < 3 mois, vomissements incoercibles, situation sociale défavorable.",
    ESPGHAN, saisie=unique("+5 à 9 %", "1 à 2 %", "10 à 15 %", "Plus de 20 %")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("diar-b3-del1", "286-04", "signes", "Diarrhée : délai et mécanisme", "match", 2,
    "Délai après un repas suspect et mécanisme : appariez.",
    ["Appariement"],
    ["Diarrhée", "Repas"],
    "Délai",
    "L’interrogatoire recherche le délai depuis un repas suspect : vomissements en 1-6 h (toxines préformées : S. aureus, B. cereus), diarrhée fébrile 12-48 h (germes invasifs : salmonelles, Campylobacter) ; diarrhée toxinique : aqueuse, abondante, sans fièvre, exposant surtout à la déshydratation ; invasive : glairosanglante, fébrile, ténesme.",
    PILLY, saisie=appariement(("Vomissements en 1 à 6 heures", "Toxine préformée"), ("Fièvre après 12 à 48 heures", "Germe invasif"), ("Diarrhée aqueuse sans fièvre", "Entérotoxine"))))

# --- couverture 2026-12 (vague 35) ---
C(Carte("diar-c3-amc1", "286-05", "medicaments", "Diarrhée sous amoxicilline-clavulanate", "unique", 2,
    "Diarrhée sous amoxicilline-acide clavulanique : fréquence ?",
    ["10 à 25 %"],
    ["Antibiotique", "Diarrhée"],
    "Fréquence",
    "Deux catégories : diarrhée bénigne liée à la perturbation du microbiote (la plus fréquente : 10-25 % avec l’amoxicilline-acide clavulanique), et colite à Clostridioides difficile, de gravité variable jusqu’au mégacôlon toxique (clindamycine, céphalosporines, fluoroquinolones, amoxicilline-acide clavulanique), jusqu’à 2-3 mois après l’antibiotique.",
    PILLY, saisie=unique("+10 à 25 %", "Moins de 1 %", "50 à 70 %", "Plus de 90 %")))
C(Carte("diar-c3-cd1", "286-05", "medicaments", "Clostridioides difficile : antibiotiques à risque", "multiple", 2,
    "Colite à Clostridioides difficile : antibiotiques à risque ?",
    ["Clindamycine", "Fluoroquinolones", "Céphalosporines de 3e génération"],
    ["Colite", "Antibiotique"],
    "Antibiotiques",
    "Antibiotiques les plus à risque de colite à C. difficile : clindamycine, céphalosporines de 3e génération, fluoroquinolones, amoxicilline-acide clavulanique ; la colite peut survenir jusqu’à 2-3 mois après ; tableau de gravité variable jusqu’au mégacôlon toxique.",
    ESCMID, saisie=multiple("+Clindamycine", "+Fluoroquinolones", "+Céphalosporines de 3e génération", "Fosfomycine-trométamol en dose unique", "Métronidazole")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("diar-d3-ind1", "286-07", "biologie", "Diarrhée aiguë : examens", "multiple", 2,
    "Diarrhée aiguë de l’adulte : indications d’examens ?",
    ["Syndrome dysentérique", "Immunodépression", "Antibiothérapie récente"],
    ["Selles", "Infection"],
    "Indications",
    "Diarrhée aiguë de l’adulte : la plupart ne justifient aucun examen ; coproculture ou PCR multiplex si syndrome dysentérique, fièvre élevée, signes de gravité, immunodépression, retour de voyage, toxi-infection alimentaire collective, diarrhée persistante > 7 jours ; recherche de toxines de C. difficile si antibiothérapie récente ou hospitalisation ; examen parasitologique si retour de zone tropicale.",
    PILLY, saisie=multiple("+Syndrome dysentérique", "+Immunodépression", "+Antibiothérapie récente", "Selles liquides depuis 24 h sans fièvre", "Diarrhée banale de 12 heures")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("diar-h3-urg1", "286-13", "signes", "Diarrhée de l’enfant : hospitalisation", "multiple", 2,
    "Diarrhée aiguë de l’enfant : critères d’hospitalisation ?",
    ["Perte de poids ≥ 10 %", "Débit de selles très important", "Surveillance familiale non fiable"],
    ["Enfant", "Déshydratation"],
    "Urgence",
    "Diarrhée aiguë de l’enfant : hospitalisation si déshydratation sévère (≥ 10 % du poids antérieur récent, tachycardie, hypotension tardive), échec de la réhydratation orale, débit de selles très important, âge < 2 mois, contexte familial ne permettant pas une surveillance fiable.",
    ESPGHAN, saisie=multiple("+Perte de poids ≥ 10 %", "+Débit de selles très important", "+Surveillance familiale non fiable", "Fièvre à 38 °C isolée", "Selles molles 2 fois par jour")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("diar-i3-ex1", "286-07", "biologie", "Diarrhée aiguë : examens", "multiple", 2,
    "Diarrhée aiguë : indications de la coproculture ?",
    ["Toxi-infection alimentaire collective", "Prothèse vasculaire", "Diarrhée au-delà de 3 jours malgré traitement"],
    ["Intestin", "Selles"],
    "Examens",
    "Examens complémentaires dans la diarrhée aiguë : coproculture si syndrome dysentérique, fièvre élevée, terrain fragile (immunodéprimé, prothèse vasculaire), toxi-infection alimentaire collective, diarrhée persistant plus de 3 jours malgré le traitement symptomatique ; examen parasitologique si retour de zone tropicale ou diarrhée persistante > 7 jours ; endoscopie exceptionnelle.",
    PILLY, saisie=multiple("+Toxi-infection alimentaire collective", "+Prothèse vasculaire", "+Diarrhée au-delà de 3 jours malgré traitement", "Diarrhée isolée de moins de 24 h", "Selles molles post-prandiales")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("diar-ov1-copro", "286-07", "biologie", "Dysenterie fébrile : examen", "unique", 3,
    "Diarrhée aiguë fébrile glairo-sanglante de l’adulte : examen à prescrire ?",
    ["Coproculture"],
    ["Syndrome dysentérique", "Shigella"],
    "Germe invasif",
    "Diarrhée aiguë : coproculture en cas de syndrome dysentérique, de fièvre, de terrain fragile (immunodépression, valvulopathie), de retour de voyage, de toxi-infection alimentaire collective ou de diarrhée persistant au-delà de 3 jours ; hémocultures si fièvre ; recherche de Clostridioides difficile après antibiotiques ; parasitologie des selles au retour de zone tropicale.",
    PILLY, saisie=unique("+Coproculture", "Coloscopie totale", "Échographie abdominale", "Sérologie amibienne")))
C(Carte("diar-ov1-gev", "286-12", "maladies", "Diarrhée hivernale du nourrisson", "unique", 3,
    "Nourrisson, diarrhée aqueuse et vomissements en hiver, sans sang ni forte fièvre ?",
    ["Gastro-entérite virale"],
    ["Épidémie", "Réhydratation orale"],
    "Hypothèse principale",
    "Diarrhée aiguë du nourrisson : cause virale dans la grande majorité des cas (rotavirus, norovirus, en épidémies hivernales) ; le risque est la déshydratation (pesée, perte de poids), prévenue par la solution de réhydratation orale ; penser à l’invagination (accès de pleurs, pâleur, rectorragies) et à une cause chirurgicale si les vomissements sont bilieux.",
    ESPGHAN, saisie=unique("+Gastro-entérite virale", "Invagination intestinale", "Sténose du pylore", "Intolérance au lactose")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-286-01", "286-11", "medicaments", "Diarrhée des antibiotiques", "unique", 4,
    "Diarrhée simple sous antibiotique, sans gravité : que faire ?",
    ["Arrêter l’antibiotique si possible"],
    ["Résolution spontanée", "Hydratation"],
    "Traitement",
    "La plupart des diarrhées post-antibiotiques sont bénignes et cèdent à l’arrêt.",
    ("ESCMID 2021 · Update of treatment guidance document for Clostridioides difficile infection. Clin Microbiol Infect 2021;27:S1-21", "https://doi.org/10.1016/j.cmi.2021.09.038"), saisie=unique("+Arrêter l’antibiotique si possible", "Ajouter un second antibiotique", "Coloscopie en urgence", "Jeûne complet")))
C(Carte("v70-286-02", "286-14", "prises-en-charge", "Diarrhée du nourrisson", "unique", 4,
    "SRO : comment préparer le sachet ?",
    ["Dans 200 mL d’eau"],
    ["Faible en minéraux", "Conservation 24 h"],
    "Prise en charge",
    "Un sachet dans 200 mL d’eau faiblement minéralisée, à proposer froid et à volonté.",
    ("ESPGHAN/ESPID · Evidence-based guidelines for the management of acute gastroenteritis in children in Europe, 2014", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Dans 200 mL d’eau", "Dans un biberon de lait", "Dans un litre d’eau", "Dans du jus de pomme")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-286-03", "286-10", "medicaments", "Diarrhée aiguë", "unique", 7,
    "Diarrhée aiguë : quel antisécrétoire intestinal prescrire ?",
    ["Racécadotril"],
    ["Inhibe l’enképhalinase", "Ne ralentit pas le transit"],
    "Traitement",
    "Contrairement au lopéramide, qui freine le transit.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Racécadotril", "Oméprazole", "Mésalazine", "Colestyramine")))
C(Carte("v70-286-04", "286-11", "medicaments", "Clostridioides difficile", "unique", 7,
    "Forme fulminante, iléus : par quelles voies donner la vancomycine ?",
    ["Orale et rectale"],
    ["Avec métronidazole IV", "Avis chirurgical"],
    "Traitement",
    "La vancomycine IV ne passe pas dans la lumière colique.",
    ("ESCMID 2021 · Update of treatment guidance document for Clostridioides difficile infection. Clin Microbiol Infect 2021;27:S1-21", "https://doi.org/10.1016/j.cmi.2021.09.038"), saisie=unique("+Orale et rectale", "Veineuse seule", "Musculaire", "Sous-cutanée")))
C(Carte("v70-286-05", "286-14", "prises-en-charge", "Diarrhée du nourrisson", "unique", 7,
    "Gastro-entérite, SRO vomi à répétition : quelle voie ensuite ?",
    ["Sonde nasogastrique"],
    ["Débit continu", "Avant la voie veineuse"],
    "Prise en charge",
    "Voie IV si troubles de conscience ou choc.",
    ("ESPGHAN/ESPID · Evidence-based guidelines for the management of acute gastroenteritis in children in Europe, 2014", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Sonde nasogastrique", "Intramusculaire", "Sous-cutanée", "Perfusion au scalp d’emblée")))
C(Carte("v70-286-06", "286-14", "medicaments", "Diarrhée du nourrisson", "unique", 6,
    "Gastro-entérite du nourrisson : quelle boisson sucrée proscrire ?",
    ["Soda"],
    ["Trop de sucre", "Pas assez de sel"],
    "Traitement",
    "L’eau pure seule est tout aussi inadaptée.",
    ("ESPGHAN/ESPID · Evidence-based guidelines for the management of acute gastroenteritis in children in Europe, 2014", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Soda", "SRO", "Lait maternel", "Lait habituel")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-286-07", "286-03", "sante-publique", "Diarrhée aiguë", "unique", 7,
    "Monde, enfants de moins de 5 ans : combien de décès annuels par diarrhée ?",
    ["Environ 450 000"],
    ["Troisième cause infantile", "Eau insalubre"],
    "Nombre",
    "SRO, vaccin rotavirus et allaitement les réduisent.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Environ 450 000", "Environ 4 500", "Environ 10 millions", "Environ 45 000")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-286-08", "286-08", "germes", "Toxi-infection alimentaire", "unique", 7,
    "Diplopie, bouche sèche, constipation après des conserves maison : quel germe ?",
    ["Clostridium botulinum"],
    ["Paralysie descendante", "Pas de fièvre"],
    "Microbiologie",
    "Sérum antitoxine et surveillance respiratoire.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Clostridium botulinum", "Escherichia coli O157", "Listeria", "Staphylococcus aureus")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-286-09", "286-04", "signes", "Diarrhée aiguë", "unique", 7,
    "Diarrhée après des moules crues : quel virus ?",
    ["Norovirus"],
    ["Vomissements en 24 à 48 h", "Cas groupés"],
    "Microbiologie",
    "Durée brève, très contagieux.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Norovirus", "Rotavirus", "Adénovirus 40", "Astrovirus")))
C(Carte("v70-286-10", "286-05", "etiologies", "Diarrhée aiguë", "unique", 7,
    "Diarrhée sanglante après amoxicilline sans C. difficile : quelle bactérie ?",
    ["Klebsiella oxytoca"],
    ["Côlon droit hémorragique", "Guérit à l’arrêt"],
    "Microbiologie",
    "Rectum épargné, pas de fausses membranes.",
    ("ESCMID 2021 · Update of treatment guidance document for Clostridioides difficile infection. Clin Microbiol Infect 2021;27:S1-21", "https://doi.org/10.1016/j.cmi.2021.09.038"), saisie=unique("+Klebsiella oxytoca", "Pseudomonas", "Citrobacter", "Proteus")))
C(Carte("v70-286-11", "286-07", "imagerie", "Diarrhée aiguë", "unique", 7,
    "Colite grave à C. difficile : quel examen évalue le mégacôlon ?",
    ["Scanner abdominal"],
    ["Côlon transverse > 6 cm", "Endoscopie dangereuse"],
    "Exploration",
    "Avis chirurgical conjoint.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Scanner abdominal", "Coloscopie totale", "Écho-endoscopie", "IRM pelvienne")))
C(Carte("v70-286-12", "286-10", "medicaments", "Diarrhée aiguë", "unique", 7,
    "Diarrhée du nourrisson : quelle quantité de soluté proposer au début ?",
    ["Petites gorgées répétées"],
    ["Toutes les 5 à 10 minutes", "À volonté ensuite"],
    "Traitement",
    "Sachet dans 200 mL d’eau.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Petites gorgées répétées", "Un litre d’un trait", "Un biberon toutes les six heures", "Rien pendant 24 h")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-286-13", "286-03", "sante-publique", "Diarrhée aiguë", "unique", 7,
    "Diarrhée aiguë en France : quelle cause domine l’hiver ?",
    ["Virale"],
    ["Norovirus, rotavirus", "Guérison rapide"],
    "Santé publique",
    "Été : Salmonella, Campylobacter.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Virale", "Bactérienne", "Parasitaire", "Médicamenteuse")))
C(Carte("v70-286-14", "286-06", "biologie", "Diarrhée nosocomiale", "unique", 7,
    "Diarrhée après 72 heures d’hôpital : quelle place pour la coproculture standard ?",
    ["Inutile sauf exception"],
    ["Chercher C. difficile", "Toxines, GDH"],
    "Biologie",
    "Épidémie, immunodéprimé : à discuter.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Inutile sauf exception", "Urgente et suffisante", "Répétée trois fois", "Remplacée par une biopsie")))
C(Carte("v70-286-15", "286-08", "sante-publique", "Toxi-infection alimentaire", "unique", 7,
    "TIAC : quel plat est typique de Clostridium perfringens ?",
    ["Viande en sauce réchauffée"],
    ["Cantine, refroidissement lent", "Diarrhée sans fièvre"],
    "Santé publique",
    "Incubation : 8 à 24 heures.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Viande en sauce réchauffée", "Œufs crus", "Huîtres", "Conserve maison")))
C(Carte("v70-286-16", "286-08", "signes", "Toxi-infection alimentaire", "unique", 7,
    "Flush, céphalées et urticaire dix minutes après du thon : quelle intoxication ?",
    ["Histamine"],
    ["Scombroïde", "Chaîne du froid rompue"],
    "Sémiologie",
    "Antihistaminique.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Histamine", "Ciguatera", "Botulisme", "Staphylocoque")))
C(Carte("v70-286-17", "286-09", "signes", "Déshydratation", "unique", 7,
    "Diarrhée et soif intense : quel secteur est déshydraté ?",
    ["Intracellulaire"],
    ["Muqueuses sèches", "Natrémie élevée"],
    "Sémiologie",
    "Pli cutané : extracellulaire.",
    ("ESPGHAN/ESPID · Evidence-based guidelines for the management of acute gastroenteritis in children in Europe, 2014", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Intracellulaire", "Extracellulaire", "Interstitiel", "Lymphatique")))
C(Carte("v71-286-01", "286-02", "signes", "Syndrome dysentérique", "unique", 4,
    "Syndrome dysentérique : quel segment digestif est atteint ?",
    ["Côlon"],
    ["Muqueuse ulcérée", "Rectum souvent touché"],
    "Siège",
    "La muqueuse colique et rectale est envahie : glaires, sang et faux besoins. Le syndrome cholériforme touche le grêle.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Côlon", "Estomac", "Duodénum", "Jéjunum")))
C(Carte("v71-286-02", "286-02", "signes", "Épreintes", "unique", 4,
    "Douleurs coliques suivies d’une envie impérieuse d’aller à la selle : quel terme ?",
    ["Épreintes"],
    ["Fosse iliaque gauche", "Atteinte rectosigmoïdienne"],
    "Terme",
    "Elles cèdent après l’émission. Le ténesme est une tension douloureuse permanente du rectum.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Épreintes", "Ténesme", "Pyrosis", "Méléna")))
C(Carte("v71-286-03", "286-02", "germes", "Dysenterie bactérienne", "unique", 5,
    "Selles glairo-sanglantes, fièvre, très faible inoculum : quelle bactérie ?",
    ["Shigella"],
    ["Transmission interhumaine", "Côlon"],
    "Bactérie",
    "Dix à cent bactéries suffisent, d’où les épidémies familiales. L’azithromycine est souvent utilisée.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Shigella", "Vibrio cholerae", "Bacillus cereus", "Staphylocoque doré")))
C(Carte("v71-286-04", "286-02", "signes", "Faux besoins et ténesme", "unique", 5,
    "Douleur anale contractive avec envie persistante : quel terme ?",
    ["Ténesme"],
    ["Syndrome rectal", "Tumeur ou rectite"],
    "Terme",
    "Les épreintes sont des coliques du cadre colique gauche précédant la selle.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Ténesme", "Épreinte", "Proctalgie", "Borborygme")))
C(Carte("v71-286-05", "286-02", "signes", "Siège de l’atteinte", "unique", 4,
    "Glaires, sang et douleurs expulsives : quel segment du tube digestif ?",
    ["Côlon"],
    ["Muqueuse envahie", "Leucocytes fécaux"],
    "Segment",
    "Une diarrhée hydrique abondante vient plutôt du grêle.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Côlon", "Grêle", "Estomac", "Œsophage")))
C(Carte("v71-286-06", "286-09", "mecanismes", "Secteur cellulaire", "unique", 5,
    "Quel secteur se vide quand la natrémie monte ?",
    ["Intracellulaire"],
    ["Soif", "Hypernatrémie"],
    "Secteur",
    "Pli cutané et hypotension traduisent, eux, une perte du secteur extracellulaire.",
    ("ESPGHAN/ESPID · Evidence-based guidelines for the management of acute gastroenteritis in children in Europe, 2014", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Intracellulaire", "Extracellulaire seul", "Interstitiel seul", "Plasmatique seul")))
C(Carte("v71-286-07", "286-09", "medicaments", "Boire ce qu’il faut", "unique", 2,
    "Gastro-entérite à 8 mois : quelle boisson prescrire dès les premières selles ?",
    ["Soluté de réhydratation orale"],
    ["Petites quantités fréquentes", "Allaitement poursuivi"],
    "Boisson",
    "Eau, sodas et jus n’ont ni assez de sel ni la bonne quantité de sucre.",
    ("ESPGHAN/ESPID · Evidence-based guidelines for the management of acute gastroenteritis in children in Europe, 2014", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Soluté de réhydratation orale", "Eau pure", "Soda dégazé", "Bouillon salé")))
C(Carte("v71-286-08", "286-09", "sante-publique", "Populations fragiles", "unique", 3,
    "Diarrhée banale : quels patients se déshydratent le plus vite ?",
    ["Âges extrêmes"],
    ["Nourrisson, vieillard", "Soif non exprimée"],
    "Patients",
    "Le premier ne peut demander à boire, le second ne ressent plus la soif.",
    ("ESPGHAN/ESPID · Evidence-based guidelines for the management of acute gastroenteritis in children in Europe, 2014", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Âges extrêmes", "Sportifs", "Adultes jeunes", "Adolescents")))
C(Carte("v71-286-09", "286-02", "signes", "Rectum irrité", "unique", 5,
    "Syndrome dysentérique : quel signe rectal accompagne les épreintes ?",
    ["Ténesme"],
    ["Faux besoins", "Glaires et sang"],
    "Signe",
    "C’est une tension douloureuse du rectum avec sensation de corps étranger.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Ténesme", "Encoprésie", "Prurit anal", "Fécalome")))
C(Carte("v71-286-10", "286-06", "biologie", "La mauvaise question au laboratoire", "unique", 3,
    "Selles liquides au cinquième jour d’un séjour : pourquoi ne pas chercher Salmonella ?",
    ["Inutile sauf exception"],
    ["Chercher C. difficile", "Règle des trois jours"],
    "Place",
    "On cherche plutôt Clostridioides difficile.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Inutile sauf exception", "Urgent dans l’heure", "Systématique chaque matin", "Obligatoire avant la sortie")))
C(Carte("v71-286-11", "286-13", "seuils", "Le poids d’avant la gastro", "unique", 1,
    "Quelle perte de poids impose une réhydratation à l’hôpital ?",
    ["≥ 10 %"],
    ["Yeux creux", "Pli cutané persistant"],
    "Seuil",
    "Le choc hypovolémique menace alors.",
    ("ESPGHAN/ESPID · Evidence-based guidelines for the management of acute gastroenteritis in children in Europe, 2014", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+≥ 10 %", "≥ 3 %", "≥ 20 %", "≥ 15 %")))
C(Carte("v71-286-12", "286-13", "seuils", "Trop petit pour attendre", "unique", 1,
    "Gastro-entérite : sous quel âge examiner systématiquement à l’hôpital ?",
    ["Moins de 3 mois"],
    ["Réserves faibles", "Fièvre possible"],
    "Âge",
    "Prématurité et dénutrition abaissent aussi le seuil d’inquiétude.",
    ("ESPGHAN/ESPID · Evidence-based guidelines for the management of acute gastroenteritis in children in Europe, 2014", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Moins de 3 mois", "Moins de 2 ans", "Moins de 12 mois", "Moins de 18 mois")))
C(Carte("v71-286-13", "286-10", "medicaments", "Laisser faire le temps", "unique", 1,
    "Gastro-entérite de l’adulte, sans fièvre ni sang : quelle place pour l’antibiothérapie ?",
    ["Non indiquée"],
    ["Origine virale fréquente", "Hydratation"],
    "Place",
    "L’hydratation suffit dans la plupart des cas.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Non indiquée", "Systématique trois jours", "Obligatoire après 24 heures", "Associée d’emblée au lopéramide")))
C(Carte("v71-286-14", "286-10", "medicaments", "Quand le sang s’en mêle", "unique", 2,
    "Syndrome dysentérique fébrile sévère après un voyage : quels antibiotiques au choix ?",
    ["Azithromycine ou fluoroquinolone"],
    ["Coproculture avant", "Shigelles et Campylobacter"],
    "Traitement",
    "On prélève une coproculture auparavant.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Azithromycine ou fluoroquinolone", "Amoxicilline ou pénicilline V", "Vancomycine ou linézolide", "Doxycycline ou rifampicine")))
C(Carte("v71-286-15", "286-10", "medicaments", "Un antibiotique dangereux", "unique", 2,
    "Souche productrice de shigatoxines dans une diarrhée sanglante : faut-il un antibiotique ?",
    ["Non, risque de SHU"],
    ["Libération de toxines", "Surveiller plaquettes et créatinine"],
    "Décision",
    "Il libérerait davantage de toxines.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Non, risque de SHU", "Oui, trois jours d’azithromycine", "Oui, dose unique de ciprofloxacine", "Oui, associé au lopéramide")))
C(Carte("v71-286-16", "286-10", "prises-en-charge", "Manger quand même", "unique", 1,
    "Diarrhée aiguë banale : que dire à un adulte qui veut jeûner ?",
    ["Alimentation poursuivie, adaptée"],
    ["Riz, carottes, bananes", "Boissons salées et sucrées"],
    "Conseil",
    "Le jeûne n’accélère pas la guérison.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Alimentation poursuivie, adaptée", "Jeûne strict de trois jours", "Régime lacté exclusif", "Bouillon seul une semaine")))
C(Carte("v71-286-17", "286-10", "medicaments", "Freiner l’eau, pas l’intestin", "unique", 2,
    "Inhibiteur de l’enképhalinase intestinale : quelle molécule soulage la diarrhée aiguë ?",
    ["Racécadotril"],
    ["Sans ralentir le transit", "Trois prises par jour"],
    "Médicament",
    "Il ne ralentit pas le transit.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Racécadotril", "Lopéramide", "Dompéridone", "Macrogol")))
C(Carte("v71-286-18", "286-10", "prises-en-charge", "Une cuillère toutes les cinq minutes", "unique", 1,
    "Quelle modalité évite de faire vomir au début de la réhydratation ?",
    ["Petites gorgées répétées"],
    ["Toutes les 5 minutes", "Puis à volonté"],
    "Modalité",
    "On augmente ensuite à volonté.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Petites gorgées répétées", "Biberon entier d’un trait", "Perfusion d’emblée", "Deux prises par jour")))
C(Carte("v71-286-19", "286-14", "prises-en-charge", "Un sachet plutôt qu’une perfusion", "unique", 1,
    "Nourrisson de 8 mois, diarrhée, perte de 6 % du poids, conscient : quel traitement d’abord ?",
    ["Soluté de réhydratation orale"],
    ["À volonté, petites quantités", "Pesée répétée"],
    "Traitement",
    "On le propose à volonté, en petites quantités.",
    ("ESPGHAN/ESPID · Evidence-based guidelines for the management of acute gastroenteritis in children in Europe, 2014", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Soluté de réhydratation orale", "Perfusion de glucosé", "Lopéramide", "Antibiotique")))
C(Carte("v71-286-20", "286-14", "prises-en-charge", "Trop de sucre, pas assez de sel", "unique", 1,
    "Nourrisson qui a la diarrhée : quelle boisson pétillante souvent donnée à tort l’aggrave ?",
    ["Soda"],
    ["Osmolarité élevée", "Presque pas de sodium"],
    "Boisson",
    "Elle est hyperosmolaire et pauvre en sodium.",
    ("ESPGHAN/ESPID · Evidence-based guidelines for the management of acute gastroenteritis in children in Europe, 2014", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Soda", "Soluté de réhydratation", "Lait maternel", "Eau de source")))
C(Carte("v71-286-21", "286-14", "prises-en-charge", "Cuillère après cuillère", "unique", 2,
    "Bébé qui rejette le soluté bu d’un trait : quelle nouvelle façon de le proposer ?",
    ["SRO par petites gorgées fréquentes"],
    ["Toutes les cinq minutes environ", "Boisson fraîche"],
    "Modalité",
    "Toutes les cinq minutes, frais.",
    ("ESPGHAN/ESPID · Evidence-based guidelines for the management of acute gastroenteritis in children in Europe, 2014", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+SRO par petites gorgées fréquentes", "Grand biberon toutes les six heures", "Jeûne de douze heures", "Antiémétique systématique")))
C(Carte("v71-286-22", "286-14", "prises-en-charge", "Une dose, un volume", "unique", 2,
    "Sachet de SRO acheté en pharmacie : dans quelle quantité de liquide le diluer ?",
    ["Dans 200 mL d’eau"],
    ["Eau faiblement minéralisée", "Conserver au frais 24 heures"],
    "Préparation",
    "On le garde au frais, 24 heures au plus.",
    ("ESPGHAN/ESPID · Evidence-based guidelines for the management of acute gastroenteritis in children in Europe, 2014", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Dans 200 mL d’eau", "Dans 50 mL d’eau", "Dans 1 L d’eau", "Dans 200 mL de lait")))
C(Carte("v71-286-23", "286-04", "mecanismes", "La muqueuse attaquée", "unique", 1,
    "Shigelle et muqueuse colique : quel mécanisme de diarrhée ?",
    ["Invasif"],
    ["Leucocytes dans les selles", "Coproculture utile"],
    "Mécanisme",
    "Les bactéries pénètrent dans l’épithélium et le détruisent.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Invasif", "Osmotique", "Moteur", "Sécrétoire par toxine")))
C(Carte("v71-286-24", "286-04", "mecanismes", "Fuite d’eau sans blessure", "unique", 1,
    "Choléra : par quel mécanisme l’eau fuit-elle dans l’intestin ?",
    ["Toxinique"],
    ["AMP cyclique augmenté", "Muqueuse intacte"],
    "Mécanisme",
    "Le risque immédiat est la déshydratation.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Toxinique", "Invasif", "Osmotique", "Moteur")))
C(Carte("v71-286-25", "286-04", "germes", "Le virus des croisières", "unique", 1,
    "Quel virus provoque des épidémies de vomissements sur les paquebots ?",
    ["Norovirus"],
    ["Très contagieux", "Résiste aux solutions hydroalcooliques"],
    "Virus",
    "Le lavage des mains à l’eau et au savon est nécessaire.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Norovirus", "Virus de l’hépatite A", "Cytomégalovirus", "Parvovirus B19")))
C(Carte("v71-286-26", "286-09", "signes", "Le lange reste sec", "unique", 1,
    "Déshydratation globale : quel signe urinaire l’accompagne ?",
    ["Une oligurie"],
    ["Rein fonctionnel", "Urines concentrées"],
    "Signe",
    "La natriurèse est alors effondrée.",
    ("ESPGHAN/ESPID · Evidence-based guidelines for the management of acute gastroenteritis in children in Europe, 2014", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Une oligurie", "Une hématurie", "Une pyurie", "Une énurésie")))
C(Carte("v71-286-27", "286-09", "signes", "Le regard enfoncé", "unique", 1,
    "Diarrhée aiguë profuse : que voit-on au visage d’un patient déshydraté ?",
    ["Des yeux creux"],
    ["Soif", "Pli cutané"],
    "Signe",
    "Des troubles de conscience signent la gravité.",
    ("ESPGHAN/ESPID · Evidence-based guidelines for the management of acute gastroenteritis in children in Europe, 2014", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Des yeux creux", "Des paupières gonflées", "Des joues rouges", "Des lèvres bleues")))
C(Carte("v71-286-28", "286-09", "complications", "Le rein manque d’eau", "unique", 2,
    "Signes et conséquences d’une déshydratation globale : quel retentissement sur la créatinine ?",
    ["Une insuffisance rénale fonctionnelle"],
    ["Urée très élevée", "Natriurèse basse"],
    "Conséquence",
    "Elle régresse avec la réhydratation.",
    ("ESPGHAN/ESPID · Evidence-based guidelines for the management of acute gastroenteritis in children in Europe, 2014", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Une insuffisance rénale fonctionnelle", "Une néphropathie lupique", "Une nécrose papillaire", "Un syndrome néphrotique")))
C(Carte("v71-286-29", "286-09", "medicaments", "Cuillère après cuillère", "unique", 1,
    "Déshydratation au cours d’une diarrhée aiguë : quel mode de prise du SRO ?",
    ["En petites quantités fractionnées"],
    ["Toutes les cinq minutes", "Même s’il vomit"],
    "Façon",
    "On reprend vite l’alimentation habituelle.",
    ("ESPGHAN/ESPID · Evidence-based guidelines for the management of acute gastroenteritis in children in Europe, 2014", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+En petites quantités fractionnées", "En un seul biberon", "En perfusion rapide", "Mélangé au lait")))
C(Carte("v71-286-30", "286-07", "imagerie", "Ne pas insuffler", "unique", 7,
    "Choc et ventre météorisé après antibiotiques : quel examen mesure le côlon ?",
    ["Un scanner abdominal"],
    ["Plus de 6 cm", "Avis chirurgical"],
    "Examen",
    "L’endoscopie exposerait à une perforation.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Un scanner abdominal", "Une coloscopie totale", "Un lavement baryté", "Une échographie rénale")))
C(Carte("v71-286-31", "286-11", "medicaments", "Par les deux bouts", "unique", 7,
    "C. difficile avec arrêt du transit : comment faire arriver la vancomycine au côlon ?",
    ["Par voies orale et rectale"],
    ["Métronidazole IV associé", "Lavements"],
    "Administration",
    "La chirurgie se discute en l’absence d’amélioration.",
    ("ESCMID 2021 · Update of treatment guidance document for Clostridioides difficile infection. Clin Microbiol Infect 2021;27:S1-21", "https://doi.org/10.1016/j.cmi.2021.09.038"), saisie=unique("+Par voies orale et rectale", "Par voie intraveineuse seule", "Par voie sous-cutanée", "Par voie inhalée")))
C(Carte("v71-286-32", "286-08", "germes", "Des pupilles et des bocaux", "unique", 7,
    "Paralysie descendante sans fièvre après un repas : quelle bactérie ?",
    ["Clostridium botulinum"],
    ["Mydriase", "Jambon artisanal"],
    "Bactérie",
    "L’antitoxine se demande au centre antipoison.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Clostridium botulinum", "Clostridium perfringens", "Listeria monocytogenes", "Campylobacter jejuni")))
C(Carte("v71-286-33", "286-08", "germes", "La cantine du lendemain", "unique", 7,
    "Coliques et diarrhée 12 h après un repas : quel plat accuser ?",
    ["Viande en sauce réchauffée"],
    ["Clostridium perfringens", "Grande marmite"],
    "Plat",
    "Le refroidissement lent laisse les spores germer.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Viande en sauce réchauffée", "Mayonnaise maison", "Huîtres crues", "Riz frit")))
C(Carte("v71-286-34", "286-08", "mecanismes", "Un poisson mal réfrigéré", "unique", 7,
    "Maquereau mal conservé, visage rouge en quelques minutes : quelle amine ?",
    ["Histamine"],
    ["Fausse allergie", "Goût poivré"],
    "Substance",
    "Un antihistaminique suffit le plus souvent.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Histamine", "Sérotonine", "Dopamine", "Tyramine")))
C(Carte("v71-286-35", "286-03", "sante-publique", "Un fléau évitable", "unique", 7,
    "Diarrhée : combien de jeunes enfants tue-t-elle par an dans le monde ?",
    ["Environ 450 000"],
    ["Moins de 5 ans", "SRO et eau potable"],
    "Nombre",
    "Le vaccin contre le rotavirus a fait baisser ce chiffre.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Environ 450 000", "Environ 4 500", "Environ 45 000", "Environ 45 millions")))
C(Carte("v71-286-36", "286-03", "germes", "L’hiver des toilettes", "unique", 7,
    "Gastro-entérite aiguë hivernale : quelle origine le plus souvent ?",
    ["Virale"],
    ["Contagion familiale", "Guérison en 3 jours"],
    "Origine",
    "Aucune coproculture n’est utile dans ce cas.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+Virale", "Bactérienne", "Parasitaire", "Toxique")))
C(Carte("v71-286-37", "286-05", "maladies", "Après une boîte de comprimés", "unique", 6,
    "Amoxicilline et selles molles sans fièvre : que retenir en premier ?",
    ["Diarrhée bénigne sans germe identifié"],
    ["Cède à l’arrêt", "Toxines non cherchées"],
    "Diagnostic",
    "On cherche C. difficile si fièvre ou selles nombreuses.",
    ("ESCMID 2021 · Update of treatment guidance document for Clostridioides difficile infection. Clin Microbiol Infect 2021;27:S1-21", "https://doi.org/10.1016/j.cmi.2021.09.038"), saisie=unique("+Diarrhée bénigne sans germe identifié", "Colite pseudomembraneuse sévère", "Colite ischémique débutante", "Salmonellose mineure")))
C(Carte("v71-286-38", "286-11", "prises-en-charge", "Un effet attendu", "unique", 4,
    "Trois selles molles sous amoxicilline, sans fièvre ni douleur : que faire ?",
    ["Arrêter l’antibiotique si possible"],
    ["Bénigne", "Réhydratation"],
    "Conduite",
    "La recherche de C. difficile se fait en cas de gravité ou de persistance.",
    ("ESCMID 2021 · Update of treatment guidance document for Clostridioides difficile infection. Clin Microbiol Infect 2021;27:S1-21", "https://doi.org/10.1016/j.cmi.2021.09.038"), saisie=unique("+Arrêter l’antibiotique si possible", "Ajouter du métronidazole", "Demander une coloscopie", "Prescrire du lopéramide")))
C(Carte("v71-286-39", "286-01", "seuils", "Entre deux et quatre semaines", "unique", 4,
    "Diarrhée persistante : au-delà de quelle durée le terme s’applique-t-il ?",
    ["14 jours"],
    ["Entre l’aiguë et la chronique", "Parasites à chercher"],
    "Durée",
    "Au-delà de quatre semaines, on parle de diarrhée chronique.",
    ("CMIT · E. Pilly, ECN Pilly, diarrhées infectieuses et TIAC", "https://www.infectiologie.com"), saisie=unique("+14 jours", "3 jours", "6 semaines", "3 mois")))
