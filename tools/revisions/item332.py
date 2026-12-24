"""Item 332 · État de choc."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CMIR = ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr")
SSC = ("Surviving Sepsis Campaign: international guidelines 2021. Intensive Care Med 2021;47:1181-247", "https://doi.org/10.1007/s00134-021-06506-y")
SFMU = ("SFMU-SFAR · Prise en charge de l’anaphylaxie en médecine d’urgence, 2016 ; EAACI 2021", "https://www.sfmu.org")
EUR = ("European guideline on management of major bleeding and coagulopathy following trauma, 6th ed. Crit Care 2023;27:80", "https://doi.org/10.1186/s13054-023-04327-7")

LOT = Lot(items=[332], theme={332: "cardio"}, icone={332: "urgent"}, etiquette={332: "État de choc"})
C = LOT.cartes.append

C(Carte("choc-def", "332-01", "maladies", "Définition de l’état de choc", "single", 1,
    "Définition de l’état de choc ?",
    ["Insuffisance circulatoire aiguë avec hypoxie tissulaire"],
    ["Lactates", "Pas seulement hypotension"],
    "Définition",
    "L’état de choc est une insuffisance circulatoire aiguë responsable d’une inadéquation entre les apports et les besoins en oxygène des tissus, entraînant une hypoxie tissulaire et des défaillances d’organes. L’hypotension (PAS < 90 mmHg ou PAM < 65 mmHg) est fréquente mais pas indispensable : l’hyperlactatémie et les signes d’hypoperfusion (marbrures, oligurie, confusion) témoignent du choc.",
    CMIR, saisie=unique("+Défaillance circulatoire avec hypoxie", "Pression artérielle systolique < 120 mmHg", "Perte de connaissance brève", "Tachycardie isolée")))
C(Carte("choc-etiologies", "332-02", "etiologies", "Quatre mécanismes de choc", "sort", 1,
    "Range chaque cause selon le type de choc.",
    ["Hypovolémique, cardiogénique, distributif, obstructif"],
    ["Quatre types", "Mécanisme"],
    "Étiologies",
    "Choc hypovolémique : hémorragie, déshydratation, pertes digestives, brûlures, troisième secteur. Choc cardiogénique : infarctus du myocarde étendu, myocardite, trouble du rythme, valvulopathie aiguë. Choc distributif : sepsis, anaphylaxie, choc spinal. Choc obstructif : embolie pulmonaire massive, tamponnade, pneumothorax compressif.",
    CMIR, saisie=tri("Hypovolémique ou cardiogénique", "Distributif ou obstructif", a=["Hémorragie digestive", "Infarctus du myocarde étendu", "Déshydratation sévère"], b=["Sepsis", "Anaphylaxie", "Tamponnade", "Embolie pulmonaire massive"])))
C(Carte("choc-physio", "332-03", "mecanismes", "Physiopathologie des chocs", "match", 3,
    "Associe chaque type de choc à son anomalie hémodynamique principale.",
    ["Hypovolémique : précharge ; cardiogénique : contractilité ; distributif : résistances ; obstructif : obstacle"],
    ["Débit cardiaque", "Résistances vasculaires"],
    "Physiopathologie",
    "Choc hypovolémique : baisse du retour veineux et de la précharge, débit cardiaque bas, résistances vasculaires élevées (vasoconstriction réflexe). Choc cardiogénique : baisse de la contractilité, débit bas, pressions de remplissage élevées. Choc distributif : vasodilatation avec effondrement des résistances vasculaires systémiques, débit souvent normal ou élevé après remplissage. Choc obstructif : obstacle au remplissage ou à l’éjection (cœur droit), débit bas.",
    CMIR, saisie=appariement(("Choc hypovolémique", "Baisse de la précharge"), ("Choc cardiogénique", "Baisse de la contractilité"), ("Choc distributif", "Effondrement des résistances vasculaires"), ("Choc obstructif", "Obstacle au remplissage ou à l’éjection"))))
C(Carte("choc-clinique", "332-04", "signes", "Signes cliniques d’état de choc", "multi", 1,
    "Signes cliniques d’hypoperfusion tissulaire ?",
    ["Marbrures, temps de recoloration allongé, oligurie, confusion, extrémités froides"],
    ["Diurèse < 0,5 mL/kg/h", "Peau"],
    "Clinique",
    "Signes d’hypoperfusion : marbrures (des genoux puis extensives), temps de recoloration cutanée > 3 secondes, extrémités froides et cyanosées, oligurie (< 0,5 mL/kg/h), troubles de conscience (agitation, confusion, coma), polypnée ; tachycardie, hypotension (PAS < 90 mmHg ou PAM < 65 mmHg), pouls filant. Biologie : lactates > 2 mmol/L.",
    CMIR, saisie=multiple("+Marbrures", "+Temps de recoloration cutanée de 5 secondes", "+Oligurie", "+Confusion", "Bradypnée", "Extrémités chaudes et sèches isolées")))
C(Carte("choc-orientation", "332-05", "signes", "Orientation étiologique clinique", "match", 2,
    "Associe chaque tableau de choc à son étiologie.",
    ["Turgescence jugulaire + poumons clairs : obstructif ; crépitants : cardiogénique ; urticaire : anaphylaxie"],
    ["Jugulaires", "Contexte"],
    "Orientation",
    "Anamnèse et clinique orientent : traumatisme, méléna, diarrhée profuse (hypovolémique : veines jugulaires plates) ; fièvre, foyer infectieux, extrémités chaudes au début (septique) ; douleur thoracique, crépitants, turgescence jugulaire (cardiogénique) ; turgescence jugulaire avec poumons clairs (obstructif : embolie pulmonaire, tamponnade avec pouls paradoxal, pneumothorax compressif avec abolition unilatérale du murmure) ; exposition à un allergène avec urticaire, bronchospasme, œdème (anaphylactique).",
    CMIR, saisie=appariement(("Turgescence jugulaire, poumons clairs, pouls paradoxal", "Tamponnade"), ("Douleur thoracique et crépitants bilatéraux", "Choc cardiogénique"), ("Urticaire et bronchospasme après une injection", "Choc anaphylactique"), ("Fièvre et pyélonéphrite obstructive", "Choc septique"))))
C(Carte("choc-caracteriser", "332-06", "imagerie", "Caractériser un état de choc", "single", 2,
    "Examen clé au lit pour caractériser le mécanisme d’un choc ?",
    ["Échocardiographie"],
    ["Fonction ventriculaire", "Veine cave"],
    "Caractérisation",
    "L’échocardiographie (transthoracique, au lit) est l’examen clé : fonction ventriculaire gauche (cardiogénique), dilatation du ventricule droit (embolie pulmonaire), épanchement péricardique compressif (tamponnade), cavités vides et veine cave collabée (hypovolémique), hyperkinésie (distributif). Complétée par l’échographie pleuropulmonaire, les lactates, l’ECG, la SvcO2, la troponine, le BNP, et parfois un monitorage du débit cardiaque.",
    CMIR, saisie=unique("+Échocardiographie", "Scanner cérébral", "Radiographie de l’abdomen", "Électroencéphalogramme")))
C(Carte("choc-hemorragique-bilan", "332-07", "imagerie", "Exploration d’un choc hémorragique", "multi", 2,
    "Explorations initiales devant un choc hémorragique traumatique ?",
    ["Hémoglobine capillaire, groupe, hémostase, FAST, radiographies thorax et bassin, body-scanner si stable"],
    ["eFAST", "Ne pas retarder l’hémostase"],
    "Exploration",
    "Choc hémorragique : hémoglobine capillaire (HemoCue) et hémogramme, groupe sanguin, RAI, bilan d’hémostase (TP, fibrinogène, plaquettes, voire tests viscoélastiques), lactates, calcium ionisé. Traumatisé : échographie FAST ou eFAST (épanchement péritonéal, pleural, péricardique), radiographies du thorax et du bassin en salle de déchocage, scanner corps entier si l’état hémodynamique le permet. Hémorragie digestive : endoscopie après stabilisation. Les explorations ne doivent pas retarder l’hémostase chirurgicale ou radiologique.",
    EUR, saisie=multiple("+Échographie FAST", "+Groupe sanguin et RAI", "+Fibrinogène", "+Radiographie du bassin", "IRM cérébrale en première intention", "Coloscopie immédiate")))
C(Carte("choc-immediat", "332-08", "prises-en-charge", "Prise en charge immédiate d’un état de choc", "order", 1,
    "Classe les premières mesures devant un état de choc.",
    ["Appel à l’aide, scope et oxygène, voies veineuses, remplissage, traitement étiologique"],
    ["Réanimation", "Lactates"],
    "Prise en charge immédiate",
    "Premières mesures : appel du réanimateur, monitorage (scope, PA, SpO2, diurèse), oxygénothérapie, deux voies veineuses de bon calibre et bilan sanguin (dont lactates, groupe), remplissage vasculaire par cristalloïdes (sauf choc cardiogénique avec congestion), vasopresseur (noradrénaline) si hypotension persistante, puis traitement étiologique urgent. Objectif initial : PAM ≥ 65 mmHg, baisse des lactates, diurèse.",
    CMIR, saisie=ordre("Appel à l’aide et monitorage", "Oxygénothérapie", "Voies veineuses et bilan", "Remplissage vasculaire", "Traitement étiologique")))
C(Carte("choc-hemorragique-pec", "332-09", "prises-en-charge", "Choc hémorragique : principes", "truefalse", 2,
    "Choc hémorragique traumatique : vrai ou faux ?",
    ["Hypotension permissive, transfusion précoce, acide tranexamique < 3 h, hémostase rapide"],
    ["PAS 80-90", "Triade létale"],
    "Choc hémorragique",
    "Principes : arrêt du saignement le plus vite possible (garrot, chirurgie, embolisation, endoscopie) ; hypotension permissive (PAS 80-90 mmHg, PAM 50-60) jusqu’à l’hémostase, sauf traumatisme crânien grave (PAM ≥ 80 mmHg) ; remplissage limité, noradrénaline précoce ; transfusion précoce de concentrés érythrocytaires, plasma (ratio proche de 1:1 à 1:2) et plaquettes, fibrinogène ; acide tranexamique 1 g dans les 3 heures ; prévention de la triade létale (hypothermie, acidose, coagulopathie) et de l’hypocalcémie.",
    EUR, saisie=vrai_faux("V L’hypotension permissive s’applique en l’absence de traumatisme crânien | L’hypotension permissive s’applique aussi en cas de traumatisme crânien grave", "V L’acide tranexamique est donné dans les 3 premières heures | L’acide tranexamique est donné dans les 24 premières heures", "F Le remplissage massif par cristalloïdes est recommandé | Le remplissage par cristalloïdes est limité", "V L’hypothermie aggrave la coagulopathie | L’hypothermie améliore la coagulation")))
C(Carte("choc-septique", "332-10", "prises-en-charge", "Choc septique : principes", "multi", 2,
    "Mesures de la première heure du choc septique ?",
    ["Hémocultures, antibiotiques < 1 h, cristalloïdes 30 mL/kg, noradrénaline PAM ≥ 65, lactates"],
    ["Foyer à drainer", "Surviving Sepsis"],
    "Choc septique",
    "Choc septique : hypotension nécessitant un vasopresseur pour une PAM ≥ 65 mmHg et lactates > 2 mmol/L malgré un remplissage adéquat. Dans la première heure : lactates, hémocultures, antibiothérapie probabiliste à large spectre, remplissage par cristalloïdes (30 mL/kg dans les 3 premières heures, à adapter), noradrénaline pour une PAM ≥ 65 mmHg. Contrôle de la source (drainage, chirurgie, levée d’obstacle) rapide ; hémisuccinate d’hydrocortisone si noradrénaline persistante.",
    SSC, saisie=multiple("+Hémocultures avant antibiotiques", "+Antibiothérapie dans l’heure", "+Noradrénaline pour une PAM ≥ 65 mmHg", "+Contrôle de la source infectieuse", "Attendre la culture pour débuter l’antibiothérapie", "Dopamine en première intention")))
C(Carte("choc-cardiogenique", "332-11", "prises-en-charge", "Choc cardiogénique : principes", "multi", 3,
    "Principes de traitement d’un choc cardiogénique d’un infarctus ?",
    ["Revascularisation urgente, dobutamine, noradrénaline, assistance circulatoire, pas de remplissage massif"],
    ["Revascularisation", "Congestion"],
    "Choc cardiogénique",
    "Choc cardiogénique : traitement de la cause (revascularisation coronaire en urgence par angioplastie d’un infarctus, correction d’un trouble du rythme, chirurgie d’une complication mécanique), inotrope (dobutamine) si bas débit, noradrénaline si hypotension, pas de remplissage massif (sauf infarctus du ventricule droit), ventilation non invasive ou intubation si œdème pulmonaire, assistance circulatoire mécanique (ECMO) en centre expert si choc réfractaire. Diurétiques prudents une fois la PA restaurée.",
    CMIR, saisie=multiple("+Angioplastie coronaire en urgence", "+Dobutamine", "+Assistance circulatoire si réfractaire", "Remplissage massif", "Bêtabloquant intraveineux", "Vasodilatateur à forte dose")))
C(Carte("choc-obstructif", "332-12", "prises-en-charge", "Choc obstructif : traitement de l’obstacle", "match", 2,
    "Associe chaque choc obstructif à son traitement urgent.",
    ["Embolie pulmonaire : thrombolyse ; tamponnade : drainage péricardique ; pneumothorax compressif : exsufflation"],
    ["Levée de l’obstacle", "Remplissage prudent"],
    "Choc obstructif",
    "Le choc obstructif se traite par la levée de l’obstacle : embolie pulmonaire à haut risque, thrombolyse intraveineuse (ou embolectomie si contre-indication) ; tamponnade, drainage péricardique (ponction échoguidée ou chirurgie) ; pneumothorax compressif, exsufflation à l’aiguille puis drainage thoracique. En attendant : remplissage prudent, noradrénaline ; éviter l’intubation de la tamponnade si possible (collapsus).",
    CMIR, saisie=appariement(("Embolie pulmonaire à haut risque", "Thrombolyse intraveineuse"), ("Tamponnade", "Drainage péricardique"), ("Pneumothorax compressif", "Exsufflation à l’aiguille"))))
C(Carte("choc-anaphylaxie", "332-13", "medicaments", "Adrénaline dans le choc anaphylactique", "single", 1,
    "Posologie d’adrénaline intramusculaire dans l’anaphylaxie de l’adulte ?",
    ["0,01 mg/kg, maximum 0,5 mg"],
    ["Face antérolatérale de cuisse", "Toutes les 5 minutes"],
    "Anaphylaxie",
    "Choc anaphylactique : arrêt de l’allergène, adrénaline intramusculaire à la face antérolatérale de la cuisse, 0,01 mg/kg (maximum 0,5 mg chez l’adulte, 0,3 mg chez l’enfant), renouvelable toutes les 5 minutes ; position allongée jambes surélevées (demi-assise si dyspnée), oxygène, remplissage par cristalloïdes ; adrénaline intraveineuse titrée en milieu spécialisé si choc réfractaire ; glucagon si bêtabloquant. Antihistaminiques et corticoïdes en complément seulement. Surveillance, tryptase, stylo d’adrénaline et bilan allergologique.",
    SFMU, saisie=unique("+0,01 mg/kg, maximum 0,5 mg", "1 mg en intraveineux direct", "0,1 mg/kg, maximum 5 mg", "0,5 mg/kg intramusculaire")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "choc-def": "edn-332-01-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("choc-v-remplissage", "332-08", "prises-en-charge", "Remplissage initial du choc", "single", 5,
    "État de choc sans orientation évidente : soluté de remplissage initial ?",
    ["Cristalloïdes 500 mL"],
    ["Sérum salé", "Bolus", "Réévaluer"],
    "Épreuve de remplissage",
    "Prise en charge immédiate d’un choc : appel à l’aide, scope, oxygène, deux voies veineuses, remplissage par cristalloïdes (500 mL en 15 min, renouvelé selon la réponse, ≈ 30 mL/kg dans le choc septique), vasopresseur (noradrénaline) si hypotension persistante, traitement de la cause. Pas d’amidons.",
    CMIR, saisie=unique("+Cristalloïdes 500 mL", "Albumine 20 %", "Glucosé 5 %", "Hydroxyéthylamidon en bolus")))
C(Carte("choc-v-hemo", "332-09", "prises-en-charge", "Choc hémorragique", "truefalse", 6,
    "Choc hémorragique du traumatisé, traitement initial : vrai ou faux ?",
    ["Hypotension permissive, transfusion, hémostase"],
    ["Pression", "Sang", "Contrôle"],
    "Arrêter le saignement",
    "Choc hémorragique : contrôle du saignement (chirurgie, embolisation), hypotension permissive (PAS 80-90 mmHg sans traumatisme crânien), transfusion précoce de CGR, plasma et plaquettes sans attendre la NFS, acide tranexamique dans les 3 h, fibrinogène, prévention de l’hypothermie et de l’acidose, noradrénaline si besoin.",
    EUR, saisie=vrai_faux("V L’acide tranexamique se donne dans les 3 h | L’acide tranexamique se donne après 6 h",
                          "V On vise une PAS de 80-90 mmHg sans trauma crânien | On vise une PAS de 120 mmHg sans trauma crânien",
                          "F On attend la NFS pour transfuser | On transfuse sans attendre la NFS")))
C(Carte("choc-v-voie", "332-13", "medicaments", "Adrénaline dans l’anaphylaxie", "single", 6,
    "Anaphylaxie de l’adulte : voie de l’adrénaline en première intention ?",
    ["Intramusculaire"],
    ["Cuisse", "Face antérolatérale", "0,5 mg"],
    "Pas IV d’emblée",
    "Choc anaphylactique : arrêt de l’allergène, adrénaline intramusculaire à la face antérolatérale de la cuisse, 0,01 mg/kg (maximum 0,5 mg chez l’adulte), renouvelable après 5 minutes ; remplissage, oxygène ; adrénaline IV titrée seulement en milieu surveillé si échec. Antihistaminiques et corticoïdes en complément.",
    SFMU, saisie=unique("+Intramusculaire", "Sous-cutanée", "Intraveineuse directe", "Inhalée")))
C(Carte("choc-v-oligurie", "332-04", "seuils", "Signes d’hypoperfusion", "single", 6,
    "État de choc : diurèse définissant l’oligurie ?",
    ["< 0,5 mL/kg/h"],
    ["Rein", "Sonde", "Heure"],
    "Hypoperfusion",
    "Signes d’hypoperfusion tissulaire : marbrures, temps de recoloration cutanée > 3 s, extrémités froides, oligurie (< 0,5 mL/kg/h), confusion ou agitation, hyperlactatémie. L’hypotension (PAS < 90 ou PAM < 65 mmHg) peut être retardée.",
    CMIR, saisie=unique("+< 0,5 mL/kg/h", "< 1,5 mL/kg/h", "< 2,5 mL/kg/h", "< 3,5 mL/kg/h")))
C(Carte("choc-v-tamp", "332-05", "maladies", "Orientation étiologique d’un choc", "single", 6,
    "Choc, turgescence jugulaire, poumons clairs, pouls paradoxal ?",
    ["Choc obstructif par tamponnade"],
    ["Péricarde", "Échographie", "Adiastolie"],
    "Obstructif",
    "Orientation : turgescence jugulaire et poumons clairs = choc obstructif (tamponnade, embolie pulmonaire, pneumothorax compressif) ; crépitants, cardiopathie = cardiogénique ; fièvre, foyer = septique ; hémorragie, déshydratation = hypovolémique ; urticaire, bronchospasme = anaphylactique. Échographie au lit.",
    CMIR, saisie=unique("+Choc obstructif par tamponnade", "Choc cardiogénique gauche", "Choc septique", "Choc hypovolémique")))
C(Carte("choc-w-immediat", "332-08", "prises-en-charge", "Prise en charge immédiate d’un choc", "single", 6,
    "État de choc : objectif initial de pression artérielle moyenne ?",
    ["65 mmHg"],
    ["Perfusion", "Cible", "Vasopresseur"],
    "Perfusion d’organes",
    "Devant un choc : appel à l’aide, oxygène, voies veineuses, remplissage adapté, monitorage, lactates, vasopresseur si besoin pour une PAM ≥ 65 mmHg, traitement étiologique urgent.",
    CMIR, saisie=unique("+65 mmHg", "40 mmHg", "100 mmHg", "120 mmHg quel que soit le patient")))
C(Carte("choc-w-hemorr", "332-09", "prises-en-charge", "Choc hémorragique", "single", 6,
    "Choc hémorragique traumatique sans traumatisme crânien : objectif de PAS avant hémostase ?",
    ["80 à 90 mmHg"],
    ["Hypotension permissive", "Saignement", "Hémostase"],
    "Hypotension permissive",
    "En l’absence de traumatisme crânien, une hypotension permissive (PAS 80-90 mmHg) limite le saignement jusqu’à l’hémostase ; acide tranexamique précoce, transfusion avec ratio plasma/CGR élevé.",
    EUR, saisie=unique("+80 à 90 mmHg", "120 à 140 mmHg", "40 à 50 mmHg", "Normalisation stricte de la PA par remplissage massif")))
C(Carte("choc-w-anaph-dose", "332-13", "medicaments", "Choc anaphylactique", "single", 6,
    "Choc anaphylactique de l’adulte : dose d’adrénaline intramusculaire ?",
    ["0,5 mg"],
    ["Cuisse", "Répétition", "0,01 mg/kg"],
    "Face antérolatérale",
    "Adrénaline IM 0,01 mg/kg (0,5 mg chez l’adulte, 0,3 mg en auto-injecteur), à la face antérolatérale de la cuisse, renouvelable après 5 à 15 minutes ; remplissage, oxygène.",
    SFMU, saisie=unique("+0,5 mg", "5 mg", "0,05 mg", "1 mg en intraveineuse directe")))
C(Carte("choc-w-signes", "332-04", "signes", "Signes de choc", "single", 6,
    "Signe précoce d’hypoperfusion tissulaire au cours d’un choc ?",
    ["Marbrures"],
    ["Genoux", "Peau", "Recoloration"],
    "Microcirculation",
    "Signes d’hypoperfusion : marbrures, temps de recoloration cutanée > 3 s, oligurie, confusion, extrémités froides, hyperlactatémie ; l’hypotension peut être tardive.",
    CMIR, saisie=unique("+Marbrures", "Bradycardie", "Polyurie", "Hypertension artérielle systolique")))
C(Carte("choc-w-etio-cardio", "332-05", "signes", "Diagnostic étiologique d’un choc", "single", 6,
    "Choc avec turgescence jugulaire et crépitants bilatéraux : mécanisme ?",
    ["Cardiogénique"],
    ["Pompe", "Congestion", "Échographie"],
    "Défaillance cardiaque",
    "Choc cardiogénique : signes congestifs (turgescence jugulaire, OAP), contexte de SCA ou cardiopathie ; l’échocardiographie précise le mécanisme. Choc hypovolémique : jugulaires plates.",
    CMIR, saisie=unique("+Cardiogénique", "Hypovolémique", "Anaphylactique", "Distributif d’origine septique pure")))
C(Carte("choc-w-etio-obstr", "332-02", "etiologies", "Causes d’état de choc", "single", 6,
    "Choc avec turgescence jugulaire et poumons clairs après une chirurgie orthopédique : cause ?",
    ["Embolie pulmonaire grave"],
    ["Obstructif", "Ventricule droit", "Thrombose"],
    "Choc obstructif",
    "Les chocs obstructifs (embolie pulmonaire grave, tamponnade, pneumothorax compressif) donnent une turgescence jugulaire sans OAP ; l’échocardiographie oriente.",
    CMIR, saisie=unique("+Embolie pulmonaire grave", "Choc septique", "Hémorragie", "Infarctus du ventricule gauche avec OAP")))
C(Carte("choc-w-def", "332-01", "maladies", "Définition de l’état de choc", "single", 6,
    "État de choc : définition physiopathologique ?",
    ["Insuffisance circulatoire aiguë"],
    ["Oxygène", "Tissus", "Inadéquation"],
    "Hypoxie tissulaire",
    "L’état de choc est une insuffisance circulatoire aiguë entraînant une inadéquation entre apports et besoins tissulaires en oxygène, avec hypoperfusion et dysfonction d’organes.",
    CMIR, saisie=unique("+Insuffisance circulatoire aiguë", "Hypotension artérielle isolée", "Malaise vagal", "Perte de connaissance brève avec reprise rapide")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("choc-s-sig1", "332-04", "biologie", "Lactates", "single", 5,
    "État de choc : seuil de lactatémie témoignant d’une hypoperfusion ?",
    ["> 2 mmol/L"],
    ["Anaérobie", "Perfusion", "Dette"],
    "Biologie",
    "Signes d’hypoperfusion tissulaire : marbrures, temps de recoloration allongé, oligurie, troubles de conscience, lactates > 2 mmol/L ; l’hypotension (PAS < 90 mmHg ou PAM < 65 mmHg) peut être tardive.",
    SSC, saisie=unique("+> 2 mmol/L", "> 0,2 mmol/L", "> 10 mmol/L", "> 20 mmol/L")))
C(Carte("choc-s-sig2", "332-04", "signes", "Hypotension tardive", "truefalse", 5,
    "Diagnostic d’un état de choc : vrai ou faux ?",
    ["Hypotension parfois tardive"],
    ["Compensation", "Perfusion", "Conscience"],
    "Clinique",
    "Le choc est une insuffisance circulatoire aiguë avec hypoperfusion tissulaire ; l’hypotension peut être tardive grâce aux mécanismes compensateurs (tachycardie, vasoconstriction) ; marbrures, oligurie, confusion et lactates orientent précocement.",
    SSC, saisie=vrai_faux("V Une PA normale n’élimine pas un choc débutant | Une PA normale élimine un choc",
                          "V Une confusion peut révéler le choc | La conscience reste intacte dans le choc",
                          "V La tachycardie est un mécanisme compensateur | La bradycardie est le mécanisme compensateur habituel")))
C(Carte("choc-s-et1", "332-05", "maladies", "Choc anaphylactique", "single", 5,
    "Choc avec urticaire et bronchospasme après injection d’amoxicilline : mécanisme ?",
    ["Anaphylactique"],
    ["Allergène", "Vasoplégie", "Adrénaline"],
    "Orientation",
    "Orientation étiologique : hypovolémique (veines jugulaires plates, pertes), cardiogénique (turgescence jugulaire, crépitants), obstructif (turgescence jugulaire, poumons clairs : tamponnade, embolie pulmonaire, pneumothorax compressif), distributif (extrémités chaudes au début : septique, anaphylactique après exposition à un allergène avec urticaire).",
    SFMU, saisie=unique("+Anaphylactique", "Hypovolémique hémorragique", "Cardiogénique", "Obstructif")))
C(Carte("choc-s-et2", "332-05", "maladies", "Pneumothorax compressif", "single", 5,
    "Choc, turgescence jugulaire, abolition unilatérale du murmure vésiculaire : cause ?",
    ["Pneumothorax compressif"],
    ["Exsufflation", "Tympanisme", "Obstructif"],
    "Orientation",
    "Choc obstructif avec abolition unilatérale du murmure vésiculaire et tympanisme : pneumothorax compressif, exsufflation immédiate sans attendre l’imagerie.",
    SFMU, saisie=unique("+Pneumothorax compressif", "Tamponnade", "Embolie pulmonaire", "Choc septique pulmonaire")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("choc-j-imm1", "332-08", "methodologie", "Remplissage et cardiogénique", "single", 6,
    "État de choc avec crépitants et turgescence jugulaire : remplissage massif ?",
    ["Non, contre-indiqué"],
    ["Congestion", "Cardiogénique", "Surcharge"],
    "Prudence",
    "Prise en charge immédiate d’un choc : appel à l’aide, scope et oxygène, deux voies veineuses, remplissage par cristalloïdes 500 mL (sauf choc cardiogénique avec congestion), noradrénaline pour une PAM ≥ 65 mmHg, traitement étiologique.",
    CMIR, saisie=unique("+Non, contre-indiqué", "Oui, 30 mL/kg", "Oui, 2 litres", "Non, sauf si la diurèse est nulle")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("choc-g-et1", "332-02", "etiologies", "Choc distributif : anaphylaxie", "single", 5,
    "Choc avec urticaire généralisée quelques minutes après une injection d’antibiotique : type ?",
    ["Distributif anaphylactique"],
    ["Vasoplégie", "Allergie"],
    "Mécanisme",
    "Étiologies des chocs : hypovolémique (hémorragie, déshydratation, troisième secteur), cardiogénique (infarctus, myocardite, trouble du rythme), distributif (sepsis, anaphylaxie, neurogénique), obstructif (embolie pulmonaire, tamponnade, pneumothorax compressif).",
    SFMU, saisie=unique("+Distributif anaphylactique", "Cardiogénique", "Hypovolémique", "Obstructif par embolie gazeuse")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("choc-f-def1", "332-01", "seuils", "Choc : PAM", "single", 5,
    "État de choc : seuil de pression artérielle moyenne définissant l’hypotension ?",
    ["< 65 mmHg"],
    ["Moyenne", "Perfusion"],
    "Hémodynamique",
    "État de choc : insuffisance circulatoire aiguë avec inadéquation entre apports et besoins en oxygène des tissus ; hypotension (PAS < 90 mmHg ou PAM < 65 mmHg), signes d’hypoperfusion (marbrures, oligurie, confusion, lactates > 2 mmol/L).",
    SSC, saisie=unique("+< 65 mmHg", "< 90 mmHg", "< 50 mmHg", "< 75 mmHg")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("choc-b-hem1", "332-09", "prises-en-charge", "Hypotension permissive", "single", 4,
    "Choc hémorragique sans TC grave : cible de PAM ?",
    ["50 à 60 mmHg"],
    ["Permissive", "Saignement"],
    "Cible",
    "Choc hémorragique : arrêt du saignement le plus vite possible (chirurgie, embolisation), hypotension permissive (PAM 50-60 mmHg, plus élevée si TC grave), transfusion avec ratio plasma/CGR élevé (proche de 1:1 à 1:2), acide tranexamique précoce, fibrinogène, prévention de la triade létale (hypothermie, acidose, coagulopathie), noradrénaline si besoin.",
    EUR, saisie=unique("+50 à 60 mmHg", "90 à 100 mmHg", "≥ 80 mmHg", "30 à 40 mmHg")))
C(Carte("choc-b-hem2", "332-09", "prises-en-charge", "Triade létale", "multiple", 4,
    "Triade létale du choc hémorragique ?",
    ["Hypothermie", "Acidose", "Coagulopathie"],
    ["Prévention", "Réchauffement"],
    "Triade",
    "La triade létale (hypothermie, acidose, coagulopathie) s’auto-entretient : réchauffement, transfusion précoce de plasma, fibrinogène, arrêt rapide du saignement.",
    EUR, saisie=multiple("+Hypothermie", "+Acidose", "+Coagulopathie", "Hyperglycémie", "Hypernatrémie")))
C(Carte("choc-b-hem3", "332-09", "prises-en-charge", "Ratio transfusionnel", "single", 5,
    "Transfusion massive : ratio plasma/CGR ?",
    ["1:1 à 1:2"],
    ["Coagulopathie", "Précoce"],
    "Ratio",
    "Dans la transfusion massive, le ratio plasma/CGR est élevé, proche de 1:1 à 1:2, pour prévenir la coagulopathie.",
    EUR, saisie=unique("+1:1 à 1:2", "1:10", "1:5", "Plasma sans CGR")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("choc-n-sep1", "332-10", "prises-en-charge", "Choc septique : prise en charge", "multiple", 5,
    "Choc septique : mesures initiales ?",
    ["Antibiothérapie dans l’heure", "30 mL/kg de cristalloïdes", "Noradrénaline", "Contrôle de la source"],
    ["PAM", "Lactates"],
    "Mesures",
    "Choc septique : hypotension nécessitant un vasopresseur pour une PAM ≥ 65 mmHg et lactates > 2 mmol/L malgré un remplissage adéquat. Hémocultures, antibiothérapie probabiliste à large spectre dans l’heure, cristalloïdes 30 mL/kg dans les 3 premières heures, noradrénaline, contrôle de la source ; hémisuccinate d’hydrocortisone si noradrénaline persistante.",
    SSC, saisie=multiple("+Antibiothérapie dans l’heure", "+30 mL/kg de cristalloïdes", "+Noradrénaline", "+Contrôle de la source", "Albumine 20 % en première ligne", "Dopamine")))
C(Carte("choc-n-sep2", "332-10", "medicaments", "Corticoïdes du choc septique", "single", 5,
    "Choc septique : hydrocortisone si ?",
    ["Noradrénaline persistante"],
    ["Vasopresseur", "Surrénale"],
    "Indication",
    "L’hémisuccinate d’hydrocortisone est proposé si le besoin en noradrénaline persiste malgré le remplissage.",
    SSC, saisie=unique("+Noradrénaline persistante", "Fièvre > 39 °C", "Lactates normaux", "Diabète associé")))
C(Carte("choc-n-car1", "332-11", "prises-en-charge", "Choc cardiogénique : traitement", "multiple", 5,
    "Choc cardiogénique : mesures ?",
    ["Dobutamine", "Revascularisation si SCA", "Correction d’un trouble du rythme"],
    ["Pompe", "Inotrope"],
    "Mesures",
    "Choc cardiogénique : traiter la cause (revascularisation d’un SCA, correction d’un trouble du rythme, chirurgie d’une complication mécanique), inotrope (dobutamine), noradrénaline si hypotension, pas de remplissage sauf infarctus du ventricule droit, diurétiques prudents une fois la PA restaurée, ventilation (intubation si œdème pulmonaire), assistance circulatoire.",
    EUR, saisie=multiple("+Dobutamine", "+Revascularisation si SCA", "+Correction d’un trouble du rythme", "Remplissage massif", "Bêtabloquant IV")))
C(Carte("choc-n-car2", "332-11", "prises-en-charge", "Infarctus du VD", "single", 5,
    "Choc cardiogénique avec remplissage indiqué : situation ?",
    ["Infarctus du ventricule droit"],
    ["Précharge", "Inférieur"],
    "Exception",
    "Le remplissage est contre-indiqué dans le choc cardiogénique, sauf infarctus du ventricule droit (dépendance à la précharge).",
    EUR, saisie=unique("+Infarctus du ventricule droit", "Œdème pulmonaire", "Cardiomyopathie dilatée", "Rétrécissement mitral")))
C(Carte("choc-n-obs1", "332-12", "prises-en-charge", "Choc obstructif", "match", 5,
    "Associer cause de choc obstructif et traitement",
    ["Associer"],
    ["Obstacle", "Levée"],
    "Traitement",
    "Le choc obstructif se traite par la levée de l’obstacle : tamponnade → ponction échoguidée ou chirurgie (éviter l’intubation si possible, remplissage prudent) ; embolie pulmonaire grave → thrombolyse, ou embolectomie si contre-indication ; pneumothorax compressif → exsufflation puis drainage.",
    CMIR, saisie=appariement(("Tamponnade", "Ponction péricardique"), ("Embolie pulmonaire grave", "Thrombolyse"), ("Pneumothorax compressif", "Exsufflation"))))
C(Carte("choc-n-obs2", "332-12", "prises-en-charge", "Tamponnade et intubation", "single", 5,
    "Tamponnade : geste à éviter avant le drainage ?",
    ["Intubation"],
    ["Ventilation", "Précharge"],
    "Piège",
    "Éviter l’intubation de la tamponnade si possible (la ventilation en pression positive effondre le retour veineux) ; remplissage prudent, ponction échoguidée.",
    CMIR, saisie=unique("+Intubation", "Remplissage prudent", "Échographie", "Oxygénothérapie")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("choc-r-eco1", "332-06", "imagerie", "Échographie et type de choc", "match", 5,
    "Associer aspect échographique et type de choc",
    ["Associer"],
    ["Ventricule", "Cave"],
    "Caractériser",
    "Échocardiographie : fonction ventriculaire gauche altérée (cardiogénique), dilatation du ventricule droit (embolie pulmonaire), épanchement péricardique compressif (tamponnade), veine cave collabée et VG hyperkinétique (hypovolémie) ; complétée par l’échographie pleuropulmonaire et parfois un monitorage du débit cardiaque.",
    CMIR, saisie=appariement(("FEVG effondrée", "Cardiogénique"), ("VD dilaté", "Embolie pulmonaire"), ("Épanchement compressif", "Tamponnade"), ("Veine cave collabée", "Hypovolémique"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("choc-t-exp1", "332-07", "imagerie", "Exploration du choc hémorragique", "truefalse", 4,
    "Choc hémorragique du traumatisé, examens et surveillance : vrai ou faux ?",
    ["Évaluer"],
    ["Déchocage", "FAST"],
    "Examens",
    "En salle de déchocage : échographie FAST, radiographies du thorax et du bassin ; scanner corps entier si l’état hémodynamique le permet ; biologie : groupe, NFS, hémostase voire tests viscoélastiques, lactates, calcium ionisé. Hémorragie digestive : endoscopie après stabilisation.",
    SFMU, saisie=vrai_faux("V Scanner si l’hémodynamique le permet | Scanner même en choc réfractaire", "V Radiographie du bassin au déchocage | Radiographie du bassin différée à J2", "V Calcium ionisé surveillé | Calcium ionisé sans intérêt")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("choc-a-phy1", "332-03", "mecanismes", "Profils hémodynamiques des chocs", "match", 4,
    "Type de choc et profil : appariez.",
    ["Appariement"],
    ["Débit", "Circulation"],
    "Hémodynamique",
    "Hypovolémique : baisse du retour veineux, débit bas, vasoconstriction réflexe. Cardiogénique : débit bas, pressions de remplissage élevées. Distributif (septique) : résistances basses, débit souvent normal ou élevé après remplissage. Obstructif : obstacle au remplissage ou à l’éjection.",
    CMIR, saisie=appariement(("Hypovolémique", "Retour veineux effondré"), ("Cardiogénique", "Pressions de remplissage élevées"), ("Septique", "Résistances vasculaires basses"), ("Obstructif", "Obstacle mécanique"))))
C(Carte("choc-a-phy2", "332-03", "mecanismes", "Débit du choc septique", "unique", 3,
    "Choc septique après remplissage : débit cardiaque habituel ?",
    ["Normal ou élevé"],
    ["Vasoplégie", "Distributif"],
    "Hémodynamique",
    "Dans le choc septique (distributif), les résistances sont basses et le débit souvent normal, élevé après remplissage.",
    CMIR, saisie=unique("+Normal ou élevé", "Effondré", "Nul", "Bas et fixe")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("choc-c-eti1", "332-05", "signes", "Clinique et type de choc", "match", 3,
    "Signe clinique et type de choc : appariez.",
    ["Appariement"],
    ["Hémodynamique", "Orientation"],
    "Étiologie",
    "Murmure vésiculaire aboli d’un côté avec turgescence jugulaire : choc obstructif (pneumothorax compressif, exsufflation immédiate sans attendre l’imagerie). Veines jugulaires plates : hypovolémie. Extrémités chaudes au début : choc septique. Crépitants et turgescence jugulaire : choc cardiogénique ; l’échocardiographie précise le mécanisme.",
    SFMU, saisie=appariement(("Murmure vésiculaire aboli d’un côté", "Choc obstructif"), ("Veines jugulaires plates", "Choc hypovolémique"), ("Extrémités chaudes au début", "Choc septique"), ("Crépitants bilatéraux", "Choc cardiogénique"))))
C(Carte("choc-c-eti2", "332-05", "prises-en-charge", "Pneumothorax compressif", "unique", 3,
    "Choc, murmure vésiculaire aboli d’un côté, jugulaires turgescentes : geste ?",
    ["Exsufflation immédiate"],
    ["Thorax", "Urgence"],
    "Geste",
    "Un choc obstructif avec abolition unilatérale du murmure vésiculaire évoque un pneumothorax compressif : exsufflation immédiate sans attendre l’imagerie.",
    SFMU, saisie=unique("+Exsufflation immédiate", "Radiographie thoracique au lit d’abord", "Remplissage par cristalloïdes", "Scanner thoracique injecté urgent")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("choc-n2-pec1", "332-08", "prises-en-charge", "État de choc : premières mesures", "truefalse", 3,
    "État de choc : cibles et remplissage, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Hémodynamique", "Remplissage"],
    "Premières mesures",
    "Oxygène, voies veineuses, remplissage par cristalloïdes (≈ 30 mL/kg dans le choc septique) sauf choc cardiogénique avec congestion, noradrénaline si hypotension persistante ; objectif initial PAM ≥ 65 mmHg ; traitement de la cause (antibiotiques dans l’heure, hémostase).",
    SSC, saisie=vrai_faux("V Objectif initial PAM ≥ 65 mmHg | Objectif initial PAM ≥ 90 mmHg", "V Cristalloïdes en première intention | Albumine en première intention", "V Prudence du remplissage si congestion | Remplissage massif si congestion")))
C(Carte("choc-n2-ana1", "332-13", "medicaments", "Adrénaline dans l’anaphylaxie", "truefalse", 3,
    "Choc anaphylactique de l’adulte : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Allergie", "Injection"],
    "Adrénaline",
    "Adrénaline IM 0,01 mg/kg (max 0,5 mg adulte ; 0,3 mg en auto-injecteur) à la face antérolatérale de la cuisse, renouvelable après 5 à 15 minutes ; position allongée jambes surélevées, remplissage. Adrénaline IV titrée seulement en milieu surveillé si choc réfractaire.",
    SFMU, saisie=vrai_faux("V Face antérolatérale de la cuisse | Injection dans le deltoïde", "V Renouvelable après 5 à 15 min | Renouvelable après 1 heure", "V IV titrée si choc réfractaire | IV en bolus de 1 mg d’emblée")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("choc-q2-def1", "332-01", "maladies", "Définition de l’état de choc", "truefalse", 3,
    "État de choc : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Hémodynamique", "Oxygène"],
    "Définition",
    "Insuffisance circulatoire aiguë : les apports en oxygène ne couvrent plus les besoins en oxygène des tissus, d’où une dysfonction d’organes. L’hypotension est fréquente mais pas indispensable ; marbrures, oligurie, confusion et lactates > 2 mmol/L témoignent du choc.",
    SFMU, saisie=vrai_faux("V Hypotension non indispensable | Hypotension indispensable au diagnostic", "V Lactates > 2 mmol/L | Lactates < 1 mmol/L", "V Marbrures : hypoperfusion | Marbrures : sans valeur")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("choc-s2-eti1", "332-02", "etiologies", "États de choc : causes", "match", 3,
    "Associer chaque cause de choc à son mécanisme.",
    ["Appariement"],
    ["Hémodynamique", "Classification"],
    "Mécanismes",
    "Choc hypovolémique : hémorragie, pertes digestives, troisième secteur. Cardiogénique : infarctus, trouble du rythme, valvulopathie aiguë. Obstructif : embolie pulmonaire, tamponnade, pneumothorax compressif (ils donnent une turgescence jugulaire sans OAP). Distributif : sepsis, anaphylaxie, choc spinal.",
    CMIR, saisie=appariement(("Pancréatite aiguë", "Hypovolémique"), ("Tamponnade", "Obstructif"), ("Section médullaire haute", "Distributif"), ("Rupture de pilier mitral", "Cardiogénique"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("choc-x2-car1", "332-11", "prises-en-charge", "Choc cardiogénique", "multiple", 3,
    "Choc cardiogénique : principes de prise en charge ?",
    ["Revascularisation d’un infarctus", "Dobutamine", "Assistance circulatoire si réfractaire"],
    ["Cœur", "Défaillance"],
    "Principes",
    "Choc cardiogénique : traitement de la cause (revascularisation d’un infarctus, chirurgie d’une complication mécanique), inotropes (dobutamine) ± noradrénaline, remplissage prudent seulement si dépendance à la précharge, ventilation non invasive ou intubation si œdème pulmonaire, assistance circulatoire si réfractaire. Diurétiques prudents une fois la PA restaurée.",
    CMIR, saisie=multiple("+Revascularisation d’un infarctus", "+Dobutamine", "+Assistance circulatoire si réfractaire", "Remplissage massif d’emblée", "Bêtabloquant IV")))
C(Carte("choc-x2-sep1", "332-10", "prises-en-charge", "Choc septique", "truefalse", 2,
    "Choc septique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Infection", "Hypotension"],
    "Définition",
    "Choc septique : hypotension nécessitant un vasopresseur pour une PAM ≥ 65 mmHg et lactates > 2 mmol/L malgré un remplissage adéquat. Prise en charge : antibiothérapie probabiliste à large spectre dans l’heure, cristalloïdes 30 mL/kg dans les 3 premières heures, noradrénaline ; hémisuccinate d’hydrocortisone si le besoin en noradrénaline persiste.",
    SSC, saisie=vrai_faux("V Lactates > 2 mmol/L | Lactates > 10 mmol/L", "V Antibiotique dans l’heure | Antibiotique à 24 heures", "V Hydrocortisone si noradrénaline persistante | Hydrocortisone en première intention avant remplissage")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("choc-a3-pos1", "332-13", "prises-en-charge", "Anaphylaxie : position", "unique", 2,
    "Anaphylaxie avec gêne respiratoire et tension conservée : comment installer le patient ?",
    ["Demi-assise"],
    ["Allergie", "Choc"],
    "Position",
    "Choc anaphylactique : arrêt de l’allergène, adrénaline IM 0,01 mg/kg (0,5 mg adulte, 0,3 mg en auto-injecteur, 0,3 mg chez l’enfant de plus de 30 kg), renouvelable ; position allongée jambes surélevées, ou demi-assise si dyspnée ; remplissage, oxygène ; corticoïdes et antihistaminiques en complément seulement.",
    SFMU, saisie=unique("+Demi-assise", "Décubitus ventral", "Trendelenburg strict", "Position latérale de sécurité")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("choc-ov2-dis1", "332-06", "maladies", "Choc distributif : profil", "unique", 3,
    "Choc, extrémités chaudes, pression diastolique basse, VG hyperkinétique : type de choc ?",
    ["Distributif"],
    ["Résistances", "Échographie"],
    "Profil",
    "Caractériser un choc : distributif (sepsis, anaphylaxie) = vasoplégie avec extrémités chaudes au début, pression diastolique basse, VG hyperkinétique ; cardiogénique = FEVG effondrée, débit bas ; hypovolémique = cavités petites hyperkinétiques, VCI collabée, extrémités froides ; obstructif = tamponnade ou embolie pulmonaire (VD dilaté, septum paradoxal).",
    CMIR, saisie=unique("+Distributif", "Cardiogénique", "Hypovolémique", "Obstructif")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("choc-e3-card1", "332-11", "prises-en-charge", "Choc cardiogénique : assistance", "multiple", 3,
    "Choc cardiogénique réfractaire : options thérapeutiques ?",
    ["ECMO veino-artérielle", "Assistance par Impella", "Traitement de la cause"],
    ["Cœur", "Choc"],
    "Options",
    "Choc cardiogénique : revascularisation urgente si infarctus, inotrope (dobutamine), noradrénaline si hypotension, pas de remplissage sauf infarctus du ventricule droit, ventilation si OAP ; si réfractaire : assistance circulatoire mécanique (ECMO veino-artérielle, Impella), discussion de greffe ; traitement de la cause (arythmie, complication mécanique).",
    CMIR, saisie=multiple("+ECMO veino-artérielle", "+Assistance par Impella", "+Traitement de la cause", "Remplissage massif de principe", "Bêtabloquant IV")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("choc-g3-ana1", "332-13", "prises-en-charge", "Anaphylaxie : choc réfractaire", "multiple", 3,
    "Choc anaphylactique réfractaire à l’adrénaline IM : mesures ?",
    ["Adrénaline IV titrée", "Remplissage vasculaire", "Glucagon si bêtabloquant"],
    ["Allergie", "Choc"],
    "Réfractaire",
    "Choc anaphylactique : adrénaline IM 0,01 mg/kg (0,5 mg adulte), répétable à 5 min, position allongée jambes surélevées, remplissage, oxygène ; réfractaire : adrénaline IV titrée en continu, remplissage massif, glucagon si bêtabloqué ; corticoïdes et antihistaminiques non prioritaires ; tryptase.",
    SFMU, saisie=multiple("+Adrénaline IV titrée", "+Remplissage vasculaire", "+Glucagon si bêtabloquant", "Antihistaminique en priorité", "Corticoïdes seuls")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("choc-h3-def1", "332-04", "seuils", "État de choc : seuils", "match", 2,
    "Paramètre et seuil évocateur de choc : appariez.",
    ["Appariement"],
    ["Choc", "Seuils"],
    "Seuils",
    "Le choc est une insuffisance circulatoire aiguë avec hypoperfusion tissulaire : PAS < 90 mmHg ou PAM < 65 mmHg (l’hypotension peut être retardée), pouls filant, marbrures, temps de recoloration cutanée > 3 secondes, oligurie, troubles de conscience ; lactates > 2 mmol/L orientent précocement.",
    SFMU, saisie=appariement(("PAS", "< 90 mmHg"), ("PAM", "< 65 mmHg"), ("Temps de recoloration", "> 3 secondes"), ("Lactates", "> 2 mmol/L"))))

# --- couverture 2026-12 (vague 52) ---
C(Carte("choc-t3-sto1", "332-09", "prises-en-charge", "Choc hémorragique : priorité", "unique", 2,
    "Choc hémorragique traumatique : priorité thérapeutique ?",
    ["Arrêt rapide du saignement"],
    ["Traumatisme", "Choc"],
    "Priorité",
    "Choc hémorragique : arrêt du saignement le plus vite possible (chirurgie, embolisation, garrot), remplissage limité, hypotension permissive en l’absence de traumatisme crânien, transfusion avec ratio plasma/CGR élevé, acide tranexamique, prévention de la triade létale (hypothermie, acidose, coagulopathie).",
    EUR, saisie=unique("+Arrêt rapide du saignement", "Remplissage massif par cristalloïdes", "Corticothérapie à forte dose", "Imagerie corps entier avant tout geste")))
C(Carte("choc-t3-pa1", "332-04", "signes", "Choc débutant : pression artérielle", "unique", 2,
    "État de choc débutant : pression artérielle ?",
    ["Peut rester normale"],
    ["Choc", "Tension"],
    "Pression",
    "Le choc est une insuffisance circulatoire aiguë avec hypoperfusion tissulaire : tachycardie, pouls filant, marbrures (extensives = gravité), temps de recoloration allongé, oligurie, troubles de conscience, lactates élevés ; l’hypotension peut être retardée, compensée au début par la vasoconstriction.",
    SFMU, saisie=unique("+Peut rester normale", "Toujours effondrée", "Toujours élevée", "Imprenable dès le début du choc")))
C(Carte("choc-t3-hyp1", "332-05", "etiologies", "Choc et diarrhée profuse", "unique", 2,
    "Choc avec diarrhée profuse et pli cutané : mécanisme ?",
    ["Hypovolémique"],
    ["Choc", "Pertes"],
    "Mécanisme",
    "Diagnostic étiologique d’un choc : l’anamnèse et la clinique orientent (diarrhée profuse, hémorragie : hypovolémique ; foyer infectieux : septique ; turgescence jugulaire et crépitants : cardiogénique ; urticaire et bronchospasme : anaphylactique ; turgescence sans crépitants : obstructif) ; l’échocardiographie précise le mécanisme.",
    SFMU, saisie=unique("+Hypovolémique", "Cardiogénique", "Obstructif", "Anaphylactique")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("choc-ov1-ns", "332-09", "prises-en-charge", "Choc hémorragique : soluté", "unique", 3,
    "Choc hémorragique : soluté de remplissage de première intention ?",
    ["Sérum physiologique"],
    ["Cristalloïdes", "NaCl 0,9 %"],
    "Remplissage",
    "Choc hémorragique : remplissage par cristalloïdes (sérum physiologique, Ringer lactate) en volume limité (hypotension permissive : PAS 80-90 mmHg en l’absence de traumatisme crânien grave), transfusion précoce (CGR, plasma, plaquettes), acide tranexamique dans les 3 heures d’un traumatisme, noradrénaline si hypotension persistante, et contrôle du saignement ; hydroxyéthylamidons à éviter, glucosé hypotonique inadapté.",
    SFMU, saisie=unique("+Sérum physiologique", "Albumine à 20 %", "Glucosé à 5 %", "Hydroxyéthylamidon")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-332-01", "332-01", "maladies", "État de choc", "unique", 4,
    "Choc septique : quel lactate, malgré le remplissage, le définit ?",
    ["> 2 mmol/L"],
    ["Vasopresseur pour PAM ≥ 65", "Sepsis-3"],
    "Seuil",
    "Sepsis, vasopresseur nécessaire et lactate > 2 mmol/L malgré un remplissage adéquat.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+> 2 mmol/L", "> 0,5 mmol/L", "> 8 mmol/L", "> 10 mmol/L")))
C(Carte("v70-332-02", "332-01", "signes", "État de choc", "unique", 4,
    "Marbrures d’un choc : où débutent-elles ?",
    ["Aux genoux"],
    ["Score de 0 à 5", "Hypoperfusion cutanée"],
    "Sémiologie",
    "Le score de marbrures part de la rotule ; il est lié à la mortalité.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Aux genoux", "Au visage", "Aux paumes", "Au dos")))
C(Carte("v70-332-03", "332-02", "etiologies", "État de choc", "unique", 5,
    "Choc avec bradycardie après traumatisme du rachis : quel type ?",
    ["Neurogénique"],
    ["Vasoplégie sympathique", "Peau chaude"],
    "Étiologie",
    "Perte du tonus sympathique : hypotension et bradycardie, peau chaude.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Neurogénique", "Hémorragique", "Septique", "Anaphylactique")))
C(Carte("v70-332-04", "332-02", "etiologies", "État de choc", "unique", 4,
    "Choc cardiogénique : quelle cause est la plus fréquente ?",
    ["Infarctus du myocarde"],
    ["Coronarographie", "Ventricule gauche"],
    "Étiologie",
    "Infarctus étendu ou compliqué : première cause.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Infarctus du myocarde", "Péricardite sèche", "Rupture d’anévrisme aortique", "Prolapsus mitral")))
C(Carte("v70-332-05", "332-08", "medicaments", "État de choc", "unique", 5,
    "Choc hémorragique : pression systolique visée avant le contrôle du saignement ?",
    ["80 à 90 mmHg"],
    ["Hypotension permissive", "Sauf traumatisme crânien"],
    "Seuil",
    "80-90 mmHg de systolique ; 110 ou PAM ≥ 80 si traumatisme crânien grave.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+80 à 90 mmHg", "50 à 60 mmHg", "120 à 130 mmHg", "140 à 160 mmHg")))
C(Carte("v70-332-06", "332-08", "medicaments", "État de choc", "unique", 5,
    "Choc hémorragique : quel antifibrinolytique dans les 3 heures ?",
    ["Acide tranexamique"],
    ["1 g en 10 min", "Traumatisme"],
    "Traitement",
    "1 g IV puis 1 g sur 8 heures, dans les 3 heures.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Acide tranexamique", "Vitamine K", "Concentré de prothrombine", "Desmopressine")))
C(Carte("v70-332-07", "332-08", "medicaments", "État de choc", "unique", 4,
    "Choc septique : quel vasopresseur en première intention ?",
    ["Noradrénaline"],
    ["PAM ≥ 65", "Seringue électrique"],
    "Traitement",
    "Noradrénaline, possible d’abord sur voie périphérique.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Noradrénaline", "Phényléphrine", "Éphédrine", "Isoprénaline")))
C(Carte("v70-332-08", "332-13", "medicaments", "Choc anaphylactique", "unique", 4,
    "Choc anaphylactique : quel remplissage associer ?",
    ["Cristalloïde"],
    ["Bolus rapide", "Gélatines allergisantes"],
    "Traitement",
    "Cristalloïde isotonique, 500 mL chez l’adulte, 10-20 mL/kg chez l’enfant.",
    ("SFMU-SFAR · Prise en charge de l’anaphylaxie en médecine d’urgence, 2016 ; EAACI 2021", "https://www.sfmu.org"), saisie=unique("+Cristalloïde", "Albumine", "Glucosé à 5 %", "Gélatine")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-332-09", "332-07", "biologie", "Choc hémorragique", "unique", 6,
    "Hémorragie massive : quel facteur de coagulation chute en premier ?",
    ["Fibrinogène"],
    ["Cible > 1,5 à 2 g/L", "Concentré ou plasma"],
    "Biologie",
    "Associer calcium, réchauffement et transfusion équilibrée.",
    ("European guideline on management of major bleeding and coagulopathy following trauma, 6th ed. Crit Care 2023;27:80", "https://doi.org/10.1186/s13054-023-04327-7"), saisie=unique("+Fibrinogène", "Facteur VIII", "Facteur von Willebrand", "Prothrombine")))
C(Carte("v70-332-10", "332-13", "biologie", "Choc anaphylactique", "unique", 6,
    "Anaphylaxie : quel dosage confirme la dégranulation des mastocytes ?",
    ["Tryptase"],
    ["1 à 2 heures après", "Puis taux de base à 24 h"],
    "Biologie",
    "Une tryptase de base élevée fait chercher une mastocytose.",
    ("SFMU-SFAR · Prise en charge de l’anaphylaxie en médecine d’urgence, 2016 ; EAACI 2021", "https://www.sfmu.org"), saisie=unique("+Tryptase", "Cortisol", "Complément C4", "CRP")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-332-11", "332-04", "signes", "État de choc", "unique", 6,
    "Choc : que traduit un temps de recoloration allongé ?",
    ["Vasoconstriction cutanée"],
    ["> 3 secondes", "Genoux marbrés"],
    "Sémiologie",
    "Le choc septique débutant peut garder une peau chaude.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Vasoconstriction cutanée", "Anémie ferriprive", "Fièvre", "Jaunisse")))
C(Carte("v70-332-12", "332-04", "signes", "État de choc", "unique", 7,
    "Choc : que mesure la pression pulsée pincée ?",
    ["Baisse du volume d’éjection"],
    ["PAS – PAD", "Hémorragie"],
    "Sémiologie",
    "Une différentielle large oriente plutôt vers un choc vasoplégique.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Baisse du volume d’éjection", "Hausse des résistances seules", "Excès de volume", "Fièvre")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-332-13", "332-02", "mecanismes", "États de choc", "unique", 7,
    "Choc et pâleur, hémoglobine normale à l’arrivée : quel type craindre ?",
    ["Hémorragique"],
    ["Perte de sang total", "Dilution retardée"],
    "Mécanisme",
    "L’hémoglobine ne baisse qu’après remplissage.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Hémorragique", "Neurogénique", "Anaphylactique", "Septique")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-332-14", "332-08", "prises-en-charge", "État de choc", "unique", 6,
    "État de choc : quelle position adopter si le patient respire bien ?",
    ["Jambes surélevées"],
    ["Retour veineux", "Équivaut à 300 mL"],
    "Geste",
    "En cas d’OAP : demi-assis au contraire.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Jambes surélevées", "Assis, jambes pendantes", "Debout", "Tête surélevée")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-332-15", "332-05", "signes", "État de choc", "unique", 7,
    "Choc avec polypnée ample et haleine de pomme : quelle cause ?",
    ["Acidocétose"],
    ["Hypovolémie par polyurie", "Glycémie"],
    "Sémiologie",
    "Remplissage puis insuline.",
    ("SFMU-SFAR · Prise en charge de l’anaphylaxie en médecine d’urgence, 2016 ; EAACI 2021", "https://www.sfmu.org"), saisie=unique("+Acidocétose", "Tamponnade", "Anaphylaxie", "Embolie")))
C(Carte("v70-332-16", "332-05", "signes", "État de choc", "unique", 7,
    "Choc avec mélanodermie et hyponatrémie : quelle glande ?",
    ["Surrénale"],
    ["Vomissements, douleur abdominale", "Hydrocortisone"],
    "Anatomie",
    "Cortisol avant traitement, sans attendre.",
    ("SFMU-SFAR · Prise en charge de l’anaphylaxie en médecine d’urgence, 2016 ; EAACI 2021", "https://www.sfmu.org"), saisie=unique("+Surrénale", "Thyroïde", "Pancréas", "Parathyroïde")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-332-17", "332-11", "medicaments", "Choc cardiogénique", "unique", 7,
    "Choc cardiogénique avec PAM à 50 : quel vasopresseur ?",
    ["Noradrénaline"],
    ["Avant ou avec la dobutamine", "Voie centrale"],
    "Traitement",
    "Dopamine : plus d’arythmies.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Noradrénaline", "Adrénaline en bolus répétés", "Éphédrine", "Phényléphrine")))
C(Carte("v70-332-18", "332-12", "medicaments", "Choc obstructif", "unique", 7,
    "Tamponnade : quel médicament éviter ?",
    ["Diurétique"],
    ["Précharge indispensable", "Drainage"],
    "Traitement",
    "Remplissage prudent en attente.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Diurétique", "Cristalloïde", "Noradrénaline", "Atropine")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-332-19", "332-03", "mecanismes", "États de choc", "unique", 7,
    "Choc obstructif : quel exemple faut-il citer en premier ?",
    ["Embolie pulmonaire massive"],
    ["Tamponnade, pneumothorax compressif aussi", "Turgescence jugulaire"],
    "Mécanisme",
    "Obstacle au remplissage ou à l’éjection.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Embolie pulmonaire massive", "Hémorragie", "Anaphylaxie", "Pancréatite")))
C(Carte("v70-332-20", "332-09", "biologie", "Choc hémorragique", "unique", 7,
    "Choc hémorragique : quel fibrinogène minimal maintenir ?",
    ["1,5 g/L"],
    ["Facteur le plus vite abaissé", "Concentrés disponibles"],
    "Seuil",
    "Deux grammes par litre dans l’hémorragie obstétricale.",
    ("European guideline on management of major bleeding and coagulopathy following trauma, 6th ed. Crit Care 2023;27:80", "https://doi.org/10.1186/s13054-023-04327-7"), saisie=unique("+1,5 g/L", "0,2 g/L", "10 g/L", "6 g/L")))
C(Carte("v70-332-21", "332-13", "mecanismes", "Choc anaphylactique", "unique", 7,
    "Adrénaline : quel récepteur lève le bronchospasme ?",
    ["Bêta-2"],
    ["Alpha-1 : vasoconstriction", "Bêta-1 : inotrope"],
    "Mécanisme",
    "Stabilise aussi les mastocytes.",
    ("SFMU-SFAR · Prise en charge de l’anaphylaxie en médecine d’urgence, 2016 ; EAACI 2021", "https://www.sfmu.org"), saisie=unique("+Bêta-2", "Alpha-1", "Bêta-3", "Muscarinique")))
C(Carte("v71-332-01", "332-11", "etiologies", "Le cœur qui a soif", "unique", 3,
    "Infarctus inférieur, poumons clairs, jugulaires pleines, choc : quelle extension ?",
    ["Infarctus du ventricule droit"],
    ["V3R et V4R", "Pas de dérivé nitré"],
    "Extension",
    "Les dérivés nitrés aggravent l’hypotension.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Infarctus du ventricule droit", "Rupture du septum", "Infarctus de l’oreillette gauche", "Anévrisme de l’apex")))
C(Carte("v71-332-02", "332-11", "medicaments", "Remonter la pression", "unique", 3,
    "Cœur défaillant et hypotension profonde : quelle catécholamine pour les vaisseaux ?",
    ["Noradrénaline"],
    ["Voie centrale", "Récepteurs alpha"],
    "Catécholamine",
    "La dobutamine est ajoutée pour la contraction.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Noradrénaline", "Isoprénaline", "Dobutamine seule", "Éphédrine orale")))
C(Carte("v71-332-03", "332-08", "medicaments", "Le premier flacon", "unique", 1,
    "PAS à 75, marbrures, cause encore inconnue : que perfuser en quinze minutes ?",
    ["Cristalloïdes 500 mL"],
    ["Sérum salé ou Ringer", "Réévaluer après chaque bolus"],
    "Perfusion",
    "On réévalue après chaque bolus.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Cristalloïdes 500 mL", "Glucosé 5 % 1 L", "Albumine 20 % 100 mL", "Amidon 2 L")))
C(Carte("v71-332-04", "332-08", "prises-en-charge", "Le cœur est déjà plein", "unique", 1,
    "Choc avec orthopnée et veines du cou saillantes : perfuse-t-on deux litres ?",
    ["Non, contre-indiqué"],
    ["Choc cardiogénique", "Dobutamine à discuter"],
    "Réponse",
    "On discute la dobutamine.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Non, contre-indiqué", "Oui, en dix minutes", "Oui, avec de l’albumine", "Oui, avant tout examen")))
C(Carte("v71-332-05", "332-08", "seuils", "Assez, mais pas trop", "unique", 2,
    "Plaie de l’abdomen avant le bloc, conscience normale : quelle PAS tolérer ?",
    ["80 à 90 mmHg"],
    ["Hypotension permissive", "Ne pas décoller le caillot"],
    "Objectif",
    "Une tension trop haute décollerait le caillot.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+80 à 90 mmHg", "50 à 60 mmHg", "120 à 130 mmHg", "140 à 150 mmHg")))
C(Carte("v71-332-06", "332-08", "medicaments", "Trois heures pour agir", "unique", 1,
    "Accident de moto, bassin instable, choc : quel médicament injecter avant H3 ?",
    ["Acide tranexamique"],
    ["Bloque la fibrinolyse", "1 g en dix minutes puis 1 g"],
    "Médicament",
    "On donne 1 g en dix minutes, puis 1 g en huit heures.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Acide tranexamique", "Vitamine K", "Héparine", "Sulfate de protamine")))
C(Carte("v71-332-07", "332-08", "medicaments", "Resserrer les vaisseaux", "unique", 1,
    "Choc d’origine infectieuse, PAM à 52 malgré 30 mL/kg : quelle amine brancher ?",
    ["Noradrénaline"],
    ["Effet alpha dominant", "PAM visée 65 mmHg"],
    "Amine",
    "On vise une PAM de 65 mmHg.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Noradrénaline", "Dopamine", "Dobutamine", "Isoprénaline")))
C(Carte("v71-332-08", "332-08", "prises-en-charge", "Le sang vers le cœur", "unique", 1,
    "Malaise hémorragique, conscient, sans dyspnée : comment l’installer sur le brancard ?",
    ["Jambes surélevées"],
    ["Retour veineux augmenté", "Contre-indiqué en cas d’OAP"],
    "Position",
    "Le retour veineux augmente aussitôt.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Jambes surélevées", "Assis, jambes pendantes", "À plat ventre", "Tête relevée à 45°")))
C(Carte("v71-332-09", "332-13", "medicaments", "Dans la cuisse", "unique", 1,
    "Gorge serrée et malaise après des crevettes : par quelle voie injecter l’adrénaline ?",
    ["Intramusculaire"],
    ["Face antérolatérale de la cuisse", "0,5 mg chez l’adulte"],
    "Voie",
    "On pique la face antérolatérale de la cuisse.",
    ("SFMU-SFAR · Prise en charge de l’anaphylaxie en médecine d’urgence, 2016 ; EAACI 2021", "https://www.sfmu.org"), saisie=unique("+Intramusculaire", "Sous-cutanée", "Sublinguale", "Intradermique")))
C(Carte("v71-332-10", "332-13", "prises-en-charge", "Assis plutôt que couché", "unique", 2,
    "Piqûre de guêpe, sibilants, PA à 125/75 : quelle installation facilite sa respiration ?",
    ["Demi-assise"],
    ["Dyspnée au premier plan", "Couché seulement si hypotension"],
    "Position",
    "On allonge le malade si la tension chute.",
    ("SFMU-SFAR · Prise en charge de l’anaphylaxie en médecine d’urgence, 2016 ; EAACI 2021", "https://www.sfmu.org"), saisie=unique("+Demi-assise", "Trendelenburg", "Décubitus ventral", "Décubitus dorsal strict")))
C(Carte("v71-332-11", "332-13", "medicaments", "Des litres après l’injection", "unique", 1,
    "Réaction allergique grave, 65/30 après adrénaline : que perfuser largement ?",
    ["Cristalloïde"],
    ["20 mL/kg en débit libre", "Fuite capillaire massive"],
    "Soluté",
    "On passe 20 mL/kg en débit libre.",
    ("SFMU-SFAR · Prise en charge de l’anaphylaxie en médecine d’urgence, 2016 ; EAACI 2021", "https://www.sfmu.org"), saisie=unique("+Cristalloïde", "Glucosé hypotonique", "Plasma frais", "Bicarbonate")))
C(Carte("v71-332-12", "332-13", "biologie", "Un témoin des mastocytes", "unique", 2,
    "Choc inexpliqué à l’induction anesthésique : quel dosage sanguin faire dans les deux heures ?",
    ["Tryptase"],
    ["Pic en une à deux heures", "À refaire après 24 heures"],
    "Dosage",
    "On la refait après 24 heures pour comparaison.",
    ("SFMU-SFAR · Prise en charge de l’anaphylaxie en médecine d’urgence, 2016 ; EAACI 2021", "https://www.sfmu.org"), saisie=unique("+Tryptase", "Troponine", "Procalcitonine", "Cortisol")))
C(Carte("v71-332-13", "332-13", "mecanismes", "Ouvrir les bronches", "unique", 2,
    "Adrénaline et sibilants qui cèdent : sur quel récepteur agit-elle ?",
    ["Bêta-2"],
    ["Muscle lisse relâché", "Cible aussi du salbutamol"],
    "Récepteur",
    "C’est aussi la cible du salbutamol.",
    ("SFMU-SFAR · Prise en charge de l’anaphylaxie en médecine d’urgence, 2016 ; EAACI 2021", "https://www.sfmu.org"), saisie=unique("+Bêta-2", "Alpha-1", "Muscarinique M3", "Histaminique H1")))
C(Carte("v71-332-14", "332-09", "seuils", "Une pression juste suffisante", "unique", 2,
    "Fracture ouverte du bassin, Glasgow 15, saignement actif : quelle pression moyenne accepter ?",
    ["50 à 60 mmHg"],
    ["Avant l’hémostase", "Au moins 80 en cas de traumatisme crânien grave"],
    "PAM",
    "Elle monte à 80 si le crâne est gravement atteint.",
    ("European guideline on management of major bleeding and coagulopathy following trauma, 6th ed. Crit Care 2023;27:80", "https://doi.org/10.1186/s13054-023-04327-7"), saisie=unique("+50 à 60 mmHg", "30 à 40 mmHg", "80 à 90 mmHg", "100 à 110 mmHg")))
C(Carte("v71-332-15", "332-09", "medicaments", "Un plasma pour chaque culot", "unique", 2,
    "Apporter tôt des facteurs de coagulation : quelle proportion avec les globules rouges ?",
    ["1:1 à 1:2"],
    ["Facteurs de coagulation apportés tôt", "Plaquettes associées"],
    "Rapport",
    "On y associe des plaquettes.",
    ("European guideline on management of major bleeding and coagulopathy following trauma, 6th ed. Crit Care 2023;27:80", "https://doi.org/10.1186/s13054-023-04327-7"), saisie=unique("+1:1 à 1:2", "1:5 à 1:6", "1:8 à 1:10", "5:1 à 6:1")))
C(Carte("v71-332-16", "332-09", "prises-en-charge", "Boucher la fuite", "unique", 1,
    "Polytraumatisé en choc, trois culots déjà passés : quel but passe avant le remplissage ?",
    ["Arrêt rapide du saignement"],
    ["Garrot, compression, bloc ou embolisation", "Horloge en marche"],
    "Priorité",
    "On y parvient par garrot, compression, bloc ou embolisation.",
    ("European guideline on management of major bleeding and coagulopathy following trauma, 6th ed. Crit Care 2023;27:80", "https://doi.org/10.1186/s13054-023-04327-7"), saisie=unique("+Arrêt rapide du saignement", "Scanner complet répété", "Normalisation du pH", "Correction de la fièvre")))
C(Carte("v71-332-17", "332-09", "medicaments", "Une poche toute simple", "unique", 1,
    "Blessé exsangue, sang pas encore livré : quel soluté en attendant ?",
    ["Sérum physiologique"],
    ["Cristalloïde isotonique", "Volume limité pour ne pas diluer"],
    "Soluté",
    "On limite le volume pour ne pas diluer le sang.",
    ("European guideline on management of major bleeding and coagulopathy following trauma, 6th ed. Crit Care 2023;27:80", "https://doi.org/10.1186/s13054-023-04327-7"), saisie=unique("+Sérum physiologique", "Glucosé à 5 %", "Eau stérile", "Hydroxyéthylamidon")))
C(Carte("v71-332-18", "332-09", "seuils", "Le ciment du caillot", "unique", 2,
    "Hémorragie grave : au-dessous de quel fibrinogène prescrire des concentrés ?",
    ["1,5 g/L"],
    ["Premier facteur à s’effondrer", "Contrôle répété au bloc"],
    "Seuil",
    "C’est le premier facteur à s’effondrer.",
    ("European guideline on management of major bleeding and coagulopathy following trauma, 6th ed. Crit Care 2023;27:80", "https://doi.org/10.1186/s13054-023-04327-7"), saisie=unique("+1,5 g/L", "0,2 g/L", "4 g/L", "6 g/L")))
C(Carte("v71-332-19", "332-05", "maladies", "Le cœur dans un étau", "unique", 1,
    "Suites d’une chirurgie cardiaque, pression basse, bruits du cœur assourdis : quelle cause de choc ?",
    ["Tamponnade"],
    ["Écho au lit", "Drainage en urgence"],
    "Cause",
    "L’échographie au lit la confirme.",
    ("SFMU-SFAR · Prise en charge de l’anaphylaxie en médecine d’urgence, 2016 ; EAACI 2021", "https://www.sfmu.org"), saisie=unique("+Tamponnade", "Embolie gazeuse", "Sepsis", "Hémorragie digestive")))
C(Carte("v71-332-20", "332-05", "mecanismes", "Quelques minutes après la piqûre", "unique", 1,
    "Guêpe avalée, plaques, voix rauque, pression à 60 : quel type de choc ?",
    ["Anaphylactique"],
    ["Adrénaline IM", "Tryptase à doser"],
    "Type",
    "On injecte l’adrénaline dans la cuisse.",
    ("SFMU-SFAR · Prise en charge de l’anaphylaxie en médecine d’urgence, 2016 ; EAACI 2021", "https://www.sfmu.org"), saisie=unique("+Anaphylactique", "Cardiogénique", "Obstructif", "Hémorragique")))
C(Carte("v71-332-21", "332-05", "maladies", "La trachée se décale", "unique", 1,
    "Traumatisme du thorax ventilé, tympanisme d’un côté, pression effondrée : quelle cause ?",
    ["Pneumothorax compressif"],
    ["Diagnostic clinique, sans radiographie", "Emphysème sous-cutané"],
    "Cause",
    "Le diagnostic est clinique, on n’attend pas la radiographie.",
    ("SFMU-SFAR · Prise en charge de l’anaphylaxie en médecine d’urgence, 2016 ; EAACI 2021", "https://www.sfmu.org"), saisie=unique("+Pneumothorax compressif", "Contusion pulmonaire", "Bloc auriculo-ventriculaire", "Embolie graisseuse")))
C(Carte("v71-332-22", "332-05", "prises-en-charge", "Une aiguille avant la radio", "unique", 1,
    "Tympanisme et silence à droite, collapsus sous respirateur : que faire dans la minute ?",
    ["Exsufflation immédiate"],
    ["Deuxième espace ou ligne axillaire", "Drain ensuite"],
    "Geste",
    "Un drain est posé ensuite.",
    ("SFMU-SFAR · Prise en charge de l’anaphylaxie en médecine d’urgence, 2016 ; EAACI 2021", "https://www.sfmu.org"), saisie=unique("+Exsufflation immédiate", "Scanner thoracique", "Remplissage puis attente", "Gazométrie")))
C(Carte("v71-332-23", "332-05", "mecanismes", "Un réservoir vide", "unique", 1,
    "Vomissements depuis trois jours, veines plates, langue sèche, pression à 75 : quel type de choc ?",
    ["Hypovolémique"],
    ["Cristalloïdes", "Pressions de remplissage basses"],
    "Type",
    "On remplit par des cristalloïdes.",
    ("SFMU-SFAR · Prise en charge de l’anaphylaxie en médecine d’urgence, 2016 ; EAACI 2021", "https://www.sfmu.org"), saisie=unique("+Hypovolémique", "Cardiogénique", "Anaphylactique", "Obstructif")))
C(Carte("v71-332-24", "332-05", "complications", "Le sucre et la soif", "unique", 1,
    "Adolescent maigri, soif, vomissements, respiration de Kussmaul, pression basse : quelle cause ?",
    ["Acidocétose"],
    ["Glycémie et cétonémie au doigt", "Insuline et remplissage"],
    "Cause",
    "La glycémie et la cétonémie se lisent au doigt.",
    ("SFMU-SFAR · Prise en charge de l’anaphylaxie en médecine d’urgence, 2016 ; EAACI 2021", "https://www.sfmu.org"), saisie=unique("+Acidocétose", "Insuffisance hépatique", "Intoxication au CO", "Alcalose")))
C(Carte("v71-332-25", "332-05", "etiologies", "Une hormone qui manque", "unique", 2,
    "Corticoïdes arrêtés d’un coup, vomissements, hypoglycémie, collapsus : quelle glande ne répond plus ?",
    ["Surrénale"],
    ["Hydrocortisone sans attendre", "Kaliémie parfois haute"],
    "Glande",
    "On donne l’hydrocortisone sans attendre.",
    ("SFMU-SFAR · Prise en charge de l’anaphylaxie en médecine d’urgence, 2016 ; EAACI 2021", "https://www.sfmu.org"), saisie=unique("+Surrénale", "Thyroïde", "Parathyroïde", "Pancréas endocrine")))
C(Carte("v71-332-26", "332-05", "mecanismes", "La pompe a lâché", "unique", 1,
    "Infarctus antérieur étendu, extrémités froides, œdème pulmonaire : quel type de choc ?",
    ["Cardiogénique"],
    ["Index cardiaque bas", "Pressions de remplissage hautes"],
    "Type",
    "L’index cardiaque est bas, les pressions de remplissage hautes.",
    ("SFMU-SFAR · Prise en charge de l’anaphylaxie en médecine d’urgence, 2016 ; EAACI 2021", "https://www.sfmu.org"), saisie=unique("+Cardiogénique", "Distributif", "Obstructif", "Neurogénique")))
C(Carte("v71-332-27", "332-02", "maladies", "Debout pour la première fois", "unique", 1,
    "Prothèse de hanche à J8, collapsus au premier lever, cœur droit dilaté : quelle cause ?",
    ["Embolie pulmonaire grave"],
    ["Thrombolyse discutée", "Auscultation propre"],
    "Cause",
    "La thrombolyse se discute.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Embolie pulmonaire grave", "Infarctus inférieur", "Sepsis de prothèse", "Choc hémorragique")))
C(Carte("v71-332-28", "332-02", "mecanismes", "Les vaisseaux s’ouvrent d’un coup", "unique", 2,
    "Curarisant injecté, pression à 50, plaques, bronchospasme : comment classer ce choc ?",
    ["Distributif anaphylactique"],
    ["Vasodilatation brutale", "Adrénaline titrée"],
    "Type",
    "La vasodilatation est brutale.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Distributif anaphylactique", "Cardiogénique primitif", "Obstructif", "Hypovolémique hémorragique")))
C(Carte("v71-332-29", "332-02", "etiologies", "Une artère bouchée, une pompe qui lâche", "unique", 1,
    "Choc de cause cardiaque aux soins intensifs : quelle maladie en est le plus souvent responsable ?",
    ["Infarctus du myocarde"],
    ["Coronarographie en urgence", "Ventricule gauche étendu"],
    "Cause",
    "La coronarographie est faite en urgence.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Infarctus du myocarde", "Myocardite virale", "Rupture de valve", "Trouble du rythme")))
C(Carte("v71-332-30", "332-02", "mecanismes", "Une moelle coupée", "unique", 2,
    "Plongeon en eau peu profonde, tétraplégie, 45 battements par minute, peau chaude : quel choc ?",
    ["Neurogénique"],
    ["Tonus sympathique perdu", "Vasopresseur"],
    "Type",
    "Le tonus sympathique est perdu.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Neurogénique", "Hémorragique", "Cardiogénique", "Septique")))
C(Carte("v71-332-31", "332-02", "biologie", "Un chiffre faussement rassurant", "unique", 2,
    "Accident de scooter, ventre tendu, pouls à 130, hémoglobine à 13 : quel choc redouter ?",
    ["Hémorragique"],
    ["Hémodilution tardive", "FAST échographie"],
    "Type",
    "L’hémoglobine ne baisse qu’avec la dilution.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Hémorragique", "Vagal", "Septique", "Neurogénique")))
C(Carte("v71-332-32", "332-12", "prises-en-charge", "Un tube qui tue", "unique", 3,
    "Cœur comprimé par un épanchement, malade conscient et polypnéique : quel geste respiratoire redouter ?",
    ["Intubation"],
    ["Pression positive, retour veineux effondré", "Drainer d’abord"],
    "Geste",
    "La pression positive effondre le retour veineux.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Intubation", "Lunettes à oxygène", "Position demi-assise", "Masque à haute concentration")))
C(Carte("v71-332-33", "332-12", "medicaments", "Garder les veines pleines", "unique", 2,
    "Tamponnade et jugulaires gonflées, chevilles œdémateuses : quelle ampoule laisser fermée ?",
    ["Diurétique"],
    ["Précharge à maintenir", "Remplissage"],
    "Classe",
    "Il réduit la précharge.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Diurétique", "Sérum salé", "Oxygène", "Adrénaline")))
C(Carte("v71-332-34", "332-04", "mecanismes", "Un pouls qui se resserre", "unique", 7,
    "Tension à 90/75 chez un traumatisé : que traduit cet écart réduit ?",
    ["Une baisse du volume d’éjection"],
    ["Hémorragie", "Tachycardie"],
    "Signification",
    "Elle précède souvent la chute de la systolique.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Une baisse du volume d’éjection", "Une vasoplégie", "Une rigidité artérielle", "Une fuite aortique")))
C(Carte("v71-332-35", "332-04", "mecanismes", "Le sang quitte la peau", "unique", 6,
    "Genoux marbrés du choc : quel mécanisme ?",
    ["Vasoconstriction cutanée"],
    ["Tonus sympathique", "Extrémités froides"],
    "Mécanisme",
    "Le sang est redistribué vers le cœur et le cerveau.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Vasoconstriction cutanée", "Vasodilatation cutanée", "Hémolyse sous-cutanée", "Thrombose veineuse profonde")))
C(Carte("v71-332-36", "332-07", "biologie", "Le premier à manquer", "unique", 6,
    "Facteur de coagulation à garder au-dessus de 1,5 g/L pendant une hémorragie ?",
    ["Fibrinogène"],
    ["Hémorragie du post-partum", "Concentré"],
    "Facteur",
    "Son taux tombe avant les autres.",
    ("European guideline on management of major bleeding and coagulopathy following trauma, 6th ed. Crit Care 2023;27:80", "https://doi.org/10.1186/s13054-023-04327-7"), saisie=unique("+Fibrinogène", "Facteur VII", "Prothrombine", "Antithrombine")))
C(Carte("v71-332-37", "332-04", "seuils", "Le rein se tait", "unique", 6,
    "Oligurie du choc : quel débit urinaire horaire ?",
    ["< 0,5 mL/kg/h"],
    ["Sonde vésicale", "Hypoperfusion rénale"],
    "Débit",
    "Soit moins de 35 mL par heure pour 70 kg.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+< 0,5 mL/kg/h", "< 2 mL/kg/h", "< 3 mL/kg/h", "< 5 mL/kg/h")))
C(Carte("v71-332-38", "332-01", "seuils", "Un marqueur de souffrance", "unique", 4,
    "Sepsis-3 : quel lactate, avec un vasopresseur, fait parler de choc ?",
    ["> 2 mmol/L"],
    ["Noradrénaline", "Volémie corrigée"],
    "Taux",
    "La mortalité dépasse alors 40 %.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+> 2 mmol/L", "> 0,5 mmol/L", "> 10 mmol/L", "> 20 mmol/L")))
C(Carte("v71-332-39", "332-01", "signes", "Une peau en dentelle", "unique", 4,
    "Mottling score : où regarde-t-on les premières marbrures ?",
    ["Aux genoux"],
    ["De 0 à 5", "Vasoconstriction cutanée"],
    "Endroit",
    "Leur extension vers la cuisse annonce un pronostic grave.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Aux genoux", "Au front", "Aux paumes", "Au thorax")))
C(Carte("v71-332-40", "332-01", "seuils", "La pression qui irrigue", "unique", 5,
    "Réanimation d’un choc : quelle pression moyenne doit-on au moins dépasser ?",
    ["65 mmHg"],
    ["Cathéter artériel", "Noradrénaline titrée"],
    "Pression",
    "On vise plus haut chez un hypertendu chronique.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+65 mmHg", "45 mmHg", "95 mmHg", "120 mmHg")))
C(Carte("v71-332-41", "332-06", "imagerie", "Une sonde sous le sternum", "unique", 5,
    "Échographie en état de choc : quel aspect évoque une hypovolémie ?",
    ["Veine cave collabée"],
    ["Inspiration", "Remplissage"],
    "Aspect",
    "Un ventricule gauche petit et vif s’y associe souvent.",
    ("Collège national des enseignants de réanimation (CNER) · Référentiel de médecine intensive-réanimation, item 332", "https://www.ce-mir.fr"), saisie=unique("+Veine cave collabée", "Ventricule droit dilaté", "Épanchement compressif", "FEVG effondrée")))
