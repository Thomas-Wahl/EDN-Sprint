"""Item 327 · Médecine intégrative et thérapies complémentaires."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SHS = ("Référentiel EDN, item 327 Médecine intégrative ; Académie nationale de médecine · Thérapies complémentaires (2013)", "https://www.academie-medecine.fr")
INSERM = ("Inserm · Évaluations de l’hypnose (2015), de l’acupuncture (2014) et de la méditation ; HAS · Déremboursement de l’homéopathie (2019-2021) ; Miviludes", "https://www.inserm.fr")

LOT = Lot(items=[327], theme={327: "prevention"}, icone={327: "care"}, etiquette={327: "Médecine intégrative"})
C = LOT.cartes.append

C(Carte("mint-definitions", "327-01", "sante-publique", "Médecine intégrative et thérapies complémentaires", "match", 2,
    "Médecine intégrative : associez chaque terme à sa définition.",
    ["Médecine intégrative → associe soins conventionnels et complémentaires validés"],
    ["Thérapie complémentaire", "Médecine traditionnelle"],
    "Définitions",
    "Médecine intégrative : approche centrée sur la personne qui associe la médecine conventionnelle et des interventions complémentaires dont l’efficacité et la sécurité sont évaluées, dans un cadre coordonné. Thérapie complémentaire : pratique non conventionnelle utilisée en complément des soins conventionnels (alternative si elle les remplace, ce qui est dangereux). Médecine traditionnelle (OMS) : savoirs et pratiques fondés sur les théories et expériences propres à une culture (médecine traditionnelle chinoise, ayurvédique).",
    SHS, saisie=appariement(("Médecine intégrative", "Soins conventionnels et complémentaires évalués"), ("Thérapie complémentaire", "Pratique en complément des soins"), ("Médecine alternative", "Pratique remplaçant les soins"), ("Médecine traditionnelle", "Savoirs propres à une culture"))))
C(Carte("mint-hypnose", "327-02", "prises-en-charge", "Hypnose", "multi", 3,
    "Indications de l’hypnose étayées par l’évaluation ?",
    ["Anxiété et douleur périopératoires"],
    ["Troubles fonctionnels digestifs", "Sédation"],
    "Inserm 2015",
    "Hypnose : état modifié de conscience induit par suggestions, focalisant l’attention. Évaluation Inserm (2015) : intérêt pour réduire la consommation de sédatifs et d’antalgiques pendant certains actes (anesthésie, chirurgie, gestes douloureux, imagerie interventionnelle) et dans le syndrome de l’intestin irritable ; données insuffisantes pour le sevrage tabagique ou la dépression. Risques faibles si pratiquée par un soignant formé ; risque de retard aux soins et de dérive hors cadre médical.",
    INSERM, saisie=multiple("+Gestes douloureux et anesthésie", "+Syndrome de l’intestin irritable", "+Réduction des sédatifs", "Traitement curatif du cancer", "Remplacement de l’anesthésie générale")))
C(Carte("mint-acupuncture", "327-02", "prises-en-charge", "Acupuncture", "multi", 3,
    "Ce que l’on sait de l’acupuncture ?",
    ["Effet modeste sur nausées et douleurs"],
    ["Biais", "Sécurité"],
    "Inserm 2014",
    "Acupuncture : stimulation de points par aiguilles selon la médecine traditionnelle chinoise. Évaluation Inserm (2014) : efficacité sur les nausées et vomissements postopératoires et de la chimiothérapie, et effet modeste sur certaines douleurs (lombalgie chronique, céphalées, gonarthrose), avec difficulté de distinguer l’effet spécifique de l’effet placebo (acupuncture simulée). Risques rares : infections, malaises, exceptionnel pneumothorax. Pratique en France réservée aux médecins et sages-femmes formés.",
    INSERM, saisie=multiple("+Effet sur les nausées postopératoires", "+Effet placebo difficile à séparer", "+Risques rares mais réels", "Guérison des cancers", "Risque infectieux nul")))
C(Carte("mint-meditation", "327-02", "prises-en-charge", "Méditation de pleine conscience", "single", 3,
    "Indication validée des programmes de pleine conscience (MBCT) ?",
    ["Prévention de la rechute dépressive"],
    ["Dépressions récurrentes", "Stress"],
    "MBCT",
    "La méditation de pleine conscience, intégrée à des programmes structurés (MBSR pour le stress, MBCT : thérapie cognitive fondée sur la pleine conscience), a montré une réduction du risque de rechute chez les patients ayant eu au moins trois épisodes dépressifs, et un effet sur le stress, l’anxiété et la qualité de vie dans les maladies chroniques. Elle n’est pas indiquée seule dans une dépression sévère ou un épisode psychotique aigu.",
    INSERM, saisie=unique("+Prévention de la rechute dépressive", "Traitement d’un épisode psychotique aigu", "Traitement de la dépression mélancolique", "Sevrage de l’alcool sans autre soin")))
C(Carte("mint-risques", "327-02", "complications", "Risques des thérapies complémentaires", "multi", 2,
    "Risques des thérapies complémentaires ?",
    ["Retard ou abandon du traitement efficace"],
    ["Plantes", "Emprise"],
    "Perte de chance",
    "Risques : perte de chance par retard diagnostique ou abandon d’un traitement efficace (cancer : surmortalité des patients refusant les traitements conventionnels), interactions (millepertuis inducteur enzymatique : baisse d’efficacité des anticoagulants, immunosuppresseurs, contraceptifs ; pamplemousse), toxicité propre (plantes hépatotoxiques, acide aristolochique néphrotoxique), coût, dérives sectaires (signalement à la Miviludes). Le médecin doit interroger le patient sur ces pratiques sans jugement.",
    INSERM, saisie=multiple("+Retard au traitement efficace", "+Interaction du millepertuis", "+Dérives sectaires", "Pas d’interaction possible avec les plantes", "Efficacité prouvée")))
C(Carte("mint-ancien", "327-02", "sante-publique", "Remboursement de l’homéopathie", "sort", 3,
    "Médecines complémentaires : ancienne règle ou règle actuelle ?",
    ["Actuelle : homéopathie déremboursée"],
    ["2021", "HAS"],
    "Déremboursement",
    "Après avis défavorable de la HAS (2019 : efficacité insuffisante pour justifier un remboursement), l’homéopathie, remboursée à 30 % puis 15 %, n’est plus prise en charge par l’Assurance maladie depuis le 1er janvier 2021. Les médicaments homéopathiques gardent un enregistrement simplifié sans évaluation d’efficacité. Ne pas confondre avec l’acupuncture, acte médical remboursé selon la nomenclature lorsqu’elle est pratiquée par un médecin.",
    INSERM, saisie=tri("Ancienne règle", "Règle actuelle", a=["Homéopathie remboursée à 15-30 %"], b=["Homéopathie non remboursée", "Avis HAS : efficacité insuffisante", "Acupuncture médicale prise en charge"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "mint-definitions": "edn-327-01-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 20) ---
C(Carte("mint-l-tc1", "327-02", "prises-en-charge", "Thérapies complémentaires évaluées", "match", 3,
    "Pratique et donnée clé : appariez.",
    ["Appariement"],
    ["Inserm", "Évaluation"],
    "Pratiques",
    "Méditation de pleine conscience (MBCT) : réduction du risque de rechute chez les patients ayant eu au moins trois épisodes dépressifs. Hypnose : état modifié de conscience induit par suggestions (douleur, anxiété). Acupuncture : stimulation de points par aiguilles selon la médecine traditionnelle chinoise, acte médical remboursé selon la nomenclature lorsqu’elle est pratiquée par un médecin. Homéopathie : n’est plus prise en charge par l’Assurance maladie depuis le 1er janvier 2021.",
    INSERM, saisie=appariement(("Pleine conscience", "Prévention des rechutes dépressives"), ("Hypnose", "Suggestions"), ("Acupuncture", "Aiguilles"), ("Homéopathie", "Déremboursée depuis 2021"))))
C(Carte("mint-l-tc2", "327-02", "prises-en-charge", "Homéopathie", "truefalse", 3,
    "Homéopathie en France : vrai ou faux ?",
    ["Évaluer"],
    ["Remboursement", "Évaluation"],
    "Statut",
    "L’homéopathie n’est plus prise en charge par l’Assurance maladie depuis le 1er janvier 2021 (efficacité insuffisamment démontrée selon la HAS). Les médicaments homéopathiques gardent un enregistrement simplifié sans évaluation d’efficacité. Risque principal : retard à un traitement efficace.",
    SHS, saisie=vrai_faux("V Déremboursée depuis 2021 | Remboursée à 65 % depuis 2021", "V Enregistrement sans évaluation d’efficacité | AMM avec essais d’efficacité", "V Risque : retard à un traitement efficace | Risque : toxicité hépatique fréquente")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("mint-a-def1", "327-01", "sante-publique", "Médecine intégrative", "match", 3,
    "Médecines complémentaires, terme et définition : appariez.",
    ["Appariement"],
    ["Complémentaire", "Coordination"],
    "Définitions",
    "Médecine intégrative : associe à la médecine conventionnelle des interventions complémentaires dont l’efficacité est évaluée, dans un cadre coordonné. Médecine traditionnelle (OMS) : pratiques fondées sur les théories propres à une culture (chinoise, ayurvédique). Le médecin repère ce qui est dangereux (interactions, retard de soins).",
    SHS, saisie=appariement(("Médecine intégrative", "Cadre coordonné et évalué"), ("Médecine traditionnelle", "Théories propres à une culture"), ("Thérapie complémentaire", "Associée au traitement conventionnel"))))
C(Carte("v71-327-01", "327-02", "prises-en-charge", "Méditer pour ne pas replonger", "unique", 2,
    "Humeur rétablie après trois épisodes : à quoi sert un programme MBCT ?",
    ["Prévention de la rechute dépressive"],
    ["Huit séances en groupe", "Hors phase aiguë"],
    "Indication",
    "Son efficacité approche celle du traitement antidépresseur d’entretien.",
    ("Inserm · Évaluations de l’hypnose (2015), de l’acupuncture (2014) et de la méditation ; HAS · Déremboursement de l’homéopathie (2019-2021) ; Miviludes", "https://www.inserm.fr"), saisie=unique("+Prévention de la rechute dépressive", "Traitement de la manie aiguë", "Sevrage de l’alcool", "Guérison de l’insomnie")))
