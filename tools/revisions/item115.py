"""Item 115 · Toxidermies."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEDEF = ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org")
PNDS = ("HAS · PNDS nécrolyse épidermique (syndromes de Stevens-Johnson et de Lyell), 2017", "https://www.has-sante.fr")
ANSM = ("ANSM · Pharmacovigilance, déclaration des effets indésirables ; méthode française d’imputabilité (Bégaud, actualisée 2011)", "https://ansm.sante.fr")

LOT = Lot(items=[115], theme={115: "derm"}, icone={115: "skin"}, etiquette={115: "Toxidermies"})
C = LOT.cartes.append

C(Carte("toxi-def", "115-01", "maladies", "Définition d’une toxidermie", "single", 1,
    "Définition d’une toxidermie ?",
    ["Réaction cutanée ou muqueuse due à un médicament"],
    ["Effet indésirable", "Voie systémique"],
    "Définition",
    "Une toxidermie est un effet indésirable cutané ou cutanéomuqueux d’un médicament administré par voie systémique (orale, injectable, parfois rectale ou inhalée). Les réactions aux topiques appliqués sur la peau relèvent de l’eczéma de contact. Toute toxidermie grave ou inattendue doit être déclarée au centre régional de pharmacovigilance.",
    CEDEF, saisie=unique("+Atteinte cutanée due à un médicament", "Infection cutanée sous traitement", "Eczéma de contact à un cosmétique", "Dermatose aggravée par le soleil")))
C(Carte("toxi-meca", "115-02", "mecanismes", "Mécanismes des toxidermies", "match", 3,
    "Associe chaque toxidermie à son mécanisme immunologique principal.",
    ["Urticaire, anaphylaxie : IgE ; exanthème, DRESS, nécrolyse : lymphocytes T"],
    ["Gell et Coombs", "Délai"],
    "Mécanismes",
    "La plupart des toxidermies sont immunologiques. Hypersensibilité immédiate dépendante des IgE (type I) : urticaire, angioœdème, anaphylaxie (minutes à 1 heure après la prise). Hypersensibilité retardée à médiation cellulaire T (type IV) : exanthème maculopapuleux, DRESS, PEAG, nécrolyse épidermique, érythème pigmenté fixe (délai de plusieurs jours). Mécanismes non immunologiques : histaminolibération non spécifique, accumulation, effet pharmacologique (alopécie des chimiothérapies, syndrome mains-pieds).",
    CEDEF, saisie=appariement(("Choc anaphylactique à l’amoxicilline", "Hypersensibilité immédiate IgE"), ("Nécrolyse épidermique", "Lymphocytes T cytotoxiques"), ("Alopécie sous chimiothérapie", "Effet pharmacologique"), ("Urticaire aux produits iodés sans IgE", "Histaminolibération non spécifique"))))
C(Carte("toxi-frequence", "115-03", "sante-publique", "Fréquence des toxidermies", "truefalse", 2,
    "Épidémiologie des toxidermies : vrai ou faux ?",
    ["Fréquentes, exanthème maculopapuleux le plus fréquent, le plus souvent bénignes"],
    ["2 % des hospitalisés", "Formes graves rares"],
    "Fréquence",
    "Les toxidermies touchent environ 2 à 3 % des patients hospitalisés. L’exanthème maculopapuleux est la forme la plus fréquente, puis l’urticaire. Elles sont le plus souvent bénignes ; les formes graves (nécrolyse épidermique, DRESS, PEAG, anaphylaxie) sont rares mais engagent le pronostic vital. Médicaments les plus souvent en cause : antibiotiques (bêtalactamines, sulfamides), anticonvulsivants, allopurinol, AINS, produits de contraste.",
    CEDEF, saisie=vrai_faux("V L’exanthème maculopapuleux est la forme la plus fréquente | La nécrolyse épidermique est la forme la plus fréquente", "V La plupart des toxidermies sont bénignes | La plupart des toxidermies sont graves", "F La nécrolyse épidermique est la toxidermie la plus fréquente | L’exanthème maculopapuleux est la toxidermie la plus fréquente", "V Les antibiotiques sont souvent en cause | Les antibiotiques sont rarement en cause")))
C(Carte("toxi-photo", "115-04", "mecanismes", "Deux mécanismes de photosensibilité", "match", 3,
    "Associe chaque type de photosensibilité médicamenteuse à ses caractéristiques.",
    ["Phototoxicité : dose-dépendante, coup de soleil ; photoallergie : immunologique, eczéma débordant"],
    ["Cyclines", "Zones exposées"],
    "Photosensibilité",
    "Phototoxicité : la plus fréquente, non immunologique, dose-dépendante (médicament et UV), survient chez tout sujet exposé, dès la première prise ; aspect de coup de soleil intense limité aux zones exposées (cyclines, fluoroquinolones, amiodarone, AINS, voriconazole). Photoallergie : immunologique, rare, chez certains sujets seulement après sensibilisation, indépendante de la dose ; lésions eczématiformes pouvant déborder les zones exposées.",
    CEDEF, saisie=appariement(("Phototoxicité", "Coup de soleil limité aux zones exposées"), ("Photoallergie", "Eczéma débordant les zones exposées"), ("Doxycycline en été", "Phototoxicité dose-dépendante"))))
C(Carte("toxi-virus", "115-05", "etiologies", "Infections virales, immunodépression et toxidermies", "multi", 2,
    "Situations augmentant le risque de toxidermie ?",
    ["Infection VIH, mononucléose sous aminopénicilline, réactivation HHV-6 (DRESS), lupus"],
    ["EBV", "Immunodépression"],
    "Facteurs favorisants",
    "Certaines infections virales augmentent la fréquence des toxidermies : exanthème sous amoxicilline au cours d’une mononucléose (EBV) dans la plupart des cas, sans contre-indication définitive ultérieure ; infection par le VIH (toxidermies au cotrimoxazole bien plus fréquentes) ; réactivations virales (HHV-6, EBV, CMV) au cours du DRESS. Immunodépression, lupus, terrain génétique (HLA-B*58:01 et allopurinol, HLA-B*15:02 et carbamazépine chez les Asiatiques, HLA-B*57:01 et abacavir) favorisent aussi les toxidermies.",
    CEDEF, saisie=multiple("+Mononucléose traitée par amoxicilline", "+Infection par le VIH", "Vaccination BCG ancienne", "+HLA-B*57:01 sous abacavir", "Varicelle ancienne guérie", "Vaccination récente contre la grippe")))
C(Carte("toxi-nec", "115-06", "maladies", "Nécrolyse épidermique", "multi", 1,
    "Signes de nécrolyse épidermique (Stevens-Johnson, Lyell) ?",
    ["Décollement cutané, Nikolsky positif, érosions muqueuses, fièvre, cocardes atypiques"],
    ["Surface décollée", "Réanimation"],
    "Nécrolyse",
    "Nécrolyse épidermique, 4 à 28 jours après l’introduction du médicament : fièvre et brûlures cutanées, érosions muqueuses (bouche, yeux, organes génitaux), lésions en cocardes atypiques et bulles, décollement épidermique avec signe de Nikolsky positif (peau en « linge mouillé »). Syndrome de Stevens-Johnson : décollement < 10 % de la surface corporelle ; Lyell : > 30 % ; chevauchement entre les deux. Mortalité 20 à 25 % pour le Lyell. Arrêt de tous les médicaments suspects, prise en charge en centre spécialisé (brûlés, réanimation), contre-indication définitive.",
    PNDS, saisie=multiple("+Signe de Nikolsky", "Muqueuses respectées", "+Décollement épidermique", "+Fièvre", "Prurit isolé sans lésion", "Papules folliculaires isolées")))
C(Carte("toxi-urticaire", "115-07", "maladies", "Urticaire médicamenteuse", "truefalse", 2,
    "Urticaire médicamenteuse : vrai ou faux ?",
    ["Papules fugaces, arrêt du médicament suspect, allergologie à distance"],
    ["Moins de 24 heures", "Bêtalactamines"],
    "Urticaire",
    "Urticaire : papules œdémateuses érythémateuses, prurigineuses, mobiles et fugaces (chaque lésion dure moins de 24 heures), survenant dans les minutes ou heures suivant la prise (médicament IgE-dépendant ou histaminolibérateur : bêtalactamines, AINS, produits de contraste, morphiniques). Elle impose l’arrêt du médicament suspect et la recherche de signes d’anaphylaxie ; bilan allergologique à distance (4 à 6 semaines) avant toute réintroduction ou contre-indication définitive.",
    CEDEF, saisie=vrai_faux("V Chaque papule disparaît en moins de 24 heures | Chaque papule persiste plusieurs jours", "V Le médicament suspect doit être arrêté | Le médicament suspect est poursuivi", "F Elle autorise la poursuite du médicament sous antihistaminique | Elle impose l’arrêt du médicament suspect", "V Un bilan allergologique est fait à distance | Un bilan allergologique est inutile")))
C(Carte("toxi-anaphylaxie", "115-08", "prises-en-charge", "Anaphylaxie médicamenteuse", "order", 1,
    "Classe la prise en charge d’un choc anaphylactique médicamenteux.",
    ["Arrêt du médicament, adrénaline IM, position, remplissage, surveillance, déclaration"],
    ["0,01 mg/kg", "Tryptase"],
    "Anaphylaxie",
    "Angioœdème (œdème du visage, de la langue, de la glotte : dysphonie, dyspnée) et choc anaphylactique (hypotension, bronchospasme, signes cutanés et digestifs) sont des urgences. Conduite : arrêt immédiat de l’administration du médicament, adrénaline intramusculaire (0,01 mg/kg, 0,5 mg maximum chez l’adulte, renouvelable), position allongée jambes surélevées, oxygène, remplissage, puis surveillance prolongée ; dosage de la tryptase ; déclaration de pharmacovigilance et bilan allergologique. Les antihistaminiques et corticoïdes ne sont pas le traitement de première ligne.",
    CEDEF, saisie=ordre("Arrêt immédiat du médicament", "Adrénaline intramusculaire", "Position allongée jambes surélevées", "Remplissage vasculaire", "Surveillance et dosage de la tryptase")))
C(Carte("toxi-types", "115-09", "signes", "Types de lésions induites par les médicaments", "match", 2,
    "Associe chaque toxidermie à son aspect.",
    ["EMP : morbilliforme ; PEAG : pustules ; érythème pigmenté fixe : plaque récidivant au même site"],
    ["Délai", "Pustules"],
    "Sémiologie",
    "Exanthème maculopapuleux : éruption morbilliforme ou scarlatiniforme, 4 à 14 jours après le début, prurit, bénin. Pustulose exanthématique aiguë généralisée (PEAG) : nappes érythémateuses couvertes de petites pustules amicrobiennes, fièvre, 1 à 4 jours après la prise (pristinamycine, aminopénicillines, diltiazem). Érythème pigmenté fixe : plaque arrondie érythémateuse puis pigmentée, récidivant exactement au même endroit à chaque prise (paracétamol, AINS). Autres : photosensibilité, vascularite, pseudolymphome.",
    CEDEF, saisie=appariement(("Exanthème maculopapuleux", "Éruption morbilliforme vers J8"), ("Pustulose exanthématique aiguë généralisée", "Pustules amicrobiennes sur nappes érythémateuses"), ("Érythème pigmenté fixe", "Plaque récidivant au même site"), ("Nécrolyse épidermique", "Décollement cutané et érosions muqueuses"))))
C(Carte("toxi-imputabilite", "115-10", "methodologie", "Imputabilité d’un médicament", "multi", 2,
    "Critères d’imputabilité d’un médicament devant une toxidermie ?",
    ["Délai compatible, évolution à l’arrêt, réintroduction, sémiologie, données bibliographiques"],
    ["Chronologie", "Calendrier"],
    "Imputabilité",
    "Imputabilité intrinsèque (méthode française) : critères chronologiques (délai d’apparition compatible selon le type de toxidermie, évolution favorable à l’arrêt, effet de la réintroduction, généralement non réalisée volontairement) et sémiologiques (aspect clinique évocateur, absence d’autre cause, examens complémentaires) ; imputabilité extrinsèque : données de la littérature sur le médicament. Établir un calendrier précis de toutes les prises médicamenteuses. Déclaration au centre régional de pharmacovigilance, remise d’une carte d’allergie.",
    ANSM, saisie=multiple("+Délai entre la prise et l’éruption", "+Évolution après l’arrêt", "+Aspect clinique évocateur", "Forme galénique du médicament", "Prix du médicament", "Ancienneté de la mise sur le marché")))
C(Carte("toxi-dress", "115-11", "maladies", "DRESS", "multi", 2,
    "DRESS : quels éléments orientent vers ce diagnostic ?",
    ["Délai 2-6 semaines, fièvre, œdème du visage, éosinophilie, atteinte hépatique, adénopathies"],
    ["Allopurinol", "HHV-6"],
    "DRESS",
    "Le DRESS survient 2 à 6 semaines après l’introduction du médicament (anticonvulsivants aromatiques, allopurinol, sulfamides, minocycline, abacavir) : éruption étendue, œdème du visage, fièvre élevée, polyadénopathies, hyperéosinophilie, lymphocytes hyperbasophiles, atteintes viscérales (hépatite surtout, néphrite, pneumopathie, myocardite) ; réactivations virales (HHV-6). Évolution prolongée avec rechutes ; mortalité environ 5 %. Arrêt du médicament, corticothérapie locale forte ou générale selon la gravité.",
    CEDEF, saisie=multiple("+Délai de 2 à 6 semaines après l’introduction", "Pâleur du visage", "+Hyperéosinophilie", "+Hépatite", "Délai de quelques minutes", "Décollement cutané étendu")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "toxi-def": "edn-115-01-v58",
    "toxi-frequence": "edn-115-03-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("toxi-v-lyell", "115-06", "maladies", "Nécrolyse épidermique", "single", 6,
    "Fièvre, érosions buccales, décollement de 40 % de la peau sous lamotrigine ?",
    ["Syndrome de Lyell"],
    ["Surface", "Nikolsky", "Réanimation"],
    "Plus de 30 %",
    "Nécrolyse épidermique : fièvre, érosions muqueuses, décollement cutané avec signe de Nikolsky. Stevens-Johnson < 10 % de surface décollée, chevauchement 10-30 %, Lyell (NET) > 30 %. Médicaments : allopurinol, sulfamides, anticonvulsivants (lamotrigine, carbamazépine), névirapine. Arrêt du médicament, centre spécialisé.",
    PNDS, saisie=unique("+Syndrome de Lyell", "Syndrome de Stevens-Johnson", "Érythème polymorphe", "DRESS")))
C(Carte("toxi-v-angio", "115-08", "maladies", "Angioœdème et anaphylaxie", "truefalse", 6,
    "Angioœdème et choc anaphylactique médicamenteux : vrai ou faux ?",
    ["IEC bradykinique, adrénaline IM"],
    ["Médiateur", "Larynx", "Intramusculaire"],
    "Deux mécanismes",
    "Angioœdème histaminique (avec urticaire) : antihistaminiques, adrénaline si gravité. Angioœdème bradykinique (IEC, sans urticaire) : résiste aux antihistaminiques et aux corticoïdes ; icatibant si atteinte laryngée. Choc anaphylactique : arrêt du médicament, adrénaline IM 0,5 mg chez l’adulte, remplissage.",
    CEDEF, saisie=vrai_faux("V Un angioœdème des IEC est bradykinique | Un angioœdème des IEC est histaminique",
                            "V L’adrénaline IM traite le choc anaphylactique | Les antihistaminiques traitent le choc anaphylactique",
                            "F Un angioœdème bradykinique répond aux antihistaminiques | Un angioœdème bradykinique résiste aux antihistaminiques")))
C(Carte("toxi-v-urt", "115-07", "prises-en-charge", "Urticaire médicamenteuse", "single", 6,
    "Urticaire après amoxicilline, sans signe de gravité. Conduite ?",
    ["Arrêt et bilan allergologique"],
    ["Pénicilline", "Tests", "Carte d’allergie"],
    "Ne pas réintroduire",
    "Urticaire médicamenteuse : arrêter le médicament suspect, antihistaminique, rechercher des signes de gravité (angioœdème, anaphylaxie), déclarer et faire un bilan allergologique à distance (tests cutanés, test de provocation) pour éviter une étiquette d’allergie abusive.",
    CEDEF, saisie=unique("+Arrêt et bilan allergologique", "Poursuite avec un antihistaminique", "Corticothérapie au long cours", "Réintroduction à demi-dose")))
C(Carte("toxi-v-peag", "115-09", "maladies", "Types de toxidermies", "single", 6,
    "Pustules amicrobiennes sur fond rouge, fièvre, 48 h après un antibiotique ?",
    ["PEAG"],
    ["Plis", "Polynucléaires", "Délai court"],
    "Petites lésions en tête d’épingle",
    "Types de toxidermies : exanthème maculopapuleux (le plus fréquent, 4-14 jours), PEAG (pustules amicrobiennes des plis, fièvre, hyperleucocytose, 1-4 jours, souvent antibiotiques), érythème pigmenté fixe (récidive au même site), urticaire, DRESS, nécrolyse épidermique.",
    CEDEF, saisie=unique("+PEAG", "Érythème pigmenté fixe", "Psoriasis pustuleux", "Folliculite")))
C(Carte("toxi-v-imput", "115-10", "sante-publique", "Imputabilité d’une toxidermie", "truefalse", 6,
    "Imputer un médicament devant une toxidermie : vrai ou faux ?",
    ["Délai, évolution à l’arrêt, déclaration"],
    ["Chronologie", "Pharmacovigilance", "Sémiologie"],
    "Imputabilité",
    "Imputabilité : critères chronologiques (délai compatible avec le type de réaction, évolution à l’arrêt, réintroduction, déconseillée dans les formes graves), sémiologiques et bibliographiques. Le médicament introduit récemment est le plus suspect. Déclaration au centre régional de pharmacovigilance.",
    ANSM, saisie=vrai_faux("V La réintroduction est déconseillée dans les formes graves | La réintroduction est conseillée dans les formes graves",
                           "V Le délai d’apparition oriente l’imputabilité | Le délai d’apparition est sans intérêt pour l’imputabilité",
                           "F Le médicament le plus ancien est le plus suspect | Le médicament introduit récemment est le plus suspect")))
C(Carte("toxi-v-dress", "115-11", "maladies", "DRESS", "single", 6,
    "Fièvre, éruption, œdème facial, éosinophilie, 4 semaines après allopurinol ?",
    ["DRESS"],
    ["Délai long", "Foie", "Réactivation virale"],
    "Hypersensibilité retardée",
    "DRESS : délai long (2 à 6 semaines), fièvre, éruption étendue, œdème du visage, adénopathies, hyperéosinophilie, lymphocytes atypiques, atteinte viscérale (foie, rein, poumon), réactivation virale (HHV-6). Médicaments : allopurinol, anticonvulsivants, sulfamides, minocycline.",
    CEDEF, saisie=unique("+DRESS", "Syndrome de Lyell", "Urticaire aiguë", "Rougeole")))
C(Carte("toxi-w-nec-scorten", "115-06", "scores", "Nécrolyse épidermique", "single", 6,
    "Score pronostique d’une nécrolyse épidermique toxique ?",
    ["SCORTEN"],
    ["Mortalité", "Décollement", "Critères"],
    "Pronostic vital",
    "Le SCORTEN (âge, cancer, FC, surface décollée, urée, glycémie, bicarbonates) estime la mortalité. Prise en charge en centre spécialisé, arrêt du médicament, soins locaux.",
    PNDS, saisie=unique("+SCORTEN", "SCORAD", "PASI", "Score de Glasgow")))
C(Carte("toxi-w-angio-ieca", "115-08", "medicaments", "Angioœdème médicamenteux", "single", 6,
    "Angioœdème de la langue sans urticaire chez un patient sous IEC : mécanisme ?",
    ["Bradykinique"],
    ["Dégradation", "Kinines", "Sans prurit"],
    "Non histaminique",
    "Les IEC peuvent causer un angioœdème bradykinique, sans urticaire, résistant aux antihistaminiques et aux corticoïdes : arrêt définitif des IEC, icatibant si grave. Le choc anaphylactique se traite par adrénaline IM.",
    CEDEF, saisie=unique("+Bradykinique", "Histaminique", "Infectieux", "Allergique IgE-dépendant")))
C(Carte("toxi-w-urt-grav", "115-07", "signes", "Urticaire médicamenteuse", "single", 6,
    "Urticaire sous amoxicilline : signe imposant l’adrénaline ?",
    ["Hypotension"],
    ["Choc", "Pression artérielle", "Anaphylaxie"],
    "Atteinte systémique",
    "Une urticaire médicamenteuse avec hypotension, dyspnée, bronchospasme ou œdème laryngé signe une anaphylaxie : adrénaline IM. Sans gravité : arrêt du médicament, antihistaminique, bilan allergologique à distance.",
    CEDEF, saisie=unique("+Hypotension", "Prurit", "Plaques migratrices", "Papules disparaissant en 24 heures")))
C(Carte("toxi-w-types-epf", "115-09", "signes", "Types de toxidermies", "single", 6,
    "Plaque ronde violacée récidivant au même endroit à chaque prise de paracétamol ?",
    ["Érythème pigmenté fixe"],
    ["Topographie", "Récidive", "Pigmentation"],
    "Même site",
    "L’érythème pigmenté fixe récidive au même site à chaque réintroduction, laissant une pigmentation résiduelle ; c’est la seule toxidermie de diagnostic quasi certain à l’interrogatoire.",
    CEDEF, saisie=unique("+Érythème pigmenté fixe", "Urticaire", "PEAG", "Exanthème maculopapuleux généralisé")))
C(Carte("toxi-w-imput-delai", "115-10", "methodologie", "Imputabilité", "single", 6,
    "Exanthème maculopapuleux médicamenteux : délai d’apparition habituel après l’introduction ?",
    ["4 à 14 jours"],
    ["Chronologie", "Introduction", "Délai"],
    "Critère chronologique",
    "L’imputabilité repose sur le délai (EMP 4-14 j, DRESS 2-6 sem, PEAG < 4 j, urticaire minutes-heures), l’évolution à l’arrêt, la sémiologie et la bibliographie ; déclaration en pharmacovigilance.",
    ANSM, saisie=unique("+4 à 14 jours", "Quelques minutes", "6 mois", "Plus d’un an après le début")))
C(Carte("toxi-w-dress-atteinte", "115-11", "complications", "DRESS", "single", 6,
    "DRESS : atteinte viscérale la plus fréquente ?",
    ["Hépatique"],
    ["Transaminases", "Foie", "Cytolyse"],
    "Organe cible",
    "Le DRESS associe éruption, fièvre, œdème du visage, adénopathies, hyperéosinophilie, lymphocytes atypiques et atteintes viscérales (foie surtout, rein, poumon, cœur) ; réactivation de virus du groupe herpès.",
    CEDEF, saisie=unique("+Hépatique", "Oculaire", "Osseuse", "Neurologique centrale")))
C(Carte("toxi-w-def-declar", "115-01", "sante-publique", "Toxidermie", "single", 6,
    "Toxidermie grave : déclaration obligatoire auprès de ?",
    ["Pharmacovigilance"],
    ["Centre régional", "ANSM", "Effet indésirable"],
    "Signalement",
    "Toute toxidermie grave ou inattendue doit être déclarée au centre régional de pharmacovigilance ; le patient reçoit une carte d’allergie mentionnant le médicament.",
    ANSM, saisie=unique("+Pharmacovigilance", "Procureur", "ARS", "Assurance maladie")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("toxi-y-ne1", "115-06", "seuils", "Stevens-Johnson ou Lyell", "match", 5,
    "Associez la surface décollée à la forme de nécrolyse épidermique.",
    ["< 10 % : Stevens-Johnson", "10-30 % : chevauchement", "> 30 % : Lyell"],
    ["Surface", "Décollement", "Pourcentage"],
    "Classification",
    "Syndrome de Stevens-Johnson : décollement < 10 % ; chevauchement entre les deux : 10-30 % ; syndrome de Lyell (NET) : > 30 %. Mortalité 20 à 25 % pour le Lyell.",
    CEDEF, saisie=appariement(("Moins de 10 %", "Stevens-Johnson"), ("10 à 30 %", "Forme de chevauchement"), ("Plus de 30 %", "Syndrome de Lyell"))))
C(Carte("toxi-y-ne2", "115-06", "signes", "Nécrolyse épidermique", "truefalse", 5,
    "Nécrolyse épidermique toxique : vrai ou faux ?",
    ["Vrai"],
    ["Délai", "Muqueuses", "Peau"],
    "Sémiologie",
    "Nécrolyse épidermique : 4 à 28 jours après l’introduction du médicament ; fièvre, érosions muqueuses (bouche, yeux, organes génitaux), décollement en « linge mouillé », Nikolsky positif.",
    CEDEF, saisie=vrai_faux("V Elle survient 4 à 28 jours après l’introduction | Elle survient dans l’heure suivant la prise",
                          "V Les organes génitaux peuvent être atteints | Les muqueuses sont épargnées",
                          "V La peau décollée prend un aspect de linge mouillé | La peau décollée prend un aspect de cible")))
C(Carte("toxi-y-ne3", "115-06", "prises-en-charge", "Conduite devant une nécrolyse", "multi", 4,
    "Nécrolyse épidermique toxique : premières mesures ?",
    ["Arrêt des médicaments suspects", "Centre spécialisé", "Contre-indication définitive"],
    ["Brûlés", "Pharmacovigilance", "Imputabilité"],
    "Urgence",
    "Arrêt de tous les médicaments suspects, prise en charge en centre spécialisé (brûlés, dermatologie), soins de support, déclaration de pharmacovigilance et contre-indication définitive du médicament imputable.",
    ANSM, saisie=multiple("+Arrêt des médicaments suspects", "+Centre spécialisé", "+Contre-indication définitive", "Corticothérapie générale à forte dose", "Réintroduction test à distance")))
C(Carte("toxi-y-dr1", "115-11", "biologie", "Biologie du DRESS", "multi", 5,
    "DRESS : anomalies biologiques évocatrices ?",
    ["Éosinophilie", "Lymphocytes hyperbasophiles", "Cytolyse hépatique", "Réactivation d’HHV-6"],
    ["Sang", "Foie", "Virus"],
    "Biologie",
    "DRESS : hyperéosinophilie, lymphocytes hyperbasophiles, cytolyse hépatique, atteinte rénale possible, réactivation de virus du groupe herpès (HHV-6, EBV, CMV).",
    CEDEF, saisie=multiple("+Éosinophilie", "+Lymphocytes hyperbasophiles", "Hypoglycémie", "+Réactivation d’HHV-6", "Thrombocytose", "Hypercalcémie")))
C(Carte("toxi-y-dr2", "115-11", "medicaments", "Médicaments du DRESS", "multi", 5,
    "Médicaments classiques du DRESS ?",
    ["Allopurinol", "Carbamazépine", "Lamotrigine", "Sulfamides"],
    ["Goutte", "Épilepsie", "Antibiotique"],
    "Imputabilité",
    "DRESS : allopurinol, anticonvulsivants aromatiques (carbamazépine, phénytoïne, phénobarbital), lamotrigine, sulfamides (dont sulfasalazine), minocycline.",
    ANSM, saisie=multiple("+Allopurinol", "+Carbamazépine", "+Lamotrigine", "Lévothyroxine", "Paracétamol", "Oméprazole")))
C(Carte("toxi-y-dr3", "115-11", "prises-en-charge", "Évolution et traitement du DRESS", "truefalse", 5,
    "Évolution et traitement d’un DRESS : vrai ou faux ?",
    ["Vrai"],
    ["Rechutes", "Cortisone", "Mortalité"],
    "Évolution",
    "Évolution prolongée avec rechutes ; mortalité environ 5 % ; arrêt du médicament ; corticothérapie locale forte ou générale selon la gravité.",
    CEDEF, saisie=vrai_faux("V L’évolution est prolongée avec rechutes | L’évolution est brève sans rechute",
                          "V La mortalité est d’environ 5 % | La mortalité est d’environ 50 %",
                          "V Une corticothérapie locale forte est possible | Les dermocorticoïdes sont contre-indiqués")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("toxi-s-typ1", "115-09", "signes", "Délai de l’exanthème maculopapuleux", "single", 5,
    "Exanthème maculopapuleux médicamenteux : délai d’apparition après le début ?",
    ["4 à 14 jours"],
    ["Morbilliforme", "Sensibilisation", "Chronologie"],
    "Chronologie",
    "L’exanthème maculopapuleux (morbilliforme) apparaît 4 à 14 jours après le début du médicament ; l’érythème pigmenté fixe récidive exactement au même endroit à chaque prise (seule toxidermie de diagnostic quasi certain à l’interrogatoire) ; la PEAG survient en 48 h.",
    CEDEF, saisie=unique("+4 à 14 jours", "Moins d’une heure", "6 mois", "2 ans")))
C(Carte("toxi-s-typ2", "115-09", "signes", "Urticaire médicamenteuse", "single", 5,
    "Urticaire quelques minutes après une injection d’antibiotique : mécanisme ?",
    ["Hypersensibilité immédiate IgE"],
    ["Anaphylaxie", "Délai court", "Mastocyte"],
    "Mécanisme",
    "L’urticaire et l’anaphylaxie survenant dans les minutes ou l’heure suivant la prise relèvent d’une hypersensibilité immédiate (IgE) ; les toxidermies retardées (exanthème, DRESS, Lyell) sont médiées par les lymphocytes T.",
    CEDEF, saisie=unique("+Hypersensibilité immédiate IgE", "Hypersensibilité retardée T", "Complexes immuns circulants", "Phototoxicité de contact solaire")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("toxi-h-def1", "115-01", "maladies", "Toxidermie : voie", "single", 5,
    "Eczéma après application d’une crème antibiotique : terme approprié ?",
    ["Eczéma de contact"],
    ["Topique", "Systémique"],
    "Définition",
    "Toxidermie : réaction cutanée ou muqueuse due à un médicament administré par voie systémique. Les réactions aux topiques appliqués sur la peau relèvent de l’eczéma de contact. Toute réaction grave ou inattendue doit être déclarée au centre régional de pharmacovigilance.",
    CEDEF, saisie=unique("+Eczéma de contact", "Toxidermie", "Urticaire chronique", "Eczéma atopique")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("toxi-g-urt1", "115-07", "methodologie", "Urticaire médicamenteuse : étiquette", "single", 5,
    "Urticaire sous amoxicilline guérie : pourquoi un bilan allergologique ?",
    ["Éviter une étiquette abusive"],
    ["Tests cutanés", "Réintroduction"],
    "Suivi",
    "Urticaire médicamenteuse : papules œdémateuses érythémateuses fugaces ; arrêt du médicament suspect ; adrénaline si signes d’anaphylaxie (hypotension, dyspnée). Bilan allergologique à distance pour confirmer ou exclure l’allergie et éviter une étiquette d’allergie abusive.",
    CEDEF, saisie=unique("+Éviter une étiquette abusive", "Doser les IgE totales", "Prescrire un antihistaminique à vie", "Contre-indiquer définitivement les céphalosporines")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("toxi-e-adr1", "115-08", "medicaments", "Adrénaline IM : dose", "single", 4,
    "Anaphylaxie de l’adulte : dose maximale d’adrénaline IM par injection ?",
    ["0,5 mg"],
    ["0,01 mg/kg", "Cuisse", "Renouvelable"],
    "Dose",
    "Adrénaline IM 0,01 mg/kg (0,5 mg maximum chez l’adulte) à la face antérolatérale de la cuisse, renouvelable à 5 min ; corticoïdes ne sont pas le traitement de première ligne ; puis surveillance prolongée (réaction biphasique).",
    ANSM, saisie=unique("+0,5 mg", "5 mg", "0,05 mg", "1 g")))
C(Carte("toxi-e-cort1", "115-08", "medicaments", "Anaphylaxie : corticoïdes", "single", 4,
    "Choc anaphylactique : place des corticoïdes ?",
    ["Pas en première ligne"],
    ["Adrénaline", "Délai d’action", "Biphasique"],
    "Place",
    "Le traitement de première ligne de l’anaphylaxie est l’adrénaline IM ; les corticoïdes et antihistaminiques ne sont pas le traitement de première ligne (action retardée).",
    ANSM, saisie=unique("+Pas en première ligne", "Avant l’adrénaline", "À la place de l’adrénaline", "En bolus initial")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("toxi-a-mec1", "115-02", "mecanismes", "Mécanismes des toxidermies", "match", 3,
    "Toxidermie et mécanisme : appariez.",
    ["Appariement"],
    ["Délai", "Immunologie"],
    "Mécanismes",
    "Urticaire et anaphylaxie : hypersensibilité immédiate IgE-dépendante (minutes à 1 heure après la prise). Exanthème maculopapuleux, DRESS, érythème pigmenté fixe, nécrolyse : hypersensibilité retardée à médiation cellulaire T. Angioœdème aux IEC : bradykinine. Syndrome mains-pieds : toxicité directe. La plupart des toxidermies sont immunologiques.",
    CEDEF, saisie=appariement(("Anaphylaxie", "IgE-dépendante"), ("Érythème pigmenté fixe", "Lymphocytes T"), ("Angioœdème aux IEC", "Bradykinine"), ("Syndrome mains-pieds", "Toxicité directe"))))
C(Carte("toxi-a-mec2", "115-02", "mecanismes", "Hypersensibilité retardée", "unique", 3,
    "Exanthème maculopapuleux médicamenteux : mécanisme ?",
    ["Hypersensibilité retardée T"],
    ["Délai", "Lymphocytes"],
    "Mécanisme",
    "Les toxidermies retardées (exanthème, DRESS, nécrolyse épidermique) relèvent d’une hypersensibilité retardée à médiation cellulaire T, survenant 4 à 14 jours après l’introduction.",
    CEDEF, saisie=unique("+Hypersensibilité retardée T", "IgE spécifiques", "Complexes immuns", "Toxicité directe dose-dépendante")))
C(Carte("toxi-a-pho1", "115-04", "mecanismes", "Photosensibilité médicamenteuse", "match", 3,
    "Type de photosensibilité et caractéristique : appariez.",
    ["Appariement"],
    ["Soleil", "Médicament"],
    "Photosensibilité",
    "Phototoxicité (la plus fréquente) : survient chez tout sujet exposé, dès la première prise, dose-dépendante, aspect de coup de soleil (cyclines, amiodarone). Photoallergie : chez certains sujets seulement après sensibilisation, eczéma débordant les zones exposées.",
    CEDEF, saisie=appariement(("Phototoxicité", "Dès la première prise"), ("Photoallergie", "Après sensibilisation"), ("Cyclines", "Phototoxicité fréquente"))))
C(Carte("toxi-a-pho2", "115-04", "mecanismes", "Phototoxicité", "truefalse", 3,
    "Photosensibilité médicamenteuse : vrai ou faux ?",
    ["Évaluer"],
    ["Coup de soleil", "Exposition"],
    "Photosensibilité",
    "La phototoxicité est la plus fréquente : elle survient chez tout sujet exposé, dès la première prise, aspect de coup de soleil limité aux zones exposées. La photoallergie, immunologique, nécessite une sensibilisation et déborde les zones exposées.",
    CEDEF, saisie=vrai_faux("V Phototoxicité la plus fréquente | Photoallergie la plus fréquente", "V Phototoxicité dès la première prise | Phototoxicité après sensibilisation", "V Photoallergie déborde les zones exposées | Photoallergie limitée aux zones exposées")))
C(Carte("toxi-a-ter1", "115-05", "etiologies", "Terrain des toxidermies", "multiple", 3,
    "Toxidermies : facteurs de terrain favorisants ?",
    ["Infection par le VIH", "Infection à EBV", "HLA-B*15:02 et carbamazépine"],
    ["Génétique", "Viral"],
    "Terrain",
    "Les infections virales (VIH : toxidermies au cotrimoxazole bien plus fréquentes ; EBV : éruption sous amoxicilline, sans contre-indication définitive ultérieure) et l’immunosuppression favorisent les toxidermies. Terrain génétique : HLA-B*15:02 et carbamazépine chez les Asiatiques, HLA-B*57:01 et abacavir.",
    CEDEF, saisie=multiple("+Infection par le VIH", "+Infection à EBV", "+HLA-B*15:02 et carbamazépine", "Groupe sanguin O", "Phototype clair")))
C(Carte("toxi-a-ter2", "115-05", "etiologies", "Amoxicilline et mononucléose", "unique", 3,
    "Éruption sous amoxicilline au cours d’une mononucléose : conséquence ?",
    ["Pas de contre-indication définitive"],
    ["EBV", "Exanthème"],
    "Terrain",
    "L’exanthème sous amoxicilline au cours d’une infection à EBV est lié au contexte viral et ne contre-indique pas définitivement les pénicillines.",
    CEDEF, saisie=unique("+Pas de contre-indication définitive", "Contre-indication à vie des bêtalactamines", "Désensibilisation urgente", "Allergie IgE certaine")))
C(Carte("toxi-a-frq1", "115-03", "sante-publique", "Fréquence des toxidermies", "truefalse", 2,
    "Réactions cutanées médicamenteuses en chiffres : vrai ou faux ?",
    ["Évaluer"],
    ["Hospitalisés", "Exanthème"],
    "Épidémiologie",
    "Les toxidermies touchent environ 2 à 3 % des patients hospitalisés. La plus fréquente est l’exanthème maculopapuleux, puis l’urticaire ; le pronostic est habituellement bon. Les formes graves (anaphylaxie, DRESS, nécrolyse) sont rares mais engagent le pronostic vital. Médicaments fréquents : bêtalactamines, produits de contraste.",
    CEDEF, saisie=vrai_faux("V Exanthème maculopapuleux le plus fréquent | Nécrolyse épidermique la plus fréquente", "V Formes graves rares | Formes graves majoritaires", "V Environ 2 à 3 % des hospitalisés | Environ 30 % des hospitalisés")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("toxi-c-typ1", "115-09", "medicaments", "Délai des toxidermies", "match", 3,
    "Délai après la prise et type de réaction : appariez.",
    ["Appariement"],
    ["Médicament", "Délai"],
    "Chronologie",
    "Urticaire ou anaphylaxie dans les minutes à l’heure suivant la prise : hypersensibilité immédiate (IgE). Exanthème maculopapuleux vers 7-14 jours, DRESS 2-6 semaines : toxidermies retardées médiées par les lymphocytes T. Érythème pigmenté fixe : quelques heures après une réintroduction.",
    CEDEF, saisie=appariement(("Minutes à 1 heure", "Hypersensibilité immédiate"), ("7 à 14 jours", "Exanthème maculopapuleux"), ("2 à 6 semaines", "DRESS"))))
C(Carte("toxi-c-typ2", "115-09", "signes", "Érythème pigmenté fixe", "multiple", 3,
    "Érythème pigmenté fixe : caractéristiques ?",
    ["Récidive au même site", "Pigmentation résiduelle"],
    ["Médicament", "Réintroduction"],
    "Sémiologie",
    "L’érythème pigmenté fixe récidive au même site à chaque prise, quelques heures après, en laissant une pigmentation résiduelle ; c’est la seule toxidermie de diagnostic quasi certain à l’interrogatoire.",
    CEDEF, saisie=multiple("+Récidive au même site", "+Pigmentation résiduelle", "Fièvre élevée habituelle", "Atteinte hépatique")))
C(Carte("toxi-c-typ3", "115-09", "mecanismes", "Mécanisme des toxidermies retardées", "unique", 3,
    "Toxidermies retardées : effecteurs immunologiques ?",
    ["Lymphocytes T"],
    ["Retard", "Immunité"],
    "Mécanisme",
    "Les toxidermies retardées (exanthème, DRESS, Stevens-Johnson/Lyell) sont médiées par les lymphocytes T ; l’hypersensibilité immédiate implique les IgE.",
    CEDEF, saisie=unique("+Lymphocytes T", "IgE", "Complément", "Polynucléaires neutrophiles")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("toxi-n2-def2", "115-01", "sante-publique", "Après une toxidermie grave", "multiple", 3,
    "Toxidermie grave : démarches après la phase aiguë ?",
    ["Déclaration en pharmacovigilance", "Carte d’allergie remise au patient"],
    ["Peau", "Sécurité"],
    "Suivi",
    "Toute toxidermie grave ou inattendue doit être déclarée au centre régional de pharmacovigilance ; le patient reçoit une carte d’allergie mentionnant le médicament ; contre-indication définitive à la molécule.",
    ANSM, saisie=multiple("+Déclaration en pharmacovigilance", "+Carte d’allergie remise au patient", "Réintroduction test à demi-dose", "Désensibilisation de principe")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("toxi-q2-urt1", "115-07", "prises-en-charge", "Urticaire médicamenteuse", "truefalse", 3,
    "Urticaire médicamenteuse : délais et gravité, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Allergie"],
    "Conduite",
    "Survenant dans les minutes à heures suivant la prise (bêta-lactamines, produits de contraste, AINS). Arrêt du médicament suspect ; dyspnée, œdème laryngé, hypotension signent une anaphylaxie (adrénaline IM). Bilan allergologique à 4 à 6 semaines ; contre-indication définitive si confirmé.",
    CEDEF, saisie=vrai_faux("V Bilan allergologique à 4-6 semaines | Bilan allergologique le jour même", "V Œdème laryngé : anaphylaxie | Œdème laryngé : urticaire banale", "V Délai de minutes à heures | Délai de 3 semaines typique")))

# --- couverture 2026-12 (vague 26) ---

# --- couverture 2026-12 (vague 32) ---
C(Carte("toxi-z2-def1", "115-01", "medicaments", "Toxidermie et voie d’administration", "unique", 2,
    "Eczéma après crème médicamenteuse : est-ce une toxidermie ?",
    ["Non, allergie de contact"],
    ["Peau", "Médicament"],
    "Voie",
    "Toxidermie : effet indésirable cutanéomuqueux d’un médicament administré par voie systémique ; les réactions aux topiques appliqués sur la peau relèvent de l’eczéma de contact. Toute toxidermie grave ou inattendue doit être déclarée au centre régional de pharmacovigilance ; contre-indication définitive à la molécule.",
    CEDEF, saisie=unique("+Non, allergie de contact", "Oui, toxidermie grave", "Oui, DRESS", "Non, infection cutanée")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("toxi-a3-dress1", "115-11", "medicaments", "DRESS : médicaments responsables", "multiple", 2,
    "DRESS : médicaments classiquement en cause ?",
    ["Carbamazépine", "Allopurinol", "Sulfamides"],
    ["Éosinophilie", "Toxidermie"],
    "Médicaments",
    "DRESS : délai 2-6 semaines, fièvre, éruption étendue, œdème du visage, adénopathies, éosinophilie, lymphocytes atypiques, atteinte viscérale (hépatique surtout), réactivation de virus du groupe herpès (HHV-6). Médicaments : allopurinol, anticonvulsivants aromatiques (carbamazépine, lamotrigine), sulfamides, minocycline. Arrêt du médicament, corticothérapie locale ou générale selon la gravité.",
    CEDEF, saisie=multiple("+Carbamazépine", "+Allopurinol", "+Sulfamides", "Paracétamol", "Oméprazole")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("toxi-b3-epf1", "115-09", "maladies", "Érythème pigmenté fixe", "unique", 2,
    "Seule toxidermie de diagnostic quasi certain à l’interrogatoire ?",
    ["Érythème pigmenté fixe"],
    ["Médicament", "Récidive"],
    "Diagnostic",
    "Toxidermies : exanthème maculopapuleux (4 à 14 jours, scarlatiniforme ou morbilliforme), PEAG (pustules, 48 h, pristinamycine), urticaire et anaphylaxie (minutes), DRESS, Stevens-Johnson/Lyell. Érythème pigmenté fixe : plaque ronde violacée récidivant au même site quelques heures après une réintroduction ; c’est la seule toxidermie de diagnostic quasi certain à l’interrogatoire.",
    CEDEF, saisie=unique("+Érythème pigmenté fixe", "Exanthème maculopapuleux", "Pustulose exanthématique", "Urticaire aiguë")))
C(Carte("toxi-b3-ten1", "115-06", "prises-en-charge", "Nécrolyse épidermique : mesures", "multiple", 2,
    "Nécrolyse épidermique toxique : mesures de prise en charge ?",
    ["Arrêt des médicaments suspects", "Transfert en centre spécialisé", "Déclaration de pharmacovigilance"],
    ["Décollement", "Médicament"],
    "Mesures",
    "Nécrolyse épidermique (Stevens-Johnson < 10 %, Lyell > 30 %) : arrêt des médicaments suspects, transfert en centre spécialisé (brûlés ou réanimation dermatologique), soins de support (réchauffement, nutrition, équilibre hydroélectrolytique), soins locaux, déclaration de pharmacovigilance ; SCORTEN estime la mortalité (20 à 25 % pour le Lyell).",
    PNDS, saisie=multiple("+Arrêt des médicaments suspects", "+Transfert en centre spécialisé", "+Déclaration de pharmacovigilance", "Corticoïdes à forte dose d’emblée", "Réintroduction test du médicament")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("toxi-e3-mec1", "115-02", "mecanismes", "Toxidermies : mécanismes", "match", 2,
    "Toxidermie et délai d’apparition typique : appariez.",
    ["Appariement"],
    ["Médicament", "Peau"],
    "Délais",
    "Mécanismes des toxidermies : hypersensibilité immédiate IgE (urticaire, angiœdème, anaphylaxie : minutes à heures), hypersensibilité retardée à médiation T (exanthème maculopapuleux : 4 à 14 jours ; DRESS : 2 à 8 semaines ; nécrolyse épidermique : 7 à 21 jours ; PEAG : quelques heures à 2 jours) ; érythème pigmenté fixe (récidive au même site).",
    CEDEF, saisie=appariement(("Anaphylaxie", "Minutes"), ("Exanthème maculopapuleux", "4 à 14 jours"), ("DRESS", "2 à 8 semaines"), ("Pustulose exanthématique aiguë", "Quelques heures à 2 jours"))))
C(Carte("toxi-e3-ter1", "115-05", "etiologies", "Toxidermies : terrain", "truefalse", 2,
    "Toxidermie et infections virales : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Médicament", "Virus"],
    "Terrain",
    "Les infections virales et l’immunosuppression favorisent les toxidermies : VIH (fréquence très augmentée, notamment au cotrimoxazole), mononucléose sous aminopénicilline (éruption quasi constante, sans contre-indication définitive ultérieure), réactivation de HHV6 dans le DRESS, terrain génétique (HLA-B*57:01 et abacavir, HLA-B*58:01 et allopurinol).",
    CEDEF, saisie=vrai_faux("V Fréquence accrue avec le VIH | Fréquence réduite avec le VIH", "V Amoxicilline et mononucléose : pas de contre-indication définitive | Amoxicilline et mononucléose : contre-indication définitive", "F HLA sans rôle | HLA-B*57:01 et abacavir")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("toxi-f3-imp1", "115-01", "medicaments", "Toxidermie : imputabilité", "multiple", 2,
    "Imputabilité d’une toxidermie : critères chronologiques ?",
    ["Délai d’introduction compatible", "Évolution favorable à l’arrêt", "Absence d’autre cause"],
    ["Médicament", "Peau"],
    "Imputabilité",
    "Toxidermie : réaction cutanée ou muqueuse liée à un médicament administré par voie systémique (≠ eczéma de contact après application locale) ; imputabilité : délai d’apparition compatible (7-21 jours pour une première exposition, plus court en cas de réintroduction), évolution à l’arrêt (dechallenge), réintroduction (rechallenge, à éviter si grave), sémiologie, autres causes ; déclaration en pharmacovigilance.",
    ANSM, saisie=multiple("+Délai d’introduction compatible", "+Évolution favorable à l’arrêt", "+Absence d’autre cause", "Réintroduction volontaire en cas de forme grave", "Délai de 5 ans")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("toxi-g3-dress1", "115-09", "maladies", "DRESS : critères", "multiple", 3,
    "DRESS : éléments évocateurs ?",
    ["Œdème du visage", "Hyperéosinophilie", "Délai de 2 à 8 semaines"],
    ["Médicament", "Peau"],
    "DRESS",
    "DRESS (syndrome d’hypersensibilité médicamenteuse) : délai long (2-8 semaines), éruption étendue, œdème du visage, fièvre, adénopathies, hyperéosinophilie, lymphocytes atypiques, atteinte viscérale (hépatite, néphrite) ; médicaments : allopurinol, anticonvulsivants aromatiques, sulfamides, minocycline ; réactivation HHV-6.",
    CEDEF, saisie=multiple("+Œdème du visage", "+Hyperéosinophilie", "+Délai de 2 à 8 semaines", "Délai de quelques minutes", "Bulles tendues")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("toxi-l3-typ1", "115-09", "maladies", "Toxidermies : types", "match", 2,
    "Associer chaque toxidermie à son trait",
    ["Appariement"],
    ["Médicament", "Peau"],
    "Types",
    "Érythème pigmenté fixe : plaque ronde violacée récidivant au même site quelques heures après une réintroduction (seule toxidermie de diagnostic quasi certain à l’interrogatoire) ; PEAG : nappes érythémateuses couvertes de petites pustules amicrobiennes, début en 1 à 4 jours ; DRESS (syndrome d’hypersensibilité médicamenteuse) : 2 à 8 semaines ; exanthème maculopapuleux : 4 à 14 jours ; urticaire et anaphylaxie : minutes ; Stevens-Johnson/Lyell.",
    CEDEF, saisie=appariement(("Érythème pigmenté fixe", "Récidive au même site"), ("PEAG", "Pustules amicrobiennes"), ("DRESS", "Début après 2 à 8 semaines"), ("Anaphylaxie", "Quelques minutes"))))
C(Carte("toxi-l3-def1", "115-01", "maladies", "Toxidermie : définition", "truefalse", 2,
    "Définition d’une toxidermie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Médicament", "Peau"],
    "Définition",
    "Une toxidermie est un effet indésirable cutanéomuqueux d’un médicament administré par voie systémique ; les réactions aux topiques appliqués sur la peau relèvent de l’eczéma de contact ; délai typique de 7 à 21 jours pour une première exposition, plus court en cas de réintroduction ; toute toxidermie grave ou inattendue doit être déclarée au centre régional de pharmacovigilance ; carte d’allergie, contre-indication définitive à la molécule si grave.",
    CEDEF, saisie=vrai_faux("V Médicament administré par voie systémique | Médicament appliqué sur la peau", "V Déclaration à la pharmacovigilance | Déclaration facultative pour les formes graves", "F Délai de 7 à 21 jours lors d’une réintroduction | Délai de 7 à 21 jours lors d’une première exposition")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("toxi-o3-typ1", "115-09", "signes", "Toxidermies : délais", "match", 2,
    "Associer chaque toxidermie à son délai d’apparition typique",
    ["Appariement"],
    ["Médicament", "Peau"],
    "Délais",
    "Délais des toxidermies : urticaire et anaphylaxie (minutes à heures) ; érythème pigmenté fixe (plaque ronde violacée récidivant au même site quelques heures après une réintroduction : c’est la seule toxidermie de diagnostic quasi certain à l’interrogatoire) ; exanthème maculopapuleux (morbilliforme ou scarlatiniforme, 4 à 14 jours après le début du médicament) ; Stevens-Johnson/Lyell (7 à 21 jours) ; syndrome d’hypersensibilité médicamenteuse (DRESS, 2 à 6 semaines, atteinte viscérale, anticonvulsivants aromatiques, allopurinol).",
    CEDEF, saisie=appariement(("Urticaire", "Minutes à heures"), ("Exanthème maculopapuleux", "4 à 14 jours"), ("DRESS", "2 à 6 semaines"), ("Érythème pigmenté fixe", "Quelques heures après réintroduction"))))

# --- couverture 2026-12 (vague 51) ---
C(Carte("toxi-s3-mor1", "115-06", "seuils", "Lyell : mortalité", "unique", 2,
    "Syndrome de Lyell : mortalité approximative ?",
    ["Environ 20 à 25 %"],
    ["Peau", "Pronostic"],
    "Mortalité",
    "Nécrolyse épidermique toxique : mortalité 20 à 25 % pour le Lyell, plus faible pour le syndrome de Stevens-Johnson ; le score SCORTEN estime la mortalité à l’admission ; arrêt du médicament suspect, prise en charge en centre spécialisé, soins locaux et soins de support (réchauffement, apports hydroélectrolytiques, nutrition).",
    CEDEF, saisie=unique("+Environ 20 à 25 %", "Moins de 1 % des cas", "Environ 5 % des cas", "Plus de 80 % des cas")))
C(Carte("toxi-s3-ica1", "115-08", "prises-en-charge", "Angioœdème bradykinique : traitement", "unique", 2,
    "Angioœdème laryngé sous IEC, sans urticaire : traitement spécifique ?",
    ["Icatibant"],
    ["Larynx", "Bradykinine"],
    "Traitement",
    "Angioœdème bradykinique (IEC) : pas d’urticaire, peu sensible aux antihistaminiques et aux corticoïdes ; icatibant si atteinte laryngée, arrêt définitif de l’IEC puis surveillance prolongée ; choc anaphylactique : adrénaline IM à la face antérolatérale de la cuisse ; bilan allergologique à distance.",
    PNDS, saisie=unique("+Icatibant", "Corticoïdes seuls", "Antihistaminique H1 seul", "Bêta-2 mimétique inhalé")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("toxi-t3-ci1", "115-07", "prises-en-charge", "Urticaire médicamenteuse confirmée", "unique", 2,
    "Urticaire médicamenteuse confirmée par le bilan allergologique : conséquence ?",
    ["Contre-indication définitive"],
    ["Peau", "Allergie"],
    "Conséquence",
    "Urticaire médicamenteuse : survenant dans les minutes à heures suivant la prise (bêta-lactamines, AINS, produits de contraste) ; rechercher des signes de gravité (anaphylaxie) ; arrêt du médicament ; bilan allergologique : contre-indication définitive si confirmé, carte d’allergie.",
    CEDEF, saisie=unique("+Contre-indication définitive", "Réintroduction à demi-dose", "Prémédication par antihistaminique puis reprise", "Aucune conséquence pratique")))

# --- questions nouvelles v69 ---
C(Carte("v69-115-01", "115-10", "prises-en-charge", "Plusieurs suspects", "unique", 5,
    "Toxidermie grave, cinq médicaments en cours : lesquels arrêter ?",
    ["Tous les non indispensables"],
    ["Pronostic lié à la rapidité", "Avis de pharmacovigilance"],
    "Ne pas attendre la preuve",
    "Le pronostic dépend de la rapidité de l’arrêt : on supprime tout médicament suspect ou inutile, puis on établit la chronologie pour imputer.",
    ("ANSM · Pharmacovigilance, déclaration des effets indésirables ; méthode française d’imputabilité (Bégaud, actualisée 2011)", "https://ansm.sante.fr"), saisie=unique("+Tous les non indispensables", "Le dernier introduit seulement", "Aucun avant les tests", "Les injectables seulement")))
C(Carte("v69-115-02", "115-10", "seuils", "Délai de la PEAG", "unique", 7,
    "Pustulose exanthématique aiguë généralisée : quel délai après la prise ?",
    ["Moins de 4 jours"],
    ["Pristinamycine, amoxicilline", "Plis puis tronc"],
    "Le plus court",
    "La PEAG survient en 1 à 4 jours, avec fièvre et pustules non folliculaires des grands plis ; guérison en deux semaines après l’arrêt.",
    ("ANSM · Pharmacovigilance, déclaration des effets indésirables ; méthode française d’imputabilité (Bégaud, actualisée 2011)", "https://ansm.sante.fr"), saisie=unique("+Moins de 4 jours", "2 à 8 semaines", "3 à 6 mois", "1 an")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-115-01", "115-07", "signes", "Toxidermies", "unique", 5,
    "Urticaire médicamenteuse : durée maximale d’une plaque au même endroit ?",
    ["24 heures"],
    ["Migratrice", "Prurit"],
    "Repère",
    "Chaque plaque disparaît sans trace en moins de 24 h ; au-delà, évoquer une vascularite urticarienne.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+24 heures", "1 heure", "7 jours", "72 heures")))
C(Carte("v70-115-02", "115-07", "medicaments", "Toxidermies", "unique", 5,
    "Urticaire aiguë sans gravité sous antibiotique : traitement symptomatique ?",
    ["Antihistaminique H1"],
    ["Prurit", "Arrêt du suspect"],
    "Antibiothérapie",
    "Anti-H1 de 2e génération et arrêt du médicament ; l’adrénaline est réservée à l’anaphylaxie.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Antihistaminique H1", "Adrénaline IM", "Corticoïde retard", "Dermocorticoïde fort")))
C(Carte("v70-115-03", "115-08", "medicaments", "Angioœdème", "unique", 5,
    "Angioœdème bradykinique : l’adrénaline est-elle efficace ?",
    ["Non, l’histamine n’est pas en cause"],
    ["Icatibant", "C1-inhibiteur"],
    "Principe",
    "Ni adrénaline, ni corticoïdes, ni anti-H1 : icatibant ou concentré de C1-inhibiteur.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Non, l’histamine n’est pas en cause", "Non, la dose est trop faible", "Oui, par voie intramusculaire", "Oui, en aérosol")))
C(Carte("v70-115-04", "115-08", "signes", "Anaphylaxie", "unique", 5,
    "Bronchospasme et hypotension 3 minutes après une injection : grade d’anaphylaxie ?",
    ["Grade III"],
    ["Ring et Messmer", "Menace vitale"],
    "Sémiologie",
    "I : peau ; II : atteinte modérée de deux organes ; III : menace vitale ; IV : arrêt cardiaque.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Grade III", "Grade I", "Grade II", "Grade IV")))
C(Carte("v70-115-05", "115-10", "prises-en-charge", "Toxidermies", "unique", 5,
    "Premier outil pour imputer une toxidermie : que construire ?",
    ["Frise chronologique"],
    ["Dates de début et d’arrêt", "Tous les médicaments"],
    "Prise en charge",
    "La frise des prises et des signes, automédication comprise, donne l’imputabilité intrinsèque.",
    ("ANSM · Pharmacovigilance, déclaration des effets indésirables ; méthode française d’imputabilité (Bégaud, actualisée 2011)", "https://ansm.sante.fr"), saisie=unique("+Frise chronologique", "Arbre généalogique", "Test au patch d’emblée", "Carte des lésions")))
C(Carte("v70-115-06", "115-10", "etiologies", "Toxidermies", "unique", 5,
    "Érythème pigmenté fixe : quel trait oriente vers le médicament ?",
    ["Récidive au même endroit"],
    ["Plaque ronde", "Pigmentation résiduelle"],
    "Étiologie",
    "L’érythème pigmenté fixe récidive aux mêmes sites à chaque prise, en moins de 48 h.",
    ("ANSM · Pharmacovigilance, déclaration des effets indésirables ; méthode française d’imputabilité (Bégaud, actualisée 2011)", "https://ansm.sante.fr"), saisie=unique("+Récidive au même endroit", "Contagion familiale", "Atteinte des ongles", "Prurit nocturne")))
C(Carte("v70-115-07", "115-11", "germes", "DRESS", "unique", 5,
    "DRESS : quel virus se réactive souvent ?",
    ["HHV-6"],
    ["Herpesviridae", "Entretient les poussées"],
    "Microbiologie",
    "HHV-6, mais aussi EBV et CMV, se réactivent et expliquent les rebonds.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+HHV-6", "VIH", "VHB", "Papillomavirus")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-115-08", "115-10", "maladies", "Toxidermie", "unique", 4,
    "Toxidermie : comment classer la responsabilité d’un médicament ?",
    ["Score d’imputabilité"],
    ["Bégaud", "Chronologie et sémiologie"],
    "Diagnostic",
    "Imputabilité intrinsèque (chronologie, sémiologie) et extrinsèque (littérature).",
    ("ANSM · Pharmacovigilance, déclaration des effets indésirables ; méthode française d’imputabilité (Bégaud, actualisée 2011)", "https://ansm.sante.fr"), saisie=unique("+Score d’imputabilité", "Taux d’IgE totales", "Test cutané immédiat", "Dosage sérique")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-115-09", "115-06", "complications", "Nécrolyse épidermique", "unique", 5,
    "Survivant d’un Lyell : quelles séquelles sont les plus fréquentes et gênantes ?",
    ["Oculaires"],
    ["Synéchies", "Sécheresse"],
    "Complication",
    "Suivi ophtalmologique dès la phase aiguë pour prévenir la cécité.",
    ("HAS · PNDS nécrolyse épidermique (syndromes de Stevens-Johnson et de Lyell), 2017", "https://www.has-sante.fr"), saisie=unique("+Oculaires", "Digestives", "Rénales", "Cardiaques")))
C(Carte("v70-115-10", "115-11", "complications", "DRESS", "unique", 7,
    "Des mois après un DRESS : quelle maladie auto-immune surveiller ?",
    ["Thyroïdite"],
    ["TSH", "Séquelle tardive"],
    "Complication",
    "Thyroïdite et diabète de type 1 fulminant peuvent suivre un DRESS.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Thyroïdite", "Myasthénie", "Sclérose en plaques", "Maladie cœliaque")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-115-11", "115-06", "signes", "Nécrolyse épidermique", "unique", 6,
    "Lyell débutant : que ressent le patient au niveau de la peau ?",
    ["Douleur"],
    ["Brûlure", "Fièvre et muqueuses atteintes"],
    "Sémiologie",
    "Une peau douloureuse sous médicament est un signe d’alarme.",
    ("HAS · PNDS nécrolyse épidermique (syndromes de Stevens-Johnson et de Lyell), 2017", "https://www.has-sante.fr"), saisie=unique("+Douleur", "Froid", "Prurit isolé", "Anesthésie")))
C(Carte("v70-115-12", "115-07", "mecanismes", "Urticaire médicamenteuse", "unique", 7,
    "Urticaire aux AINS sans allergie : quel mécanisme ?",
    ["Blocage de la COX-1"],
    ["Leucotriènes en excès", "Réaction avec plusieurs AINS"],
    "Repère",
    "Le paracétamol à dose usuelle est en général toléré.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Blocage de la COX-1", "Anticorps IgE", "Dépôts d’immuns complexes", "Lymphocytes T")))
C(Carte("v70-115-13", "115-08", "biologie", "Anaphylaxie", "unique", 6,
    "Choc anaphylactique : quel dosage sanguin pour le confirmer ?",
    ["Tryptase"],
    ["Entre 30 min et 2 h", "Dégranulation des mastocytes"],
    "Biologie",
    "À recontrôler à distance, après 24 heures.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Tryptase", "Troponine", "Procalcitonine", "Fibrinogène")))
C(Carte("v70-115-14", "115-08", "etiologies", "Angioœdème", "unique", 7,
    "Gliptine associée à un IEC : quel risque augmente ?",
    ["Angioœdème"],
    ["Bradykinine", "Inhibition de deux enzymes"],
    "Étiologie",
    "La DPP-4 dégrade aussi la bradykinine et la substance P.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Angioœdème", "Rhabdomyolyse", "Érysipèle", "Pemphigus")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-115-15", "115-10", "scores", "Toxidermie", "unique", 8,
    "Quel algorithme impute un médicament à un Lyell ?",
    ["ALDEN"],
    ["Score de − 12 à + 10", "Délai, demi-vie, réintroduction"],
    "Évaluation",
    "Le SCORTEN évalue, lui, la mortalité.",
    ("ANSM · Pharmacovigilance, déclaration des effets indésirables ; méthode française d’imputabilité (Bégaud, actualisée 2011)", "https://ansm.sante.fr"), saisie=unique("+ALDEN", "SCORTEN", "CHADS2", "SCORAD")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-115-16", "115-06", "medicaments", "Lyell", "unique", 7,
    "Lyell : quel médicament de la goutte en est un grand pourvoyeur ?",
    ["Allopurinol"],
    ["Sulfamides et carbamazépine aussi", "Deux premiers mois"],
    "Traitement",
    "Débuter à 100 mg/j ou moins réduit le risque.",
    ("HAS · PNDS nécrolyse épidermique (syndromes de Stevens-Johnson et de Lyell), 2017", "https://www.has-sante.fr"), saisie=unique("+Allopurinol", "Probénécide", "Fébuxostat", "Ibuprofène")))
C(Carte("v70-115-17", "115-07", "mecanismes", "Urticaire", "unique", 7,
    "Urticaire à la première prise de codéine : quel mécanisme ?",
    ["Histaminolibération directe"],
    ["Sans sensibilisation", "Opiacés, vancomycine"],
    "Repère",
    "Vancomycine : ralentir la perfusion.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Histaminolibération directe", "IgE spécifiques", "Complexes immuns", "Lymphocytes T")))
C(Carte("v70-115-18", "115-11", "medicaments", "DRESS", "unique", 7,
    "DRESS avec atteinte viscérale grave : quel traitement ?",
    ["Corticothérapie générale"],
    ["Décroissance sur 3 à 6 mois", "Arrêt du médicament"],
    "Repère",
    "Sevrage trop rapide : rechute.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Corticothérapie générale", "Antibiothérapie large", "Immunoglobulines anti-D", "Plasmaphérèse seule")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-115-19", "115-08", "signes", "Anaphylaxie", "unique", 7,
    "Prurit des paumes et des plantes après injection : que craindre ?",
    ["Anaphylaxie débutante"],
    ["Signe précoce", "Arrêter la perfusion"],
    "Sémiologie",
    "Garder la voie veineuse.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Anaphylaxie débutante", "Gale", "Dyshidrose", "Toxidermie retardée")))
C(Carte("v70-115-20", "115-10", "etiologies", "Toxidermie", "unique", 7,
    "Toxidermie : quels médicaments récents sont les plus suspects ?",
    ["Introduits depuis moins de 2 mois"],
    ["Pour une première prise", "Chronologie"],
    "Étiologie",
    "Exception : IEC, angioœdème tardif.",
    ("ANSM · Pharmacovigilance, déclaration des effets indésirables ; méthode française d’imputabilité (Bégaud, actualisée 2011)", "https://ansm.sante.fr"), saisie=unique("+Introduits depuis moins de 2 mois", "Pris depuis 10 ans", "Arrêtés il y a un an", "Pris une seule fois l’an dernier")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-115-21", "115-04", "medicaments", "Photosensibilité", "unique", 7,
    "Quel AINS topique est tristement connu pour ses photoallergies ?",
    ["Kétoprofène"],
    ["Pas de soleil jusqu’à 2 semaines après", "Eczéma étendu"],
    "Traitement",
    "Vêtement couvrant.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Kétoprofène", "Piroxicam oral", "Ibuprofène", "Salicylate")))
C(Carte("v71-115-01", "115-01", "mecanismes", "Définir", "unique", 3,
    "Éruption provoquée par un comprimé ou une injection : quel mot ?",
    ["Toxidermie"],
    ["Médicament par voie générale", "Maculopapules"],
    "Mot",
    "Neuf sur dix sont bénignes. Bulles, muqueuses ou fièvre font craindre une forme grave.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Toxidermie", "Eczéma de contact", "Photosensibilité", "Prurigo")))
C(Carte("v71-115-02", "115-01", "maladies", "Peau et médicament", "unique", 2,
    "Quel mot désigne une réaction de la peau à un médicament ?",
    ["Toxidermie"],
    ["Bénigne neuf fois sur dix", "Arrêt du suspect"],
    "Mot",
    "Fièvre, muqueuses atteintes ou peau qui se décolle : formes graves.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Toxidermie", "Dermatophytie", "Génodermatose", "Photodermatose")))
C(Carte("v71-115-03", "115-09", "mecanismes", "Peau qui se décolle", "unique", 6,
    "Quelles cellules détruisent les kératinocytes dans un syndrome de Lyell ?",
    ["Lymphocytes T"],
    ["Granulysine", "Début entre 4 et 28 jours"],
    "Cellules",
    "Elles agissent aussi dans l’exanthème maculopapuleux.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Lymphocytes T", "Mastocytes", "Plasmocytes", "Éosinophiles")))
C(Carte("v71-115-04", "115-09", "mecanismes", "Choc à la pénicilline", "unique", 5,
    "Quel mécanisme explique une anaphylaxie à la pénicilline ?",
    ["Hypersensibilité immédiate IgE"],
    ["Dégranulation des mastocytes", "Dans l’heure"],
    "Mécanisme",
    "Les tests cutanés se font quatre à six semaines plus tard.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Hypersensibilité immédiate IgE", "Toxicité directe", "Complexes immuns", "Réaction cellulaire retardée")))
C(Carte("v71-115-05", "115-10", "seuils", "Une semaine après l’amoxicilline", "unique", 3,
    "Première éruption à l’amoxicilline : quel délai typique ?",
    ["4 à 14 jours"],
    ["Raccourci si réintroduction", "Fièvre modérée"],
    "Délai",
    "Une réexposition le raccourcit à un ou deux jours.",
    ("ANSM · Pharmacovigilance, déclaration des effets indésirables ; méthode française d’imputabilité (Bégaud, actualisée 2011)", "https://ansm.sante.fr"), saisie=unique("+4 à 14 jours", "Moins d’une heure", "2 à 6 mois", "24 à 36 heures")))
C(Carte("v71-115-06", "115-10", "prises-en-charge", "Cinq boîtes sur la table", "unique", 3,
    "Suspicion de Lyell chez un polymédiqué : que retirer de l’ordonnance ?",
    ["Tous les non indispensables"],
    ["Pronostic lié à la rapidité", "Pharmacovigilance"],
    "Médicaments",
    "Plus l’arrêt est précoce, meilleur est le pronostic.",
    ("ANSM · Pharmacovigilance, déclaration des effets indésirables ; méthode française d’imputabilité (Bégaud, actualisée 2011)", "https://ansm.sante.fr"), saisie=unique("+Tous les non indispensables", "Le dernier introduit seulement", "Les antibiotiques seuls", "Les médicaments de plus d’un an")))
C(Carte("v71-115-07", "115-10", "seuils", "Des pustules très vite", "unique", 4,
    "PEAG à l’antibiotique : quel délai entre prise et pustules ?",
    ["Moins de 4 jours"],
    ["Plis", "Neutrophilie"],
    "Délai",
    "C’est la toxidermie grave la plus précoce.",
    ("ANSM · Pharmacovigilance, déclaration des effets indésirables ; méthode française d’imputabilité (Bégaud, actualisée 2011)", "https://ansm.sante.fr"), saisie=unique("+Moins de 4 jours", "2 à 6 semaines", "7 à 21 jours", "Plus de 3 mois")))
C(Carte("v71-115-08", "115-10", "prises-en-charge", "Des dates sur une ligne", "unique", 3,
    "Que dessine-t-on pour confronter prises de médicaments et date de l’éruption ?",
    ["Frise chronologique"],
    ["Dates de début et d’arrêt", "Automédication incluse"],
    "Outil",
    "L’automédication et les collyres y figurent aussi.",
    ("ANSM · Pharmacovigilance, déclaration des effets indésirables ; méthode française d’imputabilité (Bégaud, actualisée 2011)", "https://ansm.sante.fr"), saisie=unique("+Frise chronologique", "Courbe d’incidence", "Arbre généalogique", "Carte des lésions")))
C(Carte("v71-115-09", "115-10", "signes", "Au même endroit", "unique", 3,
    "Quel trait évolutif affirme presque un érythème pigmenté fixe ?",
    ["Récidive au même endroit"],
    ["Tache brune résiduelle", "Paracétamol, AINS"],
    "Trait",
    "Le délai raccourcit à chaque prise.",
    ("ANSM · Pharmacovigilance, déclaration des effets indésirables ; méthode française d’imputabilité (Bégaud, actualisée 2011)", "https://ansm.sante.fr"), saisie=unique("+Récidive au même endroit", "Extension en cocarde", "Migration en quelques heures", "Symétrie des avant-bras")))
C(Carte("v71-115-10", "115-10", "sante-publique", "Responsable ou pas ?", "unique", 4,
    "Quel outil de pharmacovigilance cote le lien entre médicament et éruption ?",
    ["Score d’imputabilité"],
    ["Critères chronologiques et sémiologiques", "Base bibliographique"],
    "Outil",
    "La méthode française croise intrinsèque et extrinsèque.",
    ("ANSM · Pharmacovigilance, déclaration des effets indésirables ; méthode française d’imputabilité (Bégaud, actualisée 2011)", "https://ansm.sante.fr"), saisie=unique("+Score d’imputabilité", "Score de gravité SCORTEN", "Score de Child-Pugh", "Indice de masse corporelle")))
C(Carte("v71-115-11", "115-10", "etiologies", "Le nouveau venu", "unique", 3,
    "Quelle ancienneté rend un médicament suspect de DRESS ou de Lyell ?",
    ["Introduits depuis moins de 2 mois"],
    ["Allopurinol, antiépileptiques", "Délai de 4 jours à 8 semaines"],
    "Ancienneté",
    "Un traitement de plusieurs années est rarement en cause.",
    ("ANSM · Pharmacovigilance, déclaration des effets indésirables ; méthode française d’imputabilité (Bégaud, actualisée 2011)", "https://ansm.sante.fr"), saisie=unique("+Introduits depuis moins de 2 mois", "Pris depuis plus de 5 ans", "Arrêtés depuis 6 mois", "Pris depuis l’enfance")))
C(Carte("v71-115-12", "115-08", "seuils", "La bonne ampoule", "unique", 1,
    "Quelle quantité d’adrénaline intramusculaire injecte-t-on à un grand adolescent ?",
    ["0,5 mg"],
    ["Face externe de cuisse", "À répéter après cinq minutes"],
    "Dose",
    "Chez l’enfant, on compte 0,01 mg par kilo.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+0,5 mg", "5 mg", "3 mg", "0,05 mg")))
C(Carte("v71-115-13", "115-08", "medicaments", "Le visage gonfle sous ramipril", "unique", 2,
    "Angioœdème bradykinique : quel antagoniste du récepteur B2 injecter ?",
    ["Icatibant"],
    ["Sous-cutané", "Récepteur B2"],
    "Médicament",
    "Le concentré de C1-inhibiteur est une autre option.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Icatibant", "Omalizumab", "Dexchlorphéniramine", "Tranexamate")))
C(Carte("v71-115-14", "115-08", "biologie", "Trois tubes, trois moments", "unique", 1,
    "Quel marqueur du mastocyte doser entre 30 minutes et 2 heures ?",
    ["Tryptase"],
    ["Retour à la base à 24 heures", "Dégranulation"],
    "Marqueur",
    "Un taux de base élevé fait chercher une mastocytose.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Tryptase", "Procalcitonine", "IgE spécifiques immédiates", "Complément C3")))
C(Carte("v71-115-15", "115-08", "complications", "Deux médicaments, une bradykinine", "unique", 3,
    "Sartan, IEC, gliptine, sacubitril : quel accident commun redouter ?",
    ["Angioœdème"],
    ["Langue et lèvres", "Pas d’urticaire"],
    "Accident",
    "Il peut survenir après des mois de traitement.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Angioœdème", "Hépatite cytolytique", "Rhabdomyolyse", "Photosensibilisation")))
C(Carte("v71-115-16", "115-08", "signes", "Ça gratte dans les mains", "unique", 1,
    "Chaleur et picotements des paumes pendant une perfusion d’antibiotique : que redouter ?",
    ["Anaphylaxie débutante"],
    ["Arrêt immédiat", "Adrénaline prête"],
    "Diagnostic",
    "Arrêter la perfusion est le premier geste.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Anaphylaxie débutante", "Extravasation du produit", "Malaise vagal", "Syndrome du canal carpien")))
C(Carte("v71-115-17", "115-08", "scores", "Ring et Messmer", "unique", 2,
    "Choc, bronchospasme, mais cœur qui bat encore : quel grade de Ring et Messmer ?",
    ["Grade III"],
    ["Menace vitale", "Adrénaline titrée"],
    "Grade",
    "Le grade IV est l’arrêt circulatoire.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Grade III", "Grade I", "Grade II", "Grade IV")))
C(Carte("v71-115-18", "115-10", "scores", "Désigner le coupable", "unique", 2,
    "Nécrolyse épidermique : quel outil classe les médicaments suspects ?",
    ["ALDEN"],
    ["Délai et demi-vie", "Notoriété du produit"],
    "Outil",
    "Le SCORTEN, lui, prédit la mortalité.",
    ("ANSM · Pharmacovigilance, déclaration des effets indésirables ; méthode française d’imputabilité (Bégaud, actualisée 2011)", "https://ansm.sante.fr"), saisie=unique("+ALDEN", "SCORTEN", "PASI", "EASI")))
C(Carte("v71-115-19", "115-06", "maladies", "Comme une brûlure", "unique", 1,
    "Nécrolyse épidermique de plus de 30 % du corps : quel nom ?",
    ["Syndrome de Lyell"],
    ["Signe de Nikolsky", "Muqueuses atteintes"],
    "Diagnostic",
    "Entre 10 et 30 %, on parle de forme de transition.",
    ("HAS · PNDS nécrolyse épidermique (syndromes de Stevens-Johnson et de Lyell), 2017", "https://www.has-sante.fr"), saisie=unique("+Syndrome de Lyell", "Syndrome de Stevens-Johnson", "Pemphigoïde bulleuse", "DRESS")))
C(Carte("v71-115-20", "115-06", "scores", "Sept critères au premier jour", "unique", 2,
    "Âge, cancer, urée, bicarbonates et surface décollée : quel score de mortalité ?",
    ["SCORTEN"],
    ["Dans les 24 premières heures", "Sept items"],
    "Score",
    "À cinq points, la mortalité dépasse 90 %.",
    ("HAS · PNDS nécrolyse épidermique (syndromes de Stevens-Johnson et de Lyell), 2017", "https://www.has-sante.fr"), saisie=unique("+SCORTEN", "SCORAD", "IGS II", "PASI")))
C(Carte("v71-115-21", "115-06", "seuils", "Une toxidermie qui tue", "unique", 2,
    "Nécrolyse étendue à plus de 30 % du corps : quelle part de décès ?",
    ["Environ 20 à 25 %"],
    ["Sepsis et défaillance d’organes", "Centre expert"],
    "Mortalité",
    "L’infection est la première cause de décès.",
    ("HAS · PNDS nécrolyse épidermique (syndromes de Stevens-Johnson et de Lyell), 2017", "https://www.has-sante.fr"), saisie=unique("+Environ 20 à 25 %", "Moins de 1 %", "Environ 3 à 6 %", "Environ 80 à 90 %")))
C(Carte("v71-115-22", "115-06", "complications", "Après la peau, le regard", "unique", 1,
    "Lyell guéri : quelles séquelles imposent un suivi spécialisé prolongé ?",
    ["Oculaires"],
    ["Sécheresse et synéchies", "Risque pour la vue"],
    "Séquelles",
    "Des lavages et des soins locaux précoces les limitent.",
    ("HAS · PNDS nécrolyse épidermique (syndromes de Stevens-Johnson et de Lyell), 2017", "https://www.has-sante.fr"), saisie=unique("+Oculaires", "Rénales", "Auditives", "Articulaires")))
C(Carte("v71-115-23", "115-06", "signes", "Avant les bulles", "unique", 1,
    "Exanthème médicamenteux qui vire au Lyell : quel symptôme cutané alerte ?",
    ["Douleur"],
    ["Avant le décollement", "Muqueuses à regarder"],
    "Symptôme",
    "Une éruption simple démange plutôt qu’elle ne fait mal.",
    ("HAS · PNDS nécrolyse épidermique (syndromes de Stevens-Johnson et de Lyell), 2017", "https://www.has-sante.fr"), saisie=unique("+Douleur", "Prurit isolé", "Sueurs", "Frilosité")))
C(Carte("v71-115-24", "115-06", "medicaments", "La goutte et la peau", "unique", 1,
    "Hyperuricémie traitée puis nécrolyse épidermique : quelle molécule en cause ?",
    ["Allopurinol"],
    ["Début entre 4 et 28 jours", "HLA-B*58:01"],
    "Molécule",
    "On la débute à petite dose, surtout si le rein est faible.",
    ("HAS · PNDS nécrolyse épidermique (syndromes de Stevens-Johnson et de Lyell), 2017", "https://www.has-sante.fr"), saisie=unique("+Allopurinol", "Colchicine", "Fébuxostat", "Probénécide")))
C(Carte("v71-115-25", "115-11", "maladies", "Un visage gonflé, un mois après", "unique", 1,
    "Carbamazépine depuis 5 semaines, exanthème, adénopathies, foie touché : quel diagnostic ?",
    ["DRESS"],
    ["Éosinophilie", "Réactivation virale"],
    "Diagnostic",
    "Le délai long le distingue des autres toxidermies.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+DRESS", "Syndrome de Stevens-Johnson", "Lupus induit", "Pustulose exanthématique")))
C(Carte("v71-115-26", "115-11", "complications", "Le bilan sanguin quotidien", "unique", 1,
    "DRESS : quelle atteinte d’organe menace le plus la vie ?",
    ["Hépatique"],
    ["ALAT surveillées", "Transplantation parfois"],
    "Atteinte",
    "Le rein, le poumon et le cœur peuvent aussi être touchés.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Hépatique", "Pancréatique", "Osseuse", "Cochléaire")))
C(Carte("v71-115-27", "115-11", "mecanismes", "Des herpèsvirus qui se réveillent", "unique", 3,
    "PCR sanguine répétée au cours d’un DRESS : quel virus cherche-t-elle surtout ?",
    ["HHV-6"],
    ["EBV et CMV parfois associés", "Rechutes après l’arrêt"],
    "Virus",
    "Cette réactivation expliquerait les rechutes.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+HHV-6", "HHV-8", "VHA", "HSV-2")))
C(Carte("v71-115-28", "115-11", "complications", "Six mois plus tard, la TSH", "unique", 2,
    "Fatigue et palpitations 4 mois après un DRESS guéri : quelle maladie chercher ?",
    ["Thyroïdite"],
    ["TSH répétée", "Auto-immunité retardée"],
    "Maladie",
    "Le diabète de type 1 est également décrit.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Thyroïdite", "Sclérose en plaques", "Myasthénie", "Maladie cœliaque")))
C(Carte("v71-115-29", "115-11", "medicaments", "Au-delà des crèmes", "unique", 2,
    "DRESS avec cytolyse majeure : quel traitement s’ajoute à l’arrêt du médicament ?",
    ["Corticothérapie générale"],
    ["Décroissance lente", "Risque de rechute"],
    "Traitement",
    "Une décroissance trop rapide fait rechuter.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Corticothérapie générale", "Antibiothérapie large", "Dermocorticoïde seul", "Photothérapie UVB")))
C(Carte("v71-115-30", "115-07", "complications", "La peau, puis la tension", "unique", 1,
    "Éruption urticarienne après une injection : quel signe hémodynamique définit la gravité ?",
    ["Hypotension"],
    ["Adrénaline IM", "Jambes surélevées"],
    "Signe",
    "L’adrénaline est alors injectée dans la cuisse.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Hypotension", "Hypertension", "Bradycardie isolée", "Extrasystoles")))
C(Carte("v71-115-31", "115-07", "prises-en-charge", "La carte dans le portefeuille", "unique", 1,
    "Allergie prouvée à un médicament : que décider pour la suite ?",
    ["Contre-indication définitive"],
    ["Carte remise au patient", "Pharmacovigilance"],
    "Suite",
    "Les molécules à réactivité croisée sont aussi à écarter.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Contre-indication définitive", "Reprise à demi-dose", "Reprise sous antihistaminique", "Pause de six mois")))
C(Carte("v71-115-32", "115-07", "medicaments", "Calmer sans endormir", "unique", 1,
    "Plaques prurigineuses migratrices sans signe de gravité : quel traitement ?",
    ["Antihistaminique H1"],
    ["Deuxième génération", "Peu sédatif"],
    "Traitement",
    "La cétirizine ou la desloratadine conviennent.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Antihistaminique H1", "Antihistaminique H2 seul", "Corticoïde en cure longue", "Antifongique oral")))
C(Carte("v71-115-33", "115-07", "mecanismes", "Des leucotriènes en trop", "unique", 3,
    "Aspirine et ibuprofène donnent la même urticaire : quel mécanisme commun ?",
    ["Blocage de la COX-1"],
    ["Leucotriènes en excès", "Coxib souvent toléré"],
    "Mécanisme",
    "Aucune IgE n’est en cause.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Blocage de la COX-1", "Réaction à IgE croisée", "Blocage de la bradykinine", "Activation du complément")))
C(Carte("v71-115-34", "115-07", "sante-publique", "Un mot de trop dans le dossier", "unique", 2,
    "Éruption banale sous amoxicilline dans l’enfance : pourquoi faire des tests ?",
    ["Éviter une étiquette d’allergie abusive"],
    ["Neuf fois sur dix, tests négatifs", "Antibiotiques à large spectre évités"],
    "But",
    "La plupart des éruptions de l’enfant sont virales.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Éviter une étiquette d’allergie abusive", "Choisir la dose d’adrénaline", "Prévoir une désensibilisation systématique", "Dépister une allergie alimentaire")))
C(Carte("v71-115-35", "115-07", "signes", "Le stylo autour de la plaque", "unique", 1,
    "Urticaire : quel délai une lésion ne dépasse-t-elle pas au même endroit ?",
    ["24 heures"],
    ["Contour marqué au stylo", "Au-delà, penser à une vascularite"],
    "Délai",
    "Une plaque plus durable fait biopsier.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+24 heures", "5 jours", "10 jours", "3 semaines")))
C(Carte("v71-115-36", "115-07", "mecanismes", "Sans anticorps, dès la première dose", "unique", 3,
    "Flush et prurit pendant une perfusion rapide de vancomycine : quel mécanisme ?",
    ["Histaminolibération directe"],
    ["Mastocytes activés sans IgE", "Ralentir la perfusion"],
    "Mécanisme",
    "Morphiniques et curares font de même.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Histaminolibération directe", "Réaction à IgE anticipée", "Excès de bradykinine", "Complexes immuns circulants")))
C(Carte("v71-115-37", "115-04", "medicaments", "Le gel et le soleil", "unique", 2,
    "Gel anti-inflammatoire sur le genou puis eczéma à la plage : quel produit ?",
    ["Kétoprofène"],
    ["Interdit de soleil quinze jours après", "Tube mal rangé contaminant"],
    "Produit",
    "Il faut se protéger du soleil deux semaines après l’arrêt.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Kétoprofène", "Diclofénac", "Paracétamol", "Lidocaïne")))
C(Carte("v71-115-38", "115-02", "mecanismes", "Une allergie à cellules", "unique", 2,
    "Éruption maculopapuleuse au huitième jour d’un antibiotique : quel mécanisme ?",
    ["Hypersensibilité retardée T"],
    ["4 à 14 jours", "Lymphocytes"],
    "Mécanisme",
    "Lors d’une réintroduction, elle survient plus vite.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Hypersensibilité retardée T", "Hypersensibilité immédiate à IgE", "Toxicité directe dose-dépendante", "Dépôts de complexes immuns")))
C(Carte("v71-115-39", "115-01", "prises-en-charge", "Comprimés jetés lundi", "unique", 1,
    "Toxidermie : quel argument chronologique suit le retrait du médicament ?",
    ["Une évolution favorable à l’arrêt"],
    ["Quinze jours", "Desquamation"],
    "Argument",
    "L’absence d’autre cause complète le raisonnement.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Une évolution favorable à l’arrêt", "Une extension définitive", "Une absence de tout changement", "Une fièvre durable")))
C(Carte("v71-115-40", "115-01", "mecanismes", "Par où est-il entré ?", "unique", 2,
    "Définition d’une toxidermie : comment le médicament a-t-il pénétré ?",
    ["Administré par voie systémique"],
    ["Comprimé", "Perfusion"],
    "Mode",
    "Une réaction à une crème relève de la dermite de contact.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Administré par voie systémique", "Appliqué en crème locale", "Déposé sur un patch cosmétique", "Manipulé à main nue")))
C(Carte("v71-115-41", "115-09", "signes", "La tache qui reste", "unique", 2,
    "Érythème fixe médicamenteux : que laisse-t-il en guérissant ?",
    ["Une pigmentation résiduelle"],
    ["Brune", "Même site à chaque prise"],
    "Séquelle",
    "La réintroduction le fait réapparaître au même endroit.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+Une pigmentation résiduelle", "Une cicatrice chéloïde", "Une atrophie blanche", "Une calcification")))
C(Carte("v71-115-42", "115-09", "seuils", "Plus long que les autres", "unique", 2,
    "DRESS : quel intervalle après la première prise ?",
    ["2 à 8 semaines"],
    ["Allopurinol", "Carbamazépine"],
    "Intervalle",
    "C’est la plus tardive des toxidermies graves.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 115, toxidermies", "https://www.sfdermato.org"), saisie=unique("+2 à 8 semaines", "2 à 8 heures", "4 à 14 jours", "6 à 12 mois")))
