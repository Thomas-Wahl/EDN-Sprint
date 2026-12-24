"""Item 173 · Zoonoses."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

PILLY = ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com")
HASLYME = ("HAS 2025 · Antibiothérapie recommandée dans la borréliose de Lyme", "https://www.has-sante.fr/upload/docs/application/pdf/2025-02/fiche_pratique_-_antibiotherapie_recommandee_dans_la_borreliose_de_lyme.pdf")
SPILF = ("SPILF 2019 · Recommandations Borréliose de Lyme et autres maladies vectorielles à tiques. Med Mal Infect 2019;49:318-34", "https://doi.org/10.1016/j.medmal.2019.04.381")
ANOFEL = ("ANOFEL · Parasitologie et mycologie médicales, toxoplasmose, échinococcoses, leishmanioses", "https://anofel.net")

LOT = Lot(items=[173], theme={173: "infectio"}, icone={173: "microbe"}, etiquette={173: "Zoonoses"})
C = LOT.cartes.append

C(Carte("zoo-definition", "173-01", "maladies", "Définition d’une zoonose", "single", 1,
    "Comment définit-on une zoonose ?",
    ["Infection transmise de l’animal vertébré à l’homme"],
    ["Réservoir", "Animal"],
    "Définition",
    "Une zoonose est une maladie infectieuse ou parasitaire transmise naturellement des animaux vertébrés à l’homme (et parfois inversement). Transmission directe (morsure, griffure, contact, inhalation) ou indirecte (vecteur arthropode comme la tique, aliments, eau, environnement contaminé). L’homme est souvent un hôte accidentel, sans transmission interhumaine. Plus de 60 % des maladies infectieuses émergentes sont des zoonoses (concept « One Health »).",
    PILLY, saisie=unique("+Infection transmise de l’animal à l’homme", "Infection transmise par un arthropode", "Infection d’origine alimentaire", "Infection transmise d’homme à homme")))
C(Carte("zoo-etiologies", "173-02", "germes", "Agents des zoonoses", "sort", 2,
    "Classez chaque agent de zoonose : bactérie ou virus/parasite ?",
    ["Pasteurella multocida → bactérie"],
    ["Bactérie", "Parasite"],
    "Étiologies",
    "Zoonoses bactériennes : borréliose de Lyme (Borrelia), pasteurellose (Pasteurella multocida), maladie des griffes du chat (Bartonella henselae), fièvre Q (Coxiella burnetii), leptospirose, brucellose, tularémie, rickettsioses. Virales : rage, hantavirus (fièvre hémorragique avec syndrome rénal), West Nile, encéphalite à tiques. Parasitaires : toxoplasmose, échinococcoses, leishmanioses, toxocarose. Fongiques : teignes zoophiles (Microsporum canis).",
    PILLY, saisie=tri("Bactérie", "Virus ou parasite",
        a=["Pasteurella multocida", "Coxiella burnetii", "Bartonella henselae", "Leptospira"],
        b=["Virus de la rage", "Toxoplasma gondii", "Echinococcus multilocularis", "Hantavirus"])))
C(Carte("zoo-epidemio", "173-03", "sante-publique", "Épidémiologie des zoonoses en France", "truefalse", 3,
    "Épidémiologie des zoonoses en France : vrai ou faux ?",
    ["Lyme : zoonose vectorielle la plus fréquente"],
    ["Incidence", "Région"],
    "Épidémiologie",
    "La borréliose de Lyme est la plus fréquente des maladies vectorielles en France (plusieurs dizaines de milliers de cas par an, surtout Est et Centre, printemps-été). La France métropolitaine est indemne de rage chez les mammifères terrestres non volants depuis 2001, mais des chauves-souris sont porteuses de lyssavirus et des cas importés surviennent. L’échinococcose alvéolaire est surtout présente dans l’Est (Franche-Comté, Lorraine, Alpes). La séroprévalence de la toxoplasmose chez la femme enceinte diminue (environ 30 %). La leptospirose est plus fréquente en outre-mer.",
    PILLY, saisie=vrai_faux("V La borréliose de Lyme est la maladie vectorielle la plus fréquente | La borréliose de Lyme est une maladie vectorielle rare", "V La France est indemne de rage des mammifères terrestres non volants | La rage des chiens et renards est endémique en France", "V L’échinococcose alvéolaire prédomine dans l’Est | L’échinococcose alvéolaire prédomine en Bretagne", "F Les chauves-souris françaises sont indemnes de lyssavirus | Les chauves-souris françaises peuvent porter des lyssavirus", "F La séroprévalence de la toxoplasmose augmente chez les femmes enceintes | La séroprévalence de la toxoplasmose diminue chez les femmes enceintes")))
C(Carte("zoo-griffes", "173-04", "germes", "Maladie des griffes du chat", "single", 1,
    "Quel germe cause la maladie des griffes du chat ?",
    ["Bartonella henselae"],
    ["Chaton", "Ganglion"],
    "Généralités",
    "La maladie des griffes du chat est due à Bartonella henselae, transmise par griffure ou morsure de chat, surtout de chaton (bactériémie asymptomatique fréquente chez le jeune chat, transmission entre chats par les puces). Elle touche surtout l’enfant et l’adulte jeune. Chez l’immunodéprimé (VIH), Bartonella donne l’angiomatose bacillaire.",
    PILLY, saisie=unique("+Bartonella henselae", "Pasteurella multocida", "Capnocytophaga canimorsus", "Coxiella burnetii")))
C(Carte("zoo-griffes-dx", "173-05", "signes", "Diagnostic de la maladie des griffes du chat", "multi", 2,
    "Quels éléments orientent vers une maladie des griffes du chat ?",
    ["Adénopathie régionale subaiguë après griffure"],
    ["Bartonellose", "Biologie"],
    "Modalités du diagnostic",
    "Tableau : papule d’inoculation (parfois passée inaperçue) puis, 2 à 3 semaines après, adénopathie régionale unique ou de même territoire, volumineuse, peu douloureuse, évoluant sur plusieurs semaines à mois, parfois suppurée et fistulisée, avec fébricule ; contact avec un chat. Diagnostic : sérologie Bartonella, PCR sur ponction ou biopsie ganglionnaire (granulome avec micro-abcès), éliminer un lymphome ou une tuberculose. Évolution spontanément favorable ; azithromycine dans les formes importantes.",
    PILLY, saisie=multiple("+Adénopathie régionale persistant plusieurs semaines", "+Contact avec un chaton", "+Sérologie Bartonella", "+PCR sur ponction ganglionnaire", "Hémocultures positives", "Éruption vésiculeuse généralisée")))
C(Carte("zoo-lyme-transmission", "173-06", "germes", "Transmission de la maladie de Lyme", "truefalse", 1,
    "Transmission de la borréliose de Lyme : vrai ou faux ?",
    ["Tique Ixodes, risque croissant avec durée d’attachement"],
    ["Tique", "Durée"],
    "Modes de transmission",
    "La borréliose de Lyme (Borrelia burgdorferi sensu lato) est transmise par la piqûre d’une tique dure du genre Ixodes (I. ricinus en France), surtout au printemps et en été, en forêt et dans les hautes herbes. Le risque augmente avec la durée d’attachement (faible si retrait dans les 24 premières heures) : retrait rapide avec un tire-tique, sans produit. Pas de transmission interhumaine ni par les moustiques. Prévention : vêtements couvrants, répulsifs, inspection du corps au retour. L’antibioprophylaxie après piqûre n’est pas recommandée en routine.",
    SPILF, saisie=vrai_faux("V La tique vectrice appartient au genre Ixodes | La tique vectrice est un moustique du genre Aedes", "V Le risque augmente avec la durée d’attachement | Le risque est indépendant de la durée d’attachement", "V La tique se retire avec un tire-tique | La tique s’endort à l’éther avant retrait", "F La transmission interhumaine est fréquente | Il n’y a pas de transmission interhumaine", "F Une antibioprophylaxie est systématique après toute piqûre | Une antibioprophylaxie n’est pas systématique après une piqûre")))
C(Carte("zoo-lyme-phases", "173-07", "signes", "Phases de la maladie de Lyme", "match", 2,
    "Associez chaque manifestation de Lyme à sa phase évolutive.",
    ["Érythème migrant → phase primaire localisée"],
    ["Précoce", "Tardive"],
    "Phases évolutives",
    "Phase précoce localisée (primaire) : érythème migrant, quelques jours à un mois après la piqûre. Phase précoce disséminée (secondaire, semaines à mois) : érythèmes migrants multiples, neuroborréliose (méningoradiculite, paralysie faciale), arthrite, atteinte cardiaque (bloc atrioventriculaire), lymphocytome borrélien. Phase tardive (> 6 mois) : acrodermatite chronique atrophiante, arthrite chronique, neuroborréliose tardive (encéphalomyélite). L’évolution n’est pas obligatoire : beaucoup d’infections restent asymptomatiques.",
    SPILF, saisie=appariement(("Érythème migrant", "Précoce localisée"), ("Méningoradiculite avec paralysie faciale", "Précoce disséminée"), ("Acrodermatite chronique atrophiante", "Tardive"), ("Bloc atrioventriculaire", "Précoce disséminée (cardiaque)"))))
C(Carte("zoo-lyme-dx", "173-08", "biologie", "Diagnostic de la maladie de Lyme", "multi", 2,
    "Quels principes guident le diagnostic biologique de Lyme ?",
    ["Pas de sérologie pour l’érythème migrant"],
    ["Dépistage", "Confirmation"],
    "Diagnostic clinique et biologique",
    "L’érythème migrant (macule érythémateuse annulaire, s’étendant de façon centrifuge, > 5 cm, avec éclaircissement central, au site de la piqûre) est un diagnostic purement clinique : pas de sérologie (souvent négative à ce stade). Formes disséminées : sérologie en deux temps (ELISA de dépistage puis confirmation par Western blot si positif ou douteux). Neuroborréliose : ponction lombaire (méningite lymphocytaire, hyperprotéinorachie) avec index de synthèse intrathécale d’anticorps. Une sérologie positive isolée sans signe clinique ne justifie pas de traitement ; pas de sérologie de contrôle.",
    SPILF, saisie=multiple("+Pas de sérologie devant un érythème migrant typique", "+ELISA puis Western blot", "+Synthèse intrathécale pour la neuroborréliose", "+Pas de sérologie de contrôle après traitement", "Traitement d’une sérologie positive asymptomatique", "Sérologie de contrôle après traitement")))
C(Carte("zoo-lyme-ttt", "173-09", "medicaments", "Traitement de l’érythème migrant", "single", 2,
    "Traitement de première intention d’un érythème migrant isolé chez l’adulte ?",
    ["Doxycycline 10 jours"],
    ["Cycline", "Durée courte"],
    "Prise en charge de la phase primaire",
    "Érythème migrant isolé de l’adulte : doxycycline 100 mg deux fois par jour pendant 10 jours (HAS 2025), sinon amoxicilline 14 jours, sinon azithromycine 5 jours. Enfant : doxycycline aussi, même avant 8 ans ; amoxicilline en suspension si moins de 20 kg. Le traitement prévient la dissémination. Divergence : la SPILF 2019 proposait 7 jours de doxycycline, la HAS 2018 14 jours.",
    HASLYME, saisie=unique("+Doxycycline pendant 10 jours", "Ceftriaxone IV pendant 21 jours", "Abstention et surveillance", "Ciprofloxacine pendant 10 jours")))
C(Carte("zoo-pasteurellose", "173-10", "maladies", "Diagnostic de la pasteurellose", "multi", 1,
    "Quels éléments évoquent une pasteurellose après une morsure de chat ?",
    ["Inflammation douloureuse en quelques heures"],
    ["Incubation courte", "Augmentin"],
    "Pasteurellose",
    "Pasteurellose d’inoculation (Pasteurella multocida, flore buccale du chat et du chien) : incubation très courte (3 à 6 heures, moins de 24 h), douleur intense, œdème inflammatoire, écoulement séro-sanglant, lymphangite et adénopathie, fièvre modérée. Complications : arthrite, ténosynovite, ostéite (main). Diagnostic clinique, prélèvement local pour culture. Traitement : amoxicilline-acide clavulanique (également en prophylaxie des morsures à risque), parage, pas de suture d’une plaie de la main ; vérifier la vaccination antitétanique et évaluer le risque rabique.",
    PILLY, saisie=multiple("+Incubation de quelques heures", "+Douleur intense et œdème inflammatoire", "+Lymphangite", "+Amoxicilline-acide clavulanique", "Incubation de 3 semaines", "Absence de douleur")))
C(Carte("zoo-fievre-q", "173-11", "maladies", "Fièvre Q", "multi", 2,
    "Quels éléments évoquent une fièvre Q ?",
    ["Exposition ovins, pneumopathie, hépatite, sérologie"],
    ["Aérosols", "Placenta"],
    "Fièvre Q",
    "Fièvre Q (Coxiella burnetii) : transmission surtout par inhalation d’aérosols contaminés par les produits de mise bas des ovins et caprins (éleveurs, vétérinaires, voisinage). Forme aiguë : syndrome pseudo-grippal, fièvre prolongée, pneumopathie, hépatite granulomateuse (cytolyse), thrombopénie. Forme persistante : endocardite à hémocultures négatives sur valvulopathie ou prothèse, infection vasculaire. Diagnostic : sérologie (anticorps de phase II dans la forme aiguë, de phase I élevés dans la forme persistante), PCR. Traitement : doxycycline (avec hydroxychloroquine au long cours pour l’endocardite).",
    PILLY, saisie=multiple("+Exposition à des ovins lors des mises bas", "+Pneumopathie fébrile", "+Hépatite granulomateuse", "+Endocardite à hémocultures négatives", "Transmission par morsure de chien", "Piqûre de moustique tropical")))
C(Carte("zoo-rage-transmission", "173-12", "germes", "Transmission de la rage", "multi", 1,
    "Quelles expositions peuvent transmettre la rage ?",
    ["Morsure, griffure, léchage de muqueuse"],
    ["Salive", "Chiroptères"],
    "Transmission de la rage",
    "La rage (Lyssavirus) se transmet par la salive d’un mammifère infecté : morsure, griffure, léchage d’une peau lésée ou d’une muqueuse. Le contact avec une peau saine ne transmet pas. En France, le risque vient des animaux importés illégalement et des chauves-souris ; à l’étranger, surtout des chiens (Afrique, Asie). Incubation de 20 à 90 jours en général, parfois plus. Une fois les symptômes déclarés (encéphalite), la rage est mortelle dans presque 100 % des cas : d’où la prophylaxie post-exposition.",
    PILLY, saisie=multiple("+Morsure de chien en Asie", "+Griffure de chauve-souris", "+Léchage d’une plaie par un animal suspect", "Caresse d’un chien sur peau saine", "Piqûre de moustique")))
C(Carte("zoo-rage-pec", "173-13", "prises-en-charge", "Prophylaxie de la rage après exposition", "order", 1,
    "Classez les étapes de la prise en charge d’une morsure à risque rabique.",
    ["Lavage, centre antirabique, vaccination, immunoglobulines"],
    ["Lavage", "Centre antirabique"],
    "Prise en charge",
    "1) Lavage immédiat et abondant de la plaie à l’eau et au savon pendant 15 minutes, puis antiseptique. 2) Orientation vers un centre antirabique, qui évalue le risque (catégorie d’exposition, animal, pays). 3) Vaccination antirabique post-exposition selon un schéma codifié. 4) Immunoglobulines antirabiques en cas d’exposition grave (catégorie III : morsure transdermique, contact muqueux, chauve-souris) chez un sujet non vacciné auparavant. Surveillance vétérinaire de l’animal mordeur s’il est disponible (certificats). Associer prévention du tétanos et antibioprophylaxie si besoin.",
    PILLY, saisie=ordre("Lavage à l’eau et au savon 15 minutes", "Consultation au centre antirabique", "Vaccination antirabique", "Immunoglobulines si exposition grave")))
C(Carte("zoo-toxo-recherche", "173-14", "prises-en-charge", "Quand rechercher une toxoplasmose", "multi", 1,
    "Dans quelles circonstances faut-il rechercher une toxoplasmose ?",
    ["Grossesse, immunodépression, choriorétinite, adénopathies"],
    ["Séroconversion", "CD4"],
    "Circonstances de recherche",
    "Sérologie de toxoplasmose : obligatoire en début de grossesse (et avant si possible), puis mensuelle chez la femme non immunisée jusqu’à l’accouchement ; bilan d’une immunodépression (VIH, avant greffe chez donneur et receveur, avant immunosuppresseurs) ; devant une choriorétinite, des adénopathies cervicales ou un syndrome mononucléosique ; devant un abcès cérébral chez un immunodéprimé ; chez le nouveau-né de mère ayant séroconverti.",
    ANOFEL, saisie=multiple("+Début de grossesse", "+Découverte d’une infection par le VIH", "+Choriorétinite", "+Adénopathies cervicales fébriles", "Bilan d’une hypertension artérielle", "Entorse de cheville")))
C(Carte("zoo-toxo-transmission", "173-15", "germes", "Transmission de la toxoplasmose", "multi", 1,
    "Comment se transmet la toxoplasmose ?",
    ["Viande peu cuite, crudités, litière, transplacentaire"],
    ["Oocystes", "Kystes"],
    "Contamination",
    "Toxoplasma gondii : hôte définitif le chat (oocystes éliminés dans les selles, contaminant sol, eau, végétaux). Transmission à l’homme par ingestion de kystes dans la viande crue ou peu cuite (porc, mouton, bœuf), d’oocystes sur les crudités, fruits mal lavés, eau, terre (jardinage), litière du chat ; transmission transplacentaire en cas de primo-infection maternelle ; greffe d’organe. Prévention chez la femme enceinte non immune : viande bien cuite, lavage des crudités et des mains, gants pour jardiner, faire changer la litière.",
    ANOFEL, saisie=multiple("+Viande de mouton peu cuite", "+Crudités mal lavées", "+Litière du chat", "+Transmission transplacentaire", "Caresser un chat", "Piqûre de moustique")))
C(Carte("zoo-toxo-ic", "173-16", "maladies", "Toxoplasmose de l’immunocompétent", "multi", 2,
    "Quels éléments caractérisent la toxoplasmose acquise de l’immunocompétent ?",
    ["Souvent asymptomatique, adénopathies cervicales, fébricule"],
    ["Spontanément résolutive", "Avidité"],
    "Toxoplasmose de l’immunocompétent",
    "Chez l’immunocompétent, la primo-infection est asymptomatique dans 80 % des cas ; sinon : adénopathies cervicales postérieures, fébricule, asthénie prolongée, syndrome mononucléosique, rarement choriorétinite. Diagnostic sérologique : IgM puis IgG ; l’indice d’avidité des IgG aide à dater l’infection (avidité élevée = infection de plus de 4 mois) ; séroconversion sur deux prélèvements. Pas de traitement dans les formes bénignes de l’immunocompétent.",
    ANOFEL, saisie=multiple("+Asymptomatique le plus souvent", "+Adénopathies cervicales postérieures", "+Indice d’avidité des IgG pour dater l’infection", "+Pas de traitement si forme bénigne", "Abcès cérébraux fréquents", "Encéphalite constante")))
C(Carte("zoo-toxo-id-fe", "173-17", "maladies", "Toxoplasmose de l’immunodéprimé et de la femme enceinte", "match", 2,
    "Associez chaque situation de toxoplasmose à l’élément diagnostique clé.",
    ["Abcès cérébral VIH → IRM en cocarde"],
    ["Amniocentèse", "IRM"],
    "Immunodéprimé et femme enceinte",
    "Immunodéprimé (VIH avec CD4 < 200/mm³, greffé) : réactivation, surtout toxoplasmose cérébrale (abcès multiples en cocarde à l’IRM, déficit focal, crises), test thérapeutique ; PCR (LCS, sang) ; prophylaxie par cotrimoxazole. Femme enceinte : séroconversion pendant la grossesse ; risque de transmission croissant avec le terme mais gravité fœtale décroissante ; spiramycine dès la séroconversion, amniocentèse avec PCR sur liquide amniotique (au moins 4 semaines après l’infection et après 18 SA), échographies mensuelles ; si infection fœtale prouvée, pyriméthamine-sulfadiazine.",
    ANOFEL, saisie=appariement(("Patient VIH avec CD4 à 50/mm³ et déficit", "IRM : abcès en cocarde"), ("Séroconversion maternelle à 20 SA", "PCR sur liquide amniotique"), ("Greffé de cœur fébrile", "PCR sanguine"))))
C(Carte("zoo-echino-especes", "173-18", "germes", "Espèces d’échinococcose", "sort", 2,
    "Classez chaque caractéristique : Echinococcus granulosus ou multilocularis ?",
    ["Renard → E. multilocularis"],
    ["Chien", "Renard"],
    "Espèces",
    "Echinococcus granulosus : échinococcose kystique (hydatidose), hôte définitif le chien, hôte intermédiaire le mouton (pourtour méditerranéen, zones d’élevage). Echinococcus multilocularis : échinococcose alvéolaire, hôte définitif le renard (et le chien, le chat), hôtes intermédiaires les rongeurs ; contamination par baies sauvages, végétaux ou mains souillés (Est de la France). L’homme est une impasse parasitaire dans les deux cas.",
    ANOFEL, saisie=tri("E. granulosus", "E. multilocularis",
        a=["Kyste hydatique", "Hôte définitif : le chien", "Hôte intermédiaire : le mouton"],
        b=["Forme alvéolaire", "Hôte définitif : le renard", "Hôtes intermédiaires : les rongeurs"])))
C(Carte("zoo-echino-loc", "173-19", "imagerie", "Localisations des échinococcoses", "truefalse", 3,
    "Localisations des échinococcoses : vrai ou faux ?",
    ["Foie en premier, puis poumon"],
    ["Foie", "Pseudo-tumoral"],
    "Localisations",
    "Échinococcose kystique : foie (60-70 %, kyste hydatique uni- ou multivésiculaire, calcifications possibles), poumon (20-30 %), plus rarement rate, rein, os, cerveau ; complications par fissuration (réaction anaphylactique), rupture, infection, compression biliaire. Échinococcose alvéolaire : localisation hépatique quasi exclusive, d’évolution pseudo-tumorale infiltrante (« cancer parasitaire »), avec métastases possibles (poumon, cerveau). Diagnostic par imagerie et sérologie ; ne pas ponctionner un kyste hydatique à l’aveugle.",
    ANOFEL, saisie=vrai_faux("V Le foie est la première localisation des deux formes | Le rein est la première localisation des deux formes", "V Le poumon est la deuxième localisation du kyste hydatique | Le cerveau est la deuxième localisation du kyste hydatique", "V La forme alvéolaire évolue comme une tumeur infiltrante | La forme alvéolaire reste une lésion bien limitée", "F La ponction à l’aveugle d’un kyste hydatique est sans risque | La ponction à l’aveugle d’un kyste hydatique expose au choc anaphylactique", "F La forme alvéolaire touche surtout le rein | La forme alvéolaire peut envahir les organes de voisinage")))
C(Carte("zoo-leishmaniose", "173-20", "maladies", "Évoquer une leishmaniose cutanée", "single", 2,
    "Ulcération indolore du visage depuis 2 mois, retour de Guyane : diagnostic à évoquer ?",
    ["Leishmaniose cutanée"],
    ["Phlébotome", "Biopsie"],
    "Protozoose",
    "Leishmaniose cutanée : papule puis ulcération chronique, indolore, à bordure infiltrée, sur une zone découverte (visage, membres), plusieurs semaines après un séjour en zone d’endémie (Maghreb, Moyen-Orient, Guyane, Amérique latine) ; transmission par piqûre de phlébotome, réservoir animal (rongeurs, chien). Diagnostic : frottis ou biopsie de la bordure (amastigotes au direct), culture, PCR (identification de l’espèce). Les espèces américaines exposent à une atteinte muqueuse secondaire. Traitement local ou général selon l’espèce et le nombre de lésions.",
    ANOFEL, saisie=unique("+Leishmaniose cutanée", "Carcinome basocellulaire", "Pyoderma gangrenosum", "Furoncle")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "zoo-definition": "edn-173-01-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("zoo-w-griffe", "173-05", "biologie", "Maladie des griffes du chat", "single", 6,
    "Adénopathie après griffure de chat : examen diagnostique de première intention ?",
    ["Sérologie Bartonella"],
    ["Henselae", "Biologie", "PCR sur ganglion"],
    "Diagnostic indirect",
    "Maladie des griffes du chat : adénopathie régionale subaiguë 2-3 semaines après griffure ; diagnostic par sérologie Bartonella henselae, PCR sur ponction ganglionnaire ; azithromycine si forme gênante.",
    PILLY, saisie=unique("+Sérologie Bartonella", "Hémocultures", "IDR à la tuberculine", "Biopsie ganglionnaire chirurgicale d’emblée")))
C(Carte("zoo-w-lyme", "173-08", "signes", "Diagnostic de Lyme", "single", 6,
    "Érythème migrant typique après piqûre de tique : examen avant traitement ?",
    ["Aucun, diagnostic clinique"],
    ["Sérologie négative", "Phase précoce", "SPILF"],
    "Stade localisé",
    "Érythème migrant : macule érythémateuse centrifuge ≥ 5 cm, 3-30 j après la piqûre ; diagnostic clinique, sérologie inutile (souvent négative). Doxycycline 10 jours, sinon amoxicilline 14 jours (HAS 2025).",
    SPILF, saisie=unique("+Aucun, diagnostic clinique", "Sérologie ELISA", "Western blot", "PCR Borrelia sur biopsie cutanée de la lésion")))
C(Carte("zoo-w-past", "173-10", "signes", "Pasteurellose", "single", 6,
    "Morsure de chat, douleur et inflammation locale en moins de 24 h : diagnostic ?",
    ["Pasteurellose"],
    ["Délai court", "Amoxicilline", "Inoculation"],
    "Incubation brève",
    "Pasteurellose : inflammation locale très douloureuse dans les 3-6 h (< 24 h) après morsure ou griffure, lymphangite ; Pasteurella multocida ; amoxicilline (± acide clavulanique).",
    PILLY, saisie=unique("+Pasteurellose", "Maladie des griffes du chat", "Tétanos", "Toxoplasmose acquise de l’immunocompétent")))
C(Carte("zoo-w-toxo", "173-16", "signes", "Toxoplasmose de l’immunocompétent", "single", 6,
    "Toxoplasmose acquise de l’immunocompétent : présentation la plus fréquente ?",
    ["Asymptomatique"],
    ["Séroconversion", "Bénigne", "Découverte fortuite"],
    "Forme inapparente",
    "Toxoplasmose de l’immunocompétent : asymptomatique dans ≈ 80 % des cas ; sinon adénopathies cervicales, fièvre modérée, asthénie, syndrome mononucléosique ; aucun traitement hors grossesse.",
    ANOFEL, saisie=unique("+Asymptomatique", "Choriorétinite", "Encéphalite", "Abcès cérébraux multiples en couronne")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("zoo-g-pas1", "173-10", "medicaments", "Pasteurellose : traitement", "single", 5,
    "Pasteurellose après morsure : antibiotique de choix ?",
    ["Amoxicilline-acide clavulanique"],
    ["Morsure", "Prophylaxie"],
    "Traitement",
    "Pasteurellose : inflammation locale très douloureuse dans les 3-6 h après morsure ou griffure (chat, chien), lymphangite, adénopathie. Traitement par amoxicilline-acide clavulanique, également en prophylaxie des morsures à risque ; vérifier le tétanos et le risque rabique.",
    PILLY, saisie=unique("+Amoxicilline-acide clavulanique", "Fosfomycine", "Vancomycine", "Métronidazole et gentamicine associés")))
C(Carte("zoo-g-tox1", "173-16", "biologie", "Toxoplasmose : avidité", "single", 5,
    "IgG et IgM anti-toxoplasme positives, avidité élevée : interprétation ?",
    ["Infection de plus de 4 mois"],
    ["Séroconversion", "Ancienneté"],
    "Sérologie",
    "Toxoplasmose de l’immunocompétent : souvent asymptomatique, ou adénopathies cervicales, asthénie, fébricule. Diagnostic : séroconversion sur deux prélèvements, ou IgM avec IgG ; une avidité élevée signe une infection de plus de 4 mois.",
    ANOFEL, saisie=unique("+Infection de plus de 4 mois", "Infection de moins de 15 jours", "Faux positif certain", "Réactivation chez l’immunodéprimé")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("zoo-e-em1", "173-08", "signes", "Érythème migrant : taille", "single", 4,
    "Érythème migrant : taille minimale de la macule ?",
    ["5 cm"],
    ["Centrifuge", "Tique", "Piqûre"],
    "Taille",
    "Érythème migrant : macule érythémateuse centrifuge ≥ 5 cm, 3-30 jours après la piqûre ; diagnostic clinique, sans sérologie.",
    PILLY, saisie=unique("+5 cm", "5 mm", "1 cm", "20 cm")))
C(Carte("zoo-e-sero1", "173-08", "biologie", "Sérologie Lyme positive isolée", "single", 4,
    "Sérologie de Lyme positive sans signe clinique : conduite ?",
    ["Pas de traitement"],
    ["Exposition", "Cicatrice", "Faux positif"],
    "Conduite",
    "Une sérologie positive isolée sans signe clinique (exposition ancienne) ne justifie pas de traitement ; la sérologie n’est utile que dans les formes disséminées.",
    SPILF, saisie=unique("+Pas de traitement", "Doxycycline 14 jours", "Ceftriaxone IV", "Ponction lombaire")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("zoo-d-grif1", "173-05", "maladies", "Griffes du chat", "single", 4,
    "Maladie des griffes du chat : signe dominant ?",
    ["Adénopathie régionale"],
    ["Bartonella", "Territoire"],
    "Signe",
    "Maladie des griffes du chat (Bartonella henselae) : papule d’inoculation parfois passée inaperçue, puis adénopathie régionale de même territoire, volumineuse, parfois fistulisée ; diagnostic par sérologie ou PCR sur ponction ; histologie : granulome avec micro-abcès. Évolution spontanément favorable en quelques semaines à mois.",
    PILLY, saisie=unique("+Adénopathie régionale", "Splénomégalie isolée", "Éruption généralisée", "Arthrite du genou")))
C(Carte("zoo-d-grif2", "173-05", "biologie", "Bartonella : histologie", "single", 5,
    "Ganglion de maladie des griffes du chat : histologie ?",
    ["Granulome avec micro-abcès"],
    ["Biopsie", "Nécrose suppurée"],
    "Lésion",
    "Histologie : granulome épithélioïde avec micro-abcès centraux ; diagnostic par sérologie ou PCR.",
    PILLY, saisie=unique("+Granulome avec micro-abcès", "Cellules de Reed-Sternberg", "Prolifération lymphocytaire monoclonale", "Hyperplasie folliculaire simple")))
C(Carte("zoo-d-grif3", "173-05", "maladies", "Évolution des griffes du chat", "single", 5,
    "Maladie des griffes du chat de l’immunocompétent : évolution ?",
    ["Spontanément favorable"],
    ["Semaines", "Mois"],
    "Pronostic",
    "Évolution spontanément favorable en quelques semaines à mois ; l’azithromycine peut accélérer la régression.",
    PILLY, saisie=unique("+Spontanément favorable", "Chronique, avec rechutes", "Sepsis fréquent", "Évolution vers un lymphome")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("zoo-m-def1", "173-01", "maladies", "Zoonose", "truefalse", 5,
    "Zoonoses : vrai ou faux ?",
    ["Vrai/Faux"],
    ["One Health", "Hôte"],
    "Notions",
    "Zoonose : infection transmise de l’animal vertébré à l’homme et parfois inversement, directement, par un vecteur arthropode comme la tique, ou par l’environnement contaminé ou l’alimentation ; l’homme est souvent un hôte accidentel ; plus de 60 % des maladies infectieuses émergentes sont des zoonoses (concept « One Health »).",
    PILLY, saisie=vrai_faux("V Plus de 60 % des maladies émergentes sont des zoonoses | Moins de 5 % des maladies émergentes sont des zoonoses", "V L’homme est souvent un hôte accidentel | L’homme est le réservoir principal", "V La transmission peut passer par une tique | Les tiques ne transmettent pas de zoonose")))
C(Carte("zoo-m-gri1", "173-04", "germes", "Maladie des griffes du chat", "multiple", 5,
    "Maladie des griffes du chat : éléments ?",
    ["Bartonella henselae", "Jeune chat", "Adénopathie régionale", "Enfant"],
    ["Puces", "Griffure"],
    "Généralités",
    "Maladie des griffes du chat : Bartonella henselae, transmise par griffure ou morsure de chat (bactériémie asymptomatique fréquente chez le jeune chat, transmission entre chats par les puces) ; touche surtout l’enfant ; adénopathie régionale subaiguë. Chez l’immunodéprimé, Bartonella donne l’angiomatose bacillaire.",
    PILLY, saisie=multiple("+Bartonella henselae", "+Jeune chat", "+Adénopathie régionale", "+Enfant", "Pasteurella multocida", "Transmission par tique")))
C(Carte("zoo-m-gri2", "173-04", "maladies", "Bartonella et immunodépression", "single", 5,
    "Bartonella chez le patient VIH : manifestation ?",
    ["Angiomatose bacillaire"],
    ["Vasculaire", "Peau"],
    "Forme",
    "Chez l’immunodéprimé (VIH), Bartonella donne l’angiomatose bacillaire (lésions vasculaires cutanées) et la péliose hépatique.",
    PILLY, saisie=unique("+Angiomatose bacillaire", "Maladie de Kaposi", "Lymphome cérébral", "Leishmaniose")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("zoo-o-rag1", "173-13", "prises-en-charge", "Exposition au risque rabique", "order", 4,
    "Morsure à risque rabique : étapes dans l’ordre ?",
    ["Lavage abondant à l’eau et au savon", "Antisepsie", "Consultation en centre antirabique", "Vaccination post-exposition"],
    ["Animal", "Plaie"],
    "Rage",
    "1) Lavage immédiat et abondant de la plaie à l’eau et au savon, 2) antisepsie, 3) consultation en centre antirabique et vaccination post-exposition selon un schéma codifié (avec immunoglobulines chez un sujet non vacciné auparavant si exposition grave) ; surveillance vétérinaire de l’animal mordeur s’il est disponible ; prévention du tétanos.",
    PILLY, saisie=ordre("Lavage abondant à l’eau et au savon", "Antisepsie", "Consultation en centre antirabique", "Vaccination post-exposition")))
C(Carte("zoo-o-q1", "173-11", "biologie", "Fièvre Q : sérologie", "match", 4,
    "Sérologie de la fièvre Q et forme : appariez.",
    ["Appariement"],
    ["Coxiella", "Phase"],
    "Sérologie",
    "Coxiella burnetii, transmise surtout par inhalation d’aérosols contaminés par les produits de mise bas des ovins. Forme aiguë : syndrome pseudo-grippal, hépatite, pneumopathie, anticorps de phase II. Forme persistante (endocardite) : anticorps de phase I élevés, doxycycline avec hydroxychloroquine au long cours.",
    PILLY, saisie=appariement(("Anticorps de phase II", "Forme aiguë"), ("Anticorps de phase I élevés", "Forme persistante"), ("PCR sur valve", "Endocardite"))))
C(Carte("zoo-o-q2", "173-11", "mecanismes", "Fièvre Q : transmission", "unique", 3,
    "Fièvre Q : mode de transmission principal ?",
    ["Inhalation d’aérosols de mise bas"],
    ["Ovins", "Coxiella"],
    "Transmission",
    "Coxiella burnetii : transmission surtout par inhalation d’aérosols contaminés par les produits de mise bas (placenta) des ovins, caprins, bovins ; plus rarement par le lait cru.",
    PILLY, saisie=unique("+Inhalation d’aérosols de mise bas", "Piqûre de tique dure du genre Ixodes", "Morsure de chien", "Eau de baignade")))
C(Carte("zoo-o-tox1", "173-17", "maladies", "Toxoplasmose congénitale : risque selon le terme", "truefalse", 4,
    "Toxoplasmose pendant la grossesse : vrai ou faux ?",
    ["Évaluer"],
    ["Séroconversion", "Fœtus"],
    "Grossesse",
    "Séroconversion pendant la grossesse : risque de transmission croissant avec le terme mais gravité fœtale décroissante. Amniocentèse (PCR) au moins 4 semaines après l’infection et après 18 SA ; spiramycine dès la séroconversion, pyriméthamine-sulfadiazine si infection fœtale prouvée.",
    ANOFEL, saisie=vrai_faux("V Transmission croissante avec le terme | Transmission décroissante avec le terme", "V Gravité décroissante avec le terme | Gravité croissante avec le terme", "V Amniocentèse 4 semaines après l’infection | Amniocentèse le jour de la séroconversion")))
C(Carte("zoo-o-tox2", "173-17", "medicaments", "Toxoplasmose de l’immunodéprimé", "multiple", 4,
    "Toxoplasmose cérébrale du patient VIH : éléments de prise en charge ?",
    ["Test thérapeutique", "Prophylaxie par cotrimoxazole"],
    ["CD4", "Abcès"],
    "Immunodéprimé",
    "Toxoplasmose cérébrale (CD4 < 200/mm³) : abcès en cocarde, diagnostic souvent par test thérapeutique (pyriméthamine-sulfadiazine, amélioration en 10-15 jours) ; prophylaxie primaire et secondaire par cotrimoxazole.",
    PILLY, saisie=multiple("+Test thérapeutique", "+Prophylaxie par cotrimoxazole", "Biopsie cérébrale d’emblée", "Spiramycine en monothérapie", "Sérologie IgM indispensable")))
C(Carte("zoo-o-lym1", "173-09", "medicaments", "Érythème migrant : traitement", "unique", 4,
    "Érythème migrant isolé de l’adulte (HAS 2025) : traitement ?",
    ["Doxycycline 10 jours"],
    ["Borrelia", "Tique"],
    "Traitement",
    "Érythème migrant isolé de l’adulte : doxycycline 10 jours (HAS 2025), sinon amoxicilline 14 jours, sinon azithromycine 5 jours ; le traitement prévient la dissémination. Divergence : 7 jours de doxycycline selon la SPILF 2019.",
    HASLYME, saisie=unique("+Doxycycline 10 jours", "Ceftriaxone IV 21 jours", "Abstention et sérologie", "Corticothérapie locale")))
C(Carte("zoo-o-lym2", "173-09", "medicaments", "Lyme : alternatives", "multiple", 3,
    "Érythème migrant : alternatives à la doxycycline ?",
    ["Amoxicilline 14 jours", "Azithromycine 5 jours"],
    ["Grossesse", "Enfant"],
    "Alternatives",
    "Amoxicilline 14 jours en 2e intention (1er choix chez l’enfant de moins de 20 kg), azithromycine 5 jours en 3e intention (HAS 2025).",
    HASLYME, saisie=multiple("+Amoxicilline 14 jours", "+Azithromycine 5 jours", "Fluoroquinolone 5 jours", "Métronidazole 7 jours")))
C(Carte("zoo-o-lei1", "173-20", "maladies", "Leishmaniose cutanée", "multiple", 4,
    "Leishmaniose cutanée : éléments évocateurs ?",
    ["Ulcération chronique à bordure infiltrée", "Zone découverte", "Séjour en zone d’endémie"],
    ["Phlébotome", "Bouton"],
    "Diagnostic",
    "Leishmaniose cutanée : transmission par piqûre de phlébotome ; plusieurs semaines après un séjour en zone d’endémie, papule puis ulcération chronique indolore à bordure infiltrée sur une zone découverte ; diagnostic par frottis ou biopsie de bordure (PCR). Les espèces américaines exposent à une atteinte muqueuse secondaire.",
    ANOFEL, saisie=multiple("+Ulcération chronique à bordure infiltrée", "+Zone découverte", "+Séjour en zone d’endémie", "Vésicules en bouquet", "Prurit intense nocturne")))
C(Carte("zoo-o-lei2", "173-20", "germes", "Leishmaniose : vecteur", "unique", 3,
    "Leishmaniose : vecteur ?",
    ["Phlébotome"],
    ["Piqûre", "Insecte"],
    "Vecteur",
    "Les leishmanies sont transmises par la piqûre d’un phlébotome (petit diptère) ; réservoir canin ou rongeurs selon les espèces.",
    ANOFEL, saisie=unique("+Phlébotome", "Anophèle", "Tique Ixodes", "Glossine")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("zoo-i-rag1", "173-12", "germes", "Rage : transmission", "multiple", 4,
    "Rage : modes de transmission ?",
    ["Morsure d’un mammifère infecté", "Griffure", "Léchage d’une peau lésée", "Léchage d’une muqueuse"],
    ["Salive", "Chauve-souris"],
    "Rage",
    "La rage se transmet par la salive d’un mammifère infecté : morsure, griffure, léchage d’une peau lésée ou d’une muqueuse. Le contact avec une peau saine ne transmet pas. En France, le risque vient des chauves-souris et des animaux importés illégalement. Incubation de 20 à 90 jours en général ; mortelle dans presque 100 % des cas une fois déclarée.",
    PILLY, saisie=multiple("+Morsure d’un mammifère infecté", "+Griffure", "+Léchage d’une peau lésée", "+Léchage d’une muqueuse", "Caresse sur peau saine", "Piqûre de moustique")))
C(Carte("zoo-i-rag2", "173-12", "germes", "Rage en France", "vrai_faux", 4,
    "Rage : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Incubation", "Salive"],
    "Rage",
    "Le contact avec une peau saine ne transmet pas la rage. En France, le risque vient des chauves-souris et des animaux importés illégalement. Incubation de 20 à 90 jours en général. Mortelle dans presque 100 % des cas une fois déclarée.",
    PILLY, saisie=vrai_faux("V Peau saine non contaminante | Peau saine contaminante", "V Risque lié aux animaux importés illégalement | Risque lié aux animaux vaccinés", "V Incubation habituelle de 20 à 90 jours | Incubation habituelle de 2 à 9 jours")))
C(Carte("zoo-i-tox1", "173-14", "biologie", "Toxoplasmose : recherche", "multiple", 4,
    "Sérologie de toxoplasmose : indications ?",
    ["Femme enceinte non immunisée chaque mois", "Abcès cérébral chez un immunodéprimé", "Avant greffe chez le donneur et le receveur", "Syndrome mononucléosique"],
    ["Séroconversion", "Grossesse"],
    "Toxoplasma",
    "Sérologie de toxoplasmose : en début de grossesse puis mensuelle chez la femme non immunisée jusqu’à l’accouchement (et après) ; nouveau-né de mère ayant séroconverti ; avant greffe chez donneur et receveur ; découverte d’un VIH ; syndrome mononucléosique ; choriorétinite. Abcès cérébral chez l’immunodéprimé : PCR, imagerie.",
    PILLY, saisie=multiple("+Femme enceinte non immunisée chaque mois", "+Abcès cérébral chez un immunodéprimé", "+Avant greffe chez le donneur et le receveur", "+Syndrome mononucléosique", "Urticaire chronique", "Fièvre au retour de Thaïlande")))
C(Carte("zoo-i-toxt1", "173-15", "germes", "Toxoplasmose : transmission", "multiple", 4,
    "Toxoplasmose : modes de transmission ?",
    ["Kystes dans la viande peu cuite", "Oocystes des selles de chat", "Crudités mal lavées", "Voie transplacentaire"],
    ["Hôte définitif", "Primo-infection"],
    "Toxoplasma",
    "Toxoplasma gondii : hôte définitif le chat, oocystes éliminés dans les selles (sol, crudités, eau). Transmission à l’homme par ingestion de kystes dans la viande crue ou peu cuite, d’oocystes (crudités, terre), transmission transplacentaire en cas de primo-infection maternelle, greffe.",
    ANOFEL, saisie=multiple("+Kystes dans la viande peu cuite", "+Oocystes des selles de chat", "+Crudités mal lavées", "+Voie transplacentaire", "Piqûre de tique", "Contact cutané avec le chat")))
C(Carte("zoo-i-ech1", "173-18", "germes", "Échinococcoses", "match", 4,
    "Espèce d’Echinococcus et contexte : appariez.",
    ["Appariement"],
    ["Impasse", "Ténia"],
    "Échinococcose",
    "E. granulosus : échinococcose kystique (hydatidose), chien hôte définitif, zones d’élevage, pourtour méditerranéen, mains souillées. E. multilocularis : échinococcose alvéolaire, renard, contamination par baies sauvages ou légumes, Est de la France. L’homme est une impasse parasitaire dans les deux cas.",
    ANOFEL, saisie=appariement(("Echinococcus granulosus", "Chien et moutons"), ("Echinococcus multilocularis", "Renard et baies sauvages"), ("Forme kystique", "Pourtour méditerranéen"), ("Forme alvéolaire", "Est de la France"))))
C(Carte("zoo-i-ech2", "173-18", "germes", "Échinococcose : place de l’homme", "unique", 4,
    "Échinococcoses : rôle de l’homme dans le cycle ?",
    ["Impasse parasitaire"],
    ["Larve", "Hôte"],
    "Cycle",
    "L’homme s’infecte en ingérant des œufs (mains souillées, baies sauvages) ; la larve se développe (foie surtout) mais le cycle s’arrête : l’homme est une impasse parasitaire dans les deux cas.",
    ANOFEL, saisie=unique("+Impasse parasitaire", "Hôte définitif", "Réservoir principal", "Vecteur")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("zoo-l-ech1", "173-19", "maladies", "Localisations des échinococcoses", "match", 4,
    "Échinococcose et localisation : appariez.",
    ["Appariement"],
    ["Ténia", "Kyste"],
    "Localisations",
    "Échinococcose kystique (E. granulosus) : foie 60-70 %, poumon 20-30 %, kyste uni- ou multivésiculaire avec calcifications possibles. Échinococcose alvéolaire (E. multilocularis) : localisation hépatique quasi exclusive, d’évolution pseudo-tumorale infiltrante.",
    ANOFEL, saisie=appariement(("Kystique, foie", "60-70 %"), ("Kystique, poumon", "20-30 %"), ("Alvéolaire", "Foie, aspect pseudo-tumoral"))))
C(Carte("zoo-l-ech2", "173-19", "maladies", "Échinococcose alvéolaire", "unique", 4,
    "Échinococcose alvéolaire : évolution hépatique ?",
    ["Pseudo-tumorale infiltrante"],
    ["Renard", "Foie"],
    "Évolution",
    "L’échinococcose alvéolaire (E. multilocularis, renard) a une localisation hépatique quasi exclusive, d’évolution pseudo-tumorale infiltrante, simulant un cancer ; l’échinococcose kystique forme un kyste bien limité.",
    PILLY, saisie=unique("+Pseudo-tumorale infiltrante", "Kyste uniloculaire bien limité", "Abcès pyogène", "Régression spontanée")))
C(Carte("zoo-l-zoo1", "173-02", "germes", "Zoonoses : agents", "match", 3,
    "Zoonose et type d’agent : appariez.",
    ["Appariement"],
    ["Animaux", "Transmission"],
    "Agents",
    "Bactériennes : maladie des griffes du chat (Bartonella), borréliose de Lyme, leptospirose, pasteurellose. Virales : hantavirus (fièvre hémorragique avec syndrome rénal), West Nile, encéphalite à tiques, rage. Fongiques et parasitaires : teignes zoophiles, toxoplasmose, échinococcoses.",
    PILLY, saisie=appariement(("Maladie des griffes du chat", "Bactérie"), ("Fièvre hémorragique avec syndrome rénal", "Hantavirus"), ("Teigne zoophile", "Champignon"), ("Encéphalite à tiques", "Flavivirus"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("zoo-a-lym1", "173-06", "germes", "Transmission de Lyme", "truefalse", 2,
    "Maladie de Lyme : vrai ou faux ?",
    ["Évaluer"],
    ["Tique", "Forêt"],
    "Transmission",
    "La borréliose de Lyme est due à Borrelia burgdorferi sensu lato, transmise par une tique (Ixodes ricinus en France) en forêt et dans les hautes herbes. Le risque de transmission est faible si la tique est retirée dans les 24 premières heures : inspection du corps au retour.",
    PILLY, saisie=vrai_faux("V Risque faible si retrait en moins de 24 h | Risque maximal si retrait en moins de 24 h", "V Ixodes ricinus en France | Moustique tigre en France", "V Inspection du corps au retour | Inspection inutile")))
C(Carte("zoo-a-lym2", "173-07", "maladies", "Phases de Lyme", "match", 3,
    "Phase de Lyme et manifestation : appariez.",
    ["Appariement"],
    ["Borrelia", "Évolution"],
    "Phases",
    "Phase primaire (quelques jours à un mois après la piqûre) : érythème migrant. Phase secondaire (semaines à mois) : neuroborréliose, arthrite, lymphocytome borrélien, atteinte cardiaque. Phase tertiaire (> 6 mois) : acrodermatite chronique atrophiante, arthrite chronique. L’évolution n’est pas obligatoire : beaucoup d’infections restent asymptomatiques.",
    PILLY, saisie=appariement(("Primaire", "Érythème migrant"), ("Secondaire", "Lymphocytome borrélien"), ("Tertiaire", "Acrodermatite chronique atrophiante"))))
C(Carte("zoo-a-lym3", "173-07", "maladies", "Évolution de Lyme", "truefalse", 3,
    "Évolution de la borréliose : vrai ou faux ?",
    ["Évaluer"],
    ["Asymptomatique", "Phases"],
    "Évolution",
    "L’érythème migrant apparaît quelques jours à un mois après la piqûre ; l’évolution vers les phases secondaires et tertiaires n’est pas obligatoire, beaucoup d’infections restent asymptomatiques ; la phase tertiaire débute au-delà de 6 mois.",
    PILLY, saisie=vrai_faux("V Infection souvent asymptomatique | Infection habituellement symptomatique", "V Phase tertiaire au-delà de 6 mois | Phase tertiaire avant 1 mois", "V Phase tertiaire inconstante | Phase tertiaire attendue chez chacun")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("zoo-q2-pas1", "173-10", "germes", "Pasteurellose", "truefalse", 3,
    "Pasteurellose d’inoculation : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Morsure", "Chat"],
    "Pasteurella",
    "Pasteurella multocida (flore buccale du chat et du chien) : incubation très courte (3 à 6 heures), douleur intense, œdème inflammatoire, écoulement séro-sanglant, lymphangite. Prélèvement local pour culture. Amoxicilline (± acide clavulanique), également en prophylaxie des morsures à risque.",
    PILLY, saisie=vrai_faux("V Incubation de quelques heures | Incubation de 2 semaines", "V Amoxicilline active | Pénicillines inactives", "V Prophylaxie des morsures à risque | Antibiotique après culture seulement")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("zoo-s2-tox1", "173-16", "biologie", "Toxoplasmose de l’immunocompétent", "truefalse", 3,
    "Toxoplasmose acquise de l’immunocompétent : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Parasite", "Sérologie"],
    "Diagnostic sérologique",
    "Toxoplasmose acquise : le plus souvent asymptomatique ; sinon adénopathies cervicales, fébricule, asthénie prolongée, syndrome mononucléosique, rarement choriorétinite. Diagnostic sérologique : séroconversion sur deux prélèvements ou IgM avec IgG à faible avidité. Pas de traitement hors grossesse (sauf atteinte oculaire).",
    ANOFEL, saisie=vrai_faux("V Souvent asymptomatique | Fébrile et grave en règle", "V Pas de traitement hors grossesse | Traitement de 6 mois", "V Syndrome mononucléosique | Hyperéosinophilie massive")))
C(Carte("zoo-s2-lym1", "173-08", "signes", "Lyme : érythème migrant", "truefalse", 2,
    "Érythème migrant de Lyme : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tique", "Peau"],
    "Diagnostic",
    "Érythème migrant : 3-30 j après la piqûre, macule érythémateuse annulaire s’étendant de façon centrifuge avec éclaircissement central. Diagnostic clinique : la sérologie n’est utile que dans les formes disséminées (sérologie en deux temps : ELISA puis Western blot).",
    SPILF, saisie=vrai_faux("V Diagnostic clinique | Sérologie indispensable", "V Extension centrifuge | Rétrécissement progressif", "V 3 à 30 jours après la piqûre | 6 mois après la piqûre")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("zoo-u2-gri1", "173-05", "maladies", "Maladie des griffes du chat", "truefalse", 3,
    "Maladie des griffes du chat : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Bartonella", "Chat"],
    "Lymphadénopathie",
    "Bartonella henselae : papule d’inoculation parfois passée inaperçue, puis adénopathie régionale de même territoire, volumineuse, parfois suppurée, 2 à 3 semaines après. Diagnostic : sérologie, PCR sur pus ou biopsie (éliminer un lymphome). Guérison spontanée en quelques mois ; l’azithromycine peut accélérer la régression dans les formes importantes.",
    PILLY, saisie=vrai_faux("V Adénopathie du territoire de la griffure | Adénopathies généralisées d’emblée", "V Éliminer un lymphome si doute | Biopsie contre-indiquée", "V Azithromycine dans les formes importantes | Amoxicilline de première intention")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("zoo-x2-gri1", "173-04", "germes", "Maladie des griffes du chat", "truefalse", 2,
    "Infection à Bartonella henselae : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Animal", "Adénopathie"],
    "Bartonella",
    "Bartonella henselae : bactériémie asymptomatique fréquente chez le jeune chat, transmission entre chats par les puces, à l’homme par griffure ou morsure. Adénopathie régionale subaiguë. Chez l’immunodéprimé : angiomatose bacillaire (lésions vasculaires cutanées) et péliose hépatique.",
    PILLY, saisie=vrai_faux("V Jeune chat le plus souvent en cause | Chat âgé le plus souvent en cause", "V Puces entre chats | Tiques entre chats", "V Angiomatose bacillaire chez l’immunodéprimé | Angiomatose bacillaire chez l’immunocompétent")))
C(Carte("zoo-x2-lei1", "173-20", "maladies", "Leishmaniose cutanée", "truefalse", 2,
    "Leishmaniose cutanée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Voyage", "Ulcération"],
    "Parasite",
    "Leishmaniose cutanée : ulcération indolore chronique au point de piqûre de phlébotome, au retour du Maghreb, du Moyen-Orient ou d’Amérique latine ; réservoir animal ou humain. Diagnostic : amastigotes au direct sur frottis ou biopsie, PCR avec identification de l’espèce. Les espèces américaines exposent à une atteinte muqueuse secondaire.",
    ANOFEL, saisie=vrai_faux("V Transmise par un phlébotome | Transmise par un moustique Anopheles", "V Espèces américaines : atteinte muqueuse possible | Espèces américaines : atteinte cutanée limitée à la peau", "V Amastigotes au direct | Trophozoïtes dans les selles")))
C(Carte("zoo-x2-fq1", "173-11", "germes", "Fièvre Q", "multiple", 2,
    "Fièvre Q : caractéristiques ?",
    ["Coxiella burnetii", "Inhalation de poussières", "Endocardite possible"],
    ["Zoonose", "Ferme"],
    "Bactérie",
    "Fièvre Q : Coxiella burnetii, transmission surtout par inhalation de poussières contaminées (mise bas des ruminants), plus rarement par le lait cru. Formes aiguës : syndrome pseudo-grippal, fièvre prolongée, pneumonie, hépatite. Formes persistantes : endocardite sur valvulopathie, infection vasculaire, traitées par doxycycline avec hydroxychloroquine au long cours.",
    PILLY, saisie=multiple("+Coxiella burnetii", "+Inhalation de poussières", "+Endocardite possible", "Transmission par moustique", "Griffade de chat en cause")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("zoo-b3-past1", "173-10", "signes", "Pasteurellose : incubation", "unique", 2,
    "Morsure de chat : délai d’apparition de l’inflammation évoquant une pasteurellose ?",
    ["Moins de 24 heures"],
    ["Morsure", "Chat"],
    "Délai",
    "Pasteurella multocida, flore buccale du chat et du chien : incubation très courte (moins de 24 h, souvent 3-6 h), inflammation douloureuse locale intense, écoulement séro-sanglant, lymphangite ; prélèvement local pour culture ; amoxicilline-acide clavulanique ; pas de suture d’une plaie de la main.",
    PILLY, saisie=unique("+Moins de 24 heures", "Une semaine", "Trois semaines", "Plus d’un mois après")))
C(Carte("zoo-b3-past2", "173-10", "prises-en-charge", "Morsure de la main : plaie", "unique", 2,
    "Morsure de chat à la main : conduite pour la plaie ?",
    ["Lavage et pas de suture"],
    ["Morsure", "Main"],
    "Plaie",
    "Plaie par morsure : lavage abondant, antisepsie, parage, prélèvement si inflammation, pas de suture d’une plaie de la main (risque infectieux), vérification de la vaccination antitétanique, évaluation du risque rabique ; antibiothérapie par amoxicilline-acide clavulanique.",
    SPILF, saisie=unique("+Lavage et pas de suture", "Suture immédiate", "Pansement occlusif sans lavage", "Suture après 48 heures de bain")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("zoo-d3-toxo1", "173-16", "biologie", "Toxoplasmose : sérologie", "match", 2,
    "Profil sérologique toxoplasmique et interprétation : appariez.",
    ["Appariement"],
    ["Toxoplasme", "Sérologie"],
    "Profils",
    "Toxoplasmose acquise de l’immunocompétent : souvent asymptomatique, sinon adénopathies cervicales, fébricule, asthénie, syndrome mononucléosique ; sérologie : IgG et IgM négatives (non immunisé), IgG positives et IgM négatives (immunité ancienne), IgM positives isolées (infection très récente ou IgM non spécifiques, contrôler à 2-3 semaines), IgG et IgM positives avec avidité élevée (infection de plus de 4 mois).",
    ANOFEL, saisie=appariement(("IgG − IgM −", "Non immunisé"), ("IgG + IgM −", "Immunité ancienne"), ("IgG + IgM +, avidité élevée", "Infection de plus de 4 mois"), ("IgM + isolées", "Contrôle à 2-3 semaines"))))
C(Carte("zoo-d3-lyme1", "173-09", "prises-en-charge", "Érythème migrant : diagnostic", "truefalse", 2,
    "Érythème migrant isolé : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tique", "Peau"],
    "Érythème",
    "L’érythème migrant (phase primaire de la borréliose de Lyme) est un diagnostic clinique : macule érythémateuse centrifuge ≥ 5 cm, 3 à 30 jours après la piqûre ; aucune sérologie n’est indiquée (souvent négative à ce stade) ; traitement : doxycycline 10 jours (HAS 2025), sinon amoxicilline 14 jours, azithromycine en dernier recours.",
    HASLYME, saisie=vrai_faux("V Diagnostic clinique | Diagnostic sérologique", "V Sérologie non indiquée | Sérologie indispensable", "F Doxycycline 21 jours | Doxycycline 10 jours")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("zoo-e3-fq1", "173-11", "biologie", "Fièvre Q : biologie", "multiple", 3,
    "Fièvre Q aiguë : anomalies biologiques évocatrices ?",
    ["Cytolyse hépatique", "Thrombopénie", "Anticorps de phase II"],
    ["Ferme", "Fièvre"],
    "Biologie",
    "Fièvre Q (Coxiella burnetii, aérosols de mise bas des ovins) : fièvre, pneumopathie, hépatite granulomateuse ; biologie : cytolyse hépatique, thrombopénie, CRP élevée ; diagnostic par sérologie (anticorps de phase II dans la forme aiguë, phase I élevés dans la forme chronique, endocardite) et PCR.",
    PILLY, saisie=multiple("+Cytolyse hépatique", "+Thrombopénie", "+Anticorps de phase II", "Hyperéosinophilie majeure", "Polyglobulie")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("zoo-h3-past1", "173-10", "germes", "Pasteurellose : diagnostic", "multiple", 2,
    "Pasteurellose d’inoculation : éléments du diagnostic ?",
    ["Incubation de 3 à 6 heures", "Écoulement séro-sanglant", "Prélèvement local pour culture"],
    ["Chat", "Morsure"],
    "Pasteurella",
    "Pasteurellose (flore buccale du chat et du chien) : incubation très courte (3 à 6 heures), inflammation locale très douloureuse, écoulement séro-sanglant, lymphangite ; prélèvement local pour culture ; amoxicilline ; vérifier la vaccination antitétanique.",
    PILLY, saisie=multiple("+Incubation de 3 à 6 heures", "+Écoulement séro-sanglant", "+Prélèvement local pour culture", "Incubation de 3 semaines", "Fièvre isolée sans lésion")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("zoo-k3-lyme1", "173-09", "prises-en-charge", "Lyme : phase primaire", "truefalse", 2,
    "Érythème migrant isolé de l’adulte : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tique", "Peau"],
    "Érythème migrant",
    "Érythème migrant : macule érythémateuse centrifuge ≥ 5 cm, 3 à 30 jours après la piqûre, phase primaire de la borréliose de Lyme ; diagnostic clinique, sans sérologie ; traitement de l’adulte : doxycycline 100 mg deux fois par jour pendant 10 jours (HAS 2025 ; 7 jours selon la SPILF 2019), sinon amoxicilline 14 jours ; le traitement prévient la dissémination.",
    HASLYME, saisie=vrai_faux("V Macule ≥ 5 cm | Macule ≥ 50 cm", "V Doxycycline 10 jours | Doxycycline 3 mois", "F Sérologie nécessaire au diagnostic | Diagnostic clinique sans sérologie")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("zoo-n3-pas1", "173-10", "maladies", "Pasteurellose", "truefalse", 2,
    "Morsure de chat avec douleur en quelques heures : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Morsure", "Chat"],
    "Diagnostic",
    "Pasteurellose : après morsure ou griffure (flore buccale du chat et du chien), incubation très courte : inflammation locale très douloureuse dans les 3-6 h après morsure, écoulement, lymphangite, fièvre modérée ; diagnostic clinique, prélèvement local ; amoxicilline (± acide clavulanique) ; vérifier la vaccination antitétanique et évaluer le risque rabique.",
    PILLY, saisie=vrai_faux("V Incubation de quelques heures | Incubation de 3 semaines", "V Douleur locale intense | Indolence caractéristique", "F Traitement par fluconazole | Traitement par amoxicilline")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("zoo-u3-lym1", "173-03", "sante-publique", "Zoonoses : la plus fréquente", "unique", 2,
    "France métropolitaine : maladie vectorielle à tiques la plus fréquente ?",
    ["Borréliose de Lyme"],
    ["Tique", "Épidémiologie"],
    "Maladie",
    "Zoonoses en France : borréliose de Lyme (maladie vectorielle la plus fréquente, transmise par Ixodes), pasteurellose (morsures), leptospirose, fièvre Q, toxoplasmose, échinococcoses, tularémie ; rage des mammifères terrestres : France indemne, mais risque de chauves-souris et d’animaux importés.",
    PILLY, saisie=unique("+Borréliose de Lyme", "Fièvre boutonneuse méditerranéenne", "Encéphalite à tiques", "Tularémie")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("zoo-ov1-lyme", "173-08", "biologie", "Paralysie faciale après piqûre de tique", "unique", 3,
    "Paralysie faciale périphérique, piqûre de tique il y a un mois : examen sanguin ?",
    ["Sérologie de Lyme"],
    ["Borrelia", "Neuroborréliose"],
    "Phase disséminée",
    "Maladie de Lyme : l’érythème migrant se diagnostique cliniquement, sans sérologie ; les formes disséminées (paralysie faciale, méningoradiculite, arthrite) imposent une sérologie (ELISA confirmée par Western blot) et, pour la neuroborréliose, une ponction lombaire avec index de synthèse intrathécale d’anticorps ; traitement par doxycycline ou ceftriaxone.",
    PILLY, saisie=unique("+Sérologie de Lyme", "Hémocultures", "Sérologie de la toxoplasmose", "Dosage de l’enzyme de conversion")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-173-01", "173-01", "maladies", "Zoonoses", "unique", 4,
    "Homme malade, impasse parasitaire : que signifie ce terme ?",
    ["Pas de transmission ultérieure"],
    ["Rage, tularémie", "Fin de chaîne"],
    "Diagnostic",
    "Dans une impasse, l’homme infecté ne contamine pas à son tour.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Pas de transmission ultérieure", "Maladie bénigne", "Guérison spontanée", "Transmission aérienne interdite")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-173-02", "173-01", "maladies", "Zoonoses", "unique", 7,
    "Quel nom donne-t-on à l’animal qui héberge durablement un agent infectieux ?",
    ["Réservoir"],
    ["Souvent sans signe", "Source pour l’homme"],
    "Diagnostic",
    "Le vecteur, lui, transporte.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Réservoir", "Vecteur", "Hôte paratonique", "Fomite")))
C(Carte("v70-173-03", "173-01", "maladies", "Zoonoses", "unique", 7,
    "Transmission entre animaux vertébrés : quel terme ?",
    ["Épizootie"],
    ["Équivalent animal d’une épidémie", "Grippe aviaire"],
    "Diagnostic",
    "Enzootie : présence permanente.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Épizootie", "Endémie", "Pandémie", "Nosocomie")))
C(Carte("v70-173-04", "173-01", "sante-publique", "Zoonoses", "unique", 7,
    "Concept « Une seule santé » : quels trois domaines réunit-il ?",
    ["Humain, animal, environnement"],
    ["One Health", "Antibiorésistance"],
    "Santé publique",
    "Porté par l’OMS et l’OMSA.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Humain, animal, environnement", "Corps, esprit, société", "Ville, hôpital, école", "Soin, recherche, industrie")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-173-05", "173-06", "sante-publique", "Lyme", "unique", 7,
    "Tique : après combien d’heures d’attache le risque augmente-t-il nettement ?",
    ["24 heures"],
    ["Retrait rapide au tire-tique", "Pas d’antibiotique préventif"],
    "Délai",
    "Surveiller un mois.",
    ("SPILF 2019 · Recommandations Borréliose de Lyme et autres maladies vectorielles à tiques. Med Mal Infect 2019;49:318-34", "https://doi.org/10.1016/j.medmal.2019.04.381"), saisie=unique("+24 heures", "5 minutes", "3 semaines", "10 jours")))
C(Carte("v70-173-06", "173-08", "signes", "Maladie de Lyme", "unique", 7,
    "Lyme tardive : quelle atteinte cutanée ?",
    ["Acrodermatite chronique atrophiante"],
    ["Peau en papier à cigarette", "Sérologie très positive"],
    "Sémiologie",
    "Doxycycline 28 jours.",
    ("SPILF 2019 · Recommandations Borréliose de Lyme et autres maladies vectorielles à tiques. Med Mal Infect 2019;49:318-34", "https://doi.org/10.1016/j.medmal.2019.04.381"), saisie=unique("+Acrodermatite chronique atrophiante", "Lupus discoïde", "Vitiligo", "Érythème noueux")))
C(Carte("v70-173-07", "173-12", "sante-publique", "Rage", "unique", 7,
    "Chien mordeur vivant : combien de jours de surveillance vétérinaire ?",
    ["15 jours"],
    ["Trois visites", "Certificats"],
    "Durée",
    "Mort suspecte : analyse de l’encéphale.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+15 jours", "24 heures", "3 mois", "1 an")))
C(Carte("v70-173-08", "173-13", "prises-en-charge", "Rage", "unique", 7,
    "Morsure suspecte de rage : premier geste local ?",
    ["Laver 15 minutes au savon"],
    ["Puis antiseptique", "Centre antirabique"],
    "Prise en charge",
    "Pas de suture immédiate.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Laver 15 minutes au savon", "Suturer", "Cautériser", "Poser un garrot")))
C(Carte("v70-173-09", "173-13", "medicaments", "Rage", "unique", 7,
    "Rage, exposition de grade III sans vaccin antérieur : que donner avec le vaccin ?",
    ["Immunoglobulines dans la plaie"],
    ["Jusqu’à J7", "20 UI/kg pour les humaines"],
    "Vaccination",
    "Déjà vacciné : vaccin seul.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Immunoglobulines dans la plaie", "Aciclovir", "Corticoïdes", "Sérum antitétanique seul")))
C(Carte("v70-173-10", "173-13", "sante-publique", "Rage", "unique", 7,
    "Rage déclarée : quel pronostic ?",
    ["Presque toujours mortelle"],
    ["Hydrophobie", "Traiter avant les signes"],
    "Santé publique",
    "Incubation : 1 à 3 mois.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Presque toujours mortelle", "Guérison habituelle", "Séquelles cutanées", "Rechutes bénignes")))
C(Carte("v70-173-11", "173-15", "sante-publique", "Toxoplasmose", "unique", 7,
    "Viande : quelle congélation tue les kystes de toxoplasme ?",
    ["−20 °C plusieurs jours"],
    ["Alternative à la cuisson", "Femme enceinte"],
    "Durée",
    "Fumage : insuffisant.",
    ("ANOFEL · Parasitologie et mycologie médicales, toxoplasmose, échinococcoses, leishmanioses", "https://anofel.net"), saisie=unique("+−20 °C plusieurs jours", "4 °C une nuit", "0 °C une heure", "−2 °C deux jours")))
C(Carte("v70-173-12", "173-16", "medicaments", "Toxoplasmose", "unique", 7,
    "Toxoplasmose cérébrale du sidéen : quel traitement ?",
    ["Pyriméthamine et sulfadiazine"],
    ["Acide folinique", "Six semaines"],
    "Repère",
    "Amélioration attendue en 10 à 14 jours.",
    ("ANOFEL · Parasitologie et mycologie médicales, toxoplasmose, échinococcoses, leishmanioses", "https://anofel.net"), saisie=unique("+Pyriméthamine et sulfadiazine", "Amphotéricine B", "Ganciclovir", "Rifampicine et isoniazide")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-173-13", "173-07", "signes", "Lyme", "unique", 7,
    "Lyme : quel délai pour la phase secondaire disséminée ?",
    ["Semaines à mois"],
    ["Paralysie faciale, BAV, arthrite", "Après la morsure"],
    "Sémiologie",
    "Sérologie en deux temps.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Semaines à mois", "Quelques heures", "Le jour même", "Plus de 20 ans")))
C(Carte("v71-173-01", "173-09", "medicaments", "Lyme de l’enfant", "unique", 7,
    "Érythème migrant de l’enfant : à partir de quel poids la doxycycline est-elle privilégiée ?",
    ["20 kg"],
    ["Possible avant 8 ans", "Traitement court"],
    "Poids",
    "HAS 2025 : doxycycline 4 mg/kg/j pendant 10 jours, même avant 8 ans ; en dessous de 20 kg, amoxicilline en suspension buvable pendant 14 jours.",
    ("HAS, 2025", "https://www.has-sante.fr/upload/docs/application/pdf/2025-02/fiche_pratique_-_antibiotherapie_recommandee_dans_la_borreliose_de_lyme.pdf"), saisie=unique("+20 kg", "5 kg", "40 kg", "60 kg")))
C(Carte("v71-173-02", "173-09", "medicaments", "Arthrite de Lyme", "unique", 8,
    "Arthrite de Lyme : quelle durée de doxycycline ?",
    ["28 jours"],
    ["Monoarthrite du genou", "PCR sur liquide articulaire"],
    "Durée",
    "HAS 2025 : 28 jours pour l’arthrite, 14 jours pour des érythèmes multiples ou une neuroborréliose récente, 10 jours pour un érythème isolé.",
    ("HAS, 2025", "https://www.has-sante.fr/upload/docs/application/pdf/2025-02/fiche_pratique_-_antibiotherapie_recommandee_dans_la_borreliose_de_lyme.pdf"), saisie=unique("+28 jours", "3 jours", "10 jours", "6 mois")))
C(Carte("v71-173-03", "173-02", "germes", "Réservoir de la leptospirose", "unique", 5,
    "Leptospirose : quel animal est le principal réservoir ?",
    ["Rat"],
    ["Eau douce souillée", "Urines"],
    "Réservoir",
    "Les rongeurs éliminent les leptospires dans leurs urines ; l’homme se contamine par la peau lésée ou les muqueuses au contact de l’eau douce.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Rat", "Chat", "Renard", "Pigeon")))
C(Carte("v71-173-04", "173-02", "germes", "Réservoir de la tularémie", "unique", 7,
    "Tularémie : quel gibier contamine classiquement le chasseur ?",
    ["Lièvre"],
    ["Dépeçage", "Ulcération et adénopathie"],
    "Animal",
    "Francisella tularensis se transmet par contact avec un lièvre infecté, par une tique ou par inhalation. Doxycycline ou ciprofloxacine.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Lièvre", "Faisan", "Sanglier", "Canard")))
C(Carte("v71-173-05", "173-11", "germes", "Réservoir de la fièvre Q", "unique", 7,
    "Fièvre Q : quels animaux d’élevage sont le principal réservoir ?",
    ["Chèvres et moutons"],
    ["Mise bas", "Aérosols"],
    "Réservoir",
    "Coxiella burnetii est très abondante dans les produits de mise bas ; elle se transmet surtout par inhalation, parfois à distance.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Chèvres et moutons", "Poules et dindes", "Porcs et sangliers", "Chevaux et ânes")))
C(Carte("v71-173-06", "173-01", "sante-publique", "Un mot pour la rage et la brucellose", "unique", 1,
    "Rage, brucellose, psittacose : que désigne le mot qui les rassemble ?",
    ["Infection transmise de l’animal à l’homme"],
    ["Zoonose", "Vertébrés"],
    "Définition",
    "Le mot est zoonose.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Infection transmise de l’animal à l’homme", "Infection transmise par l’eau et les aliments", "Maladie propre aux élevages", "Allergie aux poils")))
C(Carte("v71-173-07", "173-01", "mecanismes", "Sans danger pour l’entourage", "unique", 2,
    "Homme atteint d’échinococcose : pourquoi ses proches ne risquent-ils rien ?",
    ["Pas de transmission ultérieure"],
    ["Impasse parasitaire", "Cycle interrompu"],
    "Raison",
    "Le cycle du parasite s’arrête chez lui.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Pas de transmission ultérieure", "Immunité de toute la famille", "Parasite détruit par le foie", "Vaccination obligatoire")))
C(Carte("v71-173-08", "173-01", "mecanismes", "L’hôte de l’ombre", "unique", 2,
    "Que représente la chauve-souris pour le virus Ebola ?",
    ["Réservoir"],
    ["Porteur sans symptôme", "Persistance du virus"],
    "Rôle",
    "Elle porte le virus sans tomber malade.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Réservoir", "Vecteur", "Hôte accidentel sans importance", "Impasse parasitaire")))
C(Carte("v71-173-09", "173-01", "sante-publique", "Une flambée dans les élevages", "unique", 2,
    "Grippe aviaire décimant des volailles : comment nommer cette flambée ?",
    ["Épizootie"],
    ["Vertébrés touchés", "Barrières sanitaires"],
    "Terme",
    "L’abattage des élevages vise à la contenir.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Épizootie", "Pandémie", "Endémie humaine", "Infection nosocomiale")))
C(Carte("v71-173-10", "173-01", "sante-publique", "Trois mondes, une santé", "unique", 1,
    "Approche One Health contre l’antibiorésistance : quels secteurs associer ?",
    ["Humain, animal, environnement"],
    ["Médecins et vétérinaires", "Écosystèmes"],
    "Secteurs",
    "Médecins, vétérinaires et écologues y travaillent ensemble.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Humain, animal, environnement", "École, police, justice", "Hôpital, ville, industrie du médicament", "Air, eau, sol")))
C(Carte("v71-173-11", "173-02", "germes", "La maladie du dépeceur", "unique", 1,
    "Quel gibier transmet la tularémie à celui qui le dépèce ?",
    ["Lièvre"],
    ["Gants", "Francisella"],
    "Gibier",
    "Des gants suffisent souvent à se protéger.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Lièvre", "Sanglier", "Chevreuil", "Canard sauvage")))
C(Carte("v71-173-12", "173-11", "germes", "Un nuage invisible", "unique", 2,
    "Agneaux nés la semaine dernière, pneumopathie de l’éleveur : comment Coxiella l’a-t-elle infecté ?",
    ["Inhalation d’aérosols de mise bas"],
    ["Placenta très riche en germes", "Vent et poussières"],
    "Transmission",
    "Le vent peut porter les poussières à distance.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Inhalation d’aérosols de mise bas", "Piqûre de tique systématique", "Contact avec un chat", "Eau de boisson")))
C(Carte("v71-173-13", "173-11", "germes", "Un troupeau à risque", "unique", 1,
    "Hépatite fébrile d’un vétérinaire rural, Coxiella positive : quels animaux soignait-il surtout ?",
    ["Chèvres et moutons"],
    ["Avortements dans le troupeau", "Fromagerie"],
    "Réservoir",
    "Les avortements du troupeau doivent alerter.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Chèvres et moutons", "Pigeons et perruches", "Chats et chiens", "Porcs et sangliers")))
C(Carte("v71-173-14", "173-13", "medicaments", "Des anticorps là où ça saigne", "unique", 3,
    "Griffure profonde de chauve-souris, jamais vacciné : que recevoir en plus du vaccin ?",
    ["Immunoglobulines dans la plaie"],
    ["Grade III", "Une fois, à J0"],
    "Complément",
    "Elles couvrent les jours avant la réponse vaccinale.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Immunoglobulines dans la plaie", "Aciclovir intraveineux", "Interféron sous-cutané", "Corticoïdes locaux")))
C(Carte("v71-173-15", "173-13", "complications", "Trop tard pour vacciner", "unique", 1,
    "Hydrophobie et agitation un mois après une morsure : quelle issue attendre ?",
    ["Presque toujours mortelle"],
    ["Encéphalite", "Aucun antiviral efficace"],
    "Issue",
    "D’où l’importance du vaccin avant les signes.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Presque toujours mortelle", "Guérison en un mois", "Passage à la chronicité", "Séquelles motrices légères")))
C(Carte("v71-173-16", "173-13", "prises-en-charge", "Le robinet avant le vaccin", "unique", 1,
    "Chien errant, plaie du mollet au Maroc : que faire sur place ?",
    ["Laver 15 minutes au savon"],
    ["Virus sensible au détergent", "Antiseptique ensuite"],
    "Geste",
    "Le savon inactive l’enveloppe du virus.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Laver 15 minutes au savon", "Suturer la plaie", "Poser un garrot", "Cautériser au fer")))
C(Carte("v71-173-17", "173-16", "biologie", "Une rencontre qui n’est pas d’hier", "unique", 3,
    "Femme enceinte, IgM anti-toxoplasme, avidité forte : que conclure ?",
    ["Infection de plus de 4 mois"],
    ["IgM parfois persistantes", "Terme de la grossesse à comparer"],
    "Conclusion",
    "Les IgM peuvent persister plus d’un an.",
    ("ANOFEL · Parasitologie et mycologie médicales, toxoplasmose, échinococcoses, leishmanioses", "https://anofel.net"), saisie=unique("+Infection de plus de 4 mois", "Infection de la semaine", "Absence d’immunité", "Réaction vaccinale")))
C(Carte("v71-173-18", "173-16", "medicaments", "Deux antifoliques contre un abcès", "unique", 2,
    "Abcès cérébraux en cocarde, moins de 100 CD4 : quelle association débuter ?",
    ["Pyriméthamine et sulfadiazine"],
    ["Acide folinique", "Réponse en deux semaines"],
    "Association",
    "On ajoute de l’acide folinique contre la cytopénie.",
    ("ANOFEL · Parasitologie et mycologie médicales, toxoplasmose, échinococcoses, leishmanioses", "https://anofel.net"), saisie=unique("+Pyriméthamine et sulfadiazine", "Isoniazide et rifampicine", "Amphotéricine et flucytosine", "Ceftriaxone et métronidazole")))
C(Carte("v71-173-19", "173-05", "imagerie", "Des étoiles dans le ganglion", "unique", 3,
    "Bartonellose ganglionnaire : que décrit l’anatomopathologiste ?",
    ["Granulome avec micro-abcès"],
    ["Coloration argentique", "Aspect stellaire"],
    "Aspect",
    "La PCR du tissu confirme le germe.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Granulome avec micro-abcès", "Cellules de Reed-Sternberg", "Nécrose caséeuse", "Hyperplasie folliculaire simple")))
C(Carte("v71-173-20", "173-05", "sante-publique", "Patience plutôt qu’antibiotique", "unique", 2,
    "Lymphadénite à Bartonella d’un adulte sain : quelle évolution sans traitement ?",
    ["Spontanément favorable"],
    ["Guérison en deux à quatre mois", "Azithromycine facultative"],
    "Évolution",
    "L’azithromycine accélère la fonte du ganglion.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Spontanément favorable", "Fistule constante", "Lymphome secondaire", "Septicémie mortelle")))
C(Carte("v71-173-21", "173-08", "complications", "Une peau en papier à cigarette", "unique", 7,
    "Borrelia afzelii : quelle dermatose tardive des membres ?",
    ["Acrodermatite chronique atrophiante"],
    ["Mois ou années", "IgG très élevées"],
    "Dermatose",
    "Elle se traite par un mois de doxycycline.",
    ("SPILF 2019 · Recommandations Borréliose de Lyme et autres maladies vectorielles à tiques. Med Mal Infect 2019;49:318-34", "https://doi.org/10.1016/j.medmal.2019.04.381"), saisie=unique("+Acrodermatite chronique atrophiante", "Érythème migrant", "Lymphocytome borrélien", "Dermatite herpétiforme")))
C(Carte("v71-173-22", "173-06", "seuils", "Le tour du corps le soir", "unique", 7,
    "Retour de forêt : dans quel délai retirer une tique pour éviter Lyme ?",
    ["Avant 24 heures"],
    ["Tire-tique", "Ni éther ni huile"],
    "Délai",
    "Le risque existe avant, mais il reste faible.",
    ("SPILF 2019 · Recommandations Borréliose de Lyme et autres maladies vectorielles à tiques. Med Mal Infect 2019;49:318-34", "https://doi.org/10.1016/j.medmal.2019.04.381"), saisie=unique("+Avant 24 heures", "Avant 7 jours", "Avant 15 jours", "Avant 30 jours")))
C(Carte("v71-173-23", "173-15", "prises-en-charge", "Rosé sans danger", "unique", 7,
    "Agneau rosé et grossesse : quelle alternative à la cuisson à cœur ?",
    ["−20 °C plusieurs jours"],
    ["Kystes tissulaires", "Séronégative"],
    "Alternative",
    "Le réfrigérateur ne tue pas les kystes.",
    ("ANOFEL · Parasitologie et mycologie médicales, toxoplasmose, échinococcoses, leishmanioses", "https://anofel.net"), saisie=unique("+−20 °C plusieurs jours", "4 °C une semaine", "Vinaigre pendant 24 heures", "Salaison d’une nuit")))
C(Carte("v71-173-24", "173-14", "biologie", "Deux tubes avant le bloc", "unique", 4,
    "Sérologie de toxoplasmose : qui tester avant une greffe ?",
    ["Le donneur et le receveur"],
    ["Risque de réactivation", "Cotrimoxazole ensuite"],
    "Personnes",
    "Le risque est maximal si le greffon vient d’un sujet immunisé.",
    ("ANOFEL · Parasitologie et mycologie médicales, toxoplasmose, échinococcoses, leishmanioses", "https://anofel.net"), saisie=unique("+Le donneur et le receveur", "Le receveur et son conjoint", "Les soignants du bloc", "Les enfants du receveur")))
C(Carte("v71-173-25", "173-12", "prises-en-charge", "Quinze jours sous surveillance", "unique", 7,
    "Griffure par un chat errant capturé : combien de jours l’observer ?",
    ["15 jours"],
    ["Trois visites vétérinaires", "Rage"],
    "Durée",
    "Un animal resté sain sur cette période n’était pas contagieux.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+15 jours", "3 jours", "40 jours", "180 jours")))
C(Carte("v71-173-26", "173-09", "medicaments", "Un genou de randonneur", "unique", 8,
    "Arthrite de Lyme du genou : quel antibiotique oral pendant 28 jours ?",
    ["La doxycycline"],
    ["Sérologie positive", "Épanchement"],
    "Antibiotique",
    "Un érythème migrant se traite deux fois moins longtemps.",
    ("HAS 2025 · Antibiothérapie recommandée dans la borréliose de Lyme", "https://www.has-sante.fr/upload/docs/application/pdf/2025-02/fiche_pratique_-_antibiotherapie_recommandee_dans_la_borreliose_de_lyme.pdf"), saisie=unique("+La doxycycline", "La ciprofloxacine", "La clindamycine", "Le métronidazole")))
C(Carte("v71-173-27", "173-10", "maladies", "En quelques heures", "unique", 6,
    "Morsure de chat à midi, main très douloureuse au dîner : quelle infection ?",
    ["Pasteurellose"],
    ["Incubation de 3 à 6 heures", "Amoxicilline"],
    "Infection",
    "La maladie des griffes du chat met une à trois semaines à apparaître.",
    ("CMIT · E. Pilly, item 173 Zoonoses", "https://www.infectiologie.com"), saisie=unique("+Pasteurellose", "Maladie des griffes du chat", "Tétanos", "Rage")))
C(Carte("v71-173-28", "173-08", "biologie", "Pas de prise de sang", "unique", 6,
    "Tache rouge qui s’élargit depuis une piqûre de tique : quelle sérologie demander ?",
    ["Aucune, diagnostic clinique"],
    ["Souvent négative à ce stade", "Doxycycline ou amoxicilline"],
    "Réponse",
    "Une sérologie se discute aux stades plus tardifs.",
    ("SPILF 2019 · Recommandations Borréliose de Lyme et autres maladies vectorielles à tiques. Med Mal Infect 2019;49:318-34", "https://doi.org/10.1016/j.medmal.2019.04.381"), saisie=unique("+Aucune, diagnostic clinique", "Une sérologie avant de traiter", "Un Western blot seul", "Une PCR de la tique")))
