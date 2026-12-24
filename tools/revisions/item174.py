"""Item 174 · Pathologie infectieuse chez les migrants adultes et enfants."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

PILLY = ("CMIT · ECN Pilly, item 174 Pathologie infectieuse chez les migrants", "https://www.infectiologie.com")
HAS = ("HAS · Rendez-vous santé des personnes migrantes primo-arrivantes (2024) ; SPILF-HCSP · Bilan de santé des migrants (2015)", "https://www.has-sante.fr")

LOT = Lot(items=[174], theme={174: "infectio"}, icone={174: "microbe"}, etiquette={174: "Infections chez les migrants"})
C = LOT.cartes.append

C(Carte("migr-definition", "174-01", "sante-publique", "Définition d’un migrant", "single", 2,
    "Définition d’un immigré selon l’Insee ?",
    ["Né étranger à l’étranger, résidant en France"],
    ["Nationalité", "Lieu de naissance"],
    "Immigré",
    "Immigré (définition du Haut Conseil à l’intégration, Insee) : personne née étrangère à l’étranger et résidant en France ; la qualité d’immigré est permanente, même après acquisition de la nationalité française. Un étranger est une personne qui n’a pas la nationalité française. Un migrant, terme plus large, désigne toute personne qui quitte son pays pour s’installer durablement dans un autre (migrants économiques, demandeurs d’asile, réfugiés).",
    PILLY, saisie=unique("+Né étranger à l’étranger, résidant en France", "Personne de nationalité étrangère", "Personne née en France de parents étrangers", "Touriste séjournant moins de 3 mois")))
C(Carte("migr-pathologies", "174-02", "germes", "Principales infections des migrants", "multi", 1,
    "Principales pathologies infectieuses chez les migrants ?",
    ["Tuberculose"],
    ["Endémie virale", "Parasitoses"],
    "Pays d’origine",
    "Les pathologies infectieuses dépendent du pays d’origine, des conditions de migration et de vie en France : tuberculose (infection latente et maladie, incidence élevée dans les premières années après l’arrivée), hépatite B (Afrique subsaharienne, Asie), hépatite C, VIH (souvent acquis après l’arrivée en France), syphilis et autres IST, parasitoses (bilharziose, anguillulose, paludisme chez le voyageur retournant au pays), gale, infections à prévention vaccinale (rougeole). Les migrants ne sont pas un danger infectieux pour la population générale.",
    PILLY, saisie=multiple("+Tuberculose", "+Hépatite B chronique", "+Infection par le VIH", "+Bilharziose", "Maladie de Lyme", "Grippe aviaire")))
C(Carte("migr-strategie", "174-03", "biologie", "Stratégies d’examens selon l’épidémiologie", "match", 3,
    "Associez chaque infection à son examen de dépistage chez le migrant.",
    ["Anguillulose → sérologie strongyloïdes"],
    ["Bilharziose", "Tuberculose latente"],
    "Dépistage ciblé",
    "Examens orientés par la zone d’origine et la clinique : tuberculose latente par IGRA (ou intradermoréaction) chez l’enfant et l’adulte jeune et radiographie thoracique pour la tuberculose maladie ; sérologies VHB (AgHBs, anti-HBc, anti-HBs), VHC, VIH, syphilis ; sérologie de la bilharziose et bandelette urinaire (hématurie) pour les originaires d’Afrique subsaharienne ; sérologie de l’anguillulose (hyperéosinophilie, risque d’anguillulose maligne sous corticoïdes) ; hémogramme (éosinophilie, anémie, hémoglobinopathie) ; frottis-goutte épaisse si fièvre au retour d’une zone d’endémie palustre.",
    HAS, saisie=appariement(("Anguillulose", "Sérologie Strongyloides"), ("Bilharziose", "Sérologie et bandelette urinaire"), ("Tuberculose latente", "Test IGRA"), ("Hépatite B", "AgHBs, anti-HBc, anti-HBs"))))
C(Carte("migr-acces", "174-04", "sante-publique", "Accès aux soins des migrants", "match", 2,
    "Associez chaque situation administrative au dispositif d’accès aux soins.",
    ["Situation irrégulière plus de 3 mois → AME"],
    ["PUMa", "PASS"],
    "Droits",
    "Accès aux soins : protection universelle maladie (PUMa) pour les personnes en situation régulière résidant en France de façon stable (demandeurs d’asile dès le dépôt de la demande) avec complémentaire santé solidaire selon les ressources ; aide médicale de l’État (AME) pour les étrangers en situation irrégulière résidant en France depuis plus de 3 mois, sous condition de ressources ; dispositif des soins urgents et vitaux pour les autres ; permanences d’accès aux soins de santé (PASS) hospitalières pour toute personne sans couverture ; centres de santé associatifs. Recours à un interprète professionnel.",
    HAS, saisie=appariement(("Situation irrégulière depuis plus de 3 mois", "Aide médicale de l’État"), ("Demandeur d’asile", "Protection universelle maladie"), ("Aucune couverture à l’hôpital", "Permanence d’accès aux soins de santé"))))
C(Carte("migr-depistage", "174-05", "prises-en-charge", "Pathologies à dépister chez les migrants", "multi", 1,
    "Dépistages recommandés lors du bilan de santé d’un migrant primo-arrivant ?",
    ["Hépatites B et C"],
    ["Infections transmissibles", "Pays de forte endémie"],
    "Bilan systématique",
    "Bilan de santé proposé (consentement, confidentialité, interprète) : dépistage de la tuberculose (radiographie thoracique, IGRA selon l’âge), des hépatites B et C, du VIH, de la syphilis, des parasitoses selon la provenance (bilharziose, anguillulose), anémie et hémoglobinopathies, diabète et HTA, troubles psychiques (psychotraumatisme, très fréquent), santé bucco-dentaire, statut vaccinal ; examen gynécologique et dépistage du cancer du col selon l’âge ; recherche de mutilations sexuelles féminines.",
    HAS, saisie=multiple("+Hépatites B et C", "+VIH", "+Tuberculose", "+Psychotraumatisme", "Maladie de Lyme", "Dosage de PSA systématique")))
C(Carte("migr-prevention", "174-06", "prises-en-charge", "Prévention chez les migrants", "truefalse", 2,
    "Vrai ou faux sur la prévention chez les migrants ?",
    ["Conseils avant un voyage au pays d’origine"],
    ["Paludisme", "Visiting friends and relatives"],
    "Voyage",
    "Prévention : mise à jour des vaccinations, prévention des IST (préservatifs, PrEP, dépistage), prévention du paludisme et conseils aux voyageurs lors des retours au pays d’origine (les « visiting friends and relatives » ont un risque élevé de paludisme grave car ils perdent leur prémunition et prennent rarement une chimioprophylaxie), traitement de la tuberculose latente chez l’enfant et l’adulte jeune, vaccination contre l’hépatite B des contacts, accompagnement social et accès aux droits.",
    PILLY, saisie=vrai_faux("V Le migrant retournant au pays a un risque élevé de paludisme grave | Le migrant retournant au pays a un risque faible de paludisme", "V La PrEP fait partie de la prévention du VIH | La PrEP ne fait pas partie de la prévention du VIH", "F La prémunition protège durablement après l’installation en France | La prémunition se perd après l’installation en France", "F Le migrant est un danger infectieux pour la population")))
C(Carte("migr-vaccins", "174-07", "medicaments", "Vaccins à mettre à jour", "multi", 2,
    "Vaccins à mettre à jour chez un migrant au statut vaccinal inconnu ?",
    ["Diphtérie-tétanos-poliomyélite-coqueluche"],
    ["Calendrier français", "Mise à jour"],
    "Rattrapage",
    "Statut vaccinal inconnu : considérer la personne comme non vaccinée et appliquer le rattrapage selon le calendrier vaccinal français : diphtérie, tétanos, poliomyélite et coqueluche (dTcaP), rougeole-oreillons-rubéole (ROR, personnes nées après 1980 et femmes en âge de procréer non enceintes), hépatite B (si sérologie négative), méningocoques ACWY et papillomavirus selon l’âge, BCG chez l’enfant de moins de 15 ans exposé (selon les indications), pneumocoque et Haemophilus chez le jeune enfant, grippe et COVID selon les indications.",
    HAS, saisie=multiple("+dTcaP", "+ROR", "+Hépatite B si sérologie négative", "+Papillomavirus selon l’âge", "Fièvre jaune", "Rage")))

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 18) ---
C(Carte("migr-o-dep1", "174-05", "prises-en-charge", "Bilan de santé du migrant", "multiple", 3,
    "Migrant récemment arrivé : dépistages à proposer ?",
    ["Radiographie thoracique", "Sérologies VIH, VHB, VHC", "Troubles psychiques", "Santé bucco-dentaire"],
    ["Provenance", "Vulnérabilité"],
    "Bilan",
    "Bilan de santé proposé : tuberculose (radiographie thoracique), VIH, VHB, VHC, syphilis, parasitoses selon la provenance (anguillulose, bilharziose), troubles psychiques (psychotraumatisme), santé bucco-dentaire, mise à jour vaccinale, recherche de mutilations sexuelles féminines.",
    HAS, saisie=multiple("+Radiographie thoracique", "+Sérologies VIH, VHB, VHC", "+Troubles psychiques", "+Santé bucco-dentaire", "Coloscopie de dépistage", "Scintigraphie osseuse")))
C(Carte("migr-o-dep2", "174-05", "prises-en-charge", "Migrante : dépistage spécifique", "unique", 3,
    "Migrante d’Afrique de l’Ouest : examen à proposer avec tact ?",
    ["Recherche de mutilations sexuelles"],
    ["Excision", "Gynécologie"],
    "Femme",
    "Chez les femmes originaires de pays où elles sont pratiquées, rechercher des mutilations sexuelles féminines (complications, chirurgie réparatrice, protection des filles).",
    HAS, saisie=unique("+Recherche de mutilations sexuelles", "Densitométrie osseuse", "Mammographie bilatérale avant 30 ans d’âge", "Biopsie d’endomètre")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("migr-i-acc1", "174-04", "sante-publique", "Accès aux soins des migrants", "match", 4,
    "Situation et dispositif : appariez.",
    ["Appariement"],
    ["Couverture", "Ressources"],
    "Accès",
    "Situation régulière résidant de façon stable en France : protection universelle maladie (PUMa), avec complémentaire santé solidaire selon les ressources. Situation irrégulière depuis plus de 3 mois : aide médicale de l’État (AME), sous condition de ressources. Toute personne sans couverture : PASS hospitalières, soins urgents. Recours à un interprète professionnel.",
    PILLY, saisie=appariement(("Situation régulière stable", "PUMa"), ("Situation irrégulière", "AME"), ("Sans couverture à l’hôpital", "PASS"))))
C(Carte("migr-i-acc2", "174-04", "sante-publique", "AME", "vrai_faux", 4,
    "Aide médicale de l’État : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ressources", "Séjour"],
    "AME",
    "L’AME s’adresse aux personnes en situation irrégulière résidant en France depuis plus de 3 mois, sous condition de ressources. Les PASS accueillent toute personne sans couverture. Un interprète professionnel est recommandé.",
    PILLY, saisie=vrai_faux("V Sous condition de ressources | Sans condition de ressources", "V Résidence de plus de 3 mois | Résidence de plus de 3 ans", "V Interprète professionnel recommandé | Interprète familial recommandé")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("migr-l-pre1", "174-06", "prises-en-charge", "Prévention chez les migrants", "multiple", 3,
    "Migrant récemment arrivé : mesures de prévention ?",
    ["Mise à jour des vaccinations", "Traitement de la tuberculose latente de l’enfant", "Vaccination hépatite B des contacts"],
    ["Santé", "Dépistage"],
    "Prévention",
    "Bilan de santé : dépistage de la tuberculose (traitement de la tuberculose latente chez l’enfant et l’adulte jeune), VIH, VHB (vaccination contre l’hépatite B des contacts), VHC ; mise à jour des vaccinations ; accompagnement social. Les migrants retournant au pays prennent rarement une chimioprophylaxie antipaludique.",
    HAS, saisie=multiple("+Mise à jour des vaccinations", "+Traitement de la tuberculose latente de l’enfant", "+Vaccination hépatite B des contacts", "Coloscopie de dépistage à 30 ans", "Sérologie de la toxoplasmose chez l’homme")))
C(Carte("migr-l-pal1", "174-06", "prises-en-charge", "Migrants et paludisme", "truefalse", 3,
    "Migrants retournant au pays : vrai ou faux ?",
    ["Évaluer"],
    ["Voyage", "Paludisme"],
    "Risque",
    "Les migrants retournant visiter leur famille (VFR) prennent rarement une chimioprophylaxie antipaludique et perdent leur prémunition : ils représentent une grande part des paludismes d’importation. Les conseils au voyageur leur sont prioritaires.",
    PILLY, saisie=vrai_faux("V Chimioprophylaxie rarement prise | Chimioprophylaxie prise dans la grande majorité des cas", "V Prémunition perdue | Prémunition conservée à vie", "V Grande part du paludisme importé | Part négligeable du paludisme importé")))
C(Carte("migr-l-def1", "174-01", "sante-publique", "Immigré, étranger, migrant", "match", 3,
    "Immigré, étranger, migrant, terme et définition : appariez.",
    ["Appariement"],
    ["Statistique", "INSEE"],
    "Définitions",
    "Immigré (définition du Haut Conseil à l’intégration) : personne née étrangère à l’étranger et résidant en France ; la qualité d’immigré est permanente, même après acquisition de la nationalité française. Étranger : personne qui n’a pas la nationalité française. Migrant : terme plus large, désigne toute personne qui quitte son pays pour s’installer durablement dans un autre.",
    PILLY, saisie=appariement(("Immigré", "Né étranger à l’étranger"), ("Étranger", "Sans nationalité française"), ("Migrant", "Quitte son pays durablement"))))
C(Carte("migr-l-def2", "174-01", "sante-publique", "Qualité d’immigré", "unique", 3,
    "Immigré naturalisé français : statut statistique ?",
    ["Reste immigré"],
    ["Nationalité", "INSEE"],
    "Statut",
    "La qualité d’immigré est permanente : une personne née étrangère à l’étranger reste immigrée même après acquisition de la nationalité française ; elle n’est plus étrangère.",
    HAS, saisie=unique("+Reste immigré", "Devient non immigré", "Reste étranger", "Devient migrant")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("migr-a-dep1", "174-03", "biologie", "Dépistage chez les migrants", "multiple", 3,
    "Migrant d’Afrique subsaharienne : dépistages proposés ?",
    ["VIH, VHB, VHC", "Radiographie thoracique", "Sérologie de la bilharziose"],
    ["Bilan", "Origine"],
    "Bilan",
    "Examens orientés par la zone d’origine : sérologies VIH, VHB, VHC, radiographie thoracique pour la tuberculose maladie, sérologie de schistosomose et anguillulose pour les originaires d’Afrique subsaharienne (risque d’anguillulose maligne sous corticoïdes), frottis-goutte épaisse si fièvre au retour d’une zone d’endémie palustre.",
    HAS, saisie=multiple("+VIH, VHB, VHC", "+Radiographie thoracique", "+Sérologie de la bilharziose", "Coloscopie de routine", "Scanner cérébral")))
C(Carte("migr-a-dep2", "174-03", "biologie", "Anguillulose et corticoïdes", "unique", 3,
    "Migrant devant recevoir des corticoïdes : risque parasitaire ?",
    ["Anguillulose maligne"],
    ["Strongyloides", "Immunodépression"],
    "Bilan",
    "Les corticoïdes peuvent déclencher une anguillulose maligne (hyperinfestation à Strongyloides stercoralis) : sérologie ou traitement présomptif par ivermectine avant corticothérapie chez les sujets ayant séjourné en zone d’endémie.",
    HAS, saisie=unique("+Anguillulose maligne", "Toxoplasmose cérébrale", "Paludisme grave", "Amoebose hépatique")))
C(Carte("migr-a-dep3", "174-03", "biologie", "Fièvre chez un migrant", "unique", 2,
    "Migrant fébrile de retour d’une zone d’endémie palustre : examen urgent ?",
    ["Frottis-goutte épaisse"],
    ["Paludisme", "Retour"],
    "Urgence",
    "Une fièvre au retour d’une zone d’endémie palustre impose un frottis-goutte épaisse (ou test rapide) en urgence ; le migrant retournant au pays a perdu sa prémunition.",
    HAS, saisie=unique("+Frottis-goutte épaisse", "Sérologie de la dengue", "Coproculture", "ECBU")))
C(Carte("migr-a-pat1", "174-02", "maladies", "Infections des migrants", "truefalse", 3,
    "Santé des migrants : vrai ou faux ?",
    ["Évaluer"],
    ["Origine", "Précarité"],
    "Épidémiologie",
    "Les pathologies infectieuses dépendent du pays d’origine. La tuberculose a une incidence élevée dans les premières années après l’arrivée ; le VIH est souvent acquis après l’arrivée en France ; paludisme chez le voyageur retournant au pays ; infections à prévention vaccinale. Les migrants ne sont pas un danger infectieux pour la population générale.",
    HAS, saisie=vrai_faux("V Pas de danger pour la population générale | Danger infectieux majeur pour la population", "V VIH souvent acquis après l’arrivée | VIH acquis avant le départ seulement", "V Tuberculose fréquente les premières années | Tuberculose rare les premières années")))
C(Carte("migr-a-vac1", "174-07", "prises-en-charge", "Vaccins des migrants", "multiple", 3,
    "Migrant au statut vaccinal inconnu : conduite ?",
    ["Le considérer comme non vacciné", "Rattrapage selon le calendrier français", "ROR si né après 1980"],
    ["Migrant", "Arrivée"],
    "Vaccination",
    "Statut vaccinal inconnu : considérer la personne comme non vaccinée et appliquer le rattrapage selon le calendrier vaccinal français : dTcaPolio, ROR pour les personnes nées après 1980 et les femmes en âge de procréer non enceintes, hépatite B, pneumocoque selon le terrain.",
    HAS, saisie=multiple("+Le considérer comme non vacciné", "+Rattrapage selon le calendrier français", "+ROR si né après 1980", "Sérologies avant chaque vaccin", "Attendre le carnet du pays d’origine")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("migr-y2-dep1", "174-05", "sante-publique", "Dépistages chez les migrants", "multiple", 2,
    "Bilan de santé d’un migrant : dépistages ?",
    ["Hépatites B et C", "Tuberculose", "Psychotraumatisme"],
    ["Arrivée", "Bilan"],
    "Dépistage",
    "Dépistages : tuberculose, VIH, hépatites B et C, autres IST, parasitoses selon la provenance (bilharziose, anguillulose), statut vaccinal, santé mentale (psychotraumatisme très fréquent), mutilations sexuelles chez les femmes originaires de pays où elles sont pratiquées, cancer du col selon l’âge.",
    HAS, saisie=multiple("+Hépatites B et C", "+Tuberculose", "+Psychotraumatisme", "Sclérose en plaques", "Maladie de Lyme")))
C(Carte("migr-y2-def1", "174-01", "sante-publique", "Définition d’un immigré", "truefalse", 2,
    "Immigré selon le Haut Conseil à l’intégration : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Arrivée", "Statut"],
    "Définition",
    "Immigré (Haut Conseil à l’intégration) : personne née étrangère à l’étranger et résidant en France ; la qualité d’immigré est permanente, même après acquisition de la nationalité française. Le terme migrant est plus large (demandeurs d’asile, réfugiés…).",
    HAS, saisie=vrai_faux("V Statut conservé après naturalisation | Statut perdu après naturalisation", "V Né étranger à l’étranger | Né français à l’étranger", "V Migrant : terme plus large | Migrant : terme plus restreint")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("migr-e3-dep1", "174-05", "sante-publique", "Migrants : dépistages infectieux", "multiple", 2,
    "Migrant primo-arrivant : dépistages infectieux à proposer ?",
    ["VIH", "Bilharziose selon l’origine", "Tuberculose"],
    ["Migration", "Dépistage"],
    "Infections",
    "Bilan de santé du migrant primo-arrivant : dépistage VIH, hépatites B et C, tuberculose (radiographie thoracique ou test IGRA selon l’âge et l’origine), syphilis, parasitoses selon l’origine (bilharziose, anguillulose) ; santé mentale (psychotraumatisme), mutilations sexuelles ; mise à jour vaccinale.",
    HAS, saisie=multiple("+VIH", "+Bilharziose selon l’origine", "+Tuberculose", "Toxoplasmose", "Maladie de Lyme")))
C(Carte("migr-e3-vac1", "174-07", "prises-en-charge", "Migrants : vaccins", "multiple", 2,
    "Adulte migrant non vacciné : vaccins de rattrapage ?",
    ["DTP-coqueluche", "ROR", "Hépatite B selon sérologie"],
    ["Migration", "Vaccin"],
    "Rattrapage",
    "Migrant au statut vaccinal inconnu : considéré comme non vacciné ; rattrapage : diphtérie-tétanos-poliomyélite-coqueluche, ROR (nés après 1980), hépatite B (si sérologie négative), pneumocoque selon le terrain ; méningocoques ACWY, HPV selon l’âge.",
    HAS, saisie=multiple("+DTP-coqueluche", "+ROR", "+Hépatite B selon sérologie", "Fièvre jaune", "BCG chez l’adulte")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("migr-k3-dep1", "174-05", "sante-publique", "Migrants : pathologies à dépister", "multiple", 2,
    "Bilan de santé du migrant primo-arrivant : à rechercher ?",
    ["Psychotraumatisme", "Hépatite B", "Mutilations sexuelles féminines"],
    ["Migrant", "Dépistage"],
    "Bilan",
    "Bilan de santé proposé : tuberculose, VIH, hépatites B et C, IST, parasitoses selon la provenance (bilharziose, anguillulose), statut vaccinal (rattrapage), psychotraumatisme très fréquent, examen gynécologique et recherche de mutilations sexuelles chez les femmes originaires de pays où elles sont pratiquées, santé bucco-dentaire.",
    PILLY, saisie=multiple("+Psychotraumatisme", "+Hépatite B", "+Mutilations sexuelles féminines", "Mucoviscidose", "Maladie de Lyme")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-174-01", "174-04", "sante-publique", "Santé des migrants", "unique", 7,
    "Étranger en situation irrégulière : après combien de temps l’AME est-elle ouverte ?",
    ["3 mois de résidence"],
    ["Soins urgents avant", "Condition de ressources"],
    "Délai",
    "Renouvelée chaque année.",
    ("CMIT · ECN Pilly, item 174 Pathologie infectieuse chez les migrants", "https://www.infectiologie.com"), saisie=unique("+3 mois de résidence", "24 heures", "1 an", "5 ans")))
C(Carte("v70-174-02", "174-04", "sante-publique", "Santé des migrants", "unique", 7,
    "Avant l’ouverture des droits : quel lieu hospitalier soigne sans couverture ?",
    ["PASS"],
    ["Permanence d’accès aux soins", "Assistante sociale"],
    "Cadre légal",
    "Médicaments délivrés.",
    ("CMIT · ECN Pilly, item 174 Pathologie infectieuse chez les migrants", "https://www.infectiologie.com"), saisie=unique("+PASS", "CMP", "Maison de santé", "Pharmacie de garde")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-174-03", "174-02", "signes", "Santé des migrants", "unique", 7,
    "Primo-arrivant d’Afrique subsaharienne : quel examen pour la tuberculose ?",
    ["Radiographie thoracique"],
    ["Dans les 4 mois", "IGRA avant 18 ans aussi"],
    "Exploration",
    "Plus VIH, VHB, VHC.",
    ("CMIT · ECN Pilly, item 174 Pathologie infectieuse chez les migrants", "https://www.infectiologie.com"), saisie=unique("+Radiographie thoracique", "Crachats d’emblée", "IRM", "Ponction lombaire")))
C(Carte("v71-174-01", "174-05", "sante-publique", "Rendez-vous santé du migrant", "unique", 7,
    "Migrant primo-arrivant : dans quel délai idéal après l’arrivée proposer le bilan ?",
    ["4 mois"],
    ["Rendez-vous santé", "HCSP"],
    "Délai",
    "Le HCSP recommande un rendez-vous santé dans les 4 mois qui suivent l’arrivée, libre, confidentiel et pris en charge.",
    ("HCSP, bilan de santé des étrangers primo-arrivants, 2015", "https://www.hcsp.fr"), saisie=unique("+4 mois", "48 heures", "1 an", "2 ans")))
C(Carte("v71-174-02", "174-04", "sante-publique", "Demandeur d’asile", "unique", 7,
    "Demandeur d’asile majeur : quel délai avant d’ouvrir la protection universelle maladie ?",
    ["3 mois"],
    ["Carence", "Soins urgents couverts entre-temps"],
    "Délai",
    "Depuis 2020, trois mois de résidence sont exigés des demandeurs d’asile majeurs. Les mineurs sont couverts d’emblée.",
    ("CMIT · ECN Pilly, item 174 Pathologie infectieuse chez les migrants", "https://www.infectiologie.com"), saisie=unique("+3 mois", "24 heures", "1 mois", "12 mois")))
C(Carte("v71-174-03", "174-04", "prises-en-charge", "Consultation et langue", "unique", 5,
    "Patient migrant ne parlant pas français : qui doit traduire la consultation ?",
    ["Un interprète professionnel"],
    ["Confidentialité", "Neutralité"],
    "Personne",
    "L’interprète professionnel garantit l’exactitude et le secret (HAS 2017). Faire traduire un enfant l’expose et fausse l’échange.",
    ("CMIT · ECN Pilly, item 174 Pathologie infectieuse chez les migrants", "https://www.infectiologie.com"), saisie=unique("+Un interprète professionnel", "Son enfant scolarisé", "Un voisin", "Un agent d’accueil")))
C(Carte("v71-174-04", "174-03", "biologie", "Maladie de Chagas", "unique", 8,
    "Migrant d’Amérique du Sud, bloc de branche droit : quelle maladie dépister ?",
    ["Maladie de Chagas"],
    ["Sérologie", "Cardiopathie"],
    "Maladie",
    "Trypanosoma cruzi donne une cardiopathie des années après. On la dépiste aussi chez la femme enceinte.",
    ("HAS · Rendez-vous santé des personnes migrantes primo-arrivantes (2024) ; SPILF-HCSP · Bilan de santé des migrants (2015)", "https://www.has-sante.fr"), saisie=unique("+Maladie de Chagas", "Maladie du sommeil", "Leishmaniose viscérale", "Trypanosomiase africaine")))
C(Carte("v71-174-05", "174-03", "biologie", "Microcytose du migrant", "unique", 6,
    "Migrant, microcytose sans carence en fer : quel examen ?",
    ["Électrophorèse de l’hémoglobine"],
    ["Ferritine normale", "Conseil génétique"],
    "Examen",
    "On cherche un trait thalassémique ou une hémoglobine anormale. Le résultat compte pour un projet d’enfant.",
    ("HAS · Rendez-vous santé des personnes migrantes primo-arrivantes (2024) ; SPILF-HCSP · Bilan de santé des migrants (2015)", "https://www.has-sante.fr"), saisie=unique("+Électrophorèse de l’hémoglobine", "Myélogramme", "Sérologie parvovirus B19", "Fibroscopie")))
C(Carte("v71-174-06", "174-03", "complications", "Ver et corticoïdes", "unique", 7,
    "Quel parasite se dissémine quand on donne des corticoïdes à un migrant ?",
    ["Anguillule"],
    ["Ivermectine préventive", "Auto-infestation"],
    "Parasite",
    "Elle persiste des dizaines d’années dans l’intestin. On traite avant l’immunosuppression.",
    ("HAS · Rendez-vous santé des personnes migrantes primo-arrivantes (2024) ; SPILF-HCSP · Bilan de santé des migrants (2015)", "https://www.has-sante.fr"), saisie=unique("+Anguillule", "Ténia", "Oxyure", "Trichocéphale")))
C(Carte("v71-174-07", "174-03", "maladies", "Cœur et punaise", "unique", 7,
    "Quelle maladie parasitaire latino-américaine abîme le cœur ?",
    ["Chagas"],
    ["Trypanosoma cruzi", "Triatome"],
    "Maladie",
    "Bloc de branche droit, anévrisme de la pointe, mégacôlon. On dépiste la femme enceinte bolivienne.",
    ("HAS · Rendez-vous santé des personnes migrantes primo-arrivantes (2024) ; SPILF-HCSP · Bilan de santé des migrants (2015)", "https://www.has-sante.fr"), saisie=unique("+Chagas", "Leishmaniose", "Trypanosomiase africaine", "Bilharziose")))
C(Carte("v71-174-08", "174-03", "biologie", "Globules petits", "unique", 5,
    "Hématies petites avec ferritine normale chez un migrant : quel examen ?",
    ["Électrophorèse de l’hémoglobine"],
    ["Thalassémie", "Conseil génétique"],
    "Examen",
    "Elle dépiste aussi l’hémoglobine S. On propose alors le bilan au conjoint.",
    ("HAS · Rendez-vous santé des personnes migrantes primo-arrivantes (2024) ; SPILF-HCSP · Bilan de santé des migrants (2015)", "https://www.has-sante.fr"), saisie=unique("+Électrophorèse de l’hémoglobine", "Myélogramme", "Dosage de la B12", "Test de Coombs")))
C(Carte("v71-174-09", "174-05", "sante-publique", "Bilan de l’arrivant", "unique", 5,
    "Dans quel délai voir en bilan de santé un migrant nouvellement arrivé ?",
    ["4 mois"],
    ["Rendez-vous santé", "Dépistage, vaccins"],
    "Délai",
    "Tout contact plus précoce est bon à prendre. Les symptômes se voient tout de suite.",
    ("HAS · Rendez-vous santé des personnes migrantes primo-arrivantes (2024) ; SPILF-HCSP · Bilan de santé des migrants (2015)", "https://www.has-sante.fr"), saisie=unique("+4 mois", "48 heures", "2 ans", "5 ans")))
C(Carte("v71-174-10", "174-01", "sante-publique", "Étranger ou immigré", "unique", 5,
    "Quel critère sépare un étranger d’un immigré ?",
    ["Nationalité"],
    ["Immigré : lieu de naissance", "Définition fixe"],
    "Critère",
    "On cesse d’être étranger en devenant français, pas d’être immigré.",
    ("CMIT · ECN Pilly, item 174 Pathologie infectieuse chez les migrants", "https://www.infectiologie.com"), saisie=unique("+Nationalité", "Durée du séjour", "Langue parlée", "Métier")))
C(Carte("v71-174-11", "174-03", "germes", "Ver et corticoïdes", "unique", 6,
    "Quel ver élimine-t-on avant de donner des corticoïdes à une personne née aux Antilles ?",
    ["Anguillule"],
    ["Ivermectine", "Éosinophilie"],
    "Ver",
    "Une infestation peut durer des décennies.",
    ("HAS · Rendez-vous santé des personnes migrantes primo-arrivantes (2024) ; SPILF-HCSP · Bilan de santé des migrants (2015)", "https://www.has-sante.fr"), saisie=unique("+Anguillule", "Oxyure", "Ténia", "Ascaris")))
C(Carte("v71-174-12", "174-03", "complications", "Avant les corticoïdes", "unique", 5,
    "Quelle complication l’ivermectine prévient-elle avant une corticothérapie ?",
    ["Anguillulose maligne"],
    ["Antilles, Réunion, Afrique", "Éosinophiles élevés"],
    "Complication",
    "Les larves se disséminent et entraînent des bactéries dans le sang.",
    ("HAS · Rendez-vous santé des personnes migrantes primo-arrivantes (2024) ; SPILF-HCSP · Bilan de santé des migrants (2015)", "https://www.has-sante.fr"), saisie=unique("+Anguillulose maligne", "Paludisme grave", "Bilharziose", "Amibiase hépatique")))
C(Carte("v71-174-13", "174-03", "biologie", "Parasite dans l’hématie", "unique", 2,
    "Quel examen montre Plasmodium dans les globules rouges ?",
    ["Frottis-goutte épaisse"],
    ["Résultat en deux heures", "Parasitémie en %"],
    "Examen",
    "À répéter 12 à 24 heures plus tard s’il est négatif.",
    ("HAS · Rendez-vous santé des personnes migrantes primo-arrivantes (2024) ; SPILF-HCSP · Bilan de santé des migrants (2015)", "https://www.has-sante.fr"), saisie=unique("+Frottis-goutte épaisse", "Coproculture", "ECBU", "Intradermoréaction")))
C(Carte("v71-174-14", "174-02", "imagerie", "À l’arrivée en France", "unique", 1,
    "Migrant récent d’un pays très touché par la tuberculose : que faire même sans toux ?",
    ["Radiographie thoracique"],
    ["Dans les quatre mois", "IGRA avant 18 ans aussi"],
    "Examen",
    "Chez le jeune, on ajoute un test IGRA.",
    ("CMIT · ECN Pilly, item 174 Pathologie infectieuse chez les migrants", "https://www.infectiologie.com"), saisie=unique("+Radiographie thoracique", "Bronchoscopie avec lavage", "Scanner cérébral", "Biopsie pleurale")))
C(Carte("v71-174-15", "174-05", "prises-en-charge", "Les dents aussi", "unique", 2,
    "Migrant primo-arrivant : quel dépistage non infectieux est souvent oublié ?",
    ["La santé bucco-dentaire"],
    ["Caries", "Accès aux soins"],
    "Dépistage",
    "Les troubles psychiques sont aussi à rechercher.",
    ("HAS · Rendez-vous santé des personnes migrantes primo-arrivantes (2024) ; SPILF-HCSP · Bilan de santé des migrants (2015)", "https://www.has-sante.fr"), saisie=unique("+La santé bucco-dentaire", "La densité osseuse", "La vision nocturne", "Le groupe HLA")))
C(Carte("v71-174-16", "174-05", "germes", "Baigné dans le fleuve", "unique", 2,
    "Migrant d’Afrique subsaharienne : quelle parasitose dépister selon l’origine ?",
    ["La bilharziose"],
    ["Hématurie", "Praziquantel"],
    "Parasitose",
    "On propose aussi une radiographie du thorax et trois sérologies virales.",
    ("HAS · Rendez-vous santé des personnes migrantes primo-arrivantes (2024) ; SPILF-HCSP · Bilan de santé des migrants (2015)", "https://www.has-sante.fr"), saisie=unique("+La bilharziose", "La trichinose", "La babésiose", "L’anisakiase")))
C(Carte("v71-174-17", "174-01", "sante-publique", "Français, mais toujours compté", "unique", 2,
    "Immigré naturalisé français : que devient son statut selon le HCI ?",
    ["Un statut conservé"],
    ["Lieu de naissance", "Nationalité d’origine"],
    "Statut",
    "La définition porte sur la naissance, pas sur la nationalité actuelle.",
    ("CMIT · ECN Pilly, item 174 Pathologie infectieuse chez les migrants", "https://www.infectiologie.com"), saisie=unique("+Un statut conservé", "Un statut perdu", "Un statut suspendu dix ans", "Un statut transmis aux enfants")))
C(Carte("v71-174-18", "174-01", "sante-publique", "Le mot le plus large", "unique", 2,
    "Immigré, réfugié, demandeur d’asile : quel terme les englobe ?",
    ["Migrant"],
    ["Hors du lieu habituel", "OMS"],
    "Terme",
    "L’immigré est né étranger à l’étranger et réside en France.",
    ("CMIT · ECN Pilly, item 174 Pathologie infectieuse chez les migrants", "https://www.infectiologie.com"), saisie=unique("+Migrant", "Apatride", "Étranger", "Expatrié")))
