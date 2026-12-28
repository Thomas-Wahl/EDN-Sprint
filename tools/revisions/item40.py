"""Item 40 · Algies pelviennes chez la femme."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNGOF = ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr")
HAS = ("HAS-CNGOF · Prise en charge de l’endométriose (2017)", "https://www.has-sante.fr")

LOT = Lot(items=[40], theme={40: "gyn"}, icone={40: "uterus"}, etiquette={40: "Algies pelviennes"})
C = LOT.cartes.append

C(Carte("algp-definition", "40-01", "seuils", "Douleur pelvienne chronique", "slider", 1,
    "Durée d’évolution définissant une douleur pelvienne chronique, en mois ?",
    ["6"],
    ["Durée", "Aiguë"],
    "Définition",
    "Douleur pelvienne aiguë : douleur de la région pelvienne (sous l’ombilic, entre les fosses iliaques) d’installation récente, évoluant depuis moins de quelques jours à semaines, faisant d’abord rechercher une urgence. Douleur pelvienne chronique : douleur évoluant depuis au moins 6 mois, cyclique ou non, avec retentissement sur la qualité de vie ; on distingue dysménorrhée, dyspareunie, douleurs non cycliques. Le seuil de 3 mois est parfois utilisé (définitions de la douleur chronique en général).",
    CNGOF, saisie=curseur("Durée", 6, 1, 12, 1, "mois")))
C(Carte("algp-etio-aigue", "40-02", "etiologies", "Étiologies des douleurs pelviennes aiguës", "sort", 1,
    "Classez chaque cause de douleur pelvienne aiguë : gynécologique ou non gynécologique ?",
    ["GEU → gynécologique"],
    ["Grossesse", "Extragénital"],
    "Étiologies des DPA",
    "Gynécologiques : liées à une grossesse (grossesse extra-utérine, fausse couche), torsion d’annexe, rupture ou hémorragie de kyste ovarien (corps jaune hémorragique), infection génitale haute (salpingite, abcès tubo-ovarien), nécrobiose de fibrome, dysménorrhée. Non gynécologiques : appendicite, sigmoïdite diverticulaire, pyélonéphrite, colique néphrétique, cystite, occlusion, hernie inguinale étranglée.",
    CNGOF, saisie=tri("Gynécologique", "Non gynécologique",
        a=["Grossesse extra-utérine", "Torsion d’annexe", "Salpingite aiguë", "Nécrobiose de fibrome"],
        b=["Appendicite aiguë", "Colique néphrétique", "Sigmoïdite diverticulaire"])))
C(Carte("algp-physio", "40-03", "mecanismes", "Physiopathologie des douleurs pelviennes", "multi", 3,
    "Quels mécanismes expliquent la chronicisation d’une douleur pelvienne ?",
    ["Sensibilisation centrale, hyperalgésie viscérale croisée"],
    ["Mécanisme central", "Innervation partagée"],
    "Physiopathologie",
    "Douleur aiguë : nociceptive viscérale (distension, ischémie, inflammation, irritation péritonéale par le sang ou le pus), mal localisée, avec signes neurovégétatifs, puis pariétale localisée en cas d’atteinte péritonéale. Douleur chronique : composante nociceptive (endométriose), neuropathique (névralgie pudendale), et nociplastique par sensibilisation périphérique et centrale (abaissement des seuils, convergence viscéro-viscérale expliquant l’association à un syndrome de l’intestin irritable ou de la vessie douloureuse), facteurs psychologiques et antécédents de violences.",
    CNGOF, saisie=multiple("+Sensibilisation centrale", "+Convergence viscéro-viscérale", "+Composante neuropathique", "+Facteurs psychologiques", "Guérison à l’ablation de la lésion", "Absence de modulation centrale")))
C(Carte("algp-clinique", "40-04", "signes", "Interrogatoire et examen d’une DPA", "multi", 1,
    "Quels éléments recueillir en priorité devant une douleur pelvienne aiguë ?",
    ["Date des règles, hCG, constantes, toucher vaginal"],
    ["Femme en âge de procréer", "Fièvre"],
    "Interrogatoire et examen",
    "Interrogatoire : date des dernières règles et contraception (grossesse ?), caractéristiques de la douleur (brutale ou progressive, siège, irradiation, facteur déclenchant comme l’effort ou le rapport sexuel), signes associés (fièvre, métrorragies, leucorrhées, vomissements, signes urinaires et digestifs), antécédents (IST, GEU, chirurgie, kyste connu, DIU). Examen : constantes (choc hémorragique), palpation abdominale (défense), spéculum, toucher vaginal (douleur à la mobilisation utérine, masse latéro-utérine, cri du Douglas), fosses lombaires. Test de grossesse systématique.",
    CNGOF, saisie=multiple("+Date des dernières règles", "+Test de grossesse", "+Pression artérielle et pouls", "+Toucher vaginal", "Hystéroscopie diagnostique", "Coloscopie")))
C(Carte("algp-biologie", "40-05", "biologie", "Biologie d’une douleur pelvienne aiguë", "multi", 2,
    "Quels examens biologiques prescrire devant une douleur pelvienne aiguë ?",
    ["hCG, NFS, CRP, BU-ECBU, prélèvements"],
    ["β-hCG", "IST"],
    "Examens biologiques",
    "Biologie : dosage des β-hCG (plasmatiques, quantitatifs si positif), NFS (anémie, hyperleucocytose), CRP, bandelette urinaire puis ECBU, groupe-rhésus et RAI si saignement ou grossesse, prélèvements vaginaux et endocervicaux avec PCR Chlamydia trachomatis et gonocoque en cas de suspicion d’infection génitale haute, bilan préopératoire si chirurgie envisagée. Une CRP normale n’élimine pas une salpingite.",
    CNGOF, saisie=multiple("+Dosage des β-hCG", "+NFS et CRP", "+Bandelette urinaire et ECBU", "+PCR Chlamydia et gonocoque", "CA 125", "Dosage de la TSH")))
C(Carte("algp-urgences", "40-06", "prises-en-charge", "Urgences chirurgicales pelviennes", "multi", 1,
    "Quelles causes de douleur pelvienne aiguë sont des urgences chirurgicales ?",
    ["GEU rompue, torsion d’annexe, appendicite, abcès"],
    ["Cœlioscopie", "Ovaire"],
    "Urgences chirurgicales",
    "Urgences chirurgicales : grossesse extra-utérine rompue ou avec hémopéritoine (choc, cœlioscopie ou laparotomie), torsion d’annexe (douleur brutale avec nausées et vomissements, masse latéro-utérine : cœlioscopie en urgence pour détorsion et conservation de l’ovaire, même si l’ovaire paraît nécrotique ; un Doppler normal ne l’élimine pas), rupture hémorragique de kyste avec hémopéritoine abondant, abcès tubo-ovarien volumineux ou rompu (drainage), appendicite, péritonite.",
    CNGOF, saisie=multiple("+Grossesse extra-utérine rompue", "+Torsion d’annexe", "+Appendicite aiguë", "+Abcès tubo-ovarien rompu", "Dysménorrhée primaire", "Syndrome prémenstruel")))
C(Carte("algp-chronique-aigue", "40-07", "signes", "Douleur chronique ou aiguë ?", "sort", 2,
    "Classez chaque caractéristique : douleur pelvienne aiguë ou chronique ?",
    ["Retentissement sur la qualité de vie → chronique"],
    ["Signal d’alarme", "Maladie"],
    "Distinguer aiguë et chronique",
    "La douleur aiguë est un symptôme d’alarme d’une lésion, de durée brève, avec signes neurovégétatifs, imposant d’abord d’éliminer une urgence ; elle disparaît avec le traitement de la cause. La douleur chronique (≥ 6 mois) devient une maladie à part entière : mal corrélée aux lésions, retentissement psychique, social, sexuel et professionnel, facteurs de sensibilisation ; prise en charge globale, pluridisciplinaire (gynécologue, centre de la douleur, psychologue, kinésithérapeute), sans multiplier les explorations invasives.",
    CNGOF, saisie=tri("Aiguë", "Chronique",
        a=["Signal d’alarme d’une lésion", "Signes neurovégétatifs", "Recherche d’une urgence"],
        b=["Retentissement psychique et sexuel", "Mal corrélée aux lésions", "Prise en charge pluridisciplinaire"])))
C(Carte("algp-etio-chronique", "40-08", "etiologies", "Étiologies des douleurs pelviennes chroniques", "match", 1,
    "Associez chaque douleur pelvienne chronique à sa cause évocatrice.",
    ["Dysménorrhée secondaire, dyspareunie → endométriose"],
    ["Cyclique", "Pudendal"],
    "Étiologies des DPC",
    "Endométriose : dysménorrhée secondaire et intense, dyspareunie profonde, douleurs à la défécation ou à la miction pendant les règles, infertilité. Adénomyose : ménorragies et dysménorrhée chez la femme multipare après 40 ans. Séquelles d’infection génitale haute (adhérences, hydrosalpinx). Syndrome de congestion pelvienne (varices pelviennes). Causes non gynécologiques : syndrome de l’intestin irritable, syndrome de la vessie douloureuse (cystite interstitielle), névralgie pudendale (douleur périnéale en position assise, soulagée debout et couchée), douleurs musculo-squelettiques.",
    HAS, saisie=appariement(("Dysménorrhée intense et dyspareunie profonde", "Endométriose"), ("Douleur périnéale assise, calmée debout", "Névralgie pudendale"), ("Pollakiurie et douleurs à la réplétion vésicale", "Syndrome de la vessie douloureuse"), ("Ménorragies et gros utérus après 40 ans", "Adénomyose"))))
C(Carte("algp-imagerie", "40-09", "imagerie", "Imagerie des algies pelviennes", "match", 2,
    "Associez chaque situation à l’examen d’imagerie de première intention.",
    ["DPA → échographie pelvienne endovaginale"],
    ["Échographie", "IRM"],
    "Indications de l’imagerie",
    "Douleur pelvienne aiguë : échographie pelvienne sus-pubienne et endovaginale en première intention (GEU, kyste, torsion, épanchement, abcès, fibrome), avec Doppler. Scanner abdomino-pelvien injecté si suspicion de cause digestive (appendicite chez l’adulte, sigmoïdite) ou abcès compliqué. Douleur chronique évocatrice d’endométriose : échographie endovaginale par un opérateur référent, puis IRM pelvienne pour la cartographie des lésions profondes. Grossesse : échographie, IRM sans injection si besoin ; éviter le scanner.",
    HAS, saisie=appariement(("Douleur pelvienne aiguë avec β-hCG positives", "Échographie endovaginale"), ("Suspicion de sigmoïdite diverticulaire", "Scanner abdomino-pelvien injecté"), ("Cartographie d’une endométriose profonde", "IRM pelvienne"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "algp-definition": "edn-040-01-v58",
    "algp-etio-aigue": "edn-040-02-v58",
    "algp-physio": "lot-040-03",
    "algp-clinique": "lot-040-04",
    "algp-biologie": "lot-040-05",
    "algp-urgences": "lot-040-06",
    "algp-chronique-aigue": "lot-040-07",
    "algp-etio-chronique": "lot-040-08",
    "algp-imagerie": "lot-040-09"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("algp-v-torsion", "040-06", "maladies", "Urgences chirurgicales pelviennes", "single", 5,
    "Douleur pelvienne brutale, vomissements, kyste ovarien connu, hCG négatives : diagnostic ?",
    ["Torsion d’annexe"],
    ["Kyste", "Ischémie", "Cœlioscopie"],
    "Urgence fonctionnelle",
    "Torsion d’annexe : douleur pelvienne brutale latéralisée, nausées et vomissements, souvent sur kyste ovarien. Urgence chirurgicale : cœlioscopie pour détorsion conservatrice sans attendre l’imagerie si suspicion forte. Toujours doser les hCG devant une douleur pelvienne de la femme en âge de procréer.",
    CNGOF, saisie=unique("+Torsion d’annexe", "Grossesse extra-utérine rompue", "Salpingite aiguë non compliquée", "Rupture de kyste fonctionnel")))
C(Carte("algp-v-hcg", "040-04", "biologie", "Examen de la douleur pelvienne aiguë", "single", 4,
    "Douleur pelvienne aiguë chez une femme en âge de procréer : examen biologique prioritaire ?",
    ["Dosage des hCG"],
    ["Grossesse", "Âge", "Ectopique"],
    "Priorité",
    "Devant toute douleur pelvienne aiguë chez une femme en âge de procréer, doser les hCG (sang ou urines) pour éliminer une grossesse extra-utérine. Interrogatoire : date des dernières règles, contraception, antécédents ; examen : constantes, palpation abdominale, spéculum, toucher vaginal.",
    CNGOF, saisie=unique("+Dosage des hCG", "Dosage du CA-125", "Lipasémie de principe", "ECBU de principe")))
C(Carte("algp-w-geu", "040-06", "maladies", "Urgences chirurgicales pelviennes", "single", 6,
    "Douleur pelvienne, hCG positive, utérus vide, épanchement abondant, choc : conduite ?",
    ["Cœlioscopie en urgence"],
    ["Hémopéritoine", "Instabilité", "Bloc opératoire"],
    "Grossesse extra-utérine rompue",
    "GEU rompue avec hémopéritoine et instabilité hémodynamique : chirurgie en urgence (cœlioscopie, laparotomie si choc majeur). Le méthotrexate est réservé aux GEU stables, peu évoluées, hCG basses.",
    CNGOF, saisie=unique("+Cœlioscopie en urgence", "Méthotrexate intramusculaire", "Contrôle des hCG à 48 h", "Échographie de contrôle le lendemain matin")))
C(Carte("algp-w-imag", "040-09", "imagerie", "Imagerie de la douleur pelvienne", "single", 6,
    "Douleur pelvienne aiguë chez une femme : examen d’imagerie de première intention ?",
    ["Échographie pelvienne"],
    ["Endovaginale", "Sus-pubienne", "Doppler"],
    "Premier examen",
    "Échographie pelvienne sus-pubienne et endovaginale en première intention (après hCG). Scanner si doute avec une cause digestive ou urinaire, IRM en seconde intention (endométriose, grossesse).",
    CNGOF, saisie=unique("+Échographie pelvienne", "IRM pelvienne", "Scanner abdomino-pelvien", "Abdomen sans préparation debout de face")))
C(Carte("algp-w-salp", "040-02", "etiologies", "Étiologies des douleurs pelviennes aiguës", "single", 6,
    "Fièvre, douleur pelvienne bilatérale, douleur à la mobilisation utérine : diagnostic ?",
    ["Salpingite aiguë"],
    ["Infection génitale haute", "Leucorrhées", "Chlamydia"],
    "Cause infectieuse",
    "Infection génitale haute (salpingite) : fièvre, douleur pelvienne, douleur à la mobilisation utérine, leucorrhées ; germes : Chlamydia trachomatis, gonocoque. Traitement probabiliste ceftriaxone + doxycycline + métronidazole.",
    CNGOF, saisie=unique("+Salpingite aiguë", "Torsion d’annexe", "Endométriose", "Rupture de kyste fonctionnel hémorragique")))
C(Carte("algp-w-def", "040-01", "seuils", "Définition des douleurs pelviennes", "single", 6,
    "Douleur pelvienne aiguë : durée d’évolution maximale retenue ?",
    ["Moins de 3 mois"],
    ["Aiguë", "Chronique", "Évolution"],
    "Seuil de durée",
    "Douleur pelvienne aiguë : évolution < 3 mois ; douleur pelvienne chronique : ≥ 3 à 6 mois selon les définitions (6 mois le plus souvent cité).",
    CNGOF, saisie=unique("+Moins de 3 mois", "Moins de 7 jours", "Moins de 12 mois", "Moins de 48 heures après le début")))
C(Carte("algp-w-chro", "040-07", "signes", "Douleur aiguë ou chronique", "single", 6,
    "Douleur pelvienne chronique : caractéristique distinctive par rapport à la douleur aiguë ?",
    ["Retentissement psychologique et social"],
    ["Durée", "Qualité de vie", "Composante centrale"],
    "Douleur maladie",
    "Douleur aiguë = signal d’alarme d’une lésion. Douleur chronique = douleur maladie, ≥ 3-6 mois, retentissement psychique, social et professionnel, sensibilisation centrale, prise en charge pluridisciplinaire.",
    CNGOF, saisie=unique("+Retentissement psychologique et social", "Début brutal", "Fièvre associée", "Signal d’alarme d’une lésion évolutive")))
C(Carte("algp-w-dpc", "040-08", "etiologies", "Étiologies des douleurs pelviennes chroniques", "single", 6,
    "Dysménorrhée secondaire, dyspareunie profonde, infertilité : diagnostic ?",
    ["Endométriose"],
    ["Cyclique", "IRM", "Nodules"],
    "Cause gynécologique chronique",
    "Endométriose : dysménorrhée secondaire intense, dyspareunie profonde, douleurs à la défécation, infertilité. Imagerie : échographie endovaginale puis IRM. Autres DPC : adhérences, congestion pelvienne, syndrome de l’intestin irritable, cystite interstitielle.",
    HAS, saisie=unique("+Endométriose", "Salpingite aiguë", "Kyste fonctionnel", "Syndrome de l’intestin irritable isolé")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("algp-z-detor", "040-06", "prises-en-charge", "Torsion d’annexe", "truefalse", 5,
    "Torsion d’annexe : vrai ou faux ?",
    ["Cœlioscopie urgente, détorsion conservatrice"],
    ["Ischémie", "Délai", "Ovaire"],
    "Torsion",
    "Devant une suspicion forte de torsion d’annexe (douleur brutale latéralisée avec nausées), cœlioscopie en urgence sans attendre l’imagerie pour une détorsion conservatrice, même si l’ovaire paraît nécrotique.",
    CNGOF, saisie=vrai_faux("V La cœlioscopie n’attend pas l’imagerie si la suspicion est forte | Une IRM pelvienne doit précéder la cœlioscopie",
                            "V On détord même si l’ovaire paraît nécrotique | On réalise une annexectomie dès que l’ovaire paraît noir",
                            "V Une douleur brutale latéralisée avec nausées est évocatrice | Une douleur progressive sur plusieurs semaines est évocatrice")))
C(Carte("algp-z-hcg", "040-06", "biologie", "Douleur pelvienne de la femme jeune", "single", 4,
    "Avant toute imagerie d’une douleur pelvienne aiguë : dosage sanguin ?",
    ["hCG plasmatiques"],
    ["Grossesse", "Âge de procréer", "Ectopique"],
    "Réflexe",
    "Il faut doser les hCG devant toute douleur pelvienne de la femme en âge de procréer : une GEU rompue est l’urgence chirurgicale à ne pas manquer.",
    CNGOF, saisie=unique("+hCG plasmatiques", "Lipasémie et transaminases", "CRP et hémogramme", "ECBU avec antibiogramme")))
C(Carte("algp-z-kyste", "040-06", "maladies", "Rupture hémorragique de kyste", "single", 5,
    "Kyste ovarien connu, douleur brutale, choc, épanchement abondant, hCG négatives : diagnostic ?",
    ["Rupture hémorragique de kyste"],
    ["Hémopéritoine", "Saignement", "Annexe"],
    "Hémopéritoine",
    "La rupture hémorragique d’un kyste ovarien avec hémopéritoine abondant et retentissement hémodynamique est une urgence chirurgicale (cœlioscopie) ; les hCG négatives écartent une GEU.",
    CNGOF, saisie=unique("+Rupture hémorragique de kyste", "Torsion d’un kyste, sans hémopéritoine", "Grossesse extra-utérine rompue", "Salpingite aiguë non compliquée")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("algp-s-cli1", "040-04", "signes", "Torsion d’annexe", "single", 5,
    "Douleur pelvienne brutale après un effort, vomissements : diagnostic à éliminer ?",
    ["Torsion d’annexe"],
    ["Kyste", "Ischémie", "Cœlioscopie"],
    "Interrogatoire",
    "Devant toute douleur pelvienne aiguë chez une femme en âge de procréer : hCG pour éliminer une grossesse extra-utérine ; facteur déclenchant (effort, rapport), caractère brutal avec vomissements évoquent une torsion d’annexe ; examen : douleur à la mobilisation utérine (infection génitale haute), défense.",
    CNGOF, saisie=unique("+Torsion d’annexe", "Endométriose", "Dysménorrhée primaire", "Syndrome prémenstruel")))
C(Carte("algp-s-cli2", "040-04", "signes", "Infection génitale haute", "single", 5,
    "Douleur pelvienne fébrile, douleur à la mobilisation utérine : diagnostic ?",
    ["Infection génitale haute"],
    ["Salpingite", "Chlamydia", "Fièvre"],
    "Examen",
    "La douleur provoquée à la mobilisation utérine, associée à une fièvre et des leucorrhées, évoque une infection génitale haute ; hCG pour éliminer une grossesse extra-utérine.",
    CNGOF, saisie=unique("+Infection génitale haute", "Kyste fonctionnel", "Fibrome utérin", "Grossesse intra-utérine évolutive")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("algp-g-etio1", "040-02", "etiologies", "DPA : torsion d’annexe", "single", 5,
    "Douleur pelvienne brutale avec vomissements, masse annexielle à l’échographie : hypothèse ?",
    ["Torsion d’annexe"],
    ["Urgence", "Ovaire"],
    "Chirurgie",
    "Douleur pelvienne aiguë : éliminer d’abord GEU (β-hCG) puis torsion d’annexe (douleur brutale, nausées, kyste ovarien), salpingite, kyste hémorragique ; causes non gynécologiques : appendicite, colique néphrétique, pyélonéphrite, sigmoïdite.",
    CNGOF, saisie=unique("+Torsion d’annexe", "Endométriose profonde", "Syndrome de Fitz-Hugh-Curtis", "Fibrome sous-séreux")))
C(Carte("algp-g-etio2", "040-02", "biologie", "DPA : premier examen", "single", 4,
    "Douleur pelvienne aiguë, femme non ménopausée : premier examen biologique ?",
    ["β-hCG"],
    ["Grossesse", "Femme jeune"],
    "Priorité",
    "Toute douleur pelvienne aiguë chez une femme en âge de procréer impose un dosage de β-hCG pour éliminer une grossesse extra-utérine, puis échographie pelvienne.",
    CNGOF, saisie=unique("+β-hCG", "CRP et NFS", "ECBU avec antibiogramme", "Lipasémie")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("algp-e-aig1", "040-01", "prises-en-charge", "Douleur pelvienne aiguë : priorité", "single", 3,
    "Douleur pelvienne aiguë : première démarche ?",
    ["Éliminer une urgence"],
    ["GEU", "Torsion", "Récente"],
    "Priorité",
    "La douleur pelvienne aiguë (évolution de quelques heures à quelques semaines) impose d’abord d’éliminer une urgence (GEU, torsion d’annexe, salpingite, appendicite) ; la douleur chronique évolue depuis plus de 6 mois.",
    CNGOF, saisie=unique("+Éliminer une urgence", "Traitement antalgique d’épreuve", "Bilan psychologique", "IRM pelvienne")))
C(Carte("algp-e-chr1", "040-07", "maladies", "Douleur chronique : statut", "single", 4,
    "Douleur pelvienne chronique : comment la considérer ?",
    ["Maladie à part entière"],
    ["Retentissement", "Plus de 6 mois", "Multidisciplinaire"],
    "Statut",
    "La douleur aiguë est un signal d’alarme qui disparaît avec le traitement de la cause ; la douleur chronique devient une maladie à part entière, avec retentissement psychologique et social, et nécessite une prise en charge globale.",
    HAS, saisie=unique("+Maladie à part entière", "Signal d’alarme", "Symptôme fonctionnel", "Trouble somatoforme")))
C(Carte("algp-e-dpc1", "040-08", "etiologies", "DPC : séquelle infectieuse", "single", 4,
    "Douleur pelvienne chronique après une salpingite : cause ?",
    ["Adhérences entre les organes"],
    ["Infection génitale haute", "Séquelle", "Cœlioscopie"],
    "Cause",
    "Étiologies des DPC : endométriose, séquelles d’infection génitale haute (adhérences, hydrosalpinx), syndrome de l’intestin irritable, cystite interstitielle, congestion pelvienne.",
    CNGOF, saisie=unique("+Adhérences entre les organes", "Kyste fonctionnel", "Fibrome sous-séreux", "Polype endométrial")))
C(Carte("algp-e-dpc2", "040-08", "etiologies", "Endométriose vésicale", "single", 5,
    "Douleur à la miction pendant les règles : localisation d’endométriose ?",
    ["Vessie"],
    ["Cyclique", "Hématurie", "Dysurie"],
    "Localisation",
    "Endométriose : dysménorrhée secondaire, dyspareunie profonde, douleurs cycliques à la défécation (atteinte digestive) ou à la miction pendant les règles (atteinte vésicale).",
    CNGOF, saisie=unique("+Vessie", "Rectum", "Ovaire", "Ligament utéro-sacré")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("apel-m-img1", "040-09", "imagerie", "Imagerie d’une algie pelvienne", "match", 5,
    "Algie pelvienne : associer situation et imagerie",
    ["Associer"],
    ["Pelvis", "Doute"],
    "Imagerie",
    "Première intention : β-hCG et échographie pelvienne endovaginale (grossesse extra-utérine, kyste, torsion, épanchement, abcès) ; scanner si doute avec une cause digestive (appendicite chez l’adulte, diverticulite) ou urinaire, ou abcès compliqué ; IRM pour l’endométriose.",
    CNGOF, saisie=appariement(("Femme en âge de procréer", "β-hCG"), ("Suspicion de torsion", "Échographie"), ("Doute digestif", "Scanner"), ("Endométriose", "IRM"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("algp-t-bio1", "040-05", "biologie", "Bilan d’une douleur pelvienne aiguë", "multiple", 4,
    "Douleur pelvienne aiguë : biologie utile ?",
    ["hCG", "PCR Chlamydia et gonocoque", "Groupe-rhésus", "CRP"],
    ["Salpingite", "Endocol"],
    "Examens",
    "hCG (quantitatifs si positif), NFS, CRP (une CRP normale n’élimine pas une salpingite), prélèvements endocervicaux avec PCR Chlamydia trachomatis et gonocoque en cas de suspicion d’infection génitale haute, groupe-rhésus, bilan préopératoire si chirurgie envisagée.",
    CNGOF, saisie=multiple("+hCG", "+PCR Chlamydia et gonocoque", "+Groupe-rhésus", "+CRP", "CA 125", "Sérologie toxoplasmose")))
C(Carte("algp-t-bio2", "040-05", "biologie", "CRP et salpingite", "truefalse", 4,
    "Biologie d’une salpingite : vrai ou faux ?",
    ["Évaluer"],
    ["Infection génitale haute", "PCR"],
    "Interprétation",
    "Une CRP normale n’élimine pas une salpingite ; PCR Chlamydia et gonocoque sur prélèvement endocervical ; hCG systématique pour éliminer une GEU.",
    CNGOF, saisie=vrai_faux("V CRP normale : n’élimine pas | CRP normale : élimine le diagnostic", "V hCG à doser | hCG inutile si contraception", "V PCR Chlamydia sur prélèvement | Sérologie Chlamydia suffisante")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("algp-l-dou1", "040-03", "mecanismes", "Douleur pelvienne : mécanismes", "match", 4,
    "Mécanisme et situation : appariez.",
    ["Appariement"],
    ["Pelvis", "Nociception"],
    "Mécanismes",
    "Douleur aiguë : viscérale (mal localisée, distension) puis pariétale localisée en cas d’atteinte péritonéale ; irritation péritonéale par le sang (GEU rompue, douleur scapulaire). Douleur chronique : composante nociplastique par sensibilisation périphérique et centrale ; convergence viscéro-viscérale expliquant l’association à un syndrome de l’intestin irritable ou une cystite interstitielle.",
    CNGOF, saisie=appariement(("Viscérale", "Mal localisée"), ("Pariétale", "Localisée, défense"), ("Convergence viscéro-viscérale", "Association au côlon irritable"), ("Nociplastique", "Sensibilisation"))))
C(Carte("algp-l-dou2", "040-03", "signes", "Douleur scapulaire et GEU", "unique", 3,
    "GEU rompue, douleur de l’épaule : mécanisme ?",
    ["Irritation diaphragmatique par l’hémopéritoine"],
    ["Pelvis", "Projection"],
    "Mécanisme",
    "La douleur scapulaire d’une GEU rompue traduit l’irritation péritonéale diaphragmatique par le sang (hémopéritoine), projetée par le nerf phrénique (C4).",
    CNGOF, saisie=unique("+Irritation diaphragmatique par l’hémopéritoine", "Compression du plexus brachial par l’utérus gravide", "Ischémie myocardique associée", "Contracture du trapèze")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("algp-c-cli1", "040-04", "signes", "Interrogatoire d’une douleur pelvienne aiguë", "multiple", 3,
    "Douleur pelvienne aiguë : éléments clés de l’interrogatoire ?",
    ["Date des dernières règles", "Facteur déclenchant", "Caractéristiques de la douleur"],
    ["Femme", "Anamnèse"],
    "Interrogatoire",
    "Date des dernières règles et contraception, caractéristiques de la douleur (début, siège, irradiation), facteur déclenchant comme l’effort (torsion), signes associés (fièvre, métrorragies, signes urinaires et digestifs), antécédents (IST, chirurgie, GEU).",
    CNGOF, saisie=multiple("+Date des dernières règles", "+Facteur déclenchant", "+Caractéristiques de la douleur", "Groupe sanguin du conjoint", "Âge des premières dents")))
C(Carte("algp-c-cli2", "040-04", "signes", "Mobilisation utérine douloureuse", "unique", 3,
    "Douleur à la mobilisation utérine : orientation ?",
    ["Infection génitale haute"],
    ["Toucher vaginal", "Pelvis"],
    "Signe",
    "La douleur provoquée à la mobilisation utérine oriente vers une infection génitale haute ; une masse latéro-utérine douloureuse évoque une torsion, un abcès tubo-ovarien ou une GEU.",
    CNGOF, saisie=unique("+Infection génitale haute", "Fibrome sous-séreux", "Ménopause", "Kyste fonctionnel simple")))
C(Carte("algp-c-cli3", "040-04", "biologie", "Premier examen devant une DPA", "unique", 2,
    "Femme en âge de procréer, douleur pelvienne aiguë : premier examen ?",
    ["hCG"],
    ["Femme", "Urgence"],
    "Réflexe",
    "Devant toute douleur pelvienne aiguë chez une femme en âge de procréer, doser les hCG pour éliminer une grossesse extra-utérine.",
    CNGOF, saisie=unique("+hCG", "CA 125", "TSH", "Ferritine")))
C(Carte("algp-c-cli4", "040-04", "signes", "Torsion d’annexe", "multiple", 3,
    "Torsion d’annexe : arguments cliniques ?",
    ["Début brutal", "Effort déclenchant", "Nausées et vomissements"],
    ["Ovaire", "Urgence"],
    "Clinique",
    "Torsion d’annexe : douleur brutale latéralisée, souvent après un effort ou un changement de position, avec nausées et vomissements, masse latéro-utérine ; fièvre absente au début ; le Doppler normal n’élimine pas le diagnostic.",
    CNGOF, saisie=multiple("+Début brutal", "+Effort déclenchant", "+Nausées et vomissements", "Leucorrhées purulentes", "Fièvre élevée initiale")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("algp-r2-dpa1", "040-02", "etiologies", "Douleur pelvienne aiguë : causes", "multiple", 2,
    "Douleur pelvienne aiguë de la femme jeune : causes gynécologiques ?",
    ["GEU", "Torsion d’annexe", "Infection génitale haute", "Corps jaune hémorragique"],
    ["Pelvis", "Urgence"],
    "Causes",
    "Gynécologiques : GEU (β-hCG en premier), torsion d’annexe, infection génitale haute (traitement probabiliste ceftriaxone + doxycycline + métronidazole), hémorragie de kyste ovarien ou corps jaune hémorragique, fausse couche. Non gynécologiques : appendicite, pyélonéphrite, colique néphrétique.",
    CNGOF, saisie=multiple("+GEU", "+Torsion d’annexe", "+Infection génitale haute", "+Corps jaune hémorragique", "Ménopause précoce", "Syndrome des ovaires polykystiques")))
C(Carte("algp-r2-dpc1", "040-08", "etiologies", "Douleur pelvienne chronique : causes", "multiple", 2,
    "Douleur pelvienne chronique : causes à évoquer ?",
    ["Endométriose", "Séquelles d’infection génitale haute", "Syndrome de l’intestin irritable", "Cystite interstitielle"],
    ["Pelvis", "Chronique"],
    "Causes",
    "Gynécologiques : endométriose (dysménorrhée, dyspareunie, douleurs à la miction ou à la défécation pendant les règles), adénomyose, séquelles d’infection génitale haute. Extragynécologiques : syndrome de l’intestin irritable, cystite interstitielle, douleurs musculo-squelettiques, névralgie pudendale ; composante psychologique fréquente.",
    HAS, saisie=multiple("+Endométriose", "+Séquelles d’infection génitale haute", "+Syndrome de l’intestin irritable", "+Cystite interstitielle", "Grossesse extra-utérine", "Torsion d’annexe")))
C(Carte("algp-r2-def1", "040-01", "maladies", "Douleur pelvienne aiguë ou chronique", "truefalse", 2,
    "Douleur pelvienne : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pelvis", "Durée"],
    "Définitions",
    "Douleur pelvienne aiguë : évolution de quelques heures à quelques semaines, faisant d’abord rechercher une urgence (GEU, torsion, infection). Douleur pelvienne chronique : évolution de plus de 6 mois (définitions de la douleur chronique en général : plus de 3 mois).",
    CNGOF, saisie=vrai_faux("V Aiguë : rechercher d’abord une urgence | Aiguë : traiter d’abord la douleur", "V Chronique au-delà de 6 mois | Chronique au-delà de 6 jours", "V β-hCG en premier en âge de procréer | β-hCG après l’imagerie")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("algp-u2-ac1", "040-07", "signes", "Douleur aiguë ou chronique", "truefalse", 2,
    "Douleur aiguë et douleur chronique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Durée", "Alarme"],
    "Deux types",
    "Douleur aiguë : signal d’alarme, de durée brève, imposant d’abord d’éliminer une urgence ; elle disparaît avec le traitement de la cause. Douleur chronique : persistante ≥ 3-6 mois, devenue maladie à part entière, avec retentissement et facteurs de sensibilisation ; prise en charge globale biopsychosociale, sans multiplier les explorations invasives.",
    HAS, saisie=vrai_faux("V Chronique si persistance ≥ 3 mois | Chronique si persistance ≥ 3 semaines", "V L’aiguë disparaît avec sa cause | L’aiguë persiste après guérison de sa cause", "V Chronique : approche biopsychosociale | Chronique : explorations invasives répétées")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("algp-z2-tor1", "040-04", "signes", "Torsion d’annexe et Doppler", "unique", 3,
    "Suspicion de torsion d’annexe, Doppler normal : conclusion ?",
    ["N’élimine pas la torsion"],
    ["Pelvis", "Ovaire"],
    "Doppler",
    "Torsion d’annexe : douleur brutale, vomissements, masse latéro-utérine douloureuse ; le Doppler normal n’élimine pas le diagnostic : cœlioscopie en urgence si suspicion clinique. Doser les hCG pour éliminer une GEU ; infection génitale haute : douleur à la mobilisation utérine, fièvre absente au début, abcès tubo-ovarien possible.",
    CNGOF, saisie=unique("+N’élimine pas la torsion", "Élimine la torsion", "Impose l’abstention", "Permet le retour à domicile sans réévaluation")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("algp-b3-ist1", "040-02", "medicaments", "Infection génitale haute : antibiothérapie", "unique", 2,
    "Infection génitale haute non compliquée : antibiothérapie probabiliste ?",
    ["Ceftriaxone, doxycycline, métronidazole"],
    ["Pelvis", "Fièvre"],
    "Antibiotiques",
    "Douleur pelvienne aiguë : β-hCG puis échographie pelvienne ; causes gynécologiques (GEU, fausse couche, torsion d’annexe, hémorragie de kyste ovarien, infection génitale haute, abcès tubo-ovarien) ou non (appendicite, pyélonéphrite, hernie inguinale étranglée). Infection génitale haute : ceftriaxone + doxycycline + métronidazole.",
    CNGOF, saisie=unique("+Ceftriaxone, doxycycline, métronidazole", "Amoxicilline-acide clavulanique orale pendant 7 jours", "Fosfomycine monodose", "Ciprofloxacine orale 14 jours")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("algp-c3-nong1", "040-08", "etiologies", "Douleurs pelviennes : causes non gynécologiques", "multiple", 2,
    "Douleurs pelviennes chroniques : causes non gynécologiques ?",
    ["Syndrome de l’intestin irritable", "Cystite interstitielle", "Névralgie pudendale"],
    ["Pelvis", "Douleur"],
    "Autres",
    "Douleurs pelviennes chroniques : endométriose (dysménorrhée secondaire, dyspareunie, douleurs cycliques à la défécation ou à la miction pendant les règles), adénomyose, adhérences post-infectieuses ; causes non gynécologiques : syndrome de l’intestin irritable, cystite interstitielle, douleurs musculo-squelettiques, névralgie pudendale ; composante psychologique fréquente.",
    CNGOF, saisie=multiple("+Syndrome de l’intestin irritable", "+Cystite interstitielle", "+Névralgie pudendale", "Endométriose", "Kyste fonctionnel de l’ovaire")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("algp-f3-gro1", "040-04", "signes", "Douleur pelvienne : GEU", "multiple", 2,
    "Douleur pelvienne aiguë, hCG positives : signes de GEU rompue ?",
    ["Scapulalgie", "Tachycardie", "Cri du Douglas"],
    ["Pelvis", "Grossesse"],
    "Rupture",
    "Douleur pelvienne aiguë de la femme : interrogatoire (date des règles, contraception, antécédents), hCG systématique, examen (défense, mobilisation utérine, masse latéro-utérine) ; GEU rompue : douleur intense, scapulalgie (hémopéritoine), malaise, tachycardie, hypotension, défense, cri du Douglas : urgence chirurgicale.",
    CNGOF, saisie=multiple("+Scapulalgie", "+Tachycardie", "+Cri du Douglas", "Bradycardie isolée", "Hypertension artérielle")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("algp-g3-tor1", "040-02", "imagerie", "Torsion d’annexe : échographie", "truefalse", 3,
    "Torsion d’annexe et échographie doppler : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ovaire", "Urgence"],
    "Doppler",
    "Torsion d’annexe : douleur brutale latéralisée, nausées-vomissements, masse annexielle ; échographie : ovaire augmenté de volume, œdémateux, kyste ; un doppler conservé n’élimine PAS la torsion ; urgence : cœlioscopie de détorsion (conservatrice).",
    CNGOF, saisie=vrai_faux("V Ovaire augmenté de volume | Ovaire de taille diminuée", "V Cœlioscopie en urgence si suspicion | Surveillance de 48 h si suspicion", "F Doppler normal élimine la torsion | Doppler normal n’élimine pas la torsion")))
C(Carte("algp-g3-urg1", "040-06", "signes", "GEU rompue : signes", "multiple", 2,
    "GEU rompue : signes cliniques ?",
    ["Scapulalgie", "Cri du Douglas", "Tachycardie"],
    ["Grossesse", "Urgence"],
    "Signes",
    "GEU rompue (hémopéritoine) : douleur pelvienne intense, scapulalgie (irritation phrénique), malaise, signes de choc, défense, cri du Douglas au toucher vaginal ; hCG positive, utérus vide, épanchement abondant ; urgence chirurgicale (cœlioscopie ou laparotomie si instable).",
    CNGOF, saisie=multiple("+Scapulalgie", "+Cri du Douglas", "+Tachycardie", "Prurit vulvaire", "Hypertension artérielle")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("algp-l3-ex1", "040-04", "signes", "Douleur pelvienne aiguë : examen", "multiple", 2,
    "Douleur pelvienne aiguë : éléments d’orientation exacts ?",
    ["Masse latéro-utérine douloureuse : torsion", "Douleur à la mobilisation utérine : infection", "hCG positifs : grossesse extra-utérine"],
    ["Pelvis", "Femme"],
    "Examen",
    "Devant toute douleur pelvienne aiguë chez une femme en âge de procréer : doser les hCG pour éliminer une grossesse extra-utérine ; masse latéro-utérine douloureuse évoque une torsion d’annexe (cœlioscopie en urgence si suspicion clinique ; le Doppler normal n’élimine pas le diagnostic) ; douleur à la mobilisation utérine et fièvre évoquent une infection génitale haute (fièvre absente au début possible, abcès tubo-ovarien possible).",
    CNGOF, saisie=multiple("+Masse latéro-utérine douloureuse : torsion", "+Douleur à la mobilisation utérine : infection", "+hCG positifs : grossesse extra-utérine", "Doppler ovarien normal : torsion éliminée", "Leucorrhées : torsion d’annexe")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("algp-m3-chir1", "040-06", "prises-en-charge", "Douleur pelvienne : urgences chirurgicales", "multiple", 2,
    "Douleur pelvienne aiguë : urgences chirurgicales ?",
    ["GEU avec retentissement hémodynamique", "Torsion d’annexe", "Kyste hémorragique avec hémopéritoine abondant"],
    ["Pelvis", "Chirurgie"],
    "Chirurgie",
    "Urgences chirurgicales : grossesse extra-utérine rompue ou avec retentissement hémodynamique (cœlioscopie, laparotomie si choc majeur ; le méthotrexate est réservé aux GEU stables), torsion d’annexe (masse latéro-utérine, un Doppler normal ne l’élimine pas), rupture hémorragique d’un kyste ovarien avec hémopéritoine abondant, appendicite ; toujours doser les hCG devant une douleur pelvienne de la femme en âge de procréer.",
    CNGOF, saisie=multiple("+GEU avec retentissement hémodynamique", "+Torsion d’annexe", "+Kyste hémorragique avec hémopéritoine abondant", "GEU stable peu évolutive", "Dysménorrhée primaire")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("algp-n3-eti1", "040-02", "etiologies", "Douleur pelvienne aiguë : étiologies", "match", 2,
    "Associer chaque tableau de douleur pelvienne aiguë à sa cause",
    ["Appariement"],
    ["Pelvis", "Femme"],
    "Causes",
    "Toute douleur pelvienne aiguë chez une femme en âge de procréer impose un dosage de β-hCG : GEU, fausse couche ; causes annexielles : torsion d’annexe (douleur brutale latéralisée, vomissements), rupture ou hémorragie de kyste ovarien, salpingite et abcès tubo-ovarien (fièvre, ceftriaxone + doxycycline + métronidazole) ; causes non gynécologiques : appendicite, pyélonéphrite, colique néphrétique, hernie inguinale étranglée ; puis échographie pelvienne.",
    CNGOF, saisie=appariement(("β-hCG positive, vacuité utérine", "Grossesse extra-utérine"), ("Douleur brutale latéralisée, vomissements", "Torsion d’annexe"), ("Fièvre, leucorrhées, douleur à la mobilisation utérine", "Infection génitale haute"), ("Tuméfaction inguinale douloureuse", "Hernie étranglée"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("algp-o3-cli1", "040-04", "signes", "Douleur pelvienne aiguë : examen", "match", 2,
    "Associer chaque élément clinique de douleur pelvienne aiguë à son orientation",
    ["Appariement"],
    ["Pelvis", "Examen"],
    "Clinique",
    "Interrogatoire : date des dernières règles, contraception, rapport sexuel, mode de début, fièvre (absente au début possible) ; examen : constantes (choc hémorragique), palpation, spéculum, toucher vaginal ; masse latéro-utérine douloureuse évoque une torsion d’annexe ; douleur à la mobilisation utérine et leucorrhées : infection génitale haute (abcès tubo-ovarien possible) ; doser les hCG pour éliminer une grossesse extra-utérine ; cœlioscopie en urgence si suspicion clinique de torsion.",
    CNGOF, saisie=appariement(("Masse latéro-utérine douloureuse", "Torsion d’annexe"), ("Douleur à la mobilisation utérine", "Infection génitale haute"), ("Retard de règles", "Grossesse extra-utérine"), ("Pâleur, tachycardie", "Hémopéritoine"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("algp-q3-tor1", "040-04", "prises-en-charge", "Torsion d’annexe suspectée : conduite", "unique", 2,
    "Suspicion clinique de torsion d’annexe : conduite ?",
    ["Cœlioscopie en urgence"],
    ["Pelvis", "Gynécologie"],
    "Conduite",
    "Douleur pelvienne aiguë : hCG d’abord ; interrogatoire (date des règles, contraception, rapport sexuel, kyste connu) et examen ; torsion d’annexe (douleur brutale avec vomissements, fièvre absente au début possible) : cœlioscopie en urgence si suspicion clinique, même si le Doppler est normal ; salpingite : abcès tubo-ovarien possible.",
    CNGOF, saisie=unique("+Cœlioscopie en urgence", "IRM pelvienne programmée", "Antalgiques et réévaluation à 48 h", "Doppler répété le lendemain")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("algp-t3-dop1", "040-06", "prises-en-charge", "Torsion d’annexe, Doppler normal", "unique", 2,
    "Suspicion clinique forte de torsion d’annexe, Doppler ovarien normal : conduite ?",
    ["Cœlioscopie en urgence"],
    ["Ovaire", "Douleur"],
    "Conduite",
    "Urgences chirurgicales devant une douleur pelvienne aiguë : toujours doser les hCG devant une douleur pelvienne de la femme en âge de procréer ; GEU rompue ; torsion d’annexe (masse latéro-utérine, un Doppler normal ne l’élimine pas : cœlioscopie en urgence si clinique évocatrice) ; kyste rompu hémorragique ; laparotomie si choc majeur.",
    CNGOF, saisie=unique("+Cœlioscopie en urgence", "Torsion éliminée, retour à domicile sans suivi", "IRM pelvienne à distance", "Antalgiques et surveillance")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-040-01", "040-09", "imagerie", "Algie pelvienne", "unique", 5,
    "Torsion d’annexe : signe Doppler rassurant à tort ?",
    ["Flux ovarien présent"],
    ["N’exclut pas le diagnostic", "Douleur paroxystique"],
    "Imagerie",
    "Un Doppler normal n’élimine pas une torsion : la clinique fait décider la cœlioscopie.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Flux ovarien présent", "Tour de spire visible", "Follicules refoulés", "Épanchement pelvien")))
C(Carte("v70-040-02", "040-09", "imagerie", "Algie pelvienne", "unique", 4,
    "Dyspareunie profonde et dysménorrhée, échographie normale : examen suivant ?",
    ["IRM pelvienne"],
    ["Endométriose profonde", "Ligaments utérosacrés"],
    "Exploration",
    "L’IRM cartographie l’endométriose profonde quand l’échographie ne suffit pas ; la cœlioscopie n’est plus systématique.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+IRM pelvienne", "Scanner abdominal", "Hystérographie", "Scintigraphie")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-040-03", "040-01", "signes", "Douleur pelvienne", "unique", 3,
    "Douleur pelvienne rythmée par chaque période de règles : quel terme ?",
    ["Dysménorrhée"],
    ["Caractère cyclique", "Début avec le flux"],
    "Sémiologie",
    "Primaire chez l’adolescente, secondaire si elle apparaît plus tard : penser à l’endométriose.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Dysménorrhée", "Dyspareunie", "Dyschésie", "Dysurie")))
C(Carte("v70-040-04", "040-07", "mecanismes", "Douleur chronique", "unique", 6,
    "Douleur pelvienne persistante, hyperalgésie diffuse, bilan normal : quel mécanisme ?",
    ["Sensibilisation centrale"],
    ["Seuils douloureux abaissés", "Sommeil perturbé"],
    "Exploration",
    "Le système nerveux amplifie le signal : la douleur survit à la lésion de départ.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Sensibilisation centrale", "Ischémie ovarienne", "Inflammation aiguë", "Compression radiculaire")))
C(Carte("v70-040-05", "040-09", "imagerie", "Salpingite", "unique", 6,
    "Trompe épaissie, liquide échogène, image en roue dentée : quel diagnostic ?",
    ["Salpingite"],
    ["Échographie endovaginale", "Fièvre et leucorrhées"],
    "Imagerie",
    "Les franges épaissies donnent la roue dentée ; le pyosalpinx distend la trompe.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Salpingite", "Grossesse extra-utérine", "Endométriome", "Torsion d’annexe")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-040-06", "040-09", "imagerie", "Douleur pelvienne", "unique", 7,
    "Douleur pelvienne, β-hCG positif, utérus vide : que chercher à l’échographie ?",
    ["Masse latéro-utérine"],
    ["GEU", "Épanchement du Douglas"],
    "Imagerie",
    "Taux seuil 1 500 à 2 000 UI/L pour voir un sac.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Masse latéro-utérine", "Calcul vésical", "Fibrome", "Kyste hépatique")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-040-07", "040-01", "etiologies", "Douleur pelvienne", "unique", 7,
    "Douleur pelvienne, bêta-hCG positifs : quel diagnostic écarter ?",
    ["Grossesse extra-utérine"],
    ["Échographie endovaginale", "Métrorragies"],
    "Étiologie",
    "Pronostic vital engagé si rupture.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Grossesse extra-utérine", "Endométriose", "Salpingite", "Fibrome")))
C(Carte("v70-040-08", "040-01", "signes", "Douleur pelvienne", "unique", 7,
    "Dyspareunie : que désigne ce mot ?",
    ["Douleur aux rapports"],
    ["Superficielle ou profonde", "Endométriose si profonde"],
    "Sémiologie",
    "Superficielle : mycose, atrophie.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Douleur aux rapports", "Douleur des règles", "Douleur à la miction", "Absence de désir")))
C(Carte("v70-040-09", "040-07", "sante-publique", "Douleur pelvienne", "unique", 7,
    "Douleur pelvienne aiguë sur fond chronique : quel réflexe ?",
    ["Rechercher une cause nouvelle"],
    ["Test de grossesse", "Examen complet"],
    "Santé publique",
    "Ne pas tout attribuer à l’ancien diagnostic.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Rechercher une cause nouvelle", "Reprendre le même antalgique", "Rassurer", "Attendre trois mois")))
C(Carte("v70-040-10", "040-07", "medicaments", "Douleur pelvienne", "unique", 7,
    "Douleur pelvienne chronique avec sensibilisation : quel antalgique de fond ?",
    ["Amitriptyline"],
    ["Faibles doses le soir", "Douleur neuropathique associée"],
    "Traitement",
    "Avec kinésithérapie et psychothérapie.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Amitriptyline", "Morphine orale", "Tramadol au long cours", "Corticoïdes")))
C(Carte("v70-040-11", "040-07", "signes", "Douleur pelvienne", "unique", 7,
    "Douleur chronique : que perd-elle par rapport à l’aiguë ?",
    ["Fonction d’alarme"],
    ["Utilité protectrice disparue", "Maladie autonome"],
    "Sémiologie",
    "D’où l’approche globale.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Fonction d’alarme", "Intensité", "Localisation", "Réalité")))
C(Carte("v70-040-12", "040-08", "signes", "Douleur pelvienne", "unique", 7,
    "Névralgie pudendale : quelle position soulage ?",
    ["Assise sur les toilettes"],
    ["Aggravée assis", "Critères de Nantes"],
    "Geste",
    "Pas de réveil nocturne.",
    ("HAS-CNGOF · Prise en charge de l’endométriose (2017)", "https://www.has-sante.fr"), saisie=unique("+Assise sur les toilettes", "Assise en voiture", "Accroupie longtemps", "Assise sur une chaise dure")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-040-13", "040-05", "biologie", "Infection génitale haute", "unique", 7,
    "Salpingite : où prélever pour chercher la bactérie ?",
    ["Endocol"],
    ["PCR Chlamydia et gonocoque", "Mycoplasma genitalium"],
    "Microbiologie",
    "Au spéculum.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Endocol", "Urètre seul", "Cul-de-sac postérieur seul", "Pharynx")))
C(Carte("v71-040-01", "040-08", "signes", "Endométriose digestive", "unique", 7,
    "Endométriose : quel organe profond suspecter devant une douleur à la défécation pendant les règles ?",
    ["Rectum"],
    ["Dyschésie cataméniale", "Nodule du cul-de-sac postérieur"],
    "Organe",
    "La dyschésie évoque une atteinte rectosigmoïdienne, les signes urinaires une atteinte vésicale, la scapulalgie droite une atteinte diaphragmatique.",
    ("HAS-CNGOF · Prise en charge de l’endométriose (2017)", "https://www.has-sante.fr"), saisie=unique("+Rectum", "Vessie", "Uretère", "Diaphragme")))
C(Carte("v71-040-02", "040-08", "maladies", "Des règles qui empêchent de vivre", "unique", 1,
    "Règles très douloureuses résistant aux AINS chez une adolescente : quelle maladie ?",
    ["Endométriose"],
    ["Absentéisme scolaire", "Pilule en continu"],
    "Maladie",
    "Une femme sur dix en est atteinte.",
    ("HAS-CNGOF · Prise en charge de l’endométriose (2017)", "https://www.has-sante.fr"), saisie=unique("+Endométriose", "Fibrome utérin", "Syndrome des ovaires polykystiques", "Vaginose")))
C(Carte("v71-040-03", "040-08", "complications", "Des organes collés", "unique", 2,
    "Infection génitale haute ancienne : quelles séquelles provoquent des douleurs durables ?",
    ["Adhérences pelviennes"],
    ["Dyspareunie", "Infertilité tubaire"],
    "Séquelles",
    "Elles tirent sur les organes à chaque mouvement.",
    ("HAS-CNGOF · Prise en charge de l’endométriose (2017)", "https://www.has-sante.fr"), saisie=unique("+Adhérences pelviennes", "Polypes de l’endomètre", "Calculs des uretères", "Varices vulvaires")))
C(Carte("v71-040-04", "040-08", "signes", "Du sang dans les urines au bon moment", "unique", 2,
    "Hématurie rythmée par les règles : quel organe l’endométriose a-t-elle envahi ?",
    ["Vessie"],
    ["Brûlures mictionnelles cycliques", "ECBU stérile"],
    "Organe",
    "L’ECBU reste stérile malgré les brûlures.",
    ("HAS-CNGOF · Prise en charge de l’endométriose (2017)", "https://www.has-sante.fr"), saisie=unique("+Vessie", "Rein", "Rectum", "Trompe")))
C(Carte("v71-040-05", "040-08", "signes", "Un siège qui soulage", "unique", 3,
    "Brûlure du périnée du cycliste : dans quelle posture disparaît-elle ?",
    ["Assise sur les toilettes"],
    ["Nerf pudendal", "Aggravée par la selle"],
    "Posture",
    "Le périnée n’y est plus comprimé.",
    ("HAS-CNGOF · Prise en charge de l’endométriose (2017)", "https://www.has-sante.fr"), saisie=unique("+Assise sur les toilettes", "En position assise prolongée", "Debout penché en avant", "À genoux sur le lit")))
C(Carte("v71-040-06", "040-08", "signes", "Un nodule derrière l’utérus", "unique", 3,
    "Nodule d’endométriose entre vagin et tube digestif : quel organe risque l’infiltration ?",
    ["Rectum"],
    ["Selles douloureuses au moment des règles", "IRM"],
    "Organe",
    "L’échoendoscopie précise la profondeur atteinte.",
    ("HAS-CNGOF · Prise en charge de l’endométriose (2017)", "https://www.has-sante.fr"), saisie=unique("+Rectum", "Estomac", "Cæcum", "Duodénum")))
C(Carte("v71-040-07", "040-07", "mecanismes", "Une alarme qui sonne à vide", "unique", 1,
    "Douleur depuis dix ans sans lésion évolutive : quel rôle utile a-t-elle perdu ?",
    ["Fonction d’alarme"],
    ["Signal sans utilité", "Devenue une maladie"],
    "Rôle",
    "Elle devient une maladie en soi.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Fonction d’alarme", "Intensité variable", "Caractère désagréable", "Composante émotionnelle")))
C(Carte("v71-040-08", "040-07", "sante-publique", "Plus un symptôme", "unique", 2,
    "Algies pelviennes de plus de six mois : quel statut leur reconnaît-on ?",
    ["Maladie à part entière"],
    ["Prise en charge globale", "Équipe pluridisciplinaire"],
    "Statut",
    "La prise en charge est globale, à plusieurs.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Maladie à part entière", "Symptôme simulé", "Réaction passagère", "Complication rare de l’endométriose")))
C(Carte("v71-040-09", "040-07", "medicaments", "Un vieux comprimé à petite dose", "unique", 2,
    "Douleur pelvienne amplifiée par le système nerveux, sommeil haché : quel tricyclique proposer ?",
    ["Amitriptyline"],
    ["10 mg le soir au début", "Voies descendantes renforcées"],
    "Médicament",
    "On débute vers 10 mg le soir.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Amitriptyline", "Clozapine", "Méprobamate", "Halopéridol")))
C(Carte("v71-040-10", "040-07", "prises-en-charge", "Ne pas tout attribuer au passé", "unique", 1,
    "Endométriose suivie, douleur brutale inhabituelle ce matin : quelle démarche ?",
    ["Rechercher une cause nouvelle"],
    ["β-hCG et échographie", "Torsion, GEU, infection"],
    "Démarche",
    "On pense à la torsion, à la GEU, à l’infection.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Rechercher une cause nouvelle", "Augmenter le traitement hormonal sans examen", "Rassurer par téléphone", "Adresser au psychologue")))
C(Carte("v71-040-11", "040-07", "mecanismes", "Un volume réglé trop fort", "unique", 2,
    "Effleurement devenu douloureux, vessie et côlon irritables, imagerie normale : quel phénomène nerveux ?",
    ["Sensibilisation centrale"],
    ["Amplification par la moelle et le cerveau", "Fibromyalgie, côlon irritable associés"],
    "Mécanisme",
    "La moelle et le cerveau amplifient le message.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Sensibilisation centrale", "Compression radiculaire", "Inflammation péritonéale", "Neuropathie des petites fibres diabétique")))
C(Carte("v71-040-12", "040-04", "biologie", "Avant l’échographie", "unique", 1,
    "Femme de 28 ans, douleur pelvienne brutale : quel dosage ne pas oublier ?",
    ["Dosage des hCG"],
    ["Grossesse extra-utérine à écarter", "Même sous contraception"],
    "Dosage",
    "Une contraception n’écarte pas la grossesse.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Dosage des hCG", "Dosage de la prolactine", "Dosage du CA 125", "Dosage de la TSH")))
C(Carte("v71-040-13", "040-04", "prises-en-charge", "Un ovaire à sauver", "unique", 1,
    "Douleur pelvienne en coup de poignard, vomissements, kyste ovarien : quel geste sans attendre ?",
    ["Cœlioscopie en urgence"],
    ["Doppler normal n’écarte rien", "Détorsion conservatrice"],
    "Geste",
    "On détord l’ovaire en le conservant.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Cœlioscopie en urgence", "Contrôle échographique à 3 mois", "Pilule pendant un cycle", "Ponction par voie vaginale")))
C(Carte("v71-040-14", "040-06", "biologie", "Un tube avant la sonde", "unique", 1,
    "Douleur pelvienne et métrorragies, test urinaire douteux : que doser ?",
    ["hCG plasmatiques"],
    ["Grossesse extra-utérine à exclure", "Évolution à 48 heures"],
    "Dosage",
    "Le dosage est répété à 48 heures si besoin.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+hCG plasmatiques", "FSH plasmatique", "Progestérone urinaire", "Prolactine plasmatique")))
C(Carte("v71-040-15", "040-06", "complications", "Pendant un rapport", "unique", 2,
    "Douleur pelvienne soudaine après un rapport, épanchement, test de grossesse négatif : quelle cause ?",
    ["Rupture hémorragique de kyste"],
    ["Seconde moitié du cycle", "Surveillance de l’hémoglobine"],
    "Cause",
    "Un traitement anticoagulant aggrave le saignement.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Rupture hémorragique de kyste", "Endométrite aiguë", "Fibrome en nécrobiose", "Salpingite chronique")))
C(Carte("v71-040-16", "040-01", "maladies", "Le danger d’abord", "unique", 6,
    "Métrorragies, douleur latérale, retard de règles de dix jours : que redouter ?",
    ["Une grossesse extra-utérine"],
    ["Bêta-hCG", "Échographie"],
    "Diagnostic",
    "Toute femme en âge de procréer avec douleur a un test de grossesse.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Une grossesse extra-utérine", "Une endométriose", "Une dysovulation", "Un polype")))
C(Carte("v71-040-17", "040-01", "signes", "Quand l’amour fait mal", "unique", 6,
    "Endométriose profonde : quel symptôme lors de l’intimité ?",
    ["Des douleurs aux rapports"],
    ["Dyspareunie", "Positionnelle"],
    "Symptôme",
    "Une forme profonde évoque une atteinte des ligaments utéro-sacrés.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Des douleurs aux rapports", "Des pertes fétides", "Une absence de libido", "Une sécheresse isolée")))
C(Carte("v71-040-18", "040-09", "imagerie", "À côté de l’ovaire", "unique", 6,
    "Utérus vide à 2 000 UI/L d’hCG : quelle image échographique confirme la GEU ?",
    ["Une masse latéro-utérine"],
    ["Épanchement", "Cocarde"],
    "Image",
    "Un épanchement du Douglas renforce la suspicion.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Une masse latéro-utérine", "Un sac intra-utérin", "Un kyste folliculaire", "Un stérilet en place")))
C(Carte("v71-040-19", "040-05", "biologie", "Le bon écouvillon", "unique", 7,
    "PCR gonocoque et chlamydia chez une femme symptomatique : quel site prélever au spéculum ?",
    ["Endocol"],
    ["Cellules cylindriques", "Écouvillon tourné sur place"],
    "Site",
    "L’autoprélèvement vaginal suffit au dépistage.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Endocol", "Exocol", "Vessie", "Trompe")))
C(Carte("v71-040-20", "040-09", "imagerie", "Une roue sur l’écran", "unique", 6,
    "Trompe distendue à franges épaissies, douleur fébrile : quelle infection ?",
    ["Salpingite"],
    ["Roue dentée", "Pyosalpinx"],
    "Infection",
    "Une image normale ne l’élimine pas.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Salpingite", "Cystite", "Vaginose", "Bartholinite")))
C(Carte("v71-040-21", "040-02", "complications", "Du pelvis au foie", "unique", 6,
    "Quelle infection pelvienne se complique de périhépatite ?",
    ["Salpingite aiguë"],
    ["Chlamydia trachomatis", "Douleur de l’hypochondre droit"],
    "Infection",
    "C’est le syndrome de Fitz-Hugh-Curtis.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Salpingite aiguë", "Cystite aiguë", "Vaginose bactérienne", "Bartholinite aiguë")))
C(Carte("v71-040-22", "040-01", "seuils", "Le seuil des trois mois", "unique", 6,
    "Douleur pelvienne chronique : à partir de quelle ancienneté emploie-t-on ce terme ?",
    ["Plus de 3 mois"],
    ["Permanente ou cyclique", "Retentissement fréquent"],
    "Ancienneté",
    "Avant ce délai, la douleur est dite aiguë.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Plus de 3 mois", "Plus de 3 jours", "Plus de 3 semaines", "Plus de 3 ans")))
C(Carte("v71-040-23", "040-09", "imagerie", "Un flux qui trompe", "unique", 5,
    "Torsion d’ovaire : quel résultat du Doppler n’élimine pas le diagnostic ?",
    ["Flux ovarien présent"],
    ["Double vascularisation", "Cœlioscopie si doute"],
    "Résultat",
    "C’est la clinique qui décide de l’exploration.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+Flux ovarien présent", "Flux ovarien absent", "Flux utérin inversé", "Flux aortique accéléré")))
C(Carte("v71-040-24", "040-09", "imagerie", "Un utérus en résonance", "unique", 5,
    "Douleurs cycliques, nodule du torus : quelle imagerie cartographie l’endométriose profonde ?",
    ["IRM"],
    ["Après l’échographie", "Lecteur entraîné"],
    "Imagerie",
    "L’échographie par un référent est l’autre examen clé.",
    ("CNGOF · Référentiel de gynécologie, item 40 Algies pelviennes chez la femme", "https://cngof.fr"), saisie=unique("+IRM", "Radiographie du bassin", "Scanner sans injection", "Hystérographie")))
