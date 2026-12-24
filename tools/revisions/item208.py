"""Item 208 · Insuffisance respiratoire chronique."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEP = ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr")
ESC = ("ESC/ERS 2022 · Humbert M et al. Guidelines for the diagnosis and treatment of pulmonary hypertension. Eur Heart J 2022;43:3618-731", "https://doi.org/10.1093/eurheartj/ehac237")
HAS = ("HAS · Guide ALD 14 Insuffisance respiratoire chronique grave et prescription de l’oxygénothérapie à long terme", "https://www.has-sante.fr")

LOT = Lot(items=[208], theme={208: "pneumo"}, icone={208: "lungs"}, etiquette={208: "Insuffisance respiratoire chronique"})
C = LOT.cartes.append

C(Carte("ircr-definition", "208-01", "seuils", "Définition de l’IRC", "slider", 1,
    "Seuil de PaO2 de repos définissant l’insuffisance respiratoire chronique, en mmHg ?",
    ["70"],
    ["État stable", "Air ambiant"],
    "Définition",
    "L’insuffisance respiratoire chronique (IRC) est l’incapacité de l’appareil respiratoire à assurer des échanges gazeux normaux, définie par une hypoxémie de repos, en air ambiant, à l’état stable : PaO2 < 70 mmHg sur deux gaz du sang. On parle d’IRC grave en dessous de 60 mmHg (seuil de l’ALD), et l’oxygénothérapie de longue durée se discute à 55 mmHg ou moins. Elle peut s’accompagner ou non d’une hypercapnie (PaCO2 > 45 mmHg).",
    CEP, saisie=curseur("PaO2", 70, 40, 100, 5, "mmHg")))
C(Carte("ircr-orientation", "208-02", "etiologies", "IRC obstructive ou restrictive", "sort", 1,
    "Classez chaque cause : IRC obstructive ou restrictive ?",
    ["BPCO → obstructive"],
    ["Distension", "Paroi"],
    "Orientation clinique",
    "IRC obstructive : BPCO (de loin la plus fréquente, tabagisme, distension thoracique, sibilants, expiration prolongée), dilatation des bronches, mucoviscidose, asthme sévère vieilli. IRC restrictive : parenchymateuse (fibrose pulmonaire, crépitants velcro, hippocratisme digital), pariétale (cyphoscoliose, séquelles de tuberculose, obésité), neuromusculaire (SLA, myopathies : orthopnée, respiration paradoxale abdominale, toux inefficace). Mixte : séquelles de tuberculose, certaines DDB.",
    CEP, saisie=tri("Obstructive", "Restrictive",
        a=["BPCO", "Dilatation des bronches", "Mucoviscidose"],
        b=["Fibrose pulmonaire idiopathique", "Cyphoscoliose sévère", "Sclérose latérale amyotrophique"])))
C(Carte("ircr-htp-def", "208-03", "seuils", "Définition de l’hypertension pulmonaire", "slider", 2,
    "Seuil de pression artérielle pulmonaire moyenne définissant l’HTP (ESC 2022), en mmHg ?",
    ["20"],
    ["Cathétérisme droit", "Strictement supérieure"],
    "Définition de l’HTP",
    "L’hypertension pulmonaire se définit au cathétérisme cardiaque droit, au repos, par une PAP moyenne > 20 mmHg (ESC/ERS 2022). L’HTP précapillaire associe une pression artérielle pulmonaire d’occlusion ≤ 15 mmHg et des résistances vasculaires pulmonaires > 2 unités Wood. Divergence de sources : beaucoup de référentiels et d’annales antérieurs retiennent encore PAPm ≥ 25 mmHg et RVP > 3 UW (ESC 2015). L’échocardiographie ne fait qu’estimer une probabilité.",
    ESC, saisie=curseur("PAPm", 20, 10, 40, 1, "mmHg")))
C(Carte("ircr-htp-ancien", "208-03", "seuils", "HTP : ancienne règle ou règle actuelle ?", "sort", 3,
    "Ancienne règle ou règle actuelle ?",
    ["PAPm > 20 mmHg → actuelle"],
    ["ESC 2015", "ESC 2022"],
    "Définition de l’HTP",
    "ESC/ERS 2015 : HTP si PAPm ≥ 25 mmHg ; HTP précapillaire si PAPO ≤ 15 mmHg et RVP ≥ 3 UW. ESC/ERS 2022 (règle actuelle) : PAPm > 20 mmHg, RVP > 2 UW ; la catégorie d’HTP d’effort est réintroduite (pente PAPm/débit > 3 mmHg/L/min). Le diagnostic reste posé par le cathétérisme cardiaque droit. Les annales et fiches anciennes peuvent utiliser le seuil de 25 mmHg : préciser la référence en cas de question.",
    ESC, saisie=tri("Ancienne règle", "Règle actuelle",
        a=["PAPm supérieure ou égale à 25 mmHg", "RVP supérieures ou égales à 3 unités Wood"],
        b=["PAPm strictement supérieure à 20 mmHg", "RVP supérieures à 2 unités Wood"])))
C(Carte("ircr-htp-signes", "208-04", "signes", "Évoquer une hypertension pulmonaire", "multi", 2,
    "Quels symptômes doivent faire évoquer une hypertension pulmonaire ?",
    ["Dyspnée d’effort, syncope d’effort, insuffisance cardiaque droite"],
    ["Effort", "Cœur droit"],
    "Symptômes de l’HTP",
    "Symptômes peu spécifiques, d’où un retard diagnostique fréquent : dyspnée d’effort progressive (symptôme principal), asthénie, douleurs thoraciques d’effort (angor fonctionnel), syncopes ou lipothymies d’effort (signe de gravité), hémoptysies, puis signes d’insuffisance cardiaque droite (turgescence jugulaire, reflux hépatojugulaire, hépatomégalie douloureuse, œdèmes des membres inférieurs). Examen : éclat de B2 au foyer pulmonaire, souffle d’insuffisance tricuspide.",
    CEP, saisie=multiple("+Dyspnée d’effort progressive", "+Syncope d’effort", "+Œdèmes des membres inférieurs", "+Éclat de B2 au foyer pulmonaire", "Orthopnée isolée avec crépitants bilatéraux", "Hémoptysie massive brutale")))
C(Carte("ircr-efr", "208-05", "methodologie", "Explorations fonctionnelles de l’IRC", "match", 1,
    "Associez chaque résultat d’EFR au trouble ventilatoire.",
    ["VEMS/CVF < 0,7 → obstructif"],
    ["Rapport", "CPT"],
    "Explorations fonctionnelles",
    "Spirométrie : trouble ventilatoire obstructif si VEMS/CVF < 0,7 après bronchodilatateur (non réversible dans la BPCO). Pléthysmographie : trouble ventilatoire restrictif si capacité pulmonaire totale (CPT) < 80 % de la théorique (une CVF basse seule ne suffit pas). Distension : CPT et volume résiduel augmentés (emphysème). Gaz du sang artériels : hypoxémie, hypercapnie. DLCO : altération des échanges (emphysème, fibrose). Test de marche de 6 minutes : désaturation d’effort.",
    CEP, saisie=appariement(("VEMS/CVF inférieur à 0,7", "Trouble ventilatoire obstructif"), ("CPT inférieure à 80 %", "Trouble ventilatoire restrictif"), ("CPT et volume résiduel augmentés", "Distension thoracique"))))
C(Carte("ircr-efr-interp", "208-06", "methodologie", "Restriction parenchymateuse ou extraparenchymateuse", "sort", 3,
    "Classez chaque résultat : restriction parenchymateuse ou neuromusculaire ?",
    ["DLCO effondrée → parenchymateuse"],
    ["DLCO", "Pressions maximales"],
    "Interprétation des EFR",
    "Devant une CPT < 80 % : restriction parenchymateuse (fibrose) si DLCO effondrée, désaturation à l’effort, compliance pulmonaire basse ; restriction extraparenchymateuse (neuromusculaire, pariétale) si DLCO normale ou peu abaissée avec KCO (DLCO/VA) normal ou augmenté, pressions inspiratoires et expiratoires maximales abaissées (neuromusculaire), chute de la CV en décubitus de plus de 20-25 % (paralysie diaphragmatique), hypercapnie précoce.",
    CEP, saisie=tri("Restriction parenchymateuse", "Restriction neuromusculaire",
        a=["DLCO effondrée", "Désaturation au test de marche"],
        b=["Pression inspiratoire maximale abaissée", "CV chutant en décubitus", "KCO normal ou augmenté"])))
C(Carte("ircr-decompensation", "208-07", "signes", "Gravité d’une décompensation d’IRC", "multi", 1,
    "Quels signes témoignent de la gravité d’une décompensation d’IRC ?",
    ["Signes de lutte, troubles de conscience, acidose"],
    ["Encéphalopathie", "pH"],
    "Décompensation",
    "Décompensation : aggravation aiguë de la dyspnée, souvent déclenchée par une infection bronchique, une embolie pulmonaire, un pneumothorax, une insuffisance cardiaque, une sédation. Gravité : signes de lutte (tirage, respiration abdominale paradoxale, FR > 30/min), signes d’épuisement, encéphalopathie hypercapnique (somnolence, confusion, astérixis, céphalées, sueurs), cyanose, signes d’insuffisance cardiaque droite aiguë, instabilité hémodynamique, acidose respiratoire (pH < 7,35 avec PaCO2 élevée). Elle oriente vers la ventilation non invasive.",
    CEP, saisie=multiple("+Respiration abdominale paradoxale", "+Astérixis et somnolence", "+pH inférieur à 7,35 avec hypercapnie", "+Fréquence respiratoire supérieure à 30/min", "Bicarbonates élevés isolés avec pH normal", "Toux productive habituelle")))
C(Carte("ircr-consequences", "208-08", "complications", "Conséquences de l’IRC", "multi", 2,
    "Quelles conséquences l’hypoxémie chronique entraîne-t-elle ?",
    ["Polyglobulie, HTP, cœur pulmonaire, œdèmes"],
    ["EPO", "Vasoconstriction"],
    "Conséquences",
    "L’hypoxémie chronique entraîne : polyglobulie secondaire (sécrétion d’EPO), hypertension pulmonaire par vasoconstriction hypoxique puis remodelage vasculaire, cœur pulmonaire chronique (insuffisance ventriculaire droite), rétention hydrosodée (œdèmes) favorisée par l’hypercapnie et l’hypoxémie, dénutrition et amyotrophie, troubles neuropsychiques. L’IRC évolue vers des épisodes d’insuffisance respiratoire aiguë (décompensations), qui en font la gravité.",
    CEP, saisie=multiple("+Polyglobulie", "+Hypertension pulmonaire", "+Rétention hydrosodée", "+Décompensations aiguës", "Thrombopénie centrale", "Hypotension artérielle pulmonaire")))
C(Carte("ircr-mecanismes", "208-09", "mecanismes", "Mécanismes de l’IRC", "match", 2,
    "Associez chaque cause d’IRC à son mécanisme.",
    ["SLA → pompe ventilatoire"],
    ["Échangeur", "Commande"],
    "Mécanismes physiopathologiques",
    "IRC de l’échangeur pulmonaire : BPCO, fibrose, DDB (hypoxémie, gradient alvéolo-artériel élevé, hypercapnie tardive). IRC de la pompe ventilatoire : maladies neuromusculaires (SLA, myopathies), cage thoracique (cyphoscoliose), obésité (hypoventilation alvéolaire, hypercapnie, gradient alvéolo-artériel normal). Atteinte de la commande centrale : syndrome d’Ondine, lésions du tronc cérébral, sédatifs. Atteinte vasculaire : HTP, maladie thromboembolique chronique (hypoxémie avec hypocapnie).",
    CEP, saisie=appariement(("Fibrose pulmonaire", "Échangeur pulmonaire"), ("Sclérose latérale amyotrophique", "Pompe ventilatoire"), ("Syndrome d’Ondine", "Commande centrale"), ("Maladie thromboembolique chronique", "Vascularisation pulmonaire"))))
C(Carte("ircr-hypoxemie", "208-10", "mecanismes", "Mécanismes d’hypoxémie et d’hypercapnie", "sort", 3,
    "Classez chaque mécanisme : donne-t-il une hypercapnie ?",
    ["Hypoventilation alvéolaire → hypercapnie"],
    ["Gradient", "Ventilation"],
    "Hypoxémie et hypercapnie",
    "Mécanismes d’hypoxémie : hypoventilation alvéolaire (PaO2 + PaCO2 ≈ 120-140 mmHg, gradient normal), inégalités du rapport ventilation-perfusion (effet shunt, le plus fréquent, BPCO), shunt vrai (non corrigé par l’oxygène), trouble de la diffusion (fibrose, à l’effort), baisse de la PiO2 (altitude). L’hypercapnie relève essentiellement de l’hypoventilation alvéolaire globale (pompe, commande, ou épuisement) et de l’augmentation de l’espace mort non compensée ; l’effet shunt et le trouble de diffusion donnent plutôt une hypocapnie par hyperventilation réflexe.",
    CEP, saisie=tri("Hypercapnie", "Hypoxémie sans hypercapnie",
        a=["Hypoventilation alvéolaire globale", "Espace mort non compensé"],
        b=["Shunt vrai", "Trouble de la diffusion", "Effet shunt compensé par hyperventilation"])))
C(Carte("ircr-old", "208-11", "prises-en-charge", "Indications de l’oxygénothérapie de longue durée", "multi", 2,
    "BPCO stable, PaO2 à 57 mmHg : quel élément associé justifie l’OLD ?",
    ["HTP, polyglobulie, cœur pulmonaire, désaturation nocturne"],
    ["55 mmHg", "15 h par jour"],
    "Oxygénothérapie de longue durée",
    "OLD dans la BPCO, à l’état stable, sur deux gaz du sang à au moins 3 semaines d’intervalle, sous traitement optimal : PaO2 ≤ 55 mmHg, ou PaO2 entre 56 et 59 mmHg avec hypertension pulmonaire, polyglobulie (hématocrite > 55 %), signes d’insuffisance cardiaque droite ou désaturations nocturnes non apnéiques. Au moins 15 h par jour (sommeil et effort inclus), débit réglé pour une PaO2 ≥ 60 mmHg sans hypercapnie dangereuse. Seul traitement ayant montré un bénéfice de survie (BPCO). Arrêt du tabac impératif (risque de brûlure).",
    HAS, saisie=multiple("+Hypertension pulmonaire", "+Hématocrite supérieur à 55 %", "+Œdèmes d’insuffisance cardiaque droite", "+Désaturations nocturnes non apnéiques", "Dyspnée stade 2 mMRC isolée", "Toux chronique productive")))
C(Carte("ircr-ald", "208-12", "sante-publique", "Implications médico-sociales de l’IRC", "truefalse", 2,
    "Implications médico-sociales de l’insuffisance respiratoire chronique : vrai ou faux ?",
    ["ALD 14 si IRC grave"],
    ["ALD", "100 %"],
    "Implications médico-sociales",
    "L’insuffisance respiratoire chronique grave est l’ALD 14 (prise en charge à 100 % des soins liés), notamment si PaO2 < 60 mmHg, oxygénothérapie ou ventilation au long cours, VEMS < 50 % de la théorique dans la BPCO. Implications : protocole de soins rédigé par le médecin traitant, prestataire de santé à domicile, réhabilitation respiratoire, aménagement du poste ou reconnaissance de maladie professionnelle (silicose, BPCO de certains métiers), MDPH (handicap), éducation thérapeutique.",
    HAS, saisie=vrai_faux("V L’IRC grave relève de l’ALD 14 | L’IRC grave relève de l’ALD 1", "V Le protocole de soins est rédigé par le médecin traitant | Le protocole de soins est rédigé par le pneumologue", "V Une reconnaissance en maladie professionnelle est parfois possible | Une reconnaissance en maladie professionnelle est impossible", "F L’ALD est réservée aux patients sous ventilation invasive | L’ALD concerne aussi les patients sous oxygène sans ventilation", "F L’oxygénothérapie à domicile reste à la charge du patient | L’oxygénothérapie à domicile est prise en charge")))
C(Carte("ircr-o2-hypercapnie", "208-13", "prises-en-charge", "Oxygénothérapie chez l’hypercapnique", "single", 1,
    "Patient BPCO hypercapnique en décompensation : objectif de SpO2 sous oxygène ?",
    ["88 à 92 %"],
    ["Titration", "Gaz du sang"],
    "Oxygène chez l’hypercapnique",
    "Chez l’hypercapnique, l’oxygène est indispensable et ne doit jamais être refusé, mais titré au débit minimal pour une SpO2 cible de 88 à 92 % (lunettes, faible débit, ou masque Venturi). Un excès d’oxygène aggrave l’hypercapnie (effet Haldane, levée de la vasoconstriction hypoxique, moindre stimulation ventilatoire). Surveillance : SpO2 continue, vigilance (somnolence, astérixis), gaz du sang 30 à 60 min après chaque modification (pH, PaCO2). Acidose respiratoire persistante : ventilation non invasive.",
    CEP, saisie=unique("+88 à 92 %", "94 à 98 %", "Supérieure à 98 %", "80 à 84 %")))
C(Carte("ircr-imagerie", "208-14", "imagerie", "Imagerie de l’IRC", "match", 2,
    "Associez chaque examen d’imagerie à son indication dans l’IRC.",
    ["Scintigraphie V/Q → maladie thromboembolique chronique"],
    ["Scintigraphie", "Scanner"],
    "Indications de l’imagerie",
    "Radiographie de thorax : examen de base (distension, séquelles, déformation thoracique). Scanner thoracique : emphysème et son évaluation, pneumopathie interstitielle (rayon de miel), dilatation des bronches, cancer associé. Scintigraphie de ventilation-perfusion : dépistage de première intention de l’hypertension pulmonaire thromboembolique chronique (une scintigraphie normale l’élimine), complétée par l’angioscanner. Échocardiographie transthoracique : probabilité d’HTP, retentissement droit.",
    CEP, saisie=appariement(("Scintigraphie de ventilation-perfusion", "Maladie thromboembolique chronique"), ("Scanner thoracique haute résolution", "Pneumopathie interstitielle"), ("Échocardiographie transthoracique", "Probabilité d’hypertension pulmonaire"), ("Radiographie de thorax", "Bilan de base de la distension"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "ircr-definition": "edn-208-hypoxemie",
    "ircr-orientation": "edn-208-sibilants",
    "ircr-htp-def": "edn-208-pression",
    "ircr-htp-signes": "edn-208-syncope",
    "ircr-efr": "edn-208-volumes",
    "ircr-efr-interp": "edn-208-rapport",
    "ircr-decompensation": "edn-208-gravite",
    "ircr-consequences": "edn-208-polyglobulie",
    "ircr-mecanismes": "edn-208-pompe",
    "ircr-hypoxemie": "edn-208-hypercapnie",
    "ircr-old": "edn-208-oxygene",
    "ircr-ald": "edn-208-ald",
    "ircr-o2-hypercapnie": "edn-208-surveillance",
    "ircr-imagerie": "edn-208-emphyseme"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("ircr-v-decomp", "208-07", "signes", "Gravité d’une décompensation d’IRC", "single", 6,
    "BPCO, somnolence, astérixis, pH 7,25 et PaCO2 à 70 mmHg : conduite ?",
    ["Ventilation non invasive"],
    ["Hypercapnie", "Acidose", "Masque"],
    "Acidose respiratoire",
    "Décompensation d’insuffisance respiratoire chronique : signes de gravité = signes de lutte, cyanose, troubles de conscience (encéphalopathie hypercapnique, astérixis), acidose respiratoire (pH < 7,35), instabilité hémodynamique. VNI si pH < 7,35 et PaCO2 > 45 mmHg ; intubation si échec, coma ou contre-indication.",
    CEP, saisie=unique("+Ventilation non invasive", "Oxygène à haut débit au masque", "Sédation par benzodiazépine", "Retour à domicile avec corticoïdes")))
C(Carte("ircr-w-def", "208-01", "biologie", "Définition de l’IRC", "single", 6,
    "Insuffisance respiratoire chronique : critère gazométrique de définition ?",
    ["PaO2 < 70 mmHg à l’état stable"],
    ["Hypoxémie", "Repos", "Air ambiant"],
    "Gaz du sang",
    "IRC : incapacité de l’appareil respiratoire à assurer l’hématose, définie par une PaO2 < 70 mmHg en air ambiant, au repos, à l’état stable. IRC grave : PaO2 < 60 mmHg.",
    CEP, saisie=unique("+PaO2 < 70 mmHg à l’état stable", "PaCO2 > 30 mmHg", "SpO2 < 98 %", "pH < 7,35 lors d’une exacerbation aiguë")))
C(Carte("ircr-w-clin", "208-02", "signes", "Orientation clinique de l’IRC", "single", 6,
    "Distension thoracique, sibilants, tabagisme ancien : type d’IRC évoqué ?",
    ["Obstructive"],
    ["BPCO", "Thorax en tonneau", "Expiration prolongée"],
    "Mécanisme ventilatoire",
    "IRC obstructive (BPCO, dilatation des bronches, asthme fixé) : tabagisme, toux, expectoration, distension, sibilants. Restrictive : crépitants (PID), déformation thoracique, maladie neuromusculaire, obésité.",
    CEP, saisie=unique("+Obstructive", "Restrictive parenchymateuse", "Restrictive neuromusculaire", "Vasculaire pulmonaire primitive")))
C(Carte("ircr-w-efr", "208-05", "imagerie", "EFR de l’IRC", "single", 6,
    "Trouble ventilatoire restrictif : critère aux EFR ?",
    ["CPT < 80 % de la théorique"],
    ["Pléthysmographie", "Volumes", "Capacité pulmonaire totale"],
    "Volume statique",
    "TVO : VEMS/CVF < 0,7 (ou < LIN) après bronchodilatateur. TVR : CPT < 80 % de la valeur prédite (ou < LIN), mesurée par pléthysmographie.",
    CEP, saisie=unique("+CPT < 80 % de la théorique", "VEMS/CVF < 0,7", "DEP augmenté", "Volume résiduel augmenté avec distension")))
C(Carte("ircr-w-cons", "208-08", "complications", "Conséquences de l’IRC", "single", 6,
    "Hypoxémie chronique : anomalie de l’hémogramme ?",
    ["Polyglobulie"],
    ["Érythropoïétine", "Hématocrite", "Hyperviscosité"],
    "Réponse médullaire",
    "Conséquences de l’IRC : polyglobulie secondaire (EPO), hypertension pulmonaire et cœur pulmonaire chronique (œdèmes, turgescence jugulaire), rétention hydrosodée, décompensations aiguës.",
    CEP, saisie=unique("+Polyglobulie", "Thrombopénie", "Leucopénie", "Anémie microcytaire ferriprive")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("ircr-s-dec1", "208-07", "signes", "Cœur pulmonaire aigu", "single", 5,
    "BPCO décompensée : signes d’insuffisance cardiaque droite aiguë ?",
    ["Turgescence jugulaire, œdèmes"],
    ["Reflux", "Foie", "Ventricule"],
    "Gravité",
    "Gravité d’une décompensation d’IRC : aggravation aiguë de la dyspnée, signes de lutte, troubles de conscience, signes d’insuffisance cardiaque droite aiguë (turgescence jugulaire, reflux hépatojugulaire, œdèmes), acidose respiratoire (PaCO2 > 45 mmHg, pH < 7,35) ; souvent déclenchée par une infection bronchique.",
    CEP, saisie=unique("+Turgescence jugulaire, œdèmes", "Crépitants bilatéraux", "Souffle d’insuffisance aortique", "Pouls bondissant")))
C(Carte("ircr-s-dec2", "208-07", "etiologies", "Déclencheur", "single", 5,
    "Décompensation de BPCO : facteur déclenchant le plus fréquent ?",
    ["Infection bronchique"],
    ["Virus", "Expectoration", "Hiver"],
    "Cause",
    "La décompensation d’une IRC est souvent déclenchée par une infection bronchique ; autres causes : pneumothorax, embolie pulmonaire, insuffisance cardiaque, sédatifs, oxygénothérapie mal adaptée.",
    CEP, saisie=unique("+Infection bronchique", "Hyperthyroïdie", "Anémie ferriprive d’installation lente", "Hypokaliémie")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("ircr-q-cl1", "208-02", "signes", "IRC restrictive : signe", "single", 5,
    "Insuffisance respiratoire restrictive neuromusculaire : signe clinique évocateur ?",
    ["Respiration paradoxale abdominale"],
    ["Diaphragme", "Décubitus", "Muscles"],
    "Signe",
    "Orientation : IRC obstructive (BPCO, de loin la plus fréquente ; asthme sévère vieilli ; dilatation des bronches) : tabagisme, distension, sibilants ; IRC restrictive : déformation thoracique, maladie neuromusculaire (respiration paradoxale abdominale, orthopnée), obésité, fibrose (crépitants, hippocratisme).",
    CEP, saisie=unique("+Respiration paradoxale abdominale", "Sibilants diffus", "Distension thoracique", "Expiration prolongée avec freinage labial")))
C(Carte("ircr-q-cl2", "208-02", "signes", "Fibrose : crépitants", "single", 5,
    "Crépitants secs des bases, hippocratisme digital : type d’IRC ?",
    ["Restrictive parenchymateuse"],
    ["Velcro", "Fibrose", "Interstitiel"],
    "Orientation",
    "Crépitants secs « velcro » des bases et hippocratisme digital orientent vers une fibrose pulmonaire, cause d’insuffisance respiratoire restrictive parenchymateuse.",
    CEP, saisie=unique("+Restrictive parenchymateuse", "Obstructive bronchique", "Restrictive pariétale", "Neuromusculaire par atteinte diaphragmatique")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("ircr-g-def1", "208-01", "seuils", "IRC : définition gazométrique", "single", 5,
    "Insuffisance respiratoire chronique : conditions de mesure de la gazométrie définissante ?",
    ["État stable, air ambiant, repos"],
    ["Mesure", "PaO2"],
    "Conditions",
    "L’IRC se définit par une PaO2 < 70 mmHg mesurée à distance d’une exacerbation (état stable), au repos, en air ambiant ; IRC grave si PaO2 < 60 mmHg.",
    HAS, saisie=unique("+État stable, air ambiant, repos", "Pendant une exacerbation sévère aiguë", "Sous oxygène 2 L/min", "Après un effort de marche")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("ircr-f-efr1", "208-05", "methodologie", "IRC : test de marche", "single", 5,
    "Insuffisance respiratoire chronique : test évaluant la tolérance à l’effort et la désaturation ?",
    ["Test de marche de 6 minutes"],
    ["Distance", "SpO2"],
    "Exploration",
    "Explorations de l’IRC : spirométrie (obstructif : VEMS/CVF < 0,7, non réversible dans la BPCO), pléthysmographie (restrictif : CPT < 80 % de la valeur prédite), DLCO, gazométrie, test de marche de 6 minutes (distance, désaturation).",
    CEP, saisie=unique("+Test de marche de 6 minutes", "Test d’hyperventilation", "Polysomnographie", "Épreuve d’effort cardiologique")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("ircr-b-htp1", "208-03", "maladies", "Définition de l’HTP", "single", 4,
    "Hypertension pulmonaire : seuil au cathétérisme droit (ESC 2022) ?",
    ["PAPm > 20 mmHg"],
    ["Repos", "Cathétérisme"],
    "Seuil",
    "L’HTP se définit au cathétérisme cardiaque droit par une PAPm > 20 mmHg au repos (ESC/ERS 2022). HTP précapillaire si PAPO ≤ 15 mmHg et RVP > 2 UW. La catégorie d’HTP d’effort est réintroduite. L’échocardiographie ne fait qu’estimer une probabilité.",
    ESC, saisie=unique("+PAPm > 20 mmHg", "PAPm > 25 mmHg", "PAPs > 35 mmHg à l’échographie", "PAPm > 40 mmHg")))
C(Carte("ircr-b-htp2", "208-03", "maladies", "HTP précapillaire", "single", 5,
    "HTP précapillaire : pression d’occlusion ?",
    ["PAPO ≤ 15 mmHg"],
    ["Postcapillaire", "Résistances"],
    "Critère",
    "HTP précapillaire : PAPO ≤ 15 mmHg avec RVP > 2 UW ; postcapillaire si PAPO > 15 mmHg (cardiopathie gauche).",
    ESC, saisie=unique("+PAPO ≤ 15 mmHg", "PAPO > 15 mmHg", "PAPO > 25 mmHg", "PAPO ≤ 5 mmHg")))
C(Carte("ircr-b-htp3", "208-03", "imagerie", "Échographie et HTP", "single", 4,
    "Échocardiographie dans l’HTP : rôle ?",
    ["Estimer une probabilité"],
    ["Vitesse d’IT", "Dépistage"],
    "Rôle",
    "L’échocardiographie estime une probabilité d’HTP (vitesse de l’insuffisance tricuspide, signes indirects) ; le diagnostic reste posé par le cathétérisme cardiaque droit.",
    ESC, saisie=unique("+Estimer une probabilité", "Poser le diagnostic", "Mesurer la PAPO", "Classer l’HTP")))
C(Carte("ircr-b-cs1", "208-08", "complications", "Conséquences de l’hypoxémie chronique", "multiple", 4,
    "Conséquences de l’hypoxémie chronique ?",
    ["Polyglobulie", "Hypertension pulmonaire", "Insuffisance ventriculaire droite"],
    ["Érythropoïétine", "Vasoconstriction"],
    "Conséquences",
    "L’hypoxémie chronique entraîne polyglobulie (érythropoïétine), vasoconstriction hypoxique et remodelage vasculaire (HTP), insuffisance ventriculaire droite ; la rétention hydrosodée est favorisée par l’hypercapnie ; troubles neuropsychiques ; l’IRC évolue par épisodes d’insuffisance respiratoire aiguë.",
    CEP, saisie=multiple("+Polyglobulie", "+Hypertension pulmonaire", "+Insuffisance ventriculaire droite", "Thrombopénie", "Hypercalcémie")))
C(Carte("ircr-b-cs2", "208-08", "complications", "Œdèmes de l’IRC", "single", 5,
    "Insuffisance respiratoire chronique : facteur de rétention hydrosodée ?",
    ["Hypercapnie"],
    ["Œdèmes", "Rein"],
    "Mécanisme",
    "La rétention hydrosodée de l’insuffisance respiratoire chronique est favorisée par l’hypercapnie et l’insuffisance ventriculaire droite.",
    CEP, saisie=unique("+Hypercapnie", "Hypocapnie", "Hyperkaliémie", "Hypoglycémie")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("ircr-r-o2h1", "208-13", "prises-en-charge", "Oxygène chez l’hypercapnique", "truefalse", 5,
    "Oxygénothérapie du BPCO hypercapnique : vrai ou faux ?",
    ["Évaluer"],
    ["Titration", "Gaz du sang"],
    "Principes",
    "Oxygène indispensable mais titré au débit minimal pour une SpO2 cible de 88 à 92 % ; gaz du sang 30 à 60 min après chaque modification ; un excès d’oxygène aggrave l’hypercapnie (levée de la vasoconstriction hypoxique, effet Haldane, moindre stimulation ventilatoire) ; acidose respiratoire persistante : ventilation non invasive.",
    CEP, saisie=vrai_faux("V SpO2 cible de 88 à 92 % | SpO2 cible de 98 à 100 %", "V Gaz du sang 30 à 60 min après chaque modification | Gaz du sang à 24 h seulement", "V Acidose persistante : VNI | Acidose persistante : augmenter l’oxygène", "V Excès d’oxygène : hypercapnie aggravée | Excès d’oxygène : hypercapnie corrigée")))
C(Carte("ircr-r-o2h2", "208-13", "mecanismes", "Hypercapnie induite par l’oxygène", "multiple", 5,
    "Excès d’oxygène chez l’hypercapnique : mécanismes ?",
    ["Levée de la vasoconstriction hypoxique", "Effet Haldane", "Moindre stimulation ventilatoire"],
    ["Rapport V/Q", "CO2"],
    "Mécanismes",
    "Levée de la vasoconstriction hypoxique (aggravation des inégalités ventilation/perfusion), effet Haldane (moindre fixation du CO2 sur l’hémoglobine oxygénée), moindre stimulation ventilatoire.",
    CEP, saisie=multiple("+Levée de la vasoconstriction hypoxique", "+Effet Haldane", "+Moindre stimulation ventilatoire", "Bronchospasme", "Hyperventilation réflexe")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("ircr-t-htp1", "208-04", "signes", "Évoquer une HTP", "multiple", 4,
    "Hypertension pulmonaire : signes évocateurs ?",
    ["Dyspnée d’effort", "Douleurs thoraciques d’effort", "Syncope d’effort", "Souffle d’insuffisance tricuspide"],
    ["Retard", "Peu spécifiques"],
    "Diagnostic",
    "Symptômes peu spécifiques, d’où un retard diagnostique fréquent : dyspnée d’effort (symptôme principal), asthénie, douleurs thoraciques d’effort (angor fonctionnel), syncope d’effort, signes d’insuffisance cardiaque droite ; éclat de B2 au foyer pulmonaire, souffle d’insuffisance tricuspide.",
    ESC, saisie=multiple("+Dyspnée d’effort", "+Douleurs thoraciques d’effort", "+Syncope d’effort", "+Souffle d’insuffisance tricuspide", "Crépitants bilatéraux", "Hippocratisme digital")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("ircr-o-old1", "208-11", "seuils", "Oxygénothérapie de longue durée : indications", "unique", 4,
    "BPCO : PaO2 indiquant l’OLD sans autre critère ?",
    ["≤ 55 mmHg"],
    ["État stable", "Gaz du sang"],
    "Indication",
    "OLD si PaO2 ≤ 55 mmHg, ou entre 56 et 59 mmHg avec polyglobulie, HTAP, insuffisance cardiaque droite ou désaturations nocturnes, à l’état stable sous traitement optimal, sur deux gaz du sang à au moins 3 semaines d’intervalle. Seul traitement ayant montré un bénéfice de survie (≥ 15 h/j).",
    CEP, saisie=unique("+≤ 55 mmHg", "≤ 75 mmHg", "≤ 85 mmHg", "≤ 35 mmHg")))
C(Carte("ircr-o-old2", "208-11", "prises-en-charge", "OLD : modalités", "multiple", 4,
    "Oxygénothérapie de longue durée : modalités ?",
    ["Au moins 15 heures par jour", "PaO2 cible ≥ 60 mmHg", "Arrêt du tabac impératif"],
    ["Survie", "Débit"],
    "Modalités",
    "OLD : au moins 15 h/j, débit réglé pour une PaO2 ≥ 60 mmHg sans hypercapnie dangereuse ; arrêt du tabac impératif (risque de brûlures) ; seul traitement ayant montré un bénéfice de survie dans la BPCO hypoxémique.",
    CEP, saisie=multiple("+Au moins 15 heures par jour", "+PaO2 cible ≥ 60 mmHg", "+Arrêt du tabac impératif", "Limitée à l’effort", "Débit maximal la nuit")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("ircr-i-mec1", "208-09", "mecanismes", "IRC : mécanismes", "match", 5,
    "Mécanisme d’IRC et indice : appariez.",
    ["Appariement"],
    ["Gaz du sang", "Pompe"],
    "Mécanismes",
    "Atteinte de l’échangeur (BPCO, fibrose) : hypoxémie avec hypocapnie, gradient alvéolo-artériel élevé, hypercapnie tardive. Pompe ventilatoire (cage thoracique, myopathies, SLA) ou commande centrale (lésions du tronc cérébral) : hypoventilation alvéolaire, hypercapnie, gradient normal. Vascularisation pulmonaire (HTP, maladie thromboembolique) : hypoxémie, hypocapnie.",
    CEP, saisie=appariement(("Échangeur", "Gradient alvéolo-artériel élevé"), ("Pompe ventilatoire", "Hypercapnie avec gradient normal"), ("Commande centrale", "Lésion du tronc cérébral"), ("Vascularisation pulmonaire", "Hypertension pulmonaire"))))
C(Carte("ircr-i-hyp1", "208-10", "mecanismes", "Hypoxémie : mécanismes", "match", 5,
    "Mécanisme d’hypoxémie et indice : appariez.",
    ["Appariement"],
    ["PaO2", "PaCO2"],
    "Hypoxémie",
    "Hypoventilation alvéolaire : hypercapnie, gradient normal (PaO2 + PaCO2 ≈ 120-140 mmHg). Inégalités du rapport ventilation-perfusion : le plus fréquent, corrigé par l’oxygène. Shunt : non corrigé par l’oxygène. Baisse de la PiO2 : altitude. Trouble de diffusion : à l’effort.",
    CEP, saisie=appariement(("Hypoventilation alvéolaire", "Gradient normal"), ("Effet shunt", "Mécanisme le plus fréquent"), ("Shunt vrai", "Non corrigé par l’oxygène"), ("Altitude", "Baisse de la PiO2"))))
C(Carte("ircr-i-ald1", "208-12", "sante-publique", "IRC : ALD", "multiple", 4,
    "IRC grave : implications médico-sociales ?",
    ["ALD", "Oxygénothérapie par prestataire à domicile", "Réhabilitation respiratoire", "Maladie professionnelle possible"],
    ["VEMS", "PaO2"],
    "Médico-social",
    "IRC grave : ALD (critères : VEMS < 50 % de la théorique dans la BPCO, PaO2 < 60 mmHg, oxygénothérapie ou ventilation au long cours) ; oxygène et ventilation fournis par un prestataire de santé à domicile ; réhabilitation respiratoire ; reconnaissance en maladie professionnelle (BPCO de certains métiers : mineurs, BTP).",
    HAS, saisie=multiple("+ALD", "+Oxygénothérapie par prestataire à domicile", "+Réhabilitation respiratoire", "+Maladie professionnelle possible", "APA quel que soit l’âge", "Arrêt définitif de l’activité")))
C(Carte("ircr-i-ald2", "208-12", "seuils", "BPCO : critère d’ALD", "unique", 4,
    "BPCO : seuil de VEMS pour l’ALD ?",
    ["Moins de 50 % de la théorique"],
    ["Insuffisance respiratoire", "Spirométrie"],
    "ALD",
    "Critères d’ALD de l’insuffisance respiratoire chronique grave : VEMS < 50 % de la théorique dans la BPCO, ou PaO2 < 60 mmHg, ou oxygénothérapie ou ventilation au long cours.",
    HAS, saisie=unique("+Moins de 50 % de la théorique", "Moins de 80 % de la théorique", "Moins de 30 % de la théorique", "Moins de 70 % de la théorique")))
C(Carte("ircr-i-efr1", "208-06", "imagerie", "Restriction : origine", "match", 5,
    "Indice et origine d’une restriction : appariez.",
    ["Appariement"],
    ["CPT", "Restrictif"],
    "EFR",
    "Devant une CPT < 80 % : origine parenchymateuse (fibrose) si compliance pulmonaire basse et DLCO basse ; origine neuromusculaire si chute de la CV en décubitus de plus de 20-25 % (paralysie diaphragmatique) et pressions maximales basses, avec hypercapnie précoce ; origine pariétale (cyphoscoliose, obésité).",
    CEP, saisie=appariement(("Chute de la CV en décubitus", "Paralysie diaphragmatique"), ("Compliance basse", "Fibrose pulmonaire"), ("Cyphoscoliose", "Restriction pariétale"))))
C(Carte("ircr-i-efr2", "208-06", "seuils", "Diaphragme : CV couchée", "unique", 5,
    "Suspicion de paralysie diaphragmatique : signe aux EFR ?",
    ["Chute de la CV en décubitus"],
    ["Orthopnée", "Neuromusculaire"],
    "Diaphragme",
    "Une chute de la capacité vitale en décubitus de plus de 20-25 % oriente vers une paralysie diaphragmatique ; les maladies neuromusculaires donnent une hypercapnie précoce.",
    CEP, saisie=unique("+Chute de la CV en décubitus", "DLCO effondrée", "Rapport VEMS/CV abaissé", "Hausse du volume résiduel")))
C(Carte("ircr-i-img1", "208-14", "imagerie", "IRC : imagerie", "match", 5,
    "Question et examen : appariez.",
    ["Appariement"],
    ["Imagerie", "Bilan"],
    "Indications",
    "Scanner thoracique : emphysème, rayon de miel (fibrose), dilatation des bronches, cancer associé. Scintigraphie de ventilation-perfusion : HTP thromboembolique chronique (une scintigraphie normale l’élimine), complétée par l’angioscanner. Échographie cardiaque : retentissement droit.",
    CEP, saisie=appariement(("Rayon de miel", "Scanner thoracique"), ("Maladie thromboembolique chronique", "Scintigraphie ventilation-perfusion"), ("Retentissement droit", "Échocardiographie"))))
C(Carte("ircr-i-img2", "208-14", "imagerie", "HTP thromboembolique", "unique", 5,
    "HTP : examen qui élimine une cause thromboembolique s’il est normal ?",
    ["Scintigraphie ventilation-perfusion"],
    ["Angioscanner", "Chronique"],
    "Dépistage",
    "La scintigraphie de ventilation-perfusion est l’examen de dépistage de l’HTP thromboembolique chronique : normale, elle l’élimine ; anormale, elle est complétée par l’angioscanner et l’angiographie.",
    CEP, saisie=unique("+Scintigraphie ventilation-perfusion", "Radiographie thoracique", "Échographie des membres inférieurs", "Dosage des D-dimères plasmatiques répété")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("ircr-c-dec1", "208-07", "signes", "Gravité d’une décompensation d’IRC", "multiple", 3,
    "Décompensation d’insuffisance respiratoire chronique : signes de gravité ?",
    ["Encéphalopathie hypercapnique", "Insuffisance cardiaque droite aiguë", "Acidose respiratoire"],
    ["Hypercapnie", "Réanimation"],
    "Gravité",
    "Aggravation aiguë de la dyspnée avec signes de lutte, encéphalopathie hypercapnique (PaCO2 > 45 mmHg avec acidose), signes d’insuffisance cardiaque droite aiguë, instabilité hémodynamique ; chercher le facteur déclenchant (infection, embolie pulmonaire, pneumothorax, sédatifs).",
    CEP, saisie=multiple("+Encéphalopathie hypercapnique", "+Insuffisance cardiaque droite aiguë", "+Acidose respiratoire", "Toux sèche isolée", "Expectoration claire")))
C(Carte("ircr-c-dec2", "208-07", "etiologies", "Facteurs de décompensation", "multiple", 3,
    "Décompensation d’IRC : facteurs déclenchants à rechercher ?",
    ["Infection bronchique", "Embolie pulmonaire", "Sédatifs"],
    ["Cause", "Aggravation"],
    "Causes",
    "Infection bronchique, embolie pulmonaire, pneumothorax, insuffisance cardiaque gauche, prise de sédatifs ou oxygénothérapie excessive, chirurgie abdominale ou thoracique.",
    CEP, saisie=multiple("+Infection bronchique", "+Embolie pulmonaire", "+Sédatifs", "Anémie ferriprive ancienne", "Hypothyroïdie connue équilibrée")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("ircr-p-ori1", "208-02", "signes", "IRC obstructive ou restrictive", "match", 3,
    "Signe clinique et orientation : appariez.",
    ["Appariement"],
    ["Insuffisance respiratoire", "Orientation"],
    "Orientation",
    "Crépitants secs « velcro » des bases et hippocratisme digital : fibrose pulmonaire (restrictive). Distension thoracique, expiration prolongée, sibilants : BPCO (obstructive, de loin la plus fréquente), asthme sévère vieilli. Déformation thoracique : cyphoscoliose (restrictive pariétale).",
    CEP, saisie=appariement(("Crépitants velcro et hippocratisme", "Fibrose pulmonaire"), ("Distension et expiration prolongée", "BPCO"), ("Cyphoscoliose sévère", "Restriction pariétale"))))
C(Carte("ircr-p-ori2", "208-02", "maladies", "Cause d’IRC obstructive", "unique", 3,
    "Insuffisance respiratoire chronique obstructive : cause la plus fréquente ?",
    ["BPCO"],
    ["Insuffisance respiratoire", "Tabac"],
    "Épidémiologie",
    "La BPCO est de loin la cause la plus fréquente d’insuffisance respiratoire chronique obstructive, devant l’asthme sévère vieilli et la dilatation des bronches.",
    HAS, saisie=unique("+BPCO", "Mucoviscidose", "Dilatation des bronches", "Bronchiolite oblitérante")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("ircr-q2-efr1", "208-05", "seuils", "Obstruction ou restriction", "match", 3,
    "Résultat des EFR et trouble : appariez.",
    ["Appariement"],
    ["Poumon", "Volumes"],
    "EFR",
    "Trouble ventilatoire obstructif : VEMS/CVF < 0,70 (non réversible dans la BPCO). Restrictif : CPT < 80 % de la valeur prédite (une CVF basse seule ne suffit pas). DLCO basse : altération des échanges gazeux. Gaz du sang artériels, test de marche (désaturation d’effort).",
    CEP, saisie=appariement(("VEMS/CVF < 0,70", "Obstruction"), ("CPT < 80 % de la prédite", "Restriction"), ("DLCO abaissée", "Échanges gazeux altérés"))))

# --- couverture 2026-12 (vague 26) ---
C(Carte("ircr-r2-def1", "208-01", "seuils", "Insuffisance respiratoire chronique", "match", 3,
    "Associer chaque seuil de PaO2 à sa signification.",
    ["Appariement"],
    ["Gaz du sang", "État stable"],
    "Seuils",
    "IRC : incapacité de l’appareil respiratoire à assurer des échanges gazeux normaux, avec PaO2 < 70 mmHg mesurée à distance d’une exacerbation ; IRC grave en dessous de 60 mmHg ; l’oxygénothérapie de longue durée se discute à 55 mmHg (ou 56-59 avec complications). Hypercapnique si PaCO2 > 45 mmHg.",
    CEP, saisie=appariement(("< 70 mmHg", "Définition de l’IRC"), ("< 60 mmHg", "IRC grave"), ("≤ 55 mmHg", "Oxygénothérapie de longue durée"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("ircr-u2-htp1", "208-03", "seuils", "Définition de l’hypertension pulmonaire", "truefalse", 3,
    "Hypertension pulmonaire (ESC 2022) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cathétérisme", "Pression"],
    "Définition",
    "L’hypertension pulmonaire se définit au cathétérisme cardiaque droit par une PAPm > 20 mmHg au repos (ESC/ERS 2022 ; ancien seuil ≥ 25 mmHg : divergence de sources, préciser la référence en cas de question). Précapillaire : PAPO ≤ 15 mmHg et RVP > 2 UW. La catégorie d’HTP d’effort est réintroduite. L’échographie (vitesse de l’insuffisance tricuspide) estime la probabilité, mais le diagnostic reste posé par le cathétérisme cardiaque droit.",
    ESC, saisie=vrai_faux("V PAPm > 20 mmHg au repos | PAPm > 30 mmHg au repos", "V Diagnostic par cathétérisme droit | Diagnostic par échographie transthoracique", "V Précapillaire si PAPO ≤ 15 mmHg | Précapillaire si PAPO > 15 mmHg")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("ircr-z2-gaz1", "208-07", "seuils", "Gazométrie d’une décompensation d’IRC", "unique", 2,
    "Décompensation hypercapnique : critère gazométrique de gravité ?",
    ["Acidose avec pH < 7,35"],
    ["Respiration", "Gaz"],
    "Gazométrie",
    "Gravité d’une décompensation d’IRC : signes de lutte, encéphalopathie, instabilité hémodynamique, PaCO2 > 45 mmHg avec acidose (pH < 7,35) : ventilation non invasive, intubation si échec ; chercher le facteur déclenchant.",
    CEP, saisie=unique("+Acidose avec pH < 7,35", "pH à 7,45", "Hypocapnie isolée", "Bicarbonates plasmatiques strictement normaux")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("ircr-b3-def1", "208-01", "seuils", "Insuffisance respiratoire hypercapnique", "unique", 2,
    "Insuffisance respiratoire chronique hypercapnique : seuil de PaCO2 ?",
    ["> 45 mmHg"],
    ["Gazométrie", "Chronique"],
    "Hypercapnie",
    "Insuffisance respiratoire chronique : incapacité de l’appareil respiratoire à assurer des échanges gazeux normaux, PaO2 < 70 mmHg à l’état stable, en air ambiant ; hypercapnique si PaCO2 > 45 mmHg ; oxygénothérapie de longue durée si PaO2 ≤ 55 mmHg, ou 56-59 avec complications.",
    CEP, saisie=unique("+> 45 mmHg", "> 30 mmHg", "> 60 mmHg", "> 80 mmHg en air ambiant")))
C(Carte("ircr-b3-oxy1", "208-01", "seuils", "OLD : seuil", "unique", 2,
    "Oxygénothérapie de longue durée : seuil de PaO2 sans complication ?",
    ["≤ 55 mmHg"],
    ["Oxygène", "Gazométrie"],
    "Indication",
    "Oxygénothérapie de longue durée : PaO2 ≤ 55 mmHg à l’état stable, ou 56-59 mmHg avec complications (polyglobulie, HTAP, signes d’insuffisance cardiaque droite, désaturations nocturnes).",
    HAS, saisie=unique("+≤ 55 mmHg", "≤ 70 mmHg", "≤ 40 mmHg", "≤ 65 mmHg à l’effort")))
C(Carte("ircr-b3-rest1", "208-02", "etiologies", "IRC restrictive : causes", "multiple", 2,
    "Insuffisance respiratoire chronique restrictive : causes ?",
    ["Cyphoscoliose", "Maladie neuromusculaire", "Séquelles de tuberculose"],
    ["Restriction", "Chronique"],
    "Causes",
    "IRC obstructive : BPCO, asthme sévère vieilli, dilatation des bronches. IRC restrictive : parenchymateuse (fibrose), pariétale (déformation thoracique, cyphoscoliose, séquelles de tuberculose), neuromusculaire (toux inefficace, respiration paradoxale), obésité.",
    CEP, saisie=multiple("+Cyphoscoliose", "+Maladie neuromusculaire", "+Séquelles de tuberculose", "Asthme sévère vieilli", "BPCO")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("ircr-c3-gds1", "208-05", "biologie", "IRC : gaz du sang", "unique", 2,
    "Insuffisance respiratoire chronique : critère gazométrique ?",
    ["PaO2 < 70 mmHg à l’état stable"],
    ["Gaz du sang", "Hypoxémie"],
    "Critère",
    "Explorations de l’IRC : EFR (spirométrie : VEMS/CVF < 0,7 non réversible dans la BPCO ; restrictif : CPT < 80 % mesurée par pléthysmographie, une CVF basse seule ne suffit pas), gaz du sang artériels (insuffisance respiratoire chronique si PaO2 < 70 mmHg à l’état stable), test de marche de 6 minutes (désaturation d’effort).",
    CEP, saisie=unique("+PaO2 < 70 mmHg à l’état stable", "PaCO2 < 35 mmHg isolée", "PaO2 < 90 mmHg en crise", "SpO2 < 98 % au repos en air ambiant mesurée au doigt")))
C(Carte("ircr-c3-cvf1", "208-05", "biologie", "Restriction : diagnostic", "vrai_faux", 3,
    "Trouble ventilatoire restrictif : vrai ou faux ?",
    ["Vrai/Faux"],
    ["EFR", "Volume"],
    "Diagnostic",
    "Trouble ventilatoire restrictif : CPT < 80 % de la théorique, mesurée par pléthysmographie ; une CVF basse seule ne suffit pas (elle peut traduire une distension) ; trouble obstructif : VEMS/CVF < 0,7, non réversible dans la BPCO.",
    CEP, saisie=vrai_faux("V Défini par la CPT | Défini par une CVF basse", "V Mesure par pléthysmographie | Mesure par débitmètre de pointe", "F Rapport VEMS/CVF < 0,7 | Rapport VEMS/CVF normal ou augmenté")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("ircr-f3-o2", "208-07", "prises-en-charge", "Décompensation hypercapnique : oxygène", "unique", 2,
    "BPCO décompensée hypercapnique : cible de SpO2 ?",
    ["88 à 92 %"],
    ["BPCO", "Oxygène"],
    "Cible",
    "Décompensation d’insuffisance respiratoire chronique : signes de gravité (signes de lutte, encéphalopathie hypercapnique : somnolence, astérixis ; cœur pulmonaire aigu ; acidose respiratoire pH < 7,35) ; facteur déclenchant (infection bronchique le plus souvent) ; oxygénothérapie titrée (SpO2 88-92 % pour éviter l’aggravation de l’hypercapnie), bronchodilatateurs, VNI si acidose hypercapnique.",
    CEP, saisie=unique("+88 à 92 %", "98 à 100 %", "75 à 80 %", "Supérieure à 95 % à tout prix")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("ircr-g3-oxy1", "208-01", "prises-en-charge", "Oxygénothérapie de longue durée : modalités", "truefalse", 2,
    "Oxygénothérapie de longue durée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Poumon", "Oxygène"],
    "OLD",
    "Oxygénothérapie de longue durée (IRC) : indiquée si PaO2 ≤ 55 mmHg, ou 56-59 mmHg avec polyglobulie, hypertension pulmonaire ou désaturations nocturnes ; au moins 15 h/24 h ; arrêt du tabac impératif (risque de brûlure) ; bénéfice sur la survie démontré dans la BPCO.",
    CEP, saisie=vrai_faux("V Au moins 15 heures par jour | Seulement pendant l’effort", "V Arrêt du tabac indispensable | Tabac compatible sans risque", "F Indiquée dès PaO2 à 70 mmHg | Indiquée si PaO2 ≤ 55 mmHg")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("ircr-i3-orient1", "208-02", "maladies", "IRC obstructive ou restrictive", "match", 2,
    "Associer chaque indice clinique à l’insuffisance respiratoire chronique",
    ["Appariement"],
    ["Poumon", "Chronique"],
    "Orientation",
    "IRC obstructive : BPCO de loin la plus fréquente (tabagisme, sibilants, distension), asthme fixé (asthme sévère vieilli), dilatations des bronches ; IRC restrictive : fibrose pulmonaire (crépitants, hippocratisme digital), déformation thoracique, maladie neuromusculaire (toux inefficace), obésité.",
    CEP, saisie=appariement(("Hippocratisme et crépitants", "Fibrose pulmonaire"), ("Tabagisme et sibilants", "BPCO"), ("Cyphoscoliose", "Restriction pariétale"), ("Toux inefficace", "Maladie neuromusculaire"))))

# --- couverture 2026-12 (vague 44) ---
C(Carte("ircr-l3-dec1", "208-07", "signes", "IRC décompensée : gravité", "multiple", 2,
    "IRC décompensée : quels éléments font craindre la gravité ?",
    ["Acidose respiratoire", "Astérixis", "Insuffisance cardiaque droite aiguë"],
    ["Poumon", "Hypercapnie"],
    "Gravité",
    "Gravité d’une décompensation d’IRC : aggravation aiguë de la dyspnée avec signes de lutte, cyanose, troubles de conscience (encéphalopathie hypercapnique, astérixis), PaCO2 > 45 mmHg avec acidose (pH < 7,35), signes d’insuffisance cardiaque droite aiguë, instabilité hémodynamique ; SpO2 88-92 % pour éviter l’aggravation de l’hypercapnie ; ventilation non invasive, intubation si échec ; chercher le facteur déclenchant.",
    CEP, saisie=multiple("+Acidose respiratoire", "+Astérixis", "+Insuffisance cardiaque droite aiguë", "SpO2 à 90 % sous 1 L/min", "Expectoration claire habituelle")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("ircr-o3-dec1", "208-07", "complications", "Décompensation d’IRC : gravité", "multiple", 2,
    "BPCO décompensée : signes cliniques et gazométriques de gravité ?",
    ["Respiration abdominale paradoxale", "Astérixis", "pH < 7,35 avec hypercapnie", "Troubles de conscience"],
    ["Poumon", "Gaz du sang"],
    "Gravité",
    "Gravité d’une décompensation d’IRC : aggravation aiguë de la dyspnée avec signes de lutte, respiration abdominale paradoxale, signes d’hypercapnie (céphalées, sueurs, astérixis, troubles de conscience), acidose respiratoire (pH < 7,35 avec PaCO2 > 45 mmHg), instabilité hémodynamique ; oxygène titré SpO2 88-92 % pour éviter l’aggravation de l’hypercapnie, VNI si acidose, intubation si échec ; chercher le facteur déclenchant.",
    CEP, saisie=multiple("+Respiration abdominale paradoxale", "+Astérixis", "+pH < 7,35 avec hypercapnie", "+Troubles de conscience", "SpO2 à 91 % sous 1 L/min", "Expectoration habituelle inchangée")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-208-01", "208-04", "signes", "Hypertension pulmonaire", "unique", 7,
    "Hypertension pulmonaire : quelle pulsation palper sous l’appendice xiphoïde ?",
    ["Signe de Harzer"],
    ["Ventricule droit dilaté", "Inspiration profonde"],
    "Sémiologie",
    "Reflux hépatojugulaire et turgescence l’accompagnent.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+Signe de Harzer", "Choc de Bard", "Signe de Carvallo", "Pouls paradoxal")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-208-02", "208-05", "biologie", "Insuffisance respiratoire", "unique", 7,
    "DLCO basse et spirométrie normale : quel compartiment est malade ?",
    ["Vasculaire"],
    ["Hypertension pulmonaire", "Embolies chroniques"],
    "Biologie",
    "Emphysème : DLCO basse avec obstruction.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+Vasculaire", "Bronchique", "Pariétal", "Laryngé")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-208-03", "208-03", "maladies", "HTP", "unique", 7,
    "HTP : quel groupe est lié aux cardiopathies gauches ?",
    ["Groupe 2"],
    ["Le plus fréquent", "PAPO > 15 mmHg"],
    "Diagnostic",
    "Groupe 4 : thromboembolique.",
    ("ESC/ERS 2022 · Humbert M et al. Guidelines for the diagnosis and treatment of pulmonary hypertension. Eur Heart J 2022;43:3618-731", "https://doi.org/10.1093/eurheartj/ehac237"), saisie=unique("+Groupe 2", "Groupe 1", "Groupe 3", "Groupe 4")))
C(Carte("v70-208-04", "208-08", "medicaments", "Insuffisance respiratoire", "unique", 7,
    "Oxygène au long cours : combien d’heures par jour au minimum ?",
    ["15 heures"],
    ["Améliore la survie", "Sommeil inclus"],
    "Durée",
    "PaO2 ≤ 55 mmHg à deux reprises.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+15 heures", "10 heures", "6 heures", "8 heures")))
C(Carte("v70-208-05", "208-10", "mecanismes", "Hypoxémie", "unique", 7,
    "Oxygène pur sans correction de la SpO2 : quel mécanisme ?",
    ["Shunt vrai"],
    ["SDRA, atélectasie", "PEP"],
    "Repère",
    "Effet shunt : corrigé.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+Shunt vrai", "Effet shunt", "Hypoventilation", "Altitude")))
C(Carte("v70-208-06", "208-11", "sante-publique", "Oxygénothérapie", "unique", 7,
    "Oxygénothérapie de longue durée : combien de gaz du sang pour la prescrire ?",
    ["2, à 3 semaines d’écart"],
    ["État stable", "Trois mois après une poussée selon les textes"],
    "Repère",
    "Seuil : 55 mmHg.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+2, à 3 semaines d’écart", "1, en exacerbation", "5, le même jour", "Aucun")))
C(Carte("v70-208-07", "208-13", "mecanismes", "Oxygénothérapie", "unique", 7,
    "BPCO sous oxygène fort : quel mécanisme élève surtout la PaCO2 ?",
    ["Inégalité ventilation-perfusion"],
    ["Vasoconstriction hypoxique levée", "Effet Haldane"],
    "Repère",
    "Baisse de la commande : mineure.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+Inégalité ventilation-perfusion", "Fièvre", "Diffusion trop rapide", "Anémie")))
C(Carte("v71-208-01", "208-04", "signes", "Hypertension pulmonaire", "unique", 6,
    "Hypertension pulmonaire : quel bruit du cœur est renforcé ?",
    ["Le deuxième"],
    ["Foyer pulmonaire", "Fermeture valvulaire"],
    "Bruit",
    "La valve pulmonaire claque sous une pression élevée. On cherche aussi un souffle d’insuffisance tricuspide.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+Le deuxième", "Le premier", "Le troisième gauche", "Le quatrième gauche")))
C(Carte("v71-208-02", "208-04", "signes", "Syndrome d’Ortner", "unique", 12,
    "Voix rauque par artère pulmonaire très dilatée : quel syndrome ?",
    ["Syndrome d’Ortner"],
    ["Nerf récurrent gauche", "Corde vocale"],
    "Syndrome",
    "Le nerf passe sous la crosse aortique, près de l’artère pulmonaire, qui le comprime.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+Syndrome d’Ortner", "Syndrome de Pancoast", "Syndrome de Lemierre", "Syndrome d’Eisenmenger")))
C(Carte("v71-208-03", "208-13", "mecanismes", "Oxygène et CO2", "unique", 8,
    "Quel déséquilibre pulmonaire fait monter le CO2 d’un BPCO trop oxygéné ?",
    ["Inégalité ventilation-perfusion"],
    ["Vasoconstriction hypoxique levée", "Objectif SpO2 88-92 %"],
    "Déséquilibre",
    "L’oxygène rouvre des vaisseaux dans des zones mal ventilées.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+Inégalité ventilation-perfusion", "Bronchospasme", "Œdème interstitiel", "Fatigue du diaphragme")))
C(Carte("v71-208-04", "208-08", "mecanismes", "Œdèmes du BPCO", "unique", 7,
    "Quel gaz du sang pousse le rein à garder le sel chez l’insuffisant respiratoire ?",
    ["CO2"],
    ["Hypercapnie", "Chevilles gonflées"],
    "Gaz",
    "Le rein réabsorbe bicarbonate et sodium, même sans défaillance du cœur droit.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+CO2", "Oxygène", "Azote", "Monoxyde d’azote")))
C(Carte("v71-208-05", "208-08", "medicaments", "Oxygène à la maison", "unique", 3,
    "Quelle durée quotidienne rend utile l’oxygène de longue durée ?",
    ["15 heures"],
    ["Nuit comprise", "PaO2 ≤ 55 mmHg"],
    "Durée",
    "En dessous, il n’améliore pas la survie. Arrêt du tabac obligatoire près des bouteilles.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+15 heures", "2 heures", "6 heures", "8 heures")))
C(Carte("v71-208-06", "208-04", "signes", "Creux de l’estomac qui bat", "unique", 7,
    "Quel signe palpe-t-on sous le sternum dans l’hypertension pulmonaire ?",
    ["Signe de Harzer"],
    ["Ventricule droit dilaté", "Inspiration"],
    "Signe",
    "Il s’accompagne souvent d’un souffle tricuspide.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+Signe de Harzer", "Signe de Murphy", "Signe de Homans", "Signe de Hoover")))
C(Carte("v71-208-07", "208-04", "signes", "Voix et artère", "unique", 9,
    "Quel syndrome associe voix rauque et dilatation d’une cavité cardiaque ou artérielle ?",
    ["Syndrome d’Ortner"],
    ["Nerf récurrent gauche", "Hypertension pulmonaire"],
    "Syndrome",
    "Le nerf est coincé entre l’aorte et l’artère pulmonaire.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+Syndrome d’Ortner", "Syndrome de Pancoast", "Syndrome de Dressler", "Syndrome de Horton")))
C(Carte("v71-208-08", "208-08", "biologie", "Maux de tête du matin", "unique", 4,
    "Quelle anomalie des gaz du sang donne céphalées matinales et astérixis ?",
    ["Hypercapnie"],
    ["Sueurs", "Hypoventilation nocturne"],
    "Anomalie",
    "Elle favorise aussi la rétention de sel et les œdèmes.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+Hypercapnie", "Hyperoxie", "Alcalose respiratoire", "Hypocapnie")))
C(Carte("v71-208-09", "208-10", "mecanismes", "Perfusé mais non ventilé", "unique", 5,
    "Alvéoles pleines mais perfusées : quel mécanisme d’hypoxémie ?",
    ["Shunt vrai"],
    ["Ne répond pas à l’oxygène", "SDRA"],
    "Mécanisme",
    "La PEP rouvre des alvéoles et le réduit.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+Shunt vrai", "Hypoventilation", "Espace mort", "Trouble de diffusion")))
C(Carte("v71-208-10", "208-04", "signes", "Au foyer pulmonaire", "unique", 3,
    "Quel bruit du cœur devient éclatant quand la pression pulmonaire monte ?",
    ["Le deuxième"],
    ["Foyer pulmonaire", "Souffle d’insuffisance tricuspide"],
    "Bruit",
    "Son dédoublement peut aussi se voir.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+Le deuxième", "Le premier", "Le troisième", "Le quatrième")))
C(Carte("v71-208-11", "208-12", "sante-publique", "Une prise en charge à 100 %", "unique", 2,
    "BPCO : quel niveau de souffle fait obtenir l’ALD 14 ?",
    ["VEMS < 50 % théorique"],
    ["Après bronchodilatateur", "Hypoxémie aussi"],
    "Critère",
    "Une PaO2 < 60 mmHg l’ouvre aussi.",
    ("HAS · Guide ALD 14 Insuffisance respiratoire chronique grave et prescription de l’oxygénothérapie à long terme", "https://www.has-sante.fr"), saisie=unique("+VEMS < 50 % théorique", "VEMS < 80 % théorique", "Tiffeneau < 80 %", "DLCO < 80 % théorique")))
C(Carte("v71-208-12", "208-03", "imagerie", "Une présomption, pas une preuve", "unique", 2,
    "Suspicion d’HTP : que permet la vitesse de fuite tricuspide mesurée à l’échographie ?",
    ["Estimer une probabilité"],
    ["Faible, intermédiaire, élevée", "Cathétérisme ensuite"],
    "Rôle",
    "Le cathétérisme droit reste indispensable.",
    ("ESC/ERS 2022 · Humbert M et al. Guidelines for the diagnosis and treatment of pulmonary hypertension. Eur Heart J 2022;43:3618-731", "https://doi.org/10.1093/eurheartj/ehac237"), saisie=unique("+Estimer une probabilité", "Poser un diagnostic définitif", "Mesurer la pression capillaire", "Choisir le traitement")))
C(Carte("v71-208-13", "208-03", "sante-publique", "Le groupe le plus peuplé", "unique", 2,
    "Classification des HTP : où ranger celles dues à une FEVG altérée ?",
    ["Groupe 2"],
    ["Cause la plus fréquente", "Pression capillaire élevée"],
    "Groupe",
    "C’est la première cause d’HTP.",
    ("ESC/ERS 2022 · Humbert M et al. Guidelines for the diagnosis and treatment of pulmonary hypertension. Eur Heart J 2022;43:3618-731", "https://doi.org/10.1093/eurheartj/ehac237"), saisie=unique("+Groupe 2", "Groupe 1", "Groupe 3", "Groupe 4")))
C(Carte("v71-208-14", "208-05", "scores", "Marcher pour mesurer", "unique", 1,
    "BPCO sévère : quel examen de terrain mesure distance et saturation ?",
    ["Test de marche de 6 minutes"],
    ["Couloir de 30 mètres", "Oxymètre et échelle de Borg"],
    "Examen",
    "Une désaturation peut conduire à une oxygénothérapie d’effort.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+Test de marche de 6 minutes", "Épreuve d’effort maximale", "Polysomnographie", "Test de Schirmer")))
C(Carte("v71-208-15", "208-05", "mecanismes", "Des volumes normaux, une diffusion basse", "unique", 3,
    "Dyspnée, spirométrie intacte, transfert du CO effondré : quel lit est atteint ?",
    ["Vasculaire"],
    ["Hypertension pulmonaire", "Embolies répétées"],
    "Compartiment",
    "Hypertension pulmonaire et embolies répétées en sont les causes types.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+Vasculaire", "Bronchique", "Pleural", "Musculaire")))
C(Carte("v71-208-16", "208-05", "seuils", "Des poumons trop petits", "unique", 1,
    "Fibrose, obésité ou cyphoscoliose : quel chiffre signe la restriction ?",
    ["CPT < 80 % théorique"],
    ["Pléthysmographie", "Volumes réduits"],
    "Critère",
    "La spirométrie seule ne suffit pas à l’affirmer.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+CPT < 80 % théorique", "VR > 120 % théorique", "DLCO < 40 % théorique", "VEMS < 30 % théorique")))
C(Carte("v71-208-17", "208-07", "prises-en-charge", "Le masque avant le tube", "unique", 1,
    "BPCO décompensée, acidose persistante malgré les nébulisations : que mettre en place ?",
    ["Ventilation non invasive"],
    ["pH inférieur à 7,35", "Patient encore éveillé"],
    "Support",
    "Elle réduit l’intubation et la mortalité.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+Ventilation non invasive", "Oxygène à haute concentration", "Sédation légère", "Antitussif opiacé")))
C(Carte("v71-208-18", "208-07", "signes", "Le cœur droit déborde", "unique", 2,
    "Cœur pulmonaire aigu au cours d’une BPCO : quels signes périphériques chercher ?",
    ["Turgescence jugulaire, œdèmes"],
    ["Reflux hépatojugulaire", "Foie sensible"],
    "Signes",
    "L’hypoxie augmente la pression artérielle pulmonaire.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+Turgescence jugulaire, œdèmes", "Hippocratisme, cyanose", "Pâleur, marbrures", "Angiomes, ictère")))
C(Carte("v71-208-19", "208-07", "seuils", "Un peu, pas trop", "unique", 1,
    "Oxygène chez un bronchopathe hypercapnique : quelle saturation viser ?",
    ["88 à 92 %"],
    ["Petit débit", "Gaz du sang de contrôle"],
    "Cible",
    "Trop d’oxygène aggrave l’hypercapnie.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+88 à 92 %", "70 à 75 %", "80 à 84 %", "98 à 100 %")))
C(Carte("v71-208-20", "208-13", "mecanismes", "Le poumon qui s’ouvre au mauvais endroit", "unique", 3,
    "Trop d’oxygène chez un BPCO hypercapnique : quel mécanisme vasculaire ?",
    ["Levée de la vasoconstriction hypoxique"],
    ["Effet shunt", "Espace mort"],
    "Mécanisme",
    "Effet Haldane et moindre stimulation ventilatoire s’y ajoutent.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+Levée de la vasoconstriction hypoxique", "Embolie de la circulation bronchique", "Hypertension veineuse", "Spasme coronaire")))
C(Carte("v71-208-21", "208-13", "mecanismes", "L’hémoglobine lâche son gaz", "unique", 3,
    "Hypercapnie sous oxygène : quel effet libère le CO₂ porté par l’hémoglobine ?",
    ["L’effet Haldane"],
    ["Oxygénation", "Carbamino-hémoglobine"],
    "Effet",
    "On vise 88 à 92 % de saturation pour l’éviter.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+L’effet Haldane", "L’effet Bohr", "L’effet Venturi", "L’effet Doppler")))
C(Carte("v71-208-22", "208-02", "maladies", "Un souffle usé", "unique", 6,
    "BPCO au stade d’hypoxémie chronique : quel type d’insuffisance respiratoire ?",
    ["Obstructive"],
    ["VEMS/CVF bas", "Hypercapnie possible"],
    "Type",
    "Les fibroses donnent l’autre grand type.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+Obstructive", "Restrictive", "Neuromusculaire", "Vasculaire")))
C(Carte("v71-208-23", "208-11", "seuils", "Pas sur un seul chiffre", "unique", 7,
    "Oxygène à domicile au long cours : combien de gaz du sang avant ?",
    ["2, à 3 semaines d’écart"],
    ["Hors exacerbation", "PaO₂ ≤ 55 mmHg"],
    "Preuve",
    "Entre 56 et 59 mmHg, il faut un retentissement.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+2, à 3 semaines d’écart", "1, pendant l’exacerbation", "5, sur la même journée", "10, sur une année")))
C(Carte("v71-208-24", "208-08", "mecanismes", "Des chevilles gonflées au long cours", "unique", 7,
    "Œdèmes de l’insuffisant respiratoire : l’excès de quel gaz retient le sodium ?",
    ["CO2"],
    ["Bicarbonates réabsorbés", "Tubule proximal"],
    "Gaz",
    "La ventilation non invasive fait fondre ces œdèmes.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+CO2", "Azote", "Monoxyde d’azote", "Hélium")))
C(Carte("v71-208-25", "208-01", "seuils", "Le CO2 en trop", "unique", 3,
    "Gaz du sang au repos : à partir de quelle PaCO2 parler d’hypercapnie ?",
    ["> 45 mmHg"],
    ["Hypoventilation alvéolaire", "pH à regarder"],
    "Seuil",
    "Un pH normal oriente vers une forme chronique.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 208 Insuffisance respiratoire chronique", "https://cep.splf.fr"), saisie=unique("+> 45 mmHg", "> 25 mmHg", "> 60 mmHg", "> 75 mmHg")))
