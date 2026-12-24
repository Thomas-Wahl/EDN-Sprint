"""Item 261 · Néphropathie glomérulaire."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CUEN = ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr")
KDIGO = ("KDIGO 2021 · Clinical Practice Guideline for the Management of Glomerular Diseases. Kidney Int 2021;100:S1-276", "https://doi.org/10.1016/j.kint.2021.05.021")

LOT = Lot(items=[261], theme={261: "nephro"}, icone={261: "kidney"}, etiquette={261: "Néphropathies glomérulaires"})
C = LOT.cartes.append

C(Carte("nglo-diagnostic", "261-01", "signes", "Signes d’une atteinte glomérulaire", "multi", 1,
    "Quels éléments orientent vers une néphropathie glomérulaire ?",
    ["Protéinurie à albumine, hématurie, HTA, œdèmes"],
    ["Albumine", "Sédiment"],
    "Diagnostic",
    "Une néphropathie glomérulaire s’évoque devant : protéinurie (souvent > 1 g/g de créatinine, faite majoritairement d’albumine), hématurie microscopique ou macroscopique (hématies déformées, cylindres hématiques signant l’origine glomérulaire), œdèmes, HTA, insuffisance rénale. Bilan : bandelette, protéinurie et albuminurie sur échantillon (rapport protéinurie/créatininurie), électrophorèse des protéines urinaires, sédiment urinaire, créatininémie, albuminémie, échographie rénale. Le diagnostic précis repose sur la ponction-biopsie rénale.",
    CUEN, saisie=multiple("+Protéinurie à prédominance d’albumine", "+Cylindres hématiques", "+Œdèmes", "+HTA", "Leucocyturie aseptique isolée", "Cristaux d’oxalate isolés")))
C(Carte("nglo-syndromes", "261-02", "maladies", "Syndromes glomérulaires", "match", 1,
    "Associez chaque syndrome glomérulaire à sa définition.",
    ["Syndrome néphrotique → protéinurie > 3 g/j, albumine < 30"],
    ["Néphrotique", "Néphritique"],
    "Syndromes glomérulaires",
    "Syndrome néphrotique : protéinurie > 3 g/24 h (> 50 mg/kg/j chez l’enfant) et albuminémie < 30 g/L ; pur si absence d’hématurie, d’HTA et d’insuffisance rénale organique. Syndrome néphritique aigu : installation brutale d’œdèmes, HTA, hématurie, protéinurie et insuffisance rénale aiguë (GNA post-infectieuse). Glomérulonéphrite rapidement progressive (GNRP) : insuffisance rénale en quelques jours à semaines avec hématurie et protéinurie. Syndrome d’hématurie macroscopique récidivante (néphropathie à IgA). Syndrome de glomérulonéphrite chronique : protéinurie, hématurie, HTA, IRC.",
    CUEN, saisie=appariement(("Syndrome néphrotique", "Protéinurie > 3 g/24 h et albuminémie < 30 g/L"), ("Syndrome néphritique aigu", "Œdèmes, HTA et IRA brutales"), ("Glomérulonéphrite rapidement progressive", "IRA en quelques semaines avec hématurie"), ("Hématurie macroscopique récidivante", "Néphropathie à IgA"))))
C(Carte("nglo-epidemio", "261-03", "sante-publique", "Épidémiologie des glomérulopathies", "match", 3,
    "Associez chaque situation à la glomérulopathie la plus fréquente.",
    ["Enfant néphrotique → lésions glomérulaires minimes"],
    ["Âge", "Fréquence"],
    "Fréquence et épidémiologie",
    "Néphropathie à IgA : glomérulopathie primitive la plus fréquente dans le monde, adulte jeune, homme. Lésions glomérulaires minimes : 90 % des syndromes néphrotiques de l’enfant (2-10 ans). Glomérulopathie extramembraneuse : première cause de syndrome néphrotique de l’adulte (après 50 ans). Hyalinose segmentaire et focale : sujet d’origine africaine (APOL1), obésité. Néphropathie diabétique : première cause de néphropathie (secondaire) et d’insuffisance rénale terminale avec l’HTA.",
    CUEN, saisie=appariement(("Syndrome néphrotique de l’enfant de 4 ans", "Lésions glomérulaires minimes"), ("Syndrome néphrotique de l’adulte de 60 ans", "Glomérulopathie extramembraneuse"), ("Glomérulopathie primitive la plus fréquente", "Néphropathie à IgA"), ("Protéinurie chez un diabétique de longue date", "Néphropathie diabétique"))))
C(Carte("nglo-etiologies", "261-04", "etiologies", "Causes secondaires de glomérulopathie", "match", 2,
    "Associez chaque glomérulopathie à une cause secondaire classique.",
    ["GEM → cancer solide"],
    ["Secondaire", "Rechercher"],
    "Étiologies",
    "Causes secondaires à rechercher : GEM, cancers solides (sujet > 50 ans), lupus (classe V), hépatite B, médicaments (sels d’or, AINS) ; lésions glomérulaires minimes, AINS, lymphome de Hodgkin ; HSF secondaire, obésité, réduction néphronique, VIH, héroïne ; néphropathie à IgA secondaire, cirrhose, maladies inflammatoires intestinales, purpura rhumatoïde (vascularite à IgA) ; glomérulonéphrite membranoproliférative, hépatite C (cryoglobulinémie), infections chroniques ; amylose AL (myélome) ; diabète.",
    CUEN, saisie=appariement(("Glomérulopathie extramembraneuse", "Cancer solide"), ("Lésions glomérulaires minimes", "Lymphome de Hodgkin"), ("Glomérulonéphrite membranoproliférative", "Cryoglobulinémie de l’hépatite C"), ("Néphropathie à IgA secondaire", "Cirrhose"))))
C(Carte("nglo-pbr", "261-05", "methodologie", "Ponction-biopsie rénale", "sort", 2,
    "Classez chaque situation : indication ou contre-indication à la biopsie rénale ?",
    ["Rein unique → contre-indication"],
    ["Hémostase", "Saignement"],
    "Biopsie rénale",
    "Indications : syndrome néphrotique de l’adulte, syndrome néphrotique impur ou corticorésistant de l’enfant, GNRP (en urgence), protéinurie > 0,5-1 g/j inexpliquée, insuffisance rénale inexpliquée avec reins de taille normale, atteinte rénale d’une maladie systémique. Pas d’indication chez l’enfant avec syndrome néphrotique pur typique (lésions minimes présumées) ni chez le diabétique typique. Contre-indications : troubles de l’hémostase, antiagrégants/anticoagulants non arrêtés, HTA non contrôlée, rein unique, petits reins, infection, polykystose. Complication principale : hémorragie (hématome, hématurie, fistule artérioveineuse).",
    CUEN, saisie=tri("Indication", "Contre-indication",
        a=["Syndrome néphrotique de l’adulte", "Glomérulonéphrite rapidement progressive", "Syndrome néphrotique corticorésistant de l’enfant"],
        b=["Rein unique", "HTA non contrôlée", "Reins atrophiques de 8 cm"])))
C(Carte("nglo-lesions", "261-06", "mecanismes", "Lésions glomérulaires élémentaires", "match", 3,
    "Associez chaque lésion glomérulaire élémentaire à sa définition.",
    ["Croissant → prolifération extracapillaire"],
    ["Prolifération", "Dépôts"],
    "Lésions élémentaires",
    "Prolifération endocapillaire : multiplication des cellules endothéliales et mésangiales avec infiltrat de polynucléaires (GNA post-infectieuse). Prolifération extracapillaire : croissants dans la chambre urinaire (cellules épithéliales pariétales, macrophages), lésion de la GNRP. Prolifération mésangiale : néphropathie à IgA. Dépôts immuns (immunofluorescence) : mésangiaux, sous-endothéliaux, extramembraneux (GEM), linéaires (anti-MBG). Sclérose : segmentaire (HSF) ou globale (lésion cicatricielle irréversible).",
    CUEN, saisie=appariement(("Croissant épithélial", "Prolifération extracapillaire"), ("Dépôts sur le versant externe de la membrane basale", "Lésion extramembraneuse"), ("Cicatrice fibreuse d’une partie du glomérule", "Sclérose segmentaire"), ("Multiplication des cellules endothéliales et mésangiales", "Prolifération endocapillaire"))))
C(Carte("nglo-histo", "261-07", "imagerie", "Histologie des glomérulopathies fréquentes", "match", 3,
    "Associez chaque glomérulopathie à son aspect histologique.",
    ["Lésions minimes → fusion des pédicelles"],
    ["Microscopie électronique", "Immunofluorescence"],
    "Caractéristiques histologiques",
    "Lésions glomérulaires minimes : glomérules optiquement normaux, immunofluorescence négative, fusion diffuse des pédicelles des podocytes en microscopie électronique. GEM : épaississement de la membrane basale, dépôts extramembraneux d’IgG et C3 (« spicules » à l’argent), anticorps anti-PLA2R dans 70 % des formes primitives. Néphropathie à IgA : prolifération mésangiale et dépôts mésangiaux d’IgA. GNA post-infectieuse : prolifération endocapillaire avec polynucléaires, dépôts de C3 en « humps ». Anti-MBG : croissants et dépôts linéaires d’IgG.",
    CUEN, saisie=appariement(("Lésions glomérulaires minimes", "Fusion des pédicelles en microscopie électronique"), ("Glomérulopathie extramembraneuse", "Dépôts extramembraneux d’IgG"), ("Néphropathie à IgA", "Dépôts mésangiaux d’IgA"), ("Maladie anti-MBG", "Dépôts linéaires d’IgG"))))
C(Carte("nglo-snlgm-dx", "261-08", "maladies", "Suspecter des lésions glomérulaires minimes", "multi", 1,
    "Quels éléments font suspecter un syndrome néphrotique à lésions glomérulaires minimes ?",
    ["Enfant, début brutal, syndrome néphrotique pur"],
    ["Pur", "Installation"],
    "Diagnostic du SNLGM",
    "SNLGM : enfant de 2 à 10 ans (garçon) ou adulte jeune, début brutal parfois après une infection ORL ou une vaccination, œdèmes blancs, mous, déclives, prise de poids, syndrome néphrotique pur (pas d’hématurie, pas d’HTA, pas d’insuffisance rénale organique), protéinurie sélective (albumine), complément normal. Chez l’enfant typique, pas de biopsie : corticothérapie d’emblée. Complications : thromboses, infections (péritonite à pneumocoque), insuffisance rénale aiguë fonctionnelle, hyperlipidémie.",
    CUEN, saisie=multiple("+Âge entre 2 et 10 ans", "+Début brutal des œdèmes", "+Absence d’hématurie et d’HTA", "+Complément sérique normal", "Hypocomplémentémie C3", "Insuffisance rénale chronique avancée")))
C(Carte("nglo-snlgm-ttt", "261-09", "medicaments", "Traitement du SNLGM", "truefalse", 2,
    "Traitement d’un syndrome néphrotique idiopathique de l’enfant : vrai ou faux ?",
    ["Corticothérapie orale sans biopsie"],
    ["Prednisone", "Corticosensible"],
    "Principes du traitement du SNLGM",
    "Corticothérapie orale par prednisone 60 mg/m²/j (enfant) ou 1 mg/kg/j (adulte), puis décroissance progressive ; la rémission (protéinurie nulle) est obtenue en moins de 4 semaines chez la plupart des enfants (corticosensible). Mesures associées : régime pauvre en sel, restriction hydrique modérée si hyponatrémie, prévention des thromboses selon l’albuminémie, vaccination (pneumocoque), pas d’antibioprophylaxie systématique. Corticorésistance (pas de rémission après 4 semaines, plus 3 bolus) : biopsie rénale.",
    CUEN, saisie=vrai_faux("V La biopsie n’est pas nécessaire chez l’enfant typique | La biopsie est indispensable chez l’enfant typique", "V La corticothérapie orale est le traitement de première ligne | Les immunosuppresseurs sont le traitement de première ligne", "V Un régime pauvre en sel est associé | Le régime est normalement salé", "F La corticothérapie attend la biopsie chez l’enfant typique | La corticothérapie débute sans biopsie chez l’enfant typique", "F Les immunosuppresseurs sont la première ligne | La corticothérapie orale est la première ligne")))
C(Carte("nglo-snlgm-evol", "261-10", "complications", "Évolution du SNLGM", "single", 2,
    "Mode évolutif le plus fréquent d’un SNLGM corticosensible de l’enfant ?",
    ["Rechutes"],
    ["Lors de la baisse des doses", "Pronostic rénal"],
    "Modes évolutifs",
    "Après la rémission, environ 30 % des enfants guérissent après une poussée unique, mais 70 % rechutent (dont la moitié deviennent corticodépendants : rechute lors de la décroissance ou dans les 3 mois suivant l’arrêt), nécessitant parfois un immunosuppresseur d’épargne (lévamisole, mycophénolate, rituximab, anticalcineurines). La corticorésistance (moins de 10 %) oriente vers une HSF ou une cause génétique (podocine) et expose à l’insuffisance rénale. Le pronostic rénal des formes corticosensibles est excellent.",
    CUEN, saisie=unique("+Rechutes, parfois corticodépendance", "Insuffisance rénale terminale", "Corticorésistance d’emblée", "Guérison constante sans rechute")))
C(Carte("nglo-gem", "261-11", "maladies", "Suspecter une glomérulopathie extramembraneuse", "multi", 2,
    "Quels éléments évoquent une glomérulopathie extramembraneuse ?",
    ["Adulte > 50 ans, néphrotique, anti-PLA2R"],
    ["Complication", "Auto-anticorps"],
    "Diagnostic de la GEM",
    "GEM : adulte de plus de 50 ans (homme), syndrome néphrotique souvent impur (hématurie microscopique, HTA dans un tiers des cas), complément normal, risque thrombotique élevé (thrombose des veines rénales, embolie pulmonaire). Les anticorps anti-PLA2R sériques (70 % des formes primitives) permettent parfois le diagnostic sans biopsie et servent au suivi. Formes secondaires à rechercher : cancer solide (poumon, côlon, sein, prostate), lupus, hépatite B, médicaments. Évolution par tiers : rémission spontanée, persistance, insuffisance rénale.",
    CUEN, saisie=multiple("+Âge supérieur à 50 ans", "+Anticorps anti-PLA2R positifs", "+Thrombose de la veine rénale", "+Recherche d’un cancer solide", "Hypocomplémentémie constante", "Âge inférieur à 10 ans")))
C(Carte("nglo-iga", "261-12", "maladies", "Suspecter une néphropathie à IgA", "single", 1,
    "Hématurie macroscopique 48 h après une angine : diagnostic ?",
    ["Néphropathie à IgA (Berger)"],
    ["Délai", "Synpharyngite"],
    "Glomérulopathie la plus fréquente",
    "Néphropathie à IgA (maladie de Berger) : adulte jeune, homme, épisodes d’hématurie macroscopique récidivants, contemporains (dans les 24-48 h) d’une infection ORL (synpharyngitique), sans caillots ni douleur, ou découverte d’une hématurie microscopique avec protéinurie, HTA. Complément normal ; IgA sériques élevées dans la moitié des cas (sans valeur diagnostique). Diagnostic par biopsie (dépôts mésangiaux d’IgA). La GNA post-streptococcique survient au contraire 10 à 15 jours après l’infection, avec hypocomplémentémie.",
    CUEN, saisie=unique("+Néphropathie à IgA", "Glomérulonéphrite aiguë post-streptococcique", "Lésions glomérulaires minimes", "Syndrome d’Alport")))
C(Carte("nglo-iga-prono", "261-13", "complications", "Pronostic de la néphropathie à IgA", "multi", 2,
    "Quels facteurs sont de mauvais pronostic dans la néphropathie à IgA ?",
    ["Protéinurie > 1 g/j, HTA, insuffisance rénale"],
    ["Urines", "Histologie"],
    "Facteurs pronostiques",
    "Évolution lente : 20 à 40 % atteignent l’insuffisance rénale terminale en 20 ans. Facteurs de mauvais pronostic : protéinurie persistante > 1 g/24 h (le plus important), HTA, insuffisance rénale au diagnostic, lésions histologiques (classification d’Oxford MEST-C : sclérose glomérulaire, atrophie tubulaire et fibrose interstitielle, croissants), sexe masculin. Les épisodes d’hématurie macroscopique ne sont pas de mauvais pronostic. Traitement : bloqueurs du système rénine-angiotensine pour une protéinurie < 0,5 g/j et une PA < 130/80, inhibiteurs de SGLT2.",
    KDIGO, saisie=multiple("+Protéinurie persistante supérieure à 1 g/24 h", "+HTA", "+Insuffisance rénale au diagnostic", "+Fibrose interstitielle à la biopsie", "Nombre d’épisodes d’hématurie macroscopique", "Âge de découverte inférieur à 20 ans")))
C(Carte("nglo-gnrp", "261-14", "maladies", "Suspecter une GNRP", "multi", 1,
    "Quels éléments font suspecter une glomérulonéphrite rapidement progressive ?",
    ["IRA rapide, hématurie, protéinurie, signes systémiques"],
    ["Rapidité", "Immunologie"],
    "Diagnostic de la GNRP",
    "GNRP : insuffisance rénale aiguë s’aggravant en quelques jours à semaines, avec hématurie (cylindres hématiques), protéinurie modérée, souvent sans HTA sévère ni syndrome néphrotique. Contexte : signes systémiques (fièvre, AEG, arthralgies, purpura, hémorragie alvéolaire, sinusite, mononévrite) évoquant une vascularite à ANCA ou une maladie anti-MBG (Goodpasture). Bilan urgent : ANCA (anti-MPO, anti-PR3), anticorps anti-MBG, complément, AAN, cryoglobulinémie, hémocultures ; biopsie rénale en urgence (croissants).",
    CUEN, saisie=multiple("+Créatininémie doublant en quelques semaines", "+Hématurie avec cylindres hématiques", "+Hémoptysie associée", "+ANCA positifs", "Protéinurie massive pure sans hématurie", "Fonction rénale stable sur 2 ans")))
C(Carte("nglo-gnrp-gravite", "261-15", "complications", "Gravité d’une GNRP", "multi", 2,
    "Quels éléments font la gravité d’une glomérulonéphrite rapidement progressive ?",
    ["Hémorragie alvéolaire, oligoanurie, hyperkaliémie, OAP"],
    ["Urgence", "Pneumo-rénal"],
    "Facteurs de gravité",
    "La GNRP est une urgence diagnostique et thérapeutique (pronostic rénal lié au délai de traitement). Gravité : syndrome pneumo-rénal avec hémorragie intra-alvéolaire (hémoptysie, anémie, détresse respiratoire), insuffisance rénale sévère oligoanurique, complications de l’IRA (hyperkaliémie, OAP, acidose, nécessité de dialyse), proportion élevée de croissants cellulaires, atteinte multisystémique de la vascularite. Traitement urgent : corticoïdes (bolus), cyclophosphamide ou rituximab, échanges plasmatiques (anti-MBG).",
    CUEN, saisie=multiple("+Hémorragie intra-alvéolaire", "+Oligoanurie", "+Hyperkaliémie", "+Œdème aigu pulmonaire", "Hématurie microscopique isolée", "Protéinurie modérée isolée")))
C(Carte("nglo-gna", "261-16", "maladies", "Suspecter une GNA post-infectieuse", "multi", 2,
    "Quels éléments évoquent une glomérulonéphrite aiguë post-infectieuse ?",
    ["Intervalle libre, syndrome néphritique aigu"],
    ["Chronologie", "Streptocoque"],
    "Diagnostic clinique de la GNA",
    "GNA post-infectieuse : enfant ou adulte (diabétique, alcoolique, infection staphylococcique chez l’adulte), après une infection streptococcique (angine, impétigo) avec un intervalle libre de 10 à 15 jours, syndrome néphritique aigu : œdèmes, HTA, hématurie macroscopique (urines « coca-cola »), oligurie, protéinurie, insuffisance rénale aiguë. Évolution généralement favorable chez l’enfant.",
    CUEN, saisie=multiple("+Intervalle libre de 10 à 15 jours après une angine", "+Œdèmes et HTA brutaux", "+Hématurie macroscopique", "+Oligurie", "Hématurie contemporaine de l’angine", "Protéinurie isolée sans hématurie")))
C(Carte("nglo-gna-bio", "261-17", "biologie", "Biologie de la GNA post-infectieuse", "single", 2,
    "Quelle anomalie du complément caractérise la GNA post-streptococcique ?",
    ["C3 abaissé, normalisé en 8 semaines"],
    ["Voie alterne", "Transitoire"],
    "Examens de la GNA",
    "Biologie : baisse transitoire du complément C3 (et CH50), par activation de la voie alterne, normalisée en moins de 8 semaines (une hypocomplémentémie persistante doit faire évoquer une glomérulonéphrite membranoproliférative ou une glomérulopathie à C3), anticorps antistreptococciques (ASLO, antistreptodornase) élevés, prélèvement de gorge ou de peau. Biopsie rénale seulement si présentation atypique (insuffisance rénale persistante, hypocomplémentémie prolongée) : prolifération endocapillaire et « humps ».",
    CUEN, saisie=unique("+C3 bas, normalisé avant 8 semaines", "C4 effondré", "Complément normal", "C1 inhibiteur abaissé")))
C(Carte("nglo-ttt", "261-18", "prises-en-charge", "Traitement des glomérulopathies", "multi", 2,
    "Quelles mesures non spécifiques s’appliquent à toute glomérulopathie protéinurique ?",
    ["IEC ou ARA2, régime désodé, contrôle tensionnel"],
    ["Néphroprotection", "Protéinurie"],
    "Principes du traitement",
    "Traitement néphroprotecteur commun : bloqueur du système rénine-angiotensine (IEC ou ARA2, pas les deux) à dose maximale tolérée, objectif PA < 130/80 voire systolique < 120 mmHg (KDIGO 2021) et protéinurie < 0,5 g/j, inhibiteur de SGLT2, régime pauvre en sel, diurétiques pour les œdèmes, statine si dyslipidémie, anticoagulation préventive si syndrome néphrotique avec albuminémie très basse (surtout GEM), arrêt du tabac, vaccinations. Traitement spécifique selon la cause : corticoïdes, rituximab (GEM), cyclophosphamide, échanges plasmatiques, traitement de la cause secondaire.",
    KDIGO, saisie=multiple("+IEC ou ARA2 à dose maximale tolérée", "+Régime pauvre en sel", "+Contrôle tensionnel strict", "+Inhibiteur de SGLT2", "Association IEC et ARA2", "AINS au long cours")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "nglo-diagnostic": "edn-261-albumine",
    "nglo-syndromes": "edn-261-nephritique",
    "nglo-epidemio": "edn-261-diabete",
    "nglo-etiologies": "edn-261-lupus",
    "nglo-pbr": "edn-261-hemorragie",
    "nglo-lesions": "edn-261-croissants",
    "nglo-histo": "edn-261-depots",
    "nglo-snlgm-dx": "edn-261-pur",
    "nglo-snlgm-ttt": "edn-261-corticoides",
    "nglo-snlgm-evol": "edn-261-corticodependance",
    "nglo-gem": "edn-261-pla2r",
    "nglo-iga": "edn-261-synchrone",
    "nglo-iga-prono": "edn-261-prognostic",
    "nglo-gnrp": "edn-261-gnrp",
    "nglo-gnrp-gravite": "edn-261-hemorragie-alveolaire",
    "nglo-gna": "edn-261-post-strepto",
    "nglo-gna-bio": "edn-261-c3",
    "nglo-ttt": "edn-261-blocage"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("nglo-w-gnrp", "261-15", "complications", "Gravité d’une GNRP", "single", 6,
    "GNRP : signe de gravité imposant une épuration extrarénale urgente ?",
    ["Hyperkaliémie menaçante"],
    ["Ionogramme", "ECG", "Urgence vitale"],
    "Trouble électrolytique",
    "GNRP : gravité = vitesse de dégradation du DFG, anurie, OAP, hyperkaliémie menaçante, acidose sévère, hémorragie intra-alvéolaire associée. Épuration extrarénale en urgence si hyperkaliémie, OAP ou acidose réfractaires.",
    CUEN, saisie=unique("+Hyperkaliémie menaçante", "Hématurie microscopique", "Protéinurie à 1 g/j", "HTA modérée")))
C(Carte("nglo-w-pba", "261-01", "biologie", "Diagnostic de néphropathie glomérulaire", "single", 6,
    "Examen clé confirmant le type histologique d’une néphropathie glomérulaire ?",
    ["Ponction-biopsie rénale"],
    ["Histologie", "Immunofluorescence", "Microscopie optique"],
    "Prélèvement tissulaire",
    "Le diagnostic de néphropathie glomérulaire est histologique : ponction-biopsie rénale (MO, IF, parfois ME), sauf SNLGM typique de l’enfant corticosensible et néphropathie diabétique typique.",
    CUEN, saisie=unique("+Ponction-biopsie rénale", "Échographie rénale avec Doppler", "Scintigraphie rénale", "Uroscanner avec temps excréteur tardif")))
C(Carte("nglo-w-snlgm", "261-08", "signes", "Suspecter un SNLGM", "single", 6,
    "Enfant de {2-8} ans, œdèmes, protéinurie massive : hématurie et HTA attendues ?",
    ["Absentes le plus souvent"],
    ["Syndrome néphrotique pur", "Âge typique", "Corticosensibilité"],
    "Pureté du syndrome",
    "SNLGM de l’enfant : syndrome néphrotique pur (sans hématurie, sans HTA, sans insuffisance rénale organique), début brutal entre 2 et 10 ans ; la corticothérapie est débutée sans biopsie.",
    CUEN, saisie=unique("+Absentes le plus souvent", "Présentes dans 90 % des cas", "Hématurie macroscopique fréquente", "HTA sévère avec insuffisance rénale associée")))
C(Carte("nglo-w-anca", "261-14", "biologie", "Suspecter une GNRP", "single", 6,
    "GNRP suspectée : examens immunologiques sanguins à demander en urgence ?",
    ["ANCA et anti-MBG"],
    ["Vascularite", "Goodpasture", "Immunologie"],
    "Auto-anticorps",
    "Devant une GNRP : ANCA (anti-MPO, anti-PR3), anticorps anti-membrane basale glomérulaire, complément, AAN ; biopsie rénale rapide sans attendre les résultats si possible.",
    CUEN, saisie=unique("+ANCA et anti-MBG", "Anticorps antithyroïdiens", "Facteur rhumatoïde isolé", "Sérologie de la maladie de Lyme")))
C(Carte("nglo-w-etio", "261-04", "etiologies", "Étiologies des maladies glomérulaires", "single", 6,
    "Glomérulopathie extramembraneuse de l’adulte : cause secondaire à rechercher en priorité ?",
    ["Cancer solide"],
    ["Néoplasie", "Âge > 50 ans", "Anti-PLA2R négatifs"],
    "Paranéoplasique",
    "GEM : primitive (anti-PLA2R) dans ≈ 70-80 % ; secondaires : cancers solides (surtout après 50 ans), lupus, hépatite B, médicaments (AINS, sels d’or).",
    CUEN, saisie=unique("+Cancer solide", "Diabète de type 1", "Angine streptococcique", "Infection urinaire basse récidivante de la femme")))
C(Carte("nglo-w-types", "261-02", "maladies", "Types de syndromes glomérulaires", "single", 6,
    "Syndrome néphritique aigu : association clinique typique ?",
    ["Œdèmes, HTA, hématurie, oligurie"],
    ["Début brutal", "Rétention hydrosodée", "Post-infectieux"],
    "Tableau néphritique",
    "Syndromes glomérulaires : néphrotique, néphritique aigu (œdèmes, HTA, hématurie, oligurie, IRA), GNRP, hématurie macroscopique récidivante, syndrome de néphropathie glomérulaire chronique.",
    CUEN, saisie=unique("+Œdèmes, HTA, hématurie, oligurie", "Polyurie et polydipsie", "Fièvre et douleur lombaire", "Colique néphrétique")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("nglo-j-dg1", "261-01", "methodologie", "PBR : exception", "single", 6,
    "Néphropathie glomérulaire sans biopsie rénale : situation classique ?",
    ["SNLGM corticosensible de l’enfant"],
    ["Pédiatrie", "Corticoïdes", "Exception"],
    "Exception",
    "Le diagnostic de néphropathie glomérulaire est histologique (ponction-biopsie rénale), sauf syndrome néphrotique à lésions glomérulaires minimes typique de l’enfant corticosensible ; arguments cliniques : protéinurie à albumine, hématurie, HTA, œdèmes.",
    CUEN, saisie=unique("+SNLGM corticosensible de l’enfant", "Néphropathie à IgA de l’adulte", "Glomérulonéphrite extracapillaire", "Lupus avec protéinurie")))
C(Carte("nglo-j-gn1", "261-14", "biologie", "GNRP : anti-MBG", "single", 6,
    "GNRP avec hémorragie alvéolaire : anticorps à rechercher ?",
    ["Anti-membrane basale glomérulaire"],
    ["Goodpasture", "Poumon-rein", "Urgence"],
    "Biologie",
    "Devant une GNRP : ANCA et anticorps anti-membrane basale glomérulaire en urgence, complément, et biopsie rénale rapide sans attendre les résultats si possible ; syndrome pneumo-rénal : vascularite à ANCA ou maladie de Goodpasture.",
    KDIGO, saisie=unique("+Anti-membrane basale glomérulaire", "Anti-TPO", "Anti-CCP", "Anti-mitochondries")))
C(Carte("nglo-j-grav1", "261-15", "complications", "GNRP : pronostic", "single", 5,
    "GNRP : principal déterminant du pronostic rénal ?",
    ["Délai de traitement"],
    ["Urgence", "Retard", "Fibrose"],
    "Pronostic",
    "Gravité d’une GNRP : hémorragie alvéolaire, insuffisance rénale sévère oligoanurique, hyperkaliémie, OAP ; le pronostic rénal est lié au délai de traitement.",
    KDIGO, saisie=unique("+Délai de traitement", "Âge du patient", "Groupe sanguin", "Sexe du patient")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("nglo-g-lgm1", "261-08", "methodologie", "LGM de l’enfant : biopsie", "single", 5,
    "Syndrome néphrotique pur de l’enfant de {2-8} ans : biopsie rénale avant corticoïdes ?",
    ["Non"],
    ["Corticosensible", "Pur"],
    "Démarche",
    "Lésions glomérulaires minimes : enfant de 1 à 10 ans, début brutal, syndrome néphrotique pur (pas d’hématurie, d’HTA ni d’insuffisance rénale organique) : la corticothérapie est débutée sans biopsie. Biopsie si atypie ou corticorésistance.",
    CUEN, saisie=unique("+Non", "Oui, dès le diagnostic", "Oui, si albumine < 25 g/L", "Non, sauf si œdèmes importants")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("nglo-n-etio1", "261-04", "etiologies", "Glomérulonéphrite extramembraneuse", "single", 5,
    "GEM primitive : anticorps ?",
    ["Anti-PLA2R"],
    ["Podocyte", "Membraneuse"],
    "Marqueur",
    "Glomérulopathie extramembraneuse : primitive avec anticorps anti-PLA2R ; causes secondaires à rechercher : cancer (sujet > 50 ans), lupus, hépatite B, médicaments. Néphropathie à IgA : primitive ou secondaire (purpura rhumatoïde, MICI, cirrhose). Infections chroniques : GNMP.",
    KDIGO, saisie=unique("+Anti-PLA2R", "Anti-MBG", "ANCA anti-MPO", "Anti-ADN natif")))
C(Carte("nglo-n-etio2", "261-04", "etiologies", "GEM secondaire", "multiple", 5,
    "GEM après 50 ans : causes secondaires à rechercher ?",
    ["Cancer", "Lupus", "Hépatite B", "Médicaments"],
    ["Néoplasie", "Âge"],
    "Causes",
    "Causes secondaires de GEM : cancers solides (surtout > 50 ans), lupus, hépatite B, médicaments (AINS, sels d’or).",
    CUEN, saisie=multiple("+Cancer", "+Lupus", "+Hépatite B", "+Médicaments", "Diabète de type 1", "Asthme")))
C(Carte("nglo-n-etio3", "261-04", "etiologies", "Néphropathie à IgA secondaire", "multiple", 5,
    "Néphropathie à IgA : contextes associés ?",
    ["Purpura rhumatoïde", "MICI", "Cirrhose"],
    ["Dépôts", "Mésangium"],
    "Associations",
    "Néphropathie à IgA secondaire : purpura rhumatoïde (vascularite à IgA), maladies inflammatoires intestinales, cirrhose, maladie cœliaque.",
    CUEN, saisie=multiple("+Purpura rhumatoïde", "+MICI", "+Cirrhose", "Polykystose rénale", "Syndrome d’Alport")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("nglo-t-iga1", "261-12", "maladies", "Néphropathie à IgA", "truefalse", 4,
    "Maladie de Berger : vrai ou faux ?",
    ["Évaluer"],
    ["Synpharyngitique", "Adulte jeune"],
    "Diagnostic",
    "Néphropathie à IgA : adulte jeune, épisodes d’hématurie macroscopique récidivants dans les 24-48 h d’une infection ORL (synpharyngitique), ou découverte d’une hématurie microscopique avec protéinurie ; IgA sériques élevées dans la moitié des cas ; complément normal. La GNA post-streptococcique survient au contraire 10 à 15 jours après l’infection.",
    CUEN, saisie=vrai_faux("V Hématurie 24-48 h après l’infection | Hématurie 3 semaines après l’infection", "V IgA sériques élevées dans la moitié des cas | IgA sériques élevées dans 95 % des cas", "V Complément normal | Complément effondré")))
C(Carte("nglo-t-iga2", "261-12", "maladies", "Délai post-infectieux", "match", 4,
    "Hématurie après une angine : délai ?",
    ["Appariement"],
    ["Infection ORL", "Délai"],
    "Diagnostic différentiel",
    "Néphropathie à IgA : hématurie macroscopique dans les 24-48 h (synpharyngitique). GNA post-streptococcique : 10 à 15 jours après l’infection, complément C3 bas.",
    CUEN, saisie=appariement(("24-48 h", "Néphropathie à IgA"), ("10 à 15 jours", "GNA post-streptococcique"), ("Infection staphylococcique en cours", "GNA de l’adulte"))))
C(Carte("nglo-t-ttt1", "261-18", "prises-en-charge", "Néphroprotection", "multiple", 4,
    "Glomérulopathie : traitement néphroprotecteur ?",
    ["IEC ou ARA2", "PA < 130/80", "Restriction sodée", "Inhibiteur de SGLT2"],
    ["Protéinurie", "Commun"],
    "Traitement",
    "Traitement néphroprotecteur commun : bloqueur du système rénine-angiotensine (IEC ou ARA2), objectif PA < 130/80 voire systolique < 120 mmHg et protéinurie < 0,5 g/j, restriction sodée, inhibiteur de SGLT2, statine ; anticoagulation préventive si syndrome néphrotique avec albuminémie très basse. Traitement spécifique selon la cause.",
    KDIGO, saisie=multiple("+IEC ou ARA2", "+PA < 130/80", "+Restriction sodée", "+Inhibiteur de SGLT2", "Régime hyperprotidique", "AINS au long cours")))
C(Carte("nglo-t-gem1", "261-11", "maladies", "Glomérulopathie extramembraneuse", "truefalse", 4,
    "GEM : vrai ou faux ?",
    ["Évaluer"],
    ["PLA2R", "Thrombose"],
    "Diagnostic",
    "GEM : adulte > 50 ans, syndrome néphrotique souvent impur (hématurie microscopique, HTA), complément normal, risque thrombotique élevé (thrombose des veines rénales, embolie pulmonaire) ; anticorps anti-PLA2R dans 70 % des formes primitives ; rechercher une cause secondaire (cancer, lupus, VHB, médicaments).",
    CUEN, saisie=vrai_faux("V Anti-PLA2R dans 70 % des formes primitives | Anti-PLA2R dans 5 % des formes primitives", "V Risque thrombotique élevé | Risque thrombotique nul", "V Complément normal | Complément effondré")))
C(Carte("nglo-t-gna1", "261-16", "maladies", "GNA post-infectieuse", "truefalse", 4,
    "GNA post-infectieuse : vrai ou faux ?",
    ["Évaluer"],
    ["Néphritique", "Complément"],
    "Diagnostic",
    "Syndrome néphritique aigu : œdèmes, HTA, urines « coca-cola », oligurie, insuffisance rénale ; C3 bas transitoire ; enfant après une angine ou une infection cutanée streptococcique (10-15 jours), évolution généralement favorable chez l’enfant ; chez l’adulte : infection staphylococcique concomitante, terrain diabétique ou alcoolique.",
    CUEN, saisie=vrai_faux("V Urines « coca-cola » | Urines claires abondantes", "V C3 bas transitoire | C3 élevé", "V Chez l’adulte : staphylocoque | Chez l’adulte : infection éteinte depuis un mois")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("nglo-o-gna1", "261-17", "biologie", "GNA post-infectieuse : biologie", "multiple", 4,
    "Glomérulonéphrite aiguë post-streptococcique : arguments biologiques ?",
    ["Baisse transitoire du C3", "Anticorps antistreptococciques élevés", "Hématurie avec protéinurie"],
    ["Voie alterne", "Complément"],
    "Biologie",
    "GNA post-infectieuse : syndrome néphritique aigu 10-15 jours après une infection, baisse transitoire du complément C3 (activation de la voie alterne) normalisée en 8 semaines, anticorps antistreptococciques élevés. Biopsie rénale seulement si présentation atypique : hypocomplémentémie persistante (glomérulonéphrite membranoproliférative), insuffisance rénale persistante.",
    CUEN, saisie=multiple("+Baisse transitoire du C3", "+Anticorps antistreptococciques élevés", "+Hématurie avec protéinurie", "Anticorps anti-MBG", "Hypercomplémentémie")))
C(Carte("nglo-o-gna2", "261-17", "biologie", "GNA : hypocomplémentémie persistante", "unique", 4,
    "Post-infectieuse supposée, C3 bas après 8 semaines : évoquer ?",
    ["Glomérulonéphrite membranoproliférative"],
    ["Complément", "Biopsie"],
    "Atypie",
    "Le C3 se normalise en ≈ 8 semaines dans la GNA post-infectieuse ; une hypocomplémentémie persistante doit faire évoquer une glomérulonéphrite membranoproliférative (ou à dépôts de C3) et justifie une biopsie rénale.",
    KDIGO, saisie=unique("+Glomérulonéphrite membranoproliférative", "Néphropathie à IgA", "Hyalinose segmentaire et focale", "Lésions glomérulaires minimes")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("nglo-i-pbr1", "261-05", "biologie", "PBR : indications", "multiple", 5,
    "Ponction biopsie rénale : indications ?",
    ["Insuffisance rénale inexpliquée à reins normaux", "Protéinurie > 0,5-1 g/j inexpliquée", "Atteinte rénale d’une maladie systémique", "Syndrome néphrotique de l’adulte"],
    ["Hématome", "Hémostase"],
    "PBR",
    "Indications : syndrome néphrotique de l’adulte, protéinurie > 0,5-1 g/j inexpliquée, insuffisance rénale inexpliquée avec reins de taille normale, atteinte rénale d’une maladie systémique. Pas chez l’enfant avec lésions minimes présumées, ni chez le diabétique typique. Contre-indications : troubles de l’hémostase, antiagrégants/anticoagulants non arrêtés, HTA non contrôlée, rein unique, petits reins.",
    CUEN, saisie=multiple("+Insuffisance rénale inexpliquée à reins normaux", "+Protéinurie > 0,5-1 g/j inexpliquée", "+Atteinte rénale d’une maladie systémique", "+Syndrome néphrotique de l’adulte", "Syndrome néphrotique typique de l’enfant", "Néphropathie diabétique typique")))
C(Carte("nglo-i-pbr2", "261-05", "complications", "PBR : contre-indications", "multiple", 5,
    "PBR : contre-indications ?",
    ["Troubles de l’hémostase", "Antiagrégants non arrêtés", "HTA non contrôlée", "Reins atrophiques"],
    ["Saignement", "Échographie"],
    "Risques",
    "Contre-indications : troubles de l’hémostase, antiagrégants ou anticoagulants non arrêtés, HTA non contrôlée, petits reins atrophiques, rein unique (relative), infection urinaire. Complications : hématome, hématurie macroscopique, fistule artério-veineuse.",
    CUEN, saisie=multiple("+Troubles de l’hémostase", "+Antiagrégants non arrêtés", "+HTA non contrôlée", "+Reins atrophiques", "Protéinurie abondante", "Âge supérieur à 60 ans")))
C(Carte("nglo-i-typ1", "261-02", "maladies", "Syndromes glomérulaires", "match", 4,
    "Syndrome glomérulaire et définition : appariez.",
    ["Appariement"],
    ["Glomérule", "Néphrologie"],
    "Syndromes",
    "Syndrome néphrotique : protéinurie > 3 g/j (> 50 mg/kg/j chez l’enfant) et albuminémie < 30 g/L. Syndrome néphritique aigu : hématurie, HTA, œdèmes, insuffisance rénale aiguë (GNA post-infectieuse). GNRP : insuffisance rénale organique rapidement progressive. Syndrome d’hématurie macroscopique récidivante : néphropathie à IgA.",
    CUEN, saisie=appariement(("Syndrome néphrotique", "Protéinurie > 3 g/j"), ("Syndrome néphritique aigu", "GNA post-infectieuse"), ("GNRP", "Insuffisance rénale rapidement progressive"), ("Hématurie macroscopique récidivante", "Néphropathie à IgA"))))
C(Carte("nglo-i-snl1", "261-09", "prises-en-charge", "SNLGM de l’enfant : traitement", "multiple", 4,
    "Syndrome néphrotique idiopathique de l’enfant : traitement ?",
    ["Prednisone 60 mg/m²/j", "Décroissance progressive", "Restriction hydrique si hyponatrémie", "Prévention des thromboses selon l’albuminémie"],
    ["Rémission", "Corticorésistance"],
    "SNLGM",
    "Prednisone 60 mg/m²/j ; la rémission (protéinurie nulle) est obtenue en moins de 4 semaines chez la plupart des enfants, puis décroissance progressive. Pas de rémission après 4 semaines : bolus de méthylprednisolone puis corticorésistance → PBR. Mesures : régime peu salé, restriction hydrique modérée si hyponatrémie, prévention des thromboses selon l’albuminémie.",
    CUEN, saisie=multiple("+Prednisone 60 mg/m²/j", "+Décroissance progressive", "+Restriction hydrique si hyponatrémie", "+Prévention des thromboses selon l’albuminémie", "PBR avant la corticothérapie", "Arrêt brutal à la rémission")))
C(Carte("nglo-i-snl2", "261-09", "seuils", "Corticorésistance", "unique", 4,
    "SNLGM de l’enfant : délai définissant l’absence de réponse initiale ?",
    ["4 semaines"],
    ["Rémission", "Bolus"],
    "Délai",
    "Absence de rémission après 4 semaines de prednisone : bolus de méthylprednisolone ; persistance → corticorésistance, PBR.",
    CUEN, saisie=unique("+4 semaines", "1 semaine", "6 mois", "12 semaines")))
C(Carte("nglo-i-evo1", "261-10", "complications", "SNLGM : évolution", "match", 4,
    "Évolution du SNLGM et fréquence : appariez.",
    ["Appariement"],
    ["Enfant", "Corticoïdes"],
    "Évolution",
    "Environ 30 % des enfants guérissent après une poussée unique ; les autres rechutent, dont la moitié deviennent corticodépendants (rechute sous traitement ou dans les 3 mois suivant l’arrêt), nécessitant parfois un immunosuppresseur d’épargne. Le pronostic rénal des formes corticosensibles est excellent ; la corticorésistance expose à l’insuffisance rénale.",
    CUEN, saisie=appariement(("Poussée unique", "Environ 30 %"), ("Corticodépendance", "Rechute dans les 3 mois après l’arrêt"), ("Corticorésistance", "Risque d’insuffisance rénale"))))
C(Carte("nglo-i-evo2", "261-10", "complications", "Corticodépendance", "unique", 4,
    "SNLGM : rechute 6 semaines après l’arrêt de la corticothérapie ?",
    ["Corticodépendance"],
    ["Trois mois", "Épargne"],
    "Définition",
    "La corticodépendance est définie par une rechute sous traitement ou dans les 3 mois suivant l’arrêt ; un immunosuppresseur d’épargne (lévamisole, MMF, rituximab) est parfois nécessaire.",
    CUEN, saisie=unique("+Corticodépendance", "Corticorésistance", "Rémission partielle", "Rechute tardive simple")))
C(Carte("nglo-i-iga1", "261-13", "seuils", "Néphropathie à IgA : pronostic", "multiple", 5,
    "Néphropathie à IgA : facteurs de mauvais pronostic ?",
    ["Protéinurie > 1 g/j", "HTA", "Insuffisance rénale au diagnostic", "Lésions chroniques à la biopsie"],
    ["Oxford", "MEST-C"],
    "Pronostic",
    "Évolution lente : 20 à 40 % atteignent l’insuffisance rénale terminale en 20 ans. Facteurs de mauvais pronostic : protéinurie > 1 g/j, HTA, insuffisance rénale au diagnostic, lésions histologiques (classification d’Oxford MEST-C : fibrose, sclérose). Les épisodes d’hématurie macroscopique ne sont pas de mauvais pronostic. Bloqueurs du SRA dès protéinurie > 0,5 g/j.",
    KDIGO, saisie=multiple("+Protéinurie > 1 g/j", "+HTA", "+Insuffisance rénale au diagnostic", "+Lésions chroniques à la biopsie", "Hématurie macroscopique récidivante", "Âge jeune au diagnostic")))
C(Carte("nglo-i-iga2", "261-13", "complications", "Néphropathie à IgA : évolution", "vrai_faux", 5,
    "Néphropathie à IgA : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Hématurie", "Vingt ans"],
    "Évolution",
    "20 à 40 % atteignent l’insuffisance rénale terminale en 20 ans ; les épisodes d’hématurie macroscopique ne sont pas de mauvais pronostic ; classification histologique d’Oxford MEST-C.",
    KDIGO, saisie=vrai_faux("F Hématurie macroscopique de mauvais pronostic | Hématurie macroscopique sans valeur péjorative", "V Évolution lente sur des années | Évolution rapide en semaines", "V Classification d’Oxford MEST-C | Classification de Bosniak")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("nglo-a-les1", "261-06", "maladies", "Lésions glomérulaires élémentaires", "match", 3,
    "Lésion et exemple : appariez.",
    ["Appariement"],
    ["Histologie", "Biopsie"],
    "Lésions",
    "Prolifération endocapillaire avec infiltrat de polynucléaires : GNA post-infectieuse. Prolifération extracapillaire (croissants dans la chambre urinaire, macrophages) : glomérulonéphrite rapidement progressive. Prolifération mésangiale avec dépôts d’IgA en immunofluorescence : néphropathie à IgA. Sclérose : lésion cicatricielle.",
    CUEN, saisie=appariement(("Prolifération endocapillaire", "GNA post-infectieuse"), ("Croissants", "GN rapidement progressive"), ("Dépôts mésangiaux d’IgA", "Néphropathie à IgA"))))
C(Carte("nglo-a-les2", "261-06", "maladies", "Croissants glomérulaires", "unique", 3,
    "Croissants dans la chambre urinaire : signification ?",
    ["Prolifération extracapillaire"],
    ["Urgence", "Insuffisance rénale"],
    "Lésions",
    "Les croissants (cellules épithéliales et macrophages dans la chambre urinaire) traduisent une prolifération extracapillaire, substratum de la glomérulonéphrite rapidement progressive.",
    CUEN, saisie=unique("+Prolifération extracapillaire", "Sclérose segmentaire", "Dépôts sous-épithéliaux", "Glomérules normaux")))
C(Carte("nglo-a-his1", "261-07", "maladies", "Histologie des glomérulopathies", "match", 3,
    "Néphropathie et histologie : appariez.",
    ["Appariement"],
    ["Biopsie", "Néphrotique"],
    "Histologie",
    "Lésions glomérulaires minimes : glomérules optiquement normaux, immunofluorescence négative. Glomérulonéphrite extramembraneuse : épaississement de la membrane basale, « spicules » à l’argent, dépôts sous-épithéliaux, anticorps anti-PLA2R dans 70 % des formes primitives. GNA post-infectieuse : prolifération endocapillaire avec polynucléaires, « humps ».",
    CUEN, saisie=appariement(("Lésions glomérulaires minimes", "Glomérules optiquement normaux"), ("Extramembraneuse", "Spicules à l’argent"), ("GNA post-infectieuse", "Prolifération endocapillaire"))))
C(Carte("nglo-a-his2", "261-07", "biologie", "Anti-PLA2R", "unique", 3,
    "Anticorps anti-PLA2R : glomérulopathie associée ?",
    ["Glomérulonéphrite extramembraneuse"],
    ["Primitive", "Podocyte"],
    "Biologie",
    "Les anticorps anti-PLA2R sont présents dans environ 70 % des glomérulonéphrites extramembraneuses primitives.",
    CUEN, saisie=unique("+Glomérulonéphrite extramembraneuse", "Néphropathie à IgA", "Lésions glomérulaires minimes", "Hyalinose segmentaire et focale primitive")))
C(Carte("nglo-a-epi1", "261-03", "sante-publique", "Épidémiologie des glomérulopathies", "match", 3,
    "Glomérulopathie et terrain : appariez.",
    ["Appariement"],
    ["Âge", "Fréquence"],
    "Épidémiologie",
    "Néphrose à lésions glomérulaires minimes : enfant de 2-10 ans. Glomérulonéphrite extramembraneuse : adulte après 50 ans. Hyalinose segmentaire et focale : sujet d’origine africaine (variants APOL1). Néphropathie à IgA : glomérulopathie primitive la plus fréquente de l’adulte. Le diabète est la première cause d’insuffisance rénale terminale avec l’HTA.",
    CUEN, saisie=appariement(("Lésions glomérulaires minimes", "Enfant de 2-10 ans"), ("Extramembraneuse", "Adulte après 50 ans"), ("Hyalinose segmentaire et focale", "Variants APOL1"), ("Néphropathie à IgA", "La plus fréquente de l’adulte"))))

# --- couverture 2026-12 (vague 23) ---
C(Carte("nglo-p-gnr1", "261-15", "prises-en-charge", "GNRP : gravité", "multiple", 3,
    "Glomérulonéphrite rapidement progressive : facteurs de gravité ?",
    ["Insuffisance rénale oligoanurique", "Hémorragie intra-alvéolaire", "Croissants cellulaires nombreux"],
    ["Rein", "Urgence"],
    "Gravité",
    "La GNRP est une urgence diagnostique et thérapeutique ; gravité = vitesse de dégradation du DFG, insuffisance rénale sévère oligoanurique, hyperkaliémie, OAP, hémorragie intra-alvéolaire avec détresse respiratoire, atteinte multisystémique de la vascularite, proportion élevée de croissants cellulaires.",
    CUEN, saisie=multiple("+Insuffisance rénale oligoanurique", "+Hémorragie intra-alvéolaire", "+Croissants cellulaires nombreux", "Hématurie microscopique isolée", "Protéinurie inférieure à 0,3 g/j")))
C(Carte("nglo-p-gnr2", "261-15", "prises-en-charge", "GNRP : urgence", "unique", 3,
    "GNRP suspectée : examen à réaliser en urgence ?",
    ["Ponction-biopsie rénale"],
    ["Rein", "Histologie"],
    "Diagnostic",
    "La GNRP est une urgence diagnostique : ponction-biopsie rénale rapide (croissants), ANCA, anti-MBG, complément, pour débuter le traitement sans retard.",
    KDIGO, saisie=unique("+Ponction-biopsie rénale", "Scintigraphie rénale", "Urographie intraveineuse", "Échographie à 3 mois")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("nglo-n2-gnrp1", "261-14", "prises-en-charge", "Glomérulonéphrite rapidement progressive", "truefalse", 4,
    "Glomérulonéphrite rapidement progressive : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Glomérule", "Urgence"],
    "GNRP",
    "Insuffisance rénale rapidement progressive (jours-semaines) avec hématurie et protéinurie, souvent sans HTA sévère ni syndrome néphrotique. Syndrome pneumo-rénal avec hémorragie alvéolaire : vascularite à ANCA ou anti-MBG. Biopsie rénale en urgence, sans attendre les résultats immunologiques si possible.",
    CUEN, saisie=vrai_faux("V Biopsie rénale en urgence | Biopsie après 3 mois d’évolution", "V Hémorragie alvéolaire possible | Hémorragie alvéolaire : élimine le diagnostic", "V HTA sévère souvent absente | HTA maligne indispensable")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("nglo-q2-lgm1", "261-08", "maladies", "Lésions glomérulaires minimes", "truefalse", 3,
    "Syndrome néphrotique à lésions glomérulaires minimes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Glomérule", "Enfant"],
    "LGM",
    "Enfant (ou adulte jeune) : syndrome néphrotique pur, début brutal, œdèmes et prise de poids, protéinurie sélective, pas d’hématurie, pas d’HTA, pas d’insuffisance rénale organique. Chez l’enfant typique, la corticothérapie est débutée sans biopsie ; la corticosensibilité confirme.",
    CUEN, saisie=vrai_faux("V Corticothérapie sans biopsie chez l’enfant | Biopsie avant corticoïdes chez l’enfant", "V Protéinurie sélective | Protéinurie non sélective", "V Pas d’hématurie | Hématurie macroscopique typique")))
C(Carte("nglo-q2-dia1", "261-01", "biologie", "Diagnostic d’une glomérulopathie", "multiple", 3,
    "Éléments évoquant une néphropathie glomérulaire ?",
    ["Protéinurie faite d’albumine", "Hématurie avec hématies déformées", "Cylindres hématiques", "HTA"],
    ["Glomérule", "Urine"],
    "Orientation",
    "Une néphropathie glomérulaire s’évoque devant une protéinurie (rapport protéinurie/créatininurie) faite majoritairement d’albumine (électrophorèse des protéines urinaires), une hématurie (hématies déformées, cylindres), une HTA, des œdèmes, une insuffisance rénale. Le diagnostic est histologique (biopsie), sauf syndrome néphrotique à LGM typique de l’enfant corticosensible.",
    CUEN, saisie=multiple("+Protéinurie faite d’albumine", "+Hématurie avec hématies déformées", "+Cylindres hématiques", "+HTA", "Protéinurie de chaînes légères", "Leucocyturie à pyocytes")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("nglo-x2-gna1", "261-17", "biologie", "Glomérulonéphrite aiguë post-infectieuse", "multiple", 2,
    "GNA post-infectieuse : arguments paracliniques ?",
    ["C3 abaissé transitoirement", "ASLO élevés", "Hématurie"],
    ["Rein", "Streptocoque"],
    "Complément",
    "GNA post-infectieuse : syndrome néphritique aigu 10-15 jours après une infection (streptocoque, prélèvement de gorge, ASLO), baisse transitoire du C3 par activation de la voie alterne, normalisation en 6-8 semaines. Biopsie rénale seulement si présentation atypique : hypocomplémentémie prolongée, insuffisance rénale persistante.",
    CUEN, saisie=multiple("+C3 abaissé transitoirement", "+ASLO élevés", "+Hématurie", "Hypocomplémentémie prolongée au-delà de 3 mois", "ANCA positifs")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("nglo-a3-gnrp1", "261-15", "prises-en-charge", "GNRP : urgence diagnostique", "unique", 2,
    "GNRP suspectée : pourquoi la biopsie rénale est-elle urgente ?",
    ["Débuter le traitement sans retard"],
    ["Glomérule", "Créatinine"],
    "Urgence",
    "La GNRP est une urgence diagnostique et thérapeutique : gravité = vitesse de dégradation du DFG, complications de l’IRA (hyperkaliémie, OAP), nécessité de dialyse, atteinte multisystémique de la vascularite (hémorragie intra-alvéolaire) ; ponction-biopsie rénale en urgence pour débuter le traitement sans retard.",
    CUEN, saisie=unique("+Débuter le traitement sans retard", "Mesurer la protéinurie des 24 h", "Éliminer une lithiase urinaire", "Rechercher une sténose artérielle")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("nglo-c3-pr3", "261-14", "signes", "GNRP : syndrome pneumo-rénal", "multiple", 3,
    "Syndrome pneumo-rénal : causes ?",
    ["Vascularite à ANCA", "Maladie de Goodpasture", "Lupus systémique"],
    ["Poumon", "Rein"],
    "Causes",
    "GNRP : insuffisance rénale rapidement progressive avec hématurie, protéinurie, souvent sans HTA sévère ni syndrome néphrotique ; signes extrarénaux évoquant une vascularite à ANCA (purpura, sinusite, mononévrite) ; syndrome pneumo-rénal avec hémorragie alvéolaire : vascularite à ANCA ou maladie de Goodpasture ; ANCA et anti-MBG en urgence, biopsie rénale et traitement sans attendre les résultats immunologiques si possible.",
    CUEN, saisie=multiple("+Vascularite à ANCA", "+Maladie de Goodpasture", "+Lupus systémique", "Syndrome néphrotique pur", "Polykystose rénale")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("nglo-d3-gna1", "261-17", "biologie", "GNA post-infectieuse", "multiple", 2,
    "GNA post-streptococcique : arguments paracliniques ?",
    ["C3 abaissé", "ASLO élevées", "Hématurie avec cylindres hématiques"],
    ["Glomérule", "Infection"],
    "Arguments",
    "GNA post-infectieuse : syndrome néphritique aigu (hématurie, protéinurie, HTA, œdèmes, insuffisance rénale) 10 à 15 jours après une infection streptococcique ; arguments : baisse transitoire du C3 (normalisation en 8 semaines, sinon évoquer une glomérulonéphrite membranoproliférative), ASLO élevées, biopsie (prolifération endocapillaire, humps).",
    CUEN, saisie=multiple("+C3 abaissé", "+ASLO élevées", "+Hématurie avec cylindres hématiques", "Hypocomplémentement persistant au-delà de 8 semaines", "ANCA positifs")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("nglo-e3-iga1", "261-04", "etiologies", "Néphropathie à IgA : causes secondaires", "multiple", 3,
    "Néphropathie à IgA secondaire : affections associées ?",
    ["Cirrhose", "Maladie cœliaque", "Spondyloarthrite"],
    ["Glomérule", "IgA"],
    "Causes",
    "Étiologies des glomérulopathies : néphropathie à IgA (primitive, ou secondaire : cirrhose, MICI, maladie cœliaque, purpura rhumatoïde/vascularite à IgA, spondyloarthrite, VIH) ; GEM (anti-PLA2R primitive ; secondaire : cancer solide, lupus, hépatite B, médicaments) ; LGM (médicaments, lymphome de Hodgkin).",
    CUEN, saisie=multiple("+Cirrhose", "+Maladie cœliaque", "+Spondyloarthrite", "Amylose AL", "Diabète de type 2")))
C(Carte("nglo-e3-ttt1", "261-18", "prises-en-charge", "Glomérulopathie : objectif de protéinurie", "unique", 3,
    "Glomérulopathie chronique : objectif de protéinurie sous traitement ?",
    ["Inférieure à 0,5 g/j"],
    ["Glomérule", "Néphroprotection"],
    "Objectif",
    "Traitement non spécifique de toute glomérulopathie protéinurique : IEC ou ARA2 (néphroprotection), objectif tensionnel < 130/80 mmHg, protéinurie < 0,5 g/j, restriction sodée, apports protidiques modérés, statine, iSGLT2 ; traitement spécifique selon la cause (immunosuppresseurs : GEM, LES, vascularites).",
    KDIGO, saisie=unique("+Inférieure à 0,5 g/j", "Inférieure à 3 g/j", "Supérieure à 1 g/j sous IEC à dose maximale", "Inférieure à 10 g/j")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("nglo-h3-gnrp1", "261-15", "prises-en-charge", "GNRP : gravité", "multiple", 2,
    "GNRP : éléments de gravité ?",
    ["Vitesse de dégradation du DFG", "Nécessité de dialyse", "Atteinte multisystémique de la vascularite"],
    ["Rein", "Urgence"],
    "Gravité",
    "La GNRP est une urgence diagnostique et thérapeutique ; gravité = vitesse de dégradation du DFG, insuffisance rénale sévère oligoanurique, complications de l’IRA (hyperkaliémie, OAP), nécessité de dialyse, atteinte multisystémique de la vascularite (hémorragie intra-alvéolaire) ; pronostic rénal lié au délai de traitement (corticoïdes, immunosuppresseurs, échanges plasmatiques).",
    CUEN, saisie=multiple("+Vitesse de dégradation du DFG", "+Nécessité de dialyse", "+Atteinte multisystémique de la vascularite", "Protéinurie isolée modérée", "Œdèmes discrets")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("nglo-i3-gnrp1", "261-14", "maladies", "GNRP : suspicion", "multiple", 3,
    "Glomérulonéphrite rapidement progressive : éléments de suspicion ?",
    ["Créatinine qui s’aggrave en quelques jours", "Hémorragie alvéolaire associée", "Anticorps anti-membrane basale en urgence"],
    ["Rein", "Néphrologie"],
    "GNRP",
    "GNRP : insuffisance rénale aiguë s’aggravant en quelques jours à semaines, hématurie, protéinurie, souvent sans HTA sévère ni syndrome néphrotique ; contexte : syndrome pneumo-rénal avec hémorragie alvéolaire, purpura, arthralgies, AEG ; bilan urgent (ANCA, anticorps anti-membrane basale glomérulaire, complément) et biopsie rénale ; traitement sans attendre les résultats immunologiques si possible.",
    CUEN, saisie=multiple("+Créatinine qui s’aggrave en quelques jours", "+Hémorragie alvéolaire associée", "+Anticorps anti-membrane basale en urgence", "HTA maligne de règle", "Fonction rénale stable sur un an")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("nglo-j3-eti1", "261-04", "etiologies", "Glomérulopathies : causes", "match", 3,
    "Associer chaque glomérulopathie à sa cause ou son contexte",
    ["Appariement"],
    ["Rein", "Protéinurie"],
    "Étiologies",
    "Glomérulonéphrite extramembraneuse primitive avec anticorps anti-PLA2R dans ≈ 70-80 %, secondaires à rechercher surtout après 50 ans (cancer), lupus, hépatite B ; lésions glomérulaires minimes de l’enfant (parfois AINS, lymphome de Hodgkin) ; néphropathie à IgA (parfois maladies inflammatoires intestinales, cirrhose) ; amylose AA (infections chroniques).",
    CUEN, saisie=appariement(("Glomérulonéphrite extramembraneuse primitive", "Anticorps anti-PLA2R"), ("Syndrome néphrotique pur de l’enfant", "Lésions glomérulaires minimes"), ("Hématurie macroscopique après une angine", "Néphropathie à IgA"), ("Infection chronique", "Amylose AA"))))
C(Carte("nglo-j3-trt1", "261-18", "prises-en-charge", "Glomérulopathies : néphroprotection", "truefalse", 2,
    "Traitement néphroprotecteur d’une glomérulopathie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Protéinurie"],
    "Néphroprotection",
    "Traitement néphroprotecteur commun de toute glomérulopathie protéinurique : bloqueur du système rénine-angiotensine à dose maximale tolérée, objectif PA < 130/80 voire systolique < 120 mmHg et protéinurie < 0,5 g/j, régime peu salé, iSGLT2 ; anticoagulation préventive si syndrome néphrotique avec albuminémie très basse ; traitement spécifique selon la cause.",
    KDIGO, saisie=vrai_faux("V IEC ou ARA2 à dose maximale tolérée | IEC ou ARA2 à faible dose seulement", "V Objectif de protéinurie < 0,5 g/j | Objectif de protéinurie < 5 g/j", "F Anticoagulation exclue dans le néphrotique | Anticoagulation discutée si albumine très basse")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("nglo-k3-gna1", "261-17", "biologie", "GNA post-infectieuse", "truefalse", 3,
    "Glomérulonéphrite aiguë post-infectieuse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Infection"],
    "C3",
    "Syndrome néphritique aigu 10-15 jours après une infection (streptocoque) ; baisse transitoire du C3 par activation de la voie alterne, qui se normalise en ≈ 8 semaines ; biopsie rénale seulement si présentation atypique ; une hypocomplémentémie persistante doit faire évoquer une glomérulonéphrite membranoproliférative et justifie une biopsie rénale, de même qu’une insuffisance rénale persistante.",
    CUEN, saisie=vrai_faux("V C3 bas transitoire | C3 élevé transitoire", "V Normalisation du C3 en ≈ 8 semaines | Normalisation du C3 en 2 jours", "F C3 bas persistant : forme typique | C3 bas persistant : biopsie")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("nglo-n3-grav1", "261-15", "complications", "GNRP : gravité", "multiple", 2,
    "Glomérulonéphrite rapidement progressive : éléments de gravité ?",
    ["Oligoanurie", "Hémorragie intra-alvéolaire", "Hyperkaliémie menaçante", "Surcharge réfractaire"],
    ["Rein", "Urgence"],
    "Gravité",
    "La GNRP est une urgence diagnostique et thérapeutique (pronostic rénal lié au délai de traitement) : gravité si insuffisance rénale sévère oligoanurique, complications de l’IRA (hyperkaliémie, acidose sévère, surcharge réfractaires : dialyse), hémorragie intra-alvéolaire (syndrome pneumo-rénal), atteinte extrarénale de vascularite ; biopsie rénale urgente, corticoïdes, immunosuppresseurs, échanges plasmatiques selon la cause.",
    CUEN, saisie=multiple("+Oligoanurie", "+Hémorragie intra-alvéolaire", "+Hyperkaliémie menaçante", "+Surcharge réfractaire", "Hématurie microscopique isolée", "Œdèmes discrets des chevilles")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("nglo-o3-urg1", "261-15", "prises-en-charge", "GNRP : conduite urgente", "order", 2,
    "Suspicion de GNRP : remettre la prise en charge dans l’ordre",
    ["Ordre"],
    ["Rein", "Biopsie"],
    "Urgence",
    "La GNRP est une urgence diagnostique et thérapeutique : hospitalisation en néphrologie, bilan immunologique en urgence (ANCA, anti-MBG, complément, AAN), biopsie rénale en urgence, puis traitement d’induction (corticoïdes, cyclophosphamide ou rituximab, échanges plasmatiques selon la cause) ; dialyse si complications de l’IRA ; pronostic rénal lié au délai de traitement.",
    CUEN, saisie=ordre("Hospitalisation en néphrologie", "ANCA et anti-MBG en urgence", "Biopsie rénale", "Traitement d’induction")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-261-01", "261-01", "etiologies", "Néphropathie à IgA", "unique", 5,
    "Hématurie macroscopique deux jours après une angine : quelle glomérulopathie ?",
    ["Maladie de Berger"],
    ["Homme jeune", "Dépôts mésangiaux d’IgA"],
    "Étiologie",
    "Dans la forme post-streptococcique, le délai est de 2 à 3 semaines.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Maladie de Berger", "Glomérulonéphrite post-streptococcique", "Extramembraneuse", "Amylose")))
C(Carte("v70-261-02", "261-02", "biologie", "Syndrome néphritique", "unique", 6,
    "Glomérulonéphrite aiguë post-infectieuse : quelle fraction du complément est basse ?",
    ["C3"],
    ["Retour à la normale en 8 semaines", "ASLO"],
    "Biologie",
    "Une C3 basse persistante fait biopsier.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+C3", "C1q seul", "C9", "C4 seul")))
C(Carte("v70-261-03", "261-08", "medicaments", "Syndrome néphrotique de l’enfant", "unique", 6,
    "Néphrose de l’enfant : durée d’essai des corticoïdes avant de parler de corticorésistance ?",
    ["4 semaines"],
    ["60 mg/m² par jour", "Bolus ensuite"],
    "Délai",
    "Biopsie si absence de réponse ; 90 % répondent.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+4 semaines", "3 jours", "10 jours", "1 an")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-261-04", "261-01", "biologie", "Néphropathies glomérulaires", "unique", 7,
    "Sédiment urinaire glomérulaire : quelles hématies ?",
    ["Déformées"],
    ["Acanthocytes", "Passage de la membrane basale"],
    "Biologie",
    "Origine urologique : normales.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Déformées", "Falciformes", "Normales", "Nucléées")))
C(Carte("v70-261-05", "261-01", "biologie", "Néphropathies glomérulaires", "unique", 7,
    "Glomérulopathie : que recherche-t-on avec le C3 ?",
    ["Consommation du complément"],
    ["Lupus, post-infectieuse", "Avec C4 et CH50"],
    "Biologie",
    "Normal dans la maladie de Berger.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Consommation du complément", "Inflammation aiguë", "Fuite de protéines", "Hémolyse")))
C(Carte("v70-261-06", "261-08", "signes", "Syndrome néphrotique", "unique", 7,
    "Syndrome néphrotique de l’enfant : où apparaît le premier œdème ?",
    ["Paupières au réveil"],
    ["Garçon de 4 ans", "Prise de poids"],
    "Sémiologie",
    "Puis ascite, bourses.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Paupières au réveil", "Mollets le soir", "Avant-bras", "Cou")))
C(Carte("v70-261-07", "261-14", "signes", "Glomérulonéphrites", "unique", 7,
    "Glomérulonéphrite rapidement progressive : quelle lésion à la biopsie ?",
    ["Croissants"],
    ["Prolifération extracapillaire", "Plus de la moitié des glomérules"],
    "Sémiologie",
    "Urgence thérapeutique.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Croissants", "Nodules de Kimmelstiel", "Dépôts amyloïdes", "Fibrose interstitielle seule")))
C(Carte("v70-261-08", "261-14", "medicaments", "Glomérulonéphrites", "unique", 7,
    "Syndrome de Goodpasture : quel traitement ôte les anticorps circulants ?",
    ["Échanges plasmatiques"],
    ["Avec corticoïdes et cyclophosphamide", "Hémorragie alvéolaire"],
    "Biologie",
    "Le plus tôt possible.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Échanges plasmatiques", "Hémodialyse", "Saignée", "Dialyse péritonéale")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-261-09", "261-05", "sante-publique", "Biopsie rénale", "unique", 7,
    "Après une biopsie rénale : quelle complication surveiller le plus ?",
    ["Hématome, hématurie"],
    ["Repos au lit 24 h", "Fistule artérioveineuse"],
    "Santé publique",
    "Hémostase vérifiée avant.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Hématome, hématurie", "Infection urinaire", "Pneumopathie", "Colique néphrétique")))
C(Carte("v70-261-10", "261-09", "sante-publique", "Syndrome néphrotique", "unique", 7,
    "SNLGM de l’enfant : quelle proportion est corticosensible ?",
    ["≈ 90 %"],
    ["Rechutes fréquentes", "Rémission en 4 semaines"],
    "Santé publique",
    "Adulte : ≈ 80 %, plus lent.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+≈ 90 %", "≈ 10 %", "≈ 30 %", "≈ 1 %")))
C(Carte("v70-261-11", "261-12", "etiologies", "Glomérulonéphrites", "unique", 7,
    "Surdité, hématurie familiale, fils plus atteints que les filles : quelle maladie ?",
    ["Syndrome d’Alport"],
    ["Lié à l’X", "Collagène IV"],
    "Étiologie",
    "Lenticône antérieur.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Syndrome d’Alport", "Maladie de Berger", "Polykystose", "Goodpasture")))
C(Carte("v70-261-12", "261-16", "complications", "Glomérulonéphrite post-infectieuse", "unique", 7,
    "GNA de l’enfant : quel traitement de fond des œdèmes ?",
    ["Furosémide et restriction sodée"],
    ["Guérison spontanée habituelle", "HTA par rétention"],
    "Complication",
    "Biopsie si évolution atypique.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Furosémide et restriction sodée", "Corticoïdes", "Cyclophosphamide", "Albumine")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-261-13", "261-03", "sante-publique", "Glomérulonéphrites", "unique", 7,
    "Glomérulopathie primitive la plus fréquente au monde : laquelle ?",
    ["Néphropathie à IgA"],
    ["Asie surtout", "Hématurie après une angine"],
    "Santé publique",
    "Extramembraneuse : néphrotique de l’adulte.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Néphropathie à IgA", "Lésions minimes", "Extramembraneuse", "Membranoproliférative")))
C(Carte("v70-261-14", "261-13", "sante-publique", "Néphropathie à IgA", "unique", 7,
    "Maladie de Berger : quelle part arrive à l’insuffisance rénale terminale en 20 ans ?",
    ["≈ 25 %"],
    ["Protéinurie > 1 g/j : péjoratif", "Bloquer le SRA"],
    "Santé publique",
    "Première glomérulopathie primitive.",
    ("KDIGO 2021 · Clinical Practice Guideline for the Management of Glomerular Diseases. Kidney Int 2021;100:S1-276", "https://doi.org/10.1016/j.kint.2021.05.021"), saisie=unique("+≈ 25 %", "≈ 1 %", "≈ 80 %", "≈ 60 %")))
C(Carte("v71-261-01", "261-03", "sante-publique", "Néphropathie à IgA", "unique", 7,
    "Néphropathie à IgA : quelle région du monde est la plus touchée ?",
    ["Asie de l’Est"],
    ["Gradient géographique", "Hématurie"],
    "Région",
    "Le Japon et la Chine ont les fréquences les plus fortes, l’Afrique subsaharienne les plus basses.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Asie de l’Est", "Afrique centrale", "Amérique du Sud", "Europe du Nord")))
C(Carte("v71-261-02", "261-03", "sante-publique", "Maladie de Berger", "unique", 4,
    "Quel est l’autre nom de la maladie de Berger ?",
    ["Néphropathie à IgA"],
    ["Hématurie avec l’angine", "La plus fréquente"],
    "Nom",
    "Une insuffisance rénale terminale survient chez un patient sur trois environ.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Néphropathie à IgA", "Glomérulonéphrite extramembraneuse", "Lésions glomérulaires minimes", "Néphropathie lupique")))
C(Carte("v71-261-03", "261-03", "sante-publique", "Où est l’IgA", "unique", 7,
    "Dans quelle région du monde la maladie de Berger est-elle la plus fréquente ?",
    ["Asie de l’Est"],
    ["Japon, dépistage urinaire", "IgA"],
    "Région",
    "Elle est rare en Afrique.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Asie de l’Est", "Afrique centrale", "Amérique du Sud", "Europe du Nord")))
C(Carte("v71-261-04", "261-14", "biologie", "Bilan de la GNRP", "unique", 5,
    "Quels anticorps dose-t-on en urgence devant une GNRP ?",
    ["ANCA et anti-MBG"],
    ["Complément aussi", "Résultat le jour même"],
    "Anticorps",
    "Anticorps antinucléaires et complément complètent le bilan.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+ANCA et anti-MBG", "Anti-TPO et TRAK", "Anti-CCP et facteur rhumatoïde", "Anti-HBs et anti-HBc")))
C(Carte("v71-261-05", "261-14", "imagerie", "Croissant du glomérule", "unique", 5,
    "Quelle lésion glomérulaire définit une GNRP ?",
    ["Croissants extracapillaires"],
    ["Plus de la moitié des glomérules", "Biopsie"],
    "Lésion",
    "Cellulaires, ils peuvent guérir ; fibreux, ils sont définitifs.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Croissants extracapillaires", "Dépôts amyloïdes", "Nodules diabétiques", "Fibrose de l’interstitium")))
C(Carte("v71-261-06", "261-14", "medicaments", "Laver le plasma", "unique", 6,
    "Quel traitement retire les anti-MBG du sang ?",
    ["Échanges plasmatiques"],
    ["Goodpasture", "Corticoïdes et cyclophosphamide"],
    "Traitement",
    "On les poursuit jusqu’à disparition des anticorps.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Échanges plasmatiques", "Perfusion d’albumine", "Colchicine", "Héparine")))
C(Carte("v71-261-07", "261-15", "complications", "Le potassium d’abord", "unique", 2,
    "Rein détruit en trois semaines, ECG à ondes T pointues : pourquoi dialyser ?",
    ["Hyperkaliémie menaçante"],
    ["Gluconate de calcium", "ECG"],
    "Motif",
    "Le gluconate de calcium protège le cœur en attendant.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Hyperkaliémie menaçante", "Hyponatrémie modérée", "Anémie chronique", "Protéinurie abondante")))
C(Carte("v71-261-08", "261-15", "seuils", "Chaque jour compte", "unique", 2,
    "Croissants à la biopsie : de quoi dépend surtout la récupération du rein ?",
    ["Délai de traitement"],
    ["Créatinine de départ", "Dialyse initiale"],
    "Déterminant",
    "Une créatinine initiale haute annonce un moins bon résultat.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Délai de traitement", "Sexe du patient", "Groupe sanguin", "Taille des reins à droite")))
C(Carte("v71-261-09", "261-15", "biologie", "Compter les croissants", "unique", 2,
    "Rein qui se bouche en trois semaines, cylindres hématiques : quel geste diagnostique ?",
    ["Ponction-biopsie rénale"],
    ["ANCA et anti-MBG en parallèle", "Croissants"],
    "Geste",
    "Les corticoïdes peuvent débuter avant le résultat.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Ponction-biopsie rénale", "Artériographie rénale sélective", "Urographie", "Cystoscopie")))
C(Carte("v71-261-10", "261-15", "prises-en-charge", "Pourquoi se presser ?", "unique", 2,
    "Biopsie d’un rein à croissants un dimanche : qu’est-ce que cela permet ?",
    ["Débuter le traitement sans retard"],
    ["Bolus de corticoïdes", "Néphrons sauvés"],
    "Intérêt",
    "Les bolus peuvent précéder le résultat.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Débuter le traitement sans retard", "Éviter toute dialyse", "Donner un pronostic aux assurances", "Remplacer les anticorps")))
C(Carte("v71-261-11", "261-16", "medicaments", "Vider le petit bouffi", "unique", 3,
    "Écolier hypertendu et gonflé après un impétigo : quel traitement symptomatique ?",
    ["Furosémide et restriction sodée"],
    ["Guérison spontanée", "Nicardipine si besoin"],
    "Traitement",
    "La guérison est spontanée dans la grande majorité des cas.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Furosémide et restriction sodée", "Corticoïdes et albumine", "Aspirine et potassium", "Cyclophosphamide et plasmaphérèse")))
C(Carte("v71-261-12", "261-04", "etiologies", "Anti-PLA2R absents", "unique", 2,
    "Quelle cause secondaire de GEM le scanner cherche-t-il chez un fumeur ?",
    ["Cancer solide"],
    ["Poumon, côlon, sein", "Peut précéder la néphropathie"],
    "Cause",
    "Poumon, tube digestif et prostate sont en tête.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Cancer solide", "Lymphome cutané", "Diabète latent", "Amylose familiale")))
C(Carte("v71-261-13", "261-01", "imagerie", "Une aiguille dans le rein", "unique", 1,
    "Quel examen classe un lupus rénal de I à VI ?",
    ["Ponction-biopsie rénale"],
    ["Dix glomérules au moins", "Hémostase vérifiée"],
    "Examen",
    "On vérifie tension et hémostase avant le geste.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Ponction-biopsie rénale", "Échographie rénale avec Doppler", "Uroscanner", "Scintigraphie au DMSA")))
C(Carte("v71-261-14", "261-01", "maladies", "Du sang avec le rhume", "unique", 1,
    "Dépôts mésangiaux d’IgA : quelle glomérulopathie ?",
    ["Maladie de Berger"],
    ["Infection ORL concomitante", "Homme jeune"],
    "Maladie",
    "Elle évolue vers l’insuffisance rénale chez un quart des patients environ.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Maladie de Berger", "Glomérulonéphrite post-infectieuse", "Amylose", "Maladie de Goodpasture")))
C(Carte("v71-261-15", "261-01", "prises-en-charge", "Traiter sans piquer", "unique", 1,
    "Syndrome néphrotique avant 10 ans sans HTA ni hématurie : de quelle situation s’agit-il ?",
    ["SNLGM corticosensible de l’enfant"],
    ["Prednisone d’abord", "Pas de prélèvement initial"],
    "Situation",
    "La réponse aux corticoïdes confirme le diagnostic.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+SNLGM corticosensible de l’enfant", "Glomérulonéphrite extracapillaire", "Amylose secondaire", "Lupus")))
C(Carte("v71-261-16", "261-08", "signes", "Pure ou impure", "unique", 2,
    "Néphrose pure de l’enfant : que trouve-t-on comme sang urinaire et pression haute ?",
    ["Absentes le plus souvent"],
    ["Sinon, biopsie", "Créatinine normale"],
    "Présence",
    "Leur présence fait parler de forme impure.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Absentes le plus souvent", "Constantes et marquées", "Sévères au réveil", "Présentes ensemble")))
C(Carte("v71-261-17", "261-08", "medicaments", "Un mois avant de conclure", "unique", 2,
    "Prednisone à 60 mg/m² : quand déclarer la néphrose corticorésistante ?",
    ["4 semaines"],
    ["Trois bolus ensuite", "Biopsie rénale"],
    "Délai",
    "Trois bolus de méthylprednisolone complètent le test.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+4 semaines", "3 jours", "1 an", "6 mois")))
C(Carte("v71-261-18", "261-08", "signes", "Des yeux bouffis", "unique", 1,
    "Fausse conjonctivite matinale : où l’œdème de la néphrose débute-t-il ?",
    ["Paupières au réveil"],
    ["Blanc, mou, indolore", "Pris pour une allergie"],
    "Siège",
    "On le confond souvent avec une allergie.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Paupières au réveil", "Mains le soir", "Lèvres après le repas", "Cou")))
C(Carte("v71-261-19", "261-17", "biologie", "Il doit remonter", "unique", 2,
    "Enfant bouffi, urines brunes après une angine : quel profil du complément attendre ?",
    ["C3 bas, normalisé avant 8 semaines"],
    ["Voie alterne", "Contrôle programmé"],
    "Profil",
    "Un contrôle à deux mois vérifie son retour à la norme.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+C3 bas, normalisé avant 8 semaines", "C3 bas pendant toute la vie, C4 effondré", "C4 bas isolé", "Complément élevé")))
C(Carte("v71-261-20", "261-17", "maladies", "Un complément qui reste effondré", "unique", 3,
    "Néphrite « post-angine » dont le complément ne remonte pas à trois mois : que suspecter ?",
    ["Glomérulonéphrite membranoproliférative"],
    ["Biopsie indiquée", "Double contour"],
    "Diagnostic",
    "La biopsie montre des doubles contours.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Glomérulonéphrite membranoproliférative", "Néphrose lipoïdique", "Néphropathie diabétique", "Syndrome d’Alport")))
C(Carte("v71-261-21", "261-04", "biologie", "Un marqueur qui suit la maladie", "unique", 2,
    "Glomérulonéphrite extramembraneuse : quel anticorps suit-on pour juger la réponse ?",
    ["Anti-PLA2R"],
    ["Forme primitive", "Cible podocytaire"],
    "Anticorps",
    "Son taux baisse avant la protéinurie.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Anti-PLA2R", "Anti-MBG", "ANCA anti-MPO", "Anti-C1q")))
C(Carte("v71-261-22", "261-02", "signes", "Quatre signes, un syndrome", "unique", 2,
    "Glomérulonéphrite aiguë de l’enfant : quel tableau clinique réalise-t-elle ?",
    ["Œdèmes, HTA, hématurie, oligurie"],
    ["Début brutal", "Urines bouillon sale"],
    "Tableau",
    "Les urines ont l’aspect de bouillon sale.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Œdèmes, HTA, hématurie, oligurie", "Polyurie, soif, amaigrissement, asthénie", "Fièvre, dysurie, frissons, lombalgie", "Pâleur, purpura, ictère, fièvre")))
C(Carte("v71-261-23", "261-02", "biologie", "Un complément qui s’effondre", "unique", 2,
    "Hématurie quinze jours après une angine : quelle fraction du complément est abaissée ?",
    ["C3"],
    ["Retour à la normale en huit semaines", "Voie alterne"],
    "Fraction",
    "Elle se normalise en huit semaines.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+C3", "C1 inhibiteur", "C5a", "C9")))
C(Carte("v71-261-24", "261-14", "complications", "Le poumon saigne aussi", "unique", 2,
    "Glomérulonéphrite rapidement progressive : quelle atteinte pulmonaire redouter ?",
    ["Une hémorragie alvéolaire"],
    ["Anémie brutale", "Hémoptysie"],
    "Atteinte",
    "C’est le syndrome pneumo-rénal.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Une hémorragie alvéolaire", "Un emphysème", "Un cancer bronchique", "Une bronchite chronique")))
C(Carte("v71-261-25", "261-14", "etiologies", "Des anticorps contre la membrane", "unique", 3,
    "Syndrome pneumo-rénal, dépôts linéaires d’IgG : quelle cause ?",
    ["La maladie de Goodpasture"],
    ["Anti-membrane basale", "Fumeur jeune"],
    "Cause",
    "Les échanges plasmatiques font partie du traitement.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+La maladie de Goodpasture", "La vascularite à ANCA", "Le lupus systémique", "La cryoglobulinémie")))
C(Carte("v71-261-26", "261-14", "biologie", "Deux chiffres à trois semaines", "unique", 2,
    "Glomérulonéphrite rapidement progressive : quelle pente biologique ?",
    ["Créatininémie doublant en quelques semaines"],
    ["Hématurie", "Cylindres"],
    "Évolution",
    "La biopsie rénale est alors urgente.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Créatininémie doublant en quelques semaines", "Créatininémie stable depuis des années", "Urée basse et isolée", "Kaliémie basse et fluctuante")))
C(Carte("v71-261-27", "261-11", "biologie", "Un anticorps contre le podocyte", "unique", 4,
    "GEM : dans quelle proportion des formes primitives les anti-PLA2R sont-ils trouvés ?",
    ["70 % des formes primitives"],
    ["Cible podocytaire", "Taux suivi"],
    "Proportion",
    "Leur absence fait chercher un cancer, un lupus ou un médicament.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+70 % des formes primitives", "10 % des formes primitives", "100 % des formes primitives", "30 % des formes primitives")))
C(Carte("v71-261-28", "261-01", "mecanismes", "Une protéine qui disparaît", "unique", 7,
    "GN aiguë post-infectieuse : que traduit un C3 bas ?",
    ["Consommation du complément"],
    ["Voie alterne", "Retour en huit semaines"],
    "Mécanisme",
    "Un C3 qui reste bas conduit à la biopsie.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Consommation du complément", "Défaut de synthèse hépatique", "Fuite urinaire isolée", "Dilution plasmatique")))
C(Carte("v71-261-29", "261-09", "sante-publique", "Une chance sur combien ?", "unique", 7,
    "Prednisone chez un néphrotique de 4 ans : quelle probabilité de rémission ?",
    ["≈ 90 %"],
    ["Quatre semaines", "Lésions minimes"],
    "Probabilité",
    "C’est pourquoi la biopsie n’est pas faite d’emblée.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+≈ 90 %", "≈ 10 %", "≈ 30 %", "≈ 50 %")))
C(Carte("v71-261-30", "261-12", "maladies", "Le collagène IV", "unique", 7,
    "Collagène IV muté, lenticône antérieur : quelle maladie ?",
    ["Syndrome d’Alport"],
    ["Lié à l’X le plus souvent", "Audiogramme"],
    "Maladie",
    "Un bloqueur du système rénine ralentit l’évolution.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Syndrome d’Alport", "Maladie de Fabry", "Cystinose", "Syndrome de Bartter")))
C(Carte("v71-261-31", "261-05", "complications", "Au lit vingt-quatre heures", "unique", 7,
    "Biopsie rénale percutanée : quelle surveillance des urines dans les heures suivantes ?",
    ["Une hématurie"],
    ["Repos allongé", "Tension et hémoglobine"],
    "Signe",
    "Un hématome périrénal peut faire chuter la tension.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Néphrologie, item 261 Néphropathies glomérulaires", "https://cuen.fr"), saisie=unique("+Une hématurie", "Une protéinurie", "Une glycosurie", "Une pyurie")))
