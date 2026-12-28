"""Item 13 · Certificats médicaux. Décès et législation."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

ML = ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr")
CNOM = ("Conseil national de l’Ordre des médecins · Certificats médicaux, article R4127-76 du CSP", "https://www.conseil-national.medecin.fr")
HASV = ("HAS · Repérage des femmes victimes de violences au sein du couple, 2019", "https://www.has-sante.fr")
CP = ("Code pénal · Articles 222-11 à 222-13, 222-19, 226-14", "https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070719")
MIPROF = ("MIPROF · Lettre de l’Observatoire national des violences faites aux femmes", "https://arretonslesviolences.gouv.fr")
DECES = ("Ministère de la Santé · Certificat de décès et décret du 2 décembre 1996 sur la mort encéphalique", "https://www.legifrance.gouv.fr")

LOT = Lot(items=[13], theme={13: "prevention"}, icone={13: "ethics"}, etiquette={13: "Médecine légale"})
C = LOT.cartes.append

C(Carte("cert-regles", "13-01", "methodologie", "Rédaction d’un certificat", "multi", 1,
    "Règles de rédaction d’un certificat médical ?",
    ["Après examen, constatations objectives, propos au conditionnel, daté, signé, remis en main propre"],
    ["Pas de complaisance", "Copie conservée"],
    "Objectivité",
    "Un certificat est rédigé après examen du patient, en français, sur papier à en-tête, avec l’identité du médecin et du patient, la date de l’examen et de la rédaction. Il décrit les constatations médicales objectives, rapporte les dires du patient au conditionnel ou entre guillemets, ne met pas en cause de tiers et respecte le secret médical. Il est signé, remis en main propre au patient (ou à son représentant légal), un double est conservé. Le certificat de complaisance est une faute.",
    CNOM, saisie=multiple("+Rédigé après examen", "Propos du patient affirmés", "+Remis en main propre", "+Daté et signé", "Nom de l’agresseur affirmé", "Adressé directement à l’employeur")))
C(Carte("cert-obligatoires", "13-02", "methodologie", "Certificats obligatoires", "sort", 2,
    "Certificat prévu par la loi ou certificat illégitime ?",
    ["Légaux : décès, santé de l’enfant, soins sans consentement, AT ; interdit : virginité"],
    ["Loi de 2021", "Pas de certificat sans fondement"],
    "Obligatoire",
    "Certificats imposés par les textes : certificat de décès, certificats de santé de l’enfant (8e jour, 9e mois, 24e mois), certificats de soins psychiatriques sans consentement, certificat initial d’accident du travail ou de maladie professionnelle, certificats de vaccination obligatoire, certificat pour mesure de protection juridique (médecin inscrit sur la liste du procureur). Le certificat de virginité est interdit depuis la loi du 24 août 2021 ; les certificats sans fondement réglementaire (absence en crèche, cantine) ne sont pas dus.",
    CNOM, saisie=tri("Prévu par la loi", "Interdit ou non dû", a=["Certificat de décès", "Certificat de santé du 8e jour", "Certificat initial d’accident du travail"], b=["Certificat de virginité", "Certificat pour une absence d’une journée à la cantine", "Certificat de complaisance"])))
C(Carte("cert-itt", "13-03", "seuils", "ITT et qualification pénale", "sort", 2,
    "Contravention ou délit ?",
    ["Volontaires : ITT ≤ 8 j contravention, > 8 j délit ; involontaires : seuil 3 mois"],
    ["Circonstances aggravantes", "Conjoint"],
    "ITT",
    "L’incapacité totale de travail (ITT) au sens pénal est la durée pendant laquelle la victime ne peut accomplir seule les actes ordinaires de la vie courante ; elle est sans rapport avec l’arrêt de travail. Violences volontaires : ITT jusqu’à 8 jours, contravention ; plus de 8 jours, délit. Des circonstances aggravantes (conjoint ou ex-conjoint, mineur de 15 ans, personne vulnérable, arme) font un délit quelle que soit l’ITT. Blessures involontaires : seuil de 3 mois.",
    CP, saisie=tri("Contravention", "Délit", a=["Violences volontaires par un inconnu, ITT de 5 jours", "Blessures involontaires, ITT de 1 mois"], b=["Violences volontaires, ITT de 15 jours", "Violences du conjoint, ITT de 2 jours", "Blessures involontaires, ITT de 4 mois"])))
C(Carte("cert-itt-def", "13-03", "methodologie", "Définition de l’ITT", "truefalse", 2,
    "Incapacité totale de travail pénale : vrai ou faux ?",
    ["Incapacité aux actes de la vie courante, physique et psychique, sans lien avec l’arrêt de travail"],
    ["Retraité ou enfant", "Évaluée par le médecin"],
    "Vie courante",
    "L’ITT pénale évalue l’incapacité de la victime à effectuer les gestes de la vie courante (se laver, s’habiller, se déplacer, manger), en intégrant le retentissement physique et psychologique. Elle s’applique à toute victime, y compris un enfant ou un retraité, et ne correspond pas à l’arrêt de travail. Elle n’est pas forcément totale au sens strict.",
    ML, saisie=vrai_faux("V Elle concerne aussi un enfant ou un retraité | Elle ne concerne que les personnes qui travaillent", "F Elle correspond à la durée de l’arrêt de travail | Elle est indépendante de l’arrêt de travail", "V Elle intègre le retentissement psychologique | Elle ignore le retentissement psychologique", "V Elle conditionne la qualification pénale | Elle ne modifie pas la qualification pénale")))
C(Carte("cert-lesions", "13-04", "signes", "Lésions traumatiques élémentaires", "match", 2,
    "Lésions traumatiques de la peau : associe chaque lésion à sa définition.",
    ["Ecchymose : sang dans le derme ; hématome : collection ; excoriation : abrasion ; plaie contuse : bords irréguliers"],
    ["Instrument", "Datation prudente"],
    "Lésion",
    "Ecchymose : infiltration sanguine du derme, sans relief, de couleur évolutive (datation imprécise). Hématome : collection de sang en relief. Excoriation ou érosion : abrasion superficielle de l’épiderme par frottement. Plaie contuse : bords irréguliers et contus, avec ponts tissulaires, par objet contondant. Plaie par instrument tranchant : bords nets, sans pont tissulaire. Plaie punctiforme : instrument piquant.",
    ML, saisie=appariement(("Ecchymose", "Infiltration sanguine du derme"), ("Hématome", "Collection sanguine en relief"), ("Excoriation", "Abrasion de l’épiderme"), ("Plaie contuse", "Bords irréguliers avec ponts tissulaires"))))
C(Carte("cert-photo-lesions", "13-05", "signes", "Photographie de lésions", "single", 2,
    "Photo : plaie linéaire à bords nets sans pont tissulaire. Mécanisme ?",
    ["Instrument tranchant"],
    ["Coupure", "Bords"],
    "Bords nets",
    "Une plaie à bords nets et réguliers, sans pont tissulaire, plus longue que profonde, évoque un instrument tranchant (couteau, verre). Une plaie à bords irréguliers, contus, avec ponts tissulaires évoque un objet contondant. Les ecchymoses en série ou à type de marques d’objet évoquent des coups portés.",
    ML, saisie=unique("+Instrument tranchant", "Objet contondant", "Morsure", "Brûlure")))
C(Carte("cert-vc-prevalence", "13-06", "sante-publique", "Prévalence des violences conjugales", "truefalse", 2,
    "Violences conjugales en France : vrai ou faux ?",
    ["Plus de 200 000 femmes victimes par an ; une femme tuée environ tous les trois jours"],
    ["Sous-déclarées", "Tous milieux"],
    "Fréquence",
    "Chaque année en France, plus de 200 000 femmes majeures déclarent des violences physiques ou sexuelles de leur conjoint ou ex-conjoint, et une femme est tuée par son partenaire ou ex-partenaire environ tous les 3 jours. Ces violences touchent tous les milieux sociaux, restent largement sous-déclarées (une minorité porte plainte) et les enfants en sont co-victimes.",
    MIPROF, saisie=vrai_faux("V Elles concernent plus de 200 000 femmes par an | Elles concernent moins de 2 000 femmes par an", "F Elles touchent surtout les milieux favorisés | Elles touchent tous les milieux sociaux", "V La plupart des victimes ne portent pas plainte | La plupart des victimes portent plainte", "V Les enfants sont co-victimes | Les enfants ne sont pas concernés")))
C(Carte("cert-vc-cycle", "13-07", "mecanismes", "Cycle de la violence", "order", 2,
    "Ordonne les phases du cycle de la violence conjugale.",
    ["Tension, agression, justification, lune de miel"],
    ["Emprise", "Accélération"],
    "Cycle",
    "Le cycle de la violence conjugale comporte 4 phases : climat de tension, crise (agression), justification (inversion de la culpabilité), puis lune de miel (rémission amoureuse) qui maintient la victime dans la relation ; le cycle s’accélère et s’aggrave avec le temps. Les violences sont physiques, psychologiques, sexuelles, économiques, administratives, numériques, et s’inscrivent dans un mécanisme d’emprise.",
    MIPROF, saisie=ordre("Climat de tension", "Agression", "Justification", "Lune de miel")))
C(Carte("cert-vc-formes", "13-07", "signes", "Particularités des violences conjugales", "multi", 2,
    "Particularités des violences conjugales ?",
    ["Emprise, formes multiples, aggravation pendant la grossesse et la séparation, enfants exposés"],
    ["Contrôle", "Risque létal"],
    "Emprise",
    "Les violences conjugales se distinguent d’un conflit de couple par la domination et l’emprise d’un partenaire sur l’autre. Elles associent violences psychologiques, physiques, sexuelles, économiques, administratives et numériques, débutent ou s’aggravent souvent pendant la grossesse, et le risque d’homicide est maximal lors de la séparation. Les enfants exposés sont des victimes.",
    HASV, saisie=multiple("+Mécanisme d’emprise", "+Aggravation pendant la grossesse", "Risque diminué à la séparation", "+Violences économiques", "Conflit symétrique entre partenaires", "Disparition spontanée après la naissance")))
C(Carte("cert-vc-reperage", "13-08", "signes", "Repérage des violences conjugales", "multi", 1,
    "Signes devant faire rechercher des violences conjugales ?",
    ["Lésions inexpliquées, consultations répétées, plaintes somatiques, dépression, conjoint omniprésent"],
    ["Question systématique", "HAS 2019"],
    "Repérage",
    "La HAS recommande de poser systématiquement la question des violences. Signes d’alerte : lésions traumatiques inexpliquées ou d’âges différents, explications incohérentes, consultations répétées, plaintes somatiques chroniques, troubles anxio-dépressifs, idées suicidaires, addictions, troubles gynécologiques, IVG répétées, suivi de grossesse tardif, conjoint qui répond à la place de la patiente ou refuse de la laisser seule.",
    HASV, saisie=multiple("+Lésions d’âges différents", "+Conjoint répondant à la place de la patiente", "Consultations rares", "+Troubles anxio-dépressifs", "Antécédent d’appendicectomie", "Hypertension isolée")))
C(Carte("cert-signalement-def", "13-09", "methodologie", "Signalement judiciaire", "truefalse", 2,
    "Signalement judiciaire : vrai ou faux ?",
    ["Transmission au procureur de faits faisant présumer une infraction ou un danger"],
    ["Dérogation au secret", "Information préoccupante"],
    "Procureur",
    "Le signalement judiciaire est l’écrit par lequel le médecin porte à la connaissance du procureur de la République des faits constatés laissant présumer des violences ou un danger, en dérogation légale au secret professionnel (article 226-14 du Code pénal). Il diffère de l’information préoccupante, transmise à la cellule départementale (CRIP) pour un mineur en danger ou en risque de l’être. Le médecin qui signale de bonne foi ne peut être sanctionné.",
    CP, saisie=vrai_faux("V Il est adressé au procureur de la République | Il est adressé au conseil de l’Ordre", "V Il déroge légalement au secret médical | Il constitue une violation du secret médical", "F Il désigne nommément l’auteur comme coupable | Il ne désigne pas l’auteur comme coupable", "V L’information préoccupante est adressée à la CRIP | L’information préoccupante est adressée au procureur")))
C(Carte("cert-signalement-vc", "13-10", "prises-en-charge", "Signalement et violences conjugales", "sort", 3,
    "Signalement possible sans l’accord de la victime ou accord nécessaire ?",
    ["Sans accord : mineur, personne vulnérable, danger immédiat avec emprise ; sinon accord"],
    ["Loi du 30 juillet 2020", "Informer la victime"],
    "Consentement",
    "Pour une victime majeure, le signalement nécessite en principe son accord. Depuis la loi du 30 juillet 2020, le médecin peut signaler sans son accord des violences conjugales lorsqu’il estime en conscience qu’elles mettent la vie de la victime en danger immédiat et qu’elle n’est pas en mesure de se protéger en raison de l’emprise ; il doit s’efforcer d’obtenir son accord et, à défaut, l’informer du signalement. Pour un mineur ou une personne vulnérable, l’accord n’est pas nécessaire.",
    CP, saisie=tri("Sans accord possible", "Accord nécessaire", a=["Enfant de 8 ans maltraité", "Femme sous emprise en danger vital immédiat", "Personne âgée vulnérable maltraitée"], b=["Femme majeure, violences anciennes sans danger immédiat", "Adulte victime de coups lors d’une rixe"])))
C(Carte("cert-retentissement", "13-11", "complications", "Retentissement psychologique", "multi", 2,
    "Retentissement psychologique des violences conjugales ?",
    ["TSPT, dépression, anxiété, suicide, addictions, troubles somatiques"],
    ["ITT psychologique", "Enfants"],
    "Psychotraumatisme",
    "Les violences conjugales exposent à un trouble de stress post-traumatique, une dépression, des troubles anxieux, un risque suicidaire élevé, des conduites addictives, des troubles du sommeil et des plaintes somatiques chroniques. Ce retentissement est évalué dans le certificat (ITT psychologique) et justifie une orientation spécialisée. Les enfants exposés présentent des troubles du développement et du comportement.",
    HASV, saisie=multiple("+Trouble de stress post-traumatique", "+Dépression", "+Risque suicidaire", "Hypersomnie isolée", "Amélioration de l’estime de soi", "Pas d’impact sur les enfants")))
C(Carte("cert-mort-def", "13-12", "methodologie", "Définition de la mort", "multi", 2,
    "Critères cliniques de la mort encéphalique ?",
    ["Coma aréactif, abolition des réflexes du tronc, absence de ventilation spontanée"],
    ["Décret de 1996", "Examens complémentaires"],
    "Encéphalique",
    "La mort est l’arrêt définitif et irréversible des fonctions vitales. La mort encéphalique (décret du 2 décembre 1996) associe absence totale de conscience et d’activité motrice spontanée, abolition de tous les réflexes du tronc cérébral et absence totale de ventilation spontanée (épreuve d’hypercapnie), confirmées par deux EEG nuls et aréactifs de 30 minutes à 4 heures d’intervalle, ou par une angiographie (angioscanner) objectivant l’arrêt de la circulation encéphalique.",
    DECES, saisie=multiple("+Absence totale de conscience", "+Abolition des réflexes du tronc cérébral", "+Absence de ventilation spontanée", "Confirmation par scanner simple", "Mydriase unilatérale", "Score de Glasgow à 8")))
C(Carte("cert-mort-suspecte", "13-13", "methodologie", "Obstacle médico-légal", "multi", 1,
    "Situations imposant de cocher l’obstacle médico-légal ?",
    ["Mort violente, suspecte ou inhabituelle : homicide, suicide, accident, cause inconnue"],
    ["Procureur", "Pas de soins de conservation"],
    "Obstacle",
    "L’obstacle médico-légal est coché en cas de mort violente (homicide, suicide, accident, y compris du travail), suspecte (circonstances inconnues ou douteuses) ou inhabituelle (mort subite inexpliquée, décès en garde à vue ou en détention, mort subite du nourrisson). Le corps est alors à la disposition de la justice : pas de soins de conservation ni de transfert, information de l’officier de police judiciaire ou du procureur, autopsie médico-légale possible.",
    ML, saisie=multiple("+Suicide", "Décès d’un cancer connu", "+Décès en garde à vue", "+Cause inconnue chez un adulte jeune", "Décès attendu d’un cancer évolué en soins palliatifs", "Décès d’une insuffisance cardiaque connue")))
C(Carte("cert-diag-mort", "13-14", "signes", "Diagnostic de la mort", "multi", 2,
    "Signes positifs de la mort ?",
    ["Lividités, rigidité, refroidissement, puis putréfaction (tache verte abdominale)"],
    ["Signes négatifs d’abord", "Chronologie"],
    "Signes",
    "Signes négatifs : absence de conscience, de ventilation, de pouls et de bruits cardiaques, mydriase aréactive, absence de réflexes. Signes positifs : lividités cadavériques (déclives, épargnant les zones d’appui), rigidité cadavérique (débutant à la nuque et à la mâchoire), refroidissement progressif, déshydratation (opacification cornéenne), puis putréfaction (tache verte abdominale de la fosse iliaque droite).",
    ML, saisie=multiple("+Lividités cadavériques", "+Rigidité cadavérique", "+Refroidissement du corps", "Mydriase bilatérale", "Myosis serré", "Cyanose des extrémités chez un vivant")))
C(Carte("cert-photo-lividites", "13-15", "signes", "Lividités et rigidité", "truefalse", 3,
    "Lividités et rigidité cadavériques : vrai ou faux ?",
    ["Lividités déclives qui se fixent en quelques heures ; rigidité de la nuque vers les membres puis levée"],
    ["Délai post-mortem", "Déplacement du corps"],
    "Chronologie",
    "Les lividités apparaissent dans les premières heures, dans les zones déclives en épargnant les points d’appui ; d’abord effaçables à la pression, elles se fixent ensuite (au-delà d’une douzaine d’heures environ), ce qui permet de repérer un déplacement du corps. La rigidité débute quelques heures après la mort à la mâchoire et à la nuque, se généralise vers les membres puis disparaît en un à deux jours. Ces signes aident à estimer grossièrement le délai post-mortem.",
    ML, saisie=vrai_faux("V Les lividités épargnent les points d’appui | Les lividités prédominent aux points d’appui", "V Des lividités non déclives font suspecter un déplacement | Des lividités non déclives sont normales", "F La rigidité débute aux pieds | La rigidité débute à la nuque et à la mâchoire", "V La rigidité finit par disparaître | La rigidité persiste indéfiniment")))
C(Carte("cert-deces-regles", "13-16", "methodologie", "Certificat de décès", "multi", 1,
    "Règles de rédaction du certificat de décès ?",
    ["Après constat, volet administratif nominatif, volet médical anonyme et confidentiel, causes du décès"],
    ["Mort suspecte", "Crémation"],
    "Deux volets",
    "Le certificat de décès est établi par un médecin après examen du corps, de préférence par voie électronique. Volet administratif nominatif : identité, date et heure du décès, commune, obstacle médico-légal, mise en bière immédiate (cercueil simple ou hermétique), obstacle aux soins de conservation, prélèvements en vue de la recherche de la cause, présence d’une prothèse à pile. Volet médical anonyme et confidentiel (cause immédiate, causes intermédiaires, cause initiale) destiné à la statistique des causes de décès (CépiDc de l’Inserm).",
    DECES, saisie=multiple("+Examen du corps préalable", "+Volet médical anonyme", "Mention du groupe sanguin", "+Case d’obstacle médico-légal", "Volet médical remis à la famille", "Signature par l’infirmier")))
C(Carte("cert-autopsies", "13-17", "methodologie", "Types d’autopsie", "match", 2,
    "Associe chaque autopsie à sa caractéristique.",
    ["Médico-légale : judiciaire, sans opposition possible ; médicale : scientifique, sauf refus"],
    ["Registre national des refus", "Procureur"],
    "Autopsie",
    "Autopsie médico-légale : ordonnée par l’autorité judiciaire (procureur, juge d’instruction) dans une enquête, la famille ne peut s’y opposer. Autopsie médicale ou scientifique : à visée diagnostique ou de recherche, possible en l’absence d’opposition exprimée par le défunt de son vivant (registre national des refus), après information des proches. Mort inattendue du nourrisson : autopsie dans un centre de référence avec l’accord des parents, sauf obstacle médico-légal.",
    ML, saisie=appariement(("Autopsie médico-légale", "Ordonnée par le procureur"), ("Autopsie médicale", "Absence d’opposition du défunt"), ("Mort inattendue du nourrisson", "Centre de référence"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "cert-vc-prevalence": "edn-013-06-v58",
    "cert-mort-def": "edn-013-12-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("cert-v-vc", "013-08", "sante-publique", "Repérage des violences conjugales", "truefalse", 6,
    "Repérage des violences conjugales : vrai ou faux ?",
    ["Repérage, grossesse, voir seule"],
    ["Période", "Entretien", "Question"],
    "Vulnérabilité",
    "Situations de vulnérabilité : grossesse (période à risque), handicap, isolement, dépendance financière, enfants exposés. La HAS recommande un repérage par une question à toutes les patientes, en entretien seul à seul, sans attendre des signes physiques.",
    HASV, saisie=vrai_faux("V La grossesse est une période à risque de violences | La grossesse protège des violences conjugales",
                           "V On voit la patiente seule | On voit la patiente avec son conjoint",
                           "F Le repérage se limite aux patientes avec lésions | Le repérage concerne aussi les patientes sans lésion")))
C(Carte("cert-v-sign", "013-10", "sante-publique", "Signalement des violences conjugales", "single", 6,
    "Violences conjugales, danger immédiat et emprise : signalement sans accord possible ?",
    ["Oui, depuis 2020"],
    ["Article 226-14", "Procureur", "Information"],
    "Dérogation au secret",
    "Signalement au procureur : sans accord pour un mineur ou une personne vulnérable ; pour une victime majeure de violences conjugales, possible sans son accord depuis 2020 si danger immédiat et emprise (en l’informant). Sinon, accord de la victime nécessaire.",
    CP, saisie=unique("+Oui, depuis 2020", "Non, l’accord est requis", "Si lésions graves constatées", "Oui, si elle a porté plainte")))
C(Carte("cert-v-mort", "013-14", "signes", "Diagnostic de la mort", "single", 6,
    "Signe positif de la mort apparaissant le premier ?",
    ["Lividités"],
    ["Déclive", "Pression", "Minutes"],
    "Chronologie",
    "Signes positifs de la mort : lividités (dès 30 minutes, fixées vers 12 heures), rigidité (2 à 4 heures, complète vers 12 heures), refroidissement progressif, puis putréfaction (tache verte abdominale vers 48 heures). En leur absence : critères de mort encéphalique ou certitude clinique.",
    DECES, saisie=unique("+Lividités", "Rigidité", "Tache verte abdominale", "Refroidissement complet")))
C(Carte("cert-w-vuln", "013-08", "signes", "Vulnérabilité", "single", 6,
    "Violences conjugales : facteur de vulnérabilité de la victime ?",
    ["Grossesse"],
    ["Période à risque", "Dépendance", "Isolement"],
    "Situation de vulnérabilité",
    "Situations de vulnérabilité : grossesse, handicap, maladie, dépendance économique ou administrative, isolement social, âge, présence d’enfants. La vulnérabilité aggrave les peines et autorise le signalement sans accord.",
    HASV, saisie=unique("+Grossesse", "Activité professionnelle", "Haut niveau d’études", "Entourage familial présent et soutenant")))
C(Carte("cert-w-sign", "013-10", "methodologie", "Signalement", "single", 6,
    "Violences conjugales, victime majeure non vulnérable sans danger immédiat : signalement ?",
    ["Avec son accord"],
    ["Secret", "Autonomie", "Consentement"],
    "Règle générale",
    "Victime majeure : signalement au procureur avec son accord. Sans accord : mineur, personne vulnérable, ou violences conjugales avec danger immédiat et emprise (depuis 2020), en informant la victime.",
    CP, saisie=unique("+Avec son accord", "Sans accord, de principe", "Interdit au nom du secret", "Après accord du conjoint")))
C(Carte("cert-w-diag-mort", "013-14", "signes", "Diagnostic de la mort", "single", 6,
    "Signe positif de mort apparaissant vers la 3e heure ?",
    ["Rigidité cadavérique"],
    ["Muscles", "Nuque", "Raideur"],
    "Chronologie",
    "Signes positifs de la mort : lividités (dès 30 min-1 h, fixées vers 12 h), rigidité (débute vers 2-3 h par la nuque, maximale à 12 h, disparaît vers 36-48 h), refroidissement, puis putréfaction (tache verte abdominale).",
    ML, saisie=unique("+Rigidité cadavérique", "Tache verte abdominale", "Putréfaction", "Momification des extrémités")))
C(Carte("cert-w-regles", "013-01", "methodologie", "Rédaction d’un certificat", "single", 6,
    "Certificat médical : à qui le remettre ?",
    ["Au patient en main propre"],
    ["Intéressé", "Secret", "Tiers"],
    "Destinataire",
    "Règles du certificat : examen préalable, rédaction en français, lisible, datée du jour, signée, identité du médecin et du patient, constatations objectives, propos du patient entre guillemets, remis en main propre à l’intéressé (ou représentant légal), double conservé.",
    CNOM, saisie=unique("+Au patient en main propre", "À l’employeur", "À l’assureur", "Au conjoint qui accompagne le patient")))
C(Carte("cert-w-oblig", "013-02", "sante-publique", "Certificats obligatoires", "single", 6,
    "Certificat obligatoire après une naissance ?",
    ["Certificat de santé du 8e jour"],
    ["Protection maternelle et infantile", "Nouveau-né", "Examen"],
    "Certificat légal",
    "Certificats obligatoires (prévus par les textes) : décès, naissance (santé des 8e jour, 9e et 24e mois), accident du travail et maladie professionnelle, soins psychiatriques sans consentement, coups et blessures sur réquisition, internement, vaccinations.",
    CNOM, saisie=unique("+Certificat de santé du 8e jour", "Certificat de virginité", "Certificat de bonne santé", "Certificat d’aptitude au mariage")))
C(Carte("cert-w-def-mort", "013-12", "maladies", "Définition de la mort", "single", 6,
    "Mort encéphalique : examen de confirmation possible ?",
    ["Deux EEG nuls et aréactifs"],
    ["Quatre heures", "Trente minutes", "Électrophysiologie"],
    "Confirmation paraclinique",
    "Mort encéphalique (CSP R.1232-1) : absence totale de conscience et d’activité motrice spontanée, abolition des réflexes du tronc cérébral, absence de ventilation spontanée (épreuve d’hypercapnie) ; confirmée par deux EEG nuls et aréactifs de 30 min à 4 h d’intervalle ou par une angiographie (angioscanner).",
    ML, saisie=unique("+Deux EEG nuls et aréactifs", "Scanner cérébral sans contraste", "Ponction lombaire", "Dosage du lactate sanguin artériel")))
C(Carte("cert-w-suspect", "013-13", "methodologie", "Mort suspecte", "single", 6,
    "Décès par pendaison : case à cocher sur le certificat ?",
    ["Obstacle médico-légal"],
    ["Mort violente", "Procureur", "Enquête"],
    "Mort violente",
    "Obstacle médico-légal : mort violente (suicide, accident, homicide), suspecte, subite inexpliquée, ou dont la cause est inconnue. Il suspend les opérations funéraires et entraîne une enquête sur décision du procureur.",
    DECES, saisie=unique("+Obstacle médico-légal", "Mise en bière immédiate", "Don du corps", "Soins de conservation autorisés")))
C(Carte("cert-w-deces", "013-16", "methodologie", "Certificat de décès", "single", 6,
    "Certificat de décès : partie anonymisée transmise à l’Inserm ?",
    ["Volet médical"],
    ["Causes", "Épidémiologie", "CépiDc"],
    "Statistiques",
    "Certificat de décès (électronique de préférence) : volet administratif (identité, obstacle médico-légal, opérations funéraires) et volet médical anonymisé (causes du décès) transmis à l’Inserm (CépiDc) pour les statistiques ; rédigé par un médecin après examen du corps.",
    DECES, saisie=unique("+Volet médical", "Volet administratif", "Volet judiciaire", "Volet de la mairie destiné à la famille")))
C(Carte("cert-w-prev", "013-06", "sante-publique", "Prévalence des violences", "single", 6,
    "France : fréquence des femmes tuées par leur conjoint ou ex-conjoint ?",
    ["≈ 1 tous les 3 jours"],
    ["Féminicides", "Observatoire", "Chiffre annuel"],
    "Ordre de grandeur",
    "Violences conjugales en France (MIPROF) : environ 200 000 femmes victimes par an de violences physiques ou sexuelles par leur conjoint ou ex-conjoint ; environ une femme tuée tous les 3 jours. La majorité ne porte pas plainte.",
    MIPROF, saisie=unique("+≈ 1 tous les 3 jours", "≈ 1 par mois", "≈ 1 par an", "≈ 10 par jour sur le territoire")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("cert-z-dg1", "013-14", "seuils", "Chronologie des signes", "match", 5,
    "Associez le signe positif de la mort à son délai d’apparition.",
    ["Lividités : 30 min à 2 h", "Rigidité : 2 à 3 h", "Lividités fixées : 12 h", "Fin de la rigidité : 36-48 h"],
    ["Couleur", "Raideur", "Fixation", "Résolution"],
    "Thanatologie",
    "Lividités dès 30 min à 2 h, épargnant les zones d’appui, fixées vers 12 h ; rigidité débutant vers 2-3 h par la nuque, complète vers 12 h, disparaissant vers 36-48 h ; refroidissement progressif ; putréfaction (tache verte abdominale).",
    ML, saisie=appariement(("Apparition des lividités", "30 min à 2 h"), ("Début de la rigidité", "2 à 3 h"), ("Fixation des lividités", "Vers 12 h"), ("Disparition de la rigidité", "36 à 48 h"))))
C(Carte("cert-z-dg2", "013-14", "signes", "Lividités", "truefalse", 5,
    "Lividités cadavériques : vrai ou faux ?",
    ["Vrai"],
    ["Appui", "Délai", "Position"],
    "Thanatologie",
    "Les lividités apparaissent dans les parties déclives en épargnant les zones d’appui ; elles s’effacent à la pression avant d’être fixées vers 12 h ; des lividités discordantes avec la position font suspecter un déplacement du corps.",
    ML, saisie=vrai_faux("V Elles épargnent les zones d’appui | Elles prédominent sur les zones d’appui",
                         "V Elles sont fixées vers 12 h | Elles sont fixées dès 10 minutes",
                         "V Des lividités discordantes font suspecter un déplacement | Des lividités discordantes sont normales")))
C(Carte("cert-z-dg3", "013-14", "prises-en-charge", "Mort encéphalique", "single", 6,
    "Patient en réanimation : diagnostic de mort sans signes cadavériques ?",
    ["Destruction irréversible de l’encéphale"],
    ["Coma", "Tronc cérébral", "Examens"],
    "Diagnostic",
    "Chez un patient ventilé, la mort se diagnostique sur les critères de mort encéphalique : coma aréactif, abolition des réflexes du tronc cérébral, absence de ventilation spontanée, confirmés par deux EEG ou une angiographie.",
    DECES, saisie=unique("+Destruction irréversible de l’encéphale", "Lividités apparues après 2 h", "Absence de réveil spontané", "Arrêt de la diurèse sur 24 heures")))
C(Carte("cert-z-vc1", "013-08", "sante-publique", "Repérage systématique", "truefalse", 5,
    "Dépister des violences conjugales : vrai ou faux ?",
    ["Vrai"],
    ["HAS", "Grossesse", "Signalement"],
    "Repérage",
    "La HAS recommande de poser systématiquement la question des violences ; la grossesse est une période à risque (suivi tardif) ; la vulnérabilité aggrave les peines ; en cas de danger immédiat et d’emprise, la loi autorise le signalement sans accord de la victime majeure.",
    MIPROF, saisie=vrai_faux("V La HAS recommande de poser systématiquement la question | La HAS déconseille d’aborder le sujet",
                             "V Un suivi de grossesse tardif est un signe d’alerte | Un suivi de grossesse tardif est rassurant",
                             "V Le signalement sans accord est possible en cas de danger immédiat et d’emprise | Le signalement est interdit sans accord de la victime")))
C(Carte("cert-z-vc2", "013-08", "signes", "Signes d’alerte", "multi", 5,
    "Consultation de médecine générale : indices évocateurs de violences conjugales ?",
    ["Explications incohérentes des lésions", "Consultations répétées", "Idées suicidaires"],
    ["Récit", "Fréquence", "Détresse"],
    "Alerte",
    "Signes d’alerte : lésions inexpliquées ou explications incohérentes, consultations répétées, conjoint omniprésent, troubles anxio-dépressifs, idées suicidaires, suivi de grossesse tardif, addictions.",
    MIPROF, saisie=multiple("+Explications incohérentes des lésions", "+Consultations répétées", "+Idées suicidaires", "Hypertension artérielle isolée", "Myopie")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("cert-j-mort1", "013-12", "signes", "Mort encéphalique : clinique", "multi", 5,
    "Mort encéphalique : critères cliniques ?",
    ["Coma aréactif", "Abolition des réflexes du tronc", "Absence de ventilation spontanée"],
    ["Hypercapnie", "Encéphale", "Cumulatif"],
    "Critères",
    "Mort encéphalique (décret du 2 décembre 1996) : coma aréactif, abolition de tous les réflexes du tronc cérébral, absence de ventilation spontanée (épreuve d’hypercapnie) ; confirmation par deux EEG nuls et aréactifs de 30 minutes à 4 heures d’intervalle ou une angiographie montrant l’arrêt de la circulation encéphalique.",
    DECES, saisie=multiple("+Coma aréactif", "+Abolition des réflexes du tronc", "+Absence de ventilation spontanée", "Mydriase unilatérale", "Hypothermie")))
C(Carte("cert-j-mort2", "013-12", "imagerie", "Angiographie", "single", 6,
    "Mort encéphalique : examen alternatif aux deux EEG ?",
    ["Angiographie cérébrale"],
    ["Circulation", "Arrêt", "Vaisseaux"],
    "Confirmation",
    "L’angiographie (ou angioscanner) montrant l’arrêt de la circulation encéphalique peut remplacer les deux EEG.",
    DECES, saisie=unique("+Angiographie cérébrale", "IRM de diffusion", "Ponction lombaire", "Doppler cervical des vertébrales")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("cert-h-dc1", "013-16", "methodologie", "Certificat de décès : obstacle", "truefalse", 5,
    "Certificat de décès : vrai ou faux ?",
    ["Obstacle médico-légal suspend l’inhumation"],
    ["Procureur", "Volet médical"],
    "Rédaction",
    "Rédigé après constat du décès, de préférence par voie électronique : volet administratif nominatif et volet médical anonyme et confidentiel (Inserm). Cocher l’obstacle médico-légal en cas de mort violente ou suspecte : le corps est mis à disposition du procureur. Mise en bière immédiate si maladie contagieuse listée.",
    DECES, saisie=vrai_faux("V Le volet médical est transmis de façon anonyme | Le volet médical est transmis de façon nominative",
                          "V La voie électronique est privilégiée | La voie électronique est interdite",
                          "F L’obstacle médico-légal se coche pour une mort naturelle attendue | L’obstacle médico-légal se coche pour une mort suspecte")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("cert-g-reg1", "013-01", "methodologie", "Certificat : contenu", "truefalse", 5,
    "Rédaction d’un certificat médical : vrai ou faux ?",
    ["Dires du patient au conditionnel"],
    ["Constatations", "Secret"],
    "Règles",
    "Certificat rédigé après examen, décrivant des constatations objectives, rapportant les dires du patient au conditionnel, sans désigner de tiers, respectant le secret médical, daté du jour, signé et remis en main propre au patient.",
    CNOM, saisie=vrai_faux("V Il est daté du jour de sa rédaction | Il peut être antidaté à la demande du patient",
                          "V Il est remis en main propre au patient | Il est envoyé directement à l’employeur",
                          "F Il peut nommer l’auteur présumé des violences | Il ne désigne pas l’auteur présumé")))
C(Carte("cert-g-sig1", "013-10", "methodologie", "Signalement : mineur", "single", 5,
    "Sévices sur un mineur : accord nécessaire pour le signalement ?",
    ["Non, aucun accord requis"],
    ["Procureur", "Vulnérable"],
    "Signalement",
    "Signalement sans accord : mineur ou personne vulnérable (âge, maladie, handicap). Violences conjugales sur majeur : avec son accord, ou sans accord depuis 2020 si danger immédiat et emprise (le médecin s’efforce d’obtenir l’accord et l’informe).",
    CP, saisie=unique("+Non, aucun accord requis", "Oui, accord des parents", "Oui, accord du mineur", "Non, sauf après 15 ans")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("cert-f-obl1", "013-02", "methodologie", "Certificat interdit", "single", 5,
    "Certificat interdit depuis la loi du 24 août 2021 ?",
    ["Virginité"],
    ["Loi", "Interdiction"],
    "Certificats",
    "Certificats prévus par la loi : décès, santé de l’enfant (8e jour, 9e et 24e mois), soins psychiatriques sans consentement, accident du travail et maladie professionnelle, mesure de protection juridique (médecin inscrit sur la liste du procureur) ; le certificat de virginité est interdit depuis la loi du 24 août 2021.",
    CNOM, saisie=unique("+Virginité", "Décès", "Coups et blessures", "Non-contagion")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("cert-e-oml1", "013-13", "sante-publique", "Obstacle médico-légal : conséquence", "single", 4,
    "Obstacle médico-légal coché : qui décide de la suite ?",
    ["Procureur de la République"],
    ["Enquête", "Autopsie", "Officier de police"],
    "Autorité",
    "L’obstacle médico-légal suspend l’inhumation et les soins de conservation ; l’officier de police judiciaire est informé et le procureur de la République décide de l’enquête et d’une éventuelle autopsie médico-légale.",
    DECES, saisie=unique("+Procureur de la République", "Médecin légiste", "Maire de la commune", "Préfet")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("cert-n-psy2", "013-11", "signes", "Enfants exposés", "single", 4,
    "Enfant exposé aux violences conjugales : conséquence ?",
    ["Troubles du développement"],
    ["Comportement", "Témoin"],
    "Enfant",
    "Les enfants exposés aux violences conjugales sont des victimes : troubles du développement, du comportement, du sommeil, de la scolarité.",
    HASV, saisie=unique("+Troubles du développement", "Pas de retentissement", "Retard de croissance osseuse", "Diabète")))
C(Carte("cert-n-psy3", "013-11", "sante-publique", "ITT psychologique", "single", 5,
    "Certificat de violences conjugales : retentissement psychique à évaluer ?",
    ["ITT psychologique"],
    ["Certificat", "Juge"],
    "Certificat",
    "Le certificat évalue aussi le retentissement psychologique (ITT psychologique), au même titre que les lésions physiques.",
    ML, saisie=unique("+ITT psychologique", "Taux d’invalidité", "Aptitude au travail", "Capacité civile")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("cert-o-les1", "013-05", "signes", "Lésions traumatiques", "match", 4,
    "Lésion : mécanisme évoqué ?",
    ["Appariement"],
    ["Médecine légale", "Plaie"],
    "Lésions élémentaires",
    "Plaie à bords nets, sans pont tissulaire, plus longue que profonde : arme tranchante. Plaie contuse à bords irréguliers avec ponts tissulaires : objet contondant. Ecchymoses en série, à type de marques d’objet : coups portés.",
    CP, saisie=appariement(("Bords nets sans pont tissulaire", "Arme tranchante"), ("Ponts tissulaires", "Objet contondant"), ("Ecchymoses en forme d’objet", "Coups portés"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("cert-i-sig1", "013-09", "methodologie", "Signalement judiciaire", "truefalse", 4,
    "Signalement au procureur : conditions et levée du secret, vrai ou faux ?",
    ["Évaluer"],
    ["Procureur", "Bonne foi"],
    "Signalement",
    "Le signalement judiciaire est l’écrit par lequel le médecin porte à la connaissance du procureur de la République des faits laissant présumer des violences (article 226-14 du Code pénal, dérogation au secret). Le médecin qui signale de bonne foi ne peut être sanctionné. Hors danger grave et immédiat pour un mineur : information préoccupante transmise à la cellule départementale (CRIP).",
    CP, saisie=vrai_faux("V Adressé au procureur | Adressé au maire", "V Protection du médecin de bonne foi | Sanction en cas d’erreur de bonne foi", "V Dérogation légale au secret | Violation du secret punie")))
C(Carte("cert-i-sig2", "013-09", "methodologie", "Signalement ou information préoccupante", "match", 4,
    "Situation et destinataire : appariez.",
    ["Appariement"],
    ["Mineur", "Danger"],
    "Destinataires",
    "Mineur en danger grave et immédiat : signalement au procureur de la République. Mineur en danger ou en risque de l’être sans urgence : information préoccupante à la CRIP du département. Majeur vulnérable victime : signalement au procureur (sans accord si vulnérable).",
    CP, saisie=appariement(("Mineur en danger immédiat", "Procureur de la République"), ("Mineur en risque sans urgence", "Cellule départementale CRIP"), ("Majeur vulnérable victime", "Procureur, sans accord exigé"))))
C(Carte("cert-i-les1", "013-04", "signes", "Lésions traumatiques élémentaires", "match", 4,
    "Lésion et mécanisme : appariez.",
    ["Appariement"],
    ["Plaie", "Contusion"],
    "Lésions",
    "Ecchymose : contusion par objet contondant, couleur évolutive, datation imprécise. Plaie par instrument tranchant : bords nets, plus longue que profonde. Plaie par instrument piquant : orifice étroit, plus profonde que longue. Dermabrasion : frottement. Plaie contuse : bords irréguliers avec ponts tissulaires.",
    ML, saisie=appariement(("Ecchymose", "Objet contondant"), ("Plaie à bords nets", "Instrument tranchant"), ("Orifice étroit profond", "Instrument piquant"), ("Dermabrasion", "Frottement"))))
C(Carte("cert-i-aut1", "013-17", "methodologie", "Types d’autopsie", "match", 4,
    "Type d’autopsie et caractéristique : appariez.",
    ["Appariement"],
    ["Procureur", "Famille"],
    "Autopsies",
    "Autopsie médico-légale : ordonnée par le procureur ou le juge d’instruction, la famille ne peut s’y opposer. Autopsie médicale (scientifique) : à visée diagnostique ou de recherche, après information des proches et vérification du registre national des refus.",
    ML, saisie=appariement(("Médico-légale", "Ordonnée par un magistrat"), ("Médicale diagnostique", "Registre des refus consulté"), ("Médicale de recherche", "Information des proches"))))
C(Carte("cert-i-vc1", "013-06", "sante-publique", "Violences conjugales : épidémiologie", "truefalse", 3,
    "Violences conjugales : ampleur et repérage, vrai ou faux ?",
    ["Évaluer"],
    ["Plainte", "Sous-déclaration"],
    "Épidémiologie",
    "Chaque année en France, ≈ 200 000 à 250 000 femmes déclarent des violences physiques et/ou sexuelles de leur conjoint ; ≈ 100 à 150 féminicides ; violences largement sous-déclarées, une minorité porte plainte ; tous milieux sociaux.",
    MIPROF, saisie=vrai_faux("V Largement sous-déclarées | Exhaustivement déclarées", "V Minorité de plaintes | Majorité de plaintes", "V Tous milieux sociaux | Limitées aux milieux défavorisés")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("cert-l-liv1", "013-15", "signes", "Lividités et rigidité", "truefalse", 3,
    "Signes post-mortem : vrai ou faux ?",
    ["Évaluer"],
    ["Délai", "Cadavre"],
    "Chronologie",
    "Les lividités, d’abord effaçables à la pression, se fixent au-delà d’une douzaine d’heures environ ; une discordance entre leur topographie et la position du corps permet de repérer un déplacement. La rigidité débute vers 2-3 h (nuque, mâchoire), est complète vers 12 h puis cède. Ces signes aident à estimer grossièrement le délai post-mortem.",
    ML, saisie=vrai_faux("V Lividités effaçables au début | Lividités fixées dès la première heure", "V Repèrent un déplacement du corps | Sans intérêt pour la position du corps", "V Estimation grossière du délai | Datation précise à l’heure près")))
C(Carte("cert-l-liv2", "013-15", "seuils", "Fixation des lividités", "unique", 3,
    "Lividités : délai de fixation ?",
    ["≈ 12 heures"],
    ["Pression", "Délai"],
    "Délai",
    "Les lividités apparaissent dans les zones déclives vers 1-3 h, d’abord effaçables à la pression, puis se fixent au-delà d’une douzaine d’heures environ.",
    ML, saisie=unique("+≈ 12 heures", "≈ 30 minutes", "≈ 3 jours", "≈ 1 semaine")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("cert-n2-vc1", "013-07", "sante-publique", "Violences conjugales : mécanismes", "truefalse", 3,
    "Violences conjugales : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Couple", "Emprise"],
    "Particularités",
    "Les violences conjugales se distinguent d’un conflit de couple par la domination et l’emprise ; cycle en 4 phases (tension, agression, justification avec inversion de la culpabilité, lune de miel) qui maintient la victime dans la relation ; violences psychologiques, physiques, sexuelles, économiques ; risque d’homicide maximal lors de la séparation.",
    MIPROF, saisie=vrai_faux("V Domination d’un partenaire | Désaccord symétrique entre partenaires", "V Risque maximal à la séparation | Risque nul après la séparation", "V Cycle en 4 phases | Violence sans phase d’accalmie")))
C(Carte("cert-n2-vc2", "013-07", "sante-publique", "Cycle de la violence", "order", 3,
    "Cycle de la violence conjugale : ordonnez les phases.",
    ["Montée de la tension", "Agression", "Justification et inversion de la culpabilité", "Lune de miel"],
    ["Couple", "Emprise"],
    "Cycle",
    "Montée de la tension, agression, justification (l’auteur rend la victime responsable : inversion de la culpabilité), puis rémission « lune de miel » qui maintient la victime dans la relation ; les cycles s’accélèrent.",
    MIPROF, saisie=ordre("Montée de la tension", "Agression", "Justification et inversion de la culpabilité", "Lune de miel")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("cert-q2-sig1", "013-10", "sante-publique", "Signalement des violences conjugales", "multiple", 3,
    "Violences conjugales : conditions du signalement sans accord de la victime ?",
    ["Danger immédiat pour la vie", "Victime sous emprise"],
    ["Couple", "Procureur"],
    "Dérogation",
    "Depuis 2020 (art. 226-14 CP), le médecin peut signaler au procureur sans l’accord de la victime majeure s’il estime que les violences mettent sa vie en danger immédiat et qu’elle n’est pas en mesure de se protéger en raison de l’emprise ; il s’efforce d’obtenir son accord et l’informe du signalement. Mineur ou personne vulnérable (âge, handicap) : signalement sans accord.",
    CP, saisie=multiple("+Danger immédiat pour la vie", "+Victime sous emprise", "Plainte déjà déposée", "Demande écrite du conjoint")))

# --- couverture 2026-12 (vague 26) ---

# --- couverture 2026-12 (vague 27) ---
C(Carte("cert-s2-me1", "013-12", "seuils", "Constat de mort encéphalique", "truefalse", 3,
    "Constat de mort encéphalique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Décret", "Prélèvement"],
    "Mort encéphalique",
    "La mort est l’arrêt définitif et irréversible des fonctions vitales. Mort encéphalique (décret du 2 décembre 1996) : coma aréactif, abolition des réflexes du tronc, absence de ventilation spontanée (épreuve d’hypercapnie) et confirmation par deux EEG nuls et aréactifs de 30 minutes à 4 heures d’intervalle, ou par une angiographie objectivant l’arrêt de la circulation encéphalique, qui peut remplacer les deux EEG.",
    DECES, saisie=vrai_faux("V Deux EEG à 4 h d’intervalle | Un EEG unique suffit", "V Angiographie : alternative aux EEG | Angiographie : en plus des EEG", "V Épreuve d’hypercapnie | Épreuve d’effort")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("cert-u2-obl1", "013-02", "sante-publique", "Certificats prévus par les textes", "multiple", 2,
    "Certificats médicaux prévus par les textes (obligatoires) ?",
    ["Certificat de décès", "Certificat de maladie professionnelle", "Certificats de santé de l’enfant", "Certificat pour mesure de protection juridique"],
    ["Réglementaire", "Demande"],
    "Textes",
    "Certificats imposés par les textes : décès, accident du travail et maladie professionnelle, certificats de santé de l’enfant (8e jour, 9e et 24e mois), soins psychiatriques sans consentement, mesure de protection juridique (médecin inscrit sur la liste du procureur), coups et blessures sur réquisition. Les certificats sans fondement réglementaire (sortie scolaire, absence à l’école, etc.) doivent être refusés.",
    ML, saisie=multiple("+Certificat de décès", "+Certificat de maladie professionnelle", "+Certificats de santé de l’enfant", "+Certificat pour mesure de protection juridique", "Certificat d’aptitude pour une sortie scolaire", "Certificat de bonne santé pour un voyage")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("cert-a3-oml1", "013-13", "sante-publique", "Conséquences de l’obstacle médico-légal", "multiple", 2,
    "Obstacle médico-légal coché : conséquences ?",
    ["Corps à disposition de la justice", "Pas de soins de conservation", "Autopsie médico-légale possible"],
    ["Certificat", "Procureur"],
    "Effets",
    "Obstacle médico-légal : le corps est à la disposition de la justice ; information de l’officier de police judiciaire ; enquête sur décision du procureur, autopsie médico-légale possible ; pas de soins de conservation, de transfert ni de crémation avant autorisation.",
    DECES, saisie=multiple("+Corps à disposition de la justice", "+Pas de soins de conservation", "+Autopsie médico-légale possible", "Inhumation autorisée dès 24 heures", "Crémation libre selon la famille")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("cert-b3-sig1", "013-10", "sante-publique", "Signalement sans accord : violences conjugales", "truefalse", 2,
    "Violences conjugales et levée du secret : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Couple", "Secret"],
    "Conditions",
    "Le médecin peut signaler au procureur sans l’accord d’une victime majeure de violences conjugales s’il estime que celles-ci mettent sa vie en danger immédiat et qu’elle n’est pas en mesure de se protéger en raison de l’emprise ; il s’efforce d’obtenir l’accord et l’informe en cas de signalement. Mineur ou personne vulnérable : sans accord.",
    CP, saisie=vrai_faux("V Danger immédiat et emprise | Toute violence déclarée suffit", "V Le médecin cherche l’accord | Accord jamais recherché", "V Victime informée du signalement | Victime tenue dans l’ignorance")))
C(Carte("cert-b3-me1", "013-12", "seuils", "Mort encéphalique : intervalle des EEG", "unique", 3,
    "Mort encéphalique : intervalle entre les deux EEG nuls ?",
    ["4 heures"],
    ["Coma", "Décès"],
    "Intervalle",
    "La mort est l’arrêt définitif et irréversible des fonctions vitales. Mort encéphalique (décret du 2 décembre 1996) : coma aréactif, abolition des réflexes du tronc, absence de ventilation spontanée (épreuve d’hypercapnie) ; confirmation par deux EEG nuls et aréactifs de 30 minutes à 4 heures d’intervalle, ou par une angiographie objectivant l’arrêt de la circulation encéphalique.",
    DECES, saisie=unique("+4 heures", "30 minutes", "24 heures", "48 heures")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("cert-c3-ill1", "013-02", "sante-publique", "Certificats à refuser", "multiple", 2,
    "Certificats médicaux à refuser ?",
    ["Certificat de virginité", "Absence scolaire de courte durée", "Sortie scolaire"],
    ["Certificat", "Déontologie"],
    "Refus",
    "Certificats prévus par les textes : décès, santé de l’enfant (8e jour, 9e, 24e mois), soins sans consentement, coups et blessures sur réquisition, accident du travail ; les certificats sans fondement réglementaire (absence scolaire courte, sortie scolaire, virginité, interdit depuis 2021) doivent être refusés ; certificat pour mesure de protection par un médecin inscrit sur la liste du procureur.",
    CNOM, saisie=multiple("+Certificat de virginité", "+Absence scolaire de courte durée", "+Sortie scolaire", "Certificat de décès", "Certificat de coups et blessures")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("cert-e3-psy1", "013-11", "signes", "Violences conjugales : retentissement", "multiple", 2,
    "Victime de violences conjugales : retentissement psychique ?",
    ["Stress post-traumatique", "Conduites addictives", "Risque suicidaire"],
    ["Violences", "Couple"],
    "Retentissement",
    "Retentissement psychologique des violences conjugales : trouble de stress post-traumatique, dépression, anxiété, risque suicidaire, addictions, troubles du sommeil et alimentaires, plaintes somatiques, isolement ; emprise ; enfants exposés : troubles du développement et du comportement ; à décrire dans le certificat (ITT incluant le retentissement psychologique).",
    MIPROF, saisie=multiple("+Stress post-traumatique", "+Conduites addictives", "+Risque suicidaire", "Hypomanie", "Hyperthymie")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("cert-g3-sig1", "013-10", "sante-publique", "Signalement : destinataire", "unique", 2,
    "Signalement judiciaire d’une maltraitance par un médecin : destinataire ?",
    ["Procureur de la République"],
    ["Justice", "Secret"],
    "Destinataire",
    "Signalement : adressé au procureur de la République (danger grave, sévices sur mineur ou personne vulnérable, violences conjugales avec danger immédiat et emprise) ; information préoccupante : adressée à la CRIP du département (enfant en danger ou en risque de l’être, sans urgence) ; le médecin ne peut être sanctionné pour un signalement de bonne foi.",
    ML, saisie=unique("+Procureur de la République", "Directeur de l’ARS", "Conseil départemental de l’Ordre", "Commissariat de police local")))
C(Carte("cert-g3-me1", "013-12", "seuils", "Mort encéphalique : ventilation", "truefalse", 3,
    "Constat de mort encéphalique sous ventilation : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Décès", "Réanimation"],
    "Constat",
    "Mort encéphalique (patient ventilé) : absence totale de conscience et d’activité motrice spontanée, abolition de tous les réflexes du tronc cérébral, absence de ventilation spontanée (épreuve d’hypercapnie) ; confirmation par deux EEG nuls et aréactifs de 30 min à 4 h d’intervalle ou angiographie cérébrale (angioscanner) ; procès-verbal signé par deux médecins.",
    DECES, saisie=vrai_faux("V Épreuve d’hypercapnie pour l’apnée | Apnée appréciée sans test", "V Procès-verbal signé par deux médecins | Procès-verbal signé par l’infirmier", "F Un EEG unique suffit | Deux EEG espacés nécessaires")))
C(Carte("cert-g3-oml1", "013-13", "sante-publique", "Obstacle médico-légal : conséquences pratiques", "multiple", 2,
    "Obstacle médico-légal coché : actes alors suspendus ?",
    ["Soins de conservation", "Crémation", "Prélèvements d’organes sans accord du procureur"],
    ["Décès", "Justice"],
    "Suspension",
    "Obstacle médico-légal (mort violente, suspecte, inhabituelle) : corps à disposition de la justice, procureur saisi par l’officier d’état civil ou les forces de l’ordre ; suspension des soins de conservation, du don du corps, du transfert, de l’inhumation et de la crémation jusqu’à autorisation ; autopsie médico-légale éventuelle.",
    CNOM, saisie=multiple("+Soins de conservation", "+Crémation", "+Prélèvements d’organes sans accord du procureur", "Déclaration du décès en mairie", "Délivrance du certificat de décès")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("cert-m3-ml1", "013-13", "sante-publique", "Obstacle médico-légal", "truefalse", 2,
    "Mort suspecte et obstacle médico-légal : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Décès", "Justice"],
    "Obstacle médico-légal",
    "Mort violente, suspecte ou inhabituelle (mort subite inexpliquée) : le médecin coche l’obstacle médico-légal sur le certificat de décès ; il suspend les opérations funéraires : pas de soins de conservation, de transfert ni de crémation avant autorisation ; information de l’officier de police judiciaire, procureur saisi par l’officier d’état civil ; le procureur de la République décide de l’enquête ; autopsie médico-légale possible.",
    DECES, saisie=vrai_faux("V Opérations funéraires suspendues | Crémation autorisée immédiatement", "V Le procureur décide de l’enquête | Le médecin décide de l’autopsie", "F Soins de conservation autorisés | Soins de conservation interdits avant autorisation")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("cert-s3-vio1", "013-08", "signes", "Violences conjugales : conjoint", "unique", 2,
    "Violences conjugales : comportement du conjoint évocateur en consultation ?",
    ["Refuse de la laisser seule"],
    ["Couple", "Consultation"],
    "Comportement",
    "Situations de vulnérabilité : grossesse, handicap, dépendance financière, isolement, migration ; indices de violences conjugales : conjoint qui répond à la place de la patiente et refuse de la laisser seule, consultations répétées, lésions inexpliquées ; la vulnérabilité aggrave les peines.",
    MIPROF, saisie=unique("+Refuse de la laisser seule", "Attend discrètement en salle d’attente", "Ne vient jamais aux consultations", "Pose peu de questions au médecin")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("cert-t3-liv1", "013-14", "seuils", "Lividités : fixation", "unique", 2,
    "Lividités cadavériques : délai approximatif de fixation ?",
    ["Environ 12 heures"],
    ["Décès", "Délai"],
    "Délai",
    "Diagnostic de la mort : signes négatifs (absence de conscience, de ventilation spontanée, de pouls, abolition des réflexes du tronc cérébral, mydriase) et signes positifs : lividités (apparaissent vers 2 à 4 heures, elles s’effacent à la pression avant d’être fixées vers 12 h), rigidité, refroidissement.",
    ML, saisie=unique("+Environ 12 heures", "Environ 1 heure", "Environ 3 jours", "Environ 7 jours après le décès")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-013-01", "013-01", "prises-en-charge", "Certificat médical", "unique", 4,
    "Certificat : peut-on écrire « frappée par son mari » ?",
    ["Non, citer ses propos"],
    ["« La patiente déclare »", "Aucun tiers mis en cause"],
    "Principe",
    "Rapporter les dires entre guillemets, au conditionnel.",
    ("Conseil national de l’Ordre des médecins · Certificats médicaux, article R4127-76 du CSP", "https://www.conseil-national.medecin.fr"), saisie=unique("+Non, citer ses propos", "Non, sauf si l’on y croit", "Oui, sur sa demande", "Oui, si traces visibles")))
C(Carte("v70-013-02", "013-01", "prises-en-charge", "Certificat médical", "unique", 4,
    "Certificat de complaisance : quelle conséquence ?",
    ["Sanction pénale et ordinale"],
    ["Faux", "Attestation mensongère"],
    "Prise en charge",
    "Faux certificat : code pénal et sanction disciplinaire.",
    ("Conseil national de l’Ordre des médecins · Certificats médicaux, article R4127-76 du CSP", "https://www.conseil-national.medecin.fr"), saisie=unique("+Sanction pénale et ordinale", "Simple rappel à l’Ordre", "Aucune, sauf récidive", "Amende forfaitaire")))
C(Carte("v70-013-03", "013-07", "maladies", "Certificat médical", "unique", 4,
    "ITT au sens pénal : que mesure-t-elle ?",
    ["Gêne dans la vie courante"],
    ["Même sans emploi", "En jours"],
    "Diagnostic",
    "Incapacité à accomplir les actes usuels, distincte de l’arrêt de travail.",
    ("MIPROF · Lettre de l’Observatoire national des violences faites aux femmes", "https://arretonslesviolences.gouv.fr"), saisie=unique("+Gêne dans la vie courante", "Durée d’arrêt de travail", "Séquelle définitive", "Coût des soins")))
C(Carte("v70-013-04", "013-08", "signes", "Certificat médical", "unique", 4,
    "Violences volontaires : au-delà de combien de jours d’ITT devient-ce un délit ?",
    ["8 jours"],
    ["Sans circonstance aggravante", "Contravention en deçà"],
    "Durée",
    "ITT > 8 jours : délit ; en deçà, contravention sauf circonstance aggravante (conjoint…).",
    ("HAS · Repérage des femmes victimes de violences au sein du couple, 2019", "https://www.has-sante.fr"), saisie=unique("+8 jours", "2 jours", "30 jours", "90 jours")))
C(Carte("v70-013-05", "013-08", "signes", "Certificat médical", "unique", 4,
    "Enfant exposé aux violences conjugales : quel statut ?",
    ["Victime"],
    ["Loi", "Autorité parentale"],
    "Sémiologie",
    "L’enfant exposé est une victime à part entière.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple, 2019", "https://www.has-sante.fr"), saisie=unique("+Victime", "Simple témoin", "Complice", "Tiers extérieur")))
C(Carte("v70-013-06", "013-10", "prises-en-charge", "Certificat médical", "unique", 5,
    "Danger immédiat et emprise : par quel dispositif signaler sans accord ?",
    ["Article 226-14"],
    ["Vade-mecum de 2020", "Procureur"],
    "Prise en charge",
    "Depuis 2020, signalement possible sans accord si danger vital immédiat et emprise.",
    ("Code pénal · Articles 222-11 à 222-13, 222-19, 226-14", "https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070719"), saisie=unique("+Article 226-14", "Loi Evin", "Article 40 du code du travail", "Plan blanc")))
C(Carte("v70-013-07", "013-16", "sante-publique", "Certificat de décès", "unique", 4,
    "Depuis 2025, quel autre soignant formé peut certifier un décès ?",
    ["Infirmier"],
    ["Volontaire", "Adulte"],
    "Santé publique",
    "Infirmiers volontaires formés, hors mort violente et mineur.",
    ("Ministère de la Santé · Certificat de décès et décret du 2 décembre 1996 sur la mort encéphalique", "https://www.legifrance.gouv.fr"), saisie=unique("+Infirmier", "Aide-soignant", "Psychologue", "Ambulancier")))
C(Carte("v70-013-08", "013-16", "prises-en-charge", "Certificat de décès", "unique", 4,
    "Mort suspecte : quelle case cocher ?",
    ["Obstacle médico-légal"],
    ["Procureur", "Levée de corps"],
    "Prise en charge",
    "OML : corps à disposition de la justice, inhumation suspendue.",
    ("Ministère de la Santé · Certificat de décès et décret du 2 décembre 1996 sur la mort encéphalique", "https://www.legifrance.gouv.fr"), saisie=unique("+Obstacle médico-légal", "Don du corps", "Mise en bière immédiate", "Prothèse à pile")))
C(Carte("v70-013-09", "013-16", "prises-en-charge", "Certificat de décès", "unique", 5,
    "Avant une crémation : quel dispositif retirer du corps ?",
    ["Stimulateur cardiaque"],
    ["Pile", "Explosion"],
    "Prise en charge",
    "Dispositif à pile : à explanter avant la mise en bière.",
    ("Ministère de la Santé · Certificat de décès et décret du 2 décembre 1996 sur la mort encéphalique", "https://www.legifrance.gouv.fr"), saisie=unique("+Stimulateur cardiaque", "Prothèse totale de hanche", "Stent coronaire", "Lentille intraoculaire")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-013-10", "013-01", "sante-publique", "Certificat médical", "unique", 4,
    "Employeur demandant un certificat sur l’état d’un salarié : que répondre ?",
    ["Refus, secret médical"],
    ["Tiers demandeur", "Relation de travail"],
    "Santé publique",
    "Un certificat se remet au patient lui-même, jamais à un tiers.",
    ("Conseil national de l’Ordre des médecins · Certificats médicaux, article R4127-76 du CSP", "https://www.conseil-national.medecin.fr"), saisie=unique("+Refus, secret médical", "Certificat sous pli fermé", "Certificat sans diagnostic", "Accord oral par téléphone")))
C(Carte("v70-013-11", "013-02", "sante-publique", "Certificat de décès", "unique", 5,
    "Certificat de décès : quel volet est anonyme et confidentiel ?",
    ["Volet médical"],
    ["Causes du décès", "Envoi à l’Inserm"],
    "Santé publique",
    "Les causes du décès, sans nom, alimentent la statistique nationale.",
    ("Conseil national de l’Ordre des médecins · Certificats médicaux, article R4127-76 du CSP", "https://www.conseil-national.medecin.fr"), saisie=unique("+Volet médical", "Volet administratif", "Volet funéraire", "Volet d’état civil")))
C(Carte("v70-013-12", "013-07", "sante-publique", "Violences conjugales", "unique", 3,
    "Conjoint qui coupe sa compagne de sa famille et de ses amis : quel mécanisme ?",
    ["Isolement"],
    ["Emprise", "Contrôle des contacts"],
    "Santé publique",
    "Privée de soutien, la victime dépend davantage de l’agresseur.",
    ("MIPROF · Lettre de l’Observatoire national des violences faites aux femmes", "https://arretonslesviolences.gouv.fr"), saisie=unique("+Isolement", "Lune de miel", "Justification", "Représailles")))
C(Carte("v70-013-13", "013-08", "complications", "Violences conjugales", "unique", 5,
    "Conjoint violent détenteur d’une arme à feu : quel risque augmente ?",
    ["Homicide"],
    ["Critère de danger", "Évaluation de la gravité"],
    "Complication",
    "Arme, strangulation, menaces de mort et séparation sont les grands critères de danger.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple, 2019", "https://www.has-sante.fr"), saisie=unique("+Homicide", "Récidive de dépression", "Fugue des enfants", "Perte d’emploi")))
C(Carte("v70-013-14", "013-10", "sante-publique", "Dérogations au secret", "unique", 6,
    "Patient dangereux possédant une arme : qui le médecin peut-il informer ?",
    ["Le préfet"],
    ["Dérogation légale", "Dangerosité"],
    "Acteur",
    "L’article 226-14 délie le médecin pour signaler au préfet un détenteur d’arme dangereux.",
    ("Code pénal · Articles 222-11 à 222-13, 222-19, 226-14", "https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070719"), saisie=unique("+Le préfet", "Le maire", "Le directeur de l’ARS", "Le juge des enfants")))
C(Carte("v70-013-15", "013-14", "signes", "Diagnostic de la mort", "unique", 6,
    "Putréfaction : où débute la tache verte abdominale ?",
    ["Fosse iliaque droite"],
    ["Vers 48 heures", "Cæcum"],
    "Sémiologie",
    "Les bactéries du cæcum, proche de la paroi, la font apparaître vers le 2e jour.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+Fosse iliaque droite", "Hypochondre gauche", "Épigastre", "Fosse iliaque gauche")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-013-16", "013-03", "seuils", "Incapacité totale de travail", "unique", 7,
    "Blessures involontaires : au-delà de quelle ITT est-ce un délit ?",
    ["3 mois"],
    ["Accident", "Tribunal correctionnel"],
    "Durée",
    "Pour des violences volontaires, le seuil est de 8 jours.",
    ("Code pénal · Articles 222-11 à 222-13, 222-19, 226-14", "https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070719"), saisie=unique("+3 mois", "8 jours", "30 jours", "1 an")))
C(Carte("v70-013-17", "013-04", "signes", "Médecine légale", "unique", 7,
    "Sillon du cou horizontal et complet : quel mécanisme ?",
    ["Strangulation au lien"],
    ["Pétéchies du visage", "Origine criminelle"],
    "Sémiologie",
    "Le sillon de pendaison est oblique et incomplet.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+Strangulation au lien", "Pendaison", "Strangulation manuelle", "Suffocation")))
C(Carte("v70-013-18", "013-05", "signes", "Médecine légale", "unique", 7,
    "Plaie par balle : quel dépôt trahit un tir rapproché ?",
    ["Tatouage de poudre"],
    ["Orifice d’entrée", "Moins d’un mètre"],
    "Sémiologie",
    "Il disparaît quand la distance augmente.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+Tatouage de poudre", "Rouille", "Verre pilé", "Croûte sèche")))
C(Carte("v70-013-19", "013-06", "sante-publique", "Violences faites aux femmes", "unique", 4,
    "Monde : quelle part des femmes subit des violences physiques ou sexuelles ?",
    ["Une sur trois"],
    ["Estimation de l’OMS", "Vie entière"],
    "Seuil",
    "Le partenaire intime est l’auteur le plus fréquent.",
    ("MIPROF · Lettre de l’Observatoire national des violences faites aux femmes", "https://arretonslesviolences.gouv.fr"), saisie=unique("+Une sur trois", "Une sur cent", "Une sur vingt", "Deux sur trois")))
C(Carte("v70-013-20", "013-14", "signes", "Signes de la mort", "unique", 5,
    "Cadavre à température ambiante : quelle perte de chaleur par heure ?",
    ["≈ 1 °C"],
    ["Température rectale", "Plateau initial"],
    "Sémiologie",
    "L’estimation est imprécise : vêtements, corpulence, ambiance.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+≈ 1 °C", "≈ 0,1 °C", "≈ 5 °C", "≈ 10 °C")))
C(Carte("v70-013-21", "013-17", "sante-publique", "Autopsie", "unique", 6,
    "Autopsie médicale : quel registre consulter avant de la pratiquer ?",
    ["Registre national des refus"],
    ["Opposition du vivant", "Agence de la biomédecine"],
    "Santé publique",
    "Il vaut aussi pour le don d’organes.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+Registre national des refus", "Registre du commerce", "Registre des cancers", "Registre d’état civil")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-013-22", "013-01", "sante-publique", "Certificats", "unique", 6,
    "Certificat : quel mot décrit les plaintes sans les affirmer ?",
    ["« Déclare »"],
    ["Conditionnel ou guillemets", "Constatations à part"],
    "Santé publique",
    "Les faits relatés ne sont jamais attestés par le médecin.",
    ("Conseil national de l’Ordre des médecins · Certificats médicaux, article R4127-76 du CSP", "https://www.conseil-national.medecin.fr"), saisie=unique("+« Déclare »", "« Prouve »", "« Certifie »", "« Démontre »")))
C(Carte("v70-013-23", "013-02", "sante-publique", "Certificats", "unique", 7,
    "Sport en club, adulte : quel document remplace souvent le certificat ?",
    ["Questionnaire de santé"],
    ["Réponse négative à tout", "Contrôle selon l’âge et le sport"],
    "Repère",
    "Certificat maintenu pour les disciplines à risque.",
    ("Conseil national de l’Ordre des médecins · Certificats médicaux, article R4127-76 du CSP", "https://www.conseil-national.medecin.fr"), saisie=unique("+Questionnaire de santé", "Groupe sanguin", "Ordonnance", "Attestation de domicile")))
C(Carte("v70-013-24", "013-08", "signes", "Vulnérabilité", "unique", 7,
    "Violences conjugales chez la femme enceinte : quelle complication obstétricale ?",
    ["Hématome rétroplacentaire"],
    ["Traumatisme abdominal", "Métrorragie douloureuse"],
    "Sémiologie",
    "Prématurité et retard de croissance sont aussi décrits.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple, 2019", "https://www.has-sante.fr"), saisie=unique("+Hématome rétroplacentaire", "Placenta prævia", "Mole", "Pré-éclampsie seule")))
C(Carte("v70-013-25", "013-10", "sante-publique", "Signalement", "unique", 6,
    "Majeur hors d’état de se protéger : quel accord pour signaler ?",
    ["Celui de personne"],
    ["Personne vulnérable", "Procureur"],
    "Santé publique",
    "Âge, maladie, handicap ou grossesse peuvent rendre vulnérable.",
    ("Code pénal · Articles 222-11 à 222-13, 222-19, 226-14", "https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070719"), saisie=unique("+Celui de personne", "Celui du conjoint", "Celui du préfet", "Celui de la CPAM")))
C(Carte("v70-013-26", "013-13", "sante-publique", "Mort suspecte", "unique", 7,
    "Décès pendant une intervention médicale : quelle précaution au certificat ?",
    ["Obstacle médico-légal si doute"],
    ["Accident possible", "Responsabilité"],
    "Santé publique",
    "Laisser en place les dispositifs médicaux.",
    ("Ministère de la Santé · Certificat de décès et décret du 2 décembre 1996 sur la mort encéphalique", "https://www.legifrance.gouv.fr"), saisie=unique("+Obstacle médico-légal si doute", "Mention « mort naturelle » d’office", "Certificat antidaté", "Silence")))
C(Carte("v70-013-27", "013-16", "sante-publique", "Certificat de décès", "unique", 7,
    "Certificat de décès : à quel organisme va le volet médical ?",
    ["CépiDc"],
    ["Inserm", "Codage des causes"],
    "Acteur",
    "Les statistiques nationales de mortalité viennent de là.",
    ("Ministère de la Santé · Certificat de décès et décret du 2 décembre 1996 sur la mort encéphalique", "https://www.legifrance.gouv.fr"), saisie=unique("+CépiDc", "ANSM", "ONIAM", "INED seul")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-013-28", "013-07", "methodologie", "Violences conjugales", "unique", 7,
    "Ordonnance de protection : quelle durée depuis 2024 ?",
    ["12 mois"],
    ["Juge aux affaires familiales", "Délivrée en 6 jours"],
    "Repère",
    "Loi du 13 juin 2024 : durée doublée, prolongation possible.",
    ("MIPROF · Lettre de l’Observatoire national des violences faites aux femmes", "https://arretonslesviolences.gouv.fr"), saisie=unique("+12 mois", "15 jours", "3 ans", "1 mois")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-013-29", "013-08", "signes", "Violences conjugales", "unique", 7,
    "Violences au sein du couple : quelle question poser systématiquement ?",
    ["Vous sentez-vous en sécurité ?"],
    ["En tête à tête", "Sans jugement"],
    "Sémiologie",
    "Repérage systématique : HAS 2019.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple, 2019", "https://www.has-sante.fr"), saisie=unique("+Vous sentez-vous en sécurité ?", "Êtes-vous heureuse ?", "Que lui avez-vous fait ?", "Pourquoi restez-vous ?")))
C(Carte("v70-013-30", "013-08", "etiologies", "Violences conjugales", "unique", 7,
    "Couple : quel moment augmente le risque de violence grave ?",
    ["Séparation"],
    ["Emprise menacée", "Homicides"],
    "Étiologie",
    "Plan de mise en sécurité.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple, 2019", "https://www.has-sante.fr"), saisie=unique("+Séparation", "Vacances", "Anniversaire", "Retraite")))
C(Carte("v70-013-31", "013-14", "signes", "Mort", "unique", 7,
    "Lividités rouge carmin : quelle intoxication ?",
    ["Monoxyde de carbone"],
    ["Carboxyhémoglobine", "Chauffage défectueux"],
    "Sémiologie",
    "Cyanure et froid : teinte proche.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+Monoxyde de carbone", "Digoxine", "Éthanol", "Morphine")))
C(Carte("v70-013-32", "013-14", "signes", "Mort", "unique", 7,
    "Rigidité cadavérique : par quelle région commence-t-elle ?",
    ["Mâchoire et nuque"],
    ["Extension descendante", "Loi de Nysten"],
    "Anatomie",
    "Complète en 8 à 12 heures.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+Mâchoire et nuque", "Pieds", "Cuisses", "Abdomen")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-013-33", "013-05", "signes", "Lésions traumatiques", "unique", 7,
    "Plaie par arme à feu : comment reconnaître l’orifice d’entrée ?",
    ["Collerette érosive"],
    ["Souvent rond, plus petit", "Dépôts de tir"],
    "Sémiologie",
    "Sortie : bords éversés.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+Collerette érosive", "Bords éversés", "Taille toujours plus grande", "Absence de sang")))
C(Carte("v70-013-34", "013-06", "sante-publique", "Violences faites aux femmes", "unique", 7,
    "Violences conjugales : quelle part des victimes porte plainte ?",
    ["Environ 1 sur 6"],
    ["Honte, peur, emprise", "D’où le repérage"],
    "Proportion",
    "Enquête Vécu et ressenti en matière de sécurité.",
    ("MIPROF · Lettre de l’Observatoire national des violences faites aux femmes", "https://arretonslesviolences.gouv.fr"), saisie=unique("+Environ 1 sur 6", "Presque toutes", "1 sur 200", "1 sur 1 000")))
C(Carte("v70-013-35", "013-09", "sante-publique", "Signalement", "unique", 7,
    "Signalement judiciaire : comment rapporter les paroles de l’enfant ?",
    ["Mot à mot, entre guillemets"],
    ["Constat objectif", "Destiné au procureur"],
    "Principe",
    "Pas de qualification juridique.",
    ("Code pénal · Articles 222-11 à 222-13, 222-19, 226-14", "https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070719"), saisie=unique("+Mot à mot, entre guillemets", "Avec une qualification pénale", "Résumées en une ligne", "Sans en faire mention")))
C(Carte("v70-013-36", "013-17", "sante-publique", "Autopsie", "unique", 7,
    "Autopsie judiciaire : qui peut s’y opposer ?",
    ["Personne"],
    ["Ordre du procureur", "Médecin légiste"],
    "Principe",
    "Médicale : opposition possible.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+Personne", "La famille", "Le médecin traitant", "Le maire")))
C(Carte("v71-013-01", "013-05", "signes", "Tir de près", "unique", 6,
    "Quel dépôt autour d’une plaie par balle prouve un tir proche ?",
    ["Tatouage de poudre"],
    ["Moins d’un mètre environ", "Ne part pas au lavage"],
    "Dépôt",
    "Conserver les vêtements dans un sac en papier.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+Tatouage de poudre", "Hématome", "Croûte", "Brûlure du troisième degré")))
C(Carte("v71-013-02", "013-05", "signes", "Où la balle entre", "unique", 6,
    "Quel signe entoure l’orifice d’entrée d’une balle ?",
    ["Collerette érosive"],
    ["Peau frottée", "Orifice rond et petit"],
    "Signe",
    "L’orifice de sortie est souvent plus grand et irrégulier.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+Collerette érosive", "Éversion des bords", "Pont tissulaire", "Phlyctène")))
C(Carte("v71-013-03", "013-05", "signes", "Bords nets", "unique", 4,
    "Quel instrument laisse une plaie nette sans pont de tissu ?",
    ["Instrument tranchant"],
    ["Coupure", "Plus longue que profonde"],
    "Instrument",
    "Une plaie contuse a des bords irréguliers et des ponts.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+Instrument tranchant", "Instrument contondant", "Morsure", "Corde")))
C(Carte("v71-013-04", "013-02", "sante-publique", "Causes de mort", "unique", 6,
    "Où le médecin inscrit-il la cause de la mort ?",
    ["Volet médical"],
    ["Cacheté ou électronique", "Sans le nom du défunt"],
    "Partie",
    "Le CépiDc code les causes de décès à partir de ce document.",
    ("Conseil national de l’Ordre des médecins · Certificats médicaux, article R4127-76 du CSP", "https://www.conseil-national.medecin.fr"), saisie=unique("+Volet médical", "Volet administratif", "Fiche familiale", "Acte notarié")))
C(Carte("v71-013-05", "013-02", "sante-publique", "Licence d’un mineur", "unique", 6,
    "Qu’est-ce qui remplace la visite pour inscrire un enfant au judo ou au tennis ?",
    ["Questionnaire de santé"],
    ["Une réponse positive mène au médecin", "Sports à contraintes exclus"],
    "Document",
    "Un certificat reste exigé si une réponse est positive.",
    ("Conseil national de l’Ordre des médecins · Certificats médicaux, article R4127-76 du CSP", "https://www.conseil-national.medecin.fr"), saisie=unique("+Questionnaire de santé", "Certificat d’aptitude", "Carnet de vaccination", "Ordonnance")))
C(Carte("v71-013-06", "013-08", "sante-publique", "Moment de la rupture", "unique", 3,
    "Victime de violences conjugales : quand le danger de mort est-il maximal ?",
    ["Séparation"],
    ["Menaces à prendre au sérieux", "Plan de sécurité"],
    "Moment",
    "Préparer le départ avec une association protège.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple, 2019", "https://www.has-sante.fr"), saisie=unique("+Séparation", "Installation du couple", "Départ en vacances", "Retraite")))
C(Carte("v71-013-07", "013-08", "sante-publique", "Témoin à la maison", "unique", 3,
    "Enfant qui assiste aux coups entre ses parents : quel est son statut ?",
    ["Victime"],
    ["Cris et peur", "Psychotrauma"],
    "Statut",
    "La loi le reconnaît, même sans coup porté sur lui.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple, 2019", "https://www.has-sante.fr"), saisie=unique("+Victime", "Simple témoin", "Plaignant", "Complice")))
C(Carte("v71-013-08", "013-08", "signes", "Conjoint collant", "unique", 3,
    "Quel comportement du conjoint alerte pendant une consultation ?",
    ["Refuse de la laisser seule"],
    ["Répond à sa place", "Annule les rendez-vous"],
    "Comportement",
    "Trouvez un prétexte pour la voir sans lui.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple, 2019", "https://www.has-sante.fr"), saisie=unique("+Refuse de la laisser seule", "Attend dans la voiture", "Pose beaucoup de questions", "Garde les enfants")))
C(Carte("v71-013-09", "013-08", "sante-publique", "Enceinte, plus exposée", "unique", 3,
    "Pendant quelle période les violences conjugales débutent-elles ou s’aggravent-elles souvent ?",
    ["Grossesse"],
    ["Entretien prénatal", "Question systématique"],
    "Période",
    "On pose la question à toutes, dès la première consultation.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple, 2019", "https://www.has-sante.fr"), saisie=unique("+Grossesse", "Ménopause", "Adolescence de l’enfant", "Retraite")))
C(Carte("v71-013-10", "013-14", "maladies", "Mort et cœur battant", "unique", 4,
    "Réanimation, cœur battant sous respirateur : comment affirmer le décès ?",
    ["Critères de mort encéphalique"],
    ["Deux EEG ou un angioscanner", "Épreuve d’hypercapnie"],
    "Preuve",
    "Deux médecins signent s’il y a prélèvement.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+Critères de mort encéphalique", "Glasgow à 5", "Avis du préfet", "Accord de la famille")))
C(Carte("v71-013-11", "013-14", "mecanismes", "Taches qui ne bougent plus", "unique", 6,
    "Lividités cadavériques : à partir de quand restent-elles fixes ?",
    ["Environ 12 heures"],
    ["Pression du doigt sans effet", "Position initiale"],
    "Délai",
    "Des taches mal placées trahissent un déplacement du corps.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+Environ 12 heures", "Environ 1 heure", "Environ 3 heures", "Environ 72 heures")))
C(Carte("v71-013-12", "013-14", "mecanismes", "Première tache verte", "unique", 6,
    "Où regarder pour voir débuter la putréfaction ?",
    ["Fosse iliaque droite"],
    ["Vers 48 heures", "Cæcum proche de la paroi"],
    "Région",
    "La chaleur accélère beaucoup ce phénomène.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+Fosse iliaque droite", "Hypochondre gauche", "Paume des mains", "Creux axillaire")))
C(Carte("v71-013-13", "013-14", "mecanismes", "Raideur descendante", "unique", 6,
    "Rigidité cadavérique : quels muscles durcissent les premiers ?",
    ["Mâchoire et nuque"],
    ["Vers deux à quatre heures", "Complète vers douze heures"],
    "Région",
    "Elle disparaît quand la putréfaction s’installe.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+Mâchoire et nuque", "Mollets et pieds", "Mains et poignets", "Dos et fesses")))
C(Carte("v71-013-14", "013-14", "mecanismes", "Peau rose vif", "unique", 3,
    "Lividités rouge clair chez un couple mort dans son lit : quel gaz ?",
    ["Monoxyde de carbone"],
    ["Chauffage défectueux", "Mesurer dans l’air de la pièce"],
    "Gaz",
    "Le secouriste s’expose au même danger.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+Monoxyde de carbone", "Méthane", "Dioxyde de carbone", "Hélium")))
C(Carte("v71-013-15", "013-06", "sante-publique", "Un chiffre à retenir", "unique", 1,
    "Féminicides conjugaux en France : quel rythme moyen sur l’année ?",
    ["≈ 1 tous les 3 jours"],
    ["Environ 100 à 120 par an", "Séparation à risque"],
    "Rythme",
    "La période de séparation est la plus dangereuse.",
    ("MIPROF · Lettre de l’Observatoire national des violences faites aux femmes", "https://arretonslesviolences.gouv.fr"), saisie=unique("+≈ 1 tous les 3 jours", "≈ 1 par heure", "≈ 1 par mois", "≈ 1 par an")))
C(Carte("v71-013-16", "013-06", "sante-publique", "Un tiers de l’humanité féminine", "unique", 1,
    "OMS : quelle proportion de femmes sera agressée au cours de sa vie ?",
    ["Une sur trois"],
    ["Partenaire le plus souvent", "Tous pays confondus"],
    "Proportion",
    "L’auteur est le plus souvent le partenaire.",
    ("MIPROF · Lettre de l’Observatoire national des violences faites aux femmes", "https://arretonslesviolences.gouv.fr"), saisie=unique("+Une sur trois", "Une sur cent", "Une sur cinquante", "Une sur vingt")))
C(Carte("v71-013-17", "013-06", "sante-publique", "Le silence des commissariats", "unique", 2,
    "Femmes frappées par leur compagnon : combien saisissent la police ou la gendarmerie ?",
    ["Environ 1 sur 6"],
    ["Peur et emprise", "Sous-déclaration"],
    "Proportion",
    "La peur et l’emprise expliquent ce chiffre.",
    ("MIPROF · Lettre de l’Observatoire national des violences faites aux femmes", "https://arretonslesviolences.gouv.fr"), saisie=unique("+Environ 1 sur 6", "Environ 9 sur 10", "Environ 2 sur 3", "Environ 1 sur 2")))
C(Carte("v71-013-18", "013-08", "seuils", "Contravention ou délit", "unique", 2,
    "Au-delà de quelle ITT des coups volontaires ne sont-ils plus une contravention ?",
    ["8 jours"],
    ["Hors circonstance aggravante", "Tribunal correctionnel"],
    "Durée",
    "Entre conjoints, c’est un délit même sans ITT.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple, 2019", "https://www.has-sante.fr"), saisie=unique("+8 jours", "3 jours", "30 jours", "90 jours")))
C(Carte("v71-013-19", "013-08", "complications", "Une arme à la maison", "unique", 1,
    "Violences conjugales : quel risque une arme au domicile multiplie-t-elle ?",
    ["Homicide"],
    ["Strangulation, menaces", "Signalement possible sans accord"],
    "Risque",
    "Menaces de mort et strangulation sont d’autres signaux graves.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple, 2019", "https://www.has-sante.fr"), saisie=unique("+Homicide", "Divorce", "Alcoolisme", "Surendettement")))
C(Carte("v71-013-20", "013-08", "complications", "Des coups sur le ventre", "unique", 2,
    "Coups sur le ventre d’une femme enceinte : quelle urgence obstétricale ?",
    ["Hématome rétroplacentaire"],
    ["Utérus de bois", "Métrorragies noires"],
    "Urgence",
    "Un utérus contracturé et des métrorragies noires l’évoquent.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple, 2019", "https://www.has-sante.fr"), saisie=unique("+Hématome rétroplacentaire", "Placenta prævia", "Môle hydatiforme", "Diabète gestationnel")))
C(Carte("v71-013-21", "013-14", "seuils", "Le thermomètre du légiste", "unique", 1,
    "Estimer l’heure d’un décès par la température : quelle baisse horaire compter ?",
    ["≈ 1 °C"],
    ["Mesure rectale", "Plateau initial"],
    "Perte",
    "Les vêtements, la corpulence et l’air ambiant modifient cette vitesse.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+≈ 1 °C", "≈ 5 °C", "≈ 0,1 °C", "≈ 10 °C")))
C(Carte("v71-013-22", "013-13", "sante-publique", "Avant d’inhumer", "unique", 1,
    "Mort suspecte signalée sur le certificat : quelle autorité délivre le permis d’inhumer ?",
    ["Procureur de la République"],
    ["Enquête et autopsie", "Corps à disposition de la justice"],
    "Autorité",
    "Le corps reste à la disposition de la justice.",
    ("Ministère de la Santé · Certificat de décès et décret du 2 décembre 1996 sur la mort encéphalique", "https://www.legifrance.gouv.fr"), saisie=unique("+Procureur de la République", "Maire de la commune", "Préfet du département", "Directeur de l’hôpital")))
C(Carte("v71-013-23", "013-07", "sante-publique", "Pas un arrêt de travail", "unique", 1,
    "ITT inscrite après des coups : que traduit ce nombre de jours ?",
    ["Gêne dans la vie courante"],
    ["Se laver, s’habiller, manger", "Seuil de huit jours"],
    "Sens",
    "Elle s’applique aussi à un enfant ou à un retraité.",
    ("MIPROF · Lettre de l’Observatoire national des violences faites aux femmes", "https://arretonslesviolences.gouv.fr"), saisie=unique("+Gêne dans la vie courante", "Durée de l’arrêt de travail", "Délai de cicatrisation", "Montant de l’indemnisation")))
C(Carte("v71-013-24", "013-07", "seuils", "Un an de répit", "unique", 2,
    "Juge aux affaires familiales et violences : combien de temps protège l’ordonnance ?",
    ["12 mois"],
    ["Prolongation possible", "Éviction du conjoint"],
    "Durée",
    "Elle peut être prolongée si un divorce est demandé.",
    ("MIPROF · Lettre de l’Observatoire national des violences faites aux femmes", "https://arretonslesviolences.gouv.fr"), saisie=unique("+12 mois", "3 jours", "5 ans", "4 semaines")))
C(Carte("v71-013-25", "013-07", "signes", "Seule contre tous", "unique", 1,
    "Violences conjugales : quel procédé coupe la victime de ses soutiens ?",
    ["Isolement"],
    ["Téléphone surveillé", "Visites refusées"],
    "Procédé",
    "Il rend la demande d’aide plus difficile.",
    ("MIPROF · Lettre de l’Observatoire national des violences faites aux femmes", "https://arretonslesviolences.gouv.fr"), saisie=unique("+Isolement", "Dénigrement", "Contrôle financier", "Lune de miel")))
C(Carte("v71-013-26", "013-10", "sante-publique", "À qui écrire", "unique", 1,
    "Fractures d’âges différents chez un nourrisson : à qui transmettre le signalement ?",
    ["Procureur de la République"],
    ["Parquet", "CRIP pour une information préoccupante"],
    "Destinataire",
    "La CRIP reçoit les informations préoccupantes.",
    ("Code pénal · Articles 222-11 à 222-13, 222-19, 226-14", "https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070719"), saisie=unique("+Procureur de la République", "Conseil de l’Ordre", "Commissaire aux comptes", "Assurance maladie")))
C(Carte("v71-013-27", "013-10", "sante-publique", "Trop faible pour consentir", "unique", 1,
    "Aîné dément battu par son aidant : quelle autorisation faut-il avant d’écrire au parquet ?",
    ["Aucun accord"],
    ["Vulnérabilité", "Comme pour un mineur"],
    "Accord",
    "La règle est la même que pour un mineur.",
    ("Code pénal · Articles 222-11 à 222-13, 222-19, 226-14", "https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070719"), saisie=unique("+Aucun accord", "L’accord du tuteur", "L’accord de l’aidant", "L’accord de deux proches")))
C(Carte("v71-013-28", "013-10", "sante-publique", "Lever le secret", "unique", 2,
    "Femme sous emprise, menacée de mort, refuse de porter plainte : signaler quand même ?",
    ["Oui, depuis 2020"],
    ["Loi du 30 juillet", "Information de la victime"],
    "Réponse",
    "La victime doit être informée du signalement.",
    ("Code pénal · Articles 222-11 à 222-13, 222-19, 226-14", "https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070719"), saisie=unique("+Oui, depuis 2020", "Non, son refus l’interdit", "Non, sauf enfant présent", "Non, hors réquisition")))
C(Carte("v71-013-29", "013-10", "sante-publique", "Un article à connaître", "unique", 3,
    "Quel texte du Code pénal autorise le médecin à lever le secret pour des sévices ?",
    ["Article 226-14"],
    ["Dérogations permises", "Pas de sanction si bonne foi"],
    "Texte",
    "L’article 226-13 punit au contraire la violation du secret.",
    ("Code pénal · Articles 222-11 à 222-13, 222-19, 226-14", "https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070719"), saisie=unique("+Article 226-14", "Article 226-13", "Article 40", "Article L1111-4")))
C(Carte("v71-013-30", "013-10", "sante-publique", "Un fusil à la maison", "unique", 2,
    "Chasseur menaçant de tuer sa voisine : à quelle autorité peut-on dévoiler ce risque ?",
    ["Le préfet"],
    ["Dérogation prévue au Code pénal", "Dessaisissement possible"],
    "Autorité",
    "Il peut ordonner le dessaisissement.",
    ("Code pénal · Articles 222-11 à 222-13, 222-19, 226-14", "https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070719"), saisie=unique("+Le préfet", "Le maire", "Le président de la chasse", "Le notaire")))
C(Carte("v71-013-31", "013-04", "mecanismes", "Un sillon qui ne remonte pas", "unique", 2,
    "Marque circulaire basse et régulière autour du cou d’une victime : quel geste l’a produite ?",
    ["Strangulation au lien"],
    ["Continu, sous le larynx", "Pendaison : oblique et interrompu"],
    "Mécanisme",
    "Dans la pendaison, le sillon est oblique et interrompu.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+Strangulation au lien", "Pendaison typique", "Suffocation par sac", "Noyade")))
C(Carte("v71-013-32", "013-17", "methodologie", "Un registre à interroger", "unique", 2,
    "Autopsie scientifique ou diagnostique : où vérifier l’absence d’opposition du défunt ?",
    ["Registre national des refus"],
    ["Agence de la biomédecine", "Inscription dès treize ans"],
    "Lieu",
    "On interroge aussi les proches.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+Registre national des refus", "Registre des mains courantes", "Registre des cancers", "Registre du commerce")))
C(Carte("v71-013-33", "013-17", "methodologie", "Le procureur a tranché", "unique", 2,
    "Mort suspecte, autopsie ordonnée par la justice : qui a le droit de refuser ?",
    ["Personne"],
    ["Procureur ou juge d’instruction", "Religion du défunt respectée si possible"],
    "Réponse",
    "La décision s’impose à la famille.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+Personne", "Le conjoint", "Les enfants majeurs", "Le médecin traitant")))
C(Carte("v71-013-34", "013-12", "seuils", "Attendre avant le second", "unique", 3,
    "Deux tracés électriques exigés avant un prélèvement d’organes : combien de temps entre eux ?",
    ["4 heures"],
    ["Amplification maximale", "Trente minutes d’enregistrement"],
    "Intervalle",
    "L’angioscanner cérébral évite cette attente.",
    ("Ministère de la Santé · Certificat de décès et décret du 2 décembre 1996 sur la mort encéphalique", "https://www.legifrance.gouv.fr"), saisie=unique("+4 heures", "10 minutes", "24 heures", "48 heures")))
C(Carte("v71-013-35", "013-16", "sante-publique", "La partie sans nom", "unique", 1,
    "Causes du décès sur le certificat : dans quelle partie confidentielle sont-elles notées ?",
    ["Volet médical"],
    ["Anonyme", "Statistiques"],
    "Partie",
    "Seul le médecin de l’ARS et l’Inserm y ont accès.",
    ("Ministère de la Santé · Certificat de décès et décret du 2 décembre 1996 sur la mort encéphalique", "https://www.legifrance.gouv.fr"), saisie=unique("+Volet médical", "Volet administratif", "Volet funéraire", "Volet fiscal")))
C(Carte("v71-013-36", "013-16", "sante-publique", "Un nouveau signataire", "unique", 2,
    "Décès à domicile, médecin indisponible : quel professionnel formé peut le certifier ?",
    ["Infirmier"],
    ["Diplômé depuis trois ans", "Volontaire"],
    "Professionnel",
    "Les morts violentes restent hors de sa compétence.",
    ("Ministère de la Santé · Certificat de décès et décret du 2 décembre 1996 sur la mort encéphalique", "https://www.legifrance.gouv.fr"), saisie=unique("+Infirmier", "Aide-soignant", "Pharmacien", "Ambulancier")))
C(Carte("v71-013-37", "013-16", "prises-en-charge", "Un risque d’explosion", "unique", 2,
    "Défunt porteur d’un appareil à pile, crémation prévue : que faut-il ôter ?",
    ["Stimulateur cardiaque"],
    ["Risque d’explosion", "Attestation du retrait"],
    "Dispositif",
    "Un défibrillateur implanté suit la même règle.",
    ("Ministère de la Santé · Certificat de décès et décret du 2 décembre 1996 sur la mort encéphalique", "https://www.legifrance.gouv.fr"), saisie=unique("+Stimulateur cardiaque", "Prothèse de hanche", "Stent coronaire", "Lunettes")))
C(Carte("v71-013-38", "013-16", "sante-publique", "Compter les causes", "unique", 2,
    "Quel centre de l’Inserm établit les statistiques françaises de mortalité ?",
    ["CépiDc"],
    ["Codage CIM", "Certificat électronique"],
    "Organisme",
    "Ses données alertent sur une canicule ou une épidémie.",
    ("Ministère de la Santé · Certificat de décès et décret du 2 décembre 1996 sur la mort encéphalique", "https://www.legifrance.gouv.fr"), saisie=unique("+CépiDc", "ATIH", "CNIL", "ABM")))
C(Carte("v71-013-39", "013-11", "complications", "Il a tout entendu", "unique", 2,
    "Enfant témoin de coups entre ses parents : que craindre pour lui ?",
    ["Troubles du développement"],
    ["Victime à part entière", "Stress chronique"],
    "Conséquence",
    "Le certificat de la mère peut mentionner sa présence.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple, 2019", "https://www.has-sante.fr"), saisie=unique("+Troubles du développement", "Retard de croissance osseuse seul", "Myopie précoce", "Allergies multiples")))
C(Carte("v71-013-40", "013-11", "sante-publique", "Des blessures invisibles", "unique", 2,
    "Victime sans ecchymose, insomniaque et terrorisée : quelle évaluation chiffrer ?",
    ["ITT psychologique"],
    ["Unité médico-judiciaire", "Cauchemars, hypervigilance"],
    "Évaluation",
    "Elle peut être réévaluée quelques semaines plus tard.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple, 2019", "https://www.has-sante.fr"), saisie=unique("+ITT psychologique", "ITT dentaire", "Taux d’incapacité permanente", "Score de Glasgow")))
C(Carte("v71-013-41", "013-12", "imagerie", "Prouver l’arrêt du cerveau", "unique", 2,
    "Coma dépassé, aucune ventilation spontanée : quel examen électrique confirme la mort ?",
    ["Deux EEG nuls et aréactifs"],
    ["Trente minutes chacun", "Angioscanner en alternative"],
    "Examen",
    "Hypothermie et sédatifs doivent être écartés avant.",
    ("Ministère de la Santé · Certificat de décès et décret du 2 décembre 1996 sur la mort encéphalique", "https://www.legifrance.gouv.fr"), saisie=unique("+Deux EEG nuls et aréactifs", "Un ECG plat de dix secondes", "Un EMG des quatre membres", "Des potentiels évoqués visuels")))
C(Carte("v71-013-42", "013-15", "signes", "La peau devient violette, pour de bon", "unique", 3,
    "Lividités qui ne pâlissent plus à la pression : depuis combien de temps le décès ?",
    ["≈ 12 heures"],
    ["Vitropression négative", "Zones déclives"],
    "Délai",
    "Déplacer le corps avant ce délai change leur siège.",
    ("Collège des enseignants de médecine légale · Référentiel, item 13", "https://www.sfmlegale.fr"), saisie=unique("+≈ 12 heures", "≈ 1 heure", "≈ 3 jours", "≈ 10 minutes")))
C(Carte("v71-013-43", "013-01", "sante-publique", "Rester à sa place", "unique", 1,
    "Conditionnel et guillemets, lésions décrites : peut-on désigner l’auteur ?",
    ["Non, citer ses propos"],
    ["Conditionnel et guillemets", "Lésions décrites"],
    "Réponse",
    "Nommer un auteur expose à une sanction ordinale.",
    ("Conseil national de l’Ordre des médecins · Certificats médicaux, article R4127-76 du CSP", "https://www.conseil-national.medecin.fr"), saisie=unique("+Non, citer ses propos", "Oui, si elle le jure", "Oui, si le mari avoue", "Oui, avec deux témoins")))
C(Carte("v71-013-44", "013-01", "sante-publique", "Un service qui coûte cher", "unique", 2,
    "Rédiger un faux arrêt pour rendre service : que risque le médecin ?",
    ["Sanction pénale et ordinale"],
    ["Un an de prison possible", "Radiation possible"],
    "Conséquence",
    "Le patient complice peut être poursuivi aussi.",
    ("Conseil national de l’Ordre des médecins · Certificats médicaux, article R4127-76 du CSP", "https://www.conseil-national.medecin.fr"), saisie=unique("+Sanction pénale et ordinale", "Simple rappel oral", "Baisse des honoraires", "Aucune conséquence")))
C(Carte("v71-013-45", "013-01", "sante-publique", "Un appel du patron", "unique", 1,
    "Patron qui téléphone pour connaître la maladie d’un employé : quelle réponse ?",
    ["Refus, secret médical"],
    ["Article 226-13", "Même pour son bien"],
    "Réponse",
    "Seul le patient reçoit un document le concernant.",
    ("Conseil national de l’Ordre des médecins · Certificats médicaux, article R4127-76 du CSP", "https://www.conseil-national.medecin.fr"), saisie=unique("+Refus, secret médical", "Diagnostic par courrier", "Durée et nom du traitement", "Copie du dossier")))
C(Carte("v71-013-46", "013-01", "sante-publique", "Le bon verbe", "unique", 2,
    "Rapporter une plainte non vérifiée dans un certificat : quel verbe employer ?",
    ["« Déclare »"],
    ["Dires du patient", "Neutralité"],
    "Verbe",
    "Les constatations cliniques viennent dans un autre paragraphe.",
    ("Conseil national de l’Ordre des médecins · Certificats médicaux, article R4127-76 du CSP", "https://www.conseil-national.medecin.fr"), saisie=unique("+« Déclare »", "« Prouve »", "« Confirme »", "« Atteste »")))
C(Carte("v71-013-47", "013-03", "sante-publique", "Un accident devenu délit", "unique", 3,
    "Passant blessé par une imprudence de chantier : quelle ITT mène au tribunal correctionnel ?",
    ["3 mois"],
    ["Plus de contravention", "Violence non intentionnelle"],
    "Durée",
    "Pour les violences volontaires, la limite est de huit jours.",
    ("Code pénal · Articles 222-11 à 222-13, 222-19, 226-14", "https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070719"), saisie=unique("+3 mois", "3 jours", "8 jours", "3 ans")))
C(Carte("v71-013-48", "013-09", "sante-publique", "Ses mots à lui", "unique", 1,
    "Enfant qui révèle des attouchements : comment noter son récit ?",
    ["Mot à mot, entre guillemets"],
    ["Questions ouvertes", "Sans interpréter"],
    "Méthode",
    "On évite de lui faire répéter son récit.",
    ("Code pénal · Articles 222-11 à 222-13, 222-19, 226-14", "https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070719"), saisie=unique("+Mot à mot, entre guillemets", "Résumé en termes médicaux", "Corrigé par un parent", "De mémoire, le lendemain")))
C(Carte("v71-013-49", "013-02", "maladies", "Le médecin peut dire non", "unique", 1,
    "Certificat non dû par le médecin : quel exemple scolaire ?",
    ["Absence d’une journée à la cantine"],
    ["Demande abusive", "Aucun texte"],
    "Exemple",
    "Un mot des parents suffit.",
    ("Conseil national de l’Ordre des médecins · Certificats médicaux, article R4127-76 du CSP", "https://www.conseil-national.medecin.fr"), saisie=unique("+Absence d’une journée à la cantine", "Vaccination obligatoire à l’entrée", "Projet d’accueil individualisé", "Aménagement d’un examen")))
C(Carte("v71-013-50", "013-02", "maladies", "Pour un adulte vulnérable", "unique", 2,
    "Certificats médicaux prévus par les textes : lequel précède une curatelle ?",
    ["Pour une mesure de protection juridique"],
    ["Médecin inscrit sur une liste", "Juge"],
    "Certificat",
    "Le certificat circonstancié est joint à la requête.",
    ("Conseil national de l’Ordre des médecins · Certificats médicaux, article R4127-76 du CSP", "https://www.conseil-national.medecin.fr"), saisie=unique("+Pour une mesure de protection juridique", "Pour une assurance de voyage", "Pour une adhésion au club", "Pour un congé d’été")))
C(Carte("v71-013-51", "013-08", "sante-publique", "La phrase qui ouvre", "unique", 7,
    "Grossesse : quelle question dépiste les violences du partenaire ?",
    ["Vous sentez-vous en sécurité ?"],
    ["Posée seul à seul", "Sans jugement"],
    "Question",
    "Posée de façon systématique, elle est bien acceptée.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple, 2019", "https://www.has-sante.fr"), saisie=unique("+Vous sentez-vous en sécurité ?", "Avez-vous provoqué la dispute ?", "Pourquoi restez-vous avec lui ?", "Votre couple va-t-il bien ?")))
C(Carte("v71-013-52", "013-02", "sante-publique", "Avant la fin de la semaine", "unique", 6,
    "Nouveau-né rentré de maternité à J3 : quel document un médecin doit-il remplir ?",
    ["Certificat de santé du 8e jour"],
    ["Envoyé à la PMI", "Carnet de santé"],
    "Document",
    "Deux autres suivent, aux 9e et 24e mois.",
    ("Conseil national de l’Ordre des médecins · Certificats médicaux, article R4127-76 du CSP", "https://www.conseil-national.medecin.fr"), saisie=unique("+Certificat de santé du 8e jour", "Certificat d’aptitude à la crèche", "Déclaration de naissance", "Attestation de droits")))
C(Carte("v71-013-53", "013-10", "sante-publique", "Il ne peut dire oui", "unique", 6,
    "Majeur vulnérable battu, incapable de se protéger : de qui faut-il l’accord pour signaler ?",
    ["Personne"],
    ["Article 226-14", "Bonne foi du médecin"],
    "Accord",
    "Chez un majeur capable de se protéger, l’accord reste en principe nécessaire.",
    ("Code pénal · Articles 222-11 à 222-13, 222-19, 226-14", "https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070719"), saisie=unique("+Personne", "Son tuteur", "Le procureur", "Son conjoint")))
C(Carte("v71-013-54", "013-13", "sante-publique", "Rien ne bouge sans le procureur", "unique", 2,
    "Case « obstacle médico-légal » cochée : que devient le corps ?",
    ["À disposition de la justice"],
    ["Opérations funéraires suspendues", "Autopsie possible"],
    "Devenir",
    "Le procureur autorise ensuite l’inhumation.",
    ("Ministère de la Santé · Certificat de décès et décret du 2 décembre 1996 sur la mort encéphalique", "https://www.legifrance.gouv.fr"), saisie=unique("+À disposition de la justice", "Remis à la famille le jour même", "Incinéré sous 24 heures", "Transféré au domicile")))
C(Carte("v71-013-55", "013-13", "sante-publique", "Pas de flamme avant l’enquête", "unique", 2,
    "Mort suspecte signalée au certificat : quelle opération funéraire irréversible est bloquée ?",
    ["Crémation"],
    ["Détruirait les preuves", "Autorisation du parquet"],
    "Opération",
    "Les soins de conservation sont eux aussi suspendus.",
    ("Ministère de la Santé · Certificat de décès et décret du 2 décembre 1996 sur la mort encéphalique", "https://www.legifrance.gouv.fr"), saisie=unique("+Crémation", "Publication d’un avis", "Choix du cercueil", "Transport vers la chambre mortuaire")))
