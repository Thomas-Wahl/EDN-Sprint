"""Item 15 · Soins psychiatriques sans consentement."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNUP = ("Collège national des universitaires de psychiatrie (CNUP) · Référentiel de psychiatrie, item 15 Soins psychiatriques sans consentement", "https://www.asso-aesp.fr")
CSP = ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr")
CCIV = ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr")

LOT = Lot(items=[15], theme={15: "psy"}, icone={15: "ethics"}, etiquette={15: "Soins sans consentement"})
C = LOT.cartes.append

C(Carte("sdc-principes", "15-01", "prises-en-charge", "Principes des soins sans consentement", "truefalse", 2,
    "Soins psychiatriques sans consentement : vrai ou faux ?",
    ["Exception au consentement, contrôlée par le JLD"],
    ["Exception", "Droits"],
    "Principes",
    "Le consentement aux soins est la règle ; les soins sans consentement en sont l’exception, réservés aux troubles mentaux. Deux modes : soins à la demande d’un tiers ou en cas de péril imminent (SDT, SPI, décision du directeur d’établissement) et soins sur décision du représentant de l’État (SDRE, préfet). Ils peuvent prendre la forme d’une hospitalisation complète ou d’un programme de soins (ambulatoire). Le patient garde ses droits (information, recours, avocat, communication) ; le juge des libertés et de la détention (JLD) contrôle toute hospitalisation complète.",
    CSP, saisie=vrai_faux("V Ils ne concernent que les troubles mentaux | Ils concernent aussi les maladies somatiques isolées", "V Ils peuvent prendre la forme d’un programme de soins ambulatoire | Ils imposent une hospitalisation complète", "V Le patient conserve le droit de communiquer avec un avocat | Le patient perd le droit de communiquer avec un avocat", "F Le médecin traitant décide seul de l’admission | L’admission ne relève pas du seul médecin traitant", "F Ils permettent de traiter de force une pathologie somatique isolée | Ils ne permettent pas de traiter de force une pathologie somatique isolée")))
C(Carte("sdc-indication-sdt", "15-02", "prises-en-charge", "Indications des soins à la demande d’un tiers", "multi", 1,
    "Quelles conditions cumulatives justifient des soins à la demande d’un tiers ?",
    ["Consentement impossible, soins immédiats nécessaires"],
    ["Consentement", "Hospitalisation nécessaire"],
    "Indications SDT",
    "Conditions cumulatives (art. L3212-1) : troubles mentaux rendant impossible le consentement, et état mental imposant des soins immédiats assortis d’une surveillance médicale constante (hospitalisation complète) ou régulière (programme de soins). Exemples : mélancolie avec risque suicidaire refusant les soins, épisode maniaque, décompensation psychotique aiguë sans conscience des troubles. Un patient qui consent aux soins relève des soins libres, même s’il est gravement malade.",
    CSP, saisie=multiple("+Troubles mentaux rendant le consentement impossible", "+État imposant des soins immédiats", "+Surveillance médicale constante ou régulière", "Atteinte grave à l’ordre public", "Consentement donné mais fluctuant")))
C(Carte("sdc-choix-mode", "15-02", "prises-en-charge", "Choisir le mode de soins", "match", 2,
    "Associez chaque situation au mode de soins le plus adapté.",
    ["Patient dangereux pour autrui → SDRE"],
    ["Tiers", "Préfet"],
    "Choix du mode",
    "Patient qui accepte les soins : soins libres. Patient refusant, consentement impossible, avec un proche présent : SDT (SDTU si risque grave d’atteinte à l’intégrité du malade). Pas de tiers joignable et péril imminent : SPI. Troubles compromettant la sûreté des personnes ou portant gravement atteinte à l’ordre public : SDRE, sur arrêté préfectoral. Un détenu relève de l’article D398 du Code de procédure pénale (SDRE, en UHSA).",
    CSP, saisie=appariement(("Mélancolique qui accepte l’hospitalisation", "Soins libres"), ("Mélancolique refusant, épouse présente", "Soins à la demande d’un tiers"), ("Délirant refusant, aucun proche joignable, péril imminent", "Soins en cas de péril imminent"), ("Délirant ayant agressé un passant", "Soins sur décision du préfet"))))
C(Carte("sdc-certificats", "15-03", "methodologie", "Certificats selon le mode", "sort", 2,
    "Combien de certificats médicaux faut-il à l’admission ?",
    ["SDT classique → deux certificats"],
    ["Urgence", "Péril"],
    "Modalités de la loi de 2011",
    "SDT classique : demande manuscrite du tiers + 2 certificats circonstanciés de moins de 15 jours, le premier par un médecin n’exerçant pas dans l’établissement d’accueil. SDT en urgence (SDTU) : demande du tiers + 1 certificat (médecin de l’établissement possible). SPI : 1 certificat d’un médecin extérieur à l’établissement, sans tiers. SDRE : arrêté préfectoral sur 1 certificat d’un médecin n’exerçant pas dans l’établissement d’accueil. Puis certificats à 24 h et 72 h (période d’observation), contrôle du JLD avant 12 jours puis tous les 6 mois.",
    CSP, saisie=tri("Un seul certificat", "Deux certificats",
        a=["SDT en urgence", "Péril imminent", "SDRE"],
        b=["SDT classique"])))
C(Carte("sdc-delais", "15-03", "seuils", "Délai du contrôle par le JLD", "slider", 2,
    "Délai maximal du contrôle par le JLD après l’admission, en jours ?",
    ["12"],
    ["Avant", "Puis tous les 6 mois"],
    "Contrôle du JLD",
    "Toute hospitalisation complète sans consentement est contrôlée de plein droit par le juge des libertés et de la détention avant 12 jours (délai réduit de 15 à 12 jours par la loi de 2013), puis tous les 6 mois. L’audience a lieu à l’hôpital, le patient est assisté d’un avocat. Depuis 2022, le JLD contrôle aussi les mesures d’isolement (au-delà de 48 h) et de contention (au-delà de 24 h). Le patient peut saisir le JLD à tout moment.",
    CSP, saisie=curseur("Jours", 12, 3, 30, 1, "j")))
C(Carte("sdc-opp-def", "15-04", "prises-en-charge", "Hospitalisation d’un mineur", "single", 2,
    "Qui décide habituellement de l’hospitalisation psychiatrique d’un mineur ?",
    ["Titulaires de l’autorité parentale"],
    ["Parents", "Juge des enfants"],
    "Définition de l’OPP",
    "Un mineur n’est pas concerné par les SDT : son hospitalisation est demandée par les titulaires de l’autorité parentale (ou le tuteur), même si le mineur refuse (son avis est recherché). Si les parents s’y opposent ou sont absents alors que la santé ou la sécurité du mineur est gravement menacée, le juge des enfants (ou le procureur de la République en urgence) peut prendre une ordonnance de placement provisoire (OPP) dans un établissement psychiatrique (art. 375-9 du Code civil). Un mineur peut aussi relever d’un SDRE.",
    CCIV, saisie=unique("+Les titulaires de l’autorité parentale", "Un tiers via une SDT", "Le directeur", "Le médecin traitant")))
C(Carte("sdc-opp-indic", "15-05", "prises-en-charge", "Indications de l’OPP", "single", 2,
    "Adolescente suicidaire, parents refusant l’hospitalisation : quelle procédure ?",
    ["Ordonnance de placement provisoire"],
    ["Juge des enfants", "Danger"],
    "Indications de l’OPP",
    "L’OPP en psychiatrie est indiquée lorsqu’un mineur présente un trouble psychiatrique mettant gravement en danger sa santé ou sa sécurité (risque suicidaire, anorexie mentale sévère, décompensation psychotique) et que les titulaires de l’autorité parentale refusent les soins ou sont injoignables. Le médecin fait un signalement au procureur de la République, qui saisit le juge des enfants ou prend lui-même l’ordonnance en urgence. La SDT est impossible chez un mineur.",
    CCIV, saisie=unique("+Signalement pour OPP", "Soins à la demande d’un tiers", "Soins en cas de péril imminent", "Sortie contre avis médical")))
C(Carte("sdc-opp-danger", "15-05", "prises-en-charge", "Situations justifiant une OPP", "multi", 2,
    "Quelles situations peuvent justifier une OPP en psychiatrie chez un mineur ?",
    ["Danger grave, parents opposés aux soins"],
    ["Refus parental", "Danger"],
    "Indications de l’OPP",
    "Il faut un danger grave pour la santé ou la sécurité du mineur lié à un trouble psychiatrique, et une impossibilité d’obtenir l’accord parental (refus, absence, carence ou maltraitance). Une crise suicidaire avec parents favorables à l’hospitalisation ne nécessite aucune mesure judiciaire : les parents signent l’admission. Un simple désaccord sur un traitement ambulatoire sans danger grave ne justifie pas une OPP.",
    CCIV, saisie=multiple("+Anorexie mentale sévère, parents refusant l’hospitalisation", "+Crise suicidaire, parents injoignables", "+Décompensation psychotique, parents maltraitants", "Crise suicidaire, parents demandant l’hospitalisation", "Refus d’un traitement ambulatoire sans danger")))
C(Carte("sdc-opp-modalites", "15-06", "prises-en-charge", "Modalités de l’OPP en psychiatrie", "truefalse", 3,
    "Placement d’un mineur en psychiatrie par le juge : vrai ou faux ?",
    ["Avis médical extérieur, 15 jours renouvelables"],
    ["Avis médical", "Renouvellement"],
    "Modalités de l’OPP",
    "Le juge des enfants ne peut placer le mineur en établissement psychiatrique qu’au vu d’un avis médical circonstancié d’un médecin extérieur à l’établissement d’accueil. La durée est de 15 jours au plus, renouvelable après avis médical conforme d’un psychiatre de l’établissement, par périodes d’un mois au plus. Les parents conservent l’autorité parentale pour les actes non liés à la mesure. Conséquence : une mesure d’assistance éducative peut accompagner la sortie.",
    CCIV, saisie=vrai_faux("V Un avis médical d’un médecin extérieur à l’établissement est requis | Un avis médical n’est pas requis", "V La durée initiale est de 15 jours au plus | La durée initiale est de 6 mois", "V Le renouvellement se fait par périodes d’un mois au plus | Le renouvellement se fait par périodes d’un an", "F Les parents perdent l’autorité parentale | Les parents conservent l’autorité parentale", "F Deux demandes de tiers sont nécessaires | Aucune demande de tiers n’est nécessaire")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "sdc-indication-sdt": "edn-015-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("sdc-v-sdre", "015-02", "sante-publique", "Soins sans consentement", "single", 5,
    "Patient délirant menaçant ses voisins, refusant les soins : mode d’admission ?",
    ["Soins sur décision du représentant de l’État"],
    ["Ordre public", "Préfet", "Sûreté"],
    "Danger pour autrui",
    "SDRE (préfet, ou maire en cas de danger imminent) : troubles mentaux nécessitant des soins et compromettant la sûreté des personnes ou portant atteinte de façon grave à l’ordre public. SDT : consentement impossible et soins immédiats avec surveillance constante. Contrôle du juge des libertés avant 12 jours.",
    CSP, saisie=unique("+Soins sur décision du représentant de l’État", "Soins à la demande d’un tiers selon la procédure classique", "Soins libres avec surveillance renforcée en service fermé", "Soins pour péril imminent sans tiers disponible")))
C(Carte("sdc-v-opp", "015-05", "sante-publique", "Ordonnance de placement provisoire", "single", 5,
    "Qui prononce une ordonnance de placement provisoire pour un mineur ?",
    ["Juge des enfants"],
    ["Magistrat", "Mineur", "Urgence"],
    "Protection de l’enfance",
    "L’OPP est prononcée par le juge des enfants (ou le procureur de la République en urgence) quand un mineur est en danger et que les titulaires de l’autorité parentale s’opposent aux soins indispensables ; elle permet son hospitalisation. Le mineur ne relève pas des SDT/SDRE sauf exceptions (SDRE possible).",
    CCIV, saisie=unique("+Juge des enfants", "Directeur de l’établissement de soins", "Médecin psychiatre de garde", "Président du conseil départemental")))
C(Carte("sdc-w-ind1", "015-02", "methodologie", "Indications des soins sans consentement", "single", 6,
    "Soins psychiatriques à la demande d’un tiers : deux conditions cumulatives ?",
    ["Consentement impossible, soins immédiats"],
    ["Troubles mentaux", "Surveillance", "Tiers"],
    "Critères légaux",
    "SDT (art. L3212-1 CSP) : troubles mentaux rendant impossible le consentement, et état imposant des soins immédiats assortis d’une surveillance médicale constante ou régulière. SDRE (représentant de l’État) : troubles compromettant la sûreté des personnes ou portant atteinte de façon grave à l’ordre public.",
    CSP, saisie=unique("+Consentement impossible, soins immédiats", "Diagnostic de schizophrénie", "Demande de l’employeur", "Refus de soins d’un patient lucide")))
C(Carte("sdc-w-ind2", "015-02", "methodologie", "Indications des soins sans consentement", "single", 6,
    "Danger imminent pour la sûreté des personnes : autorité de l’arrêté provisoire ?",
    ["Le maire"],
    ["Urgence", "Notoriété publique", "24 heures"],
    "Mesure provisoire",
    "SDRE : arrêté du préfet sur certificat médical circonstancié. En cas de danger imminent pour la sûreté des personnes, le maire (à Paris, les commissaires de police) peut prendre des mesures provisoires, à confirmer par le préfet dans les 48 heures.",
    CSP, saisie=unique("+Le maire", "Le juge des enfants", "Le directeur de l’hôpital", "Le médecin traitant du patient")))
C(Carte("sdc-w-opp1", "015-05", "methodologie", "Ordonnance de placement provisoire", "single", 6,
    "Adolescent en danger, parents refusant une hospitalisation nécessaire : procédure ?",
    ["Ordonnance de placement provisoire"],
    ["Juge des enfants", "Procureur", "Protection"],
    "Mineur",
    "Mineur : l’hospitalisation est décidée par les titulaires de l’autorité parentale. En cas de refus des parents mettant l’enfant en danger : signalement au procureur, qui peut prendre une ordonnance de placement provisoire (puis juge des enfants), y compris en établissement psychiatrique.",
    CCIV, saisie=unique("+Ordonnance de placement provisoire", "Soins à la demande d’un tiers", "Décision du médecin sans les parents", "Hospitalisation libre contre l’avis des parents")))
C(Carte("sdc-w-opp2", "015-05", "methodologie", "Ordonnance de placement provisoire", "single", 6,
    "OPP en psychiatrie : condition médicale requise ?",
    ["Avis médical circonstancié"],
    ["Psychiatre", "Établissement", "Certificat"],
    "Pièce médicale",
    "Placement d’un mineur en établissement psychiatrique (art. 375-9 Code civil) : décision du juge des enfants (ou du procureur en urgence) après avis médical circonstancié d’un médecin extérieur à l’établissement ; durée limitée (15 jours, renouvelable 1 mois).",
    CCIV, saisie=unique("+Avis médical circonstancié", "Accord écrit des deux parents", "Accord de l’enfant", "Avis médical du généraliste par téléphone")))
C(Carte("sdc-w-opp3", "015-06", "methodologie", "Modalités de l’OPP", "single", 6,
    "OPP en établissement psychiatrique : durée initiale maximale ?",
    ["15 jours"],
    ["Renouvellement", "Juge", "Mesure provisoire"],
    "Durée",
    "La mesure de placement d’un mineur en établissement psychiatrique est d’une durée de 15 jours au plus, renouvelable par périodes d’un mois après nouvel avis médical ; les parents gardent l’autorité parentale sauf décision contraire.",
    CCIV, saisie=unique("+15 jours", "72 heures", "6 mois", "Jusqu’à la majorité de l’enfant")))
C(Carte("sdc-w-princ", "015-01", "methodologie", "Principes des soins sans consentement", "single", 6,
    "Soins sans consentement : contrôle systématique par le juge ?",
    ["Oui, par le JLD avant 12 jours"],
    ["Liberté individuelle", "Audience", "Contrôle"],
    "Garantie",
    "Principes : soins libres en priorité ; soins sans consentement exceptionnels, proportionnés ; information du patient, droits (avocat, recours) ; contrôle systématique par le juge des libertés et de la détention avant le 12e jour puis tous les 6 mois ; période d’observation de 72 h avec certificats de 24 h et 72 h.",
    CSP, saisie=unique("+Oui, par le JLD avant 12 jours", "Non, décision médicale", "Oui, par le préfet à 6 mois", "Demande de la famille")))
C(Carte("sdc-w-def", "015-04", "maladies", "Ordonnance de placement provisoire", "single", 6,
    "Ordonnance de placement provisoire : définition ?",
    ["Mesure judiciaire de protection"],
    ["Juge", "Danger", "Assistance éducative"],
    "Définition",
    "OPP : mesure judiciaire d’assistance éducative, prise en urgence par le procureur ou le juge des enfants, confiant provisoirement un mineur en danger à un tiers, un service ou un établissement, y compris un établissement de soins.",
    CCIV, saisie=unique("+Mesure judiciaire de protection", "Admission administrative en urgence", "Sanction pénale", "Décision médicale du chef de service")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("sdc-x-op1", "015-05", "sante-publique", "Hospitalisation psychiatrique du mineur", "truefalse", 5,
    "Mineur hospitalisé en psychiatrie : vrai ou faux ?",
    ["Vrai"],
    ["Parents", "Admission", "Exceptions"],
    "Cadre légal",
    "Chez le mineur, l’hospitalisation en psychiatrie est décidée par les titulaires de l’autorité parentale, qui signent l’admission ; le mineur ne relève pas des soins sans consentement (SDT/SDRE) sauf exceptions.",
    CSP, saisie=vrai_faux("V Les parents signent l’admission | Le mineur signe lui-même son admission",
                         "V Le mineur ne relève pas des SDT sauf exceptions | Le mineur relève des SDT comme l’adulte",
                         "V L’hospitalisation est décidée par l’autorité parentale | L’hospitalisation est décidée par le directeur de l’hôpital")))
C(Carte("sdc-x-op2", "015-05", "sante-publique", "Ordonnance de placement provisoire", "order", 5,
    "Mineur en danger, parents opposés à une hospitalisation nécessaire : ordonne la procédure.",
    ["Signalement au procureur"],
    ["Justice", "Urgence", "Juge"],
    "Procédure",
    "Le médecin fait un signalement au procureur de la République, qui peut prendre lui-même une ordonnance de placement provisoire en urgence ; le juge des enfants statue ensuite. Le placement en établissement psychiatrique (article 375-9 du Code civil) exige un avis médical circonstancié d’un médecin extérieur à l’établissement.",
    CCIV, saisie=ordre("Signalement au procureur", "Ordonnance de placement provisoire en urgence", "Saisine du juge des enfants")))
C(Carte("sdc-x-op3", "015-05", "sante-publique", "Ordonnance de placement provisoire", "single", 6,
    "OPP en établissement psychiatrique : auteur de l’avis médical requis ?",
    ["Médecin extérieur à l’établissement"],
    ["Indépendance", "Circonstancié", "375-9"],
    "Condition",
    "Le placement d’un mineur en établissement psychiatrique par le juge (article 375-9 du Code civil) se fait après avis médical circonstancié d’un médecin extérieur à l’établissement d’accueil.",
    CCIV, saisie=unique("+Médecin extérieur à l’établissement", "Psychiatre de l’établissement", "Médecin traitant de la famille", "Directeur de l’hôpital")))
C(Carte("sdc-x-op4", "015-05", "sante-publique", "Ordonnance de placement provisoire", "sort", 5,
    "Range chaque situation : OPP justifiée ou non ?",
    ["Trouble psychiatrique grave et refus parental"],
    ["Péril", "Désaccord"],
    "Indications",
    "L’OPP en psychiatrie est indiquée lorsqu’un mineur présente un trouble psychiatrique mettant gravement en danger sa santé ou sa sécurité, avec impossibilité d’obtenir l’accord parental. Un simple désaccord sur un traitement ambulatoire sans danger grave ne la justifie pas.",
    CNUP, saisie=tri("Justifiée", "Non justifiée", a=("Trouble psychiatrique grave et refus parental", "Risque suicidaire majeur, parents injoignables"), b=("Désaccord sur un traitement ambulatoire", "Refus parental d’une psychothérapie sans danger"))))

# --- couverture 2026-12 (vague 8) ---
C(Carte("sdc-h-loi1", "015-03", "methodologie", "SDRE : certificat", "single", 5,
    "Soins sur décision du représentant de l’État : certificat initial ?",
    ["Un médecin extérieur à l’établissement"],
    ["Préfet", "Ordre public"],
    "Procédure",
    "SDRE : arrêté préfectoral sur 1 certificat d’un médecin n’exerçant pas dans l’établissement d’accueil (troubles compromettant la sûreté des personnes ou l’ordre public). SDT classique : demande d’un tiers et 2 certificats. Toute hospitalisation complète sans consentement est contrôlée de plein droit par le JLD avant 12 jours.",
    CSP, saisie=unique("+Un médecin extérieur à l’établissement", "Deux psychiatres de l’établissement", "Le médecin traitant et un membre de la famille", "Le maire de la commune et un psychiatre de garde")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("sdc-b-opp1", "015-06", "sante-publique", "OPP et autorité parentale", "single", 4,
    "Ordonnance de placement provisoire : autorité parentale ?",
    ["Conservée, sauf décision contraire"],
    ["Juge des enfants", "Placement"],
    "Droits",
    "Ordonnance de placement provisoire (procureur ou juge des enfants) : confie le mineur à un service ou un établissement, par exemple l’hôpital, malgré l’opposition des parents ; les parents gardent l’autorité parentale sauf décision contraire, pour les actes non usuels ; le juge statue ensuite sur l’assistance éducative ; une mesure d’assistance éducative peut accompagner la sortie.",
    CCIV, saisie=unique("+Conservée, sauf décision contraire", "Retirée définitivement aux deux parents", "Transférée au directeur de l’hôpital", "Transférée au médecin du service")))
C(Carte("sdc-b-opp2", "015-06", "sante-publique", "Autorité de l’OPP", "single", 5,
    "OPP en urgence : autorité qui la prononce ?",
    ["Procureur de la République"],
    ["Urgence", "Juge des enfants"],
    "Autorité",
    "En urgence, le procureur prend l’OPP et saisit le juge des enfants dans les 8 jours.",
    CCIV, saisie=unique("+Procureur de la République", "Directeur de l’établissement de santé", "Préfet du département", "Président du conseil de l’Ordre")))
C(Carte("sdc-b-opp3", "015-06", "sante-publique", "Sortie après OPP", "single", 5,
    "Sortie d’un enfant hospitalisé sous OPP : mesure possible ?",
    ["Assistance éducative"],
    ["Juge des enfants", "Suivi"],
    "Suite",
    "Le juge des enfants peut ordonner une mesure d’assistance éducative (en milieu ouvert ou placement) à la sortie.",
    CCIV, saisie=unique("+Assistance éducative", "Hospitalisation sans consentement", "Mise sous tutelle des parents", "Sauvegarde de justice de l’enfant")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("sdc-n-opp1", "015-04", "sante-publique", "Ordonnance de placement provisoire", "single", 4,
    "OPP en urgence : qui peut la prendre ?",
    ["Le procureur de la République"],
    ["Juge des enfants", "Urgence"],
    "Autorité",
    "Ordonnance de placement provisoire : décision judiciaire confiant provisoirement un mineur en danger à un tiers (ASE, établissement, proche), prise par le juge des enfants ou le procureur de la République en urgence (article 375-5 du Code civil) quand la sécurité du mineur est gravement menacée ; elle peut imposer une hospitalisation même si le mineur ou les parents refusent.",
    CCIV, saisie=unique("+Le procureur de la République", "Le médecin hospitalier", "Le maire", "Le directeur de l’établissement scolaire")))
C(Carte("sdc-n-opp2", "015-04", "sante-publique", "Indication de l’OPP", "single", 5,
    "OPP : condition ?",
    ["Sécurité du mineur gravement menacée"],
    ["Danger", "Parents"],
    "Condition",
    "L’OPP est prise quand la sécurité du mineur est gravement menacée (maltraitance, refus de soins vitaux par les parents) ; elle s’applique même si le mineur refuse.",
    CNUP, saisie=unique("+Sécurité du mineur gravement menacée", "Absence scolaire", "Demande de l’enfant", "Conflit parental")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("sdc-t-prin1", "015-01", "prises-en-charge", "Soins sans consentement", "truefalse", 4,
    "Soins sans consentement : priorité, décideur et délai du juge ?",
    ["Évaluer"],
    ["Tiers", "Préfet"],
    "Principes",
    "Soins libres en priorité ; sinon soins à la demande d’un tiers (décision du directeur d’établissement) ou sur décision du représentant de l’État ; période d’observation de 72 h avec certificats de 24 h et 72 h ; contrôle du juge des libertés avant 12 jours.",
    CSP, saisie=vrai_faux("V Soins libres en priorité | Hospitalisation sous contrainte en priorité", "V Admission SDT décidée par le directeur | Admission SDT décidée par le juge", "V Contrôle du juge avant 12 jours | Contrôle du juge avant 30 jours")))
C(Carte("sdc-t-prin2", "015-01", "prises-en-charge", "Période d’observation", "match", 4,
    "Soins sans consentement : certificats ?",
    ["Appariement"],
    ["Observation", "Délai"],
    "Calendrier",
    "Admission : certificat(s) initial(aux) ; certificat de 24 h et de 72 h (période d’observation) ; avis motivé avant le contrôle du juge (12 jours) ; puis certificats mensuels.",
    CSP, saisie=appariement(("Fin du 1er jour", "Certificat de 24 h"), ("Fin d’observation", "Certificat de 72 h"), ("Avant 12 jours", "Contrôle du juge"))))

# --- couverture 2026-12 (vague 22) ---
C(Carte("sdc-c-ind1", "015-02", "prises-en-charge", "SDRE", "multiple", 3,
    "Soins psychiatriques sur décision du représentant de l’État : conditions ?",
    ["Sûreté des personnes compromise", "Atteinte grave à l’ordre public", "Certificat circonstancié"],
    ["Préfet", "Contrainte"],
    "SDRE",
    "SDRE : troubles mentaux nécessitant des soins et compromettant la sûreté des personnes ou portant atteinte de façon grave à l’ordre public ; arrêté du préfet sur certificat médical circonstancié d’un psychiatre non exerçant dans l’établissement d’accueil.",
    CSP, saisie=multiple("+Sûreté des personnes compromise", "+Atteinte grave à l’ordre public", "+Certificat circonstancié", "Demande de la famille", "Accord du patient")))
C(Carte("sdc-c-ind2", "015-02", "prises-en-charge", "Soins sans consentement selon la situation", "match", 4,
    "Situation et cadre légal : appariez.",
    ["Appariement"],
    ["Psychiatrie", "Contrainte"],
    "Modalités",
    "Décompensation psychotique sans conscience des troubles, tiers présent : SDT. Pas de tiers et risque grave d’atteinte à l’intégrité du malade : SPPI (péril imminent). Danger pour la sûreté des personnes : SDRE. Détenu : article D398 du Code de procédure pénale (UHSA).",
    CSP, saisie=appariement(("Tiers disponible", "SDT"), ("Péril imminent sans tiers", "SPPI"), ("Ordre public menacé", "SDRE"), ("Personne détenue", "Article D398"))))
C(Carte("sdc-c-ind3", "015-02", "prises-en-charge", "SDTU", "unique", 4,
    "Soins à la demande d’un tiers en urgence : certificats nécessaires ?",
    ["Un seul certificat"],
    ["Urgence", "Tiers"],
    "Procédure",
    "La SDTU est réservée au risque grave d’atteinte à l’intégrité du malade : un seul certificat médical, qui peut émaner d’un médecin de l’établissement d’accueil, au lieu de deux en SDT classique.",
    CSP, saisie=unique("+Un seul certificat", "Deux certificats", "Trois certificats", "Avis du juge préalable")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("sdc-p-mod1", "015-03", "prises-en-charge", "SDT classique", "multiple", 3,
    "Soins à la demande d’un tiers classiques : pièces nécessaires ?",
    ["Demande manuscrite du tiers", "Deux certificats circonstanciés"],
    ["Psychiatrie", "Consentement"],
    "Procédure",
    "SDT classique : demande manuscrite du tiers et 2 certificats circonstanciés de moins de 15 jours, le premier par un médecin n’exerçant pas dans l’établissement d’accueil. SDT urgente : demande du tiers et 1 certificat.",
    CSP, saisie=multiple("+Demande manuscrite du tiers", "+Deux certificats circonstanciés", "Arrêté du préfet", "Accord du juge avant l’admission")))
C(Carte("sdc-p-mod2", "015-03", "seuils", "Contrôle par le juge", "unique", 3,
    "Hospitalisation complète sans consentement : contrôle du juge avant quel délai ?",
    ["12 jours"],
    ["Psychiatrie", "Libertés"],
    "Délai",
    "Toute hospitalisation complète sans consentement est contrôlée de plein droit par le juge des libertés et de la détention avant 12 jours (délai réduit de 15 à 12 jours par la loi de 2013).",
    CSP, saisie=unique("+12 jours", "72 heures", "1 mois", "6 mois")))
C(Carte("sdc-p-mod3", "015-03", "prises-en-charge", "SDRE", "unique", 4,
    "Soins sur décision du représentant de l’État : décision prise par ?",
    ["Arrêté préfectoral"],
    ["Psychiatrie", "Ordre public"],
    "Procédure",
    "SDRE : arrêté préfectoral sur 1 certificat d’un médecin n’exerçant pas dans l’établissement d’accueil, pour troubles compromettant la sûreté des personnes ou portant atteinte grave à l’ordre public.",
    CSP, saisie=unique("+Arrêté préfectoral", "Décision du directeur de l’hôpital", "Ordonnance du juge des enfants", "Demande de la famille")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("sdc-w2-opp1", "015-04", "sante-publique", "Ordonnance de placement provisoire", "truefalse", 3,
    "Placement provisoire d’un mineur en danger : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Juge", "Enfant"],
    "Article 375-5",
    "OPP : décision judiciaire confiant provisoirement un mineur en danger à un tiers (établissement, service), article 375-5 du Code civil. Le procureur (ou le juge des enfants) peut prendre une ordonnance de placement provisoire, par exemple en cas de refus de soins vitaux par les parents ; elle peut imposer une hospitalisation et s’applique même si le mineur refuse.",
    CCIV, saisie=vrai_faux("V Décision judiciaire | Décision administrative du maire", "V Prise par le procureur en urgence | Prise par le chef de service", "V Applicable si le mineur refuse | Suspendue si le mineur refuse")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("sdc-z2-spi1", "015-03", "prises-en-charge", "Soins psychiatriques sur décision du préfet", "truefalse", 2,
    "Soins sur décision du représentant de l’État : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Préfet", "Psychiatrie"],
    "SDRE",
    "SDRE : troubles mentaux nécessitant des soins et compromettant la sûreté des personnes ou portant atteinte de façon grave à l’ordre public ; certificat d’un psychiatre n’exerçant pas dans l’établissement d’accueil, arrêté préfectoral ; certificats à 24 h et 72 h ; contrôle de plein droit par le juge avant 12 jours (délai réduit de 15 à 12 jours en 2013).",
    CSP, saisie=vrai_faux("V Atteinte grave à l’ordre public | Simple refus de soins", "V Certificats à 24 h et 72 h | Certificat unique à J8", "V Délai du juge réduit à 12 jours en 2013 | Délai du juge porté à 30 jours en 2013")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("sdc-c3-opp1", "015-06", "sante-publique", "OPP : saisine", "unique", 3,
    "OPP en urgence par le procureur : délai pour saisir le juge des enfants ?",
    ["8 jours"],
    ["Mineur", "Justice"],
    "Délai",
    "Ordonnance de placement provisoire : en urgence, le procureur confie le mineur à un service (par exemple l’hôpital), malgré l’opposition des parents, et saisit le juge des enfants dans les 8 jours ; le juge statue ensuite sur l’assistance éducative ; OPP en psychiatrie : 15 jours renouvelables, avis médical extérieur.",
    CSP, saisie=unique("+8 jours", "48 heures", "1 mois", "3 mois")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("sdc-i3-loi1", "015-03", "methodologie", "Soins sans consentement : procédures", "match", 3,
    "Associer chaque procédure de soins sans consentement à sa condition",
    ["Appariement"],
    ["Psychiatrie", "Loi"],
    "Procédures",
    "SDT : troubles mentaux nécessitant des soins, demande manuscrite du tiers + 2 certificats circonstanciés de moins de 15 jours, le premier par un médecin n’exerçant pas dans l’établissement d’accueil ; péril imminent : 1 certificat d’un médecin extérieur à l’établissement ; SDRE : troubles compromettant la sûreté des personnes, arrêté préfectoral sur 1 certificat d’un psychiatre n’exerçant pas dans l’établissement ; toute hospitalisation complète est contrôlée par le juge des libertés (avant 12 jours puis tous les 6 mois).",
    CSP, saisie=appariement(("Soins à la demande d’un tiers", "Demande du tiers et 2 certificats"), ("Péril imminent", "Un certificat, sans tiers"), ("Représentant de l’État", "Arrêté préfectoral"), ("Contrôle de l’hospitalisation complète", "Juge des libertés"))))

# --- couverture 2026-12 (vague 50) ---
C(Carte("sdc-r3-det1", "015-02", "sante-publique", "Détenu : soins psychiatriques sans consentement", "unique", 2,
    "Détenu nécessitant des soins psychiatriques sans consentement : cadre légal ?",
    ["Article D398 du CPP"],
    ["Détention", "Psychiatrie"],
    "Cadre",
    "Soins psychiatriques sans consentement : SDT (à la demande d’un tiers), SDTU en urgence (risque grave d’atteinte à l’intégrité du malade), SPI (péril imminent sans tiers), SDRE (arrêté du préfet sur certificat médical circonstancié d’un psychiatre non exerçant dans l’établissement d’accueil) ; un détenu relève de l’article D398 du Code de procédure pénale (hospitalisation en UHSA).",
    CNUP, saisie=unique("+Article D398 du CPP", "Soins à la demande d’un tiers", "Soins libres", "Sauvegarde de justice")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-015-01", "015-02", "sante-publique", "Soins sans consentement", "unique", 4,
    "Admission en soins sans consentement : quand sont faits les certificats suivants ?",
    ["24 h et 72 h"],
    ["Période d’observation", "Psychiatre"],
    "Délai",
    "Certificats à 24 h puis 72 h, par un psychiatre de l’établissement.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+24 h et 72 h", "1 h et 2 h", "7 j et 14 j", "1 mois et 6 mois")))
C(Carte("v70-015-02", "015-02", "sante-publique", "Soins sans consentement", "unique", 4,
    "Tiers demandeur : qui peut l’être ?",
    ["Proche agissant dans son intérêt"],
    ["Famille, tuteur", "Lettre manuscrite"],
    "Acteur",
    "Famille ou relation antérieure ; jamais un soignant de l’établissement.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+Proche agissant dans son intérêt", "Tout soignant du service", "Directeur de l’établissement", "Fonctionnaire de mairie")))
C(Carte("v70-015-03", "015-02", "sante-publique", "Soins sans consentement", "unique", 5,
    "Programme sous contrainte en psychiatrie : quelle modalité permet-il ?",
    ["Soins obligés hors temps plein"],
    ["Ambulatoire", "Réintégration possible"],
    "Santé publique",
    "Soins sans consentement en ambulatoire ou à temps partiel.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+Soins obligés hors temps plein", "Isolement permanent en chambre", "Sortie sans aucun suivi", "Détention aménagée")))
C(Carte("v70-015-04", "015-02", "sante-publique", "Soins sans consentement", "unique", 4,
    "Péril imminent sans tiers : combien de certificats à l’admission ?",
    ["Un seul"],
    ["Médecin extérieur à l’établissement", "Proche injoignable"],
    "Santé publique",
    "SPPI : un certificat d’un médecin extérieur, puis 24 h et 72 h.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+Un seul", "Un par jour", "Trois", "Aucun")))
C(Carte("v70-015-05", "015-05", "sante-publique", "Soins sans consentement", "unique", 5,
    "OPP prononcée par le procureur : sous combien de temps saisir le juge des enfants ?",
    ["8 jours"],
    ["Urgence", "Puis 15 jours pour statuer"],
    "Durée",
    "Saisine sous 8 jours ; le juge statue dans les 15 jours.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+8 jours", "24 heures", "1 mois", "6 mois")))
C(Carte("v70-015-06", "015-05", "sante-publique", "Soins sans consentement", "unique", 5,
    "Mineur dangereux pour autrui par trouble mental : quelle mesure est possible ?",
    ["Décision du préfet"],
    ["SDRE", "Ordre public"],
    "Santé publique",
    "Seul le SDRE s’applique aux mineurs ; pas de demande de tiers ni de péril imminent.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+Décision du préfet", "Demande d’un tiers", "Péril imminent", "Curatelle")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-015-07", "015-02", "sante-publique", "Péril imminent", "unique", 6,
    "Admission en péril imminent : qui le directeur doit-il prévenir sous 24 heures ?",
    ["La famille"],
    ["Aucun tiers trouvé", "Soins sans consentement"],
    "Acteur",
    "Famille, protecteur juridique ou proche doivent être informés dans les 24 heures.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+La famille", "Le maire", "L’employeur", "L’Ordre des médecins")))
C(Carte("v70-015-08", "015-05", "sante-publique", "Soins du mineur", "unique", 5,
    "Mineur : les soins à la demande d’un tiers s’appliquent-ils ?",
    ["Non, réservés aux majeurs"],
    ["Titulaires de l’autorité parentale", "Psychiatrie"],
    "Principe",
    "Le mineur est admis à la demande des parents ; sinon placement provisoire ou décision du préfet.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+Non, réservés aux majeurs", "Oui, dès 13 ans", "Oui, avec un seul certificat", "Non, sauf entre 16 et 18 ans")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-015-09", "015-02", "methodologie", "Soins sans consentement", "unique", 7,
    "Soins sans consentement : quel juge contrôle la mesure avant le 12e jour ?",
    ["Juge judiciaire du siège"],
    ["Audience obligatoire", "Avocat présent"],
    "Cadre légal",
    "Anciennement juge des libertés et de la détention, jusqu’en 2024.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+Juge judiciaire du siège", "Juge administratif", "Juge d’instruction", "Juge de l’application des peines")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-015-10", "015-05", "signes", "Soins sans consentement", "unique", 7,
    "Anorexie d’une mineure et refus parental : quel signe justifie d’alerter ?",
    ["Danger vital"],
    ["Bradycardie, hypokaliémie", "Déni familial"],
    "Sémiologie",
    "Appeler le parquet la nuit.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+Danger vital", "Mauvaises notes", "Conflit de fratrie", "Piercing")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-015-11", "015-05", "sante-publique", "Soins sans consentement", "unique", 7,
    "OPP : que deviennent les droits du père et de la mère ?",
    ["Autorité parentale conservée"],
    ["Actes usuels au gardien", "Mesure provisoire"],
    "Cadre légal",
    "Sauf décision contraire du juge.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+Autorité parentale conservée", "Autorité supprimée", "Droit de visite interdit d’office", "Tutelle de l’État")))
C(Carte("v70-015-12", "015-05", "sante-publique", "Soins sans consentement", "unique", 7,
    "OPP : quelle voie de recours pour les parents ?",
    ["Appel"],
    ["Quinze jours", "Chambre des mineurs"],
    "Santé publique",
    "L’appel ne suspend pas la mesure.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+Appel", "Référé fiscal", "Pétition", "Recours au maire")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-015-13", "015-01", "sante-publique", "Soins sans consentement", "unique", 7,
    "Soins psychiatriques sans consentement : que faire dans les 24 premières heures ?",
    ["Un examen somatique complet"],
    ["Certificat de 24 heures aussi", "Cause organique"],
    "Santé publique",
    "Certificat suivant à 72 heures.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+Un examen somatique complet", "Un scanner obligatoire", "Un examen judiciaire", "Un procès")))
C(Carte("v70-015-14", "015-01", "sante-publique", "Soins sans consentement", "unique", 7,
    "Péril imminent : quelle particularité de l’admission ?",
    ["Aucun tiers disponible"],
    ["Un seul certificat", "Médecin extérieur à l’établissement"],
    "Santé publique",
    "Proche à informer sous 24 heures.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+Aucun tiers disponible", "Accord du patient", "Décision du maire seul", "Trois certificats")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-015-15", "015-05", "sante-publique", "Protection du mineur", "unique", 7,
    "OPP du parquet : quel service cherche le lieu d’accueil ?",
    ["Aide sociale à l’enfance"],
    ["Département", "Foyer ou famille d’accueil"],
    "Acteur",
    "Le juge est saisi ensuite.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+Aide sociale à l’enfance", "Croix-Rouge", "Caisse d’allocations", "Agence de santé")))
C(Carte("v71-015-01", "015-05", "sante-publique", "Quand les parents disent non", "unique", 3,
    "Lycéen à haut risque suicidaire, parents opposés aux soins : quelle démarche du psychiatre ?",
    ["Signalement pour OPP"],
    ["Procureur", "Danger immédiat"],
    "Démarche",
    "Le procureur peut décider le jour même.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+Signalement pour OPP", "Soins à la demande d’un tiers", "Simple ordonnance d’anxiolytique", "Retour chez lui avec un numéro d’appel")))
C(Carte("v71-015-02", "015-05", "sante-publique", "Une décision qui exige un écrit", "unique", 4,
    "Placement d’un mineur en service de psychiatrie : quel document préalable ?",
    ["Avis médical circonstancié"],
    ["Médecin extérieur", "Quinze jours au plus"],
    "Document",
    "Il est rédigé par un médecin extérieur à l’établissement.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+Avis médical circonstancié", "Certificat de l’école", "Accord écrit du mineur", "Rapport de l’assureur")))
C(Carte("v71-015-03", "015-05", "sante-publique", "Le juge prend le relais", "unique", 4,
    "Combien de temps vaut un placement du procureur sans saisine du juge ?",
    ["8 jours"],
    ["Quinze jours pour statuer", "Mesure provisoire"],
    "Délai",
    "Le juge a ensuite quinze jours pour statuer.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+8 jours", "24 heures", "15 jours", "3 mois")))
C(Carte("v71-015-04", "015-05", "sante-publique", "Une mesure de police", "unique", 4,
    "Adolescent délirant qui menace son lycée avec un couteau : quelle voie d’admission ?",
    ["Décision du préfet"],
    ["SDRE", "Ordre public troublé"],
    "Voie",
    "Elle vaut à tout âge, avec un certificat médical.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+Décision du préfet", "Demande de l’oncle", "Certificat du proviseur", "Arrêté du recteur")))
C(Carte("v71-015-05", "015-05", "sante-publique", "Un tiers inutile", "unique", 3,
    "Mère demandant une SDT pour son fils de 16 ans : est-ce possible ?",
    ["Non, réservés aux majeurs"],
    ["Autorité parentale", "Admission libre"],
    "Réponse",
    "Les parents demandent eux-mêmes l’admission.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+Non, réservés aux majeurs", "Oui, avec deux certificats", "Oui, dès 13 ans", "Non, sauf la nuit")))
C(Carte("v71-015-06", "015-05", "signes", "Le corps tranche", "unique", 3,
    "14 ans, IMC à 12, parents qui refusent l’hôpital : quel critère fait alerter le procureur ?",
    ["Danger vital"],
    ["Bradycardie, hypokaliémie", "Hypothermie"],
    "Critère",
    "Bradycardie et hypokaliémie en sont les témoins.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+Danger vital", "Mauvais résultats scolaires", "Refus de parler au psychologue", "Conflit autour des repas")))
C(Carte("v71-015-07", "015-05", "sante-publique", "Contester", "unique", 5,
    "Ordonnance du juge des enfants jugée injuste par la mère : quel recours ?",
    ["Appel"],
    ["Quinze jours", "Cour, chambre des mineurs"],
    "Recours",
    "Il ne suspend pas le placement.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+Appel", "Recours gracieux auprès du préfet", "Pourvoi au Conseil d’État", "Plainte à l’Ordre")))
C(Carte("v71-015-08", "015-05", "sante-publique", "Où dormira-t-il ?", "unique", 3,
    "Placement ordonné ce soir par le procureur : qui trouve la famille d’accueil ?",
    ["Aide sociale à l’enfance"],
    ["Service départemental", "Foyer ou famille"],
    "Service",
    "Elle dépend du conseil départemental.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+Aide sociale à l’enfance", "Protection maternelle et infantile", "Caisse d’allocations familiales", "Éducation nationale")))
C(Carte("v71-015-09", "015-05", "sante-publique", "Placé mais pas orphelin", "unique", 4,
    "Enfant confié en urgence par le procureur : que reste-t-il au père et à la mère ?",
    ["Autorité parentale conservée"],
    ["Actes usuels au gardien", "Actes graves : leur accord"],
    "Statut",
    "Les actes importants exigent encore leur accord.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+Autorité parentale conservée", "Aucun droit jusqu’à 18 ans", "Droit de garde la nuit", "Simple visite annuelle")))
C(Carte("v71-015-10", "015-05", "sante-publique", "Un regard indépendant", "unique", 3,
    "Mineur placé en psychiatrie par un juge : qui rédige l’avis préalable ?",
    ["Médecin extérieur à l’établissement"],
    ["Durée limitée à quinze jours", "Loi de 2022"],
    "Auteur",
    "Le placement ne peut dépasser quinze jours sans nouvel avis.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+Médecin extérieur à l’établissement", "Psychiatre du service d’accueil", "Pédiatre de la PMI", "Médecin de l’Éducation nationale")))
C(Carte("v71-015-11", "015-04", "sante-publique", "Une nuit, un week-end", "unique", 2,
    "Bébé maltraité à protéger ce soir, juge injoignable : qui ordonne le placement ?",
    ["Le procureur de la République"],
    ["Juge saisi sous huit jours", "Ordonnance provisoire"],
    "Autorité",
    "Il saisit le juge des enfants dans les huit jours.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+Le procureur de la République", "Le préfet", "Le médecin de garde", "Le président du département")))
C(Carte("v71-015-12", "015-04", "sante-publique", "Ce qui la justifie", "unique", 2,
    "Séparer un enfant de sa famille en urgence : quelle situation l’autorise ?",
    ["Sécurité du mineur gravement menacée"],
    ["Danger immédiat", "Refus de protection par les parents"],
    "Situation",
    "Un simple conflit familial ne suffit pas.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+Sécurité du mineur gravement menacée", "Désaccord sur un vaccin", "Absentéisme scolaire", "Divorce conflictuel")))
C(Carte("v71-015-13", "015-04", "sante-publique", "Une signature des parents", "unique", 1,
    "Adolescent suicidaire de 14 ans : qui signe son admission en psychiatrie ?",
    ["Les titulaires de l’autorité parentale"],
    ["Régime des soins libres", "Procureur si opposition"],
    "Décideur",
    "En cas de refus dangereux, on saisit le procureur.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+Les titulaires de l’autorité parentale", "Le mineur lui-même", "Le médecin scolaire", "Le maire")))
C(Carte("v71-015-14", "015-02", "sante-publique", "48 heures au plus", "unique", 2,
    "Danger imminent un dimanche : quelle autorité locale signe la mesure provisoire ?",
    ["Le maire"],
    ["Commissaire de police à Paris", "Relais du préfet sous 48 heures"],
    "Autorité",
    "Sans arrêté préfectoral sous 48 heures, la mesure tombe.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+Le maire", "Le procureur", "Le directeur d’hôpital", "Le médecin traitant")))
C(Carte("v71-015-15", "015-02", "sante-publique", "Quand l’ordre public est menacé", "unique", 2,
    "Trouble mental avec atteinte grave à l’ordre public : sur quoi reposent les soins contraints ?",
    ["Décision du représentant de l’État"],
    ["Arrêté du préfet", "Certificat d’un psychiatre extérieur"],
    "Mode",
    "L’ancien nom était hospitalisation d’office.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+Décision du représentant de l’État", "Demande écrite d’un tiers", "Accord du patient", "Péril imminent sans tiers")))
C(Carte("v71-015-16", "015-02", "sante-publique", "Trois jours d’observation", "unique", 2,
    "Période d’observation en soins psychiatriques contraints : quand examiner et certifier ?",
    ["24 h et 72 h"],
    ["Psychiatre de l’établissement", "Décision sur la forme des soins"],
    "Calendrier",
    "Au terme, on choisit hospitalisation complète ou programme de soins.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+24 h et 72 h", "6 h et 12 h", "8 et 15 jours", "1 et 6 mois")))
C(Carte("v71-015-17", "015-02", "sante-publique", "Pas l’équipe soignante", "unique", 2,
    "Soins à la demande d’un tiers : quelle qualité doit avoir le signataire ?",
    ["Proche agissant dans son intérêt"],
    ["Relation antérieure à la demande", "Lettre manuscrite"],
    "Qualité",
    "Un soignant de l’établissement ne peut pas l’être.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+Proche agissant dans son intérêt", "Infirmier du service d’accueil", "Voisin de la même rue", "Assureur du patient")))
C(Carte("v71-015-18", "015-02", "sante-publique", "Suivi de près, mais chez soi", "unique", 2,
    "Schizophrène stabilisé, consultations imposées : que permet le programme de soins ?",
    ["Soins obligés hors temps plein"],
    ["Consultations, hôpital de jour", "Réhospitalisation si non-respect"],
    "Modalité",
    "Aucune contrainte physique n’est possible à domicile.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+Soins obligés hors temps plein", "Injection de force à domicile", "Isolement en appartement", "Soins forcés à domicile")))
C(Carte("v71-015-19", "015-02", "sante-publique", "Aucun tiers trouvé", "unique", 2,
    "Péril imminent sans tiers : qui l’hôpital informe-t-il dans la journée ?",
    ["La famille"],
    ["À défaut, le tuteur ou un proche", "Délai de 24 heures"],
    "Destinataire",
    "À défaut, on informe la personne chargée de sa protection.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+La famille", "L’employeur", "Le bailleur", "La mairie")))
C(Carte("v71-015-20", "015-02", "sante-publique", "Avant le douzième jour", "unique", 2,
    "Isolement et contention prolongés : quel magistrat les contrôle ?",
    ["Juge judiciaire du siège"],
    ["Ancien juge des libertés", "Audience avant 12 jours"],
    "Magistrat",
    "Il remplace le juge des libertés et de la détention dans ce rôle.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+Juge judiciaire du siège", "Juge administratif", "Procureur général", "Juge des enfants")))
C(Carte("v71-015-21", "015-01", "prises-en-charge", "Le corps d’abord", "unique", 2,
    "Admission psychiatrique sous contrainte : quel acte médical est obligatoire dès le premier jour ?",
    ["Un examen somatique complet"],
    ["Dans les 24 heures", "Avec un certificat psychiatrique"],
    "Acte",
    "Il cherche une cause organique au trouble.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+Un examen somatique complet", "Une expertise judiciaire", "Un test de personnalité", "Un entretien avec le préfet")))
C(Carte("v71-015-22", "015-01", "sante-publique", "Personne pour signer", "unique", 2,
    "Admission sur certificat unique d’un médecin extérieur, sans demande familiale : quelle situation l’autorise ?",
    ["Aucun tiers disponible"],
    ["Péril imminent", "Information des proches sous 24 h"],
    "Situation",
    "L’établissement informe ensuite les proches.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+Aucun tiers disponible", "Un patient mineur", "Un refus de soins dentaires", "Un établissement complet")))
C(Carte("v71-015-23", "015-03", "maladies", "Personne à prévenir", "unique", 2,
    "Admission sans consentement, aucun tiers trouvé : quelle procédure à un seul certificat ?",
    ["Le péril imminent"],
    ["Médecin extérieur", "Danger pour la santé"],
    "Procédure",
    "La famille est recherchée et prévenue dans les 24 heures.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+Le péril imminent", "La décision du préfet", "La demande de l’employeur", "La procédure classique")))
C(Carte("v71-015-24", "015-03", "maladies", "Deux avis valent mieux qu’un", "unique", 2,
    "Soins à la demande d’un tiers classiques : que faut-il, outre la lettre ?",
    ["Deux certificats circonstanciés"],
    ["Moins de 15 jours", "Un médecin extérieur"],
    "Pièces",
    "Dans la procédure d’urgence, un seul suffit.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+Deux certificats circonstanciés", "Un arrêté préfectoral", "Une plainte déposée", "Une expertise psychologique")))
C(Carte("v71-015-25", "015-03", "maladies", "Quand le préfet signe", "unique", 2,
    "Soins sur décision du représentant de l’État : quel motif le permet ?",
    ["Une atteinte grave à l’ordre public"],
    ["Sûreté des personnes", "Troubles mentaux"],
    "Motif",
    "Un certificat circonstancié d’un médecin est joint.",
    ("Code de la santé publique · Articles L3211-1 à L3222-5-1 (loi n° 2011-803 du 5 juillet 2011, modifiée en 2013 et 2022)", "https://www.legifrance.gouv.fr"), saisie=unique("+Une atteinte grave à l’ordre public", "Un refus de payer", "Une plainte du voisinage", "Un tiers introuvable")))
C(Carte("v71-015-26", "015-06", "seuils", "Avant le renouvellement d’un mois", "unique", 6,
    "Juge des enfants et hospitalisation en psychiatrie : quel premier plafond de temps ?",
    ["15 jours"],
    ["Article 375-9", "Avis médical circonstancié"],
    "Durée",
    "Ensuite, la mesure se renouvelle par périodes d’un mois.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+15 jours", "48 heures", "72 heures", "2 mois")))
C(Carte("v71-015-27", "015-06", "sante-publique", "Séparés, mais parents", "unique", 4,
    "Enfant confié en urgence par le procureur : que devient l’autorité parentale ?",
    ["Conservée, sauf décision contraire"],
    ["Juge des enfants sous huit jours", "Assistance éducative"],
    "Devenir",
    "Les actes usuels reviennent au service qui l’accueille.",
    ("Code civil · Article 375-9 (placement d’un mineur en établissement psychiatrique)", "https://www.legifrance.gouv.fr"), saisie=unique("+Conservée, sauf décision contraire", "Perdue définitivement", "Transférée au médecin", "Transférée au grand-parent")))
