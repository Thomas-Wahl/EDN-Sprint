"""Item 201 · Transplantation d’organes : aspects épidémiologiques et immunologiques ; traitement, surveillance ; complications."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

ABM = ("Agence de la biomédecine · Rapport annuel prélèvement et greffe d’organes", "https://www.agence-biomedecine.fr")
CUEN = ("Collège universitaire des enseignants de néphrologie · Référentiel, item 201 Transplantation d’organes", "https://www.cuen.fr")
CSP = ("Code de la santé publique · Articles L1231-1 et suivants, R1232-1 à R1232-4 (prélèvement d’organes)", "https://www.legifrance.gouv.fr")

LOT = Lot(items=[201], theme={201: "prevention"}, icone={201: "kidney"}, etiquette={201: "Transplantation d’organes"})
C = LOT.cartes.append

C(Carte("trpl-donneurs", "201-01", "methodologie", "Donneurs potentiels", "match", 2,
    "Associez chaque type de donneur à sa définition.",
    ["Maastricht III → arrêt après limitation des thérapeutiques"],
    ["Mort encéphalique", "Donneur vivant"],
    "Trois types",
    "Donneurs potentiels : donneur décédé en état de mort encéphalique (la majorité des greffons), donneur décédé après arrêt circulatoire (catégories de Maastricht : I et II, arrêt cardiaque non contrôlé ; III, arrêt circulatoire après limitation ou arrêt des thérapeutiques en réanimation, autorisé en France depuis 2014), donneur vivant (rein surtout, lobe hépatique), dans un cadre légal strict.",
    CSP, saisie=appariement(("Mort encéphalique", "Circulation maintenue artificiellement"), ("Maastricht III", "Arrêt après limitation des thérapeutiques"), ("Donneur vivant", "Rein ou lobe hépatique"))))
C(Carte("trpl-organes", "201-02", "methodologie", "Organes, tissus et cellules greffés", "sort", 2,
    "Organe ou tissu transplanté ?",
    ["Cornée : tissu"],
    ["Organe", "Tissu"],
    "Organes ou tissus",
    "Organes transplantés : rein (le plus fréquent, environ 60 % des greffes), foie, cœur, poumons, cœur-poumons, pancréas, intestin. Tissus : cornées (greffe la plus fréquente en nombre), os, valves cardiaques, vaisseaux, peau, tendons, membranes amniotiques. Cellules : cellules souches hématopoïétiques, îlots de Langerhans. Les tissus peuvent être conservés en banque, contrairement aux organes (ischémie froide de quelques heures).",
    ABM, saisie=tri("Organe", "Tissu", a=["Rein", "Foie", "Cœur"], b=["Cornée", "Valve cardiaque", "Peau"])))
C(Carte("trpl-compatibilite", "201-03", "biologie", "Compatibilité immunologique", "multi", 2,
    "Règles de compatibilité immunologique avant une greffe d’organe ?",
    ["Compatibilité ABO"],
    ["Sérum du receveur", "Immunisation préalable"],
    "Test croisé",
    "Règles : compatibilité ABO (comme pour la transfusion ; greffe ABO-incompatible possible en donneur vivant après désimmunisation), absence d’anticorps du receveur dirigés contre les antigènes HLA du donneur (cross-match lymphocytaire négatif, recherche d’anticorps anti-HLA spécifiques du donneur), recherche d’une meilleure compatibilité HLA possible (surtout pour le rein). Les patients immunisés (grossesses, transfusions, greffe antérieure) attendent plus longtemps.",
    CUEN, saisie=multiple("+Compatibilité ABO", "+Cross-match négatif", "+Absence d’anticorps anti-HLA du donneur", "+Meilleure compatibilité HLA possible", "Compatibilité du groupe Rhésus", "Même sexe que le receveur")))
C(Carte("trpl-epidemio", "201-04", "sante-publique", "Épidémiologie et organisation", "truefalse", 3,
    "Vrai ou faux sur la transplantation en France ?",
    ["Environ 6 000 greffes d’organes par an"],
    ["Liste d’attente", "Agence de la biomédecine"],
    "Pénurie",
    "Environ 6 000 greffes d’organes par an en France, majoritairement rénales ; plus de 20 000 patients inscrits sur la liste nationale d’attente au cours d’une année, plusieurs centaines de décès par an en attente : pénurie de greffons. L’Agence de la biomédecine gère la liste nationale d’attente et les règles de répartition et d’attribution des greffons, et coordonne le prélèvement (coordinations hospitalières). La greffe rénale améliore la survie et la qualité de vie par rapport à la dialyse et est moins coûteuse. Survie du greffon rénal à 10 ans d’environ 60 %.",
    ABM, saisie=vrai_faux("V L’Agence de la biomédecine gère la liste nationale | L’ARS gère la liste nationale", "V La greffe rénale est la plus fréquente | La greffe hépatique est la plus fréquente", "F Il y a plus de greffons que de receveurs | Il y a plus de receveurs que de greffons", "F La dialyse offre une meilleure survie que la greffe | La greffe offre une meilleure survie que la dialyse")))
C(Carte("trpl-bioethique", "201-05", "sante-publique", "Loi de bioéthique et don d’organes", "multi", 1,
    "Grands principes légaux du don d’organes en France ?",
    ["Consentement présumé"],
    ["Pas de rémunération", "Donneur et receveur"],
    "Trois principes",
    "Principes : consentement présumé (toute personne est considérée comme donneuse sauf refus exprimé de son vivant, principalement par inscription au registre national des refus, ou par écrit ou oralement à un proche), gratuité (pas de rémunération), anonymat entre donneur décédé et receveur, interdiction de la publicité, sécurité sanitaire. Les proches sont informés et témoignent d’un éventuel refus du défunt, mais ne décident pas à sa place.",
    CSP, saisie=multiple("+Consentement présumé", "+Gratuité", "+Anonymat", "+Registre national des refus", "Accord de la famille", "Rémunération du donneur")))
C(Carte("trpl-me-definition", "201-06", "maladies", "Définition de la mort encéphalique", "single", 1,
    "Définition de la mort encéphalique ?",
    ["Destruction irréversible de tout l’encéphale"],
    ["Tronc cérébral", "Circulation maintenue"],
    "Définitif",
    "La mort encéphalique est la destruction totale et irréversible de l’ensemble de l’encéphale (hémisphères et tronc cérébral), alors que la circulation est maintenue artificiellement par la ventilation mécanique et le support hémodynamique. Elle équivaut juridiquement au décès. Causes : traumatisme crânien, AVC hémorragique ou ischémique grave, anoxie cérébrale après arrêt cardiaque. À distinguer du coma et de l’état végétatif.",
    CSP, saisie=unique("+Destruction irréversible de l’encéphale", "Coma profond aréactif sans sédation", "État végétatif persistant", "Arrêt cardiaque prolongé")))
C(Carte("trpl-me-criteres", "201-07", "signes", "Critères de mort encéphalique", "multi", 2,
    "Critères cliniques de mort encéphalique ?",
    ["Abolition des réflexes du tronc cérébral"],
    ["Capnie", "Conscience"],
    "Trois critères",
    "Constat clinique (décret de 1996) : absence totale de conscience et d’activité motrice spontanée, abolition de tous les réflexes du tronc cérébral (photomoteur, cornéen, oculocéphalique, toux, oculocardiaque), absence totale de ventilation spontanée vérifiée par une épreuve d’hypercapnie (PaCO2 supérieure à 60 mmHg). Confirmation paraclinique obligatoire en cas de prélèvement : deux EEG nuls et aréactifs de 30 minutes à 4 heures d’intervalle, ou angiographie ou angioscanner cérébral montrant l’arrêt de la circulation encéphalique. Éliminer au préalable hypothermie, sédation, intoxication, troubles métaboliques.",
    CSP, saisie=multiple("+Coma aréactif", "+Abolition des réflexes du tronc cérébral", "+Absence de ventilation à l’épreuve d’hypercapnie", "Pupilles en myosis réactif", "Réflexes ostéotendineux abolis")))
C(Carte("trpl-immunosuppresseurs", "201-08", "medicaments", "Classes d’immunosuppresseurs", "match", 2,
    "Associez chaque immunosuppresseur à sa classe.",
    ["Tacrolimus → anticalcineurine"],
    ["mTOR", "Antimétabolite"],
    "Classes",
    "Immunosuppresseurs : induction (anticorps anti-récepteur de l’IL-2 basiliximab, globulines antilymphocytaires), puis entretien associant anticalcineurine (tacrolimus, ciclosporine : néphrotoxicité, HTA, diabète, interactions avec les inducteurs et inhibiteurs du CYP3A4, dosages sanguins), antimétabolite (mycophénolate mofétil, azathioprine), corticoïdes ; alternatives : inhibiteurs de mTOR (évérolimus, sirolimus), bélatacept. Risques : infections opportunistes (CMV, pneumocystose, BK virus), cancers (cutanés, lymphomes post-transplantation liés à l’EBV), toxicité propre.",
    CUEN, saisie=appariement(("Tacrolimus", "Anticalcineurine"), ("Mycophénolate mofétil", "Antimétabolite"), ("Évérolimus", "Inhibiteur de mTOR"), ("Basiliximab", "Anti-récepteur de l’IL-2"))))
C(Carte("trpl-me-particularites", "201-09", "signes", "Particularités de la mort encéphalique et donneur à cœur arrêté", "truefalse", 3,
    "Vrai ou faux sur le diagnostic de mort encéphalique et le donneur à cœur arrêté ?",
    ["Éliminer sédation et hypothermie"],
    ["Facteurs confondants", "Maastricht"],
    "Confondants",
    "Le diagnostic de mort encéphalique exige l’absence de facteurs confondants (sédatifs, curares, hypothermie, intoxication, hypotension sévère, troubles métaboliques) ; des mouvements médullaires réflexes peuvent persister et ne l’excluent pas. Un diabète insipide, une hypothermie et une instabilité hémodynamique accompagnent souvent la mort encéphalique et nécessitent une réanimation du donneur. Donneur décédé après arrêt circulatoire (Maastricht III) : décision de limitation des thérapeutiques prise indépendamment du don, protocole national, délai de non-toucher de 5 minutes après l’arrêt circulatoire, circulation régionale normothermique.",
    CSP, saisie=vrai_faux("V Les facteurs confondants doivent être éliminés | Les facteurs confondants n’ont pas à être éliminés", "V Des mouvements médullaires réflexes peuvent persister | Un mouvement réflexe exclut la mort encéphalique", "F La décision d’arrêt des thérapeutiques dépend du projet de don | La décision d’arrêt des thérapeutiques précède le projet de don", "F Un diabète insipide exclut la mort encéphalique | Un diabète insipide est fréquent en mort encéphalique")))
C(Carte("trpl-ethique", "201-10", "sante-publique", "Principes éthiques et légaux", "truefalse", 2,
    "Vrai ou faux sur l’éthique du don d’organes ?",
    ["Registre national des refus consulté"],
    ["Proches", "Équité"],
    "Respect",
    "Principes éthiques : respect de la volonté du défunt (consultation obligatoire du registre national des refus, recueil du témoignage des proches), respect du corps (restauration tégumentaire), gratuité et anonymat, équité d’accès à la greffe (règles d’attribution nationales, transparentes), séparation des équipes qui constatent la mort et des équipes de greffe, interdiction du commerce d’organes, protection du donneur vivant. Le refus peut être exprimé à tout âge à partir de 13 ans.",
    CSP, saisie=vrai_faux("V Le registre national des refus est consulté | Le registre national des refus n’est pas consulté", "V Les équipes de constat et de greffe sont séparées | La même équipe constate le décès et greffe", "F La famille peut vendre un organe du défunt | Le don d’organes est gratuit", "F Le receveur connaît l’identité du donneur décédé | Le donneur décédé reste anonyme pour le receveur")))
C(Carte("trpl-donneur-vivant", "201-11", "prises-en-charge", "Prise en charge du donneur vivant", "multi", 2,
    "Conditions encadrant le don d’organe par un donneur vivant ?",
    ["Consentement devant le tribunal judiciaire"],
    ["Experts", "Paires donneur-receveur"],
    "Encadrement",
    "Donneur vivant : majeur, appartenant au cercle familial élargi ou ayant un lien affectif étroit et stable d’au moins 2 ans avec le receveur, don croisé autorisé (entre deux paires incompatibles). Bilan médical, psychologique et social complet ; information sur les risques ; autorisation par un comité d’experts donneur vivant (sauf parents) ; consentement exprimé devant le président du tribunal judiciaire, révocable à tout moment. Suivi médical à vie (fonction rénale, pression artérielle, protéinurie), prise en charge à 100 % des frais, absence de rémunération.",
    CSP, saisie=multiple("+Consentement devant le tribunal judiciaire", "+Avis d’un comité d’experts", "+Suivi médical à vie", "+Don croisé possible", "Rémunération forfaitaire du donneur", "Donneur mineur volontaire")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "trpl-donneurs": "edn-201-01-v58",
    "trpl-organes": "edn-201-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 16) ---
C(Carte("trpl-r-dv1", "201-11", "sante-publique", "Donneur vivant de rein", "multiple", 5,
    "Donneur vivant de rein : qui peut donner ?",
    ["Cercle familial élargi", "Conjoint", "Lien affectif stable d’au moins 2 ans", "Don croisé"],
    ["Comité", "Juge"],
    "Cadre",
    "Donneur appartenant au cercle familial élargi, conjoint, ou toute personne ayant un lien affectif étroit et stable d’au moins 2 ans avec le receveur ; don croisé entre deux paires incompatibles ; consentement devant le président du tribunal judiciaire, comité donneurs vivants ; bilan médical, psychologique et social complet ; prise en charge à 100 % des frais ; suivi à vie.",
    ABM, saisie=multiple("+Cercle familial élargi", "+Conjoint", "+Lien affectif stable d’au moins 2 ans", "+Don croisé", "Donneur rémunéré", "Mineur volontaire")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("trpl-o-def1", "201-02", "sante-publique", "Organes et tissus greffés", "truefalse", 3,
    "Greffes en France : vrai ou faux ?",
    ["Évaluer"],
    ["Organes", "Tissus"],
    "Définitions",
    "Organes (rein, foie, cœur, poumon, pancréas, intestin) : ischémie froide de quelques heures ; le rein est la greffe d’organe la plus fréquente (≈ 60 % des greffes). Tissus (cornée, os, peau, valves, vaisseaux, membranes amniotiques) : peuvent être conservés en banque ; la cornée est la greffe la plus fréquente en nombre. Cellules souches hématopoïétiques : autre catégorie.",
    ABM, saisie=vrai_faux("V Rein ≈ 60 % des greffes d’organes | Cœur ≈ 60 % des greffes d’organes", "V Tissus conservés en banque | Tissus greffés dans l’heure", "V Cornée greffe la plus fréquente | Cornée greffe exceptionnelle")))
C(Carte("trpl-o-def2", "201-02", "seuils", "Ischémie froide", "unique", 3,
    "Organe prélevé : durée tolérable d’ischémie froide ?",
    ["Quelques heures"],
    ["Conservation", "Transport"],
    "Délai",
    "Les organes ne tolèrent qu’une ischémie froide de quelques heures (≈ 4-6 h pour le cœur, jusqu’à ≈ 24-36 h pour le rein), alors que les tissus peuvent être conservés en banque.",
    ABM, saisie=unique("+Quelques heures", "Quelques minutes", "Plusieurs semaines", "Plusieurs années")))
C(Carte("trpl-o-loi1", "201-05", "sante-publique", "Consentement présumé au don", "multiple", 3,
    "Don d’organes après décès : principes légaux ?",
    ["Consentement présumé", "Anonymat", "Gratuité", "Interdiction de la publicité"],
    ["Refus", "Proches"],
    "Bioéthique",
    "Toute personne est considérée comme donneuse sauf refus exprimé de son vivant (registre national des refus, écrit confié à un proche, ou oralement à un proche qui en témoigne). Principes : gratuité, anonymat entre donneur décédé et receveur, interdiction de la publicité, sécurité sanitaire.",
    CSP, saisie=multiple("+Consentement présumé", "+Anonymat", "+Gratuité", "+Interdiction de la publicité", "Accord écrit exigé de la famille", "Rémunération des proches")))
C(Carte("trpl-o-loi2", "201-05", "sante-publique", "Expression du refus", "multiple", 3,
    "Refus du don d’organes : modes d’expression valables ?",
    ["Registre national des refus", "Écrit confié à un proche", "Oralement à un proche"],
    ["Témoignage", "Défunt"],
    "Refus",
    "Le refus peut être exprimé par inscription au registre national des refus, par un écrit confié à un proche, ou oralement à un proche qui en témoigne ; les proches témoignent d’un éventuel refus du défunt, ils ne décident pas à sa place.",
    CSP, saisie=multiple("+Registre national des refus", "+Écrit confié à un proche", "+Oralement à un proche", "Décision des proches à sa place", "Carte de donneur indispensable")))
C(Carte("trpl-o-me1", "201-06", "maladies", "Mort encéphalique : causes", "multiple", 3,
    "Mort encéphalique : causes fréquentes ?",
    ["AVC hémorragique", "Traumatisme crânien", "Anoxie après arrêt cardiaque"],
    ["Tronc cérébral", "Ventilation"],
    "Causes",
    "Mort encéphalique : destruction irréversible de l’encéphale (hémisphères et tronc cérébral) alors que la circulation est maintenue artificiellement par la ventilation mécanique et le support hémodynamique. Causes : AVC (première cause), traumatisme crânien, anoxie cérébrale après arrêt cardiaque. Elle équivaut juridiquement au décès.",
    CUEN, saisie=multiple("+AVC hémorragique", "+Traumatisme crânien", "+Anoxie après arrêt cardiaque", "Syncope vasovagale", "Migraine avec aura")))
C(Carte("trpl-o-me2", "201-06", "methodologie", "Mort encéphalique et décès", "truefalse", 3,
    "Mort encéphalique : vrai ou faux ?",
    ["Évaluer"],
    ["Tronc cérébral", "Juridique"],
    "Définition",
    "Destruction irréversible de l’ensemble de l’encéphale, y compris le tronc cérébral, alors que la circulation est maintenue artificiellement ; elle équivaut juridiquement au décès (procès-verbal de constat).",
    CSP, saisie=vrai_faux("V Équivaut juridiquement au décès | Distincte juridiquement du décès", "V Tronc cérébral détruit | Tronc cérébral préservé", "V Circulation maintenue artificiellement | Circulation spontanée conservée")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("trpl-l-me2", "201-07", "seuils", "Confirmation paraclinique", "match", 4,
    "Examen de confirmation et modalité : appariez.",
    ["Appariement"],
    ["Prélèvement", "Encéphale"],
    "Confirmation",
    "EEG : deux tracés nuls et aréactifs de 30 minutes, à 4 heures d’intervalle. Angioscanner cérébral : arrêt de la circulation encéphalique. Épreuve d’hypercapnie : absence de ventilation avec PaCO2 > 60 mmHg.",
    CSP, saisie=appariement(("EEG", "Deux tracés nuls à 4 h d’intervalle"), ("Angioscanner", "Arrêt circulatoire encéphalique"), ("Épreuve d’hypercapnie", "PaCO2 > 60 mmHg"))))
C(Carte("trpl-l-don1", "201-01", "sante-publique", "Types de donneurs", "match", 3,
    "Type de donneur et caractéristique : appariez.",
    ["Appariement"],
    ["Greffe", "Prélèvement"],
    "Donneurs",
    "Donneur en mort encéphalique : la majorité des greffons. Donneur décédé après arrêt cardiaque non contrôlé (Maastricht I-II). Donneur décédé après arrêt circulatoire contrôlé après limitation des thérapeutiques (Maastricht III), autorisé en France depuis 2014. Donneur vivant : rein, foie, dans un cadre légal strict.",
    ABM, saisie=appariement(("Mort encéphalique", "Majorité des greffons"), ("Maastricht III", "Autorisé depuis 2014"), ("Donneur vivant", "Cadre légal strict"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("trpl-a-eth1", "201-10", "sante-publique", "Don d’organes : principes", "truefalse", 2,
    "Don d’organes post-mortem en France : vrai ou faux ?",
    ["Évaluer"],
    ["Consentement", "Refus"],
    "Principes",
    "Principes : consentement présumé avec respect de la volonté du défunt (registre national des refus, refus écrit ou oral rapporté par les proches), recueil du témoignage des proches, gratuité, anonymat, équité d’accès à la greffe avec des règles d’attribution nationales, interdiction du commerce d’organes. Le refus peut être exprimé à tout âge à partir de 13 ans.",
    ABM, saisie=vrai_faux("V Refus exprimable dès 13 ans | Refus exprimable dès 21 ans", "V Règles d’attribution nationales | Attribution par l’hôpital préleveur", "V Gratuité du don | Indemnisation de la famille")))
C(Carte("trpl-a-hla1", "201-03", "biologie", "Compatibilité en transplantation", "truefalse", 3,
    "Compatibilité immunologique en greffe : vrai ou faux ?",
    ["Évaluer"],
    ["ABO", "HLA"],
    "Compatibilité",
    "Compatibilité ABO requise comme pour la transfusion (greffe ABO-incompatible possible en donneur vivant après désimmunisation) ; recherche d’une absence d’anticorps du receveur dirigés contre les antigènes HLA du donneur (cross-match négatif). Les patients immunisés (transfusions, grossesses, greffe antérieure) attendent plus longtemps.",
    CUEN, saisie=vrai_faux("V Cross-match négatif requis | Cross-match positif requis", "V Patients immunisés attendent plus | Patients immunisés greffés plus vite", "V ABO-incompatible possible en donneur vivant | ABO-incompatible exclue même en donneur vivant")))
C(Carte("trpl-a-hla2", "201-03", "etiologies", "Immunisation anti-HLA", "multiple", 3,
    "Immunisation anti-HLA du receveur : causes ?",
    ["Transfusions", "Grossesses", "Greffe antérieure"],
    ["Anticorps", "Attente"],
    "Immunisation",
    "Les anticorps anti-HLA proviennent des transfusions, des grossesses et d’une greffe antérieure ; ils allongent l’attente et augmentent le risque de rejet humoral.",
    CUEN, saisie=multiple("+Transfusions", "+Grossesses", "+Greffe antérieure", "Vaccination antigrippale", "Antibiothérapie")))
C(Carte("trpl-a-dca1", "201-09", "sante-publique", "Donneur décédé après arrêt circulatoire", "truefalse", 3,
    "Donneur à cœur arrêté (Maastricht 3) : vrai ou faux ?",
    ["Évaluer"],
    ["LAT", "Délai"],
    "Prélèvement",
    "Donneur décédé après arrêt circulatoire suivant une décision de limitation des thérapeutiques prise indépendamment du don ; délai de non-toucher de 5 minutes après l’arrêt circulatoire ; préservation des organes par circulation régionale normothermique. La mort encéphalique s’accompagne souvent d’une instabilité hémodynamique et d’un diabète insipide, qui nécessitent une réanimation du donneur.",
    ABM, saisie=vrai_faux("V Délai de non-toucher de 5 minutes | Délai de non-toucher de 2 heures", "V Limitation décidée indépendamment du don | Limitation décidée en vue du don", "V Circulation régionale normothermique | Refroidissement corporel total")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("trpl-x2-don1", "201-11", "sante-publique", "Don d’organe du vivant", "truefalse", 2,
    "Donneur vivant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Greffe", "Don"],
    "Cadre",
    "Donneur vivant : membre de la famille ou toute personne ayant un lien affectif étroit et stable (≥ 2 ans) ; don croisé entre deux paires incompatibles autorisé. Information sur les risques, comité donneur vivant, consentement devant le président du tribunal judiciaire, bilan médical, psychologique et social complet, prise en charge à 100 % des frais.",
    ABM, saisie=vrai_faux("V Don croisé autorisé | Don croisé interdit", "V Consentement devant un magistrat | Consentement oral au chirurgien", "V Prise en charge à 100 % | Frais à la charge du donneur")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("trpl-y2-me1", "201-07", "signes", "Critères de mort encéphalique", "truefalse", 2,
    "Mort encéphalique avant un don d’organes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Coma", "Prélèvement"],
    "Constat",
    "Constat clinique : absence totale de conscience et d’activité motrice spontanée, abolition des réflexes du tronc, absence de ventilation spontanée (épreuve d’hypercapnie). Éliminer au préalable hypothermie, sédation, troubles métaboliques. Confirmation paraclinique en cas de prélèvement : 2 EEG nuls et aréactifs de 30 minutes à 4 heures d’intervalle, ou angioscanner.",
    ABM, saisie=vrai_faux("V Épreuve d’hypercapnie | Épreuve d’hyperoxie", "V EEG à 4 heures d’intervalle | EEG à 48 heures d’intervalle", "V Éliminer une hypothermie | Hypothermie compatible")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("trpl-e3-viv1", "201-11", "methodologie", "Donneur vivant : comité", "multiple", 2,
    "Don d’organe d’un donneur vivant : garanties légales ?",
    ["Consentement devant le tribunal judiciaire", "Consentement révocable à tout moment", "Suivi médical à vie du donneur"],
    ["Greffe", "Droit"],
    "Garanties",
    "Donneur vivant (rein, lobe hépatique) : cercle familial élargi ou lien affectif étroit d’au moins 2 ans ; information par le comité donneurs vivants, qui autorise (sauf père ou mère) ; consentement exprimé devant le président du tribunal judiciaire, révocable à tout moment ; don croisé possible ; suivi médical à vie du donneur.",
    CSP, saisie=multiple("+Consentement devant le tribunal judiciaire", "+Consentement révocable à tout moment", "+Suivi médical à vie du donneur", "Rémunération du donneur", "Consentement irréversible")))
C(Carte("trpl-e3-is1", "201-08", "medicaments", "Immunosuppresseurs : effets indésirables", "match", 2,
    "Immunosuppresseur et effet indésirable typique : appariez.",
    ["Appariement"],
    ["Greffe", "Traitement"],
    "Effets",
    "Immunosuppresseurs de transplantation : anticalcineurines (tacrolimus, ciclosporine : néphrotoxicité, HTA, diabète, tremblement), antimétabolites (mycophénolate : cytopénies, troubles digestifs), inhibiteurs de mTOR (évérolimus, sirolimus : retard de cicatrisation, aphtes, dyslipidémie), corticoïdes ; anticorps d’induction (basiliximab, globulines antilymphocytaires).",
    ABM, saisie=appariement(("Tacrolimus", "Néphrotoxicité"), ("Mycophénolate", "Troubles digestifs"), ("Évérolimus", "Retard de cicatrisation"))))

# --- couverture 2026-12 (vague 53) ---
C(Carte("trpl-u3-rein1", "201-04", "sante-publique", "Greffe : organe le plus greffé", "unique", 2,
    "France : organe le plus fréquemment transplanté ?",
    ["Rein"],
    ["Greffe", "Organe"],
    "Organe",
    "Transplantation en France : environ 6 000 greffes par an, dont près de 60 % de greffes rénales, puis foie, cœur, poumons ; nombre de patients inscrits sur liste supérieur au nombre de greffons ; liste nationale gérée par l’Agence de la biomédecine ; donneurs vivants surtout pour le rein.",
    ABM, saisie=unique("+Rein", "Cœur", "Poumon", "Pancréas")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("trpl-ov1-hta", "201-08", "medicaments", "Anticalcineurines : effet cardiovasculaire", "unique", 3,
    "Ciclosporine ou tacrolimus : effet indésirable cardiovasculaire fréquent ?",
    ["Hypertension"],
    ["Anticalcineurines", "Vasoconstriction"],
    "Effets indésirables",
    "Inhibiteurs de la calcineurine (ciclosporine, tacrolimus) : néphrotoxicité (vasoconstriction de l’artériole afférente), hypertension artérielle, hyperkaliémie, diabète (surtout tacrolimus), tremblements, hypertrichose et hypertrophie gingivale (ciclosporine) ; interactions par le CYP3A4 ; adaptation sur les dosages sanguins résiduels.",
    ABM, saisie=unique("+Hypertension", "Hypotension orthostatique", "Bradycardie sinusale", "Péricardite")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-201-01", "201-02", "sante-publique", "Greffe d’organes", "unique", 7,
    "Rein prélevé : quelle durée d’ischémie froide viser ?",
    ["< 24 heures"],
    ["Le plus court possible", "Cœur : 4 heures"],
    "Seuil",
    "Foie : 8 à 12 h.",
    ("Agence de la biomédecine · Rapport annuel prélèvement et greffe d’organes", "https://www.agence-biomedecine.fr"), saisie=unique("+< 24 heures", "< 1 heure", "< 5 jours", "< 2 semaines")))
C(Carte("v70-201-02", "201-05", "sante-publique", "Don d’organes", "unique", 7,
    "À partir de quel âge peut-on s’inscrire au registre des refus ?",
    ["13 ans"],
    ["Agence de la biomédecine", "Modifiable à tout moment"],
    "Repère",
    "Mineur décédé : accord des parents.",
    ("Code de la santé publique · Articles L1231-1 et suivants, R1232-1 à R1232-4 (prélèvement d’organes)", "https://www.legifrance.gouv.fr"), saisie=unique("+13 ans", "10 ans", "18 ans", "15 ans")))
C(Carte("v70-201-03", "201-11", "sante-publique", "Donneur vivant", "unique", 7,
    "Don de rein du vivant : quel DFG exige-t-on en général ?",
    ["≥ 80-90 mL/min"],
    ["Mesuré, adapté à l’âge", "Deux reins sains"],
    "Seuil",
    "Suivi annuel à vie.",
    ("Code de la santé publique · Articles L1231-1 et suivants, R1232-1 à R1232-4 (prélèvement d’organes)", "https://www.legifrance.gouv.fr"), saisie=unique("+≥ 80-90 mL/min", "≥ 30 mL/min", "≥ 45 mL/min", "≥ 200 mL/min")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-201-04", "201-04", "sante-publique", "Greffe d’organes", "unique", 7,
    "Rein greffé d’un donneur décédé : quelle survie du greffon à 10 ans ?",
    ["≈ 60 %"],
    ["Donneur vivant : meilleure", "Rejet chronique"],
    "Santé publique",
    "À 1 an : > 90 %.",
    ("Agence de la biomédecine · Rapport annuel prélèvement et greffe d’organes", "https://www.agence-biomedecine.fr"), saisie=unique("+≈ 60 %", "≈ 10 %", "≈ 99 %", "≈ 25 %")))
C(Carte("v70-201-05", "201-08", "medicaments", "Greffe d’organes", "unique", 7,
    "Transplanté sous tacrolimus : quel antibiotique fait monter le taux ?",
    ["Clarithromycine"],
    ["Inhibiteur du CYP3A4", "Créatinine en hausse"],
    "Antibiothérapie",
    "Rifampicine : effet inverse.",
    ("Agence de la biomédecine · Rapport annuel prélèvement et greffe d’organes", "https://www.agence-biomedecine.fr"), saisie=unique("+Clarithromycine", "Amoxicilline", "Pristinamycine locale", "Ceftriaxone")))
C(Carte("v70-201-06", "201-09", "sante-publique", "Greffe d’organes", "unique", 7,
    "Don après arrêt cardiaque contrôlé : quelle catégorie de Maastricht ?",
    ["III"],
    ["Limitation décidée", "Non-toucher de 5 minutes"],
    "Santé publique",
    "II : arrêt avec témoin non repris.",
    ("Code de la santé publique · Articles L1231-1 et suivants, R1232-1 à R1232-4 (prélèvement d’organes)", "https://www.legifrance.gouv.fr"), saisie=unique("+III", "VII", "IV", "V")))
C(Carte("v71-201-01", "201-08", "complications", "Mycophénolate", "unique", 6,
    "Mycophénolate mofétil : quel effet indésirable digestif est le plus fréquent ?",
    ["Diarrhée"],
    ["Dose-dépendant", "Fractionner les prises"],
    "Effet",
    "Les autres risques sont la leucopénie et la tératogénicité, qui impose une contraception efficace.",
    ("Agence de la biomédecine · Rapport annuel prélèvement et greffe d’organes", "https://www.agence-biomedecine.fr"), saisie=unique("+Diarrhée", "Constipation", "Ulcère de l’œsophage", "Lithiase vésiculaire")))
C(Carte("v71-201-02", "201-03", "mecanismes", "Rejet hyperaigu", "unique", 7,
    "Rejet hyperaigu d’un greffon rénal : quel mécanisme ?",
    ["Anticorps préformés du receveur"],
    ["Dans les minutes suivant le déclampage", "Cross-match préventif"],
    "Mécanisme",
    "Des anticorps anti-HLA ou anti-ABO thrombosent le greffon en quelques minutes à heures. Le cross-match prévient ce rejet.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 201 Transplantation d’organes", "https://www.cuen.fr"), saisie=unique("+Anticorps préformés du receveur", "Lymphocytes T du donneur", "Toxicité du tacrolimus", "Réactivation du virus BK")))
C(Carte("v71-201-03", "201-03", "mecanismes", "Refusé sur la table", "unique", 3,
    "Greffon rénal qui noircit dès le déclampage : quel mécanisme immunologique ?",
    ["Anticorps préformés du receveur"],
    ["Crossmatch positif", "Transfusions, grossesses antérieures"],
    "Mécanisme",
    "Le crossmatch avant greffe le prévient.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 201 Transplantation d’organes", "https://www.cuen.fr"), saisie=unique("+Anticorps préformés du receveur", "Lymphocytes T alloréactifs", "Fibrose progressive", "Toxicité du tacrolimus")))
C(Carte("v71-201-04", "201-05", "seuils", "Dire non dès le collège", "unique", 1,
    "Don d’organes : à quel âge un adolescent peut-il inscrire seul son refus ?",
    ["13 ans"],
    ["Registre national", "Avant la majorité"],
    "Âge",
    "L’inscription est possible avant la majorité.",
    ("Code de la santé publique · Articles L1231-1 et suivants, R1232-1 à R1232-4 (prélèvement d’organes)", "https://www.legifrance.gouv.fr"), saisie=unique("+13 ans", "6 ans", "16 ans", "18 ans")))
C(Carte("v71-201-05", "201-03", "biologie", "Le test de la dernière heure", "unique", 2,
    "Avant la greffe : quel test mélange sérum du receveur et cellules du donneur ?",
    ["Crossmatch lymphocytaire"],
    ["Positif : greffe contre-indiquée", "Prévient le rejet hyperaigu"],
    "Test",
    "Positif, il contre-indique la greffe.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 201 Transplantation d’organes", "https://www.cuen.fr"), saisie=unique("+Crossmatch lymphocytaire", "Test de Coombs direct", "Électrophorèse", "Groupe Rhésus")))
C(Carte("v71-201-06", "201-11", "biologie", "Un bilan de générosité", "unique", 7,
    "Donneur vivant de rein : quel débit filtré minimal au bilan ?",
    ["≥ 80-90 mL/min"],
    ["Mesure isotopique", "Âge pris en compte"],
    "Débit",
    "Un DFG juste suffisant se discute selon l’âge.",
    ("Code de la santé publique · Articles L1231-1 et suivants, R1232-1 à R1232-4 (prélèvement d’organes)", "https://www.legifrance.gouv.fr"), saisie=unique("+≥ 80-90 mL/min", "≥ 30-40 mL/min", "≥ 50-60 mL/min", "≥ 150-160 mL/min")))
C(Carte("v71-201-07", "201-01", "sante-publique", "Une décision déjà prise", "unique", 3,
    "Donneur Maastricht III : dans quelles circonstances survient l’arrêt circulatoire ?",
    ["Après limitation des thérapeutiques"],
    ["En réanimation", "Prélèvement après constat"],
    "Circonstances",
    "La décision d’arrêt précède et ignore la question du don.",
    ("Code de la santé publique · Articles L1231-1 et suivants, R1232-1 à R1232-4 (prélèvement d’organes)", "https://www.legifrance.gouv.fr"), saisie=unique("+Après limitation des thérapeutiques", "Après un massage inefficace", "Sans témoin, à domicile", "Pendant une mort encéphalique")))
C(Carte("v71-201-08", "201-10", "sante-publique", "Dès le collège", "unique", 3,
    "Don d’organes post-mortem en France : dès quel âge le refus est-il exprimable ?",
    ["13 ans"],
    ["Registre national", "Sans accord parental"],
    "Âge",
    "Pour un mineur, le prélèvement exige l’accord des parents.",
    ("Code de la santé publique · Articles L1231-1 et suivants, R1232-1 à R1232-4 (prélèvement d’organes)", "https://www.legifrance.gouv.fr"), saisie=unique("+13 ans", "7 ans", "18 ans", "21 ans")))
C(Carte("v71-201-09", "201-10", "prises-en-charge", "Une consultation obligatoire", "unique", 3,
    "Éthique du don d’organes : que consulte-t-on avant tout prélèvement ?",
    ["Le registre national des refus"],
    ["Consentement présumé", "Entretien avec les proches"],
    "Vérification",
    "Les équipes de constat et de greffe sont séparées.",
    ("Code de la santé publique · Articles L1231-1 et suivants, R1232-1 à R1232-4 (prélèvement d’organes)", "https://www.legifrance.gouv.fr"), saisie=unique("+Le registre national des refus", "Le casier judiciaire", "Le dossier fiscal", "Le carnet de vaccination")))
