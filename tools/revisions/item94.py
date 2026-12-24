"""Item 94 · Rachialgie."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

COFER = ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org")
HAS = ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune")

LOT = Lot(items=[94], theme={94: "rhumato"}, icone={94: "spine"}, etiquette={94: "Rachialgie"})
C = LOT.cartes.append

C(Carte("rch-def", "94-01", "maladies", "Définitions des rachialgies", "match", 1,
    "Associe chaque durée de lombalgie à son stade.",
    ["Aiguë moins de 6 semaines, subaiguë 6 à 12, chronique plus de 3 mois"],
    ["Cervicalgie, dorsalgie, lombalgie", "Commune ou secondaire"],
    "Durée",
    "Rachialgie : douleur du rachis cervical (cervicalgie), thoracique (dorsalgie) ou lombaire (lombalgie, entre la charnière thoraco-lombaire et le pli fessier inférieur). Lombalgie aiguë : moins de 6 semaines ; subaiguë : 6 à 12 semaines ; chronique : plus de 3 mois. On distingue la rachialgie commune (mécanique, sans cause grave) de la rachialgie secondaire (symptomatique d’une cause sous-jacente).",
    HAS, saisie=appariement(("Lombalgie aiguë", "Moins de 6 semaines"), ("Lombalgie subaiguë", "6 à 12 semaines"), ("Lombalgie chronique", "Plus de 3 mois"))))
C(Carte("rch-prev", "94-02", "sante-publique", "Prévalence des rachialgies", "truefalse", 2,
    "Épidémiologie des rachialgies : vrai ou faux ?",
    ["Lombalgie : plus de 80 % des adultes au cours de la vie"],
    ["Poids socio-économique", "Siège lombaire surtout"],
    "Très fréquente",
    "La lombalgie touche plus de 80 % des adultes au cours de la vie ; c’est la première cause mondiale d’années vécues avec une incapacité et une cause majeure d’arrêt de travail. La cervicalgie est également très fréquente ; la dorsalgie est moins fréquente et plus souvent secondaire. La grande majorité des lombalgies aiguës sont communes et guérissent en quelques semaines.",
    COFER, saisie=vrai_faux("V Plus de 80 % des adultes auront une lombalgie | Moins de 10 % des adultes auront une lombalgie", "V C’est une cause majeure d’incapacité | C’est une cause mineure d’incapacité", "F La dorsalgie est la plus fréquente | La lombalgie est la plus fréquente", "V La plupart des lombalgies aiguës guérissent en quelques semaines | La plupart des lombalgies aiguës deviennent chroniques")))
C(Carte("rch-interrogatoire", "94-03", "signes", "Interroger un patient lombalgique", "multi", 2,
    "Éléments d’interrogatoire indispensables devant une lombalgie ?",
    ["Horaire, irradiation, drapeaux rouges, drapeaux jaunes, retentissement"],
    ["Rythme", "Travail"],
    "Caractériser",
    "Interrogatoire : ancienneté, mode de début, horaire mécanique (aggravée par l’effort, calmée par le repos) ou inflammatoire (nocturne, raideur matinale prolongée), irradiation radiculaire, signes généraux et drapeaux rouges, antécédents (cancer, ostéoporose, corticoïdes), facteurs psychosociaux (drapeaux jaunes), retentissement fonctionnel et professionnel.",
    HAS, saisie=multiple("+Horaire mécanique ou inflammatoire", "+Irradiation radiculaire", "+Antécédent de cancer", "+Retentissement professionnel", "Groupe sanguin", "Statut vaccinal contre la grippe")))
C(Carte("rch-examen", "94-03", "signes", "Examen d’un patient lombalgique", "multi", 2,
    "Éléments de l’examen physique devant une lombalgie ?",
    ["Statique, mobilité (Schober), Lasègue, examen neurologique, examen général"],
    ["Signe de la sonnette", "Périnée si alerte"],
    "Examen neurologique",
    "Examen : statique rachidienne (attitude antalgique), mobilité (distance doigts-sol, indice de Schober), palpation (signe de la sonnette), manœuvre de Lasègue, examen neurologique des membres inférieurs (force, réflexes, sensibilité) et du périnée en cas de troubles sphinctériens, examen général (fièvre, aires ganglionnaires, abdomen, pouls fémoraux).",
    COFER, saisie=multiple("+Indice de Schober", "+Manœuvre de Lasègue", "+Réflexes ostéotendineux", "+Palpation abdominale", "Fond d’œil", "Otoscopie")))
C(Carte("rch-meca", "94-04", "mecanismes", "Origine de la lombalgie commune", "truefalse", 2,
    "Mécanismes de la lombalgie commune : vrai ou faux ?",
    ["Disque, articulaires postérieures, muscles, sensibilisation centrale"],
    ["Lésion rarement identifiable", "Imagerie mal corrélée"],
    "Multifactoriel",
    "La lombalgie commune met en jeu le disque intervertébral (discopathie dégénérative), les articulaires postérieures, les structures musculo-ligamentaires et, dans la chronicité, une sensibilisation centrale de la douleur et des facteurs psychosociaux. Les anomalies dégénératives à l’imagerie sont fréquentes chez les sujets asymptomatiques et mal corrélées à la douleur.",
    COFER, saisie=vrai_faux("V Les disques et les articulaires postérieures sont impliqués | Les muscles sont les seuls impliqués", "V Les discopathies sont fréquentes chez les asymptomatiques | Les discopathies sont rares chez les asymptomatiques", "F Une lésion précise est habituellement identifiée | Une lésion précise est rarement identifiée", "V Une sensibilisation centrale entretient la chronicité | La sensibilisation centrale ne joue pas de rôle")))
C(Carte("rch-fdr", "94-05", "etiologies", "Facteurs de risque de lombalgie", "multi", 2,
    "Facteurs de risque de lombalgie ?",
    ["Port de charges, vibrations, sédentarité, tabac, facteurs psychosociaux au travail"],
    ["Facteurs psychosociaux", "Récidives fréquentes"],
    "Profession",
    "Facteurs de risque : antécédent de lombalgie, contraintes physiques (port de charges lourdes, flexion-rotation, vibrations, postures prolongées), sédentarité et déconditionnement, tabagisme, surpoids, facteurs psychosociaux au travail (insatisfaction, faible latitude décisionnelle, stress).",
    COFER, saisie=multiple("+Port de charges lourdes", "+Vibrations du corps entier", "+Insatisfaction au travail", "+Antécédent de lombalgie", "Pratique régulière d’une activité physique", "Grande taille isolée")))
C(Carte("rch-imagerie", "94-06", "imagerie", "Imagerie devant une lombalgie", "truefalse", 1,
    "Imagerie devant une lombalgie commune aiguë : vrai ou faux ?",
    ["Aucune imagerie sans drapeau rouge ; IRM si drapeau rouge"],
    ["Pas de radiographie systématique", "Chronique : selon le projet"],
    "Pas d’imagerie",
    "Sans drapeau rouge, aucune imagerie n’est indiquée dans la lombalgie commune aiguë (y compris pour rassurer). Devant un drapeau rouge, l’IRM est l’examen de référence (scanner si contre-indication). Dans la lombalgie chronique, l’imagerie n’est pas systématique ; elle se discute devant un changement de tableau ou un projet thérapeutique (infiltration, chirurgie).",
    HAS, saisie=vrai_faux("V Aucune imagerie sans drapeau rouge | Une imagerie est systématique dès le premier jour", "V L’IRM est l’examen de référence si drapeau rouge | La radiographie est l’examen de référence si drapeau rouge", "F Une radiographie est indiquée pour rassurer | Une radiographie n’est pas indiquée pour rassurer", "F Un scanner est indiqué à une lombalgie de plus de 3 jours | Un scanner n’est pas indiqué à une lombalgie de quelques jours")))
C(Carte("rch-drapeaux-rouges", "94-07", "signes", "Drapeaux rouges d’une rachialgie", "multi", 1,
    "Drapeaux rouges devant une lombalgie ?",
    ["Fièvre, cancer, amaigrissement, douleur nocturne, traumatisme, déficit, queue de cheval"],
    ["Ostéoporose", "Âge supérieur à 50 ans d’apparition récente"],
    "Rachialgie secondaire",
    "Drapeaux rouges : début après 50 ans ou avant 20 ans, antécédent de cancer, altération de l’état général ou amaigrissement, fièvre, douleur non mécanique (nocturne, permanente, insomniante), traumatisme important, corticothérapie au long cours, immunodépression, usage de drogues IV, raideur marquée, déficit neurologique, syndrome de la queue de cheval, douleur thoracique associée. Ils imposent une imagerie (IRM) et une biologie (VS, CRP, NFS).",
    HAS, saisie=multiple("+Antécédent de cancer", "+Fièvre", "+Douleur nocturne permanente", "+Corticothérapie au long cours", "Douleur calmée par le repos", "Âge de 35 ans sans antécédent")))
C(Carte("rch-queue-cheval", "94-07", "signes", "Syndrome de la queue de cheval", "multi", 2,
    "Signes d’un syndrome de la queue de cheval ?",
    ["Anesthésie en selle, troubles sphinctériens, déficit bilatéral"],
    ["IRM en urgence", "Chirurgie urgente"],
    "Urgence",
    "Syndrome de la queue de cheval : radiculalgies souvent bilatérales, hypoesthésie ou anesthésie en selle (périnée), troubles sphinctériens (rétention urinaire, incontinence, hypotonie anale) et sexuels, déficit moteur des membres inférieurs. Urgence chirurgicale : IRM en urgence et décompression.",
    COFER, saisie=multiple("+Anesthésie en selle", "+Rétention urinaire", "+Hypotonie anale", "+Déficit moteur bilatéral", "Raideur matinale", "Douleur calmée par la marche")))
C(Carte("rch-chronicite", "94-08", "etiologies", "Facteurs de chronicité", "multi", 2,
    "Drapeaux jaunes de passage à la chronicité ?",
    ["Peur-évitement, catastrophisme, dépression, insatisfaction au travail"],
    ["Repos prolongé", "Attente de traitement passif"],
    "Drapeaux jaunes",
    "Facteurs de risque de chronicité (drapeaux jaunes) : croyances erronées (la douleur signifie une lésion grave), peur et évitement du mouvement, catastrophisme, anxiété, dépression, attentes de traitements passifs, repos prolongé, insatisfaction ou conflit professionnel, arrêt de travail prolongé, contexte d’indemnisation. Ils se repèrent dès 2 à 4 semaines (outil STarT Back).",
    HAS, saisie=multiple("+Peur du mouvement", "+Catastrophisme", "+Dépression", "+Insatisfaction professionnelle", "Pratique sportive régulière", "Âge de 25 ans")))
C(Carte("rch-etio-principales", "94-09", "etiologies", "Causes principales de rachialgie secondaire", "multi", 2,
    "Principales causes de rachialgie secondaire ?",
    ["Fracture, cancer, infection, rhumatisme inflammatoire"],
    ["Fièvre", "Horaire inflammatoire"],
    "FITI",
    "Causes principales : fracture (ostéoporotique ou traumatique), tumeur (métastase, myélome, plus rarement tumeur primitive), infection (spondylodiscite), rhumatisme inflammatoire (spondyloarthrite). Les causes extrarachidiennes (vasculaires, rénales, digestives) sont à éliminer.",
    COFER, saisie=multiple("+Métastase vertébrale", "+Spondylodiscite", "+Fracture ostéoporotique", "+Spondyloarthrite", "Arthrose interapophysaire isolée", "Contracture musculaire")))
C(Carte("rch-etio-autres", "94-10", "etiologies", "Autres causes de rachialgie secondaire", "match", 3,
    "Associe chaque cause rare de rachialgie à son argument.",
    ["Paget, myélome, ostéome ostéoïde, hyperparathyroïdie"],
    ["Phosphatases alcalines", "Douleur nocturne calmée par l’aspirine"],
    "Rares",
    "Autres causes : maladie de Paget (phosphatases alcalines élevées, vertèbre élargie « en cadre »), myélome (pic monoclonal, ostéolyse), ostéome ostéoïde du sujet jeune (douleur nocturne calmée par l’aspirine ou les AINS), hyperparathyroïdie ou ostéomalacie, chondrocalcinose discale, tumeurs intrarachidiennes (neurinome).",
    COFER, saisie=appariement(("Maladie de Paget", "Phosphatases alcalines élevées"), ("Myélome", "Pic monoclonal"), ("Ostéome ostéoïde", "Douleur nocturne calmée par l’aspirine"), ("Neurinome", "Tumeur intrarachidienne"))))
C(Carte("rch-compliquee", "94-11", "etiologies", "Rachialgie compliquée", "match", 2,
    "Associe chaque complication à sa cause habituelle.",
    ["Sciatique : hernie discale ; claudication : canal lombaire étroit"],
    ["Radiculalgie", "Myélopathie cervicale"],
    "Compression",
    "Une rachialgie est compliquée par une atteinte neurologique : radiculalgie par hernie discale ou arthrose (sciatique L5, S1 ; cruralgie L3, L4 ; névralgie cervico-brachiale), claudication neurogène par canal lombaire étroit, myélopathie par canal cervical étroit, syndrome de la queue de cheval par hernie volumineuse ou tumeur.",
    COFER, saisie=appariement(("Sciatique L5 aiguë du sujet jeune", "Hernie discale"), ("Claudication neurogène du sujet âgé", "Canal lombaire étroit"), ("Signes pyramidaux et cervicalgie", "Myélopathie cervicarthrosique"))))
C(Carte("rch-pec-aigue", "94-12", "prises-en-charge", "Prise en charge d’une lombalgie aiguë commune", "truefalse", 1,
    "Lombalgie aiguë commune : vrai ou faux ?",
    ["Rester actif, rassurer, éduquer ; repos au lit déconseillé"],
    ["Reprise précoce du travail", "Pas d’imagerie"],
    "Rester actif",
    "Principes : rassurer sur le pronostic favorable, expliquer, encourager à rester actif et à poursuivre ses activités, éviter le repos au lit, favoriser le maintien ou la reprise précoce du travail (arrêt court si nécessaire), antalgiques en cas de besoin, réévaluation à 2-4 semaines avec repérage des drapeaux jaunes.",
    HAS, saisie=vrai_faux("V Le maintien des activités est recommandé | Le repos au lit est recommandé", "F Le repos strict au lit accélère la guérison | Le repos strict au lit n’accélère pas la guérison", "V La reprise précoce du travail est encouragée | L’arrêt de travail prolongé est encouragé", "V Le pronostic est expliqué au patient | Le pronostic n’est pas expliqué au patient")))
C(Carte("rch-pec-chronique", "94-12", "prises-en-charge", "Prise en charge d’une lombalgie chronique", "multi", 2,
    "Piliers de la prise en charge d’une lombalgie chronique ?",
    ["Exercice physique, kinésithérapie active, éducation, prise en charge psychologique"],
    ["Programme multidisciplinaire", "Maintien dans l’emploi"],
    "Actif",
    "Lombalgie chronique : kinésithérapie active et exercice physique régulier (pierre angulaire), éducation (comprendre la douleur), prise en charge psychologique (TCC), programmes de réadaptation pluridisciplinaires, maintien dans l’emploi (médecin du travail, aménagement de poste). Les traitements passifs isolés ne sont pas recommandés.",
    HAS, saisie=multiple("+Exercice physique régulier", "+Kinésithérapie active", "+Thérapie cognitivo-comportementale", "+Médecin du travail", "Repos prolongé", "Corset permanent")))
C(Carte("rch-medicaments", "94-13", "medicaments", "Médicaments de la lombalgie commune", "sort", 3,
    "Range ces traitements de la lombalgie commune : possibles ou non recommandés ?",
    ["AINS courts possibles ; myorelaxants, opioïdes forts, corticoïdes non recommandés"],
    ["Dose minimale efficace", "Efficacité modeste"],
    "Preuves",
    "Les antalgiques ont une efficacité modeste : AINS à dose minimale efficace et durée courte, paracétamol possible bien que son efficacité soit mal démontrée, opioïdes faibles en cure courte si échec. Non recommandés : myorelaxants, opioïdes forts, corticoïdes par voie générale, antidépresseurs et antiépileptiques pour la lombalgie sans radiculalgie, ceinture lombaire, infiltrations dans la lombalgie commune aiguë.",
    HAS, saisie=tri("Possible", "Non recommandé", a=["AINS en cure courte", "Opioïde faible en cure courte"], b=["Myorelaxant", "Opioïde fort", "Corticoïde oral", "Ceinture lombaire"])))
C(Carte("rch-dd", "94-14", "maladies", "Causes extrarachidiennes de lombalgie", "multi", 2,
    "Causes extrarachidiennes à évoquer devant une lombalgie ?",
    ["Anévrisme de l’aorte, colique néphrétique, pancréatite, ulcère, gynécologie"],
    ["Pouls fémoraux", "Examen abdominal"],
    "Extrarachidien",
    "Lombalgies d’origine extrarachidienne : vasculaire (fissuration d’anévrisme de l’aorte abdominale, dissection), rénale (colique néphrétique, pyélonéphrite, tumeur), digestive (pancréatite, cancer du pancréas, ulcère postérieur), gynécologique (endométriose, salpingite), rétropéritonéale (lymphome, fibrose), coxopathie. Dorsalgie : cardiaque, aortique, pleuropulmonaire, œsophagienne.",
    COFER, saisie=multiple("+Fissuration d’anévrisme de l’aorte", "+Colique néphrétique", "+Pancréatite", "+Cancer du pancréas", "Glaucome", "Otite")))
C(Carte("rch-dd-aorte", "94-14", "maladies", "Lombalgie et anévrisme aortique", "single", 2,
    "Homme âgé, lombalgie brutale, masse battante, hypotension : diagnostic ?",
    ["Fissuration d’anévrisme de l’aorte abdominale"],
    ["Urgence vitale", "Angioscanner si stable"],
    "Aorte",
    "Une lombalgie brutale chez un homme âgé fumeur, avec masse abdominale battante et instabilité hémodynamique, évoque une fissuration ou rupture d’anévrisme de l’aorte abdominale : urgence chirurgicale vitale.",
    COFER, saisie=unique("+Fissuration d’anévrisme", "Lumbago aigu", "Hernie discale L5-S1", "Spondylodiscite bactérienne")))
C(Carte("rch-sacralgie", "94-15", "maladies", "Démarche devant une sacralgie", "multi", 3,
    "Causes à rechercher devant une sacralgie ?",
    ["Fracture de contrainte du sacrum, sacro-iliite, tumeur"],
    ["Ostéoporose, post-partum", "IRM du bassin"],
    "Sacrum",
    "Une sacralgie impose de rechercher une cause : fracture par insuffisance osseuse du sacrum (femme âgée ostéoporotique, post-partum, radiothérapie), sacro-iliite inflammatoire (spondyloarthrite) ou infectieuse, tumeur (métastase, chordome). Examens : radiographies, IRM ou scanner du bassin, biologie inflammatoire.",
    COFER, saisie=multiple("+Fracture par insuffisance osseuse", "+Sacro-iliite infectieuse", "+Spondyloarthrite", "+Métastase", "Coccygodynie post-traumatique", "Méralgie paresthésique")))
C(Carte("rch-coccygodynie", "94-16", "maladies", "Coccygodynie", "truefalse", 3,
    "Coccygodynie : vrai ou faux ?",
    ["Douleur assise, femme, post-traumatique ; radiographies dynamiques assis-debout"],
    ["Hypermobilité ou luxation", "Coussin"],
    "Position assise",
    "Coccygodynie : douleur du coccyx déclenchée par la position assise et le passage assis-debout, plus fréquente chez la femme, souvent après une chute ou un accouchement, favorisée par le surpoids. Les radiographies dynamiques (debout puis assis) recherchent une hypermobilité ou une luxation. Traitement : coussin, infiltration, manipulations ; chirurgie exceptionnelle. Éliminer une tumeur si douleur permanente.",
    COFER, saisie=vrai_faux("V La position assise déclenche la douleur | La position assise soulage la douleur", "V Les radiographies dynamiques sont utiles | Les radiographies dynamiques sont inutiles", "F La chirurgie est le traitement de première intention | La chirurgie n’est pas un traitement de première intention", "V Une chute ou un accouchement précèdent souvent | Une circonstance déclenchante est rare")))
C(Carte("rch-biologie", "94-07", "biologie", "Biologie devant une lombalgie suspecte", "multi", 2,
    "Examens biologiques devant une lombalgie avec drapeau rouge ?",
    ["VS, CRP, NFS, électrophorèse des protéines, calcémie"],
    ["Myélome", "Infection"],
    "Inflammation",
    "Devant un drapeau rouge : VS, CRP, NFS, électrophorèse des protéines sériques (myélome), calcémie, phosphatases alcalines, PSA chez l’homme selon le contexte, hémocultures si fièvre (spondylodiscite).",
    COFER, saisie=multiple("+CRP", "+Électrophorèse des protéines sériques", "+Calcémie", "+NFS", "Dosage de la vitamine B12", "TSH")))

# Reprise de l’historique des anciennes cartes de l’item (retirées avant la révision).
HISTORIQUE = {
    "rch-fdr": "edn-094-05-v58",
    "rch-etio-principales": "edn-094-09-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("rch-v-irm", "094-06", "imagerie", "Imagerie d’une rachialgie", "single", 6,
    "Lombalgie avec fièvre et antécédent de cancer. Imagerie ?",
    ["IRM rachidienne"],
    ["Drapeau rouge", "Infection", "Métastase"],
    "Sans attendre",
    "Lombalgie commune aiguë : pas d’imagerie en l’absence de drapeau rouge. Drapeaux rouges (fièvre, cancer, AEG, traumatisme, déficit neurologique, douleur inflammatoire, âge < 20 ou > 55 ans) : IRM rachidienne (ou scanner) et biologie.",
    HAS, saisie=unique("+IRM rachidienne", "Radiographie après 6 semaines", "Scanner sans urgence", "Échographie lombaire")))
C(Carte("rch-v-meta", "094-09", "etiologies", "Rachialgie secondaire", "single", 6,
    "Dorsalgie inflammatoire, AEG, antécédent de cancer du sein : évoquer ?",
    ["Métastase vertébrale"],
    ["Lyse", "Nuit", "Ostéophile"],
    "Rachialgie symptomatique",
    "Principales causes de rachialgie secondaire : fracture (ostéoporotique, traumatique), cancer (métastases, myélome), infection (spondylodiscite), rhumatisme inflammatoire (spondyloarthrite). Causes extra-rachidiennes : anévrisme aortique, pancréas, rein, cœur.",
    COFER, saisie=unique("+Métastase vertébrale", "Arthrose interapophysaire dorsale", "Hernie discale", "Lombalgie commune")))
C(Carte("rch-v-def", "094-01", "maladies", "Définitions des rachialgies", "single", 6,
    "Lombalgie évoluant depuis 4 mois : stade ?",
    ["Chronique"],
    ["Durée", "Trois mois", "Persistance"],
    "Au-delà de 12 semaines",
    "Rachialgies : cervicalgie, dorsalgie, lombalgie selon le segment. Lombalgie aiguë < 6 semaines, subaiguë 6 à 12 semaines, chronique > 3 mois. Facteurs de passage à la chronicité : drapeaux jaunes (peur, catastrophisme, insatisfaction au travail).",
    HAS, saisie=unique("+Chronique", "Aiguë", "Subaiguë", "Récidivante")))
C(Carte("rch-w-img1", "094-06", "imagerie", "Imagerie d’une rachialgie", "single", 6,
    "Lombalgie commune aiguë sans drapeau rouge : imagerie ?",
    ["Aucune"],
    ["Évolution favorable", "Six semaines", "Clinique"],
    "Pas d’examen",
    "Lombalgie commune aiguë sans drapeau rouge : pas d’imagerie (ni radiographie, ni scanner, ni IRM). Imagerie si drapeau rouge, si persistance > 6 semaines avec projet thérapeutique, ou avant geste invasif. IRM préférée.",
    HAS, saisie=unique("+Aucune", "Radiographie du rachis", "IRM lombaire", "Scanner lombaire avant la reprise du travail")))
C(Carte("rch-w-img2", "094-06", "imagerie", "Imagerie d’une rachialgie", "single", 6,
    "Lombalgie avec drapeau rouge : imagerie de référence ?",
    ["IRM rachidienne"],
    ["Infection", "Tumeur", "Compression"],
    "Examen le plus sensible",
    "Rachialgie avec drapeau rouge (fièvre, cancer, AEG, déficit neurologique, traumatisme, âge > 50 ans au début) : IRM rachidienne en première intention ; scanner si IRM contre-indiquée ; biologie (NFS, CRP, ± électrophorèse des protéines).",
    COFER, saisie=unique("+IRM rachidienne", "Scintigraphie osseuse", "Échographie", "Radiographie dynamique en flexion-extension")))
C(Carte("rch-w-etio", "094-09", "etiologies", "Rachialgies secondaires", "single", 6,
    "Femme âgée, dorsalgie brutale après effort minime : cause la plus probable ?",
    ["Fracture vertébrale ostéoporotique"],
    ["Tassement", "Fragilité osseuse", "Âge"],
    "Cause fréquente",
    "Causes de rachialgie secondaire : fracture (ostéoporotique, traumatique), infection (spondylodiscite), tumeur (métastases, myélome), rhumatisme inflammatoire (spondyloarthrite), causes extrarachidiennes (aorte, rein, pancréas).",
    COFER, saisie=unique("+Fracture vertébrale ostéoporotique", "Spondylodiscite", "Lombalgie commune", "Pancréatite aiguë d’origine biliaire")))
C(Carte("rch-w-def", "094-01", "maladies", "Définitions", "single", 6,
    "Lombalgie chronique : durée qui la définit ?",
    ["> 3 mois"],
    ["Persistance", "Stade", "Évolution"],
    "Chronicité",
    "Rachialgies : cervicalgie, dorsalgie, lombalgie selon le segment. Lombalgie aiguë < 4-6 semaines, subaiguë 6 semaines à 3 mois, chronique > 3 mois.",
    HAS, saisie=unique("+> 3 mois", "> 1 semaine", "> 1 mois", "> 1 an, avant cela subaiguë")))
C(Carte("rch-w-pec1", "094-12", "prises-en-charge", "Prise en charge", "single", 6,
    "Lombalgie commune aiguë : conseil sur l’activité ?",
    ["Maintenir les activités"],
    ["Repos", "Mouvement", "Travail"],
    "Message clé",
    "Lombalgie aiguë : rassurer (évolution favorable), maintenir ou reprendre les activités, y compris professionnelles, éviter le repos au lit. Antalgiques de courte durée si besoin. Repérer les drapeaux jaunes (risque de chronicité).",
    HAS, saisie=unique("+Maintenir les activités", "Repos au lit strict", "Arrêt de travail prolongé", "Activités limitées par un corset")))
C(Carte("rch-w-pec2", "094-12", "prises-en-charge", "Prise en charge", "single", 6,
    "Lombalgie chronique : traitement central recommandé ?",
    ["Exercice physique supervisé"],
    ["Kinésithérapie active", "Reconditionnement", "Long terme"],
    "Pilier du traitement",
    "Lombalgie chronique : exercices thérapeutiques et activité physique (kinésithérapie active), éducation, prise en charge psychologique (TCC) et professionnelle ; programmes multidisciplinaires de réadaptation si échec. Opioïdes et chirurgie : pas en routine.",
    HAS, saisie=unique("+Exercice physique supervisé", "Massages passifs", "Ceinture lombaire", "Opioïdes forts au long cours")))
C(Carte("rch-w-int1", "094-03", "signes", "Interrogatoire et examen", "single", 6,
    "Rachialgie : caractère qui oriente vers une origine inflammatoire ?",
    ["Réveil nocturne en 2e partie de nuit"],
    ["Dérouillage", "Matin", "Horaire"],
    "Rythme de la douleur",
    "Rachialgie inflammatoire : douleur nocturne (2e partie de nuit), raideur matinale prolongée (> 30 min), améliorée par l’activité. Mécanique : douleur aggravée par l’effort, calmée par le repos.",
    COFER, saisie=unique("+Réveil nocturne en 2e partie de nuit", "Calmée par le repos", "Aggravée en fin de journée", "Déclenchée par le port de charges lourdes")))
C(Carte("rch-w-int2", "094-03", "signes", "Interrogatoire et examen", "single", 6,
    "Lombalgie : signe neurologique à rechercher en urgence ?",
    ["Anesthésie en selle"],
    ["Périnée", "Queue de cheval", "Sphincters"],
    "Urgence chirurgicale",
    "Examen neurologique : force, réflexes, sensibilité des membres inférieurs, sensibilité périnéale et troubles sphinctériens (syndrome de la queue de cheval : urgence chirurgicale avec IRM en urgence).",
    COFER, saisie=unique("+Anesthésie en selle", "Contracture paravertébrale", "Indice de Schober diminué", "Douleur à la palpation des épineuses")))
C(Carte("rch-w-extra1", "094-14", "etiologies", "Causes extrarachidiennes", "single", 6,
    "Lombalgie aiguë fébrile avec brûlures mictionnelles : diagnostic ?",
    ["Pyélonéphrite aiguë"],
    ["Rein", "Urines", "Fosse lombaire"],
    "Cause urologique",
    "Causes extrarachidiennes de lombalgie : rénales (colique néphrétique, pyélonéphrite), vasculaires (anévrisme de l’aorte, dissection), digestives (pancréatite, ulcère postérieur, cancer du pancréas), gynécologiques, rétropéritonéales.",
    COFER, saisie=unique("+Pyélonéphrite aiguë", "Spondylodiscite", "Hernie discale", "Lombalgie commune aiguë sur effort")))
C(Carte("rch-w-extra2", "094-14", "etiologies", "Causes extrarachidiennes", "single", 6,
    "Dorsalgie transfixiante post-prandiale, amaigrissement : organe à explorer ?",
    ["Pancréas"],
    ["Rétropéritoine", "Cancer", "Scanner"],
    "Cause digestive",
    "Dorsalgie ou lombalgie non mécanique avec amaigrissement, douleur post-prandiale transfixiante : rechercher un cancer du pancréas (scanner abdominal). Dorsalgie aiguë avec douleur thoracique : dissection aortique, infarctus inférieur.",
    COFER, saisie=unique("+Pancréas", "Rate", "Vessie", "Côlon sigmoïde")))
C(Carte("rch-w-irm", "094-07", "signes", "Arguments pour une rachialgie secondaire", "single", 6,
    "Lombalgie : drapeau rouge lié à l’âge ?",
    ["Début après 50 ans"],
    ["Premier épisode", "Âge", "Cancer"],
    "Terrain",
    "Drapeaux rouges : âge de début < 20 ans ou > 50 ans, traumatisme violent, douleur non mécanique, antécédent de cancer, fièvre, immunodépression, AEG, corticothérapie, déficit neurologique, déformation structurale.",
    HAS, saisie=unique("+Début après 50 ans", "Début entre 30 et 40 ans", "Récidive chez l’adulte jeune", "Premier épisode après un effort de port de charge")))
C(Carte("rch-w-ttt", "094-13", "medicaments", "Traitements", "single", 6,
    "Lombalgie aiguë commune : antalgique de 1re intention si besoin ?",
    ["AINS courte durée"],
    ["Bref", "Dose minimale", "Paracétamol peu efficace"],
    "Traitement symptomatique",
    "Lombalgie aiguë : AINS à la dose minimale efficace sur une courte durée si besoin (le paracétamol a une efficacité non démontrée) ; opioïdes faibles en recours ; myorelaxants et corticoïdes non recommandés.",
    HAS, saisie=unique("+AINS courte durée", "Corticoïdes oraux", "Myorelaxants", "Opioïdes forts au long cours")))
C(Carte("rch-w-sacr", "094-15", "etiologies", "Sacralgie", "single", 6,
    "Sacralgie brutale, femme âgée ostéoporotique, sans traumatisme : diagnostic ?",
    ["Fracture par insuffisance osseuse du sacrum"],
    ["Fragilité", "IRM", "Scintigraphie"],
    "Cause fréquente",
    "Sacralgie : fracture par insuffisance osseuse (femme âgée, ostéoporose, radiothérapie), sacro-iliite (inflammatoire ou infectieuse), tumeur (chordome, métastase), douleur projetée. Radiographies souvent normales : IRM ou scanner.",
    COFER, saisie=unique("+Fracture par insuffisance osseuse du sacrum", "Hernie discale L5-S1", "Coccygodynie", "Sacro-iliite inflammatoire d’une spondyloarthrite axiale")))
C(Carte("rch-w-cocc", "094-16", "imagerie", "Coccygodynie", "single", 6,
    "Coccygodynie commune : examen d’imagerie le plus utile ?",
    ["Radiographies dynamiques assis-debout"],
    ["Mobilité", "Luxation", "Position assise"],
    "Instabilité",
    "Coccygodynie : douleur du coccyx en position assise, souvent post-traumatique ou post-partum ; radiographies dynamiques (debout et assis) pour rechercher une hypermobilité ou une luxation ; IRM si douleur atypique (tumeur).",
    COFER, saisie=unique("+Radiographies dynamiques assis-debout", "Scintigraphie", "Échographie", "Scanner abdominopelvien injecté de routine")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("rch-x-ho1", "094-03", "signes", "Interrogatoire d’une rachialgie", "sort", 5,
    "Range chaque caractère selon l’horaire de la douleur.",
    ["Réveil en seconde partie de nuit"],
    ["Inflammation", "Effort"],
    "Horaire",
    "Rachialgie inflammatoire : réveil nocturne en seconde partie de nuit, raideur matinale prolongée, améliorée par l’activité. Rachialgie mécanique : aggravée par l’effort, calmée par le repos, sans raideur prolongée.",
    COFER, saisie=tri("Inflammatoire", "Mécanique", a=("Réveil en seconde partie de nuit", "Raideur matinale prolongée", "Améliorée par l’activité"), b=("Aggravée par l’effort", "Calmée par le repos", "Dérouillage bref"))))
C(Carte("rch-x-ex1", "094-03", "signes", "Examen d’une rachialgie", "multi", 5,
    "Lombalgie : éléments de l’examen physique ?",
    ["Distance doigts-sol", "Attitude antalgique", "Aires ganglionnaires", "Pouls fémoraux"],
    ["Mobilité", "Statique", "Examen général"],
    "Examen",
    "Examen d’une rachialgie : statique et attitude antalgique, mobilité (distance doigts-sol, Schober), signe de Lasègue, examen neurologique des membres inférieurs (force, réflexes, sensibilité), sensibilité périnéale si troubles sphinctériens, examen général (aires ganglionnaires, pouls fémoraux, abdomen).",
    COFER, saisie=multiple("+Distance doigts-sol", "+Attitude antalgique", "+Aires ganglionnaires", "+Pouls fémoraux", "Fond d’œil", "Otoscopie")))
C(Carte("rch-x-ex2", "094-03", "signes", "Examen d’une rachialgie", "single", 5,
    "Lombalgie avec troubles sphinctériens : examen à compléter ?",
    ["Sensibilité périnéale et toucher rectal"],
    ["Selle", "Sphincter anal", "Queue de cheval"],
    "Examen neurologique",
    "Devant des troubles sphinctériens, rechercher une hypoesthésie périnéale (en selle) et un déficit du tonus anal au toucher rectal : un syndrome de la queue de cheval est une urgence chirurgicale avec IRM en urgence.",
    COFER, saisie=unique("+Sensibilité périnéale et toucher rectal", "Réflexe cutané plantaire", "Schober", "Mesure de la distance occiput-mur en position debout")))
C(Carte("rch-x-ex3", "094-03", "signes", "Interrogatoire d’une rachialgie", "multi", 5,
    "Lombalgie : éléments d’interrogatoire ?",
    ["Mode de début", "Horaire de la douleur", "Facteurs psychosociaux", "Irradiation"],
    ["Chronologie", "Drapeaux jaunes", "Trajet"],
    "Interrogatoire",
    "Interrogatoire d’une rachialgie : mode de début, ancienneté, horaire (mécanique ou inflammatoire), irradiation, drapeaux rouges, facteurs psychosociaux (drapeaux jaunes), retentissement fonctionnel et professionnel.",
    HAS, saisie=multiple("+Mode de début", "+Horaire de la douleur", "+Facteurs psychosociaux", "+Irradiation", "Groupe sanguin", "Vaccinations")))
C(Carte("rch-x-qc1", "094-03", "complications", "Syndrome de la queue de cheval", "truefalse", 5,
    "Syndrome de la queue de cheval révélé par une lombalgie : vrai ou faux ?",
    ["Vrai"],
    ["Urgence", "Imagerie", "Périnée"],
    "Urgence",
    "Syndrome de la queue de cheval : anesthésie en selle, troubles sphinctériens, déficit souvent bilatéral des membres inférieurs ; urgence chirurgicale avec IRM en urgence.",
    COFER, saisie=vrai_faux("V Il impose une IRM en urgence | Il justifie une IRM programmée sous un mois",
                         "V L’anesthésie en selle en est un signe | La douleur isolée sans déficit en est le signe",
                         "V C’est une urgence chirurgicale | C’est une indication de kinésithérapie")))
C(Carte("rch-x-dr1", "094-07", "signes", "Drapeaux rouges", "multi", 5,
    "Rachialgie : drapeaux rouges liés au terrain ?",
    ["Usage de drogues IV", "Immunodépression", "Antécédent de cancer", "Corticothérapie prolongée"],
    ["Infection", "Métastase", "Fragilité osseuse"],
    "Terrain",
    "Drapeaux rouges : âge > 50 ans ou < 20 ans, antécédent de cancer, altération de l’état général, fièvre, usage de drogues IV, immunodépression, corticothérapie prolongée, traumatisme, douleur non mécanique insomniante, douleur thoracique associée, raideur marquée, déformation structurale, déficit neurologique.",
    HAS, saisie=multiple("+Usage de drogues IV", "+Immunodépression", "+Antécédent de cancer", "+Corticothérapie prolongée", "Travail de bureau", "Âge de 35 ans")))
C(Carte("rch-x-dr2", "094-07", "biologie", "Rachialgie secondaire", "multi", 5,
    "Lombalgie avec drapeau rouge : biologie à associer à l’IRM ?",
    ["CRP", "Phosphatases alcalines", "Électrophorèse des protéines", "Calcémie"],
    ["Inflammation", "Os", "Myélome"],
    "Bilan",
    "Devant un drapeau rouge : imagerie (IRM) et biologie : VS, CRP, NFS, électrophorèse des protéines sériques, calcémie, phosphatases alcalines, PSA chez l’homme selon le contexte.",
    HAS, saisie=multiple("+CRP", "+Phosphatases alcalines", "+Électrophorèse des protéines", "+Calcémie", "Troponine", "TSH")))
C(Carte("rch-x-dr3", "094-07", "signes", "Drapeaux rouges", "single", 5,
    "Rachialgie dorsale avec douleur thoracique associée : orientation ?",
    ["Cause secondaire à rechercher"],
    ["Aorte", "Viscères", "Drapeau rouge"],
    "Signe d’alerte",
    "Une douleur thoracique associée, une douleur insomniante, une raideur marquée ou une déformation structurale sont des drapeaux rouges : ils imposent une imagerie et une biologie à la recherche d’une rachialgie secondaire.",
    HAS, saisie=unique("+Cause secondaire à rechercher", "Lombalgie commune", "Contracture posturale", "Kinésithérapie sans bilan préalable")))
C(Carte("rch-x-dr4", "094-07", "signes", "Drapeaux rouges", "truefalse", 5,
    "Rachialgie et drapeaux rouges : vrai ou faux ?",
    ["Faux"],
    ["Imagerie", "Âge", "Fièvre"],
    "Conduite",
    "Un drapeau rouge (âge > 50 ans, fièvre, cancer, AEG, déficit) impose une imagerie, en pratique l’IRM, et une biologie. Sans drapeau rouge, la lombalgie commune ne justifie pas d’imagerie initiale.",
    HAS, saisie=vrai_faux("F Un drapeau rouge ne modifie pas la conduite | Un drapeau rouge impose imagerie et biologie",
                         "V La fièvre est un drapeau rouge | La fièvre est sans valeur d’alerte",
                         "V Sans drapeau rouge, l’imagerie initiale est inutile | Sans drapeau rouge, une IRM initiale est indiquée")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("rch-y-ex1", "094-14", "maladies", "Lombalgie et aorte", "single", 5,
    "Homme âgé fumeur, lombalgie brutale avec instabilité hémodynamique : diagnostic à évoquer ?",
    ["Rupture d’anévrisme aortique"],
    ["Vaisseau", "Masse battante", "Choc"],
    "Urgence vitale",
    "Une lombalgie brutale chez un homme âgé fumeur, surtout avec masse battante ou instabilité hémodynamique, fait évoquer une fissuration ou rupture d’anévrisme de l’aorte abdominale : urgence chirurgicale vitale.",
    HAS, saisie=unique("+Rupture d’anévrisme aortique", "Lumbago après effort de soulèvement", "Hernie discale L5-S1", "Spondylodiscite à pyogène")))
C(Carte("rch-y-ex2", "094-14", "maladies", "Dorsalgie et thorax", "multi", 5,
    "Dorsalgie aiguë avec douleur thoracique : urgences à évoquer ?",
    ["Dissection aortique", "Infarctus inférieur", "Embolie pulmonaire"],
    ["Aorte", "ECG", "Poumon"],
    "Urgences",
    "Une dorsalgie aiguë associée à une douleur thoracique impose d’éliminer une dissection aortique, un infarctus du myocarde inférieur ou une embolie pulmonaire avant d’évoquer une cause rachidienne.",
    HAS, saisie=multiple("+Dissection aortique", "+Infarctus inférieur", "+Embolie pulmonaire", "Tassement vertébral ostéoporotique", "Contracture musculaire")))
C(Carte("rch-y-ex3", "094-14", "etiologies", "Causes viscérales", "match", 4,
    "Associez le contexte à la cause extrarachidienne de la lombalgie.",
    ["Fièvre et brûlures mictionnelles : pyélonéphrite", "Douleur post-prandiale transfixiante : pancréas", "Douleur lombaire brutale et agitation : colique néphrétique"],
    ["Rein", "Repas", "Calcul"],
    "Orientation",
    "Causes extrarachidiennes : urologiques (pyélonéphrite, colique néphrétique), digestives (pancréatite, cancer du pancréas, ulcère postérieur), vasculaires (anévrisme, dissection), gynécologiques ; une lombalgie non mécanique avec amaigrissement impose un bilan.",
    COFER, saisie=appariement(("Fièvre et brûlures mictionnelles", "Pyélonéphrite aiguë"), ("Douleur transfixiante après les repas", "Pathologie pancréatique"), ("Douleur brutale, patient agité", "Colique néphrétique"))))
C(Carte("rch-y-ex4", "094-14", "signes", "Lombalgie non mécanique", "truefalse", 5,
    "Lombalgie d’allure non mécanique : vrai ou faux ?",
    ["Vrai"],
    ["Nocturne", "Poids", "Viscère"],
    "Alerte",
    "Une lombalgie non mécanique (douleur nocturne, non soulagée par le repos), avec amaigrissement ou fièvre, impose de rechercher une cause tumorale, infectieuse ou viscérale (extrarachidienne).",
    HAS, saisie=vrai_faux("V L’amaigrissement est un drapeau rouge | L’amaigrissement est un signe rassurant",
                          "V Une cause viscérale doit être recherchée | La cause est forcément rachidienne",
                          "V La douleur nocturne est inhabituelle dans la lombalgie commune | La douleur nocturne est typique de la lombalgie commune")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("rch-s-et1", "094-09", "etiologies", "Causes extra-rachidiennes", "single", 5,
    "Dorsalgie brutale avec HTA et pouls asymétriques : cause extra-rachidienne ?",
    ["Dissection aortique"],
    ["Thorax", "Aorte", "Urgence"],
    "Extra-rachidien",
    "Rachialgies secondaires : fracture (ostéoporose), métastase (plus rarement tumeur primitive, myélome), spondylodiscite, rhumatisme inflammatoire ; causes extra-rachidiennes : dissection aortique, pancréatite, ulcère, colique néphrétique, pathologie pleuropulmonaire.",
    COFER, saisie=unique("+Dissection aortique", "Lumbago commun", "Arthrose interapophysaire", "Contracture musculaire")))
C(Carte("rch-s-et2", "094-09", "etiologies", "Spondylodiscite", "single", 5,
    "Rachialgie inflammatoire fébrile après une bactériémie : diagnostic ?",
    ["Spondylodiscite infectieuse"],
    ["IRM", "Disque", "Hémocultures"],
    "Infection",
    "Une rachialgie inflammatoire, raide, fébrile, en particulier après une bactériémie ou un geste rachidien, évoque une spondylodiscite : IRM, hémocultures, ponction-biopsie discovertébrale.",
    COFER, saisie=unique("+Spondylodiscite infectieuse", "Hernie discale", "Arthrose", "Spondylolisthésis par lyse isthmique")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("rch-q-def1", "094-01", "signes", "Dorsalgie", "single", 3,
    "Douleur du rachis thoracique : terme ?",
    ["Dorsalgie"],
    ["Thoracique", "Topographie", "Rachis"],
    "Terme",
    "Cervicalgie : douleur du rachis cervical ; dorsalgie : douleur du rachis thoracique ; lombalgie : douleur entre la charnière thoraco-lombaire et le pli fessier ; on distingue la rachialgie commune de la rachialgie symptomatique ; aiguë < 6 semaines, subaiguë 6 à 12 semaines, chronique > 3 mois.",
    COFER, saisie=unique("+Dorsalgie", "Lombalgie", "Cervicalgie", "Sacralgie")))
C(Carte("rch-q-def2", "094-01", "signes", "Lombalgie : limites", "single", 5,
    "Lombalgie : limite inférieure de la zone douloureuse ?",
    ["Pli fessier"],
    ["Topographie", "Bas", "Charnière"],
    "Limites",
    "La lombalgie est une douleur située entre la charnière thoraco-lombaire et le pli fessier inférieur.",
    HAS, saisie=unique("+Pli fessier", "Crête iliaque", "Ombilic", "Genou")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("rch-f-pec1", "094-12", "methodologie", "Lombalgie : drapeaux jaunes", "single", 6,
    "Lombalgie aiguë : moment de la réévaluation avec repérage des drapeaux jaunes ?",
    ["2 à 4 semaines"],
    ["Chronicisation", "Psychosocial"],
    "Suivi",
    "Lombalgie aiguë commune : rassurer, rester actif, antalgiques de courte durée si besoin, réévaluation à 2-4 semaines avec repérage des drapeaux jaunes (risque de chronicisation) ; chronique : exercice physique, kinésithérapie active, éducation ; les traitements passifs isolés ne sont pas recommandés.",
    HAS, saisie=unique("+2 à 4 semaines", "48 heures", "6 mois", "1 an")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("rch-e-sac1", "094-15", "etiologies", "Sacralgie du post-partum", "single", 5,
    "Sacralgie survenant dans le post-partum : diagnostic à évoquer ?",
    ["Fracture de contrainte du sacrum"],
    ["Grossesse", "IRM", "Allaitement"],
    "Diagnostic",
    "Une sacralgie impose de rechercher une cause : fracture de contrainte (femme âgée ostéoporotique, post-partum), sacro-iliite, tumeur ou infection.",
    COFER, saisie=unique("+Fracture de contrainte du sacrum", "Lombalgie commune", "Coccygodynie", "Sciatique")))
C(Carte("rch-e-img1", "094-06", "imagerie", "Lombalgie persistante", "single", 5,
    "Lombalgie commune au-delà de 6 semaines : quand demander une imagerie ?",
    ["Si projet thérapeutique"],
    ["Infiltration", "Chirurgie", "Persistance"],
    "Indication",
    "Lombalgie commune : pas d’imagerie sans drapeau rouge ; imagerie discutée si persistance > 6 semaines avec projet thérapeutique ou changement de tableau ; IRM de préférence, scanner si contre-indication.",
    HAS, saisie=unique("+Si projet thérapeutique", "En cas de douleur nocturne", "Après 2 semaines", "Pour rassurer")))
C(Carte("rch-e-img2", "094-06", "imagerie", "IRM contre-indiquée", "single", 3,
    "Lombalgie avec drapeau rouge, IRM contre-indiquée : examen ?",
    ["Scanner"],
    ["Alternative", "Pacemaker", "Irradiant"],
    "Examen",
    "L’IRM est l’imagerie de référence devant un drapeau rouge ; le scanner est utilisé en cas de contre-indication ou d’indisponibilité.",
    HAS, saisie=unique("+Scanner", "Radiographie", "Échographie", "Scintigraphie")))
C(Carte("rch-e-par1", "094-13", "medicaments", "Lombalgie : paracétamol", "single", 5,
    "Lombalgie aiguë commune : place du paracétamol ?",
    ["Possible, efficacité mal démontrée"],
    ["Antalgique", "Palier 1", "Recommandations"],
    "Place",
    "Les antalgiques ont une efficacité modeste dans la lombalgie : AINS en cure courte, paracétamol possible bien que son efficacité soit mal démontrée ; pas d’infiltration dans la lombalgie commune aiguë.",
    HAS, saisie=unique("+Possible, efficacité mal démontrée", "Contre-indiqué", "Traitement de fond", "Efficacité majeure")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("rch-d-comp1", "094-11", "etiologies", "Cruralgie", "single", 4,
    "Douleur de face antérieure de cuisse, réflexe rotulien aboli : racine ?",
    ["L3 ou L4"],
    ["Fémoral", "Rotule"],
    "Racine",
    "Une rachialgie est compliquée par une atteinte neurologique : sciatique (L5, S1) ou cruralgie (L3, L4) par hernie discale ou arthrose, névralgie cervico-brachiale, claudication par canal lombaire étroit, syndrome de la queue de cheval par hernie volumineuse.",
    COFER, saisie=unique("+L3 ou L4", "L5", "S1", "C6")))
C(Carte("rch-d-comp2", "094-11", "etiologies", "Névralgie cervico-brachiale", "single", 5,
    "Névralgie cervico-brachiale du sujet de {55-70} ans : cause habituelle ?",
    ["Arthrose des dernières vertèbres du cou"],
    ["Uncarthrose", "Foramen"],
    "Âge",
    "Névralgie cervico-brachiale : chez le jeune, hernie discale molle ; après 50 ans, arthrose (uncarthrose) rétrécissant le foramen.",
    COFER, saisie=unique("+Arthrose des dernières vertèbres du cou", "Spondylodiscite tuberculeuse", "Syndrome du défilé thoraco-brachial", "Métastase vertébrale")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("rach-m-sec1", "094-10", "etiologies", "Rachialgies secondaires rares", "match", 5,
    "Rachialgie : associer image et cause",
    ["Associer"],
    ["Vertèbre", "Radiographie"],
    "Causes",
    "Autres causes de rachialgie secondaire : maladie de Paget (vertèbre élargie « en cadre »), chondrocalcinose discale, ostéolyse (métastase, myélome), spondylodiscite, fracture ostéoporotique, causes viscérales projetées.",
    COFER, saisie=appariement(("Vertèbre en cadre", "Paget"), ("Liseré discal calcifié", "Chondrocalcinose"), ("Vertèbre borgne", "Métastase"), ("Pincement discal flou", "Spondylodiscite"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("rch-t-chr1", "094-08", "signes", "Drapeaux jaunes", "multiple", 4,
    "Lombalgie : facteurs de risque de chronicité ?",
    ["Croyance que douleur = lésion grave", "Attentes de traitements passifs", "Arrêt de travail prolongé"],
    ["STarT Back", "Semaines"],
    "Chronicité",
    "Facteurs de risque de chronicité (drapeaux jaunes) : croyance que la douleur signifie une lésion grave, peur et évitement, catastrophisme, attentes de traitements passifs, détresse émotionnelle, arrêt de travail prolongé, insatisfaction professionnelle. Ils se repèrent dès 2 à 4 semaines, par exemple avec l’outil STarT Back.",
    HAS, saisie=multiple("+Croyance que douleur = lésion grave", "+Attentes de traitements passifs", "+Arrêt de travail prolongé", "Reprise d’activité précoce", "Âge < 30 ans")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("rch-i-coc1", "094-16", "imagerie", "Coccygodynie : démarche", "multiple", 3,
    "Coccygodynie : démarche diagnostique ?",
    ["Radiographies dynamiques assis-debout", "IRM si douleur atypique", "Éliminer une tumeur si douleur permanente"],
    ["Hypermobilité", "Luxation"],
    "Démarche",
    "Coccygodynie : douleur du coccyx en position assise, favorisée par le surpoids et les traumatismes ; radiographies dynamiques (assis et debout) qui recherchent une hypermobilité ou une luxation ; IRM si douleur atypique ; éliminer une tumeur (chordome) si douleur permanente.",
    COFER, saisie=multiple("+Radiographies dynamiques assis-debout", "+IRM si douleur atypique", "+Éliminer une tumeur si douleur permanente", "Scintigraphie de principe", "Coloscopie")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("rch-l-fdr1", "094-05", "etiologies", "Facteurs de risque de rachialgie", "multiple", 3,
    "Lombalgie : facteurs professionnels et physiques ?",
    ["Faible latitude décisionnelle", "Gestes en flexion-rotation", "Déconditionnement physique"],
    ["Travail", "Dos"],
    "Facteurs",
    "Facteurs de risque : contraintes physiques (port de charges, flexion-rotation, vibrations, postures prolongées), facteurs psychosociaux professionnels (faible latitude décisionnelle, insatisfaction), déconditionnement physique, tabagisme, obésité.",
    COFER, saisie=multiple("+Faible latitude décisionnelle", "+Gestes en flexion-rotation", "+Déconditionnement physique", "Activité physique régulière", "Grande taille isolée")))
C(Carte("rch-l-mec1", "094-04", "mecanismes", "Mécanismes de la rachialgie commune", "truefalse", 3,
    "Rachialgie : imagerie et douleur, vrai ou faux ?",
    ["Évaluer"],
    ["Dos", "Imagerie"],
    "Mécanismes",
    "La rachialgie commune implique le disque, les articulaires postérieures et les structures musculo-ligamentaires, modulés par des facteurs psychosociaux. Les anomalies dégénératives à l’imagerie sont fréquentes chez les sujets asymptomatiques et mal corrélées à la douleur.",
    HAS, saisie=vrai_faux("V Anomalies dégénératives fréquentes sans douleur | Anomalies dégénératives rares sans douleur", "V Mal corrélées à la douleur | Bien corrélées à la douleur", "V Facteurs psychosociaux impliqués | Facteurs psychosociaux sans rôle")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("rch-a-prv1", "094-02", "sante-publique", "Prévalence des rachialgies", "truefalse", 2,
    "Mal de dos en population : vrai ou faux ?",
    ["Évaluer"],
    ["Incapacité", "Fréquence"],
    "Épidémiologie",
    "La lombalgie est la première cause mondiale d’années vécues avec une incapacité ; la grande majorité des lombalgies aiguës sont communes. La cervicalgie est également très fréquente. La dorsalgie est plus rare et plus souvent secondaire.",
    COFER, saisie=vrai_faux("V Dorsalgie plus souvent secondaire | Dorsalgie moins souvent secondaire", "V Lombalgie aiguë surtout commune | Lombalgie aiguë surtout tumorale", "V Lombalgie : 1re cause d’incapacité | Lombalgie : cause rare d’incapacité")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("rch-p-def1", "094-01", "maladies", "Rachialgie commune ou symptomatique", "truefalse", 3,
    "Rachialgies : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rachis", "Douleur"],
    "Définition",
    "La lombalgie est une douleur située entre la charnière thoraco-lombaire et le pli fessier ; on distingue la rachialgie commune, sans cause grave, de la rachialgie symptomatique d’une cause sous-jacente (infection, tumeur, fracture, inflammation).",
    COFER, saisie=vrai_faux("V Lombalgie : de la charnière thoraco-lombaire au pli fessier | Lombalgie : de la nuque au pli fessier", "V Commune : sans cause grave | Commune : due à une tumeur", "V Symptomatique : cause sous-jacente | Symptomatique : sans cause retrouvée")))
C(Carte("rch-p-chr1", "094-01", "complications", "Passage à la chronicité", "multiple", 3,
    "Lombalgie : facteurs de passage à la chronicité ?",
    ["Peur du mouvement", "Insatisfaction au travail", "Dépression"],
    ["Rachis", "Pronostic"],
    "Drapeaux jaunes",
    "Facteurs de passage à la chronicité (drapeaux jaunes) : croyances et peur du mouvement, catastrophisme, anxiété, dépression, insatisfaction au travail, conflit, attentes de traitement passif.",
    HAS, saisie=multiple("+Peur du mouvement", "+Insatisfaction au travail", "+Dépression", "Reprise précoce des activités", "Sport régulier")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("rch-r2-sec1", "094-09", "etiologies", "Rachialgie secondaire : causes", "match", 3,
    "Rachialgie secondaire et cause : appariez.",
    ["Appariement"],
    ["Rachis", "Inflammatoire"],
    "Causes",
    "Principales causes de rachialgie secondaire : infectieuses (spondylodiscite, en particulier après une bactériémie), tumorales (métastases, myélome, plus rarement tumeur primitive), inflammatoires (spondyloarthrite), fracturaires (ostéoporose). Causes extra-rachidiennes : anévrisme de l’aorte, pancréatite, colique néphrétique.",
    COFER, saisie=appariement(("Bactériémie récente", "Spondylodiscite"), ("Sujet jeune, réveil nocturne, raideur", "Spondyloarthrite"), ("Femme âgée après un effort minime", "Tassement ostéoporotique"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("rch-s2-int1", "094-03", "signes", "Rachialgie : interrogatoire et examen", "multiple", 2,
    "Rachialgie : éléments d’examen à rechercher ?",
    ["Hypoesthésie périnéale", "Déficit moteur des membres inférieurs", "Réflexes ostéotendineux", "Fièvre"],
    ["Dos", "Examen"],
    "Examen",
    "Interrogatoire : ancienneté, horaire mécanique ou inflammatoire, terrain (cancer, ostéoporose, immunodépression), signes généraux. Examen : rachis, palpation des épineuses, examen neurologique des membres inférieurs (déficit souvent bilatéral en cas de compression, sensibilité, réflexes), rechercher une hypoesthésie périnéale et des troubles sphinctériens, température.",
    HAS, saisie=multiple("+Hypoesthésie périnéale", "+Déficit moteur des membres inférieurs", "+Réflexes ostéotendineux", "+Fièvre", "Signe de Murphy", "Souffle carotidien")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("rch-u2-sac1", "094-15", "etiologies", "Sacralgie", "multiple", 3,
    "Sacralgie : causes à rechercher ?",
    ["Fracture de fatigue chez la femme âgée ostéoporotique", "Sacro-iliite inflammatoire", "Métastase ou tumeur sacrée", "Fracture du sacrum du post-partum"],
    ["Fesse", "Bassin"],
    "Démarche",
    "Une sacralgie impose de rechercher une cause : fracture par insuffisance osseuse (femme âgée ostéoporotique, post-partum), sacro-iliite (spondyloarthrite, infection), tumeur ou métastase, douleur projetée (pelvienne, rachis). Bilan : biologie inflammatoire, imagerie (radiographies, IRM, scanner du bassin).",
    COFER, saisie=multiple("+Fracture de fatigue chez la femme âgée ostéoporotique", "+Sacro-iliite inflammatoire", "+Métastase ou tumeur sacrée", "+Fracture du sacrum du post-partum", "Lumbago commun", "Fissure anale")))
C(Carte("rch-u2-trt1", "094-13", "prises-en-charge", "Traitements inefficaces des lombalgies", "multiple", 3,
    "Lombalgie commune : traitements non recommandés ?",
    ["Corticoïdes par voie générale", "Antiépileptiques sans radiculalgie", "Infiltrations dans la lombalgie aiguë"],
    ["Lombalgie", "Recommandations"],
    "Efficacité",
    "Lombalgie commune : maintien de l’activité, antalgiques de palier 1 ou AINS en cure courte, kinésithérapie active en chronique. Non recommandés : corticoïdes par voie générale, infiltrations dans la lombalgie commune aiguë, antiépileptiques pour la lombalgie sans radiculalgie, repos au lit ; antidépresseurs discutés dans la lombalgie chronique.",
    HAS, saisie=multiple("+Corticoïdes par voie générale", "+Antiépileptiques sans radiculalgie", "+Infiltrations dans la lombalgie aiguë", "Maintien de l’activité", "Kinésithérapie active en chronique")))
C(Carte("rch-u2-cpl1", "094-11", "etiologies", "Rachialgie compliquée", "match", 3,
    "Associer chaque rachialgie compliquée à son mécanisme.",
    ["Appariement"],
    ["Racine", "Douleur"],
    "Conflit",
    "Une rachialgie est compliquée par une atteinte neurologique : syndrome de la queue de cheval par hernie volumineuse, sciatique L5 ou S1 par hernie discale, cruralgie L3 ou L4 (plus souvent arthrosique après 50 ans), névralgie cervicobrachiale par uncarthrose rétrécissant le foramen.",
    COFER, saisie=appariement(("Queue de cheval", "Hernie volumineuse"), ("Cruralgie L3", "Arthrose après 50 ans"), ("Névralgie cervicobrachiale", "Uncarthrose"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("rch-x2-sec1", "094-10", "etiologies", "Rachialgies secondaires", "multiple", 2,
    "Causes de rachialgie secondaire ?",
    ["Fracture ostéoporotique", "Spondylodiscite", "Anévrisme de l’aorte abdominale"],
    ["Rachis", "Drapeaux rouges"],
    "Secondaire",
    "Rachialgies secondaires : infection (spondylodiscite), tumeur (métastases, myélome), fracture ostéoporotique, rhumatisme inflammatoire (spondyloarthrite), causes viscérales projetées (anévrisme aortique, pancréas, rein).",
    COFER, saisie=multiple("+Fracture ostéoporotique", "+Spondylodiscite", "+Anévrisme de l’aorte abdominale", "Discopathie dégénérative banale", "Lombalgie posturale")))
C(Carte("rch-x2-chr1", "094-08", "signes", "Drapeaux jaunes", "truefalse", 2,
    "Lombalgie, risque de chronicité : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rachis", "Psychosocial"],
    "Repérage",
    "Facteurs de risque de chronicité (drapeaux jaunes) : croyances erronées, peur-évitement, détresse émotionnelle, insatisfaction au travail, contexte d’indemnisation. Ils se repèrent dès 2 à 4 semaines, par exemple avec l’outil STarT Back.",
    HAS, saisie=vrai_faux("V Repérage dès 2 à 4 semaines | Repérage après 1 an", "V Outil STarT Back | Score de Wells", "V Indemnisation : facteur de risque | Indemnisation : facteur protecteur")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("rch-z2-ext1", "094-09", "etiologies", "Causes extra-rachidiennes de rachialgie", "multiple", 2,
    "Rachialgie : causes extra-rachidiennes ?",
    ["Colique néphrétique", "Pancréatite", "Anévrisme aortique"],
    ["Dos", "Douleur"],
    "Viscéral",
    "Causes extra-rachidiennes : dissection ou anévrisme de l’aorte, colique néphrétique, pancréatite, ulcère gastrique postérieur, cholécystite, infarctus, embolie pulmonaire, tumeur rétropéritonéale. Causes rachidiennes secondaires : fracture, métastase, myélome, plus rarement tumeur primitive, spondylodiscite (ponction-biopsie discovertébrale), rhumatisme inflammatoire.",
    COFER, saisie=multiple("+Colique néphrétique", "+Pancréatite", "+Anévrisme aortique", "Spondylodiscite", "Hernie discale")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("rch-a3-pass1", "094-12", "prises-en-charge", "Lombalgie : traitements passifs", "unique", 2,
    "Lombalgie chronique : traitement non recommandé seul ?",
    ["Massages isolés"],
    ["Lombalgie", "Rachis"],
    "Passif",
    "Lombalgie : rester actif, antalgiques de courte durée si besoin, arrêt court si nécessaire ; chronique : exercice physique supervisé, kinésithérapie active, TCC, programmes de réadaptation pluridisciplinaires si échec ; les traitements passifs isolés (massages, ceinture, repos) ne sont pas recommandés ; repérer les drapeaux jaunes.",
    HAS, saisie=unique("+Massages isolés", "Exercice physique supervisé", "Programme de réadaptation", "Thérapie cognitivo-comportementale")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("rch-b3-extra1", "094-14", "signes", "Lombalgie non mécanique", "multiple", 2,
    "Lombalgie : arguments pour une origine non mécanique ?",
    ["Non soulagée par le repos", "Douleur nocturne", "Fièvre"],
    ["Rachis", "Lombalgie"],
    "Arguments",
    "Lombalgies d’origine extrarachidienne : anévrisme de l’aorte (fissuration : urgence chirurgicale vitale, instabilité hémodynamique), dissection aortique, pyélonéphrite, colique néphrétique, pancréatite ou cancer du pancréas, ulcère postérieur ; douleur non soulagée par le repos, nocturne, signes généraux.",
    COFER, saisie=multiple("+Non soulagée par le repos", "+Douleur nocturne", "+Fièvre", "Aggravée par la flexion", "Soulagée en décubitus")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("rch-c3-sonn1", "094-03", "signes", "Rachialgie : signe de la sonnette", "unique", 2,
    "Lombalgie : douleur radiculaire reproduite par la pression paravertébrale ?",
    ["Signe de la sonnette"],
    ["Rachis", "Examen"],
    "Signe",
    "Interrogatoire d’une rachialgie : mode de début, horaire (mécanique ou inflammatoire), irradiation, drapeaux rouges. Examen : statique, mobilité (Schober, distance doigts-sol), signe de la sonnette (pression paravertébrale reproduisant la radiculalgie), Lasègue, examen neurologique, sensibilité périnéale et tonus anal (queue de cheval : déficit souvent bilatéral en cas de compression).",
    COFER, saisie=unique("+Signe de la sonnette", "Signe de Lasègue croisé", "Indice de Schober", "Signe de Lhermitte")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("rch-d3-cpl1", "094-11", "maladies", "Rachialgie compliquée : définition", "multiple", 2,
    "Rachialgie compliquée : complications neurologiques ?",
    ["Syndrome de la queue de cheval", "Myélopathie cervicale", "Radiculopathie déficitaire"],
    ["Rachis", "Neurologie"],
    "Complications",
    "Une rachialgie est compliquée par une atteinte neurologique : radiculalgie (sciatique, cruralgie, névralgie cervico-brachiale), radiculopathie déficitaire, syndrome de la queue de cheval, compression médullaire (myélopathie) ; causes : hernie discale, arthrose, sténose canalaire, causes tumorales ou infectieuses.",
    COFER, saisie=multiple("+Syndrome de la queue de cheval", "+Myélopathie cervicale", "+Radiculopathie déficitaire", "Contracture paravertébrale", "Lumbago")))
C(Carte("rch-d3-trt1", "094-13", "prises-en-charge", "Lombalgie chronique : traitements", "multiple", 2,
    "Lombalgie commune chronique : traitements recommandés ?",
    ["Kinésithérapie active", "Restauration fonctionnelle", "Maintien de l’activité"],
    ["Lombalgie", "Chronique"],
    "Traitements",
    "Lombalgie commune : maintien de l’activité, antalgiques de palier 1 (AINS courte durée), kinésithérapie active en chronique, programmes de restauration fonctionnelle, approche biopsychosociale ; antidépresseurs discutés dans la lombalgie chronique ; corticoïdes généraux et repos au lit non recommandés.",
    HAS, saisie=multiple("+Kinésithérapie active", "+Restauration fonctionnelle", "+Maintien de l’activité", "Repos au lit prolongé", "Corset rigide permanent")))
C(Carte("rch-d3-sac1", "094-15", "imagerie", "Sacralgie : imagerie", "unique", 2,
    "Sacralgie de la femme âgée, radiographies normales : examen ?",
    ["IRM du bassin"],
    ["Sacrum", "Fracture"],
    "Examen",
    "Une sacralgie impose de rechercher une cause : fracture de contrainte du sacrum (femme âgée ostéoporotique, post-partum, radiothérapie), tumeur, infection, sacro-iliite, douleur projetée ; radiographies souvent normales : IRM ou scanner du bassin, scintigraphie.",
    COFER, saisie=unique("+IRM du bassin", "Radiographie de contrôle à 6 mois", "Échographie abdominale", "Électromyogramme")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("rch-e3-rare1", "094-10", "etiologies", "Rachialgies : causes rares", "match", 2,
    "Indice et cause de rachialgie secondaire : appariez.",
    ["Appariement"],
    ["Rachis", "Douleur"],
    "Causes",
    "Autres étiologies de rachialgie secondaire : ostéome ostéoïde (sujet jeune, douleur nocturne calmée par l’aspirine), maladie de Paget (élévation isolée des phosphatases alcalines, vertèbre élargie), myélome (vertèbre lytique, pic monoclonal), hyperparathyroïdie, spondylodiscite, tumeurs, causes viscérales (anévrisme aortique, pancréas, rein).",
    COFER, saisie=appariement(("Douleur nocturne calmée par l’aspirine", "Ostéome ostéoïde"), ("Phosphatases alcalines isolément élevées", "Maladie de Paget"), ("Pic monoclonal", "Myélome"), ("Douleur pulsatile et masse abdominale", "Anévrisme aortique"))))
C(Carte("rch-e3-fdr1", "094-05", "etiologies", "Lombalgie : facteurs de chronicisation", "multiple", 2,
    "Lombalgie : facteurs psychosociaux de chronicisation ?",
    ["Peur-évitement", "Catastrophisme", "Insatisfaction au travail"],
    ["Lombalgie", "Psychosocial"],
    "Drapeaux jaunes",
    "Facteurs de risque de rachialgie : port de charges, vibrations, postures pénibles, sédentarité, tabac, obésité ; facteurs de chronicisation (drapeaux jaunes) : croyances erronées (peur-évitement), catastrophisme, anxiété, dépression, insatisfaction au travail, faible latitude décisionnelle, conflit ou litige, attitude passive.",
    HAS, saisie=multiple("+Peur-évitement", "+Catastrophisme", "+Insatisfaction au travail", "Pratique sportive régulière", "Satisfaction au travail")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("rch-f3-ext1", "094-14", "maladies", "Lombalgie : causes digestives et gynécologiques", "multiple", 2,
    "Lombalgie symptomatique : causes viscérales ?",
    ["Pancréatite", "Ulcère gastrique postérieur", "Endométriose"],
    ["Dos", "Viscères"],
    "Causes",
    "Causes extrarachidiennes de lombalgie : vasculaires (anévrisme de l’aorte abdominale fissuré, dissection), urologiques (colique néphrétique, pyélonéphrite), digestives (pancréatite, cancer du pancréas, ulcère postérieur), gynécologiques (endométriose, salpingite), rétropéritonéales (hématome, fibrose) ; arguments : douleur non mécanique, signes associés.",
    COFER, saisie=multiple("+Pancréatite", "+Ulcère gastrique postérieur", "+Endométriose", "Gonarthrose", "Cataracte")))
C(Carte("rch-f3-sec1", "094-09", "signes", "Rachialgie : drapeaux rouges", "multiple", 2,
    "Rachialgie : signes d’alerte d’une cause secondaire ?",
    ["Douleur nocturne insomniante", "Antécédent de cancer", "Fièvre"],
    ["Dos", "Alerte"],
    "Drapeaux rouges",
    "Drapeaux rouges d’une rachialgie : âge < 20 ou > 50 ans, douleur non mécanique (nocturne, insomniante), traumatisme, antécédent de cancer, altération de l’état général, fièvre, immunodépression, corticothérapie prolongée, toxicomanie IV, déficit neurologique, raideur rachidienne persistante, douleur thoracique ; causes : fracture, cancer, infection, rhumatisme inflammatoire.",
    HAS, saisie=multiple("+Douleur nocturne insomniante", "+Antécédent de cancer", "+Fièvre", "Douleur soulagée par le repos", "Douleur mécanique après un effort")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("rch-h3-int1", "094-03", "signes", "Rachialgie : interrogatoire", "multiple", 2,
    "Rachialgie : éléments d’interrogatoire orientant ?",
    ["Ancienneté", "Prise de corticoïdes", "Ostéoporose connue"],
    ["Dos", "Interrogatoire"],
    "Interrogatoire",
    "Interrogatoire d’une rachialgie : ancienneté, horaire mécanique ou inflammatoire, terrain (ostéoporose, corticoïdes, cancer), troubles sphinctériens ; examen : sensibilité périnéale si troubles sphinctériens et tonus anal au toucher rectal.",
    COFER, saisie=multiple("+Ancienneté", "+Prise de corticoïdes", "+Ostéoporose connue", "Groupe sanguin", "Couleur des cheveux")))
C(Carte("rch-h3-ex1", "094-03", "signes", "Rachialgie : examen neurologique", "multiple", 2,
    "Rachialgie avec troubles sphinctériens : examen à faire ?",
    ["Sensibilité périnéale", "Tonus anal au toucher rectal"],
    ["Dos", "Périnée"],
    "Examen",
    "Rachialgie avec troubles sphinctériens : rechercher une anesthésie en selle (sensibilité périnéale) et un déficit du tonus anal au toucher rectal ; un déficit souvent bilatéral évoque une compression (queue de cheval).",
    COFER, saisie=multiple("+Sensibilité périnéale", "+Tonus anal au toucher rectal", "Réflexe cornéen", "Fond d’œil")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("rch-i3-trt1", "094-13", "prises-en-charge", "Lombalgie : traitements", "truefalse", 2,
    "Traitement des rachialgies : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Dos", "Traitement"],
    "Traitement",
    "Rachialgie aiguë : maintien de l’activité, antalgiques de palier 1 (paracétamol possible bien que son efficacité soit mal démontrée), AINS à la dose minimale efficace sur une courte durée si besoin ; chronique : activité physique, kinésithérapie active, approche biopsychosociale ; antidépresseurs discutés dans la lombalgie chronique.",
    HAS, saisie=vrai_faux("V AINS à la dose minimale sur une courte durée | AINS au long cours", "V Approche biopsychosociale si chronique | Repos au lit prolongé si chronique", "F Efficacité du paracétamol solidement démontrée | Efficacité du paracétamol mal démontrée")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("rch-j3-sac1", "094-15", "etiologies", "Sacralgie : causes", "multiple", 3,
    "Douleur du sacrum : étiologies à ne pas manquer ?",
    ["Fracture par insuffisance osseuse", "Chordome", "Douleur projetée pelvienne"],
    ["Bassin", "Sacrum"],
    "Sacralgie",
    "Une sacralgie impose de rechercher une cause : fracture par insuffisance osseuse (femme âgée ostéoporotique, post-partum, radiothérapie ; radiographies souvent normales : IRM ou scanner), sacro-iliite, tumeur (chordome, métastase), douleur projetée d’origine pelvienne ou rachidienne.",
    COFER, saisie=multiple("+Fracture par insuffisance osseuse", "+Chordome", "+Douleur projetée pelvienne", "Hernie inguinale", "Cystite")))
C(Carte("rch-j3-cpl1", "094-11", "etiologies", "Rachialgie compliquée : causes", "match", 3,
    "Associer chaque complication à sa cause typique",
    ["Appariement"],
    ["Rachis", "Nerf"],
    "Compliquée",
    "Une rachialgie est compliquée par une atteinte neurologique : radiculalgie (hernie discale, névralgie cervicobrachiale par uncarthrose rétrécissant le foramen), claudication neurogène par canal lombaire étroit (sténose canalaire), compression médullaire ou syndrome de la queue de cheval ; causes tumorales et infectieuses à évoquer.",
    COFER, saisie=appariement(("Névralgie cervicobrachiale du sujet âgé", "Uncarthrose"), ("Claudication neurogène", "Canal lombaire étroit"), ("Sciatique du sujet jeune", "Hernie discale"), ("Paraparésie et fièvre", "Épidurite infectieuse"))))

# --- couverture 2026-12 (vague 44) ---
C(Carte("rch-l3-sec1", "094-09", "etiologies", "Rachialgie secondaire : causes", "match", 2,
    "Associer chaque rachialgie secondaire à son élément d’orientation",
    ["Appariement"],
    ["Dos", "Drapeau rouge"],
    "Causes",
    "Principales causes de rachialgie secondaire : infectieuses (spondylodiscite, en particulier après une bactériémie : ponction-biopsie discovertébrale si hémocultures négatives), tumorales (métastases, myélome, plus rarement tumeur primitive), fracturaires (tassement ostéoporotique), rhumatisme inflammatoire ; causes extra-rachidiennes : ulcère gastrique postérieur, pancréas, anévrisme aortique, rein.",
    COFER, saisie=appariement(("Spondylodiscite", "Ponction-biopsie discovertébrale"), ("Ulcère gastrique postérieur", "Cause extra-rachidienne"), ("Métastase vertébrale", "Cancer connu"), ("Tassement ostéoporotique", "Traumatisme minime"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("rch-n3-sac1", "094-15", "etiologies", "Sacralgie : démarche", "multiple", 2,
    "Douleur sacrée : quelles étiologies évoquer ?",
    ["Fracture de fatigue du sacrum", "Sacro-iliite", "Métastase", "Douleur projetée pelvienne"],
    ["Bassin", "Lombes"],
    "Sacralgie",
    "Une sacralgie impose de rechercher une cause : fracture de fatigue du sacrum (femme âgée ostéoporotique, radiothérapie pelvienne), sacro-iliite (spondyloarthrite, infection), tumeur (métastase, chordome), douleur projetée d’origine pelvienne (gynécologique, rectale) ; radiographies souvent normales : IRM ou scanner, voire scintigraphie.",
    COFER, saisie=multiple("+Fracture de fatigue du sacrum", "+Sacro-iliite", "+Métastase", "+Douleur projetée pelvienne", "Lombalgie commune isolée", "Hémorroïdes")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("rch-o3-sec1", "094-09", "etiologies", "Rachialgie secondaire : causes", "match", 2,
    "Associer chaque contexte de rachialgie à sa cause secondaire",
    ["Appariement"],
    ["Rachis", "Drapeaux rouges"],
    "Causes",
    "Principales causes de rachialgie secondaire : infectieuse (spondylodiscite : fièvre, hémocultures, ponction-biopsie discovertébrale si hémocultures négatives), tumorale (métastases surtout, myélome, plus rarement tumeur primitive), inflammatoire (spondyloarthrite), fracturaire (fracture ostéoporotique) ; causes extra-rachidiennes : dissection aortique, pancréatite, ulcère postérieur, pathologie pleuropulmonaire, colique néphrétique ; drapeaux rouges : altération de l’état général, fièvre, douleur nocturne.",
    COFER, saisie=appariement(("Fièvre et douleur après bactériémie", "Spondylodiscite"), ("Antécédent de cancer du sein", "Métastase vertébrale"), ("Douleur en fin de nuit, raideur matinale", "Spondyloarthrite"), ("Femme âgée après effort minime", "Fracture ostéoporotique"))))

# --- couverture 2026-12 (vague 51) ---
C(Carte("rch-s3-chr1", "094-12", "prises-en-charge", "Lombalgie chronique en échec", "unique", 2,
    "Lombalgie chronique en échec du traitement de première ligne : prise en charge recommandée ?",
    ["Programme de réadaptation pluridisciplinaire"],
    ["Rachis", "Rééducation"],
    "Prise en charge",
    "Lombalgie : rester actif, antalgiques de courte durée si besoin, arrêt court si nécessaire, kinésithérapie active ; lombalgie chronique : exercice physique et, en cas d’échec, programmes de réadaptation pluridisciplinaires ; pas d’opioïdes forts au long cours ni de repos au lit.",
    HAS, saisie=unique("+Programme de réadaptation pluridisciplinaire", "Infiltrations épidurales répétées chaque mois", "Opioïdes forts au long cours", "Repos strict au lit")))
C(Carte("rch-s3-aaa1", "094-14", "etiologies", "Lombalgie et choc", "unique", 2,
    "Lombalgie brutale avec instabilité hémodynamique : diagnostic à évoquer ?",
    ["Anévrisme aortique fissuré"],
    ["Aorte", "Urgence"],
    "Cause",
    "Lombalgies d’origine extrarachidienne : anévrisme de l’aorte abdominale fissuré (lombalgie brutale, instabilité hémodynamique, masse battante : urgence chirurgicale vitale), dissection aortique, colique néphrétique, pyélonéphrite, pancréatite, ulcère postérieur, cancer du pancréas, pathologie gynécologique.",
    HAS, saisie=unique("+Anévrisme aortique fissuré", "Hernie discale L5-S1 compressive", "Lumbago", "Spondylarthrite")))
C(Carte("rch-s3-rx1", "094-06", "imagerie", "Lombalgie commune : radiographies", "unique", 2,
    "Lombalgie commune sans drapeau rouge : place des radiographies ?",
    ["Non systématiques"],
    ["Rachis", "Radiographie"],
    "Imagerie",
    "Imagerie devant une rachialgie : aucune imagerie dans la lombalgie commune sans drapeau rouge ; elle se discute devant un changement de tableau, une évolution au-delà de quelques semaines ou avant geste invasif ; IRM en urgence si déficit neurologique, douleur inflammatoire, fièvre, antécédent de cancer.",
    HAS, saisie=unique("+Non systématiques", "Toujours à J1", "Avant tout arrêt de travail", "Annuelles")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("rch-t3-met1", "094-09", "etiologies", "Rachialgie tumorale : cause", "unique", 2,
    "Rachialgie tumorale : cause la plus fréquente ?",
    ["Métastase vertébrale"],
    ["Rachis", "Tumeur"],
    "Cause",
    "Principales causes de rachialgie secondaire : infectieuses (spondylodiscite), tumorales (métastases vertébrales surtout, myélome, plus rarement tumeur primitive), inflammatoires, fractures ostéoporotiques, causes extra-rachidiennes ; drapeaux rouges : fièvre, altération de l’état général, douleur nocturne, antécédent de cancer.",
    COFER, saisie=unique("+Métastase vertébrale", "Tumeur osseuse primitive maligne", "Neurinome", "Angiome vertébral")))
C(Carte("rch-t3-jau1", "094-01", "signes", "Lombalgie : drapeaux jaunes", "unique", 2,
    "Lombalgie : nom des facteurs psychosociaux de passage à la chronicité ?",
    ["Drapeaux jaunes"],
    ["Rachis", "Chronicité"],
    "Facteurs",
    "Rachialgies : cervicalgie (douleur du rachis cervical), dorsalgie, lombalgie (chronique au-delà de 3 mois) ; facteurs de passage à la chronicité (drapeaux jaunes) : croyances erronées, peur-évitement, anxiété, dépression, insatisfaction au travail, attentes de traitement passif ; les drapeaux rouges sont les signes de la rachialgie secondaire.",
    HAS, saisie=unique("+Drapeaux jaunes", "Drapeaux rouges", "Drapeaux verts", "Signes de Lasègue")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("rch-ov4-cauda1", "094-11", "complications", "Syndrome de la queue de cheval", "unique", 5,
    "Sciatique bilatérale, anesthésie en selle, rétention urinaire : diagnostic ?",
    ["Syndrome de la queue de cheval"],
    ["Urgence chirurgicale", "Troubles sphinctériens"],
    "Anesthésie en selle",
    "Syndrome de la queue de cheval : radiculalgie souvent bilatérale, hypoesthésie en selle, troubles sphinctériens (rétention, incontinence, hypotonie anale) et sexuels, déficit moteur ; urgence : IRM sans délai et décompression chirurgicale (volumineuse hernie discale le plus souvent). La myélopathie cervicale donne un syndrome pyramidal, sans anesthésie en selle.",
    COFER, saisie=unique("+Syndrome de la queue de cheval", "Myélopathie cervicarthrosique", "Lombosciatique commune", "Polyradiculonévrite de Guillain-Barré")))
C(Carte("rch-ov4-tass1", "094-09", "maladies", "Tassement vertébral ostéoporotique", "unique", 4,
    "Corticoïdes au long cours, dorsalgie brutale après une toux : diagnostic ?",
    ["Tassement ostéoporotique"],
    ["Fracture par fragilité", "Effort minime"],
    "Corticothérapie",
    "Fracture vertébrale par fragilité (tassement ostéoporotique) : douleur rachidienne brutale après un effort minime (toux, port d’une charge) ou sans cause, chez une personne ostéoporotique (âge, ménopause, corticothérapie). Radiographie ou IRM ; rechercher les signes d’une cause maligne (myélome, métastase) avant de conclure, puis traiter l’ostéoporose.",
    COFER, saisie=unique("+Tassement ostéoporotique", "Métastase vertébrale", "Spondylodiscite infectieuse", "Hernie discale")))
C(Carte("rch-ov4-spa1", "094-09", "maladies", "Lombalgie inflammatoire du jeune", "unique", 4,
    "Adulte jeune, lombalgie de {4-12} mois, réveils en fin de nuit, raideur matinale : diagnostic ?",
    ["Spondyloarthrite axiale"],
    ["Horaire inflammatoire", "Sacro-iliite"],
    "Réveils nocturnes",
    "Lombalgie inflammatoire du sujet jeune (début avant 45 ans, évolution de plus de 3 mois, réveils en 2e partie de nuit, dérouillage matinal prolongé, amélioration à l’exercice et sous AINS) : évoquer une spondyloarthrite axiale ; rechercher enthésites, uvéite, psoriasis, MICI, HLA-B27 et sacro-iliite à l’imagerie (radiographie, IRM).",
    COFER, saisie=unique("+Spondyloarthrite axiale", "Spondylodiscite infectieuse", "Lombalgie commune", "Hernie discale")))
C(Carte("rch-ov4-chron1", "094-08", "signes", "Drapeaux jaunes : chronicité", "unique", 4,
    "Lombalgie depuis {4-8} semaines, kinésiophobie, arrêt de travail prolongé : risque ?",
    ["Passage à la chronicité"],
    ["Drapeaux jaunes", "Peur-évitement"],
    "Facteurs psychosociaux",
    "Drapeaux jaunes (facteurs psychosociaux de passage à la chronicité) : peur et évitement du mouvement, catastrophisme, croyance que la douleur traduit une lésion grave, dépression, insatisfaction au travail, arrêt de travail prolongé, attente de traitements passifs. À repérer dès 2 à 4 semaines pour adapter la prise en charge (activité, kinésithérapie active, approche cognitivo-comportementale).",
    HAS, saisie=unique("+Passage à la chronicité", "Syndrome de la queue de cheval", "Spondylodiscite infectieuse", "Cause tumorale")))
C(Carte("rch-ov4-s1", "094-03", "signes", "Radiculalgie S1", "unique", 7,
    "Sciatique jusqu’à la plante du pied, réflexe achilléen aboli : racine ?",
    ["S1"],
    ["Face postérieure", "Achilléen"],
    "Réflexe achilléen",
    "Radiculalgie S1 : douleur de la fesse, face postérieure de cuisse et de jambe, talon, plante et bord externe du pied, réflexe achilléen diminué ou aboli, déficit de la flexion plantaire (marche sur la pointe). L5 : face latérale de jambe, dos du pied jusqu’au gros orteil, déficit des releveurs, réflexes normaux. L3-L4 (cruralgie) : face antérieure de cuisse, réflexe rotulien.",
    COFER, saisie=unique("+S1", "L5", "L4", "S2")))
C(Carte("rch-ov4-sacr1", "094-15", "maladies", "Sacralgie du sujet âgé : fracture par insuffisance", "unique", 5,
    "Ostéoporose, sacralgie brutale sans traumatisme, appui difficile : diagnostic ?",
    ["Fracture du sacrum"],
    ["Insuffisance osseuse", "IRM ou scanner"],
    "Sans traumatisme",
    "Sacralgie brutale de la femme âgée ostéoporotique sans traumatisme : fracture du sacrum par insuffisance osseuse, souvent invisible sur la radiographie ; diagnostic par IRM ou scanner. Éliminer une métastase et une sacro-iliite infectieuse ; traitement : antalgiques, mise en charge selon la douleur, traitement de l’ostéoporose.",
    COFER, saisie=unique("+Fracture du sacrum", "Infection du sacrum", "Spondyloarthrite", "Métastase sacrée")))
C(Carte("rch-ov4-myelo1", "094-11", "complications", "Myélopathie cervicale", "unique", 5,
    "Cervicalgies, mains maladroites, marche spastique, Babinski bilatéral : complication ?",
    ["Myélopathie cervicale"],
    ["Syndrome pyramidal", "Arthrose du rachis"],
    "Babinski bilatéral",
    "Myélopathie cervicarthrosique : compression médullaire chronique par arthrose et discopathie, après 50 ans ; maladresse et engourdissement des mains, marche spastique, syndrome pyramidal (Babinski, réflexes vifs), parfois troubles sphinctériens. IRM cervicale et avis chirurgical. La queue de cheval atteint les racines lombosacrées : déficit périphérique, anesthésie en selle.",
    COFER, saisie=unique("+Myélopathie cervicale", "Syndrome de la queue de cheval", "Névralgie cervico-brachiale", "Syndrome du canal carpien")))
C(Carte("rch-ov4-myelome1", "094-10", "maladies", "Rachialgie et pic monoclonal : myélome", "unique", 4,
    "Lombalgie, anémie, VS élevée, pic monoclonal IgG : diagnostic ?",
    ["Myélome multiple"],
    ["Plasmocytes", "Lésions lytiques"],
    "Pic monoclonal",
    "Myélome multiple : prolifération plasmocytaire maligne, rachialgies et fractures vertébrales (lésions lytiques), anémie, VS élevée, pic monoclonal à l’électrophorèse des protéines, hypercalcémie, insuffisance rénale. Électrophorèse et immunofixation des protéines, chaînes légères libres sériques, myélogramme ; IRM du rachis et imagerie du squelette.",
    COFER, saisie=unique("+Myélome multiple", "Métastase vertébrale", "Tassement ostéoporotique", "Spondylodiscite infectieuse")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-094-01", "094-06", "imagerie", "Rachialgie", "unique", 5,
    "Lombalgie brutale d’une femme ostéoporotique de 75 ans : premier examen ?",
    ["Radiographie du rachis"],
    ["Fracture vertébrale", "Tassement"],
    "Exploration",
    "Après 70 ans ou sous corticoïdes, une rachialgie aiguë fait chercher un tassement par radiographies.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Radiographie du rachis", "IRM cérébrale", "Scintigraphie", "EMG")))
C(Carte("v70-094-02", "094-06", "imagerie", "Rachialgie", "unique", 5,
    "Signe radiographique d’un tassement malin ?",
    ["Lyse du mur postérieur"],
    ["Vertèbre borgne", "Au-dessus de T5"],
    "Imagerie",
    "Lyse, pédicule absent (vertèbre borgne), siège au-dessus de T5 et masse évoquent la malignité.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Lyse du mur postérieur", "Pincement discal", "Ostéophytes", "Condensation des plateaux")))
C(Carte("v70-094-03", "094-07", "etiologies", "Rachialgie", "unique", 5,
    "Rachialgie nocturne, raideur matinale > 30 minutes avant 45 ans : quelle maladie ?",
    ["Spondyloarthrite"],
    ["Fessalgies à bascule", "AINS très efficaces"],
    "Étiologie",
    "Un rythme inflammatoire chez un sujet jeune fait rechercher une spondyloarthrite : bassin de face, IRM sacro-iliaque, HLA-B27.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Spondyloarthrite", "Coccygodynie", "Tassement", "Canal étroit")))
C(Carte("v70-094-04", "094-12", "prises-en-charge", "Lombalgie", "unique", 4,
    "Lombalgie aiguë : opioïdes faibles, quelle place ?",
    ["En dernier recours"],
    ["Courte durée", "Risque de dépendance"],
    "Prise en charge",
    "Les opioïdes ne sont pas recommandés d’emblée ; durée la plus courte possible.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+En dernier recours", "Systématiquement la nuit", "Au long cours", "Avec benzodiazépines")))
C(Carte("v70-094-05", "094-12", "sante-publique", "Lombalgie", "unique", 5,
    "« Drapeaux jaunes » de la lombalgie : que désignent-ils ?",
    ["Facteurs psychosociaux"],
    ["Peurs, kinésiophobie", "Risque de chronicité"],
    "Santé publique",
    "Drapeaux jaunes : peurs, évitement, dépression, catastrophisme ; bleus et noirs : travail ; rouges : causes graves.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Facteurs psychosociaux", "Signes de gravité", "Anomalies IRM", "Examens biologiques")))
C(Carte("v70-094-06", "094-16", "prises-en-charge", "Coccygodynie", "unique", 5,
    "Coccygodynie rebelle aux antalgiques : geste local ?",
    ["Infiltration de corticoïdes"],
    ["Disque sacrococcygien", "Coussin adapté"],
    "Prise en charge",
    "Après antalgiques et coussin évidé, l’infiltration du disque ou de la bursite est proposée.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Infiltration de corticoïdes", "Coccygectomie d’emblée", "Morphine locale", "Radiothérapie")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-094-07", "094-12", "prises-en-charge", "Rachialgie", "unique", 4,
    "Lombalgie commune : combien de jours d’alitement prescrire ?",
    ["Aucun"],
    ["Mouvement", "Reprise précoce"],
    "Prise en charge",
    "Le repos au lit retarde la guérison.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Aucun", "Trois", "Sept", "Quinze")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-094-08", "094-07", "seuils", "Lombalgie", "unique", 5,
    "Lombalgie : au-dessous de quel âge est-ce un signe d’alerte ?",
    ["20 ans"],
    ["Drapeau rouge", "Cause secondaire"],
    "Repère",
    "Avant 20 ans ou après 50 ans au premier épisode : chercher une cause.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+20 ans", "35 ans", "45 ans", "55 ans")))
C(Carte("v70-094-09", "094-07", "maladies", "Lombalgie", "unique", 5,
    "Lombalgie du fumeur âgé avec masse battante de l’abdomen : quel diagnostic ?",
    ["Anévrisme de l’aorte"],
    ["Douleur brutale", "Échographie au lit"],
    "Repère",
    "Une lombalgie brutale après 60 ans peut être une fissuration anévrismale.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Anévrisme de l’aorte", "Hernie discale", "Spondylolisthésis", "Colique néphrétique")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-094-10", "094-06", "imagerie", "Rachialgie", "unique", 6,
    "IRM du rachis : discopathie Modic 1, que signifie-t-elle ?",
    ["Inflammation"],
    ["Hypersignal T2, hyposignal T1", "Plateaux vertébraux œdémateux"],
    "Imagerie",
    "Modic 2 : graisse ; Modic 3 : sclérose.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Inflammation", "Graisse", "Ossification", "Cancer")))
C(Carte("v70-094-11", "094-07", "signes", "Rachialgie", "unique", 6,
    "Lombalgie qui irradie vers l’aine, malade agité : quelle origine ?",
    ["Rénale"],
    ["Colique néphrétique", "Pas de position calmante"],
    "Sémiologie",
    "Une lombalgie mécanique est soulagée par le repos.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Rénale", "Discale", "Musculaire", "Ligamentaire")))
C(Carte("v70-094-12", "094-12", "medicaments", "Lombalgie", "unique", 6,
    "Lombalgie commune : quel antalgique éviter par inefficacité et risque ?",
    ["Morphine"],
    ["Dépendance", "Chronicisation"],
    "Traitement",
    "HAS 2019 : opioïdes forts non indiqués en routine.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Morphine", "Ibuprofène", "Paracétamol", "Kétoprofène")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-094-13", "094-01", "sante-publique", "Rachialgie", "unique", 6,
    "Lombalgie : quelle part de la population en souffre au cours de sa vie ?",
    ["Environ 80 %"],
    ["Première cause d’invalidité avant 45 ans", "90 % guérissent en 6 semaines"],
    "Proportion",
    "Moins de 1 cas sur 100 cache une maladie grave.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Environ 80 %", "Environ 10 %", "Environ 25 %", "Environ 1 %")))
C(Carte("v70-094-14", "094-06", "imagerie", "Rachialgie", "unique", 7,
    "Lombalgie : quelle découverte à l’IRM est banale après 50 ans ?",
    ["Protrusion discale"],
    ["Un sujet sain sur trois", "Sans corrélation clinique"],
    "Imagerie",
    "L’expliquer évite un effet nocebo.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Protrusion discale", "Lyse vertébrale", "Épidurite", "Fracture du sacrum")))
C(Carte("v70-094-15", "094-07", "maladies", "Rachialgie", "unique", 7,
    "Rachialgie et sueurs nocturnes d’un héroïnomane : quelle cause ?",
    ["Spondylodiscite"],
    ["Injections", "Hémocultures"],
    "Diagnostic",
    "Chercher une endocardite associée.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Spondylodiscite", "Scoliose", "Canal étroit", "Lumbago")))
C(Carte("v70-094-16", "094-12", "prises-en-charge", "Rachialgie", "unique", 6,
    "Lombalgie : à partir de quelle durée d’arrêt adresser au médecin du travail ?",
    ["4 à 6 semaines"],
    ["Visite de préreprise", "Risque de chronicité"],
    "Repère",
    "Après 6 mois d’arrêt, une personne sur deux seulement reprend.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+4 à 6 semaines", "12 mois", "6 mois", "2 ans")))
C(Carte("v70-094-17", "094-14", "maladies", "Lombalgie", "unique", 7,
    "Lombalgie de la femme pendant les règles depuis des années : quelle cause extrarachidienne ?",
    ["Endométriose"],
    ["Ligaments utéro-sacrés", "Dysménorrhée"],
    "Diagnostic",
    "IRM pelvienne à demander.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Endométriose", "Calcul rénal", "Salpingite aiguë", "Pancréatite")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-094-18", "094-07", "signes", "Rachialgies", "unique", 7,
    "Rachialgie de l’enfant : quelle attitude ?",
    ["Rechercher une cause"],
    ["Rarement banale avant l’adolescence", "Tumeur, infection"],
    "Sémiologie",
    "Examen neurologique et radiographie.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Rechercher une cause", "Rassurer sans examen", "Attendre un an", "Prescrire un corset")))
C(Carte("v70-094-19", "094-12", "sante-publique", "Rachialgies", "unique", 7,
    "Lombalgie aiguë : quel message rassurant donner sur l’évolution ?",
    ["Guérison sous 6 semaines"],
    ["9 patients sur 10", "Reprise des activités"],
    "Santé publique",
    "Ne pas catastropher.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Guérison sous 6 semaines", "Chirurgie probable", "Arrêt de 6 mois", "Handicap définitif")))
C(Carte("v70-094-20", "094-12", "sante-publique", "Rachialgies", "unique", 7,
    "Lombalgie chronique : quel objectif principal ?",
    ["Fonction et activité"],
    ["Douleur acceptée", "Objectifs partagés"],
    "Santé publique",
    "Exercices réguliers.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Fonction et activité", "Disparition totale", "Imagerie normale", "Arrêt du travail")))
C(Carte("v70-094-21", "094-16", "signes", "Coccygodynie", "unique", 7,
    "Coccygodynie : à quel moment la douleur est-elle maximale ?",
    ["Au lever d’un siège"],
    ["Position assise prolongée", "Point exquis"],
    "Sémiologie",
    "Coussin évidé conseillé.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Au lever d’un siège", "En marchant", "Couché sur le dos", "En tournant la tête")))
C(Carte("v70-094-22", "094-16", "signes", "Coccygodynie", "unique", 7,
    "Coccygodynie : quel examen clinique confirme l’origine ?",
    ["Palpation du coccyx"],
    ["Douleur reproduite", "Toucher rectal si besoin"],
    "Exploration",
    "Mobilisation douloureuse.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Palpation du coccyx", "Marche sur les talons", "Schober", "Test de Phalen")))
C(Carte("v70-094-23", "094-16", "maladies", "Coccygodynie", "unique", 7,
    "Douleur du sillon interfessier, orifice médian et pus : quel diagnostic ?",
    ["Kyste pilonidal"],
    ["Homme jeune et pileux", "Position assise douloureuse"],
    "Repère",
    "Excision ou drainage.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Kyste pilonidal", "Furoncle labial", "Fissure anale", "Hidrosadénite")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-094-24", "094-02", "sante-publique", "Rachialgies", "unique", 7,
    "Lombalgie aiguë : quelle proportion guérit en 6 semaines ?",
    ["≈ 90 %"],
    ["Rester actif", "Récidives fréquentes"],
    "Santé publique",
    "Chronique : ≈ 7 %.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+≈ 90 %", "≈ 10 %", "≈ 30 %", "≈ 50 %")))
C(Carte("v70-094-25", "094-13", "sante-publique", "Rachialgie", "unique", 7,
    "Lombalgie aiguë : quel questionnaire repère le risque de passage à la chronicité ?",
    ["STarT Back"],
    ["Neuf questions", "Drapeaux jaunes"],
    "Évaluation",
    "Dès deux semaines d’évolution.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+STarT Back", "MMSE", "DN4", "Oswestry seul")))
C(Carte("v71-094-01", "094-01", "sante-publique", "Mal de dos partagé", "unique", 2,
    "Quelle part de la population aura mal au bas du dos dans sa vie ?",
    ["80 %"],
    ["Bénigne le plus souvent", "Premier motif d’arrêt long avant 45 ans"],
    "Part",
    "Neuf épisodes sur dix guérissent en quatre à six semaines.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+80 %", "5 %", "15 %", "25 %")))
C(Carte("v71-094-02", "094-01", "signes", "Drapeaux", "unique", 4,
    "De quelle couleur sont les drapeaux des facteurs psychosociaux de la lombalgie ?",
    ["Jaunes"],
    ["Risque de chronicité", "Croyances, peur du mouvement"],
    "Couleur",
    "Rouges : urgence. Bleus et noirs : travail.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Jaunes", "Rouges", "Verts", "Blancs")))
C(Carte("v71-094-03", "094-12", "prises-en-charge", "Bouger encadré", "unique", 3,
    "Quel traitement a la meilleure preuve dans le mal de dos chronique ?",
    ["Exercice physique supervisé"],
    ["Kinésithérapie active", "Programme à poursuivre seul"],
    "Traitement",
    "Le type d’activité compte moins que la régularité.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Exercice physique supervisé", "Repos prolongé", "Corset rigide", "Infiltrations répétées")))
C(Carte("v71-094-04", "094-12", "prises-en-charge", "Équipe complète", "unique", 5,
    "Lombalgie avec arrêt de travail de six mois : quelle filière proposer ?",
    ["Programme de réadaptation pluridisciplinaire"],
    ["Kinésithérapeute, psychologue, ergothérapeute", "Retour au travail visé"],
    "Filière",
    "Elle agit sur le corps, les croyances et le poste.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Programme de réadaptation pluridisciplinaire", "Arthrodèse d’emblée", "Invalidité immédiate", "Corset plâtré")))
C(Carte("v71-094-05", "094-12", "mecanismes", "Croyances et moral", "unique", 4,
    "Peur du mouvement, travail mal vécu : de quels facteurs s’agit-il ?",
    ["Facteurs psychosociaux"],
    ["Drapeaux jaunes", "Risque de chronicité"],
    "Type",
    "On les cherche dès le premier mois.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Facteurs psychosociaux", "Facteurs génétiques", "Facteurs mécaniques", "Facteurs infectieux")))
C(Carte("v71-094-06", "094-12", "prises-en-charge", "But du lombalgique", "unique", 4,
    "Mal de dos installé : que cherche-t-on d’abord à récupérer ?",
    ["Fonction et activité"],
    ["Travail et loisirs", "Douleur nulle non promise"],
    "But",
    "Viser zéro douleur expose à l’escalade des médicaments.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Fonction et activité", "Radiographie normale", "Souplesse parfaite", "Poids de forme")))
C(Carte("v71-094-07", "094-12", "prises-en-charge", "Rester au lit ?", "unique", 2,
    "Lumbago : que conseiller au patient pour la semaine ?",
    ["Maintenir les activités"],
    ["Guérison plus rapide", "Travail si possible"],
    "Conseil",
    "Le repos au lit retarde la guérison.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Maintenir les activités", "Rester couché", "Porter un corset", "Arrêter la marche")))
C(Carte("v71-094-08", "094-01", "signes", "Seize semaines de mal de dos", "unique", 2,
    "Au-delà de trois mois, comment qualifie-t-on une lombalgie ?",
    ["Chronique"],
    ["Retentissement professionnel", "Drapeaux jaunes"],
    "Stade",
    "Entre quatre et douze semaines, on parle de forme subaiguë.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Chronique", "Aiguë", "Récidivante", "Subaiguë")))
C(Carte("v71-094-09", "094-01", "signes", "Entre les omoplates", "unique", 2,
    "Comment nomme-t-on une douleur entre T1 et T12 ?",
    ["Dorsalgie"],
    ["Cause secondaire à chercher", "Projection viscérale possible"],
    "Mot",
    "Elle est plus souvent symptomatique que la douleur lombaire.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Dorsalgie", "Cervicalgie", "Lombalgie", "Sciatalgie")))
C(Carte("v71-094-10", "094-01", "signes", "Où finit le bas du dos", "unique", 3,
    "Quelle frontière anatomique sépare la région lombaire douloureuse de la cuisse ?",
    ["Pli fessier"],
    ["Limite haute : charnière T12-L1", "Irradiation possible"],
    "Repère",
    "Une douleur sous le genou évoque une radiculalgie.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Pli fessier", "Crête iliaque", "Creux poplité", "Trochanter")))
C(Carte("v71-094-11", "094-06", "imagerie", "Une image pour décider", "unique", 4,
    "Mal de dos commun de trois mois : à quelle condition demander une IRM ?",
    ["Si projet thérapeutique"],
    ["Infiltration ou chirurgie envisagée", "Sinon inutile"],
    "Condition",
    "Les anomalies vues sont souvent sans lien avec la douleur.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Si projet thérapeutique", "Dès que le patient la réclame", "Une fois par an", "Avant tout antalgique")))
C(Carte("v71-094-12", "094-06", "imagerie", "Avec un pacemaker ancien", "unique", 3,
    "Suspicion de spondylodiscite, pacemaker non compatible avec l’aimant : quelle imagerie choisir ?",
    ["Scanner"],
    ["Coupes", "Reconstruction osseuse"],
    "Imagerie",
    "La TEP est une autre possibilité.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Scanner", "Radiographie de face", "Échographie lombaire", "Densitométrie")))
C(Carte("v71-094-13", "094-06", "imagerie", "Aucun cliché ce matin", "unique", 2,
    "Lumbago de quatre jours à 35 ans, examen rassurant : place des clichés standard ?",
    ["Non systématiques"],
    ["Exposition inutile", "Guérison spontanée"],
    "Place",
    "Ils n’influencent pas la prise en charge.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Non systématiques", "Indispensables de face et de profil", "Obligatoires pour l’arrêt de travail", "Urgents")))
C(Carte("v71-094-14", "094-06", "imagerie", "Elle a perdu quatre centimètres", "unique", 2,
    "Douleur en barre après avoir soulevé un seau à 78 ans : quel cliché demander ?",
    ["Radiographie du rachis"],
    ["Tassement vertébral", "Face et profil"],
    "Cliché",
    "Un tassement se voit bien de profil.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Radiographie du rachis", "Échographie abdominale", "Scintigraphie thyroïdienne", "IRM cérébrale")))
C(Carte("v71-094-15", "094-06", "imagerie", "Le vertèbre borgne", "unique", 4,
    "Vertèbre effondrée chez une ancienne cancéreuse : quel aspect fait craindre une métastase ?",
    ["Lyse du mur postérieur"],
    ["Pédicule effacé", "Vertèbre borgne"],
    "Aspect",
    "Un tassement bénin respecte souvent le mur.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Lyse du mur postérieur", "Fracture du plateau supérieur", "Pincement discal", "Ostéophytes antérieurs")))
C(Carte("v71-094-16", "094-06", "imagerie", "Un hypersignal des plateaux", "unique", 5,
    "Lombalgie à recrudescence matinale, plateaux en hypersignal T2 : que traduit ce Modic ?",
    ["Inflammation"],
    ["Type 1", "Œdème de l’os"],
    "Signification",
    "Le type 2 correspond à la graisse, le type 3 à la sclérose.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Inflammation", "Dégénérescence graisseuse", "Sclérose osseuse", "Infection chronique")))
C(Carte("v71-094-17", "094-06", "imagerie", "Une image qui ne dit rien", "unique", 3,
    "Volontaires de 55 ans sans douleur : que montre souvent leur IRM lombaire ?",
    ["Protrusion discale"],
    ["Sans corrélation clinique", "Fréquente avec l’âge"],
    "Découverte",
    "Il ne faut pas lui attribuer toute douleur.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Protrusion discale", "Spondylodiscite", "Fracture vertébrale", "Épidurite")))
C(Carte("v71-094-18", "094-07", "maladies", "Mieux en bougeant", "unique", 1,
    "Lombalgie soulagée par l’activité, réveils en fin de nuit : quelle maladie ?",
    ["Spondyloarthrite"],
    ["Avant 45 ans", "HLA-B27"],
    "Maladie",
    "L’IRM des sacro-iliaques la confirme tôt.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Spondyloarthrite", "Arthrose lombaire", "Hernie discale", "Ostéoporose fracturaire")))
C(Carte("v71-094-19", "094-07", "maladies", "Hypertendu pâle", "unique", 1,
    "Lombalgie brutale avec malaise chez un hypertendu fumeur : que craindre ?",
    ["Anévrisme de l’aorte"],
    ["Fissuration", "Échographie au lit"],
    "Diagnostic",
    "La fissuration tue si elle n’est pas reconnue.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Anévrisme de l’aorte", "Lumbago simple", "Sciatique hyperalgique", "Tassement ostéoporotique")))
C(Carte("v71-094-20", "094-07", "etiologies", "Sang à la bandelette", "unique", 1,
    "Douleur lombaire en crise avec hématurie : quelle origine ?",
    ["Rénale"],
    ["Position antalgique introuvable", "Colique"],
    "Origine",
    "Le calcul bloque l’uretère.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Rénale", "Discale", "Pancréatique", "Musculaire")))
C(Carte("v71-094-21", "094-07", "complications", "Après une endocardite", "unique", 2,
    "Fièvre et raideur rachidienne au cours d’une endocardite : quelle complication ?",
    ["Spondylodiscite"],
    ["IRM du rachis", "Hémocultures positives"],
    "Complication",
    "Le germe se greffe sur le disque.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Spondylodiscite", "Sacro-iliite rhumatismale", "Tassement bénin", "Hernie discale")))
C(Carte("v71-094-22", "094-14", "maladies", "Le rein se plaint dans le dos", "unique", 1,
    "Douleur lombaire unilatérale, 39,5 °C et frissons chez une femme : quel diagnostic ?",
    ["Pyélonéphrite aiguë"],
    ["ECBU", "Contact lombaire douloureux"],
    "Diagnostic",
    "Un obstacle associé impose un drainage urgent.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Pyélonéphrite aiguë", "Lumbago fébrile grippal", "Spondylodiscite", "Colique hépatique")))
C(Carte("v71-094-23", "094-14", "maladies", "Penché en avant pour dormir", "unique", 2,
    "Douleur solaire irradiant dans le dos, calmée en chien de fusil : quel organe ?",
    ["Pancréas"],
    ["Amaigrissement", "Diabète récent"],
    "Organe",
    "Un scanner est demandé devant une altération de l’état général.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Pancréas", "Rate", "Côlon transverse", "Vésicule")))
C(Carte("v71-094-24", "094-12", "prises-en-charge", "Le passif ne suffit pas", "unique", 1,
    "Lombalgie chronique : quel soin passif ne se prescrit pas seul ?",
    ["Massages isolés"],
    ["Rééducation active", "Autonomie"],
    "Soin",
    "La rééducation active reste le pilier.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Massages isolés", "Activité physique adaptée", "Éducation thérapeutique", "Thérapie cognitive")))
C(Carte("v71-094-25", "094-12", "prises-en-charge", "Rester debout", "unique", 1,
    "Lumbago commun : quel repos au lit est utile ?",
    ["Aucun"],
    ["Activité maintenue", "Chronicisation"],
    "Durée",
    "Rester actif raccourcit l’épisode.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Aucun", "Trois jours stricts", "Une semaine", "Quinze jours")))
C(Carte("v71-094-26", "094-12", "medicaments", "Un palier à éviter", "unique", 2,
    "Quel opioïde fort écarter du traitement d’une lombalgie commune ?",
    ["Morphine"],
    ["Pas de bénéfice démontré", "Dépendance"],
    "Antalgique",
    "Aucun bénéfice démontré, et un risque de dépendance.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Morphine", "Paracétamol", "Ibuprofène", "Kétoprofène")))
C(Carte("v71-094-27", "094-12", "signes", "Un message qui rassure", "unique", 1,
    "Histoire naturelle du lumbago : que deviennent neuf patients sur dix ?",
    ["Guérison sous 6 semaines"],
    ["Évolution favorable", "Activité maintenue"],
    "Évolution",
    "Les récidives sont possibles, mais bénignes.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Guérison sous 6 semaines", "Chronicité après 3 mois", "Récidive sous 2 jours", "Chirurgie dans l’année")))
C(Carte("v71-094-28", "094-12", "medicaments", "Tramadol avec retenue", "unique", 1,
    "Lombalgie : quelle place pour la codéine ou le tramadol ?",
    ["En dernier recours"],
    ["Durée la plus courte", "Mésusage"],
    "Place",
    "Durée courte et réévaluation limitent le mésusage.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+En dernier recours", "En première intention", "En entretien prolongé", "En prévention")))
C(Carte("v71-094-29", "094-07", "signes", "Une entrée tardive", "unique", 1,
    "Premier mal de dos de l’existence : quel âge de survenue alerte ?",
    ["Début après 50 ans"],
    ["Métastase ou myélome", "Imagerie d’emblée"],
    "Âge",
    "Un cancer, une fracture ou une infection doivent être cherchés.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+Début après 50 ans", "Début vers 35 ans", "Début entre 25 et 45 ans", "Début à 30 ans")))
C(Carte("v71-094-30", "094-07", "seuils", "Trop jeune pour souffrir", "unique", 1,
    "Mal de dos de l’adolescent : quel âge limite en fait un drapeau rouge ?",
    ["20 ans"],
    ["Spondylolyse ou infection", "Tumeur possible"],
    "Âge",
    "Spondylolyse, infection et tumeur se cherchent avant de conclure.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+20 ans", "35 ans", "45 ans", "30 ans")))
C(Carte("v71-094-31", "094-03", "signes", "Un sommeil coupé", "unique", 1,
    "Mal de dos d’un homme de 25 ans amélioré par l’exercice : quel horaire évocateur ?",
    ["Réveil nocturne en 2e partie"],
    ["Raideur matinale prolongée", "Efficacité des AINS"],
    "Horaire",
    "Cet horaire oriente vers une spondyloarthrite.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Réveil nocturne en 2e partie", "Majoration en fin de journée", "Pic après le port de charges", "Gêne seulement en position assise")))
C(Carte("v71-094-32", "094-03", "signes", "Appuyer pour déclencher", "unique", 2,
    "Pression à côté de l’épineuse et douleur qui file dans la jambe : quel signe ?",
    ["Signe de la sonnette"],
    ["Conflit disco-radiculaire", "Doigt entre deux épineuses"],
    "Signe",
    "Il traduit un conflit entre le disque et la racine.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Signe de la sonnette", "Signe de Lasègue", "Signe de Schober", "Signe de Romberg")))
C(Carte("v71-094-33", "094-03", "signes", "Sur la pointe des pieds", "unique", 1,
    "Triceps sural faible et petit orteil engourdi : quelle racine ?",
    ["S1"],
    ["Réflexe achilléen", "Triceps sural"],
    "Racine",
    "L5 donne plutôt une gêne sur les talons et le gros orteil.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+S1", "L3", "L4", "D12")))
C(Carte("v71-094-34", "094-16", "medicaments", "Au bout du dos", "unique", 3,
    "Douleur de la pointe du rachis malgré coussin troué et AINS : quel geste tenter ?",
    ["Infiltration de corticoïdes"],
    ["Sous contrôle radiologique", "Avant toute chirurgie"],
    "Geste",
    "On la fait autour du disque sacrococcygien ou intercoccygien.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Infiltration de corticoïdes", "Laminectomie lombaire", "Bloc du nerf fémoral", "Ponction lombaire")))
C(Carte("v71-094-35", "094-16", "signes", "Se redresser fait mal", "unique", 2,
    "Douleur coccygienne : quel mouvement de la vie courante la réveille le plus ?",
    ["Au lever d’un siège"],
    ["Position assise pénible aussi", "Coussin évidé"],
    "Moment",
    "La position assise prolongée est aussi pénible.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Au lever d’un siège", "En courant sur du plat", "En levant les bras", "En tournant la tête")))
C(Carte("v71-094-36", "094-16", "maladies", "Un orifice et des poils", "unique", 1,
    "Jeune homme poilu, tuméfaction suintante au bas du dos : quel diagnostic ?",
    ["Kyste pilonidal"],
    ["Poils incarnés", "Exérèse chirurgicale"],
    "Diagnostic",
    "L’abcès s’incise, puis on enlève la lésion à froid.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Kyste pilonidal", "Fistule anale", "Escarre du sacrum", "Hidradénite des aisselles")))
C(Carte("v71-094-37", "094-16", "signes", "Du bout du doigt", "unique", 2,
    "Douleur de la pointe du rachis : quel geste reproduit la gêne à l’examen ?",
    ["Palpation du coccyx"],
    ["Toucher rectal possible", "Mobilité douloureuse"],
    "Geste",
    "Un toucher rectal permet aussi de le mobiliser.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Palpation du coccyx", "Percussion des lombaires", "Rotation des hanches", "Élévation de la jambe tendue")))
C(Carte("v71-094-38", "094-02", "sante-publique", "Le temps travaille pour vous", "unique", 1,
    "Lumbago sans drapeau rouge : quelle chance d’être rétabli au bout d’un mois et demi ?",
    ["≈ 90 %"],
    ["Rester actif", "Récidives fréquentes toutefois"],
    "Proportion",
    "Les récidives restent fréquentes.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+≈ 90 %", "≈ 20 %", "≈ 40 %", "≈ 60 %")))
C(Carte("v71-094-39", "094-05", "etiologies", "Obéir sans choisir", "unique", 3,
    "Quel facteur organisationnel du travail favorise la lombalgie ?",
    ["Une faible latitude décisionnelle"],
    ["Karasek", "Stress"],
    "Facteur",
    "Les facteurs psychosociaux pèsent autant que les contraintes physiques.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Une faible latitude décisionnelle", "Une forte autonomie", "Un salaire variable", "Un trajet court")))
C(Carte("v71-094-40", "094-05", "etiologies", "Le siège qui tremble", "unique", 2,
    "Conducteur d’engins et rachis lombaire : quelle exposition est en cause ?",
    ["Des vibrations du corps entier"],
    ["Tableau 97", "Sciatique"],
    "Exposition",
    "Une hernie discale L4-L5 ou L5-S1 peut être reconnue maladie professionnelle.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Des vibrations du corps entier", "Un bruit continu", "Une lumière artificielle", "Une chaleur sèche")))
C(Carte("v71-094-41", "094-05", "mecanismes", "Le pire est à venir", "unique", 2,
    "« Je finirai en fauteuil » : quel facteur psychosocial de lombalgie chronique ?",
    ["Le catastrophisme"],
    ["Drapeau jaune", "Questionnaire"],
    "Facteur",
    "Peur-évitement et insatisfaction au travail sont les autres drapeaux jaunes.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Le catastrophisme", "Le perfectionnisme", "Le déni", "Le fatalisme religieux")))
C(Carte("v71-094-42", "094-13", "scores", "Trois niveaux de risque", "unique", 7,
    "Neuf questions classent le lombalgique en trois risques : quel outil ?",
    ["STarT Back"],
    ["Risque faible, moyen, élevé", "Kinésithérapie adaptée"],
    "Outil",
    "L’intensité de la prise en charge suit le niveau de risque.",
    ("HAS 2019 · Prise en charge du patient présentant une lombalgie commune", "https://www.has-sante.fr/jcms/c_2961499/fr/prise-en-charge-du-patient-presentant-une-lombalgie-commune"), saisie=unique("+STarT Back", "EIFEL", "Oswestry", "DN4")))
C(Carte("v71-094-43", "094-04", "mecanismes", "Un volume resté fort", "unique", 3,
    "Mécanismes de la lombalgie : quel phénomène nerveux entretient sa chronicité ?",
    ["Sensibilisation centrale"],
    ["Douleur diffuse", "Allodynie"],
    "Phénomène",
    "La douleur persiste alors sans lésion proportionnée.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Sensibilisation centrale", "Démyélinisation segmentaire", "Dégénérescence wallérienne", "Blocage de conduction")))
C(Carte("v71-094-44", "094-04", "sante-publique", "Ce que l’IRM ne dit pas", "unique", 3,
    "Lombalgie : qu’est-ce qui prédit le mieux le passage à la chronicité ?",
    ["Facteurs psychosociaux"],
    ["Peur du mouvement", "Insatisfaction au travail"],
    "Prédicteurs",
    "On les appelle drapeaux jaunes.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Facteurs psychosociaux", "Discopathie à l’IRM", "Taille et poids", "Côté douloureux")))
C(Carte("v71-094-45", "094-04", "imagerie", "Une image sans plainte", "unique", 3,
    "IRM lombaire d’un adulte qui n’a jamais eu mal : que trouve-t-on souvent ?",
    ["Anomalies dégénératives"],
    ["Fréquence croissante avec l’âge", "Peu de valeur"],
    "Constat",
    "Les montrer comme une maladie peut inquiéter à tort.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Anomalies dégénératives", "Fractures tassées", "Tumeurs vertébrales", "Infections discales")))
C(Carte("v71-094-46", "094-14", "etiologies", "Penché en avant", "unique", 5,
    "Lombalgie haute, douleur transfixiante après les repas : quelle origine ?",
    ["Pathologie pancréatique"],
    ["Alcool", "Soulagée penché en avant"],
    "Origine",
    "Un amaigrissement fait craindre un cancer.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Pathologie pancréatique", "Pathologie discale", "Pathologie gynécologique", "Pathologie urétérale")))
C(Carte("v71-094-47", "094-14", "maladies", "Une déchirure dans le dos", "unique", 5,
    "Dorsalgie déchirante et asymétrie tensionnelle : quelle urgence ?",
    ["Dissection aortique"],
    ["Hypertendu", "Souffle diastolique"],
    "Urgence",
    "Un scanner injecté la confirme.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Dissection aortique", "Fracture-tassement", "Zona intercostal", "Hernie discale thoracique")))
C(Carte("v71-094-48", "094-14", "etiologies", "Un rachis trop souple", "unique", 5,
    "Lombalgie d’allure non mécanique, rachis souple : quelle cause doit être recherchée ?",
    ["Une cause viscérale"],
    ["Mobilité indolore", "Examen abdominal"],
    "Type",
    "Rein, aorte, pancréas et pelvis sont à passer en revue.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Une cause viscérale", "Une cause discale", "Une cause musculaire", "Une cause articulaire")))
C(Carte("v71-094-49", "094-09", "signes", "Réveillé avant l’aube", "unique", 4,
    "Lombalgie avec dérouillage matinal avant 40 ans : quelle maladie évoquer ?",
    ["Une spondyloarthrite"],
    ["Soulagée par l’exercice", "Réponse aux AINS"],
    "Maladie",
    "HLA-B27 et IRM des sacro-iliaques aident au diagnostic.",
    ("COFER · Référentiel de rhumatologie, item 94", "https://www.lecofer.org"), saisie=unique("+Une spondyloarthrite", "Une arthrose", "Un tassement ostéoporotique", "Une scoliose")))
