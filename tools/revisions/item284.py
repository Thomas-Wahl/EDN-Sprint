"""Item 284 · Colopathie fonctionnelle (syndrome de l’intestin irritable)."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CDU = ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 284 Colopathie fonctionnelle", "https://www.snfge.org")
ROME = ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031")
SNFGE = ("SNFGE · Recommandations françaises sur la prise en charge du syndrome de l’intestin irritable, 2022", "https://www.snfge.org")

LOT = Lot(items=[284], theme={284: "gastro"}, icone={284: "stomach"}, etiquette={284: "Intestin irritable"})
C = LOT.cartes.append

C(Carte("sii-sous-types", "284-01", "maladies", "Sous-types du SII", "match", 2,
    "Associez chaque sous-type de SII à sa définition.",
    ["SII-C → selles dures prédominantes"],
    ["Bristol", "Transit"],
    "Sous-types",
    "Le syndrome de l’intestin irritable (SII) est un trouble fonctionnel intestinal associant douleurs abdominales chroniques et troubles du transit, sans lésion organique. Sous-types selon l’échelle de Bristol (pourcentage de selles anormales les jours de selles anormales) : SII-C (constipation, selles dures type 1-2 > 25 %), SII-D (diarrhée, selles molles type 6-7 > 25 %), SII-M (mixte, les deux > 25 %), SII-NC (non classé).",
    ROME, saisie=appariement(("SII-C", "Selles dures prédominantes"), ("SII-D", "Selles liquides prédominantes"), ("SII-M", "Alternance de selles dures et liquides"), ("SII-NC", "Non classable selon Bristol"))))
C(Carte("sii-rome", "284-02", "scores", "Critères de Rome IV", "multi", 1,
    "Critères de Rome IV du syndrome de l’intestin irritable ?",
    ["Douleur ≥ 1 jour par semaine depuis 3 mois"],
    ["Transit", "Durée"],
    "Rome IV",
    "Rome IV (2016) : douleur abdominale récurrente, au moins 1 jour par semaine en moyenne au cours des 3 derniers mois, associée à au moins 2 critères parmi : liée à la défécation, associée à une modification de la fréquence des selles, associée à une modification de la forme des selles ; symptômes débutés depuis au moins 6 mois. Divergence : Rome III (2006) acceptait « douleur ou inconfort » au moins 3 jours par mois et une douleur « soulagée » par la défécation ; beaucoup de documents citent encore ces critères.",
    ROME, saisie=multiple("+Douleur au moins un jour par semaine", "+Évolution sur les 3 derniers mois", "+Début depuis au moins 6 mois", "+Lien avec la défécation", "Inconfort sans douleur suffisant", "Rectorragies associées")))
C(Carte("sii-rome-ancien", "284-02", "scores", "Critères de Rome IV", "sort", 3,
    "Critère du SII : Rome III ou Rome IV ?",
    ["Inconfort abdominal : Rome III"],
    ["2006", "2016"],
    "Ancien ou actuel",
    "Rome III (2006) : douleur ou inconfort abdominal au moins 3 jours par mois, améliorés par la défécation. Rome IV (2016) : douleur seule (l’inconfort a été retiré, trop vague), au moins 1 jour par semaine, « liée » à la défécation (amélioration ou aggravation). Rome IV est plus restrictif et réduit la prévalence estimée de moitié environ.",
    ROME, saisie=tri("Rome III", "Rome IV", a=["Inconfort abdominal accepté", "Au moins 3 jours par mois", "Amélioration par la défécation"], b=["Douleur obligatoire", "Au moins 1 jour par semaine", "Douleur liée à la défécation"])))
C(Carte("sii-prevalence", "284-03", "sante-publique", "Prévalence du SII", "truefalse", 3,
    "Épidémiologie du syndrome de l’intestin irritable : vrai ou faux ?",
    ["Prévalence ≈ 5 % selon Rome IV"],
    ["Femme", "Qualité de vie"],
    "Épidémiologie",
    "Prévalence ≈ 5 % en population générale selon Rome IV (≈ 10 % selon Rome III), prédominance féminine, surtout entre 20 et 50 ans. Retentissement majeur sur la qualité de vie (comparable à des maladies organiques chroniques), absentéisme, consommation de soins et examens répétés, comorbidités anxiodépressives et autres troubles fonctionnels (fibromyalgie, dyspepsie, céphalées). Pas de risque accru de cancer ni de surmortalité.",
    CDU, saisie=vrai_faux("V Il touche davantage les femmes | Il touche davantage les hommes", "V La qualité de vie est très altérée | La qualité de vie est préservée", "V Les troubles anxieux sont fréquemment associés | Les troubles anxieux y sont rares", "F Il augmente le risque de cancer colorectal | Il n’augmente pas le risque de cancer colorectal", "F Il touche moins de 0,1 % de la population | Il touche environ 5 à 10 % de la population")))
C(Carte("sii-clinique", "284-04", "signes", "Caractéristiques cliniques", "multi", 2,
    "Caractéristiques cliniques évocatrices d’un SII ?",
    ["Douleur, ballonnement, transit irrégulier, examen normal"],
    ["Chronicité", "Extradigestif"],
    "Clinique",
    "SII : douleurs abdominales chroniques fluctuantes, souvent coliques (cadre colique, fosses iliaques), ballonnement (très fréquent), troubles du transit, sensation d’exonération incomplète, mucus possible sans sang, symptômes diurnes, aggravés par le stress et les repas, évolution chronique par poussées, bon état général, examen clinique normal. Signes extradigestifs fréquents : fatigue, céphalées, fibromyalgie, troubles urinaires, dyspareunie.",
    CDU, saisie=multiple("+Ballonnement abdominal", "+Évolution chronique par poussées", "+Examen clinique normal", "+Aggravation par le stress", "Réveils nocturnes par la diarrhée", "Amaigrissement progressif")))
C(Carte("sii-alarme", "284-05", "signes", "Signes d’alarme", "multi", 1,
    "Signes d’alarme imposant une coloscopie devant des troubles fonctionnels ?",
    ["Âge > 50 ans, rectorragies, amaigrissement, anémie"],
    ["Organicité", "Antécédents"],
    "Alarme",
    "Coloscopie si : début des symptômes après 50 ans, rectorragies, anémie (ferriprive), amaigrissement inexpliqué, symptômes nocturnes, fièvre, masse abdominale, syndrome inflammatoire biologique, antécédents familiaux de cancer colorectal ou de MICI, modification récente des symptômes chez un patient connu, diarrhée persistante (biopsies pour colite microscopique).",
    CDU, saisie=multiple("+Début après 50 ans", "+Rectorragies", "+Anémie ferriprive", "+Antécédent familial de cancer colorectal", "Ballonnement postprandial", "Douleur soulagée par la défécation")))
C(Carte("sii-coloscopie", "284-06", "imagerie", "Coloscopie : indications et modalités", "truefalse", 2,
    "Modalités de la coloscopie : vrai ou faux ?",
    ["Préparation colique, anesthésie, consentement éclairé"],
    ["Préparation", "Risque"],
    "Coloscopie",
    "La coloscopie n’est pas systématique dans un SII typique sans signe d’alarme avant 50 ans. Modalités : information orale et écrite sur les risques (perforation ≈ 1/1 000, hémorragie surtout après polypectomie, risques anesthésiques), consentement, consultation d’anesthésie (anesthésie générale le plus souvent), préparation colique (PEG, régime sans résidus), gestion des anticoagulants. Biopsies coliques étagées en cas de diarrhée, même sur muqueuse normale.",
    CDU, saisie=vrai_faux("V Une préparation colique est nécessaire | Une préparation colique est inutile", "V Le risque de perforation existe | Elle ne comporte pas de risque de perforation", "V Des biopsies étagées se font si diarrhée | Les biopsies sont inutiles en cas de diarrhée", "F Elle est systématique dans tout SII | Elle n’est pas systématique dans le SII", "F Aucune information n’est requise | Une information préalable est obligatoire")))
C(Carte("sii-differentiels", "284-07", "etiologies", "Diagnostics différentiels", "match", 3,
    "Associez chaque diagnostic différentiel à l’examen pour l’éliminer.",
    ["Maladie cœliaque → IgA anti-transglutaminase"],
    ["Biologie", "Selles"],
    "Différentiels",
    "Biologie minimale : NFS, CRP. Selon la présentation : IgA anti-transglutaminase avec IgA totales (maladie cœliaque, SII-D ou -M), TSH (dysthyroïdie), calprotectine fécale (MICI), coloscopie avec biopsies (cancer colorectal, colite microscopique), parasitologie des selles (giardiose), test respiratoire ou éviction (intolérance au lactose), échographie pelvienne (endométriose, cancer de l’ovaire chez la femme > 50 ans avec ballonnement récent). Toujours chercher une cause médicamenteuse.",
    SNFGE, saisie=appariement(("Maladie cœliaque", "IgA anti-transglutaminase"), ("MICI", "Calprotectine fécale"), ("Colite microscopique", "Biopsies coliques étagées"), ("Dysthyroïdie", "TSH"))))
C(Carte("sii-traitement", "284-08", "prises-en-charge", "Prise en charge du SII", "multi", 1,
    "Principes de prise en charge du syndrome de l’intestin irritable ?",
    ["Relation, explication, antispasmodiques, régime"],
    ["Alliance", "Diététique"],
    "Traitement",
    "Relation médecin-malade de confiance, explication du mécanisme (hypersensibilité viscérale, axe intestin-cerveau), réassurance, éviter la multiplication des examens. Traitements symptomatiques : antispasmodiques (phloroglucinol, trimébutine, pinavérium), laxatifs osmotiques (macrogol) si constipation, lopéramide si diarrhée, fibres solubles (psyllium), régime pauvre en FODMAP encadré par une diététicienne, activité physique. Formes réfractaires : antidépresseurs à faible dose (tricycliques), hypnose, thérapies cognitivo-comportementales. Éviter les opioïdes et les régimes d’éviction non encadrés.",
    SNFGE, saisie=multiple("+Antispasmodiques", "+Régime pauvre en FODMAP", "+Antidépresseur tricyclique à faible dose", "+Hypnose", "Coloscopies répétées pour rassurer", "Opioïdes au long cours")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "sii-sous-types": "edn-284-01-v58",
    "sii-rome": "edn-284-02-v58",
    "sii-prevalence": "lot-284-03",
    "sii-clinique": "lot-284-04",
    "sii-alarme": "lot-284-05",
    "sii-coloscopie": "lot-284-06",
    "sii-differentiels": "lot-284-07",
    "sii-traitement": "lot-284-08"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("sii-v-ttt", "284-08", "prises-en-charge", "Prise en charge du SII", "single", 5,
    "Syndrome de l’intestin irritable, douleurs et ballonnements : traitement de première ligne ?",
    ["Antispasmodique"],
    ["Douleur", "Spasme", "Symptomatique"],
    "Traitement simple",
    "SII : relation médecin-malade, explication de la maladie bénigne, antispasmodiques en première ligne pour la douleur, régime pauvre en FODMAPs, activité physique, laxatifs osmotiques ou ralentisseurs selon le transit, puis antidépresseurs à faible dose, hypnose ou TCC si échec.",
    CDU, saisie=unique("+Antispasmodique", "Corticothérapie orale", "Antibiothérapie prolongée", "Colectomie segmentaire")))
C(Carte("sii-w-clin", "284-04", "signes", "Clinique du SII", "single", 6,
    "Syndrome de l’intestin irritable : évolution des douleurs avec la défécation ?",
    ["Soulagées ou modifiées"],
    ["Selles", "Exonération", "Rome IV"],
    "Lien avec les selles",
    "SII (Rome IV) : douleur abdominale récurrente ≥ 1 j/semaine depuis 3 mois, associée à ≥ 2 critères : liée à la défécation, changement de fréquence des selles, changement d’aspect des selles. Ballonnements fréquents.",
    ROME, saisie=unique("+Soulagées ou modifiées", "Aggravées par le jeûne", "Nocturnes et réveillantes", "Indépendantes du transit intestinal")))
C(Carte("sii-w-colo", "284-05", "signes", "Coloscopie devant des troubles fonctionnels", "single", 6,
    "Troubles du transit évocateurs de SII : âge imposant une coloscopie ?",
    ["Après 50 ans"],
    ["Début récent", "Alarme", "Dépistage"],
    "Âge",
    "Coloscopie si signes d’alarme : début après 50 ans, rectorragies, anémie, amaigrissement, symptômes nocturnes, antécédent familial de cancer colorectal ou de MICI, masse abdominale.",
    SNFGE, saisie=unique("+Après 50 ans", "Avant 20 ans", "Après 30 ans", "Après 80 ans")))
C(Carte("sii-w-def", "284-01", "maladies", "Définition du SII", "single", 6,
    "SII : définition du sous-type à prédominance diarrhéique (Rome IV) ?",
    ["Selles liquides > 25 % des jours"],
    ["Bristol 6-7", "Sous-type", "Transit"],
    "Échelle de Bristol",
    "Sous-types de SII (Rome IV, jours avec selles anormales) : SII-C (Bristol 1-2 > 25 % et 6-7 < 25 %), SII-D (Bristol 6-7 > 25 % et 1-2 < 25 %), SII-M (les deux > 25 %), SII-U (non classé).",
    ROME, saisie=unique("+Selles liquides > 25 % des jours", "Selles dures > 25 % des jours", "Alternance de diarrhée", "Selles normales sur la majorité des jours")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("sii-u-pec1", "284-08", "prises-en-charge", "Prise en charge du SII", "multi", 5,
    "Syndrome de l’intestin irritable : principes de la prise en charge ?",
    ["Explication de la maladie bénigne", "Relation de confiance", "Limiter les examens", "Thérapies cognitivo-comportementales"],
    ["Éducation", "Alliance", "Psychothérapie"],
    "Principes",
    "Prise en charge du SII : relation médecin-malade de confiance, explication d’une maladie bénigne, éviter la multiplication des examens, traitement symptomatique (antispasmodiques, régime pauvre en FODMAP encadré), thérapies cognitivo-comportementales, hypnose ; éviter les régimes d’éviction non encadrés.",
    SNFGE, saisie=multiple("+Explication de la maladie bénigne", "+Relation de confiance", "+Limiter les examens", "+Thérapies cognitivo-comportementales", "Coloscopie annuelle", "Régimes d’éviction stricts non encadrés")))
C(Carte("sii-u-pec2", "284-08", "medicaments", "Traitement symptomatique", "single", 5,
    "SII douloureux malgré les antispasmodiques : traitement de deuxième ligne ?",
    ["Antidépresseur à faible dose"],
    ["Tricyclique", "Neuromodulation", "Douleur"],
    "Seconde ligne",
    "Les antispasmodiques sont le traitement de première intention de la douleur du SII ; les antidépresseurs à faible dose se discutent en seconde ligne.",
    SNFGE, saisie=unique("+Antidépresseur à faible dose", "Opioïde fort", "Corticoïde oral", "Antibiotique au long cours en continu")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("sii-s-clin1", "284-04", "signes", "Critères de Rome IV", "single", 5,
    "Critères de Rome IV : fréquence minimale de la douleur abdominale ?",
    ["1 jour par semaine"],
    ["3 derniers mois", "Récurrente", "Défécation"],
    "Critères",
    "SII (Rome IV) : douleur abdominale récurrente ≥ 1 jour par semaine en moyenne sur les 3 derniers mois, associée à ≥ 2 critères : liée à la défécation, associée à une modification de la fréquence ou de la consistance des selles ; ballonnement, exonération incomplète, mucus possible sans sang.",
    ROME, saisie=unique("+1 jour par semaine", "1 jour par mois", "Chaque jour depuis au moins 1 an", "1 jour par trimestre")))
C(Carte("sii-s-clin2", "284-04", "signes", "Clinique du SII", "truefalse", 5,
    "Symptômes de l’intestin irritable : vrai ou faux ?",
    ["Mucus possible, pas de sang"],
    ["Exonération", "Ballonnement", "Examen normal"],
    "Clinique",
    "SII : douleur liée à la défécation, troubles du transit, ballonnement, sensation d’exonération incomplète, mucus possible sans sang ; examen clinique normal.",
    ROME, saisie=vrai_faux("V Du mucus dans les selles est possible | Du mucus dans les selles oriente vers un cancer",
                           "V L’exonération incomplète est fréquente | L’exonération incomplète oriente vers un cancer",
                           "V L’examen clinique est normal | Une masse abdominale est habituelle")))
C(Carte("sii-s-alar1", "284-05", "signes", "Signes d’alarme", "single", 5,
    "Patient suivi pour SII : symptôme justifiant une coloscopie ?",
    ["Symptômes nocturnes"],
    ["Réveil", "Organicité", "Nuit"],
    "Alarme",
    "Signes d’alarme imposant une coloscopie : âge > 50 ans, rectorragies, amaigrissement, symptômes nocturnes, anémie, syndrome inflammatoire biologique, antécédent familial de cancer colorectal, modification récente des symptômes chez un patient connu ; biopsies pour colite microscopique si diarrhée.",
    SNFGE, saisie=unique("+Symptômes nocturnes", "Ballonnement postprandial", "Soulagement par la défécation", "Stress professionnel")))
C(Carte("sii-s-alar2", "284-05", "biologie", "Colite microscopique", "single", 6,
    "Diarrhée chronique, coloscopie macroscopiquement normale : geste à réaliser ?",
    ["Biopsies coliques étagées"],
    ["Histologie", "Lymphocytes", "Collagène"],
    "Organicité",
    "Devant une diarrhée chronique, la coloscopie doit comporter des biopsies coliques étagées même si la muqueuse paraît normale, pour rechercher une colite microscopique (lymphocytaire ou collagène).",
    SNFGE, saisie=unique("+Biopsies coliques étagées", "Arrêt de l’examen sans prélèvement", "Lavement baryté complémentaire", "Coloscopie virtuelle")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("sii-f-def1", "284-01", "seuils", "SII : selles molles", "single", 6,
    "SII à prédominance diarrhéique (Rome IV) : types de Bristol dominants ?",
    ["6-7"],
    ["Échelle", "Consistance"],
    "Sous-type",
    "SII : trouble fonctionnel intestinal associant douleurs abdominales chroniques (≥ 1 jour par semaine sur 3 mois) et troubles du transit ; sous-types selon l’échelle de Bristol : SII-D (selles molles type 6-7 > 25 %, dures < 25 %), SII-C, SII-M, SII-I.",
    ROME, saisie=unique("+6-7", "1-2", "3-4", "4-5")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("sii-n-rom1", "284-02", "scores", "Critères de Rome IV", "multiple", 5,
    "SII selon Rome IV : critères associés à la douleur ?",
    ["Liée à la défécation", "Fréquence des selles modifiée", "Aspect des selles modifié"],
    ["Hebdomadaire", "Trois mois"],
    "Critères",
    "Rome IV (2016) : douleur abdominale au moins 1 jour par semaine sur les 3 derniers mois (début ≥ 6 mois), associée à au moins 2 critères parmi : liée à la défécation, associée à une modification de la fréquence des selles, ou de leur aspect. Rome III (inconfort, jugé trop vague) est encore cité ; Rome IV réduit la prévalence estimée de moitié environ.",
    ROME, saisie=multiple("+Liée à la défécation", "+Fréquence des selles modifiée", "+Aspect des selles modifié", "Rectorragies", "Amaigrissement")))
C(Carte("sii-n-rom2", "284-02", "scores", "Rome III et Rome IV", "single", 5,
    "Rome IV : terme de Rome III supprimé ?",
    ["Inconfort"],
    ["Vague", "Prévalence"],
    "Changement",
    "Rome IV (2016) a supprimé le terme « inconfort », jugé trop vague, pour ne retenir que la douleur ; la prévalence estimée baisse de moitié environ.",
    ROME, saisie=unique("+Inconfort", "Ballonnement", "Douleur", "Constipation")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("sii-m-dd1", "284-07", "biologie", "Intestin irritable : diagnostics différentiels", "match", 5,
    "Associer diagnostic différentiel du SII et examen",
    ["Associer"],
    ["Élimination", "Alarme"],
    "Différentiels",
    "Biologie minimale (NFS, CRP) ; maladie cœliaque : anticorps anti-transglutaminase ; MICI : calprotectine fécale ; parasitose (Giardia) : parasitologie des selles ; pullulation bactérienne : test respiratoire ; cancer colorectal : coloscopie si signes d’alarme ; cancer de l’ovaire chez la femme > 50 ans avec ballonnement récent : échographie pelvienne. Chercher une cause médicamenteuse.",
    SNFGE, saisie=appariement(("Maladie cœliaque", "Anti-transglutaminase"), ("MICI", "Calprotectine fécale"), ("Giardiase", "Parasitologie des selles"), ("Pullulation bactérienne", "Test respiratoire"))))
C(Carte("sii-m-dd2", "284-07", "maladies", "Ballonnement récent après 50 ans", "single", 5,
    "Femme de {52-70} ans, ballonnement récent : diagnostic à éliminer ?",
    ["Cancer de l’ovaire"],
    ["Pelvis", "Âge"],
    "Différentiel",
    "Ballonnement récent chez une femme de plus de 50 ans : éliminer un cancer de l’ovaire (examen pelvien, échographie, CA-125) avant de retenir un intestin irritable.",
    CDU, saisie=unique("+Cancer de l’ovaire", "Intestin irritable", "Intolérance au lactose", "Constipation de transit")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("sii-a-pre1", "284-03", "sante-publique", "Retentissement du SII", "truefalse", 3,
    "Intestin irritable : retentissement, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Qualité de vie", "Fréquence"],
    "Épidémiologie",
    "Prévalence ≈ 5-10 %, prédominance féminine ; retentissement majeur sur la qualité de vie, comparable à des maladies organiques chroniques ; forte consommation de soins, examens répétés et comorbidités anxiodépressives.",
    ROME, saisie=vrai_faux("V Prédominance féminine | Prédominance masculine", "V Qualité de vie très altérée | Qualité de vie peu altérée", "V Comorbidités anxiodépressives fréquentes | Comorbidités anxiodépressives rares")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("sii-c-pec1", "284-08", "prises-en-charge", "Traitement du SII", "match", 3,
    "Symptôme dominant du SII et traitement : appariez.",
    ["Appariement"],
    ["Intestin", "Symptômes"],
    "Traitement",
    "Douleurs : antispasmodiques, antidépresseurs à faible dose (hypersensibilité viscérale). Constipation : laxatifs osmotiques. Diarrhée : lopéramide. Ballonnements : régime pauvre en FODMAPs encadré. Hypnose et TCC (axe intestin-cerveau).",
    SNFGE, saisie=appariement(("Douleurs", "Antispasmodiques"), ("Constipation", "Laxatifs osmotiques"), ("Diarrhée", "Lopéramide"), ("Hypersensibilité viscérale", "Antidépresseur faible dose"))))
C(Carte("sii-c-pec2", "284-08", "prises-en-charge", "Principes de prise en charge du SII", "truefalse", 3,
    "Syndrome de l’intestin irritable : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Intestin", "Relation"],
    "Principes",
    "Explication des mécanismes (hypersensibilité viscérale, axe intestin-cerveau), relation médecin-patient, éviter la multiplication des examens, éviter les régimes d’éviction non encadrés, traitements symptomatiques selon le symptôme dominant, hypnose et TCC.",
    ROME, saisie=vrai_faux("V Éviter la multiplication des examens | Répéter la coloscopie chaque année", "V Éviction alimentaire encadrée | Éviction alimentaire large libre", "V Hypnose efficace | Hypnose sans intérêt")))
C(Carte("sii-c-pec3", "284-08", "medicaments", "Antidépresseurs dans le SII", "unique", 3,
    "SII douloureux réfractaire : antidépresseur utile ?",
    ["Tricyclique à faible dose"],
    ["Douleur", "Hypersensibilité"],
    "Option",
    "Un antidépresseur tricyclique à faible dose agit sur l’hypersensibilité viscérale, en particulier dans les formes avec diarrhée.",
    SNFGE, saisie=unique("+Tricyclique à faible dose", "IMAO à forte dose", "Lithium", "Antipsychotique")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("sii-n2-col1", "284-05", "signes", "Côlon irritable : signes d’alarme", "multiple", 2,
    "Troubles fonctionnels intestinaux : signes justifiant une coloscopie ?",
    ["Rectorragies", "Amaigrissement", "Début après 50 ans", "Anémie"],
    ["Côlon", "Alarme"],
    "Signes d’alarme",
    "Signes d’alarme : début après 50 ans, rectorragies, amaigrissement, anémie, syndrome inflammatoire biologique, masse abdominale, symptômes nocturnes, antécédent familial de cancer colorectal ou de MICI, modification récente des symptômes. Diarrhée persistante : biopsies pour rechercher une colite microscopique.",
    SNFGE, saisie=multiple("+Rectorragies", "+Amaigrissement", "+Début après 50 ans", "+Anémie", "Ballonnement soulagé par la défécation", "Alternance diarrhée-constipation ancienne")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("sii-s2-typ1", "284-01", "maladies", "SII : sous-types", "truefalse", 3,
    "Types d’intestin irritable : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Transit", "Rome IV"],
    "Sous-types",
    "Le syndrome de l’intestin irritable est un trouble fonctionnel intestinal associant douleurs abdominales chroniques (≥ 1 jour par semaine sur 3 mois) et troubles du transit, sans lésion organique. Sous-types selon le pourcentage de selles anormales (échelle de Bristol) les jours de selles anormales : SII-C (constipation), SII-D (diarrhée), SII-M (mixte), non classé.",
    ROME, saisie=vrai_faux("V Sous-types selon Bristol | Sous-types selon la coloscopie", "V Sans lésion organique | Avec lésion inflammatoire", "V SII-M : mixte | SII-M : maladie de Crohn")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("sii-a3-bio1", "284-05", "prises-en-charge", "Coloscopie normale : biopsies", "unique", 2,
    "Diarrhée chronique, coloscopie normale : but des biopsies étagées ?",
    ["Colite microscopique"],
    ["Côlon", "Diarrhée"],
    "Biopsies",
    "Signes d’alarme imposant une coloscopie : âge > 50 ans, rectorragies, amaigrissement, anémie, symptômes nocturnes, masse abdominale, syndrome inflammatoire biologique, antécédent familial de cancer colorectal, modification récente des symptômes chez un patient connu, diarrhée persistante. Coloscopie normale avec diarrhée : biopsies coliques étagées pour rechercher une colite microscopique.",
    CDU, saisie=unique("+Colite microscopique", "Diverticulose sigmoïdienne", "Polype hyperplasique", "Hémorroïdes internes")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("sii-c3-rome1", "284-01", "signes", "Rome IV : fréquence", "unique", 2,
    "Critères de Rome IV du SII : fréquence de la douleur ?",
    ["Au moins 1 jour par semaine"],
    ["Intestin", "Douleur"],
    "Fréquence",
    "Le syndrome de l’intestin irritable est un trouble fonctionnel intestinal associant douleur abdominale récurrente (≥ 1 jour par semaine sur 3 mois, début ≥ 6 mois) et troubles du transit (liée à la défécation, changement de fréquence ou de consistance des selles) ; sous-types selon le pourcentage de selles anormales les jours de selles anormales (Bristol).",
    ROME, saisie=unique("+Au moins 1 jour par semaine", "Au moins 1 jour par mois", "Quotidienne depuis 1 an", "Au moins 3 jours par semaine pendant 1 semaine")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("sii-g3-crit1", "284-05", "maladies", "SII : critères de Rome IV", "truefalse", 2,
    "Syndrome de l’intestin irritable, critères de Rome IV : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Intestin", "Fonctionnel"],
    "Rome IV",
    "Syndrome de l’intestin irritable (Rome IV) : douleur abdominale récurrente au moins 1 jour par semaine en moyenne sur les 3 derniers mois, associée à au moins deux critères : liée à la défécation, changement de fréquence des selles, changement de consistance ; début ≥ 6 mois ; signes d’alarme imposant une coloscopie.",
    ROME, saisie=vrai_faux("V Douleur liée à la défécation | Douleur sans lien avec la défécation", "V Début des symptômes depuis au moins 6 mois | Début depuis moins de 15 jours", "F Rectorragies compatibles avec le diagnostic | Rectorragies imposant des explorations")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("sii-h3-sous1", "284-01", "maladies", "SII : sous-types", "match", 2,
    "Associer chaque sous-type de SII à sa définition",
    ["Appariement"],
    ["Intestin", "Transit"],
    "Rome IV",
    "SII (Rome IV) : douleurs abdominales récurrentes associées aux troubles du transit, début ≥ 6 mois ; sous-types selon le pourcentage de selles anormales les jours de selles anormales (Bristol) : SII-C selles dures type 1-2 > 25 % ; SII-D selles molles type 6-7 > 25 % ; SII-M les deux > 25 %.",
    ROME, saisie=appariement(("SII-C", "Selles dures type 1-2 > 25 %"), ("SII-D", "Selles molles type 6-7 > 25 %"), ("SII-M", "Les deux types > 25 %"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("sii-m3-col1", "284-05", "prises-en-charge", "Intestin irritable : coloscopie", "multiple", 2,
    "Symptômes d’intestin irritable : signes d’alarme imposant une coloscopie ?",
    ["Rectorragies", "Anémie", "Antécédent familial de cancer colorectal"],
    ["Côlon", "Alarme"],
    "Coloscopie",
    "Syndrome de l’intestin irritable (Rome IV : douleur abdominale récurrente au moins 1 jour par semaine en moyenne sur les 3 derniers mois, liée à la défécation) ; signes d’alarme imposant une coloscopie : âge > 50 ans au début, rectorragies, amaigrissement, anémie, syndrome inflammatoire biologique, symptômes nocturnes, antécédents familiaux de cancer colorectal ou de MICI, modification récente des symptômes chez un patient connu ; coloscopie normale avec diarrhée : biopsies coliques étagées même si la muqueuse paraît normale (colite microscopique).",
    ROME, saisie=multiple("+Rectorragies", "+Anémie", "+Antécédent familial de cancer colorectal", "Ballonnement postprandial", "Douleurs soulagées par la défécation")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("sii-n3-sty1", "284-01", "maladies", "SII : sous-types", "match", 2,
    "Associer chaque profil de selles au sous-type de SII",
    ["Appariement"],
    ["Intestin", "Bristol"],
    "Sous-types",
    "Le SII (Rome IV) associe douleurs abdominales récurrentes (≥ 1 jour par semaine en moyenne sur 3 mois, début ≥ 6 mois) liées à la défécation ou au changement de fréquence ou de consistance des selles ; sous-types selon le pourcentage de selles anormales les jours de selles anormales : SII-C (selles dures type 1-2 > 25 %, molles < 25 %), SII-D (selles molles type 6-7 > 25 %), SII-M (les deux > 25 %), SII-I (non classé).",
    ROME, saisie=appariement(("Selles dures > 25 %, molles < 25 %", "SII-C"), ("Selles molles > 25 %, dures < 25 %", "SII-D"), ("Dures et molles > 25 %", "SII-M"), ("Ni l’un ni l’autre", "SII non classé"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("sii-o3-col1", "284-05", "prises-en-charge", "SII : quand faire une coloscopie ?", "multiple", 2,
    "Symptômes évoquant un SII : signes imposant une coloscopie ?",
    ["Rectorragies", "Anémie", "Début après 50 ans", "Antécédent familial de cancer colorectal"],
    ["Côlon", "Alarme"],
    "Coloscopie",
    "Signes d’alarme imposant une coloscopie : âge > 50 ans au début ou modification récente des symptômes chez un patient connu, rectorragies, amaigrissement, anémie, syndrome inflammatoire biologique, antécédent familial de cancer colorectal ou de MICI, symptômes nocturnes, masse ; si diarrhée, la coloscopie doit comporter des biopsies coliques étagées même si la muqueuse paraît normale (colite microscopique).",
    SNFGE, saisie=multiple("+Rectorragies", "+Anémie", "+Début après 50 ans", "+Antécédent familial de cancer colorectal", "Ballonnements soulagés par la défécation", "Douleurs soulagées par l’émission de gaz")))
C(Carte("sii-o3-rom1", "284-01", "maladies", "SII : critères de Rome IV", "truefalse", 2,
    "Critères de Rome IV du SII : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Intestin", "Critères"],
    "Rome IV",
    "Rome IV : douleurs abdominales récurrentes, ≥ 1 jour par semaine en moyenne sur 3 mois, avec début ≥ 6 mois, associées à au moins 2 critères : liées à la défécation, à un changement de fréquence des selles, à un changement de consistance des selles ; le ballonnement seul ne suffit plus (inconfort supprimé des critères).",
    ROME, saisie=vrai_faux("V Au moins 1 jour par semaine | Au moins 1 jour par mois", "V Début depuis au moins 6 mois | Début depuis 2 semaines", "F Inconfort suffit | Douleur nécessaire")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("sii-q3-rom1", "284-05", "seuils", "SII : critère de fréquence", "unique", 2,
    "Intestin irritable (Rome IV) : fréquence minimale des douleurs abdominales ?",
    ["≥ 1 j/semaine sur 3 mois"],
    ["Intestin", "Douleur"],
    "Critère",
    "Syndrome de l’intestin irritable (Rome IV) : douleur abdominale récurrente au moins 1 jour par semaine en moyenne sur les 3 derniers mois, associée à la défécation ou à une modification de fréquence ou de consistance des selles ; signes d’alarme imposant une coloscopie : âge > 50 ans, rectorragies, amaigrissement, anémie, syndrome inflammatoire biologique, antécédent familial de cancer colorectal, modification récente des symptômes chez un patient connu.",
    ROME, saisie=unique("+≥ 1 j/semaine sur 3 mois", "≥ 1 j/mois sur 6 mois", "Chaque jour depuis 1 mois", "≥ 3 j/semaine sur 12 mois")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("sii-r3-bio1", "284-05", "biologie", "SII : biologie minimale", "multiple", 2,
    "Symptômes d’intestin irritable : examens biologiques minimaux ?",
    ["NFS", "CRP", "Anticorps anti-transglutaminase"],
    ["Côlon", "Bilan"],
    "Biologie",
    "Syndrome de l’intestin irritable (Rome IV) : bilan minimal par NFS, CRP et sérologie de la maladie cœliaque (anticorps anti-transglutaminase IgA) ; coloscopie si signes d’alarme : âge > 50 ans, rectorragies, amaigrissement, anémie, syndrome inflammatoire biologique, antécédent familial de cancer colorectal, modification récente des symptômes chez un patient connu ; coloscopie normale avec diarrhée : biopsies étagées (colite microscopique).",
    CDU, saisie=multiple("+NFS", "+CRP", "+Anticorps anti-transglutaminase", "Gastrinémie", "CA 19-9")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("sii-u3-col1", "284-06", "prises-en-charge", "SII : coloscopie", "multiple", 2,
    "Symptômes évoquant un syndrome de l’intestin irritable : indications de coloscopie ?",
    ["Rectorragies", "Anémie ferriprive", "Amaigrissement"],
    ["Côlon", "Alarme"],
    "Indications",
    "Coloscopie : sous anesthésie générale après préparation colique ; risques (perforation, hémorragie) ; indiquée devant des signes d’alarme (âge > 50 ans, rectorragies, amaigrissement, anémie, antécédent familial de cancer colorectal, début récent) ; biopsies étagées pour rechercher une colite microscopique si diarrhée chronique.",
    CDU, saisie=multiple("+Rectorragies", "+Anémie ferriprive", "+Amaigrissement", "Ballonnements isolés chez un sujet jeune", "Douleurs anciennes calmées par la défécation")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-284-01", "284-02", "signes", "Troubles fonctionnels intestinaux", "unique", 4,
    "Intestin irritable : combien de sous-types selon les selles ?",
    ["4"],
    ["Bristol", "Constipation, diarrhée"],
    "Nombre",
    "SII-C, SII-D, SII mixte et SII non classé.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+4", "1", "2", "9")))
C(Carte("v70-284-02", "284-02", "scores", "Troubles fonctionnels intestinaux", "unique", 4,
    "Quelle échelle décrit la consistance des selles ?",
    ["Échelle de Bristol"],
    ["7 types", "Dessins"],
    "Évaluation",
    "Types 1-2 : constipation ; 3-5 : normal ; 6-7 : diarrhée.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Échelle de Bristol", "Échelle de Beck", "Score de Mayo", "Score de Glasgow-Blatchford")))
C(Carte("v70-284-03", "284-04", "signes", "Troubles fonctionnels intestinaux", "unique", 4,
    "Intestin irritable : quel symptôme fait douter du diagnostic ?",
    ["Rectorragies"],
    ["Signe d’alarme", "Coloscopie"],
    "Sémiologie",
    "Rectorragies, amaigrissement, anémie, début après 50 ans, réveil nocturne : explorer.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Rectorragies", "Ballonnement postprandial", "Mucus dans les selles", "Fatigue")))
C(Carte("v70-284-04", "284-04", "signes", "Troubles fonctionnels intestinaux", "unique", 5,
    "Intestin irritable : quel âge de début rend le diagnostic suspect ?",
    ["Après 50 ans"],
    ["Coloscopie", "Signe d’alarme"],
    "Repère",
    "Des troubles récents après 50 ans imposent de chercher un cancer colorectal.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Après 50 ans", "Vers 20 ans", "À l’adolescence", "Vers 30 ans")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-284-05", "284-02", "biologie", "Intestin irritable", "unique", 6,
    "Diarrhée avec critères de Rome : quel dosage fécal rassure ?",
    ["Calprotectine"],
    ["Inflammation absente", "Sous 50 µg/g"],
    "Biologie",
    "Ajouter les anticorps anti-transglutaminase.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Calprotectine", "Lactoferrine urinaire", "Stéatocrite", "Hémoglobine")))
C(Carte("v70-284-06", "284-04", "signes", "Intestin irritable", "unique", 6,
    "Intestin irritable supposé : quel horaire de diarrhée doit alerter ?",
    ["La nuit"],
    ["Réveil par besoin", "Cause organique"],
    "Sémiologie",
    "Autres alertes : amaigrissement, anémie, rectorragies.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+La nuit", "Le matin", "Après le repas", "Avant un examen")))
C(Carte("v70-284-07", "284-06", "complications", "Coloscopie", "unique", 7,
    "Coloscopie diagnostique : quelle fréquence de perforation ?",
    ["Moins de 1 pour 1 000"],
    ["Plus élevée après polypectomie", "Information du patient"],
    "Seuil",
    "Hémorragie après polypectomie : environ 1 %.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 284 Colopathie fonctionnelle", "https://www.snfge.org"), saisie=unique("+Moins de 1 pour 1 000", "1 pour 10", "1 pour 50", "1 pour 20")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-284-08", "284-07", "signes", "Colopathie fonctionnelle", "unique", 7,
    "Syndrome de l’intestin irritable : quel symptôme n’en fait pas partie ?",
    ["Réveil nocturne par diarrhée"],
    ["Signe d’alarme", "Explorer"],
    "Sémiologie",
    "Aussi sang, amaigrissement.",
    ("SNFGE · Recommandations françaises sur la prise en charge du syndrome de l’intestin irritable, 2022", "https://www.snfge.org"), saisie=unique("+Réveil nocturne par diarrhée", "Stress déclenchant", "Douleur calmée par la selle", "Alternance du transit")))
C(Carte("v71-284-01", "284-02", "imagerie", "Dyspepsie fonctionnelle", "unique", 6,
    "Dyspepsie fonctionnelle : quel examen doit être normal pour l’affirmer ?",
    ["Gastroscopie"],
    ["Rome IV", "H. pylori recherché"],
    "Examen",
    "Plénitude, satiété précoce ou douleur épigastrique depuis des mois, sans lésion visible.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Gastroscopie", "Coloscopie", "Scanner cérébral", "Échographie rénale")))
C(Carte("v71-284-02", "284-02", "signes", "Diarrhée fonctionnelle", "unique", 7,
    "Diarrhée fonctionnelle : quel symptôme manque, à la différence de l’intestin irritable ?",
    ["Douleur abdominale"],
    ["Rome IV", "Évolution chronique"],
    "Symptôme",
    "Sans douleur dominante, on ne parle pas d’intestin irritable. Les selles sont molles dans plus d’un quart des cas.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Douleur abdominale", "Selles molles", "Selles fréquentes", "Urgence")))
C(Carte("v71-284-03", "284-02", "sante-publique", "Vocabulaire des critères", "unique", 7,
    "Ballonnement gênant sans douleur : quel terme vague Rome IV a-t-il retiré ?",
    ["Inconfort"],
    ["Terme mal traduit", "Remplacé par douleur"],
    "Terme",
    "Le mot variait trop selon les langues : seule la douleur abdominale compte désormais.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Inconfort", "Constipation", "Fatigue", "Urgence")))
C(Carte("v71-284-04", "284-02", "scores", "Consistance des selles", "unique", 3,
    "Selles de type 6, molles et déchiquetées : quelle échelle ?",
    ["Échelle de Bristol"],
    ["7 types", "Constipation, diarrhée"],
    "Échelle",
    "Types 1 et 2 pour la constipation, 6 et 7 pour la diarrhée. Elle définit le sous-type du syndrome.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Échelle de Bristol", "Score de Rome", "Échelle de Bishop", "Score de Mayo")))
C(Carte("v71-284-05", "284-02", "biologie", "Trier les diarrhées", "unique", 5,
    "Distinguer maladie inflammatoire et trouble fonctionnel : quel marqueur des selles ?",
    ["Calprotectine"],
    ["Protéine des neutrophiles", "Moins de 50 µg/g"],
    "Marqueur",
    "Normale, elle rend une maladie de Crohn très improbable. Les AINS et les infections la font monter.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Calprotectine", "Élastase", "Sang occulte", "pH fécal")))
C(Carte("v71-284-06", "284-02", "imagerie", "Dyspepsie", "unique", 5,
    "Dyspepsie après 50 ans ou avec amaigrissement : quel examen demander ?",
    ["Gastroscopie"],
    ["Biopsies", "Cancer, ulcère"],
    "Examen",
    "Sans alarme avant 50 ans, on peut d’abord chercher H. pylori par test respiratoire.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Gastroscopie", "Coloscopie", "Transit du grêle", "pH-métrie")))
C(Carte("v71-284-07", "284-02", "signes", "Symptôme obligatoire", "unique", 4,
    "Syndrome de l’intestin irritable : quel symptôme est obligatoire ?",
    ["Douleur abdominale"],
    ["Un jour par semaine", "Rome IV"],
    "Symptôme",
    "Sans elle, on parle de constipation, de diarrhée ou de ballonnement fonctionnels.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Douleur abdominale", "Ballonnement", "Glaires", "Fatigue")))
C(Carte("v71-284-08", "284-02", "scores", "Familles du SII", "unique", 5,
    "Combien de formes du SII distingue-t-on selon l’aspect des selles ?",
    ["4"],
    ["Constipation, diarrhée, mixte", "Échelle de Bristol"],
    "Nombre",
    "La dernière est inclassable. Le sous-type guide le traitement.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+4", "2", "6", "8")))
C(Carte("v71-284-09", "284-08", "medicaments", "Calmer le ventre", "unique", 1,
    "Phloroglucinol, mébévérine, trimébutine : quelle classe ?",
    ["Antispasmodique"],
    ["Douleur du côlon irritable", "Essai d’un mois"],
    "Classe",
    "Un régime pauvre en FODMAP peut s’y ajouter.",
    ("SNFGE · Recommandations françaises sur la prise en charge du syndrome de l’intestin irritable, 2022", "https://www.snfge.org"), saisie=unique("+Antispasmodique", "Antiacide", "Prokinétique", "Antisécrétoire")))
C(Carte("v71-284-10", "284-04", "signes", "Après les toilettes", "unique", 1,
    "Douleurs du syndrome de l’intestin irritable : que deviennent-elles après une selle ?",
    ["Soulagées ou modifiées"],
    ["Transit perturbé", "Un critère de Rome IV"],
    "Évolution",
    "Le lien avec la défécation fait partie des critères.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Soulagées ou modifiées", "Toujours identiques", "Remplacées par des vomissements", "Déplacées dans la poitrine")))
C(Carte("v71-284-11", "284-04", "seuils", "Souvent, mais combien ?", "unique", 2,
    "Douleurs du SII selon Rome IV : quel rythme minimal sur les trois derniers mois ?",
    ["1 jour par semaine"],
    ["Début au moins six mois avant", "Lien avec les selles"],
    "Fréquence",
    "Les symptômes ont débuté au moins six mois plus tôt.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+1 jour par semaine", "2 jours par an", "6 jours par semaine", "1 fois par trimestre")))
C(Carte("v71-284-12", "284-04", "signes", "Un signe qui ne colle pas", "unique", 1,
    "Étiqueté « intestin irritable » : quel symptôme impose une coloscopie ?",
    ["Rectorragies"],
    ["Anémie ou amaigrissement aussi", "MICI ou cancer"],
    "Signe",
    "On évoque alors une MICI ou un cancer.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Rectorragies", "Ballonnements", "Borborygmes", "Selles morcelées")))
C(Carte("v71-284-13", "284-04", "seuils", "Un âge qui inquiète", "unique", 1,
    "Troubles du transit récents : après quel âge ne pas conclure au côlon irritable sans exploration ?",
    ["Après 50 ans"],
    ["Cancer colorectal", "Coloscopie"],
    "Âge",
    "Une coloscopie est alors nécessaire.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Après 50 ans", "Après 18 ans", "Après 25 ans", "Après 12 ans")))
C(Carte("v71-284-14", "284-04", "signes", "Réveillé par le ventre", "unique", 1,
    "Diarrhée motrice ou organique : quel horaire oriente vers une lésion ?",
    ["La nuit"],
    ["Sommeil interrompu", "Bilan à prévoir"],
    "Horaire",
    "Une diarrhée fonctionnelle respecte le sommeil.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+La nuit", "Au réveil", "Après le petit-déjeuner", "Avant un examen")))
C(Carte("v71-284-15", "284-07", "maladies", "Un ventre qui gonfle après la ménopause", "unique", 2,
    "Femme de 63 ans, ballonnements depuis deux mois, jamais avant : quel cancer écarter ?",
    ["Cancer de l’ovaire"],
    ["Échographie pelvienne et CA 125", "Ascite"],
    "Cancer",
    "Une échographie pelvienne s’impose.",
    ("SNFGE · Recommandations françaises sur la prise en charge du syndrome de l’intestin irritable, 2022", "https://www.snfge.org"), saisie=unique("+Cancer de l’ovaire", "Cancer du sein", "Cancer de la thyroïde", "Mélanome")))
C(Carte("v71-284-16", "284-07", "signes", "Ce qui ne colle pas", "unique", 2,
    "Douleurs et transit capricieux depuis des années : quel symptôme oblige à chercher une autre maladie ?",
    ["Réveil nocturne par diarrhée"],
    ["Signe d’alarme", "Coloscopie avec biopsies"],
    "Symptôme",
    "C’est un signe d’alarme.",
    ("SNFGE · Recommandations françaises sur la prise en charge du syndrome de l’intestin irritable, 2022", "https://www.snfge.org"), saisie=unique("+Réveil nocturne par diarrhée", "Ballonnement après le repas", "Douleur calmée par la selle", "Mucus dans les selles")))
C(Carte("v71-284-17", "284-02", "signes", "Plus souvent, ou moins", "unique", 2,
    "SII, critères de Rome IV : quelle modification accompagne la douleur ?",
    ["Une fréquence des selles modifiée"],
    ["Un jour par semaine", "Trois mois"],
    "Critère",
    "Un aspect différent et le lien à la défécation sont les deux autres.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Une fréquence des selles modifiée", "Une couleur des urines modifiée", "Un goût modifié", "Une tension artérielle modifiée")))
C(Carte("v71-284-18", "284-02", "signes", "Soulagé en sortant", "unique", 2,
    "Intestin irritable : à quel acte la douleur est-elle liée selon Rome IV ?",
    ["À la défécation"],
    ["Bristol", "Soulagement ou aggravation"],
    "Acte",
    "Il faut deux critères sur trois.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+À la défécation", "À la miction", "À la déglutition", "À la mastication")))
C(Carte("v71-284-19", "284-06", "seuils", "Un risque à dire", "unique", 6,
    "Information avant une coloscopie sans polype à retirer : quelle probabilité de perforation ?",
    ["Moins de 1 pour 1 000"],
    ["Consentement", "Geste diagnostique"],
    "Probabilité",
    "Elle augmente avec la résection de grosses lésions.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 284 Colopathie fonctionnelle", "https://www.snfge.org"), saisie=unique("+Moins de 1 pour 1 000", "Environ 1 pour 10", "Environ 1 pour 100", "Environ 5 pour 100")))
C(Carte("v71-284-20", "284-08", "prises-en-charge", "Une aide pour la tête et le ventre", "unique", 5,
    "Syndrome de l’intestin irritable rebelle : quelle prise en charge non médicamenteuse ?",
    ["Thérapies cognitivo-comportementales"],
    ["Hypnose", "Axe cerveau-intestin"],
    "Principe",
    "On y recourt après l’échec des traitements de première ligne.",
    ("SNFGE · Recommandations françaises sur la prise en charge du syndrome de l’intestin irritable, 2022", "https://www.snfge.org"), saisie=unique("+Thérapies cognitivo-comportementales", "Cure thermale annuelle", "Jeûne hebdomadaire", "Lavements quotidiens")))
C(Carte("v71-284-21", "284-01", "scores", "Bristol au bout de l’échelle", "unique", 6,
    "SII diarrhéique : quelle part des selles doit être liquide ou molle ?",
    ["Plus de 25 %"],
    ["Rome IV", "Bristol 6 et 7"],
    "Part",
    "Moins d’un quart des selles sont alors dures.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Plus de 25 %", "Plus de 5 %", "Plus de 75 %", "La totalité")))
C(Carte("v71-284-22", "284-01", "signes", "Dur comme des billes", "unique", 6,
    "SII à prédominance constipation (Rome IV) : types de Bristol dominants ?",
    ["1-2"],
    ["Plus d’un quart des selles", "Rome IV"],
    "Types",
    "Les types 6 et 7 définissent la forme diarrhéique.",
    ("Lacy BE et al. Bowel disorders (Rome IV). Gastroenterology 2016;150:1393-407", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+1-2", "3-4", "6-7", "4-5")))
C(Carte("v71-284-23", "284-05", "seuils", "L’âge change la règle", "unique", 6,
    "Transit perturbé sans signe d’alarme : quel âge fait demander une coloscopie ?",
    ["Plus de 50 ans"],
    ["Symptômes récents", "Cancer à écarter"],
    "Âge",
    "Un antécédent familial abaisse cet âge.",
    ("SNFGE · Recommandations françaises sur la prise en charge du syndrome de l’intestin irritable, 2022", "https://www.snfge.org"), saisie=unique("+Plus de 50 ans", "Plus de 20 ans", "Plus de 30 ans", "Plus de 75 ans")))
