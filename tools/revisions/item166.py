"""Item 166 · Grippe."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

PILLY = ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com")
VACC = ("Ministère de la santé · Calendrier des vaccinations et recommandations vaccinales 2025 ; HAS 2023, vaccination grippale des enfants", "https://sante.gouv.fr")
SPF = ("Santé publique France · Surveillance de la grippe (réseau Sentinelles, CNR virus des infections respiratoires)", "https://www.santepubliquefrance.fr")
SPILF = ("SPILF-SFM 2024 · Antiviraux dans la grippe saisonnière ; HCSP 2018", "https://www.infectiologie.com")

LOT = Lot(items=[166], theme={166: "infectio"}, icone={166: "coronavirus"}, etiquette={166: "Grippe"})
C = LOT.cartes.append

C(Carte("grip-transmission", "166-01", "mecanismes", "Transmission de la grippe", "truefalse", 1,
    "Transmission de la grippe : vrai ou faux ?",
    ["Gouttelettes, aérosols, mains ; contagion dès la veille des symptômes"],
    ["Gouttelettes", "Incubation courte"],
    "Transmission",
    "La grippe se transmet par voie aérienne (gouttelettes émises en toussant, éternuant, parlant, et aérosols en espace clos) et par contact direct ou indirect (mains, surfaces contaminées portées au visage). L’incubation est courte (1 à 3 jours). La contagiosité débute environ 24 heures avant les symptômes et dure environ 5 à 7 jours chez l’adulte, plus longtemps chez l’enfant et l’immunodéprimé.",
    PILLY, saisie=vrai_faux("V La transmission se fait par gouttelettes et aérosols | La transmission se fait par voie sexuelle", "V Les mains et surfaces contaminées participent à la transmission | Les mains et surfaces ne participent pas à la transmission", "V Le patient est contagieux dès la veille des symptômes | Le patient n’est contagieux qu’après la fin des symptômes", "F L’incubation est de 2 à 3 semaines | L’incubation est de 1 à 3 jours", "F La transmission est principalement alimentaire | La transmission est principalement respiratoire")))
C(Carte("grip-surveillance", "166-02", "sante-publique", "Surveillance épidémiologique", "multi", 2,
    "Quels dispositifs assurent la surveillance de la grippe en France ?",
    ["Réseau Sentinelles, Santé publique France, CNR, urgences"],
    ["Médecins généralistes", "Données des urgences"],
    "Surveillance",
    "La surveillance associe : le réseau Sentinelles de médecins généralistes (syndromes grippaux, prélèvements), Santé publique France (passages aux urgences via OSCOUR, SOS Médecins, cas graves en réanimation, clusters en EHPAD, mortalité), le Centre national de référence des virus des infections respiratoires (caractérisation des souches) et le réseau mondial de l’OMS, qui choisit chaque année la composition du vaccin. La grippe saisonnière n’est pas une maladie à déclaration obligatoire.",
    SPF, saisie=multiple("+Réseau Sentinelles", "+Santé publique France", "+Centre national de référence", "+Réseau de l’OMS", "Déclaration de chaque cas", "Registre des cancers")))
C(Carte("grip-virus", "166-03", "germes", "Caractéristiques du virus grippal", "match", 2,
    "Associe chaque phénomène viral à sa conséquence épidémiologique.",
    ["Glissement : épidémies annuelles ; cassure : pandémie (virus A)"],
    ["Hémagglutinine", "Neuraminidase"],
    "Agent",
    "Les virus influenza (Orthomyxoviridae) sont des virus enveloppés à ARN segmenté. Types A (sous-types définis par l’hémagglutinine H et la neuraminidase N, réservoir animal, oiseaux et porcs) et B (strictement humain). Le glissement antigénique (mutations ponctuelles de H et N) explique les épidémies saisonnières et l’actualisation annuelle du vaccin ; la cassure antigénique (réassortiment de segments, virus A uniquement) crée un nouveau sous-type responsable de pandémies.",
    PILLY, saisie=appariement(("Glissement antigénique", "Épidémies saisonnières annuelles"), ("Cassure antigénique", "Pandémie"), ("Réservoir animal aviaire et porcin", "Virus de type A"))))
C(Carte("grip-diag", "166-04", "signes", "Diagnostic de la grippe", "single", 1,
    "Comment fait-on le diagnostic d’une grippe non compliquée en période épidémique ?",
    ["Cliniquement"],
    ["Début brutal", "Période épidémique"],
    "Diagnostic",
    "En période épidémique, le diagnostic est clinique : début brutal, fièvre élevée avec frissons, myalgies, céphalées, asthénie intense, toux sèche, signes ORL. Chez le sujet âgé, la fièvre peut manquer et la grippe se révéler par une confusion ou une décompensation. Une confirmation virologique (RT-PCR sur prélèvement nasopharyngé, test antigénique rapide moins sensible) n’est utile que si elle modifie la prise en charge.",
    PILLY, saisie=unique("+Cliniquement", "Par sérologie", "Par RT-PCR systématique", "Par radiographie thoracique")))
C(Carte("grip-complications", "166-05", "complications", "Complications de la grippe", "multi", 1,
    "Quelles sont des complications de la grippe ?",
    ["Pneumonie virale ou bactérienne, décompensation de comorbidité, myocardite, encéphalite"],
    ["Surinfection", "Staphylocoque doré"],
    "Complications",
    "Complications respiratoires : pneumonie virale primaire (SDRA), surinfection bactérienne (pneumocoque, Staphylococcus aureus, Haemophilus influenzae, streptocoque A), otite, sinusite, exacerbation d’asthme ou de BPCO. Extrarespiratoires : décompensation de maladies chroniques (insuffisance cardiaque, diabète), syndrome coronarien, myocardite, péricardite, encéphalite, rhabdomyolyse, syndrome de Reye chez l’enfant sous aspirine. Le zona n’est pas une complication de la grippe.",
    PILLY, saisie=multiple("+Pneumonie à Staphylococcus aureus", "+Décompensation d’une insuffisance cardiaque", "+Myocardite", "+Syndrome de Reye sous aspirine", "Zona", "Ulcère gastrique")))
C(Carte("grip-terrain", "166-06", "prises-en-charge", "Terrains à risque", "multi", 1,
    "Quels terrains exposent à une grippe compliquée ?",
    ["Âge ≥ 65 ans, grossesse, maladie chronique, immunodépression, obésité morbide"],
    ["Situations physiologiques à risque", "Poids"],
    "Terrains à risque",
    "Terrains à risque de complications : âge de 65 ans ou plus, femmes enceintes, maladies chroniques (respiratoires, cardiaques, neurologiques, rénales, hépatiques, diabète), immunodépression, obésité avec IMC ≥ 40, résidents d’établissements médicosociaux, nourrissons de moins de 6 mois. Ils justifient la vaccination annuelle (avant 6 mois, celle de la mère et de l’entourage) et un traitement antiviral précoce en cas de grippe.",
    VACC, saisie=multiple("+Âge de 70 ans", "+Grossesse", "+Diabète", "+Obésité avec IMC à 42", "+Insuffisance cardiaque", "Hypertension artérielle isolée bien contrôlée")))
C(Carte("grip-dd", "166-07", "maladies", "Diagnostics différentiels", "multi", 2,
    "Devant un syndrome grippal, quels diagnostics différentiels évoquer ?",
    ["Covid-19, autres virus respiratoires, paludisme au retour, pneumonie bactérienne, primo-infection VIH"],
    ["Fièvre importée", "Autres virus respiratoires"],
    "Diagnostics différentiels",
    "Le syndrome grippal n’est pas spécifique : autres virus respiratoires (SARS-CoV-2, VRS, rhinovirus, adénovirus, métapneumovirus), pneumonie bactérienne, paludisme chez un voyageur de retour de zone d’endémie (urgence), primo-infection VIH, pyélonéphrite, méningite, leptospirose, endocardite. Hors période épidémique ou devant une évolution atypique, ces diagnostics doivent être recherchés.",
    PILLY, saisie=multiple("+Covid-19", "+Paludisme au retour d’Afrique", "+Primo-infection VIH", "+Pneumonie à pneumocoque", "Migraine", "Lombalgie commune")))
C(Carte("grip-hospit", "166-08", "prises-en-charge", "Indications d’hospitalisation", "multi", 1,
    "Quels éléments justifient l’hospitalisation d’un patient grippé ?",
    ["Signes de gravité, comorbidité décompensée, maintien à domicile impossible"],
    ["Hypoxémie", "Signes neurologiques"],
    "Hospitalisation",
    "Hospitalisation si signes de gravité (SpO2 inférieure à 90 %, fréquence respiratoire supérieure à 30/min, PAS inférieure à 90 mmHg, confusion, déshydratation), pneumonie, décompensation d’une maladie chronique, terrain très fragile, nourrisson mal toléré (difficultés alimentaires), impossibilité d’une surveillance ou d’un maintien à domicile.",
    PILLY, saisie=multiple("+SpO2 à 88 %", "+Confusion", "+Décompensation d’une BPCO", "+Isolement social sans surveillance possible", "Fièvre à 39,5 °C bien tolérée chez un adulte sain", "Courbatures intenses")))
C(Carte("grip-examens", "166-09", "biologie", "Examens paracliniques", "sort", 1,
    "Examen virologique indiqué ou non ?",
    ["Indiqué : hospitalisé, grave, immunodéprimé, cas groupés ; non : grippe simple"],
    ["Modifie la prise en charge", "Collectivité"],
    "Indications des examens",
    "Pas d’examen dans une grippe typique non compliquée en période épidémique chez un sujet sain. Recherche virologique (RT-PCR) indiquée : patient hospitalisé ou forme grave, immunodéprimé, femme enceinte si le résultat modifie la prise en charge, cas groupés en collectivité (EHPAD), doute diagnostique hors épidémie, surveillance épidémiologique. Radiographie thoracique si suspicion de pneumonie.",
    PILLY, saisie=tri("Examen virologique indiqué", "Pas d’examen", a=["Patient hospitalisé pour pneumonie", "Trois résidents fébriles dans un EHPAD", "Patient greffé rénal fébrile"], b=["Adulte de 30 ans fébrile en période épidémique", "Étudiant avec myalgies en janvier", "Enfant de 8 ans avec syndrome grippal sans gravité"])))
C(Carte("grip-prelevement", "166-10", "biologie", "Technique de prélèvement", "single", 2,
    "Quel prélèvement pour rechercher le virus grippal ?",
    ["Écouvillonnage nasopharyngé profond"],
    ["RT-PCR", "Précoce"],
    "Prélèvement",
    "La recherche du virus repose sur un écouvillonnage nasopharyngé profond (écouvillon floqué introduit jusqu’au nasopharynx), réalisé tôt (dans les 3 à 4 premiers jours), analysé par RT-PCR (souvent multiplex avec SARS-CoV-2 et VRS) ou par test antigénique rapide. Chez le patient intubé : aspiration trachéale ou lavage bronchoalvéolaire. La sérologie n’a pas d’intérêt diagnostique.",
    PILLY, saisie=unique("+Écouvillonnage nasopharyngé profond", "Prélèvement de gorge", "Sérologie sur deux prélèvements", "Hémocultures")))
C(Carte("grip-symptomatique", "166-11", "medicaments", "Traitement symptomatique", "truefalse", 1,
    "Traitement symptomatique de la grippe : vrai ou faux ?",
    ["Paracétamol, hydratation, repos ; pas d’aspirine chez l’enfant"],
    ["Paracétamol", "Pas d’antibiotique"],
    "Traitement symptomatique",
    "Traitement symptomatique : repos, hydratation, paracétamol contre la fièvre et les douleurs. L’aspirine est contre-indiquée chez l’enfant (syndrome de Reye) ; les AINS sont à éviter. Pas d’antibiotique en l’absence de surinfection bactérienne. Arrêt de travail et éviction de collectivité pendant la phase aiguë limitent la transmission.",
    PILLY, saisie=vrai_faux("V Le paracétamol est l’antipyrétique de choix | L’aspirine est l’antipyrétique de choix", "V L’aspirine est contre-indiquée chez l’enfant | L’aspirine est recommandée chez l’enfant", "V Les antibiotiques ne sont pas indiqués sans surinfection | Les antibiotiques sont systématiques", "F Une antibiothérapie préventive est recommandée chez l’adulte sain | Une antibiothérapie préventive n’est pas recommandée chez l’adulte sain", "F Les AINS sont le traitement de première intention | Le paracétamol est préféré aux AINS")))
C(Carte("grip-antiviral", "166-12", "medicaments", "Traitement antiviral", "multi", 2,
    "Quelles sont les indications de l’oséltamivir en curatif ?",
    ["Terrain à risque, forme grave ou hospitalisée, grossesse"],
    ["48 heures", "Neuraminidase"],
    "Traitement spécifique",
    "L’oséltamivir (inhibiteur de la neuraminidase, 75 mg deux fois par jour pendant 5 jours chez l’adulte, adapté au poids chez l’enfant et à la fonction rénale) est indiqué en curatif chez les patients à risque de complications, les femmes enceintes, les formes graves et tous les patients hospitalisés, idéalement dans les 48 heures mais même au-delà pour les formes graves. En prophylaxie post-exposition (75 mg/j pendant 10 jours) chez les sujets à risque contacts, notamment en collectivité. Autres molécules : zanamivir inhalé, baloxavir. L’adulte sain sans facteur de risque n’en a pas besoin.",
    SPILF, saisie=multiple("+Patient hospitalisé pour grippe", "+Femme enceinte grippée", "+Patient insuffisant cardiaque grippé", "+Forme grave au-delà de 48 heures", "Adulte sain avec grippe simple", "Écolier vu au 5e jour sans gravité")))
C(Carte("grip-transmission-prev", "166-13", "prises-en-charge", "Prévention de la transmission", "multi", 1,
    "Quelles mesures limitent la transmission de la grippe ?",
    ["Masque, hygiène des mains, éviction, précautions gouttelettes"],
    ["Barrière", "Mains"],
    "Prévention de la transmission",
    "Mesures barrières : port d’un masque chirurgical par le malade (et par les soignants), hygiène des mains par solution hydroalcoolique, tousser dans son coude, mouchoirs à usage unique, aération des pièces, limitation des contacts et des visites aux personnes fragiles, éviction scolaire ou arrêt de travail pendant la phase aiguë. À l’hôpital : précautions complémentaires gouttelettes, chambre individuelle ou regroupement des cas. La vaccination des soignants protège les patients.",
    PILLY, saisie=multiple("+Masque chirurgical pour le malade", "+Hygiène des mains par solution hydroalcoolique", "+Précautions gouttelettes à l’hôpital", "+Éviction pendant la phase aiguë", "Isolement en chambre à pression négative", "Antibiothérapie préventive")))
C(Carte("grip-vaccin", "166-14", "prises-en-charge", "Indications du vaccin antigrippal", "truefalse", 1,
    "Vaccination antigrippale : vrai ou faux ?",
    ["Annuelle, ≥ 65 ans, maladies chroniques, grossesse, soignants, enfants"],
    ["Annuelle", "Enfants de 2 à 17 ans"],
    "Vaccination",
    "Le vaccin antigrippal, adapté chaque année aux souches circulantes, est recommandé annuellement aux personnes de 65 ans et plus, aux personnes atteintes de maladies chroniques, aux femmes enceintes quel que soit le terme, aux personnes obèses (IMC ≥ 40), aux résidents d’établissements, à l’entourage des nourrissons de moins de 6 mois à risque et des immunodéprimés, et aux professionnels de santé. Depuis la saison 2023-2024, il est aussi recommandé à tous les enfants de 2 à 17 ans (vaccin vivant atténué nasal ou vaccin inactivé). Son efficacité est partielle, d’où l’association aux mesures barrières.",
    VACC, saisie=vrai_faux("V La vaccination doit être renouvelée chaque année | Une vaccination protège plusieurs années", "V Elle est recommandée aux femmes enceintes à tout terme | Elle est contre-indiquée chez la femme enceinte", "V Elle est recommandée aux professionnels de santé | Elle est déconseillée aux professionnels de santé", "V Elle est recommandée aux enfants de 2 à 17 ans | Elle est contre-indiquée avant 18 ans", "F Elle est contre-indiquée chez l’insuffisant respiratoire | Elle est recommandée chez l’insuffisant respiratoire", "F Une dose protège pendant cinq ans | La protection d’une dose dure une saison")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "grip-complications": "edn-166-05-v58",
    "grip-hospit": "edn-166-08-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("grip-w-terrain", "166-06", "etiologies", "Terrains à risque de grippe compliquée", "single", 6,
    "Grippe : terrain à risque de complications ?",
    ["Grossesse"],
    ["Femme enceinte", "Vaccination", "Pneumonie"],
    "Terrain",
    "Terrains à risque : ≥ 65 ans, grossesse, obésité (IMC ≥ 40), maladies chroniques (cardiaques, respiratoires, rénales, diabète), immunodépression, nourrissons, résidents d’EHPAD.",
    VACC, saisie=unique("+Grossesse", "Âge de 30 ans", "Sportif", "Allergie aux pollens")))
C(Carte("grip-w-hospit", "166-08", "signes", "Hospitalisation dans la grippe", "single", 6,
    "Grippe : signe imposant l’hospitalisation ?",
    ["Polypnée avec désaturation"],
    ["SpO2", "Détresse respiratoire", "Gravité"],
    "Signe respiratoire",
    "Hospitalisation : signes de gravité (détresse respiratoire, SpO2 < 90-92 %, hypotension, confusion), décompensation d’une comorbidité, terrain fragile, impossibilité de suivi à domicile.",
    PILLY, saisie=unique("+Polypnée avec désaturation", "Courbatures", "Fièvre à 39 °C", "Toux sèche isolée depuis deux jours")))
C(Carte("grip-w-sympt", "166-11", "medicaments", "Traitement symptomatique de la grippe", "single", 6,
    "Grippe de l’enfant : antipyrétique à privilégier ?",
    ["Paracétamol"],
    ["Fièvre", "Confort", "Antalgique"],
    "Antipyrétique",
    "Traitement symptomatique : paracétamol, hydratation, repos ; éviter l’aspirine chez l’enfant (syndrome de Reye) ; antibiotique uniquement si surinfection bactérienne.",
    PILLY, saisie=unique("+Paracétamol", "Aspirine", "Corticoïdes", "Amoxicilline préventive")))
C(Carte("grip-w-dg", "166-04", "signes", "Diagnostic de la grippe", "single", 6,
    "Grippe en période épidémique : élément du diagnostic ?",
    ["Clinique"],
    ["Début brutal", "Myalgies", "Épidémie"],
    "Démarche",
    "En période épidémique, le diagnostic de grippe est clinique : début brutal, fièvre élevée, myalgies, céphalées, toux sèche, asthénie. Test virologique si forme grave, hospitalisation ou terrain fragile.",
    PILLY, saisie=unique("+Clinique", "Sérologique", "Radiologique", "Par hémocultures")))
C(Carte("grip-w-ddx", "166-07", "maladies", "Diagnostics différentiels de la grippe", "single", 6,
    "Syndrome pseudo-grippal au retour d’Afrique subsaharienne : diagnostic à éliminer ?",
    ["Paludisme"],
    ["Voyage", "Frottis", "Urgence"],
    "Pathologie d’importation",
    "Différentiels de la grippe : paludisme (retour de zone d’endémie), COVID-19, autres virus respiratoires, primo-infection VIH, légionellose, pyélonéphrite, méningite.",
    PILLY, saisie=unique("+Paludisme", "Rhinite allergique", "Angine virale", "Gastroentérite à norovirus")))
C(Carte("grip-w-exam", "166-09", "biologie", "Examens paracliniques dans la grippe", "single", 6,
    "Grippe hospitalisée : prélèvement pour confirmation virologique ?",
    ["Écouvillon nasopharyngé"],
    ["RT-PCR", "Fosse nasale", "Virus"],
    "Prélèvement",
    "Confirmation : RT-PCR (ou TDR) sur prélèvement nasopharyngé chez le patient hospitalisé, à risque, ou en collectivité ; inutile en ville en période épidémique pour une forme simple.",
    PILLY, saisie=unique("+Écouvillon nasopharyngé", "Hémocultures", "Sérologie grippale", "Ponction lombaire diagnostique")))
C(Carte("grip-w-comp", "166-05", "complications", "Complications de la grippe", "single", 6,
    "Grippe : surinfection bactérienne pulmonaire typique ?",
    ["Pneumocoque"],
    ["Pneumonie", "Secondaire", "Rechute fébrile"],
    "Germe",
    "Complications : surinfections bactériennes (pneumocoque, S. aureus, H. influenzae), pneumonie virale primaire, décompensation de comorbidités, myocardite, encéphalite, otite chez l’enfant.",
    PILLY, saisie=unique("+Pneumocoque", "Légionelle", "Mycoplasme", "Pseudomonas aeruginosa multirésistant")))
C(Carte("grip-w-trans", "166-13", "prises-en-charge", "Prévention de la transmission de la grippe", "single", 6,
    "Patient grippal hospitalisé : précautions complémentaires ?",
    ["Précautions gouttelettes"],
    ["Masque chirurgical", "Chambre seule", "Hygiène des mains"],
    "Type d’isolement",
    "Grippe : précautions gouttelettes (masque chirurgical, chambre individuelle), hygiène des mains, vaccination des soignants et de l’entourage, oséltamivir en prophylaxie post-exposition selon le terrain.",
    PILLY, saisie=unique("+Précautions gouttelettes", "Précautions air", "Précautions contact", "Isolement protecteur en chambre stérile")))
C(Carte("grip-w-vacc", "166-14", "sante-publique", "Indications du vaccin antigrippal", "single", 6,
    "Vaccination antigrippale : âge à partir duquel elle est recommandée chez tous ?",
    ["65 ans"],
    ["Annuelle", "Automne", "Personnes âgées"],
    "Seuil d’âge",
    "Vaccin antigrippal annuel : ≥ 65 ans, femmes enceintes, maladies chroniques, obésité, entourage des nourrissons à risque, professionnels de santé ; enfants de 2 à 17 ans désormais recommandés.",
    VACC, saisie=unique("+65 ans", "50 ans", "75 ans", "85 ans")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("grip-z-fr", "166-08", "seuils", "Gravité de la grippe", "single", 5,
    "Grippe de l’adulte : fréquence respiratoire faisant hospitaliser ?",
    ["> 30/min"],
    ["Polypnée", "Gravité", "Pneumonie"],
    "Seuil respiratoire",
    "Signes de gravité de la grippe imposant l’hospitalisation : fréquence respiratoire > 30/min, SpO2 < 90 %, confusion, hypotension, décompensation d’une maladie chronique, terrain très fragile.",
    PILLY, saisie=unique("+> 30/min", "> 16/min", "> 20/min", "> 12/min")))
C(Carte("grip-z-spo2", "166-08", "seuils", "Gravité de la grippe", "single", 5,
    "Grippe : SpO2 en air ambiant faisant hospitaliser ?",
    ["< 90 %"],
    ["Oxymètre", "Hypoxémie", "Gravité"],
    "Seuil d’oxygénation",
    "Une SpO2 inférieure à 90 % en air ambiant est un signe de gravité de la grippe et impose l’hospitalisation, comme une polypnée > 30/min.",
    PILLY, saisie=unique("+< 90 %", "< 98 %", "< 96 %", "< 99 %")))
C(Carte("grip-z-nour", "166-08", "prises-en-charge", "Grippe du nourrisson", "multi", 5,
    "Nourrisson grippé : motifs d’hospitalisation ?",
    ["Difficultés alimentaires", "Signes de lutte respiratoire", "Déshydratation"],
    ["Biberons", "Tirage", "Tolérance"],
    "Nourrisson",
    "Chez le nourrisson, la grippe mal tolérée fait hospitaliser : difficultés alimentaires, déshydratation, signes de lutte respiratoire, apnées, âge très jeune.",
    PILLY, saisie=multiple("+Difficultés alimentaires", "+Signes de lutte respiratoire", "+Déshydratation", "Rhinorrhée claire abondante", "Fièvre à 38,5 °C bien tolérée")))
C(Carte("grip-z-terrain", "166-08", "prises-en-charge", "Orientation du grippé", "truefalse", 5,
    "Grippe chez l’adulte : vrai ou faux ?",
    ["Gravité ou décompensation : hospitaliser"],
    ["Terrain", "Comorbidité", "Confusion"],
    "Orientation",
    "L’hospitalisation se discute devant des signes de gravité (polypnée, désaturation, confusion, hypotension), la décompensation d’une maladie chronique ou un terrain très fragile.",
    PILLY, saisie=vrai_faux("V Une décompensation de maladie chronique fait hospitaliser | Une décompensation de maladie chronique se gère en ville sans réévaluation",
                            "V Un terrain très fragile peut justifier l’hospitalisation | Le terrain est sans influence sur l’orientation",
                            "V Une confusion est un signe de gravité | Une confusion est attendue et rassurante")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("grip-u-ter1", "166-06", "maladies", "Terrains à risque de grippe grave", "multi", 5,
    "Grippe : terrains à risque de complications ?",
    ["Âge ≥ 65 ans", "Grossesse", "Obésité morbide", "Résident d’EHPAD"],
    ["Âge", "Femme enceinte", "Poids", "Collectivité"],
    "Terrains",
    "Terrains à risque de complications : âge ≥ 65 ans, grossesse, maladies chroniques (respiratoires, cardiaques, rénales, diabète), immunodépression, obésité morbide, résidents d’établissements médicosociaux, nourrissons de moins de 6 mois ; ils justifient la vaccination annuelle (avant 6 mois, celle de la mère et de l’entourage) et un antiviral précoce.",
    PILLY, saisie=multiple("+Âge ≥ 65 ans", "+Grossesse", "+Obésité morbide", "Adolescent en bonne santé", "Adulte sportif de 30 ans", "Myopie forte")))
C(Carte("grip-u-ter2", "166-06", "medicaments", "Antiviral sur terrain à risque", "single", 5,
    "Grippe chez une femme enceinte : traitement recommandé ?",
    ["Oseltamivir précoce"],
    ["Neuraminidase", "Délai", "Terrain"],
    "Antiviral",
    "Sur un terrain à risque de complications (grossesse, âge ≥ 65 ans, comorbidités), un traitement antiviral par oseltamivir est recommandé précocement, idéalement dans les 48 heures.",
    SPILF, saisie=unique("+Oseltamivir précoce", "Amoxicilline probabiliste", "Corticoïdes oraux", "Abstention thérapeutique")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("grip-q-dd1", "166-07", "etiologies", "Grippe : hors épidémie", "single", 5,
    "Syndrome grippal hors période épidémique : attitude diagnostique ?",
    ["Chercher un autre diagnostic"],
    ["Saison", "Spécificité", "Alternative"],
    "Démarche",
    "Le syndrome grippal n’est pas spécifique : diagnostics différentiels = Covid-19, autres virus respiratoires, primo-infection VIH, paludisme chez un voyageur de retour de zone d’endémie, pneumopathie bactérienne, méningite, pyélonéphrite ; hors période épidémique, la grippe est peu probable.",
    PILLY, saisie=unique("+Chercher un autre diagnostic", "Retenir le diagnostic de grippe", "Prescrire de l’oseltamivir", "Vacciner en urgence contre la grippe saisonnière")))
C(Carte("grip-q-dd2", "166-07", "etiologies", "Primo-infection VIH", "single", 6,
    "Syndrome grippal avec éruption et ulcérations buccales après rapport à risque : diagnostic ?",
    ["Primo-infection VIH"],
    ["Rapport", "Sérologie", "Charge virale"],
    "Diagnostic",
    "Une primo-infection VIH peut simuler un syndrome grippal (fièvre, éruption, ulcérations buccales, adénopathies) 2 à 6 semaines après l’exposition.",
    SPILF, saisie=unique("+Primo-infection VIH", "Grippe saisonnière", "Rhinopharyngite", "Angine streptococcique")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("grip-h-dg1", "166-04", "biologie", "Grippe : PCR", "truefalse", 5,
    "Diagnostic de grippe : vrai ou faux ?",
    ["Test antigénique rapide moins sensible que la PCR"],
    ["Écouvillon", "Épidémie"],
    "Diagnostic",
    "En période épidémique, le diagnostic est clinique (fièvre brutale, myalgies, signes respiratoires). La confirmation virologique (RT-PCR sur écouvillon nasopharyngé ; test antigénique rapide moins sensible) n’est utile que si elle modifie la prise en charge (patient hospitalisé, terrain à risque, collectivité).",
    PILLY, saisie=vrai_faux("V Un test antigénique négatif n’élimine pas la grippe | Un test antigénique négatif élimine la grippe",
                          "V La PCR est utile chez un patient hospitalisé | La PCR est inutile chez un patient hospitalisé",
                          "F La sérologie grippale guide la prise en charge aiguë | La sérologie grippale n’a pas de place en aigu")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("grip-f-ex1", "166-09", "biologie", "Grippe : femme enceinte", "single", 6,
    "Femme enceinte fébrile en période épidémique : intérêt d’un test virologique ?",
    ["Si le résultat modifie la prise en charge"],
    ["Terrain", "Décision"],
    "Indication",
    "Grippe : pas d’examen en cas de forme simple en période épidémique ; test (RT-PCR nasopharyngée) si hospitalisation, forme grave, immunodépression, cas groupés en collectivité, doute diagnostique hors épidémie, femme enceinte si le résultat change la prise en charge ; radiographie si suspicion de pneumonie.",
    PILLY, saisie=unique("+Si le résultat modifie la prise en charge", "Avant chaque prescription d’oseltamivir", "Contre-indiqué pendant la grossesse", "Après 48 h de fièvre")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("grip-d-sym1", "166-11", "prises-en-charge", "Grippe de l’enfant", "single", 4,
    "Grippe de l’enfant : antipyrétique contre-indiqué ?",
    ["Aspirine"],
    ["Syndrome de Reye", "Encéphalopathie"],
    "Risque",
    "Grippe : traitement symptomatique : paracétamol contre la fièvre et les douleurs, hydratation, repos ; aspirine contre-indiquée chez l’enfant (syndrome de Reye) ; arrêt de travail, éviction de collectivité pendant la phase aiguë, masque et hygiène des mains limitent la transmission.",
    PILLY, saisie=unique("+Aspirine", "Paracétamol", "Sérum physiologique nasal", "Solution de réhydratation orale")))
C(Carte("grip-d-sym2", "166-11", "prises-en-charge", "Grippe : transmission", "multi", 5,
    "Grippe : mesures limitant la transmission ?",
    ["Masque, hygiène des mains, éviction"],
    ["Gouttelettes", "Contacts"],
    "Contagion",
    "Masque, hygiène des mains, arrêt de travail et éviction de collectivité pendant la phase aiguë.",
    PILLY, saisie=multiple("+Masque chirurgical", "+Hygiène des mains", "+Éviction de collectivité", "Antibiothérapie préventive", "Bains froids")))
C(Carte("grip-d-sym3", "166-11", "prises-en-charge", "Antalgique de la grippe", "single", 5,
    "Grippe de l’adulte sain : traitement des courbatures ?",
    ["Paracétamol"],
    ["Fièvre", "Myalgies"],
    "Symptôme",
    "Paracétamol en première intention pour la fièvre et les douleurs ; les AINS sont à éviter en cas de complication suspectée.",
    PILLY, saisie=unique("+Paracétamol", "Corticoïdes oraux", "Codéine au long cours", "Amoxicilline")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("grip-n-pre1", "166-13", "prises-en-charge", "Prévention de la transmission grippale", "multiple", 4,
    "Grippe : mesures pour limiter la transmission ?",
    ["Tousser dans son coude", "Mouchoirs jetables", "Masque", "Limiter les visites"],
    ["Barrière", "Fragiles"],
    "Mesures",
    "Mesures barrières : tousser dans son coude, mouchoirs à usage unique, hygiène des mains, masque, limitation des visites aux personnes fragiles ; vaccination des soignants (protège les patients) ; oséltamivir en prophylaxie post-exposition selon le terrain.",
    SPF, saisie=multiple("+Tousser dans son coude", "+Mouchoirs jetables", "+Masque", "+Limiter les visites", "Antibioprophylaxie des contacts", "Confinement de la famille")))
C(Carte("grip-n-pre2", "166-13", "medicaments", "Prophylaxie post-exposition grippale", "single", 5,
    "Contact grippal fragile : prophylaxie médicamenteuse ?",
    ["Oséltamivir"],
    ["Neuraminidase", "Exposition"],
    "Molécule",
    "Après exposition, chez une personne à risque non protégée : oséltamivir en prophylaxie post-exposition (10 jours), à débuter dans les 48 h.",
    PILLY, saisie=unique("+Oséltamivir", "Amoxicilline-acide clavulanique", "Aciclovir", "Hydroxychloroquine")))
C(Carte("grip-n-cpl1", "166-05", "complications", "Complications de la grippe", "truefalse", 5,
    "Complications de la grippe : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Surinfection", "Terrain"],
    "Complications",
    "Complications : respiratoires (pneumonie virale, surinfection à pneumocoque, S. aureus, Haemophilus influenzae), exacerbation d’asthme ou de BPCO, décompensation de maladies chroniques, otite chez l’enfant, myocardite. Le zona n’en fait pas partie.",
    PILLY, saisie=vrai_faux("V La grippe peut décompenser une maladie chronique | La grippe stabilise les maladies chroniques", "F Le zona est une complication classique de la grippe | Le zona n’est pas une complication de la grippe", "V L’otite est une complication chez l’enfant | L’otite est exceptionnelle chez l’enfant grippé")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("grip-r-ose1", "166-12", "medicaments", "Oseltamivir", "match", 5,
    "Associer indication de l’oseltamivir et posologie adulte",
    ["Associer"],
    ["Neuraminidase", "Contact"],
    "Traitement spécifique",
    "Curatif : 75 mg deux fois par jour pendant 5 jours chez l’adulte (adapté au poids chez l’enfant), chez les sujets à risque ou les formes graves ; prophylaxie post-exposition chez les sujets à risque contacts : 75 mg/j pendant 10 jours. L’adulte sain sans facteur de risque n’en a pas besoin.",
    SPILF, saisie=appariement(("Curatif", "75 mg × 2/j, 5 jours"), ("Post-exposition", "75 mg/j, 10 jours"), ("Adulte sain", "Pas d’indication"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("grip-o-pre1", "166-10", "biologie", "Diagnostic virologique de la grippe", "multiple", 3,
    "Grippe : méthodes diagnostiques ?",
    ["RT-PCR nasopharyngée", "Test antigénique rapide", "PCR sur LBA si intubé"],
    ["Écouvillon", "Multiplex"],
    "Prélèvements",
    "Prélèvement nasopharyngé (écouvillon) dans les 3 à 4 premiers jours : RT-PCR (souvent multiplex avec SARS-CoV-2) ou test antigénique rapide ; chez le patient intubé, aspiration trachéale ou lavage bronchoalvéolaire. La sérologie n’a pas d’intérêt diagnostique.",
    PILLY, saisie=multiple("+RT-PCR nasopharyngée", "+Test antigénique rapide", "+PCR sur LBA si intubé", "Sérologie grippale", "Hémocultures")))
C(Carte("grip-o-pre2", "166-10", "seuils", "Délai de prélèvement grippe", "unique", 3,
    "Prélèvement nasopharyngé de grippe : délai optimal ?",
    ["3 à 4 premiers jours"],
    ["Excrétion", "Écouvillon"],
    "Délai",
    "L’excrétion virale est maximale au début : prélèvement nasopharyngé dans les 3 à 4 premiers jours des symptômes ; au-delà, sensibilité plus faible.",
    PILLY, saisie=unique("+3 à 4 premiers jours", "Après 10 jours", "Après 3 semaines", "Avant l’incubation")))
C(Carte("grip-o-tr1", "166-01", "mecanismes", "Transmission de la grippe", "truefalse", 3,
    "Grippe : contagiosité et voies, vrai ou faux ?",
    ["Évaluer"],
    ["Gouttelettes", "Contagiosité"],
    "Transmission",
    "Transmission par gouttelettes émises en toussant, aérosols en espace clos et contact direct ou indirect (mains, surfaces). Contagiosité débutant ≈ 24 h avant les symptômes, durant ≈ 5 à 7 jours chez l’adulte, plus longtemps chez l’enfant et l’immunodéprimé.",
    SPF, saisie=vrai_faux("V Contagiosité dès 24 h avant les symptômes | Contagiosité seulement après la fièvre", "V Plus longue chez l’enfant | Plus courte chez l’enfant", "V Transmission par les mains possible | Transmission manuportée exclue")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("grip-i-vac1", "166-14", "prises-en-charge", "Vaccin grippal : cibles", "multiple", 3,
    "Vaccination antigrippale recommandée ?",
    ["Personnes obèses avec IMC ≥ 40", "Entourage des nourrissons à risque de moins de 6 mois", "Femmes enceintes", "Professionnels de santé"],
    ["Saisonnier", "Souches"],
    "Grippe",
    "Vaccin adapté chaque année aux souches circulantes, recommandé : ≥ 65 ans, maladies chroniques, femmes enceintes, obésité (IMC ≥ 40), entourage des nourrissons de moins de 6 mois à risque, professionnels de santé ; enfants de 2 à 17 ans sans comorbidité depuis la saison 2023-2024 (vaccin vivant atténué nasal possible). Efficacité partielle, d’où l’association aux mesures barrières.",
    VACC, saisie=multiple("+Personnes obèses avec IMC ≥ 40", "+Entourage des nourrissons à risque de moins de 6 mois", "+Femmes enceintes", "+Professionnels de santé", "Nourrissons de 2 mois", "Adultes de 30 ans sans facteur de risque")))
C(Carte("grip-i-vac2", "166-14", "prises-en-charge", "Vaccin grippal pédiatrique", "vrai_faux", 4,
    "Vaccin grippal : composition et enfants, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Saison", "Annuel"],
    "Grippe",
    "Composition adaptée chaque année aux souches circulantes. Depuis la saison 2023-2024, recommandation chez les enfants de 2 à 17 ans sans comorbidité, avec possibilité d’un vaccin vivant atténué nasal. Efficacité partielle : maintenir les mesures barrières.",
    VACC, saisie=vrai_faux("V Composition adaptée chaque année | Composition fixe d’une année sur l’autre", "V Vaccin nasal vivant possible chez l’enfant | Vaccin nasal vivant possible chez le nourrisson de 2 mois", "V Mesures barrières à maintenir | Mesures barrières superflues après vaccin")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("grip-l-vir1", "166-03", "germes", "Virus grippal", "match", 3,
    "Phénomène et conséquence : appariez.",
    ["Appariement"],
    ["Influenza", "Antigènes"],
    "Variabilité",
    "Les virus influenza sont des virus enveloppés à ARN segmenté ; sous-types A définis par l’hémagglutinine H et la neuraminidase N ; le type B est strictement humain. Glissement antigénique (mutations ponctuelles de H et N) : épidémies saisonnières, d’où l’actualisation annuelle du vaccin. Cassure (réassortiment) : crée un nouveau sous-type responsable de pandémies.",
    PILLY, saisie=appariement(("Glissement antigénique", "Vaccin actualisé chaque année"), ("Cassure antigénique", "Pandémie"), ("Type B", "Réservoir humain"))))
C(Carte("grip-l-vir2", "166-03", "germes", "Structure du virus grippal", "truefalse", 3,
    "Virus de la grippe : vrai ou faux ?",
    ["Évaluer"],
    ["Influenza", "Génome"],
    "Structure",
    "Virus enveloppés à ARN segmenté (Orthomyxoviridae) ; la segmentation permet le réassortiment. Sous-types A définis par l’hémagglutinine H et la neuraminidase N ; le type B est strictement humain.",
    VACC, saisie=vrai_faux("V ARN segmenté | ADN double brin", "V Virus enveloppé | Virus nu", "V Type B humain | Type B aviaire")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("grip-a-sur1", "166-02", "sante-publique", "Surveillance de la grippe", "multiple", 3,
    "Surveillance de la grippe en France : moyens ?",
    ["Réseau Sentinelles", "Passages aux urgences (OSCOUR)", "Cas graves en réanimation"],
    ["Épidémie", "Vaccin"],
    "Surveillance",
    "La surveillance associe le réseau Sentinelles (syndromes grippaux en ville), les passages aux urgences via OSCOUR, les cas graves en réanimation, la surveillance virologique (CNR) et la mortalité ; l’OMS choisit chaque année la composition du vaccin. La grippe saisonnière n’est pas une maladie à déclaration obligatoire.",
    SPF, saisie=multiple("+Réseau Sentinelles", "+Passages aux urgences (OSCOUR)", "+Cas graves en réanimation", "Déclaration nominative de chaque cas", "Sérologie de chaque patient")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("grip-p-dd1", "166-07", "maladies", "Syndrome grippal : diagnostics différentiels", "multiple", 3,
    "Syndrome grippal : diagnostics différentiels à rechercher ?",
    ["Paludisme au retour de zone d’endémie", "Primo-infection VIH", "COVID-19"],
    ["Fièvre", "Courbatures"],
    "Différentiels",
    "Le syndrome grippal n’est pas spécifique, surtout hors période épidémique : paludisme chez un voyageur de retour de zone d’endémie, primo-infection VIH (2 à 6 semaines après l’exposition), SARS-CoV-2, pneumonie, pyélonéphrite, méningite.",
    PILLY, saisie=multiple("+Paludisme au retour de zone d’endémie", "+Primo-infection VIH", "+COVID-19", "Eczéma de contact", "Migraine avec aura")))
C(Carte("grip-p-dd2", "166-07", "seuils", "Primo-infection VIH", "unique", 3,
    "Primo-infection VIH : délai après l’exposition ?",
    ["2 à 6 semaines"],
    ["Fièvre", "Rétrovirus"],
    "Délai",
    "La primo-infection VIH survient 2 à 6 semaines après l’exposition, sous forme d’un syndrome pseudo-grippal avec éruption, angine, adénopathies.",
    PILLY, saisie=unique("+2 à 6 semaines", "24 à 48 heures", "6 à 12 mois", "Plus de 2 ans")))

# --- couverture 2026-12 (vague 25) ---

# --- couverture 2026-12 (vague 26) ---
C(Carte("grip-r2-dgn1", "166-04", "signes", "Grippe : diagnostic", "multiple", 2,
    "Arguments cliniques pour une grippe en période épidémique ?",
    ["Début brutal", "Fièvre élevée avec frissons", "Myalgies", "Asthénie intense"],
    ["Hiver", "Virus"],
    "Syndrome",
    "En période épidémique, le diagnostic est clinique : début brutal, fièvre élevée avec frissons, céphalées, myalgies, asthénie intense, toux sèche. Chez le sujet âgé, la grippe peut se révéler par une confusion ou une décompensation. Test virologique (PCR) si forme grave, hospitalisation ou doute diagnostique hors épidémie ; radiographie thoracique si suspicion de pneumonie.",
    PILLY, saisie=multiple("+Début brutal", "+Fièvre élevée avec frissons", "+Myalgies", "+Asthénie intense", "Éruption vésiculeuse", "Diarrhée sanglante")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("grip-u2-pre1", "166-13", "prises-en-charge", "Prévention de la transmission grippale", "multiple", 2,
    "Grippe : mesures de prévention de la transmission ?",
    ["Mesures barrières et masque", "Mouchoirs à usage unique", "Vaccination des soignants", "Oséltamivir post-exposition selon le terrain"],
    ["Virus", "Contagion"],
    "Transmission",
    "Mesures barrières : masque, hygiène des mains, mouchoirs à usage unique, limitation des visites aux personnes fragiles. La vaccination des soignants protège les patients. Oséltamivir en prophylaxie post-exposition selon le terrain, chez une personne à risque non protégée.",
    PILLY, saisie=multiple("+Mesures barrières et masque", "+Mouchoirs à usage unique", "+Vaccination des soignants", "+Oséltamivir post-exposition selon le terrain", "Antibioprophylaxie des contacts", "Isolement en chambre à pression négative")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("grip-x2-pre1", "166-10", "biologie", "Diagnostic de la grippe", "truefalse", 2,
    "Diagnostic virologique de la grippe : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Virus", "Hiver"],
    "Prélèvement",
    "Prélèvement nasopharyngé pour RT-PCR (souvent multiplex avec SARS-CoV-2), idéalement précoce car l’excrétion virale est maximale au début ; aspiration trachéale ou lavage bronchoalvéolaire chez le patient intubé. Tests antigéniques rapides de sensibilité plus faible. La sérologie n’a pas d’intérêt diagnostique.",
    PILLY, saisie=vrai_faux("V Excrétion maximale au début | Excrétion maximale à J10", "V Sérologie sans intérêt diagnostique | Sérologie examen de référence", "V Tests antigéniques moins sensibles | Tests antigéniques plus sensibles que la PCR")))
C(Carte("grip-x2-ose1", "166-12", "medicaments", "Oseltamivir", "multiple", 2,
    "Oseltamivir : caractéristiques ?",
    ["Inhibiteur de la neuraminidase", "Adapté à la fonction rénale", "Prophylaxie post-exposition possible"],
    ["Virus", "Hiver"],
    "Antiviral",
    "Oseltamivir : inhibiteur de la neuraminidase, oral, débuté au plus tôt (idéalement < 48 h) chez les sujets à risque ou les formes graves ; posologie adaptée au poids chez l’enfant et à la fonction rénale ; prophylaxie post-exposition chez les sujets à risque contacts. Zanamivir inhalé en alternative.",
    PILLY, saisie=multiple("+Inhibiteur de la neuraminidase", "+Adapté à la fonction rénale", "+Prophylaxie post-exposition possible", "Inhibiteur de la polymérase", "Antibiotique bactéricide")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("grip-z2-ddx1", "166-07", "maladies", "Syndrome grippal hors épidémie", "multiple", 2,
    "Syndrome grippal hors période épidémique : diagnostics à rechercher ?",
    ["Primo-infection VIH", "Légionellose", "Paludisme au retour de voyage"],
    ["Virus", "Fièvre"],
    "Différentiels",
    "Le syndrome grippal n’est pas spécifique : hors période épidémique ou devant une évolution atypique, rechercher Covid-19, paludisme (retour de zone d’endémie), primo-infection VIH (syndrome pseudo-grippal avec éruption), pneumopathie bactérienne, pyélonéphrite, légionellose, méningite.",
    PILLY, saisie=multiple("+Primo-infection VIH", "+Légionellose", "+Paludisme au retour de voyage", "Rhinite allergique", "Sinusite chronique")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("grip-a3-ter1", "166-06", "etiologies", "Grippe : terrains à risque", "multiple", 2,
    "Grippe : terrains justifiant la vaccination annuelle ?",
    ["Obésité morbide", "Entourage d’un nourrisson fragile", "Résidents d’EHPAD"],
    ["Virus", "Épidémie"],
    "Terrains",
    "Terrains à risque : âge ≥ 65 ans, femmes enceintes, maladies chroniques (respiratoires, cardiaques, rénales, diabète), immunodépression, obésité IMC ≥ 40, résidents d’établissements médicosociaux, nourrissons de moins de 6 mois. Ils justifient la vaccination annuelle et un oseltamivir précoce, idéalement dans les 48 heures. Avant 6 mois, le vaccin n’est pas utilisé : on vaccine la mère pendant la grossesse et l’entourage.",
    VACC, saisie=multiple("+Obésité morbide", "+Entourage d’un nourrisson fragile", "+Résidents d’EHPAD", "Hypertension isolée bien contrôlée", "Adulte jeune sportif")))
C(Carte("grip-a3-conf1", "166-04", "signes", "Grippe du sujet âgé", "unique", 2,
    "Grippe chez un sujet très âgé : présentation trompeuse possible ?",
    ["Confusion"],
    ["Épidémie", "Âgé"],
    "Présentation",
    "En période épidémique, le diagnostic est clinique (début brutal, fièvre, myalgies, toux). Chez le sujet âgé, la grippe peut se révéler par une confusion ou une décompensation. Test virologique si forme grave, hospitalisation ou doute diagnostique hors épidémie ; radiographie thoracique si suspicion de pneumonie.",
    PILLY, saisie=unique("+Confusion", "Rash cutané purpurique", "Diarrhée sanglante", "Ictère cutanéo-muqueux")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("grip-c3-ains1", "166-11", "medicaments", "Grippe : AINS", "vrai_faux", 2,
    "Grippe : paracétamol, aspirine et antibiotiques, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grippe", "Antalgique"],
    "Traitement",
    "Grippe : paracétamol en première intention ; AINS à éviter en cas de complication suspectée (risque de masquer ou d’aggraver une surinfection) ; aspirine contre-indiquée chez l’enfant (syndrome de Reye) ; antibiotiques seulement si surinfection bactérienne ; arrêt de travail possible.",
    PILLY, saisie=vrai_faux("V Paracétamol en première intention | AINS en première intention", "V Aspirine contre-indiquée chez l’enfant | Aspirine recommandée chez l’enfant", "F Antibiotique préventif | Pas d’antibiotique sans surinfection")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("grip-d3-hop1", "166-13", "prises-en-charge", "Grippe à l’hôpital", "multiple", 2,
    "Patient grippal hospitalisé : mesures ?",
    ["Chambre individuelle", "Précautions gouttelettes", "Masque chirurgical pour le patient"],
    ["Grippe", "Hôpital"],
    "Mesures",
    "Prévention de la transmission de la grippe : mesures barrières (hygiène des mains, tousser dans son coude, masque chirurgical, aération des pièces, limitation des contacts et des visites aux personnes fragiles) ; à l’hôpital : chambre individuelle, précautions complémentaires gouttelettes ; prophylaxie post-exposition par oseltamivir chez une personne à risque non protégée, à débuter dans les 48 h.",
    PILLY, saisie=multiple("+Chambre individuelle", "+Précautions gouttelettes", "+Masque chirurgical pour le patient", "Précautions air avec masque FFP2", "Isolement protecteur en flux laminaire")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("grip-e3-osel1", "166-12", "medicaments", "Oseltamivir : posologie", "unique", 2,
    "Oseltamivir curatif de l’adulte : schéma ?",
    ["75 mg deux fois par jour, 5 jours"],
    ["Grippe", "Antiviral"],
    "Posologie",
    "Oseltamivir (inhibiteur de la neuraminidase) curatif : 75 mg deux fois par jour pendant 5 jours chez l’adulte (adaptation à la fonction rénale), débuté au plus tôt (idéalement < 48 h, sans limite de délai en forme grave) ; prophylaxie post-exposition : 75 mg une fois par jour pendant 10 jours.",
    PILLY, saisie=unique("+75 mg deux fois par jour, 5 jours", "75 mg une fois par jour, 10 jours", "150 mg dose unique", "75 mg deux fois par jour pendant 6 semaines")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("grip-f3-dd1", "166-07", "maladies", "Syndrome grippal : légionellose", "unique", 3,
    "Syndrome grippal sévère, diarrhée, hyponatrémie : diagnostic à évoquer ?",
    ["Légionellose"],
    ["Fièvre", "Poumon"],
    "Diagnostic",
    "Diagnostics différentiels de la grippe : Covid-19 et autres virus respiratoires, paludisme (retour de zone d’endémie), primo-infection VIH (rapport à risque, éruption, ulcérations), légionellose (pneumonie avec signes digestifs, neurologiques, hyponatrémie, cytolyse), pneumonie bactérienne, méningite, pyélonéphrite, leptospirose, dengue.",
    PILLY, saisie=unique("+Légionellose", "Rhinopharyngite", "Coqueluche", "Mononucléose infectieuse")))
C(Carte("grip-f3-tdr1", "166-04", "biologie", "Grippe : TROD", "unique", 2,
    "Grippe : intérêt principal du test rapide d’orientation ?",
    ["Aide à la décision en collectivité"],
    ["Virus", "Test"],
    "Intérêt",
    "Diagnostic de la grippe : clinique en période épidémique (début brutal, fièvre élevée, myalgies, céphalées, toux) ; examens virologiques (TROD antigénique, peu sensible ; RT-PCR sur prélèvement nasopharyngé, référence) réservés aux formes graves, hospitalisées, immunodéprimés, collectivités (épidémie en EHPAD), hors période épidémique ; présentation trompeuse du sujet âgé (confusion, chute).",
    PILLY, saisie=unique("+Aide à la décision en collectivité", "Diagnostic de certitude d’une grippe", "Exclure une grippe s’il est négatif", "Dosage des anticorps protecteurs")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("grip-g3-tdr1", "166-09", "biologie", "Grippe : prélèvement", "unique", 2,
    "Confirmation virologique de grippe : prélèvement et technique ?",
    ["RT-PCR sur écouvillon nasopharyngé"],
    ["Grippe", "Virologie"],
    "Technique",
    "Grippe : diagnostic clinique en période épidémique ; examen virologique (RT-PCR multiplex sur écouvillon nasopharyngé) si forme grave, hospitalisation, immunodéprimé, femme enceinte selon le contexte, cas groupés en collectivité ; pas d’examen pour un sujet sain ambulatoire.",
    PILLY, saisie=unique("+RT-PCR sur écouvillon nasopharyngé", "Sérologie grippale sur deux prélèvements", "Culture d’expectoration", "Hémocultures répétées")))
C(Carte("grip-g3-osel1", "166-06", "medicaments", "Grippe : oseltamivir", "truefalse", 2,
    "Oseltamivir dans la grippe : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grippe", "Antiviral"],
    "Antiviral",
    "Oseltamivir : traitement curatif chez les sujets à risque de complications ou forme grave, idéalement dans les 48 h après le début (au-delà si forme grave ou hospitalisé) ; 5 jours ; traitement préemptif ou prophylactique de l’entourage à risque ; non indiqué chez le sujet sain non compliqué.",
    SPILF, saisie=vrai_faux("V Débuté idéalement dans les 48 heures | Débuté idéalement après 7 jours", "V Utile si forme grave même tardive | Inutile si forme grave tardive", "F Indiqué chez tout adulte sain | Non indiqué chez l’adulte sain non compliqué")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("grip-j3-trans1", "166-13", "prises-en-charge", "Grippe : prévention de la transmission", "multiple", 2,
    "Grippe saisonnière : comment limiter la transmission ?",
    ["Port du masque", "Aération des pièces", "Oseltamivir post-exposition chez une personne à risque"],
    ["Virus", "Hiver"],
    "Transmission",
    "Prévention de la transmission : port du masque, hygiène des mains par solution hydroalcoolique, aération des pièces, limitation des contacts et des visites aux personnes fragiles, arrêt de travail pendant la phase aiguë, prophylaxie post-exposition par oseltamivir chez une personne à risque non protégée, vaccination annuelle.",
    PILLY, saisie=multiple("+Port du masque", "+Aération des pièces", "+Oseltamivir post-exposition chez une personne à risque", "Antibioprophylaxie de l’entourage", "Vaccination en urgence des proches")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("grip-l3-dd1", "166-07", "maladies", "Grippe : diagnostics différentiels", "multiple", 2,
    "Syndrome pseudo-grippal : diagnostics différentiels à rechercher ?",
    ["Primo-infection VIH", "Paludisme au retour de voyage", "COVID-19"],
    ["Fièvre", "Virus"],
    "Différentiels",
    "Le syndrome grippal n’est pas spécifique : hors période épidémique ou devant une évolution atypique, rechercher d’autres virus respiratoires (COVID-19, VRS), une primo-infection VIH (2 à 6 semaines après l’exposition, syndrome pseudo-grippal avec éruption), un paludisme au retour de zone d’endémie, une légionellose, une pneumonie bactérienne, une leptospirose.",
    PILLY, saisie=multiple("+Primo-infection VIH", "+Paludisme au retour de voyage", "+COVID-19", "Rhinite allergique", "Blépharite chronique")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("grip-m3-dg1", "166-04", "biologie", "Grippe : diagnostic", "truefalse", 2,
    "Diagnostic de la grippe : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Virus", "Fièvre"],
    "Diagnostic",
    "Diagnostic clinique en période épidémique : fièvre élevée avec frissons, myalgies, céphalées, toux sèche ; présentation trompeuse du sujet âgé (la grippe peut se révéler par une confusion, une chute, une décompensation) ; une confirmation virologique (PCR, test rapide sur prélèvement nasopharyngé) est utile si forme grave, hospitalisation, doute diagnostique hors épidémie, collectivité ; radiographie thoracique si suspicion de pneumonie.",
    PILLY, saisie=vrai_faux("V Test virologique si forme grave | Test virologique pour chaque grippe en épidémie", "V Sujet âgé : confusion possible | Sujet âgé : présentation typique", "F Toux grasse productive caractéristique | Toux sèche")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("grip-n3-exam1", "166-09", "biologie", "Grippe : examens", "unique", 2,
    "Grippe typique non compliquée chez un adulte sain, en épidémie : examen ?",
    ["Aucun"],
    ["Virus", "Épidémie"],
    "Examens",
    "Pas d’examen dans une grippe typique non compliquée en période épidémique chez un sujet sain ambulatoire ; confirmation par TDR ou RT-PCR nasopharyngée si doute diagnostique hors épidémie, forme grave hospitalisée, sujet à risque ou femme enceinte si le résultat modifie la prise en charge ; radiographie thoracique si suspicion de pneumonie.",
    PILLY, saisie=unique("+Aucun", "RT-PCR nasopharyngée", "Radiographie thoracique", "Sérologie grippale")))
C(Carte("grip-n3-trs1", "166-13", "sante-publique", "Grippe : prévention de la transmission", "multiple", 2,
    "Malade grippé : comment protéger son entourage ?",
    ["Masque chirurgical pour le malade", "Hygiène des mains", "Oseltamivir post-exposition chez un sujet à risque", "Arrêt de travail"],
    ["Virus", "Entourage"],
    "Transmission",
    "Prévention de la transmission de la grippe : hygiène des mains, masque chirurgical pour le malade, limitation des contacts, arrêt de travail pendant la phase aiguë ; en collectivité : regroupement des cas, précautions gouttelettes ; prophylaxie post-exposition par oseltamivir chez une personne à risque non protégée, à débuter dans les 48 h ; vaccination de l’entourage des personnes à risque.",
    PILLY, saisie=multiple("+Masque chirurgical pour le malade", "+Hygiène des mains", "+Oseltamivir post-exposition chez un sujet à risque", "+Arrêt de travail", "Antibioprophylaxie de l’entourage", "Vaccination en urgence des proches")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("grip-o3-ddx1", "166-07", "etiologies", "Syndrome grippal : diagnostics différentiels", "match", 2,
    "Associer chaque contexte de syndrome pseudo-grippal au diagnostic à évoquer",
    ["Appariement"],
    ["Fièvre", "Myalgies"],
    "Différentiels",
    "Le syndrome grippal n’est pas spécifique ; hors période épidémique ou devant une évolution atypique, ces diagnostics doivent être recherchés : paludisme au retour de zone d’endémie, primo-infection VIH (2 à 6 semaines après l’exposition, syndrome pseudo-grippal avec éruption), COVID-19 et autres virus respiratoires, légionellose, leptospirose, méningite, pyélonéphrite.",
    PILLY, saisie=appariement(("Retour d’Afrique subsaharienne", "Paludisme"), ("Rapport non protégé 3 semaines avant, éruption", "Primo-infection VIH"), ("Baignade en eau douce, ictère", "Leptospirose"), ("Raideur de nuque", "Méningite"))))

# --- couverture 2026-12 (vague 48) ---
C(Carte("grip-p3-rx1", "166-09", "imagerie", "Grippe : radiographie thoracique", "unique", 2,
    "Grippe chez un adulte : quand faire une radiographie thoracique ?",
    ["Si une pneumonie est suspectée"],
    ["Virus", "Poumon"],
    "Indication",
    "Grippe : pas d’examen dans une forme typique non compliquée en période épidémique chez un sujet sain ambulatoire ; RT-PCR nasopharyngée si doute diagnostique hors épidémie, forme grave ou hospitalisée, sujet à risque ou femme enceinte si le résultat modifie la prise en charge ; radiographie thoracique si suspicion de pneumonie.",
    PILLY, saisie=unique("+Si une pneumonie est suspectée", "Dès 38,5 °C de fièvre", "Si la toux dure plus de 3 jours", "Avant de prescrire de l’oseltamivir")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("grip-q3-hep1", "166-07", "maladies", "Syndrome grippal hors épidémie", "unique", 2,
    "Syndrome grippal hors période épidémique : attitude ?",
    ["Rechercher un autre diagnostic"],
    ["Virus", "Saison"],
    "Attitude",
    "Le syndrome grippal n’est pas spécifique : hors période épidémique, rechercher d’autres diagnostics (primo-infection VIH, paludisme au retour de zone d’endémie, légionellose, leptospirose, pyélonéphrite, méningite, hépatite virale aiguë) ; en période épidémique, le diagnostic de grippe est clinique.",
    PILLY, saisie=unique("+Rechercher un autre diagnostic", "Débuter l’oseltamivir d’emblée", "Rassurer et revoir à 48 h", "Vacciner le patient immédiatement")))
C(Carte("grip-q3-pcr2", "166-09", "biologie", "Grippe : RT-PCR hors épidémie", "unique", 2,
    "Hors épidémie, quand une RT-PCR grippe est-elle utile ?",
    ["En cas de doute diagnostique"],
    ["Virus", "Diagnostic"],
    "Indication",
    "Grippe : pas d’examen dans une forme typique non compliquée en période épidémique chez un sujet sain ; RT-PCR nasopharyngée si doute diagnostique hors épidémie, forme grave ou hospitalisée, sujet à risque, femme enceinte selon le contexte (confirmation si le résultat modifie la prise en charge) ; radiographie thoracique si suspicion de pneumonie.",
    PILLY, saisie=unique("+En cas de doute diagnostique", "Dès 24 h de fièvre", "Avant la vaccination antigrippale", "Pour suivre la guérison")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("grip-r3-voy1", "166-07", "etiologies", "Syndrome grippal au retour de voyage", "unique", 2,
    "Syndrome grippal au retour de zone tropicale : diagnostic à éliminer en urgence ?",
    ["Paludisme"],
    ["Voyage", "Fièvre"],
    "Différentiel",
    "Le syndrome grippal n’est pas spécifique ; hors période épidémique ou devant un contexte évocateur, rechercher les diagnostics différentiels : paludisme au retour de zone d’endémie (urgence), légionellose, primo-infection VIH, hépatite virale aiguë, mononucléose, pyélonéphrite, méningite.",
    PILLY, saisie=unique("+Paludisme", "Légionellose", "Rougeole", "Mononucléose")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-166-01", "166-01", "mecanismes", "Grippe", "unique", 4,
    "Grippe : quelle variation majeure du virus crée une pandémie ?",
    ["Cassure antigénique"],
    ["Réassortiment", "Virus A seulement"],
    "Microbiologie",
    "Cassure (shift) : pandémie ; glissement (drift) : épidémies saisonnières.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Cassure antigénique", "Glissement antigénique", "Mutation du ribosome", "Résistance aux antiviraux")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-166-02", "166-05", "germes", "Complications de la grippe", "unique", 7,
    "Grippe puis hémoptysie, leucopénie et choc : quelle pneumonie ?",
    ["Staphylocoque à toxine PVL"],
    ["Sujet jeune", "Nécrose du poumon"],
    "Microbiologie",
    "Pneumonie nécrosante gravissime ; associer un antibiotique antitoxinique (clindamycine ou linézolide).",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Staphylocoque à toxine PVL", "Mycoplasme", "Pneumocystis", "Légionelle")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-166-03", "166-06", "complications", "Grippe", "unique", 7,
    "Grippe puis rechute fébrile à J6 avec crachats purulents : quel germe ?",
    ["Pneumocoque"],
    ["Surinfection", "Intervalle libre"],
    "Microbiologie",
    "S. aureus est l’autre germe redouté.",
    ("Ministère de la santé · Calendrier des vaccinations et recommandations vaccinales 2025 ; HAS 2023, vaccination grippale des enfants", "https://sante.gouv.fr"), saisie=unique("+Pneumocoque", "Pseudomonas", "Coxiella", "Tuberculose")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-166-04", "166-08", "seuils", "Grippe", "unique", 6,
    "Grippe : quelle pression systolique impose l’hospitalisation ?",
    ["Moins de 90 mmHg"],
    ["Défaillance circulatoire", "Pouls à compter"],
    "Seuil",
    "Un pouls > 120/min est aussi un critère.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Moins de 90 mmHg", "Moins de 120 mmHg", "Moins de 140 mmHg", "Moins de 110 mmHg")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-166-05", "166-11", "medicaments", "Grippe", "unique", 6,
    "Grippe : quel type de médicament n’accélère pas la guérison ?",
    ["Antibiotique"],
    ["Virus", "Surinfection à part"],
    "Traitement",
    "Le réserver à la surinfection bactérienne prouvée ou probable.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Antibiotique", "Oseltamivir", "Antipyrétique", "Zanamivir")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-166-06", "166-05", "signes", "Grippe", "unique", 7,
    "Pneumonie grippale maligne : quel tableau ?",
    ["SDRA précoce"],
    ["Dans les 48 à 72 heures", "Virus lui-même"],
    "Sémiologie",
    "Femme enceinte, obèse.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+SDRA précoce", "Pleurésie isolée", "Abcès unique", "Pneumothorax")))
C(Carte("v70-166-07", "166-05", "complications", "Grippe", "unique", 7,
    "Enfant grippé refusant de marcher, mollets douloureux : quelle complication ?",
    ["Myosite"],
    ["CPK élevées", "Guérit en une semaine"],
    "Repère",
    "Surtout virus B.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Myosite", "Phlébite", "Arthrite septique", "Myélite")))
C(Carte("v70-166-08", "166-12", "medicaments", "Grippe", "unique", 7,
    "Oseltamivir : dans quel délai après le début des signes ?",
    ["48 heures"],
    ["Le plus tôt possible", "Formes graves : même plus tard"],
    "Échéance",
    "Durée : 5 jours.",
    ("SPILF-SFM 2024 · Antiviraux dans la grippe saisonnière ; HCSP 2018", "https://www.infectiologie.com"), saisie=unique("+48 heures", "30 minutes", "3 semaines", "10 jours")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-166-09", "166-02", "sante-publique", "Grippe", "unique", 7,
    "Épidémie de grippe en France : quelle période habituelle ?",
    ["Décembre à mars"],
    ["9 à 10 semaines", "Pic en janvier-février"],
    "Santé publique",
    "Vaccin dès octobre.",
    ("Santé publique France · Surveillance de la grippe (réseau Sentinelles, CNR virus des infections respiratoires)", "https://www.santepubliquefrance.fr"), saisie=unique("+Décembre à mars", "Un seul mois, mai", "Avril à juin", "Toute l’année")))
C(Carte("v71-166-01", "166-04", "signes", "Infection de l’aîné", "unique", 3,
    "Quel signe neurologique révèle souvent une infection après 80 ans ?",
    ["Confusion"],
    ["Début brutal", "Fièvre parfois absente"],
    "Signe",
    "La grippe peut se présenter ainsi, sans toux ni courbatures.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Confusion", "Aphasie", "Convulsion", "Paralysie faciale")))
C(Carte("v71-166-02", "166-07", "seuils", "Fièvre après l’été", "unique", 3,
    "Syndrome rétroviral aigu : combien de temps après la contamination ?",
    ["2 à 6 semaines"],
    ["Fièvre, éruption, angine", "Ag p24"],
    "Délai",
    "L’antigène p24 est déjà détectable.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+2 à 6 semaines", "2 à 6 mois", "2 à 6 jours", "2 à 6 ans")))
C(Carte("v71-166-03", "166-05", "germes", "La fièvre revient au sixième jour", "unique", 2,
    "Fièvre qui remonte après une grippe, foyer de la base : quel germe en tête ?",
    ["Pneumocoque"],
    ["Vaccin des sujets à risque", "Amoxicilline"],
    "Germe",
    "L’amoxicilline-acide clavulanique couvre les autres suspects.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Pneumocoque", "Pneumocystis", "Mycoplasme", "Klebsielle")))
C(Carte("v71-166-04", "166-05", "maladies", "Le jeune qui crache du sang", "unique", 4,
    "Pneumonie nécrosante foudroyante du jeune adulte : quel agent et quelle toxine ?",
    ["Staphylocoque à toxine PVL"],
    ["Syndrome grippal préalable", "Leucocytes effondrés"],
    "Agent",
    "Clindamycine ou linézolide réduisent la production de toxine.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Staphylocoque à toxine PVL", "Streptocoque à toxine érythrogène", "Pneumocoque à capsule", "Méningocoque à endotoxine")))
C(Carte("v71-166-05", "166-05", "complications", "Poumons blancs en deux jours", "unique", 3,
    "Virus influenza et poumon : quel tableau en réanimation dès le deuxième jour ?",
    ["SDRA précoce"],
    ["PaO2/FiO2 effondré", "Femme enceinte à risque"],
    "Tableau",
    "L’obésité et la grossesse en sont des facteurs de risque.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+SDRA précoce", "Pleurésie purulente tardive", "Pneumothorax bilatéral", "Asthme aigu isolé")))
C(Carte("v71-166-06", "166-05", "complications", "Il ne veut plus se lever", "unique", 3,
    "CPK à 3 000 au déclin d’une grippe pédiatrique : quelle complication ?",
    ["Myosite"],
    ["Mollets sensibles", "Réflexes présents"],
    "Complication",
    "Elle guérit seule en quelques jours.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Myosite", "Arthrite septique", "Guillain-Barré", "Phlébite")))
C(Carte("v71-166-07", "166-10", "biologie", "Un long écouvillon souple", "unique", 1,
    "Quel prélèvement doit ramener des cellules plutôt que du mucus ?",
    ["Écouvillonnage nasopharyngé profond"],
    ["Cellules épithéliales", "Isolement à la clé"],
    "Prélèvement",
    "Il doit ramener des cellules, pas du mucus.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Écouvillonnage nasopharyngé profond", "Crachat du matin", "Prélèvement superficiel de la gorge", "Prise de sang")))
C(Carte("v71-166-08", "166-10", "seuils", "Le pic du virus", "unique", 2,
    "Influenza : jusqu’à quand la PCR nasale est-elle la plus rentable ?",
    ["3 à 4 premiers jours"],
    ["Excrétion virale maximale", "Plus long si immunodéprimé"],
    "Délai",
    "L’excrétion virale décroît ensuite.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+3 à 4 premiers jours", "10 à 14 jours", "Après la fièvre", "Au bout de trois semaines")))
C(Carte("v71-166-09", "166-06", "medicaments", "Protéger la mère et l’enfant", "unique", 1,
    "Enceinte de 28 SA, grippe confirmée ce matin : quel antiviral prescrire ?",
    ["Oseltamivir précoce"],
    ["Dans les 48 heures", "Cinq jours de traitement"],
    "Traitement",
    "Le bénéfice est le plus net dans les deux premiers jours.",
    ("Ministère de la santé · Calendrier des vaccinations et recommandations vaccinales 2025 ; HAS 2023, vaccination grippale des enfants", "https://sante.gouv.fr"), saisie=unique("+Oseltamivir précoce", "Aciclovir intraveineux", "Ribavirine inhalée", "Amantadine retardée")))
C(Carte("v71-166-10", "166-06", "germes", "Une fièvre en deux temps", "unique", 1,
    "Première bactérie en cause dans un foyer pulmonaire après la grippe : laquelle ?",
    ["Pneumocoque"],
    ["Staphylocoque doré ensuite", "Amoxicilline-acide clavulanique"],
    "Germe",
    "Le staphylocoque doré donne les formes les plus graves.",
    ("Ministère de la santé · Calendrier des vaccinations et recommandations vaccinales 2025 ; HAS 2023, vaccination grippale des enfants", "https://sante.gouv.fr"), saisie=unique("+Pneumocoque", "Legionella", "Mycoplasma", "Klebsiella")))
C(Carte("v71-166-11", "166-08", "signes", "L’oxygène avant tout", "unique", 1,
    "Grippe à 82 ans : quel tableau respiratoire fait appeler l’ambulance ?",
    ["Polypnée avec désaturation"],
    ["SpO2 basse à l’air ambiant", "Pneumonie à craindre"],
    "Signe de gravité",
    "On craint une pneumonie virale ou bactérienne.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Polypnée avec désaturation", "Toux sèche nocturne", "Rhinorrhée claire", "Enrouement")))
C(Carte("v71-166-12", "166-08", "seuils", "Compter pendant une minute", "unique", 2,
    "Tirage et confusion à chercher aussi : quelle fréquence respiratoire alarme ?",
    ["> 30/min"],
    ["Avec tirage ou confusion", "Critère de gravité"],
    "Fréquence",
    "On cherche aussi un tirage et une confusion.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+> 30/min", "> 12/min", "> 16/min", "> 50/min")))
C(Carte("v71-166-13", "166-09", "imagerie", "Un cliché pour un doute", "unique", 1,
    "Grippe d’un adulte : dans quelle situation prescrire un cliché du thorax ?",
    ["Si une pneumonie est suspectée"],
    ["Foyer auscultatoire", "Fièvre qui remonte"],
    "Indication",
    "Un foyer ou une fièvre qui remonte y fait penser.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Si une pneumonie est suspectée", "Dès le premier jour", "Avant l’arrêt de travail", "À la guérison")))
C(Carte("v71-166-14", "166-09", "prises-en-charge", "Un test qui doit servir", "unique", 3,
    "Femme enceinte fébrile en période épidémique : quand un test virologique est-il utile ?",
    ["Si le résultat modifie la conduite"],
    ["Oséltamivir débuté sans attendre", "Isolement en maternité"],
    "Indication",
    "L’oséltamivir se commence sans attendre.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Si le résultat modifie la conduite", "À chaque syndrome grippal", "Avant tout oséltamivir", "Au retour à domicile seulement")))
C(Carte("v71-166-15", "166-09", "prises-en-charge", "Rien à prescrire au laboratoire", "unique", 1,
    "Janvier, étudiant courbaturé, 39 °C, toux sèche, examen normal : quel bilan ?",
    ["Aucun"],
    ["Diagnostic clinique", "Consignes de reconsultation"],
    "Bilan",
    "Le diagnostic est clinique en épidémie.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Aucun", "NFS et CRP", "Radiographie thoracique", "Sérologie grippale")))
C(Carte("v71-166-16", "166-09", "biologie", "La grippe hors saison", "unique", 2,
    "Mois de juin, syndrome grippal au retour d’un congrès : quand demander une RT-PCR ?",
    ["En cas de doute diagnostique"],
    ["Autres causes à écarter", "Foyer en collectivité"],
    "Indication",
    "D’autres infections donnent le même tableau.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+En cas de doute diagnostique", "Toujours avant l’arrêt", "Uniquement chez l’enfant", "Après un vaccin")))
C(Carte("v71-166-17", "166-11", "medicaments", "Inutile contre un virus", "unique", 1,
    "Grippe simple, le patient insiste pour guérir plus vite : quel type de médicament refuser ?",
    ["Antibiotique"],
    ["Réservé à la surinfection bactérienne", "Résistances"],
    "Classe",
    "Il est réservé à la surinfection bactérienne.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Antibiotique", "Antipyrétique", "Antiviral", "Antalgique")))
C(Carte("v71-166-18", "166-14", "seuils", "Un anniversaire vaccinal", "unique", 1,
    "Vaccin contre la grippe : à partir de quel âge le proposer sans autre condition ?",
    ["65 ans"],
    ["Avant, selon le terrain", "Chaque automne"],
    "Âge",
    "Avant, il dépend du terrain.",
    ("Ministère de la santé · Calendrier des vaccinations et recommandations vaccinales 2025 ; HAS 2023, vaccination grippale des enfants", "https://sante.gouv.fr"), saisie=unique("+65 ans", "40 ans", "55 ans", "80 ans")))
C(Carte("v71-166-19", "166-04", "biologie", "Un bâtonnet trompeur", "unique", 1,
    "Diagnostic de grippe : quel résultat ne l’élimine pas ?",
    ["Un test antigénique négatif"],
    ["Sensibilité ≈ 60 %", "Épidémie"],
    "Résultat",
    "La PCR est préférée à l’hôpital.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Un test antigénique négatif", "Une PCR respiratoire répétée négative", "Une culture virale stérile", "Un séquençage négatif")))
C(Carte("v71-166-20", "166-04", "signes", "Cloué au lit", "unique", 1,
    "Grippe en période épidémique : quel argument clinique sur l’état général ?",
    ["Une asthénie intense"],
    ["Début brutal", "Myalgies"],
    "Argument",
    "Elle peut durer plusieurs semaines.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Une asthénie intense", "Une prostration avec purpura", "Un appétit augmenté", "Une soif vive")))
C(Carte("v71-166-21", "166-04", "signes", "Ça ne crache pas", "unique", 2,
    "Diagnostic de la grippe : quelle toux n’est pas caractéristique ?",
    ["Grasse et productive"],
    ["Surinfection", "Crachats sales"],
    "Type",
    "Elle doit faire évoquer une surinfection bactérienne.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Grasse et productive", "Sèche", "Douloureuse", "Quinteuse")))
C(Carte("v71-166-22", "166-01", "mecanismes", "Deux virus dans un porc", "unique", 4,
    "Réassortiment entre virus aviaire et humain : quel phénomène ?",
    ["Cassure antigénique"],
    ["Virus A seulement", "Population sans immunité"],
    "Phénomène",
    "Les petites mutations annuelles expliquent les épidémies saisonnières.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Cassure antigénique", "Glissement antigénique", "Latence virale", "Mimétisme moléculaire")))
C(Carte("v71-166-23", "166-11", "prises-en-charge", "Le garder au chaud", "unique", 5,
    "Grippe d’un enfant de crèche : quelle mesure limite la transmission au groupe ?",
    ["L’éviction de la collectivité"],
    ["Phase fébrile", "Hygiène des mains"],
    "Mesure",
    "Masque et lavage des mains complètent l’éloignement.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+L’éviction de la collectivité", "L’antibiotique préventif", "Le lavage de nez", "La vitamine C")))
C(Carte("v71-166-24", "166-12", "seuils", "Trop tard mardi", "unique", 6,
    "Grippe : passé quel délai l’oseltamivir n’est-il plus débuté d’habitude ?",
    ["48 heures"],
    ["Dès les premiers signes", "Formes graves à part"],
    "Délai",
    "Une forme grave hospitalisée peut être traitée plus tard.",
    ("SPILF-SFM 2024 · Antiviraux dans la grippe saisonnière ; HCSP 2018", "https://www.infectiologie.com"), saisie=unique("+48 heures", "12 heures", "5 jours", "10 jours")))
C(Carte("v71-166-25", "166-14", "medicaments", "Sans aiguille", "unique", 5,
    "Vaccin grippal de l’enfant : quelle forme existe sans piqûre ?",
    ["Un vaccin nasal vivant"],
    ["Virus atténué", "Interdit à l’immunodéprimé"],
    "Forme",
    "La composition change chaque année avec les souches.",
    ("Ministère de la santé · Calendrier des vaccinations et recommandations vaccinales 2025 ; HAS 2023, vaccination grippale des enfants", "https://sante.gouv.fr"), saisie=unique("+Un vaccin nasal vivant", "Un vaccin oral inactivé", "Un vaccin cutané à ARN", "Un vaccin conjugué en sirop")))
C(Carte("v71-166-26", "166-08", "signes", "Le biberon à moitié plein", "unique", 5,
    "Nourrisson grippé : quel constat au moment des repas conduit à l’hôpital ?",
    ["Des difficultés alimentaires"],
    ["Prises réduites de moitié", "Risque de déshydratation"],
    "Constat",
    "Les signes de lutte respiratoire et l’âge de moins de 3 mois comptent aussi.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Des difficultés alimentaires", "Une fringale nocturne", "Un hoquet après la tétée", "Un goût pour le sucré")))
C(Carte("v71-166-27", "166-08", "signes", "La côte qui se creuse", "unique", 5,
    "Nourrisson grippé : quels signes au thorax motivent une hospitalisation ?",
    ["Signes de lutte respiratoire"],
    ["Tirage, battement des ailes du nez", "Saturation à mesurer"],
    "Signes",
    "Une prise alimentaire réduite est un autre motif.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+Signes de lutte respiratoire", "Une matité cardiaque", "Des seins gonflés", "Un souffle innocent")))
C(Carte("v71-166-28", "166-04", "prises-en-charge", "L’épidémie suffit", "unique", 6,
    "Fièvre et courbatures en pleine épidémie de grippe : sur quoi repose le diagnostic ?",
    ["La clinique"],
    ["Pas de test chez l’adulte sans risque", "PCR si hospitalisation"],
    "Base",
    "Un test sert surtout si le résultat change la prise en charge.",
    ("CMIT · ECN.Pilly, item 166 Grippe", "https://www.infectiologie.com"), saisie=unique("+La clinique", "La sérologie", "La radiographie", "La culture virale")))
