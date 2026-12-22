"""Item 59 · Sujets en situation de précarité."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

CESE = ("Conseil économique et social · Rapport Wresinski (1987)", "https://www.lecese.fr")
INSEE = ("INSEE · Pauvreté et niveaux de vie", "https://www.insee.fr")
MSS = ("Ministère de la Santé · Accès aux soins des personnes démunies", "https://sante.gouv.fr")
AMELI = ("Assurance maladie · PUMa, C2S et AME", "https://www.ameli.fr")
CNOM = ("Ordre des médecins · Code de déontologie", "https://www.conseil-national.medecin.fr")
EPICES = ("Assurance maladie · Centres d’examens de santé, score EPICES", "https://www.ameli.fr")
SPF = ("Santé publique France · Inégalités sociales de santé", "https://www.santepubliquefrance.fr")

LOT = Lot(items=[59], theme={59: "prevention"}, icone={59: "family"}, etiquette={59: "Précarité"})
C = LOT.cartes.append

C(Carte("prc-def", "59-01", "sante-publique", "Définition de la précarité", "truefalse", 2,
    "Vrai ou faux sur la définition de la précarité (Wresinski)",
    ["Absence d’une ou plusieurs sécurités"],
    ["Rapport Wresinski 1987", "Insécurité réversible ou non"],
    "Sécurités",
    "Précarité (Wresinski, 1987) : absence d’une ou plusieurs sécurités, notamment celle de l’emploi, permettant aux personnes d’assumer leurs obligations et de jouir de leurs droits fondamentaux. Elle mène à la grande pauvreté quand elle touche plusieurs domaines, devient persistante et compromet les chances de s’en sortir.",
    CESE, saisie=vrai_faux("V La précarité est l’absence d’une ou plusieurs sécurités | La précarité est une situation stable et définitive", "V L’emploi est l’une de ces sécurités | L’emploi ne fait pas partie de ces sécurités",
                           "F La précarité se définit par un seuil de revenu | La précarité ne se définit pas par un seuil de revenu", "V La précarité peut évoluer vers la grande pauvreté | La précarité ne peut pas évoluer vers la grande pauvreté")))
C(Carte("prc-distinct", "59-02", "sante-publique", "Pauvreté, exclusion, précarité", "match", 3,
    "Associe chaque notion à sa définition",
    ["Pauvreté : revenu < 60 % du médian"],
    ["Notions distinctes", "Processus dynamique"],
    "Définitions",
    "Pauvreté monétaire : revenu inférieur à 60 % du revenu médian. Grande pauvreté : précarités cumulées et persistantes. Exclusion : rupture des liens sociaux et de l’accès aux droits. Vulnérabilité : fragilité exposant à un risque. Marginalisation : mise à l’écart des normes sociales.",
    INSEE, saisie=appariement(("Revenu < 60 % du revenu médian", "Pauvreté monétaire"), ("Rupture des liens sociaux et des droits", "Exclusion"),
                              ("Précarités cumulées et persistantes", "Grande pauvreté"), ("Absence d’une ou plusieurs sécurités", "Précarité"))))
C(Carte("prc-seuil", "59-02", "seuils", "Seuil de pauvreté", "range", 2,
    "Seuil de pauvreté monétaire en France, en pourcentage du revenu médian ?",
    ["60 %"],
    ["Définition INSEE et Eurostat", "Environ 14 % de la population"],
    "Revenu médian",
    "Est pauvre une personne dont le niveau de vie est inférieur à 60 % du niveau de vie médian, soit environ 14 à 15 % de la population française (plus de 9 millions de personnes).",
    INSEE, saisie=curseur("Seuil", 60, 30, 90, 10, "% du revenu médian")))
C(Carte("prc-risque", "59-03", "sante-publique", "Situations à risque de précarité", "multi", 2,
    "Situations à risque de précarité ?",
    ["Chômage, famille monoparentale, migration, sortie de prison"],
    ["Ruptures de parcours", "Situation dynamique et réversible"],
    "Ruptures",
    "Situations à risque : perte d’emploi, emploi précaire, famille monoparentale, séparation, migration, sortie de prison ou d’institution, maladie chronique ou handicap, jeunes sans soutien familial, sujets âgés isolés. Ces situations sont dynamiques : on y entre et on en sort.",
    INSEE, saisie=multiple("+Perte d’emploi", "+Famille monoparentale", "+Sortie de détention", "+Maladie chronique invalidante",
                           "Statut de propriétaire", "Emploi en CDI à temps plein")))
C(Carte("prc-epidemio", "59-04", "sante-publique", "Épidémiologie de la précarité", "truefalse", 3,
    "Vrai ou faux sur l’épidémiologie de la précarité en France",
    ["Plus de 9 millions sous le seuil"],
    ["Inégalités de santé", "Structure familiale"],
    "Gradient",
    "Plus de 9 millions de personnes vivent sous le seuil de pauvreté. Chez les hommes, l’écart d’espérance de vie à la naissance entre les 5 % les plus aisés et les 5 % les plus modestes atteint environ 13 ans. Enfants et familles monoparentales sont surreprésentés.",
    INSEE, saisie=vrai_faux("V Plus de 9 millions de personnes vivent sous le seuil de pauvreté | Moins d’un million de personnes vivent sous le seuil de pauvreté", "V L’écart d’espérance de vie atteint environ 13 ans chez les hommes | L’écart d’espérance de vie atteint environ 2 ans chez les hommes",
                            "F La pauvreté touche surtout les plus de 75 ans | La pauvreté touche surtout les jeunes et les enfants", "V Les familles monoparentales sont surexposées | Les familles monoparentales sont protégées")))
C(Carte("prc-pluripro", "59-05", "prises-en-charge", "Démarche pluriprofessionnelle", "multi", 2,
    "Acteurs à mobiliser autour d’un patient précaire ?",
    ["Médecin, assistant social, infirmier, associations"],
    ["Approche globale", "Coordination et ouverture des droits"],
    "Réseau",
    "La prise en charge associe soignants (médecin, infirmier, psychologue, pharmacien), travailleurs sociaux (assistant de service social), interprètes professionnels, associations et structures dédiées (PASS, EMPP, LHSS), avec ouverture des droits.",
    MSS, saisie=multiple("+Assistant de service social", "+Interprète professionnel", "+Équipe mobile psychiatrie-précarité", "+Associations", "Huissier de justice", "Agent immobilier")))
C(Carte("prc-reperage", "59-06", "scores", "Score EPICES", "recall", 3,
    "Score de repérage individuel de la précarité en 11 questions ?",
    ["EPICES", "Score EPICES"],
    ["Seuil 30", "Questions sur les loisirs, la famille, le logement"],
    "11 questions",
    "Le score EPICES (11 questions, 0 à 100) repère la précarité au-delà de 30. Il explore la vie sociale, les loisirs, le soutien de l’entourage, la mutuelle et les difficultés financières, au-delà du seul revenu.",
    EPICES, precisions=[P("Seuil du score EPICES définissant la précarité ?", ["30", "30,17"])]))
C(Carte("prc-reperage2", "59-06", "signes", "Repérage de la précarité en consultation", "multi", 2,
    "Éléments à rechercher pour repérer une précarité ?",
    ["Logement, ressources, couverture sociale, isolement"],
    ["Questions systématiques", "Couverture"],
    "Repérage",
    "Le repérage est systématique : logement, ressources, emploi, couverture maladie et complémentaire, isolement, renoncement aux soins, difficultés de langue ou de lecture.",
    EPICES, saisie=multiple("+Conditions de logement", "+Existence d’une complémentaire santé", "+Isolement social", "+Renoncement aux soins", "Groupe sanguin", "Couleur des yeux")))
C(Carte("prc-obligation", "59-07", "sante-publique", "Obligation de soins et secret", "truefalse", 2,
    "Vrai ou faux : devoirs du médecin envers une personne précaire",
    ["Soigner sans discrimination"],
    ["Code de déontologie", "Refus de soins C2S et AME interdit"],
    "Sans discrimination",
    "Le médecin doit soigner toute personne quelle que soit sa situation (article R.4127-7). Refuser un patient bénéficiaire de la C2S ou de l’AME est une discrimination sanctionnable ; recours possibles auprès de l’Ordre, de la CPAM et du Défenseur des droits. Le secret s’applique pleinement ; le partage avec les travailleurs sociaux exige l’information et l’accord du patient.",
    CNOM, saisie=vrai_faux("V Refuser un patient bénéficiaire de l’AME est illégal | Refuser un patient bénéficiaire de l’AME est autorisé", "V Le secret professionnel s’applique comme pour tout patient | Le secret professionnel est levé pour les personnes précaires",
                           "F Le médecin peut transmettre à l’assistant social sans accord | Le médecin doit obtenir l’accord du patient avant de transmettre à l’assistant social", "F Le dépassement d’honoraires est permis pour la C2S | Le dépassement d’honoraires est interdit pour la C2S")))
C(Carte("prc-iss", "59-08", "sante-publique", "Inégalités sociales de santé", "multi", 3,
    "Caractéristiques des inégalités sociales de santé ?",
    ["Gradient social, évitables, injustes"],
    ["Continuum", "Pas seulement les plus pauvres"],
    "Forme",
    "Les inégalités sociales de santé sont des différences systématiques, évitables et injustes d’état de santé entre groupes sociaux. Elles suivent un gradient : la santé se dégrade à chaque échelon de la hiérarchie sociale, pas seulement chez les plus pauvres.",
    SPF, saisie=multiple("+Elles suivent un gradient social", "+Elles sont évitables", "+Elles concernent toute la hiérarchie sociale",
                         "Elles ne concernent que les plus pauvres", "Elles sont surtout génétiques")))
C(Carte("prc-iss-meca", "59-08", "mecanismes", "Mécanismes des inégalités sociales de santé", "multi", 4,
    "Mécanismes produisant les inégalités sociales de santé ?",
    ["Stratification, exposition, vulnérabilité, conséquences différentielles"],
    ["Modèle de Diderichsen", "Déterminants sociaux"],
    "Quatre mécanismes",
    "Quatre mécanismes : stratification sociale (position), exposition différentielle aux facteurs de risque, vulnérabilité différentielle à exposition égale, conséquences sociales différentielles de la maladie.",
    SPF, saisie=multiple("+Stratification sociale", "+Exposition différentielle", "+Vulnérabilité différentielle", "+Conséquences différentielles", "Sélection génétique", "Hasard pur")))
C(Carte("prc-reciproque", "59-09", "sante-publique", "Précarité et santé", "single", 2,
    "Relation entre état de santé et précarité ?",
    ["Réciproque"],
    ["Aggravation mutuelle", "Maladie entraînant perte d’emploi"],
    "Cercle vicieux",
    "La relation est réciproque : la précarité dégrade la santé (exposition, retard aux soins), et la maladie précarise (perte d’emploi, de revenus, isolement).",
    SPF, saisie=unique("+Réciproque : chacune aggrave l’autre", "La précarité cause la maladie, pas l’inverse", "La maladie cause la précarité, pas l’inverse", "Pas de lien démontré")))
C(Carte("prc-pass", "59-10", "prises-en-charge", "Dispositifs de soins dédiés", "match", 2,
    "Associe chaque dispositif à sa mission",
    ["PASS : accès aux soins à l’hôpital"],
    ["Sans droits ouverts", "Hébergement médicalisé"],
    "Structures",
    "PASS : consultations et soins hospitaliers sans droits ouverts avec accompagnement social. LHSS : hébergement temporaire pour soins de personnes sans domicile. EMPP : équipes allant vers les personnes précaires en souffrance psychique. ACT : appartements de coordination thérapeutique pour maladies chroniques.",
    MSS, saisie=appariement(("PASS", "Soins hospitaliers sans droits ouverts"), ("LHSS", "Hébergement pour soins de personnes sans domicile"),
                            ("EMPP", "Aller vers la souffrance psychique"), ("ACT", "Logement et coordination en maladie chronique"))))
C(Carte("prc-couv", "59-11", "prises-en-charge", "Couverture maladie", "match", 2,
    "Associe chaque situation à la couverture adaptée",
    ["Étranger en situation irrégulière : AME"],
    ["PUMa, C2S, AME", "Ouverture des droits par l’assistant social"],
    "Droits",
    "PUMa : assurance maladie de base de toute personne résidant régulièrement en France. C2S : complémentaire gratuite ou à faible coût sous conditions de ressources. AME : étrangers en situation irrégulière résidant depuis plus de 3 mois. Soins urgents et vitaux : sans droit à l’AME.",
    AMELI, saisie=appariement(("Résidence régulière, pas de couverture de base", "PUMa"), ("Faibles ressources, sans mutuelle", "C2S"),
                              ("Situation irrégulière depuis plus de 3 mois", "AME"), ("Situation irrégulière récente, urgence vitale", "Soins urgents et vitaux")),
    precisions=[P("Durée de résidence minimale pour l’AME ?", ["3 mois", "Trois mois"])]))
C(Carte("prc-aides", "59-12", "prises-en-charge", "Aides financières", "match", 3,
    "Associe chaque aide à son public",
    ["RSA : ressources minimales"],
    ["Revenu minimal", "CAF et MDPH"],
    "Minima sociaux",
    "RSA : revenu minimum des plus de 25 ans (ou jeunes parents). AAH : adultes handicapés (via la MDPH). ASPA : minimum vieillesse. APL : aide au logement. Prime d’activité : travailleurs aux revenus modestes.",
    AMELI, saisie=appariement(("Adulte handicapé", "AAH"), ("Plus de 25 ans sans ressources", "RSA"), ("Personne âgée à faible retraite", "ASPA"), ("Loyer", "APL"))))
C(Carte("prc-gratuit", "59-13", "prises-en-charge", "Consultations gratuites", "multi", 3,
    "Structures offrant des consultations ou dépistages gratuits ?",
    ["PASS, CeGIDD, CLAT, PMI, centres de vaccination"],
    ["Sans avance de frais", "Associations : Médecins du Monde"],
    "Gratuité",
    "Sans avance de frais : PASS, CeGIDD (IST, VIH), CLAT (tuberculose), PMI, centres de vaccination, centres de santé, CMP, centres associatifs (Médecins du Monde), centres d’examens de santé de l’Assurance maladie.",
    MSS, saisie=multiple("+CeGIDD", "+CLAT", "+PMI", "+PASS", "Clinique privée en secteur 2", "Cabinet d’esthétique")))
C(Carte("prc-patho", "59-14", "maladies", "Pathologies fréquentes en situation de précarité", "multi", 2,
    "Domaines de pathologies surreprésentés chez les personnes précaires ?",
    ["Infections, psychiatrie et addictions, dermatologie, dentaire"],
    ["Infections transmissibles", "Maladies chroniques déséquilibrées"],
    "Cinq domaines",
    "Sont surreprésentés : maladies infectieuses (tuberculose, VIH, hépatites, gale), troubles psychiatriques et addictions, pathologies dermatologiques, bucco-dentaires, maladies chroniques cardiovasculaires et métaboliques mal suivies.",
    SPF, saisie=multiple("+Tuberculose", "+Troubles psychiatriques et addictions", "+Caries et pathologies dentaires", "+Gale et pédiculose", "Sclérose en plaques", "Maladie de Parkinson")))
C(Carte("prc-cumul", "59-15", "sante-publique", "Cumul des risques", "multi", 2,
    "Facteurs de risque cumulés plus fréquents chez les précaires ?",
    ["Tabac, alcool, obésité, moindre dépistage"],
    ["Cumul individuel", "Prévention moins accessible"],
    "Cumul",
    "Les personnes précaires cumulent tabagisme, consommation d’alcool, obésité, sédentarité, alimentation déséquilibrée, moindre couverture vaccinale et moindre participation aux dépistages.",
    SPF, saisie=multiple("+Tabagisme", "+Obésité", "+Moindre participation aux dépistages", "+Couverture vaccinale insuffisante", "Activité physique plus élevée", "Meilleure couverture vaccinale")))
C(Carte("prc-renonce", "59-16", "sante-publique", "Renoncement aux soins", "truefalse", 2,
    "Vrai ou faux sur le recours aux soins des personnes précaires",
    ["Retard et renoncement fréquents"],
    ["Soins dentaires et optiques d’abord", "Non-recours aux droits"],
    "Retard",
    "Les personnes précaires consultent plus tard, à un stade plus grave, renoncent plus aux soins (dentaires, optiques, spécialistes) et aux dépistages, ont des soins discontinus et un non-recours fréquent aux droits.",
    SPF, saisie=vrai_faux("V Le diagnostic est souvent plus tardif | Le diagnostic est souvent plus précoce", "V Les soins dentaires sont les plus souvent renoncés | Les soins dentaires sont rarement renoncés",
                          "F Le non-recours aux droits est rare | Le non-recours aux droits est fréquent", "V La continuité des soins est souvent rompue | La continuité des soins est mieux assurée")))

LOT.combos += [
    ("Droits et dispositifs", ["prc-couv", "prc-aides", "prc-pass", "prc-gratuit"]),
    ("Définitions", ["prc-def", "prc-distinct", "prc-seuil", "prc-iss"]),
]

# --- variantes 2026-12 ---
C(Carte("prc-v-pluripro", "059-05", "sante-publique", "Démarche pluriprofessionnelle", "truefalse", 5,
    "Prise en charge d’une personne précaire : vrai ou faux ?",
    ["Coordination médico-sociale indispensable"],
    ["Assistante sociale", "Associations", "Réseau"],
    "Ensemble",
    "La prise en charge d’une personne en situation de précarité associe soignants (médecin, infirmier, pharmacien), travailleurs sociaux (assistant de service social), interprètes professionnels si besoin, associations, structures d’hébergement et de domiciliation. L’ouverture des droits est une priorité du soin.",
    MSS, saisie=vrai_faux("V L’ouverture des droits fait partie du soin | L’ouverture des droits relève du patient seul",
                          "V Un interprète professionnel est préféré à un proche | Un enfant du patient est l’interprète idéal",
                          "F Le médecin gère seul les aspects sociaux | Le médecin travaille avec les travailleurs sociaux")))
C(Carte("prc-v-obligation", "059-07", "methodologie", "Obligations du médecin", "multi", 5,
    "Devoirs du médecin face à une personne précaire ?",
    ["Soigner sans discrimination, secret, information"],
    ["Déontologie", "Refus", "Confidentialité"],
    "Code de déontologie",
    "Le code de déontologie impose de soigner avec la même conscience toute personne quelles que soient sa situation sociale, sa couverture (CMU, AME) ou son origine ; le refus de soins discriminatoire est illégal. Le secret professionnel s’applique pleinement, y compris vis-à-vis des forces de l’ordre et des administrations, hors dérogations légales.",
    CNOM, saisie=multiple("+Soigner quelle que soit la couverture", "+Respecter le secret professionnel", "+Informer de façon adaptée", "Refuser un patient sous AME", "Signaler une situation irrégulière à la police")))
C(Carte("prc-v-dispositifs", "059-10", "sante-publique", "Dispositifs pour personnes précaires", "single", 5,
    "Personne sans abri, malade, ne nécessitant pas d’hospitalisation mais des soins. Structure ?",
    ["LHSS"],
    ["Hébergement", "Convalescence", "Lits"],
    "Soins et toit",
    "Les lits halte soins santé (LHSS) accueillent temporairement des personnes sans domicile dont l’état de santé nécessite des soins sans hospitalisation. Les PASS assurent l’accès aux soins à l’hôpital, les EMPP vont vers les personnes précaires souffrant de troubles psychiques, les LAM accueillent les malades chroniques sans domicile.",
    MSS, saisie=unique("+LHSS", "PASS", "EMPP", "CeGIDD")))
C(Carte("prc-v-couverture", "059-11", "sante-publique", "Couverture maladie", "truefalse", 6,
    "Couverture maladie des personnes précaires : vrai ou faux ?",
    ["PUMa, C2S, AME selon la situation"],
    ["Résidence", "Ressources", "Régularité"],
    "Droits",
    "PUMa : prise en charge de base pour toute personne qui travaille ou réside en France de façon stable et régulière. C2S (complémentaire santé solidaire) : gratuite ou avec participation selon les ressources. AME : étrangers en situation irrégulière résidant en France depuis plus de 3 mois, sous conditions de ressources. Soins urgents : dispositif pour les personnes sans droits.",
    AMELI, saisie=vrai_faux("V L’AME concerne les étrangers en situation irrégulière | L’AME concerne les salariés français",
                            "V La C2S peut être gratuite | La C2S est payante pour tous",
                            "F L’AME est ouverte dès l’arrivée en France | L’AME demande 3 mois de résidence")))
C(Carte("prc-v-aides", "059-12", "sante-publique", "Aides financières", "match", 6,
    "Associe chaque aide financière à son public.",
    ["RSA : sans ressources ; AAH : handicap ; ASPA : âgés"],
    ["CAF", "Minimum", "Allocation"],
    "Minima sociaux",
    "Revenu de solidarité active (RSA) : personnes de 25 ans et plus (ou jeunes parents) aux ressources faibles. Allocation aux adultes handicapés (AAH) : taux d’incapacité ≥ 80 % (ou 50-79 % avec restriction d’accès à l’emploi). Allocation de solidarité aux personnes âgées (ASPA) : 65 ans et plus aux ressources faibles. Aides au logement (APL).",
    MSS, saisie=appariement(("RSA", "Ressources faibles dès 25 ans"), ("AAH", "Adulte handicapé"), ("ASPA", "Personne âgée aux faibles ressources"), ("APL", "Logement"))))
C(Carte("prc-v-gratuit", "059-13", "sante-publique", "Consultations gratuites", "match", 5,
    "Associe chaque structure à son offre gratuite.",
    ["CeGIDD : IST ; CLAT : tuberculose ; PMI : enfants"],
    ["Prévention", "Gratuité", "Public cible"],
    "Offre gratuite",
    "Structures gratuites : CeGIDD (dépistage et traitement des IST, VIH, hépatites), CLAT (lutte antituberculeuse), PMI (femmes enceintes et enfants de moins de 6 ans), centres de vaccination, PASS (accès aux soins à l’hôpital), centres de santé associatifs, centres d’examens de santé de l’Assurance maladie.",
    MSS, saisie=appariement(("CeGIDD", "Dépistage des IST"), ("CLAT", "Tuberculose"), ("PMI", "Suivi des enfants et grossesses"), ("PASS", "Soins à l’hôpital sans droits ouverts"))))
C(Carte("prc-v-cumul", "059-15", "sante-publique", "Cumul des risques", "truefalse", 5,
    "Risques des personnes précaires : vrai ou faux ?",
    ["Facteurs de risque cumulés, espérance de vie réduite"],
    ["Tabac", "Gradient", "Score EPICES"],
    "Inégalités",
    "Les personnes précaires cumulent les facteurs de risque (tabac, alcool, obésité, sédentarité, alimentation déséquilibrée, expositions professionnelles, logement insalubre) et se font moins dépister. Il existe un gradient social de santé : l’espérance de vie des hommes les plus aisés dépasse d’environ 13 ans celle des plus modestes. Le score EPICES mesure la précarité.",
    SPF, saisie=vrai_faux("V Le score EPICES mesure la précarité | Le score EPICES mesure la dépendance",
                          "V Il existe un gradient social de santé | Les écarts de santé se limitent aux plus pauvres",
                          "F Les précaires se font plus dépister | Les précaires se font moins dépister")))
C(Carte("prc-v-renonce", "059-16", "sante-publique", "Renoncement aux soins", "multi", 5,
    "Raisons du renoncement aux soins des personnes précaires ?",
    ["Coût, complexité administrative, priorités vitales"],
    ["Survie", "Administration", "Distance"],
    "Obstacles",
    "Le renoncement et le retard aux soins tiennent au coût (avance de frais, restes à charge, dentaire et optique), à la complexité des démarches, à la méconnaissance des droits, aux priorités de survie (logement, nourriture), à la barrière de la langue, à la peur de la stigmatisation ou des refus de soins. Ils entraînent des consultations tardives, aux urgences, à un stade avancé.",
    SPF, saisie=multiple("+Avance de frais", "+Démarches complexes", "+Peur d’un refus de soins", "Excès de consultations préventives", "Accès facile au dentiste")))
C(Carte("prc-v-patho", "059-14", "maladies", "Pathologies fréquentes en précarité", "truefalse", 6,
    "Pathologies des personnes précaires : vrai ou faux ?",
    ["Infections, psychiatrie, addictions, peau, dents"],
    ["Tuberculose", "Gale", "Caries"],
    "Cinq domaines",
    "Pathologies surreprésentées : infectieuses (tuberculose, VIH, hépatites, gale, pédiculose), psychiatriques et addictions, dermatologiques (plaies, ulcères, infections cutanées), bucco-dentaires, et chroniques mal suivies (diabète, HTA, BPCO), sans oublier les traumatismes et les pathologies du pied.",
    SPF, saisie=vrai_faux("V La tuberculose est surreprésentée | La tuberculose est sous-représentée",
                          "V L’état bucco-dentaire est souvent dégradé | L’état bucco-dentaire est meilleur qu’en population générale",
                          "F Les maladies chroniques y sont mieux suivies | Les maladies chroniques y sont moins bien suivies")))
C(Carte("prc-w-pluripro", "059-05", "sante-publique", "Démarche pluriprofessionnelle", "single", 5,
    "Patient précaire hospitalisé sans droits ouverts : professionnel à solliciter en premier ?",
    ["Assistant de service social"],
    ["Droits", "Dossier", "Hôpital"],
    "Accès aux droits",
    "L’assistant de service social ouvre les droits (PUMa, C2S, AME), oriente vers les dispositifs (PASS, LHSS, hébergement) et coordonne avec les associations. La démarche est pluriprofessionnelle et coordonnée.",
    MSS, saisie=unique("+Assistant de service social", "Pharmacien hospitalier", "Diététicien", "Médecin du travail de l’établissement de soins")))
C(Carte("prc-w-obligation", "059-07", "sante-publique", "Obligations du médecin", "single", 6,
    "Médecin refusant de recevoir un patient bénéficiaire de l’AME : qualification ?",
    ["Refus de soins discriminatoire"],
    ["Déontologie", "Sanction", "Égalité"],
    "Faute",
    "Le refus de soins à un bénéficiaire de l’AME ou de la C2S en raison de sa couverture est discriminatoire et sanctionnable (code de la santé publique, code de déontologie). Le secret professionnel s’applique pleinement.",
    CNOM, saisie=unique("+Refus de soins discriminatoire", "Droit de retrait légitime", "Clause de conscience", "Exercice normal de la profession")))
C(Carte("prc-w-lhss", "059-10", "sante-publique", "Parcours de soins spécifiques", "match", 6,
    "Associe chaque dispositif à sa mission.",
    ["PASS : soins à l’hôpital ; EMPP : psychiatrie de rue ; LAM : soins lourds"],
    ["Sigles", "Rue", "Équipe mobile"],
    "Dispositifs dédiés",
    "PASS : accès aux soins hospitaliers et aux droits. LHSS : soins et hébergement temporaires pour personnes sans abri malades. LAM : lits d’accueil médicalisés pour pathologies lourdes chroniques. EMPP : équipes mobiles psychiatrie-précarité.",
    MSS, saisie=appariement(("PASS", "Accès aux soins hospitaliers"), ("EMPP", "Psychiatrie auprès des personnes à la rue"), ("LAM", "Hébergement médicalisé au long cours"))))
C(Carte("prc-w-couv-ame", "059-11", "sante-publique", "Couverture médicale", "single", 6,
    "Étranger en situation irrégulière depuis 4 mois en France : couverture maladie ?",
    ["Aide médicale de l’État"],
    ["Séjour", "Trois mois", "Irrégulier"],
    "Plus de 3 mois de présence",
    "L’AME couvre les étrangers en situation irrégulière résidant en France depuis plus de 3 mois, sous conditions de ressources. Avant 3 mois : dispositif des soins urgents et vitaux. La PUMa couvre les résidents réguliers.",
    AMELI, saisie=unique("+Aide médicale de l’État", "Protection universelle maladie", "Complémentaire santé solidaire", "Couverture par l’employeur")))
C(Carte("prc-w-aides-aah", "059-12", "sante-publique", "Aides financières", "single", 6,
    "Adulte handicapé avec taux d’incapacité d’au moins 80 % : allocation ?",
    ["AAH"],
    ["MDPH", "Handicap", "Ressources"],
    "Allocation adulte",
    "L’allocation aux adultes handicapés (AAH) est attribuée par la CDAPH (MDPH) si le taux d’incapacité est ≥ 80 % (ou 50-79 % avec restriction d’accès à l’emploi). RSA : revenu minimum ; ASPA : personnes âgées.",
    MSS, saisie=unique("+AAH", "ASPA", "RSA", "APA")))
C(Carte("prc-w-gratuit-cegidd", "059-13", "sante-publique", "Consultations gratuites", "single", 5,
    "Dépistage gratuit et anonyme du VIH et des IST : structure ?",
    ["CeGIDD"],
    ["Anonyme", "IST", "Dépistage"],
    "Centre dédié",
    "Les CeGIDD proposent gratuitement dépistage, diagnostic et traitement du VIH, des hépatites et des IST, éventuellement de façon anonyme. CLAT : tuberculose ; PMI : enfants et femmes enceintes ; PASS : soins hospitaliers.",
    MSS, saisie=unique("+CeGIDD", "CLAT", "PMI", "Centre médico-psychologique de secteur")))
C(Carte("prc-w-cumul", "059-15", "sante-publique", "Cumul des risques", "single", 6,
    "Personnes en grande précarité : facteur de risque le plus surreprésenté ?",
    ["Tabagisme"],
    ["Addictions", "Cigarette", "Prévalence"],
    "Comportement",
    "Les personnes précaires cumulent les facteurs de risque : tabagisme (prévalence très élevée), alcool, sédentarité, alimentation déséquilibrée, obésité, moindre recours au dépistage et à la vaccination.",
    SPF, saisie=unique("+Tabagisme", "Excès d’activité physique", "Alimentation trop riche en fibres", "Surconsommation de fruits")))
C(Carte("prc-w-renonce", "059-16", "sante-publique", "Renoncement aux soins", "single", 6,
    "Soins les plus souvent renoncés par les personnes précaires ?",
    ["Soins dentaires"],
    ["Dents", "Coût", "Optique"],
    "Reste à charge",
    "Les soins les plus fréquemment renoncés pour raison financière sont les soins dentaires et l’optique. Le renoncement s’explique par le coût, la complexité administrative, les priorités de survie et la méconnaissance des droits.",
    SPF, saisie=unique("+Soins dentaires", "Urgences vitales", "Vaccination des nourrissons", "Consultations de PMI")))
C(Carte("prc-w-patho", "059-14", "maladies", "Pathologies fréquentes en précarité", "single", 6,
    "Personne sans abri : pathologie infectieuse à dépister en priorité ?",
    ["Tuberculose"],
    ["Toux", "Radiographie", "Hébergement collectif"],
    "Infection respiratoire",
    "La tuberculose est surreprésentée chez les personnes sans abri et migrantes (promiscuité, dénutrition). Autres domaines : psychiatrie et addictions, dermatologie (gale, pédiculose), dentaire, infections (VIH, hépatites).",
    SPF, saisie=unique("+Tuberculose", "Paludisme autochtone", "Rage", "Légionellose")))
C(Carte("prc-w-def", "059-01", "sante-publique", "Définition de la précarité", "single", 6,
    "Définition de la précarité selon Wresinski : notion centrale ?",
    ["Absence de sécurités"],
    ["Emploi", "Famille", "Droits"],
    "Instabilité",
    "Selon Wresinski (1987), la précarité est l’absence d’une ou plusieurs sécurités (emploi, logement, ressources, liens) permettant d’assumer ses obligations et de jouir de ses droits ; elle peut conduire à la grande pauvreté si elle persiste et cumule.",
    CESE, saisie=unique("+Absence de sécurités", "Revenu inférieur au seuil", "Exclusion sociale définitive", "Absence de domicile")))
C(Carte("prc-w-risque", "059-03", "sante-publique", "Situations à risque de précarité", "truefalse", 6,
    "Situations à risque de précarité : vrai ou faux ?",
    ["Situation dynamique, réversible"],
    ["Rupture", "Chômage", "Famille"],
    "Trajectoire",
    "La précarité est dynamique : elle peut s’installer après une rupture (perte d’emploi, séparation, maladie, sortie de prison, migration) et être réversible. Familles monoparentales, jeunes, migrants et personnes âgées isolées sont exposés.",
    SPF, saisie=vrai_faux("V Une maladie peut faire basculer dans la précarité | Une maladie protège de la précarité",
                          "V Les familles monoparentales sont exposées | Les familles monoparentales sont protégées",
                          "V La précarité peut être réversible | La précarité est irréversible")))
C(Carte("prc-w-epices", "059-06", "scores", "Repérage de la précarité", "single", 6,
    "Score EPICES : seuil définissant une situation de précarité ?",
    ["30"],
    ["Score", "Onze questions", "Sur 100"],
    "Seuil validé",
    "Le score EPICES (11 questions, de 0 à 100) repère la précarité : un score ≥ 30 définit une situation de précarité. Il intègre logement, ressources, couverture, isolement, loisirs.",
    EPICES, saisie=unique("+30", "5", "60", "90")))
C(Carte("prc-w-distinct", "059-02", "sante-publique", "Précarité et pauvreté", "truefalse", 6,
    "Précarité, pauvreté, exclusion : vrai ou faux ?",
    ["La pauvreté se mesure par le revenu"],
    ["Monétaire", "Médian", "Liens"],
    "Notions distinctes",
    "Pauvreté monétaire : revenu < 60 % du revenu médian. Précarité : absence de sécurités, notion dynamique. Exclusion : rupture des liens sociaux. Marginalisation : mise à l’écart. Vulnérabilité : fragilité face aux risques.",
    INSEE, saisie=vrai_faux("V Le seuil de pauvreté est 60 % du revenu médian | Le seuil de pauvreté est 20 % du revenu médian",
                            "V L’exclusion désigne une rupture des liens sociaux | L’exclusion désigne un faible revenu",
                            "V La précarité est une notion dynamique | La précarité est une notion figée")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("prc-z-gr1", "059-13", "sante-publique", "Consultations gratuites", "truefalse", 5,
    "Recours aux soins gratuits : vrai ou faux ?",
    ["Vrai"],
    ["Avance", "Anonymat", "Associations"],
    "Accès aux soins",
    "Des consultations sans avance de frais existent : PASS hospitalières, CeGIDD (dépistage parfois anonyme), CLAT, PMI, centres de vaccination, centres d’examens de santé de l’Assurance maladie, centres de santé associatifs (Médecins du Monde).",
    AMELI, saisie=vrai_faux("V Le CeGIDD peut dépister de façon anonyme | Le CeGIDD exige une carte Vitale",
                            "V Les centres d’examens de santé de l’Assurance maladie proposent des bilans gratuits | Les bilans des centres d’examens de santé sont payants",
                            "V Des associations proposent des consultations gratuites | Les associations ne peuvent pas soigner")))
C(Carte("prc-z-gr2", "059-13", "sante-publique", "PASS", "single", 4,
    "Patient sans couverture sociale ayant besoin de soins à l’hôpital : dispositif ?",
    ["PASS"],
    ["Hôpital", "Précarité", "Permanence"],
    "Dispositif",
    "La permanence d’accès aux soins de santé (PASS) hospitalière accueille les personnes sans couverture sociale ou en précarité, sans avance de frais, et les accompagne dans l’ouverture de leurs droits.",
    CESE, saisie=unique("+PASS", "CLAT", "CeGIDD", "MDPH")))
C(Carte("prc-z-gr3", "059-13", "sante-publique", "Centres d’examens de santé", "single", 5,
    "Bilan de santé gratuit proposé aux assurés précaires par l’Assurance maladie : structure ?",
    ["Centre d’examens de santé"],
    ["Bilan", "Assurance maladie", "Prévention"],
    "Prévention",
    "Les centres d’examens de santé de l’Assurance maladie proposent un examen de prévention en santé gratuit, en priorité aux personnes éloignées du système de soins (score EPICES).",
    AMELI, saisie=unique("+Centre d’examens de santé", "Centre de rééducation fonctionnelle", "Service de médecine du travail", "Cabinet de radiologie libérale")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("prc-q-rep1", "059-06", "scores", "EPICES : contenu", "truefalse", 5,
    "Score EPICES : vrai ou faux ?",
    ["Score de précarité individuel"],
    ["Questionnaire", "Cotation"],
    "EPICES",
    "Le score EPICES comporte 11 questions, est coté de 0 à 100 et définit une précarité au-delà de 30 ; il explore notamment le soutien de l’entourage, les loisirs et les difficultés financières.",
    EPICES, saisie=vrai_faux("V Il comporte 11 questions | Il comporte 25 questions",
                             "V Il est coté de 0 à 100 | Il est coté de 0 à 10",
                             "F Il n’explore pas l’entourage | Il explore le soutien de l’entourage")))
C(Carte("prc-q-rep2", "059-06", "signes", "Renoncement aux soins", "single", 4,
    "Patient précaire : signe d’alerte fréquent à repérer en consultation ?",
    ["Renoncement aux soins"],
    ["Retard", "Coût", "Accès"],
    "Repérage",
    "Repérer la précarité : logement, ressources, couverture sociale, isolement, renoncement aux soins pour raisons financières ; outil : score EPICES.",
    SPF, saisie=unique("+Renoncement aux soins", "Surconsommation d’examens", "Hypertension blouse blanche", "Retard vaccinal du nourrisson")))
C(Carte("prc-q-plu1", "059-05", "methodologie", "PASS", "single", 4,
    "Structure hospitalière d’accès aux soins pour les personnes sans couverture ?",
    ["PASS"],
    ["Permanence", "Hôpital", "Sans droits"],
    "Dispositif",
    "Les permanences d’accès aux soins de santé (PASS) offrent à l’hôpital un accès aux soins et un accompagnement social aux personnes sans couverture maladie ; la prise en charge associe soignants, assistants sociaux, associations et structures d’hébergement.",
    MSS, saisie=unique("+PASS", "CMP", "SAMU social", "MDPH")))
C(Carte("prc-q-plu2", "059-05", "methodologie", "Hébergement d’urgence", "single", 4,
    "Patient sans abri : numéro d’urgence pour l’hébergement ?",
    ["115"],
    ["Hébergement", "Nuit", "Urgence sociale"],
    "Numéro",
    "Le 115 (SAMU social) oriente les personnes sans abri vers l’hébergement d’urgence ; il s’intègre à la prise en charge pluriprofessionnelle des personnes précaires.",
    MSS, saisie=unique("+115", "119", "3114", "15")))
C(Carte("prc-q-cou1", "059-11", "methodologie", "C2S", "single", 4,
    "Complémentaire santé gratuite sous conditions de ressources ?",
    ["C2S"],
    ["Complémentaire", "Ressources", "Ticket modérateur"],
    "Couverture",
    "La PUMa assure la prise en charge de base de toute personne qui travaille ou réside de façon stable et régulière en France ; la complémentaire santé solidaire (C2S) est gratuite ou à faible coût sous conditions de ressources ; l’AME couvre les étrangers en situation irrégulière depuis plus de 3 mois.",
    AMELI, saisie=unique("+C2S", "AME", "PUMa", "ALD")))
C(Carte("prc-q-cou2", "059-11", "seuils", "AME : délai", "single", 5,
    "AME : durée de résidence irrégulière minimale en France ?",
    ["3 mois"],
    ["Ancienneté", "Étranger", "Condition"],
    "Délai",
    "L’aide médicale de l’État est accordée aux étrangers en situation irrégulière résidant en France depuis plus de 3 mois, sous conditions de ressources ; avant ce délai, recours aux soins urgents.",
    AMELI, saisie=unique("+3 mois", "1 mois", "1 an", "5 ans")))
C(Carte("prc-q-aid1", "059-12", "methodologie", "RSA : âge", "single", 4,
    "Revenu de solidarité active : âge minimal habituel ?",
    ["25 ans"],
    ["Revenu minimum", "Majorité", "Condition"],
    "Âge",
    "Le RSA est le revenu minimum des plus de 25 ans (ou plus jeunes avec enfant à charge) ; AAH : handicap ; ASPA : allocation de solidarité aux personnes âgées.",
    MSS, saisie=unique("+25 ans", "18 ans", "21 ans", "30 ans")))
C(Carte("prc-q-aid2", "059-12", "seuils", "AAH : taux", "single", 5,
    "AAH avec restriction d’accès à l’emploi : taux d’incapacité requis ?",
    ["50 à 79 %"],
    ["MDPH", "Handicap", "Emploi"],
    "Seuil",
    "L’AAH est accordée pour un taux d’incapacité d’au moins 80 %, ou de 50 à 79 % avec restriction substantielle et durable d’accès à l’emploi.",
    MSS, saisie=unique("+50 à 79 %", "20 à 49 %", "10 à 19 %", "Au moins 90 %")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("prc-j-pass1", "059-10", "methodologie", "EMPP", "single", 5,
    "Personne sans abri avec troubles psychiques, hors de tout soin : dispositif ?",
    ["Équipe mobile psychiatrie-précarité"],
    ["Rue", "Aller-vers", "Santé mentale"],
    "Dispositif",
    "PASS : accès aux soins à l’hôpital ; LHSS : accueil temporaire des personnes sans domicile dont l’état de santé nécessite des soins sans hospitalisation ; LAM : lits d’accueil médicalisés pour pathologies lourdes chroniques ; EMPP : psychiatrie de rue ; ACT : appartements de coordination thérapeutique.",
    MSS, saisie=unique("+Équipe mobile psychiatrie-précarité", "Centre médico-psychologique", "Hôpital de jour", "Maison départementale des personnes handicapées")))
C(Carte("prc-j-pass2", "059-10", "methodologie", "LAM", "single", 5,
    "Sans-abri atteint d’une pathologie chronique lourde : structure d’hébergement médicalisé ?",
    ["Lits d’accueil médicalisés"],
    ["Long terme", "Grave", "Hébergement"],
    "Dispositif",
    "Les lits d’accueil médicalisés (LAM) accueillent les personnes sans domicile atteintes de pathologies lourdes et chroniques.",
    MSS, saisie=unique("+Lits d’accueil médicalisés", "PASS", "SAMU social", "Centre communal d’action sociale")))
C(Carte("prc-j-obl1", "059-07", "methodologie", "Secret et social", "truefalse", 5,
    "Personne précaire, secret professionnel : vrai ou faux ?",
    ["Secret maintenu"],
    ["Partage", "Consentement"],
    "Règle",
    "Le code de déontologie impose de soigner avec la même conscience toute personne quelles que soient sa situation sociale et sa couverture ; le secret s’applique pleinement ; le partage avec les travailleurs sociaux exige l’information et l’accord du patient.",
    CNOM, saisie=vrai_faux("V Le partage avec l’assistant social exige l’accord du patient | Le partage avec l’assistant social se fait sans information",
                           "V Le refus de soins pour bénéficiaire de l’AME est discriminatoire | Le refus de soins pour bénéficiaire de l’AME est autorisé",
                           "F Le secret est allégé pour les personnes sans domicile | Le secret s’applique pleinement aux personnes sans domicile")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("prc-f-cum1", "059-15", "seuils", "Inégalités : espérance de vie", "single", 6,
    "Écart d’espérance de vie entre hommes les plus aisés et les plus modestes en France ?",
    ["Environ 13 ans"],
    ["Revenus", "Gradient"],
    "Inégalités",
    "Les personnes précaires cumulent les facteurs de risque (tabac à prévalence très élevée, alcool, alimentation déséquilibrée, obésité, moindre recours au dépistage et aux soins) ; l’espérance de vie des hommes les plus aisés dépasse d’environ 13 ans celle des plus modestes (INSEE).",
    INSEE, saisie=unique("+Environ 13 ans", "Environ 2 ans", "Environ 25 ans", "Environ 6 mois")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("prc-d-grad1", "059-08", "sante-publique", "Gradient social", "single", 4,
    "Gradient social de santé : qui est concerné ?",
    ["Toute l’échelle sociale"],
    ["Pente", "Position"],
    "Continu",
    "Inégalités sociales de santé : différences systématiques, évitables et injustes d’état de santé entre groupes sociaux. Elles suivent un gradient : la santé s’améliore à chaque échelon de la hiérarchie sociale, pas seulement chez les plus pauvres (écart d’espérance de vie ≈ 13 ans entre les 5 % d’hommes les plus aisés et les plus modestes). Quatre mécanismes : stratification sociale (position), exposition, vulnérabilité, conséquences différentielles.",
    CESE, saisie=unique("+Toute l’échelle sociale", "Les plus pauvres", "Les personnes sans domicile", "Les zones rurales isolées")))
C(Carte("prc-d-grad2", "059-08", "sante-publique", "Écart d’espérance de vie", "single", 5,
    "Écart d’espérance de vie entre hommes les plus aisés et les plus modestes ?",
    ["≈ 13 ans"],
    ["INSEE", "Revenus"],
    "Écart",
    "INSEE : environ 13 ans d’écart d’espérance de vie à la naissance entre les 5 % d’hommes les plus aisés et les 5 % les plus modestes (≈ 8 ans chez les femmes).",
    CESE, saisie=unique("+≈ 13 ans", "≈ 2 ans", "≈ 6 mois", "≈ 30 ans")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("prc-n-def1", "059-01", "sante-publique", "Définition de la précarité", "single", 4,
    "Précarité : auteur de la définition de 1987 ?",
    ["Joseph Wresinski"],
    ["Conseil économique", "Sécurités"],
    "Auteur",
    "Wresinski (1987) : la précarité est l’absence d’une ou plusieurs sécurités, notamment celle de l’emploi, permettant aux personnes d’assumer leurs obligations et de jouir de leurs droits fondamentaux ; quand elle devient persistante et touche plusieurs domaines, elle compromet les chances de s’en sortir (grande pauvreté).",
    CESE, saisie=unique("+Joseph Wresinski", "Pierre Bourdieu", "Michael Marmot", "Émile Durkheim")))
C(Carte("prc-n-def2", "059-01", "sante-publique", "Précarité persistante", "single", 5,
    "Précarité durable dans plusieurs domaines : conséquence ?",
    ["Grande pauvreté"],
    ["Cumul", "Durée"],
    "Évolution",
    "Quand la précarité devient persistante et touche plusieurs domaines de l’existence, elle conduit à la grande pauvreté et compromet les chances de s’en sortir.",
    CESE, saisie=unique("+Grande pauvreté", "Précarité transitoire", "Retour à l’emploi", "Exclusion du droit")))
C(Carte("prc-n-rec1", "059-09", "sante-publique", "Santé et précarité", "truefalse", 4,
    "Santé et précarité : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Réciproque", "Renoncement"],
    "Relations",
    "Santé et précarité entretiennent des relations réciproques : la précarité dégrade la santé (exposition aux risques, retard aux soins, renoncement, isolement) et la maladie précarise (perte d’emploi, de revenus, de logement).",
    SPF, saisie=vrai_faux("V La maladie peut précariser | La maladie protège de la précarité", "V La précarité retarde le recours aux soins | La précarité accélère le recours aux soins", "V La précarité favorise l’isolement | La précarité renforce les liens sociaux", "V La relation est réciproque | La relation va de la santé vers la précarité, pas l’inverse")))
C(Carte("prc-n-rec2", "059-09", "sante-publique", "Maladie qui précarise", "single", 5,
    "Mécanisme par lequel la maladie précarise ?",
    ["Perte d’emploi"],
    ["Revenus", "Arrêt"],
    "Mécanisme",
    "La maladie précarise par la perte d’emploi et de revenus, les frais restant à charge et l’isolement.",
    EPICES, saisie=unique("+Perte d’emploi", "Hausse des revenus", "Meilleure couverture sociale", "Gain de temps libre")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("prc-r-ren1", "059-16", "sante-publique", "Renoncement aux soins", "multiple", 4,
    "Précarité : causes de renoncement aux soins ?",
    ["Restes à charge", "Barrière de la langue", "Complexité administrative", "Méconnaissance des droits"],
    ["Retard", "Optique"],
    "Renoncement",
    "Les personnes précaires consultent plus tard, à un stade plus grave ; renoncement surtout dentaire et optique, lié aux restes à charge, à la barrière de la langue, à la complexité administrative et à la méconnaissance des droits ; discontinuité des soins.",
    MSS, saisie=multiple("+Restes à charge", "+Barrière de la langue", "+Complexité administrative", "+Méconnaissance des droits", "Excès de rendez-vous", "Soins trop proches")))
C(Carte("prc-r-def1", "059-02", "sante-publique", "Précarité et pauvreté", "match", 4,
    "Associer notion et définition",
    ["Associer"],
    ["Seuil", "Exclusion"],
    "Définitions",
    "Pauvreté monétaire : revenu < 60 % du revenu médian (environ 14 à 15 % de la population, plus de 9 millions de personnes) ; précarité : absence d’une ou plusieurs sécurités ; marginalisation : mise à l’écart des normes sociales ; vulnérabilité : fragilité exposant à un risque ; exclusion : rupture des liens sociaux.",
    INSEE, saisie=appariement(("Pauvreté monétaire", "< 60 % du revenu médian"), ("Précarité", "Absence de sécurités"), ("Marginalisation", "Écart aux normes sociales"), ("Vulnérabilité", "Fragilité exposant à un risque"))))
C(Carte("prc-r-pat1", "059-14", "maladies", "Pathologies de la précarité", "multiple", 4,
    "Domaines de pathologies fréquents en situation de précarité ?",
    ["Santé mentale", "Addictions", "Infections", "Dénutrition"],
    ["Promiscuité", "Migrants"],
    "Domaines",
    "Santé mentale, addictions, maladies infectieuses (tuberculose, VIH, hépatites, liées à la promiscuité, personnes migrantes), maladies chroniques mal suivies et dénutrition, dermatologie, santé bucco-dentaire, sans oublier les traumatismes.",
    SPF, saisie=multiple("+Santé mentale", "+Addictions", "+Infections", "+Dénutrition", "Maladies rares génétiques", "Allergies alimentaires")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("prc-t-epi1", "059-04", "sante-publique", "Écart d’espérance de vie", "single", 4,
    "Écart d’espérance de vie entre extrêmes de revenu (hommes) ?",
    ["≈ 13 ans"],
    ["INSEE", "5 %"],
    "Précarité",
    "Écart d’espérance de vie à la naissance entre les 5 % les plus aisés et les 5 % les plus modestes : ≈ 13 ans chez les hommes, ≈ 8 ans chez les femmes (INSEE 2018) ; ≈ 15 % de la population sous le seuil de pauvreté (INSEE 2024).",
    INSEE, saisie=unique("+≈ 13 ans", "≈ 2 ans", "≈ 5 ans", "≈ 25 ans")))
C(Carte("prc-t-epi2", "059-04", "sante-publique", "Pauvreté en France", "single", 4,
    "Population sous le seuil de pauvreté en France ?",
    ["≈ 15 %"],
    ["60 %", "Médian"],
    "Précarité",
    "Seuil de pauvreté : 60 % du niveau de vie médian ; 15,4 % de la population en dessous en 2024 (≈ 9,8 millions de personnes, INSEE).",
    INSEE, saisie=unique("+≈ 15 %", "≈ 3 %", "≈ 30 %", "≈ 45 %")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("prc-o-sit1", "059-03", "sante-publique", "Situations à risque de précarité", "multiple", 3,
    "Situations exposant à la précarité ?",
    ["Personne âgée isolée", "Jeune sans soutien familial", "Séparation conjugale", "Sortie d’institution"],
    ["Rupture", "Dynamique"],
    "Risque",
    "Précarité = absence d’une ou plusieurs sécurités, processus dynamique et réversible : elle peut s’installer après une rupture (séparation, perte d’emploi, maladie, sortie de prison ou d’institution, migration) ; populations exposées : jeunes sans soutien familial, familles monoparentales, personnes âgées isolées.",
    CESE, saisie=multiple("+Personne âgée isolée", "+Jeune sans soutien familial", "+Séparation conjugale", "+Sortie d’institution", "Propriété du logement", "Contrat à durée indéterminée")))
C(Carte("prc-o-sit2", "059-03", "sante-publique", "Caractère dynamique de la précarité", "truefalse", 3,
    "Précarité selon Wresinski : vrai ou faux ?",
    ["Évaluer"],
    ["Wresinski", "Sécurités"],
    "Processus",
    "Définition de Wresinski (CESE 1987) : absence d’une ou plusieurs sécurités permettant d’assumer ses obligations et de jouir de ses droits ; situation réversible qui peut évoluer vers la grande pauvreté si elle se prolonge et cumule plusieurs domaines.",
    CESE, saisie=vrai_faux("V Situation réversible | Situation définitive", "V Peut suivre une rupture de vie | Liée à la naissance", "V Cumul de domaines aggravant | Domaines sans effet cumulatif")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("prc-n2-aid1", "059-12", "sante-publique", "Minima sociaux", "match", 3,
    "Aide financière et bénéficiaires : appariez.",
    ["Appariement"],
    ["Précarité", "Aides"],
    "Aides",
    "AAH : taux d’incapacité d’au moins 80 % (ou 50-79 % avec restriction substantielle et durable d’accès à l’emploi). ASPA : Allocation de solidarité aux personnes âgées de faibles ressources. RSA : 25 ans ou plus, ou plus jeunes avec enfant à charge, sans ressources. Prime d’activité : travailleurs aux revenus modestes.",
    MSS, saisie=appariement(("AAH", "Incapacité d’au moins 80 %"), ("ASPA", "Personnes âgées modestes"), ("Prime d’activité", "Travailleurs modestes"), ("RSA", "Adultes sans ressources"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("prc-s2-iss1", "059-08", "sante-publique", "Inégalités sociales de santé", "truefalse", 2,
    "Inégalités sociales de santé : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Social", "Gradient"],
    "Gradient",
    "Inégalités sociales de santé : différences systématiques, évitables et injustes d’état de santé entre groupes sociaux. Gradient social : la santé s’améliore à chaque échelon de la hiérarchie sociale, pas seulement chez les plus pauvres. Écart d’espérance de vie entre les 5 % les plus aisés et les 5 % les plus modestes ≈ 13 ans chez les hommes, ≈ 8 ans chez les femmes.",
    INSEE, saisie=vrai_faux("V Gradient sur toute l’échelle sociale | Limité aux plus pauvres", "V Écart ≈ 13 ans chez les hommes | Écart ≈ 1 an chez les hommes", "V Évitables et injustes | Inévitables et naturelles")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("prc-u2-cou1", "059-11", "sante-publique", "Couverture maladie des précaires", "match", 2,
    "Associer chaque dispositif à son rôle.",
    ["Appariement"],
    ["Précarité", "Sécurité sociale"],
    "Couverture",
    "La PUMa assure la prise en charge de base de toute personne qui travaille ou réside régulièrement en France. La complémentaire santé solidaire (C2S) couvre la part complémentaire sous conditions de ressources. L’AME couvre les étrangers en situation irrégulière (résidence > 3 mois). Les PASS donnent accès aux soins aux personnes sans droits ouverts.",
    AMELI, saisie=appariement(("PUMa", "Assurance de base"), ("C2S", "Complémentaire gratuite"), ("AME", "Étrangers en situation irrégulière"), ("PASS", "Soins hospitaliers sans droits ouverts"))))
C(Carte("prc-u2-ris1", "059-15", "sante-publique", "Cumul des risques chez les précaires", "multiple", 2,
    "Facteurs de risque plus fréquents chez les personnes précaires ?",
    ["Tabagisme", "Alimentation déséquilibrée", "Logement insalubre", "Expositions professionnelles"],
    ["Pauvreté", "Gradient social"],
    "Cumul",
    "Les personnes précaires cumulent les risques : tabac à prévalence très élevée, alcool, alimentation déséquilibrée (obésité), sédentarité, logement insalubre (saturnisme, humidité), expositions professionnelles, moindre dépistage et renoncement aux soins.",
    SPF, saisie=multiple("+Tabagisme", "+Alimentation déséquilibrée", "+Logement insalubre", "+Expositions professionnelles", "Activité sportive intense", "Alimentation riche en fruits")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("prc-a3-rsa1", "059-12", "sante-publique", "RSA : conditions d’âge", "unique", 2,
    "RSA avant 25 ans : dans quelle situation ?",
    ["Enfant à charge ou à naître"],
    ["Revenu", "Solidarité"],
    "Exception",
    "RSA : à partir de 25 ans, ou plus jeunes avec enfant à charge (ou à naître) ou jeunes actifs ; AAH attribuée par la CDAPH (≥ 80 %, ou 50-79 % avec restriction durable d’accès à l’emploi) ; ASPA : minimum vieillesse.",
    CESE, saisie=unique("+Enfant à charge ou à naître", "Diplôme du baccalauréat obtenu", "Logement indépendant depuis un an", "Inscription dans une école supérieure")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("prc-b3-pass1", "059-05", "sante-publique", "PASS", "unique", 1,
    "Hôpital : dispositif d’accès aux soins des personnes sans couverture ?",
    ["PASS"],
    ["Précarité", "Hôpital"],
    "Dispositif",
    "La prise en charge d’une personne précaire associe soignants, assistant social, médiateurs et associations. Les permanences d’accès aux soins de santé (PASS) offrent à l’hôpital un accès aux soins et un accompagnement social aux personnes sans couverture maladie ; le 115 oriente les personnes sans abri vers l’hébergement d’urgence.",
    CESE, saisie=unique("+PASS", "CMP", "PMI", "CSAPA")))
C(Carte("prc-b3-deo1", "059-07", "sante-publique", "Refus de soins discriminatoire : recours", "unique", 2,
    "Refus de soins discriminatoire par un médecin : recours du patient ?",
    ["Plainte auprès de l’Ordre"],
    ["Discrimination", "Médecin"],
    "Recours",
    "Le code de déontologie impose de soigner avec la même conscience toute personne quelle que soit sa situation (article R.4127-7) ; refus de soins discriminatoire (AME, CSS) illégal, recours possibles auprès de l’Ordre et de la CPAM ; secret professionnel maintenu, y compris vis-à-vis des forces de l’ordre, hors dérogations légales.",
    CNOM, saisie=unique("+Plainte auprès de l’Ordre", "Saisine du préfet", "Signalement à l’URSSAF", "Recours devant le maire")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("prc-c3-lhss1", "059-10", "sante-publique", "Lits halte soins santé", "unique", 2,
    "Personne sans domicile nécessitant des soins sans hospitalisation : structure ?",
    ["Lits halte soins santé"],
    ["Précarité", "Hébergement"],
    "Hébergement",
    "Parcours des personnes en situation de précarité : PASS (accès aux soins à l’hôpital : consultations, délivrance de médicaments), EMPP (équipe mobile psychiatrie précarité), lits halte soins santé (structures d’hébergement temporaires pour personnes sans abri malades, dont l’état de santé nécessite des soins sans hospitalisation), lits d’accueil médicalisés (pathologies chroniques lourdes).",
    AMELI, saisie=unique("+Lits halte soins santé", "Service de réanimation", "EHPAD de secteur", "Centre de rééducation fonctionnelle")))
C(Carte("prc-c3-risq1", "059-15", "sante-publique", "Précarité : risques cumulés", "multiple", 2,
    "Personnes en grande précarité : risques surreprésentés ?",
    ["Renoncement aux soins", "Tabagisme", "Tuberculose"],
    ["Précarité", "Santé"],
    "Risques",
    "Cumul des risques chez les personnes précaires : tabac à prévalence très élevée, alcool, obésité, sédentarité, troubles psychiques, infections (tuberculose, VIH, hépatites), retard au diagnostic et renoncement aux soins ; écart d’espérance de vie de 13 ans entre les hommes les plus aisés et les plus modestes.",
    SPF, saisie=multiple("+Renoncement aux soins", "+Tabagisme", "+Tuberculose", "Sous-consommation d’alcool", "Activité sportive")))
C(Carte("prc-c3-wre1", "059-01", "sante-publique", "Précarité : Wresinski", "truefalse", 2,
    "Précarité de Wresinski : domaines et évolution, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Précarité", "Définition"],
    "Définition",
    "Précarité (Wresinski, 1987) : absence d’une ou plusieurs sécurités permettant aux personnes d’assumer leurs obligations et de jouir de leurs droits fondamentaux ; elle touche plusieurs domaines de l’existence ; quand la précarité devient persistante, elle conduit à la grande pauvreté et compromet les chances de s’en sortir.",
    CESE, saisie=vrai_faux("V Touche plusieurs domaines | Touche le seul revenu", "V Persistante : grande pauvreté | Persistante : sans effet", "V Absence de sécurités | Absence de logement exigée")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("prc-g3-dr1", "059-05", "sante-publique", "Précarité : droits", "match", 2,
    "Dispositif et public couvert : appariez.",
    ["Appariement"],
    ["Précarité", "Droits"],
    "Droits",
    "Accès aux soins des personnes précaires : complémentaire santé solidaire (ressources faibles, résidents réguliers), aide médicale de l’État (étrangers en situation irrégulière résidant depuis plus de 3 mois), soins urgents (étrangers sans droits), PASS (consultations hospitalières sans couverture), 115 (hébergement).",
    AMELI, saisie=appariement(("Aide médicale de l’État", "Étranger en situation irrégulière"), ("Complémentaire santé solidaire", "Faibles ressources"), ("PASS", "Consultation sans couverture"), ("115", "Hébergement d’urgence"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("prc-i3-aide1", "059-12", "sante-publique", "Aides financières : conditions", "match", 2,
    "Associer chaque aide sociale à son critère",
    ["Appariement"],
    ["Précarité", "Allocation"],
    "Aides",
    "AAH : taux d’incapacité d’au moins 80 % (ou 50-79 % avec restriction durable d’accès à l’emploi), attribuée par la CDAPH ; ASPA (minimum vieillesse) : dès 65 ans ; RSA : revenu de solidarité active, dès 25 ans ou jeunes parents ou jeunes actifs ; prime d’activité.",
    MSS, saisie=appariement(("AAH", "Incapacité d’au moins 80 %"), ("ASPA", "Personnes âgées de 65 ans"), ("RSA", "Revenu minimum dès 25 ans"))))

# --- couverture 2026-12 (vague 43) ---
C(Carte("prc-k3-def1", "059-01", "sante-publique", "Précarité : définition", "truefalse", 2,
    "Précarité : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Social", "Droits"],
    "Wresinski",
    "Définition (rapport Wresinski, 1987) : absence d’une ou plusieurs sécurités (emploi, ressources, logement…) permettant aux personnes d’assumer leurs obligations et de jouir de leurs droits fondamentaux ; elle devient grande pauvreté quand elle affecte plusieurs domaines, devient persistante et compromet les chances de s’en sortir.",
    CESE, saisie=vrai_faux("V Rapport Wresinski de 1987 | Rapport Wresinski de 2017", "V Absence d’une ou plusieurs sécurités | Manque de revenus monétaires", "F Synonyme strict de pauvreté monétaire | Notion plus large que la pauvreté monétaire")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("prc-m3-pass1", "059-05", "sante-publique", "Précarité : démarche pluriprofessionnelle", "truefalse", 2,
    "Accès aux soins des personnes précaires : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Précarité", "Droits"],
    "Accès aux soins",
    "La prise en charge d’une personne en situation de précarité associe soignants et travailleurs sociaux ; les permanences d’accès aux soins de santé (PASS) offrent à l’hôpital un accès aux soins et un accompagnement social aux personnes sans couverture maladie ; droits : complémentaire santé solidaire, aide médicale de l’État pour les étrangers en situation irrégulière résidant depuis plus de 3 mois ; le score EPICES repère la précarité.",
    AMELI, saisie=vrai_faux("V PASS : soins et accompagnement social | PASS : soins dentaires réservés", "V AME après 3 mois de résidence | AME dès le premier jour", "F Prise en charge médicale isolée | Soignants et travailleurs sociaux")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("prc-t3-pol1", "059-07", "sante-publique", "Secret et forces de l’ordre", "unique", 2,
    "Policier demandant des informations médicales sur un patient : conduite ?",
    ["Opposer le secret professionnel"],
    ["Police", "Patient"],
    "Conduite",
    "Obligation de prise en charge : le code de déontologie impose de soigner avec la même conscience toute personne quelle que soit sa situation (article R.4127-7) ; le secret professionnel s’impose à tous, y compris vis-à-vis des forces de l’ordre, hors dérogations légales.",
    CNOM, saisie=unique("+Opposer le secret professionnel", "Transmettre le dossier sur simple demande", "Transmettre si le patient est sans papiers", "Transmettre oralement sans écrit")))
C(Carte("prc-t3-puma1", "059-11", "sante-publique", "Assurance maladie de base", "unique", 2,
    "Personne résidant régulièrement en France, sans emploi : assurance maladie de base ?",
    ["PUMa"],
    ["Précarité", "Droits"],
    "Dispositif",
    "Couverture médicale des personnes précaires : la PUMa (protection universelle maladie) assure la prise en charge de base de toute personne qui travaille ou réside régulièrement en France ; la complémentaire santé solidaire (C2S) couvre la part complémentaire sous conditions de ressources ; AME pour les étrangers en situation irrégulière.",
    AMELI, saisie=unique("+PUMa", "AME", "C2S", "Mutuelle d’entreprise")))
C(Carte("prc-t3-mdm1", "059-13", "sante-publique", "Associations de soins gratuits", "unique", 2,
    "Centres associatifs de soins gratuits (Médecins du Monde) : public accueilli en priorité ?",
    ["Personnes éloignées du système de soins"],
    ["Précarité", "Accès"],
    "Public",
    "Recours aux consultations gratuites : la PASS hospitalière accueille les personnes sans couverture sociale ; des consultations sans avance de frais existent dans des centres associatifs (Médecins du Monde, Comede), destinés en priorité aux personnes éloignées du système de soins ; CeGIDD pour le dépistage gratuit.",
    MSS, saisie=unique("+Personnes éloignées du système de soins", "Salariés couverts par une mutuelle d’entreprise", "Assurés ayant une complémentaire", "Enfants scolarisés")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("prc-ov4-tb1", "059-14", "maladies", "Sans domicile qui tousse : tuberculose", "unique", 7,
    "Sans domicile, toux depuis {4-8} semaines, amaigrissement : hypothèse prioritaire ?",
    ["Tuberculose pulmonaire"],
    ["Grande précarité", "Contagiosité"],
    "Toux prolongée",
    "Chez les personnes sans domicile, l’incidence de la tuberculose est très supérieure à celle de la population générale : toute toux de plus de 3 semaines, surtout avec amaigrissement, fièvre ou sueurs nocturnes, impose une radiographie thoracique et des examens bactériologiques des crachats, avec isolement respiratoire. Les CLAT assurent gratuitement le dépistage, le traitement et l’enquête autour du cas.",
    SPF, saisie=unique("+Tuberculose pulmonaire", "Pneumopathie à pneumocoque", "Bronchite aiguë virale", "Sarcoïdose médiastinale")))
C(Carte("prc-ov4-lhss1", "059-10", "prises-en-charge", "Sans domicile, soins sans hospitalisation : LHSS", "unique", 7,
    "Sans domicile, sortie d’hôpital, pansements quotidiens {2-3} semaines : orientation ?",
    ["Lits halte soins santé"],
    ["Pas d’indication d’hospitalisation", "Hébergement temporaire"],
    "Sans domicile, pansements",
    "Les lits halte soins santé (LHSS) accueillent temporairement (environ 2 mois) des personnes sans domicile dont l’état ne justifie pas une hospitalisation mais nécessite des soins (pansements, antibiothérapie, convalescence). Les lits d’accueil médicalisés (LAM) reçoivent au long cours des personnes atteintes de pathologies chroniques lourdes ; l’hospitalisation à domicile suppose un domicile.",
    MSS, saisie=unique("+Lits halte soins santé", "Lits d’accueil médicalisés", "Hospitalisation à domicile", "Centre d’hébergement d’urgence")))
C(Carte("prc-ov4-empp1", "059-10", "prises-en-charge", "Aller vers : équipe mobile psychiatrie-précarité", "unique", 7,
    "À la rue, propos délirants, calme, refuse de consulter : dispositif ?",
    ["Équipe mobile de psychiatrie-précarité"],
    ["Aller vers", "Troubles psychiques"],
    "Refus de consulter, à la rue",
    "Les équipes mobiles psychiatrie-précarité (EMPP) vont au-devant des personnes en grande précarité présentant des troubles psychiques, dans la rue et les lieux d’accueil, pour repérer, évaluer et accompagner vers les soins (CMP, hospitalisation si nécessaire). Le CMP suppose une démarche de consultation ; les PASS et les LHSS répondent à d’autres besoins.",
    MSS, saisie=unique("+Équipe mobile de psychiatrie-précarité", "PASS", "Centre médico-psychologique de secteur", "Lits halte soins santé")))
C(Carte("prc-ov4-epices1", "059-06", "scores", "Score EPICES à partir de 30 : précarité", "unique", 6,
    "Score EPICES à {35-70} : interprétation ?",
    ["Situation de précarité"],
    ["Seuil de 30", "11 questions"],
    "Score au-dessus du seuil",
    "Le score EPICES (11 questions binaires, score de 0 à 100) repère la précarité individuelle : une personne est considérée en situation de précarité à partir de 30, et le risque croît avec le score. Il explore des dimensions matérielles et sociales (complémentaire santé, logement, difficultés financières, loisirs, liens familiaux et soutien).",
    EPICES, saisie=unique("+Situation de précarité", "Absence de précarité", "Situation de grande pauvreté", "Exclusion sociale")))
C(Carte("prc-ov4-clat1", "059-13", "sante-publique", "Contact de tuberculose sans couverture : CLAT", "unique", 7,
    "Sans couverture, contact d’un cas de tuberculose : structure ?",
    ["CLAT"],
    ["Dépistage gratuit", "Enquête autour d’un cas"],
    "Contact de tuberculose",
    "Les centres de lutte antituberculeuse (CLAT) assurent gratuitement, sans condition de couverture, le dépistage des sujets contacts (enquête autour d’un cas), la vaccination BCG ciblée et le suivi du traitement. CeGIDD : IST et VIH ; PMI : femmes enceintes et enfants de moins de 6 ans ; PASS : soins hospitaliers sans droits ouverts.",
    MSS, saisie=unique("+CLAT", "CeGIDD", "PMI", "PASS")))
C(Carte("prc-ov4-rsa1", "059-12", "sante-publique", "RSA avant 25 ans : enfant à naître", "unique", 6,
    "{19-23} ans, sans ressources, enceinte de {3-6} mois : RSA ?",
    ["Ouvert dès la grossesse"],
    ["Moins de 25 ans", "Isolement"],
    "Enfant à naître",
    "Le RSA est ouvert aux personnes de 25 ans et plus ; avant 25 ans, il est accessible à qui a un enfant à charge ou à naître (grossesse déclarée) et, sous condition d’activité antérieure (2 ans sur les 3 dernières années), aux jeunes actifs. Une femme enceinte isolée peut bénéficier du RSA majoré.",
    MSS, saisie=unique("+Ouvert dès la grossesse", "Refusé avant l’âge de 25 ans", "Après 2 ans d’activité", "Après l’accouchement")))
C(Carte("prc-ov4-pauv1", "059-02", "seuils", "Pauvreté monétaire : moins de 60 % du revenu médian", "unique", 6,
    "Revenu à {50-58} % du revenu médian : situation ?",
    ["Pauvreté monétaire"],
    ["Seuil de 60 %", "Revenu médian"],
    "Sous le seuil de 60 %",
    "En France (INSEE, Eurostat), une personne est pauvre au sens monétaire si son niveau de vie est inférieur à 60 % du niveau de vie médian (environ 15 % de la population en 2024). La précarité (absence d’une ou plusieurs sécurités) est une notion plus large et dynamique ; la grande pauvreté correspond à des précarités cumulées et persistantes.",
    INSEE, saisie=unique("+Pauvreté monétaire", "Grande pauvreté", "Revenu modeste non pauvre", "Exclusion sociale")))
C(Carte("prc-ov4-dsuv1", "059-11", "sante-publique", "Sans-papiers depuis moins de 3 mois : soins urgents", "unique", 6,
    "Sans titre de séjour, arrivé depuis {2-8} semaines, appendicite : couverture ?",
    ["Soins urgents et vitaux"],
    ["Moins de 3 mois", "Situation irrégulière"],
    "Résidence de moins de 3 mois",
    "L’aide médicale de l’État (AME) suppose une résidence irrégulière en France de plus de 3 mois et des ressources faibles. Avant 3 mois, les soins urgents dont l’absence mettrait en jeu le pronostic vital ou entraînerait une altération grave et durable de l’état de santé sont pris en charge à l’hôpital par le dispositif des soins urgents et vitaux, avec l’appui de la PASS.",
    AMELI, saisie=unique("+Soins urgents et vitaux", "Aide médicale de l’État", "PUMa", "C2S")))

# --- questions nouvelles v69 ---
C(Carte("v69-059-01", "059-16", "sante-publique", "Renoncement aux soins", "unique", 4,
    "Renoncement aux soins pour raison financière : quel poste vient après le dentaire ?",
    ["Optique"],
    ["Reste à charge", "Équipement coûteux"],
    "Équipement porté chaque jour",
    "Les renoncements financiers touchent d’abord le dentaire, puis l’optique et les consultations de spécialistes. Le « 100 % Santé » vise à réduire ces restes à charge.",
    ("Santé publique France · Inégalités sociales de santé", "https://www.santepubliquefrance.fr"), saisie=unique("+Optique", "Vaccins scolaires", "Urgences", "Soins palliatifs")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-059-01", "059-03", "sante-publique", "Précarité", "unique", 4,
    "Type de famille le plus exposé à la pauvreté ?",
    ["Monoparentale"],
    ["Un seul revenu", "Mère seule surtout"],
    "Santé publique",
    "Environ un tiers des personnes vivant en famille monoparentale sont pauvres.",
    ("Conseil économique et social · Rapport Wresinski (1987)", "https://www.lecese.fr"), saisie=unique("+Monoparentale", "Couple sans enfant", "Couple avec un enfant", "Retraités en couple")))
C(Carte("v70-059-02", "059-06", "scores", "Précarité", "unique", 4,
    "EPICES : combien de questions comporte ce score ?",
    ["11"],
    ["Réponses par oui ou non", "Seuil à 30"],
    "Seuil",
    "EPICES comporte 11 questions binaires pondérées ; au-dessus de 30, la personne est dite précaire.",
    ("Assurance maladie · Centres d’examens de santé, score EPICES", "https://www.ameli.fr"), saisie=unique("+11", "3", "30", "50")))
C(Carte("v70-059-03", "059-14", "complications", "Précarité", "unique", 4,
    "Quelle affection mentale grave est surreprésentée chez les personnes sans abri ?",
    ["Psychoses"],
    ["Un tiers très malade", "Rupture de soins"],
    "Complication",
    "Environ un tiers des personnes sans logement ont un trouble psychiatrique sévère ; addictions fréquentes.",
    ("Santé publique France · Inégalités sociales de santé", "https://www.santepubliquefrance.fr"), saisie=unique("+Psychoses", "TOC", "Phobies", "Anorexie mentale")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-059-04", "059-07", "sante-publique", "Précarité", "unique", 4,
    "Étranger irrégulier sans AME, urgence vitale : qui finance l’hôpital ?",
    ["Fonds des soins urgents"],
    ["DSUV", "Pronostic vital"],
    "Acteur",
    "Dispositif des soins urgents et vitaux, pour les non-éligibles à l’AME.",
    ("Ordre des médecins · Code de déontologie", "https://www.conseil-national.medecin.fr"), saisie=unique("+Fonds des soins urgents", "Le patient, avance obligatoire", "La mairie du lieu", "Son pays d’origine")))
C(Carte("v70-059-05", "059-14", "maladies", "Précarité", "unique", 4,
    "Sans-abri qui se gratte la nuit, sillons aux mains : quel diagnostic ?",
    ["Gale"],
    ["Promiscuité", "Ivermectine"],
    "Repère",
    "Gale et pédiculose : ectoparasitoses liées à la promiscuité.",
    ("Santé publique France · Inégalités sociales de santé", "https://www.santepubliquefrance.fr"), saisie=unique("+Gale", "Eczéma", "Zona", "Psoriasis")))
C(Carte("v70-059-06", "059-16", "sante-publique", "Précarité", "unique", 4,
    "Personne qui ne demande pas une aide à laquelle elle a droit : quel nom ?",
    ["Non-recours"],
    ["Méconnaissance", "Démarches complexes"],
    "Principe",
    "Non-recours : méconnaissance, complexité, honte.",
    ("Santé publique France · Inégalités sociales de santé", "https://www.santepubliquefrance.fr"), saisie=unique("+Non-recours", "Refus de soins", "Fraude sociale", "Déni de précarité")))
C(Carte("v70-059-07", "059-16", "sante-publique", "Précarité", "unique", 4,
    "Structure hospitalière qui soigne sans avance de frais les plus démunis ?",
    ["PASS"],
    ["Assistante sociale", "Accès aux droits"],
    "Santé publique",
    "Permanence d’accès aux soins de santé.",
    ("Santé publique France · Inégalités sociales de santé", "https://www.santepubliquefrance.fr"), saisie=unique("+PASS", "CLIC", "SSIAD", "HAD")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-059-08", "059-02", "sante-publique", "Exclusion", "unique", 6,
    "Perte d’emploi puis des liens sociaux, selon Castel : quel terme ?",
    ["Désaffiliation"],
    ["Sociologue Robert Castel", "Deux axes"],
    "Santé publique",
    "Castel croise intégration par le travail et insertion relationnelle.",
    ("INSEE · Pauvreté et niveaux de vie", "https://www.insee.fr"), saisie=unique("+Désaffiliation", "Vulnérabilité", "Assistance", "Déqualification")))
C(Carte("v70-059-09", "059-03", "sante-publique", "Pauvreté", "unique", 5,
    "Tranche d’âge adulte la plus touchée par la pauvreté en France ?",
    ["18 à 29 ans"],
    ["Insertion professionnelle", "Pas de RSA avant 25 ans"],
    "Repère",
    "Les jeunes adultes sont deux fois plus pauvres que les retraités.",
    ("Conseil économique et social · Rapport Wresinski (1987)", "https://www.lecese.fr"), saisie=unique("+18 à 29 ans", "30 à 49 ans", "50 à 64 ans", "65 ans et plus")))
C(Carte("v70-059-10", "059-04", "sante-publique", "Précarité", "unique", 5,
    "Enfants vivant sous le seuil de pauvreté en France : quelle part ?",
    ["≈ 1 sur 5"],
    ["Familles monoparentales", "Plus que les adultes"],
    "Santé publique",
    "Environ 20 % des moins de 18 ans, contre 15 % de la population.",
    ("INSEE · Pauvreté et niveaux de vie", "https://www.insee.fr"), saisie=unique("+≈ 1 sur 5", "≈ 1 sur 100", "≈ 1 sur 20", "≈ 1 sur 2")))
C(Carte("v70-059-11", "059-06", "sante-publique", "Précarité", "unique", 5,
    "Équipe qui va à la rencontre des sans-abri souffrant de troubles psychiques : quel sigle ?",
    ["EMPP"],
    ["Aller vers", "Soins psychiatriques"],
    "Santé publique",
    "Équipe mobile psychiatrie-précarité : repère, soigne et oriente dans la rue ou les foyers.",
    ("Assurance maladie · Centres d’examens de santé, score EPICES", "https://www.ameli.fr"), saisie=unique("+EMPP", "SMUR", "CAMSP", "SSIAD")))
C(Carte("v70-059-12", "059-08", "mecanismes", "Inégalités sociales", "unique", 7,
    "Même exposition, effets plus graves chez les plus pauvres : quel mécanisme ?",
    ["Vulnérabilité différentielle"],
    ["Modèle de Diderichsen", "Cumul de fragilités"],
    "Repère",
    "À dose égale de tabac, la maladie est plus fréquente chez les défavorisés.",
    ("Santé publique France · Inégalités sociales de santé", "https://www.santepubliquefrance.fr"), saisie=unique("+Vulnérabilité différentielle", "Exposition différentielle", "Stratification sociale", "Conséquences différentielles")))
C(Carte("v70-059-13", "059-14", "maladies", "Santé des sans-abri", "unique", 6,
    "Pieds blancs, macérés, douloureux après des jours mouillés : quel nom ?",
    ["Pied de tranchée"],
    ["Froid humide sans gel", "Chaussures jamais ôtées"],
    "Diagnostic",
    "L’humidité froide prolongée abîme nerfs et vaisseaux ; sécher et réchauffer doucement.",
    ("Santé publique France · Inégalités sociales de santé", "https://www.santepubliquefrance.fr"), saisie=unique("+Pied de tranchée", "Pied diabétique", "Gelure profonde", "Érysipèle")))
C(Carte("v70-059-14", "059-15", "sante-publique", "Grande précarité", "unique", 5,
    "Personnes sans domicile : âge moyen au décès en France ?",
    ["≈ 50 ans"],
    ["Collectif Les Morts de la rue", "Causes violentes"],
    "Santé publique",
    "Environ 30 ans de moins que la population générale.",
    ("Santé publique France · Inégalités sociales de santé", "https://www.santepubliquefrance.fr"), saisie=unique("+≈ 50 ans", "≈ 35 ans", "≈ 65 ans", "≈ 75 ans")))
C(Carte("v70-059-15", "059-15", "germes", "Grande précarité", "unique", 7,
    "Sans-abri porteur de poux de corps, fièvre récurrente : quel germe ?",
    ["Bartonella quintana"],
    ["Endocardite possible", "Hémocultures négatives"],
    "Microbiologie",
    "La fièvre des tranchées peut donner une endocardite à hémocultures négatives.",
    ("Santé publique France · Inégalités sociales de santé", "https://www.santepubliquefrance.fr"), saisie=unique("+Bartonella quintana", "Borrelia burgdorferi", "Rickettsia conorii", "Pasteurella multocida")))
C(Carte("v70-059-16", "059-16", "sante-publique", "Accès aux soins", "unique", 6,
    "Sans-abri trop malade pour la rue, sans besoin d’hôpital : quelle structure ?",
    ["Lits halte soins santé"],
    ["Hébergement et soins", "Durée courte"],
    "Acteur",
    "Les LHSS offrent repos et soins infirmiers ; les LAM accueillent les maladies chroniques.",
    ("Santé publique France · Inégalités sociales de santé", "https://www.santepubliquefrance.fr"), saisie=unique("+Lits halte soins santé", "Maison d’accueil spécialisée", "Foyer de travailleurs", "Centre de rééducation")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-059-17", "059-02", "sante-publique", "Pauvreté", "unique", 4,
    "France : quel est le taux de pauvreté monétaire ?",
    ["≈ 15 %"],
    ["Seuil à 60 % du médian", "En hausse"],
    "Santé publique",
    "Soit près de dix millions de personnes.",
    ("INSEE · Pauvreté et niveaux de vie", "https://www.insee.fr"), saisie=unique("+≈ 15 %", "≈ 2 %", "≈ 35 %", "≈ 50 %")))
C(Carte("v70-059-18", "059-05", "sante-publique", "Précarité", "unique", 5,
    "Sans-abri sans adresse : quel service fournit une domiciliation ?",
    ["CCAS"],
    ["Commune", "Condition pour ouvrir les droits"],
    "Acteur",
    "Des associations agréées peuvent aussi domicilier.",
    ("Ministère de la Santé · Accès aux soins des personnes démunies", "https://sante.gouv.fr"), saisie=unique("+CCAS", "URSSAF", "Commissariat", "Préfecture")))
C(Carte("v70-059-19", "059-06", "sante-publique", "Repérage de la précarité", "unique", 7,
    "Score EPICES : quelle question porte sur les loisirs récents ?",
    ["Spectacles sur 12 mois"],
    ["Sport et vacances aussi", "Onze questions"],
    "Cadre légal",
    "Il explore aussi l’aide matérielle et l’hébergement par un proche.",
    ("Assurance maladie · Centres d’examens de santé, score EPICES", "https://www.ameli.fr"), saisie=unique("+Spectacles sur 12 mois", "Lecture quotidienne", "Télévision", "Jeux vidéo")))
C(Carte("v70-059-20", "059-07", "sante-publique", "Refus de soins", "unique", 6,
    "Médecin qui refuse les bénéficiaires de la C2S : que commet-il ?",
    ["Discrimination"],
    ["Code de la santé publique", "Sanction ordinale"],
    "Santé publique",
    "La clause de conscience ne couvre pas le statut social.",
    ("Ordre des médecins · Code de déontologie", "https://www.conseil-national.medecin.fr"), saisie=unique("+Discrimination", "Abus de faiblesse", "Exercice illégal", "Escroquerie")))
C(Carte("v70-059-21", "059-07", "sante-publique", "Précarité et secret", "unique", 7,
    "Assistante sociale hors équipe de soins : que faut-il pour lui parler ?",
    ["Accord du patient"],
    ["Partage limité", "Informations nécessaires"],
    "Santé publique",
    "Sans cet accord, le secret s’applique entièrement.",
    ("Ordre des médecins · Code de déontologie", "https://www.conseil-national.medecin.fr"), saisie=unique("+Accord du patient", "Accord du maire", "Ordonnance du juge", "Avis de la CPAM")))
C(Carte("v70-059-22", "059-09", "mecanismes", "Santé et précarité", "unique", 6,
    "Expulsion locative, sans-abrisme : quelle place dans la causalité des maladies ?",
    ["Déterminant social"],
    ["Logement, revenu, éducation", "Agit en amont"],
    "Mécanisme",
    "Les soins n’expliquent qu’environ 20 % de l’état de santé.",
    ("Santé publique France · Inégalités sociales de santé", "https://www.santepubliquefrance.fr"), saisie=unique("+Déterminant social", "Déterminant génétique", "Facteur protecteur", "Facteur de confusion")))
C(Carte("v70-059-23", "059-10", "sante-publique", "Soins et précarité", "unique", 7,
    "Sortant de LHSS sans logement, VIH et suivi à vie : quelle structure ?",
    ["ACT"],
    ["Coordination médicosociale", "Logement temporaire"],
    "Acteur",
    "Appartements de coordination thérapeutique.",
    ("Ministère de la Santé · Accès aux soins des personnes démunies", "https://sante.gouv.fr"), saisie=unique("+ACT", "SMUR", "FAM", "CMPP")))
C(Carte("v70-059-24", "059-11", "sante-publique", "Couverture sociale", "unique", 7,
    "C2S : que paye l’assuré chez son médecin ?",
    ["Rien"],
    ["Tiers payant intégral", "Dépassements interdits"],
    "Santé publique",
    "Les participations forfaitaires ne sont pas dues non plus.",
    ("Assurance maladie · PUMa, C2S et AME", "https://www.ameli.fr"), saisie=unique("+Rien", "30 % du tarif", "Forfait de 24 €", "La moitié")))
C(Carte("v70-059-25", "059-13", "sante-publique", "Offre de soins gratuite", "unique", 5,
    "Contraception gratuite sans carte Vitale, mineure : quel centre ?",
    ["Centre de santé sexuelle"],
    ["Ancien planning familial", "Confidentiel"],
    "Repère",
    "Autrefois : centre de planification et d’éducation familiale.",
    ("Ministère de la Santé · Accès aux soins des personnes démunies", "https://sante.gouv.fr"), saisie=unique("+Centre de santé sexuelle", "Centre antipoison", "Centre de crise", "Centre du sommeil")))
C(Carte("v70-059-26", "059-15", "etiologies", "Pathologies de la précarité", "unique", 7,
    "Sans-abri : quelle avitaminose donne gencives qui saignent et purpura ?",
    ["Scorbut"],
    ["Manque de fruits", "Périfolliculaire"],
    "Étiologie",
    "Carence en vitamine C, encore observée en France.",
    ("Santé publique France · Inégalités sociales de santé", "https://www.santepubliquefrance.fr"), saisie=unique("+Scorbut", "Pellagre", "Béribéri", "Rachitisme")))
C(Carte("v70-059-27", "059-16", "sante-publique", "Renoncement aux soins", "unique", 6,
    "Quel dispositif supprime l’avance de frais ?",
    ["Tiers payant"],
    ["Obligatoire avec la C2S", "Professionnel payé directement"],
    "Santé publique",
    "L’avance de frais est un motif fréquent de renoncement.",
    ("Santé publique France · Inégalités sociales de santé", "https://www.santepubliquefrance.fr"), saisie=unique("+Tiers payant", "Ticket modérateur", "Forfait journalier", "Reste à charge")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-059-28", "059-14", "sante-publique", "Précarité", "unique", 6,
    "Personne sans domicile : quelle vaccination prioriser en plus du calendrier ?",
    ["Grippe et pneumocoque"],
    ["Bronchite chronique", "Collectivités"],
    "Santé publique",
    "Proposer aussi les vaccins du calendrier en rattrapage.",
    ("Santé publique France · Inégalités sociales de santé", "https://www.santepubliquefrance.fr"), saisie=unique("+Grippe et pneumocoque", "Rage et choléra", "Fièvre jaune et typhoïde", "Zona et varicelle")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-059-29", "059-01", "sante-publique", "Précarité", "unique", 7,
    "Score EPICES : que mesure-t-il ?",
    ["Précarité individuelle"],
    ["11 questions", "Centres d’examens de santé"],
    "Évaluation",
    "Seuil de précarité : 30 points sur 100.",
    ("Conseil économique et social · Rapport Wresinski (1987)", "https://www.lecese.fr"), saisie=unique("+Précarité individuelle", "Dépendance à l’alcool", "Risque suicidaire", "Autonomie du sujet âgé")))
C(Carte("v70-059-30", "059-02", "sante-publique", "Précarité", "unique", 7,
    "Pauvreté définie par des privations de biens courants : quel adjectif ?",
    ["Matérielle et sociale"],
    ["Au moins 5 sur 13", "Chauffage, repas, vacances"],
    "Santé publique",
    "Indicateur complémentaire du seuil à 60 % du médian.",
    ("INSEE · Pauvreté et niveaux de vie", "https://www.insee.fr"), saisie=unique("+Matérielle et sociale", "Monétaire relative", "Héréditaire", "Administrative")))
C(Carte("v70-059-31", "059-08", "sante-publique", "Inégalités de santé", "unique", 7,
    "Espérance de vie : quel facteur social la prédit le mieux ?",
    ["Niveau de vie et diplôme"],
    ["Gradient continu", "Insee"],
    "Risque",
    "13 ans d’écart entre les hommes les plus riches et les plus pauvres.",
    ("Santé publique France · Inégalités sociales de santé", "https://www.santepubliquefrance.fr"), saisie=unique("+Niveau de vie et diplôme", "Lieu de naissance du père", "Nombre de frères", "Religion")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-059-32", "059-02", "maladies", "Précarité", "unique", 7,
    "Grande pauvreté : comment ATD Quart Monde la définit-il ?",
    ["Cumul durable de précarités"],
    ["Plusieurs domaines", "Compromet l’exercice des droits"],
    "Diagnostic",
    "Rapport Wresinski, 1987.",
    ("INSEE · Pauvreté et niveaux de vie", "https://www.insee.fr"), saisie=unique("+Cumul durable de précarités", "Revenu sous 80 %", "Absence d’emploi", "Vie en foyer")))
C(Carte("v70-059-33", "059-03", "etiologies", "Précarité", "unique", 7,
    "Quel événement de vie féminin fait souvent basculer dans la précarité ?",
    ["Séparation conjugale"],
    ["Monoparentalité", "Perte de revenus"],
    "Étiologie",
    "Pension parfois non versée.",
    ("Conseil économique et social · Rapport Wresinski (1987)", "https://www.lecese.fr"), saisie=unique("+Séparation conjugale", "Changement de médecin", "Retraite à taux plein", "Mariage")))
C(Carte("v70-059-34", "059-03", "etiologies", "Précarité", "unique", 7,
    "« Travailleur pauvre » : quel type d’emploi expose le plus ?",
    ["Temps partiel subi"],
    ["Contrats courts", "Horaires morcelés"],
    "Étiologie",
    "Femmes majoritaires.",
    ("Conseil économique et social · Rapport Wresinski (1987)", "https://www.lecese.fr"), saisie=unique("+Temps partiel subi", "Fonction publique", "Cadre dirigeant", "Travail de nuit bien payé")))
C(Carte("v70-059-35", "059-03", "etiologies", "Précarité", "unique", 7,
    "Étudiant : quel signe de précarité est le plus rapporté ?",
    ["Repas sautés"],
    ["Aide alimentaire", "Loyer trop lourd"],
    "Étiologie",
    "Service de santé étudiante.",
    ("Conseil économique et social · Rapport Wresinski (1987)", "https://www.lecese.fr"), saisie=unique("+Repas sautés", "Excès de sommeil", "Achats de luxe", "Sport intensif")))
C(Carte("v70-059-36", "059-05", "sante-publique", "Précarité", "unique", 7,
    "Patient allophone : à qui confier la traduction ?",
    ["Interprète professionnel"],
    ["Téléphone possible", "Secret respecté"],
    "Santé publique",
    "Référentiel de la HAS.",
    ("Ministère de la Santé · Accès aux soins des personnes démunies", "https://sante.gouv.fr"), saisie=unique("+Interprète professionnel", "Son enfant", "Un traducteur en ligne seul", "Un agent d’accueil")))
C(Carte("v70-059-37", "059-05", "sante-publique", "Précarité", "unique", 7,
    "Médiateur en santé : quel est son rôle ?",
    ["Relier patient et soignants"],
    ["« Aller vers »", "Loi de 2016"],
    "Santé publique",
    "Travaille avec les populations éloignées du soin.",
    ("Ministère de la Santé · Accès aux soins des personnes démunies", "https://sante.gouv.fr"), saisie=unique("+Relier patient et soignants", "Prescrire", "Payer les soins", "Diagnostiquer")))
C(Carte("v70-059-38", "059-06", "signes", "Précarité", "unique", 7,
    "Précarité : quel état buccal doit la faire suspecter ?",
    ["Dents manquantes ou cariées"],
    ["Soins reportés", "Enfant ou adulte jeune"],
    "Sémiologie",
    "Poser la question du renoncement.",
    ("Assurance maladie · Centres d’examens de santé, score EPICES", "https://www.ameli.fr"), saisie=unique("+Dents manquantes ou cariées", "Gencive rose", "Aphte isolé", "Dents blanchies")))
C(Carte("v70-059-39", "059-06", "sante-publique", "Précarité", "unique", 7,
    "Quelle question simple dépiste les fins de mois difficiles ?",
    ["Avez-vous sauté des repas ?"],
    ["Posée sans jugement", "Ou paiement de l’énergie"],
    "Santé publique",
    "À tous les patients.",
    ("Assurance maladie · Centres d’examens de santé, score EPICES", "https://www.ameli.fr"), saisie=unique("+Avez-vous sauté des repas ?", "Quel est votre signe ?", "Avez-vous voyagé ?", "Aimez-vous cuisiner ?")))
C(Carte("v70-059-40", "059-07", "sante-publique", "Précarité", "unique", 7,
    "Bénéficiaire de l’AME : que facture un médecin de secteur 2 ?",
    ["Tarif opposable"],
    ["Tiers payant intégral", "Même règle pour la C2S"],
    "Principe",
    "Signaler les refus à la caisse.",
    ("Ordre des médecins · Code de déontologie", "https://www.conseil-national.medecin.fr"), saisie=unique("+Tarif opposable", "Tarif libre", "Tarif majoré sur devis", "Forfait mensuel")))
C(Carte("v70-059-41", "059-07", "sante-publique", "Précarité", "unique", 7,
    "Refus de soins : quel droit garde tout de même un médecin hors urgence ?",
    ["Se dégager d’un suivi"],
    ["Informer et transmettre le dossier", "Motif non discriminatoire"],
    "Cadre légal",
    "Article R4127-47 du Code de la santé publique.",
    ("Ordre des médecins · Code de déontologie", "https://www.conseil-national.medecin.fr"), saisie=unique("+Se dégager d’un suivi", "Trier selon la nationalité", "Exiger des espèces", "Refuser les bénéficiaires")))
C(Carte("v70-059-42", "059-10", "sante-publique", "Précarité", "unique", 7,
    "Appartement de coordination thérapeutique : quelle condition d’admission ?",
    ["Maladie chronique"],
    ["Situation de fragilité sociale", "Coordination médicale"],
    "Santé publique",
    "Hébergement temporaire.",
    ("Ministère de la Santé · Accès aux soins des personnes démunies", "https://sante.gouv.fr"), saisie=unique("+Maladie chronique", "Emploi stable", "Nationalité française", "Âge de plus de 60 ans")))
C(Carte("v70-059-43", "059-10", "sante-publique", "Précarité", "unique", 7,
    "« Un chez-soi d’abord » : quel est le principe ?",
    ["Logement sans condition préalable"],
    ["Troubles psychiques sévères", "Équipe d’accompagnement"],
    "Santé publique",
    "Programme issu de « Housing First ».",
    ("Ministère de la Santé · Accès aux soins des personnes démunies", "https://sante.gouv.fr"), saisie=unique("+Logement sans condition préalable", "Sevrage avant logement", "Dortoir collectif", "Hôtel payant")))
C(Carte("v70-059-44", "059-11", "sante-publique", "Précarité", "unique", 7,
    "C2S : pendant combien de temps les droits sont-ils ouverts ?",
    ["1 an"],
    ["Demande renouvelable", "Automatique pour le RSA"],
    "Durée",
    "Renouveler deux à quatre mois avant la fin.",
    ("Assurance maladie · PUMa, C2S et AME", "https://www.ameli.fr"), saisie=unique("+1 an", "1 mois", "5 ans", "À vie")))
C(Carte("v70-059-45", "059-11", "sante-publique", "Précarité", "unique", 7,
    "AME : pendant combien de temps est-elle accordée ?",
    ["1 an"],
    ["Carte avec photo", "Demande déposée à la caisse"],
    "Durée",
    "Premier retrait en main propre.",
    ("Assurance maladie · PUMa, C2S et AME", "https://www.ameli.fr"), saisie=unique("+1 an", "3 mois", "5 ans", "Durée du séjour")))
C(Carte("v70-059-46", "059-12", "sante-publique", "Aides sociales", "unique", 7,
    "Adulte handicapé : quelle prestation paie une aide humaine ou technique ?",
    ["PCH"],
    ["Demande à la MDPH", "Aménagement du logement"],
    "Santé publique",
    "Avant 60 ans, sauf exceptions.",
    ("Ministère de la Santé · Accès aux soins des personnes démunies", "https://sante.gouv.fr"), saisie=unique("+PCH", "RSA", "ASPA", "Prime d’activité")))
C(Carte("v70-059-47", "059-13", "sante-publique", "Précarité", "unique", 7,
    "Maladies mentales : quelle structure publique consulte sans avance de frais ?",
    ["CMP"],
    ["Centre de proximité, secteur", "Adultes ou enfants"],
    "Acteur",
    "Délais parfois longs.",
    ("Ministère de la Santé · Accès aux soins des personnes démunies", "https://sante.gouv.fr"), saisie=unique("+CMP", "Clinique privée", "Cabinet de secteur 2", "Centre thermal")))
C(Carte("v70-059-48", "059-13", "sante-publique", "Précarité", "unique", 7,
    "Consommation de drogues : quelle structure accueille anonymement et gratuitement ?",
    ["CSAPA"],
    ["Sevrage, substitution", "Tous produits"],
    "Acteur",
    "Le CAARUD vise la réduction des risques.",
    ("Ministère de la Santé · Accès aux soins des personnes démunies", "https://sante.gouv.fr"), saisie=unique("+CSAPA", "CIO", "ESAT", "CAMSP")))
C(Carte("v70-059-49", "059-15", "complications", "Précarité", "unique", 7,
    "Sans-abri et froid : quelle lésion des pieds est fréquente ?",
    ["Gelures"],
    ["Vaisseaux et macération", "Chaussures humides"],
    "Complication",
    "Réchauffer sans frotter.",
    ("Santé publique France · Inégalités sociales de santé", "https://www.santepubliquefrance.fr"), saisie=unique("+Gelures", "Hallux valgus", "Durillon", "Ongle incarné")))
C(Carte("v70-059-50", "059-16", "sante-publique", "Précarité", "unique", 7,
    "Loi « 100 % santé » : quels trois soins couvre-t-elle ?",
    ["Lunettes, dents, audition"],
    ["Reste à charge nul", "Complémentaire responsable"],
    "Cadre légal",
    "Depuis 2021 pour l’ensemble.",
    ("Santé publique France · Inégalités sociales de santé", "https://www.santepubliquefrance.fr"), saisie=unique("+Lunettes, dents, audition", "Vaccins, dentifrice, sport", "Cure, massage, yoga", "Chirurgie, IRM, scanner")))
C(Carte("v70-059-51", "059-16", "signes", "Précarité", "unique", 7,
    "Abandon de traitement chez un patient précaire : quelle question d’abord ?",
    ["Ses obstacles concrets"],
    ["Coût, transport, langue", "Sans jugement"],
    "Sémiologie",
    "Adapter l’ordonnance ensuite.",
    ("Santé publique France · Inégalités sociales de santé", "https://www.santepubliquefrance.fr"), saisie=unique("+Ses obstacles concrets", "Son niveau d’études", "Sa religion", "Son vote")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-059-52", "059-04", "sante-publique", "Précarité", "unique", 7,
    "Sans-abri : quel âge moyen au décès en France ?",
    ["Environ 49 ans"],
    ["Trente ans de moins", "Addictions, froid, violences"],
    "Repère",
    "Collectif Les Morts de la rue.",
    ("INSEE · Pauvreté et niveaux de vie", "https://www.insee.fr"), saisie=unique("+Environ 49 ans", "Environ 78 ans", "Environ 65 ans", "Environ 20 ans")))
