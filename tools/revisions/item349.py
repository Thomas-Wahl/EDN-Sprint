"""Item 349 · Infection aiguë des parties molles (abcès, panaris, phlegmon des gaines)."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

SOFCOT = ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr")
SPILF = ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr")
PILLY = ("CMIT · E. Pilly, ECN Pilly, morsures et infections cutanées", "https://www.infectiologie.com")

LOT = Lot(items=[349], theme={349: "derm"}, icone={349: "skin"}, etiquette={349: "Infections des parties molles"})
C = LOT.cartes.append

C(Carte("pmol-liste", "349-01", "maladies", "Infections des parties molles", "multi", 1,
    "Infections aiguës des parties molles ?",
    ["Abcès, panaris, phlegmon des gaines, dermohypodermite, furoncle"],
    ["Tissus superficiels", "Main"],
    "Parties molles",
    "Les infections des parties molles regroupent les infections de la peau et des tissus sous-cutanés : abcès cutanés, furoncles et anthrax, panaris, phlegmons des gaines et de la main, dermohypodermites bactériennes (érysipèle) et leurs formes nécrosantes, lymphangites, bursites septiques.",
    SPILF, saisie=multiple("+Abcès cutané", "+Panaris", "+Phlegmon des gaines", "+Dermohypodermite bactérienne", "Arthrose digitale", "Maladie de Dupuytren")))
C(Carte("pmol-def", "349-02", "maladies", "Abcès, panaris, phlegmon", "match", 1,
    "Associe chaque infection à sa définition.",
    ["Abcès : collection dans une cavité néoformée ; panaris : infection d’un doigt ; phlegmon : gaine des fléchisseurs"],
    ["Main", "Urgence chirurgicale"],
    "Définition",
    "Abcès : collection purulente dans une cavité néoformée. Panaris : infection aiguë des parties molles d’un doigt (pulpe, péri-unguéal ou tourniole, face dorsale), le plus souvent après une inoculation. Phlegmon des gaines : infection de la gaine synoviale d’un tendon fléchisseur, urgence chirurgicale. Phlegmon de la main : infection d’un espace celluleux de la main (commissure, espace thénarien).",
    SOFCOT, saisie=appariement(("Abcès", "Collection purulente dans une cavité néoformée"), ("Panaris", "Infection des parties molles d’un doigt"), ("Phlegmon des gaines", "Infection de la gaine d’un fléchisseur"), ("Phlegmon commissural", "Infection d’un espace celluleux de la main"))))
C(Carte("pmol-germe", "349-03", "germes", "Bactérie principale", "single", 1,
    "Bactérie la plus souvent responsable des abcès et panaris ?",
    ["Staphylococcus aureus"],
    ["Cocci à Gram positif", "Leucocidine de Panton-Valentine"],
    "Germe",
    "Staphylococcus aureus est le premier agent des abcès, furoncles et panaris, devant le streptocoque bêta-hémolytique (surtout dans les dermohypodermites). Les abcès récidivants, familiaux ou nécrotiques font évoquer une souche productrice de leucocidine de Panton-Valentine.",
    SPILF, saisie=unique("+Staphylococcus aureus", "Escherichia coli", "Pseudomonas aeruginosa", "Clostridium perfringens")))
C(Carte("pmol-morsures", "349-04", "germes", "Bactéries des morsures", "match", 2,
    "Associe chaque morsure à la bactérie caractéristique.",
    ["Chien, chat : Pasteurella ; humaine : Eikenella, anaérobies ; chien et asplénique : Capnocytophaga"],
    ["Amoxicilline-acide clavulanique", "Délai court"],
    "Morsure",
    "Morsure de chien ou de chat : Pasteurella multocida (inflammation très douloureuse en moins de 24 heures), staphylocoques, streptocoques, anaérobies ; Capnocytophaga canimorsus chez l’asplénique ou l’alcoolique (sepsis grave). Morsure humaine (ou coup de poing contre des dents) : streptocoques oraux, Eikenella corrodens, anaérobies. Traitement : lavage, parage, amoxicilline-acide clavulanique, prévention du tétanos et évaluation du risque rabique.",
    PILLY, saisie=appariement(("Morsure de chat avec inflammation en 12 heures", "Pasteurella multocida"), ("Morsure humaine", "Eikenella corrodens"), ("Morsure de chien chez un splénectomisé", "Capnocytophaga canimorsus"))))
C(Carte("pmol-morsure-ttt", "349-04", "prises-en-charge", "Prise en charge d’une morsure", "multi", 2,
    "Prise en charge d’une morsure de chien à la main ?",
    ["Lavage, parage, amoxicilline-acide clavulanique, tétanos, rage"],
    ["Pas de suture serrée", "Exploration chirurgicale"],
    "Morsure",
    "Lavage abondant à l’eau et au savon, antisepsie, parage, exploration chirurgicale des morsures profondes de la main, pas de fermeture primaire serrée (sauf visage), antibioprophylaxie par amoxicilline-acide clavulanique (5 jours) pour les morsures à risque (main, profondes, terrain), vérification de la vaccination antitétanique, évaluation du risque de rage (centre antirabique si animal suspect ou inconnu).",
    PILLY, saisie=multiple("+Lavage abondant", "+Amoxicilline-acide clavulanique", "+Vérification du tétanos", "+Évaluation du risque rabique", "Suture serrée immédiate", "Fluoroquinolone")))
C(Carte("pmol-inoculation", "349-05", "mecanismes", "Mode d’inoculation", "multi", 1,
    "Modes d’inoculation d’un panaris ?",
    ["Piqûre, plaie, écharde, morsure, manucure"],
    ["Souvent passé inaperçu", "Direct"],
    "Inoculation",
    "L’inoculation est directe dans la grande majorité des cas : piqûre (épine, aiguille, hameçon), plaie, écharde, morsure, manucure ou arrachage de petites peaux, ongle incarné. Elle passe souvent inaperçue. La diffusion par contiguïté ou par voie hématogène est rare.",
    SOFCOT, saisie=multiple("+Piqûre d’épine", "+Écharde", "+Manucure", "+Morsure", "Diffusion par le sang", "Inhalation de poussières")))
C(Carte("pmol-terrain", "349-06", "etiologies", "Terrains à risque", "multi", 2,
    "Terrains à risque d’infection grave des parties molles ?",
    ["Diabète, immunodépression, artériopathie, alcoolisme, toxicomanie IV"],
    ["Retard de prise en charge", "AINS"],
    "Terrain",
    "Terrains à risque : diabète, immunodépression (corticoïdes, chimiothérapie, VIH), artériopathie, alcoolisme, toxicomanie intraveineuse, insuffisance veineuse et lymphœdème, dénutrition. La prise d’AINS masque les signes et favorise les formes graves. Les travailleurs manuels sont plus exposés aux panaris.",
    SPILF, saisie=multiple("+Diabète", "+Corticothérapie au long cours", "+Toxicomanie intraveineuse", "+Artériopathie", "Hypertension artérielle isolée", "Asthme")))
C(Carte("pmol-phases", "349-07", "maladies", "Phases évolutives du panaris", "order", 1,
    "Classe les phases évolutives d’un panaris.",
    ["Inoculation, phase phlegmasique, collection, complications"],
    ["Réversible ou non", "Douleur pulsatile"],
    "Phases",
    "1) Inoculation, souvent oubliée. 2) Phase phlegmasique (inflammatoire), réversible : douleur modérée, rougeur, chaleur, œdème, sans collection. 3) Phase de collection : douleur pulsatile insomniante, fièvre possible, adénopathie, collection visible ou palpable : traitement chirurgical. 4) Phase de complications : extension aux structures profondes (ostéite, arthrite, ténosynovite, phlegmon).",
    SOFCOT, saisie=ordre("Inoculation", "Phase phlegmasique", "Phase de collection", "Phase de complications")))
C(Carte("pmol-phase-insomniante", "349-07", "signes", "Signe de collection", "single", 2,
    "Signe marquant le passage à la phase de collection d’un panaris ?",
    ["Douleur pulsatile insomniante"],
    ["Chirurgie", "Irréversible"],
    "Collection",
    "La douleur pulsatile, lancinante, qui empêche de dormir signe la collection : le panaris n’est plus réversible et relève d’une excision chirurgicale. À la phase phlegmasique, la douleur est modérée et non pulsatile.",
    SOFCOT, saisie=unique("+Douleur pulsatile insomniante", "Rougeur isolée", "Prurit", "Douleur de l’épaule")))
C(Carte("pmol-complications", "349-08", "complications", "Complications des infections de la main", "multi", 1,
    "Complications d’un panaris négligé ?",
    ["Ostéite, arthrite septique, phlegmon des gaines, nécrose, raideur"],
    ["Extension en profondeur", "Séquelles"],
    "Complications",
    "Complications locales : ostéite de la phalange, arthrite septique interphalangienne, phlegmon des gaines, nécrose cutanée ou tendineuse, fistule ; régionales : lymphangite, adénite, dermohypodermite ; générales : bactériémie, sepsis. Séquelles : raideur, perte de mobilité, amputation.",
    SOFCOT, saisie=multiple("+Ostéite de la phalange", "+Arthrite septique", "+Phlegmon des gaines", "+Raideur séquellaire", "Maladie de Dupuytren", "Syndrome du canal carpien bilatéral")))
C(Carte("pmol-panaris", "349-09", "signes", "Reconnaître un panaris", "match", 2,
    "Associe chaque panaris à sa localisation.",
    ["Péri-unguéal (tourniole) : autour de l’ongle ; pulpaire : pulpe ; sous-unguéal : sous l’ongle"],
    ["Doigt", "Collection"],
    "Localisation",
    "Panaris péri-unguéal (tourniole) : le plus fréquent, autour de l’ongle, après manucure ou petite peau. Panaris sous-unguéal : collection sous l’ongle. Panaris pulpaire : pulpe tendue, très douloureuse, risque d’ostéite de la phalange distale. Panaris en bouton de chemise : collection superficielle communiquant avec une collection profonde.",
    SOFCOT, saisie=appariement(("Autour de l’ongle après une manucure", "Panaris péri-unguéal"), ("Pulpe tendue et douloureuse", "Panaris pulpaire"), ("Collection sous la tablette unguéale", "Panaris sous-unguéal"))))
C(Carte("pmol-abces", "349-09", "signes", "Reconnaître un abcès", "multi", 1,
    "Signes d’un abcès cutané collecté ?",
    ["Tuméfaction inflammatoire fluctuante, douloureuse, parfois pertuis"],
    ["Imagerie de confirmation", "Drainage"],
    "Abcès",
    "Abcès collecté : tuméfaction rouge, chaude, douloureuse, fluctuante à la palpation, parfois avec un point blanc ou un pertuis, entourée d’un halo inflammatoire. L’échographie confirme la collection en cas de doute. Le furoncle est une folliculite profonde avec bourbillon central.",
    SPILF, saisie=multiple("+Tuméfaction fluctuante", "+Douleur", "+Rougeur et chaleur", "+Échographie si doute", "Crépitation neigeuse", "Bulle hémorragique")))
C(Carte("pmol-kanavel", "349-10", "signes", "Phlegmon des gaines", "multi", 1,
    "Signes d’un phlegmon de la gaine d’un fléchisseur ?",
    ["Doigt en crochet, douleur à l’extension, tuméfaction fusiforme, douleur du cul-de-sac proximal"],
    ["Signes de Kanavel", "Urgence chirurgicale"],
    "Phlegmon",
    "Signes de Kanavel : doigt en crochet (flexion antalgique irréductible), douleur vive à l’extension passive du doigt, tuméfaction fusiforme de tout le doigt, douleur à la palpation du trajet de la gaine et de son cul-de-sac proximal dans la paume. Les gaines du pouce et de l’auriculaire communiquent au poignet : phlegmon en V (à bascule).",
    SOFCOT, saisie=multiple("+Doigt en crochet", "+Douleur à l’extension passive", "+Tuméfaction fusiforme du doigt", "+Douleur du cul-de-sac proximal palmaire", "Doigt en extension forcée", "Douleur isolée de la pulpe")))
C(Carte("pmol-gravite", "349-11", "prises-en-charge", "Critères d’hospitalisation", "multi", 2,
    "Critères de gravité ou d’hospitalisation d’une infection des parties molles ?",
    ["Sepsis, nécrose, crépitation, extension rapide, phlegmon des gaines, terrain fragile"],
    ["Dermohypodermite nécrosante", "Bloc opératoire"],
    "Gravité",
    "Hospitalisation : signes de sepsis, extension rapide, nécrose cutanée, crépitation, douleur disproportionnée, hypoesthésie (évoquant une dermohypodermite nécrosante), phlegmon des gaines ou de la main, collection nécessitant une chirurgie au bloc, morsure profonde de la main, terrain fragile (diabète déséquilibré, immunodépression), échec du traitement ambulatoire.",
    SPILF, saisie=multiple("+Signes de sepsis", "+Nécrose cutanée", "+Crépitation sous-cutanée", "+Phlegmon des gaines", "Furoncle unique du dos", "Panaris phlegmasique isolé")))
C(Carte("pmol-abces-ttt", "349-12", "prises-en-charge", "Traitement de l’abcès", "truefalse", 1,
    "Traitement d’un abcès cutané : vrai ou faux ?",
    ["Incision-drainage ; antibiotique seulement si critères (taille, extension, terrain, fièvre)"],
    ["Clindamycine ou cotrimoxazole", "5 jours"],
    "Abcès",
    "Le traitement de l’abcès collecté est l’incision-drainage, avec prélèvement bactériologique. Antibiothérapie associée (clindamycine ou cotrimoxazole, ou pristinamycine, pendant 5 jours) en cas de signes généraux, dermohypodermite étendue, abcès de plus de 5 cm, localisation à risque, immunodépression ou âge extrême. Pas d’antibiotique seul sur un abcès collecté.",
    SPILF, saisie=vrai_faux("V L’incision-drainage est le traitement principal | L’antibiothérapie est le traitement principal", "F L’antibiothérapie seule suffit sur un abcès collecté | L’antibiothérapie seule ne suffit pas sur un abcès collecté", "V Un abcès de plus de 5 cm justifie un antibiotique | Un abcès de 1 cm justifie un antibiotique", "V Un prélèvement est réalisé lors du drainage | Le drainage se fait sans prélèvement")))
C(Carte("pmol-panaris-ttt", "349-12", "prises-en-charge", "Traitement du panaris", "sort", 2,
    "Panaris phlegmasique ou collecté : quelle prise en charge ?",
    ["Phlegmasique : soins locaux antiseptiques, surveillance ; collecté : excision chirurgicale"],
    ["Bloc opératoire", "Tétanos"],
    "Stade",
    "Panaris phlegmasique : bains antiseptiques pluriquotidiens, surveillance rapprochée à 48 heures, pas d’antibiotique systématique. Panaris collecté : excision chirurgicale complète des tissus nécrotiques au bloc sous anesthésie locorégionale, prélèvements, pansements, immobilisation courte ; antibiotique antistaphylococcique si atteinte profonde ou terrain. Dans tous les cas : vérifier la vaccination antitétanique.",
    SOFCOT, saisie=tri("Panaris phlegmasique", "Panaris collecté", a=["Bains antiseptiques", "Contrôle à 48 heures"], b=["Excision chirurgicale au bloc", "Prélèvement bactériologique", "Douleur pulsatile insomniante"])))
C(Carte("pmol-phlegmon-ttt", "349-13", "prises-en-charge", "Traitement du phlegmon des gaines", "multi", 1,
    "Prise en charge d’un phlegmon des gaines ?",
    ["Hospitalisation, chirurgie urgente de lavage, antibiotiques IV, immobilisation, rééducation"],
    ["Bloc", "Pas d’antibiotique seul"],
    "Phlegmon",
    "Phlegmon des gaines : urgence chirurgicale. Hospitalisation, à jeun, intervention au bloc en urgence (ouverture, excision des tissus nécrotiques, lavage abondant de la gaine, prélèvements), antibiothérapie probabiliste IV (amoxicilline-acide clavulanique) adaptée ensuite, immobilisation en position intrinsèque plus, prévention du tétanos, rééducation précoce. Une antibiothérapie sans chirurgie expose à la nécrose du tendon.",
    SOFCOT, saisie=multiple("+Chirurgie en urgence", "+Lavage de la gaine", "+Antibiothérapie intraveineuse", "+Rééducation", "Antibiotique oral et surveillance", "Bains antiseptiques")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "pmol-def": "edn-349-02-v58",
    "pmol-liste": "lot-349-01",
    "pmol-germe": "lot-349-03",
    "pmol-morsures": "lot-349-04",
    "pmol-inoculation": "lot-349-05",
    "pmol-terrain": "lot-349-06",
    "pmol-phases": "lot-349-07",
    "pmol-complications": "lot-349-08",
    "pmol-panaris": "lot-349-09",
    "pmol-kanavel": "lot-349-10",
    "pmol-gravite": "lot-349-11",
    "pmol-abces-ttt": "lot-349-12",
    "pmol-phlegmon-ttt": "lot-349-13"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("pmol-v-dermo", "349-11", "prises-en-charge", "Gravité d’une infection des parties molles", "single", 6,
    "Érysipèle avec crépitation et douleur disproportionnée. Conduite ?",
    ["Chirurgie et réanimation"],
    ["Nécrose", "Débridement", "Gaz"],
    "Dermohypodermite nécrosante",
    "Signes de gravité : sepsis, douleur intense disproportionnée, nécrose, crépitation, hypoesthésie, extension rapide, bulles hémorragiques. Dermohypodermite bactérienne nécrosante : urgence médico-chirurgicale (débridement, antibiothérapie IV large, réanimation).",
    SPILF, saisie=unique("+Chirurgie et réanimation", "Antibiotique oral ambulatoire", "Surveillance clinique à 48 h", "Anti-inflammatoires")))
C(Carte("pmol-v-phleg", "349-13", "prises-en-charge", "Phlegmon des gaines", "truefalse", 6,
    "Prise en charge d’un phlegmon des gaines : vrai ou faux ?",
    ["Chirurgie urgente, antibiotiques IV"],
    ["Lavage", "Piqûre", "Anti-inflammatoires"],
    "Urgence chirurgicale",
    "Phlegmon des gaines : hospitalisation, chirurgie urgente (excision de la porte d’entrée, lavage de la gaine), antibiothérapie IV, immobilisation, rééducation précoce, vérification de la vaccination antitétanique. La plaie initiale est souvent minime. Pas d’AINS.",
    SOFCOT, saisie=vrai_faux("V Le phlegmon des gaines relève d’une chirurgie urgente | Le phlegmon des gaines relève d’une antibiothérapie orale",
                             "V La plaie initiale est souvent minime | La plaie initiale est souvent étendue",
                             "F Les AINS sont recommandés | Les AINS sont déconseillés")))
C(Carte("pmol-v-panaris", "349-08", "prises-en-charge", "Panaris collecté", "single", 6,
    "Panaris avec douleur pulsatile et insomniante. Traitement ?",
    ["Excision chirurgicale"],
    ["Collection", "Bloc", "Insomnie"],
    "Stade collecté",
    "Panaris : stade phlegmasique (bains antiseptiques, surveillance) puis collecté (douleur pulsatile, insomniante : excision chirurgicale). Négligé, il expose à l’ostéite, l’arthrite septique, le phlegmon des gaines, la nécrose et la raideur.",
    SOFCOT, saisie=unique("+Excision chirurgicale", "Bains antiseptiques", "Antibiotique local", "Anti-inflammatoire")))
C(Carte("pmol-v-kanavel", "349-10", "signes", "Diagnostic du phlegmon des gaines", "single", 6,
    "Doigt en crochet, douleur à l’extension passive, après une piqûre. Diagnostic ?",
    ["Phlegmon des gaines"],
    ["Fléchisseurs", "Tuméfaction fusiforme", "Cul-de-sac"],
    "Kanavel",
    "Phlegmon de la gaine d’un fléchisseur : doigt en crochet (flexion), douleur à l’extension passive, tuméfaction fusiforme du doigt, douleur sur le trajet de la gaine jusqu’au cul-de-sac proximal, souvent après une piqûre ou morsure.",
    SOFCOT, saisie=unique("+Phlegmon des gaines", "Panaris superficiel", "Arthrite interphalangienne", "Doigt à ressaut ancien")))
C(Carte("pmol-w-hosp", "349-11", "prises-en-charge", "Gravité des infections des parties molles", "single", 6,
    "Infection cutanée de la main : signe imposant l’hospitalisation ?",
    ["Lymphangite avec fièvre"],
    ["Diffusion", "Sepsis", "Terrain"],
    "Extension",
    "Critères d’hospitalisation : signes de sepsis, extension rapide, lymphangite fébrile, nécrose, crépitation, phlegmon des gaines, terrain (immunodépression, diabète déséquilibré), échec du traitement ambulatoire.",
    SPILF, saisie=unique("+Lymphangite avec fièvre", "Douleur pulsatile", "Rougeur locale", "Rougeur péri-unguéale")))
C(Carte("pmol-w-phleg-pec", "349-13", "prises-en-charge", "Phlegmon des gaines", "single", 6,
    "Phlegmon des gaines : traitement de référence ?",
    ["Lavage chirurgical urgent"],
    ["Bloc opératoire", "Gaine", "Antibiotiques"],
    "Urgence chirurgicale",
    "Phlegmon des gaines : urgence chirurgicale (lavage, excision des tissus nécrosés), prélèvements, antibiothérapie adaptée, immobilisation, vérification de la vaccination antitétanique, rééducation précoce.",
    SOFCOT, saisie=unique("+Lavage chirurgical urgent", "Antibiotique oral sans geste", "Bain antiseptique", "Surveillance et anti-inflammatoires pendant une semaine")))
C(Carte("pmol-w-compl", "349-08", "complications", "Complications", "single", 6,
    "Complication d’un panaris mal traité ?",
    ["Ostéite de la phalange"],
    ["Profond", "Os", "Radiographie"],
    "Diffusion en profondeur",
    "Complications d’un panaris : diffusion en profondeur (ostéite, arthrite, phlegmon des gaines), cellulite, raideur ou séquelles fonctionnelles. Radiographie si évolution prolongée.",
    PILLY, saisie=unique("+Ostéite de la phalange", "Cancer cutané secondaire", "Cancer cutané", "Endocardite à streptocoque de groupe D")))
C(Carte("pmol-w-kanavel", "349-10", "signes", "Phlegmon des gaines", "single", 6,
    "Phlegmon des gaines : signe le plus précoce de Kanavel ?",
    ["Douleur à l’extension passive"],
    ["Flexion", "Tendon", "Gaine"],
    "Signe clinique clé",
    "Signes de Kanavel : doigt en flexion (crochet), tuméfaction fusiforme, douleur sur le trajet de la gaine, douleur à l’extension passive (la plus sensible), en particulier au cul-de-sac proximal.",
    SOFCOT, saisie=unique("+Douleur à l’extension passive", "Fièvre élevée", "Adénopathie axillaire", "Rougeur péri-unguéale")))
C(Carte("pmol-w-inf", "349-01", "maladies", "Infections des parties molles", "single", 6,
    "Infection du follicule pilosébacé avec nécrose centrale ?",
    ["Furoncle"],
    ["Bourbillon", "Poil", "Staphylocoque"],
    "Lésion folliculaire",
    "Infections des parties molles : folliculite, furoncle (nécrose du follicule, bourbillon), anthrax (agglomérat de furoncles), abcès, érysipèle, cellulite, fasciite nécrosante, panaris, phlegmon des gaines.",
    SPILF, saisie=unique("+Furoncle", "Érysipèle", "Impétigo", "Fasciite nécrosante des membres inférieurs")))
C(Carte("pmol-w-defpan", "349-02", "maladies", "Définitions", "single", 6,
    "Panaris : définition ?",
    ["Infection aiguë d’un doigt"],
    ["Pulpe", "Péri-unguéal", "Inoculation"],
    "Localisation",
    "Panaris : infection aiguë des parties molles d’un doigt (péri-unguéal, pulpaire). Abcès : collection purulente. Phlegmon des gaines : infection de la gaine synoviale d’un fléchisseur.",
    SOFCOT, saisie=unique("+Infection aiguë d’un doigt", "Inflammation d’un tendon", "Tumeur sous-unguéale", "Atteinte microcristalline")))
C(Carte("pmol-w-pan-ttt", "349-12", "prises-en-charge", "Prise en charge d’un panaris", "single", 6,
    "Panaris collecté : traitement ?",
    ["Excision chirurgicale"],
    ["Bloc", "Pus", "Collection"],
    "Stade collecté",
    "Panaris phlegmasique (inflammatoire) : soins locaux antiseptiques, surveillance à 48 h. Panaris collecté (douleur pulsatile, insomniante, collection) : excision chirurgicale au bloc, prélèvement ; antibiotique seulement si signes de diffusion ou terrain.",
    SOFCOT, saisie=unique("+Excision chirurgicale", "Antibiotique oral sans geste", "Antiseptique sans excision", "Bains d’antiseptique et surveillance")))
C(Carte("pmol-w-abces", "349-09", "signes", "Reconnaître un abcès", "single", 6,
    "Signe de collection d’un abcès à l’examen ?",
    ["Fluctuation"],
    ["Palpation", "Collection", "Tuméfaction"],
    "Palpation",
    "Abcès : tuméfaction inflammatoire, douloureuse, avec fluctuation (collection) et parfois pertuis. Panaris : rougeur, chaleur, douleur ; passage à la collection marqué par une douleur pulsatile et insomniante.",
    SPILF, saisie=unique("+Fluctuation", "Crépitation sous-cutanée", "Prurit", "Décoloration blanche sans douleur")))
C(Carte("pmol-w-germe", "349-03", "germes", "Bactérie responsable", "single", 6,
    "Germe des panaris et abcès cutanés le plus fréquent ?",
    ["Staphylococcus aureus"],
    ["Cocci", "Gram positif", "Peau"],
    "Germe cutané",
    "Abcès, furoncles et panaris : Staphylococcus aureus en tête ; streptocoque β-hémolytique (érysipèle). Pasteurella après morsure animale.",
    SPILF, saisie=unique("+Staphylococcus aureus", "Pasteurella multocida", "Escherichia coli uropathogène", "Streptocoque β-hémolytique du groupe A")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("pmol-y-gr1", "349-11", "signes", "Dermohypodermite nécrosante", "multi", 5,
    "Dermohypodermite nécrosante : quels signes locaux doivent alerter ?",
    ["Douleur intense disproportionnée", "Bulles hémorragiques", "Crépitation", "Hypoesthésie"],
    ["Nécrose", "Gaz", "Sensibilité"],
    "Urgence",
    "Douleur intense disproportionnée, bulles hémorragiques, nécrose, crépitation, hypoesthésie, extension rapide évoquent une dermohypodermite nécrosante : urgence médico-chirurgicale, antibiothérapie IV large et chirurgie.",
    SPILF, saisie=multiple("+Douleur intense disproportionnée", "+Bulles hémorragiques", "+Crépitation", "+Hypoesthésie", "Placard bien limité indolore", "Prurit isolé")))
C(Carte("pmol-y-gr2", "349-11", "prises-en-charge", "Indications d’hospitalisation", "truefalse", 5,
    "Infection des parties molles : vrai ou faux ?",
    ["Vrai"],
    ["Main", "Bloc", "Terrain"],
    "Hospitalisation",
    "Hospitalisation : sepsis, signes de nécrose, collection nécessitant une chirurgie au bloc, morsure profonde de la main, terrain fragile (diabète déséquilibré, immunodépression), échec du traitement ambulatoire.",
    PILLY, saisie=vrai_faux("V Une morsure profonde de la main fait hospitaliser | Une morsure profonde de la main se traite à domicile",
                          "V L’échec du traitement ambulatoire fait hospitaliser | L’échec du traitement ambulatoire fait doubler la dose à domicile",
                          "V Un diabète déséquilibré est un critère | Le diabète est sans influence")))
C(Carte("pmol-y-gr3", "349-11", "prises-en-charge", "Conduite devant une fasciite", "order", 5,
    "Dermohypodermite nécrosante : ordre de la prise en charge ?",
    ["Réanimation", "Antibiothérapie IV large", "Chirurgie de débridement"],
    ["Bloc", "Délai", "Spectre"],
    "Urgence",
    "Urgence médico-chirurgicale : réanimation hémodynamique, antibiothérapie IV large sans délai, chirurgie de débridement en urgence (la chirurgie ne doit pas être retardée).",
    SPILF, saisie=ordre("Réanimation hémodynamique", "Antibiothérapie IV large", "Chirurgie de débridement en urgence")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("pmol-z-co1", "349-08", "complications", "Stades du panaris", "order", 5,
    "Panaris : ordre d’évolution sans traitement ?",
    ["Phlegmasique", "Collecté", "Complications profondes"],
    ["Inflammation", "Pus", "Os"],
    "Évolution",
    "Le panaris évolue d’un stade phlegmasique (inflammatoire, réversible) à un stade collecté (douleur pulsatile, insomniante : chirurgie), puis aux complications locales : ostéite, arthrite septique, phlegmon des gaines, nécrose, raideur avec perte de mobilité.",
    SOFCOT, saisie=ordre("Stade phlegmasique", "Stade collecté", "Ostéite ou phlegmon des gaines")))
C(Carte("pmol-z-co2", "349-08", "imagerie", "Évolution prolongée", "single", 5,
    "Panaris d’évolution prolongée malgré traitement : examen à demander ?",
    ["Radiographie du doigt"],
    ["Os", "Phalange", "Ostéite"],
    "Bilan",
    "Une radiographie est indiquée en cas d’évolution prolongée pour rechercher une ostéite ou une arthrite, ou un corps étranger.",
    PILLY, saisie=unique("+Radiographie du doigt", "Scanner cérébral", "Échographie abdominale", "IRM pelvienne avec injection")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("pmol-u-gaine", "349-10", "mecanismes", "Gaines communicantes", "single", 5,
    "Phlegmon des gaines : doigts dont les gaines communiquent au poignet ?",
    ["Pouce et auriculaire"],
    ["Phlegmon à bascule", "Radiale", "Ulnaire"],
    "Anatomie",
    "Les gaines du pouce (radiale) et de l’auriculaire (ulnaire) communiquent au poignet : un phlegmon peut diffuser de l’une à l’autre (phlegmon à bascule).",
    SOFCOT, saisie=unique("+Pouce et auriculaire", "Index et majeur", "Majeur et annulaire", "Index et annulaire")))
C(Carte("pmol-u-urg", "349-10", "prises-en-charge", "Phlegmon des gaines", "truefalse", 5,
    "Phlegmon de la gaine d’un fléchisseur : vrai ou faux ?",
    ["Urgence chirurgicale, après piqûre"],
    ["Main", "Lavage", "Antibiotiques"],
    "Conduite",
    "Le phlegmon de la gaine d’un fléchisseur, souvent après une piqûre, associe flexion antalgique irréductible, douleur à l’extension passive (la plus sensible) et douleur sur le trajet de la gaine ; urgence chirurgicale (lavage) avec antibiothérapie.",
    SOFCOT, saisie=vrai_faux("V Il survient souvent après une piqûre | Il survient surtout sans porte d’entrée",
                             "V La douleur à l’extension passive est le signe le plus sensible | La fièvre élevée est le signe le plus sensible",
                             "V Le traitement est chirurgical en urgence | Le traitement repose sur une antibiothérapie orale à domicile")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("pmol-q-pan1", "349-09", "signes", "Panaris collecté", "single", 5,
    "Panaris : symptôme signant le passage au stade collecté ?",
    ["Douleur pulsatile insomniante"],
    ["Stade", "Collection", "Nuit"],
    "Stade",
    "Panaris : stade inflammatoire (douleur, rougeur) puis collecté, marqué par une douleur pulsatile insomniante, imposant l’excision chirurgicale ; risque d’ostéite de la phalange distale et de phlegmon des gaines ; le furoncle est une folliculite profonde avec bourbillon central.",
    SOFCOT, saisie=unique("+Douleur pulsatile insomniante", "Prurit", "Anesthésie de la pulpe du doigt", "Fièvre élevée avec frissons répétés")))
C(Carte("pmol-q-pan2", "349-09", "complications", "Panaris : complications", "multi", 5,
    "Panaris négligé : quelles complications craindre ?",
    ["Ostéite phalangienne", "Phlegmon des gaines", "Arthrite"],
    ["Extension", "Profond", "Os"],
    "Complications",
    "Un panaris collecté non traité peut se compliquer d’ostéite de la phalange distale, d’arthrite interphalangienne ou de phlegmon des gaines des fléchisseurs.",
    SOFCOT, saisie=multiple("+Ostéite phalangienne", "+Phlegmon des gaines", "+Arthrite", "Syndrome du canal carpien", "Maladie de Dupuytren")))
C(Carte("pmol-q-pan3", "349-09", "signes", "Furoncle", "single", 4,
    "Folliculite profonde avec bourbillon central : lésion ?",
    ["Furoncle"],
    ["Follicule", "Staphylocoque", "Nécrose"],
    "Lésion",
    "Le furoncle est une folliculite profonde nécrotique à Staphylococcus aureus, avec bourbillon central.",
    PILLY, saisie=unique("+Furoncle", "Impétigo", "Érysipèle", "Kyste épidermique")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("pmol-j-def1", "349-01", "complications", "Bursite septique", "single", 4,
    "Tuméfaction inflammatoire fluctuante en regard de l’olécrane après plaie : diagnostic ?",
    ["Bursite septique"],
    ["Coude", "Bourse", "Staphylocoque"],
    "Diagnostic",
    "Les infections des parties molles regroupent les infections de la peau, du tissu sous-cutané, des fascias et des muscles : abcès, furoncle, panaris, phlegmon des gaines, dermohypodermite bactérienne (± nécrosante), bursites septiques (olécrane, prépatellaire).",
    PILLY, saisie=unique("+Bursite septique", "Arthrite septique du coude", "Goutte du coude", "Épicondylite latérale")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("pmol-h-pan1", "349-02", "maladies", "Phlegmon des gaines", "single", 5,
    "Phlegmon des gaines : définition ?",
    ["Infection autour d’un tendon fléchisseur"],
    ["Kanavel", "Doigt en crochet"],
    "Définition",
    "Abcès : collection dans une cavité néoformée. Panaris : infection aiguë d’un doigt (péri-unguéal, pulpaire, face dorsale). Phlegmon des gaines : infection d’une gaine synoviale des fléchisseurs (doigt en crochet, douleur au cul-de-sac), urgence chirurgicale.",
    SOFCOT, saisie=unique("+Infection autour d’un tendon fléchisseur", "Infection péri-unguéale superficielle", "Collection sous-cutanée palmaire", "Rupture d’un tendon fléchisseur")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("pmol-d-phl1", "349-13", "prises-en-charge", "Phlegmon des gaines", "single", 4,
    "Phlegmon des gaines : traitement ?",
    ["Chirurgie en urgence"],
    ["Bloc", "Tendon"],
    "Délai",
    "Phlegmon des gaines : intervention au bloc en urgence (excision de la porte d’entrée, lavage de la gaine, excision des tissus nécrotiques), prélèvements, antibiothérapie (amoxicilline-acide clavulanique), immobilisation en position intrinsèque plus, vaccination antitétanique. Une antibiothérapie sans chirurgie expose à la nécrose du tendon.",
    SOFCOT, saisie=unique("+Chirurgie en urgence", "Antibiothérapie orale à domicile", "Immobilisation et surveillance", "Bains antiseptiques répétés")))
C(Carte("pmol-d-phl2", "349-13", "prises-en-charge", "Immobilisation de la main", "single", 5,
    "Après chirurgie d’un phlegmon : position d’immobilisation ?",
    ["Intrinsèque plus"],
    ["Raideur", "Métacarpophalangiennes"],
    "Attelle",
    "Position intrinsèque plus : MCP fléchies, IP en extension, pour limiter la raideur.",
    SOFCOT, saisie=unique("+Intrinsèque plus", "Poing fermé complet", "Doigts en extension totale", "Poignet en flexion maximale")))
C(Carte("pmol-d-phl3", "349-13", "prises-en-charge", "Antibiotique du phlegmon", "single", 5,
    "Phlegmon des gaines après morsure : antibiotique ?",
    ["Amoxicilline-acide clavulanique"],
    ["Pasteurella", "Anaérobies"],
    "Molécule",
    "Amoxicilline-acide clavulanique, actif sur staphylocoques, streptocoques, Pasteurella et anaérobies.",
    SOFCOT, saisie=unique("+Amoxicilline-acide clavulanique", "Fosfomycine", "Métronidazole oral", "Aztréonam")))

# --- couverture 2026-12 (vague 16) ---

# --- couverture 2026-12 (vague 17) ---
C(Carte("pmol-t-bac1", "349-03", "germes", "Germes des infections des parties molles", "match", 4,
    "Infection cutanée : germe ?",
    ["Appariement"],
    ["Fréquence", "Morsure"],
    "Épidémiologie",
    "Staphylococcus aureus : bactérie la plus fréquente (furoncles, abcès), devant le streptocoque bêta-hémolytique, surtout dans les dermohypodermites ; Pasteurella après morsure animale. Les abcès récidivants ou nécrotiques font évoquer une souche productrice de leucocidine de Panton-Valentine.",
    PILLY, saisie=appariement(("Furoncle", "Staphylococcus aureus"), ("Érysipèle", "Streptocoque bêta-hémolytique"), ("Morsure de chat", "Pasteurella"))))
C(Carte("pmol-t-bac2", "349-03", "germes", "Leucocidine de Panton-Valentine", "single", 4,
    "Furoncles récidivants nécrotiques : évoquer ?",
    ["Leucocidine de Panton-Valentine"],
    ["Toxine", "Staphylocoque"],
    "Épidémiologie",
    "Abcès récidivants ou nécrotiques, cas familiaux : S. aureus producteur de leucocidine de Panton-Valentine (PVL).",
    PILLY, saisie=unique("+Leucocidine de Panton-Valentine", "Toxine diphtérique de Corynebacterium", "Toxine botulique", "Exfoliatine")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("pmol-o-ino1", "349-05", "mecanismes", "Panaris : inoculation", "truefalse", 3,
    "Panaris et phlegmon de la main : vrai ou faux ?",
    ["Évaluer"],
    ["Plaie", "Contiguïté"],
    "Inoculation",
    "L’inoculation est directe dans la grande majorité des cas (piqûre, arrachage de petites peaux, ongle incarné, morsure) ; elle passe souvent inaperçue. La diffusion par contiguïté est possible ; la voie hématogène est rare.",
    SOFCOT, saisie=vrai_faux("V Inoculation directe le plus souvent | Voie hématogène le plus souvent", "V Plaie souvent inaperçue | Plaie habituellement évidente", "V Arrachage de petites peaux en cause | Petites peaux sans risque")))
C(Carte("pmol-o-ino2", "349-05", "etiologies", "Portes d’entrée du panaris", "multiple", 3,
    "Panaris : portes d’entrée fréquentes ?",
    ["Arrachage de petites peaux", "Ongle incarné", "Piqûre", "Morsure"],
    ["Inoculation", "Doigt"],
    "Portes d’entrée",
    "Inoculation directe : piqûre (épine, aiguille), arrachage de petites peaux, ongle incarné, manucure, morsure ; souvent passée inaperçue.",
    PILLY, saisie=multiple("+Arrachage de petites peaux", "+Ongle incarné", "+Piqûre", "+Morsure", "Bactériémie dentaire fréquente", "Infection urinaire")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("pmol-i-ter1", "349-06", "etiologies", "Infections des parties molles : terrains", "multiple", 4,
    "Dermohypodermite : terrains favorisants ?",
    ["Diabète", "Insuffisance veineuse", "Lymphœdème", "Prise d’AINS"],
    ["Travailleur manuel", "Forme grave"],
    "Terrain",
    "Terrains à risque : diabète, obésité, insuffisance veineuse, lymphœdème, immunodépression, artériopathie. Les travailleurs manuels sont plus exposés aux panaris. La prise d’AINS masque les signes et favorise les formes graves (dermohypodermite nécrosante).",
    PILLY, saisie=multiple("+Diabète", "+Insuffisance veineuse", "+Lymphœdème", "+Prise d’AINS", "Hypertension artérielle traitée", "Hypothyroïdie")))
C(Carte("pmol-i-ter2", "349-06", "medicaments", "AINS et infection cutanée", "unique", 4,
    "Dermohypodermite traitée par AINS : risque ?",
    ["Forme nécrosante masquée"],
    ["Signes", "Gravité"],
    "AINS",
    "La prise d’AINS masque les signes inflammatoires et favorise l’évolution vers des formes graves (dermohypodermite bactérienne nécrosante, fasciite) : AINS déconseillés.",
    PILLY, saisie=unique("+Forme nécrosante masquée", "Guérison accélérée", "Allergie croisée", "Hémorragie digestive au premier plan")))
C(Carte("pmol-i-pan2", "349-07", "prises-en-charge", "Panaris collecté", "unique", 4,
    "Panaris avec douleur pulsatile insomniante : traitement ?",
    ["Excision chirurgicale"],
    ["Collection", "Irréversible"],
    "Panaris",
    "La douleur pulsatile qui empêche de dormir signe la collection : le panaris n’est plus réversible et relève d’une excision chirurgicale au bloc ; l’antibiothérapie seule ne suffit pas.",
    SOFCOT, saisie=unique("+Excision chirurgicale", "Bains antiseptiques", "Antibiothérapie orale", "Surveillance à 48 heures")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("pmol-a-mic1", "349-04", "germes", "Pasteurella et morsures", "truefalse", 3,
    "Morsure animale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Morsure", "Délai"],
    "Infection",
    "Pasteurella multocida : inflammation très douloureuse en moins de 24 heures. Pas de fermeture primaire serrée ; exploration chirurgicale des morsures profondes de la main ou d’un coup de poing contre des dents ; vérifier la vaccination antitétanique ; centre antirabique si animal suspect.",
    PILLY, saisie=vrai_faux("V Pasteurellose en moins de 24 h | Pasteurellose après 10 jours", "V Pas de suture serrée | Suture serrée conseillée", "V Coup de poing dans les dents : exploration | Coup de poing dans les dents : simple pansement")))
C(Carte("pmol-a-mic2", "349-04", "germes", "Délai de la pasteurellose", "unique", 3,
    "Morsure de chat, inflammation très douloureuse en quelques heures : germe ?",
    ["Pasteurella multocida"],
    ["Morsure", "Précocité"],
    "Germe",
    "Pasteurella multocida donne une inflammation très douloureuse en moins de 24 heures après morsure ou griffure ; traitement par amoxicilline-acide clavulanique.",
    PILLY, saisie=unique("+Pasteurella multocida", "Bartonella henselae", "Clostridium tetani", "Capnocytophaga canimorsus")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("pmol-p-cpl1", "349-08", "complications", "Complications d’une plaie de la main", "multiple", 3,
    "Plaie de la main : complications fréquentes ?",
    ["Infection", "Raideur avec perte de mobilité", "Lésion tendineuse méconnue"],
    ["Main", "Plaie"],
    "Complications",
    "Complications : infection locale (douleur pulsatile, phlegmon, panaris) puis régionale, corps étranger méconnu, lésion tendineuse ou nerveuse méconnue, raideur avec perte de mobilité, tétanos.",
    SOFCOT, saisie=multiple("+Infection", "+Raideur avec perte de mobilité", "+Lésion tendineuse méconnue", "Embolie pulmonaire massive", "Ostéoporose généralisée")))
C(Carte("pmol-p-cpl2", "349-08", "signes", "Douleur pulsatile après plaie", "unique", 3,
    "Plaie du doigt, douleur pulsatile insomniante à J3 : diagnostic ?",
    ["Panaris collecté"],
    ["Main", "Infection"],
    "Diagnostic",
    "Une douleur pulsatile insomniante après une plaie signe une collection (panaris collecté) : drainage chirurgical ; rechercher un corps étranger.",
    PILLY, saisie=unique("+Panaris collecté", "Algodystrophie", "Névrome", "Arthrose digitale")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("pmol-n2-pan1", "349-09", "maladies", "Panaris en bouton de chemise", "unique", 3,
    "Panaris en bouton de chemise : définition ?",
    ["Collection superficielle et profonde communicantes"],
    ["Doigt", "Pus"],
    "Panaris",
    "Panaris : infection des parties molles du doigt. Phase phlegmasique (traitement médical) puis collectée (pulsatile, insomniante, point blanc, halo inflammatoire) imposant l’excision chirurgicale. Bouton de chemise : collection superficielle communiquant avec une collection profonde.",
    SOFCOT, saisie=unique("+Collection superficielle et profonde communicantes", "Infection du pli unguéal", "Arthrite interphalangienne", "Phlegmon des gaines des fléchisseurs du doigt")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("pmol-q2-def1", "349-01", "maladies", "Infections des parties molles", "match", 3,
    "Infection des parties molles et définition : appariez.",
    ["Appariement"],
    ["Peau", "Profondeur"],
    "Définitions",
    "Les infections des parties molles regroupent les infections de la peau et des tissus sous-cutanés. Furoncle : nécrose du follicule pilosébacé (bourbillon). Érysipèle : dermohypodermite bactérienne non nécrosante. Fasciite nécrosante : nécrose de l’aponévrose superficielle. Lymphangite, abcès, panaris.",
    PILLY, saisie=appariement(("Furoncle", "Nécrose du follicule"), ("Érysipèle", "Dermohypodermite non nécrosante"), ("Fasciite nécrosante", "Nécrose aponévrotique"))))

# --- couverture 2026-12 (vague 26) ---
C(Carte("pmol-r2-phl1", "349-13", "prises-en-charge", "Phlegmon des gaines : traitement", "truefalse", 3,
    "Phlegmon des gaines des fléchisseurs : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Main", "Urgence"],
    "Chirurgie",
    "Phlegmon des gaines : intervention au bloc en urgence (excision de la porte d’entrée et des tissus nécrotiques, lavage de la gaine), antibiothérapie probabiliste adaptée ensuite, vérification de la vaccination antitétanique, immobilisation. Une antibiothérapie sans chirurgie expose à la nécrose du tendon.",
    SOFCOT, saisie=vrai_faux("V Chirurgie en urgence | Antibiotique oral puis contrôle à J7", "V Vérifier le tétanos | Tétanos sans rapport", "V Sans chirurgie : nécrose tendineuse | Sans chirurgie : guérison habituelle")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("pmol-u2-pan1", "349-02", "maladies", "Panaris et phlegmon", "match", 2,
    "Associer chaque infection de la main à sa définition.",
    ["Appariement"],
    ["Doigt", "Inoculation"],
    "Définitions",
    "Panaris : infection aiguë des parties molles du doigt, le plus souvent après une inoculation : péri-unguéal (tourniole), pulpaire, face dorsale. Phlegmon des gaines : infection de la gaine synoviale d’un tendon fléchisseur, urgence chirurgicale. Abcès : collection purulente.",
    SOFCOT, saisie=appariement(("Tourniole", "Panaris péri-unguéal"), ("Phlegmon des gaines", "Gaine des fléchisseurs"), ("Abcès", "Collection purulente"))))

# --- couverture 2026-12 (vague 31) ---
C(Carte("pmol-y2-ph2", "349-07", "prises-en-charge", "Panaris collecté", "unique", 2,
    "Panaris au stade de collection : quel traitement ?",
    ["Excision chirurgicale"],
    ["Doigt", "Pulpe"],
    "Collection",
    "Au stade de collection (douleur pulsatile insomniante), le panaris n’est plus réversible : excision chirurgicale de la collection et prélèvement ; l’antibiothérapie seule ne suffit pas.",
    SOFCOT, saisie=unique("+Excision chirurgicale", "Bains antiseptiques prolongés", "Antibiotique oral prolongé", "Pansement alcoolisé")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("pmol-b3-gai1", "349-13", "prises-en-charge", "Phlegmon des gaines : chirurgie", "multiple", 2,
    "Phlegmon des gaines des fléchisseurs : gestes chirurgicaux ?",
    ["Excision de la porte d’entrée", "Lavage de la gaine", "Prélèvements bactériologiques"],
    ["Main", "Infection"],
    "Chirurgie",
    "Phlegmon des gaines : intervention au bloc en urgence : excision de la porte d’entrée, lavage de la gaine, excision des tissus nécrotiques, prélèvements ; antibiothérapie probabiliste adaptée ensuite (amoxicilline-acide clavulanique si morsure) ; vérification de la vaccination antitétanique ; immobilisation en position intrinsèque plus puis rééducation pour limiter la raideur.",
    SOFCOT, saisie=multiple("+Excision de la porte d’entrée", "+Lavage de la gaine", "+Prélèvements bactériologiques", "Amputation du doigt d’emblée", "Infiltration de corticoïdes")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("pmol-c3-bur1", "349-01", "maladies", "Bursite septique", "unique", 2,
    "Bursite septique : localisations classiques ?",
    ["Olécrânienne et prépatellaire"],
    ["Bourse", "Infection"],
    "Localisations",
    "Les infections des parties molles regroupent les infections de la peau et des tissus sous-cutanés : abcès, furoncle, anthrax, panaris, phlegmon des gaines, dermohypodermites, fasciites nécrosantes, bursites septiques (olécrânienne et prépatellaire, souvent à staphylocoque doré).",
    SOFCOT, saisie=unique("+Olécrânienne et prépatellaire", "Sous-acromiale profonde", "Trochantérienne profonde", "Rétrocalcanéenne isolée chez le sportif d’endurance")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("pmol-g3-trt1", "349-09", "prises-en-charge", "Abcès cutané : traitement", "unique", 2,
    "Abcès cutané collecté : traitement principal ?",
    ["Incision et drainage"],
    ["Peau", "Abcès"],
    "Traitement",
    "Abcès cutané collecté (fluctuation) et panaris collecté : incision-drainage chirurgical (traitement principal) ; antibiothérapie ajoutée seulement si critères (taille > 5 cm, cellulite, terrain, signes systémiques) ; panaris au stade inflammatoire : soins locaux et surveillance.",
    SPILF, saisie=unique("+Incision et drainage", "Antibiothérapie orale", "Application de glace", "Dermocorticoïde fort")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("pmol-h3-inf1", "349-01", "maladies", "Infections des parties molles", "match", 2,
    "Associer chaque infection des parties molles à sa lésion",
    ["Appariement"],
    ["Peau", "Infection"],
    "Lésions",
    "Infections des parties molles : furoncle (nécrose du follicule pilosébacé, bourbillon, souvent à staphylocoque doré) ; érysipèle (dermohypodermite non nécrosante) ; fasciite nécrosante (nécrose de l’aponévrose superficielle) ; lymphangite ; abcès.",
    SPILF, saisie=appariement(("Furoncle", "Nécrose du follicule pilosébacé"), ("Fasciite nécrosante", "Nécrose de l’aponévrose superficielle"), ("Érysipèle", "Dermohypodermite non nécrosante"))))

# --- couverture 2026-12 (vague 44) ---
C(Carte("pmol-l3-abc1", "349-09", "prises-en-charge", "Abcès et panaris", "truefalse", 2,
    "Abcès cutané et panaris : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Doigt"],
    "Collection",
    "Abcès cutané collecté : tuméfaction fluctuante entourée d’un halo inflammatoire : incision-drainage, antibiothérapie ajoutée seulement si critères (taille, terrain, extension) ; panaris collecté (phase de collection, en bouton de chemise) : excision chirurgicale, non traité il peut se compliquer d’ostéite de la phalange distale ou de phlegmon ; furoncle : folliculite profonde nécrotique à Staphylococcus aureus.",
    SPILF, saisie=vrai_faux("V Abcès collecté : incision-drainage | Abcès collecté : antibiotique sans drainage", "V Panaris collecté : excision chirurgicale | Panaris collecté : bains antiseptiques", "F Furoncle à streptocoque A | Furoncle à Staphylococcus aureus")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("pmol-s3-vat1", "349-12", "prises-en-charge", "Panaris : vérification", "unique", 2,
    "Panaris : vérification systématique à ne pas oublier ?",
    ["Vaccination antitétanique"],
    ["Doigt", "Infection"],
    "Vérification",
    "Abcès et panaris : stade phlegmasique, soins locaux et surveillance ; stade collecté, excision chirurgicale complète des tissus nécrotiques au bloc sous anesthésie locorégionale ; antibiotique antistaphylococcique si atteinte profonde ou dermohypodermite étendue ; vérifier la vaccination antitétanique.",
    SPILF, saisie=unique("+Vaccination antitétanique", "Sérologie VIH", "Glycémie à jeun", "Radiographie pulmonaire de face")))
C(Carte("pmol-s3-urg1", "349-13", "prises-en-charge", "Phlegmon des gaines : délai", "unique", 2,
    "Phlegmon des gaines des fléchisseurs : délai de la chirurgie ?",
    ["En urgence"],
    ["Main", "Tendon"],
    "Délai",
    "Phlegmon des gaines : intervention au bloc en urgence (ouverture, lavage de la gaine, excision des tissus nécrotiques), prélèvements, antibiothérapie probabiliste adaptée ensuite, immobilisation en position intrinsèque plus, vérification de la vaccination antitétanique.",
    SOFCOT, saisie=unique("+En urgence", "Dans la semaine", "Après 10 jours d’antibiotiques", "Seulement si échec des antibiotiques")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("pmol-t3-hos1", "349-11", "prises-en-charge", "Infection de la main : hospitalisation", "multiple", 2,
    "Infection des parties molles de la main : critères d’hospitalisation ?",
    ["Immunodépression", "Collection à drainer au bloc", "Signes de nécrose"],
    ["Main", "Gravité"],
    "Critères",
    "Critères de gravité et d’hospitalisation : signes généraux, terrain (immunodépression, diabète), collection nécessitant une chirurgie au bloc, signes évoquant une dermohypodermite nécrosante (nécrose, crépitation, douleur disproportionnée) ; la chirurgie ne doit pas être retardée.",
    SOFCOT, saisie=multiple("+Immunodépression", "+Collection à drainer au bloc", "+Signes de nécrose", "Douleur modérée isolée", "Fièvre à 37,8 °C")))

# --- questions nouvelles v69 ---
C(Carte("v69-349-01", "349-12", "prises-en-charge", "Revoir un panaris débutant", "unique", 4,
    "Panaris au stade inflammatoire : quand revoir le patient ?",
    ["À 48 heures"],
    ["Bains antiseptiques d’ici là", "Craindre la collection"],
    "Contrôle rapproché",
    "Au stade inflammatoire : bains antiseptiques pluriquotidiens et réévaluation à 48 heures ; insomnie ou pus imposent l’excision.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+À 48 heures", "À 15 jours", "Au bout d’un mois", "S’il rappelle")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-349-01", "349-02", "maladies", "Infection de la main", "unique", 5,
    "Phlegmon à bascule de la main : quelles gaines communiquent ?",
    ["Pouce et auriculaire"],
    ["Au poignet", "Espace de Parona"],
    "Diagnostic",
    "Gaines radiale (pouce) et ulnaire (5e doigt) communicantes au poignet.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Pouce et auriculaire", "Auriculaire et index", "Annulaire et index", "Les cinq doigts")))
C(Carte("v70-349-02", "349-02", "germes", "Infection de la main", "unique", 4,
    "Panaris : quel germe en premier ?",
    ["Staphylocoque doré"],
    ["Piqûre", "Péri-unguéal"],
    "Microbiologie",
    "S. aureus dans plus de 60 % des cas, puis streptocoque.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Staphylocoque doré", "Escherichia coli", "Entérocoque", "Pseudomonas aeruginosa")))
C(Carte("v70-349-03", "349-10", "scores", "Infection de la main", "unique", 5,
    "Signes de Kanavel : que recherchent-ils ?",
    ["Ténosynovite septique"],
    ["Doigt fléchi, fusiforme", "Quatre signes"],
    "Évaluation",
    "Flexion, gonflement fusiforme, douleur à la pression de la gaine et à l’extension.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Ténosynovite septique", "Rupture tendineuse", "Syndrome des loges", "Syndrome compartimental")))
C(Carte("v70-349-04", "349-10", "signes", "Infection de la main", "unique", 4,
    "Phlegmon du 5e doigt : où la pression est-elle douloureuse ?",
    ["Pli de flexion du poignet"],
    ["Cul-de-sac proximal", "Gaine ulnaire"],
    "Sémiologie",
    "Le cul-de-sac de la gaine ulnaire remonte au poignet.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Pli de flexion du poignet", "Dernière phalange du pouce", "Tabatière anatomique", "Dos de la main")))
C(Carte("v70-349-05", "349-11", "signes", "Infection de la main", "unique", 4,
    "Morsure de chat au poignet : quel délai d’apparition évoque une pasteurellose ?",
    ["Moins de 24 heures"],
    ["Douleur intense", "Lymphangite"],
    "Échéance",
    "Pasteurella : incubation < 24 heures, inflammation très douloureuse.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Moins de 24 heures", "7 jours", "3 semaines", "Au moins trois semaines")))
C(Carte("v70-349-06", "349-12", "medicaments", "Infection de la main", "unique", 4,
    "Panaris inflammatoire non collecté : quel traitement ?",
    ["Bains antiseptiques"],
    ["Sans douleur nocturne", "Réévaluation à 48 h"],
    "Repère",
    "Bains antiseptiques pluriquotidiens, ± antibiotique, contrôle à 48 h.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Bains antiseptiques", "Amputation", "Incision immédiate", "Repos seul")))
C(Carte("v70-349-07", "349-12", "signes", "Infection de la main", "unique", 4,
    "Panaris : quel symptôme signe la collection ?",
    ["Douleur nocturne insomniante"],
    ["Pulsatile", "Chirurgie"],
    "Sémiologie",
    "Douleur pulsatile insomniante : stade collecté, opérer.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Douleur nocturne insomniante", "Fourmillements de la pulpe", "Desquamation", "Fièvre à 37,5 °C")))
C(Carte("v70-349-08", "349-12", "complications", "Infection de la main", "unique", 5,
    "Panaris négligé du bout du doigt : quel os s’infecte ?",
    ["Phalange distale"],
    ["Ostéite", "Radiographie initiale"],
    "Anatomie",
    "Ostéite de P3, arthrite interphalangienne, phlegmon.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Phalange distale", "Métacarpien du pouce", "Tubercule du scaphoïde", "Trapèze")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-349-09", "349-08", "prises-en-charge", "Panaris", "unique", 6,
    "Vésicules groupées et douloureuses du bout du doigt : quel geste éviter ?",
    ["Inciser"],
    ["Herpès digital", "Soignant ou enfant"],
    "Prise en charge",
    "L’incision diffuse le virus et surinfecte.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Inciser", "Couvrir", "Désinfecter", "Prélever une vésicule")))
C(Carte("v70-349-10", "349-10", "complications", "Phlegmon des gaines", "unique", 8,
    "Phlegmon des gaines : que définit le stade III ?",
    ["Nécrose du tendon"],
    ["Classification de Michon", "Constat opératoire"],
    "Complication",
    "Il impose une excision tendineuse et laisse une raideur.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Nécrose du tendon", "Synovite sans pus", "Pus sans lésion", "Rougeur isolée")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-349-11", "349-08", "complications", "Infections de la main", "unique", 7,
    "Panaris : quelle complication vers l’articulation voisine ?",
    ["Arthrite septique"],
    ["Mobilisation douloureuse", "Pulpe ou ongle"],
    "Repère",
    "Interphalangienne distale surtout ; radiographie utile.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Arthrite septique", "Goutte", "Rhizarthrose", "Kyste mucoïde")))
C(Carte("v70-349-12", "349-08", "complications", "Infections de la main", "unique", 7,
    "Phlegmon des gaines mal traité : quelle séquelle fréquente ?",
    ["Doigt raide"],
    ["Adhérences", "Rééducation précoce"],
    "Complication",
    "Nécrose ou rupture du tendon dans les cas tardifs.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Doigt raide", "Doigt surnuméraire", "Pouls absent", "Onychomycose")))
C(Carte("v70-349-13", "349-11", "complications", "Infections de la main", "unique", 7,
    "Infection de la main et diabète déséquilibré : quel choix de prise en charge ?",
    ["Hospitalisation"],
    ["Immunodépression", "Évolution rapide"],
    "Complication",
    "La même règle vaut pour l’immunodéprimé.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Hospitalisation", "Retour à domicile", "Antiseptique local", "Contrôle à 1 mois")))
C(Carte("v70-349-14", "349-12", "medicaments", "Infections de la main", "unique", 7,
    "Panaris excisé sans fièvre ni terrain fragile : quelle antibiothérapie ?",
    ["Aucune"],
    ["Traitement chirurgical suffisant", "Pansement quotidien"],
    "Traitement",
    "Antibiotique si cellulite, lymphangite ou immunodépression.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Aucune", "Doxycycline 21 jours", "Clindamycine 1 mois", "Pénicilline V à vie")))
C(Carte("v70-349-15", "349-12", "medicaments", "Infections de la main", "unique", 7,
    "Abcès cutané simple de 6 cm drainé : quel antibiotique actif sur staphylocoque ?",
    ["Clindamycine"],
    ["Plus de 5 cm", "Durée courte"],
    "Antibiothérapie",
    "Pristinamycine en alternative, cinq jours.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Clindamycine", "Amoxicilline", "Fluconazole", "Métronidazole")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-349-16", "349-02", "signes", "Panaris", "unique", 6,
    "Panaris qui empêche de dormir : que traduit cette douleur ?",
    ["Une collection"],
    ["Douleur pulsatile", "Première nuit blanche"],
    "Sémiologie",
    "Le geste est alors chirurgical, pas antibiotique.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Une collection", "Une guérison", "Une fracture", "Une névralgie")))
C(Carte("v70-349-17", "349-10", "signes", "Phlegmon des gaines", "unique", 6,
    "Kanavel : combien de signes cardinaux ?",
    ["4"],
    ["Doigt en fuseau et demi-fléchi", "Douleur sur la gaine"],
    "Nombre",
    "Gonflement fusiforme, flexion, douleur de la gaine, extension passive.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+4", "2", "7", "10")))
C(Carte("v70-349-18", "349-11", "prises-en-charge", "Infections cutanées", "unique", 6,
    "Érysipèle à domicile : après combien de temps sans amélioration hospitaliser ?",
    ["48 à 72 heures"],
    ["Contour marqué au feutre", "Antibiotique bien pris"],
    "Délai",
    "La rougeur peut s’étendre un peu le premier jour.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+48 à 72 heures", "6 heures", "2 semaines", "1 mois")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-349-19", "349-01", "germes", "Infections cutanées", "unique", 7,
    "Abcès cutanés à répétition dans une famille : quelle toxine de S. aureus chercher ?",
    ["Leucocidine de Panton-Valentine"],
    ["Furoncles nécrotiques", "Décontamination de l’entourage"],
    "Microbiologie",
    "Pneumonie nécrosante : autre maladie de cette toxine.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Leucocidine de Panton-Valentine", "Toxine botulique", "Shigatoxine", "Exfoliatine")))
C(Carte("v70-349-20", "349-13", "complications", "Phlegmon des gaines", "unique", 7,
    "Phlegmon des gaines opéré tard : quelle séquelle redouter ?",
    ["Raideur du doigt"],
    ["Nécrose tendineuse", "Adhérences"],
    "Complication",
    "Mobilisation précoce après la cicatrisation.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Raideur du doigt", "Hyperlaxité", "Allongement de l’os", "Doigt en maillet")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-349-21", "349-09", "signes", "Panaris", "unique", 7,
    "Vésicules groupées du doigt d’un soignant : quel faux panaris ?",
    ["Herpétique"],
    ["Brûlure", "Ne pas inciser"],
    "Sémiologie",
    "Aciclovir.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Herpétique", "Mycosique", "Psoriasique", "Goutteux")))
C(Carte("v70-349-22", "349-11", "sante-publique", "Infections cutanées", "unique", 7,
    "Infection cutanée : quel seuil de tension alerte au domicile ?",
    ["Systolique < 100 mmHg"],
    ["Fréquence respiratoire ≥ 22", "Confusion"],
    "Santé publique",
    "qSOFA.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Systolique < 100 mmHg", "Systolique < 130 mmHg", "Diastolique > 90 mmHg", "Moyenne à 80 mmHg")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-349-23", "349-05", "germes", "Infection des parties molles", "unique", 7,
    "Vésicules groupées du doigt chez une soignante : quel germe ?",
    ["Herpès simplex"],
    ["Panaris herpétique", "Ne pas inciser"],
    "Microbiologie",
    "Aciclovir.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Herpès simplex", "Staphylocoque doré", "Pasteurella", "Streptocoque A")))
C(Carte("v70-349-24", "349-06", "complications", "Infection des parties molles", "unique", 7,
    "Panaris : quelle complication tendineuse ?",
    ["Phlegmon des gaines"],
    ["Doigt en crochet", "Douleur à l’extension"],
    "Repère",
    "Bloc en urgence.",
    ("CMIT · E. Pilly, ECN Pilly, morsures et infections cutanées", "https://www.infectiologie.com"), saisie=unique("+Phlegmon des gaines", "Rupture du biceps", "Maladie de Dupuytren", "Doigt à ressaut")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-349-25", "349-04", "medicaments", "Morsures", "unique", 7,
    "Morsure : quel antibiotique si allergie à la pénicilline chez l’adulte ?",
    ["Doxycycline"],
    ["Active sur Pasteurella", "5 à 7 jours environ"],
    "Antibiothérapie",
    "Enfant : avis spécialisé.",
    ("CMIT · E. Pilly, ECN Pilly, morsures et infections cutanées", "https://www.infectiologie.com"), saisie=unique("+Doxycycline", "Amoxicilline", "Clindamycine seule", "Céfalexine")))
C(Carte("v70-349-26", "349-10", "signes", "Phlegmon des gaines", "unique", 7,
    "Phlegmon de la gaine du pouce : où la douleur remonte-t-elle ?",
    ["Éminence thénar et poignet"],
    ["Gaine radiale", "Trajet du long fléchisseur"],
    "Sémiologie",
    "Peut communiquer avec la gaine ulnaire.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Éminence thénar et poignet", "Coude externe", "Épaule", "Dos de la main seul")))
C(Carte("v70-349-27", "349-10", "prises-en-charge", "Phlegmon des gaines", "unique", 7,
    "Phlegmon des gaines confirmé : quel délai avant la chirurgie ?",
    ["Aucun, le jour même"],
    ["Lavage de la gaine", "Prélèvements au bloc"],
    "Prise en charge",
    "Antibiotique après prélèvement.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Aucun, le jour même", "À la cicatrisation", "Après 72 h d’antibiotique", "Si échec du plâtre")))
C(Carte("v71-349-01", "349-11", "prises-en-charge", "Gaz sous la peau", "unique", 5,
    "Dermohypodermite avec gaz sous-cutané et choc débutant : quelle prise en charge ?",
    ["Chirurgie et réanimation"],
    ["Douleur plus forte que l’aspect", "Heures comptées"],
    "Conduite",
    "L’imagerie ne doit pas retarder le bloc.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Chirurgie et réanimation", "Antibiotique oral à domicile", "Contention et repos au lit", "Corticoïdes et surveillance")))
C(Carte("v71-349-02", "349-11", "signes", "Main infectée : partir ou rester", "unique", 4,
    "Plaie infectée de la main : quel signe régional fait garder le blessé ?",
    ["Lymphangite avec fièvre"],
    ["Trajet rouge vers le coude", "Frissons"],
    "Signe",
    "On cherche aussi une atteinte articulaire ou des gaines.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Lymphangite avec fièvre", "Croûte sèche au contact", "Ecchymose jaunissante du dos", "Prurit au bord de la plaie")))
C(Carte("v71-349-03", "349-11", "germes", "Griffe et dent de chat", "unique", 4,
    "Pasteurellose : combien de temps sépare la morsure de l’inflammation ?",
    ["Moins de 24 heures"],
    ["Douleur très vive", "Souvent 3 à 6 heures"],
    "Incubation",
    "Un début après 48 heures oriente vers un autre germe.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Moins de 24 heures", "Deux à trois jours", "Cinq à sept jours", "Deux à trois semaines")))
C(Carte("v71-349-04", "349-11", "prises-en-charge", "Glycémie à 3,5 g/L et main rouge", "unique", 3,
    "Diabétique décompensé, dos de la main infecté : ambulatoire ou autre choix ?",
    ["Hospitalisation"],
    ["Terrain fragile", "Risque de diffusion"],
    "Lieu",
    "Le déséquilibre glycémique aggrave l’infection et la cicatrisation.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Hospitalisation", "Suivi infirmier à domicile", "Consultation dans la semaine", "Téléconsultation le lendemain")))
C(Carte("v71-349-05", "349-11", "prises-en-charge", "Pas mieux malgré l’amoxicilline", "unique", 4,
    "Dermohypodermite sous antibiotique oral : quel délai d’échec fait adresser aux urgences ?",
    ["48 à 72 heures"],
    ["Repère tracé au feutre", "Fièvre qui persiste"],
    "Délai",
    "La rougeur peut s’étendre un peu le premier jour sans échec.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+48 à 72 heures", "12 à 24 heures", "5 à 7 jours", "10 à 14 jours")))
C(Carte("v71-349-06", "349-11", "seuils", "Tensiomètre du médecin traitant", "unique", 4,
    "Quel chiffre tensionnel fait évoquer un sepsis devant une jambe rouge ?",
    ["Systolique < 100 mmHg"],
    ["Fréquence respiratoire à compter", "Critère du qSOFA"],
    "Seuil",
    "On cherche aussi confusion et polypnée.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Systolique < 100 mmHg", "Systolique < 120 mmHg", "Diastolique < 80 mmHg", "Systolique > 140 mmHg")))
C(Carte("v71-349-07", "349-10", "signes", "Quatre signes au doigt", "unique", 4,
    "Quelle infection donne les signes de Kanavel ?",
    ["Phlegmon des gaines"],
    ["Doigt fléchi, gonflé", "Pression du cul-de-sac proximal"],
    "Diagnostic",
    "Le lavage chirurgical se fait le jour même.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Phlegmon des gaines", "Panaris sous-unguéal", "Arthrite septique interphalangienne", "Érysipèle du dos de la main")))
C(Carte("v71-349-08", "349-10", "mecanismes", "La gaine ne glisse plus", "unique", 5,
    "Stade le plus avancé d’un phlegmon digital : quelle structure est détruite ?",
    ["Nécrose du tendon"],
    ["Pus épais", "Résection à prévoir"],
    "Stade",
    "Le stade I se limite à un liquide clair sous tension.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Nécrose du tendon", "Ostéolyse de la phalange", "Thrombose de l’artère", "Fibrose du derme")))
C(Carte("v71-349-09", "349-10", "signes", "Palper le cul-de-sac", "unique", 5,
    "Gaine de l’auriculaire infectée : quel point proximal est exquis à la pression ?",
    ["Pli de flexion du poignet"],
    ["Bourse ulnaire", "Cul-de-sac proximal"],
    "Point",
    "Pour l’index, ce point est dans la paume.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Pli de flexion du poignet", "Dos de la première phalange", "Pulpe du doigt", "Face dorsale de l’avant-bras")))
C(Carte("v71-349-10", "349-10", "signes", "Extrémité radiale de la gaine", "unique", 6,
    "Gaine du long fléchisseur du pouce infectée : quelle zone palmaire est douloureuse ?",
    ["Éminence thénar et poignet"],
    ["Bourse radiale", "Flexion fixée du pouce"],
    "Zone",
    "La gaine du pouce se prolonge jusqu’au canal carpien.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Éminence thénar et poignet", "Éminence hypothénar et coude", "Creux de la paume seul", "Dos de la main et index")))
C(Carte("v71-349-11", "349-10", "prises-en-charge", "Bloc ou antibiotique d’abord ?", "unique", 4,
    "Ténosynovite septique digitale : combien de temps peut-on attendre avant d’opérer ?",
    ["Aucun, le jour même"],
    ["Tendon menacé", "Lavage de la gaine"],
    "Délai",
    "L’antibiothérapie suit les prélèvements opératoires.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Aucun, le jour même", "Deux jours sous antibiotique", "Une semaine de repos", "Jusqu’au résultat des prélèvements")))
C(Carte("v71-349-12", "349-10", "mecanismes", "Une infection qui passe d’un doigt à l’autre", "unique", 5,
    "Phlegmon à bascule : quels doigts sont reliés au poignet par leur gaine ?",
    ["Pouce et auriculaire"],
    ["Bourses radiale et ulnaire", "Communication fréquente"],
    "Anatomie",
    "Les trois autres gaines s’arrêtent à la paume.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Pouce et auriculaire", "Index et majeur", "Majeur et annulaire", "Index et annulaire")))
C(Carte("v71-349-13", "349-12", "prises-en-charge", "Une piqûre de rosier", "unique", 1,
    "Doigt infecté après jardinage : quelle protection contrôler dans le carnet ?",
    ["Vaccination antitétanique"],
    ["Clostridium", "Rappel à jour"],
    "Contrôle",
    "Des immunoglobulines s’ajoutent si le schéma est incomplet.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Vaccination antitétanique", "Vaccination contre la grippe", "Groupe sanguin", "Vaccination contre la fièvre jaune")))
C(Carte("v71-349-14", "349-12", "prises-en-charge", "Revenir après-demain", "unique", 2,
    "Doigt rouge sans pus, bains antiseptiques prescrits : quand contrôler ?",
    ["À 48 heures"],
    ["Risque de collection", "Marquer les contours"],
    "Contrôle",
    "Une douleur nocturne avance la consultation.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+À 48 heures", "À 3 semaines", "À 10 jours", "À 2 mois")))
C(Carte("v71-349-15", "349-12", "signes", "Une nuit blanche", "unique", 1,
    "Infection du doigt : quel signe décide du passage au bloc ?",
    ["Douleur nocturne insomniante"],
    ["Pulsatile", "Pus collecté"],
    "Signe",
    "Il ne faut plus compter sur les antibiotiques.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Douleur nocturne insomniante", "Démangeaison de la paume le matin", "Ongle strié", "Doigt froid et blanc")))
C(Carte("v71-349-16", "349-12", "complications", "Le pus creuse vers l’os", "unique", 3,
    "Infection de la pulpe non soignée : quel os risque l’ostéite ?",
    ["Phalange distale"],
    ["Radiographie du doigt", "Séquestre"],
    "Os",
    "Une radiographie est faite avant le bloc.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Phalange distale", "Scaphoïde", "Premier métacarpien", "Radius")))
C(Carte("v71-349-17", "349-12", "medicaments", "Le bistouri suffit", "unique", 2,
    "Doigt collecté opéré chez un adulte sain : quelle place pour les antibiotiques ?",
    ["Aucune"],
    ["Prélèvement envoyé", "Drainage complet"],
    "Place",
    "Ils restent utiles si diabète, prothèse ou lymphangite.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Aucune", "Dix jours systématiques", "Trois semaines par voie veineuse", "Une dose par mois")))
C(Carte("v71-349-18", "349-12", "medicaments", "Contre un gros abcès", "unique", 3,
    "Collection cutanée à staphylocoque de 7 cm évacuée : quelle molécule en complément ?",
    ["Clindamycine"],
    ["Effet anti-toxine", "Diarrhée possible"],
    "Molécule",
    "La pristinamycine est l’autre choix.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Clindamycine", "Métronidazole", "Gentamicine orale", "Fosfomycine")))
C(Carte("v71-349-19", "349-02", "maladies", "Autour de l’ongle", "unique", 1,
    "Infection après une piqûre de rosier au bord de l’ongle : comment définir le panaris ?",
    ["Infection aiguë d’un doigt"],
    ["Porte d’entrée minime", "Excision si collecté"],
    "Définition",
    "Au stade collecté, l’excision est obligatoire.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Infection aiguë d’un doigt", "Nécrose d’origine artérielle", "Infection fongique de l’ongle", "Kyste mucoïde")))
C(Carte("v71-349-20", "349-02", "signes", "Une nuit blanche, un bistouri", "unique", 1,
    "Que trouve le chirurgien quand la douleur du doigt empêche de dormir ?",
    ["Une collection"],
    ["Chirurgie", "Antibiotique insuffisant"],
    "Signification",
    "L’antibiotique seul est alors inefficace.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Une collection", "Un hématome ancien", "Un œdème inflammatoire", "Un kyste")))
C(Carte("v71-349-21", "349-02", "germes", "Le germe du doigt", "unique", 1,
    "Prélèvement d’un panaris collecté : quel germe attendre ?",
    ["Staphylocoque doré"],
    ["SARM possible", "Peau"],
    "Germe",
    "Un streptocoque ou une flore mixte sont possibles.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Staphylocoque doré", "Pseudomonas aeruginosa", "Streptocoque B", "Candida albicans")))
C(Carte("v71-349-22", "349-02", "mecanismes", "D’un bord à l’autre de la main", "unique", 2,
    "Quels deux doigts ont une gaine qui remonte jusqu’au poignet ?",
    ["Pouce et auriculaire"],
    ["Espace de Parona", "Signe de Kanavel"],
    "Gaines",
    "Les autres gaines s’arrêtent au pli palmaire.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Pouce et auriculaire", "Index et majeur", "Majeur et annulaire", "Index et annulaire")))
C(Carte("v71-349-23", "349-13", "prises-en-charge", "Rincer la gaine", "unique", 1,
    "Doigt en crochet, douleur au cul-de-sac : quel traitement ?",
    ["Lavage chirurgical urgent"],
    ["Bloc opératoire", "Incision aux deux extrémités"],
    "Traitement",
    "Chaque heure compte pour le tendon.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Lavage chirurgical urgent", "Antibiotique seul dix jours", "Bains antiseptiques", "Attelle simple")))
C(Carte("v71-349-24", "349-13", "prises-en-charge", "Le poignet levé", "unique", 3,
    "Main infectée après le bloc : quelle position d’attelle évite les raideurs ?",
    ["Intrinsèque plus"],
    ["Métacarpo-phalangiennes fléchies", "Doigts tendus"],
    "Position",
    "Les ligaments collatéraux y restent en tension.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Intrinsèque plus", "Poing fermé", "Main plate, poignet fléchi", "Doigts en griffe")))
C(Carte("v71-349-25", "349-13", "medicaments", "La gueule du chat", "unique", 1,
    "Gaine infectée après une morsure de chat : quel antibiotique ?",
    ["Amoxicilline-acide clavulanique"],
    ["Pasteurella et anaérobies", "Voie veineuse au départ"],
    "Antibiotique",
    "Les céphalosporines de première génération échouent sur Pasteurella.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Amoxicilline-acide clavulanique", "Clindamycine seule", "Céfalexine", "Cotrimoxazole")))
C(Carte("v71-349-26", "349-13", "complications", "Le doigt qui ne plie plus", "unique", 2,
    "Adhérences du tendon après infection : quelle séquelle ?",
    ["Raideur du doigt"],
    ["Kinésithérapie précoce", "Ténolyse possible"],
    "Séquelle",
    "La rééducation débute dès les premiers jours.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Raideur du doigt", "Hyperlaxité", "Tremblement", "Gangrène sèche")))
C(Carte("v71-349-27", "349-07", "signes", "Une nuit sans sommeil", "unique", 1,
    "Panaris : quel symptôme indique qu’il faut l’inciser ?",
    ["Douleur pulsatile insomniante"],
    ["Pus collecté", "Bloc opératoire"],
    "Symptôme",
    "Il traduit la présence de pus sous tension.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Douleur pulsatile insomniante", "Démangeaison", "Simple rougeur indolore", "Froideur du doigt")))
C(Carte("v71-349-28", "349-03", "germes", "Une toxine de caserne", "unique", 2,
    "Pneumonie nécrosante et furoncles chez un même patient : quelle toxine staphylococcique ?",
    ["Leucocidine de Panton-Valentine"],
    ["Nécrose", "Contagion intrafamiliale"],
    "Toxine",
    "Elle détruit les globules blancs et nécrose la peau.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Leucocidine de Panton-Valentine", "Toxine érythrogène", "Toxine tétanique", "Shigatoxine")))
C(Carte("v71-349-29", "349-10", "maladies", "Une main en danger", "unique", 2,
    "Quelle urgence menace la gaine des fléchisseurs d’un doigt après une piqûre ?",
    ["Ténosynovite septique"],
    ["Signes de Kanavel", "Lavage au bloc"],
    "Urgence",
    "Sans lavage rapide, le tendon peut nécroser.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Ténosynovite septique", "Panaris périunguéal", "Arthrite interphalangienne", "Maladie de Dupuytren")))
C(Carte("v71-349-30", "349-10", "signes", "Compter les signes", "unique", 2,
    "Infection de la gaine des fléchisseurs : combien de signes Kanavel a-t-il décrits ?",
    ["4"],
    ["Doigt en fuseau", "Extension douloureuse"],
    "Nombre",
    "La douleur à l’extension passive est la plus précoce.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+4", "2", "7", "10")))
C(Carte("v71-349-31", "349-09", "signes", "Le liquide sous le doigt", "unique", 1,
    "Tuméfaction rouge et chaude : quelle sensation entre deux doigts indique du pus à évacuer ?",
    ["Fluctuation"],
    ["Drainage chirurgical", "Moins nette si profond"],
    "Signe",
    "Une collection profonde peut la masquer.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Fluctuation", "Crépitation", "Thrill", "Induration ligneuse")))
C(Carte("v71-349-32", "349-09", "signes", "Une nuit blanche au bout du doigt", "unique", 1,
    "Doigt infecté depuis quatre jours : quel symptôme impose le bloc ?",
    ["Douleur pulsatile insomniante"],
    ["Adénopathie et fièvre possibles", "Excision plutôt qu’antibiotique"],
    "Symptôme",
    "On excise, l’antibiotique ne suffit plus.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Douleur pulsatile insomniante", "Prurit nocturne", "Rougeur à la pression", "Fourmillements")))
C(Carte("v71-349-33", "349-09", "maladies", "Un grain jaune à expulser", "unique", 1,
    "Bouton très douloureux de la nuque, centré par un poil, bouchon jaunâtre : quelle lésion staphylococcique ?",
    ["Furoncle"],
    ["Ne pas le presser", "Follicule nécrosé"],
    "Lésion",
    "Il ne faut pas le presser.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Furoncle", "Kyste sébacé", "Zona", "Érysipèle")))
C(Carte("v71-349-34", "349-09", "mecanismes", "Deux poches, un passage", "unique", 3,
    "Panaris en bouton de chemise : pourquoi inciser la seule phlyctène ne guérit-il pas ?",
    ["Collection superficielle et profonde communicantes"],
    ["Orifice à chercher au fond", "Récidive sinon"],
    "Raison",
    "On cherche l’orifice au fond de la première poche.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Collection superficielle et profonde communicantes", "Infection de l’os isolée", "Allergie au fil", "Greffe virale")))
C(Carte("v71-349-35", "349-09", "germes", "Surtout ne pas inciser", "unique", 2,
    "Dentiste, doigt brûlant, bulles claires en bouquet, récidive au même endroit : quel panaris ?",
    ["Herpétique"],
    ["Pas de geste chirurgical", "Aciclovir possible"],
    "Nature",
    "On n’opère pas, un antiviral est possible.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Herpétique", "Staphylococcique", "Mycosique", "Streptococcique")))
C(Carte("v71-349-36", "349-01", "maladies", "Le coude du carreleur", "unique", 1,
    "Coude chaud, poche molle derrière l’os, mobilité articulaire conservée, plaie récente : quel diagnostic ?",
    ["Bursite septique"],
    ["Articulation épargnée", "Ponction de la poche"],
    "Diagnostic",
    "L’articulation elle-même est épargnée.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Bursite septique", "Arthrite septique", "Goutte tophacée", "Fracture de l’olécrane")))
C(Carte("v71-349-37", "349-01", "signes", "À genoux et accoudé", "unique", 2,
    "Bourses séreuses infectées : quels deux endroits touche-t-on le plus souvent ?",
    ["Olécrânienne et prépatellaire"],
    ["Appuis professionnels", "Très superficielles"],
    "Localisations",
    "Elles sont superficielles et exposées aux appuis.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Olécrânienne et prépatellaire", "Sous-acromiale et trochantérienne", "Achilléenne et ischiatique", "Poplitée et radiale")))
C(Carte("v71-349-38", "349-01", "germes", "Des abcès en famille", "unique", 2,
    "Furoncles nécrotiques chez le père, le fils et l’entraîneur : quel facteur de virulence du staphylocoque ?",
    ["Leucocidine de Panton-Valentine"],
    ["Décolonisation des contacts", "Pneumonie nécrosante possible"],
    "Toxine",
    "Les contacts proches sont décolonisés.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Leucocidine de Panton-Valentine", "Toxine TSST-1", "Exfoliatine", "Toxine érythrogène")))
C(Carte("v71-349-39", "349-06", "complications", "Un anti-inflammatoire traître", "unique", 2,
    "Jambe rouge et fébrile soulagée par ibuprofène depuis trois jours : quel danger ?",
    ["Forme nécrosante masquée"],
    ["Douleur trompeuse", "Arrêt et surveillance rapprochée"],
    "Danger",
    "La douleur et la fièvre deviennent trompeuses.",
    ("CMIT · E. Pilly, ECN Pilly, morsures et infections cutanées", "https://www.infectiologie.com"), saisie=unique("+Forme nécrosante masquée", "Thrombose artérielle", "Guérison retardée d’un jour", "Allergie croisée")))
C(Carte("v71-349-40", "349-08", "prises-en-charge", "L’antibiotique ne suffit plus", "unique", 1,
    "Doigt collecté : quel traitement est indispensable, avec ou sans antibiotique ?",
    ["Excision chirurgicale"],
    ["Prélèvement bactériologique", "Cicatrisation dirigée"],
    "Traitement",
    "La plaie est laissée ouverte.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Excision chirurgicale", "Bains antiseptiques seuls", "Ponction à l’aiguille fine", "Immobilisation par attelle seule")))
C(Carte("v71-349-41", "349-08", "signes", "Une nuit blanche", "unique", 1,
    "Doigt rouge devenu pulsatile et insomniant : quel stade est atteint ?",
    ["Panaris collecté"],
    ["Pus constitué", "Bloc le jour même"],
    "Stade",
    "Avant ce stade, bains et surveillance suffisent.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Panaris collecté", "Panaris au stade inflammatoire", "Panaris herpétique", "Panaris guéri")))
C(Carte("v71-349-42", "349-08", "complications", "L’articulation d’à côté", "unique", 2,
    "Panaris dorsal de la dernière phalange : quelle complication de voisinage redouter ?",
    ["Arthrite septique"],
    ["Interphalangienne douloureuse", "Mobilisation impossible"],
    "Complication",
    "L’articulation est toute proche de la peau.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Arthrite septique", "Arthrose précoce", "Goutte aiguë", "Luxation spontanée")))
C(Carte("v71-349-43", "349-08", "complications", "Des tendons collés", "unique", 2,
    "Infection de la gaine des fléchisseurs opérée tard : quel résultat fonctionnel craindre ?",
    ["Doigt raide"],
    ["Adhérences tendineuses", "Rééducation précoce"],
    "Séquelle",
    "La rééducation commence dès les premiers jours.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Doigt raide", "Doigt hypermobile", "Doigt surnuméraire", "Doigt en massue")))
C(Carte("v71-349-44", "349-08", "imagerie", "Sous la peau, l’os", "unique", 2,
    "Panaris qui ne guérit pas en deux semaines : quelle imagerie simple ?",
    ["Radiographie du doigt"],
    ["Ostéite de la phalange", "Corps étranger"],
    "Imagerie",
    "L’os érodé change la durée d’antibiotique.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Radiographie du doigt", "Scanner de l’épaule", "Scintigraphie pulmonaire", "Écho-Doppler du bras")))
C(Carte("v71-349-45", "349-08", "prises-en-charge", "Un bouquet au bout du doigt", "unique", 2,
    "Herpès digital : quel geste chirurgical serait nuisible ?",
    ["Inciser"],
    ["Vésicules groupées", "Surinfection et retard de cicatrisation"],
    "Interdit",
    "Le contenu des vésicules n’est pas du pus.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Inciser", "Couvrir", "Laver", "Anesthésier")))
C(Carte("v71-349-46", "349-13", "prises-en-charge", "Une piqûre au doigt", "unique", 6,
    "Gaine synoviale infectée d’un fléchisseur : de quel traitement relève-t-elle ?",
    ["D’une chirurgie urgente"],
    ["Lavage au cathéter", "Rééducation précoce"],
    "Traitement",
    "Les AINS sont à éviter.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+D’une chirurgie urgente", "D’une infiltration", "D’une attelle seule", "D’un antifongique")))
C(Carte("v71-349-47", "349-13", "prises-en-charge", "Un doigt en crochet", "unique", 6,
    "Phlegmon des fléchisseurs : quelle prise en charge ?",
    ["Chirurgie urgente"],
    ["Lavage de la gaine", "Antibiotique après prélèvement"],
    "Conduite",
    "Le retard expose à la nécrose des tendons.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 349", "https://www.sofcot.fr"), saisie=unique("+Chirurgie urgente", "Infiltration cortisonée", "Attelle seule", "Bains antiseptiques")))
C(Carte("v71-349-48", "349-03", "germes", "Le chat a mordu", "unique", 4,
    "Morsure de chat, main rouge et douloureuse en 6 heures : quel germe ?",
    ["Pasteurella"],
    ["Incubation très courte", "Amoxicilline-acide clavulanique"],
    "Germe",
    "Après 24 heures, on pense aussi au staphylocoque et au streptocoque.",
    ("SPILF, SFD · Prise en charge des infections cutanées bactériennes courantes, HAS 2019", "https://www.has-sante.fr"), saisie=unique("+Pasteurella", "Bartonella", "Streptocoque B", "Pseudomonas")))
