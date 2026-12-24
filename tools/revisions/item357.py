"""Item 357 · Péritonite aiguë chez l’enfant et chez l’adulte."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CDU = ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org")
SFAR = ("SFAR-SPILF · Prise en charge des infections intra-abdominales, recommandations 2014", "https://sfar.org")
PED = ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr")

LOT = Lot(items=[357], theme={357: "gastro"}, icone={357: "urgent"}, etiquette={357: "Péritonite"})
C = LOT.cartes.append

C(Carte("peri-def", "357-01", "maladies", "Définition de la péritonite", "truefalse", 1,
    "Péritonite aiguë : vrai ou faux ?",
    ["Inflammation aiguë du péritoine, urgence médicochirurgicale, mortalité élevée"],
    ["Sepsis", "Chirurgie"],
    "Définition",
    "La péritonite aiguë est une inflammation aiguë du péritoine, le plus souvent infectieuse (bactérienne), généralisée ou localisée. C’est une urgence médicochirurgicale : la mortalité des péritonites généralisées reste de l’ordre de 10 à 20 %, davantage en cas de choc septique, de terrain fragile ou de péritonite postopératoire.",
    CDU, saisie=vrai_faux("V C’est une urgence médicochirurgicale | C’est une pathologie relevant d’une consultation programmée", "V Elle est le plus souvent infectieuse | Elle est le plus souvent aseptique", "F La mortalité est négligeable | La mortalité est élevée", "F Le traitement antibiotique peut attendre le scanner du lendemain | Le traitement antibiotique n’attend pas l’imagerie")))
C(Carte("peri-categories", "357-02", "mecanismes", "Trois catégories de péritonites", "match", 2,
    "Associe chaque catégorie de péritonite à son exemple.",
    ["Primaire : ILA du cirrhotique ; secondaire : perforation ; tertiaire : persistante après traitement"],
    ["Classification de Hambourg", "Monomicrobienne"],
    "Catégories",
    "Péritonite primaire : sans brèche digestive, monomicrobienne, par voie hématogène ou translocation (infection du liquide d’ascite du cirrhotique, péritonite à pneumocoque de l’enfant) : traitement médical. Péritonite secondaire (90 %) : perforation ou diffusion d’un foyer intra-abdominal, polymicrobienne, y compris postopératoire (désunion anastomotique) : traitement chirurgical. Péritonite tertiaire : infection persistante ou récidivante malgré un traitement bien conduit, germes résistants, patient de réanimation.",
    CDU, saisie=appariement(("Péritonite primaire", "Infection du liquide d’ascite du cirrhotique"), ("Péritonite secondaire", "Perforation d’ulcère duodénal"), ("Péritonite tertiaire", "Infection persistante malgré un traitement adapté"))))
C(Carte("peri-clinique", "357-03", "signes", "Signes cliniques de péritonite", "multi", 1,
    "Signes cliniques d’une péritonite généralisée de l’adulte ?",
    ["Douleur intense, contracture généralisée, fièvre, douleur au toucher rectal"],
    ["Ventre de bois", "Cri du Douglas"],
    "Clinique",
    "Signes fonctionnels : douleur abdominale intense, brutale ou progressive, d’abord localisée puis diffuse, vomissements, arrêt du transit. Signes généraux : fièvre, tachycardie, signes de sepsis. Examen : contracture abdominale généralisée, douloureuse, permanente, invincible (« ventre de bois »), ou défense ; toucher rectal douloureux (cri du Douglas) ; abolition des bruits hydroaériques. Le diagnostic est clinique.",
    CDU, saisie=multiple("+Contracture abdominale invincible", "+Toucher rectal douloureux", "+Fièvre et tachycardie", "+Vomissements", "Abdomen souple et indolore", "Hyperpéristaltisme")))
C(Carte("peri-causes-adulte", "357-04", "etiologies", "Trois principales causes chez l’adulte", "multi", 1,
    "Trois principales causes de péritonite secondaire chez l’adulte ?",
    ["Appendicite, ulcère perforé, sigmoïdite diverticulaire perforée"],
    ["Pneumopéritoine", "Fosse iliaque"],
    "Étiologies",
    "Les trois principales causes de péritonite chez l’adulte sont l’appendicite compliquée (perforée), la perforation d’ulcère gastroduodénal (début brutal, pneumopéritoine, AINS) et la sigmoïdite diverticulaire perforée (sujet plus âgé, fosse iliaque gauche). Autres : perforation colique sur tumeur ou occlusion, cholécystite gangréneuse, infarctus mésentérique, salpingite, péritonite postopératoire.",
    CDU, saisie=multiple("+Appendicite perforée", "+Ulcère gastroduodénal perforé", "+Sigmoïdite diverticulaire perforée", "Pancréatite œdémateuse", "Perforation utérine", "Gastroentérite virale")))
C(Carte("peri-enfant-signes", "357-05", "signes", "Péritonite de l’enfant", "truefalse", 2,
    "Péritonite de l’enfant : vrai ou faux ?",
    ["Tableau souvent trompeur : diarrhée, fièvre, altération ; défense plus que contracture"],
    ["Nourrisson", "Faciès"],
    "Enfant",
    "Chez l’enfant, la péritonite (surtout appendiculaire) est souvent trompeuse : douleur moins localisée, fièvre élevée, vomissements, diarrhée (péritonite pelvienne) faisant évoquer une gastroentérite, altération de l’état général, faciès toxique, refus de marcher ou boiterie (psoïtis). La contracture est moins franche que chez l’adulte, une défense est plus fréquente. Le jeune enfant s’exprime mal : risque de retard diagnostique et de formes évoluées.",
    PED, saisie=vrai_faux("V Une diarrhée peut faire évoquer à tort une gastroentérite | Une diarrhée exclut une péritonite", "V La défense est plus fréquente que la contracture franche | La contracture franche est plus fréquente que la défense", "F La péritonite est exceptionnelle chez l’enfant | La péritonite n’est pas exceptionnelle chez l’enfant", "V Le retard diagnostique est fréquent chez le jeune enfant | Le diagnostic est le plus souvent immédiat chez le jeune enfant")))
C(Carte("peri-enfant-causes", "357-06", "etiologies", "Causes de péritonite chez l’enfant", "single", 1,
    "Première cause de péritonite chez l’enfant ?",
    ["Appendicite aiguë perforée"],
    ["Diverticule de Meckel", "Pneumocoque"],
    "Étiologies",
    "Chez l’enfant, la péritonite est avant tout appendiculaire. Autres causes : diverticulite de Meckel, invagination intestinale ou volvulus négligés avec nécrose, perforation traumatique, péritonite primaire à pneumocoque (syndrome néphrotique) ; chez le nouveau-né : entérocolite ulcéronécrosante, perforations digestives. L’ulcère perforé et la sigmoïdite sont exceptionnels à cet âge.",
    PED, saisie=unique("+Appendicite aiguë perforée", "Sigmoïdite diverticulaire", "Ulcère duodénal perforé", "Cholécystite")))
C(Carte("peri-asthenique", "357-07", "maladies", "Péritonite asthénique", "multi", 3,
    "Terrains favorisant une péritonite asthénique, sans contracture ?",
    ["Sujet âgé, immunodépression, corticothérapie, patient sédaté ou en réanimation"],
    ["Pauci-symptomatique", "Scanner"],
    "Péritonite asthénique",
    "La péritonite asthénique est une forme pauci-symptomatique, sans contracture ni défense franche, avec météorisme, troubles du transit, altération de l’état général, confusion ou défaillance d’organe d’emblée. Terrains favorisants : âge avancé, immunodépression (chimiothérapie, immunosuppresseurs), corticothérapie, patients sédatés ou en réanimation, ainsi que les traitements antalgiques puissants. Elle impose un scanner abdominal au moindre doute.",
    CDU, saisie=multiple("+Âge de 90 ans", "+Corticothérapie au long cours", "+Chimiothérapie en cours", "+Patient sédaté en réanimation", "Sportif de 25 ans", "Grossesse au premier trimestre")))
C(Carte("peri-gravite", "357-08", "signes", "Critères de gravité d’une péritonite", "multi", 1,
    "Critères de gravité d’une péritonite ?",
    ["Choc septique, défaillance d’organe, terrain fragile, péritonite postopératoire ou stercorale"],
    ["Hypoperfusion", "Réanimation"],
    "Gravité",
    "Gravité : signes de sepsis et de choc septique (hypotension, marbrures, lactates élevés), défaillances d’organes (oligurie, confusion, détresse respiratoire, troubles de coagulation), terrain (âge, comorbidités, immunodépression, dénutrition), péritonite stercorale (colique) ou postopératoire, délai de prise en charge supérieur à 24 heures. Ils imposent réanimation pré, per et postopératoire.",
    CDU, saisie=multiple("+Hypotension malgré le remplissage", "+Lactates à 5 mmol/L", "+Péritonite postopératoire", "+Péritonite stercorale", "Fièvre à 38 °C isolée", "Douleur localisée en fosse iliaque droite")))
C(Carte("peri-bio", "357-09", "biologie", "Biologie devant une péritonite", "multi", 1,
    "Examens biologiques devant une suspicion de péritonite ?",
    ["Hémogramme, CRP, ionogramme, créatinine, lactates, lipase, hémocultures, groupe, β-hCG"],
    ["Bilan préopératoire", "Gravité"],
    "Biologie",
    "La biologie ne fait pas le diagnostic (clinique) mais évalue le retentissement et prépare l’intervention : hémogramme (hyperleucocytose), CRP, ionogramme, urée et créatinine, bilan hépatique, lipase (diagnostic différentiel de pancréatite), lactates et gaz du sang si sepsis, bilan d’hémostase, groupe sanguin et RAI, hémocultures si fièvre, β-hCG chez la femme en âge de procréer.",
    SFAR, saisie=multiple("+Lactates", "+Hémocultures", "+Lipasémie", "+β-hCG chez une femme jeune", "Dosage de la TSH", "Sérologie de Lyme")))
C(Carte("peri-imagerie", "357-10", "imagerie", "Imagerie devant une suspicion de péritonite", "single", 1,
    "Imagerie de référence chez l’adulte stable suspect de péritonite ?",
    ["Scanner abdominopelvien injecté"],
    ["ASP abandonné", "Ne pas retarder"],
    "Imagerie",
    "Chez l’adulte stable, le scanner abdominopelvien avec injection est l’examen de référence : il confirme la péritonite, recherche un pneumopéritoine et oriente vers la cause. L’abdomen sans préparation n’est plus recommandé. En cas de choc ou de diagnostic clinique évident, l’imagerie ne doit pas retarder la chirurgie. L’échographie est utile chez l’enfant et la femme enceinte.",
    CDU, saisie=unique("+Scanner abdominopelvien injecté", "Abdomen sans préparation", "IRM abdominale", "Échographie cardiaque transthoracique")))
C(Carte("peri-enfant-examens", "357-11", "imagerie", "Examens complémentaires chez l’enfant", "truefalse", 2,
    "Examens complémentaires chez l’enfant suspect de péritonite : vrai ou faux ?",
    ["Échographie en première intention ; biologie peu spécifique ; ne pas retarder la chirurgie"],
    ["Irradiation", "Opérateur-dépendant"],
    "Enfant",
    "Chez l’enfant, l’échographie abdominale est l’examen de première intention (non irradiante) : épanchement, appendice pathologique, abcès ; elle est opérateur-dépendant et peut être gênée par l’iléus. Le scanner est réservé aux doutes persistants (irradiation). Hyperleucocytose et CRP sont peu spécifiques et une biologie normale n’élimine pas une appendicite. Un tableau clinique évident ne justifie pas d’attendre l’imagerie.",
    PED, saisie=vrai_faux("V L’échographie est l’examen de première intention | Le scanner est l’examen de première intention", "V Une CRP normale n’élimine pas une appendicite | Une CRP normale élimine une appendicite", "F Le scanner est systématique avant toute chirurgie | Le scanner n’est pas systématique avant la chirurgie", "V L’échographie est opérateur-dépendant | L’échographie est indépendante de l’opérateur")))
C(Carte("peri-tdm", "357-12", "imagerie", "Signes scanographiques de péritonite", "multi", 3,
    "Trois signes scanographiques principaux de péritonite ?",
    ["Pneumopéritoine, épanchement intrapéritonéal, rehaussement du péritoine"],
    ["Perforation", "Abcès"],
    "Scanner",
    "Signes principaux : pneumopéritoine (bulles d’air extradigestives, perforation d’organe creux), épanchement liquidien intrapéritonéal (cloisonné, abcès), épaississement et rehaussement du péritoine. S’y ajoutent des signes de la cause : appendice épaissi, diverticulite, épaississement pariétal, iléus réflexe.",
    CDU, saisie=multiple("+Pneumopéritoine", "+Épanchement liquidien intrapéritonéal", "+Épaississement et rehaussement du péritoine", "Calcifications pancréatiques", "Lithiase rénale", "Hernie hiatale")))
C(Carte("peri-pec", "357-13", "prises-en-charge", "Prise en charge d’une péritonite secondaire", "order", 1,
    "Classe la prise en charge d’une péritonite secondaire.",
    ["Réanimation, antibiothérapie probabiliste urgente, chirurgie : prélèvements, traitement de la cause, lavage"],
    ["Céphalosporine + métronidazole", "Choc"],
    "Traitement",
    "Péritonite secondaire : réanimation (remplissage, correction des défaillances), antibiothérapie probabiliste urgente active sur entérobactéries et anaérobies (par exemple céfotaxime ou ceftriaxone et métronidazole, ou amoxicilline-acide clavulanique avec gentamicine selon le terrain ; élargie pour les péritonites nosocomiales), dans l’heure en cas de choc septique, puis chirurgie en urgence (cœlioscopie ou laparotomie) : prélèvements bactériologiques, traitement de la cause, lavage abondant de la cavité, drainage selon le cas. Antibiothérapie courte (environ 4 jours) si contrôle de la source.",
    SFAR, saisie=ordre("Réanimation hémodynamique", "Antibiothérapie probabiliste", "Chirurgie en urgence", "Prélèvements peropératoires", "Traitement de la cause et lavage")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "peri-enfant-causes": "edn-357-06-v58",
    "peri-def": "lot-357-01",
    "peri-categories": "lot-357-02",
    "peri-clinique": "lot-357-03",
    "peri-causes-adulte": "lot-357-04",
    "peri-enfant-signes": "lot-357-05",
    "peri-asthenique": "lot-357-07",
    "peri-gravite": "lot-357-08",
    "peri-bio": "lot-357-09",
    "peri-imagerie": "lot-357-10",
    "peri-enfant-examens": "lot-357-11",
    "peri-tdm": "lot-357-12",
    "peri-pec": "lot-357-13"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("peri-v-grav", "357-08", "complications", "Gravité d’une péritonite", "single", 6,
    "Péritonite, PA 80/40 malgré remplissage, lactates à 5. Situation ?",
    ["Choc septique"],
    ["Vasopresseur", "Hypoperfusion", "Défaillance"],
    "Réfractaire",
    "Critères de gravité : choc septique (hypotension nécessitant des vasopresseurs, lactates > 2 malgré remplissage), défaillance d’organe, terrain fragile (âge, comorbidités), péritonite postopératoire ou stercorale, retard de prise en charge. Réanimation et chirurgie urgente.",
    SFAR, saisie=unique("+Choc septique", "Choc hémorragique", "Sepsis simple", "Douleur abdominale")))
C(Carte("peri-v-clin", "357-03", "signes", "Clinique de la péritonite", "truefalse", 5,
    "Clinique d’une péritonite généralisée : vrai ou faux ?",
    ["Douleur, contracture, fièvre, TR douloureux"],
    ["Ventre de bois", "Cul-de-sac", "Terrain"],
    "Abdomen aigu",
    "Péritonite généralisée : douleur abdominale intense, contracture permanente, généralisée et douloureuse (ventre de bois), fièvre, toucher rectal douloureux, iléus. Chez le sujet âgé ou immunodéprimé, la contracture est souvent absente (simple défense) : tableau trompeur.",
    CDU, saisie=vrai_faux("V La contracture est permanente et douloureuse | La contracture est intermittente et indolore",
                          "V Le toucher rectal peut être douloureux | Le toucher rectal est indolore dans la péritonite",
                          "F La contracture est nette chez le sujet âgé | La contracture manque souvent chez le sujet âgé")))
C(Carte("peri-v-enfant", "357-05", "signes", "Péritonite de l’enfant", "single", 6,
    "Jeune enfant, fièvre, diarrhée, altération de l’état général : piège à évoquer ?",
    ["Péritonite appendiculaire"],
    ["Trompeur", "Défense", "Fosse iliaque"],
    "Diarrhée trompeuse",
    "Chez l’enfant, la péritonite (souvent appendiculaire) est trompeuse : fièvre, diarrhée, vomissements, altération de l’état général, défense plus que contracture. Le jeune enfant consulte souvent tard, au stade de péritonite. Échographie en première intention.",
    PED, saisie=unique("+Péritonite appendiculaire", "Gastro-entérite virale simple", "Invagination", "Constipation")))
C(Carte("peri-v-bio", "357-09", "biologie", "Biologie d’une péritonite", "multi", 6,
    "Péritonite : examens biologiques avant le bloc ?",
    ["Groupe-RAI, lactates, hémocultures"],
    ["Bloc", "Hypoperfusion", "Bactériémie"],
    "Préopératoire",
    "Biologie : NFS, CRP, ionogramme, créatinine, bilan hépatique, lipase, lactates (gravité), hémocultures, groupe sanguin, Rhésus et RAI, hémostase. Prélèvements peropératoires du liquide péritonéal pour la bactériologie.",
    SFAR, saisie=multiple("+Groupe, Rhésus, RAI", "+Lactates", "+Hémocultures", "Troponine", "Sérologie Helicobacter")))
C(Carte("peri-v-img", "357-10", "imagerie", "Imagerie de la péritonite", "single", 6,
    "Suspicion d’ulcère perforé : signe recherché au scanner ?",
    ["Pneumopéritoine"],
    ["Air libre", "Croissant", "Sous-diaphragmatique"],
    "Gaz hors du tube",
    "Scanner abdominopelvien injecté chez l’adulte stable : épanchement, pneumopéritoine (perforation d’organe creux), cause (appendicite, sigmoïdite, ulcère). Le pneumopéritoine peut manquer. Chez l’enfant : échographie. Pas d’imagerie si elle retarde une chirurgie évidente chez un patient instable.",
    CDU, saisie=unique("+Pneumopéritoine", "Aérocolie", "Calcifications pancréatiques", "Iléus biliaire")))
C(Carte("peri-v-causes", "357-04", "etiologies", "Causes de péritonite", "single", 5,
    "Péritonite à 70 ans, fièvre, douleur initiale en fosse iliaque gauche. Cause ?",
    ["Sigmoïdite perforée"],
    ["Diverticules", "Côlon gauche", "Hinchey"],
    "Âge et siège",
    "Trois principales causes de péritonite secondaire chez l’adulte : appendicite perforée, ulcère gastroduodénal perforé, sigmoïdite diverticulaire perforée. Le siège initial de la douleur et le terrain orientent.",
    CDU, saisie=unique("+Sigmoïdite perforée", "Appendicite rétrocæcale", "Ulcère duodénal perforé", "Cholécystite")))
C(Carte("peri-w-grav-terrain", "357-08", "signes", "Gravité d’une péritonite", "single", 6,
    "Péritonite : forme de plus mauvais pronostic ?",
    ["Péritonite postopératoire"],
    ["Germes hospitaliers", "Retard", "Réintervention"],
    "Diagnostic tardif",
    "Critères de gravité : choc septique, défaillances d’organe, terrain fragile, péritonite postopératoire (diagnostic tardif, germes résistants), péritonite stercorale.",
    SFAR, saisie=unique("+Péritonite postopératoire", "Péritonite appendiculaire", "Ulcère perforé", "Pelvipéritonite")))
C(Carte("peri-w-clin-tr", "357-03", "signes", "Clinique d’une péritonite", "single", 6,
    "Péritonite : résultat attendu du toucher rectal ?",
    ["Cri du Douglas"],
    ["Cul-de-sac", "Douleur", "Pelvien"],
    "Douleur pelvienne",
    "Péritonite généralisée : douleur intense, contracture abdominale (ventre de bois), fièvre, toucher rectal très douloureux (cri du Douglas), iléus réflexe.",
    CDU, saisie=unique("+Cri du Douglas", "Ampoule pleine", "Méléna", "Fécalome")))
C(Carte("peri-w-enf-defense", "357-05", "signes", "Péritonite de l’enfant", "single", 6,
    "Péritonite de l’enfant : signe abdominal plus fréquent que la contracture ?",
    ["Défense"],
    ["Palpation", "Musculature", "Âge"],
    "Paroi",
    "Chez l’enfant, la péritonite (souvent appendiculaire) est trompeuse : diarrhée, fièvre, altération de l’état général ; la défense est plus fréquente que la contracture.",
    PED, saisie=unique("+Défense", "Ascite", "Masse", "Ballonnement")))
C(Carte("peri-w-bio-lip", "357-09", "biologie", "Biologie d’une péritonite", "single", 6,
    "Suspicion de péritonite : dosage pour écarter une pancréatite ?",
    ["Lipase"],
    ["Pancréas", "Enzyme", "Amylase"],
    "Diagnostic différentiel",
    "Bilan d’une péritonite : NFS, CRP, ionogramme, créatinine, lactates, lipase (pancréatite), bilan hépatique, hémocultures, groupe-RAI, hémostase.",
    CDU, saisie=unique("+Lipase", "Troponine", "TSH", "Ammoniémie")))
C(Carte("peri-w-img-instable", "357-10", "imagerie", "Imagerie d’une péritonite", "single", 6,
    "Péritonite avec choc septique : place du scanner avant chirurgie ?",
    ["Ne doit pas retarder"],
    ["Bloc", "Stabilité", "Urgence"],
    "Priorité chirurgicale",
    "Chez un patient instable avec péritonite clinique évidente, la chirurgie ne doit pas être retardée par l’imagerie. Chez le patient stable, le scanner injecté précise la cause.",
    SFAR, saisie=unique("+Ne doit pas retarder", "Prioritaire sur l’incision chirurgicale", "Remplacé par l’ASP", "Contre-indiqué")))
C(Carte("peri-w-cause-ulc", "357-04", "etiologies", "Causes de péritonite", "single", 6,
    "Douleur épigastrique brutale en coup de poignard, contracture, sous AINS : cause ?",
    ["Ulcère perforé"],
    ["Pneumopéritoine", "Estomac", "Brutal"],
    "Perforation",
    "Les trois principales causes de péritonite de l’adulte : appendicite, ulcère gastroduodénal perforé, sigmoïdite diverticulaire perforée.",
    CDU, saisie=unique("+Ulcère perforé", "Appendicite", "Sigmoïdite", "Cholécystite aiguë lithiasique")))
C(Carte("peri-w-def-types", "357-01", "maladies", "Définition de la péritonite", "single", 6,
    "Péritonite par infection d’ascite sans perforation digestive : type ?",
    ["Primaire"],
    ["Cirrhose", "Ascite", "Sans lésion"],
    "Infection spontanée",
    "Péritonite primaire : infection sans lésion digestive (infection spontanée du liquide d’ascite). Secondaire : perforation ou diffusion d’un foyer (la plus fréquente). Tertiaire : persistante malgré le traitement.",
    SFAR, saisie=unique("+Primaire", "Secondaire", "Tertiaire", "Postopératoire")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("peri-z-gr1", "357-08", "signes", "Critères de gravité", "truefalse", 5,
    "Gravité d’une péritonite : vrai ou faux ?",
    ["Vrai"],
    ["Délai", "Amines", "Coagulation"],
    "Gravité",
    "Critères de gravité : choc septique (hypotension nécessitant des vasopresseurs), défaillance d’organe (détresse respiratoire, insuffisance rénale, troubles de coagulation), terrain fragile, péritonite postopératoire, retard de prise en charge supérieur à 24 heures. Ils imposent réanimation pré et postopératoire.",
    SFAR, saisie=vrai_faux("V Un retard de plus de 24 h est un facteur de gravité | Un retard de plus de 24 h est sans conséquence",
                           "V Le recours aux vasopresseurs signe un choc septique | Le recours aux vasopresseurs est un signe rassurant",
                           "V La péritonite postopératoire est de mauvais pronostic | La péritonite postopératoire est bénigne")))
C(Carte("peri-z-gr2", "357-08", "prises-en-charge", "Prise en charge grave", "order", 5,
    "Péritonite avec choc septique : ordre de la prise en charge ?",
    ["Réanimation et hémocultures", "Antibiothérapie probabiliste", "Chirurgie"],
    ["Stabiliser", "Antibiotique", "Source"],
    "Séquence",
    "Réanimation (remplissage, vasopresseurs) et hémocultures, antibiothérapie probabiliste immédiate, puis contrôle chirurgical de la source le plus tôt possible.",
    SFAR, saisie=ordre("Remplissage et hémocultures", "Antibiothérapie probabiliste", "Intervention chirurgicale")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("peri-s-img1", "357-10", "imagerie", "ASP", "single", 5,
    "Suspicion de péritonite : place de l’abdomen sans préparation ?",
    ["Plus recommandé"],
    ["Scanner", "Pneumopéritoine", "Sensibilité"],
    "Imagerie",
    "L’abdomen sans préparation n’est plus recommandé : scanner abdominopelvien injecté chez l’adulte stable (pneumopéritoine, épanchement, cause) ; pas d’imagerie si elle retarde une chirurgie évidente chez un patient instable ; échographie chez l’enfant.",
    CDU, saisie=unique("+Plus recommandé", "Examen de référence", "Indispensable avant chirurgie", "À répéter chaque 6 h")))
C(Carte("peri-s-img2", "357-10", "imagerie", "Enfant", "single", 5,
    "Enfant suspect d’appendicite compliquée : imagerie de première intention ?",
    ["Échographie abdominale"],
    ["Irradiation", "Ultrasons", "Pédiatrie"],
    "Imagerie",
    "Chez l’enfant, l’échographie est l’imagerie de première intention (pas d’irradiation) ; scanner si doute ou complication.",
    PED, saisie=unique("+Échographie abdominale", "Scanner thoracique", "IRM cérébrale", "Scintigraphie osseuse au technétium")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("peri-j-cau1", "357-04", "etiologies", "Péritonite : appendicite", "single", 5,
    "Péritonite chez un adulte jeune, douleur ayant migré en fosse iliaque droite : cause ?",
    ["Appendicite perforée"],
    ["Contracture", "Sujet jeune"],
    "Orientation",
    "Les trois principales causes de péritonite secondaire de l’adulte : appendicite (sujet jeune, fosse iliaque droite), ulcère gastroduodénal perforé (douleur épigastrique brutale, AINS) et sigmoïdite diverticulaire perforée (sujet âgé, fosse iliaque gauche).",
    CDU, saisie=unique("+Appendicite perforée", "Ulcère duodénal perforé", "Sigmoïdite diverticulaire perforée", "Cholécystite gangréneuse")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("peri-g-bio1", "357-09", "biologie", "Péritonite : gravité", "single", 5,
    "Péritonite : examen biologique évaluant l’hypoperfusion tissulaire ?",
    ["Lactatémie"],
    ["Sepsis", "Perfusion"],
    "Gravité",
    "Suspicion de péritonite : NFS, CRP, ionogramme, créatinine, bilan hépatique et lipase (diagnostic différentiel), lactates (gravité), hémocultures, groupe-RAI et hémostase avant le bloc.",
    CDU, saisie=unique("+Lactatémie", "Lipasémie", "Procalcitonine", "Bilirubinémie")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("peri-f-cli1", "357-03", "signes", "Péritonite : auscultation", "single", 5,
    "Péritonite généralisée : donnée de l’auscultation abdominale ?",
    ["Silence abdominal"],
    ["Iléus", "Bruits"],
    "Examen",
    "Péritonite : douleur intense d’abord localisée puis généralisée, contracture (ventre de bois), fièvre, vomissements, arrêt du transit, abolition des bruits hydroaériques (iléus réflexe), toucher rectal douloureux (cri du Douglas).",
    CDU, saisie=unique("+Silence abdominal", "Bruits métalliques", "Souffle abdominal", "Clapotage")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("peri-e-mort1", "357-01", "seuils", "Péritonite : mortalité", "single", 4,
    "Péritonite généralisée : mortalité approximative ?",
    ["10 à 20 %"],
    ["Choc", "Terrain", "Gravité"],
    "Mortalité",
    "La mortalité des péritonites généralisées reste de l’ordre de 10 à 20 %, davantage en cas de choc septique ; péritonite primaire : infection spontanée du liquide d’ascite.",
    SFAR, saisie=unique("+10 à 20 %", "Moins de 1 %", "60 à 80 %", "Environ 2 %")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("peri-b-pec1", "357-13", "prises-en-charge", "Péritonite communautaire", "single", 4,
    "Péritonite secondaire communautaire : antibiothérapie ?",
    ["Céfotaxime + métronidazole"],
    ["Anaérobies", "Entérobactéries"],
    "Molécule",
    "Péritonite secondaire : correction des défaillances, antibiothérapie dans l’heure en cas de choc septique (céfotaxime ou ceftriaxone + métronidazole, ou amoxicilline-acide clavulanique avec gentamicine selon le terrain ; élargie pour les péritonites nosocomiales), chirurgie en urgence : traitement de la cause et lavage abondant de la cavité, prélèvements.",
    SFAR, saisie=unique("+Céfotaxime + métronidazole", "Amoxicilline orale", "Vancomycine", "Fluconazole")))
C(Carte("peri-b-pec2", "357-13", "prises-en-charge", "Chirurgie de la péritonite", "multiple", 4,
    "Péritonite secondaire : temps chirurgicaux ?",
    ["Traitement de la cause", "Lavage abondant", "Prélèvements bactériologiques"],
    ["Urgence", "Cavité"],
    "Chirurgie",
    "Chirurgie en urgence : traitement de la cause (suture, résection), lavage abondant de la cavité péritonéale, prélèvements bactériologiques, drainage.",
    CDU, saisie=multiple("+Traitement de la cause", "+Lavage abondant", "+Prélèvements bactériologiques", "Attendre 48 h d’antibiotiques", "Ponction écho-guidée")))
C(Carte("peri-b-pec3", "357-13", "prises-en-charge", "Antibiothérapie et choc", "single", 5,
    "Péritonite avec choc septique : délai d’antibiothérapie ?",
    ["Dans l’heure"],
    ["Sepsis", "Urgence"],
    "Délai",
    "En cas de choc septique, l’antibiothérapie probabiliste est débutée dans l’heure, avant la chirurgie.",
    SFAR, saisie=unique("+Dans l’heure", "Après le bloc", "Dans les 24 heures", "Après les cultures")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("peri-n-ast1", "357-07", "maladies", "Péritonite asthénique", "multiple", 5,
    "Péritonite asthénique : terrains favorisants ?",
    ["Sujet âgé", "Corticoïdes", "Immunodépression", "Antalgiques puissants"],
    ["Pauci-symptomatique", "Défense"],
    "Terrains",
    "La péritonite asthénique est une forme pauci-symptomatique, sans contracture ni défense franche, révélée par une altération de l’état général, un syndrome occlusif ou une défaillance d’organe d’emblée. Facteurs : sujet âgé, corticothérapie, immunodépression, ainsi que les traitements antalgiques puissants. Elle impose un scanner abdominal au moindre doute.",
    CDU, saisie=multiple("+Sujet âgé", "+Corticoïdes", "+Immunodépression", "+Antalgiques puissants", "Grossesse au 1er trimestre", "Activité sportive")))
C(Carte("peri-n-ast2", "357-07", "imagerie", "Diagnostic de la péritonite asthénique", "single", 5,
    "Sujet âgé sous corticoïdes, AEG, abdomen souple : examen ?",
    ["Scanner abdominal"],
    ["Pneumopéritoine", "Doute"],
    "Examen",
    "La péritonite asthénique impose un scanner abdominal au moindre doute (pneumopéritoine, épanchement).",
    CDU, saisie=unique("+Scanner abdominal", "Abdomen sans préparation", "Coloscopie", "Échographie pelvienne")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("peri-m-ped1", "357-06", "etiologies", "Péritonites de l’enfant", "match", 5,
    "Associer contexte pédiatrique et péritonite",
    ["Associer"],
    ["Enfant", "Nouveau-né"],
    "Étiologies",
    "Appendicite (première cause), péritonite primaire à pneumocoque (syndrome néphrotique), diverticulite de Meckel, invagination intestinale ou volvulus négligés avec nécrose, entérocolite ulcéronécrosante du prématuré.",
    CDU, saisie=appariement(("Syndrome néphrotique", "Pneumocoque"), ("Prématuré", "Entérocolite ulcéronécrosante"), ("Diverticule iléal", "Meckel"), ("Grand enfant", "Appendicite"))))

# --- couverture 2026-12 (vague 16) ---
C(Carte("peri-r-sym1", "357-05", "signes", "Péritonite de l’enfant", "multiple", 4,
    "Péritonite de l’enfant : signes ?",
    ["Faciès toxique", "Refus de marcher", "Vomissements", "Altération de l’état général"],
    ["Fièvre", "Échographie"],
    "Clinique",
    "Altération de l’état général, faciès toxique, fièvre, vomissements, douleur moins localisée que chez l’adulte, refus de marcher, défense ou contracture souvent difficile à apprécier ; échographie en première intention.",
    PED, saisie=multiple("+Faciès toxique", "+Refus de marcher", "+Vomissements", "+Altération de l’état général", "Bradycardie", "Hypertension")))

# --- couverture 2026-12 (vague 17) ---

# --- couverture 2026-12 (vague 18) ---
C(Carte("peri-o-img1", "357-11", "imagerie", "Péritonite de l’enfant : imagerie", "truefalse", 4,
    "Examens devant une péritonite de l’enfant : vrai ou faux ?",
    ["Évaluer"],
    ["Échographie", "Iléus"],
    "Imagerie",
    "Échographie non irradiante en 1re intention (épanchement, appendice), parfois gênée par l’iléus ; scanner réservé aux doutes persistants ; hyperleucocytose et CRP peu spécifiques. Un tableau clinique évident ne justifie pas d’attendre l’imagerie.",
    PED, saisie=vrai_faux("V Échographie en première intention | Scanner en première intention", "V Iléus gênant l’échographie | Iléus facilitant l’échographie", "V Clinique évidente sans attente d’imagerie | Imagerie indispensable avant chirurgie")))
C(Carte("peri-o-img2", "357-11", "imagerie", "Scanner abdominal chez l’enfant", "unique", 3,
    "Douleur abdominale de l’enfant : place du scanner ?",
    ["Doute persistant après échographie"],
    ["Irradiation", "Appendicite"],
    "Scanner",
    "Chez l’enfant, l’échographie (non irradiante) est l’examen de 1re intention ; le scanner est réservé aux doutes persistants ou aux complications.",
    PED, saisie=unique("+Doute persistant après échographie", "Première intention chez chaque enfant", "Avant l’échographie", "Contre-indiqué avant 15 ans")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("peri-i-cat1", "357-02", "maladies", "Trois catégories de péritonites", "match", 4,
    "Catégorie de péritonite et exemple : appariez.",
    ["Appariement"],
    ["Hambourg", "Classification"],
    "Catégories",
    "Primaire : sans brèche digestive, par voie hématogène ou translocation (infection du liquide d’ascite, péritonite à pneumocoque de l’enfant). Secondaire : perforation ou diffusion d’un foyer intra-abdominal, y compris postopératoire (désunion anastomotique). Tertiaire : récidivante ou persistante malgré un traitement bien conduit, germes résistants, réanimation.",
    CDU, saisie=appariement(("Primaire", "Infection du liquide d’ascite"), ("Secondaire", "Perforation d’ulcère"), ("Tertiaire", "Persistance malgré un traitement adapté"), ("Postopératoire", "Désunion anastomotique"))))
C(Carte("peri-i-cat2", "357-02", "maladies", "Péritonite primaire", "unique", 4,
    "Péritonite à pneumocoque chez une fillette sans brèche digestive : catégorie ?",
    ["Péritonite primaire"],
    ["Hématogène", "Brèche"],
    "Catégorie",
    "La péritonite primaire survient sans brèche digestive, par voie hématogène ou translocation : péritonite à pneumocoque de l’enfant, infection spontanée du liquide d’ascite ; traitement médical.",
    CDU, saisie=unique("+Péritonite primaire", "Péritonite secondaire", "Péritonite tertiaire", "Péritonite postopératoire")))
C(Carte("peri-i-cat3", "357-02", "prises-en-charge", "Péritonites : traitement selon catégorie", "vrai_faux", 4,
    "Péritonites : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Brèche", "Chirurgie"],
    "Traitement",
    "Péritonite primaire : traitement médical (antibiotiques). Secondaire : chirurgie (contrôle de la source) et antibiotiques. Tertiaire : récidivante malgré un traitement bien conduit, germes résistants, pronostic sombre.",
    CDU, saisie=vrai_faux("V Primaire traitée médicalement | Primaire traitée chirurgicalement", "V Secondaire avec contrôle chirurgical de la source | Secondaire avec antibiotiques sans chirurgie", "V Tertiaire de pronostic sombre | Tertiaire de pronostic excellent")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("peri-c-ima1", "357-10", "imagerie", "Imagerie d’une péritonite", "unique", 3,
    "Péritonite suspectée, patient stable : examen d’imagerie ?",
    ["Scanner abdominopelvien injecté"],
    ["Abdomen", "Contracture"],
    "Imagerie",
    "Le scanner abdominopelvien injecté confirme la péritonite (pneumopéritoine, épanchement) et oriente vers la cause (perforation d’organe creux, appendicite…) ; pas d’imagerie si elle retarde une chirurgie évidente chez un patient instable.",
    CDU, saisie=unique("+Scanner abdominopelvien injecté", "Abdomen sans préparation debout", "IRM abdominale", "Transit aux hydrosolubles")))
C(Carte("peri-c-ima2", "357-10", "prises-en-charge", "Péritonite chez l’instable", "unique", 4,
    "Péritonite clinique évidente, patient instable : conduite ?",
    ["Bloc opératoire sans imagerie"],
    ["Abdomen", "Choc"],
    "Stratégie",
    "Chez un patient instable avec péritonite de diagnostic clinique évident, pas d’imagerie si elle retarde la chirurgie : réanimation et bloc opératoire.",
    SFAR, saisie=unique("+Bloc opératoire sans imagerie", "Scanner injecté avant décision", "Échographie puis surveillance", "Antibiotiques et réévaluation")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("peri-p-gra1", "357-08", "prises-en-charge", "Gravité d’une péritonite", "multiple", 3,
    "Péritonite : facteurs de gravité ?",
    ["Choc septique", "Délai de prise en charge > 24 h", "Troubles de coagulation", "Détresse respiratoire"],
    ["Abdomen", "Sepsis"],
    "Gravité",
    "Gravité : choc septique, défaillances d’organes (détresse respiratoire, insuffisance rénale, troubles de coagulation), terrain, diagnostic tardif ou délai de prise en charge supérieur à 24 heures. Réanimation, antibiothérapie puis contrôle chirurgical de la source le plus tôt possible.",
    SFAR, saisie=multiple("+Choc septique", "+Délai de prise en charge > 24 h", "+Troubles de coagulation", "+Détresse respiratoire", "Âge de 25 ans", "Contracture localisée en FID")))
C(Carte("peri-p-eti1", "357-04", "etiologies", "Causes de péritonite", "match", 3,
    "Début de la douleur et cause de péritonite : appariez.",
    ["Appariement"],
    ["Abdomen", "Siège"],
    "Étiologies",
    "Le siège initial de la douleur oriente : fosse iliaque droite (appendicite), douleur épigastrique brutale « en coup de poignard » (ulcère perforé), fosse iliaque gauche (sigmoïdite perforée, perforation colique sur tumeur), hypocondre droit (cholécystite gangréneuse).",
    CDU, saisie=appariement(("Douleur épigastrique brutale", "Ulcère perforé"), ("Fosse iliaque droite", "Appendicite"), ("Fosse iliaque gauche", "Sigmoïdite perforée"), ("Hypocondre droit", "Cholécystite gangréneuse"))))

# --- couverture 2026-12 (vague 25) ---
C(Carte("peri-q2-bio1", "357-09", "biologie", "Péritonite : biologie", "truefalse", 3,
    "Biologie devant une péritonite : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Péritoine", "Bilan"],
    "Biologie",
    "La biologie ne fait pas le diagnostic (clinique ± scanner) mais évalue le retentissement (NFS, ionogramme, créatinine, lactates, bilan hépatique) et prépare l’intervention (groupe, hémostase) ; lipase pour le diagnostic différentiel de pancréatite. Hémocultures et prélèvements peropératoires du liquide péritonéal pour la bactériologie.",
    CDU, saisie=vrai_faux("V La biologie ne fait pas le diagnostic | La CRP confirme le diagnostic", "V Lipase pour éliminer une pancréatite | Lipase inutile ici", "V Prélèvements peropératoires | Pas de bactériologie peropératoire")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("peri-r2-cli1", "357-03", "signes", "Péritonite : clinique", "truefalse", 2,
    "Péritonite : examen et formes trompeuses, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ventre", "Urgence"],
    "Clinique",
    "Le diagnostic est clinique : douleur abdominale intense, contracture (« ventre de bois »), parfois simple défense, douleur au toucher rectal, arrêt du transit, abolition des bruits hydroaériques, fièvre. Chez le sujet âgé, sous corticoïdes ou immunodéprimé : tableau trompeur.",
    CDU, saisie=vrai_faux("V Contracture : ventre de bois | Contracture : abdomen souple", "V Bruits hydroaériques abolis | Bruits hydroaériques augmentés", "V Sujet âgé : tableau trompeur | Sujet âgé : contracture franche")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("peri-s2-cla1", "357-01", "maladies", "Péritonites : classification", "match", 3,
    "Associer chaque type de péritonite à sa définition.",
    ["Appariement"],
    ["Péritoine", "Abdomen"],
    "Classification",
    "Péritonite primaire : infection sans lésion digestive (infection spontanée du liquide d’ascite du cirrhotique). Secondaire : la plus fréquente, par perforation ou diffusion d’un foyer (appendicite, diverticulite). Tertiaire : persistante malgré le traitement, de terrain fragile. Mortalité élevée, davantage en cas de choc septique.",
    CDU, saisie=appariement(("Primaire", "Infection d’ascite"), ("Secondaire", "Perforation digestive"), ("Tertiaire", "Persistance malgré le traitement"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("peri-w2-ast2", "357-07", "imagerie", "Imagerie de la péritonite asthénique", "unique", 2,
    "Péritonite asthénique suspectée : examen ?",
    ["Scanner abdominal"],
    ["Péritoine", "Gériatrie"],
    "Doute",
    "La péritonite asthénique impose un scanner abdominal au moindre doute (pneumopéritoine, épanchement, cause), car l’examen clinique est pauvre.",
    CDU, saisie=unique("+Scanner abdominal", "Coloscopie", "Échographie pelvienne", "ASP debout")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("peri-x2-enf1", "357-06", "etiologies", "Péritonites de l’enfant", "multiple", 2,
    "Causes de péritonite chez l’enfant ?",
    ["Appendicite perforée", "Diverticule de Meckel", "Invagination négligée"],
    ["Enfant", "Abdomen"],
    "Causes",
    "Chez l’enfant : appendicite perforée (première cause), diverticule de Meckel, invagination intestinale ou volvulus négligés avec nécrose, péritonite primitive (néphrotique). L’ulcère perforé et la sigmoïdite sont exceptionnels à cet âge.",
    PED, saisie=multiple("+Appendicite perforée", "+Diverticule de Meckel", "+Invagination négligée", "Sigmoïdite diverticulaire", "Perforation d’un cancer colique")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("peri-z2-cau1", "357-04", "etiologies", "Péritonites moins fréquentes", "multiple", 2,
    "Péritonite de l’adulte : autres causes ?",
    ["Perforation colique tumorale", "Infarctus mésentérique", "Péritonite postopératoire"],
    ["Abdomen", "Contracture"],
    "Causes",
    "Trois principales causes : appendicite, ulcère perforé, sigmoïdite diverticulaire perforée. Autres : perforation colique sur tumeur, infarctus mésentérique, cholécystite, salpingite, péritonite postopératoire. Le siège initial de la douleur et le terrain orientent.",
    CDU, saisie=multiple("+Perforation colique tumorale", "+Infarctus mésentérique", "+Péritonite postopératoire", "Colique néphrétique", "Lithiase rénale non compliquée")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("peri-b3-pr1", "357-08", "seuils", "Péritonite : pronostic", "multiple", 2,
    "Péritonite : facteurs de mauvais pronostic ?",
    ["Diagnostic tardif", "Germes résistants", "Insuffisance rénale"],
    ["Péritoine", "Gravité"],
    "Pronostic",
    "Critères de gravité d’une péritonite : choc septique, défaillances d’organe (insuffisance rénale), terrain fragile (âge, comorbidités), diagnostic tardif, péritonite postopératoire (germes résistants) ; réanimation et hémocultures puis contrôle chirurgical de la source le plus tôt possible.",
    SFAR, saisie=multiple("+Diagnostic tardif", "+Germes résistants", "+Insuffisance rénale", "Âge de 30 ans", "Prise en charge précoce")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("peri-c3-gross1", "357-10", "imagerie", "Péritonite : femme enceinte", "unique", 3,
    "Suspicion de péritonite chez la femme enceinte : imagerie ?",
    ["Échographie ou IRM"],
    ["Grossesse", "Abdomen"],
    "Imagerie",
    "Imagerie d’une péritonite : scanner abdominopelvien injecté chez l’adulte stable (pneumopéritoine : perforation d’organe creux ; il oriente vers la cause) ; chez un patient instable avec péritonite de diagnostic clinique évident : bloc sans imagerie ; échographie chez l’enfant et la femme enceinte, IRM possible chez la femme enceinte.",
    CDU, saisie=unique("+Échographie ou IRM", "Scanner injecté en première intention", "Abdomen sans préparation", "Lavement baryté")))
C(Carte("peri-c3-asth1", "357-07", "signes", "Péritonite asthénique : tableau", "multiple", 2,
    "Péritonite asthénique : présentation ?",
    ["Altération de l’état général", "Troubles du transit", "Défaillance d’organe d’emblée"],
    ["Sujet âgé", "Abdomen"],
    "Présentation",
    "La péritonite asthénique est une forme pauci-symptomatique, sans contracture ni défense franche, révélée par une altération de l’état général, des troubles du transit, une confusion ou une défaillance d’organe d’emblée ; terrains : sujet âgé, immunodéprimé, corticothérapie, réanimation ; scanner abdominal car l’examen clinique est pauvre.",
    CDU, saisie=multiple("+Altération de l’état général", "+Troubles du transit", "+Défaillance d’organe d’emblée", "Contracture abdominale généralisée", "Ventre de bois")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("peri-e3-tdm1", "357-12", "imagerie", "Péritonite : pneumopéritoine", "multiple", 2,
    "Pneumopéritoine : causes ?",
    ["Ulcère perforé", "Diverticulite perforée", "Chirurgie abdominale récente"],
    ["Abdomen", "Air"],
    "Causes",
    "Signes tomodensitométriques de péritonite : pneumopéritoine (perforation d’organe creux : ulcère, diverticulite, tumeur, corps étranger), épanchement intrapéritonéal, rehaussement péritonéal ; pneumopéritoine postopératoire normal après chirurgie abdominale (quelques jours) ; pas de pneumopéritoine dans l’appendicite habituelle.",
    CDU, saisie=multiple("+Ulcère perforé", "+Diverticulite perforée", "+Chirurgie abdominale récente", "Cholécystite non compliquée", "Colique néphrétique")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("peri-g3-sig1", "357-04", "imagerie", "Péritonite : pneumopéritoine", "unique", 2,
    "Pneumopéritoine : cause la plus fréquente ?",
    ["Perforation d’ulcère gastroduodénal"],
    ["Péritoine", "Imagerie"],
    "Cause",
    "Péritonites secondaires de l’adulte : appendicite, perforation d’ulcère gastroduodénal (pneumopéritoine fréquent), sigmoïdite perforée ; pneumopéritoine : perforation d’organe creux (ulcère surtout), visible au scanner (plus sensible que la radiographie) ; appendiculaire : rarement pneumopéritoine.",
    CDU, saisie=unique("+Perforation d’ulcère gastroduodénal", "Appendicite perforée", "Cholécystite aiguë", "Pancréatite aiguë nécrosante surinfectée")))
C(Carte("peri-g3-trt1", "357-08", "prises-en-charge", "Péritonite : traitement", "multiple", 2,
    "Péritonite généralisée : prise en charge ?",
    ["Antibiothérapie IV précoce", "Chirurgie en urgence", "Réanimation hémodynamique"],
    ["Péritoine", "Abdomen"],
    "Traitement",
    "Péritonite secondaire : réanimation (remplissage, correction des troubles, vasopresseurs si choc), antibiothérapie probabiliste IV précoce active sur entérobactéries et anaérobies, chirurgie en urgence (lavage, traitement de la cause) ; gravité : choc septique, défaillances, âge, terrain, péritonite postopératoire.",
    SFAR, saisie=multiple("+Antibiothérapie IV précoce", "+Chirurgie en urgence", "+Réanimation hémodynamique", "Traitement médical exclusif", "Surveillance à domicile")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("peri-j3-tdm1", "357-12", "imagerie", "Péritonite : signes scanographiques", "truefalse", 2,
    "Scanner d’une péritonite : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ventre", "Scanner"],
    "TDM",
    "Trois signes principaux : pneumopéritoine (bulles d’air extradigestives, perforation d’organe creux), épanchement liquidien intrapéritonéal, épaississement et rehaussement péritonéal ; s’y ajoutent des signes de la cause (appendicite, diverticulite, corps étranger) et un iléus réflexe ; pas de pneumopéritoine dans l’appendicite habituelle ; pneumopéritoine postopératoire normal après chirurgie abdominale.",
    CDU, saisie=vrai_faux("V Bulles d’air extradigestives : perforation d’organe creux | Bulles d’air extradigestives : appendicite habituelle", "V Pneumopéritoine normal après chirurgie abdominale | Pneumopéritoine pathologique même après chirurgie", "F Épanchement intrapéritonéal absent | Épanchement intrapéritonéal fréquent")))
C(Carte("peri-j3-ast1", "357-07", "maladies", "Péritonite asthénique", "truefalse", 2,
    "Péritonite asthénique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ventre", "Âgé"],
    "Asthénique",
    "La péritonite asthénique est une forme pauci-symptomatique, sans contracture ni défense franche, révélée par une altération de l’état général, une confusion, un syndrome occlusif avec météorisme, un choc ; terrains favorisants : sujet âgé, immunodépression (corticoïdes), postopératoire, réanimation ; elle impose un scanner abdominal au moindre doute.",
    CDU, saisie=vrai_faux("V Absence de contracture franche | Contracture franche habituelle", "V Révélée par une confusion chez l’âgé | Révélée par une contracture chez l’âgé", "F Scanner inutile si l’abdomen est souple | Scanner au moindre doute même abdomen souple")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("peri-m3-cau1", "357-04", "etiologies", "Péritonite : causes", "match", 2,
    "Associer chaque péritonite à son élément d’orientation",
    ["Appariement"],
    ["Ventre", "Péritoine"],
    "Causes",
    "Les trois principales causes de péritonite chez l’adulte sont l’appendicite compliquée (sujet jeune, douleur de fosse iliaque droite), la perforation d’ulcère gastroduodénal (douleur épigastrique brutale « en coup de poignard », pneumopéritoine fréquent) et la sigmoïdite perforée (sujet âgé, fosse iliaque gauche) ; le siège initial de la douleur et le terrain orientent ; perforation d’organe creux : pneumopéritoine.",
    CDU, saisie=appariement(("Appendicite compliquée", "Fosse iliaque droite, sujet jeune"), ("Ulcère perforé", "Coup de poignard épigastrique"), ("Sigmoïdite perforée", "Fosse iliaque gauche, sujet âgé"), ("Perforation d’organe creux", "Pneumopéritoine"))))

# --- couverture 2026-12 (vague 52) ---
C(Carte("peri-t3-age1", "357-03", "signes", "Péritonite du sujet âgé", "unique", 2,
    "Péritonite chez le sujet âgé : présentation trompeuse habituelle ?",
    ["Simple défense sans contracture"],
    ["Abdomen", "Âge"],
    "Présentation",
    "Péritonite : douleur abdominale, vomissements, arrêt du transit (iléus réflexe), fièvre ; contracture généralisée ; le diagnostic est clinique ; formes trompeuses : sujet âgé, immunodéprimé ou sous corticoïdes, avec simple défense ; scanner si doute.",
    CDU, saisie=unique("+Simple défense sans contracture", "Contracture généralisée franche", "Fièvre élevée avec frissons", "Douleur brutale en coup de poignard")))
C(Carte("peri-t3-bio1", "357-09", "biologie", "Péritonite : rôle de la biologie", "unique", 2,
    "Suspicion de péritonite : rôle principal du bilan biologique ?",
    ["Évaluer le retentissement"],
    ["Abdomen", "Biologie"],
    "Rôle",
    "Péritonite : diagnostic clinique, scanner si doute ; la biologie ne fait pas le diagnostic mais évalue le retentissement (NFS, CRP, ionogramme, créatinine, gaz du sang si sepsis, lactates), prépare l’intervention (groupe, hémostase) et oriente (lipase, bilan hépatique).",
    CDU, saisie=unique("+Évaluer le retentissement", "Poser seul le diagnostic positif de péritonite", "Identifier le germe avant toute chirurgie", "Remplacer l’imagerie")))

# --- questions nouvelles v69 ---
C(Carte("v69-357-01", "357-05", "signes", "Cuisse fléchie", "unique", 5,
    "Enfant fébrile qui boite, cuisse fléchie, ventre douloureux : quel signe ?",
    ["Psoïtis"],
    ["Appendice en arrière du cæcum", "Extension douloureuse"],
    "Muscle irrité",
    "L’irritation du muscle iliopsoas impose la flexion de hanche : appendicite rétrocæcale, abcès. On cherche aussi une arthrite de hanche.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+Psoïtis", "Torticolis", "Opisthotonos", "Trismus")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-357-01", "357-01", "maladies", "Péritonite", "unique", 4,
    "Péritonite secondaire : quel mécanisme ?",
    ["Perforation d’un viscère"],
    ["Chirurgie", "Polymicrobienne"],
    "Diagnostic",
    "Primitive : hématogène ou translocation ; secondaire : perforation, diffusion.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Perforation d’un viscère", "Cirrhose isolée", "Diffusion par voie sanguine", "Radiothérapie")))
C(Carte("v70-357-02", "357-01", "germes", "Péritonite", "unique", 5,
    "Péritonite du dialysé péritonéal : quel germe domine ?",
    ["Staphylocoque à coagulase négative"],
    ["Dialysat trouble", "Cathéter"],
    "Microbiologie",
    "Contamination manuportée ; antibiotique intrapéritonéal.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Staphylocoque à coagulase négative", "Bacteroides fragilis", "Pseudomonas aeruginosa du dialysat", "Candida albicans")))
C(Carte("v70-357-03", "357-03", "signes", "Péritonite", "unique", 4,
    "Paroi abdominale : quelle réaction est permanente et invincible ?",
    ["Contracture"],
    ["Ventre de bois", "Bloc"],
    "Sémiologie",
    "Défense : vaincue par une palpation douce ; contracture : permanente.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Contracture", "Défense volontaire", "Météorisme tendu", "Voussure localisée")))
C(Carte("v70-357-04", "357-03", "signes", "Péritonite", "unique", 5,
    "Ulcère perforé : quel signe à la percussion du foie ?",
    ["Disparition de la matité"],
    ["Pneumopéritoine", "Coup de poignard"],
    "Sémiologie",
    "L’air sous-diaphragmatique efface la matité pré-hépatique.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Disparition de la matité", "Matité déclive", "Matité hépatique augmentée", "Frottement")))
C(Carte("v70-357-05", "357-05", "signes", "Péritonite", "unique", 4,
    "Péritonite de l’enfant : comment marche-t-il ?",
    ["Plié en deux"],
    ["Main sur le ventre", "Refus de sauter"],
    "Sémiologie",
    "Enfant immobile, plié en deux, refuse de marcher ou de sauter.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+Plié en deux", "En courant", "Sur la pointe des pieds", "Normalement")))
C(Carte("v70-357-06", "357-05", "signes", "Péritonite", "unique", 5,
    "Fillette, péritonite sans foyer digestif : quel germe ?",
    ["Pneumocoque"],
    ["Primitive", "Syndrome néphrotique"],
    "Microbiologie",
    "Péritonite primitive : pneumocoque, terrain néphrotique ou splénectomie.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+Pneumocoque", "Enterococcus", "Clostridioides", "Proteus")))
C(Carte("v70-357-07", "357-05", "prises-en-charge", "Péritonite", "unique", 4,
    "Péritonite de l’enfant suspectée : que faire avant le transfert ?",
    ["Voie veineuse et antibiotique"],
    ["À jeun", "Remplissage"],
    "Prise en charge",
    "Laisser à jeun, perfuser, antalgique, antibiotique, chirurgien.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+Voie veineuse et antibiotique", "Repas léger", "Lavement", "Laxatif et surveillance simple")))
C(Carte("v70-357-08", "357-09", "biologie", "Péritonite", "unique", 4,
    "Péritonite : que traduit une créatinine élevée ?",
    ["Retentissement du sepsis"],
    ["3e secteur", "Hypovolémie"],
    "Biologie",
    "IRA fonctionnelle par sepsis et 3e secteur.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Retentissement du sepsis", "Cause de la perforation", "Calcul urétéral", "Erreur de tube")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-357-09", "357-08", "maladies", "Péritonite", "unique", 6,
    "Quelle perforation donne la péritonite la plus septique ?",
    ["Côlon"],
    ["Flore anaérobie abondante", "Péritonite stercorale"],
    "Diagnostic",
    "Une perforation gastrique est d’abord chimique.",
    ("SFAR-SPILF · Prise en charge des infections intra-abdominales, recommandations 2014", "https://sfar.org"), saisie=unique("+Côlon", "Estomac", "Duodénum", "Voie biliaire")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-357-10", "357-03", "signes", "Péritonite", "unique", 7,
    "Péritonite : quels caractères a la contracture ?",
    ["Rigide, permanente, invincible"],
    ["Ventre qui ne respire plus", "Douleur"],
    "Sémiologie",
    "La défense, elle, se laisse vaincre par une palpation douce.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Rigide, permanente, invincible", "Molle et mobile", "Intermittente", "Vaincue par la parole")))
C(Carte("v70-357-11", "357-05", "prises-en-charge", "Péritonite de l’enfant", "unique", 7,
    "Péritonite de l’enfant : quel volume de remplissage si choc ?",
    ["10 à 20 mL/kg"],
    ["Cristalloïde isotonique", "À répéter"],
    "Seuil",
    "Réévaluer foie et crépitants après chaque bolus.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+10 à 20 mL/kg", "1 mL/kg", "50 mL/kg", "100 mL/kg")))
C(Carte("v70-357-12", "357-08", "scores", "Péritonite", "unique", 7,
    "Péritonite : quel score associe âge, défaillance et origine de l’infection ?",
    ["Mannheim"],
    ["Péritonite généralisée", "Pronostic"],
    "Évaluation",
    "Au-delà de 26 points, la mortalité est élevée.",
    ("SFAR-SPILF · Prise en charge des infections intra-abdominales, recommandations 2014", "https://sfar.org"), saisie=unique("+Mannheim", "Alvarado", "Blatchford", "Balthazar")))
C(Carte("v70-357-13", "357-09", "biologie", "Péritonite", "unique", 7,
    "Prélèvement de pus au bloc : pourquoi l’envoyer en bactériologie ?",
    ["Adapter l’antibiotique"],
    ["Germes résistants", "Infection liée aux soins"],
    "Exploration",
    "Surtout utile si antibiotique récent ou hospitalisation.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Adapter l’antibiotique", "Confirmer le diagnostic", "Choisir l’incision", "Doser l’albumine")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-357-14", "357-01", "germes", "Péritonite", "unique", 8,
    "Péritonite tertiaire : quel champignon couvrir ?",
    ["Candida"],
    ["Après plusieurs opérations", "Réanimation"],
    "Microbiologie",
    "Avec entérocoques et bacilles résistants.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Candida", "Aspergillus", "Pneumocystis", "Trichophyton")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-357-15", "357-09", "biologie", "Péritonite", "unique", 7,
    "Péritonite : quel marqueur suit l’efficacité du traitement au 3e jour ?",
    ["Procalcitonine"],
    ["Baisse de 80 %", "Arrêt des antibiotiques"],
    "Biologie",
    "La CRP évolue plus lentement.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Procalcitonine", "TSH", "Ferritine", "D-dimères")))
C(Carte("v70-357-16", "357-10", "imagerie", "Péritonite", "unique", 6,
    "Péritonite par perforation : quel volume de gaz le scanner détecte-t-il ?",
    ["Quelques millilitres"],
    ["Fenêtre adaptée", "Bulles sous la paroi antérieure"],
    "Imagerie",
    "La radiographie en manque plus d’un tiers.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Quelques millilitres", "Au moins 1 L", "Au moins 500 mL", "Au moins 5 L")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-357-17", "357-05", "signes", "Péritonite de l’enfant", "unique", 7,
    "Péritonite de l’enfant : que donne le saut à cloche-pied ?",
    ["Douleur vive"],
    ["Impossible ou refusé", "Irritation péritonéale"],
    "Sémiologie",
    "Psoas test également.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+Douleur vive", "Fourmillement", "Vertige", "Rien")))
C(Carte("v70-357-18", "357-08", "signes", "Péritonite", "unique", 7,
    "Péritonite : quelle mesure du rein témoigne de la gravité ?",
    ["Diurèse horaire"],
    ["Moins de 0,5 mL/kg/h", "Sonde vésicale"],
    "Sémiologie",
    "Avec marbrures et lactates.",
    ("SFAR-SPILF · Prise en charge des infections intra-abdominales, recommandations 2014", "https://sfar.org"), saisie=unique("+Diurèse horaire", "pH urinaire", "Leucocyturie", "Densité")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-357-19", "357-02", "germes", "Péritonites", "unique", 7,
    "Dialyse péritonéale, liquide trouble : quel germe le plus fréquent ?",
    ["Staphylocoque blanc"],
    ["Cathéter", "> 100 leucocytes par mm³"],
    "Microbiologie",
    "Antibiotiques intrapéritonéaux.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Staphylocoque blanc", "Clostridium", "Bacteroides", "Candida")))
C(Carte("v70-357-20", "357-11", "imagerie", "Douleur abdominale de l’enfant", "unique", 7,
    "Invagination iléocolique : quelle image échographique en coupe ?",
    ["Cocarde"],
    ["Boudin", "Lavement ensuite"],
    "Imagerie",
    "Sandwich en longitudinal.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+Cocarde", "Grain de café", "Croissant", "Étoile")))
C(Carte("v70-357-21", "357-12", "imagerie", "Péritonite", "unique", 7,
    "Scanner : air sous la coupole trois jours après cœlioscopie, que penser ?",
    ["Résiduel possible"],
    ["CO2 vite résorbé", "Clinique décisive"],
    "Imagerie",
    "Laparotomie : jusqu’à 7-10 jours.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Résiduel possible", "Perforation certaine", "Embolie", "Abcès constitué")))
C(Carte("v70-357-22", "357-13", "prises-en-charge", "Péritonite", "unique", 7,
    "Péritonite par perforation d’ulcère : que cherche la radio debout ?",
    ["Croissant gazeux sous-diaphragmatique"],
    ["Pneumopéritoine", "Scanner plus sensible"],
    "Prise en charge",
    "Percussion : tympanisme préhépatique.",
    ("SFAR-SPILF · Prise en charge des infections intra-abdominales, recommandations 2014", "https://sfar.org"), saisie=unique("+Croissant gazeux sous-diaphragmatique", "Niveaux du grêle", "Calculs", "Grisaille")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-357-23", "357-03", "signes", "Péritonite", "unique", 7,
    "Péritonite : comment le malade se tient-il dans son lit ?",
    ["Immobile"],
    ["Respiration superficielle", "Toux douloureuse"],
    "Sémiologie",
    "La colique néphrétique rend agité.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Immobile", "Agité", "Accroupi", "Penché en avant")))
C(Carte("v71-357-01", "357-12", "imagerie", "Scanner de péritonite", "unique", 8,
    "Scanner : quelle fenêtre révèle de petites bulles extradigestives ?",
    ["Fenêtre pulmonaire"],
    ["Pneumopéritoine minime", "Réglage de lecture"],
    "Fenêtrage",
    "Une fenêtre large distingue l’air de la graisse. En fenêtre abdominale, de petites bulles passent inaperçues.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Fenêtre pulmonaire", "Fenêtre osseuse", "Fenêtre hépatique", "Fenêtre cérébrale")))
C(Carte("v71-357-02", "357-12", "imagerie", "Pneumopéritoine", "unique", 6,
    "Au scanner, patient sur le dos : où s’accumule l’air libre ?",
    ["En avant du foie"],
    ["Position déclive opposée", "Péritonite"],
    "Siège",
    "L’air monte : il se collecte sous la paroi antérieure et devant le foie. Le liquide, lui, gagne les zones déclives.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+En avant du foie", "Derrière la rate", "Au fond du bassin", "Autour des reins")))
C(Carte("v71-357-03", "357-12", "imagerie", "Abcès intrapéritonéal", "unique", 5,
    "Scanner : collection à paroi rehaussée, bulles à l’intérieur. Diagnostic ?",
    ["Abcès intrapéritonéal"],
    ["Fièvre", "Péritonite localisée"],
    "Diagnostic",
    "Le rehaussement de la paroi et l’air interne signent une collection infectée. Un drainage radiologique est souvent possible.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Abcès intrapéritonéal", "Kyste hépatique", "Hématome ancien", "Lipome mésentérique")))
C(Carte("v71-357-04", "357-12", "imagerie", "Scanner de péritonite", "unique", 7,
    "Scanner : bulles d’air au contact du bulbe duodénal. Quelle origine ?",
    ["Ulcère perforé"],
    ["Étage sus-mésocolique", "Pneumopéritoine"],
    "Origine",
    "Les bulles se groupent souvent près de la perforation. Leur siège guide la voie d’abord du chirurgien.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Ulcère perforé", "Appendicite perforée", "Diverticulite perforée", "Volvulus du sigmoïde")))
C(Carte("v71-357-05", "357-04", "etiologies", "Péritonite génitale", "unique", 7,
    "Péritonite de la femme jeune, origine génitale : quelle cause ?",
    ["Pyosalpinx rompu"],
    ["Leucorrhées, fièvre", "Infection sexuellement transmise"],
    "Cause",
    "Une salpingite non traitée peut former un abcès tubaire qui se rompt. Pas de pneumopéritoine dans ce cas.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Pyosalpinx rompu", "Fibrome utérin", "Endométriose superficielle", "Prolapsus")))
C(Carte("v71-357-06", "357-04", "mecanismes", "Péritonite en deux temps", "unique", 8,
    "Appendicite, accalmie, puis contracture brutale : quel mécanisme de péritonite ?",
    ["Rupture d’un abcès"],
    ["Péritonite en deux temps", "Appendice"],
    "Mécanisme",
    "L’abcès s’est formé pendant l’accalmie, puis s’ouvre dans le péritoine. L’accalmie ne doit pas rassurer.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Rupture d’un abcès", "Occlusion mécanique", "Infarctus de la rate", "Translocation bactérienne")))
C(Carte("v71-357-07", "357-04", "etiologies", "Pneumopéritoine", "unique", 4,
    "Croissant d’air sous le diaphragme, patient sous aspirine au long cours : quelle cause ?",
    ["Ulcère perforé"],
    ["Douleur en coup de poignard", "Contracture"],
    "Cause",
    "L’appendicite perforée donne rarement un pneumopéritoine. On opère, puis on cherche H. pylori.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Ulcère perforé", "Appendicite perforée", "Cholécystite", "Pancréatite")))
C(Carte("v71-357-08", "357-04", "mecanismes", "Péritonite diverticulaire", "unique", 7,
    "Sigmoïdite avec collection, puis ventre de bois soudain : que s’est-il passé ?",
    ["Rupture d’un abcès"],
    ["Hinchey III", "Pus dans le péritoine"],
    "Événement",
    "Le pus se répand dans tout l’abdomen. Hinchey IV désigne une péritonite stercorale.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Rupture d’un abcès", "Fermeture du diverticule", "Hémorragie diverticulaire", "Spasme colique")))
C(Carte("v71-357-09", "357-12", "imagerie", "Bulles d’air", "unique", 7,
    "Perforation sigmoïdienne minime : quel réglage du scanner montre les bulles ?",
    ["Fenêtre pulmonaire"],
    ["Air distinct de la graisse", "Niveau large"],
    "Réglage",
    "En fenêtre abdominale, l’air et la graisse se ressemblent. Élargir la fenêtre les distingue.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Fenêtre pulmonaire", "Fenêtre osseuse", "Fenêtre cérébrale", "Coupe épaisse")))
C(Carte("v71-357-10", "357-12", "imagerie", "Air après cœlioscopie", "unique", 7,
    "Croissant gazeux sous le diaphragme au deuxième jour d’une cholécystectomie : quelle interprétation ?",
    ["Gaz résiduel possible"],
    ["CO2 insufflé", "Clinique décisive"],
    "Interprétation",
    "Le CO2 se résorbe en quelques jours, l’air d’une laparotomie en une à deux semaines.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Gaz résiduel possible", "Perforation certaine", "Pneumothorax", "Abcès constitué")))
C(Carte("v71-357-11", "357-12", "imagerie", "Position de l’air", "unique", 5,
    "Pneumopéritoine sur un scanner en décubitus dorsal : dans quelle zone le chercher ?",
    ["En avant du foie"],
    ["Zone la plus haute", "Air mobile"],
    "Zone",
    "L’air monte vers la paroi antérieure ; le liquide descend dans les zones déclives.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+En avant du foie", "Dans le cul-de-sac de Douglas", "Derrière le rein", "Sous le psoas")))
C(Carte("v71-357-12", "357-12", "imagerie", "Collection postopératoire", "unique", 6,
    "Fièvre au septième jour d’une appendicectomie, collection du Douglas à coque prenant le contraste : diagnostic ?",
    ["Abcès intrapéritonéal"],
    ["Drainage percutané", "Antibiotiques"],
    "Diagnostic",
    "Le drainage guidé par imagerie évite souvent une reprise. Un toucher rectal douloureux l’évoque.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Abcès intrapéritonéal", "Lymphocèle", "Kyste ovarien", "Hématome ancien")))
C(Carte("v71-357-13", "357-11", "imagerie", "Image en cible", "unique", 5,
    "Pleurs paroxystiques et pâleur à 9 mois : quelle image échographique en coupe transversale ?",
    ["Cocarde"],
    ["Invagination", "Lavement"],
    "Image",
    "En coupe longitudinale, on décrit un sandwich. Le lavement à l’air ou à l’eau réduit le boudin.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+Cocarde", "Double canal", "Grain de café", "Pile d’assiettes")))
C(Carte("v71-357-14", "357-04", "etiologies", "Air sous la coupole", "unique", 4,
    "Quelle perforation digestive explique le plus d’épanchements d’air dans le péritoine ?",
    ["Ulcère gastroduodénal"],
    ["AINS, H. pylori", "Contracture"],
    "Cause",
    "L’appendicite perforée laisse rarement passer de l’air. La sigmoïdite est la deuxième grande cause.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Ulcère gastroduodénal", "Diverticule de Meckel", "Appendice", "Vésicule biliaire")))
C(Carte("v71-357-15", "357-04", "etiologies", "Péritonite d’origine génitale", "unique", 6,
    "Quelle collection de la trompe peut se rompre dans le péritoine ?",
    ["Pyosalpinx"],
    ["Salpingite non traitée", "Pus"],
    "Collection",
    "La rupture donne une péritonite généralisée et impose le bloc.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Pyosalpinx", "Hydrosalpinx", "Endométriome", "Kyste du corps jaune")))
C(Carte("v71-357-16", "357-11", "imagerie", "Scanner de l’enfant", "unique", 5,
    "Quand passe-t-on au scanner devant un ventre douloureux d’enfant ?",
    ["Échographie non concluante"],
    ["Irradiation", "Doute persistant"],
    "Moment",
    "L’échographie suffit le plus souvent. On adapte la dose au poids.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+Échographie non concluante", "Dans tous les cas", "Avant l’échographie", "Après l’opération")))
C(Carte("v71-357-17", "357-11", "imagerie", "Échographie pas claire", "unique", 5,
    "Quel examen suit une échographie non concluante chez l’enfant suspect d’appendicite ?",
    ["Scanner ou IRM"],
    ["Dose réduite", "Réexaminer d’abord"],
    "Examen",
    "Une surveillance de quelques heures règle beaucoup de cas.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+Scanner ou IRM", "Coloscopie", "Transit baryté", "Radiographie du thorax")))
C(Carte("v71-357-18", "357-01", "sante-publique", "Mourir de péritonite", "unique", 5,
    "Quel pourcentage de patients meurt d’une péritonite étendue ?",
    ["10 à 20 %"],
    ["Âge, délai opératoire", "Défaillances d’organes"],
    "Mortalité",
    "Celle de l’appendicite perforée du jeune est bien plus faible.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+10 à 20 %", "0,1 à 0,5 %", "45 à 50 %", "90 à 95 %")))
C(Carte("v71-357-19", "357-01", "mecanismes", "D’où vient le pus", "unique", 3,
    "Que cherche le chirurgien dans une péritonite secondaire ?",
    ["Perforation d’un viscère"],
    ["Ulcère, appendice, diverticule", "Chirurgie"],
    "Mécanisme",
    "La primaire, elle, survient sans foyer digestif.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Perforation d’un viscère", "Passage de germes par le sang", "Allergie", "Hémorragie")))
C(Carte("v71-357-20", "357-01", "germes", "Poche trouble", "unique", 6,
    "Quelle bactérie de la peau donne la péritonite du dialysé à domicile ?",
    ["Staphylocoque à coagulase négative"],
    ["Cathéter", "Liquide trouble"],
    "Germe",
    "Antibiotiques dans le péritoine, souvent sans hospitaliser.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Staphylocoque à coagulase négative", "Entérocoque", "Bacteroides", "Candida")))
C(Carte("v71-357-21", "357-01", "germes", "Péritonite qui traîne", "unique", 7,
    "Quelle levure ajouter au traitement d’une péritonite qui persiste après deux opérations ?",
    ["Candida"],
    ["Réanimation", "Antibiotiques répétés"],
    "Champignon",
    "Entérocoque et bactéries résistantes sont les autres suspects.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Candida", "Aspergillus", "Cryptococcus", "Trichophyton")))
C(Carte("v71-357-22", "357-09", "biologie", "Tissus mal irrigués", "unique", 3,
    "Quel dosage s’élève dans l’ischémie mésentérique et les chocs ?",
    ["Lactatémie"],
    ["Au-delà de 2 mmol/L", "Répété toutes les deux heures"],
    "Dosage",
    "Sa décroissance montre que la réanimation est efficace.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Lactatémie", "Bilirubine", "Uricémie", "Phosphatases alcalines")))
C(Carte("v71-357-23", "357-09", "biologie", "Arrêter l’antibiotique", "unique", 4,
    "Quel marqueur aide à arrêter un antibiotique en réanimation ?",
    ["Procalcitonine"],
    ["Baisse de 80 %", "Dosages répétés"],
    "Marqueur",
    "Elle monte peu dans les infections virales.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Procalcitonine", "Ferritine", "Fibrinogène", "Vitesse de sédimentation")))
C(Carte("v71-357-24", "357-09", "methodologie", "Boîte à disques", "unique", 3,
    "À quoi sert un antibiogramme ?",
    ["Choisir la bonne molécule"],
    ["Sensible ou résistant", "Désescalade"],
    "But",
    "On passe du spectre large au plus étroit efficace.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Choisir la bonne molécule", "Identifier un virus", "Mesurer l’inflammation", "Dater l’infection")))
C(Carte("v71-357-25", "357-05", "maladies", "Gastro qui ne guérit pas", "unique", 1,
    "« Gastro-entérite » fébrile qui dure chez un petit : quel piège chirurgical ?",
    ["Péritonite appendiculaire"],
    ["Diarrhée glaireuse", "Ventre tendu"],
    "Piège",
    "L’iléus du bassin donne une fausse diarrhée.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+Péritonite appendiculaire", "Sténose du pylore", "Hernie ombilicale", "Maladie cœliaque")))
C(Carte("v71-357-26", "357-05", "signes", "La main sent une résistance", "unique", 1,
    "Ventre d’un enfant qui résiste puis cède à la palpation : quel signe ?",
    ["Défense"],
    ["Vaincue par une palpation douce", "Localisée ou diffuse"],
    "Signe",
    "La contracture, elle, ne cède pas.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+Défense", "Contracture", "Matité", "Météorisme")))
C(Carte("v71-357-27", "357-05", "signes", "Il ne veut pas étendre la jambe", "unique", 2,
    "Enfant fébrile qui refuse d’étendre la cuisse : quel signe ?",
    ["Psoïtis"],
    ["Appendice en arrière", "Boiterie trompeuse"],
    "Signe",
    "On croit à tort à une arthrite de hanche.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+Psoïtis", "Torticolis", "Opisthotonos", "Signe de Kernig")))
C(Carte("v71-357-28", "357-05", "signes", "Entrer dans la salle", "unique", 1,
    "Quelle démarche trahit un ventre très douloureux ?",
    ["Plié en deux"],
    ["Se tient le ventre", "Refuse de sauter"],
    "Démarche",
    "Observer la marche est le premier temps.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+Plié en deux", "Sur la pointe des pieds", "En courant", "Les bras levés")))
C(Carte("v71-357-29", "357-05", "germes", "Le streptocoque des fillettes", "unique", 3,
    "Péritonite primitive de la fillette ou du néphrotique : quel germe ?",
    ["Pneumocoque"],
    ["Diplocoque à Gram positif", "Vaccin existant"],
    "Germe",
    "Le néphrotique y est très exposé.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+Pneumocoque", "Gonocoque", "Méningocoque", "Colibacille seul")))
C(Carte("v71-357-30", "357-02", "maladies", "Du pus sans perforation", "unique", 2,
    "Pus péritonéal à un seul germe, viscères intacts : quelle catégorie ?",
    ["Péritonite primaire"],
    ["Voie hématogène", "Sans chirurgie digestive"],
    "Catégorie",
    "Le traitement est médical.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Péritonite primaire", "Péritonite secondaire", "Péritonite tertiaire", "Péritonite biliaire")))
C(Carte("v71-357-31", "357-02", "germes", "Un germe de la peau", "unique", 2,
    "Cathéter de dialyse péritonéale : quel germe cutané infecte le plus souvent le liquide ?",
    ["Staphylocoque blanc"],
    ["Faute d’asepsie", "Antibiotique dans la poche"],
    "Bactérie",
    "L’antibiotique est injecté dans la poche.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Staphylocoque blanc", "Bacteroides fragilis", "Candida albicans", "Klebsiella")))
C(Carte("v71-357-32", "357-08", "signes", "Un abdomen qui empoisonne le sang", "unique", 1,
    "Péritonite et hypotension malgré le remplissage : quel état de choc ?",
    ["Choc septique"],
    ["Noradrénaline", "Bloc opératoire en urgence"],
    "État",
    "La noradrénaline est débutée avant le bloc.",
    ("SFAR-SPILF · Prise en charge des infections intra-abdominales, recommandations 2014", "https://sfar.org"), saisie=unique("+Choc septique", "Choc cardiogénique", "Choc anaphylactique", "Choc hémorragique")))
C(Carte("v71-357-33", "357-08", "etiologies", "Des matières dans le ventre", "unique", 1,
    "Péritonite stercorale : quel organe s’est perforé ?",
    ["Côlon"],
    ["Milliards de bactéries", "Intervention de Hartmann"],
    "Organe",
    "Le chirurgien réalise souvent une intervention de Hartmann.",
    ("SFAR-SPILF · Prise en charge des infections intra-abdominales, recommandations 2014", "https://sfar.org"), saisie=unique("+Côlon", "Estomac", "Duodénum", "Vésicule biliaire")))
C(Carte("v71-357-34", "357-08", "scores", "Un score au bloc", "unique", 3,
    "Quel score pronostique de la péritonite tient compte de l’âge et de l’exsudat ?",
    ["Mannheim"],
    ["Défaillance d’organe, sexe, cancer", "Seuil de 26"],
    "Score",
    "Au-dessus de 26, la mortalité grimpe nettement.",
    ("SFAR-SPILF · Prise en charge des infections intra-abdominales, recommandations 2014", "https://sfar.org"), saisie=unique("+Mannheim", "Glasgow", "Child-Pugh", "Alvarado")))
C(Carte("v71-357-35", "357-08", "signes", "Le rein en sentinelle", "unique", 1,
    "Péritonite sous sonde urinaire : quelle mesure relever chaque heure ?",
    ["Diurèse horaire"],
    ["Seuil de 0,5 mL/kg", "Perfusion rénale"],
    "Mesure",
    "Sous 0,5 mL/kg, elle signe une souffrance du rein.",
    ("SFAR-SPILF · Prise en charge des infections intra-abdominales, recommandations 2014", "https://sfar.org"), saisie=unique("+Diurèse horaire", "Densité urinaire", "Couleur des selles", "Périmètre abdominal")))
C(Carte("v71-357-36", "357-10", "imagerie", "De l’air au-dessus du foie", "unique", 1,
    "Gaz entre le foie et la paroi au scanner : comment nommer cette anomalie ?",
    ["Pneumopéritoine"],
    ["Perforation d’organe creux", "Bilan préopératoire"],
    "Anomalie",
    "Il signe la perforation d’un organe creux.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Pneumopéritoine", "Pneumobilie", "Pneumatose de la paroi", "Aérogastrie")))
C(Carte("v71-357-37", "357-10", "prises-en-charge", "L’image ou la vie", "unique", 2,
    "Choc et ventre de bois : quel principe s’applique à la demande de scanner ?",
    ["Il ne doit pas retarder"],
    ["Bloc opératoire prioritaire", "Antibiotiques déjà en cours"],
    "Principe",
    "Le chirurgien peut opérer sur la seule clinique.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Il ne doit pas retarder", "Il doit précéder le remplissage", "Il doit être répété", "Il doit comporter une ingestion de contraste")))
C(Carte("v71-357-38", "357-10", "imagerie", "Un cliché d’un autre âge", "unique", 1,
    "Ventre chirurgical aigu : quel est le statut de l’abdomen sans préparation ?",
    ["Plus recommandé"],
    ["Peu sensible", "Scanner bien plus performant"],
    "Statut",
    "Le scanner l’a remplacé.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Plus recommandé", "Recommandé en premier", "Recommandé après chaque scanner", "Réservé aux moins de 40 ans")))
C(Carte("v71-357-39", "357-10", "prises-en-charge", "Contracture et tension à 7", "unique", 2,
    "Contracture généralisée, choc malgré le remplissage : quelle suite ?",
    ["Bloc opératoire sans imagerie"],
    ["Réanimation simultanée", "Antibiotiques à large spectre"],
    "Suite",
    "La clinique suffit à poser l’indication.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Bloc opératoire sans imagerie", "Scanner avec ingestion de contraste", "Surveillance armée aux urgences", "Endoscopie digestive haute")))
C(Carte("v71-357-40", "357-10", "imagerie", "Une bulle minuscule", "unique", 2,
    "Air libre dans l’abdomen : quelle quantité suffit pour être vue au scanner ?",
    ["Quelques millilitres"],
    ["Fenêtre pulmonaire utile", "Radiographie bien moins sensible"],
    "Quantité",
    "Une fenêtre large aide à voir les bulles.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Quelques millilitres", "Un litre au moins", "Cent millilitres au moins", "Un demi-litre environ")))
C(Carte("v71-357-41", "357-03", "signes", "Un doigt au fond", "unique", 1,
    "Péritonite pelvienne : que déclenche le toucher rectal ?",
    ["Cri du Douglas"],
    ["Cul-de-sac péritonéal irrité", "Douleur vive"],
    "Réaction",
    "Le cul-de-sac recto-génital recueille le pus.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Cri du Douglas", "Émission de gaz", "Hoquet", "Nausée")))
C(Carte("v71-357-42", "357-03", "signes", "Un tambour sous les côtes", "unique", 2,
    "Hypochondre droit devenu sonore à la percussion : quel signe de perforation ?",
    ["Disparition de la matité hépatique"],
    ["Gaz sous la coupole", "Ulcère perforé"],
    "Signe",
    "Le gaz s’interpose devant le foie.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Disparition de la matité hépatique", "Augmentation de la flèche splénique", "Matité déclive des flancs", "Signe du glaçon")))
C(Carte("v71-357-43", "357-03", "signes", "Comme une statue", "unique", 1,
    "Colique ou péritonite : quelle attitude du malade oriente vers la seconde ?",
    ["Immobile"],
    ["Toux douloureuse", "Cuisses fléchies"],
    "Attitude",
    "Le moindre mouvement réveille la douleur.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Immobile", "Agité", "Accroupi", "Penché en avant")))
C(Carte("v71-357-44", "357-03", "signes", "Plus aucun gargouillis", "unique", 2,
    "Ventre de bois : qu’entend-on au stéthoscope ?",
    ["Silence abdominal"],
    ["Iléus paralytique", "Arrêt des gaz"],
    "Auscultation",
    "L’inflammation paralyse l’intestin.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Silence abdominal", "Bruits métalliques", "Souffle systolique", "Clapotis à jeun")))
C(Carte("v71-357-45", "357-03", "signes", "Trois adjectifs", "unique", 1,
    "Défense ou contracture : quels caractères ont les muscles dans la seconde ?",
    ["Rigide, permanente, invincible"],
    ["Ventre plat", "Respiration thoracique"],
    "Caractères",
    "La défense, elle, cède à une palpation douce.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Rigide, permanente, invincible", "Souple, brève, réductible", "Localisée, vaincue par la douceur", "Intermittente, indolore, mobile")))
C(Carte("v71-357-46", "357-12", "imagerie", "Le ventre qui se remplit", "unique", 2,
    "Scanner d’une péritonite : quelle anomalie signe la présence de pus entre les anses ?",
    ["Épanchement liquidien intrapéritonéal"],
    ["Cul-de-sac de Douglas", "Densité variable"],
    "Anomalie",
    "Avec le pneumopéritoine et la prise de contraste de la séreuse, il oriente le diagnostic.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Épanchement liquidien intrapéritonéal", "Aérobilie", "Pneumatose de la paroi", "Stéatose hépatique")))
C(Carte("v71-357-47", "357-12", "imagerie", "De l’air qui fuit", "unique", 2,
    "Bulles d’air hors du tube digestif au scanner : quel mécanisme évoquer ?",
    ["Une perforation d’organe creux"],
    ["Douleur en coup de poignard", "Chirurgie urgente"],
    "Mécanisme",
    "Après une chirurgie abdominale récente, un peu d’air libre peut être normal.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Une perforation d’organe creux", "Un infarctus de la rate", "Une occlusion sur bride simple", "Une pancréatite œdémateuse")))
C(Carte("v71-357-48", "357-04", "etiologies", "La tumeur éclate", "unique", 2,
    "Péritonite stercorale du sujet âgé sans diverticules : quelle cause évoquer ?",
    ["Perforation colique tumorale"],
    ["Amaigrissement", "Hartmann"],
    "Cause",
    "Le cæcum peut aussi céder en amont d’une tumeur sténosante.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Perforation colique tumorale", "Rupture de rate", "Hernie hiatale étranglée", "Volvulus de vésicule")))
C(Carte("v71-357-49", "357-04", "etiologies", "Cinq jours après", "unique", 2,
    "Fièvre et iléus au cinquième jour d’une colectomie : quelle cause craindre ?",
    ["Une péritonite postopératoire"],
    ["Désunion d’anastomose", "Reprise"],
    "Cause",
    "Les signes abdominaux sont souvent trompeurs ; le scanner aide.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Une péritonite postopératoire", "Une pneumopathie d’inhalation ancienne", "Une hernie inguinale", "Une cystite simple")))
C(Carte("v71-357-50", "357-11", "biologie", "Basse, et pourtant", "unique", 2,
    "Examens chez l’enfant suspect de péritonite : que conclure d’une CRP normale ?",
    ["Une appendicite non éliminée"],
    ["Moins de 24 heures", "Réexamen"],
    "Conclusion",
    "La CRP s’élève avec retard.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+Une appendicite non éliminée", "Une appendicite exclue", "Une virose certaine", "Une sortie autorisée")))
C(Carte("v71-357-51", "357-11", "imagerie", "Trois heures du matin", "unique", 2,
    "Enfant suspect de péritonite : quelle limite a l’échographie ?",
    ["Un examen opérateur-dépendant"],
    ["Iléus, gaz", "Appendice non vu"],
    "Limite",
    "Elle reste pourtant l’imagerie de première intention.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+Un examen opérateur-dépendant", "Un examen irradiant", "Un examen invasif", "Un examen sous anesthésie")))
C(Carte("v71-357-52", "357-11", "prises-en-charge", "Le ventre a déjà parlé", "unique", 2,
    "Examens devant une péritonite de l’enfant, clinique évidente : que faire ?",
    ["Opérer sans attendre l’imagerie"],
    ["Contracture", "Choc"],
    "Conduite",
    "Dans le doute, on demande une échographie.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+Opérer sans attendre l’imagerie", "Opérer après une IRM", "Surveiller avec un scanner quotidien", "Attendre une échographie du lendemain")))
C(Carte("v71-357-53", "357-06", "etiologies", "Né trop tôt, ventre ballonné", "unique", 2,
    "Péritonite, contexte de prématuré : quelle cause évoquer ?",
    ["L’entérocolite ulcéronécrosante"],
    ["Pneumatose", "Selles sanglantes"],
    "Cause",
    "L’alimentation est arrêtée dès la suspicion.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+L’entérocolite ulcéronécrosante", "L’appendicite", "Le diverticule de Meckel", "La maladie de Crohn")))
C(Carte("v71-357-54", "357-05", "signes", "Sauter pour savoir", "unique", 7,
    "Irritation péritonéale de l’écolier : que provoque un saut sur place ?",
    ["Douleur vive"],
    ["Refus de marcher", "Ventre immobile"],
    "Réaction",
    "La toux donne le même signe.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+Douleur vive", "Vomissement immédiat", "Soulagement", "Malaise vagal")))
C(Carte("v71-357-55", "357-13", "imagerie", "De l’air au-dessus du foie", "unique", 7,
    "Ulcère perforé : où l’air libre se voit-il debout ?",
    ["Croissant gazeux sous-diaphragmatique"],
    ["Cliché debout", "Scanner plus sensible"],
    "Image",
    "L’absence d’image n’élimine pas la perforation.",
    ("SFAR-SPILF · Prise en charge des infections intra-abdominales, recommandations 2014", "https://sfar.org"), saisie=unique("+Croissant gazeux sous-diaphragmatique", "Niveau hydroaérique du côlon", "Aérobilie centrale", "Bulles rétropéritonéales")))
C(Carte("v71-357-56", "357-05", "seuils", "Un premier bolus d’enfant", "unique", 7,
    "Choc pédiatrique d’origine abdominale : quel premier bolus de cristalloïde ?",
    ["10 à 20 mL/kg"],
    ["Ringer", "Répéter après évaluation"],
    "Volume",
    "On surveille le foie et les poumons entre deux bolus.",
    ("Société française de chirurgie pédiatrique · Référentiel, péritonites et appendicite de l’enfant", "https://www.sfcp.fr"), saisie=unique("+10 à 20 mL/kg", "1 à 2 mL/kg", "40 à 50 mL/kg", "70 à 80 mL/kg")))
C(Carte("v71-357-57", "357-09", "biologie", "Du pus au laboratoire", "unique", 7,
    "Péritonite opérée : à quoi sert la culture du liquide prélevé au bloc ?",
    ["Adapter l’antibiotique"],
    ["Germes et résistances", "Probabiliste en attendant"],
    "But",
    "Les infections associées aux soins ont plus de germes résistants.",
    ("Collège français de chirurgie viscérale et digestive (CFCD) / CDU-HGE · Item 357, péritonite aiguë", "https://www.snfge.org"), saisie=unique("+Adapter l’antibiotique", "Dater la perforation", "Choisir l’anesthésique", "Trouver la cause")))
