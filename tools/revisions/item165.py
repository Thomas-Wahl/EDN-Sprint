"""Item 165 · Oreillons."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

PILLY = ("CMIT · ECN Pilly, item 165 Oreillons", "https://www.infectiologie.com")
CAL = ("Ministère de la santé · Calendrier des vaccinations 2025 ; HCSP · Conduite à tenir autour d’un cas d’oreillons", "https://sante.gouv.fr")

LOT = Lot(items=[165], theme={165: "infectio"}, icone={165: "microbe"}, etiquette={165: "Oreillons"})
C = LOT.cartes.append

C(Carte("orei-definition", "165-01", "maladies", "Définition des oreillons", "single", 1,
    "Agent des oreillons ?",
    ["Paramyxovirus ourlien"],
    ["Parotidite", "Virus à ARN"],
    "Parotidite virale",
    "Les oreillons sont une infection virale aiguë contagieuse due au virus ourlien (Paramyxoviridae, virus à ARN), caractérisée par une parotidite bilatérale le plus souvent, touchant surtout l’enfant et l’adulte jeune non ou incomplètement vacciné. Un seul sérotype, immunité durable après la maladie. Pas de réservoir animal.",
    PILLY, saisie=unique("+Paramyxovirus ourlien", "Virus d’Epstein-Barr", "Streptocoque A", "Herpès virus 6")))
C(Carte("orei-transmission", "165-02", "mecanismes", "Tropisme et transmission", "multi", 3,
    "Tropisme et transmission du virus ourlien ?",
    ["Transmission aérienne par gouttelettes"],
    ["Parotides", "Méningite lymphocytaire"],
    "Paramyxovirus",
    "Transmission interhumaine directe par gouttelettes et salive, contagiosité de quelques jours avant à 5 jours après la parotidite. Réplication dans les voies respiratoires puis virémie, avec tropisme glandulaire (parotides, glandes sous-maxillaires, testicules, ovaires, pancréas) et neurologique (méninges). Incubation longue : 16 à 18 jours (12 à 25). Infections asymptomatiques fréquentes (≈ 30 %).",
    PILLY, saisie=multiple("+Transmission par gouttelettes", "+Tropisme glandulaire", "+Tropisme méningé", "Transmission féco-orale", "Incubation de 2 jours")))
C(Carte("orei-diagnostic", "165-03", "signes", "Diagnostic clinique des oreillons", "multi", 1,
    "Signes cliniques des oreillons ?",
    ["Parotidite bilatérale douloureuse"],
    ["Inspection de profil", "Fièvre modérée"],
    "Clinique",
    "Diagnostic clinique : fièvre modérée, parotidite souvent bilatérale (parfois unilatérale ou successive), douloureuse, tuméfaction comblant le sillon rétro-mandibulaire et décollant le lobe de l’oreille, otalgie, douleur à la mastication, rougeur de l’orifice du canal de Sténon, sans pus. Peut toucher les glandes sous-maxillaires. Chez le vacciné, formes atténuées.",
    PILLY, saisie=multiple("+Parotidite bilatérale douloureuse", "+Lobe de l’oreille décollé", "+Orifice du canal de Sténon rouge", "Pus au canal de Sténon", "Éruption maculo-papuleuse")))
C(Carte("orei-evolution", "165-04", "complications", "Évolution des oreillons", "single", 2,
    "Évolution habituelle d’une parotidite ourlienne non compliquée ?",
    ["Guérison spontanée en 10 jours"],
    ["Spontanément résolutive", "Immunité durable"],
    "Bénigne",
    "La parotidite ourlienne guérit spontanément en 7 à 10 jours, avec immunité durable. Complications plus fréquentes chez l’adolescent et l’adulte. Les réinfections sont exceptionnelles ; des cas surviennent chez des vaccinés (diminution de l’immunité vaccinale, épidémies en collectivités de jeunes adultes).",
    PILLY, saisie=unique("+Guérison spontanée en 10 jours", "Évolution chronique", "Suppuration constante", "Rechutes annuelles")))
C(Carte("orei-complications", "165-05", "complications", "Complications des oreillons", "match", 2,
    "Associez chaque complication des oreillons à son signe.",
    ["Orchite → testicule douloureux, homme pubère"],
    ["Méningite", "Pancréatite"],
    "Atteintes extra-salivaires",
    "Complications : méningite lymphocytaire (fréquente, souvent bénigne, céphalées et raideur méningée), encéphalite (rare), orchite (20-30 % des hommes pubères : testicule douloureux, augmenté de volume, fièvre, 4 à 8 jours après la parotidite ; atrophie testiculaire possible, stérilité rare car souvent unilatérale), ovarite, pancréatite (douleur épigastrique, lipase élevée), surdité de perception unilatérale (rare, définitive : cause classique de surdité acquise de l’enfant), myocardite. Fausse couche au premier trimestre en cas d’infection pendant la grossesse.",
    PILLY, saisie=appariement(("Orchite", "Testicule douloureux et augmenté"), ("Méningite", "Céphalées, raideur de nuque"), ("Pancréatite", "Douleur épigastrique, lipase élevée"), ("Atteinte cochléaire", "Surdité unilatérale définitive"))))
C(Carte("orei-examens", "165-06", "biologie", "Indications des examens complémentaires", "single", 3,
    "Quand demander des examens dans une suspicion d’oreillons ?",
    ["Forme atypique ou compliquée"],
    ["Diagnostic clinique", "Investigation de cas groupés"],
    "Le plus souvent inutiles",
    "Le diagnostic est clinique dans la forme typique. Examens complémentaires si forme atypique (parotidite unilatérale isolée, sujet vacciné), complication (ponction lombaire si méningite : liquide clair lymphocytaire ; lipase si douleur abdominale ; échographie testiculaire), ou pour confirmer les cas groupés en collectivité. L’amylasémie élevée témoigne de l’atteinte salivaire ou pancréatique et n’est pas spécifique.",
    PILLY, saisie=unique("+Forme atypique ou compliquée", "Dans une parotidite typique", "Pas en cas de méningite", "Chez le nourrisson")))
C(Carte("orei-confirmation", "165-07", "biologie", "Confirmation virologique", "multi", 3,
    "Comment confirmer des oreillons ?",
    ["RT-PCR salivaire"],
    ["Sérologie", "Dans les 5 premiers jours"],
    "Virologie",
    "Confirmation : RT-PCR sur prélèvement salivaire (écouvillonnage buccal au niveau du canal de Sténon) dans les premiers jours, ou sur LCR ou urines ; sérologie (IgM spécifiques, séroconversion IgG), moins fiable chez le vacciné (IgM parfois absentes). Le kit salivaire du CNR permet la confirmation en ville pour les cas groupés.",
    PILLY, saisie=multiple("+RT-PCR sur salive", "+IgM spécifiques sériques", "+RT-PCR sur LCR si méningite", "Hémocultures", "Culture du pus parotidien")))
C(Carte("orei-traitement", "165-08", "prises-en-charge", "Traitement des oreillons", "single", 2,
    "Traitement des oreillons non compliqués ?",
    ["Symptomatique"],
    ["Antalgiques", "Pas d’antiviral"],
    "Repos",
    "Traitement symptomatique : antalgiques et antipyrétiques (paracétamol), alimentation semi-liquide, hydratation, bains de bouche ; repos, suspensoir et antalgiques en cas d’orchite. Pas d’antiviral spécifique, pas d’antibiotique. Éviction scolaire non obligatoire, mais recommandée jusqu’à 9 jours après le début de la parotidite.",
    PILLY, saisie=unique("+Symptomatique", "Aciclovir intraveineux à forte dose", "Amoxicilline", "Corticothérapie")))
C(Carte("orei-vaccin", "165-09", "prises-en-charge", "Vaccination ROR", "multi", 1,
    "Prévention des oreillons ?",
    ["Vaccin ROR"],
    ["12 mois", "16-18 mois"],
    "Vaccin trivalent",
    "Prévention : vaccin vivant atténué rougeole-oreillons-rubéole (ROR), obligatoire pour les enfants nés depuis 2018, deux doses à 12 mois et 16-18 mois ; rattrapage à deux doses pour toute personne née depuis 1980. Contre-indications : grossesse, immunodépression. Autour d’un cas : vérifier et mettre à jour la vaccination des contacts (une dose de ROR supplémentaire peut être proposée en situation épidémique). Pas d’immunoglobulines efficaces.",
    CAL, saisie=multiple("+ROR à 12 mois", "+Deuxième dose à 16-18 mois", "+Rattrapage chez les personnes nées depuis 1980", "Vaccin contre-indiqué chez l’enfant", "Vaccin vivant autorisé pendant la grossesse")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "orei-definition": "edn-165-01-v58",
    "orei-complications": "edn-165-05-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 20) ---
C(Carte("orei-l-pre1", "165-09", "prises-en-charge", "Prévention des oreillons", "truefalse", 3,
    "Prévention des oreillons : vrai ou faux ?",
    ["Évaluer"],
    ["Paramyxovirus", "Vaccin"],
    "Prévention",
    "Vaccin vivant atténué rougeole-oreillons-rubéole (ROR), 2 doses à 12 et 16-18 mois, obligatoire pour les enfants nés depuis 2018. Une dose de ROR supplémentaire peut être proposée en situation épidémique ; mettre à jour la vaccination des contacts. Contre-indications : grossesse, immunodépression. Pas d’immunoglobulines efficaces.",
    CAL, saisie=vrai_faux("V Obligatoire pour les enfants nés depuis 2018 | Recommandé sans obligation pour ces enfants", "V Pas d’immunoglobulines efficaces | Immunoglobulines efficaces après contact", "V Contre-indiqué pendant la grossesse | Recommandé pendant la grossesse")))
C(Carte("orei-l-pre2", "165-09", "prises-en-charge", "Oreillons : épidémie", "unique", 3,
    "Épidémie d’oreillons en collectivité : mesure vaccinale ?",
    ["Dose supplémentaire de ROR"],
    ["Paramyxovirus", "Collectivité"],
    "Mesure",
    "En situation épidémique, une dose supplémentaire de ROR peut être proposée et on met à jour la vaccination des contacts ; les immunoglobulines n’ont pas d’efficacité.",
    PILLY, saisie=unique("+Dose supplémentaire de ROR", "Immunoglobulines polyvalentes", "Antiviral préventif", "Antibioprophylaxie")))
C(Carte("orei-l-dia1", "165-03", "signes", "Parotidite ourlienne", "multiple", 3,
    "Parotidite ourlienne : signes à l’examen ?",
    ["Comblement du sillon rétro-mandibulaire", "Douleur à la mastication", "Fièvre modérée"],
    ["Paramyxovirus", "Glandes"],
    "Diagnostic",
    "Diagnostic clinique : parotidite souvent bilatérale (parfois unilatérale), tuméfaction comblant le sillon rétro-mandibulaire, douleur à la mastication, fièvre modérée ; peut toucher les glandes sous-maxillaires. Confirmation par PCR salivaire si besoin.",
    PILLY, saisie=multiple("+Comblement du sillon rétro-mandibulaire", "+Douleur à la mastication", "+Fièvre modérée", "Éruption vésiculeuse", "Adénopathies sus-claviculaires")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("orei-a-def1", "165-01", "maladies", "Oreillons", "truefalse", 2,
    "Oreillons : vrai ou faux ?",
    ["Évaluer"],
    ["Virus", "Parotide"],
    "Définition",
    "Les oreillons sont une infection virale aiguë contagieuse due au virus ourlien (paramyxovirus), caractérisée par une parotidite bilatérale le plus souvent, touchant surtout l’enfant et l’adulte jeune non ou incomplètement vacciné ; immunité durable après la maladie.",
    PILLY, saisie=vrai_faux("V Parotidite souvent bilatérale | Parotidite habituellement unilatérale", "V Immunité durable après la maladie | Réinfections fréquentes", "V Origine virale | Origine bactérienne")))
C(Carte("orei-a-evo1", "165-04", "maladies", "Évolution des oreillons", "truefalse", 3,
    "Évolution des oreillons : vrai ou faux ?",
    ["Évaluer"],
    ["Adolescent", "Collectivité"],
    "Évolution",
    "Guérison avec immunité durable ; les réinfections sont exceptionnelles. Des cas surviennent chez des vaccinés par diminution de l’immunité vaccinale, avec épidémies en collectivités de jeunes adultes. Complications plus fréquentes chez l’adolescent et l’adulte.",
    PILLY, saisie=vrai_faux("V Cas possibles chez les vaccinés | Cas exclus chez les vaccinés", "V Complications plus fréquentes chez l’adolescent | Complications plus fréquentes chez le nourrisson", "V Réinfection exceptionnelle | Réinfection habituelle")))
C(Carte("orei-a-evo2", "165-04", "sante-publique", "Épidémies d’oreillons", "unique", 3,
    "Épidémies récentes d’oreillons : population typique ?",
    ["Jeunes adultes en collectivité"],
    ["Vaccinés", "Immunité"],
    "Épidémiologie",
    "Des épidémies surviennent en collectivités de jeunes adultes (universités), y compris chez des vaccinés, par diminution de l’immunité vaccinale.",
    PILLY, saisie=unique("+Jeunes adultes en collectivité", "Nourrissons de moins de 6 mois", "Personnes âgées en EHPAD", "Femmes enceintes")))
C(Carte("orei-a-evo3", "165-04", "maladies", "Immunité post-oreillons", "unique", 2,
    "Après des oreillons : immunité ?",
    ["Durable"],
    ["Réinfection", "Virus"],
    "Évolution",
    "La maladie confère une immunité durable ; les réinfections sont exceptionnelles.",
    PILLY, saisie=unique("+Durable", "Absente", "Limitée à 6 mois", "Limitée à 2 ans")))
C(Carte("orei-a-cpl1", "165-05", "complications", "Complications des oreillons", "match", 3,
    "Complication et caractéristique : appariez.",
    ["Appariement"],
    ["Virus", "Organe"],
    "Complications",
    "Orchite : 20-30 % des hommes pubères, 4 à 8 jours après la parotidite, atrophie testiculaire possible. Surdité : cause classique de surdité acquise de l’enfant, unilatérale. Méningite lymphocytaire bénigne. Pancréatite. Grossesse : fausse couche au premier trimestre.",
    PILLY, saisie=appariement(("Orchite", "Hommes pubères"), ("Surdité", "Unilatérale"), ("Infection au 1er trimestre", "Fausse couche"))))
C(Carte("orei-a-cpl2", "165-05", "complications", "Orchite ourlienne", "truefalse", 3,
    "Orchite ourlienne : vrai ou faux ?",
    ["Évaluer"],
    ["Testicule", "Puberté"],
    "Orchite",
    "L’orchite touche 20-30 % des hommes pubères, 4 à 8 jours après la parotidite ; une atrophie testiculaire est possible, la stérilité est rare.",
    PILLY, saisie=vrai_faux("V 20-30 % des hommes pubères | 90 % des hommes pubères", "V 4 à 8 jours après la parotidite | Un an après la parotidite", "V Atrophie testiculaire possible | Atrophie testiculaire inconnue")))
C(Carte("orei-a-exa1", "165-06", "biologie", "Oreillons : examens", "truefalse", 3,
    "Oreillons : examens, vrai ou faux ?",
    ["Évaluer"],
    ["Clinique", "Parotidite"],
    "Examens",
    "Le diagnostic est clinique dans la forme typique. Examens si forme atypique (parotidite unilatérale isolée), chez le vacciné ou en cas de complication : amylasémie élevée (atteinte salivaire), lipase si douleur abdominale, ponction lombaire si méningite (liquide clair lymphocytaire).",
    PILLY, saisie=vrai_faux("V Diagnostic clinique en forme typique | Biologie exigée en forme typique", "V Méningite à liquide clair | Méningite purulente", "V Lipase si douleur abdominale | Lipase de routine")))
C(Carte("orei-a-exa2", "165-06", "biologie", "Méningite ourlienne", "unique", 3,
    "Méningite ourlienne : aspect du LCS ?",
    ["Liquide clair lymphocytaire"],
    ["Ponction", "Virus"],
    "Examens",
    "La méningite ourlienne donne un liquide clair lymphocytaire, normoglycorachique ; elle est bénigne.",
    PILLY, saisie=unique("+Liquide clair lymphocytaire", "Liquide purulent à polynucléaires", "Liquide hémorragique", "Hypoglycorachie sévère")))
C(Carte("orei-a-exa3", "165-06", "biologie", "Amylasémie", "unique", 3,
    "Oreillons : amylasémie élevée, signification ?",
    ["Atteinte salivaire"],
    ["Enzyme", "Glande"],
    "Biologie",
    "L’amylasémie élevée témoigne de l’atteinte salivaire ; une lipase élevée oriente vers une pancréatite en cas de douleur abdominale.",
    PILLY, saisie=unique("+Atteinte salivaire", "Pancréatite certaine", "Insuffisance rénale", "Hépatite")))
C(Carte("orei-a-tt2", "165-08", "prises-en-charge", "Éviction et oreillons", "unique", 3,
    "Oreillons : éviction de la collectivité recommandée jusqu’à ?",
    ["9 jours après la parotidite"],
    ["École", "Contagion"],
    "Éviction",
    "L’éviction est facultative mais recommandée jusqu’à 9 jours après le début de la parotidite.",
    PILLY, saisie=unique("+9 jours après la parotidite", "48 heures après", "6 semaines après", "Jusqu’à la sérologie négative")))
C(Carte("orei-a-cnf1", "165-07", "biologie", "Confirmation des oreillons", "multiple", 3,
    "Oreillons : confirmation biologique ?",
    ["PCR sur salive du canal de Sténon", "Sérologie IgM", "Séroconversion IgG"],
    ["Vacciné", "Prélèvement"],
    "Confirmation",
    "Confirmation par RT-PCR sur écouvillonnage buccal au niveau du canal de Sténon dans les premiers jours, ou par sérologie (IgM, séroconversion IgG). Chez le vacciné, les IgM sont parfois absentes et la sérologie moins fiable : préférer la PCR.",
    PILLY, saisie=multiple("+PCR sur salive du canal de Sténon", "+Sérologie IgM", "+Séroconversion IgG", "Hémocultures", "Culture de selles")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("orei-c-tr1", "165-02", "germes", "Transmission des oreillons", "truefalse", 3,
    "Contagion des oreillons : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Paramyxovirus", "Contagiosité"],
    "Transmission",
    "Transmission par gouttelettes, réplication dans les voies respiratoires puis virémie avec tropisme glandulaire (parotides, glandes sous-maxillaires, pancréas, gonades) et nerveux ; incubation longue de 16 à 18 jours ; contagiosité de quelques jours avant à 5 jours après la parotidite ; infections asymptomatiques fréquentes.",
    PILLY, saisie=vrai_faux("V Incubation de 16 à 18 jours | Incubation de 2 à 3 jours", "V Contagieux avant la parotidite | Contagieux seulement après la parotidite", "V Formes asymptomatiques fréquentes | Formes asymptomatiques exceptionnelles")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("orei-y2-dg1", "165-03", "signes", "Diagnostic des oreillons", "truefalse", 2,
    "Diagnostic des oreillons : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Parotide", "Enfant"],
    "Clinique",
    "Diagnostic clinique : parotidite douloureuse, parfois unilatérale, pouvant toucher les glandes sous-maxillaires ; formes atténuées chez le vacciné. Confirmation par RT-PCR salivaire (écouvillonnage du canal de Sténon) dans les premiers jours si besoin.",
    PILLY, saisie=vrai_faux("V Parotidite parfois unilatérale | Parotidite bilatérale dans chaque cas", "V Sous-maxillaires possibles | Glandes salivaires épargnées hors parotide", "V Diagnostic surtout clinique | Biopsie salivaire nécessaire")))
C(Carte("orei-y2-tt1", "165-08", "prises-en-charge", "Traitement des oreillons", "multiple", 2,
    "Oreillons : mesures thérapeutiques ?",
    ["Alimentation semi-liquide", "Bains de bouche", "Antalgiques"],
    ["Parotide", "Enfant"],
    "Symptomatique",
    "Traitement symptomatique : antipyrétiques et antalgiques (notamment en cas d’orchite), alimentation semi-liquide, bains de bouche ; pas d’antiviral spécifique ; éviction scolaire non obligatoire mais recommandée jusqu’à guérison clinique.",
    PILLY, saisie=multiple("+Alimentation semi-liquide", "+Bains de bouche", "+Antalgiques", "Aciclovir intraveineux", "Amoxicilline")))
C(Carte("orei-y2-cf1", "165-07", "biologie", "Confirmation des oreillons", "unique", 2,
    "Oreillons : examen de confirmation privilégié ?",
    ["RT-PCR salivaire"],
    ["Parotide", "Virologie"],
    "Prélèvement",
    "Confirmation : RT-PCR sur écouvillonnage buccal au niveau du canal de Sténon dans les premiers jours ; la sérologie IgM est moins fiable chez le vacciné (IgM parfois absentes), d’où la préférence pour la PCR.",
    PILLY, saisie=unique("+RT-PCR salivaire", "Sérologie IgG unique", "Hémoculture", "Ponction de la parotide")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("orei-e3-def1", "165-01", "maladies", "Oreillons : présentation", "multiple", 1,
    "Oreillons : caractéristiques cliniques ?",
    ["Parotidite bilatérale", "Incubation d’environ 3 semaines", "Douleur à la mastication"],
    ["Parotide", "Virus"],
    "Clinique",
    "Oreillons : infection à paramyxovirus ourlien, transmission par gouttelettes, incubation ≈ 3 semaines ; parotidite souvent bilatérale (oreille décollée, douleur à la mastication) ; complications : méningite lymphocytaire, orchite (après la puberté), pancréatite, surdité ; prévention par le ROR.",
    PILLY, saisie=multiple("+Parotidite bilatérale", "+Incubation d’environ 3 semaines", "+Douleur à la mastication", "Éruption vésiculeuse", "Toux quinteuse")))
C(Carte("orei-e3-ttt1", "165-08", "prises-en-charge", "Orchite ourlienne : traitement", "unique", 2,
    "Orchite ourlienne : traitement ?",
    ["Symptomatique : antalgiques et suspensoir"],
    ["Testicule", "Virus"],
    "Traitement",
    "Traitement des oreillons : symptomatique (antalgiques, antipyrétiques, alimentation semi-liquide, hydratation) ; orchite : repos, suspensoir, antalgiques ; pas d’antiviral spécifique ; éviction de la collectivité ; prévention : vaccin ROR (2 doses).",
    PILLY, saisie=unique("+Symptomatique : antalgiques et suspensoir", "Aciclovir intraveineux", "Antibiothérapie par amoxicilline", "Orchidectomie d’emblée avec antibiothérapie prolongée")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-165-01", "165-03", "sante-publique", "Oreillons", "unique", 7,
    "Oreillons : quand le malade est-il contagieux ?",
    ["7 jours avant à 9 après"],
    ["Salive", "Contacts avant même la parotidite"],
    "Délai",
    "Incubation ≈ 18 jours ; éviction 9 jours.",
    ("CMIT · ECN Pilly, item 165 Oreillons", "https://www.infectiologie.com"), saisie=unique("+7 jours avant à 9 après", "Seulement pendant la fièvre", "1 mois après", "Avant 24 h seulement")))
C(Carte("v70-165-02", "165-05", "sante-publique", "Oreillons", "unique", 7,
    "Orchite ourlienne : quel risque de stérilité totale ?",
    ["Rare"],
    ["Atrophie dans la moitié des testicules atteints", "Souvent unilatérale"],
    "Santé publique",
    "Hypofertilité : ≈ 13 %.",
    ("CMIT · ECN Pilly, item 165 Oreillons", "https://www.infectiologie.com"), saisie=unique("+Rare", "Constant", "Fréquent, 80 %", "Nul même si bilatérale")))
C(Carte("v70-165-03", "165-06", "biologie", "Oreillons", "unique", 7,
    "Parotidite et douleur épigastrique : quelle enzyme départage ?",
    ["Lipase"],
    ["Pancréatite ourlienne", "Rare, bénigne"],
    "Biologie",
    "Amylase : salivaire aussi.",
    ("CMIT · ECN Pilly, item 165 Oreillons", "https://www.infectiologie.com"), saisie=unique("+Lipase", "Phosphatases", "ALAT", "CPK")))
C(Carte("v71-165-01", "165-05", "complications", "Pancréatite ourlienne", "unique", 5,
    "Oreillons, douleur épigastrique et vomissements : quelle complication ?",
    ["Pancréatite"],
    ["Lipase", "Bénigne"],
    "Complication",
    "Pancréatite ourlienne, le plus souvent bénigne ; doser la lipase, car l’amylase monte déjà avec la parotidite.",
    ("CMIT · ECN Pilly, item 165 Oreillons", "https://www.infectiologie.com"), saisie=unique("+Pancréatite", "Appendicite", "Hépatite fulminante", "Invagination")))
C(Carte("v71-165-02", "165-09", "medicaments", "Vaccin ROR contre-indiqué", "unique", 5,
    "Rattrapage du ROR : quelle situation le contre-indique ?",
    ["Grossesse"],
    ["Vaccin vivant", "Immunodépression"],
    "Contre-indication",
    "Vaccin vivant atténué : contre-indiqué pendant la grossesse et en cas d’immunodépression sévère ; éviter une grossesse dans le mois qui suit.",
    ("Ministère de la santé · Calendrier des vaccinations 2025 ; HCSP · Conduite à tenir autour d’un cas d’oreillons", "https://sante.gouv.fr"), saisie=unique("+Grossesse", "Allergie à l’œuf", "Rhume banal", "Allaitement")))
C(Carte("v71-165-03", "165-03", "maladies", "Parotidite chronique", "unique", 7,
    "Grosses parotides bilatérales et chroniques chez un adulte : quel virus rechercher ?",
    ["VIH"],
    ["Indolores", "Sérologie"],
    "Virus",
    "L’infection par le VIH peut donner des parotides augmentées de volume et des kystes. Les oreillons, eux, guérissent en 10 jours.",
    ("CMIT · ECN Pilly, item 165 Oreillons", "https://www.infectiologie.com"), saisie=unique("+VIH", "Virus de la grippe", "Rotavirus", "Parvovirus B19")))
C(Carte("v71-165-04", "165-02", "germes", "Virus des oreillons", "unique", 6,
    "Oreillons : quel est le réservoir du virus ?",
    ["L’être humain"],
    ["Salive", "Transmission directe"],
    "Réservoir",
    "Réservoir strictement humain, transmission par gouttelettes et salive. L’élimination par la vaccination est donc possible.",
    ("CMIT · ECN Pilly, item 165 Oreillons", "https://www.infectiologie.com"), saisie=unique("+L’être humain", "Le porc", "Les rongeurs", "Les oiseaux")))
C(Carte("v71-165-05", "165-09", "sante-publique", "Troisième dose de ROR", "unique", 8,
    "Oreillons autour d’un sujet à deux doses : après combien d’années en refaire une ?",
    ["10 ans"],
    ["Cas groupés", "Contact étroit"],
    "Ancienneté",
    "En cas de foyer, une troisième dose de ROR est proposée aux contacts dont la deuxième dose date de plus de 10 ans (HCSP 2013).",
    ("HCSP, conduite à tenir devant des cas groupés d’oreillons, 2013", "https://www.hcsp.fr"), saisie=unique("+10 ans", "1 an", "2 ans", "30 ans")))
C(Carte("v71-165-06", "165-05", "complications", "Méningite ourlienne", "unique", 6,
    "Méningite des oreillons : quelle évolution habituelle ?",
    ["Guérison sans séquelle"],
    ["LCS lymphocytaire", "Traitement symptomatique"],
    "Pronostic",
    "La méningite ourlienne guérit seule en quelques jours. L’encéphalite est rare et plus sévère.",
    ("CMIT · ECN Pilly, item 165 Oreillons", "https://www.infectiologie.com"), saisie=unique("+Guérison sans séquelle", "Hydrocéphalie", "Épilepsie séquellaire", "Passage à la chronicité")))
C(Carte("v71-165-07", "165-03", "sante-publique", "Contagieux avant de gonfler", "unique", 2,
    "Parotidite ourlienne : quelle période d’éviction autour du gonflement ?",
    ["7 jours avant à 9 après"],
    ["Gouttelettes de salive", "Vaccin ROR"],
    "Période",
    "La salive transmet le virus avant le gonflement.",
    ("CMIT · ECN Pilly, item 165 Oreillons", "https://www.infectiologie.com"), saisie=unique("+7 jours avant à 9 après", "1 jour avant à 1 après", "21 jours avant à 30 après", "Uniquement après le gonflement")))
