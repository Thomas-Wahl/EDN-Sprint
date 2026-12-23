"""Item 163 · Coqueluche."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

HCSP = ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461")
HAS = ("HAS · Recommandation vaccinale contre la coqueluche chez la femme enceinte, 2022", "https://www.has-sante.fr")
CAL = ("Ministère de la Santé · Calendrier des vaccinations et recommandations vaccinales", "https://sante.gouv.fr/prevention-en-sante/preserver-sa-sante/vaccination/calendrier-vaccinal")
CMIT = ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales", "https://www.infectiologie.com")
SPF = ("Santé publique France · Coqueluche", "https://www.santepubliquefrance.fr/maladies-et-traumatismes/maladies-et-infections-respiratoires/coqueluche")

LOT = Lot(items=[163], theme={163: "infectio"}, icone={163: "lungs"}, etiquette={163: "Coqueluche"})
C = LOT.cartes.append

C(Carte("coq-epid", "163-01", "sante-publique", "Épidémiologie de la coqueluche", "multi", 2,
    "Caractéristiques épidémiologiques de la coqueluche ?",
    ["Strictement humaine, aérienne, très contagieuse, cycles de 3 à 5 ans, adultes réservoir"],
    ["Âge à risque", "Rappels nécessaires"],
    "Contagiosité",
    "Bordetella pertussis est strictement humaine, transmise par les gouttelettes lors de la toux, très contagieuse (taux d’attaque de 80 % chez les contacts non immuns). L’immunité, naturelle ou vaccinale, n’est pas durable : adolescents et adultes forment le réservoir et contaminent les nourrissons non encore protégés, chez qui la maladie est la plus grave. Évolution par cycles épidémiques de 3 à 5 ans (épidémie importante en 2024).",
    SPF, saisie=multiple("+Transmission aérienne par gouttelettes", "+Adultes réservoirs pour les nourrissons", "Immunité définitive", "+Cycles épidémiques", "Réservoir animal", "Transmission fécale-orale")))
C(Carte("coq-contagiosite", "163-01", "seuils", "Durée de contagiosité", "slider", 2,
    "Durée de contagiosité sans traitement après le début de la toux ?",
    ["21 jours"],
    ["Maximale en phase catarrhale", "Raccourcie par les macrolides"],
    "Semaines",
    "La contagiosité est maximale pendant la phase catarrhale et les premières semaines de toux ; en l’absence de traitement, elle dure environ 3 semaines (21 jours) après le début de la toux. Une antibiothérapie adaptée la réduit à quelques jours.",
    HCSP, saisie=curseur("Durée (jours)", 21, 0, 60, 1, "jours")))
C(Carte("coq-mecanismes", "163-02", "mecanismes", "Physiopathologie", "truefalse", 3,
    "Mécanismes de la coqueluche : vrai ou faux ?",
    ["Maladie toxinique, adhésion à l’épithélium cilié, toxine pertussique, pas de bactériémie"],
    ["Hyperlymphocytose", "Ciliostase"],
    "Toxines",
    "Bordetella pertussis, coccobacille à Gram négatif, adhère à l’épithélium cilié respiratoire (hémagglutinine filamenteuse, pertactine, fimbriae) et sécrète des toxines : toxine pertussique (hyperlymphocytose, hypoglycémie), adénylate cyclase, cytotoxine trachéale (ciliostase et destruction de l’épithélium). C’est une maladie toxinique localisée, sans bactériémie ; la toux persiste après disparition de la bactérie.",
    CMIT, saisie=vrai_faux("V La toxine pertussique entraîne une hyperlymphocytose | La toxine pertussique entraîne une neutropénie", "F La bactériémie est fréquente | La bactériémie est exceptionnelle", "V La toux persiste après élimination de la bactérie | La toux cesse dès l’élimination de la bactérie", "V C’est un coccobacille à Gram négatif | C’est un cocci à Gram positif")))
C(Carte("coq-phases", "163-03", "signes", "Phases de la coqueluche", "order", 2,
    "Ordonne les phases de la coqueluche typique de l’enfant.",
    ["Incubation, catarrhale, quintes, convalescence"],
    ["Contagiosité maximale au début", "Plusieurs semaines"],
    "Phases",
    "Incubation de 7 à 10 jours (jusqu’à 21) ; phase catarrhale de 1 à 2 semaines (rhinite, toux banale, très contagieuse) ; phase des quintes de 4 à 6 semaines (toux en quintes, surtout nocturne, reprise inspiratoire en chant du coq, vomissements, apyrexie, examen normal entre les quintes) ; convalescence de plusieurs semaines avec toux résiduelle.",
    CMIT, saisie=ordre("Incubation", "Phase catarrhale", "Phase des quintes", "Convalescence")))
C(Carte("coq-nourrisson", "163-03", "signes", "Coqueluche du nourrisson", "multi", 1,
    "Signes de coqueluche chez un nourrisson de 6 semaines ?",
    ["Quintes asphyxiantes, cyanose, apnées, bradycardies, sans chant du coq, apyrexie"],
    ["Hospitaliser avant 3 mois", "Entourage tousseur"],
    "Risque vital",
    "Chez le nourrisson de moins de 6 mois, la coqueluche se manifeste par des quintes asphyxiantes, cyanosantes, souvent sans chant du coq, des apnées, des bradycardies, des difficultés alimentaires, une apyrexie. Notion d’entourage tousseur. Hospitalisation systématique avant 3 mois (surveillance scopée).",
    CMIT, saisie=multiple("+Quintes cyanosantes", "+Apnées", "+Bradycardies", "Éruption cutanée", "Chant du coq constant", "Fièvre élevée")))
C(Carte("coq-adulte", "163-03", "signes", "Coqueluche de l’adulte", "single", 2,
    "Adulte, toux quinteuse nocturne depuis 2 semaines, apyrétique, enfant tousseur : diagnostic ?",
    ["Coqueluche"],
    ["Toux prolongée", "Contact"],
    "Toux",
    "Chez l’adolescent et l’adulte, la coqueluche se présente comme une toux prolongée (plus de 7 jours), quinteuse, à recrudescence nocturne, parfois émétisante, sans fièvre, avec un examen normal entre les quintes. Le diagnostic est évoqué devant tout contact avec un cas ou un tousseur.",
    CMIT, saisie=unique("+Coqueluche", "Pneumopathie à pneumocoque", "Asthme allergique", "Insuffisance cardiaque")))
C(Carte("coq-maligne", "163-03", "complications", "Coqueluche maligne", "multi", 3,
    "Signes de coqueluche maligne du jeune nourrisson ?",
    ["Détresse respiratoire, hyperlymphocytose majeure, défaillance multiviscérale"],
    ["Avant 3 mois", "Exsanguino-transfusion"],
    "Maligne",
    "La coqueluche maligne touche le nourrisson de moins de 3 mois non vacciné : détresse respiratoire, hypoxémie réfractaire, hyperleucocytose avec hyperlymphocytose majeure, hypertension artérielle pulmonaire, défaillance multiviscérale, encéphalopathie. Mortalité élevée malgré la réanimation.",
    CMIT, saisie=multiple("+Hyperlymphocytose majeure", "+Détresse respiratoire", "+Défaillance multiviscérale", "Âge de 2 ans", "Fièvre élevée constante", "Éruption purpurique")))
C(Carte("coq-diff", "163-04", "etiologies", "Diagnostics différentiels", "multi", 2,
    "Diagnostics différentiels d’une coqueluche ?",
    ["Viroses respiratoires, Mycoplasma, Chlamydia, corps étranger, asthme, RGO, tuberculose"],
    ["Toux prolongée", "Parapertussis"],
    "Toux",
    "Diagnostics différentiels : infections virales respiratoires (VRS, adénovirus, rhinovirus), Mycoplasma pneumoniae, Chlamydia, Bordetella parapertussis, inhalation de corps étranger (syndrome de pénétration), asthme, reflux gastro-œsophagien, tuberculose, mucoviscidose chez l’enfant ; chez l’adulte, toux post-infectieuse, toux aux IEC, rhinorrhée postérieure.",
    CMIT, saisie=multiple("+Corps étranger inhalé", "+Mycoplasma pneumoniae", "+Asthme", "Otite moyenne", "Otite séreuse", "Gastro-entérite")))
C(Carte("coq-pcr", "163-05", "biologie", "Diagnostic microbiologique", "match", 2,
    "Associe chaque situation à la méthode diagnostique adaptée.",
    ["Toux < 21 jours : PCR nasopharyngée ; > 21 jours : diagnostic clinique ou cas secondaire"],
    ["Sérologie abandonnée", "Culture"],
    "PCR",
    "Diagnostic : PCR sur aspiration ou écouvillonnage nasopharyngé, examen de référence si la toux évolue depuis moins de 3 semaines ; culture (spécifique, peu sensible, utile chez le nourrisson hospitalisé pour l’antibiogramme), dans les 2 premières semaines. Au-delà de 21 jours de toux : diagnostic clinique, ou confirmation par PCR chez un cas secondaire de l’entourage. La sérologie n’est plus recommandée ni remboursée.",
    HCSP, saisie=appariement(("Toux depuis 10 jours", "PCR nasopharyngée"), ("Toux depuis 5 semaines", "Diagnostic clinique ou PCR d’un contact"), ("Nourrisson hospitalisé, toux récente", "PCR et culture"))))
C(Carte("coq-serologie-ancien", "163-05", "biologie", "Sérologie coqueluche", "sort", 3,
    "Diagnostic de coqueluche : ancienne pratique ou pratique actuelle ?",
    ["Actuel : PCR ; sérologie abandonnée"],
    ["Non remboursée", "Vaccination antérieure"],
    "Sérologie",
    "Ancienne pratique : sérologie (anticorps anti-toxine pertussique) pour confirmer une toux prolongée. Pratique actuelle : la sérologie n’est plus recommandée ni remboursée (interprétation impossible après vaccination, réponse tardive) ; la PCR nasopharyngée est l’examen de référence dans les 3 premières semaines de toux.",
    HCSP, saisie=tri("Ancienne pratique", "Pratique actuelle", a=["Sérologie anti-toxine pertussique", "Hémogramme pour confirmer"], b=["PCR nasopharyngée", "Culture chez le nourrisson hospitalisé", "Diagnostic clinique après 3 semaines"])))
C(Carte("coq-atb", "163-06", "medicaments", "Antibiothérapie", "single", 1,
    "Antibiothérapie de première intention d’une coqueluche ?",
    ["Azithromycine 3 jours"],
    ["Clarithromycine 7 jours", "Cotrimoxazole si allergie"],
    "Macrolide",
    "Traitement de première intention : azithromycine pendant 3 jours (ou clarithromycine 7 jours). En cas de contre-indication aux macrolides : cotrimoxazole 14 jours (sauf nouveau-né et femme enceinte en fin de grossesse). L’antibiotique n’a pas d’effet sur la toux mais réduit la contagiosité ; il est indiqué si la toux évolue depuis moins de 3 semaines.",
    HCSP, saisie=unique("+Azithromycine 3 jours", "Amoxicilline 7 jours", "Ceftriaxone IM", "Doxycycline 10 jours"),
    precisions=[P("Durées", "Azithromycine 3 jours ; clarithromycine 7 jours ; cotrimoxazole 14 jours.")]))
C(Carte("coq-atb-indic", "163-06", "prises-en-charge", "Indication de l’antibiotique", "truefalse", 2,
    "Antibiothérapie de la coqueluche : vrai ou faux ?",
    ["Utile si toux < 21 jours ; réduit la contagiosité, pas la toux"],
    ["Prophylaxie des contacts", "Même schéma"],
    "21 jours",
    "L’antibiothérapie est indiquée chez le malade si la toux évolue depuis moins de 3 semaines : elle réduit la contagiosité mais ne modifie pas l’évolution de la toux, toxinique. Les contacts proches (et les contacts à risque en collectivité) reçoivent une antibioprophylaxie selon le même schéma, dans les 21 jours suivant le dernier contact, sauf s’ils sont à jour de leur vaccination depuis moins de 5 ans.",
    HCSP, saisie=vrai_faux("V Elle réduit la contagiosité | Elle ne modifie pas la contagiosité", "F Elle raccourcit nettement la durée de la toux | Elle ne raccourcit guère la durée de la toux", "V Elle est inutile après trois semaines de toux | Elle reste indispensable après trois semaines de toux", "V Les contacts proches reçoivent le même schéma | Les contacts proches ne reçoivent pas de traitement")))
C(Carte("coq-eviction", "163-07", "seuils", "Éviction de la collectivité", "match", 2,
    "Associe chaque situation à la durée d’éviction de la collectivité.",
    ["Azithromycine : 3 jours ; clarithromycine : 5 jours ; sans traitement : 21 jours"],
    ["Crèche, école, travail", "Début des quintes"],
    "Éviction",
    "Le malade est écarté de la collectivité (crèche, école, travail auprès de nourrissons) jusqu’à 3 jours de traitement par azithromycine, ou 5 jours de clarithromycine ; en l’absence de traitement antibiotique, pendant 21 jours après le début de la toux. Les contacts asymptomatiques ne sont pas évincés.",
    HCSP, saisie=appariement(("Traité par azithromycine", "3 jours"), ("Traité par clarithromycine", "5 jours"), ("Sans antibiotique", "21 jours"))))
C(Carte("coq-contacts", "163-07", "prises-en-charge", "Mesures pour l’entourage", "multi", 2,
    "Mesures autour d’un cas de coqueluche ?",
    ["Antibioprophylaxie des contacts proches, mise à jour vaccinale, surveillance de la toux"],
    ["Pas d’éviction des contacts", "Cocooning"],
    "Entourage",
    "Autour d’un cas : recherche des contacts proches (famille, même chambre, garde) et des personnes à risque (nourrissons, femmes enceintes, immunodéprimés), antibioprophylaxie des contacts non à jour de leur vaccination, mise à jour de la vaccination, surveillance de l’apparition d’une toux avec consultation et PCR. Les contacts asymptomatiques ne sont pas évincés de la collectivité.",
    HCSP, saisie=multiple("+Antibioprophylaxie des contacts proches", "Arrêt de la vaccination", "+Surveillance d’une toux", "+Protection des nourrissons", "Éviction des contacts", "Sérologie des contacts")))
C(Carte("coq-notif", "163-08", "sante-publique", "Notification", "truefalse", 1,
    "Déclaration de la coqueluche : vrai ou faux ?",
    ["Pas de déclaration obligatoire ; signalement ARS des cas groupés et nosocomiaux"],
    ["Deux cas en un mois", "Collectivité"],
    "Signalement",
    "La coqueluche n’est pas une maladie à déclaration obligatoire. Le signalement à l’ARS est recommandé pour les cas groupés (au moins 2 cas dans une même collectivité en moins de 4 semaines) et pour tout cas nosocomial (maternité, service de pédiatrie, établissement de santé). La surveillance repose sur un réseau hospitalier pédiatrique sentinelle (Renacoq).",
    HCSP, saisie=vrai_faux("F C’est une maladie à déclaration obligatoire | Ce n’est pas une maladie à déclaration obligatoire", "V Les cas groupés sont signalés à l’ARS | Les cas groupés n’ont pas à être signalés", "V Un cas nosocomial doit être signalé | Un cas nosocomial n’a pas à être signalé", "V La surveillance repose sur un réseau sentinelle | La surveillance repose sur la déclaration obligatoire")))
C(Carte("coq-calendrier", "163-09", "prises-en-charge", "Calendrier vaccinal", "order", 2,
    "Ordonne les injections du calendrier vaccinal contre la coqueluche.",
    ["2 mois, 4 mois, 11 mois, 6 ans, 11-13 ans, 25 ans"],
    ["Hexavalent", "dTcaPolio"],
    "Calendrier",
    "Vaccination acellulaire : primovaccination à 2 et 4 mois et rappel à 11 mois (vaccin hexavalent), rappels à 6 ans (DTCaPolio), entre 11 et 13 ans (dTcaPolio), puis dTcaPolio à 25, 45 et 65 ans et tous les 10 ans ensuite (calendrier 2026 : tous les rappels de l’adulte contiennent la coqueluche). Vaccination des professionnels de santé et de la petite enfance.",
    CAL, saisie=ordre("2 mois", "4 mois", "11 mois", "6 ans", "11 à 13 ans", "25 ans")))
C(Carte("coq-grossesse", "163-09", "prises-en-charge", "Vaccination de la femme enceinte", "range", 2,
    "Période recommandée pour vacciner la femme enceinte contre la coqueluche ?",
    ["Entre 20 et 36 SA"],
    ["À chaque grossesse", "Anticorps transmis"],
    "SA",
    "Depuis 2022, la HAS recommande de vacciner contre la coqueluche toutes les femmes enceintes, à chaque grossesse, à partir du 2e trimestre (idéalement entre 20 et 36 semaines d’aménorrhée), pour transmettre des anticorps au nouveau-né. Si la mère n’a pas été vaccinée pendant la grossesse, la stratégie du cocooning s’applique (vaccination de la mère après l’accouchement et de l’entourage).",
    HAS, saisie=intervalle("Terme (SA)", 20, 36, 0, 42, 1, "SA")))
C(Carte("coq-cocooning-ancien", "163-09", "prises-en-charge", "Cocooning ou vaccination maternelle", "sort", 3,
    "Protection du nouveau-né : ancienne stratégie ou stratégie actuelle ?",
    ["Actuel : vaccination de la femme enceinte à chaque grossesse ; cocooning en rattrapage"],
    ["HAS 2022", "Anticorps maternels"],
    "Stratégie",
    "Ancienne stratégie : protection du nouveau-né reposant sur le seul cocooning (vaccination des parents et de l’entourage), la vaccination pendant la grossesse n’étant pas recommandée en France. Stratégie actuelle (HAS 2022) : vaccination de la femme enceinte à chaque grossesse, dès 20 SA ; le cocooning reste recommandé si la mère n’a pas été vaccinée pendant la grossesse ou a accouché moins d’un mois après.",
    HAS, saisie=tri("Ancienne stratégie", "Stratégie actuelle", a=["Cocooning seul", "Pas de vaccination pendant la grossesse"], b=["Vaccination à chaque grossesse", "Vaccination à partir de 20 SA", "Cocooning si mère non vaccinée"])))
C(Carte("coq-surveillance", "163-10", "complications", "Dépistage des complications", "multi", 2,
    "Surveillance d’un nourrisson hospitalisé pour coqueluche ?",
    ["Scope, saturation, apnées, bradycardies, NFS, alimentation, poids"],
    ["Hyperlymphocytose", "Pneumopathie"],
    "Apnées",
    "Surveillance : monitorage cardio-respiratoire continu (apnées, bradycardies, désaturations lors des quintes), alimentation et hydratation (fractionnement, sonde si besoin), poids, NFS (hyperleucocytose et hyperlymphocytose orientent vers une forme maligne), radiographie thoracique en cas de fièvre ou de signes de pneumopathie de surinfection. Autres complications : convulsions, encéphalopathie, otite, pneumothorax.",
    CMIT, saisie=multiple("+Monitorage cardio-respiratoire", "+NFS avec lymphocytes", "+Courbe de poids", "Doppler cérébral", "Électroencéphalogramme", "Ponction lombaire")))
C(Carte("coq-complications", "163-10", "complications", "Complications de la coqueluche", "sort", 3,
    "Complication du nourrisson ou de l’adulte ?",
    ["Nourrisson : apnées, maligne ; adulte : fractures de côtes, incontinence"],
    ["Mécanique", "Âge"],
    "Terrain",
    "Chez le nourrisson : apnées, bradycardies, coqueluche maligne, pneumopathie de surinfection, convulsions, encéphalopathie, dénutrition. Chez l’adolescent et l’adulte : complications mécaniques de la toux (fractures de côtes, hernies, incontinence urinaire, hémorragies sous-conjonctivales, pneumothorax), pneumopathie, insomnie, retentissement professionnel.",
    CMIT, saisie=tri("Nourrisson", "Adulte", a=["Apnées", "Coqueluche maligne", "Encéphalopathie"], b=["Fracture de côte", "Incontinence urinaire d’effort", "Hernie inguinale"])))

# --- variantes 2026-12 ---
C(Carte("coq-v-notif", "163-08", "sante-publique", "Notification de la coqueluche", "single", 6,
    "Cas groupés de coqueluche dans une collectivité : conduite ?",
    ["Signalement à l’ARS"],
    ["Collectivité", "Cas groupés", "Investigation"],
    "Pas de déclaration obligatoire",
    "La coqueluche n’est pas à déclaration obligatoire, mais les cas groupés (au moins 2 cas) et les cas en collectivité à risque (maternité, crèche) doivent être signalés à l’ARS pour enquête, antibioprophylaxie des contacts et mise à jour vaccinale.",
    HCSP, saisie=unique("+Signalement à l’ARS", "Déclaration nominative au préfet", "Fermeture administrative", "Simple surveillance des contacts")))
C(Carte("coq-v-diff", "163-04", "germes", "Diagnostics différentiels de la coqueluche", "single", 6,
    "Toux prolongée en quintes chez un adulte, PCR coqueluche négative. Agent à évoquer ?",
    ["Mycoplasma pneumoniae"],
    ["Atypique", "Sérologie", "Macrolide"],
    "Intracellulaire",
    "Diagnostics différentiels d’une coqueluche : viroses respiratoires (VRS, adénovirus), Mycoplasma pneumoniae, Chlamydia, corps étranger, asthme, reflux, mucoviscidose chez l’enfant. Confirmation de la coqueluche par PCR sur aspiration nasopharyngée dans les 3 premières semaines.",
    CMIT, saisie=unique("+Mycoplasma pneumoniae", "Streptocoque A", "Helicobacter pylori", "Candida albicans")))
C(Carte("coq-w-notif1", "163-08", "sante-publique", "Notification", "single", 6,
    "Coqueluche : déclaration obligatoire de tout cas isolé ?",
    ["Non, cas groupés seulement"],
    ["ARS", "Collectivité", "Signalement"],
    "Règle de notification",
    "La coqueluche n’est pas à déclaration obligatoire individuelle ; les cas groupés (≥ 2 cas liés dans le temps et l’espace) et les cas en collectivité à risque (maternité, crèche, établissement de santé) sont signalés à l’ARS.",
    HCSP, saisie=unique("+Non, cas groupés seulement", "Oui, dès un cas", "Oui, au procureur", "Non, sauf chez l’adulte")))
C(Carte("coq-w-notif2", "163-08", "sante-publique", "Notification", "single", 6,
    "Cas groupés de coqueluche en crèche : autorité à prévenir ?",
    ["Agence régionale de santé"],
    ["Signalement", "Enquête", "Prophylaxie"],
    "Destinataire",
    "Signalement des cas groupés à l’ARS, qui organise l’enquête, l’information et la prophylaxie des contacts (antibioprophylaxie, mise à jour vaccinale), en lien avec le médecin de la collectivité.",
    HCSP, saisie=unique("+Agence régionale de santé", "Mairie", "Préfecture de police", "CPAM")))
C(Carte("coq-w-diff1", "163-04", "etiologies", "Diagnostics différentiels", "single", 6,
    "Toux quinteuse prolongée, PCR coqueluche négative : germe à évoquer ?",
    ["Mycoplasma pneumoniae"],
    ["Atypique", "Adulte jeune", "Macrolide"],
    "Différentiel infectieux",
    "Diagnostics différentiels d’une toux quinteuse : infections à Mycoplasma pneumoniae, Chlamydia, virus (VRS, adénovirus), Bordetella parapertussis, corps étranger chez l’enfant, asthme, reflux, toux post-infectieuse.",
    CMIT, saisie=unique("+Mycoplasma pneumoniae", "Streptococcus pneumoniae", "Legionella pneumophila", "Klebsiella pneumoniae")))
C(Carte("coq-w-diff2", "163-04", "etiologies", "Diagnostics différentiels", "single", 6,
    "Jeune enfant, toux quinteuse brutale après suffocation en jouant : diagnostic ?",
    ["Corps étranger inhalé"],
    ["Syndrome de pénétration", "Bronchoscopie", "Asymétrie"],
    "Différentiel mécanique",
    "Devant une toux quinteuse de l’enfant, rechercher un syndrome de pénétration (suffocation brutale) évoquant un corps étranger bronchique : radiographie en inspiration-expiration, bronchoscopie.",
    CMIT, saisie=unique("+Corps étranger inhalé", "Coqueluche", "Asthme", "Laryngite virale")))
C(Carte("coq-w-atb1", "163-06", "medicaments", "Antibiothérapie", "single", 6,
    "Coqueluche : antibiotique de première intention ?",
    ["Azithromycine"],
    ["Macrolide", "3 jours", "Contagiosité"],
    "Molécule",
    "Coqueluche : azithromycine 3 jours (ou clarithromycine 7 jours) ; cotrimoxazole si contre-indication aux macrolides. L’antibiotique réduit la contagiosité (5 jours après le début) mais peu les symptômes s’il est tardif ; indiqué si toux < 3 semaines.",
    HCSP, saisie=unique("+Azithromycine", "Amoxicilline", "Ceftriaxone", "Ofloxacine")))
C(Carte("coq-w-atb2", "163-06", "seuils", "Antibiothérapie", "single", 6,
    "Coqueluche : au-delà de quelle durée de toux l’antibiotique n’est plus indiqué ?",
    ["3 semaines"],
    ["Contagiosité", "Fin", "Bénéfice"],
    "Fenêtre",
    "Sans traitement, la contagiosité dure ≈ 3 semaines après le début de la toux. Au-delà de 3 semaines de toux, le patient n’est plus contagieux et l’antibiothérapie n’a plus d’intérêt.",
    HCSP, saisie=unique("+3 semaines", "3 jours", "3 mois", "7 jours")))
C(Carte("coq-w-evic1", "163-07", "prises-en-charge", "Éviction", "single", 6,
    "Coqueluche traitée par azithromycine : durée d’éviction de la collectivité ?",
    ["3 jours de traitement"],
    ["Retour", "Contagiosité", "Antibiotique"],
    "Durée",
    "Éviction de la collectivité (crèche, école, travail) jusqu’à 3 jours d’azithromycine (5 jours pour la clarithromycine), ou 3 semaines après le début de la toux en l’absence de traitement.",
    HCSP, saisie=unique("+3 jours de traitement", "1 mois", "Pas d’éviction", "Fin de la toux")))
C(Carte("coq-w-evic2", "163-07", "prises-en-charge", "Éviction", "single", 6,
    "Nourrisson non vacciné exposé à la coqueluche : antibioprophylaxie si contact depuis ?",
    ["< 21 jours"],
    ["Contact", "Macrolide", "Vaccination"],
    "Délai",
    "Contacts proches (famille, même lieu de vie) et contacts à risque (nourrissons, femmes enceintes, immunodéprimés) : antibioprophylaxie par macrolide si le dernier contact date de moins de 21 jours chez le nourrisson de moins de 11 mois peu ou pas vacciné, de moins de 14 jours dans les autres cas (HAS 2024), sauf vaccination récente (< 5 ans) ; mise à jour vaccinale.",
    HCSP, saisie=unique("+< 21 jours", "< 2 jours", "< 6 mois", "Sans condition de délai depuis le contact")))
C(Carte("coq-w-vacc", "163-09", "sante-publique", "Recommandations vaccinales", "single", 6,
    "Coqueluche : stratégie actuelle pour protéger le jeune nourrisson ?",
    ["Vaccination de la femme enceinte"],
    ["Anticorps maternels", "20 à 36 SA", "Chaque grossesse"],
    "Protection passive",
    "Depuis 2022, vaccination recommandée chez la femme enceinte à chaque grossesse (dès 20 SA, idéalement 20-36 SA) : passage transplacentaire des anticorps qui protègent le nourrisson avant ses propres vaccins (2, 4, 11 mois). Cocooning si non vaccinée pendant la grossesse.",
    HAS, saisie=unique("+Vaccination de la femme enceinte", "Vaccination à la naissance", "Antibioprophylaxie du nourrisson", "Éviction des collectivités jusqu’à un an")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("coq-x-ph1", "163-03", "signes", "Coqueluche typique", "match", 5,
    "Associe chaque phase de la coqueluche à sa durée.",
    ["Incubation : 7 à 10 jours"],
    ["Durée", "Contagiosité", "Toux"],
    "Chronologie",
    "Coqueluche typique : incubation de 7 à 10 jours ; phase catarrhale de 1 à 2 semaines (toux banale, très contagieuse) ; phase des quintes de 2 à 4 semaines avec reprise inspiratoire en chant du coq, examen normal entre les quintes ; convalescence de plusieurs semaines avec toux résiduelle.",
    HCSP, saisie=appariement(("Incubation", "7 à 10 jours"), ("Phase catarrhale", "1 à 2 semaines"), ("Convalescence", "Plusieurs semaines"))))
C(Carte("coq-x-ph2", "163-03", "signes", "Coqueluche typique", "truefalse", 5,
    "Coqueluche : vrai ou faux ?",
    ["Vrai"],
    ["Contagion", "Examen", "Entourage"],
    "Sémiologie",
    "La phase catarrhale (toux banale) est la plus contagieuse ; pendant la phase des quintes, l’examen est normal entre les quintes ; la notion d’entourage tousseur oriente. Le diagnostic est évoqué devant tout contact avec un cas.",
    HCSP, saisie=vrai_faux("V La phase catarrhale est très contagieuse | La phase catarrhale n’est pas contagieuse",
                         "V L’examen est normal entre les quintes | L’examen montre des crépitants entre les quintes",
                         "V Un entourage tousseur oriente le diagnostic | Un entourage tousseur écarte le diagnostic")))
C(Carte("coq-x-ma1", "163-03", "complications", "Coqueluche maligne", "multi", 5,
    "Coqueluche maligne du jeune nourrisson : éléments caractéristiques ?",
    ["Hyperlymphocytose majeure", "Hypertension artérielle pulmonaire", "Défaillance multiviscérale", "Mortalité élevée"],
    ["Leucocytes", "Poumon", "Réanimation"],
    "Forme grave",
    "Coqueluche maligne du jeune nourrisson non vacciné : détresse respiratoire, hyperlymphocytose majeure (leucostase), hypertension artérielle pulmonaire, défaillance multiviscérale ; mortalité élevée malgré la réanimation.",
    HCSP, saisie=multiple("+Hyperlymphocytose majeure", "Hypotension pulmonaire", "+Défaillance multiviscérale", "+Mortalité élevée", "Éruption maculopapuleuse", "Polyglobulie")))
C(Carte("coq-x-ad1", "163-03", "signes", "Coqueluche de l’adulte", "single", 5,
    "Coqueluche de l’adulte vacciné dans l’enfance : présentation habituelle ?",
    ["Toux prolongée banale"],
    ["Atypique", "Durée", "Nuit"],
    "Forme atténuée",
    "Chez l’adulte et l’adolescent (immunité vaccinale perdue), la coqueluche se présente souvent comme une toux prolongée banale ou quinteuse, nocturne, sans fièvre ; ils sont la principale source de contamination des nourrissons.",
    HCSP, saisie=unique("+Toux prolongée banale", "Fièvre élevée isolée", "Dyspnée aiguë", "Éruption fébrile")))
C(Carte("coq-x-nn1", "163-03", "signes", "Coqueluche du nourrisson", "multi", 5,
    "Coqueluche du jeune nourrisson : signes d’alerte ?",
    ["Apnées", "Cyanose", "Bradycardie", "Difficultés alimentaires"],
    ["Respiration", "Cœur", "Biberons"],
    "Forme du nourrisson",
    "Chez le jeune nourrisson, la coqueluche donne des quintes asphyxiantes, souvent sans chant du coq, des apnées, une cyanose, des bradycardies et des difficultés alimentaires : hospitalisation.",
    HCSP, saisie=multiple("+Apnées", "+Cyanose", "+Bradycardie", "Hyperphagie", "Fièvre élevée", "Éruption cutanée")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("coq-y-ev1", "163-07", "sante-publique", "Éviction dans la coqueluche", "truefalse", 4,
    "Éviction et coqueluche : vrai ou faux ?",
    ["Vrai"],
    ["Toux", "Contacts", "Traitement"],
    "Collectivité",
    "Le malade est écarté de la collectivité pendant 3 à 5 jours de traitement selon le macrolide, ou 3 semaines après le début de la toux en l’absence de traitement. Les contacts asymptomatiques ne sont pas évincés de la collectivité.",
    HCSP, saisie=vrai_faux("V Les contacts asymptomatiques ne sont pas évincés | Les contacts asymptomatiques sont évincés 21 jours",
                         "V Sans traitement, l’éviction dure 3 semaines après le début de la toux | Sans traitement, l’éviction dure 3 jours",
                         "V Le malade traité est écarté quelques jours | Le malade traité continue d’aller en collectivité")))
C(Carte("coq-y-ev2", "163-07", "sante-publique", "Contacts prioritaires", "multi", 5,
    "Coqueluche : contacts relevant d’une antibioprophylaxie prioritaire ?",
    ["Contacts de la même chambre", "Femmes enceintes", "Personnes travaillant auprès de nourrissons", "Nourrissons non vaccinés"],
    ["Fragiles", "Proches", "Professionnels"],
    "Prophylaxie",
    "Antibioprophylaxie des contacts proches (même chambre, famille) et des personnes à risque ou en contact avec des personnes à risque (nourrissons, femmes enceintes, travail auprès de nourrissons), sauf vaccination récente, si exposition depuis moins de 21 jours chez le jeune nourrisson peu vacciné, moins de 14 jours sinon (HAS 2024).",
    HCSP, saisie=multiple("+Contacts de la même chambre", "Hommes de 70 ans", "+Personnes travaillant auprès de nourrissons", "+Nourrissons non vaccinés", "Voisins de palier sans contact", "Collègues vus il y a 2 mois")))
C(Carte("coq-y-ev3", "163-07", "sante-publique", "Durée de contagiosité", "single", 5,
    "Coqueluche non traitée : durée de contagiosité après le début de la toux ?",
    ["21 jours"],
    ["Toux", "Éviction", "Semaines"],
    "Contagion",
    "Sans traitement, le malade est contagieux pendant environ 21 jours après le début de la toux ; le traitement réduit la contagiosité à quelques jours.",
    HCSP, saisie=unique("+21 jours", "2 jours", "6 mois", "1 an")))
C(Carte("coq-y-df1", "163-04", "biologie", "Confirmation de la coqueluche", "truefalse", 5,
    "Confirmation biologique de la coqueluche : vrai ou faux ?",
    ["Vrai"],
    ["Délai", "Nez", "Semaines"],
    "PCR",
    "Confirmation de la coqueluche par PCR sur aspiration ou écouvillon nasopharyngé dans les 3 premières semaines de toux ; après, la PCR perd sa sensibilité. La PCR distingue aussi Bordetella parapertussis.",
    HCSP, saisie=vrai_faux("V La PCR est utile dans les 3 premières semaines | La PCR est utile après 3 mois",
                         "V Le prélèvement est nasopharyngé | Le prélèvement est une hémoculture",
                         "V Bordetella parapertussis donne un tableau proche | Bordetella parapertussis ne donne pas de toux")))
C(Carte("coq-y-df2", "163-04", "maladies", "Toux quinteuse : différentiels", "multi", 5,
    "Toux quinteuse prolongée : diagnostics différentiels ?",
    ["Corps étranger inhalé", "Reflux gastro-œsophagien", "Toux post-infectieuse", "Infection à Mycoplasma"],
    ["Inhalation", "Estomac", "Virus"],
    "Différentiels",
    "Diagnostics différentiels d’une toux quinteuse : corps étranger (rechercher un syndrome de pénétration, radiographie en inspiration-expiration), infections virales respiratoires, Mycoplasma, Chlamydia, toux post-infectieuse, asthme, reflux gastro-œsophagien, tuberculose.",
    CMIT, saisie=multiple("+Corps étranger inhalé", "+Reflux gastro-œsophagien", "Otite séreuse", "+Infection à Mycoplasma", "Otite externe", "Gastro-entérite virale")))
C(Carte("coq-y-df3", "163-04", "imagerie", "Corps étranger bronchique", "single", 5,
    "Suspicion de corps étranger bronchique chez l’enfant : radiographie adaptée ?",
    ["Inspiration et expiration"],
    ["Piégeage", "Air", "Bronche"],
    "Corps étranger",
    "Devant une toux quinteuse de l’enfant, rechercher un syndrome de pénétration ; radiographie en inspiration-expiration (piégeage expiratoire), fibroscopie au moindre doute.",
    CMIT, saisie=unique("+Inspiration et expiration", "Profil en décubitus", "Cliché des sinus", "Abdomen sans préparation")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("coq-u-sig1", "163-08", "sante-publique", "Signalement de la coqueluche", "single", 5,
    "Coqueluche : situation justifiant un signalement à l’ARS ?",
    ["≥ 2 cas en collectivité en 4 semaines"],
    ["Cas groupés", "ARS", "Délai"],
    "Signalement",
    "La coqueluche n’est pas à déclaration obligatoire, mais les cas groupés (au moins 2 cas liés dans une même collectivité en moins de 4 semaines) et les cas en collectivité à risque (maternité, service de pédiatrie) sont signalés à l’ARS, en lien avec le médecin de la collectivité.",
    HCSP, saisie=unique("+≥ 2 cas en collectivité en 4 semaines", "Un cas isolé chez un adulte vacciné", "Les décès hospitaliers par coqueluche", "Une toux de plus de 8 jours en famille")))
C(Carte("coq-u-sig2", "163-08", "sante-publique", "Coqueluche et collectivité", "truefalse", 5,
    "Signalement de la coqueluche : vrai ou faux ?",
    ["Cas groupés et collectivités à risque"],
    ["ARS", "Maternité", "Pédiatrie"],
    "Notification",
    "Sont signalés : les cas groupés (≥ 2 cas liés dans le temps) et tout cas en collectivité à risque (maternité, service de pédiatrie, crèche), en lien avec le médecin de la collectivité.",
    HCSP, saisie=vrai_faux("V Un cas en maternité doit être signalé | Un cas en maternité ne concerne pas l’ARS",
                           "V Le médecin de la collectivité est associé | Le médecin de la collectivité n’est pas prévenu",
                           "V Deux cas liés dans le temps constituent des cas groupés | Il faut dix cas pour parler de cas groupés")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("coq-h-vac1", "163-09", "medicaments", "Coqueluche : rappel adulte", "truefalse", 5,
    "Vaccination contre la coqueluche : vrai ou faux ?",
    ["Rappel à 25 ans"],
    ["Calendrier", "Rappels"],
    "Calendrier",
    "Primovaccination à 2 et 4 mois, rappel à 11 mois, puis 6 ans, 11-13 ans et 25 ans. Depuis le calendrier 2026, les rappels de 45 et 65 ans, puis tous les 10 ans, contiennent aussi la coqueluche (auparavant, dTP seul). Femme enceinte : à chaque grossesse, de préférence entre 20 et 36 SA (passage transplacentaire des anticorps).",
    HCSP, saisie=vrai_faux("V La femme enceinte est vaccinée à chaque grossesse | La femme enceinte est vaccinée lors de sa première grossesse",
                          "V Le rappel de 45 ans contient la coqueluche | Le rappel de 45 ans se fait sans la coqueluche",
                          "F La vaccination maternelle se fait au premier trimestre | La vaccination maternelle se fait entre 20 et 36 SA")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("coq-g-atb1", "163-06", "medicaments", "Coqueluche : contre-indication macrolides", "single", 6,
    "Coqueluche, contre-indication aux macrolides : alternative ?",
    ["Cotrimoxazole"],
    ["Sulfamide", "Allergie"],
    "Alternative",
    "Coqueluche : azithromycine 3 jours (ou clarithromycine 7 jours) si toux < 21 jours ; alternative : cotrimoxazole 14 jours ; l’antibiotique réduit la contagiosité sans raccourcir la toux ; éviction 3 jours après le début.",
    HCSP, saisie=unique("+Cotrimoxazole", "Amoxicilline", "Fosfomycine", "Doxycycline")))
C(Carte("coq-g-epi1", "163-01", "germes", "Coqueluche : transmission", "single", 5,
    "Coqueluche : mode de transmission ?",
    ["Aérienne par gouttelettes"],
    ["Toux", "Proximité"],
    "Transmission",
    "Coqueluche (Bordetella pertussis) : maladie humaine, transmission aérienne par gouttelettes, très contagieuse (80 % des contacts non immuns), contagiosité maximale en phase catarrhale ; adolescents et adultes contaminent les nourrissons.",
    HCSP, saisie=unique("+Aérienne par gouttelettes", "Contact animal", "Eau de boisson souillée", "Piqûre d’arthropode")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("coq-r-cpl1", "163-10", "complications", "Coqueluche : complications", "multiple", 5,
    "Nourrisson coquelucheux : surveillance des complications ?",
    ["Désaturations lors des quintes", "Apnées", "Bradycardies", "Pneumopathie de surinfection"],
    ["Toux", "Hospitalisation"],
    "Surveillance",
    "Surveiller désaturations lors des quintes, apnées, bradycardies (monitorage), alimentation (sonde si besoin), signes de pneumopathie de surinfection (radiographie thoracique en cas de fièvre), coqueluche maligne (hyperleucocytose) ; complications mécaniques de la toux : hémorragies sous-conjonctivales, hernies.",
    HCSP, saisie=multiple("+Désaturations lors des quintes", "+Apnées", "+Bradycardies", "+Pneumopathie de surinfection", "Hypertension artérielle", "Polyurie")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("coq-t-dia1", "163-05", "biologie", "Diagnostic de la coqueluche", "match", 4,
    "Coqueluche : examen selon la durée de toux ?",
    ["Appariement"],
    ["Délai", "Nasopharynx"],
    "Microbiologie",
    "PCR sur aspiration ou écouvillonnage nasopharyngé : examen de référence si la toux évolue depuis moins de 3 semaines ; culture dans les 2 premières semaines. Au-delà : diagnostic sur un cas secondaire. La sérologie n’est plus recommandée ni remboursée (réponse tardive, interprétation impossible après vaccination).",
    HCSP, saisie=appariement(("Toux < 3 semaines", "PCR nasopharyngée"), ("Toux > 3 semaines", "PCR chez un contact"), ("Sérologie", "Non recommandée"))))

# --- couverture 2026-12 (vague 25) ---
C(Carte("coq-q2-epi1", "163-01", "germes", "Coqueluche : transmission", "truefalse", 3,
    "Coqueluche : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Toux", "Contagion"],
    "Épidémiologie",
    "Transmission aérienne, taux d’attaque de 80 % chez les contacts non immuns. Contagiosité maximale pendant la phase catarrhale et les premières semaines de toux ; une antibiothérapie adaptée (macrolide) la réduit à quelques jours. Adolescents et adultes contaminent les nourrissons non encore protégés ; épidémie importante en 2024.",
    HCSP, saisie=vrai_faux("V Contagiosité maximale en phase catarrhale | Contagiosité maximale en convalescence", "V Macrolide : contagion réduite à quelques jours | Macrolide sans effet sur la contagion", "V Adultes : source pour les nourrissons | Adultes : immunisés à vie")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("coq-x2-cpl1", "163-10", "complications", "Complications de la coqueluche", "multiple", 2,
    "Complications de la coqueluche de l’adulte ?",
    ["Fracture de côte", "Hémorragie sous-conjonctivale", "Pneumonie de surinfection"],
    ["Toux", "Bordetella"],
    "Complications",
    "Complications : surinfection pulmonaire (radiographie thoracique en cas de fièvre), complications mécaniques de la toux (fractures de côtes, hernies, incontinence urinaire, hémorragies sous-conjonctivales, pneumothorax), retentissement professionnel. Nourrisson : apnées, quintes asphyxiantes, alimentation par sonde si besoin.",
    HCSP, saisie=multiple("+Fracture de côte", "+Hémorragie sous-conjonctivale", "+Pneumonie de surinfection", "Arthrite réactionnelle", "Insuffisance rénale aiguë")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("coq-a3-evic1", "163-06", "sante-publique", "Coqueluche : éviction", "unique", 2,
    "Coqueluche traitée par azithromycine : durée d’éviction de la collectivité ?",
    ["3 jours après le début"],
    ["Toux", "Collectivité"],
    "Éviction",
    "Coqueluche : azithromycine 3 jours (clarithromycine 7 jours, cotrimoxazole si contre-indication) si toux < 21 jours ; éviction de la collectivité jusqu’à 3 jours après le début de l’azithromycine (5 jours pour la clarithromycine) ; antibioprophylaxie des contacts à risque (nourrissons, femme enceinte en fin de grossesse) sauf s’ils sont à jour de leur vaccination depuis moins de 5 ans.",
    HCSP, saisie=unique("+3 jours après le début", "21 jours après le début", "Jusqu’à la fin de la toux", "Une semaine après la fin")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("coq-r3-dis1", "163-06", "prises-en-charge", "Coqueluche : contacts dispensés", "unique", 2,
    "Coqueluche : contacts proches dispensés d’antibioprophylaxie ?",
    ["Vaccinés depuis moins de 5 ans"],
    ["Toux", "Contacts"],
    "Prophylaxie",
    "Antibioprophylaxie de la coqueluche (macrolide, comme le traitement de première intention) pour les contacts proches et les contacts à risque en collectivité (nourrissons, femme enceinte en fin de grossesse, immunodéprimés), sauf s’ils sont à jour de leur vaccination depuis moins de 5 ans ; mise à jour vaccinale des contacts.",
    HCSP, saisie=unique("+Vaccinés depuis moins de 5 ans", "Femmes enceintes en fin de grossesse", "Nourrissons", "Personnes âgées")))
C(Carte("coq-r3-ars1", "163-08", "sante-publique", "Coqueluche : rôle de l’ARS", "unique", 2,
    "Cas groupés de coqueluche signalés : rôle de l’ARS ?",
    ["Organiser l’enquête autour des cas"],
    ["Signalement", "Collectivité"],
    "ARS",
    "La coqueluche n’est pas à déclaration obligatoire, mais les cas groupés (au moins 2 cas) et les cas en collectivité ou en service de pédiatrie et maternité sont signalés à l’ARS, qui organise l’enquête, l’antibioprophylaxie des contacts et la mise à jour vaccinale.",
    HCSP, saisie=unique("+Organiser l’enquête autour des cas", "Prescrire le traitement des malades", "Fermer l’établissement d’office", "Aucun rôle")))
C(Carte("coq-r3-pcr1", "163-03", "biologie", "Coqueluche : diagnostic en début de toux", "unique", 2,
    "Coqueluche avec toux depuis moins de 3 semaines : examen diagnostique ?",
    ["PCR nasopharyngée"],
    ["Toux", "Bordetella"],
    "PCR",
    "Diagnostic de la coqueluche : PCR sur écouvillon ou aspiration nasopharyngée si la toux dure depuis moins de 3 semaines (la sérologie n’est plus recommandée) ; quintes avec reprise inspiratoire en chant du coq ; la coqueluche maligne touche le nourrisson de moins de 3 mois non vacciné (hospitalisation systématique avant 3 mois) ; les adultes et adolescents sont la principale source de contamination des nourrissons.",
    HCSP, saisie=unique("+PCR nasopharyngée", "Sérologie pertussis à 3 semaines de toux", "Radiographie thoracique", "Hémocultures")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("coq-t3-pcr1", "163-04", "biologie", "Coqueluche : prélèvement", "unique", 2,
    "Suspicion de coqueluche : prélèvement pour la PCR ?",
    ["Nasopharyngé"],
    ["Toux", "PCR"],
    "Prélèvement",
    "Confirmation de la coqueluche par PCR sur aspiration ou écouvillonnage nasopharyngé (dans les 3 premières semaines de toux), culture moins sensible, sérologie non recommandée ; diagnostics différentiels d’une coqueluche : virus, mycoplasme, corps étranger (rechercher un syndrome de pénétration, fibroscopie au moindre doute), asthme, mucoviscidose.",
    HCSP, saisie=unique("+Nasopharyngé", "Hémocultures répétées sur 48 heures", "ECBU", "Crachats sur 3 jours")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("coq-u3-tox1", "163-02", "mecanismes", "Coqueluche : rôle des toxines", "unique", 2,
    "Coqueluche : pourquoi la toux persiste-t-elle après l’antibiothérapie ?",
    ["Lésions épithéliales induites par les toxines"],
    ["Toxine", "Toux"],
    "Mécanisme",
    "Bordetella pertussis : bactérie strictement respiratoire (pas de bactériémie), adhésion à l’épithélium cilié et toxines (toxine pertussique : hyperlymphocytose, cytotoxine trachéale : destruction ciliaire) ; la toux persiste après élimination de la bactérie par lésions épithéliales ; l’antibiotique sert surtout à réduire la contagiosité.",
    HCSP, saisie=unique("+Lésions épithéliales induites par les toxines", "Bactérie toujours présente", "Résistance aux macrolides", "Bactériémie persistante malgré le traitement antibiotique")))

# --- questions nouvelles v69 ---
C(Carte("v69-163-01", "163-09", "medicaments", "Nature du vaccin coquelucheux", "unique", 5,
    "Vaccin contre la coqueluche en France : quel type ?",
    ["Acellulaire"],
    ["Antigènes purifiés", "Combiné au dTP"],
    "Mieux toléré que l’ancien",
    "Le vaccin actuel contient des protéines purifiées (anatoxine pertussique…). Il est mieux toléré que l’ancien vaccin entier, mais protège moins longtemps.",
    ("HAS · Recommandation vaccinale contre la coqueluche chez la femme enceinte, 2022", "https://www.has-sante.fr"), saisie=unique("+Acellulaire", "Vivant atténué", "À ARN messager", "Polyosidique nu")))
C(Carte("v69-163-02", "163-09", "medicaments", "Rappel de l’adulte", "unique", 4,
    "Rappel de 25 ans : quel vaccin protège aussi de la coqueluche ?",
    ["dTcaP"],
    ["Doses réduites", "Majuscules et minuscules"],
    "Valence « ca »",
    "Le dTcaP (diphtérie, tétanos, coqueluche acellulaire, polio) est le rappel de 25 ans, puis de 45 et 65 ans depuis le calendrier 2026 : il n’existe plus de rappel sans valence coqueluche.",
    ("HAS · Recommandation vaccinale contre la coqueluche chez la femme enceinte, 2022", "https://www.has-sante.fr"), saisie=unique("+dTcaP", "dTP", "ROR", "BCG")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-163-01", "163-04", "maladies", "Coqueluche", "unique", 5,
    "Nourrisson, toux en quintes, sibilants, hiver : diagnostic plutôt que coqueluche ?",
    ["Bronchiolite"],
    ["VRS", "Râles diffus"],
    "Repère",
    "La bronchiolite associe sibilants et crépitants ; la coqueluche a une auscultation normale entre les quintes.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales", "https://www.infectiologie.com"), saisie=unique("+Bronchiolite", "Asthme de l’adulte", "Pneumothorax", "Rougeole")))
C(Carte("v70-163-02", "163-04", "signes", "Coqueluche", "unique", 5,
    "Auscultation entre les quintes de coqueluche ?",
    ["Normale"],
    ["Toux nocturne", "Contraste"],
    "Sémiologie",
    "Le contraste entre quintes violentes et auscultation normale oriente.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales", "https://www.infectiologie.com"), saisie=unique("+Normale", "Sibilants", "Crépitants", "Souffle tubaire")))
C(Carte("v70-163-03", "163-06", "medicaments", "Coqueluche", "unique", 5,
    "But de l’antibiotique dans la coqueluche ?",
    ["Réduire la contagion"],
    ["Peu d’effet sur la toux", "Entourage"],
    "Antibiothérapie",
    "Après la phase catarrhale, l’antibiotique ne raccourcit pas la toux mais stoppe la transmission.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Réduire la contagion", "Arrêter les quintes", "Éviter les sibilants", "Stimuler l’immunité")))
C(Carte("v70-163-04", "163-06", "medicaments", "Coqueluche", "unique", 5,
    "Antitussif dans la coqueluche du nourrisson ?",
    ["Contre-indiqué"],
    ["Encombrement", "Inefficace"],
    "Traitement",
    "Antitussifs, fluidifiants et corticoïdes sont inutiles ou dangereux.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Contre-indiqué", "Codéine le soir", "Recommandé la nuit", "En sirop faible dose")))
C(Carte("v70-163-05", "163-07", "sante-publique", "Coqueluche", "unique", 5,
    "Coqueluche : quels contacts reçoivent un antibiotique ?",
    ["Proches non protégés"],
    ["Dernier rappel > 5 ans", "Mêmes schémas"],
    "Antibiothérapie",
    "Contacts proches non à jour (dernière dose > 5 ans), et personnes à risque en contact occasionnel.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Proches non protégés", "Toute la ville", "Les vaccinés récents", "Aucun")))
C(Carte("v70-163-06", "163-07", "sante-publique", "Coqueluche", "unique", 5,
    "Personne à risque de coqueluche grave, contact occasionnel : exemple ?",
    ["Femme enceinte au 3e trimestre"],
    ["Nourrisson à venir", "BPCO, asthme aussi"],
    "Santé publique",
    "Nourrisson non vacciné, femme enceinte, insuffisant respiratoire, immunodéprimé : prophylaxie large.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Femme enceinte au 3e trimestre", "Adulte sain", "Adolescent vacciné", "Sportif")))
C(Carte("v70-163-07", "163-07", "sante-publique", "Coqueluche", "unique", 5,
    "Soignant atteint de coqueluche : reprise du travail ?",
    ["Après 3 jours d’azithromycine"],
    ["Contagion", "Masque"],
    "Délai",
    "Éviction 3 jours si azithromycine, 5 jours avec un autre macrolide.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Après 3 jours d’azithromycine", "Immédiatement", "Après 21 jours malgré traitement", "Quand la toux cesse")))
C(Carte("v70-163-08", "163-07", "sante-publique", "Coqueluche", "unique", 5,
    "Éviction d’un coquelucheux sous clarithromycine ?",
    ["5 jours"],
    ["3 jours si azithromycine", "Traitement de 7 jours"],
    "Durée",
    "La contagiosité cesse après 5 jours de traitement efficace (3 pour l’azithromycine).",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+5 jours", "2 heures", "10 jours", "21 jours")))
C(Carte("v70-163-09", "163-08", "sante-publique", "Coqueluche", "unique", 5,
    "Cas groupés de coqueluche : définition ?",
    ["2 cas liés"],
    ["4 semaines", "Même collectivité"],
    "Seuil",
    "Au moins 2 cas dans un même lieu et une même période : signalement.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+2 cas liés", "10 cas", "3 familles", "1 cas")))
C(Carte("v70-163-10", "163-08", "sante-publique", "Coqueluche", "unique", 5,
    "Coqueluche contractée à la maternité : à qui la signaler en interne ?",
    ["Équipe d’hygiène"],
    ["Infection nosocomiale", "ARS ensuite"],
    "Acteur",
    "Un cas nosocomial est signalé à l’équipe opérationnelle d’hygiène, puis via e-SIN.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Équipe d’hygiène", "Comptabilité", "Pharmacie de ville", "Assurance")))
C(Carte("v70-163-11", "163-08", "sante-publique", "Coqueluche", "unique", 5,
    "Surveillance de la coqueluche en France : qui recense les cas du nourrisson ?",
    ["Renacoq"],
    ["Moins de 6 mois", "Santé publique France"],
    "Acteur",
    "Renacoq suit les coqueluches hospitalisées du nourrisson ; pas de déclaration obligatoire du cas isolé.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Renacoq", "Sentinelles", "Francim", "Vigipol")))
C(Carte("v70-163-12", "163-08", "sante-publique", "Coqueluche", "unique", 5,
    "Médecin de crèche, deux coqueluches : que faire avant le résultat de l’ARS ?",
    ["Informer les familles"],
    ["Repérer les tousseurs", "Affichage"],
    "Santé publique",
    "Informer, repérer les tousseurs, vérifier les vaccins, prophylaxie des contacts.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Informer les familles", "Fermer un an", "Rien dire", "Vacciner le jour même tous")))
C(Carte("v70-163-13", "163-09", "sante-publique", "Coqueluche", "unique", 5,
    "Immunité vaccinale contre la coqueluche : durée ?",
    ["5 à 10 ans"],
    ["Rappels nécessaires", "Maladie non immunisante à vie"],
    "Repère",
    "Ni la maladie ni le vaccin ne protègent définitivement : rappels à 6, 11-13, 25, 45 et 65 ans (calendrier 2026).",
    ("HAS · Recommandation vaccinale contre la coqueluche chez la femme enceinte, 2022", "https://www.has-sante.fr"), saisie=unique("+5 à 10 ans", "20 à 25 ans", "6 mois", "3 mois")))
C(Carte("v70-163-14", "163-09", "sante-publique", "Coqueluche", "unique", 5,
    "Adulte de 50 ans, futur grand-père, dernier vaccin à 25 ans : conseil ?",
    ["Rappel dTcaP"],
    ["Entourage du nouveau-né", "Plus de 5 ans"],
    "Vaccination",
    "Cocooning si la mère n’a pas été vaccinée pendant la grossesse : rappel si la dernière dose date de plus de 5 ans (calendrier 2026). Le rappel de 45 ans manque aussi.",
    ("HAS · Recommandation vaccinale contre la coqueluche chez la femme enceinte, 2022", "https://www.has-sante.fr"), saisie=unique("+Rappel dTcaP", "Rien", "Vaccin entier", "Sérologie")))
C(Carte("v70-163-15", "163-09", "sante-publique", "Coqueluche", "unique", 5,
    "Soignant en maternité : coqueluche à revacciner à quel rythme ?",
    ["Avec les rappels DTP"],
    ["25, 45, 65 ans", "Vaccin combiné"],
    "Santé publique",
    "La coqueluche est ajoutée aux rappels à âge fixe des professionnels ; depuis le calendrier 2026, à ceux de tous les adultes.",
    ("HAS · Recommandation vaccinale contre la coqueluche chez la femme enceinte, 2022", "https://www.has-sante.fr"), saisie=unique("+Avec les rappels DTP", "Chaque mois", "Chaque automne", "Jamais")))
C(Carte("v70-163-16", "163-09", "sante-publique", "Coqueluche", "unique", 5,
    "Rappel coquelucheux de l’enfant : à quels âges ?",
    ["6 et 11-13 ans"],
    ["DTCaP puis dTcaP", "École"],
    "Repère",
    "Rappels à 6 ans (DTCaP) puis 11-13 ans (dTcaP), puis à l’âge adulte (25, 45, 65 ans).",
    ("HAS · Recommandation vaccinale contre la coqueluche chez la femme enceinte, 2022", "https://www.has-sante.fr"), saisie=unique("+6 et 11-13 ans", "2 et 4 ans", "9 et 18 ans", "3 et 15 ans")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-163-17", "163-06", "prises-en-charge", "Coqueluche", "unique", 4,
    "Nourrisson de moins de 3 mois atteint de coqueluche : où le soigner ?",
    ["À l’hôpital, sous monitorage"],
    ["Apnées, bradycardies", "Quintes asphyxiantes"],
    "Prise en charge",
    "Hospitalisation systématique avant 3 mois, surveillance cardiorespiratoire.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+À l’hôpital, sous monitorage", "À domicile, avec oxygène", "En crèche, isolé", "Au cabinet, chaque jour")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-163-18", "163-01", "seuils", "Coqueluche", "unique", 4,
    "Coqueluche : durée d’incubation habituelle ?",
    ["≈ 10 jours"],
    ["7 à 21 jours", "Phase silencieuse"],
    "Repère",
    "Après l’incubation, la phase catarrhale est la plus contagieuse.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+≈ 10 jours", "≈ 24 heures", "≈ 1 mois", "≈ 2 jours")))
C(Carte("v70-163-19", "163-03", "biologie", "Coqueluche", "unique", 4,
    "Nourrisson coquelucheux : quelle anomalie de la numération est évocatrice ?",
    ["Hyperlymphocytose"],
    ["Toxine pertussique", "Signe de gravité si majeure"],
    "Biologie",
    "Au-delà de 30 à 50 G/L, elle annonce une forme maligne avec HTAP.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Hyperlymphocytose", "Neutropénie", "Éosinophilie", "Anémie")))
C(Carte("v70-163-20", "163-03", "signes", "Coqueluche", "unique", 3,
    "« Chant du coq » de la coqueluche : à quel moment de la quinte ?",
    ["Reprise inspiratoire"],
    ["Bruit aigu", "Secousses expiratoires"],
    "Sémiologie",
    "Il manque souvent chez le nourrisson et l’adulte vacciné.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Reprise inspiratoire", "Fin d’expiration", "Pendant l’apnée", "Avant la toux")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-163-21", "163-05", "imagerie", "Coqueluche", "unique", 6,
    "Toux de deux semaines, coqueluche suspectée : quel test biologique ?",
    ["PCR"],
    ["Sécrétions nasales", "Avant trois semaines"],
    "Exploration",
    "La culture est surtout réservée aux centres de référence.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+PCR", "Sérologie", "IGRA", "Coproculture")))
C(Carte("v70-163-22", "163-06", "medicaments", "Coqueluche", "unique", 7,
    "Coqueluche du nourrisson de 1 mois : quel macrolide préférer ?",
    ["Azithromycine"],
    ["Sténose du pylore", "Bonne tolérance"],
    "Traitement",
    "L’érythromycine expose à la sténose hypertrophique.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Azithromycine", "Érythromycine", "Josamycine", "Spiramycine")))
C(Carte("v70-163-23", "163-06", "complications", "Coqueluche", "unique", 7,
    "Nourrisson coquelucheux : quelle complication cardiaque de la forme maligne ?",
    ["HTAP"],
    ["Tachycardie extrême", "Exsanguinotransfusion ou ECMO"],
    "Repère",
    "Amas de leucocytes dans les capillaires pulmonaires.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+HTAP", "Endocardite", "Péricardite", "Bloc de branche")))
C(Carte("v70-163-24", "163-06", "signes", "Coqueluche", "unique", 7,
    "Coqueluche : comment appelle-t-on la phase initiale de rhume ?",
    ["Catarrhale"],
    ["Contagiosité maximale", "Une à deux semaines"],
    "Sémiologie",
    "Les quintes viennent ensuite, pendant quatre à six semaines.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Catarrhale", "Paroxystique", "Convalescente", "Sèche")))
C(Carte("v70-163-25", "163-07", "sante-publique", "Coqueluche", "unique", 6,
    "Coqueluche : combien de personnes un malade contamine-t-il en moyenne ?",
    ["≈ 15"],
    ["Gouttelettes", "R0 proche de la rougeole"],
    "Santé publique",
    "Dans une famille non immune, l’attaque atteint 80 à 90 %.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+≈ 15", "≈ 1", "≈ 3", "≈ 100")))
C(Carte("v70-163-26", "163-07", "sante-publique", "Coqueluche", "unique", 7,
    "Contact à risque de coqueluche : dans quel délai donner l’antibiotique ?",
    ["Moins de 21 jours"],
    ["Après le dernier contact", "Azithromycine"],
    "Échéance",
    "Au-delà, la prophylaxie n’a plus d’intérêt.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Moins de 21 jours", "Moins de 60 jours", "Moins de 3 mois", "Moins de 1 an")))
C(Carte("v70-163-27", "163-08", "sante-publique", "Coqueluche", "unique", 7,
    "Coqueluche nosocomiale : dès combien de cas signaler ?",
    ["1"],
    ["Hôpital", "Équipe opérationnelle d’hygiène"],
    "Nombre",
    "En communauté, le signalement commence à deux cas liés.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+1", "2", "5", "10")))
C(Carte("v70-163-28", "163-09", "seuils", "Coqueluche", "unique", 6,
    "Vaccin de la femme enceinte : quand son bébé est-il protégé ?",
    ["Dès la naissance"],
    ["Anticorps par le placenta", "Avant ses propres doses"],
    "Vaccination",
    "Vaccination idéalement entre 20 et 36 SA.",
    ("HAS · Recommandation vaccinale contre la coqueluche chez la femme enceinte, 2022", "https://www.has-sante.fr"), saisie=unique("+Dès la naissance", "À 2 mois", "À 6 mois", "À 1 an")))
C(Carte("v70-163-29", "163-09", "sante-publique", "Coqueluche", "unique", 6,
    "Mère non vaccinée contre la coqueluche pendant la grossesse : que faire ?",
    ["Vacciner avant la sortie"],
    ["Maternité", "Entourage aussi"],
    "Santé publique",
    "Père et fratrie sont vaccinés en même temps.",
    ("HAS · Recommandation vaccinale contre la coqueluche chez la femme enceinte, 2022", "https://www.has-sante.fr"), saisie=unique("+Vacciner avant la sortie", "Donner des immunoglobulines", "Vacciner le bébé à J1", "Interdire l’allaitement")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-163-30", "163-02", "mecanismes", "Coqueluche", "unique", 7,
    "Coqueluche : qu’est-ce qui provoque l’hyperlymphocytose ?",
    ["Toxine pertussique"],
    ["Lymphocytes bloqués dans le sang", "Nourrisson"],
    "Mécanisme",
    "Une hyperlymphocytose majeure annonce une forme maligne.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales", "https://www.infectiologie.com"), saisie=unique("+Toxine pertussique", "Hémagglutinine filamenteuse", "Pertactine", "Lipide A")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-163-31", "163-03", "signes", "Coqueluche", "unique", 7,
    "Coqueluche du nourrisson : quel signe remplace souvent la quinte ?",
    ["Apnée"],
    ["Moins de 3 mois", "Cyanose puis bradycardie"],
    "Sémiologie",
    "Hospitaliser sous monitorage.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Apnée", "Aphonie", "Stridor", "Sibilants")))
C(Carte("v70-163-32", "163-04", "maladies", "Coqueluche", "unique", 7,
    "Toux chronique sèche de l’adulte, sans quinte ni reprise : quel médicament accuser ?",
    ["Inhibiteur de l’enzyme de conversion"],
    ["Femme plus souvent", "Cède en un mois"],
    "Diagnostic",
    "Remplacer par un sartan.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales", "https://www.infectiologie.com"), saisie=unique("+Inhibiteur de l’enzyme de conversion", "Diurétique thiazidique", "Metformine", "Paracétamol")))
C(Carte("v70-163-33", "163-04", "biologie", "Coqueluche", "unique", 7,
    "Coqueluche du nourrisson : quelle cellule sanguine s’élève ?",
    ["Lymphocyte"],
    ["Plus de 20 G/L parfois", "Toxine pertussique"],
    "Biologie",
    "Une hyperleucocytose majeure annonce la forme maligne.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales", "https://www.infectiologie.com"), saisie=unique("+Lymphocyte", "Éosinophile", "Neutrophile", "Blaste")))
C(Carte("v70-163-34", "163-05", "biologie", "Coqueluche", "unique", 6,
    "Coqueluche prouvée chez un proche, le conjoint tousse : quel examen avant de traiter ?",
    ["Aucun"],
    ["Cas index à PCR positive", "Traiter d’emblée"],
    "Principe",
    "Trois contaminations successives rendent la confirmation inutile.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Aucun", "PCR nasopharyngée", "Sérologie", "Antigénurie")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-163-35", "163-08", "sante-publique", "Coqueluche", "unique", 7,
    "Isolement de Bordetella pertussis par une ville : à quel laboratoire envoyer la souche ?",
    ["Centre national de référence"],
    ["Surveillance des résistances", "Institut Pasteur"],
    "Santé publique",
    "Souches invasives ou macrolide-résistantes.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Centre national de référence", "Laboratoire de police", "Agence du médicament", "Pharmacie centrale")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-163-36", "163-01", "sante-publique", "Coqueluche", "unique", 7,
    "Coqueluche : combien de temps la maladie protège-t-elle ?",
    ["Quelques années"],
    ["Réinfections de l’adulte", "Rappels"],
    "Durée",
    "Vaccin acellulaire : cinq ans environ.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Quelques années", "Toute la vie", "Quelques jours", "Un mois")))
C(Carte("v70-163-37", "163-01", "mecanismes", "Coqueluche", "unique", 7,
    "Coqueluche : qui héberge naturellement la bactérie ?",
    ["L’homme seul"],
    ["Bordetella pertussis", "Aucun réservoir animal"],
    "Acteur",
    "Bactérie strictement humaine.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+L’homme seul", "Oiseaux", "Bovins", "Eaux stagnantes")))
C(Carte("v70-163-38", "163-04", "maladies", "Coqueluche", "unique", 7,
    "Toux coquelucheuse sans fièvre avec PCR négative : quel autre Bordetella ?",
    ["Parapertussis"],
    ["Tableau atténué", "Aucun vaccin efficace"],
    "Diagnostic",
    "Même traitement macrolide.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales", "https://www.infectiologie.com"), saisie=unique("+Parapertussis", "Bronchiseptica", "Avium", "Trematum")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-163-39", "163-10", "complications", "Coqueluche", "unique", 7,
    "Coqueluche maligne du nourrisson : quel signe cardiaque ?",
    ["Tachycardie, HTA pulmonaire"],
    ["Hyperlymphocytose majeure", "Réanimation"],
    "Complication",
    "Exsanguino-transfusion discutée.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales", "https://www.infectiologie.com"), saisie=unique("+Tachycardie, HTA pulmonaire", "Souffle aortique", "Extrasystoles bénignes", "Bloc complet")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-163-40", "163-06", "medicaments", "Coqueluche", "unique", 7,
    "Nourrisson sous macrolide avant 1 mois : quelle complication digestive craindre ?",
    ["Sténose du pylore"],
    ["Surtout érythromycine", "Vomissements en jet"],
    "Traitement",
    "L’azithromycine reste préférée à cet âge.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Sténose du pylore", "Invagination iléo-colique", "Atrésie des voies biliaires", "Volvulus du grêle")))
C(Carte("v70-163-41", "163-07", "prises-en-charge", "Coqueluche", "unique", 6,
    "Nourrisson hospitalisé pour coqueluche : quelles précautions complémentaires ?",
    ["Gouttelettes"],
    ["Masque chirurgical", "Transmission interhumaine directe"],
    "Prise en charge",
    "Chambre individuelle.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Gouttelettes", "Chambre plombée", "Contact", "Protecteur")))
C(Carte("v70-163-42", "163-08", "sante-publique", "Coqueluche", "unique", 7,
    "Coqueluche : en quel lieu le réseau de surveillance recrute-t-il ses cas ?",
    ["Hôpital pédiatrique"],
    ["Réseau Renacoq", "Nourrissons surtout"],
    "Santé publique",
    "Les cas les plus graves ont moins de 6 mois.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Hôpital pédiatrique", "Pharmacies", "Écoles primaires", "Maisons de retraite")))
C(Carte("v70-163-43", "163-09", "mecanismes", "Coqueluche", "unique", 7,
    "Pourquoi avoir eu la coqueluche ne dispense-t-il pas de vaccin ?",
    ["L’immunité naturelle s’épuise"],
    ["Environ dix ans", "Rappels chez l’adulte"],
    "Vaccination",
    "La protection vaccinale diminue aussi.",
    ("HAS · Recommandation vaccinale contre la coqueluche chez la femme enceinte, 2022", "https://www.has-sante.fr"), saisie=unique("+L’immunité naturelle s’épuise", "La maladie rend allergique", "Le vaccin est vivant", "La bactérie reste latente")))
C(Carte("v71-163-01", "163-02", "mecanismes", "Toux de cent jours", "unique", 6,
    "Coqueluche traitée, bactérie éradiquée, quintes encore à six semaines : pourquoi ?",
    ["Lésions épithéliales persistantes"],
    ["Cils à refaire", "Contagiosité disparue"],
    "Raison",
    "Les macrolides stoppent la contagion, pas la toux. L’épithélium repousse en plusieurs semaines.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales", "https://www.infectiologie.com"), saisie=unique("+Lésions épithéliales persistantes", "Résistance bactérienne", "Allergie", "Réinfection")))
C(Carte("v71-163-02", "163-03", "maladies", "Bordetella", "unique", 3,
    "Quelle maladie donne Bordetella pertussis ?",
    ["Coqueluche"],
    ["Quintes la nuit", "Vaccin en rappel à 25 ans"],
    "Maladie",
    "L’adulte contamine le nourrisson trop jeune pour être vacciné.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Coqueluche", "Diphtérie", "Croup", "Bronchiolite")))
C(Carte("v71-163-03", "163-03", "biologie", "Gorge écouvillonnée", "unique", 4,
    "Quel examen prouve une infection à Bordetella dans les trois premières semaines ?",
    ["PCR nasopharyngée"],
    ["Aspiration ou écouvillon", "Remboursée"],
    "Examen",
    "Après trois semaines, on cherche surtout un cas secondaire autour.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+PCR nasopharyngée", "Sérologie", "Hémoculture", "Antigène urinaire")))
C(Carte("v71-163-04", "163-03", "biologie", "Toxine et globules blancs", "unique", 6,
    "Quelle anomalie de l’hémogramme entraîne la toxine de pertussis ?",
    ["Hyperlymphocytose"],
    ["Parfois plus de 50 G/L", "Forme maligne du nourrisson"],
    "Anomalie",
    "La toxine empêche les lymphocytes de quitter le sang.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Hyperlymphocytose", "Hyperéosinophilie", "Neutropénie", "Anémie")))
C(Carte("v71-163-05", "163-04", "imagerie", "Un poumon qui ne se vide pas", "unique", 2,
    "Piégeage de l’air d’un seul côté : quels clichés le démontrent ?",
    ["Inspiration et expiration"],
    ["Corps étranger", "Asymétrie de clarté"],
    "Clichés",
    "Le côté obstrué reste clair à l’expiration.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales", "https://www.infectiologie.com"), saisie=unique("+Inspiration et expiration", "Face et profil couché", "Debout et oblique", "Mâchoires serrées")))
C(Carte("v71-163-06", "163-04", "maladies", "Le virus de l’hiver", "unique", 1,
    "Virus respiratoire syncytial à quatre mois : quelle maladie donne-t-il ?",
    ["Bronchiolite"],
    ["Sibilants", "Désobstruction du nez"],
    "Maladie",
    "La saturation et l’alimentation guident l’hospitalisation.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales", "https://www.infectiologie.com"), saisie=unique("+Bronchiolite", "Laryngite striduleuse", "Coqueluche", "Mucoviscidose")))
C(Carte("v71-163-07", "163-04", "imagerie", "Une radiographie décevante", "unique", 2,
    "Coqueluche sans complication : que montre la radiographie du thorax ?",
    ["Normale"],
    ["Examen peu utile", "Diagnostic par PCR"],
    "Aspect",
    "Elle sert surtout à chercher une surinfection.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales", "https://www.infectiologie.com"), saisie=unique("+Normale", "Opacité lobaire systématisée", "Distension majeure", "Pleurésie")))
C(Carte("v71-163-08", "163-04", "medicaments", "La bradykinine s’accumule", "unique", 1,
    "Quelle classe provoque une toux par accumulation de bradykinine ?",
    ["Inhibiteur de l’enzyme de conversion"],
    ["Toux sèche", "Disparaît à l’arrêt"],
    "Classe",
    "Un sartan peut la remplacer.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales", "https://www.infectiologie.com"), saisie=unique("+Inhibiteur de l’enzyme de conversion", "Antagoniste des récepteurs de l’angiotensine II", "Bêtabloquant cardiosélectif", "Diurétique thiazidique")))
C(Carte("v71-163-09", "163-05", "prises-en-charge", "Toute la maison tousse", "unique", 2,
    "Contact familial d’une coqueluche confirmée, toux typique : quelle confirmation biologique exiger ?",
    ["Aucune, on traite"],
    ["Diagnostic épidémiologique", "Macrolide"],
    "Réponse",
    "Le lien avec un cas prouvé suffit.",
    ("HCSP · Conduite à tenir devant un ou plusieurs cas de coqueluche, 2014", "https://www.hcsp.fr/explore.cgi/avisrapportsdomaine?clefr=461"), saisie=unique("+Aucune, on traite", "PCR nasopharyngée", "Sérologie à un mois", "Culture sur milieu spécial")))
