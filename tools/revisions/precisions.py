"""Précisions bonus : questions courtes enchaînées après une réponse parfaite.

Elles complètent le cœur d'une notion (dose, seuil, examen de confirmation, antidote,
mécanisme) au lieu d'exiger une réponse composée. Le jeu les propose plus souvent et
en plus grand nombre quand la difficulté monte.
"""

from outils import curseur, multiple, precision as P, unique

PRECISIONS = {
    # Item 152 · Endocardite
    "ei-definition": [P("Valve la plus atteinte chez l’usager de drogues IV ?", ["Tricuspide", "Valve tricuspide"])],
    "ei-staph": [P("S. aureus sensible à la méticilline : quel antibiotique ?", ["Cloxacilline", "Oxacilline", "Pénicilline M"])],
    "ei-hemocultures": [P("Patient stable : combien de paires sur 24 h ?", saisie=curseur("Hémocultures", 3, 1, 6, 1, "paires"))],
    "ei-ett": [P("ETT négative mais forte suspicion : quel examen ensuite ?",
                 ["Échocardiographie transœsophagienne", "ETO", "Échographie transœsophagienne"])],
    "ei-duke": [P("Combien de critères majeurs affirment l’endocardite ?", saisie=curseur("Critères majeurs", 2, 0, 5, 1, "critères"))],
    "ei-gallolyticus": [P("Lésion recherchée par cette coloscopie ?",
                          ["Cancer colique", "Polype colique", "Néoplasie colique", "Adénome colique", "Polype ou cancer colique"])],
    "ei-prophylaxie-dose": [P("Délai de prise avant le geste dentaire ?", saisie=unique("+Dans l’heure précédente", "La veille au soir",
                                                                                        "Juste après le geste"))],
    "ei-osler": [P("Mécanisme des faux panaris d’Osler ?", saisie=unique("+Immunologique", "Embolique septique", "Toxique"))],
    "ei-vegetation": [P("Principale complication d’une végétation mobile ?", ["Embolie", "Embolie systémique", "Embole", "Emboles"])],
    # Item 267 · Ionogramme et acide-base
    "k-insuline": [P("Soluté associé pour éviter l’hypoglycémie ?", ["Glucose", "Sérum glucosé", "Glucosé", "Soluté glucosé"]),
                   P("Délai d’action de l’insuline sur la kaliémie ?", saisie=unique("+15 à 30 minutes", "Quelques secondes", "6 à 12 heures"))],
    "k-calcium": [P("Sel de calcium habituellement utilisé ?", ["Gluconate de calcium", "Chlorure de calcium"]),
                  P("Ce traitement fait-il baisser la kaliémie ?", saisie=unique("+Non, il protège le myocarde", "Oui, en 15 minutes"))],
    "na-hypertonique": [P("Concentration du sérum salé utilisé ?", saisie=curseur("Concentration", 3, 0.9, 10, 0.1, "%")),
                        P("Volume du bolus chez l’adulte ?", saisie=curseur("Volume", 150, 50, 500, 50, "mL"))],
    "na-myelinolyse": [P("Délai d’apparition des signes après la correction ?", saisie=unique("+2 à 6 jours", "Immédiat", "Plusieurs mois"))],
    "na-siadh": [P("Traitement de première intention du SIADH chronique ?", ["Restriction hydrique", "Restriction des apports hydriques"])],
    "na-diabete-insipide": [P("Traitement du diabète insipide central ?", ["Desmopressine", "Minirin", "Analogue de la vasopressine"])],
    "ab-acidose-metabolique": [P("Quel calcul l’oriente ensuite ?", ["Trou anionique", "Trou anionique plasmatique"])],
    "ab-trou-anionique": [P("Sa valeur normale sans potassium ?", saisie=curseur("Trou anionique", 12, 0, 30, 1, "mmol/L"))],
    "ab-tubulaire": [P("Trou anionique urinaire dans ce cas ?", saisie=unique("+Positif", "Négatif", "Nul"))],
    "k-onde-u": [P("Trouble du rythme redouté ?", ["Torsades de pointes", "Torsade de pointes"])],
    "ca-trousseau": [P("Autre signe, à la percussion de la joue ?", ["Signe de Chvostek", "Chvostek"])],
    "ca-hypopara": [P("Traitement de fond ?", ["Calcium et vitamine D", "Calcitriol", "Alfacalcidol", "Vitamine D active",
                                                  "Calcium et dérivé hydroxylé de la vitamine D"])],
    # Item 45 · Génétique
    "t21-clinique": [P("Examen de confirmation ?", ["Caryotype", "Caryotype constitutionnel", "Caryotype sanguin"]),
                     P("Cardiopathie à rechercher ?", ["Canal atrioventriculaire", "CAV"])],
    "t21-dpni": [P("Test positif : examen de confirmation ?", ["Caryotype fœtal", "Caryotype fœtal sur prélèvement invasif"])],
    "t21-amniocentese": [P("À partir de quel terme ?", saisie=curseur("Terme", 15, 8, 30, 1, "SA"))],
    "xf-orientation": [P("Gène en cause ?", ["FMR1"]), P("Mécanisme mutationnel ?", ["Expansion de triplets CGG",
                                                                                 "Expansion de répétitions CGG", "Expansion CGG"])],
    "cf-sueur": [P("Seuil de chlore sudoral pathologique ?", saisie=curseur("Chlore sudoral", 60, 10, 120, 5, "mmol/L"))],
    "cf-cftr": [P("Mode de transmission ?", ["Autosomique récessif", "Récessif autosomique", "Autosomique récessive"])],
    "gen-lie-x": [P("Exemple de maladie récessive liée à l’X ?", saisie=unique("+Hémophilie A", "Mucoviscidose", "Achondroplasie"))],
    # LCA
    # Item 93 · Compression médullaire
    "irm": [P("Quelle étendue du rachis explorer ?", ["Tout le rachis", "Rachis entier", "L’ensemble du rachis"])],
    "epidurite": [P("Traitement médical immédiat ?", ["Corticothérapie", "Dexaméthasone", "Corticoïdes"])],
    "selle": [P("Syndrome évoqué ?", ["Syndrome de la queue de cheval", "Queue de cheval"])],
    "hernie": [P("Traitement en urgence ?", ["Décompression chirurgicale", "Chirurgie", "Discectomie"])],
    "brown-sequard": [P("Déficit thermoalgique : de quel côté ?", saisie=unique("+Controlatéral", "Homolatéral", "Bilatéral"))],
    "babinski": [P("Faisceau atteint ?", ["Faisceau pyramidal", "Pyramidal", "Faisceau corticospinal"])],
    # Item 337 · Intoxications
    "opioide": [P("Antidote ?", ["Naloxone"])],
    "tricycliques": [P("Traitement des QRS larges ?", ["Bicarbonate de sodium", "Bicarbonate de sodium molaire", "Sels de sodium hypertoniques"])],
    "co-diag": [P("Dosage de confirmation ?", ["Carboxyhémoglobine", "HbCO", "CO expiré"]),
                P("Traitement de première intention ?", ["Oxygénothérapie normobare", "Oxygène au masque haute concentration",
                                                         "Oxygénothérapie"])],
    "nac": [P("Organe protégé ?", ["Foie"])],
    "paracetamolemie": [P("Délai minimal avant de l’interpréter ?", saisie=curseur("Délai", 4, 1, 12, 1, "heures"))],
    "flumazenil": [P("Co-ingestion qui le contre-indique ?", ["Antidépresseurs tricycliques", "Tricycliques", "ATC"])],
    # Item 247 · Diabète
    "acidocetose": [P("Seuil de cétonémie ?", saisie=curseur("Cétonémie", 3, 0, 6, 0.5, "mmol/L")),
                    P("Premier geste thérapeutique ?", ["Remplissage", "Réhydratation", "NaCl 0,9 %", "Sérum salé isotonique"])],
    "metformine": [P("DFG en dessous duquel elle est contre-indiquée ?", saisie=curseur("DFG", 30, 10, 90, 5, "mL/min/1,73 m²"))],
    "glucagon": [P("Voie d’administration possible par l’entourage ?", saisie=unique("+Intramusculaire, sous-cutanée ou nasale",
                                                                                   "Intraveineuse uniquement", "Orale"))],
    "hyperosmolaire": [P("Seuil d’osmolalité plasmatique ?", saisie=curseur("Osmolalité", 320, 250, 400, 10, "mOsm/kg"))],
    "microanevrismes": [P("Examen de dépistage de la rétinopathie ?", ["Rétinographie", "Fond d’œil", "Rétinographie non mydriatique"])],
    "monofilament": [P("Poids du monofilament ?", saisie=curseur("Poids", 10, 1, 30, 1, "g"))],
    "rac": [P("Seuil pathologique du rapport ?", saisie=curseur("RAC", 3, 0.5, 30, 0.5, "mg/mmol"))],
}
