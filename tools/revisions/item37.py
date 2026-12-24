"""Item 37 · Interruption volontaire de grossesse."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNGOF = ("CNGOF · Recommandations pour la pratique clinique : interruption volontaire de grossesse (2016) ; référentiel du Collège, item 37", "https://www.cngof.fr")
CSP = ("Code de la santé publique, art. L. 2212-1 à L. 2212-11 (loi n° 2022-295 du 2 mars 2022)", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006171344")
DREES = ("DREES · Interruptions volontaires de grossesse : statistiques annuelles", "https://drees.solidarites-sante.gouv.fr")

LOT = Lot(items=[37], theme={37: "gyn"}, icone={37: "uterus"}, etiquette={37: "IVG"})
C = LOT.cartes.append

C(Carte("ivg-histoire", "37-01", "sante-publique", "Histoire de la loi sur l’IVG", "order", 2,
    "Classez ces étapes de l’histoire de l’IVG en France.",
    ["Neuwirth, 343, Bobigny, loi Veil"],
    ["1975", "Chronologie"],
    "Histoire",
    "1967 : loi Neuwirth (contraception). 1971 : Manifeste des 343 femmes déclarant avoir avorté. 1972 : procès de Bobigny (Gisèle Halimi). 17 janvier 1975 : loi Veil, dépénalisation pour 5 ans, définitive en 1979. 1982 : remboursement (loi Roudy). 1993 : délit d’entrave. 2001 : délai porté à 14 SA, mineures sans autorisation parentale. 2014 : suppression de la notion de « détresse ». 2022 : délai porté à 16 SA. 2024 : liberté de recourir à l’IVG inscrite dans la Constitution.",
    CSP, saisie=ordre("Loi Neuwirth sur la contraception", "Manifeste des 343", "Procès de Bobigny", "Loi Veil", "Remboursement de l’IVG")))
C(Carte("ivg-causes", "37-02", "etiologies", "Causes de grossesses non désirées", "multi", 1,
    "Causes de grossesses non désirées ?",
    ["Échec ou absence de contraception"],
    ["Observance", "Méthode"],
    "Causes",
    "Environ deux IVG sur trois surviennent chez des femmes qui utilisaient une contraception : oubli de pilule, mauvaise utilisation du préservatif, méthodes peu efficaces (retrait, abstinence périodique), méconnaissance de la contraception d’urgence, croyances erronées, difficultés d’accès (coût, mineures, précarité), changement de situation affective, violences sexuelles et conjugales.",
    CNGOF, saisie=multiple("+Oubli de pilule", "+Accident de préservatif", "+Méconnaissance de la contraception d’urgence", "+Violences sexuelles", "Contraception par DIU", "Stérilité supposée")))
C(Carte("ivg-nombre", "37-03", "sante-publique", "Nombre d’IVG en France", "single", 3,
    "Nombre annuel d’IVG en France ces dernières années ?",
    ["Environ 250 000"],
    ["DREES", "Tendance"],
    "Épidémiologie",
    "Environ 240 000 à 250 000 IVG par an en France (DREES : ≈ 243 000 en 2023, ≈ 251 000 en 2024), en hausse ces dernières années ; près de la moitié sont médicamenteuses hors établissement (cabinet, centre de santé), et les IVG médicamenteuses représentent ≈ 80 % du total.",
    DREES, saisie=unique("+Environ 250 000", "Environ 25 000", "Environ 80 000", "Environ 800 000")))
C(Carte("ivg-age", "37-04", "sante-publique", "Âge des femmes ayant recours à l’IVG", "single", 2,
    "Tranche d’âge avec le plus fort taux de recours à l’IVG ?",
    ["20 à 29 ans"],
    ["Taux", "Mineures"],
    "Âge",
    "Les taux de recours les plus élevés concernent les femmes de 20 à 29 ans (≈ 25 à 30 IVG pour 1 000 femmes) ; le recours des mineures est plus faible et en baisse. Les femmes de milieu défavorisé ont un recours plus fréquent.",
    DREES, saisie=unique("+20 à 29 ans", "15 à 17 ans", "35 à 39 ans", "40 à 49 ans")))
C(Carte("ivg-conditions", "37-05", "prises-en-charge", "Conditions légales de l’IVG", "multi", 1,
    "Conditions légales de l’IVG en France ?",
    ["Jusqu’à 16 SA, demande de la femme"],
    ["Délai", "Âge"],
    "Conditions",
    "Toute femme enceinte, majeure ou mineure, qui ne veut pas poursuivre sa grossesse peut demander une IVG, jusqu’à la fin de la 14e semaine de grossesse (16 SA). Aucun délai de réflexion n’est imposé. Entretien psychosocial obligatoire pour les mineures (proposé aux majeures) ; une mineure peut se passer du consentement parental si elle est accompagnée d’une personne majeure de son choix. Prise en charge à 100 %, anonymat possible pour les mineures. Clause de conscience possible, avec obligation d’informer et d’orienter sans délai. L’entrave à l’IVG est un délit.",
    CSP, saisie=multiple("+Possible jusqu’à 16 SA", "+Entretien psychosocial obligatoire pour une mineure", "+Prise en charge à 100 %", "+Mineure accompagnée d’un majeur de son choix", "Autorisation parentale", "Délai de réflexion de 7 jours")))
C(Carte("ivg-ancien", "37-05", "prises-en-charge", "Conditions légales de l’IVG", "sort", 3,
    "Règle de l’IVG : ancienne ou actuelle ?",
    ["Délai de 16 SA : actuelle"],
    ["2001", "2022"],
    "Ancien ou actuel",
    "Règles abandonnées : délai de 12 SA (jusqu’en 2001) puis de 14 SA (jusqu’en 2022), délai de réflexion de 7 jours (supprimé en 2016), délai de 48 h après l’entretien psychosocial (supprimé en 2022, chez la majeure comme chez la mineure), notion de « situation de détresse » (supprimée en 2014), autorisation parentale obligatoire pour les mineures (supprimée en 2001). Règles actuelles : 16 SA, IVG médicamenteuse jusqu’à 9 SA y compris en ville, IVG instrumentale réalisable par les sages-femmes, liberté constitutionnelle (2024).",
    CSP, saisie=tri("Ancienne", "Actuelle", a=["Délai de 14 SA", "Délai de réflexion de 7 jours", "Notion de situation de détresse"], b=["Délai de 16 SA", "IVG médicamenteuse en ville jusqu’à 9 SA", "Sages-femmes réalisant l’IVG instrumentale"])))
C(Carte("ivg-structures", "37-06", "prises-en-charge", "Structures de prise en charge", "multi", 2,
    "Où peut être réalisée une IVG ?",
    ["Établissement, centre de santé sexuelle, ville"],
    ["Ville", "Hôpital"],
    "Structures",
    "IVG instrumentale : établissements de santé publics ou privés (et certains centres de santé). IVG médicamenteuse : établissements de santé, centres de santé sexuelle (ex-centres de planification), centres de santé, cabinets de médecins ou sages-femmes libéraux ayant une convention avec un établissement, téléconsultation possible. Les établissements publics disposant d’une maternité ou de chirurgie ont l’obligation d’organiser l’IVG.",
    CSP, saisie=multiple("+Établissement de santé", "+Centre de santé sexuelle", "+Cabinet de sage-femme conventionné", "+Cabinet de médecin conventionné", "Pharmacie d’officine", "En CHU")))
C(Carte("ivg-etapes", "37-07", "prises-en-charge", "Étapes de la prise en charge", "order", 1,
    "Ordonnez les étapes de la prise en charge d’une IVG.",
    ["Demande, information, consentement, IVG, contrôle"],
    ["Consultations", "Contrôle"],
    "Étapes",
    "1) Première consultation : demande, information sur les méthodes et les risques, datation (échographie recommandée), proposition d’entretien psychosocial, dépistage des IST (Chlamydia, gonocoque), groupe sanguin et rhésus, discussion de la contraception. 2) Recueil du consentement écrit. 3) Réalisation de l’IVG (médicamenteuse ou instrumentale), prévention de l’allo-immunisation anti-D si rhésus négatif, au-delà de 12 SA (CNGOF 2024). 4) Consultation de contrôle 14 à 21 jours après (hCG ou échographie), vérification de la contraception.",
    CNGOF, saisie=ordre("Première consultation et information", "Consentement écrit", "Réalisation de l’IVG", "Anti-D si rhésus négatif, au-delà de 12 SA", "Consultation de contrôle à 2-3 semaines")))
C(Carte("ivg-techniques", "37-08", "medicaments", "Techniques d’IVG", "sort", 2,
    "Technique médicamenteuse ou instrumentale ?",
    ["Mifépristone puis misoprostol : médicamenteuse"],
    ["Aspiration", "Prostaglandine"],
    "Techniques",
    "IVG médicamenteuse (jusqu’à 9 SA en ville comme en établissement) : mifépristone (antiprogestérone) 200 mg, puis 24 à 48 h plus tard misoprostol (prostaglandine) par voie orale, buccale ou vaginale ; antalgiques prescrits. IVG instrumentale (jusqu’à 16 SA) : préparation cervicale (misoprostol ou mifépristone), dilatation puis aspiration endo-utérine sous anesthésie locale ou générale.",
    CNGOF, saisie=tri("Médicamenteuse", "Instrumentale", a=["Mifépristone", "Misoprostol 24 à 48 h après", "Jusqu’à 9 SA en ville"], b=["Aspiration endo-utérine", "Dilatation cervicale", "Possible jusqu’à 16 SA"])))
C(Carte("ivg-ci", "37-09", "medicaments", "Contre-indications des méthodes", "multi", 3,
    "Contre-indications de l’IVG médicamenteuse ?",
    ["Insuffisance surrénale, asthme sévère, suspicion de GEU"],
    ["Mifépristone", "Localisation"],
    "Contre-indications",
    "IVG médicamenteuse contre-indiquée en cas d’insuffisance surrénale chronique, d’asthme sévère non contrôlé, d’allergie à la mifépristone ou au misoprostol, de porphyrie héréditaire, de suspicion de grossesse extra-utérine ; prudence si troubles de l’hémostase, anticoagulants, anémie sévère, DIU en place (le retirer). IVG instrumentale : peu de contre-indications (anesthésiques), à adapter si malformation utérine ou trouble de l’hémostase.",
    CNGOF, saisie=multiple("+Insuffisance surrénale chronique", "+Asthme sévère non contrôlé", "+Suspicion de grossesse extra-utérine", "+Porphyrie héréditaire", "Âge inférieur à 18 ans", "Antécédent de césarienne")))
C(Carte("ivg-complications", "37-10", "complications", "Complications des IVG", "sort", 3,
    "Complication plutôt médicamenteuse ou instrumentale ?",
    ["Perforation utérine : instrumentale"],
    ["Échec", "Geste"],
    "Complications",
    "IVG médicamenteuse : échec avec grossesse évolutive (≈ 1 à 3 %), rétention, saignements prolongés, douleurs, hémorragie rare. IVG instrumentale : perforation utérine, déchirure cervicale, hémorragie, rétention, endométrite, synéchies, complications anesthésiques. Communes : infection, isolement Rh. L’IVG ne compromet pas la fertilité ultérieure et la mortalité est exceptionnelle.",
    CNGOF, saisie=tri("Plutôt médicamenteuse", "Plutôt instrumentale", a=["Grossesse évolutive", "Saignements prolongés"], b=["Perforation utérine", "Déchirure du col", "Synéchies", "Complication anesthésique"])))
C(Carte("ivg-contraception", "37-11", "prises-en-charge", "Contraception après IVG", "multi", 2,
    "Contraception après une IVG : vrais énoncés ?",
    ["Débuter immédiatement, selon le choix"],
    ["DIU", "Méthode immédiate"],
    "Contraception",
    "La contraception débute immédiatement : pilule le jour de la prise de misoprostol (ou le lendemain de l’aspiration), implant le jour de la mifépristone, DIU posé à la fin de l’aspiration ou à la visite de contrôle après une IVG médicamenteuse. Déterminants du choix : préférence de la femme, efficacité (méthodes de longue durée d’action si oublis), cause de l’échec précédent, contre-indications, vie affective, coût et accès. Contraception d’urgence à expliquer.",
    CNGOF, saisie=multiple("+Implant posable le jour de la mifépristone", "+DIU posable à la fin de l’aspiration", "+Choix guidé par la préférence de la femme", "+Analyse de la cause de l’échec", "Attendre le retour des règles", "DIU contre-indiqué après IVG")))
C(Carte("ivg-recidive", "37-12", "sante-publique", "Facteurs de risque de récidive", "multi", 3,
    "Facteurs de risque de récidive d’IVG ?",
    ["Jeune âge, précarité, contraception inadaptée"],
    ["Conjoint", "Méthode"],
    "Récidive",
    "Environ un tiers à 40 % des IVG sont des récidives. Facteurs de risque : jeune âge au premier recours, précarité, absence ou inadéquation de la contraception après l’IVG, violences (conjugales, sexuelles), partenaires multiples, difficultés d’accès aux soins, migration. Proposer une contraception efficace et un repérage systématique des violences.",
    CNGOF, saisie=multiple("+Jeune âge", "+Précarité", "+Violences conjugales", "+Contraception inadaptée après l’IVG", "Pose d’un DIU après l’IVG", "Niveau socio-économique élevé")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "ivg-causes": "edn-037-02-v58",
    "ivg-ci": "edn-037-09-v58",
    "ivg-histoire": "lot-037-01",
    "ivg-conditions": "lot-037-05",
    "ivg-structures": "lot-037-06",
    "ivg-etapes": "lot-037-07",
    "ivg-techniques": "lot-037-08",
    "ivg-complications": "lot-037-10",
    "ivg-contraception": "lot-037-11",
    "ivg-recidive": "lot-037-12"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("ivg-w-struct", "37-06", "sante-publique", "Structures de prise en charge des IVG", "single", 6,
    "IVG médicamenteuse en ville : professionnels habilités ?",
    ["Médecins et sages-femmes"],
    ["Ville", "Convention", "Cabinet"],
    "Professions autorisées",
    "IVG : établissements de santé, centres de santé sexuelle, et en ville (cabinet) pour l’IVG médicamenteuse par médecins et sages-femmes conventionnés ; IVG instrumentale possible en centre de santé.",
    CSP, saisie=unique("+Médecins et sages-femmes", "Pharmaciens", "Infirmiers", "Gynécologues hospitaliers dans un service agréé")))
C(Carte("ivg-w-etap", "37-07", "prises-en-charge", "Étapes de la prise en charge", "single", 6,
    "IVG : délai de réflexion obligatoire après la première consultation ?",
    ["Aucun depuis 2016"],
    ["Loi Santé", "Supprimé", "Consentement"],
    "Réforme",
    "Le délai de réflexion d’une semaine a été supprimé en 2016, celui de 48 h après l’entretien psychosocial en 2022 (entretien toujours obligatoire pour les mineures). IVG jusqu’à 14 semaines de grossesse (16 SA).",
    CSP, saisie=unique("+Aucun depuis 2016", "48 heures", "7 jours", "Un mois après la consultation de recueil")))
C(Carte("ivg-w-causes", "37-02", "etiologies", "Causes de grossesses non désirées", "single", 6,
    "Cause la plus fréquente de grossesse non désirée en France ?",
    ["Échec de contraception"],
    ["Oubli de pilule", "Paradoxe français", "Méthode utilisée"],
    "Méthode en cours",
    "Paradoxe français : forte couverture contraceptive mais 2/3 des grossesses non prévues surviennent sous contraception (oubli de pilule, préservatif mal utilisé). Autres : absence de contraception, violences.",
    DREES, saisie=unique("+Échec de contraception", "Désir d’enfant", "Stérilité", "Absence d’accès aux soins en zone rurale isolée")))
C(Carte("ivg-w-hist", "37-01", "sante-publique", "Histoire de la loi IVG", "single", 6,
    "Ministre ayant porté la loi de 1975 dépénalisant l’IVG ?",
    ["Simone Veil"],
    ["1975", "Santé", "Assemblée nationale"],
    "Ministre de la Santé",
    "Loi Veil du 17 janvier 1975 (provisoire, pérennisée en 1979) ; remboursement en 1982 ; délai étendu à 12 SG en 2001 puis 14 SG en 2022 ; liberté inscrite dans la Constitution en 2024.",
    CSP, saisie=unique("+Simone Veil", "Lucien Neuwirth", "Gisèle Halimi", "Marie-Claire Chevalier, accusée au procès de Bobigny")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("ivg-q-et1", "037-07", "methodologie", "IVG : contrôle", "single", 4,
    "IVG : délai de la consultation de contrôle ?",
    ["14 à 21 jours"],
    ["Vérification", "Suivi", "Échec"],
    "Contrôle",
    "Étapes : demande, information et proposition d’entretien psychosocial (obligatoire chez la mineure), consentement, IVG (médicamenteuse ou instrumentale), consultation de contrôle 14 à 21 jours après ; pas de délai de réflexion obligatoire depuis 2016 ; le délai de 48 h après l’entretien psychosocial a été supprimé en 2022.",
    CNGOF, saisie=unique("+14 à 21 jours", "24 heures", "3 mois", "6 mois et demi")))
C(Carte("ivg-q-et2", "037-07", "methodologie", "Mineure : entretien", "single", 5,
    "IVG chez une mineure : étape obligatoire ?",
    ["Entretien psychosocial"],
    ["Accompagnement", "Mineure", "Adulte référent"],
    "Étape",
    "L’entretien psychosocial est obligatoire chez la mineure (proposé chez la majeure) ; la mineure peut être accompagnée d’un adulte de son choix si elle souhaite garder le secret ; plus de délai minimal après cet entretien depuis la loi du 2 mars 2022.",
    CSP, saisie=unique("+Entretien psychosocial", "Autorisation des deux parents", "Échographie pelvienne", "Entretien avec un juge")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("ivg-h-str1", "037-06", "methodologie", "IVG : obligation des établissements", "truefalse", 5,
    "Structures de prise en charge des IVG : vrai ou faux ?",
    ["Établissement public avec maternité : obligation d’organiser"],
    ["Ville", "Centre de santé sexuelle"],
    "Organisation",
    "IVG en établissement de santé, en centre de santé sexuelle, et en ville (médicamenteuse par médecins et sages-femmes conventionnés). Les établissements publics disposant d’une maternité ou de chirurgie ont l’obligation d’organiser l’IVG.",
    CSP, saisie=vrai_faux("V Une sage-femme peut réaliser une IVG médicamenteuse en ville | Une sage-femme ne peut pas réaliser d’IVG médicamenteuse",
                          "V Un centre de santé sexuelle peut pratiquer des IVG | Un centre de santé sexuelle oriente vers l’hôpital pour une IVG",
                          "F Les établissements privés ont l’obligation d’organiser l’IVG | Les établissements publics avec maternité ont l’obligation d’organiser l’IVG")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("ivg-f-hist1", "037-01", "methodologie", "IVG : Constitution", "single", 5,
    "Année d’inscription de la liberté de recourir à l’IVG dans la Constitution ?",
    ["2024"],
    ["Révision", "Liberté"],
    "Histoire",
    "Histoire de l’IVG en France : loi Neuwirth (1967, contraception), Manifeste des 343 femmes déclarant avoir avorté (1971), procès de Bobigny (1972), loi Veil (1975), remboursement (1982), délai étendu à 12 SG en 2001 puis 14 SG en 2022, liberté inscrite dans la Constitution en 2024.",
    CSP, saisie=unique("+2024", "1975", "2001", "1982")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("ivg-e-cause1", "037-02", "sante-publique", "IVG sous contraception", "single", 4,
    "Proportion des IVG survenant sous contraception ?",
    ["Environ deux tiers"],
    ["Échec", "Observance", "France"],
    "Proportion",
    "Environ 2 IVG sur 3 surviennent chez des femmes utilisant une contraception (oubli de pilule, mauvaise utilisation du préservatif) : la cause principale est l’échec de contraception.",
    DREES, saisie=unique("+Environ deux tiers", "Environ 10 %", "Environ un quart", "Moins de 5 %")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("ivg-m-cond1", "037-05", "sante-publique", "Conditions de l’IVG", "truefalse", 5,
    "Conditions légales de l’IVG : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Délai", "Loi"],
    "Règles",
    "Toute femme qui ne veut pas poursuivre sa grossesse peut demander une IVG, jusqu’à la fin de la 14e semaine de grossesse (16 SA). Le délai de réflexion a été supprimé en 2022 pour les majeures (règles abandonnées : condition de détresse, délai obligatoire). Clause de conscience possible avec obligation d’orienter. L’entrave à l’IVG est un délit.",
    CSP, saisie=vrai_faux("V Le délai légal est la fin de la 14e semaine de grossesse | Le délai légal est la fin de la 12e semaine de grossesse", "V L’entrave à l’IVG est un délit | L’entrave à l’IVG est autorisée", "V Le médecin peut invoquer la clause de conscience | Le médecin ne peut pas invoquer de clause de conscience")))
C(Carte("ivg-m-cond2", "037-05", "seuils", "Délai légal d’IVG", "single", 4,
    "IVG : délai légal en SA ?",
    ["16 SA"],
    ["Grossesse", "2022"],
    "Délai",
    "Depuis 2022 : IVG possible jusqu’à la fin de la 14e semaine de grossesse, soit 16 SA.",
    CSP, saisie=unique("+16 SA", "12 SA", "22 SA", "9 SA")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("ivg-t-ci1", "037-09", "medicaments", "IVG médicamenteuse : précautions", "multiple", 4,
    "IVG médicamenteuse : contre-indications ou prudence ?",
    ["Allergie à la mifépristone", "Troubles de l’hémostase", "Insuffisance surrénale"],
    ["Misoprostol", "Anticoagulants"],
    "Contre-indications",
    "IVG médicamenteuse : peu de contre-indications ; allergie à la mifépristone ou au misoprostol, insuffisance surrénale chronique, asthme sévère non contrôlé ; prudence si troubles de l’hémostase ou anticoagulants. Méthode instrumentale à adapter si malformation utérine.",
    CNGOF, saisie=multiple("+Allergie à la mifépristone", "+Troubles de l’hémostase", "+Insuffisance surrénale", "Âge < 18 ans", "Antécédent de césarienne")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("ivg-o-epi1", "037-04", "sante-publique", "Épidémiologie de l’IVG", "truefalse", 3,
    "Recours à l’IVG en France, âge et méthode : vrai ou faux ?",
    ["Évaluer"],
    ["DREES", "Recours"],
    "Épidémiologie",
    "≈ 240 000 IVG par an, taux ≈ 15-17 pour 1 000 femmes de 15-49 ans (plus élevé chez les 20-29 ans, ≈ 25-30 ‰) ; taux plus bas chez les mineures ; recours plus fréquent en milieu défavorisé ; méthode médicamenteuse majoritaire.",
    DREES, saisie=vrai_faux("V Taux maximal entre 20 et 29 ans | Taux maximal chez les mineures", "V Méthode médicamenteuse majoritaire | Méthode chirurgicale majoritaire", "V Recours plus fréquent en milieu défavorisé | Recours plus fréquent en milieu favorisé")))
C(Carte("ivg-o-ctr1", "037-11", "prises-en-charge", "Contraception après IVG", "multiple", 3,
    "Contraception après IVG médicamenteuse : modalités ?",
    ["Pilule le jour du misoprostol", "Implant le jour de la mifépristone", "DIU dès l’expulsion confirmée"],
    ["Fertilité", "Reprise"],
    "Post-IVG",
    "La fertilité revient en ≈ 2 semaines : pilule dès le jour de la prise de misoprostol ; implant dès la mifépristone ; DIU lors de la visite de contrôle ou dès vacuité confirmée ; après aspiration, DIU posable au cours du geste. Méthodes de longue durée à proposer.",
    CNGOF, saisie=multiple("+Pilule le jour du misoprostol", "+Implant le jour de la mifépristone", "+DIU dès l’expulsion confirmée", "Attendre le retour de couches", "Abstinence pendant 3 mois")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("ivg-i-rec1", "037-12", "seuils", "Récidive d’IVG", "unique", 3,
    "Part des IVG qui sont des récidives ?",
    ["≈ un tiers à 40 %"],
    ["Répétition", "Contraception"],
    "Récidive",
    "Environ un tiers à 40 % des IVG sont des récidives ; facteurs : jeune âge au premier recours, précarité, difficultés d’accès aux soins et à la contraception, violences ; proposer une contraception efficace (LARC) et un repérage systématique des violences.",
    DREES, saisie=unique("+≈ un tiers à 40 %", "≈ 2 %", "≈ 10 %", "≈ 80 %")))
C(Carte("ivg-i-rec2", "037-12", "etiologies", "IVG répétées : facteurs de risque", "multiple", 3,
    "IVG répétées : facteurs de risque ?",
    ["Jeune âge au premier recours", "Difficultés d’accès aux soins", "Violences subies"],
    ["Récidive", "Prévention"],
    "Facteurs",
    "Facteurs de risque de récidive : jeune âge au premier recours, précarité, difficultés d’accès aux soins et à la contraception, violences ; prévention : contraception efficace et repérage des violences.",
    CNGOF, saisie=multiple("+Jeune âge au premier recours", "+Difficultés d’accès aux soins", "+Violences subies", "Contraception par implant", "Âge supérieur à 40 ans")))
C(Carte("ivg-i-med1", "037-08", "medicaments", "IVG médicamenteuse : protocole", "order", 3,
    "IVG médicamenteuse : étapes ?",
    ["Mifépristone orale", "Misoprostol 24-48 h après", "Contrôle de l’expulsion"],
    ["Antiprogestérone", "Prostaglandine"],
    "Protocole",
    "Mifépristone 200 mg per os (antiprogestérone), puis 24-48 h plus tard misoprostol (prostaglandine) par voie orale, buccale ou vaginale, antalgiques prescrits ; contrôle de l’efficacité (hCG ou échographie) 2 à 3 semaines après.",
    CNGOF, saisie=ordre("Mifépristone orale", "Misoprostol 24-48 h après", "Contrôle de l’expulsion")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("ivg-l-nb1", "037-03", "seuils", "Nombre d’IVG", "unique", 3,
    "France : nombre d’IVG par an (2024) ?",
    ["≈ 250 000"],
    ["Avortement", "Tendance"],
    "Ordre de grandeur",
    "≈ 243 000 IVG en 2023, ≈ 251 000 en 2024, en hausse ces dernières années. Les IVG médicamenteuses représentent ≈ 80 % du total, dont près de la moitié hors établissement (cabinet, centre de santé, téléconsultation).",
    DREES, saisie=unique("+≈ 250 000", "≈ 25 000", "≈ 600 000", "≈ 100 000")))
C(Carte("ivg-l-nb2", "037-03", "seuils", "IVG médicamenteuses", "truefalse", 3,
    "Épidémiologie de l’IVG en France : vrai ou faux ?",
    ["Évaluer"],
    ["Avortement", "Tendance"],
    "Épidémiologie",
    "Les IVG médicamenteuses représentent ≈ 80 % du total ; près de la moitié sont réalisées hors établissement (cabinet libéral, centre de santé). Le nombre d’IVG est en hausse ces dernières années.",
    DREES, saisie=vrai_faux("V ≈ 80 % médicamenteuses | ≈ 30 % médicamenteuses", "V Nombre en hausse récente | Nombre en baisse récente", "V Une part hors établissement | Réalisées en établissement de santé par obligation légale")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("ivg-a-cpl1", "037-10", "complications", "Complications de l’IVG", "truefalse", 2,
    "Complications de l’IVG : vrai ou faux ?",
    ["Évaluer"],
    ["Fertilité", "Rétention"],
    "Complications",
    "L’IVG ne compromet pas la fertilité ultérieure ; la mortalité est exceptionnelle. Complications : échec ou rétention (environ 1 à 3 %), douleurs, hémorragie rare, infection ; perforation utérine rare après IVG chirurgicale.",
    CNGOF, saisie=vrai_faux("V Fertilité ultérieure préservée | Fertilité ultérieure diminuée", "V Rétention possible | Rétention inconnue", "V Mortalité exceptionnelle | Mortalité de 1 %")))
C(Carte("ivg-a-cpl2", "037-10", "complications", "IVG médicamenteuse : complication", "unique", 3,
    "IVG médicamenteuse : complication la plus fréquente ?",
    ["Rétention ou échec"],
    ["Contrôle", "Grossesse"],
    "Complications",
    "Après IVG médicamenteuse, l’échec ou la rétention (environ 1 à 3 %) est la complication principale, d’où la visite de contrôle (hCG). L’hémorragie grave est rare, la perforation concerne la technique chirurgicale.",
    CNGOF, saisie=unique("+Rétention ou échec", "Perforation utérine", "Synéchie utérine", "Stérilité définitive")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("ivg-p-eta1", "037-07", "prises-en-charge", "Étapes de l’IVG", "order", 3,
    "IVG : ordonnez les étapes.",
    ["Consultation d’information", "Bilan et échographie", "Réalisation de l’IVG", "Visite de contrôle"],
    ["Grossesse", "Parcours"],
    "Parcours",
    "Consultation d’information (entretien psychosocial obligatoire pour la mineure), datation, groupe sanguin et échographie recommandée, réalisation (médicamenteuse ou instrumentale), discussion puis vérification de la contraception à la visite de contrôle.",
    CSP, saisie=ordre("Consultation d’information", "Bilan et échographie", "Réalisation de l’IVG", "Visite de contrôle")))
C(Carte("ivg-p-min1", "037-07", "prises-en-charge", "IVG chez la mineure", "unique", 3,
    "Mineure souhaitant garder le secret pour son IVG : possible ?",
    ["Oui, avec un adulte de son choix"],
    ["Adolescente", "Secret"],
    "Droit",
    "La mineure peut être accompagnée d’un adulte de son choix si elle souhaite garder le secret vis-à-vis des titulaires de l’autorité parentale ; l’entretien psychosocial est obligatoire, sans délai minimal avant l’IVG depuis la loi du 2 mars 2022.",
    CSP, saisie=unique("+Oui, avec un adulte de son choix", "Non, autorisation parentale requise", "Oui, après accord du juge", "Non avant 16 ans")))
C(Carte("ivg-p-bil1", "037-07", "biologie", "Bilan avant IVG", "unique", 3,
    "IVG à 14 SA : quelle analyse guide la prévention anti-D ?",
    ["Groupe sanguin rhésus"],
    ["Grossesse", "Prévention"],
    "Bilan",
    "Au-delà de 12 SA, le Rhésus décide de l’injection d’immunoglobulines anti-D dans les 72 heures. Avant 12 SA, le CNGOF ne recommande plus cette injection (2024).",
    CSP, saisie=unique("+Groupe sanguin rhésus", "Sérologie de la toxoplasmose", "Hémoglobine glyquée", "Bilan hépatique complet")))

# --- couverture 2026-12 (vague 26) ---

# --- couverture 2026-12 (vague 27) ---
C(Carte("ivg-s2-gnd1", "037-02", "sante-publique", "Grossesses non désirées : causes", "truefalse", 3,
    "Grossesses non prévues en France : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Contraception", "IVG"],
    "Causes",
    "Malgré une forte couverture contraceptive, environ deux IVG sur trois surviennent chez des femmes qui utilisaient une contraception : oubli de pilule, mauvaise utilisation du préservatif, méthodes peu efficaces (retrait, abstinence périodique), méthode inadaptée au mode de vie, changement de situation affective.",
    DREES, saisie=vrai_faux("V 2 IVG sur 3 sous contraception | 2 IVG sur 3 sans contraception", "V Abstinence périodique peu efficace | Abstinence périodique très efficace", "V Rupture affective : facteur | Situation affective sans effet")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("ivg-x2-ci1", "037-09", "prises-en-charge", "Contre-indications des méthodes d’IVG", "truefalse", 2,
    "Méthodes d’IVG : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Interruption"],
    "Méthode",
    "Peu de contre-indications : méthode médicamenteuse contre-indiquée en cas d’allergie à la mifépristone ou au misoprostol, insuffisance surrénale, asthme sévère non contrôlé, troubles de l’hémostase ou anticoagulants ; méthode instrumentale à adapter si malformation utérine, allergie aux anesthésiques.",
    CNGOF, saisie=vrai_faux("V Insuffisance surrénale : méthode médicamenteuse contre-indiquée | Insuffisance surrénale : méthode médicamenteuse préférée", "V Peu de contre-indications | Contre-indications nombreuses", "V Anticoagulants : prudence avec la méthode médicamenteuse | Anticoagulants : sans incidence")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("ivg-y2-rec1", "037-12", "prises-en-charge", "Prévention des IVG répétées", "multiple", 2,
    "IVG : prévenir une récidive ?",
    ["Contraception efficace dès l’IVG", "Repérage des violences", "Dépistage des IST"],
    ["Orthogénie", "Prévention"],
    "Récidive",
    "Facteurs de risque de récidive : jeune âge, partenaires multiples, précarité, violences, contraception inadaptée. Proposer une contraception efficace dès l’IVG (implant ou DIU posé le jour même), un repérage systématique des violences, un dépistage des IST.",
    CNGOF, saisie=multiple("+Contraception efficace dès l’IVG", "+Repérage des violences", "+Dépistage des IST", "Attendre les règles suivantes pour en parler", "Stérilisation systématique")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("ivg-a3-dat1", "037-01", "sante-publique", "Délai légal d’IVG en France", "unique", 1,
    "IVG : délai légal actuel en France ?",
    ["14 SG (16 SA)"],
    ["Avortement", "Loi"],
    "Délai",
    "Histoire : loi Neuwirth 1967, manifeste des 343 (1971), procès de Bobigny (1972), loi Veil 1975 ; délai étendu à 12 SG en 2001 (mineures sans autorisation parentale), suppression de la notion de « détresse » en 2014, délai porté à 14 SG (16 SA) en 2022 ; liberté inscrite dans la Constitution en 2024.",
    CSP, saisie=unique("+14 SG (16 SA)", "10 SG (12 SA)", "12 SG (14 SA)", "20 SG (22 SA)")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("ivg-b3-del1", "037-07", "sante-publique", "IVG : délai après l’entretien psychosocial", "unique", 3,
    "IVG : délai après l’entretien psychosocial ?",
    ["Aucune attente imposée"],
    ["Avortement", "Mineure"],
    "Délai",
    "Étapes : demande, information, consentement, entretien psychosocial (obligatoire chez la mineure, proposé chez la majeure), recueil du consentement, IVG, discussion de la contraception, consultation de contrôle à 14-21 jours ; plus de délai de réflexion obligatoire : le délai de 48 h après l’entretien psychosocial a été supprimé par la loi du 2 mars 2022, chez la majeure comme chez la mineure.",
    CSP, saisie=unique("+Aucune attente imposée", "48 heures", "7 jours", "15 jours")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("ivg-c3-tele1", "037-06", "sante-publique", "IVG : lieux", "multiple", 2,
    "IVG médicamenteuse : lieux et modalités possibles ?",
    ["Cabinet de sage-femme", "Téléconsultation", "Centre de santé sexuelle"],
    ["IVG", "Organisation"],
    "Lieux",
    "IVG : en établissement de santé, en centre de santé sexuelle, en ville (cabinet de médecin ou de sage-femme) pour la méthode médicamenteuse, téléconsultation possible ; instrumentale en établissement ou centre de santé.",
    CSP, saisie=multiple("+Cabinet de sage-femme", "+Téléconsultation", "+Centre de santé sexuelle", "Pharmacie d’officine sans prescripteur", "Vente libre sur internet")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("ivg-d3-caus1", "037-02", "sante-publique", "Grossesse non désirée : causes", "multiple", 2,
    "Grossesse non désirée sous contraception : causes ?",
    ["Oubli de pilule", "Méthode inadaptée au mode de vie", "Croyances erronées"],
    ["IVG", "Contraception"],
    "Causes",
    "Environ deux IVG sur trois surviennent chez des femmes qui utilisaient une contraception ; malgré une forte couverture contraceptive : oublis de pilule, mauvaise utilisation du préservatif, méthode inadaptée au mode de vie, croyances erronées, difficultés d’accès (coût, contraception d’urgence).",
    DREES, saisie=multiple("+Oubli de pilule", "+Méthode inadaptée au mode de vie", "+Croyances erronées", "Fertilité plus élevée sous pilule", "Absence totale d’accès à la contraception")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("ivg-e3-contr1", "037-11", "prises-en-charge", "Contraception après IVG", "multiple", 2,
    "Contraception après IVG : modalités ?",
    ["DIU posé pendant l’IVG instrumentale", "Implant dès la mifépristone", "Pilule le jour du misoprostol"],
    ["IVG", "Contraception"],
    "Modalités",
    "Contraception après IVG : abordée dès la consultation initiale, débutée immédiatement selon le choix de la femme ; IVG médicamenteuse : pilule ou patch le jour de la prise de misoprostol ou le lendemain, implant le jour de la mifépristone, DIU après vérification de la vacuité ; IVG instrumentale : DIU posé pendant l’intervention, pilule le jour même ou le lendemain.",
    CNGOF, saisie=multiple("+DIU posé pendant l’IVG instrumentale", "+Implant dès la mifépristone", "+Pilule le jour du misoprostol", "Attendre le retour de couches", "Abstinence obligatoire de 6 mois")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("ivg-g3-loi1", "037-01", "sante-publique", "IVG : étapes législatives", "order", 2,
    "Lois sur l’IVG en France : ordre chronologique.",
    ["Ordre"],
    ["Histoire", "Loi"],
    "Chronologie",
    "IVG en France : loi Neuwirth (1967, contraception), procès de Bobigny (1972), loi Veil (1975, dépénalisation provisoire, définitive en 1979), remboursement (loi Roudy 1982), délai porté à 12 SG (2001) puis 14 SG (2022), inscription dans la Constitution (2024).",
    DREES, saisie=ordre("Loi Neuwirth sur la contraception", "Loi Veil", "Remboursement de l’IVG", "Inscription dans la Constitution")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("ivg-h3-etap1", "037-07", "prises-en-charge", "IVG : bilan", "multiple", 2,
    "IVG : éléments de la prise en charge initiale ?",
    ["Datation de la grossesse", "Information sur les méthodes", "Dépistage de Chlamydia"],
    ["Femme", "Loi"],
    "Bilan",
    "IVG : information sur les méthodes, datation (échographie), groupe sanguin rhésus si le terme dépasse 12 SA (prévention anti-D), dépistage des IST (Chlamydia), discussion de la contraception ; entretien psychosocial proposé chez la majeure, obligatoire chez la mineure, qui peut être accompagnée d’un adulte de son choix.",
    CNGOF, saisie=multiple("+Datation de la grossesse", "+Information sur les méthodes", "+Dépistage de Chlamydia", "Sérologie de la toxoplasmose avant le geste", "Accord du conjoint")))
C(Carte("ivg-h3-min1", "037-07", "methodologie", "IVG de la mineure", "truefalse", 2,
    "IVG chez la mineure : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Mineure"],
    "Mineure",
    "IVG chez la mineure : la mineure peut être accompagnée d’un adulte de son choix si elle souhaite garder le secret vis-à-vis des titulaires de l’autorité parentale ; entretien psychosocial obligatoire chez la mineure, proposé chez la majeure.",
    CSP, saisie=vrai_faux("V Accompagnée d’un adulte de son choix | Accompagnée par un de ses parents", "V Entretien psychosocial proposé chez la majeure | Entretien psychosocial imposé chez la majeure", "F Accord parental exigé | Secret possible vis-à-vis des parents")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("ivg-n3-his1", "037-01", "sante-publique", "IVG : histoire de la loi", "order", 2,
    "Histoire de l’IVG en France : remettre les étapes dans l’ordre",
    ["Ordre"],
    ["Loi", "Droits"],
    "Histoire",
    "Manifeste des 343 femmes déclarant avoir avorté (1971), procès de Bobigny défendu par Gisèle Halimi (1972), loi Veil du 17 janvier 1975 (dépénalisation pour 5 ans, rendue définitive en 1979), remboursement (1982), délai étendu à 12 SG et mineures sans autorisation parentale en 2001, suppression de la notion de « détresse » en 2014, délai à 14 SG en 2022, liberté de recourir à l’IVG inscrite dans la Constitution en 2024.",
    CSP, saisie=ordre("Manifeste des 343", "Loi Veil", "Délai porté à 12 SG", "Inscription dans la Constitution")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("ivg-p3-dat1", "037-01", "sante-publique", "IVG : dates des lois", "match", 2,
    "IVG en France : relier chaque année à l’étape législative",
    ["Appariement"],
    ["Loi", "Histoire"],
    "Dates",
    "Histoire de l’IVG en France : Manifeste des 343 (1971), procès de Bobigny défendu par Gisèle Halimi (1972), loi Veil du 17 janvier 1975 (dépénalisation pour 5 ans), rendue définitive en 1979, remboursement en 1982, allongement du délai et accès des mineures sans autorisation parentale en 2001, suppression de la notion de « détresse » en 2014, délai à 14 SG en 2022, liberté de recourir à l’IVG inscrite dans la Constitution en 2024.",
    CSP, saisie=appariement(("1975", "Dépénalisation pour 5 ans"), ("1979", "Loi rendue définitive"), ("2001", "Mineures sans autorisation parentale"), ("2014", "Suppression de la notion de détresse"))))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-037-01", "037-06", "sante-publique", "IVG", "unique", 4,
    "IVG médicamenteuse : terme maximal en ville comme à l’hôpital ?",
    ["9 SA"],
    ["Mifépristone puis misoprostol", "Deux prises successives"],
    "Durée",
    "Depuis 2022, l’IVG médicamenteuse est possible jusqu’à 9 SA y compris en ville ; au-delà, méthode instrumentale jusqu’à 16 SA.",
    ("Code de la santé publique, art. L. 2212-1 à L. 2212-11 (loi n° 2022-295 du 2 mars 2022)", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006171344"), saisie=unique("+9 SA", "5 SA", "12 SA", "14 SA")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-037-02", "037-06", "sante-publique", "IVG", "unique", 6,
    "IVG instrumentale à l’hôpital : quel professionnel non médecin peut la pratiquer ?",
    ["Sage-femme"],
    ["Formation dédiée", "Loi de 2022"],
    "Acteur",
    "La loi du 2 mars 2022 a élargi l’accès à l’IVG.",
    ("Code de la santé publique, art. L. 2212-1 à L. 2212-11 (loi n° 2022-295 du 2 mars 2022)", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006171344"), saisie=unique("+Sage-femme", "Infirmier", "Aide-soignant", "Kinésithérapeute")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-037-03", "037-04", "sante-publique", "IVG", "unique", 6,
    "IVG : quelle part se fait par voie médicamenteuse aujourd’hui ?",
    ["Environ 3 sur 4"],
    ["En ville ou à l’hôpital", "Hausse continue"],
    "Proportion",
    "Elle est possible en ville jusqu’à 9 SA.",
    ("DREES · Interruptions volontaires de grossesse : statistiques annuelles", "https://drees.solidarites-sante.gouv.fr"), saisie=unique("+Environ 3 sur 4", "1 sur 10", "1 sur 3", "1 sur 20")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-037-04", "037-02", "sante-publique", "IVG", "unique", 7,
    "Contraception masculine naturelle par retrait : quel taux d’échec en pratique ?",
    ["≈ 20 % par an"],
    ["Préservatif : 13 à 15 %", "DIU : < 1 %"],
    "Santé publique",
    "Indice de Pearl réel, pas théorique.",
    ("DREES · Interruptions volontaires de grossesse : statistiques annuelles", "https://drees.solidarites-sante.gouv.fr"), saisie=unique("+≈ 20 % par an", "< 1 % par an", "≈ 2 % par an", "≈ 0,1 % par an")))
C(Carte("v70-037-05", "037-05", "sante-publique", "IVG", "unique", 7,
    "IVG en France : quelle méthode est la plus utilisée ?",
    ["Médicamenteuse"],
    ["Mifépristone puis misoprostol", "Ville ou hôpital"],
    "Santé publique",
    "Environ trois quarts des IVG.",
    ("Code de la santé publique, art. L. 2212-1 à L. 2212-11 (loi n° 2022-295 du 2 mars 2022)", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006171344"), saisie=unique("+Médicamenteuse", "Aspiration", "Dilatation-évacuation", "Hystérotomie")))
C(Carte("v70-037-06", "037-06", "sante-publique", "IVG", "unique", 7,
    "IVG instrumentale : dans quelles structures ?",
    ["Hôpitaux et centres autorisés"],
    ["Bloc ou salle dédiée", "Convention"],
    "Santé publique",
    "Médicamenteuse : aussi en ville.",
    ("Code de la santé publique, art. L. 2212-1 à L. 2212-11 (loi n° 2022-295 du 2 mars 2022)", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006171344"), saisie=unique("+Hôpitaux et centres autorisés", "Pharmacies", "Laboratoire", "Cabinet dentaire")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-037-07", "037-04", "sante-publique", "IVG", "unique", 7,
    "France : combien d’IVG par an ?",
    ["≈ 240 000"],
    ["Une naissance pour trois à quatre", "En hausse"],
    "Santé publique",
    "Délai : 14 semaines de grossesse.",
    ("DREES · Interruptions volontaires de grossesse : statistiques annuelles", "https://drees.solidarites-sante.gouv.fr"), saisie=unique("+≈ 240 000", "≈ 24 000", "≈ 800 000", "≈ 5 000")))
C(Carte("v70-037-08", "037-04", "sante-publique", "IVG", "unique", 7,
    "Sur sa vie, quelle proportion de femmes aura une IVG ?",
    ["Environ 1 sur 3"],
    ["France", "Toutes catégories sociales"],
    "Fréquence",
    "Souvent sous contraception.",
    ("DREES · Interruptions volontaires de grossesse : statistiques annuelles", "https://drees.solidarites-sante.gouv.fr"), saisie=unique("+Environ 1 sur 3", "1 sur 1 000", "1 sur 20", "9 sur 10")))
C(Carte("v70-037-09", "037-08", "prises-en-charge", "IVG", "unique", 7,
    "IVG chirurgicale : quelle technique au premier trimestre ?",
    ["Aspiration"],
    ["Préparation cervicale", "Anesthésie locale ou générale"],
    "Prise en charge",
    "Perforation : rare.",
    ("CNGOF · Recommandations pour la pratique clinique : interruption volontaire de grossesse (2016) ; référentiel du Collège, item 37", "https://www.cngof.fr"), saisie=unique("+Aspiration", "Curetage à la curette tranchante", "Déclenchement", "Hystéroscopie")))
C(Carte("v70-037-10", "037-09", "sante-publique", "IVG", "unique", 7,
    "IVG médicamenteuse et DIU en place : que faire d’abord ?",
    ["Retirer le DIU"],
    ["Localiser la grossesse", "Éliminer une GEU"],
    "Santé publique",
    "Échographie.",
    ("CNGOF · Recommandations pour la pratique clinique : interruption volontaire de grossesse (2016) ; référentiel du Collège, item 37", "https://www.cngof.fr"), saisie=unique("+Retirer le DIU", "Le laisser", "Attendre deux semaines", "Le remplacer")))
C(Carte("v70-037-11", "037-10", "complications", "IVG", "unique", 7,
    "IVG chirurgicale : quelle complication tardive donne une aménorrhée ?",
    ["Synéchies utérines"],
    ["Curetage appuyé", "Hystéroscopie"],
    "Repère",
    "Syndrome d’Asherman.",
    ("CNGOF · Recommandations pour la pratique clinique : interruption volontaire de grossesse (2016) ; référentiel du Collège, item 37", "https://www.cngof.fr"), saisie=unique("+Synéchies utérines", "Fibrome", "Endométriose", "Kyste de l’ovaire")))
C(Carte("v70-037-12", "037-11", "sante-publique", "IVG", "unique", 7,
    "Après une IVG : quand l’ovulation peut-elle reprendre ?",
    ["Dès le 8e jour"],
    ["Pilule dès le lendemain", "Contraception immédiate"],
    "Délai",
    "D’où l’urgence contraceptive.",
    ("CNGOF · Recommandations pour la pratique clinique : interruption volontaire de grossesse (2016) ; référentiel du Collège, item 37", "https://www.cngof.fr"), saisie=unique("+Dès le 8e jour", "Après 6 mois", "Après deux règles", "À J45 au plus tôt")))
C(Carte("v71-037-01", "037-06", "seuils", "Neuf semaines", "unique", 4,
    "Jusqu’à quel terme l’IVG médicamenteuse est-elle possible ?",
    ["9 SA"],
    ["Ville ou hôpital", "7 semaines de grossesse"],
    "Terme",
    "La voie instrumentale va jusqu’à 16 SA.",
    ("Code de la santé publique, art. L. 2212-1 à L. 2212-11 (loi n° 2022-295 du 2 mars 2022)", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006171344"), saisie=unique("+9 SA", "5 SA", "16 SA", "22 SA")))
C(Carte("v71-037-02", "037-06", "medicaments", "Deux comprimés", "unique", 5,
    "Quelle association provoque l’IVG médicamenteuse ?",
    ["Mifépristone et misoprostol"],
    ["24 à 48 heures d’écart", "Antalgique"],
    "Association",
    "Contrôle de l’efficacité entre J14 et J21.",
    ("Code de la santé publique, art. L. 2212-1 à L. 2212-11 (loi n° 2022-295 du 2 mars 2022)", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006171344"), saisie=unique("+Mifépristone et misoprostol", "Ocytocine et progestérone", "Ulipristal et œstradiol", "Méthotrexate et fer")))
C(Carte("v71-037-03", "037-06", "medicaments", "Grossesse arrêtée", "unique", 4,
    "Quels médicaments vident l’utérus après une grossesse arrêtée ?",
    ["Mifépristone et misoprostol"],
    ["Anti-progestérone puis prostaglandine", "36 à 48 heures d’écart"],
    "Association",
    "C’est la même association que pour une IVG médicamenteuse.",
    ("Code de la santé publique, art. L. 2212-1 à L. 2212-11 (loi n° 2022-295 du 2 mars 2022)", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006171344"), saisie=unique("+Mifépristone et misoprostol", "Ocytocine et fer", "Méthotrexate et folates", "Progestérone et œstradiol")))
C(Carte("v71-037-04", "037-04", "sante-publique", "Un chiffre à connaître", "unique", 1,
    "Santé des femmes en France : combien d’interruptions volontaires de grossesse chaque année ?",
    ["≈ 240 000"],
    ["Une grossesse sur quatre environ", "Majorité par voie médicamenteuse"],
    "Nombre",
    "La plupart sont médicamenteuses.",
    ("DREES · Interruptions volontaires de grossesse : statistiques annuelles", "https://drees.solidarites-sante.gouv.fr"), saisie=unique("+≈ 240 000", "≈ 24 000", "≈ 800 000", "≈ 2 400")))
C(Carte("v71-037-05", "037-11", "seuils", "Fertile sans attendre", "unique", 2,
    "IVG lundi dernier : quand une nouvelle ovulation est-elle possible ?",
    ["Dès le 8e jour"],
    ["Contraception commencée le jour même", "Avant les règles suivantes"],
    "Moment",
    "Une contraception se commence donc le jour même.",
    ("CNGOF · Recommandations pour la pratique clinique : interruption volontaire de grossesse (2016) ; référentiel du Collège, item 37", "https://www.cngof.fr"), saisie=unique("+Dès le 8e jour", "Après 3 mois", "Après le retour de couches", "Après 6 semaines")))
C(Carte("v71-037-06", "037-02", "seuils", "Un sur cinq", "unique", 6,
    "Coït interrompu : quelle part de grossesses la première année ?",
    ["Environ 20 %"],
    ["Indice de Pearl", "Utilisation courante"],
    "Part",
    "Utilisé parfaitement, il échoue encore dans environ 4 % des cas.",
    ("DREES · Interruptions volontaires de grossesse : statistiques annuelles", "https://drees.solidarites-sante.gouv.fr"), saisie=unique("+Environ 20 %", "Environ 0,3 %", "Environ 2 %", "Environ 80 %")))
C(Carte("v71-037-07", "037-05", "medicaments", "À la maison ou ailleurs", "unique", 6,
    "Neuf semaines d’aménorrhée, IVG demandée : quelle technique domine en France ?",
    ["La méthode médicamenteuse"],
    ["Mifépristone", "Misoprostol"],
    "Technique",
    "Elle représente plus de trois quarts des IVG.",
    ("Code de la santé publique, art. L. 2212-1 à L. 2212-11 (loi n° 2022-295 du 2 mars 2022)", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006171344"), saisie=unique("+La méthode médicamenteuse", "L’aspiration sous anesthésie locale", "Le curetage", "L’aspiration sous anesthésie générale")))
C(Carte("v71-037-08", "037-08", "prises-en-charge", "Une canule et du vide", "unique", 7,
    "IVG instrumentale sous anesthésie locale : quel geste vide l’utérus ?",
    ["Aspiration"],
    ["Canule souple", "Dilatation du col"],
    "Geste",
    "Une échographie peut vérifier la vacuité.",
    ("CNGOF · Recommandations pour la pratique clinique : interruption volontaire de grossesse (2016) ; référentiel du Collège, item 37", "https://www.cngof.fr"), saisie=unique("+Aspiration", "Curetage tranchant", "Hystérotomie", "Lavage au sérum")))
C(Carte("v71-037-09", "037-06", "sante-publique", "Où aspirer", "unique", 7,
    "Aspiration endo-utérine demandée pour une IVG : quels lieux la pratiquent ?",
    ["Hôpitaux et centres autorisés"],
    ["Convention signée", "Sages-femmes formées"],
    "Lieux",
    "Des centres de santé la proposent sous anesthésie locale.",
    ("Code de la santé publique, art. L. 2212-1 à L. 2212-11 (loi n° 2022-295 du 2 mars 2022)", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006171344"), saisie=unique("+Hôpitaux et centres autorisés", "Officines de pharmacie", "Domicile de la patiente", "Cabinets infirmiers")))
C(Carte("v71-037-10", "037-09", "prises-en-charge", "Avant les comprimés", "unique", 7,
    "Grossesse sur stérilet, IVG par mifépristone souhaitée : quel premier geste ?",
    ["Retirer le DIU"],
    ["Fils visibles", "Risque infectieux"],
    "Geste",
    "On élimine aussi une grossesse extra-utérine.",
    ("CNGOF · Recommandations pour la pratique clinique : interruption volontaire de grossesse (2016) ; référentiel du Collège, item 37", "https://www.cngof.fr"), saisie=unique("+Retirer le DIU", "Doser la prolactine", "Poser un second DIU", "Attendre dix jours")))
C(Carte("v71-037-11", "037-02", "sante-publique", "Deux femmes sur trois", "unique", 6,
    "Demandes d’IVG en France : quelle circonstance est la plus fréquente ?",
    ["Échec de contraception"],
    ["Oubli, rupture, retard", "Deux cas sur trois"],
    "Situation",
    "D’où l’intérêt d’expliquer la conduite en cas d’oubli.",
    ("DREES · Interruptions volontaires de grossesse : statistiques annuelles", "https://drees.solidarites-sante.gouv.fr"), saisie=unique("+Échec de contraception", "Désir de grossesse initial", "Viol", "Refus de toute méthode")))
C(Carte("v71-037-12", "037-01", "sante-publique", "Une loi, une date", "unique", 5,
    "Dépénalisation de l’IVG en France : de quelle année date la loi Veil ?",
    ["1975"],
    ["Après la loi Neuwirth", "Santé publique"],
    "Année",
    "La loi Neuwirth, sur la contraception, date de 1967.",
    ("Code de la santé publique, art. L. 2212-1 à L. 2212-11 (loi n° 2022-295 du 2 mars 2022)", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006171344"), saisie=unique("+1975", "1945", "1967", "1990")))
C(Carte("v71-037-13", "037-07", "sante-publique", "Le jour même", "unique", 6,
    "Deuxième consultation d’IVG : quel intervalle minimal la loi impose-t-elle après la première ?",
    ["Aucun"],
    ["Suppression en 2016", "Entretien psychosocial proposé"],
    "Intervalle",
    "Le consentement se recueille par écrit.",
    ("Code de la santé publique, art. L. 2212-1 à L. 2212-11 (loi n° 2022-295 du 2 mars 2022)", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006171344"), saisie=unique("+Aucun", "Deux jours", "Une semaine", "Dix jours")))
