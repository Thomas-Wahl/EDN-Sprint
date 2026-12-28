"""Item 159 · Tuberculose de l’adulte et de l’enfant."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

PILLY = ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com")
HCSP = ("HCSP · Enquête autour d’un cas de tuberculose, recommandations pratiques, 2013", "https://www.hcsp.fr")
OMS = ("OMS · Rapport mondial sur la tuberculose", "https://www.who.int/teams/global-tuberculosis-programme/tb-reports")
SPF = ("Santé publique France · Tuberculose, données épidémiologiques", "https://www.santepubliquefrance.fr")
CAL = ("Ministère de la Santé · Calendrier des vaccinations, BCG", "https://sante.gouv.fr/prevention-en-sante/preserver-sa-sante/vaccination/calendrier-vaccinal")

LOT = Lot(items=[159], theme={159: "infectio"}, icone={159: "lungs"}, etiquette={159: "Tuberculose"})
C = LOT.cartes.append

C(Carte("tbc-epid", "159-01", "sante-publique", "Épidémiologie de la tuberculose", "truefalse", 2,
    "Épidémiologie de la tuberculose : vrai ou faux ?",
    ["Environ 10 millions de cas par an dans le monde ; environ 5 000 en France ; MDR rare en France"],
    ["Île-de-France, Guyane, Mayotte", "Précarité"],
    "Inégalités",
    "Dans le monde, environ 10 millions de nouveaux cas et plus d’un million de décès par an, surtout en Asie et en Afrique. En France, environ 5 000 cas par an (7 à 8 pour 100 000), plus fréquents en Île-de-France, en Guyane et à Mayotte, chez les personnes nées en pays de forte endémie, en situation de précarité, de détention. La multirésistance (résistance à l’isoniazide et à la rifampicine) concerne environ 2 % des cas en France, bien davantage en Europe de l’Est et en Asie centrale.",
    OMS, saisie=vrai_faux("V Environ 5 000 cas par an en France | Environ 50 000 cas par an en France", "V La multirésistance associe isoniazide et rifampicine | La multirésistance associe éthambutol et pyrazinamide", "F La multirésistance concerne la moitié des cas en France | La multirésistance reste rare en France", "V L’Île-de-France est plus touchée | L’Île-de-France est moins touchée")))
C(Carte("tbc-micro", "159-02", "germes", "Mycobactéries", "multi", 2,
    "Caractéristiques microbiologiques de Mycobacterium tuberculosis ?",
    ["Bacille acido-alcoolo-résistant, aérobie, intracellulaire, croissance lente, transmission aérienne"],
    ["Coloration spéciale", "Complexe tuberculosis"],
    "BAAR",
    "La tuberculose est due aux mycobactéries du complexe tuberculosis (M. tuberculosis surtout, M. bovis, M. africanum). Bacille acido-alcoolo-résistant (coloration de Ziehl-Neelsen ou auramine), aérobie strict, à multiplication intracellulaire et lente (culture en 3 à 6 semaines sur milieu solide, plus rapide en milieu liquide). Transmission interhumaine aérienne par les gouttelettes émises par un patient bacillifère.",
    PILLY, saisie=multiple("+Acido-alcoolo-résistant", "Croissance rapide en 24 heures", "+Transmission aérienne", "+Coloration de Ziehl-Neelsen", "Coloration de Gram positive habituelle", "Culture en 24 heures")))
C(Carte("tbc-fdr", "159-03", "etiologies", "Facteurs de risque", "sort", 2,
    "Facteur d’exposition ou facteur de progression vers la maladie ?",
    ["Exposition : pays d’endémie, précarité, prison ; progression : VIH, anti-TNF, diabète, âge < 5 ans"],
    ["Contamination", "Immunité"],
    "Risque",
    "Facteurs d’exposition (risque d’infection) : naissance ou séjour en pays de forte endémie, précarité et sans-abrisme, détention, contact avec un cas, professions de santé. Facteurs de progression de l’infection latente vers la maladie : infection par le VIH, immunosuppresseurs (anti-TNF, corticoïdes, transplantation), diabète, insuffisance rénale chronique, dénutrition, alcool, tabac, silicose, âge inférieur à 5 ans, infection récente (moins de 2 ans).",
    PILLY, saisie=tri("Exposition", "Progression vers la maladie", a=["Migration récente depuis un pays d’endémie", "Détention", "Sans-abrisme"], b=["Infection par le VIH", "Traitement anti-TNF", "Âge inférieur à 5 ans"])))
C(Carte("tbc-evolution", "159-04", "mecanismes", "Histoire naturelle", "order", 2,
    "Ordonne les étapes de l’histoire naturelle de la tuberculose.",
    ["Contamination, primo-infection, infection latente, tuberculose maladie (10 %)"],
    ["Dans les 2 ans", "90 % restent latents"],
    "Évolution",
    "Après contamination aérienne, la primo-infection (souvent asymptomatique) aboutit le plus souvent à une infection tuberculeuse latente (bacilles quiescents contrôlés par l’immunité, non contagieuse). Environ 10 % des sujets infectés développeront une tuberculose maladie au cours de la vie, la moitié dans les 2 ans, davantage en cas d’immunodépression. La dissémination hématogène peut donner une miliaire ou des localisations extrapulmonaires.",
    PILLY, saisie=ordre("Contamination aérienne", "Primo-infection", "Infection tuberculeuse latente", "Réactivation en tuberculose maladie")))
C(Carte("tbc-itl-maladie", "159-04", "maladies", "Infection latente ou maladie", "sort", 2,
    "Infection tuberculeuse latente ou tuberculose maladie ?",
    ["Latente : asymptomatique, non contagieuse, radio normale ; maladie : symptômes, lésions, contagieuse"],
    ["IGRA positif dans les deux", "Bacilles"],
    "Contagiosité",
    "Infection tuberculeuse latente : sujet asymptomatique, radiographie normale, IDR ou IGRA positif, non contagieux ; traitement préventif selon le risque. Tuberculose maladie : symptômes, lésions radiologiques, présence de bacilles dans les prélèvements, contagieuse si pulmonaire ; quadrithérapie. L’IDR et l’IGRA ne distinguent pas les deux situations.",
    PILLY, saisie=tri("Infection latente", "Tuberculose maladie", a=["Radiographie normale", "Non contagieuse", "Asymptomatique"], b=["Caverne apicale", "Bacilles à l’examen direct", "Toux et amaigrissement"])))
C(Carte("tbc-igra", "159-05", "biologie", "Indications de l’IDR et de l’IGRA", "multi", 2,
    "Indications d’un test IGRA ou d’une IDR à la tuberculine ?",
    ["Dépistage d’une infection latente : sujets contacts, avant biothérapie, migrants enfants"],
    ["Pas pour la maladie", "IGRA si BCG"],
    "Latente",
    "IDR et IGRA servent au diagnostic de l’infection tuberculeuse latente : enquête autour d’un cas (sujets contacts), bilan avant traitement par anti-TNF ou autre immunosuppresseur, infection par le VIH, migrants (notamment enfants) venant de pays d’endémie, embauche des professionnels exposés (test de référence). Ils ne permettent pas de diagnostiquer ni d’éliminer une tuberculose maladie. L’IGRA n’est pas influencé par le BCG ; l’IDR reste utilisée chez le jeune enfant.",
    HCSP, saisie=multiple("+Sujet contact d’un cas", "+Avant un traitement anti-TNF", "Entorse de cheville", "+Enfant migrant d’un pays d’endémie", "Confirmer une tuberculose pulmonaire", "Éliminer une méningite tuberculeuse")))
C(Carte("tbc-primo", "159-06", "signes", "Primo-infection patente", "multi", 3,
    "Signes d’une primo-infection tuberculeuse patente ?",
    ["Fièvre, AEG, érythème noueux, kérato-conjonctivite phlycténulaire, adénopathie médiastinale, virage"],
    ["Enfant", "Souvent asymptomatique"],
    "Primo-infection",
    "La primo-infection est asymptomatique dans 90 % des cas (simple virage de l’IDR ou de l’IGRA). Forme patente : fièvre modérée, asthénie, amaigrissement, érythème noueux, kérato-conjonctivite phlycténulaire, adénopathie hilaire ou médiastinale (complexe primaire avec chancre d’inoculation pulmonaire), parfois compression bronchique chez l’enfant.",
    PILLY, saisie=multiple("+Érythème noueux", "Adénopathie inguinale", "+Fièvre modérée", "+Kérato-conjonctivite phlycténulaire", "Caverne apicale", "Hémoptysie massive")))
C(Carte("tbc-maladie", "159-07", "signes", "Tuberculose pulmonaire maladie", "multi", 1,
    "Signes de tuberculose pulmonaire maladie ?",
    ["Toux > 3 semaines, fièvre vespérale, sueurs nocturnes, amaigrissement, hémoptysie"],
    ["Installation progressive", "Terrain"],
    "Subaigu",
    "Tuberculose pulmonaire : installation progressive sur plusieurs semaines d’une toux prolongée (plus de 3 semaines), productive, parfois d’hémoptysies, avec altération de l’état général (asthénie, anorexie, amaigrissement), fébricule vespérale et sueurs nocturnes. L’examen pulmonaire est souvent pauvre.",
    PILLY, saisie=multiple("+Toux de plus de trois semaines", "+Sueurs nocturnes", "+Amaigrissement", "Prurit généralisé", "Début brutal en quelques heures", "Fièvre à 40 °C avec frissons isolée")))
C(Carte("tbc-extrapulm", "159-08", "maladies", "Tuberculoses extrapulmonaires", "match", 2,
    "Associe chaque localisation extrapulmonaire à sa présentation.",
    ["Ganglionnaire cervicale, pleurale lymphocytaire, mal de Pott, méningite basilaire, miliaire"],
    ["Fréquentes chez l’immunodéprimé", "Toujours rechercher le poumon"],
    "Localisation",
    "Localisations extrapulmonaires : ganglionnaire (la plus fréquente, adénopathies cervicales froides pouvant se fistuliser), pleurale (pleurésie exsudative lymphocytaire), ostéo-articulaire (mal de Pott, spondylodiscite thoracique ou lombaire), méningée (méningite lymphocytaire hypoglycorachique, atteinte des nerfs crâniens), urogénitale (leucocyturie aseptique), péritonéale, péricardique, miliaire (dissémination hématogène, micronodules diffus).",
    PILLY, saisie=appariement(("Adénopathie cervicale froide fistulisée", "Tuberculose ganglionnaire"), ("Spondylodiscite thoracique", "Mal de Pott"), ("Méningite lymphocytaire hypoglycorachique", "Méningite tuberculeuse"), ("Leucocyturie aseptique", "Tuberculose urogénitale"), ("Micronodules diffus des deux champs", "Miliaire tuberculeuse"))))
C(Carte("tbc-examens", "159-09", "biologie", "Diagnostic microbiologique", "multi", 1,
    "Examens devant une suspicion de tuberculose pulmonaire ?",
    ["Trois prélèvements respiratoires : examen direct, culture, PCR ; radiographie, sérologie VIH"],
    ["Tubages gastriques", "Sensibilité"],
    "Répétés",
    "Examens : prélèvements respiratoires répétés 3 jours de suite (expectorations, ou tubages gastriques le matin à jeun, crachats induits, fibroscopie avec lavage broncho-alvéolaire), avec examen direct (BAAR), culture et antibiogramme, PCR (identification et recherche de résistance à la rifampicine) ; radiographie thoracique, scanner si doute ; sérologie VIH systématique ; bilan préthérapeutique (transaminases, créatinine, uricémie, examen ophtalmologique, test de grossesse).",
    PILLY, saisie=multiple("+Trois prélèvements respiratoires", "+Culture avec antibiogramme", "Sérologie tuberculeuse", "+Sérologie VIH", "IGRA pour confirmer la maladie", "Hémocultures standards")))
C(Carte("tbc-radio", "159-10", "imagerie", "Radiographie de tuberculose", "single", 1,
    "Radiographie : opacités excavées et nodules des sommets. Diagnostic à évoquer ?",
    ["Tuberculose pulmonaire"],
    ["Lobes supérieurs", "Caverne"],
    "Sommets",
    "La tuberculose pulmonaire commune touche préférentiellement les segments apicaux et postérieurs des lobes supérieurs et le segment apical des lobes inférieurs : infiltrats, nodules, opacités excavées (cavernes), parfois rétractiles. Une miliaire donne des micronodules diffus.",
    PILLY, saisie=unique("+Tuberculose pulmonaire", "Pneumocoque", "Œdème pulmonaire", "Pneumothorax")))
C(Carte("tbc-scanner", "159-11", "imagerie", "Scanner de tuberculose", "multi", 3,
    "Signes scanographiques d’une tuberculose pulmonaire active ?",
    ["Micronodules centrolobulaires en arbre en bourgeons, cavernes, adénopathies nécrotiques"],
    ["Dissémination bronchogène", "Lobes supérieurs"],
    "Atteinte bronchiolaire",
    "Au scanner thoracique, la tuberculose active donne des micronodules centrolobulaires et des images en arbre en bourgeons (dissémination bronchogène), des nodules et condensations, des cavernes à paroi épaisse, des adénopathies médiastinales à centre nécrotique (hypodense), parfois un épanchement pleural ; micronodules diffus de répartition aléatoire dans la miliaire.",
    PILLY, saisie=multiple("+Arbre en bourgeons", "+Cavernes", "+Adénopathies à centre nécrotique", "Calcifications pleurales", "Verre dépoli bilatéral périphérique isolé", "Rayon de miel basal")))
C(Carte("tbc-ttt", "159-12", "medicaments", "Traitement de la tuberculose", "slider", 1,
    "Durée totale du traitement d’une tuberculose pulmonaire sensible ?",
    ["6 mois"],
    ["Quadrithérapie 2 mois", "Bithérapie 4 mois"],
    "Mois",
    "Tuberculose sensible : quadrithérapie isoniazide, rifampicine, pyrazinamide, éthambutol pendant 2 mois, puis bithérapie isoniazide et rifampicine pendant 4 mois, soit 6 mois au total (prolongée à 9 à 12 mois pour les formes méningées et osseuses). L’éthambutol est arrêté dès que la sensibilité à l’isoniazide est connue. Corticoïdes associés dans la méningite et la péricardite.",
    PILLY, saisie=curseur("Durée (mois)", 6, 1, 24, 1, "mois")))
C(Carte("tbc-principes", "159-12", "prises-en-charge", "Principes du traitement", "multi", 2,
    "Principes généraux du traitement de la tuberculose maladie ?",
    ["Association d’antibiotiques, durée prolongée, observance, déclaration, ALD, adaptation à l’antibiogramme"],
    ["Prévenir les résistances", "Rythme"],
    "Observance",
    "Principes : association de plusieurs antituberculeux pour éviter la sélection de mutants résistants, durée prolongée (bacilles à croissance lente), prise unique quotidienne à jeun, observance (éducation, prise supervisée si besoin), adaptation à l’antibiogramme, prise en charge à 100 % (ALD), déclaration obligatoire, isolement initial, enquête autour du cas, prise en charge sociale.",
    PILLY, saisie=multiple("+Association d’antibiotiques", "Prise matin et soir fractionnée", "+Prise en charge à 100 %", "+Adaptation à l’antibiogramme", "Monothérapie de 3 mois", "Arrêt dès la disparition de la toux")))
C(Carte("tbc-administration", "159-13", "medicaments", "Administration des antituberculeux", "truefalse", 3,
    "Administration des antituberculeux : vrai ou faux ?",
    ["Une prise le matin à jeun, formes combinées, posologie selon le poids"],
    ["Observance", "Vitamine B6"],
    "À jeun",
    "Les antituberculeux se prennent en une prise unique quotidienne, le matin à jeun, à posologie adaptée au poids, de préférence sous forme combinée (associations fixes) pour améliorer l’observance. La vitamine B6 prévient la neuropathie de l’isoniazide chez les sujets à risque (alcool, dénutrition, grossesse, diabète, VIH). Une prise supervisée peut être organisée si l’observance est incertaine.",
    PILLY, saisie=vrai_faux("V La prise est unique le matin à jeun | La prise est fractionnée en trois fois au cours des repas", "V Les formes combinées favorisent l’observance | Les formes combinées nuisent à l’observance", "F La dose est identique quel que soit le poids | La dose est adaptée au poids", "V La vitamine B6 prévient la neuropathie | La vitamine B6 prévient l’hépatite")))
C(Carte("tbc-toxicite", "159-14", "medicaments", "Effets des antituberculeux", "match", 1,
    "Associe chaque antituberculeux à son effet indésirable caractéristique.",
    ["Isoniazide : neuropathie ; rifampicine : inducteur, urines orange ; pyrazinamide : hyperuricémie ; éthambutol : névrite optique"],
    ["Hépatotoxicité commune", "Examen ophtalmologique"],
    "Toxicité",
    "Isoniazide : hépatite, neuropathie périphérique (prévention par vitamine B6), troubles neuropsychiques. Rifampicine : puissant inducteur enzymatique (inefficacité des contraceptifs oraux, des AVK, des antirétroviraux, des corticoïdes), coloration orange des urines, larmes et lentilles, hépatite, réactions immunoallergiques. Pyrazinamide : hépatotoxicité, hyperuricémie. Éthambutol : névrite optique rétrobulbaire (dyschromatopsie rouge-vert), examen ophtalmologique initial et suivi, adaptation à la fonction rénale. Surveillance des transaminases.",
    PILLY, saisie=appariement(("Isoniazide", "Neuropathie périphérique"), ("Rifampicine", "Coloration orange des urines"), ("Pyrazinamide", "Hyperuricémie"), ("Éthambutol", "Névrite optique rétrobulbaire"))))
C(Carte("tbc-rifampicine", "159-14", "medicaments", "Interactions de la rifampicine", "multi", 2,
    "Conséquences de l’induction enzymatique par la rifampicine ?",
    ["Inefficacité de la pilule, des AVK, des antirétroviraux, des corticoïdes"],
    ["Femme en âge de procréer", "Adapter les doses"],
    "Inducteur",
    "La rifampicine, puissant inducteur du cytochrome P450, diminue l’efficacité de nombreux médicaments : contraceptifs hormonaux (contraception mécanique nécessaire), AVK (surveillance rapprochée de l’INR), antirétroviraux (inhibiteurs de protéase notamment), corticoïdes, anticalciques, antiépileptiques, méthadone, immunosuppresseurs.",
    PILLY, saisie=multiple("+Contraception orale inefficace", "+Baisse de l’INR sous AVK", "+Interaction avec les antirétroviraux", "Hausse de l’effet des corticoïdes", "Potentialisation des AVK", "Surdosage en méthadone")))
C(Carte("tbc-isolement", "159-15", "prises-en-charge", "Isolement du patient", "multi", 1,
    "Mesures d’isolement d’un patient bacillifère hospitalisé ?",
    ["Chambre seule porte fermée, masque FFP2 pour les soignants, masque chirurgical pour le patient"],
    ["Transmission aérienne", "Durée"],
    "Air",
    "Isolement respiratoire de type air : chambre individuelle porte fermée (idéalement en pression négative), masque FFP2 pour les soignants et visiteurs, masque chirurgical pour le patient lors de ses déplacements, limitation des sorties. Levée généralement après 2 à 3 semaines de traitement efficace avec amélioration clinique (critères plus stricts en cas de multirésistance ou de contact avec des immunodéprimés).",
    HCSP, saisie=multiple("Chambre double porte ouverte", "+Masque FFP2 pour les soignants", "+Masque chirurgical pour le patient qui sort", "+Levée après plusieurs semaines de traitement efficace", "Masque chirurgical pour les soignants", "Isolement contact")))
C(Carte("tbc-contacts", "159-15", "prises-en-charge", "Enquête autour d’un cas", "truefalse", 2,
    "Enquête autour d’un cas de tuberculose : vrai ou faux ?",
    ["Organisée par le CLAT ; IGRA 8 semaines après le dernier contact ; enfant < 5 ans traité d’emblée"],
    ["Cercles concentriques", "Radiographie"],
    "CLAT",
    "L’enquête autour d’un cas est organisée par le centre de lutte antituberculeuse (CLAT), par cercles concentriques selon l’exposition. Contacts : examen clinique, radiographie thoracique, IGRA ou IDR 8 semaines après le dernier contact. Les enfants de moins de 5 ans et les immunodéprimés sont évalués sans délai et reçoivent un traitement préventif même si le test initial est négatif. Une infection latente est traitée (isoniazide 6 à 9 mois, ou isoniazide et rifampicine 3 mois).",
    HCSP, saisie=vrai_faux("V Le CLAT organise l’enquête | Le médecin traitant organise l’enquête", "V Le test est fait 8 semaines après le dernier contact | Le test est fait le lendemain du dernier contact", "F L’enfant de 2 ans attend le résultat avant traitement | L’enfant de 2 ans reçoit un traitement sans attendre", "V L’infection latente se traite par isoniazide et rifampicine 3 mois | L’infection latente se traite par quadrithérapie 6 mois")))
C(Carte("tbc-mdo", "159-16", "sante-publique", "Déclaration obligatoire", "multi", 1,
    "Tuberculose et déclaration obligatoire : quels éléments ?",
    ["Tuberculose maladie, infection latente de l’enfant de moins de 18 ans, issue de traitement"],
    ["ARS", "Signalement sans délai"],
    "Déclaration",
    "La tuberculose est une maladie à déclaration obligatoire : signalement sans délai et notification à l’ARS de toute tuberculose maladie (confirmée ou probable), de l’infection tuberculeuse latente chez l’enfant de moins de 18 ans, et déclaration de l’issue du traitement à 12 mois. Elle permet de déclencher l’enquête autour du cas.",
    SPF, saisie=multiple("+Tuberculose maladie", "+Infection latente de l’enfant de moins de 18 ans", "+Issue du traitement", "Notification au médecin du travail", "Infection latente de l’adulte de 40 ans", "IDR positive après BCG")))
C(Carte("tbc-bcg", "159-17", "prises-en-charge", "Vaccination par le BCG", "multi", 2,
    "Vaccination BCG : vrai pour quels éléments ?",
    ["Recommandée aux enfants à risque, dès 1 mois ; protège des formes graves ; contre-indiquée si immunodépression"],
    ["Non obligatoire", "Méningite, miliaire"],
    "BCG",
    "Le BCG n’est plus obligatoire depuis 2007. Il est fortement recommandé aux enfants à risque élevé (naissance ou séjour prolongé en pays de forte endémie, parent originaire d’un tel pays, résidence en Île-de-France, en Guyane ou à Mayotte, antécédents familiaux de tuberculose, conditions de vie précaires), idéalement à 1 mois (dès la naissance en Guyane et à Mayotte), jusqu’à 15 ans. Il protège surtout le jeune enfant des formes graves (méningite, miliaire). Contre-indiqué en cas d’immunodépression, dont le VIH.",
    CAL, saisie=multiple("+Recommandé chez l’enfant à risque", "+Protège des formes graves de l’enfant", "+Contre-indiqué en cas de déficit immunitaire", "Administré à 6 ans", "Obligatoire chez l’enfant", "Rappel tous les 10 ans")))
C(Carte("tbc-bcg-ancien", "159-17", "sante-publique", "BCG : ancienne ou nouvelle règle", "sort", 3,
    "BCG : ancienne règle ou règle actuelle ?",
    ["Actuel : recommandé aux enfants à risque, plus obligatoire pour les soignants"],
    ["2007 et 2019", "Revaccination abandonnée"],
    "Obligation",
    "Anciennes règles : BCG obligatoire pour tous les enfants avant l’entrée en collectivité, revaccination si IDR négative, obligation vaccinale des professionnels de santé. Règles actuelles : obligation suspendue pour les enfants depuis 2007 (recommandation ciblée aux enfants à risque) et levée pour les professionnels depuis 2019 ; pas de revaccination ; IDR et IGRA servent au suivi des professionnels exposés.",
    CAL, saisie=tri("Ancienne règle", "Règle actuelle", a=["BCG obligatoire pour tous les enfants", "Revaccination si IDR négative", "BCG obligatoire pour les soignants"], b=["BCG ciblé sur les enfants à risque", "Aucune revaccination"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "tbc-maladie": "tuberculose-pulmonaire",
    "tbc-micro": "edn-159-02-v58",
    "tbc-fdr": "edn-159-03-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("tbc-w-do", "159-16", "sante-publique", "Déclaration obligatoire de la tuberculose", "single", 6,
    "Tuberculose maladie : à qui adresser la déclaration obligatoire ?",
    ["ARS"],
    ["Signalement", "Enquête", "Agence régionale"],
    "Destinataire",
    "Tuberculose maladie (et infection latente de l’enfant < 18 ans) : déclaration obligatoire à l’ARS, qui déclenche l’enquête autour du cas par le CLAT ; issue du traitement également déclarée.",
    HCSP, saisie=unique("+ARS", "Préfecture", "Mairie", "Conseil de l’Ordre")))
C(Carte("tbc-w-igra", "159-05", "biologie", "IDR et IGRA", "single", 6,
    "Avant un traitement par anti-TNF : test recommandé pour l’infection tuberculeuse latente ?",
    ["IGRA"],
    ["Interféron gamma", "Sang", "Lymphocytes T"],
    "Test sanguin",
    "IGRA ou IDR : dépister une infection tuberculeuse latente (sujet contact, avant immunosuppresseur, migrants récents, soignants) ; ils ne permettent pas de diagnostiquer une tuberculose maladie.",
    HCSP, saisie=unique("+IGRA", "Crachats", "Tubage gastrique", "Radiographie de l’abdomen")))
C(Carte("tbc-w-pit", "159-06", "signes", "Primo-infection tuberculeuse", "single", 6,
    "Primo-infection tuberculeuse patente : signe cutané possible ?",
    ["Érythème noueux"],
    ["Nodules", "Jambes", "Hypersensibilité"],
    "Manifestation dermatologique",
    "Primo-infection patente : fièvre modérée, AEG, érythème noueux, kératoconjonctivite phlycténulaire, adénopathie médiastinale ; souvent asymptomatique (virage isolé).",
    PILLY, saisie=unique("+Érythème noueux", "Purpura vasculaire", "Urticaire", "Érythème migrant centrifuge")))
C(Carte("tbc-w-mal", "159-07", "signes", "Tuberculose maladie", "single", 6,
    "Tuberculose pulmonaire maladie : signe général typique ?",
    ["Sueurs nocturnes"],
    ["Amaigrissement", "Fébricule", "Installation lente"],
    "Signe général",
    "Tuberculose pulmonaire : toux prolongée, expectoration, hémoptysie, fébricule vespérale, sueurs nocturnes, amaigrissement, asthénie, d’installation progressive.",
    PILLY, saisie=unique("+Sueurs nocturnes", "Fièvre à 40 °C brutale", "Prurit généralisé", "Éruption maculopapuleuse diffuse")))
C(Carte("tbc-w-extra", "159-08", "signes", "Tuberculose extrapulmonaire", "single", 6,
    "Tuberculose extrapulmonaire la plus fréquente ?",
    ["Ganglionnaire"],
    ["Cervicale", "Fistulisation", "Adénopathie"],
    "Localisation",
    "Tuberculose extrapulmonaire : ganglionnaire (cervicale surtout), pleurale, ostéoarticulaire (mal de Pott), urogénitale, méningée, miliaire, péricardique, digestive.",
    PILLY, saisie=unique("+Ganglionnaire", "Cutanée", "Cardiaque", "Oculaire")))
C(Carte("tbc-w-exam", "159-09", "biologie", "Examens de la tuberculose maladie", "single", 6,
    "Tuberculose pulmonaire : examen apportant la preuve bactériologique ?",
    ["Culture des crachats"],
    ["Trois jours", "Antibiogramme", "Milieu spécifique"],
    "Preuve",
    "Tuberculose pulmonaire : 3 prélèvements (crachats ou tubages) : examen direct (BAAR), PCR (complexe tuberculosis et résistance à la rifampicine), culture (référence, antibiogramme) ; sérologie VIH.",
    PILLY, saisie=unique("+Culture des crachats", "IDR à la tuberculine", "Test IGRA", "Sérologie tuberculeuse")))
C(Carte("tbc-w-fdr", "159-03", "etiologies", "Facteurs de risque de tuberculose", "single", 6,
    "Facteur de progression vers la tuberculose maladie chez un sujet infecté ?",
    ["Séropositivité pour le VIH"],
    ["Immunodépression", "Lymphocytes CD4", "Réactivation"],
    "Terrain",
    "Facteurs de progression : VIH, immunosuppresseurs (anti-TNF, corticoïdes), âges extrêmes, diabète, insuffisance rénale, dénutrition, alcool, silicose. Facteurs d’exposition : migration, précarité, détention.",
    PILLY, saisie=unique("+Séropositivité pour le VIH", "Vaccination BCG", "Âge de 30 ans", "HTA")))
C(Carte("tbc-w-micro", "159-02", "germes", "Microbiologie des mycobactéries", "single", 6,
    "Mycobacterium tuberculosis : coloration de mise en évidence ?",
    ["Ziehl-Neelsen"],
    ["Acido-alcoolo-résistant", "BAAR", "Bacille"],
    "Technique",
    "M. tuberculosis : bacille acido-alcoolo-résistant (BAAR), coloration de Ziehl-Neelsen ou auramine, croissance lente (culture 3 à 6 semaines), aérobie strict.",
    PILLY, saisie=unique("+Ziehl-Neelsen", "Gram", "Encre de Chine", "May-Grünwald-Giemsa")))
C(Carte("tbc-w-rx", "159-10", "imagerie", "Radiographie de la tuberculose", "single", 6,
    "Tuberculose pulmonaire maladie : localisation radiographique typique ?",
    ["Lobes supérieurs"],
    ["Apex", "Segments postérieurs", "Excavation"],
    "Siège",
    "Tuberculose pulmonaire commune : nodules, infiltrats et cavernes des segments apicaux et postérieurs des lobes supérieurs et du segment apical (de Fowler) des lobes inférieurs.",
    PILLY, saisie=unique("+Lobes supérieurs", "Lobe moyen", "Bases pulmonaires", "Lingula de façon isolée")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("tbc-s-tox1", "159-14", "medicaments", "Éthambutol", "single", 5,
    "Antituberculeux responsable d’une névrite optique rétrobulbaire ?",
    ["Éthambutol"],
    ["Rouge-vert", "Vision", "Fond d’œil"],
    "Toxicité oculaire",
    "L’éthambutol expose à une névrite optique rétrobulbaire (dyschromatopsie rouge-vert, baisse d’acuité) : examen ophtalmologique initial et surveillance ; isoniazide : neuropathie et hépatite ; rifampicine : inducteur enzymatique, urines orange ; pyrazinamide : hépatite, hyperuricémie.",
    PILLY, saisie=unique("+Éthambutol", "Isoniazide", "Rifampicine", "Pyrazinamide")))
C(Carte("tbc-s-tox2", "159-14", "medicaments", "Rifampicine et contraception", "single", 5,
    "Femme sous rifampicine et pilule œstroprogestative : conseil ?",
    ["DIU au cuivre"],
    ["Inducteur", "Cytochrome", "Échec"],
    "Interaction",
    "La rifampicine, puissant inducteur du cytochrome P450, diminue l’efficacité de nombreux médicaments (contraceptifs hormonaux, AVK, antirétroviraux, corticoïdes) : contraception non hormonale (DIU au cuivre, préservatif) pendant le traitement et un cycle après.",
    PILLY, saisie=unique("+DIU au cuivre", "Poursuivre la pilule sans changement", "Doubler la dose de pilule", "Passer à une micropilule progestative")))
C(Carte("tbc-s-tox3", "159-14", "medicaments", "Surveillance des antituberculeux", "truefalse", 5,
    "Surveillance d’un traitement antituberculeux : vrai ou faux ?",
    ["Transaminases, uricémie, examen ophtalmologique"],
    ["Foie", "Acide urique", "Œil"],
    "Surveillance",
    "Bilan avant traitement : transaminases, créatinine, uricémie, examen ophtalmologique (éthambutol), sérologie VIH ; surveillance des transaminases (isoniazide, rifampicine, pyrazinamide) ; urines et larmes orangées sous rifampicine, sans gravité.",
    PILLY, saisie=vrai_faux("V Les transaminases sont surveillées | Les transaminases sont inutiles à surveiller",
                            "V Le pyrazinamide élève l’uricémie | Le pyrazinamide abaisse l’uricémie",
                            "V Des urines orangées sous rifampicine sont bénignes | Des urines orangées sous rifampicine imposent l’arrêt")))
C(Carte("tbc-s-ttt1", "159-12", "prises-en-charge", "Schéma du traitement", "single", 5,
    "Tuberculose pulmonaire sensible : traitement des 2 premiers mois ?",
    ["Quadrithérapie HRZE"],
    ["Phase initiale", "Association", "Résistance"],
    "Schéma",
    "Tuberculose pulmonaire sensible : quadrithérapie isoniazide + rifampicine + pyrazinamide + éthambutol pendant 2 mois, puis bithérapie isoniazide + rifampicine pendant 4 mois (6 mois au total) ; l’éthambutol peut être arrêté dès que la sensibilité à l’isoniazide est connue.",
    PILLY, saisie=unique("+Quadrithérapie HRZE", "Monothérapie par isoniazide", "Bithérapie isoniazide-rifampicine", "Trithérapie sans rifampicine")))
C(Carte("tbc-s-ttt2", "159-12", "prises-en-charge", "Tuberculose méningée", "single", 6,
    "Méningite tuberculeuse : durée totale habituelle du traitement ?",
    ["9 à 12 mois"],
    ["Forme grave", "Prolongation", "Corticoïdes"],
    "Durée",
    "Les formes méningées et ostéoarticulaires justifient un traitement prolongé à 9 à 12 mois (corticothérapie associée dans la méningite) ; tuberculose pulmonaire sensible : 6 mois.",
    PILLY, saisie=unique("+9 à 12 mois", "6 mois", "3 mois", "24 mois")))
C(Carte("tbc-s-ttt3", "159-12", "prises-en-charge", "Principes du traitement", "truefalse", 5,
    "Principes du traitement antituberculeux : vrai ou faux ?",
    ["Association, observance, déclaration"],
    ["Mutants", "Prise unique", "ARS"],
    "Principes",
    "Principes : association d’antituberculeux pour éviter la sélection de mutants résistants, prise unique quotidienne à jeun, observance (traitement directement observé si risque), déclaration obligatoire à l’ARS, enquête autour du cas, isolement respiratoire si bacillifère.",
    PILLY, saisie=vrai_faux("V L’association évite la sélection de mutants résistants | L’association sert surtout à raccourcir la durée",
                            "V La prise est quotidienne en une fois, à jeun | La prise est fractionnée en trois fois par jour",
                            "V La tuberculose maladie est à déclaration obligatoire | La tuberculose maladie n’est pas à déclarer")))
C(Carte("tbc-s-igra1", "159-05", "biologie", "Limites de l’IGRA", "single", 5,
    "IGRA positif chez un patient fébrile qui tousse : conclusion ?",
    ["Ne distingue pas infection latente et maladie"],
    ["Immunité", "Contact", "Bacilloscopie"],
    "Limites",
    "IDR et IGRA témoignent d’une réponse immunitaire au bacille : ils ne permettent ni de diagnostiquer ni d’éliminer une tuberculose maladie, dont le diagnostic repose sur la mise en évidence du bacille (examen direct, culture, PCR). Indications : infection latente (enquête autour d’un cas, avant biothérapie, embauche des professionnels exposés).",
    PILLY, saisie=unique("+Ne distingue pas infection latente et maladie", "Confirme une tuberculose maladie évolutive", "Élimine une tuberculose active", "Signe une contagiosité élevée")))
C(Carte("tbc-s-igra2", "159-05", "biologie", "IDR chez l’enfant", "single", 5,
    "Enquête autour d’un cas : test d’infection latente encore utilisé chez le jeune enfant ?",
    ["Intradermoréaction à la tuberculine"],
    ["Peau", "Induration", "Lecture à 72 h"],
    "Test cutané",
    "L’IGRA est le test de référence chez l’adulte et l’enfant plus grand ; l’IDR à la tuberculine reste utilisée chez le jeune enfant (lecture de l’induration à 72 h). Indications : enquête autour d’un cas, avant biothérapie ou immunosuppression, embauche des professionnels exposés.",
    HCSP, saisie=unique("+Intradermoréaction à la tuberculine", "Radiographie thoracique de face", "PCR de la tuberculose sur crachats", "Sérologie ELISA")))
C(Carte("tbc-s-pit1", "159-06", "signes", "Primo-infection", "truefalse", 5,
    "Primo-infection tuberculeuse : vrai ou faux ?",
    ["Le plus souvent asymptomatique"],
    ["90 %", "Chancre", "Adénopathie"],
    "Clinique",
    "La primo-infection est asymptomatique dans 90 % des cas (virage des tests) ; forme patente : fièvre, asthénie, érythème noueux, kératoconjonctivite phlycténulaire ; radiographie : complexe primaire (chancre d’inoculation et adénopathie médiastinale), parfois compression bronchique chez l’enfant.",
    PILLY, saisie=vrai_faux("V Elle est le plus souvent asymptomatique | Elle est le plus souvent fébrile et bruyante",
                            "V Le complexe primaire associe chancre et adénopathie | Le complexe primaire associe caverne et pleurésie",
                            "V Une adénopathie peut comprimer une bronche chez l’enfant | Une adénopathie hilaire oriente vers un lymphome")))
C(Carte("tbc-s-pit2", "159-06", "imagerie", "Complexe primaire", "single", 5,
    "Primo-infection tuberculeuse : aspect radiographique typique ?",
    ["Nodule et adénopathie hilaire homolatérale"],
    ["Chancre", "Médiastin", "Inoculation"],
    "Imagerie",
    "Complexe primaire : chancre d’inoculation pulmonaire (petit nodule) et adénopathie hilaire ou médiastinale homolatérale ; les cavernes apicales sont l’apanage de la tuberculose maladie post-primaire.",
    PILLY, saisie=unique("+Nodule et adénopathie hilaire homolatérale", "Caverne apicale", "Miliaire diffuse", "Pleurésie bilatérale abondante")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("tbc-q-do1", "159-16", "methodologie", "CLAT", "single", 4,
    "Tuberculose déclarée : structure menant l’enquête autour du cas ?",
    ["CLAT"],
    ["Dépistage", "Entourage", "Centre"],
    "Enquête",
    "La tuberculose maladie (et l’infection latente de l’enfant de moins de 18 ans) est à déclaration obligatoire : signalement sans délai puis notification à l’ARS, qui déclenche l’enquête autour du cas par le CLAT (centre de lutte antituberculeuse) ; l’issue du traitement est aussi déclarée.",
    HCSP, saisie=unique("+CLAT", "CPAM", "Médecine du travail", "PMI")))
C(Carte("tbc-q-do2", "159-16", "methodologie", "Infection latente enfant", "single", 5,
    "Infection tuberculeuse latente : déclaration obligatoire chez qui ?",
    ["Enfant de moins de 18 ans"],
    ["Contamination récente", "Mineur", "ITL"],
    "Déclaration",
    "L’infection tuberculeuse latente n’est à déclaration obligatoire que chez l’enfant de moins de 18 ans, témoin d’une contamination récente.",
    HCSP, saisie=unique("+Enfant de moins de 18 ans", "Soignant", "Résident d’EHPAD", "Patient diabétique")))
C(Carte("tbc-q-mal1", "159-07", "signes", "Toux prolongée", "single", 4,
    "Tuberculose pulmonaire : durée de toux devant faire évoquer le diagnostic ?",
    ["Plus de 3 semaines"],
    ["Prolongée", "Chronique", "Expectoration"],
    "Toux",
    "Tuberculose maladie : installation progressive sur plusieurs semaines d’une toux prolongée (> 3 semaines), parfois hémoptysie, avec altération de l’état général, fièvre vespérale, sueurs nocturnes ; l’examen pulmonaire est souvent pauvre.",
    PILLY, saisie=unique("+Plus de 3 semaines", "Plus de 2 jours", "Plus de 6 mois", "Plus de 2 ans")))
C(Carte("tbc-q-mal2", "159-07", "signes", "Examen pauvre", "single", 5,
    "Tuberculose pulmonaire : auscultation habituelle ?",
    ["Souvent normale"],
    ["Contraste", "Pauvre", "Discordance"],
    "Examen",
    "Contraste classique : signes généraux et toux prolongée alors que l’examen pulmonaire est souvent pauvre ; la radiographie montre infiltrats et cavernes des sommets.",
    PILLY, saisie=unique("+Souvent normale", "Crépitants bilatéraux diffus", "Sibilants expiratoires", "Frottement pleural")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("tbc-j-ext1", "159-08", "signes", "Tuberculose ganglionnaire", "truefalse", 5,
    "Tuberculose extrapulmonaire : vrai ou faux ?",
    ["Adénopathie cervicale froide pouvant fistuliser"],
    ["Écrouelles", "Pott"],
    "Présentation",
    "La forme ganglionnaire (cervicale, froide, fistulisante) est la plus fréquente ; pleurésie exsudative lymphocytaire ; mal de Pott (spondylodiscite thoracolombaire) ; méningite basilaire avec atteinte des nerfs crâniens et hyponatrémie.",
    PILLY, saisie=vrai_faux("V La pleurésie tuberculeuse est lymphocytaire | La pleurésie tuberculeuse est à polynucléaires",
                          "V La méningite tuberculeuse peut atteindre les nerfs crâniens | La méningite tuberculeuse épargne les nerfs crâniens",
                          "F Le mal de Pott atteint surtout le rachis cervical | Le mal de Pott atteint surtout le rachis thoracolombaire")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("tbc-h-bcg1", "159-17", "medicaments", "BCG : indications", "multi", 5,
    "BCG recommandé chez quels enfants ?",
    ["Séjour prolongé en pays de forte endémie", "Parent originaire de pays de forte endémie", "Résidence en Île-de-France ou Guyane"],
    ["Risque élevé", "Formes graves"],
    "Vaccination",
    "L’obligation de BCG est suspendue pour les enfants depuis 2007 (et pour les soignants depuis 2019) ; recommandé dès 1 mois chez les enfants à risque élevé : séjour prolongé ou parent originaire d’un pays de forte endémie, résidence en Île-de-France ou Guyane, antécédents familiaux. Il protège des formes graves (miliaire, méningite).",
    HCSP, saisie=multiple("+Séjour prolongé en pays de forte endémie", "+Parent originaire de pays de forte endémie", "+Résidence en Île-de-France ou Guyane", "Enfant asthmatique traité par corticoïdes inhalés", "Entrée en crèche collective")))
C(Carte("tbc-h-ex1", "159-09", "biologie", "Tuberculose : tubages", "single", 5,
    "Suspicion de tuberculose pulmonaire, patient qui n’expectore pas : prélèvement ?",
    ["Tubages gastriques à jeun"],
    ["Matin", "Bacilles"],
    "Examens",
    "Prélèvements respiratoires répétés 3 jours de suite (crachats, ou tubages gastriques le matin à jeun, ou fibroscopie) : examen direct (BAAR), culture (preuve, antibiogramme), PCR ; radiographie de thorax ; sérologie VIH.",
    PILLY, saisie=unique("+Tubages gastriques à jeun", "Hémocultures", "Sérologie tuberculeuse", "Ponction lombaire")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("tbc-g-ev1", "159-04", "maladies", "Tuberculose : miliaire", "single", 6,
    "Tuberculose avec micronodules diffus disséminés sur le scanner : forme ?",
    ["Miliaire tuberculeuse"],
    ["Hématogène", "Diffus"],
    "Forme",
    "Évolution de la tuberculose : contamination aérienne, primo-infection (souvent asymptomatique), infection latente (bacilles quiescents, non contagieuse), tuberculose maladie (≈ 10 % au cours de la vie) pulmonaire ou extrapulmonaire, miliaire par dissémination hématogène.",
    PILLY, saisie=unique("+Miliaire tuberculeuse", "Infection tuberculeuse latente", "Primo-infection patente", "Tuberculome isolé")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("tbc-d-rx1", "159-10", "imagerie", "Radio de tuberculose", "single", 4,
    "Tuberculose pulmonaire commune : localisation préférentielle ?",
    ["Segments apicaux et postérieurs des lobes supérieurs"],
    ["Sommet", "Ventilation"],
    "Topographie",
    "Tuberculose pulmonaire commune : infiltrats, nodules, opacités excavées (cavernes) des segments apicaux et postérieurs des lobes supérieurs et du segment apical des lobes inférieurs ; une miliaire donne des micronodules diffus.",
    PILLY, saisie=unique("+Segments apicaux et postérieurs des lobes supérieurs", "Bases pulmonaires antérieures", "Lobe moyen", "Lingula")))
C(Carte("tbc-d-rx2", "159-10", "imagerie", "Caverne tuberculeuse", "single", 5,
    "Opacité excavée apicale chez un sujet fébrile amaigri : lésion évoquée ?",
    ["Caverne"],
    ["Bacillifère", "Excavation"],
    "Nom",
    "Une caverne (opacité excavée) témoigne d’une forme très bacillifère.",
    PILLY, saisie=unique("+Caverne", "Bulle d’emphysème", "Kyste bronchogénique", "Atélectasie")))
C(Carte("tbc-d-rx3", "159-10", "imagerie", "Miliaire", "single", 5,
    "Tuberculose miliaire : aspect radiographique ?",
    ["Micronodules diffus"],
    ["Hématogène", "Grains de mil"],
    "Aspect",
    "La miliaire, dissémination hématogène, donne des micronodules diffus de 1 à 2 mm.",
    PILLY, saisie=unique("+Micronodules diffus", "Opacité lobaire systématisée", "Épanchement pleural isolé", "Masse hilaire unilatérale")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("tbc-b-mic1", "159-02", "biologie", "Culture des mycobactéries", "single", 4,
    "M. tuberculosis : délai de culture sur milieu solide ?",
    ["3 à 6 semaines"],
    ["Löwenstein", "Pousse lente"],
    "Délai",
    "Complexe tuberculosis (M. tuberculosis, bovis, africanum…) : bacilles acido-alcoolo-résistants (Ziehl, auramine), pousse lente, culture en 3 à 6 semaines sur milieu solide, plus rapide en milieu liquide.",
    PILLY, saisie=unique("+3 à 6 semaines", "24 à 48 heures", "3 à 5 jours", "6 mois")))
C(Carte("tbc-b-mic2", "159-02", "biologie", "Complexe tuberculosis", "multiple", 5,
    "Espèces du complexe tuberculosis ?",
    ["M. tuberculosis", "M. bovis", "M. africanum"],
    ["Mycobactéries", "Complexe"],
    "Espèces",
    "Le complexe tuberculosis comprend M. tuberculosis, M. bovis (dont le BCG) et M. africanum ; M. avium et M. leprae n’en font pas partie.",
    PILLY, saisie=multiple("+M. tuberculosis", "+M. bovis", "+M. africanum", "M. avium", "M. leprae")))
C(Carte("tbc-b-fdr1", "159-03", "etiologies", "Terrain de la tuberculose", "multiple", 4,
    "Facteurs de risque de tuberculose ?",
    ["Naissance en zone d’endémie", "Immunosuppresseurs", "Insuffisance rénale", "Âges extrêmes"],
    ["Anti-TNF", "Corticoïdes"],
    "Terrain",
    "Facteurs de risque : naissance ou séjour en zone d’endémie, précarité, VIH, immunosuppresseurs (anti-TNF, corticoïdes), insuffisance rénale, diabète, âges extrêmes, professions de santé, contact avec un cas.",
    PILLY, saisie=multiple("+Naissance en zone d’endémie", "+Immunosuppresseurs", "+Insuffisance rénale", "+Âges extrêmes", "Hypertension artérielle", "Asthme")))
C(Carte("tbc-b-fdr2", "159-03", "etiologies", "Tuberculose professionnelle", "single", 5,
    "Profession exposée à la tuberculose ?",
    ["Soignant"],
    ["Maladie professionnelle", "Exposition"],
    "Métier",
    "Les professions de santé sont exposées (tuberculose reconnue en maladie professionnelle) : surveillance et dépistage après exposition.",
    HCSP, saisie=unique("+Soignant", "Boulanger", "Agriculteur céréalier", "Peintre")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("tbc-o-con1", "159-15", "prises-en-charge", "Tuberculose : isolement et contacts", "truefalse", 4,
    "Tuberculose pulmonaire contagieuse : vrai ou faux ?",
    ["Évaluer"],
    ["Air", "Enquête"],
    "Mesures",
    "Isolement respiratoire de type air, chambre individuelle idéalement en pression négative, masque FFP2 pour les soignants ; critères de levée plus stricts en cas de multirésistance. Enquête autour du cas par cercles concentriques selon l’exposition ; enfants de moins de 2 ans et immunodéprimés évalués sans délai et traités préventivement même si le test initial est négatif.",
    HCSP, saisie=vrai_faux("V Isolement de type air | Isolement de type gouttelettes", "V Enquête en cercles concentriques | Enquête limitée au conjoint", "V Contact de moins de 2 ans traité même si test négatif | Contact de moins de 2 ans traité seulement si test positif")))
C(Carte("tbc-o-con2", "159-15", "prises-en-charge", "Masque et tuberculose", "unique", 3,
    "Soignant entrant chez un tuberculeux bacillifère : masque ?",
    ["FFP2"],
    ["Aérosols", "Chambre"],
    "Protection",
    "Précautions air : le soignant porte un appareil de protection respiratoire FFP2 ; le patient porte un masque chirurgical lorsqu’il sort de sa chambre.",
    HCSP, saisie=unique("+FFP2", "Masque chirurgical", "Masque en tissu", "Visière isolée")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("tbc-i-tdm1", "159-11", "imagerie", "Tuberculose : scanner", "multiple", 4,
    "Tuberculose pulmonaire : aspects au scanner ?",
    ["Cavernes à paroi épaisse", "Micronodules centrolobulaires en arbre en bourgeons", "Condensations des sommets", "Adénopathies médiastinales"],
    ["Bronchogène", "Apex"],
    "Scanner",
    "Au scanner thoracique : condensations et nodules des segments postérieurs et apicaux, cavernes à paroi épaisse, micronodules centrolobulaires en arbre en bourgeons (dissémination bronchogène), adénopathies, parfois un épanchement pleural ; miliaire : micronodules diffus de répartition aléatoire.",
    PILLY, saisie=multiple("+Cavernes à paroi épaisse", "+Micronodules centrolobulaires en arbre en bourgeons", "+Condensations des sommets", "+Adénopathies médiastinales", "Verre dépoli des bases", "Lignes de Kerley")))
C(Carte("tbc-i-tdm2", "159-11", "imagerie", "Tuberculose disséminée", "unique", 4,
    "Micronodules diffus de répartition aléatoire au scanner : diagnostic ?",
    ["Tuberculose disséminée"],
    ["Hématogène", "Disséminé"],
    "Distribution",
    "La miliaire (dissémination hématogène) donne des micronodules diffus de répartition aléatoire ; la dissémination bronchogène donne des micronodules centrolobulaires en arbre en bourgeons.",
    PILLY, saisie=unique("+Tuberculose disséminée", "Pneumocystose", "Œdème pulmonaire", "Sarcoïdose de stade 1")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("tbc-l-adm1", "159-13", "medicaments", "Prise des antituberculeux", "truefalse", 3,
    "Antituberculeux : prise et vitamine B6, vrai ou faux ?",
    ["Évaluer"],
    ["Observance", "Isoniazide"],
    "Modalités",
    "Prise unique quotidienne, à jeun, de préférence en associations fixes pour l’observance ; une prise supervisée peut être organisée si l’observance est incertaine. Vitamine B6 en cas de risque de neuropathie à l’isoniazide (dénutrition, alcool, grossesse, diabète).",
    PILLY, saisie=vrai_faux("V Prise unique quotidienne à jeun | Trois prises par jour au repas", "V Associations fixes favorisées | Associations fixes déconseillées", "V Vitamine B6 si dénutrition | Vitamine K si dénutrition")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("tbc-p-do1", "159-16", "sante-publique", "Déclaration de la tuberculose", "truefalse", 3,
    "Tuberculose et déclaration obligatoire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Signalement", "ARS"],
    "Déclaration",
    "Tuberculose maladie confirmée ou probable : signalement sans délai à l’ARS puis notification ; l’infection tuberculeuse latente de l’enfant de moins de 18 ans est aussi déclarée, témoin d’une contamination récente ; enquête autour du cas par le centre de lutte antituberculeuse (CLAT).",
    HCSP, saisie=vrai_faux("V Cas probable déclaré | Cas probable non déclaré", "V ITL de l’enfant déclarée | ITL de l’enfant non déclarée", "V Signalement sans délai | Signalement en fin d’année")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("tbc-n2-cli1", "159-07", "signes", "Tuberculose pulmonaire", "multiple", 2,
    "Signes évocateurs de tuberculose pulmonaire ?",
    ["Toux prolongée", "Sueurs nocturnes", "Amaigrissement", "Hémoptysie"],
    ["Mycobactérie", "Poumon"],
    "Clinique",
    "Installation progressive sur plusieurs semaines : toux prolongée (> 3 semaines), fébricule vespérale, sueurs nocturnes, amaigrissement, asthénie, parfois hémoptysie ; examen pulmonaire souvent pauvre. Radiographie : infiltrats et cavernes des sommets.",
    PILLY, saisie=multiple("+Toux prolongée", "+Sueurs nocturnes", "+Amaigrissement", "+Hémoptysie", "Début brutal en quelques heures", "Prurit généralisé")))
C(Carte("tbc-n2-ex1", "159-09", "germes", "Bilan de tuberculose pulmonaire", "multiple", 3,
    "Tuberculose pulmonaire suspectée : examens microbiologiques ?",
    ["Examen direct des crachats", "Culture", "PCR avec résistance à la rifampicine"],
    ["Mycobactérie", "Prélèvement"],
    "Microbiologie",
    "Crachats (ou tubages gastriques) 3 jours de suite : examen direct (BAAR), culture (milieu solide et liquide, antibiogramme), PCR avec recherche de résistance à la rifampicine. Fibroscopie avec LBA si pas d’expectoration. Bilan préthérapeutique : fonction hépatique et rénale, uricémie, sérologie VIH, test de grossesse, examen ophtalmologique.",
    PILLY, saisie=multiple("+Examen direct des crachats", "+Culture", "+PCR avec résistance à la rifampicine", "Test IGRA pour confirmer la maladie", "Hémocultures standard")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("tbc-r2-tox1", "159-14", "medicaments", "Antituberculeux : toxicités", "match", 3,
    "Associer chaque antituberculeux à sa toxicité caractéristique.",
    ["Appariement"],
    ["Bacille", "Surveillance"],
    "Effets indésirables",
    "Rifampicine : puissant inducteur enzymatique (cytochrome P450) qui diminue l’efficacité de nombreux médicaments (contraception mécanique nécessaire), coloration orangée des urines. Isoniazide : hépatite, neuropathie (vitamine B6). Éthambutol : névrite optique, dyschromatopsie rouge-vert, adaptation à la fonction rénale. Pyrazinamide : hépatite, hyperuricémie.",
    PILLY, saisie=appariement(("Rifampicine", "Induction enzymatique"), ("Éthambutol", "Névrite optique"), ("Isoniazide", "Neuropathie périphérique"), ("Pyrazinamide", "Hyperuricémie"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("tbc-s2-bcg1", "159-17", "sante-publique", "BCG : recommandations", "truefalse", 2,
    "Vaccination BCG en France : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vaccin", "Bacille"],
    "BCG",
    "Obligation vaccinale BCG suspendue pour les enfants depuis 2007 et levée pour les professionnels de santé depuis 2019. Recommandée chez l’enfant à risque élevé (naissance ou séjour en zone de forte endémie, antécédents familiaux de tuberculose, Île-de-France, Guyane, Mayotte), à partir de l’âge de 1 mois ; avant la sortie de maternité en Guyane, à Mayotte ou en cas de contage familial récent. IDR ou IGRA servent au suivi des professionnels exposés.",
    HCSP, saisie=vrai_faux("V Obligation levée pour les soignants en 2019 | Exigé des soignants", "V Enfants à risque : recommandé | Enfants à risque : contre-indiqué", "V Suspendue chez l’enfant depuis 2007 | Exigé chez l’enfant depuis 2007")))
C(Carte("tbc-s2-igra1", "159-05", "biologie", "IDR et IGRA : indications", "truefalse", 3,
    "IDR à la tuberculine et IGRA : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Bacille", "Dépistage"],
    "Infection latente",
    "IDR et IGRA témoignent d’une réponse immunitaire au bacille : ils détectent une infection tuberculeuse (latente) mais ne permettent pas de diagnostiquer ni d’éliminer une tuberculose maladie, dont le diagnostic repose sur la mise en évidence du bacille. Indications : enquête autour d’un cas, avant anti-TNF, embauche des professionnels exposés, migrants. IDR : lecture de l’induration à 72 h.",
    PILLY, saisie=vrai_faux("V N’éliminent pas une tuberculose maladie | Négatifs : tuberculose exclue", "V Lecture de l’IDR à 72 h | Lecture de l’IDR à 24 h", "V Avant anti-TNF | Inutiles avant anti-TNF")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("tbc-u2-evo1", "159-04", "maladies", "Tuberculose infection et maladie", "match", 2,
    "Associer chaque stade de la tuberculose à sa définition.",
    ["Appariement"],
    ["Mycobactérie", "Immunité"],
    "Stades",
    "Infection tuberculeuse latente : bacilles quiescents contrôlés par l’immunité, asymptomatique, non contagieuse ; IDR et IGRA ne distinguent pas les deux situations ; traitement préventif selon le risque. Tuberculose maladie : symptômes et présence de bacilles dans les prélèvements. Évolution vers la maladie dans 5 à 10 % des cas, la moitié dans les 2 ans, davantage en cas d’immunodépression.",
    PILLY, saisie=appariement(("Infection latente", "Bacilles quiescents"), ("Tuberculose maladie", "Prélèvements positifs"), ("IGRA", "Ne distingue pas les deux"))))
C(Carte("tbc-u2-rx1", "159-10", "imagerie", "Radiographie de tuberculose", "match", 3,
    "Associer chaque image radiographique à sa forme de tuberculose.",
    ["Appariement"],
    ["Thorax", "Lobe supérieur"],
    "Images",
    "Tuberculose pulmonaire : infiltrats des sommets, nodules, opacités excavées (caverne) qui témoignent d’une forme très bacillifère, parfois rétractiles. Miliaire (dissémination hématogène) : micronodules diffus de 1 à 2 mm. Primo-infection : adénopathie médiastinale.",
    PILLY, saisie=appariement(("Caverne", "Forme bacillifère"), ("Micronodules diffus", "Miliaire"), ("Adénopathie médiastinale", "Primo-infection"))))
C(Carte("tbc-u2-trt1", "159-12", "medicaments", "Traitement de la tuberculose", "order", 2,
    "Ordonner les phases du traitement standard de la tuberculose maladie.",
    ["Ordre"],
    ["Antituberculeux", "Durée"],
    "Séquence",
    "Tuberculose maladie sensible : quadrithérapie isoniazide + rifampicine + pyrazinamide + éthambutol pendant 2 mois, puis bithérapie isoniazide + rifampicine pendant 4 mois (6 mois au total) ; l’éthambutol peut être arrêté dès que la sensibilité à l’isoniazide est connue. Corticoïdes associés dans la méningite et la péricardite. Traitement long car bacilles à croissance lente.",
    PILLY, saisie=ordre("Bilan préthérapeutique", "Quadrithérapie 2 mois", "Bithérapie 4 mois", "Surveillance après la fin du traitement")))

# --- couverture 2026-12 (vague 29) ---

# --- couverture 2026-12 (vague 30) ---
C(Carte("tbc-x2-myc1", "159-02", "germes", "Mycobactéries du complexe tuberculosis", "truefalse", 2,
    "Mycobactéries de la tuberculose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Bacille", "Mycobactérie"],
    "Caractéristiques",
    "Complexe tuberculosis : M. tuberculosis, M. bovis, M. africanum ; M. leprae n’en fait pas partie. Bacilles acido-alcoolo-résistants (Ziehl-Neelsen), croissance lente : culture en 3 à 6 semaines, plus rapide en milieu liquide.",
    PILLY, saisie=vrai_faux("V M. bovis dans le complexe | M. leprae dans le complexe", "V Croissance lente | Croissance en 24 heures", "V Culture plus rapide en milieu liquide | Culture plus rapide en milieu solide")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("tbc-a3-rx1", "159-07", "imagerie", "Tuberculose : radiographie", "multiple", 2,
    "Tuberculose pulmonaire : aspects radiographiques ?",
    ["Infiltrats des sommets", "Cavernes", "Nodules"],
    ["Mycobactérie", "Toux"],
    "Radiographie",
    "Tuberculose maladie : installation progressive sur plusieurs semaines d’une toux prolongée (> 3 semaines), fièvre vespérale, sueurs nocturnes, altération de l’état général, hémoptysie ; auscultation souvent normale (contraste classique) ; la radiographie montre infiltrats et nodules des sommets, cavernes.",
    PILLY, saisie=multiple("+Infiltrats des sommets", "+Cavernes", "+Nodules", "Épanchement aérique bilatéral", "Cardiomégalie")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("tbc-b3-bk1", "159-09", "biologie", "Tuberculose : prélèvements", "unique", 2,
    "Tuberculose pulmonaire suspectée : nombre de prélèvements respiratoires ?",
    ["Trois, 3 jours de suite"],
    ["Mycobactérie", "Crachats"],
    "Nombre",
    "Tuberculose pulmonaire : prélèvements respiratoires répétés 3 jours de suite (crachats, tubages gastriques si pas d’expectoration, fibroscopie avec lavage broncho-alvéolaire) : examen direct, culture (preuve), PCR ; radiographie, scanner si doute ; bilan préthérapeutique (VIH, fonction rénale et hépatique, uricémie, test de grossesse, examen ophtalmologique).",
    PILLY, saisie=unique("+Trois, 3 jours de suite", "Un unique prélèvement", "Deux le même jour", "Cinq répartis sur une semaine")))
C(Carte("tbc-b3-eth1", "159-12", "medicaments", "Tuberculose : arrêt de l’éthambutol", "unique", 3,
    "Tuberculose : quand arrêter l’éthambutol avant 2 mois ?",
    ["Sensibilité à l’isoniazide connue"],
    ["Antituberculeux", "Durée"],
    "Arrêt",
    "Traitement standard : quadrithérapie isoniazide + rifampicine + pyrazinamide + éthambutol pendant 2 mois puis bithérapie isoniazide + rifampicine pendant 4 mois ; l’éthambutol peut être arrêté dès que la sensibilité à l’isoniazide est connue ; traitement long car bacilles à croissance lente ; corticoïdes associés dans la méningite (9 à 12 mois).",
    PILLY, saisie=unique("+Sensibilité à l’isoniazide connue", "Apyrexie obtenue", "Négativation de l’IDR à la tuberculine", "Prise de poids")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("tbc-c3-lat1", "159-04", "maladies", "Tuberculose : évolution", "truefalse", 2,
    "Infection tuberculeuse latente : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tuberculose", "Latence"],
    "Latente",
    "Histoire naturelle : contamination, primo-infection, infection tuberculeuse latente (asymptomatique, non contagieuse) puis tuberculose maladie chez environ 10 % (la moitié dans les 2 ans, davantage en cas d’immunodépression) ; formes : pulmonaire, miliaire, des localisations extrapulmonaires ; traitement préventif selon le risque ; maladie : quadrithérapie.",
    HCSP, saisie=vrai_faux("V Latente : non contagieuse | Latente : contagieuse", "V Maladie chez environ 10 % | Maladie chez 90 %", "V Risque majoré si immunodépression | Risque réduit si immunodépression")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("tbc-d3-prog1", "159-03", "etiologies", "Tuberculose : progression", "multiple", 2,
    "Progression de l’infection tuberculeuse vers la maladie : facteurs ?",
    ["Infection par le VIH", "Traitement anti-TNF", "Infection récente"],
    ["Tuberculose", "Terrain"],
    "Facteurs",
    "Facteurs d’exposition : naissance en zone d’endémie, précarité, prison, soignants (tuberculose reconnue en maladie professionnelle) ; facteurs de progression : VIH, anti-TNF, corticothérapie, transplantation, diabète, insuffisance rénale, dénutrition, âge extrême, infection récente ; dépistage après exposition.",
    HCSP, saisie=multiple("+Infection par le VIH", "+Traitement anti-TNF", "+Infection récente", "Vaccination par le BCG", "Pratique sportive")))
C(Carte("tbc-d3-rx1", "159-10", "imagerie", "Tuberculose : radiographie", "match", 2,
    "Image radiographique et forme de tuberculose : appariez.",
    ["Appariement"],
    ["Mycobactérie", "Thorax"],
    "Formes",
    "Tuberculose pulmonaire commune : infiltrats et nodules des segments apicaux et postérieurs des lobes supérieurs, opacités excavées (caverne : forme très bacillifère), parfois rétractiles ; miliaire (dissémination hématogène) : micronodules diffus de 1 à 2 mm ; primo-infection : adénopathie médiastinale ; pleurésie.",
    PILLY, saisie=appariement(("Micronodules diffus", "Miliaire"), ("Caverne apicale", "Tuberculose commune"), ("Adénopathie hilaire", "Primo-infection"), ("Épanchement pleural", "Pleurésie tuberculeuse"))))

# --- couverture 2026-12 (vague 38) ---
C(Carte("tbc-f3-pcr1", "159-09", "biologie", "Tuberculose : biologie moléculaire", "unique", 2,
    "Tuberculose pulmonaire : intérêt de la PCR sur les crachats ?",
    ["Résistance à la rifampicine rapide"],
    ["Poumon", "Mycobactérie"],
    "PCR",
    "Diagnostic de tuberculose pulmonaire : 3 prélèvements respiratoires (crachats ou tubages gastriques le matin à jeun, fibroscopie si besoin) : examen direct (BAAR, coloration de Ziehl-Neelsen), culture (référence, 3 à 6 semaines, antibiogramme), PCR (identification rapide du complexe tuberculosis et détection de la résistance à la rifampicine) ; radiographie, scanner, sérologie VIH.",
    PILLY, saisie=unique("+Résistance à la rifampicine rapide", "Mesure de l’immunité cellulaire", "Datation précise de la date de contamination", "Remplace l’antibiogramme complet")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("tbc-g3-isol1", "159-16", "prises-en-charge", "Tuberculose bacillifère : isolement", "multiple", 2,
    "Tuberculose pulmonaire bacillifère hospitalisée : mesures ?",
    ["Chambre seule porte fermée", "Masque FFP2 pour les soignants", "Masque chirurgical pour le patient"],
    ["Tuberculose", "Isolement"],
    "Mesures",
    "Tuberculose pulmonaire contagieuse : isolement respiratoire (chambre seule, porte fermée), masque FFP2 pour les soignants et visiteurs, masque chirurgical pour le patient lors des déplacements ; levée après ≥ 2-3 semaines de traitement efficace et amélioration ; déclaration obligatoire à l’ARS, enquête autour du cas par le CLAT.",
    HCSP, saisie=multiple("+Chambre seule porte fermée", "+Masque FFP2 pour les soignants", "+Masque chirurgical pour le patient", "Masque chirurgical pour les visiteurs", "Chambre double")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("tbc-h3-pres1", "159-07", "signes", "Tuberculose pulmonaire : présentation", "multiple", 2,
    "Tuberculose pulmonaire maladie : présentation clinique typique ?",
    ["Toux prolongée", "Installation progressive sur semaines", "Sueurs nocturnes"],
    ["Tuberculose", "Poumon"],
    "Présentation",
    "Tuberculose pulmonaire : installation progressive sur plusieurs semaines d’une toux prolongée, souvent productive, avec altération de l’état général (amaigrissement, sueurs nocturnes, fébricule) ; contraste classique : examen pulmonaire souvent pauvre alors que la radiographie montre infiltrats et cavernes des sommets.",
    PILLY, saisie=multiple("+Toux prolongée", "+Installation progressive sur semaines", "+Sueurs nocturnes", "Début brutal en quelques heures", "Éruption vésiculeuse")))
C(Carte("tbc-h3-trt1", "159-12", "medicaments", "Tuberculose : schéma", "order", 2,
    "Tuberculose pulmonaire : ordonner les phases du traitement",
    ["Ordre"],
    ["Poumon", "Bacille"],
    "Schéma",
    "Tuberculose : quadrithérapie isoniazide + rifampicine + pyrazinamide + éthambutol pendant 2 mois, puis bithérapie isoniazide + rifampicine pendant 4 mois ; traitement long car bacilles à croissance lente ; formes ostéoarticulaires : 9 à 12 mois ; corticoïdes dans la méningite.",
    PILLY, saisie=ordre("Isolement respiratoire si bacillifère", "Quadrithérapie pendant 2 mois", "Bithérapie isoniazide + rifampicine pendant 4 mois")))
C(Carte("tbc-h3-trt2", "159-12", "prises-en-charge", "Tuberculose : particularités", "truefalse", 2,
    "Traitement de la tuberculose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Poumon", "Bacille"],
    "Particularités",
    "Traitement long car bacilles à croissance lente ; corticoïdes associés dans la méningite et la péricardite ; formes ostéoarticulaires : traitement prolongé à 9 à 12 mois ; prise supervisée si besoin.",
    PILLY, saisie=vrai_faux("V Corticoïdes associés dans la méningite | Corticoïdes contre-indiqués dans la méningite", "V Formes ostéoarticulaires traitées 9 à 12 mois | Formes ostéoarticulaires traitées 3 mois", "F Traitement court car bacilles à croissance rapide | Traitement long car bacilles à croissance lente")))
C(Carte("tbc-h3-tox1", "159-14", "medicaments", "Antituberculeux : toxicités", "match", 2,
    "Associer chaque antituberculeux à sa toxicité",
    ["Appariement"],
    ["Bacille", "Médicament"],
    "Toxicité",
    "Rifampicine : puissant inducteur enzymatique du cytochrome P450 (inefficacité des contraceptifs oraux, contraception mécanique nécessaire), urines orangées ; isoniazide : neuropathie (prévention par vitamine B6), hépatite ; éthambutol : névrite optique (dyschromatopsie rouge-vert), adaptation à la fonction rénale ; pyrazinamide : hépatite, hyperuricémie.",
    PILLY, saisie=appariement(("Rifampicine", "Inducteur enzymatique"), ("Isoniazide", "Neuropathie prévenue par B6"), ("Éthambutol", "Dyschromatopsie rouge-vert"), ("Pyrazinamide", "Hyperuricémie"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("tbc-i3-fdr1", "159-03", "sante-publique", "Tuberculose : facteurs de risque", "multiple", 2,
    "Terrains et traitements exposant à une tuberculose maladie ?",
    ["Séjour en zone d’endémie", "Traitement anti-TNF", "Transplantation"],
    ["Poumon", "Bacille"],
    "Risque",
    "Facteurs de risque de tuberculose : séjour en zone d’endémie, précarité, immunodépression (VIH, corticoïdes, anti-TNF, transplantation), diabète, insuffisance rénale, alcool ; les professions de santé sont exposées (tuberculose reconnue en maladie professionnelle, dépistage après exposition).",
    HCSP, saisie=multiple("+Séjour en zone d’endémie", "+Traitement anti-TNF", "+Transplantation", "Vaccination BCG récente", "Activité sportive")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("tbc-m3-ex1", "159-09", "biologie", "Tuberculose pulmonaire : examens", "truefalse", 2,
    "Examens d’une tuberculose pulmonaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Poumon", "BK"],
    "Diagnostic",
    "Diagnostic de tuberculose pulmonaire : radiographie (scanner si doute), prélèvements respiratoires répétés 3 jours de suite (crachats, ou tubages gastriques le matin à jeun, ou fibroscopie avec lavage broncho-alvéolaire) : examen direct (coloration de Ziehl-Neelsen), PCR, culture (3 à 6 semaines) avec antibiogramme ; bilan préthérapeutique : fonction rénale et hépatique, uricémie, sérologie VIH, examen ophtalmologique.",
    PILLY, saisie=vrai_faux("V Prélèvements 3 jours de suite | Prélèvement unique", "V Culture en 3 à 6 semaines | Culture en 48 heures", "F Coloration de Gram | Coloration de Ziehl-Neelsen")))
C(Carte("tbc-m3-do1", "159-16", "sante-publique", "Tuberculose : déclaration et isolement", "truefalse", 2,
    "Tuberculose, déclaration et isolement : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tuberculose", "Déclaration"],
    "Déclaration",
    "La tuberculose maladie (confirmée ou probable) est une maladie à déclaration obligatoire à l’ARS, qui déclenche l’enquête autour du cas par le centre de lutte antituberculeuse (CLAT) ; déclaration de l’issue du traitement à 12 mois ; l’infection tuberculeuse latente de l’enfant de moins de 15 ans est aussi déclarée (témoin d’une contamination récente) ; tuberculose pulmonaire contagieuse : isolement respiratoire, levée après ≥ 2-3 semaines de traitement efficace.",
    CAL, saisie=vrai_faux("V Enquête autour du cas par le CLAT | Enquête autour du cas par la mairie", "V Issue du traitement déclarée à 12 mois | Issue du traitement non déclarée", "F ITL de l’enfant non déclarée | ITL de l’enfant de moins de 15 ans déclarée")))
C(Carte("tbc-m3-atb1", "159-14", "medicaments", "Antituberculeux", "match", 2,
    "Associer chaque antituberculeux à son effet indésirable",
    ["Appariement"],
    ["Tuberculose", "Toxicité"],
    "Antituberculeux",
    "Rifampicine : puissant inducteur enzymatique du cytochrome P450 qui diminue l’efficacité de nombreux médicaments (inefficacité des contraceptifs oraux : contraception mécanique nécessaire, AVK, antirétroviraux), coloration orange des urines, réactions immunoallergiques ; isoniazide : hépatite, neuropathie périphérique (prévention par vitamine B6) ; éthambutol : névrite optique rétrobulbaire (dyschromatopsie rouge-vert) ; pyrazinamide : hépatotoxicité, hyperuricémie ; adaptation à la fonction rénale (éthambutol).",
    PILLY, saisie=appariement(("Rifampicine", "Inducteur enzymatique"), ("Isoniazide", "Neuropathie périphérique"), ("Éthambutol", "Dyschromatopsie rouge-vert"), ("Pyrazinamide", "Hyperuricémie"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("tbc-n3-cli1", "159-07", "signes", "Tuberculose pulmonaire : clinique", "truefalse", 2,
    "Tuberculose pulmonaire maladie : présentation, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Poumon", "Mycobactérie"],
    "Clinique",
    "Tuberculose pulmonaire : installation progressive sur plusieurs semaines d’une toux prolongée, d’abord sèche puis productive, parfois hémoptysie, avec altération de l’état général (asthénie, amaigrissement, fièvre vespérale, sueurs nocturnes) ; contraste classique : examen pulmonaire souvent pauvre alors que la radiographie montre infiltrats, nodules et cavernes des sommets.",
    PILLY, saisie=vrai_faux("V Installation sur plusieurs semaines | Installation en quelques heures", "V Sueurs nocturnes | Sueurs absentes par définition", "F Auscultation riche, radiographie pauvre | Auscultation pauvre, radiographie riche")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("tbc-o3-atb1", "159-14", "medicaments", "Antituberculeux : effets indésirables", "match", 2,
    "Tuberculose traitée : relier chaque molécule à sa toxicité à surveiller",
    ["Appariement"],
    ["Tuberculose", "Toxicité"],
    "Toxicité",
    "Antituberculeux : isoniazide (hépatotoxicité, neuropathie périphérique : prévention par vitamine B6), rifampicine (puissant inducteur enzymatique du cytochrome P450 qui diminue l’efficacité de nombreux médicaments : inefficacité des contraceptifs oraux, contraception mécanique nécessaire ; coloration orangée des urines), pyrazinamide (hépatotoxicité, hyperuricémie), éthambutol (névrite optique : baisse d’acuité, dyschromatopsie, adaptation à la fonction rénale).",
    PILLY, saisie=appariement(("Éthambutol", "Névrite optique"), ("Isoniazide", "Neuropathie périphérique"), ("Rifampicine", "Urines orangées"), ("Pyrazinamide", "Hyperuricémie"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("tbc-q3-ren1", "159-14", "medicaments", "Antituberculeux : fonction rénale", "unique", 2,
    "Antituberculeux dont la posologie doit être adaptée à la fonction rénale ?",
    ["Éthambutol"],
    ["Poumon", "Rein"],
    "Adaptation",
    "Antituberculeux : isoniazide (hépatotoxicité, neuropathie), rifampicine (puissant inducteur enzymatique du cytochrome P450 qui diminue l’efficacité de nombreux médicaments, coloration orange des liquides), pyrazinamide (hépatotoxicité, hyperuricémie), éthambutol (névrite optique, adaptation à la fonction rénale).",
    PILLY, saisie=unique("+Éthambutol", "Rifampicine", "Isoniazide", "Moxifloxacine")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("tbc-r3-rif1", "159-14", "medicaments", "Rifampicine et contraception", "unique", 2,
    "Rifampicine : effet sur la contraception œstroprogestative ?",
    ["Baisse de son efficacité"],
    ["Tuberculose", "Interaction"],
    "Interaction",
    "Rifampicine : puissant inducteur enzymatique du cytochrome P450 qui diminue l’efficacité de nombreux médicaments (contraception orale, AVK, antirétroviraux, corticoïdes) ; coloration orangée des liquides biologiques ; adaptation à la fonction rénale de l’éthambutol et du pyrazinamide ; isoniazide : neuropathie (vitamine B6) et hépatotoxicité.",
    PILLY, saisie=unique("+Baisse de son efficacité", "Augmentation de sa toxicité", "Aucun effet", "Hépatite fulminante constante")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("tbc-u3-res1", "159-01", "maladies", "Tuberculose MDR", "unique", 2,
    "Tuberculose multirésistante : définition ?",
    ["Résistance à l’isoniazide et à la rifampicine"],
    ["BK", "Résistance"],
    "Définition",
    "Épidémiologie : ≈ 5 000 cas par an en France, incidence plus élevée chez les personnes nées en zone d’endémie, en situation de précarité, immunodéprimées ; la multirésistance (MDR) associe résistance à l’isoniazide et à la rifampicine ; ultrarésistance : en plus fluoroquinolone et bédaquiline ou linézolide.",
    OMS, saisie=unique("+Résistance à l’isoniazide et à la rifampicine", "Résistance à l’éthambutol seul", "Résistance à tous les antituberculeux", "Résistance au pyrazinamide seul, sans autre résistance")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-159-01", "159-06", "signes", "Tuberculose", "unique", 5,
    "Primo-infection tuberculeuse : que devient le plus souvent le patient ?",
    ["Asymptomatique"],
    ["Test immunologique positif", "Latente"],
    "Sémiologie",
    "90 % des primo-infections sont latentes ; le risque de maladie est surtout dans les 2 ans.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Asymptomatique", "Hémoptysie", "Miliaire", "Fièvre hectique")))
C(Carte("v70-159-02", "159-08", "maladies", "Tuberculose", "unique", 5,
    "Leucocyturie aseptique, hématurie, petite vessie : diagnostic ?",
    ["Tuberculose urinaire"],
    ["Urines trois matins", "Sténoses des uretères"],
    "Repère",
    "Leucocyturie sans germe : rechercher BK, trois jours de suite, sur les urines du matin.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Tuberculose urinaire", "Cystite simple", "Calcul", "Cancer du rein")))
C(Carte("v70-159-03", "159-08", "maladies", "Tuberculose", "unique", 5,
    "Pleurésie lymphocytaire exsudative du sujet jeune : cause infectieuse ?",
    ["Tuberculose"],
    ["Biopsie pleurale", "ADA élevée"],
    "Diagnostic",
    "Exsudat lymphocytaire : tuberculose ou cancer ; la biopsie pleurale a le meilleur rendement.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Tuberculose", "Pneumocoque", "Aspergillose", "Empyème")))
C(Carte("v70-159-04", "159-15", "sante-publique", "Tuberculose", "unique", 5,
    "Tuberculose bacillifère traitée : durée habituelle de l’isolement ?",
    ["15 jours"],
    ["Traitement bien pris", "Forme sensible"],
    "Repère",
    "Au moins 15 jours de traitement efficace, amélioration clinique, faible risque de résistance.",
    ("HCSP · Enquête autour d’un cas de tuberculose, recommandations pratiques, 2013", "https://www.hcsp.fr"), saisie=unique("+15 jours", "24 heures", "6 mois", "2 ans")))
C(Carte("v70-159-05", "159-17", "medicaments", "Tuberculose", "unique", 5,
    "BCG : voie d’injection ?",
    ["Intradermique"],
    ["Papule en peau d’orange", "Bras gauche"],
    "Traitement",
    "0,05 mL avant 1 an, 0,1 mL après, face externe du bras.",
    ("Ministère de la Santé · Calendrier des vaccinations, BCG", "https://sante.gouv.fr/prevention-en-sante/preserver-sa-sante/vaccination/calendrier-vaccinal"), saisie=unique("+Intradermique", "Intraveineuse", "Intramusculaire", "Orale")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-159-06", "159-01", "sante-publique", "Tuberculose", "unique", 4,
    "Quelle part de la population mondiale est infectée par le bacille tuberculeux ?",
    ["Un quart"],
    ["Infection latente", "OMS"],
    "Proportion",
    "5 à 10 % de ces infections deviendront une maladie au cours de la vie.",
    ("OMS · Rapport mondial sur la tuberculose", "https://www.who.int/teams/global-tuberculosis-programme/tb-reports"), saisie=unique("+Un quart", "1 %", "5 %", "Trois quarts")))
C(Carte("v70-159-07", "159-05", "mecanismes", "Test IGRA", "unique", 5,
    "Que libèrent les lymphocytes mesurés par un test IGRA ?",
    ["Interféron gamma"],
    ["Antigènes ESAT-6 et CFP-10", "Prise de sang"],
    "Exploration",
    "Ces antigènes manquent dans le BCG : pas de faux positif après vaccination.",
    ("HCSP · Enquête autour d’un cas de tuberculose, recommandations pratiques, 2013", "https://www.hcsp.fr"), saisie=unique("+Interféron gamma", "Immunoglobuline E", "Interleukine 5", "Complément")))
C(Carte("v70-159-08", "159-06", "seuils", "Primo-infection tuberculeuse", "unique", 6,
    "Contage tuberculeux : délai avant la positivité des tests immunologiques ?",
    ["4 à 12 semaines"],
    ["Phase anté-allergique", "Test répété"],
    "Échéance",
    "D’où un second test 8 semaines après le dernier contact.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+4 à 12 semaines", "1 à 2 jours", "1 à 2 semaines", "1 à 2 ans")))
C(Carte("v70-159-09", "159-08", "medicaments", "Méningite tuberculeuse", "unique", 6,
    "Méningite tuberculeuse : quel traitement ajouter aux antituberculeux ?",
    ["Corticoïdes"],
    ["Mortalité diminuée", "6 à 8 semaines"],
    "Repère",
    "Ils sont aussi utiles dans la péricardite tuberculeuse.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Corticoïdes", "Aciclovir", "Mannitol au long cours", "Anti-TNF")))
C(Carte("v70-159-10", "159-17", "complications", "BCG", "unique", 5,
    "Complication régionale classique du BCG : laquelle ?",
    ["Adénite suppurée"],
    ["Creux axillaire", "Semaines à mois après"],
    "Repère",
    "Elle guérit le plus souvent sans traitement antituberculeux.",
    ("Ministère de la Santé · Calendrier des vaccinations, BCG", "https://sante.gouv.fr/prevention-en-sante/preserver-sa-sante/vaccination/calendrier-vaccinal"), saisie=unique("+Adénite suppurée", "Méningite", "Ostéite costale", "Choc septique")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-159-11", "159-04", "maladies", "Tuberculose", "unique", 6,
    "Première rencontre avec le bacille de Koch, souvent muette : quel nom ?",
    ["Primo-infection"],
    ["Chancre et adénopathie", "Virage du test"],
    "Diagnostic",
    "Elle guérit seule neuf fois sur dix.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Primo-infection", "Miliaire", "Rechute", "Tuberculose commune")))
C(Carte("v70-159-12", "159-15", "medicaments", "Tuberculose", "unique", 6,
    "Infection tuberculeuse latente : quel schéma de trois mois ?",
    ["Rifampicine-isoniazide"],
    ["Une prise par jour", "Radiographie normale"],
    "Traitement",
    "Isoniazide seul pendant six à neuf mois : alternative.",
    ("HCSP · Enquête autour d’un cas de tuberculose, recommandations pratiques, 2013", "https://www.hcsp.fr"), saisie=unique("+Rifampicine-isoniazide", "Quadrithérapie", "Amoxicilline", "Streptomycine seule")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-159-13", "159-13", "medicaments", "Tuberculose", "unique", 7,
    "Rifampicine : quelle dose quotidienne chez l’adulte ?",
    ["10 mg/kg"],
    ["Une prise à jeun", "Urines orangées"],
    "Quantité",
    "Isoniazide 5 mg/kg, pyrazinamide 25 mg/kg, éthambutol 15 mg/kg.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+10 mg/kg", "1 mg/kg", "15 mg/kg", "100 mg/kg")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-159-14", "159-15", "prises-en-charge", "Tuberculose", "unique", 7,
    "Contact étroit d’un tuberculeux, premier IGRA négatif : quand le refaire ?",
    ["À 8 semaines"],
    ["Délai de conversion immunitaire", "Dernier contact"],
    "Délai",
    "Avant 2 ans : traiter sans attendre.",
    ("HCSP · Enquête autour d’un cas de tuberculose, recommandations pratiques, 2013", "https://www.hcsp.fr"), saisie=unique("+À 8 semaines", "À 3 jours", "À 2 semaines", "À 5 ans")))
C(Carte("v70-159-15", "159-17", "medicaments", "Tuberculose", "unique", 6,
    "BCG chez le nourrisson à risque : à partir de quel âge en France ?",
    ["1 mois"],
    ["Attendre le dépistage du SCID", "Avant 2 mois sans test préalable"],
    "Repère",
    "Intradermique, 0,05 mL avant 1 an.",
    ("Ministère de la Santé · Calendrier des vaccinations, BCG", "https://sante.gouv.fr/prevention-en-sante/preserver-sa-sante/vaccination/calendrier-vaccinal"), saisie=unique("+1 mois", "3 mois révolus", "12 mois", "6 ans")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-159-16", "159-04", "sante-publique", "Tuberculose", "unique", 7,
    "Infection latente : combien de cas évoluent en maladie au cours de la vie ?",
    ["≈ 10 %"],
    ["La moitié dans les deux ans", "Nourrisson plus exposé"],
    "Santé publique",
    "Risque plus élevé avant 5 ans.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+≈ 10 %", "≈ 1 %", "≈ 50 %", "≈ 90 %")))
C(Carte("v70-159-17", "159-04", "signes", "Tuberculose", "unique", 7,
    "Réactivation tuberculeuse : quelle zone du poumon ?",
    ["Apex"],
    ["Zones riches en oxygène", "Cavernes"],
    "Sémiologie",
    "Segments postérieurs des lobes supérieurs.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Apex", "Bases", "Languette", "Hile seul")))
C(Carte("v70-159-18", "159-04", "complications", "Tuberculose", "unique", 7,
    "Caverne ancienne : quel champignon peut l’envahir ?",
    ["Aspergillus"],
    ["Truffe en grelot", "Hémoptysie"],
    "Microbiologie",
    "Aspergillome.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Aspergillus", "Candida", "Pneumocystis", "Cryptocoque")))
C(Carte("v70-159-19", "159-05", "biologie", "Tuberculose", "unique", 7,
    "IDR faussement négative : quelle maladie virale récente ?",
    ["Rougeole"],
    ["Immunité cellulaire diminuée", "Corticoïdes aussi"],
    "Biologie",
    "VIH avancé également.",
    ("HCSP · Enquête autour d’un cas de tuberculose, recommandations pratiques, 2013", "https://www.hcsp.fr"), saisie=unique("+Rougeole", "Oreillons", "Varicelle guérie", "Rhume")))
C(Carte("v70-159-20", "159-06", "sante-publique", "Tuberculose", "unique", 7,
    "Primo-infection tuberculeuse de l’enfant sans caverne : quelle contagiosité ?",
    ["Quasi nulle"],
    ["Pas de caverne", "Peu de bacilles"],
    "Santé publique",
    "Rechercher l’adulte contaminateur.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Quasi nulle", "Élevée pendant deux ans", "Égale à l’adulte bacillifère", "Élevée par les objets de la crèche")))
C(Carte("v70-159-21", "159-08", "signes", "Tuberculose", "unique", 7,
    "Mal de Pott : quelle déformation tardive ?",
    ["Cyphose angulaire"],
    ["Écrasement antérieur", "Abcès du psoas"],
    "Sémiologie",
    "Disque et corps vertébraux.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Cyphose angulaire", "Scoliose lombaire", "Hyperlordose", "Pied creux")))
C(Carte("v70-159-22", "159-08", "signes", "Tuberculose", "unique", 7,
    "Leucocyturie sans germe avec épididyme dur : que chercher ?",
    ["Bacille de Koch"],
    ["Trois matins de suite", "Tuberculose urogénitale"],
    "Microbiologie",
    "Déférent moniliforme.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Bacille de Koch", "Gonocoque", "Mycoplasme", "Trichomonas")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-159-23", "159-02", "mecanismes", "Tuberculose", "unique", 7,
    "Bacille de Koch : quelle paroi explique sa coloration ?",
    ["Riche en acides mycoliques"],
    ["Résiste à l’acide et à l’alcool", "Fuchsine retenue"],
    "Mécanisme",
    "Gram inefficace.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Riche en acides mycoliques", "Riche en mélanine", "Absente", "Riche en chitine")))
C(Carte("v70-159-24", "159-02", "sante-publique", "Tuberculose", "unique", 7,
    "Bacille de Koch : combien d’heures entre deux divisions ?",
    ["20 heures"],
    ["E. coli : 20 minutes", "Traitement long"],
    "Durée",
    "D’où une prise quotidienne unique.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+20 heures", "5 minutes", "2 heures", "10 jours")))
C(Carte("v70-159-25", "159-03", "etiologies", "Tuberculose", "unique", 7,
    "Silicose : quelle infection favorise-t-elle ?",
    ["Tuberculose"],
    ["Macrophages altérés", "Mineur, tailleur de pierre"],
    "Étiologie",
    "Dépistage par IGRA.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Tuberculose", "Coqueluche", "Légionellose", "Mucoviscidose")))
C(Carte("v70-159-26", "159-13", "medicaments", "Tuberculose", "unique", 7,
    "Quadrithérapie : quels mois comporte la phase initiale ?",
    ["Les 2 premiers"],
    ["Quatre molécules", "Puis bithérapie de 4 mois"],
    "Traitement",
    "Total : six mois.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Les 2 premiers", "Le premier jour", "Les 9 premiers", "Les 12 premiers")))
C(Carte("v71-159-01", "159-14", "medicaments", "Isoniazide et nerfs", "unique", 6,
    "Isoniazide chez un patient dénutri : quelle vitamine prévient la neuropathie ?",
    ["Vitamine B6"],
    ["Pyridoxine", "Alcool, dénutrition, grossesse"],
    "Vitamine",
    "L’isoniazide entraîne une carence en pyridoxine, source de neuropathie périphérique chez les sujets à risque.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Vitamine B6", "Vitamine B12", "Vitamine D", "Vitamine K")))
C(Carte("v71-159-02", "159-09", "biologie", "Patient sans crachats", "unique", 5,
    "Comment chercher le bacille de Koch chez qui ne crache pas ?",
    ["Tubages gastriques à jeun"],
    ["Avant le lever", "Trois matins"],
    "Prélèvement",
    "On avale ses crachats la nuit. L’expectoration induite est une autre solution.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Tubages gastriques à jeun", "Prise de sang", "Écouvillon du nez", "ECBU")))
C(Carte("v71-159-03", "159-03", "etiologies", "Mineur et bacille", "unique", 6,
    "Quelle infection guette le tailleur de pierre aux poumons empoussiérés ?",
    ["Tuberculose"],
    ["Silice toxique pour les macrophages", "IGRA"],
    "Infection",
    "La silicotuberculose est inscrite au tableau des maladies professionnelles.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Tuberculose", "Grippe", "Histoplasmose", "Légionellose")))
C(Carte("v71-159-04", "159-03", "sante-publique", "Métier exposé", "unique", 3,
    "Quel travailleur surveille-t-on par un test IGRA à l’embauche ?",
    ["Soignant"],
    ["Pneumologie, laboratoire", "Maladie professionnelle"],
    "Métier",
    "Un test de référence permet d’interpréter un contact futur.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Soignant", "Comptable", "Agriculteur", "Chauffeur routier")))
C(Carte("v71-159-05", "159-16", "sante-publique", "Agence prévenue", "unique", 3,
    "Quelle agence reçoit la déclaration d’une tuberculose ?",
    ["ARS"],
    ["Médecin de l’agence", "Centre de lutte antituberculeuse"],
    "Agence",
    "L’infection latente se déclare chez les moins de 18 ans.",
    ("HCSP · Enquête autour d’un cas de tuberculose, recommandations pratiques, 2013", "https://www.hcsp.fr"), saisie=unique("+ARS", "HAS", "ANSM", "CNAM")))
C(Carte("v71-159-06", "159-16", "prises-en-charge", "Masque du malade", "unique", 4,
    "Quel masque porte le patient tuberculeux qui sort de sa chambre ?",
    ["Masque chirurgical"],
    ["Soignants : FFP2", "Sorties limitées"],
    "Masque",
    "Il retient les gouttelettes à la source.",
    ("HCSP · Enquête autour d’un cas de tuberculose, recommandations pratiques, 2013", "https://www.hcsp.fr"), saisie=unique("+Masque chirurgical", "Masque FFP2", "Masque à oxygène", "Aucun")))
C(Carte("v71-159-07", "159-10", "imagerie", "Les sommets troués", "unique", 3,
    "Infiltrats et cavités des lobes supérieurs : quel diagnostic évoquer en premier ?",
    ["Tuberculose pulmonaire"],
    ["Isolement", "BK crachats trois jours"],
    "Diagnostic",
    "On isole dès la suspicion.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Tuberculose pulmonaire", "Pneumonie à pneumocoque", "Œdème cardiogénique", "Embolie septique")))
C(Carte("v71-159-08", "159-10", "imagerie", "Un trou dans le sommet", "unique", 3,
    "Nécrose évacuée par une bronche au sommet : quel nom porte cette lésion ?",
    ["Caverne"],
    ["Riche en bacilles", "Contagiosité forte"],
    "Nom",
    "Elle peut persister après guérison.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Caverne", "Bulle d’emphysème", "Granulome calcifié", "Bronchocèle")))
C(Carte("v71-159-09", "159-12", "medicaments", "Deux plus quatre", "unique", 2,
    "Bacille sensible, forme pulmonaire commune : combien de temps traiter en tout ?",
    ["6 mois"],
    ["Quatre puis deux molécules", "Observance"],
    "Durée",
    "Deux mois de quadrithérapie, puis quatre de bithérapie.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+6 mois", "2 mois", "3 mois", "18 mois, comme les formes résistantes")))
C(Carte("v71-159-10", "159-12", "medicaments", "Quatre lettres", "unique", 2,
    "Phase d’attaque antituberculeuse : quelle association ?",
    ["Quadrithérapie HRZE"],
    ["Prise à jeun", "Fond d’œil et bilan hépatique"],
    "Association",
    "La phase d’entretien garde isoniazide et rifampicine.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Quadrithérapie HRZE", "Bithérapie isoniazide-rifampicine", "Trithérapie sans pyrazinamide", "Monothérapie de rifampicine")))
C(Carte("v71-159-11", "159-12", "medicaments", "Le BK dans les méninges", "unique", 4,
    "Atteinte méningée du BK : combien de temps traiter ?",
    ["9 à 12 mois"],
    ["Corticoïdes associés", "Bonne diffusion de l’isoniazide"],
    "Durée",
    "Les autres localisations communes demandent six mois.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+9 à 12 mois", "2 à 3 mois", "4 à 6 semaines", "24 à 36 mois")))
C(Carte("v71-159-12", "159-12", "medicaments", "Une molécule de moins", "unique", 4,
    "Quel résultat autorise à interrompre l’éthambutol avant deux mois ?",
    ["Sensibilité à l’isoniazide connue"],
    ["Antibiogramme ou test moléculaire", "Névrite optique évitée"],
    "Résultat",
    "Il prévient seulement le risque de résistance primaire.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Sensibilité à l’isoniazide connue", "Négativation du crachat", "Normalisation de la CRP", "Disparition de la fièvre")))
C(Carte("v71-159-13", "159-17", "medicaments", "Une petite papule blanche", "unique", 1,
    "BCG : dans quel plan de la peau injecter ?",
    ["Intradermique"],
    ["Papule en peau d’orange", "Face externe du bras"],
    "Voie",
    "Une injection trop profonde favorise les abcès.",
    ("Ministère de la Santé · Calendrier des vaccinations, BCG", "https://sante.gouv.fr/prevention-en-sante/preserver-sa-sante/vaccination/calendrier-vaccinal"), saisie=unique("+Intradermique", "Intramusculaire profond", "Sous-cutané", "Transcutané par patch")))
C(Carte("v71-159-14", "159-17", "complications", "Un ganglion sous le bras", "unique", 2,
    "Ganglion axillaire qui se ramollit trois mois après un BCG : quelle complication ?",
    ["Adénite suppurée"],
    ["Côté vacciné", "Guérison lente"],
    "Complication",
    "Elle guérit le plus souvent sans traitement.",
    ("Ministère de la Santé · Calendrier des vaccinations, BCG", "https://sante.gouv.fr/prevention-en-sante/preserver-sa-sante/vaccination/calendrier-vaccinal"), saisie=unique("+Adénite suppurée", "Lymphome de l’enfant", "Maladie des griffes du chat", "Bécégite généralisée")))
C(Carte("v71-159-15", "159-17", "sante-publique", "Après la maternité", "unique", 2,
    "Nourrisson exposé à la tuberculose par sa famille : dès quel âge vacciner ?",
    ["1 mois"],
    ["Dépistage néonatal du déficit immunitaire", "Avant 15 ans"],
    "Âge",
    "On attend le résultat du dépistage du déficit immunitaire sévère.",
    ("Ministère de la Santé · Calendrier des vaccinations, BCG", "https://sante.gouv.fr/prevention-en-sante/preserver-sa-sante/vaccination/calendrier-vaccinal"), saisie=unique("+1 mois", "2 ans", "6 mois", "12 mois")))
C(Carte("v71-159-16", "159-06", "imagerie", "Un duo sur le cliché", "unique", 2,
    "Complexe de Ghon : quels deux éléments voit-on à la radiographie ?",
    ["Nodule et adénopathie hilaire homolatérale"],
    ["Foyer d’inoculation", "Calcifications tardives"],
    "Éléments",
    "Tous deux peuvent se calcifier avec le temps.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Nodule et adénopathie hilaire homolatérale", "Caverne et épanchement pleural bilatéral", "Miliaire et ostéolyse", "Bulle et fracture")))
C(Carte("v71-159-17", "159-06", "signes", "Rien à signaler", "unique", 1,
    "Premier contact avec le bacille de Koch : dans quel état est l’immense majorité ?",
    ["Asymptomatique"],
    ["Environ 9 sujets sur 10", "Seul l’IGRA change"],
    "État",
    "Seul le test immunologique devient positif.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Asymptomatique", "Fébrile et amaigrie", "Dyspnéique", "Tousseuse chronique")))
C(Carte("v71-159-18", "159-06", "seuils", "Le temps de réagir", "unique", 2,
    "Contage récent, IGRA négatif : quel intervalle laisse-t-on à l’immunité pour réagir ?",
    ["4 à 12 semaines"],
    ["Test à refaire", "Phase antéallergique"],
    "Intervalle",
    "Le test est donc refait au terme de ce temps.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+4 à 12 semaines", "4 à 12 jours", "24 à 48 heures", "4 à 12 mois")))
C(Carte("v71-159-19", "159-06", "sante-publique", "Un risque pour la classe ?", "unique", 2,
    "Primo-infection ganglionnaire à 4 ans : quelle transmission craindre à l’école ?",
    ["Quasi nulle"],
    ["Lésions fermées", "Peu de bacilles"],
    "Transmission",
    "Les lésions sont fermées et pauvres en bacilles.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Quasi nulle", "Majeure pendant trois semaines", "Modérée", "Égale à celle de l’adulte")))
C(Carte("v71-159-20", "159-04", "imagerie", "Des grains partout", "unique", 1,
    "Semis de grains de 2 mm dans les deux poumons, fièvre : quelle tuberculose ?",
    ["Miliaire tuberculeuse"],
    ["Diffusion par le sang", "Fond d’œil, LCR"],
    "Forme",
    "Le bacille s’est disséminé par le sang.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Miliaire tuberculeuse", "Tuberculome isolé", "Pleurésie tuberculeuse", "Caverne tuberculeuse")))
C(Carte("v71-159-21", "159-04", "mecanismes", "La première rencontre", "unique", 1,
    "Chancre d’inoculation pulmonaire et ganglion satellite : quel stade de la tuberculose ?",
    ["Primo-infection"],
    ["Souvent sans symptôme", "IGRA positif ensuite"],
    "Stade",
    "Le test IGRA devient positif quelques semaines après.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Primo-infection", "Réactivation", "Tuberculose multirésistante", "Séquelle fibreuse")))
C(Carte("v71-159-22", "159-04", "seuils", "Un sur dix", "unique", 1,
    "Porteur sain du bacille de Koch non traité : quel risque de maladie dans sa vie ?",
    ["≈ 10 %"],
    ["Moitié dans les deux ans", "VIH : bien plus"],
    "Proportion",
    "La moitié de ces cas surviennent dans les deux ans.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+≈ 10 %", "≈ 1 pour 1 000", "≈ 50 %", "≈ 90 %")))
C(Carte("v71-159-23", "159-04", "mecanismes", "Là où l’air abonde", "unique", 2,
    "Caverne tuberculeuse : quelle zone pulmonaire bien oxygénée occupe-t-elle ?",
    ["Apex"],
    ["Oxygène abondant", "Cavernes"],
    "Zone",
    "Le bacille aime l’oxygène, abondant à cet endroit.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Apex", "Base", "Lingula", "Lobe moyen")))
C(Carte("v71-159-24", "159-04", "germes", "Un squatteur de caverne", "unique", 2,
    "Boule mobile dans une ancienne caverne : quel champignon la forme ?",
    ["Aspergillus"],
    ["Hémoptysie", "Signe du grelot"],
    "Champignon",
    "Il peut provoquer une hémoptysie grave.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Aspergillus", "Candida", "Cryptococcus", "Pneumocystis jirovecii")))
C(Carte("v71-159-25", "159-13", "seuils", "Rouge orangé au réveil", "unique", 2,
    "Tuberculose, adulte de 60 kg, 600 mg de rifampicine : quelle dose par kilo ?",
    ["10 mg/kg"],
    ["Prise unique à jeun", "Urines orangées"],
    "Posologie",
    "Elle se prend en une fois, à jeun.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+10 mg/kg", "1 mg/kg", "25 mg/kg", "50 mg/kg")))
C(Carte("v71-159-26", "159-13", "seuils", "Quatre puis deux", "unique", 1,
    "Tuberculose pulmonaire : pendant combien de temps donne-t-on quatre antibiotiques ?",
    ["2 premiers mois"],
    ["Puis bithérapie quatre mois", "Pyrazinamide et éthambutol arrêtés"],
    "Période",
    "Une bithérapie de quatre mois suit.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+2 premiers mois", "2 premières semaines", "4 premiers mois", "6 premiers mois")))
C(Carte("v71-159-27", "159-13", "medicaments", "Le nerf optique surveillé", "unique", 1,
    "Tuberculose : quel antibiotique impose un contrôle des couleurs et de l’acuité visuelle ?",
    ["Éthambutol"],
    ["Névrite optique", "Arrêt au premier trouble"],
    "Antibiotique",
    "Il peut léser le nerf optique.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Éthambutol", "Rifampicine", "Isoniazide", "Pyrazinamide")))
C(Carte("v71-159-28", "159-05", "biologie", "Avant la biothérapie", "unique", 1,
    "Prise de sang pour une tuberculose latente avant biothérapie : quel test ?",
    ["IGRA"],
    ["Non influencé par le BCG", "Une seule visite"],
    "Test",
    "Un résultat positif conduit à un traitement avant l’anti-TNF.",
    ("HCSP · Enquête autour d’un cas de tuberculose, recommandations pratiques, 2013", "https://www.hcsp.fr"), saisie=unique("+IGRA", "BK crachats", "Hémoculture", "Xpert MTB")))
C(Carte("v71-159-29", "159-05", "biologie", "Ce que le test ne dit pas", "unique", 2,
    "Quelle limite majeure ont les tests immunologiques de la tuberculose ?",
    ["Ne distingue pas latente et maladie"],
    ["Radiographie indispensable ensuite", "Bacille non recherché"],
    "Limite",
    "Le diagnostic de tuberculose maladie repose sur les prélèvements.",
    ("HCSP · Enquête autour d’un cas de tuberculose, recommandations pratiques, 2013", "https://www.hcsp.fr"), saisie=unique("+Ne distingue pas latente et maladie", "Faussement positif après BCG", "Prouve la contagiosité", "Se négative après guérison")))
C(Carte("v71-159-30", "159-05", "biologie", "La mémoire des lymphocytes T", "unique", 2,
    "Quelle cytokine dose-t-on après stimulation par ESAT-6 ?",
    ["Interféron gamma"],
    ["Tube incubé une nuit", "Dosage ELISA"],
    "Cytokine",
    "Ces antigènes sont absents du vaccin BCG.",
    ("HCSP · Enquête autour d’un cas de tuberculose, recommandations pratiques, 2013", "https://www.hcsp.fr"), saisie=unique("+Interféron gamma", "Interleukine 6", "TNF alpha", "Interleukine 10")))
C(Carte("v71-159-31", "159-05", "biologie", "Le virus qui rend anergique", "unique", 3,
    "Quelle infection virale éteint la réaction à la tuberculine ?",
    ["Rougeole"],
    ["Anergie de plusieurs semaines", "Vaccin vivant aussi en cause"],
    "Infection",
    "Le vaccin ROR peut lui aussi rendre le test faussement négatif.",
    ("HCSP · Enquête autour d’un cas de tuberculose, recommandations pratiques, 2013", "https://www.hcsp.fr"), saisie=unique("+Rougeole", "Rhume à rhinovirus", "Zona", "Hépatite E")))
C(Carte("v71-159-32", "159-15", "prises-en-charge", "Rester à l’écart", "unique", 1,
    "Crachats positifs, traitement débuté : combien de temps rester en chambre seule ?",
    ["15 jours"],
    ["Toux en régression", "Souche sensible"],
    "Durée",
    "On allonge ce délai en cas de cavernes ou de résistance.",
    ("HCSP · Enquête autour d’un cas de tuberculose, recommandations pratiques, 2013", "https://www.hcsp.fr"), saisie=unique("+15 jours", "2 jours", "2 mois", "6 mois")))
C(Carte("v71-159-33", "159-15", "medicaments", "Traiter avant la maladie", "unique", 2,
    "Chimioprophylaxie raccourcie de la tuberculose : quelles deux molécules ?",
    ["Rifampicine-isoniazide"],
    ["Trois mois au lieu de neuf", "Urines orangées"],
    "Bithérapie",
    "On écarte d’abord une tuberculose maladie par la radiographie.",
    ("HCSP · Enquête autour d’un cas de tuberculose, recommandations pratiques, 2013", "https://www.hcsp.fr"), saisie=unique("+Rifampicine-isoniazide", "Éthambutol-pyrazinamide", "Streptomycine-lévofloxacine", "Amoxicilline-clarithromycine")))
C(Carte("v71-159-34", "159-15", "seuils", "Le second prélèvement", "unique", 2,
    "Délai de positivation d’un IGRA après contage : quand refaire le test ?",
    ["À 8 semaines"],
    ["Fenêtre immunologique", "Dernier contact comme point de départ"],
    "Échéance",
    "Un premier test trop précoce peut être faussement négatif.",
    ("HCSP · Enquête autour d’un cas de tuberculose, recommandations pratiques, 2013", "https://www.hcsp.fr"), saisie=unique("+À 8 semaines", "À 3 jours", "À 2 semaines", "À 1 an")))
C(Carte("v71-159-35", "159-05", "biologie", "Une bulle dans la peau", "unique", 1,
    "Quel test cutané se lit en millimètres au bout de 72 heures ?",
    ["Intradermoréaction à la tuberculine"],
    ["Induration mesurée", "Face antérieure de l’avant-bras"],
    "Test",
    "Le BCG peut la rendre faussement positive.",
    ("HCSP · Enquête autour d’un cas de tuberculose, recommandations pratiques, 2013", "https://www.hcsp.fr"), saisie=unique("+Intradermoréaction à la tuberculine", "Prick-test au latex", "Patch-test aux métaux", "Dermographisme provoqué")))
C(Carte("v71-159-36", "159-08", "signes", "Pas que le poumon", "unique", 1,
    "Tuberculose hors du poumon : quelle localisation arrive en tête ?",
    ["Ganglionnaire"],
    ["Cervicale surtout", "Fistule à la peau"],
    "Localisation",
    "La ponction montre un granulome avec nécrose caséeuse.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Ganglionnaire", "Cutanée", "Hépatique", "Surrénalienne")))
C(Carte("v71-159-37", "159-08", "complications", "Le dos qui se plie", "unique", 2,
    "Deux vertèbres dorsales détruites par le BK : quelle déformation en résulte ?",
    ["Cyphose angulaire"],
    ["Gibbosité", "Risque pour la moelle"],
    "Déformation",
    "Un corset et le traitement antituberculeux suffisent souvent si l’on agit tôt.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Cyphose angulaire", "Scoliose idiopathique", "Hyperlordose cervicale", "Spondylolisthésis")))
C(Carte("v71-159-38", "159-08", "germes", "Des globules blancs sans microbe", "unique", 3,
    "Leucocyturie aseptique et queue d’épididyme bosselée : quel germe ?",
    ["Bacille de Koch"],
    ["Urines du matin, trois jours de suite", "Rétraction du bassinet"],
    "Germe",
    "L’ECBU standard reste négatif, car la culture demande un milieu spécial.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Bacille de Koch", "Escherichia coli", "Treponema pallidum", "Candida albicans")))
C(Carte("v71-159-39", "159-08", "medicaments", "Calmer l’inflammation", "unique", 2,
    "Méningite tuberculeuse : quels médicaments réduisent mortalité et séquelles, avec la quadrithérapie ?",
    ["Corticoïdes"],
    ["Prescrits d’emblée", "Dose dégressive sur 6 à 8 semaines"],
    "Traitement associé",
    "Le traitement antituberculeux dure alors 12 mois.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Corticoïdes", "Antiépileptiques", "Anticoagulants", "Immunoglobulines")))
C(Carte("v71-159-40", "159-09", "biologie", "Trois matins de suite", "unique", 2,
    "Suspicion de tuberculose pulmonaire : combien d’échantillons de crachats ?",
    ["Trois prélèvements respiratoires"],
    ["Expectorations", "Isolement"],
    "Nombre",
    "Culture et antibiogramme sont faits, et la sérologie VIH proposée.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Trois prélèvements respiratoires", "Un seul prélèvement respiratoire", "Dix prélèvements en une heure", "Aucun si la radio est typique")))
C(Carte("v71-159-41", "159-03", "sante-publique", "Né là-bas", "unique", 1,
    "Tuberculose chez un étudiant arrivé de Dakar : quel facteur d’exposition ?",
    ["Un séjour en zone d’endémie"],
    ["Afrique, Asie", "Deux premières années"],
    "Origine",
    "Le dépistage concerne aussi les personnes récemment arrivées.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Un séjour en zone d’endémie", "Un séjour en altitude", "Un séjour en Scandinavie", "Un séjour en bord de mer")))
C(Carte("v71-159-42", "159-03", "medicaments", "Avant l’anticorps, un test", "unique", 2,
    "Terrains et traitements exposant à la tuberculose : quelle biothérapie ?",
    ["Un traitement anti-TNF"],
    ["IGRA avant", "Granulome fragilisé"],
    "Classe",
    "On traite d’abord l’infection latente.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Un traitement anti-TNF", "Un traitement antihistaminique", "Un traitement par bêtabloquant", "Un traitement par statine")))
C(Carte("v71-159-43", "159-03", "signes", "Aux deux bouts de la vie", "unique", 2,
    "Facteur de progression vers la tuberculose maladie : quel âge ?",
    ["Un âge inférieur à 5 ans"],
    ["Méningite, miliaire", "BCG"],
    "Âge",
    "Les sujets âgés sont l’autre extrême exposé.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Un âge inférieur à 5 ans", "Un âge de 12 ans", "Un âge de 25 ans", "Un âge de 40 ans")))
C(Carte("v71-159-44", "159-16", "sante-publique", "Sans attendre la culture", "unique", 2,
    "Tuberculose sans culture positive, traitée : quel cas est déclaré ?",
    ["Le cas probable"],
    ["Décision de traiter", "ARS"],
    "Situation",
    "L’infection latente de l’enfant se déclare aussi.",
    ("HCSP · Enquête autour d’un cas de tuberculose, recommandations pratiques, 2013", "https://www.hcsp.fr"), saisie=unique("+Le cas probable", "Le cas exclu", "Le cas guéri", "Le cas contact sain")))
C(Carte("v71-159-45", "159-03", "etiologies", "D’où vient-il ?", "unique", 1,
    "Tuberculose : quel facteur d’exposition chez un nouvel arrivant ?",
    ["Migration récente d’un pays d’endémie"],
    ["Moins de 2 à 5 ans", "Radiographie à l’arrivée"],
    "Facteur",
    "L’immunodépression, elle, favorise la progression.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Migration récente d’un pays d’endémie", "Traitement anti-TNF", "Diabète mal équilibré", "Dénutrition")))
C(Carte("v71-159-46", "159-03", "etiologies", "Le bébé et l’aïeul", "unique", 1,
    "Facteurs de risque de tuberculose : lequel tient à l’état civil ?",
    ["Les âges extrêmes"],
    ["Moins de 5 ans", "Sujet âgé"],
    "Facteur",
    "Immunosuppresseurs et insuffisance rénale comptent aussi.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Les âges extrêmes", "Le nom de famille", "Le rang de naissance", "Le mois de naissance")))
C(Carte("v71-159-47", "159-02", "germes", "Le Gram ne le voit pas", "unique", 7,
    "Pourquoi la coloration de Gram révèle-t-elle mal le BK ?",
    ["Paroi riche en acides mycoliques"],
    ["Cireuse", "Auramine"],
    "Raison",
    "On utilise l’auramine puis le Ziehl-Neelsen.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Paroi riche en acides mycoliques", "Absence de paroi", "Capsule très épaisse", "Spore résistante")))
C(Carte("v71-159-48", "159-02", "germes", "Des semaines d’étuve", "unique", 7,
    "Pourquoi la culture du BK dure-t-elle des semaines ?",
    ["Une division toutes les 20 heures"],
    ["Milieu liquide", "Négatif rendu à J42"],
    "Raison",
    "Le colibacille se divise, lui, en vingt minutes.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Une division toutes les 20 heures", "Une division toutes les 20 minutes", "Une division toutes les 2 heures", "Une division tous les 20 jours")))
C(Carte("v71-159-49", "159-01", "sante-publique", "Un hôte silencieux", "unique", 4,
    "Tuberculose latente : quelle fraction de l’humanité porte le bacille ?",
    ["Un quart"],
    ["Environ deux milliards", "Estimation OMS"],
    "Fraction",
    "Seule une minorité développera la maladie.",
    ("OMS · Rapport mondial sur la tuberculose", "https://www.who.int/teams/global-tuberculosis-programme/tb-reports"), saisie=unique("+Un quart", "Un centième", "Un vingtième", "Les trois quarts")))
C(Carte("v71-159-50", "159-07", "seuils", "Une toux qui s’installe", "unique", 4,
    "Toux traînante : dès quelle ancienneté évoquer une tuberculose pulmonaire ?",
    ["Plus de 3 semaines"],
    ["Radiographie du thorax", "Isolement si doute"],
    "Ancienneté",
    "Fièvre du soir et amaigrissement renforcent la suspicion.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Plus de 3 semaines", "Plus de 3 jours", "Plus de 6 mois", "Plus d’un an")))
C(Carte("v71-159-51", "159-07", "signes", "Le stéthoscope déçoit", "unique", 5,
    "Tuberculose pulmonaire excavée : que donne l’auscultation, en général ?",
    ["Un résultat souvent normal"],
    ["Discordance avec l’image", "Crachats à prélever"],
    "Auscultation",
    "L’examen clinique ne suffit pas à écarter la maladie.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 159", "https://www.infectiologie.com"), saisie=unique("+Un résultat souvent normal", "Un souffle tubaire", "Un frottement pleural", "Des sibilants diffus")))
