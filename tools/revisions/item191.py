"""Item 191 · Fièvre chez un patient immunodéprimé."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

PILLY = ("CMIT · ECN.Pilly, item 191 Fièvre chez le patient immunodéprimé", "https://www.infectiologie.com")
ECIL = ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com")
VACC = ("HCSP 2014 et calendrier vaccinal 2025 · Vaccination des personnes immunodéprimées ou aspléniques", "https://www.hcsp.fr")

LOT = Lot(items=[191], theme={191: "infectio"}, icone={191: "immune"}, etiquette={191: "Fièvre de l’immunodéprimé"})
C = LOT.cartes.append

C(Carte("fimd-def", "191-01", "seuils", "Définition de la neutropénie fébrile", "single", 1,
    "Quelle définition de la neutropénie fébrile ?",
    ["PNN < 500/mm³ et fièvre ≥ 38,3 °C ou ≥ 38 °C pendant 1 h"],
    ["500/mm³", "Profonde < 100"],
    "Définition",
    "La neutropénie fébrile associe des polynucléaires neutrophiles inférieurs à 500/mm³ (ou inférieurs à 1 000/mm³ avec une baisse attendue sous 500 dans les 48 heures) et une fièvre : une mesure d’au moins 38,3 °C, ou au moins 38 °C pendant au moins 1 heure (deux mesures). Neutropénie profonde : PNN inférieurs à 100/mm³. Le risque infectieux croît avec la profondeur et la durée de la neutropénie.",
    ECIL, saisie=unique("+PNN < 500/mm³ et fièvre ≥ 38,3 °C", "PNN < 1 500/mm³ et fièvre ≥ 39 °C", "Leucocytes < 4 000/mm³ et frissons", "PNN < 100/mm³ sans fièvre")))
C(Carte("fimd-fongique", "191-02", "etiologies", "Facteurs de risque d’infection fongique", "match", 2,
    "Associe chaque infection fongique à son principal facteur de risque.",
    ["Aspergillose : neutropénie profonde prolongée ; candidose invasive : cathéter central ; pneumocystose : lymphopénie CD4"],
    ["Aspergillus", "Pneumocystis"],
    "Infections fongiques",
    "Aspergillose invasive : neutropénie profonde et prolongée (plus de 10 jours), allogreffe de cellules souches, corticothérapie à forte dose. Candidose invasive : cathéter veineux central, antibiothérapie à large spectre, nutrition parentérale, chirurgie digestive, colonisation multiple, réanimation. Pneumocystose : lymphopénie CD4 (VIH < 200/mm³), corticothérapie prolongée, immunosuppresseurs. Cryptococcose : VIH avec CD4 < 100/mm³, greffe d’organe.",
    PILLY, saisie=appariement(("Aspergillose invasive", "Neutropénie profonde prolongée"), ("Candidose invasive", "Cathéter veineux central et nutrition parentérale"), ("Pneumocystose", "CD4 inférieurs à 200/mm³"), ("Cryptococcose", "CD4 inférieurs à 100/mm³"))))
C(Carte("fimd-examen", "191-03", "signes", "Examen clinique du neutropénique fébrile", "truefalse", 1,
    "Examen clinique d’un neutropénique fébrile : vrai ou faux ?",
    ["Signes inflammatoires atténués, examen complet, pas de toucher rectal"],
    ["Pas de pus", "Cathéter"],
    "Examen clinique",
    "Chez le neutropénique, les signes inflammatoires sont atténués (pas de pus, peu d’infiltrat radiologique, peu de signes méningés) : la fièvre est souvent le seul signe. L’examen doit être complet et répété : peau et point d’entrée du cathéter, cavité buccale (mucite), sinus, poumons, abdomen, région périnéale et anale (sans toucher rectal ni prise de température rectale), et recherche de signes de sepsis grave (pression artérielle, fréquence respiratoire, conscience, marbrures).",
    ECIL, saisie=vrai_faux("V Les signes inflammatoires sont atténués | Les signes inflammatoires sont exacerbés", "V Le point d’entrée du cathéter est examiné | Le point d’entrée du cathéter est sans intérêt", "V La région périnéale est inspectée | La région périnéale n’est pas examinée", "F Le toucher rectal est recommandé | Le toucher rectal est évité", "F L’absence de pus élimine une infection cutanée | L’absence de pus n’élimine pas une infection cutanée")))
C(Carte("fimd-deficit", "191-04", "germes", "Agents selon le déficit immunitaire", "match", 2,
    "Associe chaque type de déficit immunitaire aux agents typiques.",
    ["Neutropénie : bacilles Gram négatif et Aspergillus ; asplénie : bactéries encapsulées ; déficit T : intracellulaires"],
    ["Encapsulées", "Intracellulaires"],
    "Agents selon le déficit",
    "Neutropénie : bactéries pyogènes (entérobactéries, Pseudomonas aeruginosa, staphylocoques, streptocoques) puis champignons (Candida, Aspergillus). Déficit de l’immunité humorale (hypogammaglobulinémie, myélome, LLC) et asplénie : bactéries encapsulées (pneumocoque, Haemophilus influenzae, méningocoque). Déficit de l’immunité cellulaire T (VIH, greffe, corticoïdes, immunosuppresseurs) : bactéries intracellulaires (Listeria, salmonelles, mycobactéries, Legionella, Nocardia), virus du groupe herpès (CMV, HSV, VZV), Pneumocystis, toxoplasme, cryptocoque. Déficit en complément terminal : Neisseria.",
    PILLY, saisie=appariement(("Neutropénie profonde", "Pseudomonas aeruginosa et Aspergillus"), ("Asplénie", "Pneumocoque"), ("Déficit de l’immunité T", "Listeria et Pneumocystis"), ("Déficit en complément terminal", "Méningocoque"))))
C(Carte("fimd-portes", "191-05", "mecanismes", "Portes d’entrée chez le neutropénique", "multi", 1,
    "Quelles sont les trois principales portes d’entrée de la fièvre du neutropénique ?",
    ["Tube digestif, peau et cathéter, poumon"],
    ["Mucite", "Translocation"],
    "Portes d’entrée",
    "Les trois principales portes d’entrée sont : le tube digestif (mucite buccale et intestinale, translocation bactérienne, colite neutropénique), la peau et les cathéters veineux centraux, et le poumon (pneumopathie bactérienne ou fongique, aspergillose). Les infections urinaires et sinusiennes sont moins fréquentes. Dans plus de la moitié des cas, aucune documentation n’est obtenue.",
    ECIL, saisie=multiple("+Tube digestif", "+Peau et cathéter", "+Poumon", "Système nerveux central", "Articulations")))
C(Carte("fimd-urgence", "191-06", "prises-en-charge", "Urgence de la neutropénie fébrile", "single", 1,
    "Neutropénie fébrile sous chimiothérapie : délai pour la première dose d’antibiotique ?",
    ["Dans l’heure"],
    ["Hémocultures avant", "Urgence vitale"],
    "Urgence",
    "La neutropénie fébrile est une urgence vitale : antibiothérapie probabiliste à large spectre dans l’heure suivant l’arrivée, après les hémocultures, sans attendre les résultats ni l’imagerie. De même, toute fièvre chez un patient asplénique ou sous immunosuppresseurs puissants impose une évaluation et un traitement immédiats. Un retard d’antibiothérapie augmente la mortalité.",
    ECIL, saisie=unique("+Dans l’heure", "Dans les 6 heures", "Après le résultat des hémocultures", "Le lendemain si l’état est stable")))
C(Carte("fimd-situations", "191-07", "germes", "Agents selon la situation d’immunodépression", "match", 2,
    "Associe chaque situation à l’infection opportuniste à craindre.",
    ["Anti-TNF : tuberculose ; VIH CD4 < 200 : pneumocystose ; rituximab : réactivation du VHB ; éculizumab : méningocoque"],
    ["Biothérapies", "VIH"],
    "Situations d’immunodépression",
    "VIH : pneumocystose (CD4 < 200), toxoplasmose cérébrale et cryptococcose (CD4 < 100), CMV et mycobactéries atypiques (CD4 < 50). Greffe d’organe : CMV entre 1 et 6 mois. Anti-TNF : tuberculose (dépistage préalable), listériose. Rituximab : réactivation du VHB (dépistage), hypogammaglobulinémie. Éculizumab : infection à méningocoque (vaccination et antibioprophylaxie). Corticothérapie prolongée : pneumocystose, anguillulose maligne (traitement présomptif par ivermectine chez le patient exposé).",
    PILLY, saisie=appariement(("Anti-TNF", "Tuberculose"), ("VIH avec CD4 à 150/mm³", "Pneumocystose"), ("Rituximab", "Réactivation du VHB"), ("Éculizumab", "Méningococcie"), ("Corticothérapie chez un patient exposé en zone tropicale", "Anguillulose maligne"))))
C(Carte("fimd-examens", "191-08", "biologie", "Examens du neutropénique fébrile", "multi", 2,
    "Quels examens chez un neutropénique fébrile ?",
    ["Hémocultures périphériques et sur cathéter, ECBU, imagerie thoracique, prélèvements orientés"],
    ["Aspergillose", "Deuxième intention"],
    "Examens",
    "Systématiquement : hémocultures (au moins une périphérique et une sur cathéter pour le délai différentiel de positivité), ECBU, NFS, CRP, ionogramme, créatinine, bilan hépatique, lactates, radiographie thoracique. Selon l’orientation : prélèvements cutanés, coproculture et toxines de Clostridioides difficile, scanner thoracique (fièvre persistante ou signes respiratoires : nodules avec signe du halo évocateurs d’aspergillose), antigène galactomannane aspergillaire, bêta-D-glucane, PCR virales, lavage bronchoalvéolaire si infiltrat.",
    ECIL, saisie=multiple("+Hémocultures périphériques et sur cathéter", "+ECBU", "+Scanner thoracique si fièvre persistante", "+Antigène galactomannane", "Ponction lombaire", "Coloscopie")))
C(Carte("fimd-abx", "191-09", "medicaments", "Antibiothérapie selon le risque", "sort", 2,
    "Neutropénie fébrile à bas risque ou à haut risque ?",
    ["Bas risque : courte, ambulatoire, oral ; haut risque : profonde prolongée, IV antipyocyanique"],
    ["MASCC", "Antipyocyanique"],
    "Antibiothérapie",
    "Bas risque (neutropénie attendue de moins de 7 jours, score MASCC ≥ 21, sans comorbidité ni signe de gravité) : antibiothérapie orale par amoxicilline-acide clavulanique et ciprofloxacine, éventuellement en ambulatoire avec surveillance. Haut risque (neutropénie profonde prévue de plus de 7 jours, PNN < 100, comorbidités, sepsis) : hospitalisation et bêtalactamine IV active sur Pseudomonas (pipéracilline-tazobactam ou céfépime ; carbapénème si risque de BLSE), plus aminoside si sepsis grave, plus vancomycine si infection de cathéter, cutanée ou staphylocoque résistant suspecté ; réévaluation à 48-72 heures ; antifongique si fièvre persistante.",
    ECIL, saisie=tri("Bas risque", "Haut risque", a=["Neutropénie attendue de 4 jours", "Score MASCC à 23", "Traitement oral possible"], b=["Leucémie aiguë en induction", "PNN à 50/mm³ pour 3 semaines", "Bêtalactamine IV antipyocyanique"])))
C(Carte("fimd-asplenie", "191-10", "prises-en-charge", "Patient asplénique", "multi", 2,
    "Quelles mesures pour un patient splénectomisé ?",
    ["Vaccins pneumocoque, méningocoques, Haemophilus, grippe ; pénicilline ; C3G si fièvre"],
    ["Bactéries encapsulées", "Carte"],
    "Asplénie",
    "Prévention : vaccination contre le pneumocoque, les méningocoques ACWY et B, Haemophilus influenzae b et la grippe annuelle (idéalement au moins 2 semaines avant une splénectomie programmée), antibioprophylaxie par pénicilline V (ou amoxicilline) au moins 2 ans après la splénectomie et chez l’enfant, carte et éducation du patient. Toute fièvre est une urgence (risque de purpura fulminans à pneumocoque) : céphalosporine de troisième génération (ceftriaxone) immédiate, ou amoxicilline-acide clavulanique en automédication si consultation impossible.",
    VACC, saisie=multiple("+Vaccination antipneumococcique", "+Vaccination contre les méningocoques", "+Antibioprophylaxie par pénicilline V", "+Ceftriaxone immédiate en cas de fièvre", "Vaccin vivant contre la fièvre jaune contre-indiqué par l’asplénie", "Arrêt de tout vaccin")))
C(Carte("fimd-vaccins", "191-11", "prises-en-charge", "Vaccins chez l’immunodéprimé", "sort", 1,
    "Chez l’immunodéprimé sévère : vaccin recommandé ou contre-indiqué ?",
    ["Recommandés : grippe, pneumocoque, Covid, zona inactivé ; contre-indiqués : vaccins vivants"],
    ["Vivants atténués", "Avant l’immunosuppression"],
    "Vaccination",
    "Chez l’immunodéprimé (chimiothérapie, immunosuppresseurs, biothérapies, corticothérapie ≥ 10 mg/j d’équivalent prednisone pendant plus de 2 semaines, VIH avec CD4 < 200/mm³, greffe), les vaccins vivants atténués sont contre-indiqués : ROR, varicelle, fièvre jaune, BCG, rotavirus. Sont recommandés : grippe annuelle, pneumocoque, Covid-19, hépatite B selon le risque, zona par vaccin recombinant inactivé. On vaccine si possible avant l’immunosuppression (au moins 4 semaines avant pour un vaccin vivant) et on vaccine l’entourage.",
    VACC, saisie=tri("Recommandé", "Contre-indiqué", a=["Vaccin grippal inactivé", "Vaccin pneumococcique conjugué", "Vaccin recombinant contre le zona"], b=["Fièvre jaune", "ROR", "BCG"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "fimd-def": "edn-191-01-v58",
    "fimd-fongique": "edn-191-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("fimd-v-urg", "191-06", "prises-en-charge", "Urgence de la neutropénie fébrile", "single", 6,
    "Neutropénie fébrile avec hypotension sous chimiothérapie. Antibiothérapie ?",
    ["Large spectre IV immédiate"],
    ["Pyocyanique", "Bêtalactamine", "Délai"],
    "Sans attendre",
    "Neutropénie fébrile : urgence, antibiothérapie probabiliste IV à large spectre active sur le pyocyanique (pipéracilline-tazobactam, céfépime) dans l’heure, après hémocultures ; ajout d’un aminoside et d’un anti-SARM si choc ou point d’appel. Formes à bas risque : traitement oral ambulatoire possible.",
    ECIL, saisie=unique("+Large spectre IV immédiate", "Amoxicilline orale à domicile", "Après résultat des hémocultures", "Différée à 48 h de fièvre")))
C(Carte("fimd-ov2-cat1", "191-03", "signes", "Neutropénique : signes atténués", "unique", 3,
    "Neutropénique fébrile : érythème discret au point de cathéter, sans pus : interprétation ?",
    ["Infection du cathéter possible"],
    ["Immunité", "Polynucléaires"],
    "Piège",
    "Chez le neutropénique, faute de polynucléaires, les signes inflammatoires sont atténués (pas de pus, peu d’infiltrat radiologique) : un érythème discret au point d’insertion d’un cathéter peut être la seule trace d’une infection ; examen complet et répété (bouche, périnée, cathéter, peau, poumons), sans toucher rectal.",
    PILLY, saisie=unique("+Infection du cathéter possible", "Simple irritation cutanée", "Allergie au pansement", "Thrombophlébite superficielle")))
C(Carte("fimd-v-def", "191-01", "seuils", "Définition de la neutropénie fébrile", "single", 6,
    "Neutropénie fébrile : seuil de polynucléaires neutrophiles ?",
    ["< 500/mm³"],
    ["Profonde", "Chimiothérapie", "Agranulocytose"],
    "Définition",
    "Neutropénie fébrile : PNN < 500/mm³ (ou < 1 000 avec baisse attendue sous 500) et température ≥ 38,3 °C une fois ou ≥ 38 °C pendant plus d’une heure.",
    ECIL, saisie=unique("+< 500/mm³", "< 1 500/mm³", "< 3 000/mm³", "< 100/mm³")))
C(Carte("fimd-w-urg1", "191-06", "prises-en-charge", "Urgence thérapeutique", "single", 6,
    "Neutropénie fébrile : délai maximal avant la première dose d’antibiotique ?",
    ["1 heure"],
    ["Urgence", "Hémocultures d’abord", "Probabiliste"],
    "Délai cible",
    "Neutropénie fébrile (PNN < 500/mm³ et fièvre) : urgence ; hémocultures puis antibiothérapie probabiliste IV dans l’heure, sans attendre les résultats. Le retard augmente la mortalité.",
    ECIL, saisie=unique("+1 heure", "6 heures", "24 heures", "Après le résultat des hémocultures")))
C(Carte("fimd-w-urg2", "191-06", "prises-en-charge", "Urgence thérapeutique", "single", 6,
    "Splénectomisé fébrile : bactérie redoutée ?",
    ["Pneumocoque"],
    ["Encapsulé", "Purpura fulminans", "Asplénie"],
    "Germe classique",
    "Asplénie : risque d’infection fulminante à bactéries encapsulées (pneumocoque surtout, méningocoque, Haemophilus) ; fièvre = urgence, céphalosporine de 3e génération (ceftriaxone ou céfotaxime) immédiate.",
    PILLY, saisie=unique("+Pneumocoque", "Pseudomonas", "Legionella", "Mycoplasma pneumoniae")))
C(Carte("fimd-w-clin", "191-03", "signes", "Examen clinique", "single", 6,
    "Neutropénique fébrile : pourquoi les signes locaux d’infection sont-ils discrets ?",
    ["Absence de polynucléaires"],
    ["Inflammation", "Pus", "Réaction"],
    "Pauvreté sémiologique",
    "Chez le neutropénique, l’absence de polynucléaires atténue les signes inflammatoires (pas de pus, infiltrat radiologique tardif) : examen complet et répété (cathéter, peau, périnée, bouche, poumons), éviter le toucher rectal.",
    PILLY, saisie=unique("+Absence de polynucléaires", "Hypothermie fréquente", "Corticothérapie associée", "Infections virales prédominantes")))
C(Carte("fimd-w-porte", "191-05", "etiologies", "Portes d’entrée", "single", 6,
    "Neutropénie fébrile : porte d’entrée liée au matériel ?",
    ["Cathéter veineux central"],
    ["Chambre implantable", "Peau", "Staphylocoque"],
    "Porte d’entrée",
    "Trois principales portes d’entrée chez le neutropénique : tube digestif (mucite, translocation : entérobactéries), cutanée (cathéter veineux central : staphylocoques), pulmonaire. Infections fongiques si neutropénie prolongée.",
    PILLY, saisie=unique("+Cathéter veineux central", "Sonde gastrique", "Lunettes à oxygène", "Brassard à tension automatique du scope")))
C(Carte("fimd-w-atb", "191-09", "medicaments", "Antibiothérapie", "single", 6,
    "Neutropénie fébrile à haut risque : antibiothérapie probabiliste ?",
    ["Bêtalactamine antipyocyanique IV"],
    ["Pseudomonas", "Large spectre", "Hospitalisation"],
    "Spectre",
    "Neutropénie fébrile à haut risque (profonde, prolongée > 7 jours, comorbidités) : hospitalisation, bêtalactamine à large spectre active sur Pseudomonas (pipéracilline-tazobactam, céfépime) ± aminoside si sepsis, ± vancomycine si cathéter. Bas risque : amoxicilline-clavulanate + ciprofloxacine orale possible.",
    ECIL, saisie=unique("+Bêtalactamine antipyocyanique IV", "Amoxicilline orale", "Fluoroquinolone orale en monothérapie", "Abstention et surveillance de la fièvre")))
C(Carte("fimd-w-asp", "191-10", "prises-en-charge", "Asplénie", "single", 6,
    "Splénectomie programmée : délai de vaccination avant l’intervention ?",
    ["≥ 2 semaines"],
    ["Anticipation", "Pneumocoque", "Méningocoque"],
    "Timing",
    "Prévention chez l’asplénique : vaccinations (pneumocoque, méningocoques ACWY et B, Haemophilus b, grippe) au moins 2 semaines avant une splénectomie programmée, antibioprophylaxie par pénicilline V, éducation, carte d’asplénique.",
    VACC, saisie=unique("+≥ 2 semaines", "Le jour même", "6 mois après", "Au moins un an après l’intervention")))
C(Carte("fimd-w-vacc", "191-11", "medicaments", "Vaccins chez l’immunodéprimé", "single", 6,
    "Greffé rénal sous immunosuppresseurs : vaccin contre-indiqué ?",
    ["Fièvre jaune"],
    ["Vivant atténué", "Voyage", "Immunodépression"],
    "Vaccin vivant",
    "Chez l’immunodéprimé sévère : vaccins vivants atténués contre-indiqués (ROR, varicelle, fièvre jaune, BCG, zona vivant) ; vaccins inactivés recommandés (grippe, pneumocoque, Covid-19, zona recombinant), réponse parfois diminuée.",
    VACC, saisie=unique("+Fièvre jaune", "Grippe inactivée", "Pneumocoque conjugué", "Zona recombinant adjuvé")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("fimd-y-ur1", "191-06", "prises-en-charge", "Ne pas attendre", "truefalse", 5,
    "Neutropénie fébrile aux urgences : vrai ou faux ?",
    ["Vrai"],
    ["Délai", "Mortalité", "Prélèvements"],
    "Urgence",
    "La neutropénie fébrile est une urgence vitale : hémocultures puis antibiothérapie probabiliste à large spectre dans l’heure, sans attendre les résultats ni l’imagerie ; un retard augmente la mortalité. Ajout d’un anti-SARM si choc ou infection de cathéter.",
    ECIL, saisie=vrai_faux("V On n’attend pas l’imagerie pour débuter l’antibiotique | On attend le scanner pour débuter l’antibiotique",
                           "V Un retard d’antibiothérapie augmente la mortalité | Un retard d’antibiothérapie améliore la documentation sans risque",
                           "V Un anti-SARM est ajouté en cas de choc | Un anti-SARM est retiré en cas de choc")))
C(Carte("fimd-y-ur2", "191-06", "prises-en-charge", "Bas risque", "single", 6,
    "Neutropénie fébrile à faible risque (score MASCC élevé), patient entouré : option possible ?",
    ["Traitement oral ambulatoire"],
    ["Score", "Domicile", "Per os"],
    "Stratification",
    "Chez le patient à faible risque (MASCC ≥ 21, neutropénie courte, bon état), un traitement oral ambulatoire (amoxicilline-acide clavulanique + ciprofloxacine) est possible après évaluation hospitalière ; sinon hospitalisation et β-lactamine IV.",
    ECIL, saisie=unique("+Traitement oral ambulatoire", "Abstention avec surveillance de la fièvre", "Antifongique isolé en première intention", "Transfusion de granulocytes")))
C(Carte("fimd-y-ur3", "191-06", "germes", "Asplénie", "multi", 5,
    "Patient splénectomisé fébrile : bactéries encapsulées redoutées ?",
    ["Pneumocoque", "Méningocoque", "Haemophilus influenzae b"],
    ["Capsule", "Fulminant", "Vaccins"],
    "Germes",
    "L’asplénie expose à des infections fulminantes à bactéries encapsulées (pneumocoque surtout, méningocoque, Haemophilus influenzae b) : antibiothérapie urgente par C3G devant toute fièvre.",
    VACC, saisie=multiple("+Pneumocoque", "+Méningocoque", "+Haemophilus influenzae b", "Mycobacterium tuberculosis", "Toxoplasma gondii")))
C(Carte("fimd-y-ur4", "191-06", "prises-en-charge", "Immunosuppresseurs", "single", 5,
    "Fièvre sous immunosuppresseurs puissants (transplanté) : conduite ?",
    ["Évaluation médicale urgente"],
    ["Rapidité", "Signes atténués", "Hôpital"],
    "Urgence",
    "Une fièvre chez un patient sous immunosuppresseurs puissants (greffe, biothérapies, fortes doses de corticoïdes) impose une évaluation urgente : les signes sont atténués et l’évolution peut être rapide.",
    PILLY, saisie=unique("+Évaluation médicale urgente", "Paracétamol et revoir dans 1 semaine", "Arrêt définitif des immunosuppresseurs", "Surveillance téléphonique à 72 h")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("fimd-z-oral", "191-06", "medicaments", "Neutropénie fébrile à faible risque", "single", 6,
    "Neutropénie fébrile à faible risque, traitement oral : association ?",
    ["Amoxicilline-clavulanate et ciprofloxacine"],
    ["MASCC", "Ambulatoire", "Bithérapie"],
    "Faible risque",
    "Neutropénie fébrile à faible risque (MASCC ≥ 21), patient entouré : traitement oral par amoxicilline-acide clavulanique + ciprofloxacine possible après évaluation hospitalière ; sinon bêtalactamine antipyocyanique IV dans l’heure.",
    ECIL, saisie=unique("+Amoxicilline-clavulanate et ciprofloxacine", "Amoxicilline à forte dose par voie orale pendant 7 jours", "Ceftriaxone IM en dose unique puis arrêt", "Fluconazole oral en probabiliste pendant 10 jours")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("fimd-j-def1", "191-01", "seuils", "Neutropénie fébrile : baisse attendue", "truefalse", 5,
    "Neutropénie fébrile : vrai ou faux ?",
    ["PNN < 1 000 avec chute attendue compte"],
    ["Chimiothérapie", "48 heures"],
    "Définition",
    "Neutropénie fébrile : PNN < 500/mm³, ou < 1 000/mm³ avec baisse attendue sous 500 dans les 48 h, et fièvre ≥ 38,3 °C une fois ou ≥ 38 °C pendant 1 h. Le risque infectieux croît avec la profondeur et la durée de la neutropénie.",
    ECIL, saisie=vrai_faux("V Une fièvre à 38 °C pendant 1 heure suffit | Une fièvre à 38 °C doit durer 24 heures",
                          "V Le risque croît avec la durée de la neutropénie | Le risque ne dépend pas de la durée de la neutropénie",
                          "F Le seuil de PNN est 1 500/mm³ | Le seuil de PNN est 500/mm³")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("fimd-h-ex1", "191-03", "signes", "Neutropénie fébrile : poumon", "single", 5,
    "Neutropénique fébrile avec pneumonie : aspect radiologique initial possible ?",
    ["Infiltrat tardif"],
    ["Polynucléaires", "Scanner"],
    "Examen",
    "Les signes inflammatoires locaux sont atténués faute de polynucléaires : examen complet (peau, cathéter, bouche, périnée, poumons), sans toucher rectal, et recherche de signes de sepsis grave. L’infiltrat radiologique peut être tardif : scanner thoracique au moindre doute.",
    ECIL, saisie=unique("+Infiltrat tardif", "Pleurésie abondante", "Cavitation d’emblée", "Pneumothorax")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("fimd-f-pe1", "191-05", "signes", "Neutropénie : mucite", "single", 5,
    "Neutropénie fébrile après chimiothérapie : porte d’entrée digestive à examiner ?",
    ["Mucite buccale"],
    ["Bouche", "Muqueuse"],
    "Examen",
    "Trois principales portes d’entrée chez le neutropénique : tube digestif (mucite buccale, entérocolite), peau et cathéter, poumon ; infections fongiques (Candida, Aspergillus) si neutropénie prolongée.",
    ECIL, saisie=unique("+Mucite buccale", "Ongles", "Cuir chevelu", "Conjonctives")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("fimd-b-nf2", "191-09", "prises-en-charge", "Neutropénie fébrile à bas risque", "single", 5,
    "Neutropénie fébrile à bas risque : traitement possible ?",
    ["Amoxicilline-clavulanate + ciprofloxacine"],
    ["MASCC", "Ambulatoire"],
    "Oral",
    "Neutropénie fébrile à bas risque (score MASCC ≥ 21, neutropénie courte) : amoxicilline-acide clavulanique + ciprofloxacine par voie orale, éventuellement en ambulatoire avec surveillance.",
    ECIL, saisie=unique("+Amoxicilline-clavulanate + ciprofloxacine", "Méropénème IV", "Pas d’antibiotique", "Caspofungine")))
C(Carte("fimd-b-nf3", "191-09", "prises-en-charge", "Carbapénème", "single", 4,
    "Neutropénie fébrile, colonisation à BLSE : choix ?",
    ["Carbapénème"],
    ["Résistance", "Entérobactérie"],
    "Molécule",
    "En cas de colonisation ou d’antécédent d’infection à BLSE, la bêtalactamine probabiliste est un carbapénème.",
    ECIL, saisie=unique("+Carbapénème", "Céfotaxime", "Amoxicilline", "Céfazoline")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("immd-m-asp1", "191-10", "prises-en-charge", "Prévention chez l’asplénique", "multiple", 5,
    "Asplénie : mesures de prévention ?",
    ["Vaccins pneumocoque et méningocoques", "Antibioprophylaxie par pénicilline", "Carte d’asplénique", "Éducation du patient"],
    ["Encapsulés", "Purpura"],
    "Prévention",
    "Asplénique : risque de purpura fulminans à pneumocoque ; vaccinations (pneumocoque, méningocoques ACWY et B, Haemophilus, grippe), antibioprophylaxie par pénicilline V, carte d’asplénique, éducation du patient. Fièvre : consulter en urgence, céphalosporine de troisième génération IV, ou amoxicilline-acide clavulanique en automédication si consultation impossible.",
    VACC, saisie=multiple("+Vaccins pneumocoque et méningocoques", "+Antibioprophylaxie par pénicilline", "+Carte d’asplénique", "+Éducation du patient", "Vaccin BCG", "Corticoïdes au long cours")))
C(Carte("immd-m-asp2", "191-10", "medicaments", "Asplénique fébrile", "single", 5,
    "Asplénique fébrile aux urgences : antibiotique ?",
    ["C3G IV"],
    ["Pneumocoque", "Fulminans"],
    "Traitement",
    "Asplénique fébrile : urgence, céphalosporine de troisième génération IV (ceftriaxone) après hémocultures.",
    PILLY, saisie=unique("+C3G IV", "Amoxicilline orale à J3", "Surveillance 24 h", "Ciprofloxacine")))
C(Carte("immd-m-neu1", "191-08", "biologie", "Neutropénie fébrile : examens orientés", "match", 5,
    "Neutropénique fébrile : associer orientation et examen",
    ["Associer"],
    ["Halo", "Cathéter"],
    "Examens",
    "Hémocultures dont une sur cathéter pour le délai différentiel de positivité ; diarrhée : toxines de Clostridioides difficile ; signes respiratoires : scanner thoracique (nodules avec signe du halo évocateurs d’aspergillose), lavage bronchoalvéolaire si infiltrat, galactomannane ; bêta-D-glucane ; bilan hépatique.",
    ECIL, saisie=appariement(("Cathéter central", "Délai différentiel"), ("Diarrhée", "Toxines de C. difficile"), ("Nodule avec halo", "Aspergillose"), ("Infiltrat pulmonaire", "LBA"))))

# --- couverture 2026-12 (vague 16) ---
C(Carte("fimd-r-ger1", "191-07", "germes", "Infections selon l’immunodépression", "match", 5,
    "Associer situation d’immunodépression et risque infectieux",
    ["Associer"],
    ["CD4", "Greffe"],
    "Étiologies",
    "VIH avec CD4 < 200 : pneumocystose ; < 100 : toxoplasmose cérébrale ; < 50 : CMV, mycobactéries atypiques ; greffe d’organe (1 à 6 mois) : CMV ; corticothérapie au long cours chez un patient exposé : anguillulose maligne, traitement présomptif par ivermectine ; anti-TNF : tuberculose (dépistage préalable).",
    PILLY, saisie=appariement(("CD4 < 200", "Pneumocystose"), ("CD4 < 100", "Toxoplasmose cérébrale"), ("Anti-TNF", "Tuberculose"), ("Corticoïdes et séjour tropical", "Anguillulose"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("fimd-o-vac1", "191-11", "medicaments", "Vaccins vivants et immunodépression", "unique", 4,
    "Corticothérapie contre-indiquant les vaccins vivants ?",
    ["≥ 10 mg/j plus de 2 semaines"],
    ["Prednisone", "Vivant atténué"],
    "Seuil",
    "Vaccins vivants contre-indiqués chez l’immunodéprimé sévère : corticothérapie ≥ 10 mg/j d’équivalent prednisone pendant plus de 2 semaines, chimiothérapie, biothérapies, greffe. Vaccins inactivés recommandés (grippe, pneumocoque, hépatite B selon le risque), réponse parfois diminuée.",
    VACC, saisie=unique("+≥ 10 mg/j plus de 2 semaines", "≥ 1 mg/j pendant 2 jours", "Corticoïde inhalé", "≥ 100 mg/j pendant 1 an")))
C(Carte("fimd-o-vac2", "191-11", "prises-en-charge", "Vaccins chez l’immunodéprimé", "truefalse", 4,
    "Vaccination de l’immunodéprimé : vrai ou faux ?",
    ["Évaluer"],
    ["Inactivés", "Réponse"],
    "Principes",
    "Vaccins vivants contre-indiqués chez l’immunodéprimé sévère ; vaccins inactivés recommandés (grippe annuelle, pneumocoque, hépatite B selon le risque) avec une réponse parfois diminuée ; vacciner idéalement avant l’immunosuppression ; vacciner l’entourage.",
    PILLY, saisie=vrai_faux("V Vaccins inactivés recommandés | Vaccins inactivés contre-indiqués", "V Réponse parfois diminuée | Réponse renforcée", "V Vacciner l’entourage | Entourage à ne pas vacciner")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("fimd-i-pat1", "191-04", "germes", "Déficit et pathogènes", "match", 4,
    "Type de déficit et pathogènes : appariez.",
    ["Appariement"],
    ["Immunité", "Terrain"],
    "Déficits",
    "Neutropénie : bacilles Gram négatif (entérobactéries, Pseudomonas), staphylocoques, streptocoques, puis champignons (Candida, Aspergillus) si prolongée. Déficit humoral et asplénie : bactéries encapsulées (pneumocoque, Haemophilus influenzae, méningocoque). Déficit cellulaire T : virus du groupe herpès, Pneumocystis, toxoplasme, mycobactéries, Listeria. Complément : Neisseria.",
    PILLY, saisie=appariement(("Neutropénie", "Entérobactéries"), ("Déficit humoral", "Haemophilus influenzae"), ("Déficit cellulaire", "Virus du groupe herpès"), ("Déficit en complément", "Neisseria"))))
C(Carte("fimd-i-pat2", "191-04", "germes", "Neutropénie prolongée", "unique", 5,
    "Neutropénie de 15 jours, fièvre persistante sous antibiotiques : agents ?",
    ["Champignons"],
    ["Aplasie", "Durée"],
    "Chronologie",
    "En neutropénie, d’abord les bactéries (entérobactéries, Pseudomonas, staphylocoques, streptocoques), puis, si la neutropénie se prolonge au-delà de 7 à 10 jours, les champignons (Candida, Aspergillus).",
    ECIL, saisie=unique("+Champignons", "Bactéries encapsulées", "Virus du groupe herpès", "Parasites intestinaux")))
C(Carte("fimd-i-pat3", "191-04", "germes", "Déficit cellulaire T", "multiple", 4,
    "Déficit de l’immunité cellulaire T : pathogènes ?",
    ["Pneumocystis jirovecii", "Cytomégalovirus", "Toxoplasma gondii", "Listeria monocytogenes"],
    ["Intracellulaire", "Opportuniste"],
    "Cellulaire",
    "Le déficit cellulaire T (VIH, greffe, corticoïdes au long cours) expose aux pathogènes intracellulaires et opportunistes : virus du groupe herpès (CMV, VZV), Pneumocystis, toxoplasme, cryptocoque, mycobactéries, Listeria.",
    PILLY, saisie=multiple("+Pneumocystis jirovecii", "+Cytomégalovirus", "+Toxoplasma gondii", "+Listeria monocytogenes", "Méningocoque", "Pseudomonas aeruginosa")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("fimd-a-fdr1", "191-02", "etiologies", "Facteurs de risque fongiques", "match", 3,
    "Infection fongique et facteur de risque : appariez.",
    ["Appariement"],
    ["Immunodépression", "Terrain"],
    "Facteurs",
    "Aspergillose invasive : neutropénie prolongée, allogreffe de cellules souches, corticothérapie à forte dose. Candidose invasive : réanimation, cathéter central, antibiothérapie à large spectre, chirurgie digestive, colonisation multiple. Pneumocystose : lymphocytes CD4 bas (VIH), corticoïdes, greffe d’organe.",
    ECIL, saisie=appariement(("Aspergillose invasive", "Neutropénie prolongée"), ("Candidose invasive", "Chirurgie digestive"), ("Pneumocystose", "CD4 bas"))))
C(Carte("fimd-a-fdr2", "191-02", "etiologies", "Candidose invasive", "multiple", 3,
    "Candidémie en réanimation : facteurs de risque ?",
    ["Cathéter veineux central", "Antibiothérapie à large spectre", "Colonisation multiple"],
    ["Candida", "Réanimation"],
    "Facteurs",
    "Facteurs : cathéter veineux central, antibiothérapie à large spectre, chirurgie digestive, nutrition parentérale, colonisation multiple à Candida, insuffisance rénale.",
    ECIL, saisie=multiple("+Cathéter veineux central", "+Antibiothérapie à large spectre", "+Colonisation multiple", "Jeune âge sans comorbidité", "Vaccination antigrippale")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("fimd-c-neu1", "191-06", "prises-en-charge", "Neutropénie fébrile", "truefalse", 3,
    "Neutropénie fébrile : délai et lieu de traitement, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Chimiothérapie", "Antibiotique"],
    "Urgence",
    "La neutropénie fébrile est une urgence vitale : antibiothérapie probabiliste à large spectre dans l’heure suivant l’arrivée (bêtalactamine antipyocyanique IV si haut risque) ; un traitement ambulatoire oral est possible après évaluation hospitalière pour les patients à faible risque (score MASCC).",
    ECIL, saisie=vrai_faux("V Antibiotique dans l’heure | Antibiotique après les résultats des cultures", "V Ambulatoire possible si faible risque | Ambulatoire exclu quel que soit le risque", "V Bêtalactamine antipyocyanique | Amoxicilline orale")))
C(Carte("fimd-c-asp1", "191-06", "germes", "Asplénie et infections", "multiple", 3,
    "Asplénie : bactéries responsables d’infections fulminantes ?",
    ["Pneumocoque", "Méningocoque", "Haemophilus influenzae b"],
    ["Rate", "Capsule"],
    "Germes",
    "L’asplénie expose à des infections fulminantes à bactéries encapsulées (pneumocoque surtout, méningocoque, Haemophilus influenzae b) : vaccinations, antibioprophylaxie, antibiothérapie urgente au moindre épisode fébrile.",
    VACC, saisie=multiple("+Pneumocoque", "+Méningocoque", "+Haemophilus influenzae b", "Pseudomonas aeruginosa", "Legionella")))
C(Carte("fimd-c-imd1", "191-06", "prises-en-charge", "Fièvre sous immunosuppresseurs", "unique", 3,
    "Fièvre sous immunosuppresseurs puissants : attitude ?",
    ["Évaluation hospitalière urgente"],
    ["Greffe", "Immunodépression"],
    "Conduite",
    "Une fièvre chez un patient sous immunosuppresseurs puissants (greffe, biothérapie, corticoïdes forte dose) impose une évaluation hospitalière urgente.",
    PILLY, saisie=unique("+Évaluation hospitalière urgente", "Paracétamol et réévaluation à J7", "Arrêt des immunosuppresseurs à domicile", "Surveillance à domicile")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("fimd-p-ex1", "191-03", "signes", "Examen du neutropénique fébrile", "multiple", 3,
    "Neutropénie fébrile : éléments de l’examen clinique ?",
    ["Cavité buccale", "Pression artérielle", "Fréquence respiratoire", "Point de ponction du cathéter"],
    ["Chimiothérapie", "Fièvre"],
    "Examen",
    "Chez le neutropénique, les signes inflammatoires sont atténués : examen complet de la cavité buccale, de la peau, du périnée, du cathéter, pulmonaire ; recherche de signes de sepsis grave (pression artérielle, fréquence respiratoire, conscience) ; scanner thoracique au moindre doute.",
    PILLY, saisie=multiple("+Cavité buccale", "+Pression artérielle", "+Fréquence respiratoire", "+Point de ponction du cathéter", "Toucher rectal de principe", "Fond d’œil")))
C(Carte("fimd-p-ex2", "191-03", "imagerie", "Pneumonie du neutropénique", "unique", 4,
    "Neutropénique fébrile, toux, radiographie normale : examen ?",
    ["Scanner thoracique"],
    ["Chimiothérapie", "Poumon"],
    "Imagerie",
    "Les signes radiologiques sont atténués chez le neutropénique : scanner thoracique au moindre doute (aspergillose, pneumonie).",
    ECIL, saisie=unique("+Scanner thoracique", "Radiographie de contrôle à 1 mois", "Échographie pleurale seulement", "Surveillance clinique simple")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("fimd-r2-ent1", "191-05", "mecanismes", "Neutropénie fébrile : portes d’entrée", "multiple", 3,
    "Principales portes d’entrée infectieuses chez le neutropénique ?",
    ["Tube digestif", "Cathéter veineux", "Poumon"],
    ["Aplasie", "Fièvre"],
    "Origine",
    "Trois principales portes d’entrée chez le neutropénique : digestive (mucite, translocation bactérienne, colite neutropénique), cathéter veineux central, pulmonaire (pneumopathie bactérienne puis fongique si neutropénie prolongée). Les infections urinaires et cutanées sont moins fréquentes et pauvres en signes (pas de pus).",
    PILLY, saisie=multiple("+Tube digestif", "+Cathéter veineux", "+Poumon", "Méninges", "Os")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("fimd-u2-atb1", "191-09", "medicaments", "Antibiothérapie de la neutropénie fébrile", "match", 3,
    "Neutropénie fébrile : associer chaque situation à l’antibiotique ajouté.",
    ["Appariement"],
    ["Polynucléaires", "Chimiothérapie"],
    "Adaptation",
    "Neutropénie fébrile profonde : bêtalactamine à large spectre active sur Pseudomonas (pipéracilline-tazobactam, céfépime), plus aminoside si sepsis grave, plus vancomycine si infection de cathéter ou staphylocoque résistant suspecté ; réévaluation à 48-72 heures. Neutropénie courte à bas risque : amoxicilline-acide clavulanique + ciprofloxacine, éventuellement en ambulatoire avec surveillance.",
    PILLY, saisie=appariement(("Choc septique", "Aminoside"), ("Cathéter infecté", "Vancomycine"), ("Bas risque ambulatoire", "Amoxicilline-clavulanate et ciprofloxacine"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("fimd-x2-bil1", "191-08", "biologie", "Neutropénie fébrile : bilan", "multiple", 2,
    "Neutropénie fébrile : examens systématiques ?",
    ["Hémocultures périphériques et sur cathéter", "ECBU", "Bilan hépatique"],
    ["Neutrophiles", "Fièvre"],
    "Première ligne",
    "Systématiquement : hémocultures (périphériques et sur cathéter), ECBU, radiographie thoracique, NFS, ionogramme, créatinine, bilan hépatique, lactates. Selon l’orientation : scanner thoracique, galactomannane, bêta-D-glucane, lavage bronchoalvéolaire si infiltrat.",
    ECIL, saisie=multiple("+Hémocultures périphériques et sur cathéter", "+ECBU", "+Bilan hépatique", "Ponction médullaire", "Ponction lombaire systématique")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("fimd-z2-cor1", "191-06", "prises-en-charge", "Fièvre sous corticoïdes forte dose", "unique", 2,
    "Fièvre sous corticothérapie à forte dose : attitude ?",
    ["Évaluation médicale urgente"],
    ["Immunodépression", "Fièvre"],
    "Urgence",
    "Une fièvre chez un patient sous immunosuppresseurs puissants (fortes doses de corticoïdes, biothérapies, transplanté) impose une évaluation médicale urgente ; la neutropénie fébrile est une urgence vitale (antibiothérapie dans l’heure) ; l’asplénie expose à des infections fulminantes à bactéries encapsulées.",
    PILLY, saisie=unique("+Évaluation médicale urgente", "Surveillance à domicile 1 semaine", "Arrêt brutal des corticoïdes", "Antipyrétique et rappel sous 15 jours")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("fimd-b3-pe1", "191-05", "mecanismes", "Neutropénie : porte d’entrée digestive", "unique", 2,
    "Neutropénie fébrile : mécanisme de l’infection d’origine digestive ?",
    ["Translocation bactérienne"],
    ["Neutropénie", "Digestif"],
    "Mécanisme",
    "Trois principales portes d’entrée chez le neutropénique : tube digestif (mucite, translocation bactérienne, colite neutropénique), cathéter veineux central, poumon (pneumopathie bactérienne) ; les infections urinaires et cutanées sont moins fréquentes ; infections fongiques si neutropénie prolongée.",
    ECIL, saisie=unique("+Translocation bactérienne", "Inhalation de spores", "Contamination urinaire ascendante", "Bactériémie liée au garrot")))
C(Carte("fimd-b3-pe2", "191-05", "germes", "Neutropénie prolongée : germes", "unique", 2,
    "Neutropénie prolongée, fièvre persistante sous antibiotiques : germes à évoquer ?",
    ["Champignons (Aspergillus, Candida)"],
    ["Neutropénie", "Fièvre"],
    "Germes",
    "Neutropénie fébrile : bactéries d’origine digestive (entérobactéries, Pseudomonas) et cutanée (cathéter) ; si la neutropénie est prolongée (> 7 jours) et la fièvre persiste sous antibiotiques, évoquer une infection fongique invasive (Aspergillus, Candida).",
    ECIL, saisie=unique("+Champignons (Aspergillus, Candida)", "Mycobactéries atypiques non tuberculeuses", "Parasites intestinaux", "Virus de la rougeole")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("fimd-d3-esc1", "191-09", "medicaments", "Neutropénie fébrile : ajouts", "match", 3,
    "Situation de neutropénie fébrile et antibiotique ajouté : appariez.",
    ["Appariement"],
    ["Neutropénie", "Fièvre"],
    "Ajouts",
    "Neutropénie fébrile à haut risque : bêtalactamine antipyocyanique IV (pipéracilline-tazobactam, céfépime) ; ajout d’un aminoside si sepsis ou choc, de vancomycine si infection de cathéter, cutanée, mucite sévère ou SARM ; carbapénème si colonisation à BLSE ; antifongique si fièvre persistante ; bas risque : amoxicilline-acide clavulanique + ciprofloxacine orales en ambulatoire.",
    ECIL, saisie=appariement(("Choc septique", "Aminoside"), ("Infection de cathéter", "Vancomycine"), ("Colonisation à BLSE", "Carbapénème"), ("Fièvre persistante sous antibiotiques", "Antifongique"))))
C(Carte("fimd-d3-exa1", "191-08", "imagerie", "Neutropénique fébrile : scanner", "unique", 2,
    "Neutropénique fébrile persistant, aplasie prolongée : examen d’imagerie ?",
    ["Scanner thoracique"],
    ["Neutropénie", "Poumon"],
    "Imagerie",
    "Neutropénique fébrile : examen clinique répété (peu de signes), hémocultures périphériques et sur cathéter, ECBU, prélèvements orientés, radiographie thoracique ; scanner thoracique si fièvre persistante ou neutropénie profonde prolongée (aspergillose : nodule avec signe du halo), antigénémie aspergillaire.",
    ECIL, saisie=unique("+Scanner thoracique", "Échographie abdominale", "Radiographie des sinus de Blondeau", "TEP-scanner au FDG")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("fimd-f3-asp1", "191-06", "prises-en-charge", "Asplénie : prévention", "multiple", 2,
    "Patient splénectomisé : mesures de prévention ?",
    ["Vaccination antipneumococcique", "Pénicilline V prophylactique", "Éducation à consulter en cas de fièvre"],
    ["Rate", "Infection"],
    "Prévention",
    "Asplénie : risque d’infections fulminantes à bactéries encapsulées (pneumocoque surtout, méningocoque, Haemophilus) : fièvre = urgence (antibiothérapie immédiate) ; prévention : vaccinations (pneumocoque, méningocoques ACWY et B, Haemophilus, grippe annuelle), antibioprophylaxie par pénicilline V (au moins 2 ans après splénectomie, plus chez l’enfant), éducation, carte, amoxicilline en réserve.",
    VACC, saisie=multiple("+Vaccination antipneumococcique", "+Pénicilline V prophylactique", "+Éducation à consulter en cas de fièvre", "Vaccin BCG", "Contre-indication de tout vaccin")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("fimd-g3-trt1", "191-05", "prises-en-charge", "Neutropénie fébrile : antibiothérapie", "unique", 3,
    "Neutropénie fébrile profonde hospitalisée : antibiothérapie probabiliste ?",
    ["Pipéracilline-tazobactam"],
    ["Neutropénie", "Urgence"],
    "Antibiotique",
    "Neutropénie fébrile (PNN < 0,5 G/L) : urgence ; portes d’entrée principales : tube digestif (mucite, translocation), cathéter veineux central, poumon ; antibiothérapie probabiliste IV dans l’heure : bêtalactamine à activité antipyocyanique (pipéracilline-tazobactam ou céfépime), ajout d’amikacine si choc, de vancomycine si suspicion de cathéter ou de SARM.",
    ECIL, saisie=unique("+Pipéracilline-tazobactam", "Amoxicilline orale", "Fluoroquinolone orale", "Métronidazole IV")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("fimd-k3-nf1", "191-01", "seuils", "Neutropénie fébrile : définition", "truefalse", 1,
    "Seuils de fièvre et de PNN de la neutropénie fébrile : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fièvre", "Leucocytes"],
    "Seuils",
    "Neutropénie fébrile : PNN < 500/mm³ (ou attendus < 500) et température ≥ 38,3 °C une fois ou ≥ 38 °C à deux mesures à 1 heure d’intervalle ; neutropénie profonde si PNN inférieurs à 100/mm³ ; urgence : antibiothérapie probabiliste dans l’heure.",
    ECIL, saisie=vrai_faux("V Une mesure d’au moins 38,3 °C | Une mesure d’au moins 40 °C", "V Deux mesures à 38 °C à une heure d’intervalle | Deux mesures à 37 °C", "F PNN < 1 500/mm³ suffisent | PNN < 500/mm³")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("fimd-l3-pe1", "191-05", "etiologies", "Neutropénie fébrile : portes d’entrée", "multiple", 2,
    "Fièvre du neutropénique : principales portes d’entrée ?",
    ["Digestive", "Cathéter veineux central", "Pulmonaire"],
    ["Neutrophiles", "Fièvre"],
    "Portes d’entrée",
    "Trois principales portes d’entrée chez le neutropénique : digestive (bactéries d’origine digestive, mucite buccale et entérite), cutanée (cathéter veineux central), pulmonaire ; antibiothérapie probabiliste IV dans l’heure par bêtalactamine à activité antipyocyanique ; évoquer une infection fongique invasive si neutropénie prolongée et la fièvre persiste sous antibiotiques.",
    ECIL, saisie=multiple("+Digestive", "+Cathéter veineux central", "+Pulmonaire", "Méningée", "Articulaire")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("fimd-m3-urg1", "191-06", "prises-en-charge", "Neutropénie fébrile : urgence", "truefalse", 2,
    "Neutropénie fébrile et immunodépression : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fièvre", "Immunité"],
    "Urgence",
    "La neutropénie fébrile est une urgence vitale : antibiothérapie probabiliste IV à large spectre active sur le pyocyanique dans l’heure suivant l’arrivée ; faible risque : traitement oral par amoxicilline-acide clavulanique + ciprofloxacine possible après évaluation hospitalière ; une fièvre chez un patient sous immunosuppresseurs puissants (fortes doses de corticoïdes) est aussi urgente ; l’asplénie expose à des infections fulminantes à bactéries encapsulées : antibiothérapie urgente au moindre épisode fébrile.",
    ECIL, saisie=vrai_faux("V Antibiothérapie dans l’heure | Antibiothérapie dans les 24 h", "V Asplénie : bactéries encapsulées | Asplénie : infections virales", "F Faible risque : traitement oral sans évaluation | Faible risque : oral après évaluation hospitalière")))
C(Carte("fimd-m3-def1", "191-01", "seuils", "Neutropénie fébrile : définition", "single", 2,
    "Neutropénie profonde : seuil de polynucléaires neutrophiles ?",
    ["< 100/mm³"],
    ["Neutrophiles", "Fièvre"],
    "Définition",
    "Neutropénie fébrile : température ≥ 38,3 °C une fois ou ≥ 38 °C pendant 1 heure, avec PNN < 500/mm³ (ou attendus < 500/mm³ dans les 48 h) ; neutropénie profonde si PNN inférieurs à 100/mm³ ; antibiothérapie probabiliste dans l’heure.",
    ECIL, saisie=unique("+< 100/mm³", "< 500/mm³", "< 1 000/mm³", "< 1 500/mm³")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("fimd-o3-pe1", "191-05", "etiologies", "Neutropénie fébrile : portes d’entrée", "multiple", 2,
    "Fièvre chez le neutropénique : principales portes d’entrée ?",
    ["Mucite digestive", "Cathéter veineux central", "Poumon"],
    ["Neutropénie", "Infection"],
    "Portes d’entrée",
    "Trois principales portes d’entrée chez le neutropénique : digestive (mucite buccale, translocation de bactéries d’origine digestive), cutanée (cathéter veineux central), pulmonaire ; antibiothérapie probabiliste IV dans l’heure par bêtalactamine à activité antipyocyanique, ajout d’amikacine si choc, vancomycine si infection de cathéter ; évoquer une infection fongique invasive si neutropénie prolongée et la fièvre persiste sous antibiotiques.",
    ECIL, saisie=multiple("+Mucite digestive", "+Cathéter veineux central", "+Poumon", "Articulation", "Méninges")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("fimd-q3-del1", "191-05", "prises-en-charge", "Neutropénie fébrile : délai de l’antibiothérapie", "unique", 2,
    "Neutropénie fébrile : délai pour débuter l’antibiothérapie probabiliste ?",
    ["Dans l’heure"],
    ["Neutropénie", "Fièvre"],
    "Délai",
    "Fièvre du neutropénique : trois portes d’entrée principales (tube digestif par mucite et translocation, peau et cathéter, poumon) ; antibiothérapie probabiliste IV dans l’heure par bêtalactamine à activité antipyocyanique (pipéracilline-tazobactam, céfépime), ajout d’amikacine si choc ; évoquer une infection fongique invasive si neutropénie prolongée et fièvre persistante sous antibiotiques.",
    PILLY, saisie=unique("+Dans l’heure", "Dans les 6 heures", "Après les hémocultures de J2", "Après le résultat de l’ECBU")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("fimd-r3-por1", "191-05", "etiologies", "Neutropénique : portes d’entrée", "truefalse", 2,
    "Neutropénique fébrile : cathéter, tube digestif et poumon comme portes d’entrée, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Neutropénie", "Infection"],
    "Portes d’entrée",
    "Trois principales portes d’entrée chez le neutropénique : cutanée (cathéter veineux central), digestive (mucite, translocation bactérienne) et pulmonaire ; antibiothérapie probabiliste IV dans l’heure par bêtalactamine à activité antipyocyanique ; évoquer une infection fongique invasive si la neutropénie est prolongée et la fièvre persiste sous antibiotiques.",
    PILLY, saisie=vrai_faux("V Cathéter central : porte d’entrée cutanée | Cathéter central jamais en cause", "V Mucite : translocation digestive | Mucite sans risque infectieux", "V Poumon : porte d’entrée fréquente | Poumon rarement en cause")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("fimd-s3-urg1", "191-06", "prises-en-charge", "Fièvre de l’immunodéprimé : urgence", "multiple", 2,
    "Terrains imposant une antibiothérapie urgente au moindre épisode fébrile ?",
    ["Neutropénie < 0,5 G/L", "Asplénie", "Immunosuppresseurs puissants"],
    ["Immunodépression", "Fièvre"],
    "Urgence",
    "La neutropénie fébrile est une urgence vitale ; une fièvre chez un patient sous immunosuppresseurs puissants, fortes doses de corticoïdes ou chez l’asplénique impose une antibiothérapie urgente au moindre épisode fébrile, après hémocultures ; éducation des patients et carte.",
    PILLY, saisie=multiple("+Neutropénie < 0,5 G/L", "+Asplénie", "+Immunosuppresseurs puissants", "Diabète équilibré", "HTA traitée")))
C(Carte("fimd-s3-grv1", "191-03", "signes", "Neutropénie fébrile : gravité", "multiple", 2,
    "Neutropénique fébrile : signes de sepsis à rechercher à l’examen ?",
    ["Marbrures", "Troubles de conscience", "Hypotension artérielle"],
    ["Neutrophiles", "Sepsis"],
    "Gravité",
    "Examen clinique du neutropénique fébrile : signes locaux pauvres (peu de signes méningés, pas de pus, foyer pulmonaire discret) ; examen complet (cathéter, bouche, périnée, peau) et recherche de signes de sepsis grave : hypotension, marbrures, troubles de conscience, polypnée, oligurie.",
    PILLY, saisie=multiple("+Marbrures", "+Troubles de conscience", "+Hypotension artérielle", "Prurit diffus", "Érythème palmaire")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("fimd-ov1-fiso", "191-03", "signes", "Neutropénie fébrile : présentation", "unique", 3,
    "Neutropénie fébrile après chimiothérapie : présentation clinique la plus fréquente ?",
    ["Fièvre isolée"],
    ["Pas de foyer", "Inflammation atténuée"],
    "Peu de signes",
    "Neutropénie fébrile : la réaction inflammatoire est atténuée (pas de pus, peu de signes locaux), la fièvre est souvent le seul signe et aucun foyer n’est retrouvé dans plus de la moitié des cas ; examen soigneux (cathéter, peau, bouche, périnée, poumons) sans toucher rectal ; antibiothérapie probabiliste urgente.",
    ECIL, saisie=unique("+Fièvre isolée", "Pneumopathie", "Angine ulcéro-nécrotique", "Cellulite")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-191-01", "191-01", "prises-en-charge", "Neutropénie fébrile", "unique", 5,
    "Fièvre après chimiothérapie : délai maximal avant l’antibiotique ?",
    ["1 heure"],
    ["Avant les résultats", "Bêtalactamine anti-Pseudomonas"],
    "Échéance",
    "Antibiothérapie probabiliste dans l’heure, après hémocultures, sans attendre les résultats.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+1 heure", "12 heures", "24 heures", "6 heures")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-191-02", "191-07", "germes", "Fièvre et immunodépression", "unique", 4,
    "Neutropénie de plus de 7 jours, infiltrat pulmonaire : quel champignon ?",
    ["Aspergillus"],
    ["Signe du halo", "Galactomannane"],
    "Microbiologie",
    "Aspergillose invasive : halo au scanner, voriconazole.",
    ("CMIT · ECN.Pilly, item 191 Fièvre chez le patient immunodéprimé", "https://www.infectiologie.com"), saisie=unique("+Aspergillus", "Candida albicans", "Pneumocystis", "Malassezia")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-191-03", "191-01", "sante-publique", "Neutropénie fébrile", "unique", 5,
    "Chimiothérapie : à quel moment les neutrophiles sont-ils au plus bas ?",
    ["7 à 14 jours après"],
    ["Nadir", "Fièvre attendue"],
    "Délai",
    "D’où la consigne de prendre sa température à cette période.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+7 à 14 jours après", "Le jour même", "2 jours après", "2 mois après")))
C(Carte("v70-191-04", "191-03", "signes", "Neutropénie fébrile", "unique", 6,
    "Neutropénique fébrile, douleur de fosse iliaque droite : quelle complication digestive ?",
    ["Typhlite"],
    ["Paroi cæcale épaissie", "Aplasie profonde"],
    "Sémiologie",
    "Ou entérocolite du neutropénique : scanner, antibiotiques actifs sur les anaérobies, avis chirurgical.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+Typhlite", "Appendagite", "Colite ischémique", "Maladie de Crohn")))
C(Carte("v70-191-05", "191-03", "signes", "Neutropénie fébrile", "unique", 6,
    "Neutropénique : placard nécrotique noir entouré d’un halo rouge, quel germe ?",
    ["Pseudomonas aeruginosa"],
    ["Ecthyma gangréneux", "Bactériémie"],
    "Microbiologie",
    "Débuter une bêtalactamine anti-pyocyanique sans attendre.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+Pseudomonas aeruginosa", "Escherichia coli", "Candida", "Pasteurella")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-191-06", "191-01", "signes", "Neutropénie fébrile", "unique", 7,
    "Neutropénie prévue courte : quelle durée est à haut risque ?",
    ["Plus de 7 jours"],
    ["Leucémie aiguë, greffe", "Risque fongique"],
    "Repère",
    "Faible risque : antibiotique oral possible.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+Plus de 7 jours", "Plus d’une heure", "Plus de 24 heures", "Moins de 3 jours")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-191-07", "191-10", "medicaments", "Immunodépression", "unique", 7,
    "Asplénique mordu par un chien : quel antibiotique ?",
    ["Amoxicilline-acide clavulanique"],
    ["Capnocytophaga", "Sepsis foudroyant"],
    "Antibiothérapie",
    "Dès la morsure, sans fièvre.",
    ("HCSP 2014 et calendrier vaccinal 2025 · Vaccination des personnes immunodéprimées ou aspléniques", "https://www.hcsp.fr"), saisie=unique("+Amoxicilline-acide clavulanique", "Aucun", "Macrolide", "Vancomycine")))
C(Carte("v70-191-08", "191-11", "sante-publique", "Immunodépression", "unique", 7,
    "Patient sous chimiothérapie : à quel moment le vacciner contre la grippe ?",
    ["Entre deux cures"],
    ["Vaccin inactivé", "Entourage aussi"],
    "Vaccination",
    "Immunité meilleure à distance.",
    ("HCSP 2014 et calendrier vaccinal 2025 · Vaccination des personnes immunodéprimées ou aspléniques", "https://www.hcsp.fr"), saisie=unique("+Entre deux cures", "Pendant l’aplasie", "Jamais", "Trois ans après")))
C(Carte("v71-191-01", "191-01", "seuils", "Une heure", "unique", 3,
    "Neutropénie fébrile : combien de temps avant la première perfusion ?",
    ["1 heure"],
    ["Hémocultures puis bêtalactamine", "Urgence vitale"],
    "Délai",
    "On n’attend ni radio ni résultat.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+1 heure", "4 heures", "12 heures", "24 heures")))
C(Carte("v71-191-02", "191-08", "imagerie", "Chercher le champignon", "unique", 3,
    "Cinq jours de fièvre malgré les antibiotiques, PNN à 0 : quelle imagerie ?",
    ["Scanner thoracique"],
    ["Signe du halo", "Aspergillose"],
    "Imagerie",
    "Un halo autour d’un nodule évoque l’aspergillose.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+Scanner thoracique", "Radiographie des sinus", "IRM médullaire", "Échographie de la thyroïde")))
C(Carte("v71-191-03", "191-05", "mecanismes", "La barrière cède", "unique", 2,
    "Mucite et bacilles à Gram négatif dans le sang : quel mécanisme ?",
    ["Translocation bactérienne"],
    ["Muqueuse lésée", "Intestin"],
    "Mécanisme",
    "La chimiothérapie a lésé la muqueuse.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+Translocation bactérienne", "Inhalation de gouttelettes", "Piqûre de moustique", "Transmission manuportée")))
C(Carte("v71-191-04", "191-05", "germes", "Caspofongine au cinquième jour", "unique", 3,
    "Aplasie fébrile, caspofongine ajoutée au cinquième jour : que vise-t-on ?",
    ["Champignons (Aspergillus, Candida)"],
    ["Neutropénie de plus de sept jours", "Scanner thoracique"],
    "Cible",
    "Un scanner thoracique cherche un nodule avec halo.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+Champignons (Aspergillus, Candida)", "Virus (CMV, HSV)", "Parasites (Toxoplasma, Giardia)", "Bactéries (Nocardia, Listeria)")))
C(Carte("v71-191-05", "191-05", "medicaments", "Pseudomonas et anaérobies", "unique", 2,
    "Aplasie fébrile : quel antibiotique couvre Pseudomonas et anaérobies ?",
    ["Pipéracilline-tazobactam"],
    ["Voie veineuse", "Bêtalactamine"],
    "Antibiotique",
    "Une bêtalactamine anti-pyocyanique est nécessaire.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+Pipéracilline-tazobactam", "Amoxicilline orale", "Doxycycline", "Ceftriaxone")))
C(Carte("v71-191-06", "191-05", "seuils", "Le temps perdu tue", "unique", 1,
    "Choc septique d’un neutropénique : quand injecter l’antibiotique ?",
    ["Dans l’heure"],
    ["Hémocultures d’abord", "Pas d’attente des résultats"],
    "Délai",
    "Chaque retard augmente la mortalité.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+Dans l’heure", "Après 24 heures", "Après l’antibiogramme", "Le lendemain matin")))
C(Carte("v71-191-07", "191-03", "signes", "Un rose à peine visible", "unique", 2,
    "Aplasie fébrile, peau à peine rosée autour de la chambre implantable : que suspecter ?",
    ["Infection du cathéter possible"],
    ["Hémocultures couplées", "Pus absent faute de globules"],
    "Interprétation",
    "Les hémocultures couplées tranchent.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+Infection du cathéter possible", "Allergie au pansement certaine", "Hématome banal", "Radiodermite")))
C(Carte("v71-191-08", "191-03", "mecanismes", "Pas de soldats, pas de pus", "unique", 1,
    "Aplasie : pourquoi un abcès ne se forme-t-il pas malgré l’infection ?",
    ["Absence de polynucléaires"],
    ["Moins de 0,5 G/L", "Inflammation muette"],
    "Explication",
    "Le pus est fait de globules blancs morts.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+Absence de polynucléaires", "Excès de plaquettes", "Antibiotique trop fort", "Température trop basse")))
C(Carte("v71-191-09", "191-03", "imagerie", "Le poumon en retard sur la fièvre", "unique", 2,
    "Aplasie, toux et fièvre : quand l’opacité apparaît-elle sur la radiographie ?",
    ["Infiltrat tardif"],
    ["Scanner plus sensible", "Sortie d’aplasie"],
    "Aspect",
    "Il se montre souvent à la remontée des globules.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+Infiltrat tardif", "Cavité immédiate", "Épanchement constant", "Calcification précoce")))
C(Carte("v71-191-10", "191-03", "imagerie", "Voir ce que le cliché cache", "unique", 1,
    "Aplasie, fièvre depuis quatre jours, radiographie muette : quelle imagerie ?",
    ["Scanner thoracique"],
    ["Signe du halo", "Aspergillose à craindre"],
    "Examen",
    "Un nodule entouré d’un halo évoque l’aspergillose.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+Scanner thoracique", "IRM cardiaque", "Échographie pleurale", "Scintigraphie osseuse")))
C(Carte("v71-191-11", "191-03", "signes", "Rien d’autre à trouver", "unique", 1,
    "Aplasie après chimiothérapie : quel tableau infectieux domine largement ?",
    ["Fièvre isolée"],
    ["Foyer retrouvé une fois sur trois", "Traiter quand même"],
    "Tableau",
    "Aucun foyer n’est trouvé dans plus de la moitié des cas.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+Fièvre isolée", "Abcès cutanés multiples", "Méningite purulente", "Arthrite septique")))
C(Carte("v71-191-12", "191-03", "complications", "Le cæcum en danger", "unique", 3,
    "Aplasie, douleur à droite sous l’ombilic, paroi du cæcum épaissie : quel nom ?",
    ["Typhlite"],
    ["Entérocolite", "Scanner"],
    "Complication",
    "C’est une entérocolite de l’aplasie.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+Typhlite", "Sigmoïdite", "Pancréatite", "Cholécystite")))
C(Carte("v71-191-13", "191-03", "germes", "La tache noire", "unique", 2,
    "Ecthyma gangréneux en aplasie : quel bacille en est responsable ?",
    ["Pseudomonas aeruginosa"],
    ["Escarre cernée de rouge", "Bêtalactamine active d’emblée"],
    "Bactérie",
    "Le traitement initial couvre toujours ce bacille.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+Pseudomonas aeruginosa", "Bacillus anthracis", "Escherichia coli", "Proteus mirabilis")))
C(Carte("v71-191-14", "191-01", "seuils", "Le palier le plus bas", "unique", 2,
    "Échelle des neutropénies : quel seuil désigne la forme profonde ?",
    ["< 100/mm³"],
    ["Chimiothérapie lourde", "Risque fongique"],
    "Seuil",
    "Agranulocytose signifie moins de 500, profonde encore moins.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+< 100/mm³", "< 1 500/mm³", "< 500/mm³", "< 1 000/mm³")))
C(Carte("v71-191-15", "191-07", "germes", "Un halo au scanner", "unique", 1,
    "Aplasie de quinze jours, nodule entouré de verre dépoli : quel agent rechercher ?",
    ["Aspergillus"],
    ["Signe du halo", "Antigène galactomannane"],
    "Champignon",
    "On dose l’antigène galactomannane.",
    ("CMIT · ECN.Pilly, item 191 Fièvre chez le patient immunodéprimé", "https://www.infectiologie.com"), saisie=unique("+Aspergillus", "Candida albicans", "Pneumocystis", "Trichophyton")))
C(Carte("v71-191-16", "191-11", "medicaments", "Destination Guyane", "unique", 2,
    "Greffé d’organe en partance pour la Guyane : quel vaccin pose problème ?",
    ["Fièvre jaune"],
    ["Vaccin vivant", "Certificat de contre-indication"],
    "Vaccin",
    "Le voyage doit parfois être déconseillé.",
    ("HCSP 2014 et calendrier vaccinal 2025 · Vaccination des personnes immunodéprimées ou aspléniques", "https://www.hcsp.fr"), saisie=unique("+Fièvre jaune", "Hépatite A", "Typhoïde injectable", "Rage")))
C(Carte("v71-191-17", "191-11", "seuils", "Retarder le ROR", "unique", 3,
    "Prednisone : à partir de quelle prise renoncer au vaccin ROR ?",
    ["≥ 10 mg/j, 2 semaines"],
    ["Vaccins vivants", "Attendre 3 mois après l’arrêt"],
    "Prise",
    "On attend trois mois après l’arrêt.",
    ("HCSP 2014 et calendrier vaccinal 2025 · Vaccination des personnes immunodéprimées ou aspléniques", "https://www.hcsp.fr"), saisie=unique("+≥ 10 mg/j, 2 semaines", "≥ 1 mg/j, 3 jours", "≥ 5 mg, 1 jour", "≥ 200 mg/j, 6 mois")))
C(Carte("v71-191-18", "191-11", "prises-en-charge", "Octobre, en plein traitement", "unique", 2,
    "Chimiothérapie en cours à l’automne : quand placer le vaccin antigrippal ?",
    ["Entre deux cures"],
    ["Neutrophiles remontés", "Entourage vacciné aussi"],
    "Moment",
    "L’entourage est à vacciner également.",
    ("HCSP 2014 et calendrier vaccinal 2025 · Vaccination des personnes immunodéprimées ou aspléniques", "https://www.hcsp.fr"), saisie=unique("+Entre deux cures", "Le jour de la perfusion", "Pendant l’aplasie", "Un an après la fin")))
C(Carte("v71-191-19", "191-10", "medicaments", "Dents et rate absente", "unique", 7,
    "Capnocytophaga, risque majeur du splénectomisé : quel antibiotique après morsure ?",
    ["Amoxicilline-acide clavulanique"],
    ["Chien", "Sans attendre la fièvre"],
    "Antibiotique",
    "Une fièvre impose une hospitalisation immédiate.",
    ("HCSP 2014 et calendrier vaccinal 2025 · Vaccination des personnes immunodéprimées ou aspléniques", "https://www.hcsp.fr"), saisie=unique("+Amoxicilline-acide clavulanique", "Gentamicine", "Vancomycine", "Fluconazole")))
C(Carte("v71-191-20", "191-06", "prises-en-charge", "Un malade bien entouré", "unique", 6,
    "Score MASCC à 24, aplasie brève : quelle modalité de soins proposer ?",
    ["Traitement oral ambulatoire"],
    ["Hôpital à moins d’une heure", "Contact quotidien"],
    "Modalité",
    "On réhospitalise si la fièvre dure plus de 48 heures.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+Traitement oral ambulatoire", "Réanimation d’emblée", "Chambre stérile prolongée", "Surveillance sans antibiotique")))
C(Carte("v71-191-21", "191-06", "medicaments", "Un malade gris et froid", "unique", 6,
    "Aplasie fébrile avec marbrures : quelle antibiothérapie ?",
    ["Large spectre IV immédiate"],
    ["Aminoside associé", "Remplissage"],
    "Antibiothérapie",
    "Une bêta-lactamine active sur Pseudomonas est associée à l’amikacine.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+Large spectre IV immédiate", "Orale à domicile", "Différée après cultures", "Ciblée sur les levures")))
C(Carte("v71-191-22", "191-06", "medicaments", "Deux boîtes à emporter", "unique", 6,
    "Fièvre d’aplasie traitée à domicile : quels deux antibiotiques ?",
    ["Amoxicilline-clavulanate et ciprofloxacine"],
    ["MASCC élevé", "Réévaluation à 48 heures"],
    "Association",
    "L’un couvre les cocci, l’autre Pseudomonas.",
    ("ECIL et IDSA 2010-2018 · Neutropénie fébrile : prise en charge empirique ; MASCC", "https://www.ecil-leukaemia.com"), saisie=unique("+Amoxicilline-clavulanate et ciprofloxacine", "Métronidazole et cotrimoxazole", "Doxycycline et rifampicine", "Fosfomycine et nitrofurantoïne")))
C(Carte("v71-191-23", "191-10", "prises-en-charge", "Avant de retirer la rate", "unique", 6,
    "Splénectomie prévue le 20 du mois : combien de temps avant faut-il vacciner ?",
    ["≥ 2 semaines"],
    ["Pneumocoque, méningocoque, Haemophilus", "Réponse meilleure"],
    "Délai",
    "En urgence, on vaccine deux semaines après.",
    ("HCSP 2014 et calendrier vaccinal 2025 · Vaccination des personnes immunodéprimées ou aspléniques", "https://www.hcsp.fr"), saisie=unique("+≥ 2 semaines", "≥ 2 heures", "≥ 1 jour", "≥ 3 jours")))
