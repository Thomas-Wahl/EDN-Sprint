"""Item 347 · Rétention aiguë d’urine."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

CFU = ("Collège français des urologues (CFU) · Référentiel d’urologie, item 347 Rétention aiguë d’urine", "https://www.urofrance.org")
AFU = ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org")

LOT = Lot(items=[347], theme={347: "uro"}, icone={347: "bladder"}, etiquette={347: "Rétention aiguë d’urine"})
C = LOT.cartes.append

C(Carte("rau-definition", "347-01", "maladies", "Définition de la RAU", "single", 1,
    "Comment définit-on la rétention aiguë d’urine ?",
    ["Impossibilité brutale de vider la vessie"],
    ["Globe", "Douloureuse"],
    "Définition",
    "La rétention aiguë d’urine (RAU) est l’impossibilité totale et brutale d’uriner malgré une vessie pleine, habituellement douloureuse (globe vésical). C’est une urgence fréquente, surtout chez l’homme de plus de 60 ans. Elle se distingue de la rétention chronique (vidange incomplète, résidu post-mictionnel, souvent indolore, mictions par regorgement) et de l’anurie (vessie vide).",
    CFU, saisie=unique("+Impossibilité d’uriner, vessie pleine", "Absence de production d’urine", "Diurèse inférieure à 500 mL/24 h", "Résidu > 100 mL")))
C(Carte("rau-physio", "347-02", "mecanismes", "Mécanismes de la RAU", "match", 3,
    "Associez chaque situation à son mécanisme de rétention.",
    ["Hypertrophie prostatique → obstacle mécanique"],
    ["Obstacle", "Détrusor"],
    "Physiopathologie",
    "La RAU résulte d’un déséquilibre entre la force de contraction du détrusor et la résistance urétrale. Obstacle mécanique : hypertrophie bénigne ou cancer de la prostate, sténose urétrale, caillotage. Hypertonie sphinctérienne (stimulation alpha-adrénergique) : sympathomimétiques, douleur, stress post-opératoire. Hypoactivité du détrusor : anticholinergiques, morphiniques, neuropathie (diabète, lésion médullaire, syndrome de la queue de cheval), surdistension. Souvent plusieurs facteurs s’additionnent sur une prostate déjà obstructive.",
    CFU, saisie=appariement(("Hypertrophie bénigne de prostate", "Obstacle mécanique"), ("Anticholinergique chez un sujet âgé", "Hypoactivité du détrusor"), ("Décongestionnant nasal vasoconstricteur", "Hypertonie du col vésical"), ("Syndrome de la queue de cheval", "Vessie neurologique"))))
C(Carte("rau-causes", "347-03", "etiologies", "Causes de RAU", "multi", 1,
    "Quels facteurs déclenchent une RAU chez un homme avec HBP ?",
    ["Anticholinergiques, constipation, prostatite, alcool"],
    ["Médicament", "Causes digestives"],
    "Principales causes",
    "Chez l’homme : hypertrophie bénigne de prostate (cause la plus fréquente), cancer de prostate, prostatite aiguë, sténose de l’urètre, caillotage vésical. Facteurs déclenchants : médicaments anticholinergiques (neuroleptiques, antidépresseurs tricycliques, antihistaminiques, antispasmodiques), morphiniques, sympathomimétiques, fécalome ou constipation, alitement, anesthésie, alcool, froid, retenue mictionnelle prolongée. Chez la femme, plus rare : cause neurologique, prolapsus, médicamenteuse, post-partum. Chez tous : syndrome de la queue de cheval à éliminer.",
    CFU, saisie=multiple("+Antidépresseur tricyclique", "+Fécalome", "+Prostatite aiguë", "+Anesthésie générale récente", "Diurétique de l’anse", "Alphabloquant")))
C(Carte("rau-clinique", "347-04", "signes", "Clinique de la RAU", "multi", 1,
    "Quels signes cliniques caractérisent une RAU typique ?",
    ["Envie pressante, douleur, globe vésical"],
    ["Globe", "Percussion"],
    "Éléments cliniques",
    "Tableau typique : envie impérieuse et douloureuse d’uriner sans pouvoir le faire, agitation, douleur hypogastrique. Examen : globe vésical, masse hypogastrique tendue, sus-pubienne, convexe vers le haut, mate à la percussion, dont la palpation réveille l’envie d’uriner. Le toucher rectal (après drainage idéalement) évalue la prostate et recherche un fécalome ; l’examen neurologique (sensibilité périnéale, tonus anal, réflexes) recherche une cause neurologique. Bandelette urinaire.",
    CFU, saisie=multiple("+Envie impérieuse et douloureuse d’uriner", "+Matité hypogastrique convexe vers le haut", "+Agitation", "Fosse lombaire empâtée bilatérale", "Vessie vide à l’échographie")))
C(Carte("rau-atypique", "347-05", "signes", "Présentations atypiques de RAU", "multi", 2,
    "Sous quelles formes atypiques une RAU peut-elle se présenter ?",
    ["Confusion, mictions par regorgement, sans douleur"],
    ["Gériatrie", "Incontinence paradoxale"],
    "Formes atypiques",
    "Formes trompeuses : sujet âgé ou dément avec agitation, confusion ou chute inexpliquée ; fuites permanentes par regorgement faisant croire à une incontinence (« fausse incontinence » sur vessie pleine) ; RAU indolore sur vessie neurologique (diabète, lésion médullaire, anesthésie péridurale) ; tableau abdominal pseudo-chirurgical ; patient obèse avec globe non palpable. D’où l’échographie ou le bladder scan au moindre doute, notamment en post-opératoire.",
    CFU, saisie=multiple("+Confusion chez le sujet âgé", "+Fuites par regorgement", "+Rétention indolore sur vessie neurologique", "+Douleur abdominale pseudo-chirurgicale", "Hématurie massive avec vessie vide", "Polyurie nocturne indolore")))
C(Carte("rau-anurie", "347-06", "signes", "RAU ou anurie ?", "sort", 1,
    "Classez chaque élément : rétention aiguë d’urine ou anurie ?",
    ["Globe vésical → RAU"],
    ["Vessie", "Échographie"],
    "RAU et anurie",
    "Dans les deux cas le patient n’urine pas. RAU : vessie pleine (globe palpable, mat), envie douloureuse d’uriner, échographie montrant une vessie distendue. Anurie (diurèse < 100 mL/24 h) : vessie vide, pas de globe, pas d’envie d’uriner, sondage ramenant peu ou pas d’urine ; c’est une insuffisance rénale aiguë (obstacle urétéral bilatéral ou sur rein unique, cause prérénale ou rénale). Toujours vérifier le globe avant d’évoquer une anurie.",
    CFU, saisie=tri("RAU", "Anurie",
        a=["Globe vésical palpable", "Envie douloureuse d’uriner", "Vessie distendue à l’échographie"],
        b=["Vessie vide à l’échographie", "Pas d’envie d’uriner", "Sondage ramenant quelques millilitres"])))
C(Carte("rau-bilan", "347-07", "biologie", "Bilan initial d’une RAU", "multi", 2,
    "Quels examens réaliser en première intention devant une RAU ?",
    ["Créatininémie, ionogramme, ECBU"],
    ["Fonction rénale", "Recherche d’infection"],
    "Bilan initial",
    "Bilan initial : créatininémie et ionogramme sanguin (insuffisance rénale obstructive, dyskaliémie), bandelette urinaire puis ECBU (prélevé sur la sonde), NFS, CRP si fièvre, hémocultures si signes infectieux, bilan d’hémostase avant cathéter sus-pubien. Le PSA ne doit pas être dosé en phase aiguë (il est faussement élevé par la rétention, le sondage et une éventuelle prostatite) : le reporter à distance. Imagerie : échographie vésicale (bladder scan), et échographie rénale si insuffisance rénale.",
    CFU, saisie=multiple("+Créatininémie et ionogramme", "+ECBU", "+Bandelette urinaire", "+Bilan d’hémostase avant cathéter sus-pubien", "Dosage du PSA en urgence", "Cystoscopie diagnostique")))
C(Carte("rau-imagerie", "347-08", "imagerie", "Imagerie en cas de RAU", "truefalse", 2,
    "Imagerie devant une rétention aiguë d’urine : vrai ou faux ?",
    ["Échographie si doute ou insuffisance rénale"],
    ["Bladder scan", "Dilatation"],
    "Imagerie de première intention",
    "Le diagnostic est clinique ; l’échographie vésicale (ou bladder scan) le confirme et quantifie le volume en cas de doute (obésité, forme atypique). L’échographie rénale et vésicale est indiquée en cas d’insuffisance rénale ou de fièvre, pour rechercher une dilatation des cavités pyélocalicielles, un retentissement sur le haut appareil, un calcul, une tumeur ou un caillotage. Le scanner n’est pas un examen de première intention. Le bilan étiologique (prostate) se fait à distance.",
    CFU, saisie=vrai_faux("V Le diagnostic est avant tout clinique | Le diagnostic repose avant tout sur le scanner", "V Le bladder scan confirme et mesure le volume | Le bladder scan est inutile", "V L’échographie rénale cherche une dilatation pyélocalicielle | L’échographie rénale est inutile", "F Un scanner est systématique en urgence | Un scanner n’est pas systématique en urgence", "F L’imagerie doit précéder le drainage | Le drainage n’attend pas l’imagerie")))
C(Carte("rau-gravite", "347-09", "complications", "Gravité de la RAU", "multi", 2,
    "Quels éléments témoignent de la gravité d’une RAU ?",
    ["Fièvre, insuffisance rénale, hématurie"],
    ["Sepsis", "Créatinine"],
    "Éléments de gravité",
    "Signes de gravité : infection (prostatite aiguë, pyélonéphrite, sepsis, choc septique), insuffisance rénale obstructive avec hyperkaliémie, hématurie avec caillotage, rétention sur cause neurologique (syndrome de la queue de cheval : urgence chirurgicale), terrain fragile. Après drainage : syndrome de levée d’obstacle (polyurie massive, risque de déshydratation et de troubles ioniques) et hématurie a vacuo (décompression brutale), justifiant surveillance de la diurèse et compensation des pertes.",
    CFU, saisie=multiple("+Fièvre avec frissons", "+Insuffisance rénale aiguë avec hyperkaliémie", "+Anesthésie en selle", "+Hématurie avec caillots", "Volume de 600 mL isolé", "Envie pressante d’uriner")))
C(Carte("rau-ksp", "347-10", "prises-en-charge", "Sonde urétrale ou cathéter sus-pubien ?", "sort", 1,
    "Classez chaque situation : contre-indique la sonde urétrale ou le cathéter sus-pubien ?",
    ["Prostatite aiguë → pas de sonde urétrale"],
    ["Prostatite", "Hémostase"],
    "Sondage ou cathétérisme",
    "Sonde urétrale (en première intention le plus souvent) : contre-indiquée en cas de prostatite aiguë, de sténose ou traumatisme de l’urètre (urétrorragie), de difficulté de sondage, et prudence après chirurgie urétrale ou prostatique récente. Cathéter sus-pubien : contre-indiqué en l’absence de globe vésical palpable ou échographique, en cas de troubles de l’hémostase ou d’anticoagulant, de tumeur de vessie connue ou d’hématurie, de cicatrice sous-ombilicale (interposition digestive), de pontage vasculaire fémoral croisé.",
    CFU, saisie=tri("Contre-indique la sonde urétrale", "Contre-indique le cathéter sus-pubien",
        a=["Prostatite aiguë", "Urétrorragie après traumatisme", "Sténose de l’urètre connue"],
        b=["Traitement anticoagulant", "Absence de globe vésical", "Tumeur de vessie connue"])))
C(Carte("rau-urgence", "347-11", "prises-en-charge", "Prise en charge en urgence", "multi", 1,
    "Quelles mesures composent la prise en charge en urgence d’une RAU ?",
    ["Drainage vésical immédiat, surveillance de diurèse"],
    ["Sondage ou cathéter sus-pubien", "Levée d’obstacle"],
    "Prise en charge en urgence",
    "Drainage vésical en urgence, aseptique, sans attendre les examens, par sonde urétrale ou cathéter sus-pubien selon les contre-indications. Vidange de la vessie (la vidange fractionnée par clampage n’a pas fait la preuve de son intérêt pour prévenir l’hématurie a vacuo). Surveillance de la diurèse horaire et compensation d’un syndrome de levée d’obstacle. Traitement de la cause et des facteurs déclenchants (arrêt des anticholinergiques, fécalome, antibiotique si prostatite). Alpha-bloquant (alfuzosine) débuté avant l’ablation de la sonde (essai sans sonde après 2-3 jours).",
    CFU, saisie=multiple("+Drainage vésical immédiat", "+Surveillance de la diurèse", "+Arrêt des médicaments anticholinergiques", "+Alpha-bloquant avant l’essai sans sonde", "Attendre l’échographie rénale avant de drainer", "Diurétique de l’anse IV")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "rau-definition": "edn-347-01-v58",
    "rau-physio": "lot-347-02",
    "rau-causes": "lot-347-03",
    "rau-clinique": "lot-347-04",
    "rau-anurie": "lot-347-06",
    "rau-imagerie": "lot-347-08",
    "rau-ksp": "lot-347-10"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("rau-w-grav", "347-09", "signes", "Gravité de la rétention aiguë d’urine", "single", 6,
    "RAU : élément de gravité ?",
    ["Fièvre"],
    ["Infection", "Prostatite", "Sepsis"],
    "Complication infectieuse",
    "Gravité d’une RAU : fièvre (infection : prostatite, pyélonéphrite), insuffisance rénale (obstruction haute), hématurie, sepsis, terrain fragile.",
    CFU, saisie=unique("+Fièvre", "Douleur hypogastrique", "Envie impérieuse", "Agitation")))
C(Carte("rau-w-urg", "347-11", "prises-en-charge", "Prise en charge de la RAU", "single", 6,
    "RAU avec fièvre : mode de drainage privilégié ?",
    ["Cathéter sus-pubien"],
    ["Prostatite", "Voie haute", "Urètre"],
    "Drainage",
    "RAU : drainage vésical en urgence ; sonde urétrale en première intention, cathéter sus-pubien si prostatite aiguë, sténose urétrale, traumatisme de l’urètre. Contre-indications du KT : anticoagulants, tumeur de vessie.",
    AFU, saisie=unique("+Cathéter sus-pubien", "Sonde urétrale", "Surveillance simple", "Alpha-bloquant")))
C(Carte("rau-w-clin", "347-04", "signes", "Clinique de la RAU", "single", 6,
    "RAU : signe clinique à l’examen de l’abdomen ?",
    ["Globe vésical"],
    ["Matité", "Hypogastre", "Convexe"],
    "Palpation",
    "RAU : envie impérieuse et douloureuse d’uriner sans pouvoir, agitation, globe vésical (matité hypogastrique convexe vers le haut) ; formes atypiques chez le sujet âgé (confusion, fausse incontinence).",
    CFU, saisie=unique("+Globe vésical", "Défense", "Ascite", "Hépatomégalie")))
C(Carte("rau-w-anurie", "347-06", "signes", "RAU ou anurie", "single", 6,
    "Anurie : signe distinguant de la RAU ?",
    ["Vessie vide"],
    ["Pas de globe", "Échographie", "Diurèse"],
    "Réservoir urinaire",
    "Anurie : absence de production ou d’écoulement d’urine vers la vessie, vessie vide (pas de globe), pas de besoin d’uriner. RAU : vessie pleine, globe, besoin impérieux.",
    CFU, saisie=unique("+Vessie vide", "Globe vésical", "Envie impérieuse", "Douleur hypogastrique intense")))
C(Carte("rau-w-bilan", "347-07", "biologie", "Bilan d’une rétention", "single", 6,
    "RAU : examen biologique à prélever à la pose de la sonde ?",
    ["ECBU"],
    ["Urines", "Infection", "Culture"],
    "Prélèvement",
    "Bilan initial : ECBU sur les urines de drainage, créatininémie, ionogramme ; NFS et CRP si fièvre ; surveillance de la diurèse (syndrome de levée d’obstacle).",
    AFU, saisie=unique("+ECBU", "PSA", "Troponine", "Lipasémie")))
C(Carte("rau-w-img", "347-08", "imagerie", "Imagerie de la RAU", "single", 6,
    "RAU avec insuffisance rénale : imagerie de première intention ?",
    ["Échographie de l’appareil urinaire"],
    ["Retentissement", "Reins", "Dilatation"],
    "Imagerie",
    "RAU : échographie réno-vésico-prostatique (dilatation, retentissement rénal, volume prostatique, lithiase) ; le PSA ne se dose pas en phase aiguë (élevé par la rétention).",
    AFU, saisie=unique("+Échographie de l’appareil urinaire", "Scanner sans injection", "IRM prostatique", "Urographie IV")))
C(Carte("rau-w-cause", "347-03", "etiologies", "Causes de la RAU", "single", 6,
    "RAU chez une femme jeune avec paresthésies des membres inférieurs : cause ?",
    ["Neurologique"],
    ["Moelle", "Sclérose en plaques", "Queue de cheval"],
    "Origine",
    "Causes de RAU : obstacle (HBP, cancer de prostate, sténose urétrale, caillotage, fécalome), médicaments anticholinergiques, causes neurologiques (SEP, compression médullaire, queue de cheval), postopératoire.",
    CFU, saisie=unique("+Neurologique", "Prostatique", "Lithiasique", "Psychogène")))
C(Carte("rau-w-def", "347-01", "maladies", "Définition de la RAU", "single", 6,
    "Rétention aiguë d’urine : définition ?",
    ["Impossibilité brutale de vider la vessie"],
    ["Globe", "Douleur", "Brutal"],
    "Mécanisme",
    "RAU : impossibilité brutale et totale d’uriner malgré une vessie pleine, avec douleur ; urgence urologique. À distinguer de l’anurie (vessie vide) et de la rétention chronique.",
    CFU, saisie=unique("+Impossibilité brutale de vider la vessie", "Absence de production d’urine", "Fuite urinaire à l’effort", "Pollakiurie nocturne")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("rau-u-grav1", "347-09", "complications", "Gravité de la rétention", "multi", 5,
    "Rétention aiguë d’urine : éléments de gravité ?",
    ["Fièvre (prostatite aiguë)", "Insuffisance rénale aiguë", "Hématurie macroscopique", "Cause neurologique"],
    ["Infection", "Rein", "Saignement", "Moelle"],
    "Gravité",
    "Éléments de gravité : fièvre (prostatite aiguë, préférer le cathéter sus-pubien), insuffisance rénale aiguë obstructive, hématurie avec caillotage, rétention sur cause neurologique (syndrome de la queue de cheval) ; après drainage, syndrome de levée d’obstacle justifiant surveillance de la diurèse.",
    CFU, saisie=multiple("+Fièvre (prostatite aiguë)", "+Insuffisance rénale aiguë", "+Hématurie macroscopique", "+Cause neurologique", "Antécédent d’appendicectomie", "Prise de paracétamol")))
C(Carte("rau-u-grav2", "347-09", "complications", "Levée d’obstacle", "single", 5,
    "Après drainage d’une rétention avec IRA, diurèse à 6 L/24 h : complication ?",
    ["Syndrome de levée d’obstacle"],
    ["Polyurie", "Ionogramme", "Compensation"],
    "Après drainage",
    "Le syndrome de levée d’obstacle (polyurie massive après drainage d’un obstacle avec IRA) expose à la déshydratation et aux troubles ioniques : surveillance de la diurèse et compensation.",
    CFU, saisie=unique("+Syndrome de levée d’obstacle", "Diabète insipide central", "Potomanie", "Diabète sucré décompensé")))
C(Carte("rau-u-grav3", "347-09", "complications", "Rétention et queue de cheval", "single", 5,
    "Rétention urinaire avec anesthésie en selle et sciatique bilatérale : diagnostic ?",
    ["Syndrome de la queue de cheval"],
    ["Selle", "Racines", "IRM"],
    "Cause neurologique",
    "Une rétention sur cause neurologique, avec anesthésie en selle et déficit des membres inférieurs, est un syndrome de la queue de cheval : IRM et chirurgie en urgence.",
    CFU, saisie=unique("+Syndrome de la queue de cheval", "Adénome prostatique", "Prostatite aiguë", "Sténose urétrale")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("rau-s-urg1", "347-11", "prises-en-charge", "Drainage de la RAU", "single", 5,
    "RAU sans fièvre ni contre-indication : drainage de première intention ?",
    ["Sonde urétrale"],
    ["Voie basse", "Asepsie", "Vidange"],
    "Drainage",
    "RAU : drainage vésical immédiat, par sonde urétrale en première intention (sauf prostatite, sténose urétrale, traumatisme) ou cathéter sus-pubien (contre-indiqué si troubles de l’hémostase non corrigés, tumeur de vessie) ; essai sans sonde après 2 à 3 jours sous alphabloquant.",
    AFU, saisie=unique("+Sonde urétrale", "Néphrostomie percutanée", "Diurétique IV", "Alphabloquant en monothérapie")))
C(Carte("rau-s-urg2", "347-11", "prises-en-charge", "Après drainage", "truefalse", 5,
    "Prise en charge d’une RAU : vrai ou faux ?",
    ["Surveiller la diurèse, essai sans sonde"],
    ["Levée d’obstacle", "Hématurie", "Alphabloquant"],
    "Surveillance",
    "Après drainage : surveillance de la diurèse et compensation d’un syndrome de levée d’obstacle, risque d’hématurie a vacuo (la vidange fractionnée par clampage n’a pas fait la preuve de son intérêt) ; essai sans sonde après 2 à 3 jours sous alphabloquant.",
    AFU, saisie=vrai_faux("V Un syndrome de levée d’obstacle est à surveiller | La diurèse n’a pas à être surveillée",
                          "V Le clampage fractionné n’a pas prouvé son intérêt | Le clampage fractionné est indispensable",
                          "V Un alphabloquant précède l’essai sans sonde | L’essai sans sonde se fait sans traitement préalable")))
C(Carte("rau-s-clin1", "347-04", "signes", "Globe vésical", "single", 5,
    "RAU : description du globe vésical à l’examen ?",
    ["Masse hypogastrique tendue mate"],
    ["Palpation", "Percussion", "Convexe"],
    "Examen",
    "RAU typique : envie pressante et douloureuse d’uriner sans pouvoir le faire, globe vésical (masse hypogastrique tendue, mate, convexe vers le haut) ; toucher rectal et examen neurologique après drainage pour la cause.",
    AFU, saisie=unique("+Masse hypogastrique tendue mate", "Défense en FID", "Masse lombaire battante", "Abdomen souple dépressible")))
C(Carte("rau-s-clin2", "347-04", "signes", "Examen étiologique", "single", 5,
    "RAU chez un homme jeune sans cause urologique : examen à faire ?",
    ["Étude des réflexes et du périnée"],
    ["Périnée", "Réflexes", "Queue de cheval"],
    "Cause",
    "Après drainage : toucher rectal (prostate) et examen neurologique (sensibilité périnéale, tonus anal, réflexes) à la recherche d’une cause neurologique, notamment un syndrome de la queue de cheval chez le sujet jeune.",
    AFU, saisie=unique("+Étude des réflexes et du périnée", "Échographie cardiaque", "Fibroscopie gastrique", "Fond d’œil")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("rau-g-bil1", "347-07", "biologie", "RAU : PSA", "single", 5,
    "RAU de l’homme : moment adapté pour doser le PSA ?",
    ["À distance de l’épisode"],
    ["Prostate", "Faux positif"],
    "Délai",
    "Bilan initial d’une RAU : créatininémie, ionogramme, ECBU ; le PSA est faussement élevé après rétention, sondage ou prostatite : le doser à distance (plusieurs semaines).",
    AFU, saisie=unique("+À distance de l’épisode", "Avant la pose de la sonde", "Juste après le drainage", "Au moment du toucher rectal")))
C(Carte("rau-g-cau1", "347-03", "medicaments", "RAU : médicaments", "single", 5,
    "Homme âgé, RAU après début d’un traitement : classe en cause ?",
    ["Anticholinergique"],
    ["Iatrogénie", "Détrusor"],
    "Classe",
    "Causes de RAU : obstacle (HBP, cancer de prostate, sténose urétrale, caillotage), médicaments anticholinergiques ou morphiniques, constipation, prostatite, causes neurologiques (queue de cheval, compression médullaire).",
    AFU, saisie=unique("+Anticholinergique", "Alphabloquant", "Diurétique thiazidique", "Inhibiteur de la 5-alpha-réductase")))
C(Carte("rau-g-anu1", "347-06", "imagerie", "RAU ou anurie : échographie", "single", 5,
    "Absence de mictions, échographie : vessie pleine de 900 mL. Diagnostic ?",
    ["Rétention aiguë d’urine"],
    ["Globe", "Vessie"],
    "Échographie",
    "RAU : globe vésical (vessie pleine, matité sus-pubienne, douleur, envie impérieuse) ; anurie : vessie vide, diurèse < 100 mL/24 h, cause obstructive haute ou néphrologique.",
    AFU, saisie=unique("+Rétention aiguë d’urine", "Anurie obstructive", "Anurie fonctionnelle", "Nécrose tubulaire aiguë")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("rau-m-aty1", "347-05", "signes", "RAU atypique", "multiple", 5,
    "Présentations atypiques de RAU ?",
    ["Fuites par regorgement", "Agitation du dément", "Chute inexpliquée", "Globe non palpable chez l’obèse"],
    ["Bladder scan", "Fausse incontinence"],
    "Atypies",
    "Fuites permanentes par regorgement faisant croire à une incontinence (fausse incontinence sur vessie pleine), sujet âgé dément avec agitation ou confusion, chute inexpliquée, patient obèse avec globe non palpable : bladder scan au moindre doute.",
    CFU, saisie=multiple("+Fuites par regorgement", "+Agitation du dément", "+Chute inexpliquée", "+Globe non palpable chez l’obèse", "Polyurie nocturne", "Hématurie isolée")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("rau-o-bil1", "347-08", "imagerie", "Rétention aiguë d’urine : bilan", "multiple", 3,
    "Rétention aiguë d’urine : bilan de première intention ?",
    ["Créatininémie", "ECBU", "Échographie réno-vésico-prostatique"],
    ["Haut appareil", "Retentissement"],
    "Bilan",
    "Créatininémie (retentissement rénal), ECBU, échographie réno-vésico-prostatique (retentissement sur le haut appareil, volume prostatique, lithiase) ; le scanner n’est pas un examen de première intention ; le PSA ne se dose pas en phase aiguë.",
    CFU, saisie=multiple("+Créatininémie", "+ECBU", "+Échographie réno-vésico-prostatique", "PSA en urgence", "Scanner d’emblée")))
C(Carte("rau-o-bil2", "347-08", "biologie", "PSA et rétention", "unique", 3,
    "Rétention aiguë d’urine : quand doser le PSA ?",
    ["À distance de l’épisode"],
    ["Sondage", "Faux positif"],
    "PSA",
    "Le PSA est faussement élevé par la rétention, le sondage et l’infection : ne pas le doser en phase aiguë, mais à distance (plusieurs semaines).",
    AFU, saisie=unique("+À distance de l’épisode", "Avant le sondage", "Le jour même", "Juste après le sondage, avant l’ECBU")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("rau-i-son1", "347-10", "prises-en-charge", "Rétention aiguë : sondage ou cathéter", "match", 4,
    "Situation et drainage vésical : appariez.",
    ["Appariement"],
    ["Rétention", "Vessie"],
    "Drainage",
    "Sondage urétral : en première intention le plus souvent, en cas de troubles de l’hémostase, de cicatrice sous-ombilicale, de pontage vasculaire fémoral croisé, d’interposition digestive, de tumeur de vessie. Cathéter sus-pubien : prostatite aiguë, sténose urétrale, traumatisme de l’urètre, difficulté de sondage.",
    AFU, saisie=appariement(("Prostatite aiguë", "Ponction sus-pubienne"), ("Troubles de l’hémostase", "Sonde urétrale"), ("Traumatisme de l’urètre", "Cathéter sus-pubien"), ("Cicatrice sous-ombilicale", "Sondage par l’urètre"))))
C(Carte("rau-i-son2", "347-10", "prises-en-charge", "Cathéter sus-pubien : contre-indications", "multiple", 4,
    "Cathétérisme sus-pubien : quand est-il contre-indiqué ?",
    ["Troubles de l’hémostase", "Cicatrice sous-ombilicale", "Pontage fémoral croisé", "Tumeur de vessie"],
    ["Ponction", "Urologie"],
    "Contre-indications",
    "Le cathéter sus-pubien est contre-indiqué en cas de troubles de l’hémostase ou d’anticoagulation, de cicatrice sous-ombilicale (interposition digestive), de pontage vasculaire fémoral croisé, de tumeur de vessie, de vessie non palpable.",
    AFU, saisie=multiple("+Troubles de l’hémostase", "+Cicatrice sous-ombilicale", "+Pontage fémoral croisé", "+Tumeur de vessie", "Prostatite aiguë", "Sténose urétrale")))
C(Carte("rau-i-son3", "347-10", "prises-en-charge", "Rétention et prostatite", "unique", 4,
    "Rétention aiguë d’urine fébrile, prostatite : drainage ?",
    ["Cathéter sus-pubien"],
    ["Urètre", "Infection"],
    "Prostatite",
    "En cas de prostatite aiguë, le sondage urétral est évité (douleur, risque de bactériémie) : cathéter sus-pubien, sauf contre-indication.",
    AFU, saisie=unique("+Cathéter sus-pubien", "Sondage urétral à demeure", "Sondages intermittents", "Alpha-bloquant sans drainage")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("rau-a-phy1", "347-02", "mecanismes", "Mécanisme de la RAU", "multiple", 3,
    "Rétention aiguë d’urine : facteurs déclenchants ?",
    ["Anticholinergiques", "Stimulation alpha-adrénergique", "Stress post-opératoire"],
    ["Détrusor", "Résistance"],
    "Physiopathologie",
    "Déséquilibre entre la force de contraction du détrusor et la résistance urétrale : obstacle (prostate, sténose urétrale), hypocontractilité (anticholinergiques, neuropathie), stimulation alpha-adrénergique, stress post-opératoire ; souvent plusieurs facteurs sur une prostate déjà obstructive.",
    AFU, saisie=multiple("+Anticholinergiques", "+Stimulation alpha-adrénergique", "+Stress post-opératoire", "Alpha-bloquants", "Hydratation modérée")))
C(Carte("rau-a-phy2", "347-02", "mecanismes", "Équilibre mictionnel", "truefalse", 3,
    "Physiopathologie de la RAU : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Détrusor", "Urètre"],
    "Mécanisme",
    "La RAU résulte d’un déséquilibre entre la contraction du détrusor et la résistance urétrale ; la stimulation alpha-adrénergique augmente le tonus du col ; les anticholinergiques diminuent la contraction du détrusor.",
    AFU, saisie=vrai_faux("V Alpha-stimulation : tonus du col augmenté | Alpha-stimulation : tonus du col diminué", "V Anticholinergiques : détrusor affaibli | Anticholinergiques : détrusor renforcé", "V Sténose urétrale possible | Sténose urétrale hors cause")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("rau-n2-bil1", "347-07", "biologie", "Bilan de rétention d’urine", "truefalse", 3,
    "Bilan d’une rétention aiguë d’urine : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vessie", "Bilan"],
    "Bilan",
    "Créatininémie (insuffisance rénale obstructive), ionogramme, ECBU sur les urines de drainage prélevé sur la sonde. Le PSA ne doit pas être dosé en phase aiguë (faussement élevé après rétention et sondage). Surveiller le syndrome de levée d’obstacle.",
    AFU, saisie=vrai_faux("V PSA différé | PSA en urgence", "V ECBU prélevé sur la sonde | ECBU dans le sac collecteur", "V Créatininémie en urgence | Créatininémie au 3e mois")))
C(Carte("rau-n2-cli1", "347-04", "signes", "Rétention aiguë d’urine", "multiple", 2,
    "Rétention aiguë d’urine : éléments cliniques ?",
    ["Globe vésical", "Besoin d’uriner impérieux", "Douleur hypogastrique", "Matité sus-pubienne"],
    ["Vessie", "Urines"],
    "Clinique",
    "Douleur hypogastrique intense, besoin impérieux sans pouvoir uriner, globe vésical (matité convexe sus-pubienne). Toucher rectal (après drainage idéalement) : évalue la prostate, recherche un fécalome. Examen neurologique : syndrome de la queue de cheval chez le sujet jeune.",
    AFU, saisie=multiple("+Globe vésical", "+Besoin d’uriner impérieux", "+Douleur hypogastrique", "+Matité sus-pubienne", "Polyurie", "Fosses lombaires libres et indolores")))
C(Carte("rau-n2-gra1", "347-09", "prises-en-charge", "Rétention : drainage", "unique", 3,
    "Rétention aiguë d’urine fébrile chez l’homme : drainage préféré ?",
    ["Cathéter sus-pubien"],
    ["Vessie", "Fièvre"],
    "Drainage",
    "Gravité : fièvre (prostatite, choc septique), insuffisance rénale, hématurie, déficit des membres inférieurs (urgence chirurgicale), terrain fragile. Prostatite aiguë : préférer le cathéter sus-pubien au sondage urétral.",
    AFU, saisie=unique("+Cathéter sus-pubien", "Sondage urétral à double courant", "Alpha-bloquant", "Néphrostomie")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("rau-q2-cau1", "347-03", "etiologies", "Causes de rétention aiguë d’urine", "multiple", 2,
    "Causes de rétention aiguë d’urine ?",
    ["Hypertrophie bénigne de prostate", "Sténose de l’urètre", "Caillotage vésical", "Anticholinergiques"],
    ["Vessie", "Obstacle"],
    "Causes",
    "Obstacles : hypertrophie bénigne de prostate (cause la plus fréquente), cancer de prostate, prostatite, sténose de l’urètre, caillotage vésical, fécalome. Médicaments anticholinergiques, opioïdes. Causes neurologiques (syndrome de la queue de cheval à éliminer), retenue mictionnelle prolongée, postopératoire.",
    AFU, saisie=multiple("+Hypertrophie bénigne de prostate", "+Sténose de l’urètre", "+Caillotage vésical", "+Anticholinergiques", "Diurétiques de l’anse", "Hyperthyroïdie")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("rau-r2-pec1", "347-11", "prises-en-charge", "RAU : drainage", "truefalse", 3,
    "Drainer un globe vésical : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vessie", "Sonde"],
    "Vidange",
    "Vidange de la vessie en urgence, sans attendre les examens : sonde urétrale ou cathéter sus-pubien (contre-indiqué si troubles de l’hémostase non corrigés). La vidange fractionnée par clampage n’a pas fait la preuve de son intérêt pour prévenir l’hématurie a vacuo. Alphabloquant débuté avant l’ablation de la sonde.",
    CFU, saisie=vrai_faux("V Clampage sans intérêt prouvé | Clampage indispensable", "V Sus-pubien évité si hémostase anormale | Sus-pubien privilégié si anticoagulé", "V Alphabloquant avant le retrait | Alphabloquant après échec du retrait")))

# --- couverture 2026-12 (vague 28) ---

# --- couverture 2026-12 (vague 29) ---
C(Carte("rau-w2-def1", "347-01", "maladies", "Rétention aiguë d’urine", "truefalse", 2,
    "Reconnaître une rétention aiguë d’urine : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vessie", "Miction"],
    "Tableau",
    "Rétention aiguë d’urine : impossibilité d’uriner malgré une vessie pleine, habituellement douloureuse, avec globe vésical ; urgence fréquente. Elle se distingue de la rétention chronique (résidu post-mictionnel, souvent indolore, mictions par regorgement).",
    AFU, saisie=vrai_faux("V Globe vésical douloureux | Globe vésical habituellement indolore", "V Urgence fréquente | Urgence exceptionnelle", "V Rétention chronique souvent indolore | Rétention chronique typiquement très douloureuse")))
C(Carte("rau-w2-trt1", "347-01", "prises-en-charge", "Geste urgent de la RAU", "unique", 1,
    "Rétention aiguë d’urine : geste urgent ?",
    ["Sonde ou cathéter sus-pubien"],
    ["Vessie", "Globe"],
    "Urgence",
    "Rétention aiguë d’urine : drainage vésical en urgence par sondage urétral ou cathéter sus-pubien, avec vidange, puis recherche de la cause (hypertrophie prostatique, médicaments anticholinergiques, fécalome, prostatite).",
    AFU, saisie=unique("+Sonde ou cathéter sus-pubien", "Diurétique intraveineux", "Échographie rénale différée", "Attente de miction spontanée")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("rau-x2-aty1", "347-05", "signes", "Rétention aiguë d’urine atypique", "multiple", 2,
    "Rétention aiguë d’urine : présentations trompeuses ?",
    ["Fuites par regorgement", "Agitation du sujet âgé", "Rétention indolore sous péridurale"],
    ["Vessie", "Gériatrie"],
    "Piège",
    "Présentations atypiques : fuites permanentes par regorgement faisant croire à une incontinence (« fausse incontinence » sur vessie pleine), confusion ou agitation du sujet âgé, rétention indolore (lésion médullaire, diabète, anesthésie péridurale), notamment en post-opératoire : bladder scan au moindre doute.",
    CFU, saisie=multiple("+Fuites par regorgement", "+Agitation du sujet âgé", "+Rétention indolore sous péridurale", "Polyurie nocturne indolore", "Hématurie avec vessie vide")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("rau-z2-lev1", "347-09", "complications", "Syndrome de levée d’obstacle", "unique", 2,
    "Après drainage d’une rétention avec IRA : risque principal ?",
    ["Déshydratation par polyurie"],
    ["Vessie", "Prostate"],
    "Après sondage",
    "Gravité d’une RAU : fièvre (prostatite : préférer le cathéter sus-pubien au sondage urétral), choc septique, insuffisance rénale, hématurie, terrain fragile, déficit des membres inférieurs (syndrome de la queue de cheval : urgence chirurgicale). Après drainage : syndrome de levée d’obstacle (polyurie) avec risque de déshydratation.",
    AFU, saisie=unique("+Déshydratation par polyurie", "Hyperkaliémie par oligurie", "Hypertension maligne", "Rétention récidivante immédiate")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("rau-b3-psa1", "347-07", "biologie", "RAU : PSA", "unique", 2,
    "Rétention aiguë d’urine : pourquoi ne pas doser le PSA en phase aiguë ?",
    ["Faussement élevé"],
    ["Prostate", "RAU"],
    "PSA",
    "Bilan d’une RAU : créatininémie (insuffisance rénale obstructive), ionogramme, ECBU (prostatite), hémocultures si signes infectieux ; le PSA ne doit pas être dosé en phase aiguë car il est faussement élevé après rétention, sondage ou une éventuelle prostatite ; surveiller le syndrome de levée d’obstacle.",
    AFU, saisie=unique("+Faussement élevé", "Faussement abaissé", "Inutile après 50 ans", "Normal pendant la rétention")))
C(Carte("rau-b3-lev1", "347-07", "complications", "Syndrome de levée d’obstacle", "unique", 2,
    "Après drainage d’une RAU avec insuffisance rénale : complication à surveiller ?",
    ["Polyurie de levée d’obstacle"],
    ["Rein", "Diurèse"],
    "Diurèse",
    "Après drainage vésical d’une rétention chronique avec insuffisance rénale : syndrome de levée d’obstacle (polyurie massive), risque de déshydratation et de troubles ioniques ; surveiller diurèse, poids, ionogramme ; compensation des pertes ; hématurie a vacuo.",
    CFU, saisie=unique("+Polyurie de levée d’obstacle", "Anurie définitive", "Hyperkaliémie retardée", "Reprise d’une rétention à la levée")))
C(Carte("rau-b3-anu1", "347-06", "etiologies", "Anurie obstructive", "unique", 2,
    "Anurie avec vessie vide et dilatation des cavités sur rein unique : cause ?",
    ["Obstacle urétéral"],
    ["Anurie", "Urologie"],
    "Rein unique",
    "Anurie : diurèse < 100 mL/24 h, vessie vide (absence de production ou obstacle haut) ; cause obstructive haute : obstacle urétéral bilatéral ou sur rein unique ; cause prérénale ou parenchymateuse. RAU : globe vésical, vessie pleine.",
    CFU, saisie=unique("+Obstacle urétéral", "Hypertrophie de prostate", "Sténose urétrale", "Vessie neurologique")))
C(Carte("rau-b3-cau1", "347-03", "etiologies", "RAU de la femme", "multiple", 2,
    "Rétention aiguë d’urine : causes neurologiques à évoquer ?",
    ["Sclérose en plaques", "Syndrome de la queue de cheval", "Compression médullaire"],
    ["Vessie", "Neurologie"],
    "Neurologique",
    "Causes de RAU : hypertrophie bénigne de prostate (cause la plus fréquente, avec facteurs déclenchants : anticholinergiques, constipation, alcool, retenue mictionnelle prolongée, anesthésie), cancer de prostate, sténose urétrale, prostatite, caillotage ; causes neurologiques : syndrome de la queue de cheval à éliminer, compression médullaire, sclérose en plaques, neuropathie diabétique.",
    AFU, saisie=multiple("+Sclérose en plaques", "+Syndrome de la queue de cheval", "+Compression médullaire", "Infection urinaire basse simple", "Migraine")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("rau-c3-sus1", "347-11", "prises-en-charge", "KT sus-pubien : contre-indications", "multiple", 3,
    "Cathéter sus-pubien : contre-indications ?",
    ["Troubles de l’hémostase non corrigés", "Tumeur de vessie", "Absence de globe vésical"],
    ["Urologie", "Drainage"],
    "Contre-indications",
    "RAU : vidange de la vessie en urgence, sans attendre les examens ; sonde urétrale ou cathéter sus-pubien (privilégié si fièvre ou prostatite) ; KT sus-pubien contre-indiqué si troubles de l’hémostase non corrigés, absence de globe, tumeur de vessie, antécédent de chirurgie pelvienne ; risque d’hématurie a vacuo ; la vidange fractionnée par clampage n’a pas fait la preuve de son intérêt pour prévenir l’hématurie ; rechercher et traiter des facteurs déclenchants.",
    AFU, saisie=multiple("+Troubles de l’hémostase non corrigés", "+Tumeur de vessie", "+Absence de globe vésical", "Fièvre", "Globe vésical palpable")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("rau-d3-cli1", "347-04", "signes", "RAU : clinique", "multiple", 1,
    "Rétention aiguë d’urine : signes cliniques ?",
    ["Masse hypogastrique mate", "Envie pressante d’uriner", "Douleur hypogastrique"],
    ["Vessie", "Urgence"],
    "Signes",
    "Rétention aiguë d’urine : impossibilité totale d’uriner malgré une envie pressante, douleur hypogastrique intense, agitation ; globe vésical (masse hypogastrique tendue, mate, convexe vers le haut, douloureuse à la palpation) ; formes trompeuses chez le sujet âgé (confusion, mictions par regorgement) ; examen neurologique chez l’homme jeune sans cause urologique.",
    CFU, saisie=multiple("+Masse hypogastrique mate", "+Envie pressante d’uriner", "+Douleur hypogastrique", "Tympanisme sus-pubien", "Vessie vide à l’échographie")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("rau-e3-cau1", "347-05", "etiologies", "RAU : causes médicamenteuses", "multiple", 2,
    "Rétention aiguë d’urine : médicaments favorisants ?",
    ["Antidépresseurs tricycliques", "Morphiniques", "Antihistaminiques"],
    ["Vessie", "Médicament"],
    "Médicaments",
    "RAU : présentations atypiques (confusion du sujet âgé, mictions par regorgement, absence de douleur si neuropathie, agitation) ; causes : obstacle (hypertrophie bénigne de prostate, sténose, caillot, fécalome) ; médicaments anticholinergiques (antidépresseurs tricycliques, antihistaminiques, neuroleptiques), morphiniques, sympathomimétiques ; postopératoire.",
    AFU, saisie=multiple("+Antidépresseurs tricycliques", "+Morphiniques", "+Antihistaminiques", "Alphabloquants", "Inhibiteurs de la 5-alpha-réductase")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("rau-f3-bil1", "347-07", "biologie", "Rétention aiguë d’urine : bilan", "multiple", 2,
    "Rétention aiguë d’urine : examens à prévoir ?",
    ["Créatininémie", "ECBU", "Bladder scan"],
    ["Vessie", "Rétention"],
    "Bilan",
    "Rétention aiguë d’urine : diagnostic clinique et échographique (bladder scan), drainage en urgence (sondage ou cathéter sus-pubien), bilan : créatinine (insuffisance rénale obstructive), ECBU, ionogramme ; PSA à distance (faussement élevé en aigu) ; rechercher une cause médicamenteuse (anticholinergiques).",
    AFU, saisie=multiple("+Créatininémie", "+ECBU", "+Bladder scan", "PSA en urgence", "Coloscopie")))
C(Carte("rau-f3-grav1", "347-09", "complications", "Rétention : levée d’obstacle", "unique", 3,
    "Après drainage d’une rétention prolongée : complication à surveiller ?",
    ["Syndrome de levée d’obstacle"],
    ["Vessie", "Drainage"],
    "Complication",
    "Après drainage d’une rétention prolongée : syndrome de levée d’obstacle (polyurie importante, risque de déshydratation et dyskaliémie, compenser les pertes), hématurie a vacuo (vidange rapide), infection ; insuffisance rénale aiguë obstructive à contrôler.",
    CFU, saisie=unique("+Syndrome de levée d’obstacle", "Syndrome néphrotique", "Hyperkaliémie aiguë isolée", "Incontinence par regorgement")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("rau-g3-sond1", "347-06", "prises-en-charge", "RAU : drainage", "truefalse", 2,
    "Drainage d’une rétention aiguë d’urine : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vessie", "Drainage"],
    "Drainage",
    "Rétention aiguë d’urine : globe vésical douloureux, vessie pleine (≠ anurie : vessie vide) ; drainage en urgence : sondage urétral ou cathéter sus-pubien (préféré si prostatite ou sténose urétrale ; contre-indiqué si troubles de l’hémostase non corrigés ou vessie non palpable) ; vidange progressive discutée.",
    AFU, saisie=vrai_faux("V Cathéter sus-pubien si prostatite aiguë | Sondage urétral si prostatite aiguë", "V Drainage en urgence | Drainage différé au lendemain", "F Sus-pubien possible sous anticoagulant efficace | Sus-pubien évité sous anticoagulant efficace")))
C(Carte("rau-g3-fem1", "347-03", "etiologies", "RAU de la femme", "multiple", 3,
    "Rétention aiguë d’urine chez la femme : causes ?",
    ["Sclérose en plaques", "Post-partum", "Masse pelvienne compressive"],
    ["Vessie", "Femme"],
    "Causes",
    "RAU chez la femme (rare) : causes neurologiques (sclérose en plaques, compression médullaire, queue de cheval), médicamenteuses (anticholinergiques, opioïdes), postopératoires ou post-partum, prolapsus génital, fibrome ou masse pelvienne compressive, cystite aiguë, fécalome ; chez l’homme : hypertrophie bénigne de prostate surtout.",
    CFU, saisie=multiple("+Sclérose en plaques", "+Post-partum", "+Masse pelvienne compressive", "Hypertrophie bénigne de prostate", "Varicocèle")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("rau-h3-cli1", "347-04", "signes", "Rétention aiguë d’urine : clinique", "multiple", 2,
    "Rétention aiguë d’urine de l’homme : que rechercher à l’examen ?",
    ["Globe vésical mat convexe", "Envie d’uriner douloureuse", "Examen neurologique chez l’homme jeune"],
    ["Vessie", "Prostate"],
    "Clinique",
    "Rétention aiguë d’urine : tableau typique : envie d’uriner impérieuse et douloureuse, globe vésical (matité hypogastrique convexe) ; le toucher rectal évalue la prostate, après drainage idéalement ; examen neurologique chez l’homme jeune sans cause urologique (syndrome de la queue de cheval).",
    AFU, saisie=multiple("+Globe vésical mat convexe", "+Envie d’uriner douloureuse", "+Examen neurologique chez l’homme jeune", "Fièvre à 40 °C de règle", "Ictère")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("rau-l3-bil1", "347-07", "biologie", "Rétention d’urine : bilan", "truefalse", 2,
    "Bilan initial d’une rétention aiguë d’urine : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vessie", "Urine"],
    "Bilan",
    "Rétention aiguë d’urine : créatininémie (insuffisance rénale obstructive), ECBU, hémocultures si signes infectieux (éventuelle prostatite), bilan d’hémostase avant cathéter sus-pubien ; rechercher une cause médicamenteuse (anticholinergiques, opioïdes) ; le PSA ne doit pas être dosé en phase aiguë car il est faussement élevé ; après drainage vésical d’une rétention chronique avec insuffisance rénale : risque de syndrome de levée d’obstacle.",
    AFU, saisie=vrai_faux("V Hémostase avant cathéter sus-pubien | Hémostase requise avant sondage urétral simple", "V Créatininémie | Lipase", "F PSA en phase aiguë | PSA à distance")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("rau-m3-grav1", "347-09", "complications", "Rétention aiguë d’urine : gravité", "multiple", 2,
    "Globe vésical aigu : quels éléments imposent une prise en charge urgente ?",
    ["Fièvre avec frissons", "Hyperkaliémie", "Déficit des membres inférieurs"],
    ["Vessie", "Urgence"],
    "Gravité",
    "Éléments de gravité : sepsis voire choc septique (prostatite, pyélonéphrite : préférer le cathéter sus-pubien au sondage urétral), insuffisance rénale aiguë obstructive avec hyperkaliémie (à contrôler après drainage), rétention sur cause neurologique (déficit des membres inférieurs, syndrome de la queue de cheval : urgence chirurgicale), hématurie macroscopique avec caillotage ; après drainage d’une rétention prolongée : syndrome de levée d’obstacle, hématurie a vacuo.",
    AFU, saisie=multiple("+Fièvre avec frissons", "+Hyperkaliémie", "+Déficit des membres inférieurs", "Globe vésical palpable", "Mictions normales")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("rau-n3-cau1", "347-03", "etiologies", "Rétention aiguë d’urine : causes", "match", 2,
    "Associer chaque contexte à la cause de rétention aiguë d’urine",
    ["Appariement"],
    ["Vessie", "Obstacle"],
    "Causes",
    "Causes : obstacle prostatique (hypertrophie bénigne de prostate, cause la plus fréquente chez l’homme, cancer, prostatite), sténose urétrale, caillotage, fécalome, prolapsus génital chez la femme ; causes neurologiques (syndrome de la queue de cheval à éliminer, neuropathie diabétique) ; facteurs déclenchants : médicaments anticholinergiques (antihistaminiques, antidépresseurs tricycliques), retenue mictionnelle prolongée, alcool, anesthésie.",
    AFU, saisie=appariement(("Homme âgé, dysurie ancienne", "Hypertrophie prostatique"), ("Fièvre, toucher rectal douloureux", "Prostatite"), ("Anesthésie en selle, déficit des membres inférieurs", "Queue de cheval"), ("Début d’antidépresseur tricyclique", "Anticholinergique"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("rau-o3-grv1", "347-09", "complications", "Rétention aiguë d’urine : après drainage", "truefalse", 2,
    "Rétention aiguë d’urine : complications après drainage, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vessie", "Sonde"],
    "Drainage",
    "Après drainage d’une rétention prolongée : syndrome de levée d’obstacle (polyurie, troubles hydroélectrolytiques : compensation et surveillance), hématurie a vacuo (vidange fractionnée discutée), insuffisance rénale aiguë obstructive à contrôler, hyperkaliémie ; en cas de fièvre (prostatite), préférer le cathéter sus-pubien au sondage urétral.",
    AFU, saisie=vrai_faux("V Polyurie de levée d’obstacle | Oligurie de levée d’obstacle", "V Hématurie a vacuo possible | Hématurie exclue après drainage", "F Fièvre : sondage urétral préférable | Fièvre : cathéter sus-pubien préférable")))
C(Carte("rau-o3-bil1", "347-07", "biologie", "Rétention d’urine : bilan initial", "truefalse", 2,
    "Rétention aiguë d’urine : bilan initial, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vessie", "Bilan"],
    "Bilan",
    "Bilan initial : échographie vésicale (bladder scan) pour confirmer, ECBU, créatininémie et kaliémie (insuffisance rénale obstructive), hémocultures si signes infectieux (une éventuelle prostatite), rechercher une cause médicamenteuse et neurologique ; le PSA ne doit pas être dosé en phase aiguë car il est faussement élevé après rétention ; surveiller le syndrome de levée d’obstacle après drainage vésical d’une rétention chronique avec insuffisance rénale.",
    AFU, saisie=vrai_faux("V ECBU à prélever | ECBU inutile", "V Créatininémie et kaliémie | Bilan rénal inutile", "F PSA dosé en phase aiguë | PSA différé à distance")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("rau-q3-med1", "347-07", "etiologies", "RAU : médicaments en cause", "multiple", 2,
    "Rétention aiguë d’urine : médicaments à rechercher ?",
    ["Anticholinergiques", "Antidépresseurs tricycliques", "Opioïdes", "Neuroleptiques"],
    ["Vessie", "Iatrogénie"],
    "Médicaments",
    "Bilan initial d’une rétention aiguë d’urine : drainage puis créatinine (insuffisance rénale obstructive), ECBU, hémocultures si signes infectieux (rechercher une éventuelle prostatite), PSA à distance ; rechercher une cause médicamenteuse (anticholinergiques, antidépresseurs tricycliques, opioïdes, neuroleptiques, antihistaminiques, sympathomimétiques) ; surveiller le syndrome de levée d’obstacle.",
    AFU, saisie=multiple("+Anticholinergiques", "+Antidépresseurs tricycliques", "+Opioïdes", "+Neuroleptiques", "Alphabloquants", "Inhibiteurs de la 5-alpha-réductase")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("rau-t3-fev1", "347-07", "biologie", "RAU fébrile : examens", "multiple", 2,
    "Rétention aiguë d’urine fébrile : examens à ajouter au bilan ?",
    ["Hémocultures", "ECBU"],
    ["Vessie", "Fièvre"],
    "Examens",
    "Bilan initial d’une rétention aiguë d’urine : créatinine (insuffisance rénale obstructive), ionogramme, ECBU, rechercher une éventuelle prostatite (toucher rectal doux), hémocultures si signes infectieux ; rechercher une cause médicamenteuse (anticholinergiques) ; pas de biopsie ni d’endoscopie en phase aiguë.",
    AFU, saisie=multiple("+Hémocultures", "+ECBU", "Urétrocystoscopie immédiate", "Biopsie prostatique")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-347-01", "347-08", "signes", "Rétention d’urine", "unique", 4,
    "Rétention aiguë d’urine : combien de millilitres environ au sondage ?",
    ["Plus de 400 mL"],
    ["Douleur sus-pubienne", "Matité convexe"],
    "Nombre",
    "Volume > 400 mL, douloureux, matité sus-pubienne.",
    ("Collège français des urologues (CFU) · Référentiel d’urologie, item 347 Rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Plus de 400 mL", "Moins de 50 mL", "Environ 100 mL", "Environ 150 mL")))
C(Carte("v70-347-02", "347-08", "complications", "Rétention d’urine", "unique", 4,
    "Rétention avec fièvre et frissons chez l’homme : quel drainage ?",
    ["Cathéter sus-pubien"],
    ["Prostatite", "Traumatisme urétral évité"],
    "Complication",
    "Prostatite avec rétention : drainage sus-pubien à discuter.",
    ("Collège français des urologues (CFU) · Référentiel d’urologie, item 347 Rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Cathéter sus-pubien", "Sonde à trois voies", "Néphrostomie", "Résection")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-347-03", "347-06", "signes", "Rétention aiguë d’urine", "unique", 6,
    "Globe vésical : quel bruit à la percussion ?",
    ["Matité"],
    ["Convexe vers le haut", "Sus-pubien"],
    "Sémiologie",
    "Une ascite, à l’inverse, a une limite concave vers le haut.",
    ("Collège français des urologues (CFU) · Référentiel d’urologie, item 347 Rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Matité", "Tympanisme", "Sonorité", "Crépitement")))
C(Carte("v70-347-04", "347-06", "signes", "Rétention aiguë d’urine", "unique", 7,
    "Rétention vésicale indolore et mictions par trop-plein : quel type ?",
    ["Rétention chronique"],
    ["Résidu > 300 mL", "Fuites nocturnes"],
    "Sémiologie",
    "Risque d’insuffisance rénale obstructive.",
    ("Collège français des urologues (CFU) · Référentiel d’urologie, item 347 Rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Rétention chronique", "Rétention aiguë", "Pollakiurie simple", "Incontinence d’effort")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-347-05", "347-01", "seuils", "Rétention d’urines", "unique", 6,
    "Globe vésical : quel volume à l’échographie ?",
    ["Plus de 400 mL"],
    ["Bladder-scan", "Besoin douloureux"],
    "Seuil",
    "Une rétention chronique peut dépasser 1 litre, sans douleur.",
    ("Collège français des urologues (CFU) · Référentiel d’urologie, item 347 Rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Plus de 400 mL", "Plus de 50 mL", "Plus de 100 mL", "Plus de 3 litres")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-347-06", "347-11", "complications", "Rétention d’urine", "unique", 7,
    "Vidange rapide d’un gros globe : quel risque prévenir par la surveillance ?",
    ["Syndrome de levée d’obstacle"],
    ["Polyurie massive", "Compenser l’eau et le sel"],
    "Complication",
    "Surveiller la diurèse horaire et l’ionogramme.",
    ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Syndrome de levée d’obstacle", "Pyélonéphrite immédiate", "SIADH", "Priapisme")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-347-07", "347-05", "signes", "Rétention d’urine", "unique", 7,
    "Fuites permanentes chez un homme âgé, globe indolore : quel mécanisme ?",
    ["Rétention chronique avec regorgement"],
    ["Urines par trop-plein", "Insuffisance rénale"],
    "Sémiologie",
    "Échographie vésicale.",
    ("Collège français des urologues (CFU) · Référentiel d’urologie, item 347 Rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Rétention chronique avec regorgement", "Fistule", "Instabilité idiopathique", "Polyurie")))
C(Carte("v70-347-08", "347-10", "prises-en-charge", "Rétention d’urine", "unique", 7,
    "Vidange d’un globe : au-delà de quel volume clamper par paliers ?",
    ["≈ 500 mL"],
    ["Hématurie a vacuo", "Diurèse horaire ensuite"],
    "Prise en charge",
    "Levée d’obstacle à surveiller.",
    ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+≈ 500 mL", "≈ 50 mL", "≈ 5 L", "≈ 100 mL")))
C(Carte("v71-347-01", "347-11", "prises-en-charge", "Prostatite et rétention", "unique", 6,
    "Prostatite aiguë compliquée de rétention d’urine : comment drainer ?",
    ["Cathéter sus-pubien"],
    ["Urètre à éviter", "Hémostase vérifiée"],
    "Drainage",
    "Passer une sonde dans une prostate infectée expose à une bactériémie. Beaucoup d’urologues l’acceptent si elle est prudente.",
    ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Cathéter sus-pubien", "Sonde urétrale à demeure", "Étui pénien", "Néphrostomie")))
C(Carte("v71-347-02", "347-11", "prises-en-charge", "Rétention simple", "unique", 4,
    "Adénome, globe douloureux, pas de fièvre : quel drainage au lit ?",
    ["Sonde urétrale"],
    ["Lubrification", "Asepsie"],
    "Drainage",
    "En cas de caillots, on choisit une sonde à double courant. Un traumatisme de l’urètre la contre-indique.",
    ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Sonde urétrale", "Néphrostomie", "Lithotritie", "Sonde double J")))
C(Carte("v71-347-03", "347-11", "complications", "Après le sondage", "unique", 6,
    "Diurèse de 500 mL/h après sondage d’un globe chronique : quelle complication ?",
    ["Syndrome de levée d’obstacle"],
    ["Compenser les pertes", "Ionogramme"],
    "Complication",
    "La polyurie entraîne une perte de sodium et d’eau. On compense en partie et on surveille la natrémie et le potassium.",
    ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Syndrome de levée d’obstacle", "Diabète sucré", "Choc septique", "Hématome du rein")))
C(Carte("v71-347-04", "347-03", "etiologies", "Vessie bloquée et jambes engourdies", "unique", 5,
    "Rétention d’urine d’une femme de 30 ans : quelle origine craindre d’abord ?",
    ["Neurologique"],
    ["Moelle ou queue de cheval", "SEP possible"],
    "Origine",
    "L’obstacle prostatique n’existe pas chez elle : on cherche plus haut.",
    ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Neurologique", "Prostatique", "Lithiasique", "Tumorale")))
C(Carte("v71-347-05", "347-03", "medicaments", "Vessie qui ne se contracte plus", "unique", 4,
    "Quelle classe de médicaments paralyse le détrusor ?",
    ["Anticholinergiques"],
    ["Bouche sèche", "Confusion de l’âgé"],
    "Classe",
    "Certains collyres et antihistaminiques en ont l’effet.",
    ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Anticholinergiques", "Bêtabloquants", "Statines", "Diurétiques")))
C(Carte("v71-347-06", "347-08", "imagerie", "Les cavités sont-elles dilatées ?", "unique", 2,
    "Globe et créatinine élevée : quel examen cherche une dilatation des cavités ?",
    ["Échographie de l’appareil urinaire"],
    ["Sans produit iodé", "Au lit possible"],
    "Examen",
    "Le produit iodé serait nocif pour ce rein.",
    ("Collège français des urologues (CFU) · Référentiel d’urologie, item 347 Rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Échographie de l’appareil urinaire", "Scintigraphie au DMSA", "Urographie intraveineuse", "Uroscanner injecté")))
C(Carte("v71-347-07", "347-08", "biologie", "Après une prostatite aussi", "unique", 2,
    "Prostatite aiguë traitée : quand doser le PSA ?",
    ["À distance de l’épisode"],
    ["Faussement élevé", "Six à huit semaines"],
    "Moment",
    "L’inflammation élève la valeur pendant des semaines.",
    ("Collège français des urologues (CFU) · Référentiel d’urologie, item 347 Rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+À distance de l’épisode", "Pendant la fièvre", "Le jour du sondage", "Avant l’antibiotique")))
C(Carte("v71-347-08", "347-08", "seuils", "L’appareil d’échographie de poche", "unique", 3,
    "Échographie au lit : quel contenu vésical confirme une rétention aiguë ?",
    ["Plus de 400 mL"],
    ["Besoin impérieux et douleur", "Bladder-scan"],
    "Volume",
    "Au-delà d’un litre, penser à une rétention chronique.",
    ("Collège français des urologues (CFU) · Référentiel d’urologie, item 347 Rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Plus de 400 mL", "Moins de 50 mL", "Environ 100 mL", "Plus de 5 L")))
C(Carte("v71-347-09", "347-08", "prises-en-charge", "Urètre infranchissable", "unique", 2,
    "Rétention sur sténose de l’urètre : quel drainage ?",
    ["Cathéter sus-pubien"],
    ["Coagulation vérifiée", "Tumeur de vessie écartée"],
    "Drainage",
    "Troubles de coagulation et tumeur de vessie le contre-indiquent.",
    ("Collège français des urologues (CFU) · Référentiel d’urologie, item 347 Rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Cathéter sus-pubien", "Sonde de gros calibre forcée", "Néphrostomie bilatérale", "Sonde JJ")))
C(Carte("v71-347-10", "347-06", "signes", "Rien à drainer", "unique", 1,
    "Absence d’urines depuis hier : quel constat échographique écarte une rétention ?",
    ["Vessie vide"],
    ["Pas de globe", "Créatinine en hausse"],
    "Constat",
    "Le problème siège alors en amont : obstacle haut ou rein.",
    ("Collège français des urologues (CFU) · Référentiel d’urologie, item 347 Rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Vessie vide", "Rein ectopique", "Prostate volumineuse", "Paroi vésicale épaissie")))
C(Carte("v71-347-11", "347-06", "etiologies", "Un seul rein, un seul tuyau", "unique", 1,
    "Rein unique, plus d’urines, bassinet dilaté : quelle cause ?",
    ["Obstacle urétéral"],
    ["Calcul ou tumeur", "Sonde JJ en urgence"],
    "Cause",
    "Une dérivation urgente sauve ce rein.",
    ("Collège français des urologues (CFU) · Référentiel d’urologie, item 347 Rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Obstacle urétéral", "Nécrose tubulaire", "Glomérulonéphrite rapide", "Globe vésical")))
C(Carte("v71-347-12", "347-06", "signes", "Un son plein sous l’ombilic", "unique", 1,
    "Percussion d’une voussure sus-pubienne pleine d’urine : quel son ?",
    ["Matité"],
    ["Convexité vers le haut", "Envie d’uriner à la pression"],
    "Son",
    "La convexité est dirigée vers le haut.",
    ("Collège français des urologues (CFU) · Référentiel d’urologie, item 347 Rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Matité", "Tympanisme", "Gargouillement", "Sonorité normale")))
C(Carte("v71-347-13", "347-01", "prises-en-charge", "Soulager la vessie", "unique", 1,
    "Agitation, besoin d’uriner impossible à satisfaire, masse sus-pubienne mate : que faire ?",
    ["Drainage vésical"],
    ["Sonde ou cathéter sus-pubien", "Levée d’obstacle surveillée"],
    "Geste",
    "On surveille ensuite la reprise des urines.",
    ("Collège français des urologues (CFU) · Référentiel d’urologie, item 347 Rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Drainage vésical", "Diurétique intraveineux", "Hyperhydratation", "Massage de la prostate")))
C(Carte("v71-347-14", "347-01", "seuils", "L’échographe de poche", "unique", 1,
    "Bladder-scan d’un opéré qui n’urine plus : quel volume confirme la rétention ?",
    ["Plus de 400 mL"],
    ["Matité convexe", "Agitation chez un confus"],
    "Volume",
    "Au-delà, il faut évacuer les urines.",
    ("Collège français des urologues (CFU) · Référentiel d’urologie, item 347 Rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Plus de 400 mL", "Plus de 50 mL", "Plus de 100 mL", "Plus de 3 L")))
C(Carte("v71-347-15", "347-04", "signes", "Une bosse sous le nombril", "unique", 1,
    "Envie d’uriner douloureuse, rien ne vient depuis dix heures : que palpe-t-on au-dessus du pubis ?",
    ["Globe vésical"],
    ["Matité convexe", "Soulagé par la sonde"],
    "Signe",
    "La sonde le fait disparaître.",
    ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Globe vésical", "Fécalome", "Hernie ombilicale", "Anévrisme aortique")))
C(Carte("v71-347-16", "347-04", "prises-en-charge", "Un sondé trop jeune", "unique", 2,
    "Rétention d’urine à 25 ans, prostate normale : que faut-il encore examiner ?",
    ["Examen neurologique"],
    ["Réflexes, périnée, sensibilité", "Compression médullaire, SEP"],
    "Examen",
    "On cherche une compression médullaire ou une SEP.",
    ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Examen neurologique", "Dosage du PSA", "Coloscopie", "Spermogramme")))
C(Carte("v71-347-17", "347-07", "biologie", "Laisser la prostate se calmer", "unique", 1,
    "Sondé hier pour un globe : quand prescrire le PSA ?",
    ["À distance de l’épisode"],
    ["Six à huit semaines", "Taux ininterprétable avant"],
    "Moment",
    "Une prostatite impose le même délai.",
    ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+À distance de l’épisode", "Sur le tube des urgences", "Juste après la pose de sonde", "Le lendemain matin")))
C(Carte("v71-347-18", "347-07", "complications", "Les vannes ouvertes", "unique", 1,
    "Globe de 1,5 L drainé, créatinine à 600 : que surveiller chaque heure ?",
    ["Polyurie de levée d’obstacle"],
    ["Diurèse horaire", "Compensation par sérum salé"],
    "Complication",
    "On compense une partie des urines, puis on diminue.",
    ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Polyurie de levée d’obstacle", "Anurie définitive", "Hyperkaliémie retardée", "Crise de goutte")))
C(Carte("v71-347-19", "347-07", "biologie", "Un chiffre gonflé", "unique", 2,
    "PSA à 28 le jour d’un globe vésical : pourquoi n’en rien conclure ?",
    ["Faussement élevé"],
    ["Prostate congestive", "Recontrôle plus tard"],
    "Explication",
    "Un toucher rectal suspect garde, lui, toute sa valeur.",
    ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Faussement élevé", "Toujours abaissé", "Dégradé par la sonde", "Spécifique d’un cancer")))
C(Carte("v71-347-20", "347-11", "prises-en-charge", "Avant d’enlever la sonde", "unique", 2,
    "Rétention sur adénome : quel médicament donner avant de retirer la sonde ?",
    ["Un alpha-bloquant"],
    ["Deux à trois jours", "Hypotension orthostatique"],
    "Médicament",
    "Il augmente les chances de reprise mictionnelle.",
    ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Un alpha-bloquant", "Un anticholinergique", "Un diurétique de l’anse", "Un alpha-stimulant")))
C(Carte("v71-347-21", "347-11", "prises-en-charge", "Toucher avant de piquer", "unique", 2,
    "Cathéter sus-pubien : quelle condition anatomique est indispensable à la pose ?",
    ["Un globe vésical"],
    ["Percussion", "Échographie"],
    "Condition",
    "Sans lui, la ponction risque de blesser l’intestin.",
    ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Un globe vésical", "Une prostate de petit volume", "Un méat étroit", "Un rein unique")))
C(Carte("v71-347-22", "347-02", "mecanismes", "Le nez bouché, la vessie aussi", "unique", 3,
    "Quel mécanisme explique une rétention sous décongestionnant nasal ?",
    ["Une stimulation alpha-adrénergique"],
    ["Pseudoéphédrine", "Col vésical"],
    "Mécanisme",
    "Le tonus du col augmente et l’urine ne passe plus.",
    ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Une stimulation alpha-adrénergique", "Un blocage muscarinique", "Un effet diurétique", "Une compression prostatique")))
C(Carte("v71-347-23", "347-02", "mecanismes", "Une vessie sans force", "unique", 2,
    "Rétention sous anticholinergique : que devient la contraction de la vessie ?",
    ["Détrusor affaibli"],
    ["Amitriptyline", "Oxybutynine"],
    "Effet",
    "Un obstacle prostatique latent se démasque souvent ainsi.",
    ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Détrusor affaibli", "Détrusor hyperactif", "Sphincter paralysé", "Col vésical béant")))
C(Carte("v71-347-24", "347-02", "etiologies", "Au réveil de l’anesthésie", "unique", 2,
    "Quel contexte hospitalier déclenche souvent une rétention d’urine ?",
    ["Un stress post-opératoire"],
    ["Rachianesthésie", "Morphiniques"],
    "Contexte",
    "Douleur, alitement et médicaments s’y additionnent.",
    ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Un stress post-opératoire", "Un jeûne avant une prise de sang", "Un séjour en maternité sans travail", "Une consultation")))
C(Carte("v71-347-25", "347-09", "signes", "Un globe et une sonde", "unique", 6,
    "Rétention aiguë d’urine : quel signe général fait craindre une prostatite ?",
    ["Fièvre"],
    ["Hémocultures", "Cathéter sus-pubien"],
    "Signe",
    "Le sondage par l’urètre est alors à éviter.",
    ("Collège français des urologues (CFU) · Référentiel d’urologie, item 347 Rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Fièvre", "Soif", "Pâleur", "Hoquet")))
C(Carte("v71-347-26", "347-10", "prises-en-charge", "Vider sans tout lâcher", "unique", 7,
    "Vidange d’un gros globe : quel volume laisser couler avant la première pause ?",
    ["Environ 500 mL"],
    ["Clampage par paliers", "Hémorragie a vacuo"],
    "Volume",
    "Un syndrome de levée d’obstacle peut suivre.",
    ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Environ 500 mL", "Environ 50 mL", "Environ 2 L", "Environ 5 mL")))
C(Carte("v71-347-27", "347-10", "complications", "Le robinet grand ouvert", "unique", 7,
    "Globe drainé chez un insuffisant rénal : que surveiller dans les heures suivantes ?",
    ["Le syndrome de levée d’obstacle"],
    ["Polyurie massive", "Compenser les pertes"],
    "Syndrome",
    "La diurèse se compte heure par heure.",
    ("AFU · Recommandations sur la prise en charge de la rétention aiguë d’urine", "https://www.urofrance.org"), saisie=unique("+Le syndrome de levée d’obstacle", "Le syndrome des loges", "Le syndrome néphrotique", "Le SIADH")))
