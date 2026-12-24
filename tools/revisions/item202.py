"""Item 202 · Biothérapies et thérapies ciblées."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

COFER = ("COFER · Rhumatologie, référentiel du Collège français des enseignants en rhumatologie, item 202 Biothérapies et thérapies ciblées", "https://www.lecofer.org")
CRI = ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com")
SFGM = ("SFGM-TC · Société francophone de greffe de moelle et de thérapie cellulaire", "https://www.sfgm-tc.com")

LOT = Lot(items=[202], theme={202: "rhumato"}, icone={202: "immune"}, etiquette={202: "Biothérapies"})
C = LOT.cartes.append

C(Carte("bioth-ciblee", "202-01", "medicaments", "Notion de thérapie ciblée", "truefalse", 1,
    "Thérapie ciblée : vrai ou faux ?",
    ["Dirigée contre une cible moléculaire précise"],
    ["-mab", "-nib"],
    "Définition",
    "Une thérapie ciblée agit sur une cible moléculaire précise (cytokine, récepteur, protéine de surface, enzyme d’une voie de signalisation) impliquée dans la maladie. Deux grandes familles : biomédicaments de grande taille, injectables (anticorps monoclonaux en -mab, protéines de fusion en -cept), et petites molécules orales agissant dans la cellule (inhibiteurs de tyrosine kinase en -nib, inhibiteurs de JAK en -citinib). Elles s’utilisent en rhumatologie, dermatologie, gastro-entérologie, neurologie et oncologie.",
    COFER, saisie=vrai_faux("V Les anticorps monoclonaux finissent en -mab | Les anticorps monoclonaux finissent en -nib", "V Les inhibiteurs de tyrosine kinase finissent en -nib | Les inhibiteurs de tyrosine kinase finissent en -mab", "V Certaines thérapies ciblées sont orales", "F Ce sont des chimiothérapies cytotoxiques | Elles agissent sur une cible moléculaire", "F Toutes les thérapies ciblées sont injectables | Elles ne sont pas toutes injectables")))
C(Carte("bioth-fond", "202-02", "medicaments", "Traitements de fond", "match", 1,
    "Associez chaque traitement de fond à sa catégorie.",
    ["Baricitinib → synthétique ciblé"],
    ["Conventionnel", "Biologique"],
    "Catégories",
    "Traitements de fond des rhumatismes inflammatoires : synthétiques conventionnels (méthotrexate, léflunomide, sulfasalazine, hydroxychloroquine), biologiques (anti-TNF : infliximab, adalimumab, étanercept, certolizumab, golimumab ; anti-IL-6R : tocilizumab, sarilumab ; anti-CD20 : rituximab ; abatacept ; anti-IL-17, anti-IL-12/23, anti-IL-23), synthétiques ciblés (inhibiteurs de JAK : tofacitinib, baricitinib, upadacitinib, filgotinib ; aprémilast).",
    COFER, saisie=appariement(("Méthotrexate", "Synthétique conventionnel"), ("Adalimumab", "Biologique anti-TNF"), ("Baricitinib", "Synthétique ciblé anti-JAK"), ("Rituximab", "Biologique anti-CD20"))))
C(Carte("bioth-mecanismes", "202-03", "mecanismes", "Mécanismes d’action", "match", 3,
    "Associez chaque molécule à son mécanisme d’action.",
    ["Abatacept → blocage de la costimulation"],
    ["Cytokine", "Cellule"],
    "Mécanismes",
    "Anticorps monoclonaux : neutralisation d’une cytokine (anti-TNF), blocage d’un récepteur (tocilizumab, anti-IL-6R), déplétion d’une population cellulaire (rituximab, anti-CD20, par cytotoxicité dépendante des anticorps et du complément). Protéines de fusion : étanercept (récepteur soluble du TNF lié à un fragment Fc), abatacept (CTLA4-Ig, bloque la costimulation CD80/86-CD28 des lymphocytes T). Petites molécules : inhibition intracellulaire d’enzymes (JAK, tyrosine kinases). Suffixes : -ximab chimérique, -zumab humanisé, -umab humain.",
    COFER, saisie=appariement(("Abatacept", "Blocage de la costimulation lymphocytaire"), ("Rituximab", "Déplétion des lymphocytes B"), ("Tocilizumab", "Blocage du récepteur de l’IL-6"), ("Tofacitinib", "Inhibition intracellulaire des JAK"))))
C(Carte("bioth-infection", "202-04", "complications", "Infection sous traitement de fond", "multi", 1,
    "Infection sous biothérapie ou thérapie ciblée : vrais énoncés ?",
    ["Fièvre et CRP parfois absentes, suspendre et explorer"],
    ["Infection latente", "Virus"],
    "Infection",
    "Les infections sont le principal risque : bactériennes (pneumopathies, infections cutanées et articulaires), tuberculose (réactivation, surtout sous anti-TNF monoclonaux), zona (surtout sous anti-JAK), pneumocystose (rituximab avec corticoïdes), réactivation de l’hépatite B (rituximab), listériose, légionellose. Les signes peuvent être atténués : fièvre absente, CRP normale sous anti-IL-6. Conduite : suspendre le traitement, explorer et traiter rapidement l’infection, en lien avec le spécialiste.",
    CRI, saisie=multiple("+Suspendre le traitement de fond", "+CRP faussement normale sous tocilizumab", "+Risque de tuberculose sous anti-TNF", "Baisse du risque de zona sous anti-JAK", "Poursuivre l’injection malgré la fièvre", "Une CRP normale élimine l’infection")))
C(Carte("bioth-surveillance", "202-05", "biologie", "Surveillance sous traitement", "multi", 2,
    "Surveillance d’un patient sous biothérapie ou anti-JAK ?",
    ["Infections, NFS, transaminases, lipides, peau"],
    ["Peau", "Thromboses"],
    "Surveillance",
    "Surveillance clinique (infections, tolérance, efficacité) et biologique : NFS, transaminases, créatinine, bilan lipidique (anti-IL-6, anti-JAK), dosage des immunoglobulines sous rituximab (hypogammaglobulinémie). Dépistage des cancers cutanés sous anti-TNF et anti-JAK, vaccinations à jour. Anti-JAK : risque thromboembolique, cardiovasculaire et néoplasique accru chez les patients de plus de 65 ans, fumeurs ou à risque cardiovasculaire, d’où une restriction d’utilisation (EMA 2023).",
    CRI, saisie=multiple("+Hémogramme", "+Transaminases", "Bilan lipidique inutile", "+Examen cutané régulier", "Scintigraphie osseuse annuelle", "Coloscopie annuelle")))
C(Carte("bioth-bilan", "202-06", "biologie", "Bilan avant initiation", "multi", 1,
    "Bilan avant l’initiation d’une biothérapie ?",
    ["Dépistage tuberculose, sérologies VHB VHC VIH, vaccins"],
    ["Tuberculose latente", "Vaccins vivants"],
    "Bilan préalable",
    "Avant toute biothérapie ou thérapie ciblée : recherche d’infections (antécédents, foyer infectieux), dépistage d’une tuberculose latente (test IGRA ou intradermoréaction, radiographie thoracique), sérologies VHB (Ag HBs, anticorps anti-HBc et anti-HBs), VHC, VIH ; NFS, transaminases, créatinine, bilan lipidique ; mise à jour des vaccinations (pneumocoque, grippe, Covid, zona recombinant avant anti-JAK), vaccins vivants à faire au moins 2 à 4 semaines avant car contre-indiqués ensuite ; recherche d’antécédents de cancer, d’insuffisance cardiaque sévère ou de maladie démyélinisante (contre-indications des anti-TNF) ; contraception.",
    CRI, saisie=multiple("+Test IGRA", "+Sérologie de l’hépatite B", "+Mise à jour des vaccinations", "Scintigraphie osseuse", "Vaccin vivant pendant le traitement", "Coronarographie")))
C(Carte("bioth-situations", "202-07", "prises-en-charge", "Situations nécessitant un ajustement", "multi", 3,
    "Situations imposant un ajustement de la biothérapie ?",
    ["Chirurgie, voyage avec vaccin vivant, grossesse"],
    ["Demi-vie", "Vaccins vivants"],
    "Ajustements",
    "Chirurgie programmée : interrompre le traitement selon sa demi-vie et le risque infectieux, reprendre après cicatrisation en l’absence d’infection. Voyage : vaccins vivants contre-indiqués (fièvre jaune : certificat de contre-indication), précautions alimentaires et prophylaxies. Grossesse : à planifier ; certains anti-TNF peuvent être poursuivis (le certolizumab passe peu le placenta) ; vaccins vivants (rotavirus, BCG) différés chez l’enfant exposé au 3e trimestre ; anti-JAK et méthotrexate contre-indiqués. Infection intercurrente : suspension temporaire.",
    CRI, saisie=multiple("+Chirurgie programmée", "+Voyage nécessitant le vaccin contre la fièvre jaune", "Projet de vacances en France", "+Infection intercurrente", "Simple consultation de suivi sans événement", "Prise de paracétamol occasionnelle")))
C(Carte("bioth-autogreffe", "202-08", "prises-en-charge", "Autogreffe de cellules souches hématopoïétiques", "order", 3,
    "Ordonnez les étapes d’une autogreffe de cellules souches.",
    ["Mobilisation, recueil, chimiothérapie intensive, réinjection"],
    ["G-CSF", "Aplasie"],
    "Autogreffe",
    "Autogreffe : mobilisation des cellules souches du patient (G-CSF ± plérixafor), recueil par cytaphérèse, cryoconservation, chimiothérapie intensive (conditionnement), puis réinjection des cellules pour raccourcir l’aplasie. Ce n’est pas une immunothérapie (pas de réaction du greffon contre l’hôte ni d’effet anti-leucémique) mais un support permettant une chimiothérapie à forte dose. Indications : myélome, lymphomes en rechute, certaines tumeurs solides. Complications : infections pendant l’aplasie, mucite, toxicité de la chimiothérapie.",
    SFGM, saisie=ordre("Mobilisation par G-CSF", "Recueil par cytaphérèse", "Chimiothérapie intensive", "Réinjection des cellules souches", "Sortie d’aplasie")))
C(Carte("bioth-allogreffe", "202-09", "prises-en-charge", "Allogreffe de cellules souches hématopoïétiques", "truefalse", 3,
    "Allogreffe de cellules souches hématopoïétiques : vrai ou faux ?",
    ["Effet du greffon contre la leucémie"],
    ["GVH", "Donneur"],
    "Allogreffe",
    "Allogreffe : cellules d’un donneur (frère ou sœur HLA-identique, donneur non apparenté du fichier, donneur haplo-identique, sang placentaire), après un conditionnement myéloablatif ou d’intensité réduite. Son efficacité repose en grande partie sur l’effet immunologique du greffon contre la leucémie. Complications : maladie du greffon contre l’hôte aiguë (peau, foie, tube digestif) et chronique, infections (CMV, aspergillose), rejet, toxicité, rechute ; mortalité non liée à la rechute de 10 à 20 %. Indications : leucémies aiguës, SMD de haut risque, aplasie médullaire sévère, hémoglobinopathies.",
    SFGM, saisie=vrai_faux("V Le greffon exerce un effet antileucémique | Le greffon n’a pas d’effet antileucémique", "V La GVH touche peau, foie et tube digestif | La GVH touche surtout le rein", "V Le donneur peut être haplo-identique | Le donneur doit être HLA-identique", "F La GVH est exceptionnelle | La GVH est une complication fréquente", "F Elle utilise les cellules du patient lui-même | Elle utilise les cellules d’un donneur")))

# --- variantes 2026-12 ---
C(Carte("bioth-v-inf", "202-04", "complications", "Infection sous biothérapie", "single", 6,
    "Sous tocilizumab, toux fébrile : quel marqueur peut rester faussement normal ?",
    ["CRP"],
    ["IL-6", "Inflammation", "Piège"],
    "Anti-interleukine 6",
    "Sous anti-IL-6 (tocilizumab), la CRP et parfois la fièvre sont abaissées : une infection grave peut être masquée. Devant toute infection sous biothérapie ou thérapie ciblée : suspendre le traitement, explorer et traiter rapidement, penser aux germes opportunistes (tuberculose sous anti-TNF).",
    CRI, saisie=unique("+CRP", "Leucocytes", "Lactates", "Procalcitonine")))
C(Carte("bioth-w-inf", "202-04", "complications", "Infection sous biothérapie", "single", 6,
    "Infection sévère sous anti-TNF : conduite pour la biothérapie ?",
    ["Suspension temporaire"],
    ["Interruption", "Reprise après guérison", "Antibiothérapie"],
    "Ajustement",
    "Infection sous biothérapie : suspension de la biothérapie (et non de l’antibiothérapie), traitement de l’infection, reprise après guérison ; fièvre parfois absente, CRP faussement normale sous tocilizumab.",
    CRI, saisie=unique("+Suspension temporaire", "Poursuite à dose doublée", "Ajout de corticoïdes", "Poursuite sans changement à la même dose")))
C(Carte("bioth-w-def", "202-01", "medicaments", "Thérapie ciblée", "single", 6,
    "Thérapie ciblée : définition ?",
    ["Médicament visant une molécule précise"],
    ["Cible", "Voie de signalisation", "Spécifique"],
    "Mode d’action",
    "Thérapie ciblée : médicament dirigé contre une molécule identifiée (cytokine, récepteur, kinase) : anticorps monoclonaux (-mab), protéines de fusion (-cept), petites molécules (-inib : anti-JAK, ITK).",
    COFER, saisie=unique("+Médicament visant une molécule précise", "Chimiothérapie cytotoxique", "Corticothérapie", "Immunosuppresseur non spécifique conventionnel")))
C(Carte("bioth-w-types", "202-02", "medicaments", "Traitements de fond", "single", 6,
    "Tofacitinib, baricitinib, upadacitinib : catégorie de traitement de fond ?",
    ["Synthétique ciblé"],
    ["Anti-JAK", "Voie orale", "-tinib"],
    "Classe",
    "Traitements de fond : synthétiques conventionnels (méthotrexate, léflunomide, sulfasalazine), biologiques (anti-TNF, anti-IL-6, abatacept, rituximab), synthétiques ciblés (anti-JAK).",
    COFER, saisie=unique("+Synthétique ciblé", "Biologique", "Synthétique conventionnel", "Anticorps monoclonal chimérique")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("bioth-j-inf1", "202-04", "germes", "Anti-TNF : tuberculose", "single", 5,
    "Anti-TNF : infection opportuniste classique à dépister avant traitement ?",
    ["Tuberculose latente"],
    ["IGRA", "Réactivation", "Granulome"],
    "Dépistage",
    "Sous biothérapie, une infection grave peut être masquée (fièvre et CRP parfois absentes, surtout sous tocilizumab) : suspendre le traitement, explorer, penser aux germes opportunistes (tuberculose sous anti-TNF, pneumocystose) ; dépister la tuberculose latente (IGRA) avant un anti-TNF.",
    CRI, saisie=unique("+Tuberculose latente", "Paludisme", "Gale", "Grippe saisonnière compliquée")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("bioth-e-lef1", "202-02", "medicaments", "Léflunomide : catégorie", "single", 4,
    "Léflunomide : catégorie de traitement de fond ?",
    ["Synthétique conventionnel"],
    ["Polyarthrite", "Méthotrexate", "Oral"],
    "Catégorie",
    "Traitements de fond : synthétiques conventionnels (méthotrexate, léflunomide, sulfasalazine, hydroxychloroquine), biologiques (anti-TNF, anti-IL-6, anti-IL-17, anti-IL-12/23, abatacept, rituximab), synthétiques ciblés (inhibiteurs de JAK).",
    CRI, saisie=unique("+Synthétique conventionnel", "Biologique", "Synthétique ciblé", "Biosimilaire")))
C(Carte("bioth-e-ust1", "202-02", "medicaments", "Ustékinumab : cible", "single", 5,
    "Ustékinumab : cible ?",
    ["IL-12/23"],
    ["Psoriasis", "Biologique", "Anticorps"],
    "Cible",
    "Ustékinumab : anticorps anti-IL-12/23 (p40), biologique utilisé dans le psoriasis, le rhumatisme psoriasique et les MICI.",
    CRI, saisie=unique("+IL-12/23", "TNF alpha", "CD20", "IL-6")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("bioth-r-cib1", "202-01", "medicaments", "Thérapies ciblées : familles", "match", 5,
    "Associer suffixe et famille de thérapie ciblée",
    ["Associer"],
    ["Signalisation", "Surface"],
    "Deux grandes familles",
    "Biomédicaments de grande taille ciblant une protéine de surface ou soluble : anticorps monoclonaux en -mab, protéines de fusion en -cept ; petites molécules orales agissant dans la cellule sur une enzyme d’une voie de signalisation : inhibiteurs de kinases en -inib.",
    CRI, saisie=appariement(("-mab", "Anticorps monoclonal"), ("-cept", "Protéine de fusion"), ("-inib", "Inhibiteur de kinase"))))
C(Carte("bioth-r-cib2", "202-01", "medicaments", "Petites molécules ciblées", "single", 4,
    "Inhibiteur de kinase : voie d’administration habituelle ?",
    ["Orale"],
    ["Intracellulaire", "Enzyme"],
    "Petites molécules",
    "Les petites molécules (inhibiteurs de tyrosine kinase, inhibiteurs de JAK) sont orales et agissent dans la cellule ; les anticorps monoclonaux sont injectables (IV ou sous-cutanés).",
    CRI, saisie=unique("+Orale", "Intraveineuse", "Intramusculaire", "Inhalée")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("bioth-t-sur1", "202-05", "biologie", "Surveillance des biothérapies", "match", 4,
    "Thérapie ciblée : surveillance spécifique ?",
    ["Appariement"],
    ["Infections", "Spécifique"],
    "Surveillance",
    "Surveillance clinique (infections, cancers) et biologique : NFS, transaminases ; bilan lipidique et neutrophiles sous anti-IL-6 ; dosage des immunoglobulines sous rituximab ; anti-JAK : risque thromboembolique, cardiovasculaire et néoplasique accru chez les patients de plus de 65 ans.",
    CRI, saisie=appariement(("Rituximab", "Immunoglobulines"), ("Tocilizumab", "Bilan lipidique"), ("Anti-JAK après 65 ans", "Risque thromboembolique"))))
C(Carte("bioth-t-bil1", "202-06", "biologie", "Bilan avant thérapie ciblée", "multiple", 4,
    "Avant un anti-TNF : bilan ?",
    ["Dépistage de la tuberculose latente", "Sérologies VHB, VHC, VIH", "Mise à jour vaccinale", "Antécédents de cancer"],
    ["Insuffisance cardiaque", "Vaccins vivants"],
    "Bilan pré-thérapeutique",
    "Avant une thérapie ciblée : dépistage de la tuberculose latente (IGRA, radiographie), sérologies VHB, VHC, VIH, mise à jour vaccinale (vaccins vivants à faire au moins 2 à 4 semaines avant car contre-indiqués ensuite, zona recombinant avant anti-JAK), recherche d’antécédents de cancer, d’infections, d’insuffisance cardiaque sévère et de SEP (contre-indications des anti-TNF).",
    CRI, saisie=multiple("+Dépistage de la tuberculose latente", "+Sérologies VHB, VHC, VIH", "+Mise à jour vaccinale", "+Antécédents de cancer", "Coloscopie", "IRM cérébrale")))
C(Carte("bioth-t-bil2", "202-06", "medicaments", "Vaccins et biothérapies", "truefalse", 4,
    "Vaccins et thérapie ciblée : vrai ou faux ?",
    ["Évaluer"],
    ["Vivants", "Zona"],
    "Bilan pré-thérapeutique",
    "Vaccins vivants au moins 2 à 4 semaines avant, contre-indiqués ensuite ; vaccin zona recombinant (inactivé) avant anti-JAK ; vaccins inactivés possibles sous traitement.",
    CRI, saisie=vrai_faux("V Vaccins vivants avant le traitement | Vaccins vivants pendant le traitement", "V Zona recombinant avant anti-JAK | Zona recombinant contre-indiqué", "V Vaccins inactivés possibles sous traitement | Vaccins inactivés contre-indiqués")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("bioth-o-chi1", "202-07", "prises-en-charge", "Biothérapies et chirurgie", "unique", 4,
    "Anti-TNF et chirurgie programmée : conduite ?",
    ["Arrêt selon la demi-vie"],
    ["Cicatrisation", "Infection"],
    "Chirurgie",
    "Interrompre le traitement avant la chirurgie selon sa demi-vie (en général une demi-vie à un intervalle d’administration), reprendre après cicatrisation en l’absence d’infection.",
    CRI, saisie=unique("+Arrêt selon la demi-vie", "Poursuite sans modification", "Arrêt définitif", "Double dose la veille")))
C(Carte("bioth-o-gro1", "202-07", "prises-en-charge", "Biothérapies et grossesse", "truefalse", 4,
    "Biothérapies, grossesse et voyage : vrai ou faux ?",
    ["Évaluer"],
    ["Placenta", "Vaccins vivants"],
    "Situations",
    "Grossesse : certains anti-TNF peuvent être poursuivis ; le certolizumab passe peu le placenta. Vaccins vivants différés chez l’enfant exposé au 3e trimestre (BCG, rotavirus). Voyage : vaccin fièvre jaune contre-indiqué (certificat de contre-indication), prévention des infections.",
    CRI, saisie=vrai_faux("V Certolizumab passe peu le placenta | Certolizumab passe fortement le placenta", "V Vaccins vivants différés chez l’enfant exposé | Vaccins vivants avancés chez l’enfant exposé", "V Fièvre jaune contre-indiquée | Fièvre jaune recommandée sous biothérapie")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("bioth-l-mec1", "202-03", "medicaments", "Mécanismes des biomédicaments", "match", 4,
    "Biomédicament et mécanisme : appariez.",
    ["Appariement"],
    ["Biothérapie", "Cible"],
    "Mécanismes",
    "Anticorps monoclonaux : neutralisation d’une cytokine (infliximab, adalimumab, anti-TNF) ou déplétion d’une population cellulaire par cytotoxicité dépendante des anticorps et du complément (rituximab, anti-CD20). Protéines de fusion : étanercept (récepteur soluble du TNF lié à un fragment Fc), abatacept (bloque la costimulation CD80/86-CD28 des lymphocytes T).",
    CRI, saisie=appariement(("Rituximab", "Déplétion des lymphocytes B"), ("Étanercept", "Récepteur soluble du TNF"), ("Abatacept", "Blocage de la costimulation"), ("Adalimumab", "Neutralisation du TNF"))))
C(Carte("bioth-l-aut1", "202-08", "prises-en-charge", "Autogreffe de CSH", "truefalse", 4,
    "Autogreffe de cellules souches hématopoïétiques : vrai ou faux ?",
    ["Évaluer"],
    ["Intensification", "Moelle"],
    "Principes",
    "Autogreffe : réinjection des cellules souches du patient après chimiothérapie à forte dose ; pas de réaction du greffon contre l’hôte ni d’effet anti-leucémique, mais un support permettant une chimiothérapie à forte dose. Indications : myélome, lymphomes en rechute, certaines tumeurs solides. Risques : infections pendant l’aplasie, toxicité de la chimiothérapie.",
    SFGM, saisie=vrai_faux("V Pas de réaction greffon contre hôte | Réaction greffon contre hôte fréquente", "V Indiquée dans les lymphomes en rechute | Contre-indiquée dans les lymphomes", "V Infections pendant l’aplasie | Pas d’aplasie après autogreffe")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("bioth-a-csh1", "202-09", "prises-en-charge", "Allogreffe de CSH", "truefalse", 3,
    "Greffe de moelle allogénique : vrai ou faux ?",
    ["Évaluer"],
    ["Greffon", "Donneur"],
    "Principes",
    "Après un conditionnement myéloablatif ou d’intensité réduite, on greffe des CSH d’un donneur HLA-compatible (frère ou sœur, donneur non apparenté du fichier, haplo-identique). Indications : leucémies aiguës à haut risque, aplasie médullaire sévère. Son efficacité repose en grande partie sur l’effet immunologique du greffon contre la leucémie. Risques : maladie du greffon contre l’hôte aiguë et chronique, infections ; mortalité non liée à la rechute de 10 à 20 %.",
    SFGM, saisie=vrai_faux("V Effet du greffon contre la leucémie | Effet limité au conditionnement", "V Mortalité non liée à la rechute 10-20 % | Mortalité non liée à la rechute inférieure à 0,1 %", "V Donneur non apparenté possible | Donneur apparenté exigé")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("bioth-p-inf1", "202-04", "complications", "Infection sous biothérapie", "truefalse", 3,
    "Infections sous biothérapie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Immunosuppression", "Fièvre"],
    "Vigilance",
    "Sous biothérapie, une infection grave peut être masquée (fièvre et CRP atténuées, surtout sous anti-IL-6) ; penser aux germes opportunistes, à la tuberculose, à la réactivation de l’hépatite B (rituximab avec corticoïdes) ; suspendre le traitement, reprise après guérison.",
    CRI, saisie=vrai_faux("V Infection grave parfois masquée | Infection grave plus bruyante", "V Biothérapie suspendue pendant l’infection | Biothérapie majorée pendant l’infection", "V Reprise après guérison | Arrêt définitif après une infection")))
C(Carte("bioth-p-inf2", "202-04", "germes", "Rituximab et hépatite B", "unique", 4,
    "Rituximab avec corticoïdes : réactivation virale à prévenir ?",
    ["Hépatite B"],
    ["Immunosuppression", "Virus"],
    "Prévention",
    "Le rituximab, surtout avec corticoïdes, expose à la réactivation de l’hépatite B (sérologie avant traitement, prophylaxie si Ac anti-HBc positifs).",
    CRI, saisie=unique("+Hépatite B", "Hépatite A", "Rougeole", "Oreillons")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("bioth-r2-tdf1", "202-02", "medicaments", "Traitements de fond", "match", 3,
    "Léflunomide, adalimumab, tofacitinib : quelle catégorie ?",
    ["Appariement"],
    ["Rhumatisme", "Fond"],
    "Catégories",
    "Traitements de fond des rhumatismes inflammatoires : synthétiques conventionnels (méthotrexate, léflunomide, sulfasalazine, hydroxychloroquine), biologiques (anti-TNF, anti-IL6, abatacept, rituximab, anti-IL17 utilisé dans le psoriasis et le rhumatisme psoriasique), synthétiques ciblés (inhibiteurs de JAK).",
    COFER, saisie=appariement(("Léflunomide", "Synthétique conventionnel"), ("Adalimumab", "Biologique"), ("Tofacitinib", "Synthétique ciblé"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("bioth-x2-sur1", "202-05", "prises-en-charge", "Surveillance des biothérapies", "multiple", 3,
    "Surveillance d’un traitement biologique ou ciblé ?",
    ["Neutrophiles sous anti-IL-6", "Bilan lipidique sous inhibiteur de JAK", "Recherche d’infections"],
    ["Immunosuppression", "Infection"],
    "Surveillance",
    "Surveillance clinique (infections, cancers), NFS (neutrophiles sous anti-IL-6), bilan hépatique et lipidique (anti-IL-6, inhibiteurs de JAK). Les inhibiteurs de JAK exposent à un risque cardiovasculaire, thromboembolique et néoplasique accru chez les patients de plus de 65 ans, d’où une restriction d’utilisation.",
    COFER, saisie=multiple("+Neutrophiles sous anti-IL-6", "+Bilan lipidique sous inhibiteur de JAK", "+Recherche d’infections", "Fond d’œil mensuel", "Audiogramme mensuel")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("bioth-b3-csc1", "202-02", "medicaments", "Traitements de fond conventionnels", "multiple", 2,
    "Traitements de fond synthétiques conventionnels ?",
    ["Sulfasalazine", "Hydroxychloroquine", "Méthotrexate"],
    ["Rhumatisme", "Fond"],
    "Conventionnels",
    "Traitements de fond des rhumatismes inflammatoires : synthétiques conventionnels (méthotrexate, léflunomide, sulfasalazine, hydroxychloroquine), biologiques (anti-TNF, anti-IL6, abatacept, rituximab, anti-IL17 et anti-IL12/23 dans le rhumatisme psoriasique), synthétiques ciblés (inhibiteurs de JAK).",
    COFER, saisie=multiple("+Sulfasalazine", "+Hydroxychloroquine", "+Méthotrexate", "Adalimumab", "Rituximab")))
C(Carte("bioth-b3-il17", "202-02", "medicaments", "Sécukinumab : cible", "unique", 2,
    "Sécukinumab : cible thérapeutique ?",
    ["IL-17"],
    ["Biothérapie", "Psoriasis"],
    "Cible",
    "Biothérapies du rhumatisme psoriasique et des spondyloarthrites : anti-TNF, anti-IL17 (sécukinumab, ixékizumab), anti-IL12/23 (ustékinumab) ; dépistage infectieux préalable (tuberculose, hépatites).",
    CRI, saisie=unique("+IL-17", "TNF alpha", "IL-6", "CD20")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("bioth-c3-hbv1", "202-04", "prises-en-charge", "Biothérapie : infection opportuniste", "multiple", 2,
    "Infection sous biothérapie : principes ?",
    ["Penser aux germes opportunistes", "Signes possiblement atténués", "Avis du spécialiste"],
    ["Biothérapie", "Fièvre"],
    "Principes",
    "Infection sous biothérapie ou thérapie ciblée : les signes peuvent être atténués (fièvre, CRP, notamment sous tocilizumab), penser aux germes opportunistes (tuberculose, pneumocystose, listériose), suspendre le traitement de fond en cas d’infection sévère, en lien avec le spécialiste ; prévention : dépistage de la tuberculose latente, du VHB (prophylaxie si Ac anti-HBc positifs, surtout rituximab avec corticoïdes), vaccinations.",
    CRI, saisie=multiple("+Penser aux germes opportunistes", "+Signes possiblement atténués", "+Avis du spécialiste", "Doubler la dose de biothérapie", "Ignorer la fièvre")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("bioth-ov2-cept", "202-01", "medicaments", "Suffixe -cept", "unique", 2,
    "Abatacept : nature de la molécule d’après son suffixe ?",
    ["Protéine de fusion"],
    ["Suffixe", "Récepteur"],
    "Famille",
    "Suffixes des biothérapies : -cept = protéine de fusion (récepteur ou ligand couplé à un fragment Fc, ex. étanercept, abatacept) ; -mab = anticorps monoclonal (-ximab chimérique, -zumab humanisé, -umab humain), injectable ; -tinib = inhibiteur de tyrosine kinase, voie orale.",
    CRI, saisie=unique("+Protéine de fusion", "Anticorps monoclonal", "Inhibiteur de tyrosine kinase", "Cytokine recombinante")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("bioth-g3-tnf1", "202-02", "medicaments", "Anti-TNF : bilan préalable", "multiple", 2,
    "Avant un anti-TNF : dépistages indispensables ?",
    ["Tuberculose latente", "Sérologie VHB", "Mise à jour des vaccinations"],
    ["Biothérapie", "Infection"],
    "Bilan",
    "Avant biothérapie (anti-TNF) : dépistage de la tuberculose latente (IGRA, radiographie thoracique), sérologies VHB, VHC, VIH, mise à jour des vaccinations (vaccins vivants à faire avant), recherche d’infection active ou de foyer, d’antécédent de cancer, d’insuffisance cardiaque sévère, de démyélinisation.",
    CRI, saisie=multiple("+Tuberculose latente", "+Sérologie VHB", "+Mise à jour des vaccinations", "Dosage de la vitamine D", "Électromyogramme")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("bioth-i3-cib1", "202-01", "medicaments", "Thérapies ciblées : familles", "match", 2,
    "Associer chaque famille de thérapie ciblée à sa caractéristique",
    ["Appariement"],
    ["Médicament", "Cible"],
    "Familles",
    "Deux grandes familles : anticorps monoclonaux (suffixe -mab), biomédicaments de grande taille ciblant une protéine de surface ou une cytokine, voie injectable ; petites molécules (suffixe -tinib), voie orale, agissant dans la cellule sur une enzyme d’une voie de signalisation (kinases, JAK) ; utilisées en rhumatologie, gastro-entérologie, dermatologie, oncologie.",
    CRI, saisie=appariement(("Suffixe -mab", "Anticorps monoclonal injectable"), ("Suffixe -tinib", "Petite molécule orale"), ("Inhibiteur de JAK", "Enzyme de signalisation intracellulaire"))))
C(Carte("bioth-i3-inf1", "202-04", "complications", "Biothérapies : infections", "truefalse", 3,
    "Patient sous rituximab ou tocilizumab, risque infectieux : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Immunité", "Infection"],
    "Infections",
    "Sous biothérapie ou thérapie ciblée, les infections sont le principal risque (bactériennes : pneumopathies, articulaires ; tuberculose sous anti-TNF ; réactivation du VHB : prophylaxie si Ac anti-HBc positifs, surtout sous rituximab avec corticoïdes) ; fièvre et CRP peuvent être absentes (CRP normale sous anti-IL-6 : tocilizumab).",
    CRI, saisie=vrai_faux("V CRP possiblement normale sous anti-IL-6 | CRP élevée de règle sous anti-IL-6", "V Prophylaxie VHB si Ac anti-HBc positifs | Prophylaxie VHB inutile sous rituximab", "F Infections rares sous biothérapie | Infections : principal risque")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("bioth-l3-ps1", "202-02", "medicaments", "Biothérapies : rhumatisme psoriasique", "match", 2,
    "Associer chaque biothérapie à sa cible",
    ["Appariement"],
    ["Biothérapie", "Psoriasis"],
    "Cibles",
    "Biothérapies du rhumatisme psoriasique et du psoriasis : anti-TNF (adalimumab, étanercept), anti-IL-17 (sécukinumab, ixékizumab), anti-IL-12/23 (ustékinumab), anti-IL-23 (guselkumab) ; JAK inhibiteurs (tofacitinib, upadacitinib) ; traitements de fond synthétiques : méthotrexate ; dépistage infectieux préalable dont tuberculose latente.",
    COFER, saisie=appariement(("Sécukinumab", "IL-17"), ("Ustékinumab", "IL-12/23"), ("Adalimumab", "TNF"), ("Upadacitinib", "JAK"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("bioth-o3-tdf1", "202-02", "medicaments", "Traitements de fond : cibles", "match", 2,
    "Associer chaque traitement de fond à sa cible ou sa classe",
    ["Appariement"],
    ["Rhumatisme", "Biothérapie"],
    "Traitements de fond",
    "Traitements de fond des rhumatismes inflammatoires : synthétiques conventionnels (méthotrexate, léflunomide, sulfasalazine), biologiques (anti-TNF, anti-IL6 tocilizumab, abatacept, rituximab anti-CD20 ; anti-IL17 utilisé dans le psoriasis et la spondyloarthrite, anti-IL12/23 dans le rhumatisme psoriasique), synthétiques ciblés (inhibiteurs de JAK) ; dépistage infectieux préalable dont tuberculose latente, recherche d’infection active, vaccins.",
    COFER, saisie=appariement(("Tocilizumab", "IL-6"), ("Rituximab", "CD20"), ("Sécukinumab", "IL-17"), ("Tofacitinib", "JAK"))))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-202-01", "202-01", "mecanismes", "Biothérapies", "unique", 7,
    "Thérapie ciblée : que signifie le suffixe « -mab » ?",
    ["Anticorps monoclonal"],
    ["Voie injectable", "Rituximab, trastuzumab"],
    "Mécanisme",
    "-inib : inhibiteur d’enzyme.",
    ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com"), saisie=unique("+Anticorps monoclonal", "Petite molécule orale", "Vaccin", "Protéine de fusion")))
C(Carte("v70-202-02", "202-05", "complications", "Biothérapies", "unique", 7,
    "Anti-IL-6 : quel marqueur ne reflète plus l’infection ?",
    ["CRP"],
    ["Tocilizumab", "Synthèse hépatique bloquée"],
    "Biologie",
    "Perforation digestive : vigilance.",
    ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com"), saisie=unique("+CRP", "Créatinine", "Procalcitonine seule", "Leucocyturie")))
C(Carte("v70-202-03", "202-06", "sante-publique", "Biothérapies", "unique", 7,
    "Vaccin vivant : quel délai avant une biothérapie ?",
    ["4 semaines"],
    ["ROR, fièvre jaune", "Contre-indiqué ensuite"],
    "Échéance",
    "2 semaines minimum selon le produit.",
    ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com"), saisie=unique("+4 semaines", "24 heures", "2 ans", "Aucun")))
C(Carte("v70-202-04", "202-07", "medicaments", "Biothérapies", "unique", 7,
    "Quelle hépatite rechercher avant un anti-CD20 ?",
    ["B"],
    ["AgHBs, anti-HBc", "Réactivation"],
    "Traitement",
    "Prophylaxie si anti-HBc positif.",
    ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com"), saisie=unique("+B", "A", "D seule", "E")))
C(Carte("v70-202-05", "202-07", "medicaments", "Biothérapies", "unique", 7,
    "Anti-TNF : quelle maladie neurologique le contre-indique ?",
    ["Sclérose en plaques"],
    ["Démyélinisation", "Insuffisance cardiaque sévère aussi"],
    "Traitement",
    "Névrite optique également.",
    ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com"), saisie=unique("+Sclérose en plaques", "Migraine", "Épilepsie", "Parkinson")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-202-06", "202-08", "sante-publique", "Greffe de CSH", "unique", 7,
    "Autogreffe : quelle durée d’aplasie habituelle ?",
    ["10 à 14 jours"],
    ["Facteurs de croissance", "Chambre protégée"],
    "Repère",
    "Mucite fréquente.",
    ("SFGM-TC · Société francophone de greffe de moelle et de thérapie cellulaire", "https://www.sfgm-tc.com"), saisie=unique("+10 à 14 jours", "24 heures", "3 mois", "1 an")))
C(Carte("v70-202-07", "202-09", "complications", "Greffe de CSH", "unique", 7,
    "Allogreffe : quel délai sépare classiquement GVH aiguë et chronique ?",
    ["100 jours"],
    ["Peau, foie, intestin", "Critères surtout cliniques"],
    "Échéance",
    "Ciclosporine et méthotrexate en prévention.",
    ("SFGM-TC · Société francophone de greffe de moelle et de thérapie cellulaire", "https://www.sfgm-tc.com"), saisie=unique("+100 jours", "10 jours", "24 heures", "5 ans")))
C(Carte("v71-202-01", "202-04", "germes", "Inhibiteurs de JAK", "unique", 7,
    "Inhibiteurs de JAK (tofacitinib, baricitinib) : quelle infection virale est nettement plus fréquente ?",
    ["Zona"],
    ["Vaccin recombinant avant traitement", "Douleur en ceinture"],
    "Infection",
    "Les autres risques sont infectieux, thromboemboliques et cardiovasculaires. Le vaccin recombinant se fait idéalement avant l’instauration.",
    ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com"), saisie=unique("+Zona", "Hépatite A", "Oreillons", "Rubéole")))
C(Carte("v71-202-02", "202-05", "complications", "CAR-T cells", "unique", 7,
    "Fièvre et hypotension quelques jours après des CAR-T cells : quelle complication ?",
    ["Syndrome de relargage cytokinique"],
    ["Interleukine 6 élevée", "Infection à éliminer"],
    "Complication",
    "Il survient surtout la première semaine. Le tocilizumab est le traitement de référence des formes marquées.",
    ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com"), saisie=unique("+Syndrome de relargage cytokinique", "Réaction du greffon contre l’hôte", "Maladie sérique", "Paludisme transfusionnel")))
C(Carte("v71-202-03", "202-07", "medicaments", "Nerfs et anti-TNF", "unique", 6,
    "Quelle maladie démyélinisante interdit les anti-TNF ?",
    ["Sclérose en plaques"],
    ["Insuffisance cardiaque aussi", "Antécédent familial à discuter"],
    "Maladie",
    "Tuberculose non traitée et infection active les interdisent également.",
    ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com"), saisie=unique("+Sclérose en plaques", "Myasthénie", "Épilepsie", "Sclérose latérale amyotrophique")))
C(Carte("v71-202-04", "202-07", "medicaments", "Virus endormi", "unique", 5,
    "Quel virus se réactive sous rituximab ?",
    ["Hépatite B"],
    ["Anti-HBc à tester", "Prophylaxie"],
    "Virus",
    "Le traitement préventif se poursuit au moins un an après l’arrêt.",
    ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com"), saisie=unique("+Hépatite B", "Hépatite A", "Rougeole", "Rhinovirus")))
C(Carte("v71-202-05", "202-07", "medicaments", "Opération et biothérapie", "unique", 5,
    "Quelle règle fixe l’interruption d’une biothérapie avant une prothèse ?",
    ["Arrêt selon la demi-vie"],
    ["Reprise après cicatrisation", "Risque d’infection"],
    "Conduite",
    "Chirurgie propre : au moins une ou deux demi-vies.",
    ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com"), saisie=unique("+Arrêt selon la demi-vie", "Double dose", "Poursuite sans changement", "Arrêt depuis un an")))
C(Carte("v71-202-06", "202-01", "medicaments", "Imatinib", "unique", 4,
    "Imatinib : par quelle voie le prend-on ?",
    ["Orale"],
    ["Un comprimé par jour", "Interactions par le CYP3A4"],
    "Voie",
    "L’observance à domicile devient l’enjeu principal.",
    ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com"), saisie=unique("+Orale", "Intraveineuse", "Sous-cutanée", "Intrathécale")))
C(Carte("v71-202-07", "202-04", "maladies", "Bacille endormi", "unique", 4,
    "Quelle infection révèle un IGRA positif sans symptôme ni image ?",
    ["Tuberculose latente"],
    ["Rifampicine et isoniazide trois mois", "Avant l’infliximab"],
    "Infection",
    "Le traitement préventif débute trois semaines avant l’anti-TNF.",
    ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com"), saisie=unique("+Tuberculose latente", "Aspergillose", "Toxoplasmose", "Cytomégalovirose")))
C(Carte("v71-202-08", "202-04", "germes", "Virus réveillé", "unique", 4,
    "Quelle infection virale dépiste-t-on avant rituximab ou chimiothérapie ?",
    ["Hépatite B"],
    ["AgHBs et anti-HBc", "Entécavir préventif"],
    "Infection",
    "Un anti-HBc isolé suffit à justifier la prévention sous rituximab.",
    ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com"), saisie=unique("+Hépatite B", "Rougeole", "Hépatite A", "Mononucléose")))
C(Carte("v71-202-09", "202-04", "maladies", "Vaccin recombinant", "unique", 3,
    "Quelle maladie virale un vaccin recombinant prévient-il après 65 ans ?",
    ["Zona"],
    ["Dermatome", "Douleurs séquellaires"],
    "Maladie",
    "Le vaccin est aussi proposé dès 18 ans aux immunodéprimés.",
    ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com"), saisie=unique("+Zona", "Varicelle du nourrisson", "Mononucléose", "Herpès labial")))
C(Carte("v71-202-10", "202-05", "complications", "Lymphocytes en furie", "unique", 4,
    "Lymphocytes T modifiés perfusés lundi, 40 °C mercredi, IL-6 très haute : quelle complication ?",
    ["Syndrome de relargage cytokinique"],
    ["Tocilizumab", "Première semaine"],
    "Complication",
    "Le tocilizumab en est le traitement.",
    ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com"), saisie=unique("+Syndrome de relargage cytokinique", "Réaction du greffon contre l’hôte", "Choc anaphylactique retardé", "Syndrome de lyse tumorale")))
C(Carte("v71-202-11", "202-07", "germes", "Avant le premier flacon", "unique", 3,
    "Avant un anti-CD20 : quelle sérologie virale est indispensable ?",
    ["Hépatite B"],
    ["AgHBs et anti-HBc", "Entécavir préventif"],
    "Virus",
    "Un antiviral préventif est parfois donné.",
    ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com"), saisie=unique("+Hépatite B", "Hépatite E", "Dengue", "Rubéole")))
C(Carte("v71-202-12", "202-09", "mecanismes", "Le donneur combat aussi", "unique", 3,
    "Allogreffe de cellules souches hématopoïétiques : quel bénéfice immunitaire attendre ?",
    ["Le greffon exerce un effet antileucémique"],
    ["Lymphocytes T", "Maladie résiduelle"],
    "Bénéfice",
    "Le revers est la réaction du greffon contre l’hôte.",
    ("SFGM-TC · Société francophone de greffe de moelle et de thérapie cellulaire", "https://www.sfgm-tc.com"), saisie=unique("+Le greffon exerce un effet antileucémique", "Le receveur retrouve ses lymphocytes", "La rate se régénère", "Le vaccin devient inutile")))
C(Carte("v71-202-13", "202-09", "prises-en-charge", "Sans frère ni sœur", "unique", 2,
    "Greffe de moelle allogénique sans fratrie compatible : vers qui se tourner ?",
    ["Un donneur non apparenté"],
    ["Registre", "Typage HLA"],
    "Recours",
    "Le sang de cordon et le donneur haplo-identique sont d’autres options.",
    ("SFGM-TC · Société francophone de greffe de moelle et de thérapie cellulaire", "https://www.sfgm-tc.com"), saisie=unique("+Un donneur non apparenté", "Le patient lui-même", "Un porc transgénique", "Un voisin tiré au sort")))
C(Carte("v71-202-14", "202-01", "medicaments", "La syllabe finale", "unique", 1,
    "Thérapie ciblée en -nib : de quelle famille s’agit-il ?",
    ["Un inhibiteur de tyrosine kinase"],
    ["Voie orale", "Interactions"],
    "Famille",
    "Le suffixe -mab désigne les anticorps monoclonaux.",
    ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com"), saisie=unique("+Un inhibiteur de tyrosine kinase", "Un anticorps monoclonal", "Un agent alkylant", "Un antimétabolite")))
C(Carte("v71-202-15", "202-06", "medicaments", "Avant de baisser les défenses", "unique", 7,
    "Rougeole-oreillons-rubéole avant un anti-TNF : quel délai respecter ?",
    ["4 semaines"],
    ["Virus atténué", "Sérologie vérifiée"],
    "Délai",
    "Les vaccins inactivés n’imposent pas cette attente.",
    ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com"), saisie=unique("+4 semaines", "3 jours", "6 mois", "2 ans")))
C(Carte("v71-202-16", "202-04", "prises-en-charge", "Une seringue au réfrigérateur", "unique", 6,
    "Pneumonie sous adalimumab : que faire de la prochaine injection ?",
    ["Suspension temporaire"],
    ["Reprise après guérison", "Avis du prescripteur"],
    "Conduite",
    "Germes intracellulaires et tuberculose sont à rechercher.",
    ("Club Rhumatismes et Inflammation (SFR) · Fiches pratiques de gestion des risques des biothérapies", "https://cri-net.com"), saisie=unique("+Suspension temporaire", "Dose doublée", "Maintien inchangé", "Passage à l’infliximab")))
