"""Item 362 · Prothèses et ostéosynthèses."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

SOFCOT = ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr")
SPILF = ("SPILF-SOFCOT 2009, actualisation CRIOAc · Infections ostéoarticulaires sur matériel", "https://www.infectiologie.com")

LOT = Lot(items=[362], theme={362: "rhumato"}, icone={362: "joint"}, etiquette={362: "Prothèses et ostéosynthèses"})
C = LOT.cartes.append

C(Carte("prot-def", "362-01", "prises-en-charge", "Ostéosynthèse et prothèse", "sort", 1,
    "Ostéosynthèse ou prothèse ?",
    ["Ostéosynthèse : fixer une fracture ; prothèse : remplacer une articulation"],
    ["Consolidation", "Arthroplastie"],
    "Définitions",
    "L’ostéosynthèse est la fixation des fragments d’un os fracturé par un matériel (vis, plaque, clou centromédullaire, broches, fixateur externe) pour permettre la consolidation en bonne position ; le matériel peut être retiré après consolidation. La prothèse (arthroplastie) remplace tout ou partie d’une articulation par un matériel artificiel : prothèse totale de hanche ou de genou, prothèse intermédiaire ou cervicocéphalique (hémiarthroplastie), prothèse d’épaule.",
    SOFCOT, saisie=tri("Ostéosynthèse", "Prothèse", a=["Clou centromédullaire du fémur", "Plaque vissée du radius", "Fixateur externe du tibia"], b=["Prothèse totale de hanche", "Prothèse totale de genou", "Prothèse cervicocéphalique"])))
C(Carte("prot-consolidation", "362-02", "mecanismes", "Consolidation osseuse", "order", 2,
    "Classe les étapes de la consolidation osseuse secondaire.",
    ["Hématome inflammatoire, cal mou, cal dur, remodelage"],
    ["Cal", "Délais"],
    "Consolidation normale et pathologique",
    "Consolidation secondaire (avec cal) : phase inflammatoire (hématome fracturaire, cellules inflammatoires), cal mou fibrocartilagineux, cal dur osseux (ossification), remodelage sur des mois. Délais habituels : environ 6 semaines au membre supérieur, 3 mois au membre inférieur (plus au tibia). Consolidation pathologique : retard de consolidation (délai dépassé), pseudarthrose (absence de consolidation au double du délai habituel, souvent 6 mois), cal vicieux (consolidation en mauvaise position). Facteurs de risque : tabac, diabète, dénutrition, fracture ouverte, infection, instabilité, mauvaise vascularisation, corticoïdes.",
    SOFCOT, saisie=ordre("Hématome et inflammation", "Cal mou fibrocartilagineux", "Cal dur osseux", "Remodelage")))
C(Carte("prot-osteo-compl", "362-03", "complications", "Complications des ostéosynthèses", "sort", 2,
    "Complication précoce ou tardive d’une ostéosynthèse ?",
    ["Précoces : infection, hématome, syndrome des loges ; tardives : pseudarthrose, cal vicieux, rupture"],
    ["Démontage", "Pseudarthrose"],
    "Complications",
    "Complications précoces : infection du site opératoire, hématome, désunion cicatricielle, lésion vasculaire ou nerveuse, syndrome des loges, thrombose veineuse et embolie pulmonaire, défaut de réduction ou démontage précoce. Complications tardives : retard de consolidation et pseudarthrose, cal vicieux, rupture ou migration du matériel, infection chronique (ostéite), syndrome douloureux régional complexe, gêne liée au matériel.",
    SOFCOT, saisie=tri("Précoce", "Tardive", a=["Hématome du site opératoire", "Syndrome des loges", "Infection précoce du site opératoire"], b=["Pseudarthrose", "Cal vicieux", "Rupture de la plaque"])))
C(Carte("prot-osteo-urgent", "362-04", "prises-en-charge", "Complications urgentes des ostéosynthèses", "multi", 1,
    "Quels éléments font suspecter une infection précoce d’ostéosynthèse ?",
    ["Douleur croissante, fièvre, écoulement, désunion de cicatrice, CRP élevée"],
    ["Cicatrice", "Reprise chirurgicale"],
    "Complications urgentes",
    "Une infection précoce du site opératoire se manifeste par une douleur croissante, une inflammation et un écoulement de la cicatrice (le signe le plus évocateur), une désunion, une fièvre, une CRP qui remonte après sa baisse postopératoire attendue. Elle impose un avis chirurgical urgent : prélèvements per opératoires profonds (et non un écouvillon superficiel), lavage et débridement, puis antibiothérapie adaptée. Pas d’antibiotique à l’aveugle avant les prélèvements.",
    SPILF, saisie=multiple("+Écoulement de la cicatrice", "+Douleur croissante", "+Fièvre", "+CRP qui réaugmente", "Antibiotique probabiliste avant prélèvement", "Cicatrice sèche indolore")))
C(Carte("prot-osteo-imagerie", "362-04", "imagerie", "Bilan d’une complication d’ostéosynthèse", "match", 2,
    "Associe chaque suspicion de complication à l’examen adapté.",
    ["Démontage : radiographie ; collection : échographie ; thrombose : écho-Doppler"],
    ["Radiographie", "Doppler"],
    "Imagerie",
    "Devant une complication d’ostéosynthèse : radiographies standard (démontage, déplacement secondaire, rupture du matériel, consolidation), échographie (collection, hématome), écho-Doppler veineux (thrombose), angioscanner ou Doppler artériel (lésion vasculaire), scanner (consolidation, pseudarthrose), mesure des pressions de loge si doute clinique. Biologie : NFS, CRP, hémocultures si fièvre.",
    SOFCOT, saisie=appariement(("Démontage du matériel", "Radiographie standard"), ("Collection sous la cicatrice", "Échographie"), ("Douleur du mollet après ostéosynthèse tibiale", "Écho-Doppler veineux"), ("Doute sur une pseudarthrose", "Scanner"))))
C(Carte("prot-compl", "362-05", "complications", "Complications des prothèses", "multi", 2,
    "Quelles sont les complications des prothèses articulaires ?",
    ["Luxation, infection, descellement, fracture périprothétique, usure, thrombose"],
    ["Usure", "Complications mécaniques"],
    "Complications",
    "Complications des prothèses : luxation (surtout la prothèse de hanche), infection (précoce, retardée ou tardive hématogène), descellement aseptique (usure du couple de frottement et ostéolyse), fracture périprothétique, usure, thrombose veineuse et embolie pulmonaire, inégalité de longueur, ossifications hétérotopiques, raideur (genou), lésion nerveuse (nerf sciatique).",
    SOFCOT, saisie=multiple("+Luxation", "+Infection", "+Descellement aseptique", "+Fracture périprothétique", "+Thrombose veineuse", "Pseudarthrose")))
C(Carte("prot-luxation", "362-06", "prises-en-charge", "Luxation de prothèse de hanche", "single", 1,
    "Douleur brutale et membre raccourci en rotation interne après PTH : conduite ?",
    ["Radiographie puis réduction en urgence"],
    ["Flexion-adduction", "Anesthésie"],
    "Luxation",
    "La luxation de prothèse totale de hanche survient souvent dans les premiers mois, lors d’un mouvement de flexion-adduction-rotation interne (voie postérieure). Elle donne une douleur brutale, une impotence, un membre raccourci et en rotation. Radiographie de la hanche et du bassin, examen vasculonerveux (nerf sciatique), puis réduction en urgence sous anesthésie générale, et recherche d’une cause (malposition des implants). On éduque le patient sur les positions à éviter.",
    SOFCOT, saisie=unique("+Radiographie puis réduction", "Antalgique et rééducation", "IRM de hanche programmée", "Ponction articulaire immédiate")))
C(Carte("prot-infection", "362-06", "prises-en-charge", "Infection sur prothèse", "truefalse", 1,
    "Suspicion d’infection sur prothèse : vrai ou faux ?",
    ["Ponction avant antibiotique, avis chirurgical urgent"],
    ["Ponction", "Pas d’antibiotique à l’aveugle"],
    "Infection de prothèse",
    "Toute douleur persistante ou inexpliquée sur prothèse doit faire évoquer une infection. Signes : douleur, fièvre, inflammation ou écoulement de cicatrice, fistule (signe certain), CRP élevée. On réalise une ponction articulaire avant toute antibiothérapie (cytologie, culture prolongée), des hémocultures si fièvre, des radiographies (descellement), et on demande un avis chirurgical urgent en centre de référence : lavage avec conservation de la prothèse si infection précoce (moins de 3 à 4 semaines), sinon changement de prothèse. Pas d’antibiotique à l’aveugle, qui décapite les prélèvements.",
    SPILF, saisie=vrai_faux("V Une fistule est un signe certain d’infection | Une fistule est sans valeur diagnostique", "V La ponction est faite avant tout antibiotique | La ponction est faite après une première dose d’antibiotique", "V Un lavage précoce peut permettre de garder la prothèse | Un lavage précoce impose le changement de prothèse", "F Une antibiothérapie probabiliste orale suffit en ville | Une antibiothérapie probabiliste orale en ville est à éviter", "F Une CRP normale élimine une infection chronique | Une CRP normale n’élimine pas une infection chronique")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "prot-def": "edn-362-01-v58",
    "prot-consolidation": "lot-362-02",
    "prot-osteo-compl": "lot-362-03",
    "prot-osteo-urgent": "lot-362-04",
    "prot-compl": "lot-362-05",
    "prot-luxation": "lot-362-06"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("prot-v-osteo", "362-04", "complications", "Complication d’une ostéosynthèse", "single", 6,
    "Ostéosynthèse récente, cicatrice rouge et écoulement, fièvre. Évoquer ?",
    ["Infection précoce"],
    ["Cicatrice", "Matériel", "Reprise"],
    "Urgence chirurgicale",
    "Complications urgentes des ostéosynthèses : infection précoce (douleur croissante, fièvre, écoulement, désunion : reprise chirurgicale, prélèvements, antibiothérapie), démontage ou déplacement (radiographie), syndrome des loges, thrombose, hématome.",
    SPILF, saisie=unique("+Infection précoce", "Cicatrisation normale", "Allergie au métal", "Fracture de fatigue")))
C(Carte("prot-v-lux", "362-06", "complications", "Complications des prothèses", "truefalse", 6,
    "Complications urgentes d’une prothèse : vrai ou faux ?",
    ["Luxation, infection, ponction avant antibiotique"],
    ["Rotation", "Liquide", "Avis"],
    "Urgences",
    "Complications urgentes des prothèses : luxation (douleur brutale, raccourcissement : radiographie puis réduction en urgence), infection (ponction articulaire avant tout antibiotique, avis chirurgical urgent), fracture périprothétique, thrombose. Pas d’antibiotique à l’aveugle.",
    SOFCOT, saisie=vrai_faux("V La ponction articulaire précède l’antibiotique | L’antibiotique précède la ponction articulaire",
                             "V Une luxation de PTH se réduit en urgence | Une luxation de PTH se réduit à distance",
                             "F Une prothèse infectée relève d’antibiotiques à l’aveugle | Une prothèse infectée relève d’un avis chirurgical")))
C(Carte("prot-v-def", "362-01", "prises-en-charge", "Ostéosynthèse et prothèse", "single", 6,
    "Remplacement d’une articulation par un implant ?",
    ["Prothèse"],
    ["Arthroplastie", "Articulation", "Implant"],
    "Remplacer",
    "Ostéosynthèse : fixation d’une fracture par du matériel (plaque, vis, clou, broches, fixateur) jusqu’à consolidation. Prothèse (arthroplastie) : remplacement d’une articulation, totale ou partielle, par un implant.",
    SOFCOT, saisie=unique("+Prothèse", "Ostéosynthèse", "Arthrodèse", "Ostéotomie")))
C(Carte("prot-w-ost1", "362-04", "complications", "Complications urgentes des ostéosynthèses", "single", 6,
    "Ostéosynthèse de jambe, douleur croissante à l’étirement passif : diagnostic ?",
    ["Syndrome des loges"],
    ["Pression", "Aponévrotomie", "Ischémie"],
    "Urgence chirurgicale",
    "Complications urgentes après ostéosynthèse : syndrome des loges (douleur croissante, majorée à l’étirement passif, tension, troubles sensitifs : aponévrotomie urgente), infection précoce, thrombose veineuse, déplacement secondaire, lésion vasculonerveuse.",
    SOFCOT, saisie=unique("+Syndrome des loges", "Pseudarthrose", "Cal vicieux", "Algodystrophie de la phase froide")))
C(Carte("prot-w-ost2", "362-04", "biologie", "Complications urgentes des ostéosynthèses", "single", 6,
    "Infection précoce d’ostéosynthèse suspectée : prélèvement de référence ?",
    ["Prélèvements peropératoires"],
    ["Bloc", "Plusieurs sites", "Culture prolongée"],
    "Documentation",
    "Infection précoce d’ostéosynthèse (cicatrice inflammatoire, écoulement, fièvre, CRP élevée) : reprise chirurgicale urgente avec prélèvements peropératoires multiples (≥ 3-5) avant antibiothérapie ; pas d’écouvillonnage superficiel.",
    SPILF, saisie=unique("+Prélèvements peropératoires", "Écouvillonnage de la cicatrice", "Hémocultures seules", "Prélèvement de l’écoulement superficiel")))
C(Carte("prot-w-pr1", "362-06", "complications", "Complications urgentes des prothèses", "single", 6,
    "Prothèse de hanche, douleur brutale, membre raccourci en rotation : diagnostic ?",
    ["Luxation"],
    ["Mouvement", "Radiographie", "Réduction"],
    "Complication mécanique",
    "Complications urgentes des prothèses : luxation (radiographie, réduction sous anesthésie), infection aiguë, thrombose veineuse, fracture périprothétique, hématome.",
    SOFCOT, saisie=unique("+Luxation", "Descellement aseptique", "Usure du polyéthylène", "Ossification hétérotopique tardive")))
C(Carte("prot-w-pr2", "362-06", "prises-en-charge", "Complications urgentes des prothèses", "single", 6,
    "Prothèse de genou fébrile et douloureuse : antibiotique avant prélèvement ?",
    ["Non, sauf sepsis grave"],
    ["Documentation", "Ponction", "Microbiologie"],
    "Règle clé",
    "Suspicion d’infection de prothèse : ponction articulaire ou prélèvements peropératoires avant tout antibiotique (sauf sepsis grave) ; avis d’un centre de référence (CRIOAc). Infection précoce : lavage, synovectomie, changement des pièces mobiles.",
    SPILF, saisie=unique("+Non, sauf sepsis grave", "Oui, d’emblée", "Oui, par voie orale", "Non, sauf douleur intense")))
C(Carte("prot-w-def", "362-01", "maladies", "Définitions", "single", 6,
    "Ostéosynthèse : définition ?",
    ["Fixation d’une fracture par matériel"],
    ["Vis", "Plaque", "Consolidation"],
    "Définition",
    "Ostéosynthèse : fixation chirurgicale des fragments osseux par du matériel (vis, plaque, clou, broches, fixateur externe) jusqu’à consolidation. Prothèse (arthroplastie) : remplacement d’une articulation par un implant.",
    SOFCOT, saisie=unique("+Fixation d’une fracture par matériel", "Remplacement d’une articulation", "Greffe osseuse", "Immobilisation plâtrée prolongée sans chirurgie")))
C(Carte("prot-w-ost3", "362-03", "complications", "Complications des ostéosynthèses", "single", 6,
    "Absence de consolidation d’une fracture à 6 mois : terme ?",
    ["Pseudarthrose"],
    ["Retard", "Mobilité", "Foyer"],
    "Complication tardive",
    "Complications tardives des ostéosynthèses : retard de consolidation, pseudarthrose (absence de consolidation à 6 mois), cal vicieux, infection chronique, démontage ou rupture du matériel, SDRC, raideur.",
    SOFCOT, saisie=unique("+Pseudarthrose", "Cal vicieux", "Syndrome des loges", "Fracture de fatigue sur matériel")))
C(Carte("prot-w-pr3", "362-05", "complications", "Complications des prothèses", "single", 6,
    "Prothèse ancienne, douleur d’appui progressive, liseré radiologique : diagnostic ?",
    ["Descellement"],
    ["Interface", "Os-ciment", "Usure"],
    "Complication tardive",
    "Complications tardives des prothèses : descellement aseptique (liseré à l’interface os-implant), usure, infection chronique (à éliminer devant tout descellement), fracture périprothétique, ossifications hétérotopiques.",
    SOFCOT, saisie=unique("+Descellement", "Luxation", "Hématome", "Thrombose veineuse profonde du mollet")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("prot-x-in1", "362-04", "biologie", "Infection d’ostéosynthèse", "truefalse", 5,
    "Infection précoce d’ostéosynthèse : vrai ou faux ?",
    ["Vrai"],
    ["CRP", "Prélèvements", "Antibiotiques"],
    "Diagnostic",
    "Une CRP qui remonte après sa baisse postopératoire attendue fait suspecter une infection. Diagnostic par prélèvements peropératoires profonds multiples, et non un écouvillon superficiel ; pas d’antibiotique à l’aveugle avant les prélèvements.",
    SPILF, saisie=vrai_faux("V Une CRP qui remonte après sa baisse est suspecte | Une CRP qui remonte après sa baisse est attendue",
                         "F Un écouvillon de la cicatrice suffit au diagnostic | Un écouvillon de la cicatrice ne suffit pas",
                         "V Les antibiotiques attendent les prélèvements | Les antibiotiques précèdent les prélèvements")))
C(Carte("prot-x-in2", "362-04", "prises-en-charge", "Infection d’ostéosynthèse", "order", 5,
    "Infection précoce d’ostéosynthèse : ordonne la prise en charge.",
    ["Avis chirurgical urgent"],
    ["Bloc", "Bactériologie", "Traitement"],
    "Séquence",
    "Infection précoce d’ostéosynthèse : avis chirurgical urgent, reprise chirurgicale avec lavage et prélèvements peropératoires profonds multiples, puis antibiothérapie probabiliste après prélèvements, adaptée ensuite aux cultures.",
    SPILF, saisie=ordre("Avis chirurgical urgent", "Reprise avec prélèvements profonds multiples", "Antibiothérapie après prélèvements", "Adaptation aux cultures")))
C(Carte("prot-x-lo1", "362-04", "complications", "Syndrome des loges", "multi", 5,
    "Syndrome des loges après ostéosynthèse : signes et conduite ?",
    ["Douleur majorée à l’étirement passif", "Loge tendue", "Mesure des pressions si doute", "Aponévrotomie en urgence"],
    ["Muscle", "Pression", "Chirurgie"],
    "Décharge",
    "Syndrome des loges : douleur disproportionnée, majorée à l’étirement passif des muscles, loge tendue, paresthésies ; mesure des pressions de loge si doute clinique ; aponévrotomie de décharge en urgence. Les pouls sont souvent conservés.",
    SOFCOT, saisie=multiple("+Douleur majorée à l’étirement passif", "+Loge tendue", "+Mesure des pressions si doute", "+Aponévrotomie en urgence", "Abolition des pouls distaux", "Surélévation et glace prolongées")))
C(Carte("prot-x-cx1", "362-04", "complications", "Complications des ostéosynthèses", "match", 5,
    "Associe chaque complication d’ostéosynthèse au signe d’alerte.",
    ["Déplacement secondaire : déformation"],
    ["Os", "Vaisseau", "Veine"],
    "Signes d’alerte",
    "Complications des ostéosynthèses : infection (douleur, fièvre, écoulement), syndrome des loges, déplacement secondaire ou démontage (déformation, radiographie), lésion vasculaire ou nerveuse (ischémie, déficit), thrombose veineuse profonde.",
    SOFCOT, saisie=appariement(("Déplacement secondaire", "Déformation du membre"), ("Lésion vasculaire", "Pied froid et pâle"), ("Thrombose veineuse profonde", "Mollet douloureux"))))

# --- couverture 2026-12 (vague 2) ---
C(Carte("prot-y-ur1", "362-06", "complications", "Luxation de PTH", "truefalse", 5,
    "Luxation de prothèse totale de hanche : vrai ou faux ?",
    ["Vrai"],
    ["Délai", "Mouvement", "Éducation"],
    "Luxation",
    "La luxation de PTH survient souvent dans les premiers mois (voie postérieure surtout), lors d’un mouvement de flexion-adduction-rotation interne ; douleur brutale, impotence, membre raccourci. On éduque le patient sur les positions à éviter.",
    SOFCOT, saisie=vrai_faux("V Elle survient surtout dans les premiers mois | Elle survient surtout après 20 ans",
                             "V La flexion-adduction-rotation interne est à risque | L’extension en rotation externe est la position à risque après voie postérieure",
                             "V On éduque le patient sur les positions à éviter | L’éducation du patient est inutile")))
C(Carte("prot-y-ur2", "362-06", "prises-en-charge", "Infection précoce", "single", 6,
    "Infection de prothèse de moins de 4 semaines, implant stable : traitement chirurgical ?",
    ["Lavage et changement des pièces mobiles"],
    ["Conservation", "Précoce", "Débridement"],
    "Chirurgie",
    "Infection précoce (< 3 à 4 semaines) ou hématogène aiguë : lavage-débridement avec changement des pièces mobiles et conservation de l’implant, prélèvements peropératoires avant tout antibiotique.",
    SPILF, saisie=unique("+Lavage et changement des pièces mobiles", "Antibiothérapie orale isolée à domicile", "Abstention et surveillance clinique simple", "Amputation de première intention")))
C(Carte("prot-y-ur3", "362-06", "biologie", "Prélèvements", "single", 5,
    "Suspicion d’infection de prothèse, patient stable : quand débuter l’antibiotique ?",
    ["Après les prélèvements profonds"],
    ["Documentation", "Ponction", "Bloc"],
    "Microbiologie",
    "Hors sepsis grave, aucun antibiotique avant la ponction articulaire ou les prélèvements peropératoires multiples, pour documenter le germe ; avis chirurgical urgent.",
    SPILF, saisie=unique("+Après les prélèvements profonds", "Avant la ponction, dès l’arrivée", "Après la cicatrisation complète", "Après trois mois de surveillance")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("prot-q-def1", "362-01", "methodologie", "Ablation du matériel", "truefalse", 4,
    "Ostéosynthèse et prothèse : vrai ou faux ?",
    ["Deux finalités distinctes"],
    ["Matériel", "Consolidation"],
    "Distinction",
    "L’ostéosynthèse est la fixation chirurgicale des fragments osseux par du matériel (plaque, vis, clou) pour permettre la consolidation en bonne position ; le matériel peut être retiré après consolidation ; la prothèse remplace une articulation (ou une partie d’os) de façon définitive.",
    SOFCOT, saisie=vrai_faux("V Le matériel d’ostéosynthèse peut être retiré après consolidation | Le matériel d’ostéosynthèse reste en place à vie",
                             "V La prothèse remplace une articulation | La prothèse fixe une fracture",
                             "F L’ostéosynthèse remplace l’os fracturé | L’ostéosynthèse maintient les fragments osseux")))
C(Carte("prot-q-def2", "362-01", "methodologie", "Types de matériel", "single", 4,
    "Fracture diaphysaire du fémur de l’adulte : matériel d’ostéosynthèse usuel ?",
    ["Clou centromédullaire"],
    ["Canal", "Diaphyse", "Verrouillé"],
    "Matériel",
    "Le clou centromédullaire verrouillé est le traitement de référence des fractures diaphysaires du fémur de l’adulte ; plaques et vis pour les fractures articulaires.",
    SOFCOT, saisie=unique("+Clou centromédullaire", "Prothèse totale de hanche", "Plâtre cruropédieux", "Traction prolongée")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("prot-f-cpl1", "362-05", "complications", "Prothèse : usure", "single", 6,
    "Complication tardive liée au frottement des surfaces articulaires prothétiques ?",
    ["Usure avec descellement"],
    ["Débris", "Ostéolyse"],
    "Mécanisme",
    "Complications tardives des prothèses : descellement aseptique (liseré à l’interface os-implant, douleur d’appui), usure du couple de frottement (débris, ostéolyse), infection tardive hématogène, fracture périprothétique, luxation.",
    SOFCOT, saisie=unique("+Usure avec descellement", "Thrombose veineuse", "Hématome du site opératoire", "Paralysie du nerf sciatique")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("prot-e-sdrc1", "362-03", "complications", "Ostéosynthèse : douleur régionale", "single", 4,
    "Après ostéosynthèse de poignet : douleur, œdème, troubles vasomoteurs : complication ?",
    ["SDRC"],
    ["Algodystrophie", "Sympathique", "Rééducation"],
    "Complication",
    "Complications des ostéosynthèses : précoces (infection, hématome, syndrome des loges, déplacement), tardives (pseudarthrose : absence de consolidation à 6 mois, cal vicieux, syndrome douloureux régional complexe, gêne liée au matériel).",
    SOFCOT, saisie=unique("+SDRC", "Pseudarthrose", "Cal vicieux", "Syndrome des loges")))
C(Carte("prot-e-mat1", "362-03", "complications", "Gêne liée au matériel", "single", 3,
    "Ostéosynthèse consolidée, plaque saillante douloureuse : conduite possible ?",
    ["Ablation du matériel"],
    ["Consolidation", "Gêne", "Chirurgie"],
    "Conduite",
    "Une gêne liée au matériel après consolidation peut justifier son ablation.",
    SOFCOT, saisie=unique("+Ablation du matériel", "Greffe osseuse", "Amputation", "Immobilisation plâtrée")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("prot-m-cons1", "362-02", "seuils", "Délais de consolidation", "match", 4,
    "Associer situation et délai",
    ["Associer"],
    ["Os", "Cal"],
    "Délais habituels",
    "Délais habituels : environ 6 semaines au membre supérieur, 3 mois au membre inférieur ; retard de consolidation au-delà ; pseudarthrose : absence de consolidation au double du délai habituel ; cal vicieux : consolidation en mauvaise position.",
    SOFCOT, saisie=appariement(("Membre supérieur", "≈ 6 semaines"), ("Membre inférieur", "≈ 3 mois"), ("Pseudarthrose", "Double du délai"))))
C(Carte("prot-m-cons2", "362-02", "complications", "Cal vicieux", "single", 4,
    "Consolidation en mauvaise position : terme ?",
    ["Cal vicieux"],
    ["Axe", "Rotation"],
    "Pathologique",
    "Cal vicieux : consolidation en mauvaise position (angulation, rotation, raccourcissement) ; pseudarthrose : absence de consolidation.",
    SOFCOT, saisie=unique("+Cal vicieux", "Pseudarthrose", "Retard de consolidation", "Algodystrophie")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("prot-s2-cpl1", "362-05", "complications", "Prothèses : complications tardives", "multiple", 3,
    "Complications tardives d’une prothèse articulaire ?",
    ["Descellement", "Infection hématogène", "Luxation", "Fracture périprothétique"],
    ["Prothèse", "Hanche"],
    "Tardives",
    "Complications tardives des prothèses : descellement aseptique (liseré à l’interface os-implant), infection tardive hématogène (porte d’entrée dentaire, urinaire), luxation (surtout la prothèse de hanche), fracture périprothétique, usure. Précoces : hématome, infection, TVP et embolie pulmonaire, inégalité de longueur, paralysie nerveuse.",
    SOFCOT, saisie=multiple("+Descellement", "+Infection hématogène", "+Luxation", "+Fracture périprothétique", "Algodystrophie de la main opposée", "Ostéonécrose controlatérale")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("prot-u2-ost1", "362-03", "complications", "Complications des ostéosynthèses", "multiple", 2,
    "Complications des ostéosynthèses ?",
    ["Infection du site opératoire", "Pseudarthrose", "Syndrome douloureux régional complexe", "Gêne liée au matériel"],
    ["Chirurgie", "Fracture"],
    "Complications",
    "Complications : infection du site opératoire, désunion cicatricielle, lésion vasculaire ou nerveuse, déplacement secondaire, cal vicieux, pseudarthrose (absence de consolidation à 6 mois), syndrome douloureux régional complexe, thrombose veineuse. Une gêne liée au matériel après consolidation peut justifier son ablation.",
    SOFCOT, saisie=multiple("+Infection du site opératoire", "+Pseudarthrose", "+Syndrome douloureux régional complexe", "+Gêne liée au matériel", "Ostéoporose généralisée", "Hyperthyroïdie")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("prot-x2-con1", "362-02", "mecanismes", "Consolidation osseuse pathologique", "match", 2,
    "Associer chaque anomalie de consolidation à sa définition.",
    ["Appariement"],
    ["Os", "Fracture"],
    "Délais",
    "Consolidation secondaire normale (cal) : hématome, cal mou, cal dur, remodelage ; délais habituels ≈ 6 semaines au membre supérieur, 3 mois au membre inférieur. Retard de consolidation au-delà du délai habituel, pseudarthrose : absence de consolidation au double du délai habituel, cal vicieux : consolidation en mauvaise position.",
    SOFCOT, saisie=appariement(("Retard de consolidation", "Au-delà du délai habituel"), ("Pseudarthrose", "Absence au double du délai"), ("Cal vicieux", "Mauvaise position"))))

# --- couverture 2026-12 (vague 32) ---
C(Carte("prot-z2-lux1", "362-06", "prises-en-charge", "Luxation de prothèse de hanche", "multiple", 2,
    "Luxation de prothèse de hanche : éléments de la prise en charge ?",
    ["Examen du nerf sciatique", "Radiographie", "Recherche d’une cause"],
    ["Prothèse", "Hanche"],
    "Luxation",
    "Luxation de prothèse : douleur brutale, membre raccourci en rotation ; examen vasculonerveux (nerf sciatique), radiographie, réduction sous anesthésie générale au bloc, et recherche d’une cause (malposition, instabilité). Infection précoce (< 3 à 4 semaines) avec implant stable : lavage, synovectomie, changement des pièces mobiles.",
    SOFCOT, saisie=multiple("+Examen du nerf sciatique", "+Radiographie", "+Recherche d’une cause", "Rééducation immédiate sans réduction", "Attendre 1 semaine")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("prot-b3-ost1", "362-04", "complications", "Ostéosynthèse : syndrome des loges", "truefalse", 2,
    "Syndrome des loges après ostéosynthèse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Loges", "Chirurgie"],
    "Loges",
    "Complications urgentes des ostéosynthèses : infection précoce (douleur croissante, cicatrice inflammatoire, écoulement, fièvre : reprise chirurgicale avec prélèvements puis antibiothérapie adaptée ensuite aux cultures), syndrome des loges (douleur à l’étirement passif, le signe le plus évocateur, troubles sensitifs ; les pouls sont souvent conservés), déplacement secondaire, thrombose veineuse.",
    SOFCOT, saisie=vrai_faux("V Pouls souvent conservés | Pouls abolis précocement", "V Douleur à l’étirement passif | Douleur calmée à l’étirement", "V Troubles sensitifs possibles | Sensibilité préservée")))

# --- couverture 2026-12 (vague 35) ---

# --- couverture 2026-12 (vague 38) ---

# --- couverture 2026-12 (vague 40) ---
C(Carte("prot-h3-cplx1", "362-05", "complications", "Prothèses articulaires : complications tardives", "multiple", 2,
    "Prothèse articulaire : complications tardives ?",
    ["Liseré à l’interface os-implant", "Usure du couple de frottement", "Infection hématogène d’origine dentaire"],
    ["Hanche", "Prothèse"],
    "Tardives",
    "Complications tardives des prothèses : descellement (liseré à l’interface os-implant), usure du couple de frottement, luxation (surtout la prothèse de hanche), infection tardive hématogène (porte d’entrée dentaire), fracture périprothétique ; précoces : embolie pulmonaire, inégalité de longueur.",
    SOFCOT, saisie=multiple("+Liseré à l’interface os-implant", "+Usure du couple de frottement", "+Infection hématogène d’origine dentaire", "Algodystrophie à 10 ans", "Hyperthyroïdie")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("prot-l3-urg1", "362-06", "complications", "Prothèses : complications urgentes", "match", 2,
    "Associer chaque complication de prothèse à sa prise en charge ou son signe",
    ["Appariement"],
    ["Prothèse", "Hanche"],
    "Urgences",
    "Luxation de prothèse de hanche : douleur brutale, membre raccourci en rotation, réduction en urgence sous anesthésie générale ; infection précoce (moins de 3 à 4 semaines, écoulement de cicatrice, fièvre) : lavage-débridement avec changement des pièces mobiles et antibiothérapie adaptée aux prélèvements ; toute douleur persistante fait rechercher une infection, un descellement, une malposition des implants ; fracture périprothétique.",
    SOFCOT, saisie=appariement(("Luxation", "Réduction sous anesthésie générale"), ("Infection précoce", "Lavage-débridement, pièces mobiles changées"), ("Écoulement de cicatrice", "Infection à évoquer"), ("Membre raccourci en rotation", "Luxation"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("prot-n3-comp1", "362-05", "complications", "Prothèses : complications", "match", 2,
    "Associer chaque complication de prothèse articulaire à son délai ou signe",
    ["Appariement"],
    ["Prothèse", "Hanche"],
    "Complications",
    "Complications précoces : thrombose veineuse et embolie pulmonaire, luxation (surtout la prothèse de hanche), infection, hématome, inégalité de longueur ; tardives : descellement aseptique (liseré à l’interface os-implant), usure, infection hématogène (porte d’entrée dentaire ou urinaire), fracture périprothétique, ossifications hétérotopiques.",
    SOFCOT, saisie=appariement(("Liseré à l’interface os-implant", "Descellement"), ("Raccourcissement et rotation externe brutale", "Luxation"), ("Fièvre après soins dentaires", "Infection hématogène"), ("Mollet douloureux postopératoire", "Thrombose veineuse"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("prot-o3-inf1", "362-05", "complications", "Infection de prothèse articulaire", "truefalse", 2,
    "Infection de prothèse articulaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Prothèse", "Infection"],
    "Infection",
    "Infection de prothèse : précoce (< 1 mois, contamination peropératoire, staphylocoque doré), retardée (3 mois à 2 ans, germes peu virulents : staphylocoques à coagulase négative, Cutibacterium), tardive hématogène (porte d’entrée dentaire, urinaire, cutanée) ; douleur persistante, fistule (preuve de l’infection), descellement ; ponction articulaire avant antibiotique, prise en charge médico-chirurgicale en centre de référence.",
    SPILF, saisie=vrai_faux("V Fistule : signe d’infection | Fistule : sans valeur", "V Ponction avant antibiotique | Antibiotique avant ponction", "F Infection tardive sans porte d’entrée | Infection tardive hématogène")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("prot-q3-del1", "362-05", "complications", "Prothèse : complications selon le délai", "match", 2,
    "Prothèse articulaire : relier chaque tableau à la complication",
    ["Appariement"],
    ["Articulation", "Implant"],
    "Complications",
    "Complications des prothèses : luxation (surtout la prothèse de hanche), infection précoce (< 1 mois, staphylocoque doré), retardée (3 mois à 2 ans, staphylocoques à coagulase négative) ou tardive hématogène, descellement aseptique (douleur d’appui progressive, liseré radiologique), usure ; prise en charge médico-chirurgicale en centre de référence pour les infections.",
    SOFCOT, saisie=appariement(("Infection retardée, 3 mois à 2 ans", "Staphylocoques à coagulase négative"), ("Douleur d’appui progressive, liseré à la radio", "Descellement"), ("Prothèse de hanche après mouvement forcé", "Luxation"), ("Fièvre et écoulement au 10e jour", "Infection précoce"))))

# --- couverture 2026-12 (vague 50) ---
C(Carte("prot-r3-inf1", "362-06", "complications", "Prothèse douloureuse : infection", "unique", 2,
    "Prothèse articulaire restant douloureuse : complication à rechercher systématiquement ?",
    ["Infection"],
    ["Prothèse", "Douleur"],
    "Complication",
    "Complications urgentes des prothèses : luxation (douleur brutale, attitude vicieuse, réduction sous anesthésie), infection (précoce si moins de 3 à 4 semaines : lavage, changement des pièces mobiles), fracture périprothétique, malposition des implants, complications thromboemboliques ; toute douleur persistante fait rechercher une infection.",
    SOFCOT, saisie=unique("+Infection", "Allergie au métal", "Fracture du cotyle controlatéral", "Ostéonécrose")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-362-01", "362-01", "maladies", "Prothèse et ostéosynthèse", "unique", 4,
    "Matériel fixé à l’extérieur de la peau par des broches : quel nom ?",
    ["Fixateur externe"],
    ["Fracture ouverte", "Polytraumatisé"],
    "Diagnostic",
    "Fixation temporaire ou définitive des fractures ouvertes graves.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Fixateur externe", "Clou verrouillé", "Broche centromédullaire", "Prothèse totale")))
C(Carte("v70-362-02", "362-01", "maladies", "Prothèse et ostéosynthèse", "unique", 5,
    "Remplacement de la seule tête fémorale : quel nom d’implant ?",
    ["Prothèse intermédiaire"],
    ["Cotyle conservé", "Sujet âgé peu actif"],
    "Diagnostic",
    "Hémiarthroplastie : cotyle natif conservé.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Prothèse intermédiaire", "Prothèse totale", "Clou centromédullaire court", "Vis-plaque")))
C(Carte("v70-362-03", "362-01", "maladies", "Prothèse et ostéosynthèse", "unique", 5,
    "Prothèse unicompartimentale du genou : que remplace-t-elle ?",
    ["Un seul compartiment"],
    ["Arthrose localisée", "Ligaments intacts"],
    "Diagnostic",
    "Compartiment fémorotibial médial ou latéral isolé.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Un seul compartiment", "La rotule seule", "La surface de la rotule", "Les ligaments")))
C(Carte("v70-362-04", "362-04", "complications", "Prothèse et ostéosynthèse", "unique", 4,
    "Pression intramusculaire dans un syndrome des loges : quel delta impose l’aponévrotomie ?",
    ["< 30 mmHg"],
    ["PAD moins pression de loge", "Clinique d’abord"],
    "Seuil",
    "Pression de perfusion (PAD − loge) < 30 mmHg.",
    ("SPILF-SOFCOT 2009, actualisation CRIOAc · Infections ostéoarticulaires sur matériel", "https://www.infectiologie.com"), saisie=unique("+< 30 mmHg", "< 100 mmHg", "< 80 mmHg", "< 5 mmHg")))
C(Carte("v70-362-05", "362-04", "complications", "Prothèse et ostéosynthèse", "unique", 5,
    "Fracture du fémur, confusion et pétéchies à J2 : quelle complication ?",
    ["Embolie graisseuse"],
    ["Hypoxémie", "Fixation précoce"],
    "Repère",
    "Triade respiratoire, neurologique, cutanée à 24-72 h.",
    ("SPILF-SOFCOT 2009, actualisation CRIOAc · Infections ostéoarticulaires sur matériel", "https://www.infectiologie.com"), saisie=unique("+Embolie graisseuse", "Méningococcémie", "Fat pad syndrome", "CIVD")))
C(Carte("v70-362-06", "362-06", "complications", "Prothèse et ostéosynthèse", "unique", 4,
    "Luxation postérieure de prothèse de hanche : quel mouvement est interdit au patient ?",
    ["Croiser les jambes"],
    ["Flexion au-delà de 90°", "Rotation interne"],
    "Complication",
    "Flexion-adduction-rotation interne : luxation postérieure.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Croiser les jambes", "S’asseoir haut", "Marcher", "Dormir sur le dos")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-362-07", "362-01", "prises-en-charge", "Chirurgie orthopédique", "unique", 5,
    "Bloquer définitivement une articulation : quelle intervention ?",
    ["Arthrodèse"],
    ["Fusion des surfaces", "Douleur supprimée"],
    "Prise en charge",
    "Mobilité perdue mais appui indolore.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Arthrodèse", "Arthroplastie", "Ostéotomie", "Arthrolyse")))
C(Carte("v70-362-08", "362-01", "prises-en-charge", "Chirurgie orthopédique", "unique", 5,
    "Couper un os pour corriger son axe : quel terme ?",
    ["Ostéotomie"],
    ["Genu varum", "Sujet encore jeune"],
    "Prise en charge",
    "Elle retarde la prothèse du genou.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Ostéotomie", "Arthrodèse", "Ostéosynthèse", "Ostéopénie")))
C(Carte("v70-362-09", "362-04", "prises-en-charge", "Embolie graisseuse", "unique", 6,
    "Prévenir l’embolie graisseuse d’une fracture du fémur : quelle mesure ?",
    ["Fixation précoce"],
    ["Première journée", "Immobilisation"],
    "Prise en charge",
    "L’héparine prévient la thrombose, pas l’embolie graisseuse.",
    ("SPILF-SOFCOT 2009, actualisation CRIOAc · Infections ostéoarticulaires sur matériel", "https://www.infectiologie.com"), saisie=unique("+Fixation précoce", "Héparine curative", "Corticoïde systématique", "Filtre cave")))
C(Carte("v70-362-10", "362-04", "prises-en-charge", "Infection d’ostéosynthèse", "unique", 8,
    "Infection précoce, matériel d’ostéosynthèse stable : que faire du matériel ?",
    ["Le garder"],
    ["Lavage chirurgical", "Fracture non consolidée"],
    "Prise en charge",
    "La stabilité favorise la consolidation ; ablation après.",
    ("SPILF-SOFCOT 2009, actualisation CRIOAc · Infections ostéoarticulaires sur matériel", "https://www.infectiologie.com"), saisie=unique("+Le garder", "Le retirer", "Le changer", "Le remplacer par un plâtre")))
C(Carte("v70-362-11", "362-06", "complications", "Prothèse de hanche", "unique", 7,
    "Chute sur prothèse de hanche bien emboîtée, cuisse déformée : quel diagnostic ?",
    ["Fracture périprothétique"],
    ["Fémur autour de la tige", "Sujet âgé"],
    "Complication",
    "Traitement : ostéosynthèse ou changement de tige.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Fracture périprothétique", "Luxation", "Descellement", "Infection")))
C(Carte("v70-362-12", "362-06", "complications", "Prothèse de hanche", "unique", 6,
    "Luxation postérieure de prothèse de hanche : quel nerf est menacé ?",
    ["Sciatique"],
    ["Releveurs du pied", "Avant et après réduction"],
    "Anatomie",
    "Tester la flexion dorsale de la cheville.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Sciatique", "Fémoral", "Obturateur", "Pudendal")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-362-13", "362-04", "complications", "Ostéosynthèse", "unique", 7,
    "Fracture de jambe opérée : à partir de quel délai parle-t-on de pseudarthrose ?",
    ["6 mois"],
    ["Consolidation absente", "Tabac favorisant"],
    "Échéance",
    "Rechercher une infection à bas bruit.",
    ("SPILF-SOFCOT 2009, actualisation CRIOAc · Infections ostéoarticulaires sur matériel", "https://www.infectiologie.com"), saisie=unique("+6 mois", "3 semaines", "6 semaines", "2 ans")))
C(Carte("v70-362-14", "362-04", "signes", "Ostéosynthèse", "unique", 7,
    "Loge de jambe en tension : où teste-t-on d’abord la sensibilité ?",
    ["Premier espace interdigital"],
    ["Nerf fibulaire profond", "Pouls conservé"],
    "Sémiologie",
    "Le pouls ne disparaît que tardivement.",
    ("SPILF-SOFCOT 2009, actualisation CRIOAc · Infections ostéoarticulaires sur matériel", "https://www.infectiologie.com"), saisie=unique("+Premier espace interdigital", "Face interne du genou", "Talon", "Région sacrée")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-362-15", "362-03", "complications", "Ostéosynthèse", "unique", 7,
    "Infection sur matériel : jusqu’à quand parle-t-on d’infection précoce ?",
    ["1 mois"],
    ["Lavage, matériel conservé", "Biofilm immature"],
    "Délai",
    "Au-delà : changement du matériel.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+1 mois", "6 mois", "1 an", "5 ans")))
C(Carte("v70-362-16", "362-03", "complications", "Ostéosynthèse", "unique", 7,
    "Pseudarthrose : quel facteur du mode de vie la favorise ?",
    ["Tabac"],
    ["Vascularisation réduite", "Retard de consolidation"],
    "Risque",
    "AINS prolongés discutés.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Tabac", "Lecture nocturne", "Végétarisme", "Natation")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-362-17", "362-06", "biologie", "Prothèse articulaire", "unique", 7,
    "Prothèse douloureuse : combien de prélèvements profonds pour la bactériologie ?",
    ["5"],
    ["Sans antibiotique depuis 14 jours", "Culture prolongée"],
    "Nombre",
    "Deux positifs au même germe peu virulent suffisent.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+5", "1", "2", "12")))
C(Carte("v70-362-18", "362-06", "mecanismes", "Prothèse articulaire", "unique", 7,
    "Prothèse de hanche en métal-métal : quel dosage sanguin surveiller ?",
    ["Cobalt et chrome"],
    ["Pseudotumeur", "Ostéolyse"],
    "Biologie",
    "Métallose des tissus voisins.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Cobalt et chrome", "Plomb et mercure", "Fer et zinc", "Cuivre et iode")))
C(Carte("v71-362-01", "362-01", "prises-en-charge", "Coller deux os", "unique", 3,
    "Quelle opération supprime définitivement le mouvement d’une articulation ?",
    ["Arthrodèse"],
    ["Douleur supprimée", "Cheville ou pouce"],
    "Intervention",
    "On l’évite sur la hanche du sujet jeune.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Arthrodèse", "Arthroplastie", "Arthroscopie", "Synovectomie")))
C(Carte("v71-362-02", "362-01", "prises-en-charge", "Redresser l’axe", "unique", 4,
    "Genu varum douloureux à 45 ans : quelle opération décharge le compartiment usé ?",
    ["Ostéotomie"],
    ["Os sectionné", "Retarde la prothèse"],
    "Intervention",
    "Elle déplace l’appui vers le côté sain.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Ostéotomie", "Synovectomie", "Amputation", "Arthrodèse")))
C(Carte("v71-362-03", "362-01", "prises-en-charge", "Broches dehors", "unique", 2,
    "Fracture ouverte souillée : quel montage laisse la plaie libre ?",
    ["Fixateur externe"],
    ["Broches à travers la peau", "Souvent provisoire"],
    "Matériel",
    "Les orifices des broches demandent des soins quotidiens.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Fixateur externe", "Clou centromédullaire", "Plaque vissée", "Prothèse")))
C(Carte("v71-362-04", "362-04", "complications", "Moins d’un mois après le bloc", "unique", 2,
    "Plaque posée il y a douze jours, plaie qui coule : quelle complication ?",
    ["Infection précoce"],
    ["Staphylocoque doré", "Reprise au bloc"],
    "Complication",
    "Le lavage chirurgical est urgent.",
    ("SPILF-SOFCOT 2009, actualisation CRIOAc · Infections ostéoarticulaires sur matériel", "https://www.infectiologie.com"), saisie=unique("+Infection précoce", "Descellement aseptique", "Pseudarthrose", "Allergie au titane")))
C(Carte("v71-362-05", "362-04", "biologie", "Cinq fragments plutôt qu’un écouvillon", "unique", 3,
    "Plaque infectée : quels échantillons pour identifier le germe ?",
    ["Prélèvements peropératoires"],
    ["Cinq sites différents", "Avant antibiotique"],
    "Échantillons",
    "Un écouvillon de surface ne reflète pas l’os.",
    ("SPILF-SOFCOT 2009, actualisation CRIOAc · Infections ostéoarticulaires sur matériel", "https://www.infectiologie.com"), saisie=unique("+Prélèvements peropératoires", "Écouvillon de la cicatrice", "Hémocultures seules", "Redon à J5")))
C(Carte("v71-362-06", "362-04", "seuils", "Diastolique moins loge", "unique", 4,
    "Loges de jambe : quel écart entre diastolique et pression musculaire fait inciser ?",
    ["< 30 mmHg"],
    ["Douleur à l’étirement", "Moins de six heures"],
    "Écart",
    "La clinique suffit quand elle est typique.",
    ("SPILF-SOFCOT 2009, actualisation CRIOAc · Infections ostéoarticulaires sur matériel", "https://www.infectiologie.com"), saisie=unique("+< 30 mmHg", "< 90 mmHg", "< 60 mmHg", "< 75 mmHg")))
C(Carte("v71-362-07", "362-04", "complications", "De la moelle dans les vaisseaux", "unique", 3,
    "Détresse respiratoire, agitation et points rouges aux aisselles après un fémur cassé : quelle cause ?",
    ["Embolie graisseuse"],
    ["24 à 72 heures", "Sujet jeune"],
    "Cause",
    "Le traitement est surtout préventif et symptomatique.",
    ("SPILF-SOFCOT 2009, actualisation CRIOAc · Infections ostéoarticulaires sur matériel", "https://www.infectiologie.com"), saisie=unique("+Embolie graisseuse", "Sepsis à pyocyanique", "Syndrome des loges", "Contusion pulmonaire tardive")))
C(Carte("v71-362-08", "362-04", "prises-en-charge", "Stabiliser vite", "unique", 3,
    "Polytraumatisé au fémur cassé : quelle décision réduit les emboles de moelle osseuse ?",
    ["Fixation précoce"],
    ["Dans les 24 heures", "Fixateur externe si instable"],
    "Décision",
    "Un fixateur externe convient si le malade est instable.",
    ("SPILF-SOFCOT 2009, actualisation CRIOAc · Infections ostéoarticulaires sur matériel", "https://www.infectiologie.com"), saisie=unique("+Fixation précoce", "Traction de trois semaines", "Aspirine forte dose", "Plâtre pelvien")))
C(Carte("v71-362-09", "362-04", "prises-en-charge", "On nettoie, on conserve", "unique", 4,
    "Plaque stable infectée depuis une semaine : quel sort lui réserver ?",
    ["Le garder"],
    ["Lavage et antibiotiques", "Retrait après consolidation"],
    "Matériel",
    "Le retrait est envisagé après la consolidation.",
    ("SPILF-SOFCOT 2009, actualisation CRIOAc · Infections ostéoarticulaires sur matériel", "https://www.infectiologie.com"), saisie=unique("+Le garder", "L’enlever sans attendre", "Le remplacer par un plâtre", "Le recouvrir de ciment")))
C(Carte("v71-362-10", "362-04", "seuils", "L’os qui ne se répare pas", "unique", 3,
    "Tibia non consolidé : combien de temps attendre avant de parler d’échec ?",
    ["6 mois"],
    ["Tabac", "Mobilité douloureuse du foyer"],
    "Délai",
    "Entre trois et six mois, on parle de retard.",
    ("SPILF-SOFCOT 2009, actualisation CRIOAc · Infections ostéoarticulaires sur matériel", "https://www.infectiologie.com"), saisie=unique("+6 mois", "3 semaines", "6 semaines", "3 ans")))
C(Carte("v71-362-11", "362-04", "signes", "Le nerf de la loge antérieure", "unique", 4,
    "Syndrome des loges débutant : quelle zone de peau s’endort d’abord ?",
    ["Premier espace interdigital"],
    ["Nerf fibulaire profond", "Loge antérieure"],
    "Zone",
    "Les pouls restent longtemps présents.",
    ("SPILF-SOFCOT 2009, actualisation CRIOAc · Infections ostéoarticulaires sur matériel", "https://www.infectiologie.com"), saisie=unique("+Premier espace interdigital", "Talon", "Face interne du genou opposé", "Bord externe du pied")))
C(Carte("v71-362-12", "362-01", "prises-en-charge", "Plaque, vis ou clou", "unique", 1,
    "Que réalise-t-on avec une plaque, des vis ou un clou ?",
    ["Fixation d’une fracture par matériel"],
    ["Os remis en place", "Appui parfois immédiat"],
    "Geste",
    "Le remplacement s’appelle arthroplastie, le blocage arthrodèse.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Fixation d’une fracture par matériel", "Remplacement d’une articulation", "Section d’un os sain", "Blocage d’une articulation")))
C(Carte("v71-362-13", "362-01", "medicaments", "Une demi-prothèse", "unique", 2,
    "Arthrose fémorotibiale médiale isolée : que remplace une prothèse partielle ?",
    ["Un seul compartiment"],
    ["Ligaments croisés intacts", "Suites plus simples"],
    "Partie",
    "Elle suppose un ligament croisé antérieur compétent.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Un seul compartiment", "Les trois compartiments", "La rotule seule", "Les deux ménisques")))
C(Carte("v71-362-14", "362-03", "seuils", "Le cap des quatre semaines", "unique", 7,
    "Clou infecté : au-delà de quel délai le biofilm est-il mature ?",
    ["1 mois"],
    ["Matériel conservé avant", "Précoce ou retardée"],
    "Délai",
    "Après, on discute l’ablation du matériel.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+1 mois", "1 jour", "1 semaine", "1 an")))
C(Carte("v71-362-15", "362-06", "scores", "Autour de la tige", "unique", 7,
    "Classification de Vancouver : quelle complication de prothèse décrit-elle ?",
    ["Fracture périprothétique"],
    ["Tige bien fixée ou non", "Ostéosynthèse"],
    "Complication",
    "Le type B dépend de la fixation de la tige.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Fracture périprothétique", "Descellement aseptique", "Ossification hétérotopique", "Usure du polyéthylène")))
C(Carte("v71-362-16", "362-06", "biologie", "Plusieurs flacons au bloc", "unique", 7,
    "Reprise d’une prothèse suspecte : combien d’échantillons profonds envoyer ?",
    ["5"],
    ["Culture de 14 jours", "Cutibacterium"],
    "Nombre",
    "Deux cultures au même germe suffisent à conclure.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+5", "1", "2", "12")))
C(Carte("v71-362-17", "362-06", "biologie", "Des ions dans le sang", "unique", 7,
    "Hanche à couple métal-métal douloureuse : quels métaux doser ?",
    ["Cobalt et chrome"],
    ["Pseudotumeur", "Métallose"],
    "Métaux",
    "Un taux élevé conduit à une IRM adaptée.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Cobalt et chrome", "Plomb et mercure", "Fer et cuivre", "Aluminium et zinc")))
C(Carte("v71-362-18", "362-06", "medicaments", "Une exception vitale", "unique", 6,
    "Prothèse infectée non ponctionnée : l’antibiotique peut-il débuter à l’aveugle ?",
    ["Non, sauf sepsis grave"],
    ["Culture faussée", "Hémocultures"],
    "Réponse",
    "En cas de choc, on prélève et on traite aussitôt.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Non, sauf sepsis grave", "Oui, dès 38 °C", "Oui, par voie orale", "Oui, si la CRP monte")))
C(Carte("v71-362-19", "362-03", "etiologies", "Un os qui ne prend pas", "unique", 7,
    "Consolidation retardée : quelle habitude faire cesser au blessé ?",
    ["Tabac"],
    ["Vasoconstriction", "Modifiable"],
    "Habitude",
    "La carence en vitamine D et le diabète comptent aussi.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Tabac", "Café", "Marche", "Produits laitiers")))
C(Carte("v71-362-20", "362-06", "prises-en-charge", "D’abord l’aiguille", "unique", 6,
    "Sepsis possible sur prothèse, patient stable : dans quel ordre agir ?",
    ["La ponction articulaire précède l’antibiotique"],
    ["Asepsie de bloc", "Cytologie et culture"],
    "Ordre",
    "Une fenêtre sans antibiotique améliore la culture.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+La ponction articulaire précède l’antibiotique", "La TEP précède l’antibiotique", "L’antibiotique précède tout", "L’IRM précède l’antibiotique")))
C(Carte("v71-362-21", "362-06", "complications", "En pliant pour ses lacets", "unique", 6,
    "PTH, flexion et rotation interne forcées : quelle complication aiguë ?",
    ["Luxation de prothèse"],
    ["Siège bas", "Réduction sous anesthésie"],
    "Complication",
    "On contrôle ensuite la position des implants.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Luxation de prothèse", "Embolie graisseuse", "Rupture du quadriceps", "Fissure du cotyle")))
C(Carte("v71-362-22", "362-06", "prises-en-charge", "Garder la prothèse", "unique", 6,
    "Infection aiguë de prothèse, moins d’un mois : que désigne le sigle DAIR ?",
    ["Lavage et changement des pièces mobiles"],
    ["Implant stable", "Biofilm jeune"],
    "Intervention",
    "Plusieurs semaines d’antibiotiques suivent.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Lavage et changement des pièces mobiles", "Ablation et arthrodèse", "Changement complet en deux temps", "Antibiotique seul à vie")))
C(Carte("v71-362-23", "362-03", "complications", "L’os ne ressoude pas", "unique", 6,
    "Tibia fracturé il y a sept mois, foyer mobile et douloureux : quelle complication ?",
    ["Pseudarthrose"],
    ["Tabac, infection, foyer ouvert", "Greffe osseuse parfois"],
    "Complication",
    "On parle de retard de consolidation avant six mois.",
    ("SOFCOT · Référentiel du collège d’orthopédie et de traumatologie, item 362", "https://www.sofcot.fr"), saisie=unique("+Pseudarthrose", "Cal vicieux", "Ostéome", "Arthrose")))
