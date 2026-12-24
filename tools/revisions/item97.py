"""Item 97 · Polyradiculonévrite aiguë inflammatoire (syndrome de Guillain-Barré)."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEN = ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr")
EAN = ("EAN/PNS 2023 · van Doorn PA et al. Guideline on diagnosis and treatment of Guillain-Barré syndrome. Eur J Neurol 2023;30:3646-74", "https://doi.org/10.1111/ene.16073")

LOT = Lot(items=[97], theme={97: "neuro"}, icone={97: "brain"}, etiquette={97: "Guillain-Barré"})
C = LOT.cartes.append

C(Carte("pra-definition", "97-01", "maladies", "Définition d’une polyradiculonévrite", "single", 1,
    "Comment définit-on une polyradiculonévrite ?",
    ["Atteinte des racines et des troncs nerveux"],
    ["Proximal et distal", "Démyélinisation"],
    "Définition",
    "Une polyradiculonévrite est une atteinte diffuse, bilatérale et symétrique du système nerveux périphérique touchant à la fois les racines (atteinte proximale, d’où la dissociation albuminocytologique du LCS) et les troncs nerveux (atteinte distale), d’origine le plus souvent dysimmunitaire. Le déficit moteur est donc à la fois proximal et distal, contrairement à la polyneuropathie longueur-dépendante, purement distale.",
    CEN, saisie=unique("+Atteinte des racines et des troncs nerveux", "Atteinte des cornes antérieures de la moelle", "Atteinte de la jonction neuromusculaire", "Atteinte distale longueur-dépendante isolée")))
C(Carte("pra-formes", "97-02", "maladies", "Formes de polyradiculonévrites", "match", 2,
    "Associez chaque forme de polyradiculonévrite à sa caractéristique.",
    ["PIDC → aggravation au-delà de 8 semaines"],
    ["Durée", "Miller Fisher"],
    "Formes cliniques",
    "Aiguë (syndrome de Guillain-Barré) : phase d’extension inférieure à 4 semaines ; forme démyélinisante (AIDP, la plus fréquente en Europe) ou axonale (AMAN, après Campylobacter, anticorps anti-GM1, plus fréquente en Asie). Subaiguë : extension entre 4 et 8 semaines. Chronique (PIDC) : progression au-delà de 8 semaines, sensible aux corticoïdes. Syndrome de Miller Fisher : ophtalmoplégie, ataxie, aréflexie, anticorps anti-GQ1b.",
    CEN, saisie=appariement(("Guillain-Barré", "Extension en moins de 4 semaines"), ("Polyradiculonévrite chronique", "Progression au-delà de 8 semaines"), ("Syndrome de Miller Fisher", "Ophtalmoplégie, ataxie, aréflexie"), ("Forme axonale motrice", "Anticorps anti-GM1 après Campylobacter"))))
C(Carte("pra-diagnostic", "97-03", "signes", "Diagnostic du syndrome de Guillain-Barré", "multi", 1,
    "Quels éléments cliniques évoquent un syndrome de Guillain-Barré ?",
    ["Déficit ascendant symétrique, aréflexie, paresthésies"],
    ["Examen des réflexes", "Ascendant"],
    "Diagnostic",
    "Tableau : paresthésies distales et douleurs (rachialgies, radiculalgies) puis déficit moteur bilatéral et symétrique, ascendant, d’installation rapide (jours), proximal et distal, aréflexie ostéotendineuse généralisée, atteinte des nerfs crâniens possible (diplégie faciale), troubles sensitifs objectifs souvent discrets, dysautonomie. Diagnostic clinique, conforté par la PL (dissociation albuminocytologique) et l’ENMG (bloc de conduction, ralentissement des vitesses, allongement des latences distales et des ondes F, parfois normal au début). L’urgence est de reconnaître la maladie et sa gravité.",
    CEN, saisie=multiple("+Déficit moteur bilatéral et symétrique", "+Aréflexie ostéotendineuse", "+Paresthésies distales", "+Diplégie faciale", "Niveau sensitif thoracique", "Réflexes vifs et polycinétiques")))
C(Carte("pra-declencheurs", "97-04", "etiologies", "Événements déclenchants", "multi", 1,
    "Quels événements peuvent précéder un syndrome de Guillain-Barré ?",
    ["Campylobacter, CMV, EBV, Zika, chirurgie"],
    ["Mimétisme moléculaire", "2 à 4 semaines"],
    "Événements déclenchants",
    "Un événement déclenchant est retrouvé dans environ deux tiers des cas, 1 à 4 semaines avant : infection digestive (Campylobacter jejuni, formes axonales sévères) ou respiratoire, CMV, EBV, VIH (primo-infection, LCS avec cellules), Mycoplasma pneumoniae, hépatite E, Zika, SARS-CoV-2, plus rarement chirurgie ou vaccination (risque très faible, sans contre-indication générale aux vaccins). Le mécanisme est un mimétisme moléculaire (anticorps anti-gangliosides).",
    CEN, saisie=multiple("+Gastro-entérite à Campylobacter jejuni", "+Infection à CMV", "+Primo-infection VIH", "+Infection à Zika", "Traumatisme crânien", "Entorse de cheville")))
C(Carte("pra-phases", "97-05", "signes", "Phases évolutives", "order", 1,
    "Classez les trois phases d’évolution du syndrome de Guillain-Barré.",
    ["Extension, plateau, récupération"],
    ["4 semaines", "Récupération"],
    "Trois phases",
    "Phase d’extension : moins de 4 semaines par définition (nadir souvent atteint en 2 semaines), période des complications aiguës. Phase de plateau : quelques jours à semaines. Phase de récupération : plusieurs semaines à mois, dans l’ordre inverse de l’installation ; 80 % récupèrent la marche autonome à 6 mois, mais séquelles possibles (fatigue, déficit distal), mortalité de 3 à 5 %. Facteurs de mauvais pronostic : âge élevé, diarrhée initiale, installation rapide, déficit sévère, atteinte axonale.",
    CEN, saisie=ordre("Phase d’extension", "Phase de plateau", "Phase de récupération")))
C(Carte("pra-pl", "97-06", "biologie", "Ponction lombaire du Guillain-Barré", "single", 1,
    "Quel résultat de ponction lombaire est typique d’un syndrome de Guillain-Barré ?",
    ["Dissociation albuminocytologique"],
    ["Dissociation", "Liquide clair"],
    "Ponction lombaire",
    "LCS typique : dissociation albuminocytologique, c’est-à-dire hyperprotéinorachie (souvent > 1 g/L) avec cellularité normale (< 10 éléments/mm³). Elle peut manquer la première semaine (une PL normale précoce n’élimine pas le diagnostic). Une pléiocytose > 50 éléments/mm³ doit faire évoquer un autre diagnostic : primo-infection VIH, maladie de Lyme, méningoradiculite infectieuse ou carcinomateuse, lymphome.",
    CEN, saisie=unique("+Protéinorachie élevée avec cellularité normale", "Pléiocytose avec glycorachie basse", "Pléiocytose à polynucléaires", "Bandes oligoclonales isolées")))
C(Carte("pra-gravite", "97-07", "signes", "Gravité du Guillain-Barré", "multi", 1,
    "Quels éléments imposent une surveillance en réanimation au cours d’un Guillain-Barré ?",
    ["Troubles de déglutition, CV basse, dysautonomie"],
    ["Fonction respiratoire", "Atteinte bulbaire"],
    "Signes de gravité",
    "Gravité : atteinte respiratoire (dyspnée, toux inefficace, capacité vitale < 20 mL/kg ou chute de 30 %, impossibilité de compter jusqu’à 20 en une expiration, respiration paradoxale), troubles de la déglutition (fausses routes, paralysie pharyngolaryngée), dysautonomie (troubles du rythme, bradycardie extrême, variations tensionnelles majeures, rétention urinaire), extension rapide, tétraplégie. Ces patients sont surveillés en unité de soins intensifs ou réanimation (environ 25 % nécessitent une ventilation mécanique). Surveillance pluriquotidienne de la capacité vitale.",
    EAN, saisie=multiple("+Capacité vitale inférieure à 20 mL/kg", "+Troubles de la déglutition", "+Troubles du rythme cardiaque", "+Extension rapide vers les membres supérieurs", "Paresthésies distales isolées", "Réflexes achilléens abolis isolément")))
C(Carte("pra-pec", "97-08", "prises-en-charge", "Traitement du Guillain-Barré", "truefalse", 2,
    "Prise en charge du syndrome de Guillain-Barré : vrai ou faux ?",
    ["Immunoglobulines IV ou échanges plasmatiques"],
    ["Corticoïdes", "Prévention"],
    "Principes de prise en charge",
    "Hospitalisation, en réanimation si gravité. Traitement spécifique si perte de la marche autonome ou aggravation rapide, dans les 2 à 4 premières semaines : immunoglobulines polyvalentes IV (0,4 g/kg/j pendant 5 jours) ou échanges plasmatiques, d’efficacité équivalente (pas d’association). Les corticoïdes sont inefficaces. Traitement symptomatique : prévention thromboembolique (HBPM, contention), nursing et prévention des escarres, kinésithérapie précoce, antalgiques (douleurs neuropathiques), prévention des fausses routes, surveillance de la dysautonomie, soutien psychologique.",
    EAN, saisie=vrai_faux("V Les immunoglobulines IV et les échanges plasmatiques ont une efficacité équivalente | Les immunoglobulines IV sont bien plus efficaces que les échanges plasmatiques", "V Une prévention thromboembolique est nécessaire | La prévention thromboembolique est inutile", "V La kinésithérapie est précoce | La kinésithérapie attend la récupération complète", "F Les corticoïdes sont le traitement de référence | Les corticoïdes sont inefficaces", "F Immunoglobulines et échanges plasmatiques doivent être associés | Immunoglobulines et échanges plasmatiques ne s’associent pas")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "pra-definition": "edn-097-01-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("pra-v-cv", "097-07", "signes", "Gravité du Guillain-Barré", "single", 6,
    "Guillain-Barré : paramètre de surveillance respiratoire au lit ?",
    ["Capacité vitale"],
    ["Spirométrie", "Litres", "Intubation"],
    "Ventilation",
    "Signes de gravité imposant la réanimation : troubles de déglutition, capacité vitale < 20 mL/kg ou en baisse rapide, toux inefficace, dysautonomie (troubles du rythme, labilité tensionnelle), tétraplégie rapide. Le débit de pointe et la saturation sont trompeurs.",
    EAN, saisie=unique("+Capacité vitale", "Débit expiratoire de pointe", "Gaz du sang horaire", "Radiographie quotidienne")))
C(Carte("pra-v-diag", "097-03", "signes", "Diagnostic du Guillain-Barré", "truefalse", 6,
    "Clinique du syndrome de Guillain-Barré : vrai ou faux ?",
    ["Déficit ascendant symétrique, aréflexie"],
    ["Bilatéral", "Réflexes", "Moelle"],
    "Polyradiculonévrite",
    "Guillain-Barré : paresthésies distales, déficit moteur symétrique, ascendant, aréflexie, parfois atteinte des nerfs crâniens (diplégie faciale), douleurs, souvent après une infection. Un niveau sensitif oriente vers une atteinte médullaire.",
    CEN, saisie=vrai_faux("V Le déficit est symétrique et ascendant | Le déficit est asymétrique et descendant",
                          "V Les réflexes sont abolis | Les réflexes sont vifs",
                          "F Un niveau sensitif est typique | Un niveau sensitif oriente vers la moelle")))
C(Carte("pra-v-phases", "097-05", "maladies", "Phases du Guillain-Barré", "single", 6,
    "Guillain-Barré : durée maximale de la phase d’extension ?",
    ["4 semaines"],
    ["Nadir", "Aggravation", "Au-delà : chronique"],
    "Puis plateau",
    "Trois phases : extension (moins de 4 semaines, nadir souvent vers 2 semaines), plateau (quelques jours à semaines), récupération (semaines à mois, séquelles possibles). Une aggravation au-delà de 8 semaines fait évoquer une PIDC.",
    CEN, saisie=unique("+4 semaines", "Moins de 2 jours", "8 semaines", "12 semaines")))
C(Carte("pra-v-pl", "097-06", "biologie", "Ponction lombaire du Guillain-Barré", "single", 6,
    "Guillain-Barré suspecté, PL à J2 : protéinorachie normale. Conclusion ?",
    ["Diagnostic non éliminé"],
    ["Retard", "Albumine", "Répéter"],
    "Hyperprotéinorachie différée",
    "PL typique : dissociation albuminocytologique (protéinorachie élevée, cellularité < 50/mm³). Elle peut manquer la première semaine. Une pléiocytose importante doit faire évoquer une autre cause (VIH, Lyme, lymphome, poliomyélite).",
    EAN, saisie=unique("+Diagnostic non éliminé", "Diagnostic définitivement exclu", "Méningite associée", "Polyradiculonévrite chronique")))
C(Carte("pra-w-rea", "097-07", "signes", "Gravité du Guillain-Barré", "single", 6,
    "Guillain-Barré : signe imposant la réanimation ?",
    ["Troubles de déglutition"],
    ["Bulbaire", "Fausse route", "Pneumopathie"],
    "Atteinte des nerfs crâniens",
    "Indications de réanimation : troubles de déglutition, insuffisance respiratoire (capacité vitale < 20 mL/kg ou baisse rapide), dysautonomie (troubles du rythme, instabilité tensionnelle), extension rapide.",
    CEN, saisie=unique("+Troubles de déglutition", "Paresthésies distales", "Lombalgies", "Aréflexie")))
C(Carte("pra-w-diag", "097-03", "methodologie", "Diagnostic du Guillain-Barré", "single", 6,
    "Guillain-Barré : examen confirmant l’atteinte démyélinisante ?",
    ["Électroneuromyogramme"],
    ["Conduction", "Blocs", "Latences"],
    "Électrophysiologie",
    "Diagnostic : clinique (déficit ascendant, symétrique, aréflexie), ponction lombaire (dissociation albuminocytologique, parfois absente au début), ENMG (allongement des latences distales, blocs de conduction, abolition des ondes F).",
    EAN, saisie=unique("+Électroneuromyogramme", "IRM cérébrale", "Électroencéphalogramme", "Biopsie neuromusculaire du nerf sural")))
C(Carte("pra-w-phases", "097-05", "signes", "Évolution", "single", 6,
    "Trois phases d’évolution d’une polyradiculonévrite aiguë ?",
    ["Extension, plateau, récupération"],
    ["Ordre", "Quatre semaines", "Pronostic"],
    "Chronologie",
    "Évolution : phase d’extension (< 4 semaines, nadir en 2 semaines le plus souvent), phase de plateau (jours à semaines), phase de récupération (semaines à mois), séquelles possibles.",
    CEN, saisie=unique("+Extension, plateau, récupération", "Plateau, extension, rechute", "Récupération, extension, plateau", "Extension continue")))
C(Carte("pra-w-pl", "097-06", "biologie", "Ponction lombaire", "single", 6,
    "Guillain-Barré : cellularité attendue du LCS ?",
    ["< 10 éléments/mm³"],
    ["Dissociation", "Lymphocytes", "Normal"],
    "Cellules",
    "LCS du Guillain-Barré : dissociation albuminocytologique (protéinorachie élevée, cellularité < 10/mm³). Une pléiocytose > 50/mm³ doit faire évoquer un autre diagnostic (VIH, Lyme, méningoradiculite, lymphome).",
    EAN, saisie=unique("+< 10 éléments/mm³", "> 50 éléments/mm³", "> 1 000 polynucléaires/mm³", "Nombreuses hématies non lysées")))
C(Carte("pra-w-def", "097-01", "maladies", "Définition", "single", 6,
    "Polyradiculonévrite aiguë : mécanisme ?",
    ["Atteinte auto-immune des racines et nerfs"],
    ["Démyélinisation", "Post-infectieux", "Myéline"],
    "Physiopathologie",
    "Polyradiculonévrite aiguë inflammatoire (Guillain-Barré) : atteinte auto-immune, le plus souvent démyélinisante, des racines et des nerfs périphériques, souvent post-infectieuse (Campylobacter jejuni, CMV, EBV, Zika), d’installation < 4 semaines.",
    CEN, saisie=unique("+Atteinte auto-immune des racines et nerfs", "Atteinte de la corne antérieure", "Atteinte musculaire", "Atteinte jonctionnelle")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("pra-u-gb1", "097-03", "signes", "Guillain-Barré", "truefalse", 5,
    "Signes du syndrome de Guillain-Barré : vrai ou faux ?",
    ["Aréflexie, nerfs crâniens possibles"],
    ["Ascendant", "Symétrique", "Réflexes"],
    "Clinique",
    "Guillain-Barré : déficit moteur symétrique, ascendant, d’installation rapide (< 4 semaines), aréflexie, troubles sensitifs objectifs souvent discrets, atteinte des nerfs crâniens possible (diplégie faciale) ; l’urgence est de reconnaître la maladie et ses signes de gravité.",
    CEN, saisie=vrai_faux("V Une diplégie faciale est possible | Les nerfs crâniens sont épargnés",
                          "V Les troubles sensitifs objectifs sont souvent discrets | Un niveau sensitif net est attendu",
                          "V L’installation est rapide, en moins de 4 semaines | L’installation est lente, sur plusieurs années")))
C(Carte("pra-u-gb2", "097-03", "imagerie", "ENMG du Guillain-Barré", "single", 5,
    "Guillain-Barré démyélinisant : anomalie à l’ENMG ?",
    ["Allongement des latences distales"],
    ["Démyélinisation", "Conduction", "Ondes F"],
    "ENMG",
    "L’ENMG montre une démyélinisation : allongement des latences distales, ralentissement des vitesses de conduction, blocs de conduction, allongement ou abolition des ondes F ; la PL montre une dissociation albumino-cytologique.",
    EAN, saisie=unique("+Allongement des latences distales", "Décrément à la stimulation répétitive", "Potentiels de fibrillation isolés", "Tracé myogène pur")))
C(Carte("pra-u-gb3", "097-03", "biologie", "PL du Guillain-Barré", "single", 5,
    "Guillain-Barré : résultat typique de la ponction lombaire ?",
    ["Dissociation albumino-cytologique"],
    ["Protéines", "Cellules", "LCS"],
    "Ponction lombaire",
    "La ponction lombaire montre une dissociation albumino-cytologique (protéinorachie élevée, cellularité normale), parfois normale au début.",
    CEN, saisie=unique("+Dissociation albumino-cytologique", "Méningite lymphocytaire aiguë", "Hypoglycorachie franche et isolée", "Bandes oligoclonales isolées")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("pra-s-grav1", "097-07", "signes", "Atteinte respiratoire", "single", 5,
    "Guillain-Barré : test simple au lit évoquant une atteinte respiratoire ?",
    ["Compter jusqu’à 20 impossible"],
    ["Expiration", "Capacité vitale", "Diaphragme"],
    "Gravité",
    "Signes de gravité : troubles de déglutition, atteinte respiratoire (capacité vitale basse, impossibilité de compter jusqu’à 20 en une expiration), dysautonomie (variations tensionnelles majeures, troubles du rythme) ; environ 25 % nécessitent une ventilation mécanique ; surveillance en unité de soins intensifs.",
    CEN, saisie=unique("+Compter jusqu’à 20 impossible", "Signe de Babinski", "Raideur de nuque", "Photomoteur aboli")))
C(Carte("pra-s-grav2", "097-07", "complications", "Dysautonomie", "single", 5,
    "Guillain-Barré : manifestation dysautonomique grave ?",
    ["Variations tensionnelles majeures"],
    ["Système nerveux autonome", "Rythme", "Monitorage"],
    "Gravité",
    "La dysautonomie du Guillain-Barré (variations tensionnelles, troubles du rythme, bradycardie extrême) justifie un monitorage continu en soins intensifs.",
    CEN, saisie=unique("+Variations tensionnelles majeures", "Fièvre isolée", "Myosis bilatéral", "Polyurie")))
C(Carte("pra-s-ph1", "097-05", "maladies", "Aggravation tardive", "single", 6,
    "Polyradiculonévrite s’aggravant au-delà de 8 semaines : diagnostic à évoquer ?",
    ["PIDC"],
    ["Chronique", "Démyélinisante", "Rechute"],
    "Évolution",
    "Guillain-Barré : extension ≤ 4 semaines (nadir souvent en 2 semaines), plateau, récupération ; 80 % récupèrent la marche autonome à 6 mois ; une aggravation au-delà de 8 semaines fait évoquer une polyradiculonévrite inflammatoire démyélinisante chronique (PIDC).",
    EAN, saisie=unique("+PIDC", "Sclérose en plaques", "Myasthénie", "SLA")))
C(Carte("pra-s-ph2", "097-05", "maladies", "Pronostic", "single", 5,
    "Guillain-Barré : proportion récupérant la marche autonome à 6 mois ?",
    ["Environ 80 %"],
    ["Récupération", "Séquelles", "Pronostic"],
    "Évolution",
    "Environ 80 % des patients récupèrent la marche autonome à 6 mois ; mortalité de quelques pour cent (complications respiratoires, dysautonomie, thromboembolisme) ; séquelles chez une minorité.",
    EAN, saisie=unique("+Environ 80 %", "Environ 10 %", "Environ 30 %", "Environ 50 %")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("pra-h-pl1", "097-06", "biologie", "Guillain-Barré : PL précoce", "truefalse", 5,
    "Ponction lombaire et Guillain-Barré : vrai ou faux ?",
    ["Protéinorachie parfois normale la 1re semaine"],
    ["Dissociation", "Cellularité"],
    "Interprétation",
    "Dissociation albuminocytologique : protéinorachie élevée avec cellularité < 10/mm³ ; elle peut manquer la première semaine. Une pléiocytose > 50 éléments/mm³ doit faire évoquer une autre cause (VIH, Lyme, méningoradiculite, lymphome).",
    CEN, saisie=vrai_faux("V Une PL normale à J2 n’élimine pas le diagnostic | Une PL normale à J2 élimine le diagnostic",
                          "V Plus de 50 éléments/mm³ font évoquer une autre cause | Plus de 50 éléments/mm³ confirment le diagnostic",
                          "F La glycorachie est effondrée | La glycorachie est normale")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("pra-d-def1", "097-01", "mecanismes", "Dissociation albuminocytologique", "single", 4,
    "Polyradiculonévrite : pourquoi la protéinorachie s’élève-t-elle ?",
    ["Atteinte des racines baignant dans le LCS"],
    ["Nerfs", "Protéines"],
    "Où",
    "Polyradiculonévrite : atteinte symétrique du système nerveux périphérique touchant à la fois les racines et les troncs nerveux ; déficit proximal et distal, contrairement à la polyneuropathie longueur-dépendante ; l’atteinte des racines explique la dissociation albuminocytologique du LCS. Forme aiguë inflammatoire (Guillain-Barré) : installation < 4 semaines.",
    CEN, saisie=unique("+Atteinte des racines baignant dans le LCS", "Méningite associée", "Rupture de la barrière hématoencéphalique", "Synthèse intrathécale d’immunoglobulines")))
C(Carte("pra-d-def2", "097-01", "signes", "Déficit proximal et distal", "single", 5,
    "Polyradiculonévrite : topographie du déficit moteur ?",
    ["Proximal et distal"],
    ["Racines et troncs", "Diffus"],
    "Topographie",
    "Atteinte des racines et des troncs : déficit à la fois proximal et distal, aréflexie globale, à la différence de la polyneuropathie longueur-dépendante distale.",
    CEN, saisie=unique("+Proximal et distal", "Distal pur", "Hémicorporel", "Facial isolé")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("pra-r-dec1", "097-04", "etiologies", "Guillain-Barré : déclencheurs", "truefalse", 4,
    "Événements déclenchants du Guillain-Barré : vrai ou faux ?",
    ["Évaluer"],
    ["Mimétisme", "Campylobacter"],
    "Déclencheurs",
    "Un événement déclenchant est retrouvé dans environ deux tiers des cas, 1 à 4 semaines avant : infection (Campylobacter jejuni, CMV, EBV, Mycoplasma, Zika), chirurgie, vaccination (risque très faible, sans contre-indication générale aux vaccins). Mécanisme : mimétisme moléculaire, anticorps anti-gangliosides.",
    CEN, saisie=vrai_faux("V Déclencheur retrouvé dans deux tiers des cas | Déclencheur retrouvé dans 5 % des cas", "V Délai de 1 à 4 semaines | Délai de 6 mois", "V Pas de contre-indication générale aux vaccins | Contre-indication définitive aux vaccins", "V Mimétisme moléculaire | Toxicité directe du germe")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("pra-i-frm1", "097-02", "maladies", "Formes de polyradiculonévrite", "match", 5,
    "Forme de polyradiculonévrite et caractéristique : appariez.",
    ["Appariement"],
    ["Aiguë", "Chronique"],
    "Formes",
    "Formes : PRNA démyélinisante (AIDP), la plus fréquente en Europe ; forme axonale motrice (AMAN), plus fréquente en Asie (Campylobacter) ; PIDC, chronique (> 8 semaines), sensible aux corticoïdes ; forme subaiguë (4 à 8 semaines).",
    CEN, saisie=appariement(("Démyélinisante aiguë", "Plus fréquente en Europe"), ("Axonale motrice aiguë", "Plus fréquente en Asie"), ("PIDC", "Sensible aux corticoïdes"), ("Subaiguë", "Installation de 4 à 8 semaines"))))
C(Carte("pra-i-frm2", "097-02", "medicaments", "PIDC : corticoïdes", "vrai_faux", 5,
    "Polyradiculonévrites et corticoïdes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Aiguë", "Chronique"],
    "Traitement",
    "Les corticoïdes sont efficaces dans la PIDC (avec Ig IV et échanges plasmatiques) mais inefficaces dans le syndrome de Guillain-Barré, traité par Ig IV ou échanges plasmatiques.",
    CEN, saisie=vrai_faux("V PIDC sensible aux corticoïdes | PIDC résistante aux corticoïdes", "F Guillain-Barré sensible aux corticoïdes | Guillain-Barré résistant aux corticoïdes", "V Ig IV efficaces dans les deux | Ig IV inefficaces dans les deux")))
C(Carte("pra-i-frm3", "097-02", "maladies", "Polyradiculonévrite en Asie", "unique", 4,
    "Polyradiculonévrite aiguë plus fréquente en Asie ?",
    ["Forme axonale motrice"],
    ["Campylobacter", "Anti-GM1"],
    "Asie",
    "En Europe, la forme démyélinisante est la plus fréquente ; en Asie, la forme axonale motrice aiguë (AMAN), souvent après Campylobacter jejuni, avec anticorps anti-gangliosides (GM1, GD1a).",
    CEN, saisie=unique("+Forme axonale motrice", "Forme démyélinisante aiguë", "Syndrome de Miller-Fisher", "Forme chronique démyélinisante")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("pra-l-gb1", "097-08", "prises-en-charge", "Guillain-Barré : traitement", "truefalse", 3,
    "Guillain-Barré : délai et indication des immunoglobulines, vrai ou faux ?",
    ["Évaluer"],
    ["Polyradiculonévrite", "Réanimation"],
    "Traitement",
    "Traitement spécifique (immunoglobulines IV 0,4 g/kg/j pendant 5 jours ou échanges plasmatiques) si perte de la marche autonome, dans les 2 à 4 premières semaines. Surveillance de l’aggravation rapide (capacité vitale, déglutition, dysautonomie), hospitalisation en réanimation si gravité, prévention des fausses routes et des thromboses, kinésithérapie.",
    EAN, saisie=vrai_faux("V Immunoglobulines si marche autonome perdue | Immunoglobulines dès la forme mineure", "V Dans les 2 à 4 premières semaines | Après 3 mois d’évolution", "V Corticoïdes inutiles | Corticoïdes en première intention")))
C(Carte("pra-l-gb2", "097-08", "medicaments", "Posologie des immunoglobulines", "unique", 3,
    "Guillain-Barré : schéma des immunoglobulines IV ?",
    ["0,4 g/kg/j pendant 5 jours"],
    ["Polyradiculonévrite", "Perfusion"],
    "Posologie",
    "Immunoglobulines polyvalentes IV : 0,4 g/kg/j pendant 5 jours (2 g/kg au total), aussi efficaces que les échanges plasmatiques.",
    EAN, saisie=unique("+0,4 g/kg/j pendant 5 jours", "1 g/kg en dose unique mensuelle", "0,1 g/kg/j pendant 30 jours", "2 g/kg/j pendant 5 jours")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("pra-c-pha1", "097-05", "maladies", "Trois phases du Guillain-Barré", "order", 3,
    "Syndrome de Guillain-Barré : phases ?",
    ["Extension", "Plateau", "Récupération"],
    ["Polyradiculonévrite", "Évolution"],
    "Phases",
    "Phase d’extension (nadir souvent atteint en 2 semaines, moins de 4 semaines), phase de plateau (période des complications aiguës), phase de récupération sur plusieurs semaines à mois, dans l’ordre inverse de l’installation ; mortalité de 3 à 5 %.",
    CEN, saisie=ordre("Extension", "Plateau", "Récupération")))
C(Carte("pra-c-pha2", "097-05", "seuils", "Durée d’extension", "unique", 3,
    "Guillain-Barré : délai d’atteinte du nadir ?",
    ["Moins de 4 semaines"],
    ["Polyradiculonévrite", "Extension"],
    "Définition",
    "La phase d’extension dure moins de 4 semaines (nadir souvent atteint en 2 semaines) ; une aggravation au-delà de 8 semaines fait évoquer une PIDC.",
    CEN, saisie=unique("+Moins de 4 semaines", "Moins de 24 heures", "Plus de 3 mois", "Plus de 1 an")))
C(Carte("pra-c-pha3", "097-05", "maladies", "PIDC", "unique", 4,
    "Polyradiculonévrite qui s’aggrave au-delà de 8 semaines : diagnostic ?",
    ["PIDC"],
    ["Chronique", "Démyélinisation"],
    "Diagnostic",
    "Une aggravation au-delà de 8 semaines fait évoquer une polyradiculonévrite inflammatoire démyélinisante chronique (PIDC), qui répond aux corticoïdes, contrairement au Guillain-Barré.",
    EAN, saisie=unique("+PIDC", "Myasthénie", "Sclérose en plaques", "Botulisme")))
C(Carte("pra-c-pha4", "097-05", "complications", "Plateau du Guillain-Barré", "truefalse", 3,
    "Évolution du Guillain-Barré : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Plateau", "Récupération"],
    "Évolution",
    "Le plateau est la période des complications aiguës (troubles respiratoires, dysautonomie, maladie thromboembolique) ; la récupération se fait dans l’ordre inverse de l’installation ; mortalité de 3 à 5 %.",
    CEN, saisie=vrai_faux("V Récupération dans l’ordre inverse | Récupération dans le même ordre", "V Mortalité de 3 à 5 % | Mortalité de 30 à 50 %", "V Plateau : complications aiguës | Plateau : période sans risque")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("pra-n2-gra1", "097-07", "complications", "Guillain-Barré : gravité", "multiple", 3,
    "Polyradiculonévrite aiguë : signes imposant la réanimation ?",
    ["Toux inefficace", "Troubles de déglutition", "Capacité vitale effondrée", "Dysautonomie"],
    ["Nerfs", "Respiration"],
    "Gravité",
    "Atteinte respiratoire (capacité vitale < 20 mL/kg, toux inefficace), troubles de déglutition, dysautonomie (troubles du rythme, variations tensionnelles) : soins intensifs ou réanimation ; environ 25 % nécessitent une ventilation mécanique ; monitorage continu.",
    CEN, saisie=multiple("+Toux inefficace", "+Troubles de déglutition", "+Capacité vitale effondrée", "+Dysautonomie", "Paresthésies distales isolées", "Aréflexie achilléenne")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("pra-r2-gb1", "097-03", "signes", "Diagnostic de Guillain-Barré", "truefalse", 3,
    "Guillain-Barré : évolution et surveillance, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nerf", "Ascendant"],
    "Diagnostic",
    "Diagnostic clinique : déficit moteur ascendant, symétrique, aréflexique, paresthésies, après une infection. LCR : dissociation albuminocytologique (peut manquer au début). L’ENMG montre une démyélinisation (ralentissement des vitesses de conduction, blocs). L’urgence est de reconnaître la maladie et ses signes de gravité (respiratoires, déglutition, dysautonomie).",
    CEN, saisie=vrai_faux("V Diagnostic clinique d’abord | Diagnostic sur l’IRM d’abord", "V LCR normal possible au début | LCR anormal dès le 1er jour", "V Vitesses de conduction ralenties | Vitesses de conduction accélérées")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("pra-s2-def1", "097-01", "maladies", "Polyradiculonévrite : définition", "truefalse", 3,
    "Polyradiculonévrite aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nerfs", "Racines"],
    "Définition",
    "Polyradiculonévrite aiguë inflammatoire (Guillain-Barré) : atteinte symétrique du système nerveux périphérique touchant à la fois les racines et les troncs nerveux, d’origine le plus souvent dysimmunitaire, d’installation < 4 semaines ; l’atteinte des racines explique la dissociation albuminocytologique du LCS et l’atteinte proximale, à la différence de la polyneuropathie longueur-dépendante distale.",
    CEN, saisie=vrai_faux("V Racines et troncs nerveux | Troncs nerveux distaux isolés", "V Installation < 4 semaines | Installation > 6 mois", "V Atteinte proximale possible | Atteinte distale pure")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("pra-z2-gb1", "097-07", "seuils", "Ventilation dans le Guillain-Barré", "unique", 2,
    "Guillain-Barré : proportion de patients nécessitant une ventilation mécanique ?",
    ["Environ 25 %"],
    ["Polyradiculonévrite", "Réanimation"],
    "Fréquence",
    "Environ 25 % des patients atteints de Guillain-Barré nécessitent une ventilation mécanique : surveillance en unité de soins intensifs, capacité vitale répétée (alerte si < 20 mL/kg ou chute de 30 %), troubles de déglutition, dysautonomie justifiant un monitorage continu.",
    CEN, saisie=unique("+Environ 25 %", "Environ 90 %", "Moins de 1 %", "Environ 60 %")))
C(Carte("pra-z2-gb2", "097-07", "seuils", "Capacité vitale dans le Guillain-Barré", "unique", 3,
    "Guillain-Barré : baisse de capacité vitale imposant la réanimation ?",
    ["Chute de 30 %"],
    ["Polyradiculonévrite", "Respiration"],
    "Seuil",
    "Signes de gravité imposant la réanimation : atteinte respiratoire (capacité vitale < 20 mL/kg ou chute de 30 %), troubles de déglutition, toux inefficace, dysautonomie sévère, tétraplégie rapidement progressive.",
    CEN, saisie=unique("+Chute de 30 %", "Chute de 5 %", "Hausse de 10 %", "Chute de 2 % sur une semaine")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("pra-a3-mp1", "097-05", "complications", "Guillain-Barré : facteurs de mauvais pronostic", "multiple", 3,
    "Guillain-Barré : facteurs de mauvais pronostic ?",
    ["Âge élevé", "Ventilation mécanique", "Forme axonale"],
    ["Polyradiculonévrite", "Évolution"],
    "Pronostic",
    "Guillain-Barré : extension < 4 semaines, plateau, récupération ; environ 80 % marchent à 6 mois mais séquelles possibles, mortalité de quelques pour cent. Mauvais pronostic : âge élevé, diarrhée à Campylobacter, extension rapide, ventilation mécanique, forme axonale. Aggravation au-delà de 8 semaines : PIDC.",
    CEN, saisie=multiple("+Âge élevé", "+Ventilation mécanique", "+Forme axonale", "Début par paresthésies distales", "Dissociation albumino-cytologique")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("pra-c3-def1", "097-01", "signes", "Polyradiculonévrite : LCS", "unique", 2,
    "Polyradiculonévrite aiguë : anomalie du LCS ?",
    ["Dissociation albuminocytologique"],
    ["LCS", "Racines"],
    "LCS",
    "Polyradiculonévrite : atteinte symétrique du système nerveux périphérique touchant à la fois les racines et les troncs nerveux, d’origine le plus souvent dysimmunitaire (Guillain-Barré) ; déficit proximal et distal, à la différence de la polyneuropathie longueur-dépendante distale ; l’atteinte des racines explique la dissociation albuminocytologique du LCS.",
    EAN, saisie=unique("+Dissociation albuminocytologique", "Méningite lymphocytaire franche", "Hypoglycorachie", "Bandes oligoclonales isolées sans protéinorachie")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("pra-g3-trt1", "097-07", "prises-en-charge", "Guillain-Barré : traitement spécifique", "multiple", 2,
    "Syndrome de Guillain-Barré : traitements spécifiques ?",
    ["Immunoglobulines intraveineuses", "Échanges plasmatiques"],
    ["Nerf", "Traitement"],
    "Traitement",
    "Syndrome de Guillain-Barré : immunoglobulines IV ou échanges plasmatiques (efficacité équivalente) dans les formes avec gêne à la marche ; corticoïdes inefficaces ; mesures associées : prévention thromboembolique, surveillance respiratoire (capacité vitale), déglutition, dysautonomie, kinésithérapie.",
    CEN, saisie=multiple("+Immunoglobulines intraveineuses", "+Échanges plasmatiques", "Corticoïdes à forte dose", "Rituximab en première intention")))
C(Carte("pra-g3-lcr1", "097-05", "biologie", "Guillain-Barré : LCR", "unique", 2,
    "Guillain-Barré : aspect typique du LCR ?",
    ["Dissociation albumino-cytologique"],
    ["Nerf", "LCR"],
    "LCR",
    "Polyradiculonévrite aiguë : LCR : dissociation albumino-cytologique (protéinorachie élevée, cellularité normale < 10/mm³), parfois normal la première semaine ; ENMG : démyélinisation (blocs de conduction) ou forme axonale ; > 50 éléments : penser à une autre cause (VIH, Lyme, lymphome).",
    EAN, saisie=unique("+Dissociation albumino-cytologique", "Pléiocytose lymphocytaire franche", "Hypoglycorachie marquée", "Bandes oligoclonales isolées")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("pra-l3-ph1", "097-05", "maladies", "Guillain-Barré : évolution", "truefalse", 2,
    "Évolution d’une polyradiculonévrite aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nerf", "Paralysie"],
    "Phases",
    "Trois phases : extension (< 4 semaines), plateau, récupération sur plusieurs semaines à mois ; aggravation au-delà de 8 semaines : polyradiculonévrite inflammatoire démyélinisante chronique ; LCS : dissociation albumino-cytologique, cellularité normale < 10/mm³ ; 80 % récupèrent la marche autonome à 6 mois ; mortalité de quelques pour cent ; facteurs de mauvais pronostic : âge, diarrhée à Campylobacter, ventilation, atteinte axonale.",
    CEN, saisie=vrai_faux("V Aggravation au-delà de 8 semaines : forme chronique | Aggravation au-delà de 8 semaines : Guillain-Barré typique", "V 80 % marchent sans aide à 6 mois | 20 % marchent sans aide à 6 mois", "F Récupération en quelques jours | Récupération sur des semaines à mois")))
C(Carte("pra-l3-gr1", "097-07", "complications", "Guillain-Barré : gravité", "multiple", 2,
    "Polyradiculonévrite aiguë : signes de gravité ?",
    ["Impossibilité de compter jusqu’à 20 en une expiration", "Troubles de déglutition", "Dysautonomie"],
    ["Nerf", "Réanimation"],
    "Gravité",
    "Signes de gravité imposant les soins intensifs ou la réanimation : atteinte respiratoire (impossibilité de compter jusqu’à 20 en une expiration, capacité vitale < 20 mL/kg, respiration paradoxale), troubles de déglutition, dysautonomie (troubles du rythme, variations tensionnelles), tétraplégie rapidement progressive ; environ 25 % nécessitent une ventilation mécanique ; monitorage continu.",
    EAN, saisie=multiple("+Impossibilité de compter jusqu’à 20 en une expiration", "+Troubles de déglutition", "+Dysautonomie", "Aréflexie achilléenne", "Paresthésies distales")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("pra-o3-gra1", "097-07", "complications", "Guillain-Barré : gravité", "match", 2,
    "Associer chaque signe de gravité du Guillain-Barré à sa conséquence",
    ["Appariement"],
    ["Nerfs", "Réanimation"],
    "Gravité",
    "Signes de gravité imposant les soins intensifs ou la réanimation : atteinte respiratoire (capacité vitale < 20 mL/kg, toux inefficace), troubles de déglutition (fausses routes), dysautonomie avec variations tensionnelles majeures et troubles du rythme, tétraplégie rapidement progressive ; environ 25 % des patients atteints de Guillain-Barré nécessitent une ventilation mécanique ; monitorage continu.",
    EAN, saisie=appariement(("Capacité vitale effondrée", "Ventilation mécanique"), ("Troubles de déglutition", "Risque d’inhalation"), ("Dysautonomie", "Monitorage cardiaque continu"), ("Tétraplégie rapide", "Soins intensifs"))))
C(Carte("pra-o3-pha1", "097-05", "maladies", "Guillain-Barré : phases et LCS", "truefalse", 2,
    "Syndrome de Guillain-Barré : évolution et LCS, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nerfs", "Évolution"],
    "Phases",
    "Trois phases : extension (moins de 4 semaines, nadir souvent atteint en 2 semaines), plateau (jours à semaines), récupération (mois, mais séquelles possibles) ; LCS : dissociation albuminocytologique (protéinorachie élevée, cellularité normale < 10/mm³), parfois normal la première semaine ; facteurs de mauvais pronostic : âge, diarrhée initiale (Campylobacter), déficit sévère rapide, forme axonale, ventilation.",
    CEN, saisie=vrai_faux("V Extension < 4 semaines | Extension > 3 mois", "V Cellularité < 10/mm³ | Méningite lymphocytaire franche", "F LCS anormal dès le premier jour | LCS parfois normal la première semaine")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("pra-t3-inh1", "097-07", "complications", "Guillain-Barré : déglutition", "unique", 2,
    "Guillain-Barré avec troubles de déglutition : risque principal ?",
    ["Pneumopathie d’inhalation"],
    ["Nerfs", "Déglutition"],
    "Risque",
    "Signes de gravité imposant la réanimation : atteinte respiratoire (capacité vitale < 20 mL/kg, respiration paradoxale, toux inefficace), troubles de déglutition avec fausses routes (risque de pneumopathie d’inhalation), dysautonomie (troubles du rythme, variations tensionnelles), progression rapide.",
    CEN, saisie=unique("+Pneumopathie d’inhalation", "Hémorragie digestive", "Thrombose veineuse cérébrale", "Hypoglycémie")))
C(Carte("pra-t3-ph1", "097-05", "maladies", "Guillain-Barré : phases", "order", 2,
    "Guillain-Barré : remets les phases d’évolution dans l’ordre.",
    ["Ordre"],
    ["Nerfs", "Évolution"],
    "Phases",
    "Polyradiculonévrite aiguë : phase d’extension (moins de 4 semaines), phase de plateau, puis phase de récupération sur des mois ; récupération souvent complète mais séquelles possibles ; facteurs de mauvais pronostic : âge, déficit sévère rapide, ventilation, atteinte axonale, diarrhée à Campylobacter.",
    CEN, saisie=ordre("Phase d’extension", "Phase de plateau", "Phase de récupération")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-097-01", "097-06", "biologie", "Guillain-Barré", "unique", 5,
    "Protéinorachie élevée et > 50 cellules dans un tableau de Guillain-Barré : que chercher ?",
    ["VIH ou Lyme"],
    ["Méningoradiculite", "Sérologies"],
    "Biologie",
    "Une pléiocytose nette remet en cause le Guillain-Barré simple : VIH, Lyme, lymphome.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+VIH ou Lyme", "Hépatite A", "Carence en B12", "Porphyrie")))
C(Carte("v70-097-02", "097-06", "mecanismes", "Guillain-Barré", "unique", 5,
    "Protéinorachie du Guillain-Barré : quand est-elle maximale ?",
    ["2e-3e semaine"],
    ["Rupture de la barrière sang-nerf", "Normale au début"],
    "Délai",
    "La dissociation albuminocytologique peut manquer la première semaine.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+2e-3e semaine", "Première heure", "6e mois", "1er jour")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-097-03", "097-03", "signes", "Guillain-Barré", "unique", 6,
    "Guillain-Barré : que retrouver dans les semaines précédentes ?",
    ["Une infection"],
    ["Diarrhée ou rhinopharyngite", "Une à trois semaines avant"],
    "Sémiologie",
    "Campylobacter jejuni est le germe le plus fréquent.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Une infection", "Un voyage aérien", "Un jeûne", "Une exposition solaire")))
C(Carte("v70-097-04", "097-06", "biologie", "Guillain-Barré", "unique", 7,
    "Guillain-Barré : à quel seuil parle-t-on d’une protéinorachie élevée ?",
    ["0,5 g/L"],
    ["LCR", "Moins de dix cellules"],
    "Repère",
    "Elle monte souvent au-dessus de 1 g/L la deuxième semaine.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+0,5 g/L", "0,05 g/L", "5 g/L", "10 g/L")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-097-05", "097-04", "germes", "Guillain-Barré", "unique", 7,
    "Guillain-Barré après diarrhée : quel germe en cause ?",
    ["Campylobacter jejuni"],
    ["Anticorps anti-GM1", "Volaille mal cuite"],
    "Microbiologie",
    "Forme axonale plus sévère.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Campylobacter jejuni", "Escherichia coli", "Clostridioides difficile", "Yersinia enterocolitica")))
C(Carte("v70-097-06", "097-06", "biologie", "Guillain-Barré", "unique", 7,
    "Liquide céphalorachidien du Guillain-Barré : comment est la glycorachie ?",
    ["Normale"],
    ["Infection écartée", "Protéines élevées"],
    "Biologie",
    "Une glycorachie basse orienterait vers une méningite.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Normale", "Effondrée", "Doublée", "Divisée par quatre")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-097-07", "097-01", "signes", "Guillain-Barré", "unique", 7,
    "Guillain-Barré : quel nerf crânien est atteint le plus souvent ?",
    ["Facial"],
    ["Diplégie possible", "Un patient sur deux environ"],
    "Anatomie",
    "Déglutition à tester.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Facial", "Olfactif", "Optique", "Vague seul")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-097-08", "097-02", "signes", "Polyradiculonévrites", "unique", 7,
    "Ophtalmoplégie, ataxie, aréflexie : quel syndrome ?",
    ["Miller-Fisher"],
    ["Anticorps anti-GQ1b", "Variante du Guillain-Barré"],
    "Sémiologie",
    "Bon pronostic.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Miller-Fisher", "Wernicke", "Lambert-Eaton", "Parinaud")))
C(Carte("v70-097-09", "097-02", "signes", "Polyradiculonévrites", "unique", 7,
    "PIDC : au-delà de quelle durée d’aggravation l’évoquer ?",
    ["8 semaines"],
    ["Guillain-Barré : moins de 4 semaines", "Rechutes"],
    "Repère",
    "Ig, corticoïdes, échanges.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+8 semaines", "2 jours", "24 heures", "3 semaines")))
C(Carte("v70-097-10", "097-04", "sante-publique", "Guillain-Barré", "unique", 7,
    "Guillain-Barré : quelle proportion suit une infection récente ?",
    ["Deux tiers"],
    ["Digestive ou respiratoire", "1 à 4 semaines avant"],
    "Fréquence",
    "C. jejuni en tête.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Deux tiers", "Un dixième", "100 %", "1 %")))
C(Carte("v70-097-11", "097-08", "medicaments", "Guillain-Barré", "unique", 7,
    "Guillain-Barré : à partir de quelle capacité vitale intuber ?",
    ["< 15 à 20 mL/kg"],
    ["Toux faible, déglutition", "Hypercapnie tardive"],
    "Seuil",
    "Surveiller toutes les 4 heures au début.",
    ("EAN/PNS 2023 · van Doorn PA et al. Guideline on diagnosis and treatment of Guillain-Barré syndrome. Eur J Neurol 2023;30:3646-74", "https://doi.org/10.1111/ene.16073"), saisie=unique("+< 15 à 20 mL/kg", "< 60 mL/kg", "< 45 mL/kg", "< 2 mL/kg")))
C(Carte("v71-097-01", "097-03", "imagerie", "Conduction nerveuse", "unique", 5,
    "Paralysie ascendante aréflexique : quel examen des nerfs la confirme ?",
    ["Électroneuromyogramme"],
    ["Conductions ralenties", "Parfois normal la première semaine"],
    "Examen",
    "On ne l’attend pas pour traiter : le diagnostic est d’abord clinique.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Électroneuromyogramme", "Électroencéphalogramme", "Biopsie musculaire", "Doppler")))
C(Carte("v71-097-02", "097-03", "imagerie", "Signature électrique", "unique", 8,
    "Démyélinisation des nerfs : quelle latence s’allonge à l’ENMG ?",
    ["Latence distale"],
    ["Blocs de conduction", "Ondes F tardives"],
    "Latence",
    "Les vitesses baissent et des blocs apparaissent. Une perte d’amplitude seule évoque une forme axonale.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Latence distale", "Latence d’endormissement", "Latence visuelle", "Latence REM")))
C(Carte("v71-097-03", "097-03", "biologie", "Liquide spinal", "unique", 6,
    "LCR à 1,8 g/L de protéines et 3 éléments : comment nommer ce résultat ?",
    ["Dissociation albumino-cytologique"],
    ["Protéines hautes, peu de cellules", "Après une semaine"],
    "Résultat",
    "Plus de 50 cellules feraient chercher une infection par le VIH ou une maladie de Lyme.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Dissociation albumino-cytologique", "Pléiocytose lymphocytaire", "Hypoglycorachie", "Hémorragie")))
C(Carte("v71-097-04", "097-03", "etiologies", "Épisode déclencheur", "unique", 4,
    "Diarrhée à Campylobacter puis paralysie : quel type d’événement précède un Guillain-Barré ?",
    ["Une infection"],
    ["Une à trois semaines avant", "CMV, grippe"],
    "Événement",
    "Les anticorps formés contre le microbe reconnaissent aussi le nerf.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Une infection", "Un traumatisme", "Un jeûne", "Une grossesse")))
C(Carte("v71-097-05", "097-07", "complications", "Fausse route", "unique", 3,
    "Quelle infection suit une fausse route ?",
    ["Pneumopathie d’inhalation"],
    ["Lobe inférieur droit", "Déglutition altérée"],
    "Infection",
    "Toute atteinte bulbaire impose l’arrêt des repas par la bouche.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Pneumopathie d’inhalation", "Pleurésie tuberculeuse", "Bronchiolite", "Coqueluche")))
C(Carte("v71-097-06", "097-06", "biologie", "Trop de protéines, peu de cellules", "unique", 1,
    "Paralysie ascendante aréflexique au dixième jour : combien de cellules dans le LCS ?",
    ["< 10 éléments/mm³"],
    ["Dissociation albuminocytologique", "Protéines hautes"],
    "Cellularité",
    "Davantage de cellules fait revoir le diagnostic.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+< 10 éléments/mm³", "> 100 éléments/mm³", "> 500 éléments/mm³", "200 à 300 éléments/mm³")))
C(Carte("v71-097-07", "097-06", "etiologies", "Des cellules en trop", "unique", 2,
    "Polyradiculonévrite et 80 lymphocytes dans le LCS : quelles infections chercher ?",
    ["VIH ou Lyme"],
    ["Sérologies", "Primo-infection"],
    "Causes",
    "Une primo-infection peut en être la cause.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+VIH ou Lyme", "Grippe ou rhume", "Tétanos ou rage", "Gale ou poux")))
C(Carte("v71-097-08", "097-06", "seuils", "Trop tôt pour conclure", "unique", 2,
    "Ponction lombaire normale à J3 : quand les protéines seront-elles au plus haut ?",
    ["2e-3e semaine"],
    ["Normale au début", "Diagnostic clinique"],
    "Moment",
    "Un résultat normal la première semaine n’élimine rien.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+2e-3e semaine", "1er jour", "6e mois", "12e semaine")))
C(Carte("v71-097-09", "097-06", "seuils", "La limite des protéines", "unique", 1,
    "LCS d’un adulte : à partir de quel taux de protéines parler d’excès ?",
    ["0,5 g/L"],
    ["Normale de 0,2 à 0,4", "Plus haute chez le nouveau-né"],
    "Seuil",
    "Le nouveau-né a des valeurs plus hautes.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+0,5 g/L", "0,1 g/L", "5 g/L", "10 g/L")))
C(Carte("v71-097-10", "097-06", "biologie", "Le sucre ne change pas", "unique", 1,
    "LCS d’un syndrome de Guillain-Barré : comment est le glucose ?",
    ["Normale"],
    ["Plus de la moitié de la glycémie", "Contre une méningite"],
    "Valeur",
    "Une valeur basse ferait chercher une méningite.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Normale", "Effondrée", "Indosable", "Doublée")))
C(Carte("v71-097-11", "097-01", "mecanismes", "Une question d’anatomie", "unique", 3,
    "Guillain-Barré : quelle particularité anatomique rend la ponction lombaire anormale ?",
    ["Racines baignant dans le LCS"],
    ["Protéines élevées", "Cellules normales"],
    "Explication",
    "Une neuropathie purement distale ne la modifie pas.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Racines baignant dans le LCS", "Moelle comprimée par un abcès", "Cortex irrité", "Méninges infectées")))
C(Carte("v71-097-12", "097-01", "signes", "Des hanches aux orteils", "unique", 2,
    "Guillain-Barré : quelle répartition du déficit l’oppose à la neuropathie diabétique ?",
    ["Proximal et distal"],
    ["Quatre membres", "Aréflexie"],
    "Répartition",
    "Se lever d’une chaise devient vite difficile.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Proximal et distal", "Unilatéral et croisé", "Extrémités seules", "Facio-brachial")))
C(Carte("v71-097-13", "097-01", "biologie", "Des protéines sans cellules", "unique", 1,
    "Protéinorachie haute, moins de 10 cellules : comment nomme-t-on ce profil ?",
    ["Dissociation albuminocytologique"],
    ["Guillain-Barré", "Absente la première semaine"],
    "Profil",
    "Il peut manquer la première semaine.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Dissociation albuminocytologique", "Méningite lymphocytaire hypoglycorachique", "Syndrome hémorragique", "Profil puriforme")))
C(Carte("v71-097-14", "097-01", "signes", "Un visage immobile", "unique", 2,
    "Mimique perdue au cours d’une polyradiculonévrite : quel nerf ?",
    ["Facial"],
    ["Souvent des deux côtés", "Cornée à protéger"],
    "Nerf",
    "L’atteinte est souvent des deux côtés.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Facial", "Trijumeau", "Glossopharyngien", "Oculomoteur")))
C(Carte("v71-097-15", "097-05", "sante-publique", "Se relever", "unique", 1,
    "Paralysé puis rééduqué, polyradiculonévrite aiguë : quelle chance de remarcher seul au bout d’un semestre ?",
    ["Environ 80 %"],
    ["Séquelles chez les autres", "Rééducation prolongée"],
    "Pronostic",
    "Les autres gardent des séquelles ou meurent.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Environ 80 %", "Environ 20 %", "Environ 40 %", "Environ 5 %")))
C(Carte("v71-097-16", "097-05", "biologie", "Des protéines sans cellules", "unique", 1,
    "Ponction lombaire au dixième jour d’une paralysie ascendante : quel profil attendre ?",
    ["Dissociation albumino-cytologique"],
    ["Cellules moins de 10/mm³", "Parfois normal la première semaine"],
    "Profil",
    "Le liquide peut être normal la première semaine.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Dissociation albumino-cytologique", "Pléiocytose à polynucléaires", "Hypoglycorachie", "Liquide hématique")))
C(Carte("v71-097-17", "097-03", "signes", "Les réflexes ont disparu", "unique", 2,
    "Syndrome de Guillain-Barré, clinique : que montre le marteau ?",
    ["Les réflexes sont abolis"],
    ["Déficit ascendant", "Paresthésies"],
    "Signe",
    "Des réflexes vifs font chercher une atteinte centrale.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Les réflexes sont abolis", "Les réflexes sont vifs", "Les réflexes sont pendulaires", "Les réflexes sont polycinétiques")))
C(Carte("v71-097-18", "097-03", "biologie", "Trop tôt pour la ponction", "unique", 2,
    "Guillain-Barré, LCR normal au troisième jour : que conclure ?",
    ["C’est possible au début"],
    ["Dissociation albumino-cytologique", "Deuxième semaine"],
    "Conclusion",
    "On traite sur la clinique, sans attendre les protéines.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+C’est possible au début", "Le diagnostic est exclu", "Le tube a été interverti", "Il s’agit d’une méningite")))
C(Carte("v71-097-19", "097-03", "signes", "Les deux joues tombent", "unique", 2,
    "Signes du syndrome de Guillain-Barré : quelle paralysie bilatérale touche la tête ?",
    ["Une diplégie faciale possible"],
    ["Fermeture des yeux", "Sourire absent"],
    "Atteinte",
    "Des troubles de déglutition imposent la réanimation.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Une diplégie faciale possible", "Une surdité brusque", "Une cécité", "Une paralysie unilatérale de la langue")))
C(Carte("v71-097-20", "097-03", "imagerie", "À l’électromyogramme", "unique", 3,
    "Guillain-Barré démyélinisant : que montre l’électroneuromyogramme ?",
    ["Des vitesses de conduction ralenties"],
    ["Blocs", "Normal les premiers jours"],
    "Résultat",
    "Le diagnostic reste d’abord clinique.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Des vitesses de conduction ralenties", "Un décrément à la stimulation répétitive", "Un tracé myopathique", "Une fibrillation diffuse isolée")))
C(Carte("v71-097-21", "097-07", "medicaments", "Filtrer plutôt que perfuser", "unique", 2,
    "Syndrome de Guillain-Barré : quelle alternative aux immunoglobulines ?",
    ["Les échanges plasmatiques"],
    ["Efficacité égale", "Réanimation"],
    "Alternative",
    "Les corticoïdes sont inefficaces.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Les échanges plasmatiques", "Les corticoïdes", "Le méthotrexate", "La ciclosporine")))
C(Carte("v71-097-22", "097-08", "seuils", "Avant l’épuisement", "unique", 7,
    "Polyradiculonévrite aiguë en réanimation : quelle capacité vitale fait craindre l’arrêt respiratoire ?",
    ["< 15 à 20 mL/kg"],
    ["Surveillance répétée", "Déglutition"],
    "Seuil",
    "Les gaz du sang s’altèrent trop tard pour guider la décision.",
    ("EAN/PNS 2023 · van Doorn PA et al. Guideline on diagnosis and treatment of Guillain-Barré syndrome. Eur J Neurol 2023;30:3646-74", "https://doi.org/10.1111/ene.16073"), saisie=unique("+< 15 à 20 mL/kg", "< 60 à 70 mL/kg", "< 45 à 50 mL/kg", "< 1 à 2 mL/kg")))
C(Carte("v71-097-23", "097-04", "sante-publique", "Quinze jours après la gastro", "unique", 7,
    "Polyradiculonévrite aiguë : combien de malades rapportent un épisode infectieux préalable ?",
    ["Deux tiers"],
    ["Campylobacter", "CMV"],
    "Proportion",
    "L’infection précède le déficit d’une à trois semaines.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 97 Syndrome de Guillain-Barré", "https://www.cen-neurologie.fr"), saisie=unique("+Deux tiers", "Un dixième", "Un quart", "La totalité")))
