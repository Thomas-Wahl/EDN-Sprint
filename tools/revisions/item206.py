"""Item 206 · Épanchement pleural liquidien."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEP = ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr")
BTS = ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784")
LIGHT = ("Light RW et al. Pleural effusions: the diagnostic separation of transudates and exudates. Ann Intern Med 1972;77:507-13", "https://doi.org/10.7326/0003-4819-77-4-507")

LOT = Lot(items=[206], theme={206: "pneumo"}, icone={206: "lungs"}, etiquette={206: "Pleurésie"})
C = LOT.cartes.append

C(Carte("plr-syndrome", "206-01", "signes", "Syndrome pleural liquidien", "multi", 1,
    "Signes d’examen d’un épanchement pleural liquidien ?",
    ["Matité, abolition des vibrations vocales et du murmure vésiculaire"],
    ["Souffle pleurétique", "Frottement"],
    "Examen",
    "Syndrome d’épanchement pleural liquidien : matité déclive, abolition des vibrations vocales, abolition ou diminution du murmure vésiculaire ; souffle pleurétique doux, expiratoire, à la limite supérieure ; frottement pleural au début ou à la résorption. Signes fonctionnels : douleur thoracique augmentée par l’inspiration, toux sèche aux changements de position, dyspnée selon l’abondance.",
    CEP, saisie=multiple("+Matité", "+Abolition des vibrations vocales", "+Abolition du murmure vésiculaire", "Tympanisme", "Vibrations vocales augmentées", "Crépitants en foyer")))
C(Carte("plr-echo", "206-01", "imagerie", "Confirmation de l’épanchement", "single", 2,
    "Examen le plus sensible pour confirmer un petit épanchement pleural au lit ?",
    ["Échographie pleurale"],
    ["Repérage", "Cloisons"],
    "Diagnostic",
    "La radiographie thoracique de face confirme un épanchement d’abondance moyenne (comblement du cul-de-sac à partir d’environ 200 mL, de profil 50 mL). L’échographie pleurale est plus sensible (dès quelques millilitres), réalisable au lit, montre des cloisons (épanchement organisé) et guide la ponction pour la sécuriser. Le scanner thoracique injecté vient ensuite pour l’enquête étiologique.",
    BTS, saisie=unique("+Échographie pleurale", "Radiographie de face debout", "Scintigraphie pulmonaire", "Spirométrie")))
C(Carte("plr-gravite-clin", "206-02", "signes", "Gravité clinique d’une pleurésie", "multi", 1,
    "Signes cliniques de gravité d’un épanchement pleural ?",
    ["Détresse respiratoire, choc, sepsis, déviation trachéale"],
    ["Évacuation urgente", "Tamponnade"],
    "Gravité clinique",
    "Signes de gravité : signes de détresse respiratoire (polypnée > 30, tirage, désaturation, cyanose), signes de choc ou d’hypotension (hémothorax, sepsis), signes de sepsis grave (pleurésie purulente), troubles de conscience, terrain fragile (insuffisance respiratoire chronique). Ils imposent une évacuation pleurale rapide.",
    CEP, saisie=multiple("+Fréquence respiratoire à 35/min", "+Hypotension artérielle", "+Désaturation à 86 %", "Fièvre isolée bien tolérée", "Matité de la base", "Toux sèche aux changements de position")))
C(Carte("plr-gravite-radio", "206-02", "imagerie", "Gravité radiologique", "multi", 2,
    "Signes radiologiques de gravité d’un épanchement pleural ?",
    ["Épanchement complet, déviation médiastinale controlatérale, épanchement bilatéral"],
    ["Poumon blanc", "Compressif"],
    "Gravité radiologique",
    "Gravité radiologique : épanchement de grande abondance ou complet (« poumon blanc »), refoulement du médiastin du côté opposé (épanchement compressif), épanchement bilatéral, épanchement cloisonné ou avec niveau hydroaérique (pyopneumothorax). Un poumon blanc sans déviation médiastinale, voire avec attraction, oriente vers une atélectasie associée (obstruction bronchique, cancer).",
    CEP, saisie=multiple("+Opacité complète de l’hémithorax", "+Médiastin refoulé du côté opposé", "+Épanchement bilatéral", "Comblement isolé du cul-de-sac", "Ligne bordante axillaire", "Opacité de 2 cm de hauteur")))
C(Carte("plr-etiologie", "206-03", "etiologies", "Démarche étiologique : transsudat ou exsudat", "sort", 1,
    "Range chaque cause d’épanchement : transsudat ou exsudat ?",
    ["Transsudat : insuffisance cardiaque, cirrhose, néphrotique ; exsudat : cancer, infection, tuberculose, embolie"],
    ["Critères de Light", "Ponction"],
    "Étiologie",
    "La ponction pleurale exploratrice (sauf contexte évident, comme une insuffisance cardiaque bilatérale typique) distingue transsudat (mécanique : insuffisance cardiaque gauche, cirrhose, syndrome néphrotique, dialyse péritonéale) et exsudat (atteinte pleurale : pleurésie parapneumonique, tuberculose, cancers primitifs et métastatiques, mésothéliome, embolie pulmonaire, maladies systémiques, pancréatite). Enquête : contexte, scanner thoracique injecté, puis thoracoscopie avec biopsies si exsudat sans cause.",
    CEP, saisie=tri("Transsudat", "Exsudat", a=["Insuffisance cardiaque gauche", "Cirrhose", "Syndrome néphrotique"], b=["Pleurésie parapneumonique", "Tuberculose pleurale", "Métastase pleurale", "Mésothéliome"])))
C(Carte("plr-liquide", "206-04", "biologie", "Analyse du liquide pleural", "match", 2,
    "Associe chaque résultat de ponction pleurale à l’orientation.",
    ["Protides > 30 g/L : exsudat ; lymphocytes : tuberculose ou cancer ; pH < 7,2 : drainage"],
    ["Light", "Triglycérides"],
    "Liquide",
    "Exsudat : protides > 30 g/L ou critères de Light (protides pleuraux/sériques > 0,5, LDH pleurales/sériques > 0,6, LDH pleurales > 2/3 de la normale sérique). Formule : prédominance de PNN (infection, embolie), de lymphocytes (tuberculose, cancer, lymphome) ; éosinophilie (air ou sang dans la plèvre, médicaments, parasites). Liquide hémorragique : cancer, embolie, traumatisme (hémothorax si hématocrite pleural > 50 % du sanguin). Chylothorax : triglycérides > 1,1 g/L. pH < 7,20 ou glucose bas : pleurésie compliquée à drainer.",
    LIGHT, saisie=appariement(("Protides pleuraux à 45 g/L", "Exsudat"), ("Lymphocytes à 90 %, ADA élevée", "Tuberculose pleurale"), ("Triglycérides élevés, liquide lactescent", "Chylothorax"), ("pH à 7,05", "Pleurésie à drainer"))))
C(Carte("plr-parapneumonique", "206-05", "signes", "Suspecter une pleurésie au cours d’une pneumonie", "multi", 1,
    "Éléments faisant suspecter une pleurésie au cours d’une pneumonie ?",
    ["Fièvre persistante sous antibiotiques, douleur pleurale, matité, syndrome inflammatoire persistant"],
    ["48-72 heures", "Échographie"],
    "Pleurésie parapneumonique",
    "Au cours d’une infection respiratoire basse, suspecter une pleurésie devant : persistance de la fièvre après 48 à 72 heures d’antibiothérapie adaptée, douleur thoracique pleurale, matité, dyspnée croissante, syndrome inflammatoire persistant ou réascensionnel, altération de l’état général. Faire alors radiographie et échographie pleurale, puis ponction de tout épanchement suffisant.",
    CEP, saisie=multiple("+Fièvre persistante après 72 heures d’antibiotiques", "+Douleur thoracique inspiratoire", "+Matité nouvelle de la base", "CRP qui baisse", "Apyrexie en 24 heures", "Expectoration claire isolée")))
C(Carte("plr-parapneumonique-cas", "206-05", "prises-en-charge", "Pleurésie parapneumonique non compliquée", "truefalse", 2,
    "Pleurésie parapneumonique : vrai ou faux ?",
    ["Ponction systématique si épanchement suffisant ; non compliquée : antibiotiques seuls"],
    ["Liquide clair", "Pneumocoque"],
    "Conduite",
    "Tout épanchement pleural associé à une pneumonie, d’épaisseur suffisante (> 10 mm à l’échographie), doit être ponctionné. Pleurésie parapneumonique non compliquée (liquide clair, pH > 7,20, examen direct négatif) : antibiothérapie seule, comme la pneumonie. Pleurésie compliquée (pH < 7,20, glucose bas, germe à l’examen direct ou en culture) ou purulente : drainage pleural en plus des antibiotiques.",
    BTS, saisie=vrai_faux("V Un épanchement parapneumonique suffisant doit être ponctionné | Un épanchement parapneumonique ne se ponctionne pas", "V Une pleurésie non compliquée se traite par antibiotiques seuls | Une pleurésie non compliquée impose un drainage", "F Un pH à 7,05 permet l’abstention de drainage | Un pH à 7,05 impose un drainage", "F La ponction est contre-indiquée en cas de fièvre | La fièvre n’empêche pas la ponction")))
C(Carte("plr-purulente", "206-06", "maladies", "Pleurésie purulente", "multi", 2,
    "Critères diagnostiques d’une pleurésie purulente ?",
    ["Liquide purulent, germes à l’examen direct ou en culture, pH < 7,2"],
    ["Empyème", "Anaérobies"],
    "Pleurésie purulente",
    "Pleurésie purulente (empyème) : liquide macroscopiquement purulent ou trouble, et/ou bactéries à l’examen direct ou en culture ; un pH < 7,20 (et glucose < 0,4 g/L) définit une pleurésie compliquée à drainer. Germes : streptocoques, anaérobies (terrain éthylique, mauvais état dentaire), staphylocoque doré, entérobactéries. Traitement : antibiothérapie prolongée active sur les anaérobies (amoxicilline-acide clavulanique), drainage pleural avec lavages, kinésithérapie respiratoire, parfois fibrinolytiques intrapleuraux ou chirurgie (thoracoscopie).",
    CEP, saisie=multiple("+Liquide macroscopiquement purulent", "+Germe à l’examen direct", "+Culture positive du liquide", "Protides pleuraux à 20 g/L", "Liquide citrin stérile à pH 7,45", "Prédominance lymphocytaire")))
C(Carte("plr-radio", "206-07", "imagerie", "Radiographie d’un épanchement pleural", "multi", 1,
    "Aspect radiographique de face d’un épanchement pleural libre ?",
    ["Opacité dense, homogène, déclive, limite concave, effaçant la coupole"],
    ["Ligne de Damoiseau", "Comblement du cul-de-sac"],
    "Radiographie",
    "Épanchement libre de moyenne abondance, debout de face : opacité dense, homogène, déclive, sans bronchogramme aérien, effaçant la coupole diaphragmatique et le bord du cœur, à limite supérieure floue concave en haut et en dedans (ligne de Damoiseau). Petite abondance : comblement du cul-de-sac costodiaphragmatique. Grande abondance : opacité complète avec refoulement médiastinal. En décubitus : grisaille diffuse de l’hémithorax.",
    CEP, saisie=multiple("+Opacité homogène déclive", "+Limite supérieure concave", "+Effacement de la coupole", "Bronchogramme aérien", "Opacité systématisée lobaire", "Hyperclarté sans trame")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "plr-syndrome": "edn-206-matite",
    "plr-gravite-clin": "edn-206-mediastin",
    "plr-etiologie": "edn-206-ponction",
    "plr-liquide": "edn-206-light",
    "plr-parapneumonique": "edn-206-parapneumonique",
    "plr-purulente": "edn-206-pus"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("plr-v-light", "206-03", "biologie", "Étiologie d’un épanchement pleural", "single", 6,
    "Liquide pleural : protides à 40 g/L, LDH élevées. Nature ?",
    ["Exsudat"],
    ["Light", "Protides", "Rapport"],
    "Riche",
    "Recherche étiologique : ponction pleurale (aspect, protides, LDH, cytologie, bactériologie, pH, glucose). Exsudat (protides > 30 g/L ou critères de Light) : cancer, infection, tuberculose, embolie pulmonaire, maladie systémique. Transsudat : insuffisance cardiaque, cirrhose, syndrome néphrotique.",
    LIGHT, saisie=unique("+Exsudat", "Transsudat", "Chylothorax", "Hémothorax")))
C(Carte("plr-v-ex", "206-01", "signes", "Examen d’un épanchement pleural", "truefalse", 6,
    "Syndrome d’épanchement pleural liquidien : vrai ou faux ?",
    ["Matité, vibrations et murmure abolis"],
    ["Percussion", "Palpation", "Auscultation"],
    "Triade",
    "Syndrome d’épanchement pleural liquidien : matité déclive, abolition des vibrations vocales et du murmure vésiculaire, parfois souffle pleurétique à la limite supérieure. Confirmation par radiographie ou échographie pleurale (plus sensible).",
    CEP, saisie=vrai_faux("V Les vibrations vocales sont abolies | Les vibrations vocales sont augmentées",
                          "V La percussion retrouve une matité | La percussion retrouve un tympanisme",
                          "F Le murmure vésiculaire est renforcé | Le murmure vésiculaire est aboli")))
C(Carte("plr-v-radio", "206-07", "imagerie", "Radiographie d’un épanchement pleural", "single", 6,
    "Radiographie de face : opacité déclive à limite supérieure concave, en ménisque ?",
    ["Épanchement pleural"],
    ["Damoiseau", "Cul-de-sac", "Homogène"],
    "Opacité déclive",
    "Épanchement pleural libre de face : opacité dense, homogène, déclive, effaçant le cul-de-sac costodiaphragmatique, à limite supérieure concave en haut et en dedans (ligne de Damoiseau), sans bronchogramme aérien ; refoulement médiastinal si abondant.",
    CEP, saisie=unique("+Épanchement pleural", "Pneumopathie lobaire", "Atélectasie", "Pneumothorax")))
C(Carte("plr-w-etio1", "206-03", "biologie", "Recherche étiologique", "single", 6,
    "Épanchement pleural unilatéral inexpliqué : premier geste étiologique ?",
    ["Ponction pleurale exploratrice"],
    ["Liquide", "Analyse", "Thoracentèse"],
    "Geste clé",
    "Épanchement pleural : ponction exploratrice sauf contexte évident de transsudat bilatéral (insuffisance cardiaque) ; analyse : aspect, protides, LDH (critères de Light), cytologie, biochimie (pH, glucose), bactériologie (dont BK).",
    CEP, saisie=unique("+Ponction pleurale exploratrice", "Scanner thoracique sans ponction", "Biopsie pleurale d’emblée", "Surveillance radiologique à un mois")))
C(Carte("plr-w-etio2", "206-03", "biologie", "Recherche étiologique", "single", 6,
    "Exsudat lymphocytaire non contributif après 2 ponctions : examen suivant ?",
    ["Thoracoscopie avec biopsies"],
    ["Plèvre", "Histologie", "Cancer ou tuberculose"],
    "Preuve histologique",
    "Exsudat sans diagnostic après ponctions répétées : biopsies pleurales, au mieux par thoracoscopie (cancer, mésothéliome, tuberculose). Le scanner thoracique injecté oriente (épaississement pleural nodulaire).",
    BTS, saisie=unique("+Thoracoscopie avec biopsies", "Troisième ponction", "IRM pleurale", "Surveillance clinique simple sans biopsie")))
C(Carte("plr-w-diag", "206-01", "signes", "Diagnostic clinique", "single", 6,
    "Épanchement pleural liquidien : signe à la percussion ?",
    ["Matité déclive"],
    ["Base", "Percussion", "Hydrique"],
    "Syndrome pleural",
    "Syndrome d’épanchement pleural liquidien : matité déclive, abolition des vibrations vocales et du murmure vésiculaire, parfois souffle pleurétique à la limite supérieure. Confirmation par radiographie ou échographie.",
    CEP, saisie=unique("+Matité déclive", "Tympanisme", "Crépitants", "Vibrations vocales augmentées")))
C(Carte("plr-w-rx", "206-07", "imagerie", "Radiographie thoracique", "single", 6,
    "Radiographie de face : volume minimal pour émousser le cul-de-sac latéral ?",
    ["≈ 200 mL"],
    ["Face debout", "Comblement", "Cul-de-sac"],
    "Sensibilité de la radiographie",
    "Radiographie de face debout : opacité dense, homogène, déclive, effaçant la coupole, à limite supérieure concave en haut et en dedans (ligne de Damoiseau) ; émoussement du cul-de-sac à partir de ≈ 200 mL (≈ 50 mL de profil). L’échographie détecte des volumes plus faibles.",
    CEP, saisie=unique("+≈ 200 mL", "≈ 10 mL", "≈ 2 L", "Dès cinq millilitres de liquide")))
C(Carte("plr-w-grav1", "206-02", "signes", "Signes de gravité", "single", 6,
    "Pleurésie abondante : signe radiologique de gravité ?",
    ["Déviation médiastinale controlatérale"],
    ["Compression", "Trachée", "Opacité totale"],
    "Effet de masse",
    "Gravité radiologique : épanchement abondant (hémithorax opaque), refoulement du médiastin du côté opposé, épanchement bilatéral. Gravité clinique : détresse respiratoire, instabilité hémodynamique, sepsis.",
    CEP, saisie=unique("+Déviation médiastinale controlatérale", "Émoussement du cul-de-sac", "Ligne de Damoiseau", "Opacité limitée au cul-de-sac latéral droit")))
C(Carte("plr-w-grav2", "206-02", "signes", "Signes de gravité", "single", 6,
    "Pleurésie abondante, hypotension, turgescence jugulaire : mécanisme ?",
    ["Compression cardiaque"],
    ["Tamponnade", "Retour veineux", "Médiastin"],
    "Retentissement hémodynamique",
    "Un épanchement pleural compressif peut gêner le retour veineux (tamponnade pleurale) ; évacuation en urgence. Signes cliniques de gravité : polypnée, cyanose, tirage, hypotension, troubles de conscience.",
    CEP, saisie=unique("+Compression cardiaque", "Choc septique", "Embolie pulmonaire", "Hémorragie digestive associée")))
C(Carte("plr-w-para1", "206-05", "signes", "Pleurésie et infection respiratoire", "single", 6,
    "Pneumonie traitée, fièvre persistante à 72 h : complication à évoquer ?",
    ["Pleurésie parapneumonique"],
    ["Échec", "Échographie", "Ponction"],
    "Évolution défavorable",
    "Pleurésie parapneumonique à évoquer devant une pneumonie avec douleur pleurale, persistance de la fièvre sous antibiotique, matité ; échographie et ponction systématique si épanchement significatif.",
    BTS, saisie=unique("+Pleurésie parapneumonique", "Résistance à l’amoxicilline", "Fièvre médicamenteuse", "Abcès cérébral d’origine pulmonaire")))
C(Carte("plr-w-para2", "206-05", "imagerie", "Pleurésie et infection respiratoire", "single", 6,
    "Pneumonie avec épanchement : examen pour décider la ponction ?",
    ["Échographie pleurale"],
    ["Lit du malade", "Cloisons", "Repérage"],
    "Imagerie de proximité",
    "Échographie thoracique : confirme l’épanchement, en estime le volume, détecte les cloisons (pleurésie organisée) et guide la ponction, au lit du patient.",
    BTS, saisie=unique("+Échographie pleurale", "IRM thoracique", "TEP-scanner", "Radiographie de profil couché")))
C(Carte("plr-w-purul", "206-06", "biologie", "Pleurésie purulente", "single", 6,
    "Liquide pleural trouble, pH 7,0 : conduite ?",
    ["Drainage pleural"],
    ["Acidose", "Infection", "Évacuer"],
    "Pleurésie compliquée",
    "Pleurésie purulente : liquide purulent ou germes à l’examen direct ou en culture ; pleurésie compliquée si pH < 7,20 ou glucose bas. Traitement : antibiothérapie prolongée et drainage (± fibrinolytiques, chirurgie si échec).",
    BTS, saisie=unique("+Drainage pleural", "Antibiotique oral sans geste", "Surveillance", "Corticoïdes oraux à forte dose")))
C(Carte("plr-w-liq", "206-04", "biologie", "Anomalies du liquide pleural", "single", 6,
    "Liquide pleural laiteux, triglycérides > 1,1 g/L : nature ?",
    ["Chylothorax"],
    ["Canal thoracique", "Lymphe", "Lipides"],
    "Aspect particulier",
    "Liquide pleural : transsudat (insuffisance cardiaque, cirrhose, néphrotique) ou exsudat (cancer, infection, tuberculose, embolie) selon les critères de Light ; hémothorax (hématocrite > 50 % du sang) ; chylothorax (triglycérides > 1,1 g/L, atteinte du canal thoracique).",
    LIGHT, saisie=unique("+Chylothorax", "Hémothorax", "Transsudat", "Pleurésie purulente à anaérobies")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("plr-x-gr1", "206-02", "signes", "Pleurésie grave", "multi", 4,
    "Pleurésie : signes cliniques imposant une évacuation rapide ?",
    ["Polypnée > 30/min", "Troubles de conscience", "Hypotension", "Désaturation"],
    ["Respiration", "Hémodynamique", "Neurologie"],
    "Gravité",
    "Gravité clinique : détresse respiratoire (polypnée > 30/min, tirage, désaturation), retentissement hémodynamique, troubles de conscience, sepsis, terrain fragile (insuffisance respiratoire chronique). Ils imposent une évacuation pleurale rapide.",
    CEP, saisie=multiple("+Polypnée > 30/min", "Toux sèche", "+Hypotension", "+Désaturation", "Matité déclive", "Abolition du murmure vésiculaire")))
C(Carte("plr-x-gr2", "206-02", "imagerie", "Pleurésie et médiastin", "single", 6,
    "Opacité pleurale complète sans déviation médiastinale : que suspecter ?",
    ["Atélectasie associée"],
    ["Bronche", "Volume", "Fibroscopie"],
    "Paradoxe",
    "Un épanchement de grande abondance refoule le médiastin du côté opposé. L’absence de déviation, voire une attraction homolatérale, oriente vers une atélectasie associée (obstruction bronchique, cancer) : fibroscopie bronchique.",
    CEP, saisie=unique("+Atélectasie associée", "Pneumothorax compressif associé", "Épanchement de faible abondance", "Péricardite constrictive associée")))
C(Carte("plr-x-gr3", "206-02", "imagerie", "Pyopneumothorax", "single", 5,
    "Radiographie : niveau hydroaérique pleural chez un patient fébrile ?",
    ["Pyopneumothorax"],
    ["Air", "Pus", "Drain"],
    "Gravité radiologique",
    "Un niveau hydroaérique dans la plèvre évoque un pyopneumothorax (fistule bronchopleurale, germes anaérobies) : drainage thoracique et antibiothérapie.",
    BTS, saisie=unique("+Pyopneumothorax", "Pleurésie transsudative", "Atélectasie lobaire", "Embolie pulmonaire avec infarctus")))
C(Carte("plr-x-gr4", "206-02", "mecanismes", "Pleurésie compressive", "truefalse", 5,
    "Épanchement pleural compressif : vrai ou faux ?",
    ["Vrai"],
    ["Cœur", "Médiastin", "Évacuation"],
    "Tamponnade",
    "Un épanchement compressif refoule le médiastin et peut gêner le retour veineux (hypotension, turgescence jugulaire) : évacuation pleurale rapide, prudente, en limitant le volume retiré (œdème de réexpansion).",
    CEP, saisie=vrai_faux("V Il peut gêner le retour veineux | Il améliore le retour veineux",
                         "V Il refoule le médiastin du côté opposé | Il attire le médiastin du même côté",
                         "V Une évacuation trop rapide expose à l’œdème de réexpansion | Une évacuation rapide prévient l’œdème de réexpansion")))
C(Carte("plr-x-gr5", "206-02", "prises-en-charge", "Pleurésie mal tolérée", "single", 5,
    "Pleurésie abondante avec détresse respiratoire : geste urgent ?",
    ["Ponction évacuatrice"],
    ["Aiguille", "Volume", "Soulagement"],
    "Évacuation",
    "Épanchement avec signes de gravité : ponction pleurale évacuatrice (ou drainage) en urgence, en retirant un volume limité pour éviter l’œdème de réexpansion.",
    BTS, saisie=unique("+Ponction évacuatrice", "Diurétiques et réévaluation à J7", "Corticothérapie intraveineuse", "Scanner thoracique à distance")))
C(Carte("plr-x-gr6", "206-02", "signes", "Terrain fragile", "single", 6,
    "Épanchement pleural modéré : terrain rendant la tolérance mauvaise ?",
    ["Insuffisance respiratoire chronique"],
    ["Réserve", "BPCO", "Gaz du sang"],
    "Terrain",
    "Un épanchement même modéré est mal toléré sur un terrain fragile : insuffisance respiratoire chronique, insuffisance cardiaque, sujet âgé.",
    CEP, saisie=unique("+Insuffisance respiratoire chronique", "Hypertension artérielle traitée", "Hypothyroïdie substituée", "Anémie ferriprive modérée bien supportée")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("plr-z-dg1", "206-01", "signes", "Signes fonctionnels", "multi", 4,
    "Signes fonctionnels d’un épanchement pleural ?",
    ["Douleur augmentée à l’inspiration", "Toux sèche aux changements de position", "Dyspnée"],
    ["Respiration", "Mobilisation", "Essoufflement"],
    "Clinique",
    "Signes fonctionnels : douleur thoracique augmentée par l’inspiration, toux sèche aux changements de position, dyspnée selon l’abondance ; examen : matité, abolition des vibrations vocales et du murmure, parfois souffle pleurétique doux à la limite supérieure.",
    CEP, saisie=multiple("+Douleur augmentée à l’inspiration", "+Toux sèche aux changements de position", "+Dyspnée", "Hémoptysie massive", "Expectoration purulente abondante")))
C(Carte("plr-z-dg2", "206-01", "imagerie", "Imagerie de l’épanchement", "order", 5,
    "Épanchement pleural suspecté : ordre de l’imagerie ?",
    ["Radiographie de face", "Échographie pleurale", "Scanner injecté pour l’étiologie"],
    ["Confirmer", "Repérer", "Cause"],
    "Séquence",
    "La radiographie thoracique de face confirme un épanchement d’abondance moyenne ; l’échographie détecte les petits épanchements et guide la ponction ; le scanner thoracique injecté vient ensuite pour l’enquête étiologique.",
    BTS, saisie=ordre("Radiographie thoracique de face", "Échographie pleurale avant ponction", "Scanner thoracique injecté")))
C(Carte("plr-z-dg3", "206-01", "signes", "Souffle pleurétique", "single", 5,
    "Épanchement pleural : où entend-on parfois un souffle pleurétique ?",
    ["À la limite supérieure de l’épanchement"],
    ["Bord", "Doux", "Expiratoire"],
    "Auscultation",
    "Un souffle pleurétique doux, expiratoire, s’entend parfois à la limite supérieure de l’épanchement.",
    CEP, saisie=unique("+À la limite supérieure de l’épanchement", "Au foyer aortique", "Sous la clavicule du côté opposé à l’épanchement", "À l’apex cardiaque")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("plr-u-et1", "206-03", "imagerie", "Bilan étiologique pleural", "truefalse", 5,
    "Épanchement pleural : vrai ou faux ?",
    ["Ponction, scanner, biopsie si besoin"],
    ["Liquide", "Exsudat", "Thoracoscopie"],
    "Démarche",
    "Ponction exploratrice sauf contexte évident de transsudat bilatéral (insuffisance cardiaque) ; scanner thoracique injecté qui oriente (épaississement pleural nodulaire) ; exsudat sans diagnostic après ponctions répétées : biopsies pleurales, au mieux par thoracoscopie.",
    CEP, saisie=vrai_faux("V Un épaississement pleural nodulaire au scanner évoque une malignité | Un épaississement pleural nodulaire est bénin",
                          "V Un exsudat non expliqué justifie des biopsies pleurales | Un exsudat non expliqué se surveille sans biopsie",
                          "V Un transsudat bilatéral évident peut dispenser de ponction | Un transsudat bilatéral impose une thoracoscopie")))
C(Carte("plr-u-et2", "206-03", "imagerie", "Exsudat non expliqué", "single", 5,
    "Exsudat pleural, exposition à l’amiante, ponctions non contributives : diagnostic à redouter ?",
    ["Mésothéliome pleural"],
    ["Latence", "Biopsie", "Thoracoscopie"],
    "Néoplasie",
    "Exsudat sans diagnostic après ponctions chez un sujet exposé à l’amiante : redouter un mésothéliome (latence 30 à 40 ans) ; biopsies pleurales sous thoracoscopie ; autres causes : métastase, tuberculose.",
    BTS, saisie=unique("+Mésothéliome pleural", "Pleurésie lupique", "Pleurésie parapneumonique", "Transsudat d’insuffisance cardiaque")))
C(Carte("plr-u-rx1", "206-07", "imagerie", "Épanchement abondant", "single", 5,
    "Radiographie : opacité complète d’un hémithorax avec médiastin refoulé du côté opposé ?",
    ["Épanchement pleural abondant"],
    ["Refoulement", "Abondance", "Homogène"],
    "Grande abondance",
    "Épanchement de grande abondance : opacité complète de l’hémithorax avec refoulement médiastinal controlatéral ; une atélectasie complète attire au contraire le médiastin du côté de l’opacité.",
    CEP, saisie=unique("+Épanchement pleural abondant", "Atélectasie pulmonaire complète", "Pneumonectomie ancienne", "Pneumopathie franche lobaire")))
C(Carte("plr-u-rx2", "206-07", "imagerie", "Atélectasie ou épanchement", "single", 5,
    "Opacité complète d’un hémithorax : élément qui distingue épanchement et atélectasie ?",
    ["Position du médiastin"],
    ["Refoulement", "Attraction", "Trachée"],
    "Différentiel",
    "Opacité complète : un épanchement refoule le médiastin du côté opposé, une atélectasie l’attire du côté atteint.",
    CEP, saisie=unique("+Position du médiastin", "Densité de l’opacité", "Taille de la silhouette cardiaque", "Présence d’un bronchogramme")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("plr-g-pur1", "206-06", "biologie", "Pleurésie purulente : glucose", "single", 6,
    "Épanchement pleural infecté : glycopleurie évocatrice d’empyème ?",
    ["< 0,4 g/L"],
    ["pH", "Drainage"],
    "Critères",
    "Pleurésie purulente : liquide purulent, germes à l’examen direct ou en culture, ou pH < 7,2 et glucose < 0,4 g/L ; drainage pleural et antibiothérapie prolongée active sur les anaérobies.",
    BTS, saisie=unique("+< 0,4 g/L", "> 1 g/L", "Entre 0,8 et 1 g/L", "> 2 g/L")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("plr-e-ldh1", "206-04", "seuils", "Light : LDH", "single", 5,
    "Critères de Light : seuil des LDH pleurales en faveur d’un exsudat ?",
    ["> 2/3 de la normale sérique"],
    ["Ponction", "Exsudat", "Rapport"],
    "Seuil",
    "Critères de Light (exsudat si au moins un) : protides pleuraux/sériques > 0,5 ; LDH pleurales/sériques > 0,6 ; LDH pleurales > 2/3 de la limite supérieure normale sérique. Hémothorax si hématocrite pleural > 50 % du sanguin.",
    LIGHT, saisie=unique("+> 2/3 de la normale sérique", "> 10 fois la normale", "< 1/3 de la normale", "> 1 000 UI/L")))
C(Carte("plr-e-prot1", "206-04", "seuils", "Light : protides", "single", 4,
    "Critères de Light : rapport protides pleuraux/sériques d’un exsudat ?",
    ["> 0,5"],
    ["Ponction", "Exsudat", "Transsudat"],
    "Seuil",
    "Exsudat si protides pleuraux/sériques > 0,5 ou LDH pleurales/sériques > 0,6 ou LDH pleurales > 2/3 de la normale sérique.",
    LIGHT, saisie=unique("+> 0,5", "> 0,05", "> 5", "< 0,1")))
C(Carte("plr-e-hemo1", "206-04", "seuils", "Hémothorax", "single", 5,
    "Liquide pleural hématique : seuil d’hématocrite définissant un hémothorax ?",
    ["> 50 % du sanguin"],
    ["Traumatisme", "Rapport", "Drainage"],
    "Seuil",
    "Hémothorax si hématocrite pleural > 50 % de l’hématocrite sanguin ; un liquide simplement hématique est fréquent dans les pleurésies malignes.",
    CEP, saisie=unique("+> 50 % du sanguin", "> 5 % du sanguin", "> 1 % du sanguin", "> 150 % du sanguin")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("plr-n2-rx1", "206-07", "imagerie", "Épanchement pleural : radiographie", "truefalse", 2,
    "Épanchement pleural sur radiographie de face debout : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Plèvre", "Opacité"],
    "Image",
    "Opacité dense, homogène, déclive, à limite supérieure concave (ligne de Damoiseau), sans bronchogramme aérien, effaçant le cul-de-sac. Abondant : refoule le médiastin du côté opposé (une atélectasie l’attire du côté atteint). Couché : grisaille diffuse. L’échographie détecte des volumes plus faibles.",
    CEP, saisie=vrai_faux("V Limite supérieure concave | Limite supérieure convexe", "V Sans bronchogramme aérien | Bronchogramme aérien typique", "V Échographie plus sensible | Radiographie plus sensible")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("plr-r2-pur1", "206-06", "prises-en-charge", "Pleurésie purulente", "truefalse", 3,
    "Pleurésie purulente : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Plèvre", "Drainage"],
    "Empyème",
    "Terrain : mauvais état dentaire, éthylisme, troubles de déglutition ; germes : anaérobies, streptocoques, staphylocoque doré. Un liquide purulent, pH < 7,20 ou germes à l’examen direct définit une pleurésie compliquée à drainer. Antibiothérapie prolongée active sur les anaérobies (amoxicilline-acide clavulanique) et kinésithérapie.",
    CEP, saisie=vrai_faux("V pH < 7,20 : drainage | pH < 7,20 : abstention", "V Couverture des anaérobies | Antibiotique sans action anaérobie", "V Mauvais état dentaire : terrain | Terrain sans rôle")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("plr-w2-liq1", "206-04", "biologie", "Analyse du liquide pleural", "match", 3,
    "Associer chaque aspect du liquide pleural à son orientation.",
    ["Appariement"],
    ["Plèvre", "Ponction"],
    "Liquide",
    "Exsudat selon les critères de Light (protéines plèvre/sang > 0,5, LDH > 0,6). Transsudat : insuffisance cardiaque, cirrhose. Prédominance de PNN : pleurésie parapneumonique. Lymphocytaire : tuberculose, cancer. Hémothorax : sang dans la plèvre (hématocrite > 50 % du sanguin) ; un liquide simplement hématique est fréquent dans les pleurésies malignes. Chylothorax : triglycérides élevés, atteinte du canal thoracique.",
    LIGHT, saisie=appariement(("Transsudat", "Insuffisance cardiaque"), ("Exsudat à PNN", "Parapneumonique"), ("Triglycérides élevés", "Chylothorax"), ("Hématocrite > 50 % du sang", "Hémothorax"))))

# --- couverture 2026-12 (vague 33) ---
C(Carte("plr-a3-ev1", "206-02", "complications", "Évacuation pleurale : volume limité", "unique", 2,
    "Ponction pleurale évacuatrice : complication justifiant de limiter le volume retiré ?",
    ["Œdème de réexpansion"],
    ["Pleurésie", "Drainage"],
    "Complication",
    "Épanchement de grande abondance avec détresse respiratoire : ponction évacuatrice en retirant un volume limité (≈ 1,5 L) pour éviter l’œdème de réexpansion. Un épanchement même modéré est mal toléré sur un terrain fragile. Opacité complète sans déviation, voire attraction homolatérale : atélectasie associée.",
    BTS, saisie=unique("+Œdème de réexpansion", "Pneumothorax sous tension", "Hémothorax massif", "Embolie gazeuse cérébrale")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("plr-c3-dam1", "206-07", "imagerie", "Épanchement : signes radiologiques", "multiple", 2,
    "Radiographie de face : signes d’épanchement pleural libre ?",
    ["Ligne de Damoiseau", "Comblement du cul-de-sac", "Opacité homogène déclive"],
    ["Plèvre", "Radiographie"],
    "Signes",
    "Épanchement pleural libre à la radiographie de face debout : comblement du cul-de-sac costodiaphragmatique (≈ 200 mL de face, ≈ 50 mL de profil), opacité dense homogène déclive à limite supérieure concave (ligne de Damoiseau) ; en décubitus : grisaille diffuse de l’hémithorax ; épanchement abondant : refoule le médiastin, une atélectasie l’attire du côté atteint ; l’échographie détecte des volumes plus faibles.",
    CEP, saisie=multiple("+Ligne de Damoiseau", "+Comblement du cul-de-sac", "+Opacité homogène déclive", "Bronchogramme aérique", "Hyperclarté avasculaire")))
C(Carte("plr-c3-dec1", "206-07", "imagerie", "Épanchement en décubitus", "unique", 2,
    "Épanchement pleural sur cliché couché : aspect ?",
    ["Grisaille diffuse de l’hémithorax"],
    ["Plèvre", "Réanimation"],
    "Aspect",
    "Radiographie en décubitus (patient de réanimation) : l’épanchement pleural se répartit en arrière et donne une grisaille diffuse de l’hémithorax, sans ligne de Damoiseau ; l’échographie pleurale est plus sensible.",
    CEP, saisie=unique("+Grisaille diffuse de l’hémithorax", "Ligne de Damoiseau typique", "Niveau hydroaérique horizontal", "Hyperclarté de la base avec ligne pleurale fine")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("plr-i3-pur1", "206-06", "prises-en-charge", "Pleurésie purulente : diagnostic et traitement", "truefalse", 3,
    "Liquide pleural trouble avec germes au direct, conduite : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Plèvre", "Infection"],
    "Empyème",
    "Pleurésie purulente : liquide macroscopiquement purulent ou germes à l’examen direct définit une pleurésie compliquée à drainer ; germes : anaérobies, streptocoques, staphylocoque doré (troubles de déglutition, mauvais état dentaire) ; amoxicilline-acide clavulanique, drainage, kinésithérapie respiratoire, parfois fibrinolytiques intrapleuraux, chirurgie si échec.",
    BTS, saisie=vrai_faux("V Germes à l’examen direct : drainage | Germes à l’examen direct : antibiotique sans drainage", "V Amoxicilline-acide clavulanique | Amoxicilline à faible dose", "F Chirurgie en première intention | Chirurgie si échec du drainage")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("plr-r3-rx1", "206-01", "imagerie", "Épanchement pleural : seuil radiographique", "unique", 2,
    "Épanchement pleural : volume minimal visible sur la radiographie de face ?",
    ["Environ 200 mL"],
    ["Plèvre", "Radiographie"],
    "Seuil",
    "Diagnostic d’épanchement pleural liquidien : douleur, toux, dyspnée, frottement pleural au début, matité, abolition du murmure vésiculaire et des vibrations vocales ; radiographie : comblement du cul-de-sac à partir d’environ 200 mL de face, de profil 50 mL ; l’échographie détecte de faibles volumes et guide la ponction pour la sécuriser.",
    CEP, saisie=unique("+Environ 200 mL", "Environ 10 mL", "Environ 2 L", "Au moins 1,5 L")))
C(Carte("plr-r3-ate1", "206-02", "signes", "Épanchement massif sans déviation", "unique", 2,
    "Épanchement pleural massif sans déviation médiastinale controlatérale : mécanisme à évoquer ?",
    ["Atélectasie associée"],
    ["Plèvre", "Médiastin"],
    "Mécanisme",
    "Signes de gravité d’un épanchement pleural : détresse respiratoire, instabilité hémodynamique, déviation médiastinale controlatérale (compressif) ; un épanchement massif sans déviation, voire une attraction homolatérale, fait évoquer une atélectasie associée (obstruction bronchique tumorale) ; un épanchement même modéré est mal toléré sur un terrain fragile ; ponction évacuatrice en limitant le volume retiré (œdème a vacuo).",
    CEP, saisie=unique("+Atélectasie associée", "Pneumothorax", "Hernie diaphragmatique", "Péricardite")))

# --- questions nouvelles v69 ---
C(Carte("v69-206-01", "206-05", "seuils", "Épaisseur à ponctionner", "unique", 6,
    "Pneumonie avec épanchement : à partir de quelle épaisseur ponctionner ?",
    ["10 mm"],
    ["Mesure échographique", "Hors contre-indication"],
    "Un centimètre",
    "Tout épanchement parapneumonique de plus de 10 mm à l’échographie est ponctionné : aspect, pH, bactériologie décident du drainage.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+10 mm", "2 mm", "50 mm", "100 mm")))
C(Carte("v69-206-02", "206-05", "signes", "Palpation d’une pleurésie", "unique", 4,
    "Pneumonie : quel signe palpatoire fait craindre un épanchement ?",
    ["Vibrations vocales abolies"],
    ["Main à plat, « trente-trois »", "Matité à la percussion"],
    "Le liquide amortit",
    "Dans la condensation simple, les vibrations sont augmentées ; quand du liquide s’interpose, elles disparaissent, avec matité et silence auscultatoire.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Vibrations vocales abolies", "Vibrations vocales augmentées", "Crépitation sous la peau", "Choc de pointe dévié")))
C(Carte("v69-206-03", "206-05", "signes", "Souffle et liquide", "unique", 6,
    "Matité de base et silence auscultatoire : quel souffle à la limite haute ?",
    ["Souffle pleurétique"],
    ["Doux et expiratoire", "Inconstant"],
    "Voilé, humé",
    "Le souffle pleurétique, doux et expiratoire, s’entend à la limite supérieure de l’épanchement ; le souffle tubaire, rude, traduit une condensation.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Souffle pleurétique", "Souffle tubaire", "Souffle amphorique", "Souffle systolique")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-206-01", "206-01", "signes", "Épanchement pleural", "unique", 5,
    "Épanchement liquidien : trépied de l’examen ?",
    ["Matité, silence, vibrations abolies"],
    ["Souffle pleurétique au-dessus", "Déclive"],
    "Exploration",
    "Liquide : matité ; gaz : tympanisme ; condensation : vibrations augmentées.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Matité, silence, vibrations abolies", "Tympanisme, silence, vibrations abolies", "Sibilants, matité", "Crépitants, souffle")))
C(Carte("v70-206-02", "206-01", "signes", "Épanchement pleural", "unique", 5,
    "Douleur pleurale : qu’est-ce qui l’augmente ?",
    ["Inspiration profonde"],
    ["Toux, changement de position", "Latéro-thoracique"],
    "Sémiologie",
    "Douleur latéro-thoracique majorée par l’inspiration et la toux.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Inspiration profonde", "Prise de trinitrine", "Position penchée", "Déglutition")))
C(Carte("v70-206-03", "206-01", "signes", "Épanchement pleural", "unique", 5,
    "Toux d’une pleurésie : dans quelle circonstance se déclenche-t-elle ?",
    ["Changement de position"],
    ["Sèche", "Mobilisation du liquide"],
    "Sémiologie",
    "Toux sèche, quinteuse, aux changements de position.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Changement de position", "Repas", "Effort de voix", "Nuit seulement")))
C(Carte("v70-206-04", "206-03", "biologie", "Épanchement pleural", "unique", 5,
    "Glucose pleural effondré, hors infection : maladie articulaire ?",
    ["Polyarthrite rhumatoïde"],
    ["Exsudat", "Nodules"],
    "Biologie",
    "Glucose bas : empyème, cancer, tuberculose, polyarthrite rhumatoïde.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Polyarthrite rhumatoïde", "Goutte", "Spondylarthrite", "Spondyloarthrite axiale")))
C(Carte("v70-206-05", "206-05", "prises-en-charge", "Pleurésie infectieuse", "unique", 5,
    "Pleurésie parapneumonique : pH pleural imposant le drainage ?",
    ["< 7,2"],
    ["Germe au direct, pus", "Cloisons"],
    "Seuil",
    "Pus, germe, pH < 7,2 ou épanchement abondant : drainage.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+< 7,2", "< 7,4", "< 6", "> 7,5")))
C(Carte("v70-206-06", "206-05", "germes", "Pleurésie infectieuse", "unique", 5,
    "Pleurésie purulente communautaire : germe fréquent ?",
    ["Pneumocoque"],
    ["Streptocoques, anaérobies aussi", "Mauvais état dentaire"],
    "Microbiologie",
    "Streptocoques (pneumocoque, milleri), anaérobies, staphylocoque.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Pneumocoque", "Escherichia coli", "Candida", "Klebsiella BLSE")))
C(Carte("v70-206-07", "206-05", "medicaments", "Pleurésie infectieuse", "unique", 5,
    "Pleurésie purulente : antibiotique probabiliste en ville ?",
    ["Amoxicilline-acide clavulanique"],
    ["Anaérobies", "IV au début"],
    "Antibiothérapie",
    "Couvrir streptocoques et anaérobies ; relais oral, 2 à 4 semaines.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Amoxicilline-acide clavulanique", "Pipéracilline et vancomycine", "Cotrimoxazole", "Doxycycline")))
C(Carte("v70-206-08", "206-05", "prises-en-charge", "Pleurésie infectieuse", "unique", 5,
    "Pleurésie infectieuse : geste associé pour éviter les séquelles ?",
    ["Kinésithérapie"],
    ["Rétraction pleurale", "Ampliation"],
    "Prise en charge",
    "La kinésithérapie prévient la pachypleurite et le syndrome restrictif.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Kinésithérapie", "Repos strict", "Radiothérapie", "Corticoïde inhalé")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-206-09", "206-03", "biologie", "Épanchement pleural", "unique", 4,
    "Liquide pleural : quel pH impose un drainage ?",
    ["< 7,20"],
    ["Parapneumonique", "Glucose bas"],
    "Seuil",
    "pH < 7,20 ou pus : drainage.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+< 7,20", "> 7,60", "Entre 7,35 et 7,45", "Entre 7,45 et 7,55")))
C(Carte("v70-206-10", "206-03", "biologie", "Épanchement pleural", "unique", 4,
    "Pleurésie lymphocytaire : quel dosage oriente vers la tuberculose ?",
    ["Adénosine désaminase"],
    ["Biopsie pleurale", "Culture souvent négative"],
    "Biologie",
    "ADA élevée ; diagnostic par biopsies pleurales.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Adénosine désaminase", "Amylase", "Troponine", "Acide hyaluronique")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-206-11", "206-01", "imagerie", "Pleurésie", "unique", 5,
    "Avant toute ponction pleurale : quel examen repère le liquide ?",
    ["Échographie"],
    ["Au lit du patient", "Moins de pneumothorax"],
    "Exploration",
    "Elle montre aussi les cloisons.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Échographie", "Scintigraphie", "IRM", "Scanner sans injection")))
C(Carte("v70-206-12", "206-03", "biologie", "Chylothorax", "unique", 7,
    "Liquide pleural laiteux : quel dosage confirme le chylothorax ?",
    ["Triglycérides"],
    ["> 1,10 g/L", "Canal thoracique"],
    "Biologie",
    "Causes : traumatisme chirurgical et lymphome.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Triglycérides", "Hyaluronate", "Amylase", "Glucose")))
C(Carte("v70-206-13", "206-03", "biologie", "Hémothorax", "unique", 6,
    "Liquide pleural sanglant : quel hématocrite pleural affirme l’hémothorax ?",
    ["> 50 % de celui du sang"],
    ["Drainage", "Traumatisme"],
    "Seuil",
    "En dessous, liquide simplement hémorragique : cancer, embolie.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+> 50 % de celui du sang", "> 1 % de celui du sang", "> 5 % de celui du sang", "> 10 % de celui du sang")))
C(Carte("v70-206-14", "206-07", "imagerie", "Pleurésie", "unique", 6,
    "Hémithorax opaque, trachée attirée du même côté : quelle cause ?",
    ["Atélectasie"],
    ["Perte de volume", "Bronche bouchée"],
    "Imagerie",
    "Une pleurésie abondante refoule la trachée du côté opposé.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Atélectasie", "Pleurésie abondante", "Pneumothorax", "Emphysème")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-206-15", "206-01", "signes", "Pleurésie", "unique", 6,
    "Pleurésie : sur quel côté se couche-t-on pour moins souffrir ?",
    ["Côté malade"],
    ["Mouvements réduits", "Épanchement déclive"],
    "Geste",
    "Le bon poumon ventile alors mieux.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Côté malade", "Côté sain", "Genoux au menton", "Debout")))
C(Carte("v70-206-16", "206-02", "seuils", "Ponction pleurale évacuatrice", "unique", 7,
    "Ponction évacuatrice : quel volume ne pas dépasser en une fois ?",
    ["1,5 L"],
    ["Œdème de réexpansion", "Arrêt si toux"],
    "Seuil",
    "Évacuer lentement, sans dépression forte.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+1,5 L", "100 mL", "250 mL", "5 L")))
C(Carte("v70-206-17", "206-05", "biologie", "Pleurésie infectieuse", "unique", 7,
    "Pleurésie : quelle glycopleurie fait drainer une pneumonie compliquée ?",
    ["< 2,2 mmol/L"],
    ["pH bas associé", "Consommation par les germes"],
    "Seuil",
    "Germe au direct ou pus : drainage aussi.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+< 2,2 mmol/L", "> 10 mmol/L", "< 8 mmol/L", "> 5,5 mmol/L")))
C(Carte("v70-206-18", "206-05", "medicaments", "Pleurésie infectieuse", "unique", 7,
    "Pleurésie cloisonnée : que peut-on injecter par le drain ?",
    ["Fibrinolytique"],
    ["Fluidifier les débris", "Avant la thoracoscopie"],
    "Traitement",
    "Le talc sert aux pleurésies malignes récidivantes.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Fibrinolytique", "Héparine", "Talc", "Corticoïde")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-206-19", "206-07", "imagerie", "Épanchement pleural", "unique", 7,
    "Épanchement débutant, vu de profil : quel cul-de-sac disparaît d’abord ?",
    ["Postérieur"],
    ["Point le plus bas", "Environ 75 mL"],
    "Imagerie",
    "De face, il faut environ 200 mL.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Postérieur", "Cardiophrénique droit", "Apical", "Médiastinal")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-206-20", "206-01", "imagerie", "Pleurésie", "unique", 7,
    "Épanchement pleural de moyenne abondance : quel aspect a son bord supérieur ?",
    ["Concave en haut et en dedans"],
    ["Ligne de Damoiseau", "Cliché debout"],
    "Imagerie",
    "Un niveau horizontal signe de l’air associé.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Concave en haut et en dedans", "Horizontal avec niveau", "Convexe en haut", "En dents de scie")))
C(Carte("v70-206-21", "206-02", "signes", "Pleurésie", "unique", 7,
    "Pleurésie : quel signe clinique traduit une gêne au retour veineux ?",
    ["Turgescence jugulaire"],
    ["Tachycardie et hypotension", "Médiastin refoulé"],
    "Sémiologie",
    "Drainer sans délai.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Turgescence jugulaire", "Clonus", "Ptosis", "Adénopathie")))
C(Carte("v70-206-22", "206-05", "germes", "Pleurésie", "unique", 7,
    "Pleurésie purulente à l’haleine fétide : quel type de germes ?",
    ["Anaérobies"],
    ["Mauvais état dentaire", "Fausses routes"],
    "Microbiologie",
    "Amoxicilline-acide clavulanique ou métronidazole associé.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Anaérobies", "Mycoplasmes", "Virus", "Levures")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-206-23", "206-04", "biologie", "Épanchement pleural", "unique", 7,
    "Pleurésie gauche riche en amylase : quelles causes ?",
    ["Pancréatite, rupture œsophagienne"],
    ["Amylase supérieure au sérum", "Douleur transfixiante"],
    "Biologie",
    "Isoenzyme salivaire si œsophage.",
    ("Light RW et al. Pleural effusions: the diagnostic separation of transudates and exudates. Ann Intern Med 1972;77:507-13", "https://doi.org/10.7326/0003-4819-77-4-507"), saisie=unique("+Pancréatite, rupture œsophagienne", "Embolie, infarctus", "Asthme, BPCO", "Tuberculose, sarcoïdose")))
C(Carte("v70-206-24", "206-06", "imagerie", "Pleurésie purulente", "unique", 7,
    "Empyème : quel signe au scanner injecté ?",
    ["Clivage des feuillets rehaussés"],
    ["Lentille biconvexe", "Poumon refoulé"],
    "Imagerie",
    "Abcès : paroi épaisse intraparenchymateuse.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Clivage des feuillets rehaussés", "Verre dépoli", "Arbre en bourgeons", "Rayon de miel")))
C(Carte("v71-206-01", "206-07", "imagerie", "Lame liquide minimale", "unique", 5,
    "À partir de combien de liquide le cul-de-sac costodiaphragmatique s’émousse-t-il ?",
    ["200 mL"],
    ["Cul-de-sac émoussé", "Échographie plus sensible"],
    "Volume",
    "De profil, 50 mL suffisent dans le cul-de-sac postérieur.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+200 mL", "10 mL", "1 litre", "2 litres")))
C(Carte("v71-206-02", "206-07", "imagerie", "Ce que fait le médiastin", "unique", 5,
    "Poumon entièrement opaque : quel repère sépare liquide et atélectasie ?",
    ["Position du médiastin"],
    ["Repoussé ou attiré", "Trachée"],
    "Repère",
    "Repoussé : liquide. Attiré : atélectasie. Centré : les deux, ou une tumeur.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Position du médiastin", "Taille du cœur", "Couleur des côtes", "Bulle gastrique")))
C(Carte("v71-206-03", "206-07", "imagerie", "Pleurésie couchée", "unique", 6,
    "Comment se voit du liquide pleural chez un patient allongé ?",
    ["Grisaille diffuse"],
    ["Liquide étalé en arrière", "Vaisseaux visibles"],
    "Aspect",
    "L’échographie au lit vaut mieux que ce cliché.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Grisaille diffuse", "Ligne concave nette", "Opacité ronde", "Niveau horizontal")))
C(Carte("v71-206-04", "206-07", "imagerie", "Premier recoin", "unique", 6,
    "Quel cul-de-sac pleural se remplit le premier ?",
    ["Postérieur"],
    ["Vu de profil", "Point le plus bas"],
    "Cul-de-sac",
    "C’est pourquoi le profil montre un épanchement que la face ignore.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Postérieur", "Antérieur", "Latéral", "Médiastinal")))
C(Carte("v71-206-05", "206-07", "maladies", "Bronche bouchée", "unique", 4,
    "Quel trouble de ventilation suit l’obstruction d’une bronche ?",
    ["Atélectasie"],
    ["Perte de volume", "Médiastin attiré"],
    "Trouble",
    "Une tumeur ou un bouchon muqueux en est la cause.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Atélectasie", "Emphysème", "Épanchement", "Embolie")))
C(Carte("v71-206-06", "206-01", "signes", "Le bas ne résonne plus", "unique", 1,
    "Percuter une base remplie de liquide pleural : que trouve-t-on ?",
    ["Matité déclive"],
    ["Mobile avec la position", "Limite supérieure courbe"],
    "Signe",
    "Elle se déplace avec la position.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Matité déclive", "Tympanisme apical", "Sonorité augmentée", "Percussion normale")))
C(Carte("v71-206-07", "206-01", "seuils", "Le cul-de-sac comblé", "unique", 3,
    "Cul-de-sac costodiaphragmatique comblé de face : quel volume de liquide au moins ?",
    ["Environ 200 mL"],
    ["Échographie plus sensible", "Profil positif plus tôt"],
    "Volume",
    "L’échographie détecte dès 10 à 20 mL.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Environ 200 mL", "Environ 5 mL", "Environ 3 litres", "Environ 20 mL")))
C(Carte("v71-206-08", "206-01", "signes", "Le point de côté", "unique", 1,
    "Point de côté pleural : quel mouvement le réveille ?",
    ["Inspiration profonde"],
    ["Toux aussi", "Feuillet pariétal"],
    "Mouvement",
    "Seul le feuillet pariétal est sensible.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Inspiration profonde", "Flexion du genou", "Déglutition", "Rotation de la tête")))
C(Carte("v71-206-09", "206-01", "signes", "Comment dort-il ?", "unique", 2,
    "Gros épanchement pleural : sur quel côté le patient dort-il ?",
    ["Côté malade"],
    ["Poumon sain libre", "Moins d’essoufflement"],
    "Côté",
    "Le poumon sain se déploie mieux.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Côté malade", "Côté sain", "À plat ventre", "Tête en bas")))
C(Carte("v71-206-10", "206-05", "maladies", "La fièvre ne cède pas", "unique", 1,
    "Fièvre qui persiste sous antibiotique adapté, base mate : quelle complication ?",
    ["Pleurésie parapneumonique"],
    ["Échographie puis ponction", "Bactérie déjà traitée"],
    "Complication",
    "Toute fièvre à 72 heures impose une image.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Pleurésie parapneumonique", "Œdème pulmonaire", "Pneumothorax", "Atélectasie lobaire")))
C(Carte("v71-206-11", "206-05", "imagerie", "Avant d’enfoncer l’aiguille", "unique", 1,
    "Quel examen au lit guide la ponction d’un épanchement fébrile ?",
    ["Échographie pleurale"],
    ["Cloisons visibles", "Repérage du point"],
    "Examen",
    "Il montre aussi les cloisons.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Échographie pleurale", "Radiographie du rachis", "Scintigraphie", "Fibroscopie")))
C(Carte("v71-206-12", "206-05", "signes", "Dites « trente-trois » encore", "unique", 1,
    "Vibrations vocales et pneumonie : que trouve-t-on si du liquide s’ajoute ?",
    ["Vibrations vocales abolies"],
    ["Condensation seule : augmentées", "Matité franche"],
    "Signe",
    "Le liquide éteint la transmission de la voix.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Vibrations vocales abolies", "Vibrations vocales accrues", "Crépitants diffus", "Souffle systolique")))
C(Carte("v71-206-13", "206-05", "seuils", "Le pH décide", "unique", 2,
    "Liquide clair mais acide : quel pH fait poser un drain ?",
    ["< 7,2"],
    ["Prélever sans air", "Glucose bas associé"],
    "Seuil",
    "Un glucose bas a la même valeur.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+< 7,2", "< 7,45", "< 6", "< 7,6")))
C(Carte("v71-206-14", "206-05", "prises-en-charge", "Éviter la coque", "unique", 1,
    "Pleurésie infectieuse en voie de guérison : quel soin limite la rétraction ?",
    ["Kinésithérapie"],
    ["Précoce et prolongée", "Ampliation"],
    "Soin",
    "Elle entretient l’ampliation du thorax.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Kinésithérapie", "Contention du thorax", "Repos strict au lit", "Oxygène à domicile")))
C(Carte("v71-206-15", "206-05", "germes", "Dents en mauvais état", "unique", 1,
    "Pus pleural fétide chez un patient aux dents abîmées : quels germes ?",
    ["Anaérobies"],
    ["Inhalation", "Amoxicilline-acide clavulanique"],
    "Germes",
    "L’inhalation est le mécanisme habituel.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Anaérobies", "Mycobactéries", "Légionelles", "Entérobactéries seules")))
C(Carte("v71-206-16", "206-05", "signes", "Doux, lointain, à l’expiration", "unique", 2,
    "Bruit doux et voilé à la limite haute d’un épanchement : quel nom ?",
    ["Souffle pleurétique"],
    ["Expiratoire", "Matité dessous"],
    "Bruit",
    "Il est inconstant.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Souffle pleurétique", "Souffle tubaire", "Râle sibilant", "Bruit de galop")))
C(Carte("v71-206-17", "206-05", "germes", "Le même que dans l’alvéole", "unique", 1,
    "Pus dans la plèvre d’un adulte sain venu de la ville : quel germe penser d’abord ?",
    ["Pneumocoque"],
    ["Avec streptocoques oraux", "Antigène urinaire utile"],
    "Germe",
    "Les streptocoques oraux sont aussi fréquents.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Pneumocoque", "Pseudomonas", "Klebsiella", "Candida")))
C(Carte("v71-206-18", "206-05", "medicaments", "Dissoudre les cloisons", "unique", 3,
    "Drain peu productif, cloisons à l’échographie : quel produit instiller ?",
    ["Fibrinolytique"],
    ["Avec DNase parfois", "Sinon thoracoscopie"],
    "Produit",
    "La thoracoscopie est l’autre option.",
    ("BTS Guideline for pleural disease. Thorax 2023;78(Suppl 3):s1-s42", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Fibrinolytique", "Talc", "Héparine", "Produit iodé")))
C(Carte("v71-206-19", "206-04", "biologie", "Du lait dans la plèvre", "unique", 2,
    "Plaie du canal thoracique : quel épanchement pleural en résulte ?",
    ["Chylothorax"],
    ["Chylomicrons", "Lymphome aussi"],
    "Nature",
    "Un lymphome peut aussi en être la cause.",
    ("Light RW et al. Pleural effusions: the diagnostic separation of transudates and exudates. Ann Intern Med 1972;77:507-13", "https://doi.org/10.7326/0003-4819-77-4-507"), saisie=unique("+Chylothorax", "Hémothorax", "Empyème", "Hydrothorax")))
C(Carte("v71-206-20", "206-04", "seuils", "Deux tiers", "unique", 3,
    "LDH pleurales sans dosage sanguin simultané : quelle valeur signe un exsudat ?",
    ["> 2/3 de la normale sérique"],
    ["Un critère suffit", "Light"],
    "Valeur",
    "Un seul critère de Light suffit.",
    ("Light RW et al. Pleural effusions: the diagnostic separation of transudates and exudates. Ann Intern Med 1972;77:507-13", "https://doi.org/10.7326/0003-4819-77-4-507"), saisie=unique("+> 2/3 de la normale sérique", "< 1/10 de la normale sérique", "> 5 fois la normale sérique", "Égale à la glycémie")))
C(Carte("v71-206-21", "206-04", "seuils", "La moitié du sang", "unique", 2,
    "Protides pleuraux à 33 g/L, sang à 62 g/L : quel rapport définit l’exsudat ?",
    ["> 0,5"],
    ["Entre 25 et 35 g/L", "Light"],
    "Rapport",
    "On le calcule surtout entre 25 et 35 g/L.",
    ("Light RW et al. Pleural effusions: the diagnostic separation of transudates and exudates. Ann Intern Med 1972;77:507-13", "https://doi.org/10.7326/0003-4819-77-4-507"), saisie=unique("+> 0,5", "> 0,1", "< 0,3", "> 0,9")))
C(Carte("v71-206-22", "206-04", "seuils", "Un vrai saignement", "unique", 2,
    "Ponction pleurale rouge après un choc : quel hématocrite parle d’hémothorax ?",
    ["> 50 % du sanguin"],
    ["Drainage", "Liquide non coagulé"],
    "Valeur",
    "Un simple liquide rosé n’en est pas un.",
    ("Light RW et al. Pleural effusions: the diagnostic separation of transudates and exudates. Ann Intern Med 1972;77:507-13", "https://doi.org/10.7326/0003-4819-77-4-507"), saisie=unique("+> 50 % du sanguin", "> 5 % du sanguin", "> 10 % du sanguin", "< 1 % du sanguin")))
C(Carte("v71-206-23", "206-04", "biologie", "Une enzyme égarée", "unique", 3,
    "Amylase pleurale élevée à gauche : quels accidents de voisinage évoquer ?",
    ["Pancréatite, rupture œsophagienne"],
    ["Scanner abdominothoracique", "Vomissements violents"],
    "Causes",
    "Des vomissements violents orientent vers Boerhaave.",
    ("Light RW et al. Pleural effusions: the diagnostic separation of transudates and exudates. Ann Intern Med 1972;77:507-13", "https://doi.org/10.7326/0003-4819-77-4-507"), saisie=unique("+Pancréatite, rupture œsophagienne", "Cirrhose, insuffisance cardiaque", "Tuberculose, lupus", "Fracture costale, embolie")))
C(Carte("v71-206-24", "206-02", "imagerie", "Le cœur repoussé", "unique", 1,
    "Hémithorax tout blanc par un liquide : quelle anomalie du cliché alerte ?",
    ["Déviation médiastinale controlatérale"],
    ["Trachée repoussée", "Ponction rapide"],
    "Signe",
    "La trachée est alors repoussée.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Déviation médiastinale controlatérale", "Émoussement d’un cul-de-sac", "Attraction du médiastin du même côté", "Élargissement du hile")))
C(Carte("v71-206-25", "206-02", "mecanismes", "Un remplissage empêché", "unique", 2,
    "Grand épanchement pleural et choc : par quel mécanisme la pression s’effondre-t-elle ?",
    ["Compression cardiaque"],
    ["Retour veineux gêné", "Drainage salvateur"],
    "Mécanisme",
    "Le retour veineux est gêné par le liquide.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Compression cardiaque", "Vasoplégie", "Hypovolémie vraie", "Trouble du rythme atrial")))
C(Carte("v71-206-26", "206-02", "imagerie", "Une ligne horizontale", "unique", 2,
    "Frissons, haleine fétide, ligne horizontale dans la plèvre : quel diagnostic ?",
    ["Pyopneumothorax"],
    ["Air et pus mêlés", "Fistule bronchique"],
    "Diagnostic",
    "Il impose un drain et un antibiotique.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Pyopneumothorax", "Pleurésie cardiaque", "Atélectasie", "Emphysème bulleux")))
C(Carte("v71-206-27", "206-02", "prises-en-charge", "Soulager tout de suite", "unique", 1,
    "SpO2 à 84 %, hémithorax mat jusqu’en haut : quel geste au lit du malade ?",
    ["Ponction évacuatrice"],
    ["Échographie de repérage", "Moins de 1,5 L"],
    "Geste",
    "Il se fait après repérage échographique.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Ponction évacuatrice", "Fibroscopie bronchique", "Talcage pleural", "Intubation d’emblée")))
C(Carte("v71-206-28", "206-02", "etiologies", "Un poumon déjà limité", "unique", 1,
    "BPCO sous oxygène : pourquoi un petit épanchement pleural l’essouffle-t-il tant ?",
    ["Insuffisance respiratoire chronique"],
    ["Réserve ventilatoire faible", "Tolérance mauvaise"],
    "Terrain",
    "Sa réserve ventilatoire est déjà épuisée.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Insuffisance respiratoire chronique", "Hypertension artérielle ancienne", "Anémie ferriprive", "Obésité modérée")))
C(Carte("v71-206-29", "206-02", "complications", "Le poumon revient trop vite", "unique", 2,
    "Toux et mousse rosée une heure après avoir vidé la plèvre : quelle complication ?",
    ["Œdème de réexpansion"],
    ["Volume retiré trop grand", "Poumon collabé longtemps"],
    "Complication",
    "Il survient quand le poumon était collabé depuis longtemps.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Œdème de réexpansion", "Pneumothorax iatrogène", "Hémothorax", "Embolie pulmonaire")))
C(Carte("v71-206-30", "206-02", "seuils", "Savoir s’arrêter", "unique", 2,
    "Évacuer une pleurésie au lit du malade : à quel volume interrompre l’écoulement ?",
    ["1,5 L"],
    ["Toux ou douleur : stop", "Séance suivante"],
    "Volume",
    "Une toux ou une douleur fait arrêter plus tôt.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+1,5 L", "200 mL", "500 mL", "4 L")))
C(Carte("v71-206-31", "206-02", "signes", "Au bord du cou", "unique", 1,
    "Pleurésie massive : quelle inspection du cou montre que le cœur droit est gêné ?",
    ["Turgescence jugulaire"],
    ["Position demi-assise", "Collapsus proche"],
    "Signe",
    "Elle se cherche en position demi-assise.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 206", "https://cep.splf.fr"), saisie=unique("+Turgescence jugulaire", "Tirage sus-sternal marqué", "Goitre plongeant", "Souffle carotidien")))
