"""Item 149 · Angines de l’adulte et de l’enfant."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

SPILF = ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com")
PILLY = ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com")
ORL = ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org")
SPF = ("Santé publique France · Diphtérie", "https://www.santepubliquefrance.fr")

LOT = Lot(items=[149], theme={149: "orl"}, icone={149: "fever"}, etiquette={149: "Angines"})
C = LOT.cartes.append

C(Carte("ang-def", "149-01", "maladies", "Définition de l’angine", "single", 1,
    "Définition d’une angine ?",
    ["Inflammation infectieuse des amygdales ou du pharynx"],
    ["Oropharyngite", "Odynophagie fébrile"],
    "Oropharynx",
    "L’angine est une inflammation d’origine infectieuse des amygdales, voire de l’ensemble de l’oropharynx ; elle se manifeste par une odynophagie fébrile.",
    ORL, saisie=unique("+Inflammation amygdalo-pharyngée", "Infection du larynx", "Infection des sinus maxillaires", "Inflammation infectieuse de l’œsophage")))
C(Carte("ang-epid", "149-02", "sante-publique", "Épidémiologie des angines", "truefalse", 3,
    "Vrai ou faux sur l’épidémiologie des angines",
    ["Surtout virales ; streptocoque A fréquent de 5 à 15 ans"],
    ["Rare avant 3 ans", "Adulte : 10 à 25 % de streptocoque"],
    "Virales",
    "Les angines sont majoritairement virales. Le streptocoque du groupe A représente 25 à 40 % des angines de l’enfant (pic de 5 à 15 ans) et 10 à 25 % chez l’adulte ; il est rare avant 3 ans.",
    SPILF, saisie=vrai_faux("V La majorité des angines sont virales | La majorité des angines sont bactériennes", "V Le streptocoque A est rare avant 3 ans | Le streptocoque A est fréquent avant 3 ans", "F Le streptocoque A cause 80 % des angines de l’adulte | Le streptocoque A cause 10 à 25 % des angines de l’adulte",
                            "V Le pic du streptocoque A est entre 5 et 15 ans | Le pic du streptocoque A est après 50 ans")))
C(Carte("ang-photo", "149-03", "signes", "Aspects des angines communes", "match", 1,
    "Associe chaque aspect d’angine à sa description",
    ["Érythémato-pultacée : enduit blanchâtre"],
    ["Pas de valeur étiologique", "TDR nécessaire"],
    "Aspect",
    "Angine érythémateuse : amygdales et pharynx rouges, augmentés de volume. Érythémato-pultacée : enduit blanchâtre non adhérent sur les amygdales. Ces aspects ne permettent pas de distinguer virus et streptocoque.",
    ORL, saisie=appariement(("Amygdales rouges et gonflées", "Érythémateuse"), ("Enduit blanchâtre non adhérent", "Érythémato-pultacée"),
                            ("Fausses membranes adhérentes extensives", "Pseudomembraneuse"), ("Vésicules sur les piliers", "Vésiculeuse"))))
C(Carte("ang-clin", "149-04", "signes", "Signes cliniques des angines communes", "sort", 2,
    "Range chaque signe : plutôt viral ou plutôt streptococcique ?",
    ["Viral : toux, rhinite ; streptocoque : sans toux, adénopathies sensibles"],
    ["Score de McIsaac", "TDR"],
    "Orientation",
    "Signes communs : odynophagie, fièvre, adénopathies cervicales. En faveur d’un virus : toux, rhinite, conjonctivite, diarrhée, enrouement. En faveur du streptocoque : absence de toux, fièvre élevée, adénopathies sensibles, exsudat, éruption scarlatiniforme. Aucun signe n’est suffisant seul.",
    SPILF, saisie=tri("Plutôt viral", "Plutôt streptococcique", a=["Toux", "Rhinorrhée", "Conjonctivite"],
                      b=["Absence de toux", "Adénopathies cervicales sensibles", "Éruption scarlatiniforme"])))
C(Carte("ang-etio", "149-05", "germes", "Étiologies des angines communes", "multi", 2,
    "Agents des angines érythémateuses et érythémato-pultacées ?",
    ["Virus surtout, streptocoque A"],
    ["Surtout virale", "Bactéries plus rares"],
    "Agents",
    "Virus (adénovirus, rhinovirus, coronavirus, VRS, entérovirus, EBV) dans la majorité des cas ; streptocoque bêta-hémolytique du groupe A (seule cible de l’antibiothérapie) ; plus rarement streptocoques C et G, gonocoque, Fusobacterium.",
    SPILF, saisie=multiple("+Adénovirus", "+Streptocoque du groupe A", "+Rhinovirus", "Staphylococcus aureus", "Pneumocoque")))
C(Carte("ang-tdr", "149-06", "biologie", "Test de diagnostic rapide", "truefalse", 1,
    "Vrai ou faux sur le test de diagnostic rapide du streptocoque",
    ["Chez l’enfant dès 3 ans ; chez l’adulte si McIsaac ≥ 2"],
    ["Pas de TDR avant 3 ans", "Pas de culture si TDR négatif sauf risque"],
    "TDR",
    "TDR systématique chez l’enfant à partir de 3 ans ; chez l’adulte si le score de McIsaac est ≥ 2. Avant 3 ans, pas de TDR (streptocoque rare). TDR positif : antibiotique ; négatif : pas d’antibiotique (pas de culture de contrôle, sauf facteur de risque de RAA).",
    SPILF, saisie=vrai_faux("V Un TDR est fait chez l’enfant à partir de 3 ans | Un TDR est fait chez l’enfant dès 6 mois", "V Chez l’adulte, le TDR suit le score de McIsaac | Chez l’adulte, le TDR est fait sans score", "F Un TDR négatif impose un antibiotique | Un TDR négatif dispense d’antibiotique",
                            "F Le TDR est recommandé chez le nourrisson de 18 mois | Le TDR n’est pas recommandé chez le nourrisson de 18 mois"),
    precisions=[P("Seuil du score de McIsaac pour faire un TDR chez l’adulte ?", ["2", "≥ 2", "Supérieur ou égal à 2"])]))
C(Carte("ang-ttt-sga", "149-07", "medicaments", "Antibiothérapie de l’angine à streptocoque A", "match", 2,
    "Associe chaque situation à l’antibiotique de l’angine à streptocoque A",
    ["Première intention : amoxicilline 6 jours"],
    ["Allergie : céphalosporine ou macrolide", "Durées courtes"],
    "Amoxicilline",
    "Amoxicilline 6 jours (adulte 1 g deux fois par jour ; enfant 50 mg/kg/j en deux prises). Allergie à la pénicilline sans contre-indication aux céphalosporines : céfuroxime-axétil 4 jours ou cefpodoxime 5 jours. Contre-indication aux bêtalactamines : macrolide (azithromycine 3 jours, clarithromycine 5 jours). Ancienne règle : amoxicilline 10 jours.",
    SPILF, saisie=appariement(("Pas d’allergie", "Amoxicilline 6 jours"), ("Allergie à la pénicilline seule", "Céfuroxime-axétil 4 jours"), ("Contre-indication à toutes les bêtalactamines", "Azithromycine 3 jours"))))
C(Carte("ang-strat", "149-08", "prises-en-charge", "Stratégie devant une angine", "order", 1,
    "Ordonne la démarche devant une angine érythémato-pultacée de l’enfant de {4-12} ans",
    ["TDR, antibiotique si positif, symptomatique si négatif"],
    ["Pas d’antibiotique sans TDR", "Réévaluation"],
    "TDR d’abord",
    "Examen clinique, TDR : positif, amoxicilline 6 jours ; négatif, traitement symptomatique seul. Réévaluation si persistance au-delà de 3 jours ou complication.",
    SPILF, saisie=ordre("Examen clinique", "Test de diagnostic rapide", "Amoxicilline si positif", "Réévaluation si persistance")))
C(Carte("ang-ancien", "149-08", "prises-en-charge", "Anciennes règles des angines", "sort", 3,
    "Angine : ancienne règle ou règle actuelle ?",
    ["Actuelle : amoxicilline 6 jours après TDR positif"],
    ["Piège fréquent des annales", "Recommandations 2021"],
    "Ancienne ou actuelle",
    "Règles actuelles : TDR avant toute antibiothérapie, amoxicilline 6 jours, pas d’antibiotique si TDR négatif. Anciennes règles abandonnées : pénicilline V 10 jours, amoxicilline 10 jours, antibiotique systématique devant toute angine.",
    SPILF, saisie=tri("Ancienne règle", "Règle actuelle", a=["Amoxicilline 10 jours", "Antibiotique devant toute angine"],
                      b=["Amoxicilline 6 jours", "Antibiotique seulement si TDR positif"])))
C(Carte("ang-sympt", "149-09", "medicaments", "Traitement symptomatique", "multi", 2,
    "Traitement symptomatique d’une angine ?",
    ["Paracétamol ; ni AINS ni corticoïdes"],
    ["Boire régulièrement", "Risque de complications suppurées sous AINS"],
    "Antalgique de palier 1",
    "Traitement symptomatique : paracétamol, hydratation, alimentation adaptée. Les AINS (à dose anti-inflammatoire) et les corticoïdes ne sont pas recommandés.",
    SPILF, saisie=multiple("+Paracétamol", "+Hydratation", "AINS à dose anti-inflammatoire", "Corticothérapie orale", "Collutoire antibiotique")))
C(Carte("ang-compl-gen", "149-10", "complications", "Complications générales des angines", "match", 3,
    "Associe chaque complication générale à son mécanisme",
    ["RAA : immunologique, post-streptococcique"],
    ["Streptocoque A", "Toxinique ou immunologique"],
    "Générales",
    "Complications du streptocoque A : rhumatisme articulaire aigu et glomérulonéphrite aiguë post-streptococcique (immunologiques), scarlatine et choc toxique streptococcique (toxiniques), chorée de Sydenham. L’antibiothérapie prévient le RAA.",
    PILLY, saisie=appariement(("Rhumatisme articulaire aigu", "Immunologique"), ("Scarlatine", "Toxinique"), ("Glomérulonéphrite aiguë", "Immunologique rénale"), ("Choc toxique streptococcique", "Superantigène"))))
C(Carte("ang-phlegmon", "149-11", "complications", "Phlegmon péri-amygdalien", "multi", 1,
    "Signes d’un phlegmon péri-amygdalien ?",
    ["Trismus, voussure du pilier, luette déviée, voix étouffée"],
    ["Urgence ORL", "Ponction et antibiotiques"],
    "Ouverture de bouche limitée",
    "Phlegmon péri-amygdalien : odynophagie unilatérale intense, otalgie réflexe, trismus, voix étouffée (« patate chaude »), voussure du pilier antérieur et du voile, luette déviée. Ponction ou incision, antibiothérapie (amoxicilline-acide clavulanique), hospitalisation selon gravité. Autres complications : abcès rétropharyngé, adénophlegmon, cellulite cervicale, syndrome de Lemierre.",
    ORL, saisie=multiple("+Trismus", "+Voussure du pilier antérieur", "+Luette déviée", "+Voix étouffée", "Toux productive", "Rhinorrhée claire")))
C(Carte("ang-pm", "149-12", "signes", "Angines pseudomembraneuses", "sort", 2,
    "Range chaque signe : mononucléose ou diphtérie ?",
    ["Diphtérie : membranes adhérentes envahissant la luette"],
    ["Enduit grisâtre", "Vaccination"],
    "Fausses membranes",
    "Mononucléose (EBV) : fausses membranes blanchâtres non adhérentes respectant la luette, asthénie, polyadénopathie, splénomégalie. Diphtérie : fausses membranes grisâtres, adhérentes, extensives, envahissant la luette, saignant au décollement, chez un sujet non vacciné ou de retour de zone d’endémie.",
    PILLY, saisie=tri("Mononucléose", "Diphtérie", a=["Membranes non adhérentes", "Splénomégalie", "Polyadénopathie"],
                      b=["Membranes adhérentes saignant au décollement", "Extension à la luette", "Sujet non vacciné"])))
C(Carte("ang-ebv", "149-13", "prises-en-charge", "Prise en charge d’une mononucléose", "truefalse", 2,
    "Vrai ou faux sur la prise en charge d’une angine à EBV",
    ["Traitement symptomatique ; amoxicilline à éviter"],
    ["Éruption sous amoxicilline", "Sports de contact"],
    "Symptomatique",
    "Mononucléose : traitement symptomatique et repos ; l’amoxicilline provoque une éruption et n’est pas indiquée ; corticoïdes seulement en cas de complication (obstruction des voies aériennes, anémie hémolytique) ; éviter les sports de contact quelques semaines (rupture splénique).",
    PILLY, saisie=vrai_faux("V L’amoxicilline peut provoquer une éruption | L’amoxicilline ne donne pas d’éruption", "V Les sports de contact sont déconseillés quelques semaines | Les sports de contact sont autorisés d’emblée",
                            "F Un antiviral est indiqué | Un antiviral n’est pas indiqué", "V Les corticoïdes sont réservés aux complications | Les corticoïdes sont systématiques")))
C(Carte("ang-diphterie", "149-14", "maladies", "Diphtérie", "multi", 3,
    "Prise en charge d’une angine diphtérique suspectée ?",
    ["Sérothérapie, antibiotique, isolement, déclaration"],
    ["Corynebacterium diphtheriae", "Toxine : myocardite, paralysies"],
    "Urgence",
    "Diphtérie (Corynebacterium diphtheriae toxinogène) : angine pseudomembraneuse, adénopathies, risque de croup, de myocardite et de paralysies toxiniques. Urgence : sérothérapie antidiphtérique, antibiothérapie (amoxicilline ou macrolide), isolement, déclaration obligatoire, prophylaxie et vaccination des contacts.",
    SPF, saisie=multiple("+Sérothérapie antidiphtérique", "+Antibiothérapie", "+Isolement", "+Déclaration obligatoire", "Simple surveillance à domicile", "Amygdalectomie immédiate")))
C(Carte("ang-vesic", "149-15", "signes", "Angines vésiculeuses", "multi", 2,
    "Aspect d’une angine vésiculeuse ?",
    ["Vésicules puis érosions sur fond rouge"],
    ["Virales", "Herpangine, herpès"],
    "Coxsackie",
    "Angine vésiculeuse : petites vésicules sur fond érythémateux, rapidement remplacées par des érosions douloureuses, avec fièvre et dysphagie.",
    ORL, saisie=multiple("+Vésicules", "+Érosions douloureuses", "+Fièvre", "Fausses membranes adhérentes", "Ulcération unique indurée")))
C(Carte("ang-vesic-etio", "149-16", "germes", "Étiologies des angines vésiculeuses", "match", 2,
    "Associe chaque tableau au virus",
    ["Herpangine : Coxsackie A"],
    ["Toujours virales", "Pied-main-bouche"],
    "Virus",
    "Herpangine (Coxsackie A) : vésicules sur les piliers antérieurs et le voile, sans gingivite, chez l’enfant. Primo-infection herpétique (HSV-1) : gingivostomatite avec vésicules diffuses. Syndrome pied-main-bouche (entérovirus, Coxsackie A16) : vésicules buccales, palmaires et plantaires.",
    ORL, saisie=appariement(("Vésicules des piliers, sans gingivite", "Coxsackie A"), ("Gingivostomatite vésiculeuse", "Herpès simplex 1"), ("Vésicules des paumes et plantes", "Entérovirus du pied-main-bouche"))))
C(Carte("ang-vesic-evol", "149-17", "maladies", "Évolution des angines vésiculeuses", "single", 3,
    "Évolution habituelle d’une herpangine ?",
    ["Guérison spontanée en une semaine"],
    ["Coxsackie", "Risque de déshydratation chez le petit"],
    "Bénigne",
    "Les angines vésiculeuses guérissent spontanément en 7 à 10 jours ; le risque principal est la déshydratation du jeune enfant qui refuse de boire.",
    ORL, saisie=unique("+Guérison spontanée en 1 semaine", "Rhumatisme articulaire aigu", "Évolution chronique", "Phlegmon")))
C(Carte("ang-vesic-ttt", "149-18", "prises-en-charge", "Prise en charge d’une angine vésiculeuse", "multi", 3,
    "Prise en charge d’une angine vésiculeuse de l’enfant ?",
    ["Antalgiques, hydratation ; aciclovir si herpès sévère précoce"],
    ["Pas d’antibiotique", "Risque de déshydratation"],
    "Symptomatique",
    "Traitement symptomatique : antalgiques (paracétamol), hydratation, alimentation froide ; pas d’antibiotique. Aciclovir précoce en cas de primo-infection herpétique sévère ; hospitalisation si déshydratation.",
    ORL, saisie=multiple("+Paracétamol", "+Hydratation", "+Aciclovir si gingivostomatite herpétique sévère précoce", "Amoxicilline", "Corticoïdes")))
C(Carte("ang-ulc", "149-19", "signes", "Angines ulcéreuses et ulcéro-nécrotiques", "match", 3,
    "Associe chaque ulcération amygdalienne à sa cause",
    ["Unilatérale souple, haleine fétide : Vincent"],
    ["NFS systématique", "Sérologie syphilitique"],
    "Ulcération",
    "Angine de Vincent : ulcération unilatérale souple, haleine fétide, mauvais état dentaire. Chancre syphilitique : ulcération unilatérale indurée peu douloureuse. Hémopathie (leucémie aiguë, agranulocytose) : ulcérations nécrotiques bilatérales. Cancer de l’amygdale : ulcération indurée, saignante, chez un fumeur-buveur.",
    PILLY, saisie=appariement(("Ulcération souple, haleine fétide", "Angine de Vincent"), ("Ulcération indurée indolore", "Chancre syphilitique"),
                              ("Ulcérations nécrotiques bilatérales et fièvre", "Agranulocytose"), ("Ulcération indurée chez un fumeur de 60 ans", "Carcinome épidermoïde"))))
C(Carte("ang-ulc-etio", "149-20", "germes", "Agents de l’angine de Vincent", "single", 4,
    "Agents de l’angine de Vincent ?",
    ["Fusobactéries et spirochètes"],
    ["Association fuso-spirillaire", "Mauvaise hygiène bucco-dentaire"],
    "Fuso-spirillaire",
    "L’angine de Vincent est due à une association fuso-spirillaire (Fusobacterium et spirochètes anaérobies), favorisée par une mauvaise hygiène bucco-dentaire.",
    PILLY, saisie=unique("+Fusobactéries et spirochètes", "Streptocoque du groupe A", "Virus d’Epstein-Barr", "Treponema pallidum")))
C(Carte("ang-ulc-evol", "149-21", "complications", "Évolution des angines ulcéreuses", "truefalse", 4,
    "Vrai ou faux sur l’évolution des angines ulcéreuses",
    ["Vincent : bonne évolution sous antibiotique"],
    ["Persistance : biopsie", "Hémopathie : urgence"],
    "Évolution",
    "L’angine de Vincent guérit sous antibiotique et soins dentaires. Une ulcération persistante au-delà de 2 à 3 semaines impose une biopsie (cancer, syphilis) ; une ulcération nécrotique avec neutropénie est une urgence (agranulocytose, leucémie).",
    PILLY, saisie=vrai_faux("V Une ulcération persistante impose une biopsie | Une ulcération persistante se surveille sans biopsie", "V L’angine de Vincent guérit sous antibiotique | L’angine de Vincent résiste aux antibiotiques", "F Une agranulocytose se surveille sans urgence | Une agranulocytose est une urgence",
                            "V Les soins dentaires préviennent la récidive | Les soins dentaires sont sans effet sur la récidive")))
C(Carte("ang-lemierre", "149-22", "complications", "Syndrome de Lemierre", "multi", 3,
    "Éléments du syndrome de Lemierre ?",
    ["Thrombophlébite jugulaire septique, Fusobacterium, emboles pulmonaires"],
    ["Adolescent, adulte jeune", "TDM cervico-thoracique injectée"],
    "Thrombophlébite",
    "Syndrome de Lemierre : après une angine, thrombophlébite septique de la veine jugulaire interne à Fusobacterium necrophorum, avec fièvre persistante, douleur et tuméfaction cervicale latérale, emboles septiques pulmonaires. TDM cervico-thoracique injectée, hémocultures ; antibiothérapie prolongée (amoxicilline-acide clavulanique ou C3G et métronidazole).",
    PILLY, saisie=multiple("+Thrombose de la veine jugulaire interne", "+Fusobacterium necrophorum", "+Emboles septiques pulmonaires", "+Douleur cervicale latérale", "Streptocoque A en cause", "Thrombose de la veine porte")))
C(Carte("ang-ulc-ttt", "149-23", "prises-en-charge", "Prise en charge d’une angine ulcéreuse", "multi", 3,
    "Examens et traitement devant une angine ulcéro-nécrotique ?",
    ["NFS, sérologie syphilitique, antibiotique, biopsie si persistance"],
    ["Anaérobies", "Soins dentaires"],
    "Bilan",
    "Bilan systématique : NFS (hémopathie, agranulocytose), sérologie syphilitique ; prélèvement local. Angine de Vincent : amoxicilline ou métronidazole et soins dentaires. Biopsie si persistance ou terrain à risque de cancer.",
    PILLY, saisie=multiple("+NFS", "+Sérologie syphilitique", "+Amoxicilline ou métronidazole si Vincent", "+Biopsie si ulcération persistante", "Amygdalectomie en urgence", "Corticoïdes seuls")))

LOT.combos += [
    ("Angine commune", ["ang-clin", "ang-tdr", "ang-strat", "ang-ttt-sga", "ang-sympt"]),
    ("Formes particulières", ["ang-pm", "ang-ebv", "ang-vesic-etio", "ang-ulc", "ang-lemierre"]),
]

# --- variantes 2026-12 ---
C(Carte("ang-v-phlegmon", "149-11", "complications", "Phlegmon péri-amygdalien", "single", 6,
    "Angine depuis 4 jours, trismus, luette déviée, voix étouffée. Diagnostic ?",
    ["Phlegmon péri-amygdalien"],
    ["Pilier", "Collection", "Ouverture buccale"],
    "Suppuration",
    "Le phlegmon péri-amygdalien complique une angine : odynophagie unilatérale intense, fièvre, trismus, voix étouffée, voussure du pilier antérieur, luette œdématiée déviée du côté sain. Traitement : ponction ou incision drainage, antibiothérapie (amoxicilline-acide clavulanique), antalgiques. Les AINS favorisent les complications suppuratives.",
    ORL, saisie=unique("+Phlegmon péri-amygdalien", "Angine virale simple", "Mononucléose infectieuse", "Diphtérie")))
C(Carte("ang-v-ttt-sga", "149-07", "medicaments", "Traitement de l’angine à SGA", "truefalse", 5,
    "Angine à streptocoque A, TDR positif : vrai ou faux ?",
    ["Amoxicilline 6 jours"],
    ["Allergie", "Durée", "C2G"],
    "Antibiothérapie",
    "Angine à SGA (TDR positif) : amoxicilline 6 jours. Allergie à la pénicilline sans contre-indication aux céphalosporines : cefpodoxime 5 jours. Contre-indication aux bêtalactamines : macrolide (azithromycine 3 jours, clarithromycine 5 jours) après prélèvement si possible (résistances). Objectifs : prévenir le RAA et les complications suppuratives, réduire la contagiosité.",
    SPILF, saisie=vrai_faux("V Le cefpodoxime est possible en cas d’allergie sans contre-indication aux céphalosporines | Le cefpodoxime est interdit en cas d’allergie",
                            "V L’antibiotique prévient le rhumatisme articulaire aigu | L’antibiotique n’a pas d’effet sur le RAA",
                            "F L’amoxicilline se donne 10 jours | L’amoxicilline se donne 6 jours")))
C(Carte("ang-v-sympt", "149-09", "medicaments", "Mesures symptomatiques de l’angine", "truefalse", 5,
    "Traitement symptomatique d’une angine : vrai ou faux ?",
    ["Paracétamol, pas d’AINS ni corticoïdes"],
    ["Antalgique", "Complications", "Gorge"],
    "Confort",
    "Traitement symptomatique de l’angine : paracétamol en première intention, alimentation adaptée (froid, liquide). Les AINS (même à dose antalgique) et les corticoïdes ne sont pas recommandés (risque de complications suppuratives graves et de cellulite cervicale). Les collutoires ont une efficacité limitée.",
    SPILF, saisie=vrai_faux("V Le paracétamol est l’antalgique de choix | L’ibuprofène est l’antalgique de choix",
                            "V Les AINS exposent aux complications suppuratives | Les AINS protègent des complications",
                            "F Les corticoïdes sont recommandés | Les corticoïdes ne sont pas recommandés")))
C(Carte("ang-v-mcisaac", "149-04", "scores", "Score de Mac Isaac", "multi", 6,
    "Critères du score de Mac Isaac chez l’adulte ?",
    ["Fièvre, absence de toux, adénopathies, amygdales"],
    ["TDR", "Seuil", "Adulte"],
    "Probabilité de SGA",
    "Score de Mac Isaac (adulte) : fièvre > 38 °C, absence de toux, adénopathies cervicales sensibles, atteinte amygdalienne (augmentation de volume ou exsudat), âge 15-44 ans (+1) ou ≥ 45 ans (−1). Un score ≥ 2 justifie un TDR ; < 2 : pas de TDR ni d’antibiotique. Chez l’enfant de 3 ans et plus, TDR systématique devant une angine érythémateuse ou érythémato-pultacée.",
    SPILF, saisie=multiple("+Fièvre > 38 °C", "+Absence de toux", "+Adénopathies cervicales sensibles", "Rhinorrhée", "Conjonctivite", "Diarrhée")))
C(Carte("ang-v-pm", "149-12", "maladies", "Angine pseudomembraneuse", "truefalse", 6,
    "Angine pseudomembraneuse : vrai ou faux ?",
    ["Mononucléose surtout, penser à la diphtérie"],
    ["Splénomégalie", "Vaccination", "Luette"],
    "Fausses membranes",
    "Une angine pseudomembraneuse évoque d’abord une mononucléose infectieuse (adolescent, fausses membranes non adhérentes respectant la luette, polyadénopathie, splénomégalie, syndrome mononucléosique) ; ne pas donner d’amoxicilline (éruption). La diphtérie (non vacciné, voyage) donne des membranes adhérentes, extensives, envahissant la luette : urgence (sérothérapie, déclaration).",
    PILLY, saisie=vrai_faux("V L’amoxicilline peut déclencher une éruption dans la mononucléose | L’amoxicilline est le traitement de la mononucléose",
                            "V La diphtérie est à déclaration obligatoire | La diphtérie ne se déclare pas",
                            "F Les membranes de la mononucléose envahissent la luette | Les membranes envahissant la luette évoquent la diphtérie")))
C(Carte("ang-v-vesic", "149-15", "maladies", "Angines vésiculeuses", "match", 5,
    "Associe chaque angine vésiculeuse à sa cause.",
    ["Herpangine : coxsackie ; gingivostomatite : HSV"],
    ["Été", "Gencives", "Enfant"],
    "Virales",
    "Angines vésiculeuses virales : herpangine (coxsackie A, enfant, été, vésicules du voile du palais et des piliers), syndrome pieds-mains-bouche (entérovirus), gingivostomatite herpétique (primo-infection HSV-1 de l’enfant, gencives inflammatoires, vésicules et érosions buccales, aciclovir si forme sévère).",
    PILLY, saisie=appariement(("Herpangine", "Coxsackie A"), ("Gingivostomatite", "Herpès simplex"), ("Éruption palmoplantaire associée", "Syndrome pieds-mains-bouche"))))
C(Carte("ang-v-ulc", "149-19", "maladies", "Angines ulcéreuses et ulcéro-nécrotiques", "single", 6,
    "Ulcération amygdalienne unilatérale, indolore, indurée, adénopathie, rapport oral récent. Diagnostic ?",
    ["Chancre syphilitique"],
    ["Tréponème", "Induration", "Sérologie"],
    "IST",
    "Angines ulcéreuses unilatérales : angine de Vincent (ulcération souple, haleine fétide, mauvaise hygiène dentaire, association fusospirillaire), chancre syphilitique (ulcération indurée, indolore, adénopathie satellite). Angine ulcéro-nécrotique bilatérale : rechercher une hémopathie (agranulocytose, leucémie aiguë) par un hémogramme.",
    PILLY, saisie=unique("+Chancre syphilitique", "Angine de Vincent", "Phlegmon péri-amygdalien", "Herpangine")))
C(Carte("ang-w-phleg-pec", "149-11", "prises-en-charge", "Phlegmon péri-amygdalien", "single", 6,
    "Phlegmon péri-amygdalien : traitement associé à l’antibiothérapie ?",
    ["Drainage chirurgical"],
    ["Ponction", "ORL", "Collection"],
    "Évacuation",
    "Le phlegmon péri-amygdalien relève d’une prise en charge ORL : ponction ou incision-drainage de la collection, antibiothérapie (amoxicilline-acide clavulanique), antalgiques. Pas d’AINS.",
    SPILF, saisie=unique("+Drainage chirurgical", "AINS à forte dose", "Corticothérapie générale", "Amygdalectomie à froid immédiate sans antibiotique")))
C(Carte("ang-w-ttt-allergie", "149-07", "medicaments", "Traitement de l’angine streptococcique", "single", 6,
    "Angine à streptocoque A, allergie vraie aux bêtalactamines : antibiotique ?",
    ["Macrolide"],
    ["Azithromycine", "Clarithromycine", "Alternative"],
    "Contre-indication des bêtalactamines",
    "Angine à SGA : amoxicilline 6 jours. Allergie aux pénicillines sans contre-indication aux céphalosporines : céfuroxime-axétil ou cefpodoxime. Contre-indication aux bêtalactamines : macrolide (azithromycine 3 jours), après prélèvement selon les résistances.",
    SPILF, saisie=unique("+Macrolide", "Amoxicilline", "Ceftriaxone", "Amoxicilline-acide clavulanique 10 jours")))
C(Carte("ang-w-sympt-ains", "149-09", "medicaments", "Traitement symptomatique de l’angine", "single", 6,
    "Angine : médicament symptomatique à éviter ?",
    ["AINS"],
    ["Suppuration", "Ibuprofène", "Complication"],
    "Risque infectieux",
    "Traitement symptomatique de l’angine : paracétamol. Les AINS et corticoïdes ne sont pas recommandés (risque de complications suppuratives, notamment phlegmon).",
    SPILF, saisie=unique("+AINS", "Paracétamol", "Pastilles à sucer", "Boissons fraîches et alimentation semi-liquide")))
C(Carte("ang-w-clin-strep", "149-04", "signes", "Angine streptococcique", "single", 6,
    "Signe orientant vers une angine virale plutôt que streptococcique ?",
    ["Toux"],
    ["Rhinite", "Conjonctivite", "Score"],
    "Atteinte diffuse",
    "Toux, rhinorrhée, conjonctivite, enrouement orientent vers une origine virale. Le score de Mac Isaac compte l’absence de toux, la fièvre > 38 °C, les adénopathies cervicales sensibles et l’atteinte amygdalienne.",
    SPILF, saisie=unique("+Toux", "Fièvre à 39 °C", "Adénopathies cervicales sensibles", "Exsudat amygdalien avec hypertrophie des amygdales")))
C(Carte("ang-w-pm-diph", "149-12", "signes", "Angine pseudomembraneuse", "single", 6,
    "Fausses membranes adhérentes envahissant la luette, non vacciné : diagnostic ?",
    ["Diphtérie"],
    ["Corynebacterium", "Toxine", "Voyage"],
    "Déclaration obligatoire",
    "Des fausses membranes grisâtres, adhérentes, extensives à la luette, chez un sujet non ou mal vacciné, font évoquer la diphtérie : prélèvement, isolement, sérothérapie, déclaration obligatoire.",
    SPF, saisie=unique("+Diphtérie", "Mononucléose infectieuse", "Herpangine", "Angine de Vincent ulcéro-nécrotique")))
C(Carte("ang-w-vesic-hsv", "149-15", "signes", "Angine vésiculeuse", "single", 6,
    "Enfant, gingivostomatite fébrile douloureuse avec vésicules sur les lèvres et la langue ?",
    ["Primo-infection herpétique"],
    ["HSV-1", "Dysphagie", "Aciclovir"],
    "Première rencontre virale",
    "La gingivostomatite herpétique (primo-infection HSV-1) associe fièvre, vésicules puis érosions gingivales, linguales et labiales, dysphagie douloureuse. L’herpangine (coxsackie A) touche le pharynx postérieur.",
    PILLY, saisie=unique("+Primo-infection herpétique", "Herpangine", "Zona", "Syndrome pieds-mains-bouche à entérovirus")))
C(Carte("ang-w-ulc-vincent", "149-19", "signes", "Angine ulcéro-nécrotique", "single", 6,
    "Ulcération amygdalienne unilatérale souple, haleine fétide, mauvaise hygiène dentaire ?",
    ["Angine de Vincent"],
    ["Anaérobies", "Halitose", "Dents"],
    "Association fusospirillaire",
    "Angine de Vincent : ulcération unilatérale, souple au toucher, recouverte d’un enduit grisâtre, haleine fétide, mauvais état dentaire. Une ulcération indurée indolore évoque un chancre syphilitique.",
    PILLY, saisie=unique("+Angine de Vincent", "Chancre syphilitique", "Diphtérie", "Herpangine à coxsackie A de l’enfant")))
C(Carte("ang-w-tdr-age", "149-06", "methodologie", "Test de diagnostic rapide", "single", 6,
    "Enfant de {18-30} mois avec angine érythémato-pultacée : TDR ?",
    ["Pas de TDR"],
    ["Âge", "Virale", "Rhumatisme"],
    "Rareté du streptocoque",
    "Avant 3 ans, les angines sont surtout virales et le rhumatisme articulaire aigu exceptionnel : pas de TDR ni d’antibiotique. TDR à partir de 3 ans, et chez l’adulte si score de Mac Isaac ≥ 2.",
    SPILF, saisie=unique("+Pas de TDR", "TDR puis amoxicilline", "Culture de gorge", "Antibiotique probabiliste sans test pendant 6 jours")))
C(Carte("ang-w-etio-sga", "149-05", "germes", "Étiologies des angines", "single", 6,
    "Part des angines dues au streptocoque A chez l’adulte ?",
    ["Environ 15 %"],
    ["Bactérie", "Âge", "Virus"],
    "Minorité",
    "Le streptocoque bêta-hémolytique du groupe A cause 25 à 40 % des angines de l’enfant (pic 5-15 ans) et environ 10 à 25 % chez l’adulte ; les autres sont virales.",
    SPILF, saisie=unique("+Environ 15 %", "Environ 80 %", "Moins de 1 %", "Plus de la moitié des angines de l’adulte")))
C(Carte("ang-w-vesic-cox", "149-16", "germes", "Étiologies des angines vésiculeuses", "single", 6,
    "Petites vésicules du voile et des piliers, enfant en été : virus ?",
    ["Coxsackie A"],
    ["Entérovirus", "Herpangine", "Saison"],
    "Été",
    "L’herpangine, due au coxsackie A (entérovirus), donne des vésicules du voile, de la luette et des piliers chez l’enfant, en été. La primo-infection HSV-1 atteint plutôt gencives et lèvres.",
    PILLY, saisie=unique("+Coxsackie A", "HSV-2", "Virus d’Epstein-Barr", "Virus varicelle-zona en réactivation")))
C(Carte("ang-w-ulc-etio", "149-20", "germes", "Étiologies des angines ulcéreuses", "single", 6,
    "Angine ulcéro-nécrotique bilatérale, fièvre, neutropénie : cause à rechercher ?",
    ["Hémopathie"],
    ["NFS", "Frottis", "Blastes"],
    "Agranulocytose",
    "Une angine ulcéro-nécrotique, surtout bilatérale et sévère, impose une NFS : agranulocytose (médicamenteuse) ou hémopathie (leucémie aiguë). Autres causes : Vincent, syphilis, cancer de l’amygdale.",
    PILLY, saisie=unique("+Hémopathie", "Herpangine", "Allergie alimentaire", "Reflux gastro-œsophagien de l’adulte")))
C(Carte("ang-w-def", "149-01", "maladies", "Définition de l’angine", "single", 6,
    "Angine : tissus atteints ?",
    ["Amygdales et pharynx"],
    ["Oropharynx", "Inflammation", "Infection"],
    "Localisation",
    "L’angine est une inflammation d’origine infectieuse des amygdales, voire de l’ensemble du pharynx (pharyngite). La rhinopharyngite touche le cavum.",
    ORL, saisie=unique("+Amygdales et pharynx", "Larynx", "Sinus maxillaires", "Cavum et fosses nasales chez l’enfant")))
C(Carte("ang-w-photo-pult", "149-03", "signes", "Aspect des angines", "single", 6,
    "Amygdales rouges recouvertes d’un enduit blanchâtre détachable : type ?",
    ["Érythémato-pultacée"],
    ["Exsudat", "Pultacé", "Décollable"],
    "Aspect blanchâtre",
    "Angine érythémateuse : amygdales rouges et augmentées de volume. Érythémato-pultacée : enduit blanchâtre détachable. Pseudomembraneuse : fausses membranes adhérentes. Vésiculeuse, ulcéreuse : autres aspects.",
    ORL, saisie=unique("+Érythémato-pultacée", "Pseudomembraneuse", "Vésiculeuse", "Ulcéro-nécrotique unilatérale de Vincent")))
C(Carte("ang-w-strat-adulte", "149-08", "prises-en-charge", "Stratégie devant une angine", "single", 6,
    "Adulte, angine avec score de Mac Isaac à 1 : conduite ?",
    ["Traitement symptomatique"],
    ["Seuil", "Score", "Viral"],
    "Probabilité faible",
    "Chez l’adulte, score de Mac Isaac < 2 : pas de TDR, pas d’antibiotique, traitement symptomatique. Score ≥ 2 : TDR, antibiotique si positif.",
    SPILF, saisie=unique("+Traitement symptomatique", "TDR", "Amoxicilline 6 jours", "Prélèvement de gorge avec culture et antibiogramme")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("ang-z-ains", "149-11", "complications", "Complications suppuratives", "truefalse", 5,
    "Angine et complications suppuratives : vrai ou faux ?",
    ["AINS déconseillés, luette déviée"],
    ["Phlegmon", "Pilier", "Otalgie"],
    "Phlegmon",
    "Les AINS favorisent les complications suppuratives. Phlegmon péri-amygdalien : odynophagie unilatérale intense, otalgie réflexe, trismus, voussure du pilier, luette œdématiée déviée du côté sain.",
    ORL, saisie=vrai_faux("V Les AINS favorisent les complications suppuratives | Les AINS préviennent les complications suppuratives",
                          "V La luette est déviée du côté sain | La luette est déviée du côté du phlegmon",
                          "V Une otalgie réflexe est possible | Une otalgie oriente vers une otite associée")))
C(Carte("ang-z-atb", "149-11", "medicaments", "Phlegmon péri-amygdalien", "single", 5,
    "Phlegmon péri-amygdalien : antibiothérapie associée au drainage ?",
    ["Amoxicilline-acide clavulanique"],
    ["Anaérobies", "Streptocoque", "Collection"],
    "Antibiothérapie",
    "Phlegmon péri-amygdalien : incision-drainage (ou ponction) de la collection et antibiothérapie par amoxicilline-acide clavulanique, actif sur le streptocoque et les anaérobies.",
    SPILF, saisie=unique("+Amoxicilline-acide clavulanique", "Azithromycine orale pendant 3 jours", "Cotrimoxazole oral pendant 5 jours", "Fluconazole oral pendant 7 jours")))
C(Carte("ang-z-sympt", "149-11", "complications", "Phlegmon péri-amygdalien", "single", 5,
    "Angine depuis 5 jours, odynophagie unilatérale intense, otalgie réflexe : complication à rechercher ?",
    ["Phlegmon péri-amygdalien"],
    ["Trismus", "Pilier", "Voussure"],
    "Suppuration",
    "Une odynophagie unilatérale intense avec otalgie réflexe, trismus et voussure du pilier antérieur au cours d’une angine signe un phlegmon péri-amygdalien.",
    ORL, saisie=unique("+Phlegmon péri-amygdalien", "Adénophlegmon cervical de l’enfant", "Abcès rétropharyngé du nourrisson", "Mononucléose infectieuse")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("ang-s-cli1", "149-04", "signes", "Mac Isaac", "single", 5,
    "Angine de l’adulte : score de Mac Isaac justifiant un TDR ?",
    ["≥ 2"],
    ["Critères", "Âge", "Streptocoque"],
    "Seuil",
    "Chez l’adulte, un score de Mac Isaac ≥ 2 justifie un TDR ; chez l’enfant de 3 ans et plus, TDR devant une angine érythémateuse ou érythémato-pultacée ; toux, rhinite, conjonctivite, enrouement orientent vers une origine virale.",
    SPILF, saisie=unique("+≥ 2", "≥ 4", "≥ 5", "≥ 6")))
C(Carte("ang-s-cli2", "149-04", "signes", "Angine de l’enfant", "single", 5,
    "Enfant de {4-12} ans, angine érythémato-pultacée : conduite diagnostique ?",
    ["TDR streptococcique"],
    ["Prélèvement", "Pharynx", "Antibiotique"],
    "Démarche",
    "Chez l’enfant à partir de 3 ans, TDR devant toute angine érythémateuse ou érythémato-pultacée ; antibiotique seulement si TDR positif.",
    SPILF, saisie=unique("+TDR streptococcique", "Amoxicilline d’emblée", "Abstention sans examen", "Sérologie EBV")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("ang-j-et1", "149-05", "germes", "Angine de l’enfant", "single", 4,
    "Part des angines à streptocoque A chez l’enfant ?",
    ["25 à 40 %"],
    ["Pédiatrie", "SGA", "Proportion"],
    "Épidémiologie",
    "Les angines érythémateuses et érythémato-pultacées sont surtout virales ; le streptocoque bêta-hémolytique du groupe A cause 25 à 40 % des angines de l’enfant (pic 5-15 ans) et environ 10 à 25 % chez l’adulte ; le TDR guide l’antibiothérapie.",
    SPILF, saisie=unique("+25 à 40 %", "Moins de 1 %", "80 à 90 %", "100 %")))
C(Carte("ang-j-sy1", "149-09", "medicaments", "Angine : corticoïdes", "single", 4,
    "Angine : place des corticoïdes ?",
    ["Pas d’indication"],
    ["Symptomatique", "Anti-inflammatoire", "Recommandation"],
    "Traitement",
    "Traitement symptomatique de l’angine : paracétamol ; pas d’AINS à dose anti-inflammatoire ni de corticoïdes (risque de complications suppurées).",
    SPILF, saisie=unique("+Pas d’indication", "En première intention", "Indiqués chez l’enfant", "Associés aux AINS")))
C(Carte("ang-j-ulc1", "149-20", "germes", "Angine de Vincent : terrain", "single", 5,
    "Angine de Vincent : facteur favorisant ?",
    ["Mauvaise hygiène bucco-dentaire"],
    ["Dents", "Fuso-spirillaire", "Haleine"],
    "Terrain",
    "L’angine de Vincent (ulcéreuse unilatérale, haleine fétide) est due à une association fuso-spirillaire favorisée par une mauvaise hygiène bucco-dentaire ; une angine ulcéro-nécrotique bilatérale fait rechercher une hémopathie (NFS) ; ulcération unilatérale indurée : chancre syphilitique.",
    ORL, saisie=unique("+Mauvaise hygiène bucco-dentaire", "Vaccination récente", "Asthme", "Tabagisme passif dans l’enfance précoce")))
C(Carte("ang-j-ulc2", "149-20", "germes", "Chancre syphilitique", "single", 6,
    "Ulcération amygdalienne unilatérale indolore et indurée : diagnostic à évoquer ?",
    ["Chancre syphilitique"],
    ["Sérologie", "Tréponème", "IST"],
    "Diagnostic",
    "Une ulcération amygdalienne unilatérale, indolore, à base indurée, avec adénopathie, évoque un chancre syphilitique : sérologie.",
    PILLY, saisie=unique("+Chancre syphilitique", "Angine de Vincent", "Herpangine", "Mononucléose infectieuse")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("ang-g-ves1", "149-16", "germes", "Gingivostomatite herpétique", "single", 5,
    "Jeune enfant, fièvre, vésicules des gencives et des lèvres : virus ?",
    ["HSV-1"],
    ["Primo-infection", "Gencives"],
    "Étiologie",
    "Angines vésiculeuses : herpangine (Coxsackie A, vésicules du voile et des piliers, enfant en été), syndrome pieds-mains-bouche, primo-infection HSV-1 (gingivostomatite : gencives et lèvres plutôt que l’oropharynx), zona du pharynx.",
    PILLY, saisie=unique("+HSV-1", "Coxsackie A", "VZV", "EBV")))
C(Carte("ang-g-ulc1", "149-19", "signes", "Angine de Vincent : aspect", "truefalse", 5,
    "Angine de Vincent : vrai ou faux ?",
    ["Ulcération souple, enduit grisâtre"],
    ["Fusospirochétose", "Hygiène"],
    "Clinique",
    "Angine ulcéro-nécrotique de Vincent : adulte jeune, mauvais état dentaire, ulcération amygdalienne unilatérale souple recouverte d’un enduit grisâtre, haleine fétide ; association fusospirillaire ; à distinguer du chancre syphilitique (induré) et d’une hémopathie (NFS).",
    PILLY, saisie=vrai_faux("V Un mauvais état dentaire la favorise | Un bon état dentaire la favorise",
                          "V L’haleine est fétide | L’haleine est normale",
                          "F L’ulcération est indurée | L’ulcération est souple")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("ang-e-herp1", "149-15", "signes", "Herpangine : localisation", "single", 5,
    "Herpangine à coxsackie : siège des vésicules ?",
    ["Voile du palais"],
    ["Postérieur", "Enfant", "Été"],
    "Siège",
    "Herpangine (coxsackie A) : vésicules du voile du palais et des piliers, touchant le pharynx postérieur, sans gingivite ; gingivostomatite herpétique : gencives inflammatoires et saignantes, vésicules antérieures.",
    PILLY, saisie=unique("+Voile du palais", "Gencives", "Lèvres", "Face dorsale de la langue")))
C(Carte("ang-e-hsv1", "149-15", "signes", "Gingivostomatite : gencives", "single", 5,
    "Primo-infection herpétique buccale : aspect des gencives ?",
    ["Inflammatoires et saignantes"],
    ["Enfant", "Douleur", "Dysphagie"],
    "Aspect",
    "Gingivostomatite herpétique : fièvre, gencives inflammatoires et saignantes, vésicules puis érosions antérieures (lèvres, langue), dysphagie douloureuse.",
    PILLY, saisie=unique("+Inflammatoires et saignantes", "Pâles", "Hypertrophiées", "Ulcérées en bloc")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("ang-d-ex1", "149-06", "biologie", "Culture après TDR négatif", "single", 4,
    "Angine de l’adulte, TDR négatif, sans facteur de risque de RAA : culture ?",
    ["Non"],
    ["Prélèvement", "Contrôle"],
    "Indication",
    "Angine : les angines sont surtout virales ; streptocoque rare chez l’adulte. TDR si score de McIsaac ≥ 2 chez l’adulte, dès 3 ans chez l’enfant ; TDR négatif : pas de culture sauf facteur de risque de RAA ; le rhumatisme articulaire aigu est exceptionnel en France. Pas de culture de contrôle après traitement.",
    SPILF, saisie=unique("+Non", "Oui, sur écouvillonnage pharyngé", "Oui, avec antibiogramme", "Non, sauf si exsudat blanchâtre")))
C(Carte("ang-d-ex2", "149-06", "biologie", "Contrôle après angine", "single", 5,
    "Angine à streptocoque traitée et guérie : examen de contrôle ?",
    ["Aucun"],
    ["Culture", "Guérison"],
    "Suivi",
    "Pas de culture de contrôle ni d’ASLO après une angine guérie.",
    SPILF, saisie=unique("+Aucun", "Culture de gorge à J10", "Dosage des ASLO", "ECG de contrôle")))
C(Carte("ang-d-trt1", "149-07", "prises-en-charge", "Amoxicilline dans l’angine", "single", 4,
    "Angine à streptocoque de l’adulte : posologie d’amoxicilline ?",
    ["1 g deux fois par jour, 6 jours"],
    ["Bêtalactamine", "Durée"],
    "Schéma",
    "Angine streptococcique : amoxicilline 6 jours : adulte 1 g deux fois par jour, enfant 50 mg/kg/j en deux prises ; allergie : céfuroxime ou macrolide (clarithromycine 5 jours) après prélèvement si possible. L’antibiothérapie prévient les complications suppuratives et le RAA, raccourcit les symptômes.",
    SPILF, saisie=unique("+1 g deux fois par jour, 6 jours", "500 mg une fois par jour, 3 jours", "3 g par jour, 14 jours", "2 g en dose unique")))
C(Carte("ang-d-trt2", "149-07", "prises-en-charge", "Angine et allergie", "single", 5,
    "Angine streptococcique, allergie vraie aux bêtalactamines : traitement ?",
    ["Clarithromycine 5 jours"],
    ["Macrolide", "Prélèvement"],
    "Alternative",
    "Allergie aux pénicillines sans contre-indication aux céphalosporines : céfuroxime ; contre-indication aux bêtalactamines : macrolide (clarithromycine 5 jours) après prélèvement si possible, car des résistances existent.",
    SPILF, saisie=unique("+Clarithromycine 5 jours", "Amoxicilline-acide clavulanique 6 jours", "Ceftriaxone IM dose unique", "Céfixime 10 jours")))
C(Carte("ang-d-def1", "149-01", "maladies", "Angine : définition", "single", 4,
    "Angine : symptôme principal ?",
    ["Odynophagie fébrile"],
    ["Amygdales", "Oropharynx"],
    "Plainte",
    "L’angine est une inflammation des amygdales, voire de l’ensemble de l’oropharynx ; elle se manifeste par une odynophagie fébrile. La rhinopharyngite touche le cavum.",
    SPILF, saisie=unique("+Odynophagie fébrile", "Rhinorrhée purulente", "Toux sèche nocturne", "Otalgie isolée")))
C(Carte("ang-d-def2", "149-01", "maladies", "Angine ou rhinopharyngite", "single", 5,
    "Rhinopharyngite : structure atteinte ?",
    ["Cavum"],
    ["Nasopharynx", "Rhinorrhée"],
    "Étage",
    "La rhinopharyngite touche le cavum (nasopharynx) ; l’angine, les amygdales et l’oropharynx.",
    SPILF, saisie=unique("+Cavum", "Amygdales palatines", "Larynx sus-glottique", "Sinus maxillaires")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("ang-b-str1", "149-08", "prises-en-charge", "Angine à TDR négatif", "single", 4,
    "Angine, Mac Isaac ≥ 2, TDR négatif : traitement ?",
    ["Symptomatique"],
    ["Virale", "Sans antibiotique"],
    "Conduite",
    "Adulte : TDR si score de Mac Isaac ≥ 2 ; < 2, pas de TDR ni d’antibiotique. TDR négatif : traitement symptomatique (sauf facteur de risque de RAA) ; positif : amoxicilline 6 jours. Les anciennes règles (antibiotique de principe) sont abandonnées.",
    SPILF, saisie=unique("+Symptomatique", "Amoxicilline 6 jours", "Culture puis amoxicilline", "Céphalosporine 5 jours")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("ang-n-dip1", "149-14", "maladies", "Angine diphtérique", "multiple", 5,
    "Angine diphtérique : signes évocateurs ?",
    ["Fausses membranes adhérentes", "Extension à la luette", "Adénopathies", "Jetage nasal"],
    ["Toxine", "Non vacciné"],
    "Signes",
    "Diphtérie (Corynebacterium diphtheriae toxinogène) : angine pseudomembraneuse à fausses membranes grisâtres adhérentes, extensives (luette), cohérentes ; adénopathies, jetage ; risque de croup, myocardite et paralysies toxiniques. Sérothérapie, antibiotique, isolement, vaccination des contacts.",
    PILLY, saisie=multiple("+Fausses membranes adhérentes", "+Extension à la luette", "+Adénopathies", "+Jetage nasal", "Vésicules sur le voile", "Exanthème scarlatiniforme")))
C(Carte("ang-n-dip2", "149-14", "complications", "Complications de la diphtérie", "multiple", 5,
    "Diphtérie : complications toxiniques ?",
    ["Myocardite", "Paralysies"],
    ["Toxine", "Voile"],
    "Toxinique",
    "Complications de la diphtérie : croup (laryngite obstructive), myocardite, paralysies toxiniques (voile du palais, oculomotrices, membres).",
    PILLY, saisie=multiple("+Myocardite", "+Paralysies", "Glomérulonéphrite aiguë", "Rhumatisme articulaire", "Purpura fulminans")))
C(Carte("ang-n-dip3", "149-14", "germes", "Agent de la diphtérie", "single", 5,
    "Agent de l’angine pseudomembraneuse diphtérique ?",
    ["Corynebacterium diphtheriae"],
    ["Toxinogène", "Bacille"],
    "Germe",
    "La diphtérie est due à Corynebacterium diphtheriae toxinogène (bacille à Gram positif) ; déclaration obligatoire ; vaccination des contacts.",
    PILLY, saisie=unique("+Corynebacterium diphtheriae", "Streptocoque bêta-hémolytique du groupe A", "Virus d’Epstein-Barr", "Fusobacterium necrophorum")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("ang-m-lem2", "149-22", "imagerie", "Lemierre : imagerie", "single", 5,
    "Suspicion de Lemierre : examen ?",
    ["TDM cervico-thoracique injectée"],
    ["Jugulaire", "Emboles"],
    "Examen",
    "Le diagnostic repose sur la TDM cervico-thoracique injectée (thrombose jugulaire, emboles pulmonaires) et les hémocultures.",
    PILLY, saisie=unique("+TDM cervico-thoracique injectée", "Radiographie du cavum", "Panoramique dentaire", "Test de diagnostic rapide")))
C(Carte("ang-m-asp1", "149-03", "signes", "Aspect d’une angine", "single", 4,
    "Angine érythémato-pultacée : l’aspect distingue-t-il virus et streptocoque ?",
    ["Non"],
    ["TDR", "Amygdales"],
    "Valeur",
    "Les aspects érythémateux (amygdales rouges augmentées de volume) et érythémato-pultacés (enduit blanchâtre) ne permettent pas de distinguer virus et streptocoque : test de diagnostic rapide (TDR) selon le score de Mac Isaac chez l’adulte. Angines pseudomembraneuses et ulcéreuses : autres orientations.",
    SPILF, saisie=unique("+Non", "Oui, pultacée = virale", "Oui, pultacée = bactérienne", "Non, sauf chez l’enfant")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("ang-r-ulc1", "149-23", "biologie", "Angine ulcéro-nécrotique : bilan", "multiple", 5,
    "Angine ulcéro-nécrotique : bilan ?",
    ["NFS", "Prélèvement local", "Sérologie syphilis", "MNI-test"],
    ["Vincent", "Agranulocytose"],
    "Bilan",
    "Bilan systématique : NFS (hémopathie, agranulocytose), MNI-test, sérologie syphilitique, prélèvement local (angine de Vincent : association fusospirillaire, soins dentaires) ; biopsie si terrain à risque de cancer ou ulcération persistante.",
    PILLY, saisie=multiple("+NFS", "+Prélèvement local", "+Sérologie syphilis", "+MNI-test", "Scanner cérébral", "Échographie cardiaque")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("ang-o-ebv1", "149-13", "complications", "Mononucléose : complications", "multiple", 4,
    "Mononucléose infectieuse : complications ?",
    ["Obstruction des voies aériennes", "Anémie hémolytique", "Rupture splénique", "Thrombopénie"],
    ["EBV", "Splénomégalie"],
    "Complications",
    "Complications de la mononucléose : obstruction des voies aériennes (hypertrophie amygdalienne : corticoïdes), anémie hémolytique auto-immune, thrombopénie, rupture splénique (éviter les sports de contact quelques semaines), atteintes neurologiques, hépatite.",
    PILLY, saisie=multiple("+Obstruction des voies aériennes", "+Anémie hémolytique", "+Rupture splénique", "+Thrombopénie", "Rhumatisme articulaire aigu", "Glomérulonéphrite post-streptococcique")))
C(Carte("ang-o-ebv2", "149-13", "prises-en-charge", "Angine pseudo-membraneuse à EBV : traitement", "unique", 3,
    "Angine de mononucléose avec dyspnée obstructive : traitement ?",
    ["Corticothérapie"],
    ["Amygdales", "EBV"],
    "Traitement",
    "Mononucléose : traitement symptomatique ; corticoïdes si obstruction des voies aériennes, anémie hémolytique ou thrombopénie sévère. Amoxicilline à éviter (éruption) ; pas d’antiviral.",
    SPILF, saisie=unique("+Corticothérapie", "Amoxicilline", "Aciclovir", "Amygdalectomie urgente")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("ang-i-ves1", "149-17", "complications", "Angine vésiculeuse : risque", "unique", 4,
    "Herpangine du jeune enfant : risque principal ?",
    ["Déshydratation"],
    ["Coxsackie", "Refus de boire"],
    "Vésiculeuse",
    "Les angines vésiculeuses (herpangine à entérovirus, primo-infection herpétique) guérissent spontanément en 7 à 10 jours ; le risque principal est la déshydratation du jeune enfant qui refuse de boire.",
    PILLY, saisie=unique("+Déshydratation", "Rhumatisme articulaire aigu", "Phlegmon péri-amygdalien", "Glomérulonéphrite")))
C(Carte("ang-i-ves2", "149-17", "prises-en-charge", "Angine vésiculeuse : évolution", "vrai_faux", 4,
    "Angines vésiculeuses : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Entérovirus", "Herpès"],
    "Évolution",
    "Guérison spontanée en 7 à 10 jours ; pas d’antibiotique ; antalgiques et hydratation ; surveiller la déshydratation chez le jeune enfant.",
    PILLY, saisie=vrai_faux("V Guérison spontanée en 7 à 10 jours | Guérison spontanée en 1 à 2 jours", "F Antibiothérapie recommandée | Antibiothérapie non indiquée", "V Hydratation à surveiller | Hydratation sans enjeu")))
C(Carte("ang-i-ves3", "149-17", "germes", "Angine vésiculeuse : agents", "multiple", 3,
    "Angine vésiculeuse : agents ?",
    ["Coxsackie A", "HSV-1", "Entérovirus 71"],
    ["Vésicules", "Enfant"],
    "Virus",
    "Herpangine (entérovirus, Coxsackie A), syndrome pieds-mains-bouche (Coxsackie A16, entérovirus 71), gingivostomatite herpétique (primo-infection HSV-1).",
    PILLY, saisie=multiple("+Coxsackie A", "+HSV-1", "+Entérovirus 71", "Streptocoque A", "Fusobacterium")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("ang-a-cpl1", "149-10", "complications", "Complications générales de l’angine", "multiple", 3,
    "Angine streptococcique : complications générales ?",
    ["Rhumatisme articulaire aigu", "Glomérulonéphrite aiguë", "Chorée de Sydenham"],
    ["Post-streptococcique", "Antibiotique"],
    "Complications",
    "Complications non suppuratives post-streptococciques : rhumatisme articulaire aigu (avec cardite, chorée de Sydenham), glomérulonéphrite aiguë, érythème noueux. L’antibiothérapie prévient le RAA.",
    PILLY, saisie=multiple("+Rhumatisme articulaire aigu", "+Glomérulonéphrite aiguë", "+Chorée de Sydenham", "Thyroïdite de Hashimoto", "Hépatite fulminante")))
C(Carte("ang-a-cpl2", "149-10", "complications", "Prévention du RAA", "truefalse", 3,
    "Complications post-streptococciques : vrai ou faux ?",
    ["Évaluer"],
    ["Antibiotique", "Rein"],
    "Prévention",
    "L’antibiothérapie de l’angine à streptocoque du groupe A prévient le rhumatisme articulaire aigu ; son effet sur la glomérulonéphrite est incertain.",
    PILLY, saisie=vrai_faux("V Antibiotique préventif du RAA | Antibiotique sans effet sur le RAA", "V Chorée de Sydenham post-streptococcique | Chorée de Sydenham post-virale", "V Glomérulonéphrite possible | Néphropathie exclue")))
C(Carte("ang-a-ulc1", "149-21", "etiologies", "Angines ulcéreuses", "multiple", 3,
    "Angine ulcéreuse ou ulcéro-nécrotique : causes à évoquer ?",
    ["Syphilis", "Leucémie aiguë", "Angine de Vincent"],
    ["NFS", "Unilatérale"],
    "Étiologies",
    "Angine ulcéreuse ou ulcéro-nécrotique : angine de Vincent (anaérobies), chancre syphilitique, hémopathie (leucémie aiguë, agranulocytose), cancer de l’amygdale chez l’adulte fumeur. NFS et sérologie syphilitique sont indispensables.",
    PILLY, saisie=multiple("+Syphilis", "+Leucémie aiguë", "+Angine de Vincent", "Rhinopharyngite virale", "Allergie saisonnière")))
C(Carte("ang-a-epi1", "149-02", "germes", "Angines : part du streptocoque", "unique", 2,
    "Angine de l’enfant : part du streptocoque du groupe A ?",
    ["25 à 40 %"],
    ["TDR", "Virus"],
    "Épidémiologie",
    "Le streptocoque du groupe A représente 25 à 40 % des angines de l’enfant (pic 5-15 ans) et 10 à 25 % chez l’adulte ; les autres sont virales.",
    SPILF, saisie=unique("+25 à 40 %", "Plus de 90 %", "Moins de 2 %", "60 à 80 %")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("ang-p-ery1", "149-05", "germes", "Angine érythémato-pultacée", "truefalse", 3,
    "Angines érythémato-pultacées : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Gorge", "Antibiotique"],
    "Épidémiologie",
    "Les angines érythémateuses et érythémato-pultacées sont surtout virales ; le streptocoque A, seule cible de l’antibiothérapie, représente 25 à 40 % chez l’enfant et environ 10 à 25 % chez l’adulte ; le TDR guide l’antibiothérapie.",
    SPILF, saisie=vrai_faux("V Surtout virales | Surtout bactériennes", "V Streptocoque A ≈ 10 à 25 % chez l’adulte | Streptocoque A ≈ 80 % chez l’adulte", "V TDR pour décider l’antibiotique | Antibiotique sans TDR")))
C(Carte("ang-p-ulc1", "149-20", "maladies", "Angine ulcéreuse unilatérale", "match", 4,
    "Angine ulcéreuse et cause : appariez.",
    ["Appariement"],
    ["Gorge", "Ulcération"],
    "Étiologie",
    "Ulcération unilatérale souple, haleine fétide, mauvaise hygiène dentaire : angine de Vincent (association fuso-spirillaire). Ulcération unilatérale indurée chez un fumeur : cancer de l’amygdale. Ulcérations nécrotiques avec pâleur et purpura : leucémie aiguë. Chancre indolore avec adénopathie : syphilis primaire.",
    PILLY, saisie=appariement(("Haleine fétide, ulcère souple", "Angine de Vincent"), ("Ulcère induré chez un fumeur", "Cancer de l’amygdale"), ("Nécrose avec purpura", "Leucémie aiguë"))))

# --- couverture 2026-12 (vague 24) ---
C(Carte("ang-n2-phl1", "149-11", "complications", "Phlegmon péri-amygdalien", "multiple", 3,
    "Signes évocateurs d’un phlegmon péri-amygdalien ?",
    ["Trismus", "Voix de « patate chaude »", "Odynophagie unilatérale intense", "Voussure du pilier"],
    ["Angine", "Collection"],
    "Suppuration",
    "Phlegmon péri-amygdalien : odynophagie unilatérale intense avec otalgie réflexe, trismus, voix de « patate chaude », refoulement de la luette, voussure du voile. Traitement : ponction ou incision-drainage, antibiotique, hospitalisation selon gravité.",
    ORL, saisie=multiple("+Trismus", "+Voix de « patate chaude »", "+Odynophagie unilatérale intense", "+Voussure du pilier", "Exanthème scarlatiniforme", "Rhinorrhée claire")))
C(Carte("ang-n2-vir1", "149-04", "signes", "Angine virale ou bactérienne", "truefalse", 2,
    "Angine érythémateuse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Gorge", "Tests"],
    "Orientation",
    "Toux, rhinorrhée, conjonctivite, enrouement orientent vers un virus. Le TDR est recommandé devant toute angine érythémateuse ou érythémato-pultacée à partir de 3 ans (score de McIsaac ≥ 2 chez l’adulte) ; antibiotique seulement si TDR positif.",
    SPILF, saisie=vrai_faux("V Enrouement : en faveur d’un virus | Enrouement : en faveur du streptocoque", "V TDR à partir de 3 ans | TDR dès 6 mois", "V Antibiotique si TDR positif | Antibiotique si fièvre > 39 °C")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("ang-q2-ves1", "149-16", "germes", "Angines vésiculeuses", "match", 3,
    "Angine vésiculeuse et cause : appariez.",
    ["Appariement"],
    ["Gorge", "Vésicules"],
    "Causes",
    "Herpangine (coxsackie A) : vésicules du voile et des piliers. Syndrome pieds-mains-bouche (entérovirus) : vésicules buccales + éruption des extrémités. Primo-infection HSV-1 : gingivostomatite (gencives, lèvres plutôt que l’oropharynx). Zona du pharynx : vésicules unilatérales.",
    PILLY, saisie=appariement(("Herpangine", "Coxsackie A"), ("Gingivostomatite", "HSV-1"), ("Lésions unilatérales", "Zona"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("ang-s2-exa1", "149-06", "biologie", "Angine : examens", "truefalse", 2,
    "Examens complémentaires dans l’angine : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Gorge", "Streptocoque"],
    "TDR",
    "Angine érythémateuse ou érythémato-pultacée : test de diagnostic rapide (TDR) dès 3 ans (score de McIsaac ≥ 2 chez l’adulte), les angines étant surtout virales. Pas de culture sauf facteur de risque de RAA (le rhumatisme articulaire aigu est exceptionnel en France). Pas de culture de contrôle ni d’ASLO après une angine guérie.",
    SPILF, saisie=vrai_faux("V TDR dès 3 ans | TDR dès 6 mois", "V Pas d’ASLO après guérison | ASLO de contrôle", "V Culture si risque de RAA | Culture après chaque TDR négatif")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("ang-u2-ves1", "149-15", "signes", "Angines vésiculeuses", "match", 3,
    "Associer chaque angine vésiculeuse à ses caractéristiques.",
    ["Appariement"],
    ["Vésicules", "Enfant"],
    "Virus",
    "Herpangine (Coxsackie A, entérovirus) : vésicules qui touchent le pharynx postérieur et les piliers, enfant, été. Primo-infection herpétique (HSV-1) : gingivostomatite avec vésicules gingivales, linguales et labiales, aciclovir si forme sévère. Syndrome pied-main-bouche : vésicules buccales, palmo-plantaires.",
    PILLY, saisie=appariement(("Herpangine", "Pharynx postérieur"), ("Primo-infection herpétique", "Gingivostomatite"), ("Pied-main-bouche", "Paumes et plantes"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("ang-w2-lem1", "149-22", "maladies", "Syndrome de Lemierre", "truefalse", 3,
    "Syndrome de Lemierre : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pharynx", "Jugulaire"],
    "Fusobacterium",
    "Syndrome de Lemierre : thrombophlébite septique de la veine jugulaire interne à Fusobacterium necrophorum, chez l’adolescent ou l’adulte jeune, quelques jours après une angine, avec fièvre persistante, douleur cervicale et emboles septiques pulmonaires. Diagnostic : hémocultures, scanner cervicothoracique injecté. Traitement : antibiothérapie prolongée (amoxicilline-acide clavulanique ou C3G + métronidazole), anticoagulation discutée.",
    PILLY, saisie=vrai_faux("V Thrombophlébite jugulaire interne | Thrombose du sinus caverneux", "V Fusobacterium necrophorum | Streptocoque A en cause principale", "V Emboles septiques pulmonaires | Emboles septiques cérébraux")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("ang-x2-dip1", "149-14", "germes", "Angine diphtérique", "truefalse", 2,
    "Angine diphtérique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Gorge", "Toxine"],
    "Corynébactérie",
    "Diphtérie : Corynebacterium diphtheriae, bacille à Gram positif toxinogène. Fausses membranes grisâtres adhérentes, extensives, envahissant le voile du palais ; risque de croup (laryngite obstructive), myocardite, paralysies. Déclaration obligatoire, sérothérapie, antibiothérapie, vaccination des contacts.",
    PILLY, saisie=vrai_faux("V Bacille à Gram positif | Bacille à Gram négatif", "V Fausses membranes adhérentes | Fausses membranes se décollant facilement", "V Risque de croup | Risque de syndrome néphrotique")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("ang-z2-sym1", "149-09", "prises-en-charge", "Collutoires dans l’angine", "truefalse", 2,
    "Angine : collutoires et alimentation, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Gorge", "Douleur"],
    "Symptômes",
    "Traitement symptomatique de l’angine : paracétamol en première intention ; pas d’AINS à dose anti-inflammatoire ni de corticoïdes, même à dose antalgique selon les recommandations ; alimentation adaptée (froide, mixée) ; les collutoires ont une efficacité limitée.",
    SPILF, saisie=vrai_faux("V Collutoires peu efficaces | Collutoires curatifs", "V Alimentation froide possible | Jeûne strict recommandé", "V Paracétamol en première intention | Corticoïdes en première intention")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("ang-a3-def1", "149-01", "maladies", "Angine : définition étendue", "unique", 1,
    "Angine : inflammation de quelle région ?",
    ["Amygdales, voire oropharynx"],
    ["Gorge", "Fièvre"],
    "Région",
    "Angine : inflammation d’origine infectieuse des amygdales, voire de l’ensemble de l’oropharynx ; odynophagie fébrile. La rhinopharyngite touche le cavum.",
    SPILF, saisie=unique("+Amygdales, voire oropharynx", "Cavum et fosses nasales", "Larynx, épiglotte et cordes vocales", "Sinus maxillaires")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("ang-b3-agr1", "149-20", "etiologies", "Angine ulcéro-nécrotique : hémopathie", "multiple", 2,
    "Angine ulcéro-nécrotique : causes graves à rechercher ?",
    ["Leucémie aiguë", "Agranulocytose", "Chancre syphilitique"],
    ["Gorge", "Nécrose"],
    "Causes",
    "L’angine de Vincent est due à une association fuso-spirillaire (fusobactéries et spirochètes), favorisée par une mauvaise hygiène bucco-dentaire. Ulcérations nécrotiques avec pâleur, fièvre : hémopathie (leucémie aiguë) ou agranulocytose (médicamenteuse) : NFS. Une ulcération amygdalienne unilatérale indolore et indurée évoque un chancre syphilitique ou un cancer.",
    PILLY, saisie=multiple("+Leucémie aiguë", "+Agranulocytose", "+Chancre syphilitique", "Herpangine", "Rhinopharyngite virale")))
C(Carte("ang-b3-pmb1", "149-16", "maladies", "Syndrome pieds-mains-bouche", "unique", 2,
    "Vésicules buccales et éruption des extrémités chez l’enfant : diagnostic ?",
    ["Syndrome pieds-mains-bouche"],
    ["Vésicules", "Enfant"],
    "Diagnostic",
    "Angines vésiculeuses : herpangine (Coxsackie A, petites vésicules du voile et des piliers, enfant en été) ; syndrome pieds-mains-bouche (entérovirus : vésicules buccales + éruption des extrémités) ; primo-infection herpétique (HSV-1, gingivostomatite : gencives et lèvres plutôt que l’oropharynx).",
    PILLY, saisie=unique("+Syndrome pieds-mains-bouche", "Herpangine isolée", "Varicelle", "Primo-infection herpétique buccale")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("ang-c3-supp1", "149-11", "complications", "Angine : complications suppurées", "multiple", 2,
    "Angine : complications suppurées locorégionales ?",
    ["Abcès rétropharyngé", "Cellulite cervicale", "Syndrome de Lemierre"],
    ["Angine", "Cou"],
    "Suppurées",
    "Complications suppuratives : phlegmon péri-amygdalien (trismus, voussure du pilier, luette déviée, voix étouffée ; incision-drainage de la collection et amoxicilline-acide clavulanique actif sur le streptocoque et les anaérobies, hospitalisation selon gravité), abcès rétropharyngé, cellulite cervicale, syndrome de Lemierre (thrombophlébite jugulaire à Fusobacterium) ; AINS déconseillés.",
    ORL, saisie=multiple("+Abcès rétropharyngé", "+Cellulite cervicale", "+Syndrome de Lemierre", "Rhumatisme articulaire aigu", "Glomérulonéphrite aiguë")))
C(Carte("ang-c3-tdr1", "149-06", "biologie", "TDR de l’angine : indication", "unique", 2,
    "Angine érythémato-pultacée : âge à partir duquel le TDR est indiqué ?",
    ["3 ans"],
    ["Angine", "Streptocoque"],
    "Âge",
    "TDR du streptocoque A : devant toute angine érythémateuse ou érythémato-pultacée, chez l’enfant dès 3 ans et chez l’adulte si score de Mac Isaac ≥ 2 ; avant 3 ans les angines étant surtout virales, pas de TDR ; pas de culture si TDR négatif sans facteur de risque de RAA (le rhumatisme articulaire aigu est exceptionnel en France) ; pas de contrôle après guérison.",
    SPILF, saisie=unique("+3 ans", "6 mois", "10 ans", "18 ans")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("ang-d3-ves1", "149-18", "germes", "Angine vésiculeuse : agents", "multiple", 2,
    "Angine vésiculeuse : agents en cause ?",
    ["Coxsackie A", "Herpès simplex", "Entérovirus"],
    ["Gorge", "Vésicules"],
    "Agents",
    "Angines vésiculeuses : virales, herpangine (coxsackie A, enfant, vésicules du voile et des piliers), syndrome pieds-mains-bouche (entérovirus), primo-infection herpétique (gingivostomatite) ; traitement symptomatique (antalgiques, alimentation froide, hydratation), pas d’antibiotique, aciclovir si primo-infection herpétique sévère, hospitalisation si déshydratation.",
    PILLY, saisie=multiple("+Coxsackie A", "+Herpès simplex", "+Entérovirus", "Streptocoque A", "Fusobacterium")))
C(Carte("ang-d3-lem1", "149-22", "germes", "Syndrome de Lemierre", "unique", 2,
    "Syndrome de Lemierre : germe typique ?",
    ["Fusobacterium necrophorum"],
    ["Gorge", "Jugulaire"],
    "Germe",
    "Syndrome de Lemierre : chez l’adulte jeune, quelques jours après une angine, avec fièvre persistante, thrombophlébite septique de la veine jugulaire interne et emboles septiques pulmonaires ; germe : Fusobacterium necrophorum (anaérobie) ; TDM cervico-thoracique injectée ; antibiothérapie prolongée (amoxicilline-acide clavulanique ou métronidazole associé).",
    PILLY, saisie=unique("+Fusobacterium necrophorum", "Streptococcus pyogenes du groupe A", "Staphylococcus aureus", "Corynebacterium diphtheriae")))
C(Carte("ang-d3-vin1", "149-23", "germes", "Angine de Vincent", "unique", 2,
    "Angine ulcéro-nécrotique unilatérale, mauvaise hygiène dentaire : diagnostic ?",
    ["Angine de Vincent"],
    ["Gorge", "Dents"],
    "Diagnostic",
    "L’angine de Vincent est une angine ulcéro-nécrotique unilatérale, à fausses membranes, d’haleine fétide, chez un sujet à mauvaise hygiène bucco-dentaire ; association fusospirillaire (Fusobacterium et Borrelia vincentii) ; traitement : amoxicilline ou métronidazole, soins dentaires.",
    PILLY, saisie=unique("+Angine de Vincent", "Chancre syphilitique amygdalien", "Agranulocytose médicamenteuse", "Herpangine à coxsackie")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("ang-g3-tdr1", "149-01", "biologie", "Angine : TDR", "unique", 2,
    "Angine érythémato-pultacée de l’adulte, score de McIsaac ≥ 2 : examen ?",
    ["Test de diagnostic rapide du streptocoque"],
    ["Gorge", "Angine"],
    "TDR",
    "Angine : inflammation infectieuse des amygdales voire de l’oropharynx ; majoritairement virale ; TDR du streptocoque A chez l’enfant ≥ 3 ans et chez l’adulte si score de McIsaac ≥ 2 ; antibiothérapie (amoxicilline 6 jours) seulement si TDR positif.",
    SPILF, saisie=unique("+Test de diagnostic rapide du streptocoque", "Antibiothérapie d’emblée", "NFS et CRP", "Culture de gorge avant tout traitement antibiotique")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("ang-ov2-ains", "149-09", "medicaments", "Angine : risque des AINS", "unique", 3,
    "Angine : complication favorisée par les AINS à dose anti-inflammatoire ?",
    ["Phlegmon péri-amygdalien"],
    ["Gorge", "Cou"],
    "Risque",
    "Traitement symptomatique de l’angine : paracétamol et hydratation ; les AINS à dose anti-inflammatoire et les corticoïdes sont déconseillés car ils favoriseraient les complications suppuratives (phlegmon péri-amygdalien, cellulite cervicale) ; rhumatisme articulaire aigu et glomérulonéphrite sont des complications post-streptococciques que prévient l’amoxicilline.",
    SPILF, saisie=unique("+Phlegmon péri-amygdalien", "Rhumatisme articulaire aigu", "Syndrome de Reye", "Glomérulonéphrite aiguë")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("ang-i3-ulc1", "149-20", "maladies", "Angines ulcéreuses : causes", "match", 2,
    "Associer chaque angine ulcéreuse à son indice",
    ["Appariement"],
    ["Gorge", "Amygdale"],
    "Étiologies",
    "Angine de Vincent : ulcération amygdalienne unilatérale souple, due à une association fuso-spirillaire favorisée par une mauvaise hygiène bucco-dentaire ; chancre syphilitique : ulcération unilatérale indolore indurée (sérologie) ; angine ulcéro-nécrotique bilatérale avec pâleur : rechercher une hémopathie ou une agranulocytose médicamenteuse (NFS).",
    PILLY, saisie=appariement(("Angine de Vincent", "Association fuso-spirillaire"), ("Chancre syphilitique", "Ulcération indolore indurée"), ("Agranulocytose", "Ulcérations nécrotiques avec neutropénie"))))
C(Carte("ang-i3-ery1", "149-05", "germes", "Angines érythémato-pultacées : causes", "truefalse", 2,
    "Angines érythémateuses et érythémato-pultacées : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Gorge", "Fièvre"],
    "Étiologies",
    "Les angines érythémateuses et érythémato-pultacées sont virales dans la majorité des cas (adénovirus, coronavirus, entérovirus, EBV) ; le streptocoque bêta-hémolytique du groupe A cause 25 à 40 % des angines de l’enfant (moins chez l’adulte) ; plus rarement gonocoque, Fusobacterium.",
    SPILF, saisie=vrai_faux("V Virales dans la majorité des cas | Bactériennes dans la majorité des cas", "V Streptocoque A : 25 à 40 % chez l’enfant | Streptocoque A : 80 % chez l’enfant", "F Streptocoque A plus fréquent chez l’adulte | Streptocoque A plus fréquent chez l’enfant")))
C(Carte("ang-i3-ves1", "149-16", "maladies", "Angines vésiculeuses", "match", 2,
    "Associer chaque angine vésiculeuse à son indice",
    ["Appariement"],
    ["Gorge", "Virus"],
    "Vésiculeuses",
    "Herpangine (coxsackie A) : vésicules du voile et des piliers antérieurs ; syndrome pieds-mains-bouche : vésicules buccales + éruption des extrémités palmaires et plantaires ; primo-infection herpétique HSV-1 : gingivostomatite (gencives, lèvres plutôt que l’oropharynx) ; zona du IX ou du X : vésicules unilatérales.",
    PILLY, saisie=appariement(("Herpangine", "Vésicules du voile"), ("Pieds-mains-bouche", "Éruption des extrémités"), ("Primo-infection HSV-1", "Gingivostomatite"), ("Zona pharyngé", "Vésicules unilatérales"))))
C(Carte("ang-i3-vtr1", "149-18", "prises-en-charge", "Angine vésiculeuse : traitement", "truefalse", 2,
    "Prise en charge d’une angine vésiculeuse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Gorge", "Vésicules"],
    "Traitement",
    "Angines vésiculeuses (herpangine, syndrome pieds-mains-bouche) : traitement symptomatique (antalgiques, alimentation froide), hospitalisation si déshydratation ; aciclovir précoce en cas de primo-infection herpétique sévère ; pas d’antibiotique.",
    PILLY, saisie=vrai_faux("V Alimentation froide | Alimentation chaude épicée", "V Aciclovir si primo-infection herpétique sévère | Aciclovir dans chaque herpangine", "F Antibiotique en première intention | Pas d’antibiotique")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("ang-j3-lem1", "149-22", "maladies", "Syndrome de Lemierre", "truefalse", 2,
    "Fièvre et tuméfaction cervicale après une angine : Lemierre, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cou", "Angine"],
    "Lemierre",
    "Syndrome de Lemierre : chez l’adulte jeune, quelques jours après une angine, fièvre persistante, tuméfaction cervicale latérale (thrombophlébite jugulaire à Fusobacterium necrophorum), emboles septiques pulmonaires ; diagnostic par TDM cervico-thoracique injectée ; antibiothérapie prolongée (amoxicilline-acide clavulanique ou C3G + métronidazole).",
    PILLY, saisie=vrai_faux("V Survient quelques jours après une angine | Survient des années après une angine", "V Diagnostic par TDM cervico-thoracique injectée | Diagnostic par radiographie du cou", "F Antibiothérapie de 3 jours | Antibiothérapie prolongée")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("ang-m3-sym1", "149-09", "prises-en-charge", "Angine : traitement symptomatique", "truefalse", 2,
    "Traitement symptomatique de l’angine : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Gorge", "Douleur"],
    "Symptomatique",
    "Traitement symptomatique de l’angine : paracétamol, hydratation ; pas d’AINS à dose anti-inflammatoire ni de corticoïdes (risque de complications suppurées, notamment phlegmon, et de cellulite cervicale) ; antibiotique seulement si TDR positif.",
    SPILF, saisie=vrai_faux("V Paracétamol | Corticoïdes", "V AINS évités | AINS recommandés", "F Corticoïdes recommandés | Corticoïdes évités")))
C(Carte("ang-m3-def1", "149-01", "maladies", "Angine : définition", "truefalse", 2,
    "Définition et diagnostic d’une angine : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Gorge", "Fièvre"],
    "Définition",
    "L’angine est une inflammation aiguë des amygdales voire de l’ensemble de l’oropharynx, d’origine majoritairement virale ; elle se manifeste par une odynophagie fébrile ; TDR du streptocoque A chez l’enfant ≥ 3 ans et chez l’adulte si score de McIsaac ≥ 2 ; antibiotique seulement si TDR positif : amoxicilline 6 jours ; la rhinopharyngite concerne le nasopharynx.",
    SPILF, saisie=vrai_faux("V Majoritairement virale | Majoritairement bactérienne", "V TDR chez l’enfant dès 3 ans | TDR chez le nourrisson de 6 mois", "F Amoxicilline 15 jours | Amoxicilline 6 jours")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("ang-n3-lem1", "149-22", "maladies", "Syndrome de Lemierre", "truefalse", 2,
    "Thrombophlébite jugulaire post-angineuse : germe et emboles, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Gorge", "Thrombose"],
    "Lemierre",
    "Syndrome de Lemierre : chez l’adulte jeune, après une angine avec fièvre persistante, thrombophlébite septique de la veine jugulaire interne à Fusobacterium necrophorum (anaérobie), avec emboles septiques pulmonaires ; diagnostic par scanner cervical injecté et hémocultures ; traitement : amoxicilline-acide clavulanique ou C3G + métronidazole associé, drainage si abcès, anticoagulation discutée.",
    SPILF, saisie=vrai_faux("V Fusobacterium necrophorum | Streptocoque A", "V Veine jugulaire interne | Veine sous-clavière", "F Emboles septiques cérébraux typiques | Emboles septiques pulmonaires typiques")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("ang-o3-sym1", "149-09", "medicaments", "Angine : traitement symptomatique", "truefalse", 2,
    "Angine : traitement symptomatique, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Gorge", "Antalgie"],
    "Symptomatique",
    "Traitement symptomatique de l’angine : paracétamol, pas d’AINS à dose anti-inflammatoire ni de corticoïdes (risque de complications suppurées, notamment phlegmon, et de cellulite cervicale) ; antibiotique seulement si TDR positif (amoxicilline 6 jours) ; réévaluer si persistance de la fièvre.",
    SPILF, saisie=vrai_faux("V Paracétamol | Corticoïdes en première intention", "V Antibiotique si TDR positif | Antibiotique prescrit sans TDR", "F AINS anti-inflammatoires recommandés | AINS anti-inflammatoires déconseillés")))
C(Carte("ang-o3-eti1", "149-05", "etiologies", "Angines érythémateuses : étiologies", "truefalse", 2,
    "Angine érythémateuse : virus ou streptocoque, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Gorge", "Germes"],
    "Étiologies",
    "Les angines érythémateuses et érythémato-pultacées sont surtout virales (60-90 %) ; la principale cause bactérienne est le streptocoque bêta-hémolytique du groupe A (20 % chez l’adulte, 25-40 % chez l’enfant), plus rarement gonocoque, Fusobacterium ; seul le TDR permet de distinguer ; le streptocoque A est rare avant 3 ans.",
    SPILF, saisie=vrai_faux("V Surtout virales | Surtout bactériennes", "V Streptocoque A plus fréquent chez l’enfant | Streptocoque A plus fréquent chez l’adulte", "F Streptocoque fréquent avant 3 ans | Streptocoque rare avant 3 ans")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("ang-q3-dur1", "149-09", "medicaments", "Angine : durée de l’amoxicilline", "unique", 2,
    "Angine à streptocoque : durée de l’amoxicilline ?",
    ["6 jours"],
    ["Gorge", "Antibiotique"],
    "Durée",
    "Angine à streptocoque A (TDR positif) : amoxicilline 6 jours ; traitement symptomatique : paracétamol, pas d’AINS ni de corticoïdes ; réévaluer si persistance de la fièvre au-delà de 72 h ou signes de complication (phlegmon, cellulite cervicale).",
    SPILF, saisie=unique("+6 jours", "10 jours", "3 jours", "14 jours")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("ang-t3-lem1", "149-11", "etiologies", "Thrombophlébite jugulaire post-angine", "unique", 2,
    "Angine compliquée de thrombophlébite jugulaire septique : germe ?",
    ["Fusobacterium necrophorum"],
    ["Gorge", "Veine"],
    "Germe",
    "Complications suppuratives locorégionales des angines : phlegmon péri-amygdalien (ponction ou incision-drainage de la collection, antibiothérapie), abcès rétro- ou parapharyngé, adénophlegmon, thrombophlébite jugulaire à Fusobacterium (syndrome de Lemierre) ; hospitalisation selon gravité.",
    PILLY, saisie=unique("+Fusobacterium necrophorum", "Streptococcus pyogenes du groupe A", "Staphylocoque doré", "Haemophilus influenzae")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("ang-ov1-amox", "149-07", "medicaments", "Angine à TDR positif", "unique", 3,
    "Angine, test de diagnostic rapide positif, sans allergie : traitement ?",
    ["Amoxicilline orale"],
    ["Streptocoque A", "6 jours"],
    "TDR positif",
    "Angine à streptocoque du groupe A (TDR positif) : amoxicilline orale 6 jours (50 mg/kg/j chez l’enfant, 1 g × 2/j chez l’adulte) ; allergie aux pénicillines sans contre-indication aux céphalosporines : céfuroxime-axétil ou cefpodoxime ; macrolide en cas de contre-indication aux bêtalactamines ; TDR négatif chez l’adulte : pas d’antibiotique.",
    SPILF, saisie=unique("+Amoxicilline orale", "Surveillance", "Céfixime", "Azithromycine")))

# --- questions nouvelles v69 ---
C(Carte("v69-149-01", "149-12", "signes", "Paupières gonflées", "unique", 6,
    "Angine à fausses membranes et paupières gonflées : quelle maladie ?",
    ["Mononucléose infectieuse"],
    ["Purpura du voile", "Grosse fatigue"],
    "Virus de la salive",
    "L’œdème des paupières, le purpura du voile, la splénomégalie et la fatigue orientent vers une primo-infection à EBV.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Mononucléose infectieuse", "Diphtérie", "Scarlatine", "Herpangine")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-149-01", "149-03", "signes", "Angines", "unique", 4,
    "Angine érythémateuse : aspect des amygdales ?",
    ["Rouges sans enduit"],
    ["Souvent virale", "Augmentées de volume"],
    "Sémiologie",
    "Érythémateuse : rouge pure ; érythémato-pultacée : enduit blanchâtre facile à détacher.",
    ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Rouges sans enduit", "Blanches et adhérentes", "Ulcérées", "Couvertes de vésicules")))
C(Carte("v70-149-02", "149-08", "medicaments", "Angines", "unique", 4,
    "Angine à TDR positif : antibiotique et durée ?",
    ["Amoxicilline 6 jours"],
    ["Deux prises par jour", "Streptocoque A"],
    "Antibiothérapie",
    "Adulte : 2 g/j en 2 prises, 6 jours ; enfant : 50 mg/kg/j.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Amoxicilline 6 jours", "Azithromycine 10 jours", "Pénicilline 21 jours", "Ofloxacine 3 jours")))
C(Carte("v70-149-03", "149-08", "sante-publique", "Angines", "unique", 5,
    "Angine streptococcique traitée : retour en collectivité après ?",
    ["24 heures d’antibiotique"],
    ["Contagion", "Éviction"],
    "Délai",
    "HCSP 2023 : retour possible 24 heures après le début de l’antibiotique.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+24 heures d’antibiotique", "10 jours", "Immédiatement", "1 mois")))
C(Carte("v70-149-04", "149-12", "signes", "Angines", "unique", 5,
    "Angine pseudomembraneuse de la MNI : que devient la luette ?",
    ["Respectée"],
    ["Différence avec la diphtérie", "Membranes décollables"],
    "Sémiologie",
    "Dans la MNI les fausses membranes sont peu adhérentes et respectent la luette ; elles l’engainent dans la diphtérie.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Respectée", "Recouverte", "Ulcérée", "Nécrosée")))
C(Carte("v70-149-05", "149-12", "signes", "Angines", "unique", 5,
    "Pétéchies du voile du palais et adénopathies postérieures : quelle angine ?",
    ["Mononucléose"],
    ["Splénomégalie", "Asthénie"],
    "Sémiologie",
    "Purpura du voile, adénopathies diffuses, splénomégalie, asthénie : MNI test.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Mononucléose", "Diphtérie", "Scarlatine", "Vincent")))
C(Carte("v70-149-06", "149-19", "etiologies", "Angines", "unique", 5,
    "Angine de Vincent : bactéries en cause ?",
    ["Fuso-spirochètes"],
    ["Mauvaise dentition", "Prélèvement direct"],
    "Microbiologie",
    "Association fuso-spirillaire favorisée par une hygiène dentaire médiocre ; pénicilline.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Fuso-spirochètes", "Pneumocoque", "Diphtérie", "Gonocoque")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-149-07", "149-19", "biologie", "Angine", "unique", 4,
    "Angine ulcéronécrotique avec fatigue et purpura : quel examen en urgence ?",
    ["NFS"],
    ["Hémopathie", "Agranulocytose"],
    "Exploration",
    "NFS : agranulocytose ou leucémie aiguë.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+NFS", "Culture virale", "Radiographie du cou", "Sérologie VIH seule")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-149-08", "149-08", "seuils", "Angine", "unique", 4,
    "Angine à streptocoque sans antibiotique : en combien de temps guérit-elle ?",
    ["3 à 4 jours"],
    ["Évolution spontanée", "Bénéfice de l’antibiotique : 24 heures"],
    "Durée",
    "L’antibiotique raccourcit la fièvre, évite la contagion et prévient le rhumatisme articulaire.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+3 à 4 jours", "12 heures", "2 semaines", "1 mois")))
C(Carte("v70-149-09", "149-12", "medicaments", "Diphtérie", "unique", 5,
    "Diphtérie suspectée : quel traitement ajouter tout de suite à l’antibiotique ?",
    ["Sérum antitoxine"],
    ["Fausses membranes", "Atteinte cardiaque redoutée"],
    "Traitement",
    "L’antitoxine neutralise la toxine libre avant qu’elle ne se fixe au cœur et aux nerfs.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Sérum antitoxine", "Corticoïde oral", "Immunoglobulines anti-Rh", "Vaccin seul")))
C(Carte("v70-149-10", "149-15", "prises-en-charge", "Primo-infection herpétique", "unique", 5,
    "Gingivostomatite herpétique, enfant qui ne boit plus : quel traitement ?",
    ["Aciclovir IV et réhydratation"],
    ["Hospitalisation", "Perte de poids"],
    "Prise en charge",
    "Par voie orale si l’enfant boit et si le traitement débute dans les 72 heures.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Aciclovir IV et réhydratation", "Amoxicilline", "Corticoïde local", "Fluconazole")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-149-11", "149-03", "signes", "Angine", "unique", 6,
    "Photo : amygdales rouges avec enduit gris adhérent débordant le voile : quelle angine ?",
    ["Pseudomembraneuse"],
    ["EBV ou diphtérie", "Enduit qui ne se détache pas"],
    "Sémiologie",
    "L’enduit pultacé, lui, se détache facilement.",
    ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Pseudomembraneuse", "Érythémateuse", "Vésiculeuse", "Pultacée")))
C(Carte("v70-149-12", "149-04", "seuils", "Angine", "unique", 6,
    "Angine à streptocoque A : quelle part chez l’enfant ?",
    ["≈ 1 sur 3"],
    ["Pic de 5 à 15 ans", "Le reste est viral"],
    "Repère",
    "Chez l’adulte : 10 à 20 %.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+≈ 1 sur 3", "≈ 1 sur 50", "≈ 9 sur 10", "Toutes")))
C(Carte("v70-149-13", "149-19", "complications", "Angine ulcéreuse", "unique", 7,
    "Angine puis fièvre, frissons et douleur du cou : quelle complication ?",
    ["Syndrome de Lemierre"],
    ["Thrombose jugulaire", "Fusobacterium"],
    "Repère",
    "Emboles septiques pulmonaires fréquents.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Syndrome de Lemierre", "Mononucléose", "Angine de Ludwig", "Thyroïdite")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-149-14", "149-06", "biologie", "Angine", "unique", 7,
    "Angine, TDR négatif, antécédent de rhumatisme articulaire aigu : que demander ?",
    ["Une culture"],
    ["Prélèvement de gorge", "24 à 48 heures"],
    "Biologie",
    "Même démarche au retour d’un pays où le RAA est endémique.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Une culture", "Un scanner", "Des ASLO", "Un hémogramme")))
C(Carte("v70-149-15", "149-07", "medicaments", "Angine", "unique", 7,
    "Angine à streptocoque de l’enfant : quelle dose d’amoxicilline par jour ?",
    ["50 mg/kg"],
    ["En deux prises", "6 jours"],
    "Quantité",
    "Ne pas dépasser 2 g par jour.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+50 mg/kg", "100 mg/kg", "150 mg/kg", "300 mg/kg")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-149-16", "149-07", "medicaments", "Angine", "unique", 7,
    "Angine de l’adulte traitée par cefpodoxime : combien de jours ?",
    ["5 jours"],
    ["Allergie non grave à la pénicilline", "Deux prises par jour"],
    "Durée",
    "Amoxicilline : 6 jours.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+5 jours", "3 jours", "10 jours", "21 jours")))
C(Carte("v70-149-17", "149-08", "scores", "Angine", "unique", 7,
    "Score de Mac Isaac : à partir de quel âge retire-t-on un point ?",
    ["45 ans"],
    ["Streptocoque plus rare", "De 3 à 14 ans : un point ajouté"],
    "Repère",
    "Toux absente, fièvre, adénopathies, exsudat : un point chacun.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+45 ans", "15 ans", "25 ans", "18 ans")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-149-18", "149-03", "signes", "Angine", "unique", 7,
    "Fausses membranes : comment les distinguer d’un enduit pultacé ?",
    ["Elles sont adhérentes"],
    ["Saignent au décollement", "Abaisse-langue"],
    "Sémiologie",
    "L’enduit pultacé se détache facilement.",
    ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Elles sont adhérentes", "Elles sont mobiles", "Elles sont rouges", "Elles disparaissent en buvant")))
C(Carte("v70-149-19", "149-03", "signes", "Angines", "unique", 7,
    "Angine : quel aspect des amygdales n’indique pas le germe ?",
    ["Rouge ou à points blancs"],
    ["Érythémateuse, érythémato-pultacée", "Test rapide"],
    "Sémiologie",
    "Virus ou streptocoque possibles.",
    ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Rouge ou à points blancs", "Aphtes du voile", "Ulcération creusante", "Fausses membranes adhérentes")))
C(Carte("v70-149-20", "149-04", "signes", "Angine", "unique", 7,
    "Mac Isaac : quel âge ajoute un point ?",
    ["Moins de 15 ans"],
    ["Un point retiré après 45 ans", "Fièvre, exsudat"],
    "Repère",
    "Maximum 5 points.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Moins de 15 ans", "Plus de 45 ans", "20 à 30 ans", "Plus de 65 ans")))
C(Carte("v70-149-21", "149-04", "complications", "Angine", "unique", 7,
    "Angine streptococcique : quel est l’objectif de l’antibiotique contre l’entourage ?",
    ["Réduire la contagion"],
    ["Éviction jusqu’à 24 heures de traitement", "Douleur plus brève"],
    "Antibiothérapie",
    "Prévient aussi le rhumatisme articulaire aigu.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Réduire la contagion", "Éviter la toux", "Renforcer l’immunité", "Traiter les virus")))
C(Carte("v70-149-22", "149-05", "etiologies", "Angines", "unique", 7,
    "Angine avant 3 ans : quelle origine ?",
    ["Virale"],
    ["Pas de test rapide", "Pas d’antibiotique"],
    "Étiologie",
    "Streptocoque exceptionnel à cet âge.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Virale", "Streptococcique", "Gonococcique", "Fongique")))
C(Carte("v70-149-23", "149-12", "sante-publique", "Angine", "unique", 7,
    "Diphtérie suspectée : quel isolement ?",
    ["Gouttelettes"],
    ["Toxine recherchée par PCR", "Entourage à traiter"],
    "Santé publique",
    "Déclaration obligatoire.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Gouttelettes", "Entérique", "Protecteur", "Contact seul")))
C(Carte("v70-149-24", "149-12", "complications", "Angine", "unique", 7,
    "Toxine diphtérique : quel organe est menacé après la gorge ?",
    ["Cœur"],
    ["Myocardite", "Paralysies ensuite"],
    "Anatomie",
    "Surveillance électrocardiographique.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Cœur", "Foie", "Pancréas", "Peau du dos")))
C(Carte("v70-149-25", "149-15", "maladies", "Angine", "unique", 7,
    "Vésicules du pharynx, des paumes et des plantes chez l’enfant : quel diagnostic ?",
    ["Pied-main-bouche"],
    ["Coxsackie ou entérovirus", "Été, collectivité"],
    "Repère",
    "Guérison spontanée en une semaine.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Pied-main-bouche", "Varicelle", "Herpès", "Zona")))
C(Carte("v70-149-26", "149-15", "sante-publique", "Angine", "unique", 7,
    "Herpangine : quel traitement ?",
    ["Symptomatique"],
    ["Boissons fraîches", "Paracétamol"],
    "Santé publique",
    "Guérit en quelques jours.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Symptomatique", "Azithromycine", "Amoxicilline", "Corticoïdes")))
C(Carte("v70-149-27", "149-19", "signes", "Angine", "unique", 7,
    "Neutropénie et ulcérations de la gorge : quel médicament suspecter ?",
    ["Antithyroïdien"],
    ["Agranulocytose", "NFS en urgence"],
    "Sémiologie",
    "Clozapine et sulfasalazine aussi.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Antithyroïdien", "Paracétamol", "Metformine", "Oméprazole")))
C(Carte("v70-149-28", "149-19", "imagerie", "Angine", "unique", 7,
    "Syndrome de Lemierre : quel vaisseau est thrombosé ?",
    ["Veine jugulaire interne"],
    ["Fusobacterium necrophorum", "Emboles pulmonaires septiques"],
    "Imagerie",
    "Scanner cervicothoracique injecté.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Veine jugulaire interne", "Artère carotide", "Veine cave inférieure", "Veine fémorale")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-149-29", "149-10", "sante-publique", "Angines", "unique", 7,
    "Chorée de Sydenham : quel délai après l’angine streptococcique ?",
    ["Plusieurs mois"],
    ["Fille d’âge scolaire", "Mouvements brusques"],
    "Santé publique",
    "RAA : 2 à 4 semaines.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Plusieurs mois", "2 jours", "1 heure", "20 ans")))
C(Carte("v71-149-01", "149-10", "signes", "Mouvements après l’angine", "unique", 7,
    "Quelle complication neurologique suit une angine à streptocoque ?",
    ["Chorée de Sydenham"],
    ["Plusieurs mois après", "Fille de 5 à 15 ans"],
    "Complication",
    "Elle fait partie des critères majeurs de Jones.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Chorée de Sydenham", "Épilepsie", "Méningite", "Polyradiculonévrite")))
C(Carte("v71-149-02", "149-21", "maladies", "Amygdale creuse et sang", "unique", 5,
    "Quelle hémopathie se révèle par une angine ulcéro-nécrotique ?",
    ["Leucémie aiguë"],
    ["NFS en urgence", "Pâleur, purpura"],
    "Hémopathie",
    "L’agranulocytose donne la même gorge.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Leucémie aiguë", "Hémophilie", "Myélome", "Polyglobulie")))
C(Carte("v71-149-03", "149-21", "maladies", "Un seul côté creusé", "unique", 5,
    "Quel mal de gorge ulcère une seule amygdale avec une haleine fétide ?",
    ["Angine de Vincent"],
    ["Fusospirilles", "Mauvais état dentaire"],
    "Diagnostic",
    "Palper l’amygdale : un cancer ou un chancre lui ressemblent.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Angine de Vincent", "Herpangine", "Scarlatine", "Mononucléose")))
C(Carte("v71-149-04", "149-07", "medicaments", "Josamycine", "unique", 3,
    "À quelle classe appartiennent josamycine et azithromycine ?",
    ["Macrolide"],
    ["Résistances du streptocoque", "Allergie à la pénicilline"],
    "Classe",
    "On les réserve à l’allergie vraie aux bêta-lactamines.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Macrolide", "Pénicilline", "Quinolone", "Cycline")))
C(Carte("v71-149-05", "149-07", "medicaments", "Langue framboisée", "unique", 3,
    "Que prescrire devant une éruption granitée avec langue rouge ?",
    ["Amoxicilline orale"],
    ["Six jours", "Éviction de deux jours"],
    "Antibiotique",
    "C’est le même traitement que l’angine à streptocoque A.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Amoxicilline orale", "Azithromycine", "Ceftriaxone injectable", "Cotrimoxazole")))
C(Carte("v71-149-06", "149-04", "signes", "Rhume associé", "unique", 2,
    "Angine : quel symptôme fait pencher vers un virus ?",
    ["Toux"],
    ["Rhinorrhée, voix rauque", "Mac Isaac baisse"],
    "Symptôme",
    "Son absence vaut un point au score de Mac Isaac.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Toux", "Fièvre", "Ganglions cervicaux", "Douleur à la déglutition")))
C(Carte("v71-149-07", "149-04", "biologie", "Bandelette de gorge", "unique", 2,
    "Angine d’un écolier : que faire avant de décider d’un antibiotique ?",
    ["TDR streptococcique"],
    ["Dès 3 ans", "Cinq minutes"],
    "Examen",
    "S’il est négatif sans facteur de risque, pas d’antibiotique.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+TDR streptococcique", "Numération sanguine", "ASLO", "Radiographie du cavum")))
C(Carte("v71-149-08", "149-04", "sante-publique", "Protéger la classe", "unique", 3,
    "Traiter une angine à streptocoque A : quel bénéfice pour l’école ?",
    ["Réduire la contagion"],
    ["Retour après 24 heures", "Porteurs sains"],
    "Bénéfice",
    "Il réduit aussi le risque de rhumatisme articulaire aigu.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Réduire la contagion", "Créer une immunité", "Éviter la grippe", "Supprimer les virus")))
C(Carte("v71-149-09", "149-03", "signes", "Une gorge écarlate", "unique", 1,
    "Mal de gorge viral : que voit-on le plus souvent à l’examen des amygdales ?",
    ["Rouges sans enduit"],
    ["Forme la plus fréquente", "Virus surtout"],
    "Aspect",
    "C’est la forme la plus fréquente.",
    ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Rouges sans enduit", "Creusées d’un ulcère", "Grises et adhérentes", "Asymétriques et bombées")))
C(Carte("v71-149-10", "149-03", "signes", "Une membrane qui déborde", "unique", 2,
    "Enduit épais gagnant la luette chez un adolescent asthénique : quelle forme d’angine ?",
    ["Pseudomembraneuse"],
    ["EBV", "Diphtérie à écarter"],
    "Forme",
    "On pense au virus d’Epstein-Barr et à la diphtérie.",
    ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Pseudomembraneuse", "Vésiculeuse", "Érythémateuse", "Ulcéronécrotique")))
C(Carte("v71-149-11", "149-03", "signes", "Le test de l’abaisse-langue", "unique", 2,
    "Enduit d’amygdale frotté doucement : comment réagissent les fausses membranes ?",
    ["Elles sont adhérentes"],
    ["Saignement au décollement", "Extension au voile"],
    "Réaction",
    "Leur décollement fait saigner la muqueuse.",
    ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Elles sont adhérentes", "Elles se dissolvent", "Elles s’effritent aussitôt", "Elles changent de couleur")))
C(Carte("v71-149-12", "149-03", "signes", "L’œil ne suffit pas", "unique", 1,
    "Virus ou streptocoque : quel aspect de gorge ne permet pas de trancher ?",
    ["Rouge ou à points blancs"],
    ["TDR nécessaire", "Score de Mac Isaac"],
    "Aspect",
    "Seul le test rapide tranche.",
    ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Rouge ou à points blancs", "Vésiculeux", "Ulcéré d’un côté", "Grisâtre et adhérent")))
C(Carte("v71-149-13", "149-19", "germes", "Une odeur fétide", "unique", 2,
    "Ulcération d’une seule amygdale, haleine fétide : que montre l’examen direct ?",
    ["Fuso-spirochètes"],
    ["Mauvais état dentaire", "Pénicilline ou métronidazole"],
    "Germes",
    "Une mauvaise hygiène dentaire les favorise.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Fuso-spirochètes", "Streptocoques du groupe A en chaînettes", "Levures", "Corynébactéries")))
C(Carte("v71-149-14", "149-19", "complications", "Des emboles venus du cou", "unique", 3,
    "Fusobacterium necrophorum : quelle complication septique d’une angine provoque-t-il ?",
    ["Syndrome de Lemierre"],
    ["Emboles pulmonaires", "Hémocultures anaérobies"],
    "Complication",
    "Le scanner cervical et thoracique la confirme.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Syndrome de Lemierre", "Rhumatisme articulaire aigu", "Maladie de Kawasaki", "Scarlatine")))
C(Carte("v71-149-15", "149-19", "medicaments", "Une NFS avant tout", "unique", 2,
    "Gorge douloureuse fébrile sous traitement : quelle classe impose une NFS en urgence ?",
    ["Antithyroïdien"],
    ["Agranulocytose", "Arrêt sans attendre"],
    "Classe",
    "Le carbimazole en fait partie.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Antithyroïdien", "Inhibiteur de la pompe à protons", "Statine", "Inhibiteur calcique")))
C(Carte("v71-149-16", "149-19", "mecanismes", "Le point de départ", "unique", 3,
    "Syndrome de Lemierre : d’où partent les emboles vers les poumons ?",
    ["Veine jugulaire interne"],
    ["Cordon du bord antérieur du cou", "Doppler ou scanner"],
    "Origine",
    "Un cordon douloureux longe le sterno-mastoïdien.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Veine jugulaire interne", "Artère carotide externe droite", "Veine porte", "Sinus sagittal")))
C(Carte("v71-149-17", "149-02", "sante-publique", "Le virus reste majoritaire", "unique", 1,
    "Gorge rouge après 3 ans : dans quelle proportion un streptocoque A est-il en cause ?",
    ["25 à 40 %"],
    ["Pic de 5 à 15 ans", "Test rapide utile"],
    "Proportion",
    "Le test rapide sert à les repérer.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+25 à 40 %", "5 à 10 %", "60 à 75 %", "Plus de 80 %")))
C(Carte("v71-149-18", "149-04", "scores", "Avant le coton-tige", "unique", 1,
    "Mac Isaac de l’adulte : à partir de quel total le test rapide est-il utile ?",
    ["≥ 2"],
    ["Fièvre, toux absente", "Adénopathies"],
    "Total",
    "En dessous, l’angine est presque toujours virale.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+≥ 2", "≥ 1", "≥ 4", "≥ 5")))
C(Carte("v71-149-19", "149-04", "sante-publique", "Le plus souvent un virus", "unique", 2,
    "Angines de l’enfant : quelle fraction est bactérienne ?",
    ["≈ 1 sur 3"],
    ["Virus majoritaires", "TDR systématique"],
    "Fraction",
    "Chez l’adulte, cette fraction tombe à une sur dix environ.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+≈ 1 sur 3", "≈ 1 sur 20", "≈ 3 sur 4", "≈ 9 sur 10")))
C(Carte("v71-149-20", "149-04", "scores", "L’âge dans le score", "unique", 2,
    "Score clinique d’angine : quelle tranche d’âge augmente le total ?",
    ["Moins de 15 ans"],
    ["Mac Isaac", "Streptocoque fréquent"],
    "Tranche",
    "Après 45 ans, on retire au contraire un point.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Moins de 15 ans", "De 15 à 44 ans", "De 45 à 60 ans", "Plus de 60 ans")))
C(Carte("v71-149-21", "149-01", "maladies", "Mal de gorge et fièvre", "unique", 1,
    "Quelle réalité anatomique se cache sous le mot angine ?",
    ["Inflammation amygdalo-pharyngée"],
    ["Origine virale le plus souvent", "Examen à l’abaisse-langue"],
    "Définition",
    "Le plus souvent, un virus en est responsable.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Inflammation amygdalo-pharyngée", "Infection du larynx", "Abcès dentaire", "Infection des sinus")))
C(Carte("v71-149-22", "149-01", "signes", "À l’abaisse-langue", "unique", 1,
    "Quels tissus inspecter chez un patient fébrile à la gorge douloureuse ?",
    ["Amygdales et pharynx"],
    ["Exsudat ou vésicules", "Ganglions sous l’angle de la mâchoire"],
    "Tissus",
    "Un exsudat ne prouve pas une origine bactérienne.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Amygdales et pharynx", "Trachée et cordes vocales", "Sinus et cavum", "Langue et gencives")))
C(Carte("v71-149-23", "149-01", "signes", "Avaler fait mal", "unique", 1,
    "Plainte dominante d’un patient atteint d’angine : laquelle ?",
    ["Odynophagie fébrile"],
    ["Ganglions sensibles", "Début rapide"],
    "Plainte",
    "La toux et le rhume orientent vers un virus.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Odynophagie fébrile", "Toux grasse", "Dysphonie isolée", "Hoquet")))
C(Carte("v71-149-24", "149-01", "signes", "Derrière le nez", "unique", 1,
    "Rhume banal de l’enfant : quel espace anatomique est infecté ?",
    ["Cavum"],
    ["Végétations", "Trompe d’Eustache voisine"],
    "Espace",
    "Sa proximité avec la trompe explique les otites.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Cavum", "Larynx", "Sinus frontal", "Trachée")))
C(Carte("v71-149-25", "149-01", "maladies", "Une gorge en feu", "unique", 2,
    "Territoire enflammé au cours d’une angine : lequel ?",
    ["Amygdales, voire oropharynx"],
    ["Voix conservée", "Ganglions du cou"],
    "Territoire",
    "La voix reste normale, car le larynx est respecté.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Amygdales, voire oropharynx", "Hypopharynx, voire œsophage", "Larynx, voire trachée", "Cavum, voire sinus")))
C(Carte("v71-149-26", "149-01", "biologie", "Un écouvillon avant l’ordonnance", "unique", 1,
    "Gorge rouge avec enduit, sans toux, ganglions sensibles : quel geste au cabinet ?",
    ["Test de diagnostic rapide du streptocoque"],
    ["Réponse en cinq minutes", "Score de McIsaac calculé"],
    "Geste",
    "Un résultat négatif évite un antibiotique inutile.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Test de diagnostic rapide du streptocoque", "Dosage des ASLO", "Hémogramme systématique", "Radiographie des sinus")))
C(Carte("v71-149-27", "149-06", "prises-en-charge", "Guéri, et après ?", "unique", 1,
    "Fin de traitement d’une angine bactérienne, patient sans plainte : quel examen prescrire ?",
    ["Aucun"],
    ["Portage sain possible", "Pas de complication"],
    "Contrôle",
    "Un prélèvement positif traduirait souvent un simple portage.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Aucun", "Prélèvement de gorge", "ASLO", "Bandelette urinaire")))
C(Carte("v71-149-28", "149-06", "seuils", "Trop jeune pour ce test", "unique", 1,
    "Gorge rouge d’un petit enfant : avant quel âge le streptotest est-il inutile ?",
    ["3 ans"],
    ["Origine virale avant", "Rhumatisme articulaire rare"],
    "Âge",
    "Avant, le streptocoque A est rarement en cause.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+3 ans", "10 mois", "9 ans", "12 ans")))
C(Carte("v71-149-29", "149-06", "biologie", "Un antécédent qui change tout", "unique", 3,
    "Ancien rhumatisme articulaire aigu, gorge blanche, test rapide négatif : que faire ?",
    ["Une culture"],
    ["Écouvillon envoyé au laboratoire", "Risque de valvulopathie"],
    "Suite",
    "Elle est plus sensible que le test rapide.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Une culture", "Un simple paracétamol", "Un scanner du cou", "Un dosage de la CRP")))
C(Carte("v71-149-30", "149-11", "prises-en-charge", "Bouche qui s’ouvre à peine", "unique", 1,
    "Trismus, luette déviée, voile bombé : quel geste avec les antibiotiques ?",
    ["Drainage chirurgical"],
    ["Ponction ou incision", "Soulagement rapide"],
    "Geste",
    "Une ponction suffit parfois.",
    ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Drainage chirurgical", "Amygdalectomie à froid", "Massage cervical", "Radiothérapie")))
C(Carte("v71-149-31", "149-11", "medicaments", "Couvrir streptocoques et anaérobies", "unique", 2,
    "Actif sur streptocoque A et anaérobies : quel antibiotique ?",
    ["Amoxicilline-acide clavulanique"],
    ["Streptocoque A et anaérobies", "10 jours environ"],
    "Antibiotique",
    "Il couvre streptocoques et anaérobies.",
    ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Amoxicilline-acide clavulanique", "Azithromycine", "Fosfomycine", "Ciprofloxacine")))
C(Carte("v71-149-32", "149-11", "germes", "Une veine infectée au cou", "unique", 3,
    "Angine, puis frissons, cou douloureux et abcès pulmonaires : quel germe ?",
    ["Fusobacterium necrophorum"],
    ["Syndrome de Lemierre", "Anaérobie"],
    "Germe",
    "C’est le syndrome de Lemierre.",
    ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Fusobacterium necrophorum", "Streptococcus pyogenes", "Epstein-Barr", "Haemophilus influenzae")))
C(Carte("v71-149-33", "149-12", "signes", "Un voile du palais bien regardé", "unique", 2,
    "Fausses membranes : quel aspect plaide pour la mononucléose plutôt que la diphtérie ?",
    ["Luette respectée"],
    ["Dépôt qui se décolle", "Adénopathies diffuses"],
    "Détail de gorge",
    "La diphtérie, elle, déborde sur la luette.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Luette respectée", "Luette recouverte", "Membranes adhérentes", "Extension vers le larynx")))
C(Carte("v71-149-34", "149-12", "medicaments", "Protéger le cœur et les nerfs", "unique", 2,
    "Diphtérie : que donner sans attendre pour prévenir la myocardite ?",
    ["Sérum antitoxine"],
    ["Urgence avant le résultat", "Associé à l’amoxicilline"],
    "Traitement",
    "L’antibiotique tue le bacille, pas ce qu’il a déjà libéré.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Sérum antitoxine", "Corticoïdes à forte dose", "Immunoglobulines polyvalentes", "Vaccin seul en rappel")))
C(Carte("v71-149-35", "149-12", "sante-publique", "De malade à voisin", "unique", 1,
    "Corynebacterium diphtheriae : par quoi se transmet-il surtout d’homme à homme ?",
    ["Gouttelettes respiratoires"],
    ["Toux, parole, éternuement", "Masque chirurgical pour le soignant"],
    "Transmission",
    "La forme cutanée se transmet, elle, par contact.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Gouttelettes respiratoires", "Eau de boisson souillée", "Piqûre de moustique", "Transfusion de sang")))
C(Carte("v71-149-36", "149-16", "germes", "Une angine de vacances", "unique", 2,
    "Herpangine d’août chez un enfant de 4 ans : quel virus ?",
    ["Coxsackie A"],
    ["Entérovirus", "Guérison en cinq jours"],
    "Virus",
    "Seul un traitement antalgique est utile.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Coxsackie A", "Rhinovirus", "Adénovirus 40", "Parvovirus B19")))
C(Carte("v71-149-37", "149-16", "germes", "Il refuse son biberon", "unique", 2,
    "Gingivostomatite aiguë fébrile à 2 ans : quel virus ?",
    ["HSV-1"],
    ["Primo-infection", "Aciclovir si vu tôt"],
    "Virus",
    "Il reste ensuite latent dans le ganglion trigéminal.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+HSV-1", "VZV", "HHV-8", "Norovirus")))
C(Carte("v71-149-38", "149-16", "maladies", "Paumes, plantes et langue", "unique", 1,
    "Petits éléments grisâtres des paumes et aphtes à la crèche : quelle maladie ?",
    ["Syndrome pieds-mains-bouche"],
    ["Coxsackie A16", "Contagieux et bénin"],
    "Maladie",
    "Une chute des ongles peut suivre.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Syndrome pieds-mains-bouche", "Varicelle", "Gale", "Maladie de Kawasaki")))
C(Carte("v71-149-39", "149-08", "prises-en-charge", "Retour en classe", "unique", 1,
    "Streptocoque A de la gorge : après combien de temps l’enfant retourne-t-il en classe ?",
    ["24 heures d’antibiotique"],
    ["Contagiosité vite supprimée", "Aucun contrôle nécessaire"],
    "Délai",
    "Sans traitement, la contagiosité dure une à trois semaines.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+24 heures d’antibiotique", "7 jours d’antibiotique", "48 heures d’apyrexie", "10 jours d’isolement")))
C(Carte("v71-149-40", "149-08", "signes", "Guérir tout seul", "unique", 1,
    "Angine bactérienne non traitée : quand la fièvre tombe-t-elle seule ?",
    ["3 à 4 jours"],
    ["Un jour gagné par l’antibiotique", "Complications rares"],
    "Durée",
    "L’antibiotique réduit surtout la contagiosité et la durée.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+3 à 4 jours", "12 heures", "3 semaines", "2 mois")))
C(Carte("v71-149-41", "149-08", "seuils", "Un point en moins", "unique", 2,
    "Quel âge rend une angine streptococcique improbable au score de Mac Isaac ?",
    ["45 ans"],
    ["Point retiré", "TDR souvent inutile"],
    "Âge",
    "Entre 3 et 14 ans, on ajoute au contraire un point.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+45 ans", "15 ans", "25 ans", "75 ans")))
C(Carte("v71-149-42", "149-10", "mecanismes", "Trois semaines après l’angine", "unique", 2,
    "Rhumatisme articulaire aigu, complication générale : quel mécanisme ?",
    ["Un mécanisme immunologique"],
    ["Mimétisme moléculaire", "Valves"],
    "Mécanisme",
    "La scarlatine, elle, est toxinique.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Un mécanisme immunologique", "Un mécanisme toxinique", "Un mécanisme embolique", "Un mécanisme allergique immédiat")))
C(Carte("v71-149-43", "149-10", "mecanismes", "La peau rouge du poison", "unique", 2,
    "Scarlatine, complication générale de l’angine : quel mécanisme ?",
    ["Un mécanisme toxinique"],
    ["Exanthème granité", "Langue framboisée"],
    "Mécanisme",
    "Le choc toxique passe par un superantigène.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Un mécanisme toxinique", "Un mécanisme immunologique", "Un mécanisme embolique", "Un mécanisme parasitaire")))
C(Carte("v71-149-44", "149-10", "mecanismes", "L’activation en masse", "unique", 3,
    "Choc toxique streptococcique : quel mécanisme ?",
    ["Un superantigène"],
    ["Lymphocytes T", "Clindamycine"],
    "Mécanisme",
    "La clindamycine réduit la production de toxine.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Un superantigène", "Un anticorps bloquant", "Un complexe immun glomérulaire", "Un embole septique")))
C(Carte("v71-149-45", "149-07", "medicaments", "Quatre jours au lieu de six", "unique", 2,
    "Angine à streptocoque A, allergie à la pénicilline seule : quel antibiotique ?",
    ["Céfuroxime-axétil, 4 jours"],
    ["TDR positif", "Céphalosporine"],
    "Antibiotique",
    "L’azithromycine est réservée aux contre-indications à toutes les bêtalactamines.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Céfuroxime-axétil, 4 jours", "Amoxicilline, 6 jours", "Ciprofloxacine, 7 jours", "Doxycycline, 10 jours")))
C(Carte("v71-149-46", "149-07", "prises-en-charge", "Une gorge, un cœur", "unique", 1,
    "Angine à streptocoque A : que prévient l’antibiotique ?",
    ["Le rhumatisme articulaire aigu"],
    ["Cardite", "Bouillaud"],
    "Complication",
    "Il réduit aussi la contagion et la durée des symptômes.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Le rhumatisme articulaire aigu", "Le lupus", "La polyarthrite rhumatoïde", "La goutte")))
C(Carte("v71-149-47", "149-15", "medicaments", "Laisser passer l’été", "unique", 6,
    "Fièvre, vésicules du voile chez un enfant de 3 ans : quelle ordonnance ?",
    ["Un traitement symptomatique"],
    ["Coxsackie A", "Boissons fraîches"],
    "Ordonnance",
    "Guérison spontanée en moins d’une semaine.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Un traitement symptomatique", "Un antibiotique", "Un antiviral", "Un antifongique")))
C(Carte("v71-149-48", "149-05", "seuils", "Un sur sept", "unique", 6,
    "Angine de l’adulte : quelle proportion de tests rapides reviennent positifs ?",
    ["Environ 15 %"],
    ["Streptocoque", "Deux fois plus chez l’enfant"],
    "Proportion",
    "La plupart des angines sont donc virales.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Environ 15 %", "Environ 1 %", "Environ 50 %", "Environ 80 %")))
C(Carte("v71-149-49", "149-07", "medicaments", "Six jours, deux prises", "unique", 7,
    "Traitement de six jours d’une angine pédiatrique à SGA : quelle dose quotidienne ?",
    ["50 mg/kg"],
    ["Deux prises", "Sans dépasser 2 g"],
    "Dose",
    "L’amoxicilline seule suffit, sans acide clavulanique.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+50 mg/kg", "10 mg/kg", "200 mg/kg", "300 mg/kg")))
C(Carte("v71-149-50", "149-20", "etiologies", "Une gorge nécrotique, un frottis", "unique", 6,
    "Angine nécrotique et purpura : quelle cause l’hémogramme cherche-t-il ?",
    ["Hémopathie"],
    ["Neutropénie", "Blastes"],
    "Cause",
    "Une leucémie aiguë peut débuter ainsi.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Hémopathie", "Mononucléose", "Diphtérie", "Syphilis")))
C(Carte("v71-149-51", "149-13", "complications", "Une amygdale contre l’autre", "unique", 4,
    "Mononucléose à grosses amygdales : quelle complication mécanique immédiate ?",
    ["Obstruction des voies aériennes"],
    ["Corticothérapie courte", "Voix couverte"],
    "Complication",
    "La rupture splénique est l’autre urgence.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Obstruction des voies aériennes", "Sténose de l’œsophage", "Compression du nerf facial", "Luxation de la mandibule")))
C(Carte("v71-149-52", "149-23", "biologie", "Une amygdale creusée", "unique", 5,
    "Angine ulcéreuse unilatérale : quelle sérologie demander ?",
    ["Sérologie syphilis"],
    ["Avec l’hémogramme", "Chancre de l’amygdale"],
    "Sérologie",
    "L’hémogramme cherche une leucémie ou une agranulocytose.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Sérologie syphilis", "Sérologie Lyme", "Sérologie toxocarose", "Sérologie rougeole")))
C(Carte("v71-149-53", "149-09", "medicaments", "Une demande fréquente", "unique", 4,
    "Angine très douloureuse : que penser d’une cure courte de prednisolone ?",
    ["Pas d’indication"],
    ["Paracétamol", "Rapport bénéfice-risque"],
    "Avis",
    "Le paracétamol soulage sans masquer une complication.",
    ("SPILF-SFP-GPIP 2021 · Antibiothérapie des infections ORL", "https://www.infectiologie.com"), saisie=unique("+Pas d’indication", "Traitement de référence", "Recommandée chez l’enfant", "Réservée au test positif")))
C(Carte("v71-149-54", "149-12", "maladies", "Une ordonnance révélatrice", "unique", 6,
    "Angine, amoxicilline, puis éruption diffuse : quelle maladie était en cause ?",
    ["Mononucléose infectieuse"],
    ["Splénomégalie", "Lymphocytes hyperbasophiles"],
    "Maladie",
    "Ce n’est pas une vraie allergie à la pénicilline.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Mononucléose infectieuse", "Scarlatine", "Rubéole", "Maladie de Kawasaki")))
C(Carte("v71-149-55", "149-18", "germes", "Gencives en feu", "unique", 3,
    "Angine vésiculeuse avec gingivostomatite : quel agent ?",
    ["L’herpès simplex"],
    ["Lésions en bouquet", "Primo-infection"],
    "Agent",
    "Les coxsackies touchent surtout le voile du palais.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+L’herpès simplex", "Le streptocoque A", "Le virus d’Epstein-Barr", "Le Fusobacterium")))
