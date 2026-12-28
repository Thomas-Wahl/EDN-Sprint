"""Item 367 · Impact de l’environnement sur la santé."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEMT = ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 367", "https://www.chu-rouen.fr/sfmt")
SPF = ("Santé publique France · Pollution de l’air ambiant, impact sur la mortalité en France (2021)", "https://www.santepubliquefrance.fr")

LOT = Lot(items=[367], theme={367: "prevention"}, icone={367: "lungs"}, etiquette={367: "Environnement et santé"})
C = LOT.cartes.append

C(Carte("envi-sources", "367-01", "sante-publique", "Sources d’exposition environnementales", "sort", 2,
    "Source d’exposition de l’air intérieur ou de l’air extérieur ?",
    ["Radon : intérieur"],
    ["Monoxyde de carbone", "Particules fines"],
    "Intérieur ou extérieur",
    "Sources d’exposition environnementales : air extérieur (particules fines PM2,5 et PM10 du trafic, du chauffage au bois et de l’industrie, dioxyde d’azote, ozone), air intérieur (radon, monoxyde de carbone des appareils de chauffage, tabagisme passif, composés organiques volatils, moisissures, acariens), eau et alimentation (plomb, nitrates, pesticides, perturbateurs endocriniens), sols, bruit, rayonnements (ultraviolets, ionisants), chaleur (canicules) et milieu professionnel.",
    SPF, saisie=tri("Air intérieur", "Air extérieur", a=["Radon", "Monoxyde de carbone", "Moisissures"], b=["Particules du trafic", "Ozone", "Dioxyde d’azote"])))
C(Carte("envi-epidemio", "367-02", "sante-publique", "Épidémiologie des pathologies environnementales", "truefalse", 3,
    "Vrai ou faux sur l’impact de la pollution de l’air en France ?",
    ["Environ 40 000 décès par an liés aux PM2,5"],
    ["PM2,5", "Mortalité"],
    "Pollution de l’air",
    "La pollution de l’air ambiant par les particules fines PM2,5 est responsable d’environ 40 000 décès prématurés par an en France (Santé publique France 2021), soit environ 7 % de la mortalité ; effets cardiovasculaires (infarctus, AVC), respiratoires (asthme, BPCO) et cancer du poumon (cancérogène certain du CIRC). Le radon est la deuxième cause de cancer du poumon après le tabac. Le monoxyde de carbone cause une centaine de décès par an. Les canicules entraînent une surmortalité (15 000 décès en 2003).",
    SPF, saisie=vrai_faux("V Les PM2,5 causent environ 40 000 décès par an | Les PM2,5 causent environ 400 décès par an", "V Le radon est la deuxième cause de cancer du poumon | Le radon est une cause négligeable de cancer du poumon", "F La pollution de l’air n’a pas d’effet cardiovasculaire | La pollution de l’air a des effets cardiovasculaires", "F Le radon est un gaz d’origine industrielle | Le radon est un gaz d’origine naturelle")))
C(Carte("envi-respiratoires", "367-03", "maladies", "Maladies professionnelles respiratoires", "match", 2,
    "Associez chaque maladie respiratoire professionnelle à son exposition typique.",
    ["Mésothéliome → amiante"],
    ["Silice", "Boulanger"],
    "Trois catégories",
    "Trois grandes catégories de maladies professionnelles respiratoires : cancers (cancer bronchopulmonaire et mésothéliome pleural, amiante surtout, aussi silice, chrome, nickel, rayonnements ionisants, gaz d’échappement diesel), asthme et rhinite professionnels (farine chez le boulanger, isocyanates des peintures, ammoniums quaternaires, persulfates chez la coiffeuse, latex), et pneumoconioses ou BPCO (silicose, asbestose, bérylliose ; BPCO des mineurs et du secteur agricole). Toujours rechercher l’exposition professionnelle et déclarer en maladie professionnelle.",
    CEMT, saisie=appariement(("Mésothéliome pleural", "Amiante"), ("Silicose", "Silice cristalline"), ("Asthme du boulanger", "Farine"), ("Asthme aux isocyanates", "Peintures"))))
C(Carte("envi-voies", "367-04", "mecanismes", "Voies d’exposition", "multi", 2,
    "Voies d’exposition d’un toxique environnemental ?",
    ["Voie respiratoire"],
    ["Contact", "Ingestion"],
    "Trois voies",
    "Voies d’exposition : respiratoire (inhalation de gaz, vapeurs, particules, principale voie en milieu professionnel), cutanée (passage transcutané des solvants, pesticides, ou action locale), digestive (ingestion d’eau ou d’aliments contaminés, mains souillées, comportement main-bouche de l’enfant pour le plomb), plus rarement transplacentaire ou parentérale. La dose interne dépend de la voie, de la durée et de la fréquence d’exposition.",
    CEMT, saisie=multiple("+Respiratoire", "+Cutanée", "+Digestive", "+Transplacentaire", "Auditive", "Oculaire par la lumière")))
C(Carte("envi-metrologie", "367-05", "methodologie", "Métrologie des expositions", "truefalse", 2,
    "Vrai ou faux sur la métrologie des expositions ?",
    ["Mesure de la concentration dans l’air"],
    ["VLEP", "Prélèvement"],
    "Mesure atmosphérique",
    "La métrologie des expositions mesure la concentration d’un polluant dans le milieu (air ambiant ou air des lieux de travail, eau, sol), par prélèvements atmosphériques d’ambiance (point fixe) ou individuels (capteur porté au niveau des voies respiratoires). Les résultats sont comparés à des valeurs de référence : valeurs limites d’exposition professionnelle (VLEP, sur 8 heures ou court terme), valeurs guides de l’OMS pour l’air ambiant. Elle évalue l’exposition externe, alors que la surveillance biologique évalue la dose interne.",
    CEMT, saisie=vrai_faux("V Elle mesure la concentration dans le milieu", "V Les résultats sont comparés à des VLEP | Les résultats ne sont pas comparés à des valeurs limites", "F Elle mesure la dose absorbée par l’organisme", "F Les prélèvements individuels sont interdits | Les prélèvements individuels sont possibles")))
C(Carte("envi-biologique", "367-06", "biologie", "Surveillance biologique des expositions", "single", 2,
    "Indicateur biologique d’exposition au plomb ?",
    ["Plombémie"],
    ["Biométrologie", "Indicateur"],
    "Dose interne",
    "La surveillance biologique des expositions dose une substance ou ses métabolites dans un milieu biologique (sang, urine, air expiré) : elle reflète la dose interne, toutes voies confondues (respiratoire, cutanée, digestive), et tient compte des équipements de protection. Exemples : plombémie (plomb), cotinine urinaire (tabac), carboxyhémoglobine (monoxyde de carbone), mercure urinaire, solvants ou leurs métabolites urinaires en fin de poste. Résultats comparés à des valeurs biologiques de référence.",
    CEMT, saisie=unique("+Plombémie", "Concentration de plomb dans l’air", "Radiographie pulmonaire", "Spirométrie")))
C(Carte("envi-structures", "367-07", "sante-publique", "Structures de prise en charge", "multi", 3,
    "Structures de prise en charge des pathologies environnementales et professionnelles ?",
    ["Centres régionaux de pathologies professionnelles et environnementales"],
    ["Vigilance nationale", "Entreprise"],
    "Réseau RNV3P",
    "Structures : centres régionaux de pathologies professionnelles et environnementales (CRPPE, consultations hospitalières spécialisées, réseau RNV3PE), services de prévention et de santé au travail (médecin du travail), centres antipoison (toxicovigilance), ARS (santé-environnement, contrôle de l’eau, habitat insalubre), conseillers médicaux en environnement intérieur (visite du logement d’un patient asthmatique), Santé publique France et Anses (évaluation des risques).",
    CEMT, saisie=multiple("+Centres régionaux de pathologies professionnelles et environnementales", "+Services de santé au travail", "+Centres antipoison", "+Conseillers médicaux en environnement intérieur", "Centres de PMI", "Centres de lutte contre le cancer")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "envi-sources": "edn-367-01-v58",
    "envi-epidemio": "lot-367-02",
    "envi-respiratoires": "lot-367-03",
    "envi-voies": "lot-367-04",
    "envi-metrologie": "lot-367-05",
    "envi-biologique": "lot-367-06",
    "envi-structures": "lot-367-07"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("envi-w-metro", "367-05", "methodologie", "Métrologie des expositions", "single", 6,
    "Mesure d’un toxique dans le sang ou les urines d’un travailleur : nom ?",
    ["Biométrologie"],
    ["Dose interne", "Indicateur biologique", "Plomb"],
    "Mesure dans l’organisme",
    "Métrologie : atmosphérique (concentration dans l’air, prélèvements individuels ou d’ambiance) et biométrologie (dosage du toxique ou de ses métabolites dans les milieux biologiques, ex. plombémie), qui intègre toutes les voies.",
    CEMT, saisie=unique("+Biométrologie", "Métrologie atmosphérique", "Dosimétrie", "Cartographie des risques du poste de travail")))
C(Carte("envi-w-src", "367-01", "sante-publique", "Sources d’exposition", "single", 6,
    "Source principale d’exposition au radon ?",
    ["Sol granitique"],
    ["Gaz radioactif", "Sous-sols", "Bretagne"],
    "Origine géologique",
    "Radon : gaz radioactif naturel issu du sol (granites, régions comme la Bretagne, le Massif central), qui s’accumule dans les bâtiments mal ventilés ; 2e cause de cancer du poumon après le tabac.",
    SPF, saisie=unique("+Sol granitique", "Combustion du bois", "Eau du robinet", "Ondes émises par les antennes de téléphonie")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("envi-g-src1", "367-01", "etiologies", "Air intérieur : monoxyde de carbone", "single", 5,
    "Céphalées collectives d’une famille l’hiver, chauffage d’appoint : polluant de l’air intérieur ?",
    ["Monoxyde de carbone"],
    ["Combustion", "Hiver"],
    "Source",
    "Sources d’exposition : air intérieur (radon, monoxyde de carbone des appareils à combustion, composés organiques volatils, tabagisme passif, moisissures) ; air extérieur (particules fines, ozone, oxydes d’azote) ; eau, sols, alimentation.",
    SPF, saisie=unique("+Monoxyde de carbone", "Ozone troposphérique", "Radon domestique", "Pollen de graminées")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("envi-e-ind1", "367-05", "biologie", "Prélèvement individuel", "single", 4,
    "Métrologie individuelle : position du capteur ?",
    ["Près du nez et de la bouche"],
    ["Travailleur", "Exposition", "Air"],
    "Position",
    "Métrologie atmosphérique : prélèvements d’ambiance (poste fixe) ou individuels (capteur porté au niveau des voies respiratoires) ; elle mesure l’exposition externe, alors que la surveillance biologique évalue la dose interne.",
    CEMT, saisie=unique("+Près du nez et de la bouche", "Au poignet", "Au sol", "Dans la poche")))
C(Carte("envi-e-dose1", "367-05", "biologie", "Biométrologie : dose interne", "single", 5,
    "Biométrologie : grandeur évaluée ?",
    ["Dose interne"],
    ["Sang", "Urines", "Absorption"],
    "Grandeur",
    "La biométrologie (dosage dans le sang ou les urines) évalue la dose interne, toutes voies d’absorption confondues ; la métrologie atmosphérique évalue l’exposition externe.",
    CEMT, saisie=unique("+Dose interne", "Concentration ambiante", "Bruit", "Débit d’air")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("envi-t-sbe1", "367-06", "methodologie", "Surveillance biologique des expositions", "truefalse", 4,
    "Biométrologie : vrai ou faux ?",
    ["Évaluer"],
    ["Dose interne", "Fin de poste"],
    "Principes",
    "La surveillance biologique des expositions dose une substance ou ses métabolites dans un milieu biologique (sang, urines) ; elle reflète la dose interne, intègre toutes les voies d’absorption et tient compte des équipements de protection. Exemple : solvants ou leurs métabolites urinaires en fin de poste. Résultats comparés à des valeurs biologiques de référence.",
    CEMT, saisie=vrai_faux("V Reflète la dose interne | Reflète seulement l’air ambiant", "V Intègre les protections individuelles | Ignore les protections individuelles", "V Métabolites urinaires en fin de poste | Prélèvement à jeun le lundi matin")))
C(Carte("envi-t-sbe2", "367-06", "methodologie", "Métrologie vs biométrologie", "match", 4,
    "Surveillance des expositions : mesure ?",
    ["Appariement"],
    ["Interne", "Ambiante"],
    "Principes",
    "Métrologie atmosphérique : concentration dans l’air du poste (exposition externe). Biométrologie : substance ou métabolites dans le sang ou les urines (dose interne, toutes voies, protections comprises).",
    CEMT, saisie=appariement(("Air du poste", "Métrologie"), ("Urines de fin de poste", "Biométrologie"), ("Inventaire des produits", "Évaluation des risques"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("envi-o-str1", "367-07", "sante-publique", "Santé environnementale : structures", "multiple", 4,
    "Pathologie liée à l’environnement : structures ressources ?",
    ["Consultations hospitalières spécialisées", "Conseiller en environnement intérieur", "Réseau RNV3PE", "Santé publique France"],
    ["Logement", "Vigilance"],
    "Structures",
    "Consultations hospitalières spécialisées (pathologies professionnelles et environnementales), réseau RNV3PE (vigilance), conseillers médicaux en environnement intérieur (visite du logement d’un patient asthmatique), ARS (habitat insalubre, évaluation des risques), Santé publique France (surveillance), centres antipoison.",
    SPF, saisie=multiple("+Consultations hospitalières spécialisées", "+Conseiller en environnement intérieur", "+Réseau RNV3PE", "+Santé publique France", "Établissement français du sang", "Chambre de commerce")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("envi-a-epi1", "367-02", "sante-publique", "Pathologies environnementales en chiffres", "match", 3,
    "Risque environnemental et donnée : appariez.",
    ["Appariement"],
    ["Environnement", "Exposition"],
    "Épidémiologie",
    "Pollution aux particules fines : ≈ 40 000 décès par an, soit ≈ 7 % de la mortalité (SPF 2021). Monoxyde de carbone : une centaine de décès par an. Radon : cancérogène certain du CIRC (cancer du poumon). Canicules : surmortalité.",
    SPF, saisie=appariement(("Particules fines", "≈ 7 % de la mortalité"), ("Monoxyde de carbone", "Une centaine de décès par an"), ("Radon", "Cancérogène pulmonaire"))))

# --- couverture 2026-12 (vague 26) ---
C(Carte("envi-r2-src1", "367-01", "sante-publique", "Sources d’exposition environnementales", "match", 2,
    "Associer chaque polluant à sa source principale.",
    ["Appariement"],
    ["Environnement", "Pollution"],
    "Sources",
    "Sources d’exposition environnementales : radon, gaz radioactif naturel issu du sol qui s’accumule dans les bâtiments mal ventilés (2e cause de cancer du poumon après le tabac) ; particules fines PM2,5 (trafic, chauffage au bois) ; composés organiques volatils (peintures, colles, produits ménagers) ; monoxyde de carbone (appareils à combustion défectueux).",
    CEMT, saisie=appariement(("Radon", "Sol granitique"), ("Composés organiques volatils", "Peintures et colles"), ("Monoxyde de carbone", "Chaudière défectueuse"), ("PM2,5", "Trafic routier"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("envi-u2-met1", "367-05", "methodologie", "Métrologie des expositions", "match", 3,
    "Associer chaque méthode de métrologie à ce qu’elle mesure.",
    ["Appariement"],
    ["Polluant", "Toxicologie"],
    "Mesures",
    "La métrologie atmosphérique évalue l’exposition externe, par prélèvements atmosphériques d’ambiance ou individuels (air des lieux de travail, valeurs limites ; valeurs guides de l’OMS pour l’air ambiant). La biométrologie dose le toxique ou de ses métabolites dans les milieux biologiques (sang, urines) : dose interne, toutes voies d’absorption confondues.",
    CEMT, saisie=appariement(("Métrologie atmosphérique", "Exposition externe"), ("Biométrologie", "Dose interne"), ("Valeurs guides OMS", "Air ambiant"))))

# --- couverture 2026-12 (vague 31) ---
C(Carte("envi-y2-cat1", "367-03", "maladies", "Maladies professionnelles respiratoires", "match", 2,
    "Associer chaque exposition à sa pathologie respiratoire.",
    ["Appariement"],
    ["Travail", "Inhalation"],
    "Catégories",
    "Trois grandes catégories : cancers (cancer bronchopulmonaire, mésothéliome : amiante, silice, rayonnements ionisants, gaz d’échappement diesel), asthme et BPCO professionnels (farines, isocyanates), pneumoconioses et pneumopathies d’hypersensibilité. Rechercher l’exposition professionnelle et déclarer en maladie professionnelle.",
    CEMT, saisie=appariement(("Amiante", "Mésothéliome"), ("Farine de boulangerie", "Asthme"), ("Silice cristalline", "Silicose"), ("Foin moisi", "Poumon de fermier"))))
C(Carte("envi-y2-voi1", "367-04", "mecanismes", "Voies d’exposition", "truefalse", 2,
    "Voies d’exposition aux toxiques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Toxique", "Exposition"],
    "Voies",
    "Voies d’exposition : respiratoire (principale voie en milieu professionnel), cutanée (passage transcutané des solvants, ou action locale), digestive (comportement main-bouche de l’enfant pour le plomb). La dose interne dépend de la voie.",
    CEMT, saisie=vrai_faux("V Respiratoire : principale au travail | Digestive : principale au travail", "V Solvants : passage cutané | Solvants : sans passage cutané", "V Plomb : main-bouche chez l’enfant | Plomb : inhalation chez l’enfant")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("envi-c3-rad1", "367-01", "sante-publique", "Radon : risque", "unique", 2,
    "Radon : principal risque sanitaire ?",
    ["Cancer du poumon"],
    ["Air intérieur", "Radioactivité"],
    "Risque",
    "Sources d’exposition environnementales : air intérieur (radon : gaz radioactif naturel issu du sol qui s’accumule dans les bâtiments mal ventilés, 2e cause de cancer du poumon après le tabac ; CO par appareils à combustion défectueux ; tabagisme passif ; COV), air extérieur (particules fines du trafic et du chauffage au bois, ozone, NO2).",
    CEMT, saisie=unique("+Cancer du poumon", "Leucémie aiguë de l’enfant", "Asthme allergique", "Cancer de la thyroïde")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("envi-e3-pneu1", "367-03", "maladies", "Pneumoconioses : exposition", "match", 2,
    "Pneumoconiose et exposition : appariez.",
    ["Appariement"],
    ["Travail", "Poumon"],
    "Pneumoconioses",
    "Trois catégories de maladies professionnelles respiratoires : cancers (bronchique et mésothéliome : amiante ; silice, chrome, nickel), pneumopathies immunoallergiques et asthme professionnel (farines, isocyanates, poumon de fermier), pneumoconioses (asbestose : amiante ; silicose : silice ; bérylliose : béryllium ; sidérose : fer).",
    CEMT, saisie=appariement(("Silicose", "Silice cristalline"), ("Asbestose", "Amiante"), ("Bérylliose", "Béryllium"), ("Sidérose", "Oxydes de fer"))))

# --- couverture 2026-12 (vague 39) ---
C(Carte("envi-g3-pol1", "367-01", "sante-publique", "Pollution de l’air extérieur", "multiple", 2,
    "Polluants principaux de l’air extérieur ?",
    ["Particules fines", "Dioxyde d’azote", "Ozone"],
    ["Environnement", "Air"],
    "Polluants",
    "Sources d’exposition : air extérieur (particules fines PM2,5 et PM10, dioxyde d’azote du trafic, ozone, dioxyde de soufre), air intérieur (radon, monoxyde de carbone, tabagisme passif, composés organiques volatils, moisissures, amiante), eau, sols, alimentation ; pollution atmosphérique : maladies cardiovasculaires et respiratoires.",
    SPF, saisie=multiple("+Particules fines", "+Dioxyde d’azote", "+Ozone", "Radon", "Pollen")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("envi-m3-exp1", "367-01", "sante-publique", "Expositions environnementales", "match", 2,
    "Associer chaque polluant environnemental à sa source ou son effet",
    ["Appariement"],
    ["Environnement", "Pollution"],
    "Sources",
    "Sources d’exposition environnementales : radon (gaz radioactif naturel issu du sol qui s’accumule dans les bâtiments mal ventilés, 2e cause de cancer du poumon après le tabac), monoxyde de carbone (appareils à combustion défectueux), particules fines PM2,5 (trafic, chauffage au bois), composés organiques volatils (peintures, colles), tabagisme passif.",
    CEMT, saisie=appariement(("Radon", "Cancer du poumon"), ("Monoxyde de carbone", "Chauffage défectueux"), ("Particules fines PM2,5", "Chauffage au bois"), ("Composés organiques volatils", "Peintures et colles"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("envi-o3-src1", "367-01", "sante-publique", "Expositions environnementales : sources", "match", 2,
    "Pollution de l’environnement : relier chaque substance à son origine habituelle",
    ["Appariement"],
    ["Environnement", "Exposition"],
    "Sources",
    "Sources d’exposition environnementales : radon (gaz radioactif naturel issu du sol qui s’accumule dans les bâtiments mal ventilés ; 2e cause de cancer du poumon après le tabac), monoxyde de carbone (appareils à combustion défectueux), particules fines (trafic routier, chauffage au bois, air extérieur), plomb (peintures anciennes, canalisations), tabagisme passif, perturbateurs endocriniens (plastiques, pesticides).",
    CEMT, saisie=appariement(("Radon", "Sol granitique"), ("Monoxyde de carbone", "Chaudière défectueuse"), ("Plomb", "Peintures anciennes"), ("Particules fines", "Chauffage au bois"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("envi-q3-rad1", "367-01", "sante-publique", "Radon : cancer du poumon", "unique", 2,
    "Radon : rang parmi les causes de cancer du poumon ?",
    ["2e après le tabac"],
    ["Logement", "Poumon"],
    "Rang",
    "Sources d’exposition environnementales : radon (gaz radioactif naturel issu du sol qui s’accumule dans les bâtiments mal ventilés, 2e cause de cancer du poumon après le tabac), monoxyde de carbone (appareils à combustion défectueux), plomb (peintures anciennes, canalisations), particules fines (trafic routier).",
    SPF, saisie=unique("+2e après le tabac", "1re devant le tabac", "5e", "Aucun lien prouvé")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("envi-t3-co1", "367-01", "etiologies", "Combustion défectueuse", "unique", 2,
    "Appareils à combustion défectueux au domicile : polluant en cause ?",
    ["Monoxyde de carbone"],
    ["Domicile", "Chauffage"],
    "Polluant",
    "Sources d’exposition environnementales : air extérieur (particules fines, ozone, NO2), air intérieur (monoxyde de carbone des appareils à combustion défectueux, tabagisme passif, composés organiques volatils, moisissures), radon (gaz radioactif naturel issu du sol qui s’accumule dans les bâtiments mal ventilés), plomb des peintures anciennes.",
    CEMT, saisie=unique("+Monoxyde de carbone", "Radon", "Plomb", "Amiante des faux plafonds")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-367-01", "367-05", "seuils", "Risque professionnel", "unique", 7,
    "Valeur limite d’exposition professionnelle : moyenne sur quelle durée ?",
    ["8 heures"],
    ["Un poste de travail", "Court terme : 15 minutes"],
    "Repère",
    "Exprimée en ppm ou en mg/m³.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 367", "https://www.chu-rouen.fr/sfmt"), saisie=unique("+8 heures", "1 seconde", "24 heures", "1 an")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-367-02", "367-05", "sante-publique", "Santé et environnement", "unique", 7,
    "Bruit au travail : quel appareil porte le salarié toute la journée ?",
    ["Exposimètre"],
    ["Niveau sur 8 heures", "Micro près de l’oreille"],
    "Santé publique",
    "Sonomètre : mesure ponctuelle.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 367", "https://www.chu-rouen.fr/sfmt"), saisie=unique("+Exposimètre", "Audiomètre", "Tympanomètre", "Anémomètre")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-367-03", "367-06", "sante-publique", "Santé et environnement", "unique", 7,
    "Plombémie de l’enfant : à partir de quel seuil déclarer le saturnisme ?",
    ["50 µg/L"],
    ["Avant 18 ans", "Maladie à déclaration obligatoire"],
    "Repère",
    "Vigilance dès 25.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 367", "https://www.chu-rouen.fr/sfmt"), saisie=unique("+50 µg/L", "5 µg/L", "500 µg/L", "1 000 µg/L")))
C(Carte("v70-367-04", "367-06", "sante-publique", "Santé et environnement", "unique", 7,
    "Biométrologie du benzène : quand recueillir les urines ?",
    ["En fin de poste"],
    ["Acide S-phénylmercapturique", "Fumeur à interpréter"],
    "Santé publique",
    "Fin de semaine selon le toxique.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 367", "https://www.chu-rouen.fr/sfmt"), saisie=unique("+En fin de poste", "Avant l’embauche", "Après une semaine de repos", "Au réveil à jeun")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-367-05", "367-02", "sante-publique", "Environnement", "unique", 7,
    "Radon : quel gaz, issu de quoi ?",
    ["Radioactif, issu de l’uranium du sol"],
    ["Bretagne, Massif central", "Aérer les sous-sols"],
    "Santé publique",
    "≈ 3 000 décès par an.",
    ("Santé publique France · Pollution de l’air ambiant, impact sur la mortalité en France (2021)", "https://www.santepubliquefrance.fr"), saisie=unique("+Radioactif, issu de l’uranium du sol", "Toxique, issu de l’essence", "Inerte, issu de l’air", "Irritant, issu du chlore")))
C(Carte("v70-367-06", "367-03", "etiologies", "Maladies professionnelles", "unique", 7,
    "Soudeur, frissons le soir, guéri le lendemain : quelle cause ?",
    ["Fièvre des métaux"],
    ["Oxyde de zinc", "Lundi, tolérance ensuite"],
    "Étiologie",
    "Galvanisation.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 367", "https://www.chu-rouen.fr/sfmt"), saisie=unique("+Fièvre des métaux", "Paludisme", "Tuberculose", "Asthme à la farine")))
C(Carte("v71-367-01", "367-04", "seuils", "Particules fines", "unique", 6,
    "Pollution de l’air : quelle taille de particules atteint les alvéoles pulmonaires ?",
    ["PM2,5"],
    ["Trafic, chauffage au bois", "Risque cardiovasculaire"],
    "Taille",
    "Plus une particule est petite, plus elle pénètre loin. Les PM10 s’arrêtent surtout dans les bronches.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 367", "https://www.chu-rouen.fr/sfmt"), saisie=unique("+PM2,5", "PM10", "PM50", "PM100")))
C(Carte("v71-367-02", "367-01", "sante-publique", "Perturbateur endocrinien", "unique", 5,
    "Biberons et tickets de caisse : quel perturbateur endocrinien a été interdit ?",
    ["Bisphénol A"],
    ["Plastiques et résines", "Effet hormonal"],
    "Substance",
    "Interdit dans les biberons depuis 2010 et dans les contenants alimentaires en France depuis 2015.",
    ("Santé publique France · Pollution de l’air ambiant, impact sur la mortalité en France (2021)", "https://www.santepubliquefrance.fr"), saisie=unique("+Bisphénol A", "Benzène", "Dioxyde de titane", "Formaldéhyde")))
C(Carte("v71-367-03", "367-04", "sante-publique", "Assez fines pour descendre", "unique", 3,
    "Pic de pollution hivernal : quelles particules franchissent les bronchioles ?",
    ["PM2,5"],
    ["Diamètre en micromètres", "Chauffage au bois"],
    "Particules",
    "Les plus grosses restent dans le nez et les bronches.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 367", "https://www.chu-rouen.fr/sfmt"), saisie=unique("+PM2,5", "PM10", "PM40", "PM100")))
C(Carte("v71-367-04", "367-05", "seuils", "Une journée de travail", "unique", 7,
    "VLEP : sur quelle durée s’en fait la moyenne ?",
    ["8 heures"],
    ["Poste de travail", "Court terme à part"],
    "Durée",
    "La valeur de court terme porte sur 15 minutes.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 367", "https://www.chu-rouen.fr/sfmt"), saisie=unique("+8 heures", "15 secondes", "24 heures", "1 mois")))
C(Carte("v71-367-05", "367-05", "biologie", "Un micro sur l’épaule", "unique", 7,
    "Mesure individuelle du bruit sur un poste entier : quel instrument ?",
    ["Exposimètre"],
    ["85 dB(A)", "Fixé près de l’oreille"],
    "Instrument",
    "Le sonomètre, lui, mesure un instant et un lieu.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 367", "https://www.chu-rouen.fr/sfmt"), saisie=unique("+Exposimètre", "Audiomètre", "Spiromètre", "Luxmètre")))
C(Carte("v71-367-06", "367-07", "sante-publique", "Un visiteur à la maison", "unique", 4,
    "Asthme et moisissures au domicile : quel professionnel vient visiter le logement ?",
    ["Conseiller en environnement intérieur"],
    ["Sur prescription médicale", "Mesures d’humidité"],
    "Professionnel",
    "Il remet un rapport au médecin et à l’occupant.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 367", "https://www.chu-rouen.fr/sfmt"), saisie=unique("+Conseiller en environnement intérieur", "Inspecteur du travail", "Technicien du gaz", "Expert en assurances")))
C(Carte("v71-367-07", "367-05", "sante-publique", "Dans le corps ou dans l’air", "unique", 6,
    "Surveillance d’un toxique au travail : comment nomme-t-on sa mesure dans l’air de l’atelier ?",
    ["La métrologie d’ambiance"],
    ["Capteur porté ou fixe", "Valeurs limites"],
    "Mesure",
    "La biométrologie mesure, elle, dans le sang ou les urines.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 367", "https://www.chu-rouen.fr/sfmt"), saisie=unique("+La métrologie d’ambiance", "La biométrologie", "La toxicovigilance", "L’épidémiologie")))
C(Carte("v71-367-08", "367-05", "sante-publique", "Le plomb du vendredi", "unique", 6,
    "Plombémie d’un ouvrier de fonderie : de quel type de surveillance s’agit-il ?",
    ["Une biométrologie"],
    ["Dose vraiment absorbée", "Sang ou urines"],
    "Type",
    "Elle tient compte de toutes les voies d’absorption.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 367", "https://www.chu-rouen.fr/sfmt"), saisie=unique("+Une biométrologie", "Une métrologie d’ambiance", "Un dépistage de masse", "Une étude cas-témoins")))
