"""Item 147 · Fièvre aiguë chez l’enfant et l’adulte."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

PILLY = ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com")
HAS = ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr")
SFP = ("GPIP-SFP · Fièvre du nourrisson de moins de 3 mois, recommandations", "https://gpip.sfpediatrie.com")

LOT = Lot(items=[147], theme={147: "infectio"}, icone={147: "fever"}, etiquette={147: "Fièvre aiguë"})
C = LOT.cartes.append

C(Carte("fiev-def", "147-01", "seuils", "Définition de la fièvre", "slider", 1,
    "Seuil de fièvre au repos, en degrés Celsius ?",
    ["38 °C"],
    ["Thermomètre électronique", "Rectal chez le nourrisson"],
    "Définition",
    "La fièvre est une élévation de la température centrale au-dessus de 38 °C au repos, en dehors d’un effort ou d’une ambiance chaude ; fièvre aiguë si elle évolue depuis moins de 5 jours (enfant) ou moins de 3 semaines selon les définitions. Mesure par thermomètre électronique : rectale chez le nourrisson (référence), axillaire ou buccale (ajouter environ 0,5 °C), tympanique ou frontale moins fiables. À distinguer de l’hyperthermie (coup de chaleur, sans modification du point d’équilibre hypothalamique).",
    HAS, saisie=curseur("Seuil de fièvre", 38, 36, 41, 0.1, "°C")))
C(Carte("fiev-urgence-adulte", "147-02", "signes", "Fièvre de l’adulte : situations d’urgence", "multi", 1,
    "Situations d’urgence devant une fièvre aiguë de l’adulte ?",
    ["Purpura, sepsis, neutropénie, asplénie, retour de zone palustre, signes neurologiques"],
    ["qSOFA", "Terrain"],
    "Urgence adulte",
    "Urgences : signes de sepsis ou de choc (qSOFA : fréquence respiratoire ≥ 22, PAS ≤ 100 mmHg, confusion), purpura fébrile (purpura fulminans), signes neurologiques (méningite, encéphalite), terrain à risque (neutropénie, asplénie, immunodépression, grossesse, sujet âgé), retour d’une zone d’endémie palustre (paludisme à P. falciparum jusqu’à preuve du contraire), signes de localisation graves (cellulite nécrosante, endocardite, pyélonéphrite obstructive).",
    PILLY, saisie=multiple("+Purpura extensif", "Fièvre au retour de Bretagne", "+Fièvre sous chimiothérapie", "+Confusion et polypnée", "Fièvre à 38,5 °C avec rhinorrhée isolée", "Fièvre depuis 24 heures bien tolérée chez un adulte sain")))
C(Carte("fiev-urgence-enfant", "147-02", "signes", "Fièvre de l’enfant : signes de gravité", "multi", 1,
    "Signes de gravité d’une fièvre chez l’enfant ?",
    ["Âge < 3 mois, troubles hémodynamiques, purpura, troubles de conscience, détresse respiratoire"],
    ["Signes circulatoires", "Geignement"],
    "Urgence enfant",
    "Chez l’enfant, sont des signes d’alerte : âge < 3 mois, troubles hémodynamiques (temps de recoloration > 3 s, tachycardie, marbrures, extrémités froides), purpura, troubles de conscience, hypotonie, geignement, cri faible, détresse respiratoire, signes de déshydratation, enfant inconsolable ou aréactif (aspect toxique), terrain à risque (drépanocytose, immunodépression). Le niveau de la fièvre est moins important que la tolérance.",
    HAS, saisie=multiple("+Nourrisson de 3 semaines", "Temps de recoloration de 2 secondes", "+Purpura", "+Enfant geignard et hypotonique", "Fièvre à 39,5 °C bien tolérée chez un enfant de 3 ans", "Enfant qui joue entre deux pics fébriles")))
C(Carte("fiev-diag", "147-03", "prises-en-charge", "Démarche diagnostique devant une fièvre", "order", 2,
    "Classe la démarche diagnostique devant une fièvre aiguë.",
    ["Gravité, terrain, anamnèse, examen complet, examens orientés"],
    ["Voyage", "Porte d’entrée"],
    "Démarche",
    "Démarche : rechercher d’abord les signes de gravité et le terrain à risque ; anamnèse (date de début, voyages, contage, animaux, vaccinations, médicaments récents, matériel étranger, comportements à risque, signes fonctionnels) ; examen clinique complet (peau et purpura, foyer ORL et pulmonaire, abdomen, bandelette urinaire, méningé, articulations, cathéters) ; puis examens complémentaires orientés. En l’absence d’orientation chez un patient sans gravité, une surveillance est possible.",
    PILLY, saisie=ordre("Rechercher des signes de gravité", "Identifier le terrain", "Anamnèse détaillée", "Examen clinique complet", "Examens complémentaires orientés")))
C(Carte("fiev-examens", "147-04", "biologie", "Examens de première intention", "multi", 2,
    "Examens de première intention devant une fièvre aiguë sans point d’appel de l’adulte ?",
    ["Hémogramme, CRP, hémocultures, bandelette et ECBU, bilan hépatique, radiographie thoracique"],
    ["Paludisme", "Orientés"],
    "Examens",
    "Fièvre sans orientation clinique, ou à bilanter : hémogramme, CRP, hémocultures (avant tout antibiotique), bandelette urinaire et ECBU, ionogramme, créatinine, bilan hépatique, radiographie thoracique selon le contexte ; frottis sanguin et goutte épaisse (ou test rapide) en urgence au retour d’une zone d’endémie palustre ; lactates si signes de sepsis ; ponction lombaire si signes méningés ou neurologiques. Chez l’enfant de plus de 3 mois sans signe de gravité, la bandelette urinaire est souvent le seul examen.",
    PILLY, saisie=multiple("+Hémocultures", "+Hémogramme", "Coproculture", "+Frottis et goutte épaisse si retour de zone palustre", "IRM cérébrale", "Sérologies multiples d’emblée")))
C(Carte("fiev-atb-urgente", "147-05", "prises-en-charge", "Antibiothérapie urgente sans diagnostic précis", "multi", 1,
    "Fièvre sans diagnostic : situations justifiant une antibiothérapie immédiate ?",
    ["Purpura fulminans, sepsis grave ou choc, neutropénie fébrile, asplénie, nourrisson < 3 mois à risque"],
    ["Ceftriaxone", "Hémocultures avant"],
    "Antibiothérapie urgente",
    "Antibiothérapie probabiliste urgente, après hémocultures si elles ne la retardent pas : purpura fulminans (ceftriaxone dès le domicile), sepsis avec défaillance d’organe ou choc septique (dans l’heure), neutropénie fébrile, asplénie ou drépanocytose, nouveau-né et nourrisson de moins de 3 mois selon l’évaluation du risque, suspicion de méningite bactérienne. Hors de ces situations, ne pas prescrire d’antibiotique sans diagnostic (masque le diagnostic, résistances).",
    PILLY, saisie=multiple("+Purpura fulminans", "+Choc septique", "+Neutropénie fébrile", "Fièvre chez un patient opéré du ménisque", "Fièvre isolée bien tolérée depuis 12 heures", "Rhinopharyngite fébrile")))
C(Carte("fiev-symptomatique", "147-06", "prises-en-charge", "Traitement symptomatique de la fièvre", "truefalse", 1,
    "Traitement symptomatique de la fièvre : vrai ou faux ?",
    ["Confort de l’enfant ; paracétamol 60 mg/kg/j en 4 prises ; pas de bain"],
    ["Monothérapie", "Hydratation"],
    "Symptomatique",
    "Le traitement de la fièvre vise le confort, pas la normalisation de la température, et ne prévient pas les convulsions fébriles. Chez l’enfant : paracétamol en monothérapie, 60 mg/kg/j en 4 prises (15 mg/kg toutes les 6 heures) ; ibuprofène en alternative (éviter en cas de varicelle, de déshydratation, d’infection bactérienne des tissus mous) ; pas d’alternance systématique ni d’association. Mesures : hydratation, ne pas trop couvrir. Les bains tièdes et enveloppements froids ne sont plus recommandés. Aspirine contre-indiquée chez l’enfant (syndrome de Reye).",
    HAS, saisie=vrai_faux("V Le but est le confort de l’enfant | Le but est de normaliser la température", "V Le paracétamol se donne à 15 mg/kg toutes les 6 heures | Le paracétamol se donne à 15 mg/kg toutes les heures", "F Les antipyrétiques préviennent les convulsions fébriles | Les antipyrétiques ne préviennent pas les convulsions fébriles", "F Le bain tiède est recommandé | Le bain tiède n’est plus recommandé")))
C(Carte("fiev-physio", "147-07", "mecanismes", "Régulation thermique et fièvre", "order", 3,
    "Classe les étapes de la genèse de la fièvre.",
    ["Agent pyrogène, cytokines, PGE2 hypothalamique, élévation du point d’équilibre, frissons"],
    ["IL-1, IL-6, TNF", "Hypothalamus"],
    "Physiopathologie",
    "Les pyrogènes exogènes (lipopolysaccharide, microbes, toxines) stimulent la libération de cytokines pyrogènes (IL-1, IL-6, TNF-α) qui induisent la synthèse de prostaglandine E2 dans l’hypothalamus antérieur ; le point d’équilibre thermique est relevé ; l’organisme produit et conserve la chaleur (vasoconstriction cutanée, frissons) jusqu’à atteindre la nouvelle consigne. Les antipyrétiques inhibent la synthèse de PGE2. L’hyperthermie, elle, dépasse les capacités de thermolyse sans changement de consigne.",
    PILLY, saisie=ordre("Agent pyrogène exogène", "Libération d’IL-1, IL-6 et TNF", "Synthèse hypothalamique de PGE2", "Élévation du point d’équilibre thermique", "Frissons et vasoconstriction cutanée")))
C(Carte("fiev-neonat", "147-08", "prises-en-charge", "Fièvre du nouveau-né de moins de 28 jours", "multi", 2,
    "Nouveau-né de 15 jours fébrile à 38,4 °C : conduite ?",
    ["Hospitalisation, bilan complet avec ponction lombaire, antibiothérapie probabiliste IV"],
    ["Infection bactérienne invasive", "Listeria"],
    "Nouveau-né",
    "Toute fièvre chez un nouveau-né de moins de 28 jours impose l’hospitalisation : hémogramme, CRP, procalcitonine, hémocultures, ECBU (par sondage ou ponction), ponction lombaire, puis antibiothérapie probabiliste intraveineuse active sur streptocoque B, E. coli et Listeria (céfotaxime et amoxicilline, ± gentamicine), ± aciclovir si suspicion d’herpès. Même en l’absence de signe de gravité, le risque d’infection bactérienne invasive est élevé.",
    SFP, saisie=multiple("+Hospitalisation", "Retour à domicile", "+Hémocultures", "+Antibiothérapie intraveineuse probabiliste", "Retour à domicile avec paracétamol", "Antibiotique oral et réévaluation à 48 heures")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "fiev-atb-urgente": "edn-147-05-v58",
    "fiev-def": "lot-147-01",
    "fiev-urgence-adulte": "lot-147-02",
    "fiev-symptomatique": "lot-147-06",
    "fiev-neonat": "lot-147-08",
    "fiev-diag": "lot-147-03",
    "fiev-examens": "lot-147-04",
    "fiev-physio": "lot-147-07"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("fiev-v-neutro", "147-05", "prises-en-charge", "Antibiothérapie urgente", "single", 6,
    "Fièvre à 38,5 °C sous chimiothérapie, PNN à 300/mm³. Conduite ?",
    ["Antibiothérapie IV en urgence"],
    ["Aplasie", "Large spectre", "Hémocultures"],
    "Neutropénie fébrile",
    "Antibiothérapie immédiate devant une fièvre sans diagnostic si : purpura fulminans, sepsis ou choc septique, neutropénie (< 500/mm³), asplénie, nourrisson de moins de 3 mois selon les signes, suspicion de méningite. Hémocultures avant, sans retarder.",
    PILLY, saisie=unique("+Antibiothérapie IV en urgence", "Paracétamol et contrôle à 48 h", "Attendre les hémocultures", "G-CSF sans antibiotique")))
C(Carte("fiev-v-symp", "147-06", "medicaments", "Traitement symptomatique de la fièvre", "single", 6,
    "Enfant à 39 °C, fièvre bien tolérée. Traitement de première intention ?",
    ["Paracétamol en monothérapie"],
    ["Confort", "Une molécule", "15 mg/kg"],
    "Pas d’association",
    "Fièvre de l’enfant : objectif de confort, pas de normalisation de la température. Paracétamol 60 mg/kg/j en 4 prises en monothérapie ; ibuprofène possible (hors varicelle, déshydratation) ; pas d’alternance ni d’association systématique ; pas d’aspirine ; hydratation, vêtements légers.",
    HAS, saisie=unique("+Paracétamol en monothérapie", "Alternance paracétamol-ibuprofène", "Aspirine", "Bain frais")))
C(Carte("fiev-v-diag", "147-03", "prises-en-charge", "Démarche devant une fièvre", "truefalse", 6,
    "Démarche diagnostique devant une fièvre aiguë : vrai ou faux ?",
    ["Gravité, terrain, anamnèse, examen"],
    ["Urgence", "Contexte", "Tropiques"],
    "Ordre",
    "Démarche : rechercher d’abord les signes de gravité (sepsis, purpura), puis le terrain (immunodépression, âge, grossesse), l’anamnèse (voyage, contage, animaux, médicaments, matériel), l’examen complet (porte d’entrée), et orienter les examens complémentaires.",
    PILLY, saisie=vrai_faux("V On évalue la gravité avant l’enquête étiologique | On évalue la gravité après l’enquête étiologique",
                            "V Le terrain modifie la conduite | Le terrain ne modifie pas la conduite",
                            "F Un voyage récent est sans intérêt | Un voyage récent oriente l’enquête")))
C(Carte("fiev-v-palu", "147-04", "biologie", "Examens devant une fièvre", "single", 6,
    "Fièvre au retour du Mali il y a 10 jours. Examen à faire en urgence ?",
    ["Frottis-goutte épaisse"],
    ["Plasmodium", "Lame", "Hématies"],
    "Retour de zone d’endémie",
    "Examens de première intention devant une fièvre aiguë : NFS, CRP, hémocultures, bandelette urinaire et ECBU, bilan hépatique, radiographie thoracique selon l’orientation. Toute fièvre au retour de zone d’endémie palustre impose un frottis et une goutte épaisse (ou test rapide) en urgence.",
    PILLY, saisie=unique("+Frottis-goutte épaisse", "Sérologie de la dengue", "Coproculture", "Radiographie des sinus")))
C(Carte("fiev-v-mesure", "147-01", "seuils", "Mesure de la fièvre", "single", 5,
    "Mesure de référence de la température chez le nourrisson ?",
    ["Voie rectale"],
    ["Thermomètre", "Électronique", "Moins de 3 mois"],
    "Référence",
    "Fièvre : température centrale ≥ 38 °C au repos, en l’absence d’activité physique intense et de vêtements excessifs. Mesure de référence par thermomètre électronique par voie rectale chez le nourrisson ; voies axillaire, auriculaire ou frontale moins précises.",
    HAS, saisie=unique("+Voie rectale", "Voie axillaire", "Front par infrarouge", "Bouche")))
C(Carte("fiev-w-atb-asplen", "147-05", "medicaments", "Fièvre et antibiothérapie urgente", "single", 6,
    "Fièvre chez un splénectomisé sans point d’appel : conduite ?",
    ["Antibiothérapie urgente"],
    ["Pneumocoque", "Asplénie", "C3G"],
    "Infection fulminante",
    "Fièvre sans diagnostic justifiant une antibiothérapie immédiate : purpura fulminans, sepsis ou choc, neutropénie, asplénie, méningite suspectée.",
    PILLY, saisie=unique("+Antibiothérapie urgente", "Paracétamol et surveillance", "Antipyrétique et contrôle à 72 h", "Attendre les résultats des hémocultures avant traitement")))
C(Carte("fiev-w-atb-palu", "147-05", "medicaments", "Fièvre au retour de voyage", "single", 6,
    "Fièvre au retour d’Afrique, frottis positif à P. falciparum avec signe de gravité : traitement ?",
    ["Artésunate IV"],
    ["Paludisme grave", "Réanimation", "Urgence"],
    "Antipaludique injectable",
    "Le paludisme grave à P. falciparum est traité en urgence par artésunate IV, en milieu de réanimation ou de soins continus.",
    PILLY, saisie=unique("+Artésunate IV", "Doxycycline orale", "Chloroquine", "Atovaquone-proguanil à domicile avec contrôle")))
C(Carte("fiev-w-symp-ains", "147-06", "medicaments", "Traitement symptomatique de la fièvre", "single", 6,
    "Fièvre de l’enfant : association d’antipyrétiques recommandée ?",
    ["Non, monothérapie"],
    ["Paracétamol", "Alternance", "Confort"],
    "Un seul médicament",
    "Chez l’enfant, la fièvre se traite pour le confort par une monothérapie (paracétamol en première intention) ; l’alternance ou l’association n’est pas recommandée ; pas d’AINS en cas de varicelle.",
    HAS, saisie=unique("+Non, monothérapie", "Oui, paracétamol et ibuprofène", "Non, sauf au-delà de 39 °C", "Oui, aspirine et paracétamol chez le nourrisson")))
C(Carte("fiev-w-symp-dose", "147-06", "medicaments", "Traitement symptomatique de la fièvre", "single", 6,
    "Paracétamol chez l’enfant : dose quotidienne habituelle ?",
    ["60 mg/kg/j en 4 prises"],
    ["Poids", "Six heures", "Intervalle"],
    "Posologie",
    "Paracétamol : 60 mg/kg/j en 4 prises (15 mg/kg toutes les 6 h) ; mesures physiques simples (ne pas trop couvrir, boissons) ; objectif : confort, pas normothermie.",
    HAS, saisie=unique("+60 mg/kg/j en 4 prises", "10 mg/kg/j", "200 mg/kg/j", "1 g par prise quel que soit le poids")))
C(Carte("fiev-w-diag-terrain", "147-03", "methodologie", "Démarche diagnostique", "single", 6,
    "Fièvre aiguë : élément de terrain modifiant l’urgence ?",
    ["Immunodépression"],
    ["Chimiothérapie", "Corticoïdes", "Greffe"],
    "Terrain fragile",
    "La démarche devant une fièvre évalue d’abord la gravité puis le terrain (immunodépression, asplénie, âges extrêmes, matériel, grossesse, voyage), puis l’anamnèse et l’examen.",
    PILLY, saisie=unique("+Immunodépression", "Pratique sportive", "Profession sédentaire", "Antécédent d’appendicectomie dans l’enfance")))
C(Carte("fiev-w-diag-voyage", "147-03", "methodologie", "Démarche diagnostique", "single", 6,
    "Fièvre aiguë : question d’interrogatoire à poser chez chaque patient ?",
    ["Voyage récent"],
    ["Zone d’endémie", "Retour", "Paludisme"],
    "Exposition",
    "Rechercher un voyage récent en zone d’endémie palustre : toute fièvre au retour d’une zone d’endémie est un paludisme jusqu’à preuve du contraire.",
    PILLY, saisie=unique("+Voyage récent", "Groupe sanguin", "Âge des parents", "Date de la dernière radiographie thoracique")))
C(Carte("fiev-w-exam-bu", "147-04", "biologie", "Examens devant une fièvre", "single", 6,
    "Nourrisson de {4-12} mois fébrile sans point d’appel : examen urinaire de première intention ?",
    ["Bandelette urinaire"],
    ["Infection urinaire", "Leucocytes", "Nitrites"],
    "Dépistage",
    "Chez le nourrisson fébrile sans point d’appel, l’infection urinaire est fréquente : bandelette urinaire, puis ECBU par technique fiable si positive.",
    SFP, saisie=unique("+Bandelette urinaire", "Cytologie urinaire", "Protéinurie des 24 h", "Échographie rénale avec cystographie rétrograde")))
C(Carte("fiev-w-def-enf", "147-01", "seuils", "Définition de la fièvre", "single", 6,
    "Mesure de la température chez le nourrisson : précaution ?",
    ["Thermomètre électronique"],
    ["Rectal", "Fiabilité", "Mercure"],
    "Mesure fiable",
    "La fièvre est une température centrale ≥ 38 °C au repos. Chez le nourrisson, mesure rectale par thermomètre électronique ; les thermomètres à mercure sont interdits.",
    HAS, saisie=unique("+Thermomètre électronique", "Thermomètre à mercure", "Main sur le front", "Mesure axillaire sans correction de valeur")))
C(Carte("fiev-w-urg-enf", "147-02", "signes", "Fièvre grave de l’enfant", "single", 6,
    "Nourrisson de 2 mois fébrile : conduite ?",
    ["Évaluation hospitalière"],
    ["Âge", "Infection bactérienne", "Bilan"],
    "Moins de 3 mois",
    "Toute fièvre avant 3 mois est potentiellement grave (infection bactérienne sévère) : évaluation à l’hôpital, bilan selon l’âge et l’aspect, antibiothérapie selon les résultats.",
    SFP, saisie=unique("+Évaluation hospitalière", "Paracétamol et surveillance", "Antibiotique oral", "Contrôle chez le médecin traitant dans une semaine")))
C(Carte("fiev-w-urg-vf", "147-02", "signes", "Situations d’urgence", "truefalse", 6,
    "Fièvre aiguë et urgence : vrai ou faux ?",
    ["Purpura, sepsis, neutropénie"],
    ["Gravité", "Terrain", "Peau"],
    "Signes d’alerte",
    "Urgences : purpura fébrile, sepsis ou choc, neutropénie, asplénie, fièvre au retour de zone d’endémie palustre, signes méningés ou neurologiques, nourrisson de moins de 3 mois.",
    PILLY, saisie=vrai_faux("V Un purpura fébrile impose une C3G immédiate | Un purpura fébrile impose une surveillance",
                            "V Une neutropénie fébrile est une urgence | Une neutropénie fébrile se traite par paracétamol",
                            "V Un retour d’Afrique impose un frottis-goutte épaisse | Un retour d’Afrique impose une sérologie à 1 mois")))
C(Carte("fiev-w-neonat", "147-08", "prises-en-charge", "Fièvre du nouveau-né", "single", 6,
    "Nouveau-né de 20 jours fébrile : antibiothérapie probabiliste ?",
    ["Céfotaxime et amoxicilline"],
    ["Listeria", "Streptocoque B", "E. coli"],
    "Germes néonatals",
    "Avant 28 jours, toute fièvre impose hospitalisation, bilan complet (hémocultures, ECBU, ponction lombaire) et antibiothérapie IV probabiliste couvrant E. coli, streptocoque B et Listeria.",
    SFP, saisie=unique("+Céfotaxime et amoxicilline", "Amoxicilline orale", "Azithromycine", "Pas d’antibiotique avant les résultats complets")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("fiev-x-ad1", "147-02", "scores", "Fièvre de l’adulte : gravité", "match", 5,
    "qSOFA : associe chaque critère à son seuil.",
    ["Fréquence respiratoire : ≥ 22/min"],
    ["Sepsis", "Score", "Lit du malade"],
    "Critères",
    "qSOFA (au moins 2 critères : sepsis probable) : fréquence respiratoire ≥ 22/min, PAS ≤ 100 mmHg, altération de la conscience. Le niveau de la fièvre est moins important que sa tolérance.",
    PILLY, saisie=appariement(("Fréquence respiratoire", "≥ 22/min"), ("Pression artérielle systolique", "≤ 100 mmHg"), ("Conscience", "Altérée"))))
C(Carte("fiev-x-ad2", "147-02", "etiologies", "Fièvre de l’adulte : urgences", "multi", 5,
    "Fièvre aiguë de l’adulte : signes de localisation imposant une prise en charge urgente ?",
    ["Cellulite nécrosante", "Pyélonéphrite obstructive", "Syndrome méningé", "Purpura extensif"],
    ["Peau", "Rein", "Méninges"],
    "Foyers graves",
    "Situations d’urgence : sepsis ou choc, purpura fulminans, signes de localisation graves (méningite ou méningo-encéphalite, cellulite nécrosante, pyélonéphrite obstructive, endocardite), terrain à risque (neutropénie, asplénie, immunodépression), retour de zone d’endémie palustre.",
    PILLY, saisie=multiple("+Cellulite nécrosante", "Pyélonéphrite simple", "+Syndrome méningé", "+Purpura extensif", "Rhinopharyngite", "Angine érythémateuse")))
C(Carte("fiev-x-ad3", "147-02", "germes", "Fièvre au retour de voyage", "single", 4,
    "Fièvre au retour d’Afrique subsaharienne il y a 10 jours : diagnostic à éliminer d’abord ?",
    ["Paludisme à P. falciparum"],
    ["Tropiques", "Frottis", "Urgence"],
    "Retour d’endémie",
    "Toute fièvre au retour d’une zone d’endémie palustre est un paludisme à Plasmodium falciparum jusqu’à preuve du contraire : frottis-goutte épaisse ou test rapide en urgence.",
    PILLY, saisie=unique("+Paludisme à P. falciparum", "Dengue", "Fièvre typhoïde", "Grippe saisonnière importée")))
C(Carte("fiev-x-ad4", "147-02", "signes", "Fièvre : gravité", "truefalse", 5,
    "Fièvre aiguë : vrai ou faux ?",
    ["Vrai"],
    ["Tolérance", "Terrain", "Température"],
    "Évaluation",
    "Le niveau de la fièvre est moins important que sa tolérance : on recherche signes de sepsis (hypotension, polypnée, confusion, marbrures), purpura, signes de localisation graves, terrain à risque (neutropénie, asplénie, grossesse, immunodépression).",
    PILLY, saisie=vrai_faux("V La tolérance compte plus que le chiffre | Le chiffre compte plus que la tolérance",
                         "V Une asplénie est un terrain à risque | Une asplénie protège des infections graves",
                         "V Des marbrures sont un signe de gravité | Des marbrures sont un signe banal de fièvre")))
C(Carte("fiev-x-en1", "147-02", "signes", "Fièvre de l’enfant : gravité", "multi", 5,
    "Fièvre de l’enfant : signes de gravité ?",
    ["Aspect toxique", "Extrémités froides", "Temps de recoloration allongé", "Âge inférieur à 3 mois"],
    ["Comportement", "Hémodynamique", "Âge"],
    "Gravité pédiatrique",
    "Fièvre de l’enfant : signes de gravité = âge < 3 mois, aspect toxique (enfant geignard, inconsolable, hypotonique), troubles hémodynamiques (extrémités froides, TRC > 3 s, tachycardie), purpura, troubles de conscience, détresse respiratoire ; risque d’infection bactérienne sévère.",
    SFP, saisie=multiple("+Aspect toxique", "Extrémités chaudes et roses", "+Temps de recoloration allongé", "+Âge inférieur à 3 mois", "Rhinorrhée claire", "Fièvre à 38,5 °C bien tolérée")))
C(Carte("fiev-x-en2", "147-02", "prises-en-charge", "Fièvre du nourrisson", "single", 5,
    "Nourrisson de 6 semaines, fièvre à 38,5 °C, bon état : orientation ?",
    ["Évaluation hospitalière avec bilan"],
    ["Âge", "Infection bactérienne", "Moins de 3 mois"],
    "Âge à risque",
    "Avant 3 mois, toute fièvre impose une évaluation hospitalière (risque d’infection bactérienne sévère : pyélonéphrite, bactériémie, méningite), avec bilan biologique et urinaire, même si l’enfant paraît bien.",
    SFP, saisie=unique("+Évaluation hospitalière avec bilan", "Paracétamol et surveillance", "Amoxicilline à domicile", "Consultation chez le médecin traitant dans une semaine")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("fiev-y-at1", "147-05", "prises-en-charge", "Purpura fulminans", "single", 4,
    "Fièvre et purpura extensif au domicile : conduite immédiate ?",
    ["Ceftriaxone avant le transfert"],
    ["Céphalosporine", "Domicile", "Méningocoque"],
    "Urgence",
    "Devant un purpura fulminans, une céphalosporine de 3e génération (ceftriaxone, à défaut céfotaxime ou amoxicilline) est injectée dès le domicile, avant tout prélèvement, puis transfert en réanimation.",
    HAS, saisie=unique("+Ceftriaxone avant le transfert", "Hémocultures puis attente des résultats", "Paracétamol et réévaluation à 24 h", "Ponction lombaire puis antibiotique")))
C(Carte("fiev-y-at2", "147-05", "prises-en-charge", "Hémocultures et délai", "truefalse", 5,
    "Antibiothérapie urgente d’une fièvre sans diagnostic : vrai ou faux ?",
    ["Vrai"],
    ["Prélèvements", "Délai", "Hors urgence"],
    "Principes",
    "En urgence, l’antibiothérapie est débutée après hémocultures si elles ne la retardent pas. Hors des situations d’urgence, on ne prescrit pas d’antibiotique sans diagnostic : il masquerait le diagnostic (endocardite notamment).",
    PILLY, saisie=vrai_faux("V Les hémocultures précèdent l’antibiotique si elles ne le retardent pas | Les hémocultures sont faites 48 h après l’antibiotique",
                            "V Hors urgence, un antibiotique à l’aveugle masque le diagnostic | Hors urgence, un antibiotique à l’aveugle facilite le diagnostic",
                            "V Le sepsis avec défaillance d’organe est une urgence | Le sepsis avec défaillance d’organe peut attendre 48 h")))
C(Carte("fiev-y-at3", "147-05", "prises-en-charge", "Situations d’urgence", "sort", 5,
    "Fièvre sans diagnostic : antibiothérapie immédiate ou différée ?",
    ["Immédiate : purpura, choc, neutropénie, asplénie, méningite ; différée : fièvre isolée bien tolérée"],
    ["Terrain", "Gravité", "Tolérance"],
    "Tri",
    "Antibiothérapie urgente : purpura fulminans, sepsis avec défaillance d’organe ou choc, neutropénie fébrile, asplénie, suspicion de méningite bactérienne. Sinon, bilan d’abord sans antibiotique.",
    PILLY, saisie=tri("Antibiotique immédiat", "Bilan d’abord",
                      a=("Purpura fulminans", "Choc septique", "Neutropénie fébrile", "Fièvre chez un splénectomisé", "Méningite suspectée"),
                      b=("Fièvre isolée bien tolérée depuis 3 semaines", "Fièvre modérée chez un adulte sain stable", "Suspicion d’endocardite stable avant hémocultures"))))

# --- couverture 2026-12 (vague 6) ---
C(Carte("fiev-q-ex1", "147-04", "biologie", "BU puis ECBU", "single", 5,
    "Enfant fébrile, bandelette urinaire positive : examen suivant ?",
    ["ECBU par technique fiable"],
    ["Sondage", "Culture", "Prélèvement"],
    "Examen",
    "Examens de première intention devant une fièvre aiguë : hémogramme, CRP, hémocultures, bandelette urinaire puis ECBU par technique fiable si positive (sondage chez le nourrisson), radiographie thoracique selon les signes, frottis-goutte épaisse au retour de zone d’endémie ; chez l’enfant de plus de 3 mois sans signe de gravité, bilan limité.",
    SFP, saisie=unique("+ECBU par technique fiable", "Échographie rénale", "Scanner abdominal", "Hémocultures sans autre prélèvement")))
C(Carte("fiev-q-ex2", "147-04", "biologie", "Nourrisson < 3 mois", "single", 5,
    "Nourrisson de 1 mois fébrile : bilan ?",
    ["Bilan complet avec hospitalisation"],
    ["Âge", "Risque", "Bactérien"],
    "Terrain",
    "Avant 3 mois, une fièvre impose un bilan biologique complet (hémogramme, CRP, procalcitonine, hémocultures, ECBU, ponction lombaire selon le cas) et souvent une hospitalisation.",
    SFP, saisie=unique("+Bilan complet avec hospitalisation", "Paracétamol et revoir à 48 h", "Bandelette urinaire isolée", "Radiographie du thorax de face et de profil")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("fiev-j-def1", "147-01", "seuils", "Fièvre aiguë", "single", 4,
    "Fièvre aiguë : durée d’évolution maximale ?",
    ["Moins de 5 jours"],
    ["Durée", "Récente", "Classification"],
    "Définition",
    "La fièvre est une élévation de la température centrale au-dessus de 38 °C au repos ; fièvre aiguë si elle évolue depuis moins de 5 jours, prolongée au-delà de 3 semaines.",
    PILLY, saisie=unique("+Moins de 5 jours", "Moins de 6 heures", "Moins de 3 mois", "Moins d’un an")))
C(Carte("fiev-j-sym1", "147-06", "medicaments", "Aspirine enfant", "single", 5,
    "Fièvre de l’enfant : antipyrétique contre-indiqué ?",
    ["Aspirine"],
    ["Reye", "Salicylés", "Encéphalopathie"],
    "Contre-indication",
    "Fièvre de l’enfant : objectif de confort ; paracétamol 60 mg/kg/j en 4 prises en monothérapie ; ibuprofène possible sauf varicelle et infection bactérienne des tissus mous ; aspirine contre-indiquée chez l’enfant (syndrome de Reye).",
    SFP, saisie=unique("+Aspirine", "Paracétamol", "Ibuprofène", "Paracétamol en suppositoire")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("fiev-e-palu1", "147-03", "maladies", "Fièvre au retour de voyage", "single", 3,
    "Fièvre au retour d’Afrique subsaharienne depuis 10 jours : diagnostic à éliminer d’abord ?",
    ["Paludisme"],
    ["Zone d’endémie", "Frottis", "Urgence"],
    "Diagnostic",
    "Toute fièvre au retour d’une zone d’endémie est un paludisme jusqu’à preuve du contraire : frottis-goutte épaisse ou test rapide en urgence.",
    PILLY, saisie=unique("+Paludisme", "Dengue", "Fièvre typhoïde", "Grippe")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("fiev-d-nn1", "147-08", "prises-en-charge", "Fièvre du nouveau-né", "single", 4,
    "Fièvre chez un nourrisson de 15 jours, sans signe de gravité : conduite ?",
    ["Hospitalisation"],
    ["Moins de 28 jours", "Bactérie invasive"],
    "Orientation",
    "Toute fièvre chez un nouveau-né de moins de 28 jours impose l’hospitalisation, même sans signe de gravité : le risque d’infection bactérienne invasive est élevé. Bilan : hémogramme, CRP, procalcitonine, hémoculture, ECBU, ponction lombaire ; antibiothérapie probabiliste IV ± aciclovir si suspicion d’herpès.",
    SFP, saisie=unique("+Hospitalisation", "Paracétamol et revoir dans 48 h", "Amoxicilline orale à domicile", "Simple surveillance par les parents")))
C(Carte("fiev-d-nn2", "147-08", "biologie", "Bilan de la fièvre néonatale", "multi", 5,
    "Fièvre du nouveau-né de moins de 28 jours : examens ?",
    ["Hémogramme, CRP, procalcitonine, hémoculture, ECBU, PL"],
    ["Infection invasive", "Complet"],
    "Bilan",
    "Bilan complet d’emblée : hémogramme, CRP, procalcitonine, hémoculture, ECBU, ponction lombaire.",
    SFP, saisie=multiple("+Procalcitonine", "+Hémoculture", "+Ponction lombaire", "+ECBU", "Radiographie du crâne", "Radiographie du bassin")))
C(Carte("fiev-d-nn3", "147-08", "prises-en-charge", "Herpès néonatal", "single", 5,
    "Fièvre néonatale avec vésicules ou convulsions : traitement à ajouter ?",
    ["Aciclovir IV"],
    ["HSV", "Méningo-encéphalite"],
    "Antiviral",
    "Suspicion d’herpès néonatal (vésicules, convulsions, cytolyse, herpès maternel) : ajouter aciclovir IV à l’antibiothérapie probabiliste.",
    SFP, saisie=unique("+Aciclovir IV", "Oseltamivir oral", "Ganciclovir oral", "Ribavirine en aérosol")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("fiev-l-the1", "147-07", "mecanismes", "Fièvre et hyperthermie", "match", 4,
    "Situation et mécanisme : appariez.",
    ["Appariement"],
    ["Hypothalamus", "Température"],
    "Mécanismes",
    "Fièvre : pyrogènes exogènes (lipopolysaccharide) → cytokines (IL-1, IL-6, TNF) qui induisent la synthèse de prostaglandine E2 dans l’hypothalamus antérieur → élévation de la consigne ; l’organisme produit (frissons) et conserve la chaleur (vasoconstriction) jusqu’à atteindre la nouvelle consigne. Hyperthermie (coup de chaleur) : la production dépasse les capacités de thermolyse sans changement de consigne.",
    PILLY, saisie=appariement(("Fièvre", "Consigne hypothalamique élevée"), ("Coup de chaleur", "Thermolyse dépassée"), ("Frissons", "Production de chaleur"), ("Vasoconstriction cutanée", "Conservation de la chaleur"))))
C(Carte("fiev-l-the2", "147-07", "mecanismes", "Médiateur hypothalamique", "unique", 4,
    "Fièvre : médiateur final dans l’hypothalamus ?",
    ["Prostaglandine E2"],
    ["Cytokines", "Consigne"],
    "Médiateur",
    "Les cytokines pyrogènes (IL-1, IL-6, TNF-α) induisent la synthèse de prostaglandine E2 dans l’hypothalamus antérieur, qui élève la consigne thermique ; les antipyrétiques (paracétamol, AINS) agissent en inhibant cette synthèse, d’où leur inefficacité dans le coup de chaleur.",
    PILLY, saisie=unique("+Prostaglandine E2", "Histamine", "Sérotonine", "Leucotriène B4")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("fiev-p-def1", "147-01", "seuils", "Définition de la fièvre", "truefalse", 3,
    "Fièvre : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Température", "Mesure"],
    "Définition",
    "Fièvre : température centrale > 38 °C au repos, en l’absence d’activité physique intense, avec élévation du point d’équilibre hypothalamique (l’hyperthermie se fait sans modification de ce point). Fièvre prolongée au-delà de 3 semaines. Mesure buccale ou axillaire : ajouter environ 0,5 °C.",
    PILLY, saisie=vrai_faux("V Seuil de 38 °C au repos | Seuil de 37,5 °C après effort", "V Fièvre prolongée au-delà de 3 semaines | Fièvre prolongée au-delà de 3 jours", "V Hyperthermie sans changement du point d’équilibre | Hyperthermie par élévation du point d’équilibre")))
C(Carte("fiev-p-def2", "147-01", "mecanismes", "Fièvre ou hyperthermie", "unique", 4,
    "Coup de chaleur : mécanisme de l’élévation thermique ?",
    ["Hyperthermie sans réglage hypothalamique"],
    ["Température", "Thermorégulation"],
    "Mécanisme",
    "La fièvre élève le point d’équilibre hypothalamique (pyrogènes) ; l’hyperthermie (coup de chaleur, hyperthermie maligne) élève la température sans modification du point d’équilibre, par dépassement des capacités de thermolyse.",
    PILLY, saisie=unique("+Hyperthermie sans réglage hypothalamique", "Élévation du point d’équilibre par pyrogènes", "Libération d’interleukine 1", "Infection bactérienne occulte")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("fiev-n2-sym1", "147-06", "prises-en-charge", "Fièvre : traitement symptomatique", "truefalse", 2,
    "Fièvre : antipyrétiques et mesures physiques, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Antipyrétique", "Confort"],
    "Symptomatique",
    "Objectif = confort, pas l’apyrexie. Paracétamol en 1re intention, ibuprofène en alternative (à éviter en cas de varicelle ou d’infection des tissus mous). Pas d’alternance ni d’association d’antipyrétiques. Enveloppements froids et bains frais ne sont plus recommandés ; hydratation, ne pas trop couvrir.",
    SFP, saisie=vrai_faux("V Paracétamol en première intention | Ibuprofène en première intention chez tout enfant", "V Éviter l’ibuprofène en cas de varicelle | Ibuprofène conseillé en cas de varicelle", "V Bains frais non recommandés | Bains frais à 2 °C sous la température")))
C(Carte("fiev-n2-dia1", "147-03", "signes", "Fièvre au retour de voyage", "unique", 2,
    "Fièvre 10 jours après un séjour au Mali : examen urgent ?",
    ["Frottis-goutte épaisse"],
    ["Voyage", "Endémie"],
    "Urgence",
    "Toute fièvre au retour d’une zone d’endémie palustre est un paludisme jusqu’à preuve du contraire : frottis sanguin + goutte épaisse (ou test rapide) en urgence, résultat dans les 2 heures.",
    PILLY, saisie=unique("+Frottis-goutte épaisse", "Sérologie de la dengue", "Coproculture avec parasitologie des selles", "Radiographie thoracique")))
C(Carte("fiev-n2-ex1", "147-04", "biologie", "Nourrisson fébrile sans point d’appel", "multiple", 3,
    "Nourrisson de 6 semaines fébrile sans point d’appel : examens ?",
    ["ECBU", "NFS", "CRP ou PCT", "Hémocultures"],
    ["Nourrisson", "Bilan"],
    "Moins de 3 mois",
    "Avant 3 mois, une fièvre sans point d’appel impose un bilan : NFS, CRP/PCT, hémocultures, BU et ECBU ; ponction lombaire selon l’âge (avant 1 mois) ou l’état clinique ; radiographie thoracique si signes respiratoires. Après 3 mois sans signe de gravité, la BU suffit souvent en première intention.",
    SFP, saisie=multiple("+ECBU", "+NFS", "+CRP ou PCT", "+Hémocultures", "Scanner cérébral", "Sérologie EBV")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("fiev-w2-nn1", "147-08", "prises-en-charge", "Fièvre du nouveau-né", "truefalse", 2,
    "Fièvre chez un nouveau-né de moins de 28 jours : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Néonatal", "Température"],
    "Hospitalisation",
    "Toute fièvre chez un nouveau-né de moins de 28 jours impose l’hospitalisation, même en l’absence de signe de gravité, car le risque d’infection bactérienne invasive est élevé : bilan complet (hémocultures, ECBU, PL, CRP, PCT) et antibiothérapie probabiliste (céfotaxime + amoxicilline pour Listeria et entérocoque ± gentamicine). Suspicion d’herpès néonatal (herpès maternel, vésicules, convulsions) : aciclovir IV.",
    SFP, saisie=vrai_faux("V Hospitalisation sans exception | Surveillance à domicile si bon état général", "V Amoxicilline pour couvrir Listeria | Ceftriaxone en monothérapie", "V Aciclovir si herpès suspecté | Aciclovir réservé à la confirmation PCR")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("fiev-z2-enf1", "147-04", "biologie", "Fièvre sans point d’appel après 3 mois", "unique", 2,
    "Enfant de {12-24} mois fébrile sans gravité ni point d’appel : examen ?",
    ["Bandelette urinaire"],
    ["Fièvre", "Enfant"],
    "Examen",
    "Chez l’enfant de plus de 3 mois sans signe de gravité, fièvre sans orientation clinique : bandelette urinaire (puis ECBU si positive), le reste selon la durée et le contexte ; avant 3 mois (et surtout avant 1 mois) une fièvre impose un bilan biologique complet ; ponction lombaire si signes méningés.",
    HAS, saisie=unique("+Bandelette urinaire", "Ponction lombaire d’emblée", "Scanner thoracique", "Myélogramme")))
C(Carte("fiev-z2-pal1", "147-03", "biologie", "Test du paludisme", "unique", 2,
    "Fièvre au retour d’une zone d’endémie : délai du résultat du frottis-goutte épaisse ?",
    ["Dans les 2 heures"],
    ["Fièvre", "Voyage"],
    "Délai",
    "Toute fièvre au retour d’une zone d’endémie palustre est un paludisme jusqu’à preuve du contraire : frottis-goutte épaisse et test rapide en urgence, avec résultat dans les 2 heures. Interrogatoire : date de début, voyages, matériel étranger, terrain.",
    PILLY, saisie=unique("+Dans les 2 heures", "Sous 48 heures", "Sous 1 semaine", "Au prochain rendez-vous")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("fiev-c3-hyp1", "147-01", "mecanismes", "Fièvre et hyperthermie", "truefalse", 2,
    "Fièvre et hyperthermie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Température", "Mécanisme"],
    "Mécanisme",
    "Fièvre : température ≥ 38 °C au repos, en l’absence d’activité physique intense, par élévation du point d’équilibre hypothalamique ; hyperthermie (coup de chaleur, d’une ambiance chaude) : élève la température sans modification du point d’équilibre, par dépassement des capacités de thermolyse ; mesure rectale de référence chez le nourrisson (thermomètre électronique, les thermomètres à mercure sont interdits) ; axillaire : ajouter environ 0,5 °C.",
    SFP, saisie=vrai_faux("V Hyperthermie : point d’équilibre inchangé | Hyperthermie : point d’équilibre relevé", "V Axillaire : ajouter 0,5 °C | Axillaire : retirer 0,5 °C", "V Thermomètres à mercure interdits | Thermomètre à mercure recommandé")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("fiev-f3-adu1", "147-04", "biologie", "Fièvre de l’adulte : hémocultures", "unique", 2,
    "Fièvre aiguë de l’adulte : moment idéal des hémocultures ?",
    ["Avant tout antibiotique"],
    ["Fièvre", "Sang"],
    "Moment",
    "Fièvre aiguë sans point d’appel de l’adulte : NFS, CRP, hémocultures (avant tout antibiotique, idéalement lors de pics, frissons ou hypothermie, au moins 2 paires, volume suffisant), BU/ECBU, radiographie thoracique, bilan hépatique ; frottis-goutte épaisse si retour de zone d’endémie palustre ; selon orientation : sérologies, imagerie.",
    PILLY, saisie=unique("+Avant tout antibiotique", "Après 48 h d’antibiotique", "Si la fièvre dépasse 40 °C", "Le lendemain matin à jeun")))
C(Carte("fiev-f3-ter1", "147-03", "signes", "Fièvre : terrains à risque", "multiple", 2,
    "Fièvre aiguë : terrains imposant une évaluation urgente ?",
    ["Asplénie", "Neutropénie", "Nourrisson de moins de 3 mois"],
    ["Fièvre", "Terrain"],
    "Terrains",
    "Démarche devant une fièvre aiguë : gravité (sepsis, purpura, signes neurologiques), terrain (neutropénie, asplénie, immunodépression, grossesse, âges extrêmes, prothèse valvulaire, cirrhose, diabète), anamnèse (voyage, contage, animaux, médicaments, gestes invasifs), examen complet ; terrains à risque : évaluation rapide et antibiothérapie plus précoce.",
    HAS, saisie=multiple("+Asplénie", "+Neutropénie", "+Nourrisson de moins de 3 mois", "Adulte jeune sans antécédent", "Fièvre chez un adulte vacciné à jour")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("fiev-l3-ex1", "147-04", "biologie", "Fièvre aiguë : examens", "truefalse", 2,
    "Examens de première intention d’une fièvre aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fièvre", "Bilan"],
    "Première intention",
    "Toute fièvre au retour de zone d’endémie palustre impose un frottis sanguin et une goutte épaisse (ou test rapide) en urgence ; nourrisson fébrile sans point d’appel : bandelette urinaire puis ECBU par technique fiable si positive ; enfant de plus de 3 mois sans signe de gravité avec fièvre bien tolérée : examens orientés par la clinique, pas de bilan sanguin d’emblée ; fièvre sans orientation de l’adulte : NFS, CRP, hémocultures, bandelette urinaire, radiographie thoracique selon le contexte.",
    PILLY, saisie=vrai_faux("V Retour de zone d’endémie : frottis et goutte épaisse en urgence | Retour de zone d’endémie : frottis différé au lendemain", "V Nourrisson sans point d’appel : bandelette urinaire | Nourrisson sans point d’appel : examen urinaire inutile", "F Enfant de plus de 3 mois sans gravité : bilan sanguin d’emblée | Enfant de plus de 3 mois sans gravité : examens orientés par la clinique")))
C(Carte("fiev-l3-dem1", "147-03", "prises-en-charge", "Fièvre aiguë : démarche", "order", 2,
    "Fièvre aiguë : remettre la démarche diagnostique dans l’ordre",
    ["Ordre"],
    ["Fièvre", "Démarche"],
    "Démarche",
    "Démarche devant une fièvre aiguë : rechercher d’abord les signes de gravité (sepsis, purpura, signes neurologiques), puis interrogatoire (date de début, voyage récent en zone d’endémie palustre, matériel étranger, terrain, contage), examen clinique complet à la recherche d’un foyer, puis examens orientés ; toute fièvre au retour d’une zone d’endémie palustre est un paludisme jusqu’à preuve du contraire.",
    PILLY, saisie=ordre("Rechercher les signes de gravité", "Interrogatoire : début, voyage, matériel", "Examen clinique à la recherche d’un foyer", "Examens complémentaires orientés")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("fiev-o3-pal1", "147-03", "prises-en-charge", "Fièvre au retour de voyage", "multiple", 2,
    "Fièvre au retour de zone d’endémie palustre : conduite initiale ?",
    ["Frottis sanguin et goutte épaisse", "Résultat dans les 2 heures", "Recherche de signes de gravité", "Répéter si négatif"],
    ["Voyage", "Fièvre"],
    "Paludisme",
    "Toute fièvre au retour d’une zone d’endémie palustre est un paludisme jusqu’à preuve du contraire : frottis sanguin + goutte épaisse (ou test rapide en urgence), résultat dans les 2 heures, à répéter si négatif et suspicion persistante ; rechercher des signes de gravité ; autres diagnostics : dengue, typhoïde, rickettsioses, arboviroses, VIH (comportements à risque), infection urinaire (bandelette urinaire).",
    PILLY, saisie=multiple("+Frottis sanguin et goutte épaisse", "+Résultat dans les 2 heures", "+Recherche de signes de gravité", "+Répéter si négatif", "Attendre 72 h d’évolution", "Traitement antipaludique d’office sans prélèvement")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("fiev-q3-iso1", "147-03", "prises-en-charge", "Fièvre aiguë isolée : démarche", "truefalse", 2,
    "Fièvre aiguë isolée de l’adulte : bandelette, voyage et surveillance, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Température", "Adulte"],
    "Démarche",
    "Démarche devant une fièvre aiguë : rechercher des signes de gravité et un terrain à risque, interrogatoire (voyage, contage, comportements à risque), examen complet, bandelette urinaire ; toute fièvre au retour d’une zone d’endémie palustre est un paludisme jusqu’à preuve du contraire (frottis-goutte épaisse ou test rapide en urgence) ; sans gravité ni orientation, une surveillance est possible.",
    PILLY, saisie=vrai_faux("V Bandelette urinaire utile | Bandelette urinaire sans intérêt", "V Retour de zone palustre : paludisme jusqu’à preuve du contraire | Retour de zone palustre : paludisme exclu sans frissons", "V Surveillance possible sans gravité | Antibiothérapie immédiate pour tous")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("fiev-r3-int1", "147-03", "etiologies", "Fièvre aiguë : interrogatoire", "multiple", 2,
    "Fièvre aiguë de l’adulte : éléments d’interrogatoire orientant l’étiologie ?",
    ["Voyage récent", "Contage", "Comportements à risque", "Matériel étranger implanté"],
    ["Interrogatoire", "Fièvre"],
    "Orientation",
    "Démarche devant une fièvre aiguë : rechercher des signes de gravité et un terrain à risque, interrogatoire (voyage, contage, comportements à risque, animaux, matériel étranger, porte d’entrée), examen complet, bandelette urinaire ; fièvre au retour de zone d’endémie : paludisme jusqu’à preuve du contraire, frottis-goutte épaisse ou test rapide en urgence.",
    PILLY, saisie=multiple("+Voyage récent", "+Contage", "+Comportements à risque", "+Matériel étranger implanté", "Groupe sanguin", "Couleur des yeux")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("fiev-s3-phy1", "147-06", "prises-en-charge", "Fièvre de l’enfant : mesures physiques", "unique", 2,
    "Fièvre de l’enfant : mesures physiques recommandées ?",
    ["Découvrir l’enfant, le faire boire"],
    ["Enfant", "Température"],
    "Mesures",
    "Fièvre de l’enfant : objectif de confort ; paracétamol en première intention, AINS à éviter en cas de varicelle ou d’infection bactérienne des tissus mous ; pas d’alternance systématique ni d’association d’antipyrétiques ; mesures physiques simples (découvrir l’enfant, proposer à boire, ne pas trop chauffer la pièce) ; bains et enveloppements froids ne sont plus recommandés.",
    SFP, saisie=unique("+Découvrir l’enfant, le faire boire", "Bain tiède systématique 2 °C sous la température", "Enveloppements froids", "Frictions alcoolisées")))
C(Carte("fiev-s3-bu1", "147-04", "biologie", "Fièvre de l’enfant : bilan", "truefalse", 2,
    "Enfant fébrile sans point d’appel, sans gravité : examens, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Fièvre"],
    "Bilan",
    "Examens de première intention d’une fièvre : chez le nourrisson de moins de 3 mois, une fièvre impose un bilan biologique complet ; chez l’enfant plus grand sans gravité ni point d’appel, l’infection urinaire est fréquente et la BU suffit souvent en première intention (ECBU si positive) ; ponction lombaire si signes méningés.",
    SFP, saisie=vrai_faux("V Infection urinaire fréquente | Infection urinaire exceptionnelle", "V Bandelette urinaire souvent suffisante d’abord | ECBU d’emblée sans bandelette", "V Ponction lombaire si signes méningés | Ponction lombaire en première intention")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-147-01", "147-05", "etiologies", "Fièvre aiguë", "unique", 5,
    "Nourrisson fébrile : à moins de quel âge hospitaliser d’emblée ?",
    ["6 semaines"],
    ["Bilan complet", "Infection bactérienne sévère"],
    "Repère",
    "Avant 6 semaines, toute fièvre impose bilan infectieux et hospitalisation, antibiotique large.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+6 semaines", "6 mois", "3 mois et demi", "2 ans")))
C(Carte("v70-147-02", "147-06", "medicaments", "Fièvre aiguë", "unique", 5,
    "Ibuprofène et fièvre chez l’enfant : dans quelle infection l’éviter absolument ?",
    ["Varicelle"],
    ["Surinfection cutanée", "Fasciite"],
    "Traitement",
    "AINS et varicelle : risque d’infection invasive à streptocoque A.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+Varicelle", "Oreillons", "Rhume", "Roséole")))
C(Carte("v70-147-03", "147-06", "prises-en-charge", "Fièvre aiguë", "unique", 4,
    "Enfant à 38,6 °C qui joue : faut-il un antipyrétique ?",
    ["Non, si confortable"],
    ["Bien-être recherché", "Hydratation"],
    "Principe",
    "On traite l’inconfort, pas le chiffre ; la fièvre n’est pas dangereuse en soi.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+Non, si confortable", "Non, jamais avant 40 °C", "Oui, dès 38 °C", "Oui, toutes les 6 h")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-147-04", "147-05", "prises-en-charge", "Fièvre aiguë", "unique", 4,
    "Fièvre et méningisme, ponction retardée : que faire en premier ?",
    ["Hémoculture puis antibiotique"],
    ["Moins d’une heure", "Dexaméthasone"],
    "Prise en charge",
    "Ne jamais retarder l’antibiotique : hémocultures, dexaméthasone, C3G.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Hémoculture puis antibiotique", "IRM puis ponction", "Antipyrétique et surveillance", "Antiviral seul")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-147-05", "147-02", "seuils", "Fièvre aiguë", "unique", 6,
    "Fièvre de l’enfant bien tolérée : à partir de combien de jours réexaminer ?",
    ["3 jours"],
    ["Au-delà de 72 heures", "Chercher une bactérie"],
    "Durée",
    "Dès cinq jours, penser au Kawasaki.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+3 jours", "12 heures", "10 jours", "3 semaines")))
C(Carte("v70-147-06", "147-06", "seuils", "Fièvre de l’enfant", "unique", 5,
    "À partir de quelle température parle-t-on de fièvre ?",
    ["38 °C"],
    ["Au repos", "Sans effort ni chaleur excessive"],
    "Seuil",
    "En dessous de 38,5 °C et bien toléré : pas de médicament.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+38 °C", "37 °C", "39 °C", "40 °C")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-147-07", "147-01", "mecanismes", "Fièvre", "unique", 6,
    "Température normale : à quel moment du jour culmine-t-elle ?",
    ["En fin d’après-midi"],
    ["Rythme circadien", "Écart de 0,5 °C"],
    "Mécanisme",
    "Mesurer au repos, à distance d’un repas.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+En fin d’après-midi", "Au réveil", "En pleine nuit", "Vers 4 heures du matin")))
C(Carte("v70-147-08", "147-05", "medicaments", "Fièvre", "unique", 7,
    "Fièvre isolée bien tolérée : pourquoi s’abstenir d’antibiotique ?",
    ["Il masque le diagnostic"],
    ["Prélèvements négativés", "Réévaluer"],
    "Antibiothérapie",
    "Exceptions : neutropénie, asplénie, purpura, sepsis.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Il masque le diagnostic", "Il provoque la fièvre", "Il est inactif à 39 °C", "Il retarde la guérison virale")))
C(Carte("v70-147-09", "147-05", "biologie", "Fièvre", "unique", 7,
    "Cirrhotique fébrile au ventre tendu : quel geste avant l’antibiotique ?",
    ["Ponction d’ascite"],
    ["Polynucléaires > 250/mm³", "Ensemencer des flacons"],
    "Geste",
    "Céfotaxime et albumine si l’infection est confirmée.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Ponction d’ascite", "Ponction pleurale", "Myélogramme", "Biopsie du foie")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-147-10", "147-02", "signes", "Fièvre aiguë", "unique", 7,
    "Fièvre et souffle nouveau : quel signe aux doigts chercher ?",
    ["Faux panaris d’Osler"],
    ["Pulpe douloureuse", "Endocardite"],
    "Sémiologie",
    "Érythème de Janeway : paume, indolore.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Faux panaris d’Osler", "Nodules d’Heberden", "Leuconychie", "Sclérodactylie")))
C(Carte("v70-147-11", "147-06", "medicaments", "Fièvre de l’enfant", "unique", 5,
    "Paracétamol chez l’enfant : quel intervalle minimal entre deux prises ?",
    ["6 heures"],
    ["15 mg/kg par prise", "4 prises par jour"],
    "Durée",
    "La pipette graduée en kilos évite les erreurs.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+6 heures", "1 heure", "2 heures", "12 heures")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-147-12", "147-05", "sante-publique", "Fièvre", "unique", 7,
    "Porteur de drépanocytose fébrile : à partir de quelle température consulter en urgence ?",
    ["38,5 °C"],
    ["Asplénie fonctionnelle", "Pneumocoque"],
    "Seuil",
    "C3G si forme sévère.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+38,5 °C", "36,5 °C", "40 °C", "41 °C")))
C(Carte("v70-147-13", "147-06", "sante-publique", "Fièvre", "unique", 7,
    "Convulsion fébrile simple : quel antiépileptique préventif ?",
    ["Aucun"],
    ["Bon pronostic", "Antipyrétique de confort"],
    "Santé publique",
    "Le paracétamol ne prévient pas la récidive.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+Aucun", "Valproate", "Phénobarbital", "Diazépam quotidien")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-147-14", "147-07", "mecanismes", "Fièvre", "unique", 7,
    "Fièvre : quelle structure règle la température centrale ?",
    ["Hypothalamus antérieur"],
    ["Aire préoptique", "Prostaglandine E2"],
    "Anatomie",
    "Coup de chaleur : consigne normale.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Hypothalamus antérieur", "Hippocampe", "Thyroïde", "Hypophyse postérieure")))
C(Carte("v70-147-15", "147-07", "mecanismes", "Fièvre", "unique", 7,
    "Pourquoi le paracétamol n’agit-il pas dans le coup de chaleur ?",
    ["Consigne thermique normale"],
    ["Refroidissement physique", "Défaut de perte de chaleur"],
    "Mécanisme",
    "Glace, eau, ventilation.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Consigne thermique normale", "Dose insuffisante", "Absorption nulle", "Prostaglandines trop hautes")))
C(Carte("v70-147-16", "147-08", "sante-publique", "Fièvre du nourrisson", "unique", 7,
    "Nouveau-né fébrile avant 28 jours : quelle fréquence d’infection bactérienne sévère ?",
    ["≈ 10 à 20 %"],
    ["Surtout urinaire", "D’où l’hospitalisation"],
    "Proportion",
    "Bon état général trompeur.",
    ("GPIP-SFP · Fièvre du nourrisson de moins de 3 mois, recommandations", "https://gpip.sfpediatrie.com"), saisie=unique("+≈ 10 à 20 %", "≈ 3 %", "≈ 90 %", "≈ 1 %")))
C(Carte("v71-147-01", "147-06", "medicaments", "Paracétamol", "unique", 3,
    "Paracétamol 15 mg/kg quatre fois par jour : quelle dose quotidienne ?",
    ["60 mg/kg"],
    ["Dose maximale courante", "Enfant"],
    "Dose",
    "15 × 4 = 60. Au-delà, le risque hépatique augmente, surtout en cas de jeûne.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+60 mg/kg", "30 mg/kg", "45 mg/kg", "120 mg/kg")))
C(Carte("v71-147-02", "147-06", "medicaments", "Syndrome de Reye", "unique", 4,
    "Syndrome de Reye : quel médicament de la fièvre l’a provoqué ?",
    ["Aspirine"],
    ["Encéphalopathie et foie", "Contexte viral"],
    "Médicament",
    "Grippe ou varicelle, puis vomissements et coma. L’aspirine n’a plus sa place comme antipyrétique de l’enfant.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+Aspirine", "Paracétamol", "Codéine", "Amoxicilline")))
C(Carte("v71-147-03", "147-06", "complications", "AINS et peau", "unique", 5,
    "Ibuprofène et surinfection cutanée grave : quelle éruption virale de l’enfant ?",
    ["Varicelle"],
    ["Streptocoque A", "Fasciite"],
    "Éruption",
    "Les AINS favoriseraient les fasciites à streptocoque. On garde le paracétamol.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+Varicelle", "Rougeole", "Roséole", "Rubéole")))
C(Carte("v71-147-04", "147-06", "prises-en-charge", "Mesures physiques", "unique", 3,
    "Bain froid abandonné contre la fièvre : que conseiller à la place ?",
    ["Découvrir et faire boire"],
    ["Confort", "Pièce tempérée"],
    "Conseil",
    "Le bain froid est inconfortable et inefficace. On habille légèrement et on propose à boire souvent.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+Découvrir et faire boire", "Couvrir davantage", "Frictionner à l’alcool", "Donner des glaçons")))
C(Carte("v71-147-05", "147-06", "seuils", "Seuil de fièvre", "unique", 2,
    "Thermomètre rectal : quel seuil définit la fièvre du nourrisson ?",
    ["38 °C"],
    ["Sans effort ni excès de vêtements", "Urgence avant 3 mois"],
    "Seuil",
    "Avant trois mois, atteindre ce seuil impose un avis médical le jour même.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+38 °C", "37,2 °C", "37,5 °C", "39 °C")))
C(Carte("v71-147-06", "147-06", "medicaments", "Crises fébriles", "unique", 6,
    "Deux convulsions fébriles simples à 2 ans : quel traitement de fond ?",
    ["Aucun"],
    ["Pronostic bénin", "Diazépam rectal si crise longue"],
    "Traitement",
    "Les antipyrétiques systématiques ne préviennent pas non plus les récidives. On informe les parents.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+Aucun", "Valproate", "Phénobarbital", "Lévétiracétam")))
C(Carte("v71-147-07", "147-02", "etiologies", "Fièvre du voyageur", "unique", 3,
    "Fièvre après un séjour en Afrique tropicale : quelle maladie écarter le jour même ?",
    ["Paludisme à P. falciparum"],
    ["Moins de trois mois", "Frottis et goutte épaisse"],
    "Maladie",
    "Il tue en quelques jours. Une prophylaxie bien suivie ne l’exclut pas.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Paludisme à P. falciparum", "Dengue", "Fièvre typhoïde", "Hépatite A")))
C(Carte("v71-147-08", "147-02", "prises-en-charge", "Fièvre isolée", "unique", 4,
    "Enfant en forme mais toujours fiévreux : au bout de combien de jours le revoir ?",
    ["3 jours"],
    ["Plus tôt si l’état change", "Examen complet"],
    "Délai",
    "Avant trois mois, on examine sans attendre toute fièvre.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+3 jours", "12 heures", "7 jours", "15 jours")))
C(Carte("v71-147-09", "147-02", "signes", "Doigt douloureux", "unique", 7,
    "Quel nodule douloureux de la pulpe signe parfois une endocardite ?",
    ["Faux panaris d’Osler"],
    ["Rouge, fugace", "Hémocultures"],
    "Nodule",
    "Les plaques de Janeway, elles, sont indolores et siègent sur les paumes.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Faux panaris d’Osler", "Nodule d’Heberden", "Panaris vrai", "Tophus")))
C(Carte("v71-147-10", "147-06", "prises-en-charge", "Fièvre bien vécue", "unique", 3,
    "Enfant fiévreux mais souriant : quel traitement donner ?",
    ["Aucun, s’il est confortable"],
    ["Hydrater, découvrir", "Chiffre isolé"],
    "Conduite",
    "On traite l’inconfort et non le chiffre. La fièvre n’abîme pas le cerveau.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+Aucun, s’il est confortable", "Paracétamol et ibuprofène alternés", "Bain froid", "Aspirine")))
C(Carte("v71-147-11", "147-06", "medicaments", "Rythme des prises", "unique", 3,
    "Combien d’heures séparent deux doses de paracétamol chez un enfant ?",
    ["6 heures"],
    ["15 mg/kg par prise", "60 mg/kg par jour"],
    "Intervalle",
    "Quatre prises par jour au plus. Vérifier que rien d’autre n’en contient.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+6 heures", "1 heure", "2 heures", "24 heures")))
C(Carte("v71-147-12", "147-01", "seuils", "Bébé tiède ou bébé chaud", "unique", 1,
    "Quelle température définit la fièvre, mesurée sans effort ni couverture ?",
    ["38 °C"],
    ["Bilan à l’hôpital", "Mesure confirmée"],
    "Seuil",
    "À cet âge, une fièvre isolée justifie un bilan.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+38 °C", "37,2 °C", "39,5 °C", "40 °C")))
C(Carte("v71-147-13", "147-01", "imagerie", "Le mercure a disparu", "unique", 1,
    "Mercure interdit : quel appareil le remplace à domicile ?",
    ["Thermomètre électronique"],
    ["Embout souple", "Signal sonore"],
    "Appareil",
    "Les bandelettes frontales sont peu fiables.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+Thermomètre électronique", "Bandelette frontale colorée", "Caméra thermique", "Capteur de peau")))
C(Carte("v71-147-14", "147-05", "medicaments", "La réanimation des tropiques", "unique", 1,
    "Accès palustre grave : quel traitement débuter en réanimation ?",
    ["Artésunate IV"],
    ["Trois doses en 24 heures", "Hémolyse retardée à surveiller"],
    "Traitement",
    "On surveille une hémolyse retardée pendant un mois.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Artésunate IV", "Méfloquine orale", "Doxycycline seule", "Chloroquine orale")))
C(Carte("v71-147-15", "147-05", "prises-en-charge", "Une injection sur le pas de la porte", "unique", 1,
    "Purpura fébrile nécrotique vu à domicile : que faire avant l’arrivée du SAMU ?",
    ["Ceftriaxone avant le transfert"],
    ["Intraveineux ou intramusculaire", "Isolement gouttelettes"],
    "Conduite",
    "La voie intramusculaire convient si la veine échappe.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Ceftriaxone avant le transfert", "Hémocultures puis attente", "Transfusion de plaquettes", "Aspirine et repos")))
C(Carte("v71-147-16", "147-05", "prises-en-charge", "Ne pas perdre une heure", "unique", 2,
    "Méningite probable et scanner obligatoire avant la ponction : que faire tout de suite ?",
    ["Hémoculture puis antibiotique"],
    ["Dexaméthasone associée", "Moins d’une heure"],
    "Séquence",
    "La dexaméthasone accompagne la première injection.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Hémoculture puis antibiotique", "Attendre le résultat du scanner", "Ponction malgré tout", "Antiviral seul")))
C(Carte("v71-147-17", "147-05", "medicaments", "Savoir ne rien prescrire", "unique", 1,
    "Fièvre nue sans gravité : quel risque fait courir un antibiotique donné à l’aveugle ?",
    ["Il masque le diagnostic"],
    ["Endocardite négativée", "Réévaluer à 48 heures"],
    "Risque",
    "Les cultures se négativent, l’endocardite passe inaperçue.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Il masque le diagnostic", "Il augmente la fièvre", "Il déclenche une migraine", "Il provoque une anémie")))
C(Carte("v71-147-18", "147-05", "seuils", "Une rate qui ne protège plus", "unique", 2,
    "Enfant SS sans fonction splénique : quelle fièvre impose l’hôpital le jour même ?",
    ["38,5 °C"],
    ["Pneumocoque", "Pénicilline préventive"],
    "Seuil",
    "Le pneumocoque est le premier germe redouté.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+38,5 °C", "37,2 °C", "40,5 °C", "41 °C")))
C(Carte("v71-147-19", "147-05", "seuils", "Trop petit pour attendre", "unique", 1,
    "Bébé à 38,3 °C sans foyer : jusqu’à quel âge l’hôpital est-il systématique ?",
    ["6 semaines"],
    ["Bilan complet", "Antibiotique probabiliste"],
    "Âge",
    "Le risque d’infection bactérienne grave est élevé.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+6 semaines", "3 jours", "6 mois", "2 ans")))
C(Carte("v71-147-20", "147-05", "prises-en-charge", "Un ventre plein et 38 °C", "unique", 1,
    "Quel prélèvement cherche plus de 250 neutrophiles par millimètre cube ?",
    ["Ponction d’ascite"],
    ["Neutrophiles > 250/mm³", "Albumine ensuite"],
    "Prélèvement",
    "Plus de 250 neutrophiles imposent le traitement.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Ponction d’ascite", "Coproculture", "Biopsie du foie", "Lavage alvéolaire")))
C(Carte("v71-147-21", "147-04", "biologie", "Confirmer avant de traiter", "unique", 1,
    "Leucocytes et nitrites chez une fillette à 39 °C : quel prélèvement envoyer ?",
    ["ECBU par technique fiable"],
    ["Miction au vol ou sondage", "Avant l’antibiotique"],
    "Prélèvement",
    "La poche adhésive expose aux contaminations.",
    ("GPIP-SFP · Fièvre du nourrisson de moins de 3 mois, recommandations", "https://gpip.sfpediatrie.com"), saisie=unique("+ECBU par technique fiable", "Hémocultures seules", "Coproculture", "Poche collée pendant deux heures")))
C(Carte("v71-147-22", "147-04", "prises-en-charge", "Aucune fièvre n’est banale", "unique", 2,
    "38,4 °C à cinq semaines de vie, bon état général : que faire ?",
    ["Bilan complet avec hospitalisation"],
    ["Infection néonatale tardive", "Pédiatrie sans délai"],
    "Conduite",
    "Une infection invasive est à redouter malgré un aspect rassurant.",
    ("GPIP-SFP · Fièvre du nourrisson de moins de 3 mois, recommandations", "https://gpip.sfpediatrie.com"), saisie=unique("+Bilan complet avec hospitalisation", "Paracétamol et revoir à 48 heures", "Amoxicilline à domicile", "Bandelette seule au cabinet")))
C(Carte("v71-147-23", "147-04", "prises-en-charge", "Deux flacons d’abord", "unique", 1,
    "Sepsis suspecté aux urgences : quand prélever le sang pour culture ?",
    ["Avant tout antibiotique"],
    ["Deux paires", "Volume suffisant"],
    "Moment",
    "Une dose déjà reçue rend souvent la culture stérile.",
    ("GPIP-SFP · Fièvre du nourrisson de moins de 3 mois, recommandations", "https://gpip.sfpediatrie.com"), saisie=unique("+Avant tout antibiotique", "Après la première perfusion", "Au bout de 48 heures", "Après le scanner")))
C(Carte("v71-147-24", "147-03", "etiologies", "Une fièvre, mais chez qui ?", "unique", 1,
    "Splénectomie, chimiothérapie, corticoïdes : quel terrain rend une fièvre urgente ?",
    ["Immunodépression"],
    ["Neutropénie", "Antibiothérapie sans attendre"],
    "Terrain",
    "Une fièvre du neutropénique se traite dans l’heure.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Immunodépression", "Allergie aux pollens", "Surpoids", "Hypercholestérolémie")))
C(Carte("v71-147-25", "147-03", "etiologies", "Une urgence de voyageur", "unique", 1,
    "Fièvre dans les trois mois après un séjour tropical : que chercher le jour même ?",
    ["Paludisme"],
    ["Frottis et goutte épaisse", "Chimioprophylaxie mal suivie"],
    "Diagnostic",
    "Le frottis se fait en urgence, résultat en deux heures.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Paludisme", "Dengue", "Fièvre typhoïde", "Schistosomose")))
C(Carte("v71-147-26", "147-08", "medicaments", "Deux antibiotiques à trois semaines", "unique", 2,
    "Fièvre chez un bébé de trois semaines, LCS normal : quelle association débuter ?",
    ["Céfotaxime et amoxicilline"],
    ["Listeria et streptocoque B", "Gentamicine en plus si gravité"],
    "Antibiothérapie",
    "L’amoxicilline couvre Listeria.",
    ("GPIP-SFP · Fièvre du nourrisson de moins de 3 mois, recommandations", "https://gpip.sfpediatrie.com"), saisie=unique("+Céfotaxime et amoxicilline", "Ceftriaxone et macrolide", "Vancomycine et rifampicine", "Cotrimoxazole et aciclovir")))
C(Carte("v71-147-27", "147-08", "medicaments", "Un virus venu de la mère", "unique", 2,
    "Nouveau-né fébrile, bouquet vésiculeux du cuir chevelu : quel antiviral débuter sans attendre la PCR ?",
    ["Aciclovir IV"],
    ["Herpès néonatal", "Vingt et un jours si méningite"],
    "Traitement",
    "Un herpès néonatal peut être mortel.",
    ("GPIP-SFP · Fièvre du nourrisson de moins de 3 mois, recommandations", "https://gpip.sfpediatrie.com"), saisie=unique("+Aciclovir IV", "Oséltamivir", "Ganciclovir oral", "Ribavirine")))
C(Carte("v71-147-28", "147-08", "sante-publique", "Un risque trop haut pour attendre", "unique", 3,
    "Bilan systématique justifié par la fréquence des infections : laquelle, avant un mois ?",
    ["≈ 10 à 20 %"],
    ["Urinaire le plus souvent", "Justifie le bilan systématique"],
    "Fréquence",
    "L’infection urinaire est la plus fréquente.",
    ("GPIP-SFP · Fièvre du nourrisson de moins de 3 mois, recommandations", "https://gpip.sfpediatrie.com"), saisie=unique("+≈ 10 à 20 %", "≈ 0,1 %", "≈ 1 %", "≈ 60 à 70 %")))
C(Carte("v71-147-29", "147-08", "prises-en-charge", "Trop jeune pour rentrer", "unique", 1,
    "Bébé fébrile de deux semaines, examen normal : retour à domicile ou autre choix ?",
    ["Hospitalisation"],
    ["Bilan complet avec ponction lombaire", "Examen clinique peu fiable"],
    "Conduite",
    "L’examen clinique ne suffit pas à rassurer à cet âge.",
    ("GPIP-SFP · Fièvre du nourrisson de moins de 3 mois, recommandations", "https://gpip.sfpediatrie.com"), saisie=unique("+Hospitalisation", "Consultation le lendemain", "Paracétamol à domicile", "Appel dans 48 heures")))
C(Carte("v71-147-30", "147-06", "medicaments", "Des boutons, donc pas celui-là", "unique", 2,
    "Fièvre de l’enfant : quel médicament éviter pendant la varicelle ?",
    ["L’ibuprofène"],
    ["Fasciite", "Streptocoque A"],
    "Médicament",
    "Il est aussi à éviter en cas de déshydratation.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+L’ibuprofène", "Le paracétamol", "L’aciclovir", "Le sérum physiologique")))
C(Carte("v71-147-31", "147-06", "prises-en-charge", "Le bain froid de grand-mère", "unique", 1,
    "Fièvre et mesures physiques : que dire de l’eau fraîche ?",
    ["Bains frais non recommandés"],
    ["Inconfort", "Frissons"],
    "Avis",
    "On découvre l’enfant et on lui propose à boire.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+Bains frais non recommandés", "Bains frais toutes les heures", "Enveloppements glacés", "Bains froids avant le paracétamol")))
C(Carte("v71-147-32", "147-06", "prises-en-charge", "Pour qu’il se sente mieux", "unique", 1,
    "Traitement symptomatique de la fièvre : dans quel but ?",
    ["Pour le confort de l’enfant"],
    ["Pleurs", "Refus de jouer"],
    "But",
    "La fièvre bien tolérée n’a pas à être traitée.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+Pour le confort de l’enfant", "Pour la prévention des convulsions", "Pour la guérison de l’infection", "Pour l’arrêt de la contagion")))
C(Carte("v71-147-33", "147-02", "complications", "La peau noircit vite", "unique", 2,
    "Fièvre et douleur disproportionnée d’un membre : quelle infection opérer sans délai ?",
    ["Une cellulite nécrosante"],
    ["Crépitation", "Bulles hémorragiques"],
    "Infection",
    "Syndrome méningé et purpura sont les autres urgences.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Une cellulite nécrosante", "Un érysipèle simple", "Une lymphangite", "Une folliculite")))
C(Carte("v71-147-34", "147-02", "signes", "Il gémit et tient mal sa tête", "unique", 2,
    "Fièvre du nourrisson : quel comportement est un signe de gravité ?",
    ["Geignard et hypotonique"],
    ["Teint gris", "Ne fixe pas"],
    "Comportement",
    "Un âge inférieur à trois mois et un purpura en sont d’autres.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Geignard et hypotonique", "Souriant et joueur", "Affamé et agité", "Bavard et insomniaque")))
C(Carte("v71-147-35", "147-02", "signes", "Trois secondes et plus", "unique", 2,
    "Fièvre de l’enfant : quel signe cutané de gravité mesurer à la pulpe ?",
    ["Un temps de recoloration allongé"],
    ["Plus de 3 secondes", "Extrémités froides"],
    "Signe",
    "Un aspect toxique ou un âge de moins de 3 mois alertent aussi.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Un temps de recoloration allongé", "Une desquamation", "Une sueur", "Une hyperpigmentation")))
C(Carte("v71-147-36", "147-02", "signes", "Des dessins violets aux genoux", "unique", 1,
    "Fièvre aiguë : quel signe cutané des genoux témoigne de gravité ?",
    ["Des marbrures"],
    ["Hypoperfusion", "Score de 0 à 5"],
    "Signe",
    "La tolérance compte plus que le chiffre de température.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Des marbrures", "Des vergetures", "Des taches de Janeway", "Des macules hypochromes")))
C(Carte("v71-147-37", "147-02", "prises-en-charge", "Le palu d’abord", "unique", 1,
    "Fièvre aiguë dix jours après un séjour à Lomé : quel prélèvement ?",
    ["Un frottis-goutte épaisse"],
    ["Résultat en deux heures", "Plasmodium"],
    "Examen",
    "Un premier résultat négatif se répète.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Un frottis-goutte épaisse", "Une coproculture", "Une IDR", "Une radiographie du bassin")))
C(Carte("v71-147-38", "147-02", "signes", "Sans rate, sans filet", "unique", 2,
    "Fièvre aiguë : quel antécédent chirurgical abdominal en fait une urgence ?",
    ["Une splénectomie"],
    ["Pneumocoque", "Vaccins, carte"],
    "Antécédent",
    "L’antibiotique est donné sans attendre.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Une splénectomie", "Une appendicectomie", "Une cholécystectomie", "Une cure de hernie")))
C(Carte("v71-147-39", "147-06", "medicaments", "Ce qu’ils n’évitent pas", "unique", 2,
    "Traitement symptomatique de la fièvre : quelle complication les antipyrétiques ne préviennent-ils pas ?",
    ["Les convulsions fébriles"],
    ["Moins de 5 ans", "Mythe tenace"],
    "Complication",
    "Le but du traitement est le confort de l’enfant.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+Les convulsions fébriles", "Les courbatures", "L’inconfort", "Les céphalées")))
C(Carte("v71-147-40", "147-02", "scores", "Une mesure au brassard", "unique", 1,
    "qSOFA : quel critère tensionnel compte un point ?",
    ["Pression artérielle systolique ≤ 100 mmHg"],
    ["Un point sur trois", "Sepsis"],
    "Critère",
    "Les deux autres sont la polypnée et la conscience altérée.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Pression artérielle systolique ≤ 100 mmHg", "Pression artérielle diastolique ≤ 90 mmHg", "Pression artérielle moyenne ≤ 85 mmHg", "Pression artérielle différentielle ≤ 60 mmHg")))
C(Carte("v71-147-41", "147-02", "signes", "Les taches gagnent du terrain", "unique", 1,
    "Fièvre aiguë : quelle éruption impose d’agir dans la minute ?",
    ["Un purpura extensif"],
    ["Méningocoque", "Vitropression"],
    "Signe",
    "Il impose l’antibiotique immédiat.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+Un purpura extensif", "Un exanthème pâle", "Une sudation", "Un érythème solaire")))
C(Carte("v71-147-42", "147-01", "mecanismes", "Un pic en fin de journée", "unique", 6,
    "Rythme circadien : quand la température corporelle est-elle la plus haute ?",
    ["En fin d’après-midi"],
    ["Variation de 0,5 °C", "Minimum vers 4 h"],
    "Moment",
    "37,8 °C le soir peut donc rester normal.",
    ("HAS · Prise en charge de la fièvre chez l’enfant, fiche mémo 2016", "https://www.has-sante.fr"), saisie=unique("+En fin d’après-midi", "Au milieu de la nuit", "Au réveil", "En milieu de matinée")))
C(Carte("v71-147-43", "147-03", "prises-en-charge", "Avant le pourquoi", "unique", 6,
    "Fièvre aiguë : que fait-on avant l’enquête étiologique ?",
    ["On évalue la gravité"],
    ["Constantes", "Purpura cherché dévêtu"],
    "Première étape",
    "Le terrain et les voyages viennent juste ensuite.",
    ("CMIT · E. Pilly, ECN Pilly, fièvre aiguë", "https://www.infectiologie.com"), saisie=unique("+On évalue la gravité", "On prescrit un antibiotique", "On dose la ferritine", "On attend trois jours")))
