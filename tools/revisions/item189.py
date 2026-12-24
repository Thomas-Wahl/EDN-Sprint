"""Item 189 · Déficit immunitaire."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

ASSIM = ("Collège des enseignants d’immunologie (ASSIM) · Immunologie fondamentale et immunopathologie, item 189 Déficit immunitaire", "https://www.assim.refer.org")
CEREDIH = ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr")
PILLY = ("CMIT · E. Pilly, Infections chez l’immunodéprimé", "https://www.infectiologie.com")

LOT = Lot(items=[189], theme={189: "infectio"}, icone={189: "immune"}, etiquette={189: "Déficit immunitaire"})
C = LOT.cartes.append

C(Carte("dimm-acquis", "189-01", "maladies", "Déficits immunitaires acquis ou héréditaires", "sort", 1,
    "Classez chaque déficit : acquis (secondaire) ou héréditaire (primitif) ?",
    ["Infection par le VIH → acquis"],
    ["Fréquence", "Génétique"],
    "Acquis et héréditaires",
    "Les déficits immunitaires acquis (secondaires) sont de loin les plus fréquents : médicaments (corticoïdes, immunosuppresseurs, chimiothérapies, biothérapies), infection par le VIH, hémopathies (myélome, leucémie lymphoïde chronique : hypogammaglobulinémie), splénectomie, pertes protéiques (syndrome néphrotique, entéropathie exsudative), dénutrition, diabète, cirrhose, insuffisance rénale, âge. Les déficits immunitaires primitifs (héréditaires, plus de 450 gènes) sont rares : agammaglobulinémie liée à l’X (Bruton), déficit immunitaire combiné sévère, granulomatose septique chronique, déficits du complément, DICV (déficit primitif le plus fréquent de l’adulte, souvent sans gène identifié).",
    ASSIM, saisie=tri("Acquis", "Héréditaire",
        a=["Infection par le VIH", "Leucémie lymphoïde chronique", "Corticothérapie prolongée", "Splénectomie"],
        b=["Agammaglobulinémie de Bruton", "Granulomatose septique chronique", "Déficit en C5-C9"])))
C(Carte("dimm-adulte", "189-02", "maladies", "Déficit primitif révélé chez l’adulte", "single", 2,
    "Déficit immunitaire primitif le plus souvent révélé à l’âge adulte ?",
    ["Déficit immunitaire commun variable"],
    ["Hypogammaglobulinémie", "Retard diagnostique"],
    "DIP de l’adulte",
    "Un déficit immunitaire primitif peut se révéler à l’âge adulte, parfois après 40 ans, avec un retard diagnostique moyen de plusieurs années : déficit immunitaire commun variable (DICV, le plus fréquent), déficit en IgA (le plus fréquent de tous, souvent asymptomatique), déficits du complément (infections à Neisseria), déficits en sous-classes d’IgG, certaines formes de granulomatose septique chronique. Penser au DIP devant des infections bactériennes récidivantes sans cause acquise.",
    CEREDIH, saisie=unique("+Déficit immunitaire commun variable", "Agammaglobulinémie liée à l’X", "Déficit immunitaire combiné sévère", "Syndrome de DiGeorge")))
C(Carte("dimm-evoquer-enfant", "189-03", "signes", "Quand évoquer un déficit immunitaire", "multi", 1,
    "Quels signes doivent faire évoquer un déficit immunitaire chez l’enfant ?",
    ["Infections récidivantes, sévères, germes inhabituels, cassure staturo-pondérale"],
    ["Signes d’alerte", "Récidive"],
    "Quand évoquer un DI",
    "Signes d’alerte (CEREDIH) : infections ORL ou bronchiques récidivantes (plus de 8 otites ou 2 pneumonies par an chez l’enfant), infections sévères (méningite, septicémie) ou récidivantes, à germes inhabituels ou opportunistes (pneumocystose, mycobactéries atypiques, aspergillose), complications d’un vaccin vivant (BCGite), candidose persistante, diarrhée chronique et cassure de la courbe staturo-pondérale, besoin d’antibiotiques IV, antécédents familiaux de DI ou de décès précoce inexpliqué, consanguinité. Associer manifestations auto-immunes, lymphoprolifération.",
    CEREDIH, saisie=multiple("+Deux pneumonies dans l’année", "+Infection à germe opportuniste", "+BCGite après vaccination", "+Cassure de la courbe staturo-pondérale", "Quatre rhinopharyngites l’hiver en crèche", "Deux otites dans l’année")))
C(Carte("dimm-type-germe", "189-03", "germes", "Type d’infection selon le déficit", "match", 2,
    "Associez chaque type d’infection récidivante au déficit immunitaire évoqué.",
    ["Infections à Neisseria → complément"],
    ["Germe", "Mécanisme"],
    "Orientation selon l’infection",
    "Déficit de l’immunité humorale (anticorps) : infections ORL et bronchopulmonaires à bactéries encapsulées (pneumocoque, Haemophilus), giardiase. Déficit de la voie terminale du complément (C5-C9) : méningites et infections récidivantes à Neisseria meningitidis. Déficit de la phagocytose (granulomatose septique chronique) : abcès à staphylocoque, infections à Aspergillus. Déficit de l’immunité cellulaire T : infections opportunistes (pneumocystose, candidose, virus du groupe herpès, mycobactéries). Asplénie : infections fulminantes à pneumocoque.",
    ASSIM, saisie=appariement(("Méningites à méningocoque récidivantes", "Déficit en complément terminal"), ("Pneumonies à pneumocoque et Haemophilus", "Déficit en anticorps"), ("Abcès staphylococciques et aspergillose", "Déficit de la phagocytose"), ("Pneumocystose et candidose", "Déficit de l’immunité cellulaire T"))))
C(Carte("dimm-dicv", "189-04", "signes", "Signes d’appel du DICV", "multi", 2,
    "Quels signes d’appel évoquent un déficit immunitaire commun variable ?",
    ["Infections ORL-pulmonaires récidivantes, auto-immunité, DDB"],
    ["Bactéries encapsulées", "Cytopénies"],
    "Signes d’appel du DICV",
    "DICV : hypogammaglobulinémie (IgG basses, IgA et/ou IgM basses) avec défaut de production d’anticorps vaccinaux, révélée en général entre 20 et 40 ans. Signes d’appel : infections bactériennes ORL (sinusites) et bronchopulmonaires récidivantes à germes encapsulés, dilatations des bronches, diarrhée chronique (giardiase), manifestations auto-immunes (cytopénies : PTI, anémie hémolytique), granulomatose pseudo-sarcoïdosique, lymphoprolifération (adénopathies, splénomégalie), risque de lymphome.",
    CEREDIH, saisie=multiple("+Pneumonies à pneumocoque récidivantes", "+Sinusites chroniques", "+Thrombopénie auto-immune", "+Giardiase", "Infections à pneumocystis dès l’enfance", "Hypergammaglobulinémie polyclonale")))
C(Carte("dimm-is-infections", "189-05", "complications", "Complications infectieuses des immunosuppresseurs", "match", 1,
    "Associez chaque traitement au risque infectieux spécifique.",
    ["Anti-TNF → réactivation tuberculeuse"],
    ["Dépistage", "Prophylaxie"],
    "Complications des immunosuppresseurs",
    "Anti-TNF : réactivation d’une tuberculose latente (dépistage par IGRA ou IDR et radiographie avant traitement), listériose, réactivation VHB. Rituximab (anti-CD20) : hypogammaglobulinémie, réactivation VHB (sérologie avant), leucoencéphalopathie multifocale progressive. Corticothérapie prolongée : pneumocystose (prophylaxie par cotrimoxazole selon dose et association), anguillulose maligne (ivermectine si séjour en zone d’endémie), infections bactériennes. Éculizumab (anti-C5) : méningococcie (vaccination obligatoire). Vaccins vivants contre-indiqués sous immunosuppresseurs.",
    PILLY, saisie=appariement(("Anti-TNF alpha", "Réactivation d’une tuberculose latente"), ("Éculizumab", "Infection à méningocoque"), ("Rituximab", "Réactivation du VHB"), ("Corticothérapie forte et prolongée", "Pneumocystose"))))
C(Carte("dimm-is-autres", "189-05", "complications", "Autres complications des immunosuppresseurs", "multi", 2,
    "Quelles complications non infectieuses exposent les traitements immunosuppresseurs au long cours ?",
    ["Cancers cutanés, lymphomes, toxicités propres"],
    ["Cancer", "Toxicité"],
    "Complications des immunosuppresseurs",
    "Au-delà des infections, les immunosuppresseurs exposent à des cancers favorisés par les virus oncogènes et la baisse de l’immunosurveillance : carcinomes cutanés (épidermoïdes surtout, après transplantation : surveillance dermatologique annuelle et photoprotection), lymphomes (EBV, syndromes lymphoprolifératifs post-transplantation), sarcome de Kaposi (HHV-8), cancer du col (HPV). Et à des toxicités propres : néphrotoxicité et HTA (ciclosporine, tacrolimus), cytopénies (azathioprine : génotypage TPMT), toxicité hépatique et pulmonaire (méthotrexate), diabète, ostéoporose (corticoïdes).",
    PILLY, saisie=multiple("+Carcinome épidermoïde cutané", "+Lymphome associé à l’EBV", "+Néphrotoxicité des anticalcineurines", "+Cytopénies sous azathioprine", "Hyperthyroïdie", "Polyglobulie")))
C(Carte("dimm-epp", "189-06", "biologie", "Électrophorèse et hypogammaglobulinémie", "single", 2,
    "Électrophorèse : gammaglobulines à 3 g/L, sans pic. Interprétation ?",
    ["Hypogammaglobulinémie"],
    ["Valeur normale", "Seuil"],
    "Électrophorèse des protides",
    "L’électrophorèse des protéines sériques montre une hypogammaglobulinémie lorsque les gammaglobulines sont inférieures à environ 6-7 g/L chez l’adulte (normale environ 7 à 15 g/L) ; < 5 g/L est sévère. Aspect : zone gamma aplatie, creusée. Elle est souvent la première orientation, mais un dosage pondéral des immunoglobulines (IgG, IgA, IgM) est nécessaire. Ne pas oublier qu’un myélome à chaînes légères peut donner une hypogammaglobulinémie avec un petit pic.",
    ASSIM, saisie=unique("+Hypogammaglobulinémie", "Gammapathie monoclonale", "Hypergammaglobulinémie polyclonale", "Électrophorèse normale")))
C(Carte("dimm-hypogamma-bilan", "189-07", "biologie", "Explorer une hypogammaglobulinémie", "multi", 2,
    "Quels examens réaliser en première intention devant une hypogammaglobulinémie de l’adulte ?",
    ["Immunofixation, protéinurie, NFS, immunophénotypage"],
    ["Cause secondaire", "Pertes"],
    "Examens de première intention",
    "Éliminer d’abord une cause secondaire, plus fréquente : médicaments (rituximab, corticoïdes, antiépileptiques), hémopathie (immunofixation sérique et chaînes légères libres pour un myélome, NFS et immunophénotypage lymphocytaire pour une LLC ou un lymphome), pertes protéiques (protéinurie des 24 h et albuminémie pour un syndrome néphrotique, entéropathie exsudative), dénutrition. Puis dosage pondéral des IgG, IgA, IgM, réponses aux vaccins (anticorps antitétaniques, antipneumococciques), phénotypage des lymphocytes B (CD19, B mémoire), sérologie VIH, et avis spécialisé.",
    ASSIM, saisie=multiple("+Immunofixation des protéines sériques", "+Protéinurie des 24 heures", "+Immunophénotypage lymphocytaire", "+Dosage pondéral des immunoglobulines", "Dosage de l’ACE", "Dosage de la TSH")))
C(Carte("dimm-dicv-pec", "189-08", "prises-en-charge", "Prise en charge du DICV", "truefalse", 2,
    "Prise en charge d’un déficit immunitaire commun variable : vrai ou faux ?",
    ["Immunoglobulines substitutives à vie"],
    ["Immunoglobulines", "Résiduelle"],
    "Prise en charge du DICV",
    "Traitement de référence : immunoglobulines polyvalentes de substitution à vie, par voie IV (toutes les 3 à 4 semaines) ou sous-cutanée (hebdomadaire, possible à domicile), pour un taux résiduel d’IgG > 6-8 g/L ou adapté à l’absence d’infection. Associer : traitement rapide des infections, kinésithérapie respiratoire en cas de DDB, vaccins inactivés (vaccins vivants contre-indiqués), dépistage des complications (lymphome, cancer gastrique, auto-immunité), éducation thérapeutique, prise en charge en centre de référence, ALD.",
    CEREDIH, saisie=vrai_faux("V Les immunoglobulines substitutives se poursuivent à vie | Les immunoglobulines substitutives s’arrêtent après 6 mois", "V La voie sous-cutanée permet un traitement à domicile | La voie sous-cutanée impose une hospitalisation", "V Les vaccins vivants sont contre-indiqués | Les vaccins vivants sont recommandés", "F Une antibioprophylaxie seule remplace les immunoglobulines | Une antibioprophylaxie seule ne remplace pas les immunoglobulines", "F La vaccination antipneumococcique suffit à corriger le déficit | La vaccination ne corrige pas le déficit")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "dimm-is-infections": "edn-189-05-v58",
    "dimm-dicv-pec": "edn-189-08-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("dimm-v-acq", "189-01", "etiologies", "Déficits immunitaires acquis ou héréditaires", "single", 5,
    "Cause la plus fréquente de déficit immunitaire chez l’adulte ?",
    ["Déficit acquis secondaire"],
    ["Iatrogène", "Fréquence", "Origine"],
    "Le plus courant",
    "Les déficits immunitaires acquis (secondaires) sont bien plus fréquents que les déficits héréditaires (primitifs) : médicaments (corticoïdes, chimiothérapie, immunosuppresseurs, biothérapies), VIH, hémopathies, splénectomie, dénutrition, diabète, insuffisance rénale. Les déficits primitifs se révèlent surtout dans l’enfance.",
    ASSIM, saisie=unique("+Déficit acquis secondaire", "Déficit héréditaire de l’immunité innée", "Déficit héréditaire en complément", "Agammaglobulinémie liée à l’X")))
C(Carte("dimm-w-acq", "189-01", "etiologies", "Déficits immunitaires acquis ou héréditaires", "single", 6,
    "Déficit immunitaire révélé dans les premiers mois de vie avec infections sévères : origine probable ?",
    ["Héréditaire"],
    ["Primitif", "Génétique", "Précocité"],
    "Âge de révélation",
    "Déficits héréditaires (primitifs) : rares, souvent révélés dans l’enfance, sauf le DICV. Déficits acquis (secondaires) : bien plus fréquents (VIH, hémopathies, immunosuppresseurs, chimiothérapie, splénectomie, dénutrition).",
    ASSIM, saisie=unique("+Héréditaire", "Médicamenteux", "Lié au VIH", "Secondaire à une dénutrition")))
C(Carte("dimm-w-qd1", "189-03", "signes", "Quand évoquer un déficit immunitaire", "single", 6,
    "Méningites à pneumocoque répétées : déficit immunitaire à évoquer ?",
    ["Déficit de l’immunité humorale"],
    ["Bactéries encapsulées", "Anticorps", "Immunoglobulines"],
    "Type d’infection",
    "Infections à bactéries encapsulées (pneumocoque, Haemophilus) : déficit humoral, asplénie, complément. Infections à Neisseria répétées : déficit du complément terminal. Infections opportunistes : déficit cellulaire.",
    CEREDIH, saisie=unique("+Déficit de l’immunité humorale", "Neutropénie congénitale", "Déficit en phagocytose", "Déficit isolé de l’immunité cellulaire T")))
C(Carte("dimm-w-qd2", "189-03", "germes", "Quand évoquer un déficit immunitaire", "single", 6,
    "Infections récurrentes à Neisseria : déficit immunitaire à rechercher ?",
    ["Déficit en complément"],
    ["CH50", "Fractions terminales", "Méningocoque"],
    "Voie effectrice",
    "Infections à Neisseria (méningocoque, gonocoque) récidivantes : déficit en fractions terminales du complément (C5-C9) ; dosage du CH50. Vaccination antiméningococcique.",
    CEREDIH, saisie=unique("+Déficit en complément", "Agammaglobulinémie", "Granulomatose septique", "Déficit immunitaire combiné sévère")))
C(Carte("dimm-w-is1", "189-05", "complications", "Complications des immunosuppresseurs", "single", 6,
    "Corticothérapie prolongée à forte dose : prophylaxie anti-infectieuse à discuter ?",
    ["Cotrimoxazole"],
    ["Pneumocystose", "Lymphopénie", "Prophylaxie"],
    "Infection opportuniste",
    "Prophylaxie de la pneumocystose (cotrimoxazole) si corticothérapie prolongée à forte dose associée à d’autres immunosuppresseurs, lymphopénie CD4 basse ; déparasitage (ivermectine) si risque d’anguillulose.",
    PILLY, saisie=unique("+Cotrimoxazole", "Amoxicilline", "Fluconazole", "Valaciclovir à forte dose continu")))
C(Carte("dimm-w-is2", "189-05", "complications", "Complications des immunosuppresseurs", "single", 6,
    "Anti-TNF : infection à dépister avant la première administration ?",
    ["Tuberculose latente"],
    ["IGRA", "Réactivation", "Radiographie thoracique"],
    "Dépistage préalable",
    "Avant anti-TNF : dépistage de la tuberculose latente (IGRA, radiographie thoracique), hépatites B et C, VIH, mise à jour des vaccinations (vaccins vivants contre-indiqués sous traitement).",
    PILLY, saisie=unique("+Tuberculose latente", "Toxoplasmose", "Paludisme", "Infection à Helicobacter pylori gastrique")))
C(Carte("dimm-w-dicv-pec", "189-08", "medicaments", "Prise en charge du DICV", "single", 6,
    "DICV avec infections récurrentes : traitement de fond ?",
    ["Immunoglobulines substitutives"],
    ["IV ou sous-cutanées", "Taux résiduel", "À vie"],
    "Substitution",
    "DICV : immunoglobulines polyvalentes substitutives (IV ou sous-cutanées) au long cours, antibiothérapie précoce des infections, vaccins vivants contre-indiqués, surveillance des complications auto-immunes et lymphomes.",
    CEREDIH, saisie=unique("+Immunoglobulines substitutives", "Corticothérapie", "Splénectomie", "Greffe de cellules souches en première intention")))
C(Carte("dimm-w-dicv", "189-04", "signes", "Signes d’appel du DICV", "single", 6,
    "Adulte jeune, sinusites et pneumopathies récidivantes, bronchectasies : déficit à évoquer ?",
    ["Déficit immunitaire commun variable"],
    ["Hypogammaglobulinémie", "Infections ORL", "Adulte"],
    "Déficit humoral",
    "DICV : déficit primitif le plus fréquent de l’adulte ; infections ORL et bronchopulmonaires récidivantes, bronchectasies, diarrhées (giardiase), auto-immunité (cytopénies), granulomatose, lymphomes.",
    CEREDIH, saisie=unique("+Déficit immunitaire commun variable", "Mucoviscidose", "Asthme sévère", "Dyskinésie ciliaire primitive de l’adulte jeune")))
C(Carte("dimm-w-hypo", "189-07", "biologie", "Exploration d’une hypogammaglobulinémie", "single", 6,
    "Hypogammaglobulinémie de l’adulte : examen éliminant une cause rénale ou digestive ?",
    ["Protéinurie des 24 heures"],
    ["Fuite", "Albumine", "Syndrome néphrotique"],
    "Cause secondaire",
    "Hypogammaglobulinémie : électrophorèse et immunofixation (myélome à chaînes légères), dosage pondéral des IgG, IgA, IgM, protéinurie (fuite rénale), albuminémie (fuite digestive), NFS, immunophénotypage lymphocytaire.",
    ASSIM, saisie=unique("+Protéinurie des 24 heures", "Ferritine", "TSH", "Dosage de la vitamine B12 sérique")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("dimm-x-in1", "189-05", "germes", "Infections sous immunosuppresseurs", "match", 5,
    "Associe chaque traitement à l’infection à prévenir.",
    ["Rituximab : réactivation de l’hépatite B"],
    ["Biothérapie", "Virus", "Prophylaxie"],
    "Risques spécifiques",
    "Anti-TNF : tuberculose (IGRA et radiographie avant traitement). Rituximab : réactivation de l’hépatite B. Natalizumab : leucoencéphalopathie multifocale progressive (virus JC). Eculizumab : infection à méningocoque (vaccination obligatoire). Corticothérapie forte et prolongée : pneumocystose (cotrimoxazole), anguillulose maligne (ivermectine si séjour en zone d’endémie).",
    PILLY, saisie=appariement(("Rituximab", "Réactivation de l’hépatite B"), ("Natalizumab", "Leucoencéphalopathie multifocale progressive"), ("Eculizumab", "Méningococcie"), ("Anti-TNF", "Tuberculose"))))
C(Carte("dimm-x-in2", "189-05", "medicaments", "Infections sous immunosuppresseurs", "single", 5,
    "Corticothérapie forte chez un patient ayant vécu en zone tropicale : traitement préventif ?",
    ["Ivermectine"],
    ["Anguillulose", "Parasite", "Dose unique"],
    "Prévention",
    "Avant une corticothérapie à forte dose chez un patient ayant séjourné en zone d’endémie, traitement présomptif par ivermectine pour prévenir une anguillulose maligne (hyperinfestation, souvent mortelle).",
    PILLY, saisie=unique("+Ivermectine", "Albendazole pendant 3 mois", "Cotrimoxazole", "Fluconazole")))
C(Carte("dimm-x-in3", "189-05", "prises-en-charge", "Infections sous immunosuppresseurs", "truefalse", 5,
    "Vaccins et immunosuppresseurs : vrai ou faux ?",
    ["Faux"],
    ["Vivants", "Calendrier", "Méningocoque"],
    "Vaccination",
    "Les vaccins vivants atténués (fièvre jaune, ROR, varicelle) sont contre-indiqués sous immunosuppresseurs : vacciner avant le traitement. La vaccination antiméningococcique est obligatoire avant l’eculizumab.",
    ASSIM, saisie=vrai_faux("F Les vaccins vivants sont recommandés sous immunosuppresseurs | Les vaccins vivants sont contre-indiqués sous immunosuppresseurs",
                         "V Il vaut mieux vacciner avant le traitement | Il vaut mieux vacciner après l’arrêt définitif",
                         "V La vaccination méningococcique précède l’eculizumab | La vaccination méningococcique est contre-indiquée avant l’eculizumab")))
C(Carte("dimm-x-ca1", "189-05", "complications", "Cancers sous immunosuppresseurs", "multi", 5,
    "Transplanté sous immunosuppresseurs : cancers favorisés ?",
    ["Carcinomes cutanés", "Syndrome lymphoprolifératif post-transplantation", "Sarcome de Kaposi"],
    ["Peau", "EBV", "HHV-8"],
    "Oncogenèse",
    "La baisse de l’immunosurveillance favorise les cancers cutanés (surveillance dermatologique annuelle), les syndromes lymphoprolifératifs post-transplantation (EBV) et le sarcome de Kaposi (HHV-8), surtout après transplantation.",
    ASSIM, saisie=multiple("+Carcinomes cutanés", "+Syndrome lymphoprolifératif post-transplantation", "+Sarcome de Kaposi", "Cancer de la thyroïde médullaire", "Mésothéliome")))
C(Carte("dimm-x-ca2", "189-05", "prises-en-charge", "Cancers sous immunosuppresseurs", "single", 4,
    "Transplanté rénal : surveillance carcinologique spécifique à organiser ?",
    ["Examen dermatologique annuel"],
    ["Peau", "Soleil", "Carcinome"],
    "Suivi",
    "Après transplantation, les carcinomes cutanés sont les cancers les plus fréquents : surveillance dermatologique annuelle et photoprotection.",
    ASSIM, saisie=unique("+Examen dermatologique annuel", "Scanner corps entier annuel", "Coloscopie annuelle", "Fibroscopie bronchique annuelle")))
C(Carte("dimm-x-to1", "189-05", "medicaments", "Toxicité des immunosuppresseurs", "match", 5,
    "Associe chaque immunosuppresseur à sa surveillance spécifique.",
    ["Azathioprine : génotypage TPMT"],
    ["Rein", "Moelle", "Enzyme"],
    "Toxicités",
    "Azathioprine : génotypage ou phénotypage TPMT avant traitement (risque d’aplasie), NFS. Ciclosporine et tacrolimus : néphrotoxicité, HTA, dosages résiduels. Méthotrexate : NFS, transaminases, créatinine. Corticoïdes : diabète, ostéoporose, HTA.",
    ASSIM, saisie=appariement(("Azathioprine", "Génotypage TPMT"), ("Ciclosporine", "Créatinine et taux résiduel"), ("Corticothérapie prolongée", "Densitométrie osseuse"))))
C(Carte("dimm-x-in4", "189-05", "biologie", "Bilan avant anti-TNF", "multi", 5,
    "Avant anti-TNF : dépistage de la tuberculose latente ?",
    ["Test IGRA", "Radiographie thoracique", "Interrogatoire sur l’exposition"],
    ["Interféron", "Poumon", "Contage"],
    "Dépistage",
    "Avant anti-TNF : dépistage de la tuberculose latente par interrogatoire (contage, antécédents), test IGRA (ou IDR), radiographie thoracique avant traitement ; traitement de la tuberculose latente si positif, au moins 3 semaines avant l’anti-TNF.",
    PILLY, saisie=multiple("+Test IGRA", "+Radiographie thoracique", "+Interrogatoire sur l’exposition", "Tubage gastrique", "Scanner cérébral")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("dimm-q-def1", "189-01", "etiologies", "Déficits acquis : causes", "multi", 4,
    "Causes de déficit immunitaire acquis ?",
    ["Infection par le VIH", "Corticothérapie prolongée", "Syndrome néphrotique"],
    ["Secondaire", "Fréquent", "Pertes"],
    "Causes",
    "Les déficits immunitaires acquis (secondaires) sont de loin les plus fréquents : VIH, médicaments immunosuppresseurs et corticoïdes, chimiothérapie, hémopathies, splénectomie, dénutrition, pertes protéiques (syndrome néphrotique, entéropathie) ; les déficits héréditaires se révèlent surtout dans l’enfance.",
    ASSIM, saisie=multiple("+Infection par le VIH", "+Corticothérapie prolongée", "+Syndrome néphrotique", "Agammaglobulinémie liée à l’X", "Granulomatose septique chronique")))
C(Carte("dimm-q-def2", "189-01", "etiologies", "Déficit héréditaire", "single", 5,
    "Garçon de {6-18} mois, infections bactériennes récidivantes, gammaglobulines effondrées : diagnostic ?",
    ["Agammaglobulinémie de Bruton"],
    ["Lié à l’X", "Lymphocytes B", "Primitif"],
    "Diagnostic",
    "L’agammaglobulinémie liée à l’X (Bruton) est un déficit héréditaire de l’immunité humorale révélé après 6 mois, à la disparition des anticorps maternels.",
    CEREDIH, saisie=unique("+Agammaglobulinémie de Bruton", "Infection par le VIH", "Syndrome néphrotique", "Déficit commun variable de l’adulte")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("dimm-f-ev1", "189-03", "complications", "DI : vaccin vivant", "single", 6,
    "Infection grave après un BCG chez un nourrisson : diagnostic à évoquer ?",
    ["Déficit immunitaire"],
    ["Vaccin vivant", "Bacille"],
    "Alerte",
    "Évoquer un déficit immunitaire : infections récidivantes, sévères, à germes inhabituels ou opportunistes, besoin d’antibiotiques IV, complications d’un vaccin vivant (BCG, rotavirus), cassure de croissance, manifestations auto-immunes associées, antécédents familiaux.",
    CEREDIH, saisie=unique("+Déficit immunitaire", "Allergie au vaccin", "Erreur de lot vaccinal", "Infection nosocomiale")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("dimm-d-hypo1", "189-07", "biologie", "Hypogammaglobulinémie secondaire", "multi", 4,
    "Hypogammaglobulinémie : examens pour éliminer une cause secondaire ?",
    ["Chaînes légères, albuminémie, protéinurie"],
    ["Pertes", "Hémopathie"],
    "Secondaire",
    "Hypogammaglobulinémie : éliminer d’abord une cause secondaire : hémopathie (myélome à chaînes légères, LLC : chaînes légères libres, immunofixation, NFS), pertes (albuminémie pour un syndrome néphrotique, protéinurie, entéropathie exsudative), médicaments (rituximab, corticoïdes, antiépileptiques). Puis dosage pondéral des IgG, IgA, IgM et réponses aux vaccins (anticorps antitétaniques, antipneumococciques).",
    ASSIM, saisie=multiple("+Chaînes légères libres sériques", "+Albuminémie", "+Protéinurie des 24 h", "Dosage de la TSH", "Ferritinémie")))
C(Carte("dimm-d-hypo2", "189-07", "biologie", "Réponse vaccinale", "single", 5,
    "Déficit immunitaire humoral suspecté : test fonctionnel ?",
    ["Réponses aux vaccins"],
    ["Antitétaniques", "Polysaccharides"],
    "Fonction",
    "On teste la production d’anticorps vaccinaux (antitétaniques, antipneumococciques après vaccin polysaccharidique).",
    ASSIM, saisie=unique("+Réponses aux vaccins", "Intradermoréaction à la tuberculine", "Test au nitrobleu de tétrazolium", "Dosage du CH50")))
C(Carte("dimm-d-dicv1", "189-04", "signes", "DICV : infections", "single", 4,
    "DICV : infections typiques ?",
    ["ORL et bronchopulmonaires à germes encapsulés"],
    ["Récidivantes", "Pneumocoque"],
    "Agents",
    "Déficit immunitaire commun variable : révélé en général entre 20 et 40 ans par des infections ORL et bronchopulmonaires récidivantes à germes encapsulés, avec défaut de production d’anticorps vaccinaux ; complications : dilatations des bronches, auto-immunité (cytopénies, anémie hémolytique), granulomatose pseudo-sarcoïdosique, lymphomes, entéropathie.",
    CEREDIH, saisie=unique("+ORL et bronchopulmonaires à germes encapsulés", "Mycoses profondes", "Infections virales sévères", "Infections à mycobactéries atypiques")))
C(Carte("dimm-d-dicv2", "189-04", "complications", "DICV : complications", "multi", 5,
    "DICV : complications non infectieuses ?",
    ["Granulomatose, cytopénies auto-immunes, lymphome"],
    ["Dysrégulation", "Pseudo-sarcoïdose"],
    "Hors infection",
    "Auto-immunité (anémie hémolytique, thrombopénie), granulomatose pseudo-sarcoïdosique, lymphoprolifération, entéropathie ; dilatations des bronches sur infections répétées.",
    CEREDIH, saisie=multiple("+Anémie hémolytique auto-immune", "+Granulomatose", "+Lymphome", "Polyglobulie primitive", "Hypercalciurie familiale")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("dimm-r-epp1", "189-06", "seuils", "Hypogammaglobulinémie", "match", 5,
    "Associer gammaglobulines de l’adulte et interprétation",
    ["Associer"],
    ["Électrophorèse", "Pondéral"],
    "Seuils",
    "Gammaglobulines normales environ 7 à 15 g/L ; hypogammaglobulinémie < 6-7 g/L (zone gamma aplatie), sévère < 5 g/L ; compléter par un dosage pondéral des immunoglobulines et une immunofixation : un myélome à chaînes légères peut donner une hypogammaglobulinémie avec un petit pic.",
    ASSIM, saisie=appariement(("7 à 15 g/L", "Normal"), ("< 5 g/L", "Hypogammaglobulinémie sévère"), ("Petit pic et zone gamma basse", "Chaînes légères"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("dimm-i-adu1", "189-02", "maladies", "DIP révélé à l’âge adulte", "multiple", 5,
    "DIP de révélation adulte : caractéristiques ?",
    ["Déficit immunitaire commun variable", "Retard diagnostique de plusieurs années", "Infections bactériennes récidivantes", "Déficit en complément avec Neisseria"],
    ["Hypogammaglobulinémie", "Après 40 ans"],
    "Adulte",
    "Un DIP peut se révéler à l’âge adulte, parfois après 40 ans, avec un retard diagnostique moyen de plusieurs années : DICV le plus fréquent, déficits en complément (infections à Neisseria), certaines formes de granulomatose septique chronique. Penser au DIP devant des infections bactériennes récidivantes sans cause acquise.",
    CEREDIH, saisie=multiple("+Déficit immunitaire commun variable", "+Retard diagnostique de plusieurs années", "+Infections bactériennes récidivantes", "+Déficit en complément avec Neisseria", "Révélation avant 2 ans dans la majorité", "Diagnostic immédiat par l’hémogramme")))
C(Carte("dimm-i-adu2", "189-02", "maladies", "DIP de l’adulte le plus fréquent", "unique", 4,
    "DIP symptomatique le plus fréquent révélé à l’âge adulte ?",
    ["DICV"],
    ["Hypogammaglobulinémie", "Bronchectasies"],
    "Adulte",
    "Le déficit immunitaire commun variable (DICV) est le DIP symptomatique le plus fréquent de l’adulte : hypogammaglobulinémie, infections ORL et bronchiques à germes encapsulés, bronchectasies, auto-immunité, granulomatose.",
    CEREDIH, saisie=unique("+DICV", "Agammaglobulinémie de Bruton", "Déficit immunitaire combiné sévère", "Syndrome de Wiskott-Aldrich")))
C(Carte("dimm-i-adu3", "189-02", "maladies", "DIP et Neisseria", "unique", 5,
    "Méningococcies récidivantes chez l’adulte : déficit à rechercher ?",
    ["Déficit en complément"],
    ["CH50", "Voie terminale"],
    "Neisseria",
    "Les infections récidivantes à Neisseria (méningocoque, gonocoque disséminé) font rechercher un déficit en fractions terminales du complément (CH50, C5-C9) ; vacciner contre le méningocoque.",
    CEREDIH, saisie=unique("+Déficit en complément", "Déficit en IgA", "Neutropénie cyclique", "Déficit en lymphocytes T")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("dimm-s2-acq1", "189-01", "etiologies", "Déficits immunitaires acquis et héréditaires", "match", 3,
    "Associer chaque situation au type de déficit immunitaire.",
    ["Appariement"],
    ["Immunité", "Infections"],
    "Primitif ou secondaire",
    "Les déficits immunitaires acquis (secondaires) sont de loin les plus fréquents : VIH, hémopathies, traitements immunosuppresseurs, pertes protéiques (syndrome néphrotique, entéropathie exsudative), insuffisance rénale, dénutrition, asplénie. Les déficits héréditaires (primitifs, plus de 450 gènes) se révèlent souvent dans l’enfance, notamment à la disparition des anticorps maternels vers 6 mois.",
    ASSIM, saisie=appariement(("Infections dès 6 mois, consanguinité", "Déficit héréditaire"), ("Syndrome néphrotique", "Perte d’immunoglobulines"), ("Après splénectomie", "Asplénie acquise"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("dimm-u2-hyp1", "189-07", "biologie", "Exploration d’une hypogammaglobulinémie", "multiple", 3,
    "Hypogammaglobulinémie : examens de première intention ?",
    ["Protéinurie et albuminémie", "Électrophorèse et immunofixation des protéines", "Anticorps vaccinaux (tétanos, pneumocoque)", "Dosage pondéral des IgG, IgA et IgM", "Biopsie ostéomédullaire"],
    ["Immunoglobulines", "Déficit"],
    "Première intention",
    "Éliminer d’abord une cause secondaire : pertes (syndrome néphrotique : protéinurie, albuminémie ; entéropathie exsudative), hémopathie (myélome, LLC : immunofixation, chaînes légères), médicaments (rituximab). Dosage pondéral des IgG, IgA, IgM. On teste la production d’anticorps vaccinaux : anticorps antitétaniques, antipneumococciques après vaccin polysaccharidique.",
    ASSIM, saisie=multiple("+Protéinurie et albuminémie", "+Électrophorèse et immunofixation des protéines", "+Anticorps vaccinaux (tétanos, pneumocoque)", "+Dosage pondéral des IgG, IgA et IgM", "Biopsie ostéomédullaire", "Ponction lombaire")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("dimm-x2-epp1", "189-06", "biologie", "Hypogammaglobulinémie à l’électrophorèse", "truefalse", 2,
    "Hypogammaglobulinémie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Immunité", "Protéines"],
    "Électrophorèse",
    "L’électrophorèse des protéines sériques montre une hypogammaglobulinémie lorsque les gammaglobulines sont inférieures à environ 6-7 g/L chez l’adulte ; elle est souvent la première orientation. Un dosage pondéral des immunoglobulines (IgG, IgA, IgM) est nécessaire, puis recherche d’une cause secondaire (myélome à chaînes légères, LLC, fuite).",
    CEREDIH, saisie=vrai_faux("V Seuil vers 6-7 g/L | Seuil vers 20 g/L", "V Dosage pondéral des Ig nécessaire | Électrophorèse suffisante", "V Chercher une cause secondaire | Cause secondaire non recherchée")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("dimm-a3-sig1", "189-03", "signes", "Déficit immunitaire de l’enfant : signes d’alerte", "multiple", 2,
    "Enfant : signes d’alerte d’un déficit immunitaire ?",
    ["Infection grave après BCG", "Antibiotiques IV répétés", "Décès précoce inexpliqué familial"],
    ["Infections", "Récidives"],
    "Alerte",
    "Signes d’alerte : infections récurrentes (ORL, bronchopulmonaires à bactéries encapsulées), sévères ou inhabituelles, besoin d’antibiotiques IV, complications d’un vaccin vivant (BCG), cassure staturo-pondérale, antécédents familiaux de déficit ou de décès précoce inexpliqué ; associer manifestations auto-immunes. Granulomatose septique chronique : abcès à staphylocoque, aspergillose.",
    CEREDIH, saisie=multiple("+Infection grave après BCG", "+Antibiotiques IV répétés", "+Décès précoce inexpliqué familial", "Rhinopharyngites l’hiver en crèche", "Otite aiguë unique à 18 mois")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("dimm-d3-dicv1", "189-08", "prises-en-charge", "DICV : traitement", "multiple", 2,
    "DICV : principes de prise en charge ?",
    ["Immunoglobulines substitutives", "Antibiothérapie précoce des infections", "Éviter les vaccins vivants"],
    ["Immunité", "Déficit"],
    "Prise en charge",
    "Déficit immunitaire commun variable : immunoglobulines substitutives à vie (IV ou sous-cutanées, taux résiduel d’IgG cible), antibiothérapie précoce des infections, vaccins vivants contre-indiqués, kinésithérapie respiratoire si bronchectasies, dépistage des complications (granulomatose, auto-immunité, lymphome), ALD.",
    CEREDIH, saisie=multiple("+Immunoglobulines substitutives", "+Antibiothérapie précoce des infections", "+Éviter les vaccins vivants", "Corticothérapie au long cours", "Splénectomie systématique")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("dimm-e3-dicv1", "189-04", "biologie", "DICV : biologie", "multiple", 2,
    "Déficit immunitaire commun variable : anomalies biologiques ?",
    ["Hypogammaglobulinémie à l’électrophorèse", "IgG et IgA basses", "Réponse vaccinale altérée"],
    ["Immunité", "Anticorps"],
    "Biologie",
    "DICV : déficit immunitaire primitif le plus fréquent de l’adulte ; infections ORL et bronchopulmonaires récidivantes à germes encapsulés, diarrhées (Giardia), bronchectasies ; biologie : hypogammaglobulinémie à l’électrophorèse, baisse des IgG et des IgA (± IgM), réponse vaccinale altérée ; complications : granulomatose, cytopénies auto-immunes, lymphome.",
    CEREDIH, saisie=multiple("+Hypogammaglobulinémie à l’électrophorèse", "+IgG et IgA basses", "+Réponse vaccinale altérée", "Hyperéosinophilie majeure", "Hypergammaglobulinémie polyclonale")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("dimm-i3-dicv1", "189-08", "prises-en-charge", "DICV : prise en charge", "truefalse", 3,
    "Déficit immunitaire commun variable : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Immunité", "Anticorps"],
    "DICV",
    "DICV : immunoglobulines substitutives IV toutes les 3 à 4 semaines (ou SC hebdomadaires) pour un taux résiduel d’IgG > 6-8 g/L, dose adaptée à l’absence d’infection ; antibiothérapie précoce des infections ; surveillance des complications auto-immunes et lymphoprolifératives ; prise en charge en centre de référence.",
    CEREDIH, saisie=vrai_faux("V IgG résiduelles cible > 6-8 g/L | IgG résiduelles cible > 20 g/L", "V IV toutes les 3 à 4 semaines | IV une fois par an", "F Pas de risque auto-immun | Surveiller les complications auto-immunes")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("dimm-j3-dicv1", "189-04", "signes", "DICV : signes d’appel", "multiple", 2,
    "Déficit immunitaire commun variable : signes d’appel ?",
    ["Infections bronchopulmonaires à germes encapsulés", "Granulomatose pseudo-sarcoïdosique", "Splénomégalie"],
    ["Anticorps", "Immunité"],
    "DICV",
    "DICV : déficit immunitaire primitif le plus fréquent de l’adulte, hypogammaglobulinémie avec défaut de production d’anticorps vaccinaux, révélée en général entre 20 et 40 ans ; infections ORL et bronchopulmonaires récidivantes à germes encapsulés, diarrhée (giardiase) ; complications : auto-immunité (cytopénies), granulomatose pseudo-sarcoïdosique, adénopathies, splénomégalie, lymphomes.",
    CEREDIH, saisie=multiple("+Infections bronchopulmonaires à germes encapsulés", "+Granulomatose pseudo-sarcoïdosique", "+Splénomégalie", "Candidose cutanéo-muqueuse chronique", "Polyglobulie")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("dimm-t3-per1", "189-01", "etiologies", "Hypogammaglobulinémie par pertes", "multiple", 2,
    "Hypogammaglobulinémie par pertes protéiques : causes ?",
    ["Syndrome néphrotique", "Entéropathie exsudative", "Brûlures étendues"],
    ["Immunité", "Protéines"],
    "Causes",
    "Déficits immunitaires acquis : de loin les plus fréquents (VIH, hémopathies, médicaments immunosuppresseurs, chimiothérapie, splénectomie, pertes protéiques : syndrome néphrotique, entéropathie exsudative, brûlures étendues) ; déficits héréditaires révélés souvent dès l’enfance, notamment à la disparition des anticorps maternels vers 6 mois.",
    ASSIM, saisie=multiple("+Syndrome néphrotique", "+Entéropathie exsudative", "+Brûlures étendues", "Hyperthyroïdie", "Polyglobulie")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-189-01", "189-03", "signes", "Déficits immunitaires", "unique", 6,
    "Déficit immunitaire : quel âge de début évoque un déficit en anticorps ?",
    ["Après 6 mois"],
    ["IgG maternelles protectrices", "Infections ORL répétées"],
    "Repère",
    "Les IgG maternelles protègent jusqu’à 4-6 mois ; les déficits T se révèlent plus tôt.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+Après 6 mois", "Dès le 1er jour", "À 1 semaine", "Après 80 ans")))
C(Carte("v70-189-02", "189-03", "biologie", "Déficits immunitaires", "unique", 5,
    "Suspicion de déficit immunitaire : examens de première intention ?",
    ["NFS et dosage des IgG, IgA, IgM"],
    ["Simples et peu coûteux", "Sérologies vaccinales"],
    "Biologie",
    "NFS avec lymphocytes selon l’âge, immunoglobulines, sérologies vaccinales, sérologie VIH.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+NFS et dosage des IgG, IgA, IgM", "Myélogramme", "Électrophorèse de l’hémoglobine", "Biopsie ganglionnaire")))
C(Carte("v70-189-03", "189-03", "etiologies", "Déficits immunitaires", "unique", 5,
    "Déficit immunitaire de l’adulte : causes secondaires à éliminer d’abord ?",
    ["VIH, hémopathie, médicaments"],
    ["Plus fréquentes que les formes héréditaires", "Interrogatoire"],
    "Étiologie",
    "Avant un déficit primitif : VIH, myélome, LLC, lymphome, corticoïdes, rituximab, fuite protéique.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+VIH, hémopathie, médicaments", "Hypothyroïdie, arthrose", "Ménopause, goutte", "Carence en fer, asthme, eczéma")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-189-04", "189-01", "sante-publique", "Déficit immunitaire", "unique", 5,
    "Immunodéficience héréditaire la plus fréquente : laquelle ?",
    ["Déficit en IgA"],
    ["Souvent asymptomatique", "1 personne sur 600"],
    "Santé publique",
    "Le DICV est le plus fréquent des déficits symptomatiques de l’adulte.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunologie fondamentale et immunopathologie, item 189 Déficit immunitaire", "https://www.assim.refer.org"), saisie=unique("+Déficit en IgA", "Agammaglobulinémie de Bruton", "Granulomatose chronique", "Déficit combiné sévère")))
C(Carte("v70-189-05", "189-03", "signes", "Déficit immunitaire", "unique", 6,
    "Chute du cordon après 1 mois et infections sans pus : quel déficit ?",
    ["Adhésion leucocytaire"],
    ["Hyperleucocytose", "Omphalite"],
    "Sémiologie",
    "Les neutrophiles ne quittent plus le sang : leucocytose massive, plaies sans pus.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+Adhésion leucocytaire", "Déficit en complément", "Agammaglobulinémie", "Asplénie congénitale")))
C(Carte("v70-189-06", "189-03", "signes", "Déficit immunitaire", "unique", 6,
    "Cardiopathie conotroncale, hypocalcémie et absence de thymus : quel syndrome ?",
    ["DiGeorge"],
    ["Microdélétion 22q11", "Fente palatine"],
    "Sémiologie",
    "Diagnostic par FISH ou puce à ADN.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+DiGeorge", "Wiskott-Aldrich", "Turner", "Noonan")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-189-07", "189-08", "complications", "Déficit immunitaire", "unique", 8,
    "Déficit immunitaire commun variable : quel cancer surveiller surtout ?",
    ["Lymphome"],
    ["Adénopathies, splénomégalie", "Cancer gastrique aussi"],
    "Complication",
    "Granulomatose pulmonaire et auto-immunité sont les autres complications.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+Lymphome", "Cancer du sein", "Ostéosarcome", "Cancer du testicule")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-189-08", "189-01", "biologie", "Déficits immunitaires", "unique", 7,
    "Fuite d’immunoglobulines : quelle maladie rénale ?",
    ["Syndrome néphrotique"],
    ["Hypogammaglobulinémie acquise", "Protéinurie massive"],
    "Biologie",
    "Vacciner contre le pneumocoque.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunologie fondamentale et immunopathologie, item 189 Déficit immunitaire", "https://www.assim.refer.org"), saisie=unique("+Syndrome néphrotique", "Néphrite interstitielle", "Pyélonéphrite", "Polykystose")))
C(Carte("v70-189-09", "189-03", "signes", "Déficits immunitaires", "unique", 7,
    "Adulte : combien de pneumonies par an font évoquer un déficit immunitaire ?",
    ["2"],
    ["Radiologiquement prouvées", "Doser les immunoglobulines"],
    "Nombre",
    "Penser au déficit commun variable.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+2", "5", "8", "12")))
C(Carte("v70-189-10", "189-05", "medicaments", "Immunosuppresseurs", "unique", 7,
    "Rituximab : quel virus dépister avant la première perfusion ?",
    ["Hépatite B"],
    ["Anticorps anti-HBc", "Réactivation fulminante"],
    "Microbiologie",
    "Traitement préventif par entécavir.",
    ("CMIT · E. Pilly, Infections chez l’immunodéprimé", "https://www.infectiologie.com"), saisie=unique("+Hépatite B", "Hépatite A", "Rougeole", "Rotavirus")))
C(Carte("v70-189-11", "189-05", "medicaments", "Immunosuppresseurs", "unique", 7,
    "Éculizumab : quelle vaccination avant de débuter ?",
    ["Méningocoque"],
    ["Blocage du complément C5", "Antibioprophylaxie associée"],
    "Traitement",
    "Sérogroupes ACWY et B.",
    ("CMIT · E. Pilly, Infections chez l’immunodéprimé", "https://www.infectiologie.com"), saisie=unique("+Méningocoque", "Tétanos", "Rougeole", "Zona")))
C(Carte("v71-189-01", "189-04", "mecanismes", "Maladie de Bruton", "unique", 7,
    "Maladie de Bruton : quelles cellules manquent dans le sang ?",
    ["Lymphocytes B"],
    ["Garçon après 6 mois", "Agammaglobulinémie"],
    "Cellules",
    "La mutation du gène BTK bloque la maturation des cellules B. Traitement par immunoglobulines polyvalentes à vie.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+Lymphocytes B", "Lymphocytes T", "Monocytes", "Plaquettes")))
C(Carte("v71-189-02", "189-03", "mecanismes", "Syndrome de DiGeorge", "unique", 7,
    "Syndrome de DiGeorge : quelle délétion chromosomique ?",
    ["22q11"],
    ["Hypocalcémie néonatale", "Cardiopathie conotroncale"],
    "Délétion",
    "Hypoplasie du thymus et des parathyroïdes, cardiopathie conotroncale, fente palatine : FISH ou puce à ADN.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+22q11", "5p", "15q11", "7q11")))
C(Carte("v71-189-03", "189-03", "biologie", "Déficit combiné sévère", "unique", 7,
    "Déficit immunitaire combiné sévère du nourrisson : quelle anomalie de l’hémogramme alerte ?",
    ["Lymphopénie"],
    ["Diarrhée et muguet persistants", "BCG contre-indiqué"],
    "Anomalie",
    "Toute valeur de lymphocytes inférieure à 3 G/L avant un an doit faire évoquer un DICS : isolement, pas de vaccin vivant, greffe de moelle.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+Lymphopénie", "Thrombocytose", "Polyglobulie", "Hyperéosinophilie isolée")))
C(Carte("v71-189-04", "189-07", "mecanismes", "Granulomatose septique", "unique", 8,
    "Granulomatose septique chronique : quelle fonction du polynucléaire est déficiente ?",
    ["Explosion oxydative"],
    ["NADPH oxydase", "Abcès à Aspergillus et à staphylocoque"],
    "Fonction",
    "La NADPH oxydase ne produit plus de dérivés actifs de l’oxygène. Le test à la dihydrorhodamine fait le diagnostic.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunologie fondamentale et immunopathologie, item 189 Déficit immunitaire", "https://www.assim.refer.org"), saisie=unique("+Explosion oxydative", "Adhésion à l’endothélium", "Synthèse d’anticorps", "Présentation d’antigène")))
C(Carte("v71-189-05", "189-05", "germes", "Lymphome après greffe", "unique", 6,
    "Lymphome B survenant après une greffe d’organe : quel virus est le plus souvent en cause ?",
    ["Virus d’Epstein-Barr"],
    ["Immunosuppression profonde", "PCR quantitative"],
    "Virus",
    "La réduction de l’immunosuppression est la première mesure, complétée par le rituximab.",
    ("CMIT · E. Pilly, Infections chez l’immunodéprimé", "https://www.infectiologie.com"), saisie=unique("+Virus d’Epstein-Barr", "Virus de l’hépatite A", "Virus varicelle-zona", "Parvovirus B19")))
C(Carte("v71-189-06", "189-03", "biologie", "CH50 effondré", "unique", 4,
    "CH50 effondré : quel déficit chez un jeune aux méningococcies répétées ?",
    ["Déficit en complément"],
    ["C5 à C9", "Vaccination ACWY et B"],
    "Déficit",
    "La voie terminale forme le complexe d’attaque membranaire.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+Déficit en complément", "Déficit en IgA", "Déficit en G6PD", "Déficit en NADPH oxydase")))
C(Carte("v71-189-07", "189-03", "maladies", "Des bactéries à capsule", "unique", 4,
    "Bronchectasies et otites sans fin : quel maillon des défenses fait défaut ?",
    ["Déficit de l’immunité humorale"],
    ["Hypogammaglobulinémie", "DICV"],
    "Déficit",
    "Le DICV en est la forme la plus fréquente de l’adulte.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+Déficit de l’immunité humorale", "Déficit cellulaire T", "Déficit en intégrines", "Déficit de la phagocytose")))
C(Carte("v71-189-08", "189-03", "etiologies", "Vaccin vivant, danger caché", "unique", 3,
    "Quelle anomalie de fond transforme un vaccin vivant en maladie disséminée ?",
    ["Déficit immunitaire"],
    ["Germe vaccinal retrouvé", "Consanguinité parentale"],
    "Terrain",
    "Le BCG est différé si un tel terrain est suspecté dans la fratrie.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+Déficit immunitaire", "Déficit en G6PD", "Allergie à l’œuf", "Prématurité tardive")))
C(Carte("v71-189-09", "189-03", "mecanismes", "La protection de maman s’épuise", "unique", 3,
    "À quel moment les anticorps maternels cessent-ils de protéger un bébé agammaglobulinémique ?",
    ["Après 6 mois"],
    ["IgG transplacentaires", "Otites et pneumonies"],
    "Âge",
    "Les IgG maternelles disparaissent progressivement du sang du nourrisson.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+Après 6 mois", "Dès la première semaine", "Après 3 ans", "À la puberté")))
C(Carte("v71-189-10", "189-03", "etiologies", "Avant de chercher un gène", "unique", 3,
    "Hypogammaglobulinémie découverte à 55 ans : quelles causes acquises chercher en premier ?",
    ["VIH, hémopathie, médicaments"],
    ["Rituximab", "Lymphome"],
    "Causes",
    "Une fuite rénale ou digestive des protéines est aussi à écarter.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+VIH, hémopathie, médicaments", "Grippe, allergie, tabagisme", "Hypertension, diabète, goutte", "Carence en fer, stress, sédentarité")))
C(Carte("v71-189-11", "189-03", "maladies", "Une microdélétion, cinq signes", "unique", 3,
    "Fente palatine, cardiopathie et calcium bas chez un nouveau-né : quel syndrome ?",
    ["DiGeorge"],
    ["Lymphopénie T", "Hypoparathyroïdie"],
    "Syndrome",
    "La radiographie montre l’absence d’ombre thymique.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+DiGeorge", "Turner", "Marfan", "Prader-Willi")))
C(Carte("v71-189-12", "189-03", "seuils", "Signes d’alerte de l’adulte", "unique", 3,
    "À partir de combien d’infections pulmonaires radiologiques par an explorer un adulte ?",
    ["2"],
    ["Signes d’alerte", "Dosage des immunoglobulines"],
    "Nombre",
    "D’autres alertes sont les otites et les sinusites répétées.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+2", "5", "8", "10")))
C(Carte("v71-189-13", "189-03", "mecanismes", "Le chromosome incomplet", "unique", 4,
    "Quelle région chromosomique manque dans le syndrome vélo-cardio-facial ?",
    ["22q11"],
    ["Recherche par FISH ou puce", "Cardiopathie conotroncale"],
    "Région",
    "Un trouble psychotique peut apparaître à l’âge adulte.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+22q11", "15q11", "7q11", "5p15")))
C(Carte("v71-189-14", "189-03", "biologie", "Deux tubes suffisent", "unique", 2,
    "Otites, sinusites et pneumonies à répétition : quel bilan biologique demander en ville ?",
    ["NFS et dosage des immunoglobulines"],
    ["Simple et peu coûteux", "Interprété selon l’âge"],
    "Bilan",
    "IgG, IgA et IgM se lisent avec les normes de l’âge.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+NFS et dosage des immunoglobulines", "Caryotype et myélogramme", "Dosage du complément et des ANCA", "Test à la sueur et ferritine")))
C(Carte("v71-189-15", "189-03", "mecanismes", "Les neutrophiles restent dans le sang", "unique", 5,
    "Hyperleucocytose majeure mais aucun pus dans les plaies : quelle fonction manque ?",
    ["Adhésion leucocytaire"],
    ["Déficit en CD18", "Omphalite"],
    "Fonction",
    "Les neutrophiles ne quittent pas les vaisseaux.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+Adhésion leucocytaire", "Bactéricidie oxydative", "Production d’anticorps", "Activation du complément terminal")))
C(Carte("v71-189-16", "189-03", "biologie", "Un chiffre que l’on oublie de lire", "unique", 3,
    "NFS d’un nourrisson en détresse infectieuse : quelle ligne fait craindre un DICS ?",
    ["Lymphopénie"],
    ["Avant 1 an", "Isolement protecteur"],
    "Anomalie",
    "La greffe de moelle est une urgence thérapeutique.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+Lymphopénie", "Éosinophilie", "Thrombocytose", "Microcytose")))
C(Carte("v71-189-17", "189-08", "complications", "Des lymphocytes sans frein", "unique", 2,
    "DICV et adénopathies qui grossissent : quelle tumeur redouter ?",
    ["Lymphome"],
    ["Biopsie ganglionnaire", "Risque aussi gastrique"],
    "Tumeur",
    "Le cancer gastrique est aussi plus fréquent.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+Lymphome", "Mélanome", "Sarcome", "Carcinome du rein")))
C(Carte("v71-189-18", "189-01", "etiologies", "Chercher d’abord ce qui affaiblit", "unique", 1,
    "Adulte aux infections répétées, VIH, myélome ou corticoïdes : quel type de déficit ?",
    ["Déficit acquis secondaire"],
    ["Bien plus fréquent que les formes génétiques", "Médicaments à passer en revue"],
    "Type",
    "On cherche d’abord un médicament, un virus ou une hémopathie.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunologie fondamentale et immunopathologie, item 189 Déficit immunitaire", "https://www.assim.refer.org"), saisie=unique("+Déficit acquis secondaire", "Déficit héréditaire en IgA", "Déficit héréditaire en complément", "Déficit héréditaire en phagocytes")))
C(Carte("v71-189-19", "189-01", "etiologies", "Dès les premières semaines", "unique", 2,
    "Muguet tenace, diarrhée, cassure pondérale à 3 mois : quelle origine immunitaire ?",
    ["Héréditaire"],
    ["Lymphopénie", "Consanguinité à demander"],
    "Origine",
    "Le déficit combiné sévère est une urgence.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunologie fondamentale et immunopathologie, item 189 Déficit immunitaire", "https://www.assim.refer.org"), saisie=unique("+Héréditaire", "Carentielle", "Médicamenteuse", "Infectieuse banale")))
C(Carte("v71-189-20", "189-01", "maladies", "Un petit frère sans lymphocytes B", "unique", 2,
    "Mutation du gène BTK chez un garçon : quelle maladie ?",
    ["Agammaglobulinémie de Bruton"],
    ["Transmission liée à l’X", "Amygdales absentes"],
    "Maladie",
    "Les anticorps maternels protègent les premiers mois.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunologie fondamentale et immunopathologie, item 189 Déficit immunitaire", "https://www.assim.refer.org"), saisie=unique("+Agammaglobulinémie de Bruton", "Syndrome de Wiskott-Aldrich", "Granulomatose septique", "Ataxie-télangiectasies")))
C(Carte("v71-189-21", "189-01", "biologie", "Souvent sans symptôme", "unique", 2,
    "Découverte fortuite chez un donneur de sang, une classe effondrée : quel déficit ?",
    ["Déficit en IgA"],
    ["Un Européen sur 600 environ", "Association à la maladie cœliaque"],
    "Déficit",
    "Il fausse la recherche d’anticorps anti-transglutaminase.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunologie fondamentale et immunopathologie, item 189 Déficit immunitaire", "https://www.assim.refer.org"), saisie=unique("+Déficit en IgA", "Déficit en IgM", "Déficit en C1 inhibiteur", "Déficit en IgE")))
C(Carte("v71-189-22", "189-05", "medicaments", "Protéger les poumons", "unique", 2,
    "Prednisone et cyclophosphamide : quel médicament prévient la pneumocystose ?",
    ["Cotrimoxazole"],
    ["Un comprimé par jour ou trois fois par semaine", "Atovaquone en cas d’allergie"],
    "Prévention",
    "En cas d’allergie, l’atovaquone est possible.",
    ("CMIT · E. Pilly, Infections chez l’immunodéprimé", "https://www.infectiologie.com"), saisie=unique("+Cotrimoxazole", "Amoxicilline", "Fluconazole", "Valaciclovir")))
C(Carte("v71-189-23", "189-05", "biologie", "Une prise de sang avant infliximab", "unique", 1,
    "Test IGRA demandé avant infliximab : que cherche-t-il ?",
    ["Tuberculose latente"],
    ["Radiographie du thorax associée", "Traitement de 3 mois si positif"],
    "Cible",
    "Un test positif conduit à traiter avant la biothérapie.",
    ("CMIT · E. Pilly, Infections chez l’immunodéprimé", "https://www.infectiologie.com"), saisie=unique("+Tuberculose latente", "Toxoplasmose ancienne", "Hépatite chronique", "Aspergillose sinusienne")))
C(Carte("v71-189-24", "189-05", "medicaments", "Un ver qui attend", "unique", 2,
    "Anguillulose possible avant de fortes doses de corticoïdes : que donner ?",
    ["Ivermectine"],
    ["Antillais ou ancien résident tropical", "Risque de forme maligne"],
    "Déparasitage",
    "La forme maligne tue une fois sur deux.",
    ("CMIT · E. Pilly, Infections chez l’immunodéprimé", "https://www.infectiologie.com"), saisie=unique("+Ivermectine", "Métronidazole", "Praziquantel", "Méfloquine")))
C(Carte("v71-189-25", "189-05", "prises-en-charge", "Soleil et immunosuppression", "unique", 2,
    "Greffé sous azathioprine : quelle surveillance vise les carcinomes épidermoïdes ?",
    ["Examen dermatologique annuel"],
    ["Photoprotection stricte", "Papillomavirus en cause"],
    "Surveillance",
    "Le risque de carcinome est multiplié par plusieurs dizaines.",
    ("CMIT · E. Pilly, Infections chez l’immunodéprimé", "https://www.infectiologie.com"), saisie=unique("+Examen dermatologique annuel", "Coloscopie tous les 6 mois", "Scanner cérébral annuel", "Fibroscopie gastrique annuelle")))
C(Carte("v71-189-26", "189-05", "complications", "Un virus dormant dans le foie", "unique", 1,
    "Anti-CD20 : quelle hépatite virale peut se réactiver gravement ?",
    ["Hépatite B"],
    ["Anticorps anti-HBc isolés", "Entécavir préventif"],
    "Réactivation",
    "Un antiviral préventif est possible.",
    ("CMIT · E. Pilly, Infections chez l’immunodéprimé", "https://www.infectiologie.com"), saisie=unique("+Hépatite B", "Hépatite A", "Hépatite E", "Hépatite G")))
C(Carte("v71-189-27", "189-05", "germes", "Le complément ne perce plus", "unique", 2,
    "Traitement bloquant C5 : quelle bactérie menace le patient ?",
    ["Méningocoque"],
    ["Vaccins ACWY et B", "Pénicilline V au long cours"],
    "Menace",
    "Le complexe d’attaque membranaire ne se forme plus.",
    ("CMIT · E. Pilly, Infections chez l’immunodéprimé", "https://www.infectiologie.com"), saisie=unique("+Méningocoque", "Staphylocoque doré", "Pyocyanique", "Entérocoque")))
C(Carte("v71-189-28", "189-05", "biologie", "Les ganglions du greffé", "unique", 3,
    "Fièvre et ganglions un an après une greffe : quelle charge virale demander ?",
    ["Virus d’Epstein-Barr"],
    ["Lymphoprolifération B", "Baisse de l’immunosuppression"],
    "Virus",
    "On allège d’abord l’immunosuppression.",
    ("CMIT · E. Pilly, Infections chez l’immunodéprimé", "https://www.infectiologie.com"), saisie=unique("+Virus d’Epstein-Barr", "Virus de la grippe", "Virus du sida", "Virus de la rougeole")))
C(Carte("v71-189-29", "189-07", "biologie", "Le carnet de santé en laboratoire", "unique", 3,
    "Immunité humorale : comment vérifier que les anticorps produits sont efficaces ?",
    ["Réponses aux vaccins"],
    ["Avant puis un mois après le rappel", "Tétanos et pneumocoque"],
    "Test",
    "On compare les titres avant et après un rappel.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunologie fondamentale et immunopathologie, item 189 Déficit immunitaire", "https://www.assim.refer.org"), saisie=unique("+Réponses aux vaccins", "Test tuberculinique", "Phagocytose du latex", "Caryotype médullaire")))
C(Carte("v71-189-30", "189-07", "mecanismes", "Il avale mais ne tue pas", "unique", 3,
    "Phagocyte qui ingère les bactéries sans les détruire : quelle fonction manque ?",
    ["Explosion oxydative"],
    ["NADPH oxydase", "Test à la dihydrorhodamine"],
    "Fonction",
    "Le gène muté est le plus souvent porté par l’X.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunologie fondamentale et immunopathologie, item 189 Déficit immunitaire", "https://www.assim.refer.org"), saisie=unique("+Explosion oxydative", "Chimiotactisme", "Adhésion", "Dégranulation histaminique")))
C(Carte("v71-189-31", "189-04", "mecanismes", "Un arrêt en cours de route", "unique", 7,
    "Gène BTK muté : quelle lignée ne mûrit pas ?",
    ["Lymphocytes B"],
    ["Transmission liée à l’X", "Immunoglobulines effondrées"],
    "Lignée",
    "Les anticorps maternels protègent les six premiers mois.",
    ("CEREDIH · Centre de référence des déficits immunitaires héréditaires, signes d’alerte et PNDS déficit immunitaire commun variable", "https://www.ceredih.fr"), saisie=unique("+Lymphocytes B", "Lymphocytes T", "Neutrophiles", "Monocytes")))
C(Carte("v71-189-32", "189-06", "biologie", "Peser pour comprendre", "unique", 4,
    "Hypogammaglobulinémie à l’électrophorèse : quel examen complémentaire est nécessaire ?",
    ["Dosage pondéral des Ig"],
    ["IgG, IgA, IgM", "À confirmer"],
    "Examen",
    "Il précise les classes touchées.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunologie fondamentale et immunopathologie, item 189 Déficit immunitaire", "https://www.assim.refer.org"), saisie=unique("+Dosage pondéral des Ig", "Recherche de cryoglobuline", "Test de Coombs", "Typage HLA")))
