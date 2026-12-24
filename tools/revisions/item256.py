"""Item 256 · Aptitude au sport chez l’adulte et l’enfant ; besoins nutritionnels chez le sportif."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SFMES = ("Société française de médecine de l’exercice et du sport · Référentiel, item 256 Aptitude au sport", "https://www.sfmes.org")
CODE = ("Code du sport · Articles L231-2 et suivants, D231-1-1 à D231-1-5 (certificat médical et questionnaire de santé)", "https://www.legifrance.gouv.fr")
SFC = ("Société française de cardiologie · Recommandations du club des cardiologues du sport, ECG de repos du sportif", "https://www.sfcardio.fr")

LOT = Lot(items=[256], theme={256: "prevention"}, icone={256: "heart"}, etiquette={256: "Aptitude au sport"})
C = LOT.cartes.append

C(Carte("apsp-certificat", "256-01", "sante-publique", "Certificat d’absence de contre-indication", "truefalse", 2,
    "Vrai ou faux sur le certificat d’absence de contre-indication au sport ?",
    ["Mineur : questionnaire de santé suffit en général"],
    ["Autoévaluation", "Contraintes particulières"],
    "Questionnaire",
    "Certificat d’absence de contre-indication : exigé pour certaines disciplines à contraintes particulières (sports de combat avec mise hors de combat, plongée, alpinisme en altitude, sports mécaniques, parachutisme, tir) avec un examen spécifique. Mineurs (depuis 2021) : le questionnaire de santé, rempli avec les parents, remplace le certificat pour la licence et les compétitions, sauf réponse positive (certificat alors nécessaire). Adultes : selon les fédérations depuis 2022 (certificat initial ou questionnaire de santé au renouvellement). Le certificat engage la responsabilité du médecin et suppose un examen.",
    CODE, saisie=vrai_faux("V Les sports à contraintes particulières exigent un certificat | Les sports à contraintes particulières dispensent de certificat", "V Une réponse positive au questionnaire impose une consultation | Une réponse positive au questionnaire dispense de consultation", "F Un certificat est exigé chaque année chez l’enfant | Un questionnaire remplace le certificat annuel chez l’enfant", "F Le certificat peut être délivré sans examen | Le certificat exige un examen")))
C(Carte("apsp-scolaire", "256-02", "sante-publique", "Sport en milieu scolaire", "truefalse", 3,
    "Vrai ou faux sur l’éducation physique et sportive à l’école ?",
    ["Obligatoire, pas de certificat d’aptitude"],
    ["Dispense", "Partielle"],
    "Inaptitude",
    "L’éducation physique et sportive (EPS) est obligatoire et ne nécessite pas de certificat d’aptitude. Le médecin peut délivrer un certificat d’inaptitude, totale ou partielle, temporaire ou définitive, en précisant les activités ou les gestes contre-indiqués (inaptitude partielle privilégiée, pour permettre une pratique adaptée). Au-delà de 3 mois, le médecin scolaire est informé. Le sport scolaire facultatif (UNSS) suit les règles des licences.",
    CODE, saisie=vrai_faux("V L’EPS ne requiert pas de certificat d’aptitude | L’EPS requiert un certificat d’aptitude", "V Une inaptitude partielle est privilégiée | Une inaptitude totale est privilégiée", "F Le médecin doit délivrer une inaptitude totale ou rien", "F L’EPS est facultative | L’EPS est obligatoire")))
C(Carte("apsp-examen-adulte", "256-03", "signes", "Examen de non-contre-indication de l’adulte", "multi", 2,
    "Éléments de l’examen de non-contre-indication au sport chez l’adulte ?",
    ["Interrogatoire cardiovasculaire"],
    ["ECG", "Souffle"],
    "Cœur d’abord",
    "Examen de l’adulte : interrogatoire (antécédents personnels et familiaux de mort subite ou de cardiopathie avant 50 ans, symptômes à l’effort, facteurs de risque, traitements, dopage), examen cardiovasculaire (pression artérielle aux deux bras, auscultation cardiaque debout et couché, pouls fémoraux), examen pulmonaire, ostéoarticulaire, vision. ECG de repos recommandé lors de la première licence entre 12 et 35 ans puis tous les 3 ans jusqu’à 20 ans et tous les 5 ans jusqu’à 35 ans (SFC). Après 35 ans (homme) ou 45 ans (femme) avec facteurs de risque et reprise d’une activité intense : épreuve d’effort.",
    SFC, saisie=multiple("+Antécédents familiaux de mort subite", "+Symptômes à l’effort", "+Auscultation cardiaque", "+Pression artérielle", "Échographie cardiaque", "Épreuve d’effort systématique avant tout sport")))
C(Carte("apsp-examen-enfant", "256-04", "signes", "Examen de l’enfant sportif", "multi", 3,
    "Points spécifiques de l’examen de l’enfant sportif ?",
    ["Croissance et puberté"],
    ["Scoliose", "Calendrier vaccinal"],
    "Spécificité pédiatrique",
    "Examen de l’enfant : courbes de croissance staturo-pondérale et stade pubertaire, examen du rachis (scoliose), des articulations et des zones d’insertion tendineuse (apophysites), examen cardiovasculaire (souffle, pression artérielle, pouls fémoraux), vision, vaccinations, volume d’entraînement, sommeil, alimentation (troubles du comportement alimentaire dans les sports à catégories de poids ou esthétiques), signes de surentraînement.",
    SFMES, saisie=multiple("+Courbe de croissance", "+Stade pubertaire", "+Examen du rachis", "+Volume d’entraînement", "Densitométrie osseuse", "Scanner du rachis systématique")))
C(Carte("apsp-ci", "256-05", "maladies", "Contre-indications à la pratique sportive", "multi", 1,
    "Contre-indications à la pratique sportive intense ?",
    ["Cardiomyopathie hypertrophique"],
    ["Mort subite", "Cœur"],
    "Cardiaques",
    "Contre-indications (souvent relatives, à adapter au sport) : cardiopathies à risque de mort subite (cardiomyopathie hypertrophique, dysplasie arythmogène du ventricule droit, syndrome du QT long, Brugada, rétrécissement aortique serré, anomalies coronaires), myocardite ou péricardite récente (arrêt pendant 3 à 6 mois), HTA sévère non contrôlée, fièvre et infection aiguë, insuffisance respiratoire sévère, épilepsie non contrôlée pour certains sports, décollement de rétine pour les sports de contact, troubles de l’hémostase pour les sports de contact. L’asthme contrôlé et le diabète équilibré ne contre-indiquent pas le sport.",
    SFC, saisie=multiple("+Cardiomyopathie hypertrophique", "+Myocardite récente", "+Syndrome du QT long", "+Fièvre aiguë", "Asthme contrôlé", "Entorse ancienne de la cheville")))
C(Carte("apsp-benefices", "256-06", "complications", "Bénéfices et risques du sport", "sort", 1,
    "Bénéfice ou risque de la pratique sportive ?",
    ["Mort subite à l’effort : risque"],
    ["Prévention", "Traumatisme"],
    "Balance favorable",
    "Bénéfices : réduction de la mortalité et des maladies cardiovasculaires, du diabète de type 2, de l’obésité, de certains cancers, de l’ostéoporose, de la dépression ; amélioration du sommeil, de la qualité de vie, des fonctions cognitives, de la socialisation ; chez l’enfant, développement moteur et capital osseux. Risques : traumatismes (entorses, fractures, commotions cérébrales), lésions de surmenage (tendinopathies, fractures de fatigue), mort subite (rare, cardiopathie méconnue), dopage, troubles du comportement alimentaire, syndrome de surentraînement. La balance bénéfice-risque est très favorable.",
    SFMES, saisie=tri("Bénéfice", "Risque", a=["Moins de maladies cardiovasculaires", "Meilleure densité osseuse", "Moins de dépression"], b=["Mort subite à l’effort", "Fracture de fatigue", "Commotion cérébrale"])))
C(Carte("apsp-enfant-pathologies", "256-07", "maladies", "Pathologies du sport chez l’enfant", "match", 2,
    "Associez chaque pathologie de l’enfant sportif à sa localisation.",
    ["Maladie d’Osgood-Schlatter → tubérosité tibiale antérieure"],
    ["Apophysite", "Cartilage de croissance"],
    "Apophysites",
    "Pathologies de l’enfant sportif : apophysites de croissance par traction tendineuse répétée sur un noyau d’ossification (Osgood-Schlatter à la tubérosité tibiale antérieure, Sever au calcanéum, Sinding-Larsen à la pointe de la rotule), fractures-décollements épiphysaires (cartilage de croissance), ostéochondrites, spondylolyse (gymnastique, extension du rachis), commotions cérébrales, triade de la sportive (troubles alimentaires, aménorrhée, ostéoporose), surentraînement.",
    SFMES, saisie=appariement(("Osgood-Schlatter", "Tubérosité tibiale antérieure"), ("Maladie de Sever", "Calcanéum"), ("Sinding-Larsen", "Pointe de la rotule"), ("Spondylolyse", "Isthme vertébral lombaire"))))
C(Carte("apsp-nutrition-adulte", "256-08", "prises-en-charge", "Besoins nutritionnels du sportif adulte", "truefalse", 2,
    "Vrai ou faux sur les besoins nutritionnels du sportif adulte ?",
    ["Hydratation avant, pendant et après l’effort"],
    ["Glucides", "Protéines"],
    "Équilibre",
    "Sportif adulte : apport énergétique adapté à la dépense, glucides majoritaires (45 à 55 % ou plus, carburant de l’effort), protéines 1,2 à 1,7 g/kg/j selon l’activité (au-delà, aucun bénéfice), lipides de qualité, hydratation avant, pendant et après l’effort (la soif apparaît tardivement), apports en fer (surtout femmes et sports d’endurance), calcium, vitamine D. Les compléments alimentaires sont le plus souvent inutiles et exposent au dopage involontaire.",
    SFMES, saisie=vrai_faux("V L’hydratation se fait avant, pendant et après l’effort | L’hydratation se fait seulement après l’effort", "V Les glucides sont le carburant principal | Les protéines sont le carburant principal", "F Des protéines à 4 g/kg/j améliorent la performance | Des apports protéiques très élevés n’améliorent pas la performance", "F Les compléments alimentaires sont indispensables | Les compléments alimentaires sont rarement nécessaires")))
C(Carte("apsp-nutrition-enfant", "256-09", "prises-en-charge", "Besoins nutritionnels de l’enfant sportif", "truefalse", 3,
    "Vrai ou faux sur l’alimentation de l’enfant sportif ?",
    ["Couvrir croissance et activité"],
    ["Petit-déjeuner", "Restriction"],
    "Croissance",
    "Enfant sportif : apports couvrant à la fois les besoins de croissance et de l’activité, alimentation variée en 4 repas (petit-déjeuner indispensable, goûter avant l’entraînement), calcium et vitamine D (capital osseux), fer, hydratation à l’eau (pas de boissons énergisantes), pas de régime restrictif ni de compléments protéinés ; surveillance de la courbe de croissance et repérage des troubles alimentaires dans les sports à catégories de poids ou esthétiques (gymnastique, danse).",
    SFMES, saisie=vrai_faux("V Les besoins de croissance s’ajoutent à ceux de l’activité", "V Le petit-déjeuner est indispensable | Le petit-déjeuner est superflu", "F Les boissons énergisantes sont conseillées | Les boissons énergisantes sont déconseillées", "F Un régime restrictif améliore la performance de l’enfant | Un régime restrictif nuit à la croissance de l’enfant")))
C(Carte("apsp-endurance-force", "256-10", "prises-en-charge", "Endurance et développement musculaire", "sort", 2,
    "Particularité nutritionnelle des sports d’endurance ou du développement musculaire ?",
    ["Recharge glucidique avant l’épreuve : endurance"],
    ["Glycogène", "Protéines après l’effort"],
    "Glycogène ou protéines",
    "Endurance : stocks de glycogène déterminants, alimentation riche en glucides les jours précédant une épreuve longue (recharge glucidique), boissons glucido-électrolytiques pendant les efforts de plus d’une heure, hydratation, apports en fer, risque d’hyponatrémie en cas d’apports d’eau excessifs. Développement musculaire : apport protéique suffisant (jusqu’à 1,7 g/kg/j environ), réparti sur la journée avec une prise peu après l’effort, apport énergétique positif modéré ; inutilité des doses massives de protéines.",
    SFMES, saisie=tri("Endurance", "Développement musculaire", a=["Recharge glucidique", "Boisson glucidique pendant l’effort", "Risque d’hyponatrémie"], b=["Protéines réparties sur la journée", "Prise protéique après la séance"])))
C(Carte("apsp-alerte-cv", "256-11", "signes", "Signes cardiovasculaires d’alerte chez le sportif", "multi", 1,
    "Symptômes à l’effort imposant un bilan cardiologique ?",
    ["Douleur thoracique à l’effort"],
    ["Perte de connaissance", "Rythme"],
    "Règles d’or",
    "Rechercher à l’interrogatoire : antécédents familiaux de mort subite ou de cardiopathie avant 50 ans, facteurs de risque cardiovasculaire, et symptômes à l’effort : douleur thoracique, dyspnée anormale, palpitations, malaise ou syncope (surtout à l’effort), baisse inexpliquée des performances. Les 10 règles d’or du club des cardiologues du sport demandent de signaler ces symptômes et de ne pas pratiquer en cas de fièvre. Ces signes imposent l’arrêt de l’activité et un bilan cardiologique (ECG, échocardiographie, épreuve d’effort).",
    SFC, saisie=multiple("+Douleur thoracique à l’effort", "+Syncope à l’effort", "+Palpitations", "+Dyspnée anormale", "Courbatures le lendemain", "Soif après l’effort")))
C(Carte("apsp-ancien", "256-01", "methodologie", "Certificat sportif : avant et maintenant", "sort", 3,
    "Règle ancienne ou règle actuelle pour le certificat sportif ?",
    ["Certificat annuel pour chaque licence d’enfant : ancienne"],
    ["Questionnaire", "2021"],
    "Questionnaire de santé",
    "Avant 2016 : certificat médical annuel exigé pour toute licence sportive. De 2016 à 2021 : certificat valable 3 ans, avec questionnaire QS-Sport pour les renouvellements intermédiaires. Depuis 2021 pour les mineurs, puis 2022 pour les adultes selon les fédérations : le questionnaire de santé remplace le certificat (sauf réponse positive et disciplines à contraintes particulières). Certains supports anciens mentionnent encore le certificat annuel obligatoire.",
    CODE, saisie=tri("Ancienne", "Actuelle", a=["Certificat annuel pour chaque licence", "Certificat obligatoire pour tout mineur"], b=["Questionnaire de santé pour le mineur", "Certificat si réponse positive au questionnaire"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "apsp-scolaire": "edn-256-02-v58",
    "apsp-ci": "edn-256-05-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 16) ---
C(Carte("apsp-r-reg1", "256-11", "signes", "Sport : symptômes d’alerte", "multiple", 4,
    "Sportif : symptômes à signaler selon les règles d’or ?",
    ["Douleur thoracique", "Palpitations", "Malaise à l’effort", "Baisse inexpliquée des performances"],
    ["Cardiologues", "Arrêt"],
    "Interrogatoire",
    "Rechercher à l’interrogatoire : douleur thoracique, dyspnée inhabituelle, palpitations, malaise à l’effort ou juste après, baisse inexpliquée des performances ; antécédents familiaux de mort subite ; facteurs de risque cardiovasculaire. Les 10 règles d’or du club des cardiologues du sport demandent de signaler ces symptômes ; ils imposent l’arrêt de l’activité.",
    SFC, saisie=multiple("+Douleur thoracique", "+Palpitations", "+Malaise à l’effort", "+Baisse inexpliquée des performances", "Courbatures à J2", "Soif après l’effort")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("apsp-i-ci1", "256-05", "prises-en-charge", "Contre-indications au sport", "multiple", 4,
    "Certificat de non-contre-indication : situations qui l’interdisent ?",
    ["Cardiopathie à risque de mort subite", "Myocardite récente", "Épilepsie non contrôlée pour certains sports", "Décollement de rétine pour les sports de contact"],
    ["Certificat", "Cardiologie"],
    "Contre-indications",
    "Contre-indications : cardiopathies à risque de mort subite (cardiomyopathie hypertrophique, dysplasie arythmogène du ventricule droit, canalopathies), myocardite (arrêt pendant 3 à 6 mois), épilepsie non contrôlée pour certains sports (plongée, escalade), décollement de rétine pour les sports de contact, infection fébrile. L’asthme contrôlé et le diabète équilibré ne contre-indiquent pas le sport.",
    SFC, saisie=multiple("+Cardiopathie à risque de mort subite", "+Myocardite récente", "+Épilepsie non contrôlée pour certains sports", "+Décollement de rétine pour les sports de contact", "Diabète équilibré", "Asthme contrôlé")))
C(Carte("apsp-i-ci2", "256-05", "seuils", "Myocardite et sport", "unique", 4,
    "Myocardite aiguë chez un sportif : durée d’arrêt du sport ?",
    ["3 à 6 mois"],
    ["Mort subite", "IRM"],
    "Reprise",
    "Après une myocardite, arrêt du sport de compétition pendant 3 à 6 mois, avec reprise après réévaluation (ECG, échocardiographie, Holter, épreuve d’effort, IRM).",
    SFC, saisie=unique("+3 à 6 mois", "1 semaine", "2 ans", "15 jours")))
C(Carte("apsp-i-ci3", "256-05", "maladies", "Cardiopathies et mort subite du sportif", "multiple", 4,
    "Cardiopathies à risque de mort subite du sportif ?",
    ["Cardiomyopathie hypertrophique", "Dysplasie arythmogène du ventricule droit", "Anomalie de naissance des coronaires", "Syndrome du QT long"],
    ["Effort", "Jeune"],
    "Mort subite",
    "Avant 35 ans : cardiomyopathie hypertrophique, dysplasie arythmogène du ventricule droit, anomalies de naissance des coronaires, canalopathies (QT long, Brugada), myocardite. Après 35 ans : maladie coronaire.",
    SFC, saisie=multiple("+Cardiomyopathie hypertrophique", "+Dysplasie arythmogène du ventricule droit", "+Anomalie de naissance des coronaires", "+Syndrome du QT long", "Bloc de branche droit incomplet", "Bradycardie sinusale du sportif")))
C(Carte("apsp-i-ben1", "256-06", "sante-publique", "Sport : bénéfices et risques", "match", 4,
    "Effet du sport et catégorie : appariez.",
    ["Appariement"],
    ["Balance", "Pratique"],
    "Sport",
    "Bénéfices : réduction de la mortalité, du diabète de type 2, de certains cancers, amélioration du sommeil et de l’humeur. Risques : traumatismes, mort subite (rare), troubles du comportement alimentaire et dopage chez les sportifs intensifs, aménorrhée de la sportive. La balance bénéfice-risque est très favorable.",
    SFMES, saisie=appariement(("Amélioration du sommeil", "Bénéfice"), ("Troubles du comportement alimentaire", "Risque"), ("Réduction de la mortalité", "Bénéfice majeur"), ("Mort subite", "Risque rare"))))
C(Carte("apsp-i-ben2", "256-06", "complications", "Sport intensif : risques", "multiple", 4,
    "Sport intensif : risques ?",
    ["Troubles du comportement alimentaire", "Aménorrhée de la sportive", "Fractures de fatigue", "Dopage"],
    ["Compétition", "Adolescent"],
    "Risques",
    "Risques du sport intensif : traumatismes et fractures de fatigue, troubles du comportement alimentaire, triade de la sportive (aménorrhée, ostéoporose, TCA), dopage, surentraînement, mort subite rare.",
    SFMES, saisie=multiple("+Troubles du comportement alimentaire", "+Aménorrhée de la sportive", "+Fractures de fatigue", "+Dopage", "Augmentation de la mortalité globale", "Diabète de type 2")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("apsp-a-enf1", "256-07", "maladies", "Pathologies de l’enfant sportif", "match", 3,
    "Pathologie et mécanisme : appariez.",
    ["Appariement"],
    ["Enfant", "Pratique"],
    "Pathologies",
    "Apophysites de croissance (Osgood-Schlatter, Sever) : traction tendineuse répétée sur un noyau d’ossification. Fractures-décollements épiphysaires : atteinte du cartilage de croissance. Spondylolyse : extension du rachis répétée (gymnastique). Commotions cérébrales : sports de contact.",
    SFMES, saisie=appariement(("Osgood-Schlatter", "Traction sur l’apophyse"), ("Décollement épiphysaire", "Cartilage de croissance"), ("Spondylolyse", "Hyperextension rachidienne"), ("Commotion", "Sport de contact"))))
C(Carte("apsp-a-enf2", "256-07", "maladies", "Osgood-Schlatter", "unique", 2,
    "Douleur de la tubérosité tibiale antérieure chez un jeune footballeur : diagnostic ?",
    ["Maladie d’Osgood-Schlatter"],
    ["Apophysite", "Genou"],
    "Pathologie",
    "La maladie d’Osgood-Schlatter est une apophysite de croissance de la tubérosité tibiale antérieure, par traction répétée du tendon rotulien.",
    SFMES, saisie=unique("+Maladie d’Osgood-Schlatter", "Maladie de Sever", "Ostéochondrite disséquante", "Rupture du ligament croisé")))
C(Carte("apsp-a-enf3", "256-07", "maladies", "Maladie de Sever", "unique", 3,
    "Talalgie d’effort chez un enfant de {8-12} ans : apophysite ?",
    ["Maladie de Sever"],
    ["Calcanéum", "Croissance"],
    "Pathologie",
    "La maladie de Sever est une apophysite calcanéenne postérieure, par traction du tendon d’Achille chez l’enfant sportif.",
    SFMES, saisie=unique("+Maladie de Sever", "Maladie d’Osgood-Schlatter", "Maladie de Sinding-Larsen", "Fracture de fatigue du 2e métatarsien")))
C(Carte("apsp-a-ekg1", "256-04", "signes", "Examen de non-contre-indication de l’enfant", "multiple", 3,
    "Certificat sportif de l’enfant : éléments d’examen ?",
    ["Pouls fémoraux", "Recherche d’une scoliose", "Pression artérielle"],
    ["Croissance", "Examen"],
    "Examen",
    "Examen : poids, taille, courbe de croissance, pression artérielle, auscultation cardiaque, pouls fémoraux (coarctation), examen du rachis (scoliose), des articulations et des zones d’insertion tendineuse ; repérage des troubles du comportement alimentaire dans les sports à catégories de poids.",
    SFMES, saisie=multiple("+Pouls fémoraux", "+Recherche d’une scoliose", "+Pression artérielle", "Fond d’œil", "Toucher rectal")))
C(Carte("apsp-a-nut1", "256-10", "prises-en-charge", "Nutrition de l’endurance et de la force", "match", 3,
    "Objectif sportif et apport : appariez.",
    ["Appariement"],
    ["Glycogène", "Muscle"],
    "Nutrition",
    "Endurance : stocks de glycogène déterminants, alimentation riche en glucides les jours précédant une épreuve longue. Développement musculaire : apport protéique suffisant (jusqu’à 1,7 g/kg/j environ) et apport énergétique positif modéré, inutilité des doses massives de protéines.",
    SFMES, saisie=appariement(("Épreuve d’endurance", "Glucides les jours précédents"), ("Prise de muscle", "Protéines jusqu’à 1,7 g/kg/j"), ("Doses massives de protéines", "Inutiles"))))
C(Carte("apsp-a-nut2", "256-10", "prises-en-charge", "Recharge glucidique", "unique", 3,
    "Marathon : stratégie nutritionnelle les jours précédents ?",
    ["Alimentation riche en glucides"],
    ["Glycogène", "Endurance"],
    "Endurance",
    "Les stocks de glycogène musculaire sont déterminants en endurance : alimentation riche en glucides les 2-3 jours précédant une épreuve longue.",
    SFMES, saisie=unique("+Alimentation riche en glucides", "Jeûne la veille", "Régime hyperprotéiné strict", "Régime cétogène")))
C(Carte("apsp-a-adu1", "256-03", "signes", "Examen de non-contre-indication de l’adulte", "truefalse", 3,
    "Certificat sportif de l’adulte : vrai ou faux ?",
    ["Évaluer"],
    ["ECG", "Licence"],
    "Examen",
    "Interrogatoire (facteurs de risque, symptômes d’effort, antécédents familiaux de mort subite), examen cardiovasculaire (pouls fémoraux, PA), examen pulmonaire et locomoteur. ECG de repos recommandé lors de la première licence entre 12 et 35 ans, puis périodiquement ; épreuve d’effort selon le risque, notamment avant reprise d’une activité intense après 35-40 ans.",
    SFMES, saisie=vrai_faux("V ECG à la première licence entre 12 et 35 ans | ECG interdit avant 35 ans", "V Épreuve d’effort selon le risque | Épreuve d’effort pour chaque sportif", "V Antécédents de mort subite recherchés | Antécédents familiaux sans intérêt")))
C(Carte("apsp-a-adu2", "256-03", "biologie", "ECG du sportif", "unique", 3,
    "Première licence sportive à 20 ans : examen complémentaire recommandé ?",
    ["ECG de repos"],
    ["Mort subite", "Dépistage"],
    "Examen",
    "Un ECG de repos est recommandé lors de la première licence entre 12 et 35 ans, pour dépister les cardiopathies à risque de mort subite.",
    SFMES, saisie=unique("+ECG de repos", "Échographie cardiaque", "Épreuve d’effort", "Holter de 24 heures")))
C(Carte("apsp-a-nad1", "256-08", "prises-en-charge", "Nutrition du sportif adulte", "truefalse", 3,
    "Alimentation de l’adulte sportif : vrai ou faux ?",
    ["Évaluer"],
    ["Hydratation", "Glucides"],
    "Nutrition",
    "Sportif adulte : apport énergétique adapté à la dépense, glucides 45 à 55 % (plus en endurance), protéines 1,2 à 1,7 g/kg/j selon l’activité, hydratation anticipée car la soif apparaît tardivement. Les compléments sont rarement utiles et exposent au dopage involontaire.",
    SFMES, saisie=vrai_faux("V Boire avant la soif | Attendre la soif pour boire", "V Protéines 1,2 à 1,7 g/kg/j | Protéines 4 g/kg/j", "V Compléments : risque de dopage involontaire | Compléments sans risque")))
C(Carte("apsp-a-nen1", "256-09", "prises-en-charge", "Nutrition de l’enfant sportif", "multiple", 3,
    "Enfant sportif : principes nutritionnels ?",
    ["Couvrir les besoins de croissance", "Goûter avant l’entraînement", "Surveiller la courbe de croissance"],
    ["Os", "Repas"],
    "Nutrition",
    "Les apports doivent couvrir à la fois les besoins de croissance et de l’activité : alimentation variée en 4 repas, goûter avant l’entraînement, calcium et vitamine D pour le capital osseux, surveillance de la courbe de croissance, repérage des troubles alimentaires dans les sports à catégories de poids.",
    SFMES, saisie=multiple("+Couvrir les besoins de croissance", "+Goûter avant l’entraînement", "+Surveiller la courbe de croissance", "Régime hypocalorique", "Suppléments protéiques réguliers")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("apsp-c-sco1", "256-02", "prises-en-charge", "Inaptitude au sport scolaire", "truefalse", 3,
    "Contre-indication au sport à l’école : vrai ou faux ?",
    ["Vrai/Faux"],
    ["EPS", "Certificat"],
    "Règles",
    "L’inaptitude est partielle de préférence, précisant les gestes contre-indiqués pour permettre une pratique adaptée ; au-delà de 3 mois, le médecin scolaire est informé ; le sport scolaire facultatif (UNSS) suit les règles des licences.",
    CODE, saisie=vrai_faux("V Inaptitude partielle privilégiée | Inaptitude totale privilégiée", "V Au-delà de 3 mois : médecin scolaire informé | Au-delà de 3 jours : médecin scolaire informé", "V UNSS : règles des licences | UNSS : certificat non requis")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("apsp-e3-ecg1", "256-04", "prises-en-charge", "Certificat sportif : ECG", "truefalse", 2,
    "Examen de non-contre-indication au sport : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sport", "Certificat"],
    "Examen",
    "Examen de non-contre-indication à la pratique sportive : interrogatoire (antécédents familiaux de mort subite, symptômes à l’effort : malaise, douleur, palpitations), examen cardiovasculaire (souffle, pouls fémoraux, TA), croissance et puberté chez l’enfant ; ECG de repos recommandé à partir de 12 ans lors de la première licence (SFC), puis tous les 3 ans jusqu’à 20 ans.",
    SFC, saisie=vrai_faux("V Rechercher une mort subite familiale | Antécédents familiaux sans intérêt", "V Palper les pouls fémoraux | Pouls fémoraux sans intérêt", "F ECG inutile chez le jeune compétiteur | ECG recommandé dès 12 ans")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-256-01", "256-11", "signes", "Certificat sportif", "unique", 6,
    "Visite du sportif : quel antécédent familial chercher ?",
    ["Mort subite avant 50 ans"],
    ["Cardiomyopathie, QT long", "Premier degré"],
    "Sémiologie",
    "Un noyé inexpliqué compte aussi.",
    ("Société française de cardiologie · Recommandations du club des cardiologues du sport, ECG de repos du sportif", "https://www.sfcardio.fr"), saisie=unique("+Mort subite avant 50 ans", "Diabète de type 2 tardif", "Entorse", "Varicelle")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-256-02", "256-01", "methodologie", "Certificat de sport", "unique", 7,
    "Licence sportive d’un mineur : quel document remplace le certificat ?",
    ["Questionnaire de santé"],
    ["Rempli par les parents et l’enfant", "Réponses toutes négatives"],
    "Méthode",
    "Une réponse positive impose une consultation.",
    ("Code du sport · Articles L231-2 et suivants, D231-1-1 à D231-1-5 (certificat médical et questionnaire de santé)", "https://www.legifrance.gouv.fr"), saisie=unique("+Questionnaire de santé", "Test d’effort", "Autorisation scolaire", "Électrocardiogramme")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-256-03", "256-05", "sante-publique", "Sport", "unique", 7,
    "Mononucléose : combien de temps sans sport de contact ?",
    ["3 à 4 semaines"],
    ["Rupture de rate", "Reprise progressive"],
    "Durée",
    "Plus long si splénomégalie persistante.",
    ("Société française de cardiologie · Recommandations du club des cardiologues du sport, ECG de repos du sportif", "https://www.sfcardio.fr"), saisie=unique("+3 à 4 semaines", "2 jours", "1 an", "Aucun arrêt")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-256-04", "256-04", "signes", "Sport de l’enfant", "unique", 7,
    "Certificat de sport, enfant : quel pouls absent fait chercher une coarctation ?",
    ["Fémoral"],
    ["HTA des bras", "Souffle interscapulaire"],
    "Sémiologie",
    "Échographie.",
    ("Société française de médecine de l’exercice et du sport · Référentiel, item 256 Aptitude au sport", "https://www.sfmes.org"), saisie=unique("+Fémoral", "Radial", "Carotidien", "Pédieux isolé")))
C(Carte("v70-256-05", "256-07", "signes", "Sport de l’enfant", "unique", 7,
    "Ado sportif, douleur de l’aine brutale en shootant : quel arrachement ?",
    ["Épine iliaque antéro-inférieure"],
    ["Droit fémoral", "Repos 6 semaines"],
    "Sémiologie",
    "Antéro-supérieure : sartorius.",
    ("Société française de médecine de l’exercice et du sport · Référentiel, item 256 Aptitude au sport", "https://www.sfmes.org"), saisie=unique("+Épine iliaque antéro-inférieure", "Grand trochanter", "Rotule", "Malléole")))
C(Carte("v70-256-06", "256-08", "sante-publique", "Sport", "unique", 7,
    "Effort de plus d’une heure : quelle boisson ?",
    ["Eau sucrée et peu salée"],
    ["400 à 800 mL par heure", "Hyponatrémie si excès d’eau"],
    "Santé publique",
    "30 à 60 g de glucides par heure.",
    ("Société française de médecine de l’exercice et du sport · Référentiel, item 256 Aptitude au sport", "https://www.sfmes.org"), saisie=unique("+Eau sucrée et peu salée", "Eau pure à volonté", "Boisson énergisante", "Lait")))
C(Carte("v71-256-01", "256-05", "maladies", "Mort subite après 35 ans", "unique", 4,
    "Mort subite du sportif après 35 ans : quelle est la première cause ?",
    ["Maladie coronaire"],
    ["Facteurs de risque", "Épreuve d’effort"],
    "Étiologie",
    "Après 35 ans, l’athérome coronaire domine : interroger sur les facteurs de risque avant une reprise intense.",
    ("Société française de cardiologie · Recommandations du club des cardiologues du sport, ECG de repos du sportif", "https://www.sfcardio.fr"), saisie=unique("+Maladie coronaire", "Myocardite", "Syndrome de Brugada", "Cardiomyopathie hypertrophique")))
C(Carte("v71-256-02", "256-03", "prises-en-charge", "Règles d’or du sportif", "unique", 4,
    "Fièvre ou syndrome grippal : combien de temps suspendre le sport intense ?",
    ["8 jours après la guérison"],
    ["Myocardite", "Club des cardiologues du sport"],
    "Conseil",
    "Pas de sport intense pendant une fièvre ni dans les 8 jours qui suivent un syndrome grippal : risque de myocardite.",
    ("Société française de médecine de l’exercice et du sport · Référentiel, item 256 Aptitude au sport", "https://www.sfmes.org"), saisie=unique("+8 jours après la guérison", "24 heures après la fièvre", "2 mois", "6 mois")))
C(Carte("v71-256-03", "256-05", "complications", "Sport et cœur", "unique", 6,
    "Sportif sain porteur d’un souffle innocent : quelle décision pour le sport ?",
    ["Autorisation sans restriction"],
    ["Examen normal par ailleurs", "Souffle systolique bref"],
    "Décision",
    "Un souffle fonctionnel ne limite aucune activité. Une syncope d’effort ou un ECG anormal, si.",
    ("Société française de cardiologie · Recommandations du club des cardiologues du sport, ECG de repos du sportif", "https://www.sfcardio.fr"), saisie=unique("+Autorisation sans restriction", "Interdiction définitive", "Arrêt de six mois", "Sport doux seulement")))
C(Carte("v71-256-04", "256-05", "complications", "Commotion cérébrale", "unique", 6,
    "Commotion cérébrale pendant un match : quelle conduite le jour même ?",
    ["Sortie définitive"],
    ["Risque de second impact", "Reprise par paliers"],
    "Conduite",
    "Toute suspicion de commotion impose l’arrêt le jour même, puis une reprise progressive après disparition des symptômes.",
    ("Société française de cardiologie · Recommandations du club des cardiologues du sport, ECG de repos du sportif", "https://www.sfcardio.fr"), saisie=unique("+Sortie définitive", "Reprise après dix minutes", "Reprise si pas de céphalée", "Changement de poste")))
C(Carte("v71-256-05", "256-06", "complications", "Sportive et aménorrhée", "unique", 6,
    "Coureuse de fond en aménorrhée : quel risque osseux ?",
    ["Fracture de fatigue"],
    ["Déficit énergétique", "Hypo-œstrogénie"],
    "Lésion",
    "Déficit énergétique, aménorrhée et fragilité osseuse forment la triade de la sportive (syndrome RED-S).",
    ("Société française de médecine de l’exercice et du sport · Référentiel, item 256 Aptitude au sport", "https://www.sfmes.org"), saisie=unique("+Fracture de fatigue", "Ostéosarcome", "Maladie de Paget", "Exostose")))
C(Carte("v71-256-06", "256-06", "sante-publique", "Sport et cancer", "unique", 6,
    "Activité physique régulière : quel cancer digestif devient moins fréquent ?",
    ["Cancer du côlon"],
    ["Prévention primaire", "Preuves solides"],
    "Cancer",
    "Le niveau de preuve est le plus élevé pour le côlon, le sein et l’endomètre.",
    ("Société française de médecine de l’exercice et du sport · Référentiel, item 256 Aptitude au sport", "https://www.sfmes.org"), saisie=unique("+Cancer du côlon", "Cancer du pancréas", "Cancer de l’anus", "Cancer des voies biliaires")))
C(Carte("v71-256-07", "256-06", "sante-publique", "Sport et tension", "unique", 4,
    "Entraînement d’endurance : quel effet sur la pression artérielle de repos ?",
    ["Elle baisse"],
    ["Hypertension légère", "Quelques semaines"],
    "Effet",
    "Chez l’hypertendu, la baisse atteint 5 à 8 mmHg. C’est un vrai traitement associé.",
    ("Société française de médecine de l’exercice et du sport · Référentiel, item 256 Aptitude au sport", "https://www.sfmes.org"), saisie=unique("+Elle baisse", "Elle augmente", "Elle double à l’arrêt", "Elle devient instable")))
C(Carte("v71-256-08", "256-06", "sante-publique", "Bouger et cancer", "unique", 4,
    "Marcher trente minutes par jour : quel cancer digestif prévient-on ?",
    ["Côlon"],
    ["Transit, insuline", "Prévention"],
    "Cancer",
    "Le cancer du sein et celui de l’endomètre sont aussi moins fréquents.",
    ("Société française de médecine de l’exercice et du sport · Référentiel, item 256 Aptitude au sport", "https://www.sfmes.org"), saisie=unique("+Côlon", "Œsophage", "Pancréas", "Foie")))
C(Carte("v71-256-09", "256-06", "mecanismes", "Entraînement et tension", "unique", 3,
    "Trois mois de vélo chez un hypertendu léger : que fait la pression de repos ?",
    ["Elle baisse"],
    ["5 à 8 mmHg", "Endurance"],
    "Évolution",
    "Le gain équivaut à celui d’un médicament chez certains patients.",
    ("Société française de médecine de l’exercice et du sport · Référentiel, item 256 Aptitude au sport", "https://www.sfmes.org"), saisie=unique("+Elle baisse", "Elle monte", "Elle reste fixe", "Elle devient variable")))
C(Carte("v71-256-10", "256-06", "complications", "Sportive en déficit d’énergie", "unique", 4,
    "Quelle lésion osseuse guette une sportive en déficit d’énergie ?",
    ["Fracture de fatigue"],
    ["Aménorrhée", "Tibia ou métatarse"],
    "Lésion",
    "Corriger les apports passe avant la reprise de l’entraînement.",
    ("Société française de médecine de l’exercice et du sport · Référentiel, item 256 Aptitude au sport", "https://www.sfmes.org"), saisie=unique("+Fracture de fatigue", "Ostéome ostéoïde", "Luxation récidivante", "Goutte")))
C(Carte("v71-256-11", "256-11", "etiologies", "La question qui sauve", "unique", 1,
    "Certificat de sport : quel événement chez les parents ou la fratrie faire préciser ?",
    ["Mort subite avant 50 ans"],
    ["ECG dès douze ans", "Cardiomyopathie"],
    "Antécédent",
    "Il fait demander un avis cardiologique.",
    ("Société française de cardiologie · Recommandations du club des cardiologues du sport, ECG de repos du sportif", "https://www.sfcardio.fr"), saisie=unique("+Mort subite avant 50 ans", "Arthrose avant 60 ans", "Myopie forte", "Fracture au ski")))
C(Carte("v71-256-12", "256-06", "complications", "Le tibia qui se fissure", "unique", 2,
    "Pratique sportive intensive : quelle lésion osseuse de surcharge ?",
    ["Une fracture de fatigue"],
    ["Marathon", "Radiographie normale au début"],
    "Lésion",
    "Le déficit énergétique en favorise la survenue.",
    ("Société française de médecine de l’exercice et du sport · Référentiel, item 256 Aptitude au sport", "https://www.sfmes.org"), saisie=unique("+Une fracture de fatigue", "Une ostéite infectieuse", "Un kyste osseux", "Une ostéonécrose")))
C(Carte("v71-256-13", "256-06", "sante-publique", "L’os aime les chocs", "unique", 1,
    "Bénéfice de la pratique sportive sur le squelette : lequel ?",
    ["Une meilleure densité osseuse"],
    ["Impacts", "Prévention des chutes"],
    "Bénéfice",
    "Le sport en charge est le plus efficace.",
    ("Société française de médecine de l’exercice et du sport · Référentiel, item 256 Aptitude au sport", "https://www.sfmes.org"), saisie=unique("+Une meilleure densité osseuse", "Une croissance prolongée", "Un os plus souple", "Une moelle plus grasse")))
C(Carte("v71-256-14", "256-06", "complications", "Il s’effondre au stade", "unique", 2,
    "Pratique sportive avant 35 ans : quel risque cardiaque rare et redouté ?",
    ["La mort subite à l’effort"],
    ["Cardiomyopathie hypertrophique", "Coronaires"],
    "Risque",
    "L’interrogatoire et l’examen la préviennent en partie.",
    ("Société française de médecine de l’exercice et du sport · Référentiel, item 256 Aptitude au sport", "https://www.sfmes.org"), saisie=unique("+La mort subite à l’effort", "La péricardite constrictive", "L’angor stable", "L’endocardite")))
