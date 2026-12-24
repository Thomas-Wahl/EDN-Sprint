"""Item 366 · Exposition accidentelle aux liquides biologiques."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

PILLY = ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com")
CNS = ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr")
INRS = ("INRS · Accidents d’exposition au sang, prévention", "https://www.inrs.fr")

LOT = Lot(items=[366], theme={366: "prevention"}, icone={366: "needle"}, etiquette={366: "Exposition au sang"})
C = LOT.cartes.append

C(Carte("aes-def", "366-01", "prises-en-charge", "Définition de l’AES", "multi", 1,
    "Situations constituant un accident d’exposition au sang ?",
    ["Piqûre, coupure, projection sur muqueuse ou peau lésée"],
    ["Liquide biologique contenant du sang", "Exposition sexuelle"],
    "Définition",
    "Accident d’exposition au sang : contact avec du sang ou un liquide biologique contenant du sang par effraction cutanée (piqûre, coupure) ou par projection sur une muqueuse (œil, bouche) ou une peau lésée. Les expositions sexuelles non protégées relèvent de la même démarche (exposition aux liquides biologiques).",
    PILLY, saisie=multiple("+Piqûre avec une aiguille souillée", "+Coupure par un bistouri souillé", "+Projection de sang dans l’œil", "+Contact sur une plaie cutanée", "Contact de sang sur une peau saine", "Contact avec des urines non sanglantes")))
C(Carte("aes-agents", "366-02", "germes", "Agents transmissibles", "match", 1,
    "Associe chaque virus à son risque de transmission après piqûre.",
    ["VHB : jusqu’à 30 % ; VHC : environ 1 % ; VIH : environ 0,3 %"],
    ["Source positive", "Non vacciné"],
    "Risque",
    "Les trois virus principaux sont le VHB, le VHC et le VIH. Risque après exposition percutanée à une source infectée : VHB jusqu’à 30 % chez un sujet non immunisé (source AgHBe positive), VHC environ 1 % (0,5 à 3 %), VIH environ 0,3 % (0,03 % après projection muqueuse).",
    PILLY, saisie=appariement(("VHB, sujet non immunisé", "Jusqu’à 30 %"), ("VHC", "Environ 1 %"), ("VIH", "Environ 0,3 %"))))
C(Carte("aes-facteurs", "366-03", "etiologies", "Facteurs de risque de transmission", "multi", 1,
    "Facteurs augmentant le risque de transmission après un AES ?",
    ["Blessure profonde, aiguille creuse intravasculaire, sang visible, charge virale élevée, pas de gants"],
    ["Source", "Gravité de l’exposition"],
    "Risque",
    "Facteurs liés à l’exposition : blessure profonde, aiguille creuse de gros calibre, aiguille ayant servi à un geste intraveineux ou intra-artériel, sang visible sur le matériel, absence de gants, délai court entre le geste et l’accident. Facteurs liés à la source : charge virale élevée (VIH non traité, VHC virémique, AgHBe positif). Facteur lié à la victime : absence d’immunité contre le VHB.",
    PILLY, saisie=multiple("+Blessure profonde", "+Aiguille creuse ayant servi en intraveineux", "+Charge virale élevée de la source", "+Absence de gants", "Aiguille pleine de suture", "Source sous traitement avec charge virale indétectable")))
C(Carte("aes-soins", "366-04", "prises-en-charge", "Soins immédiats après piqûre", "order", 1,
    "Classe les soins immédiats après une piqûre accidentelle.",
    ["Ne pas faire saigner, laver eau et savon, rincer, antiseptique 5 minutes, appeler le référent"],
    ["Dakin", "Moins de 4 heures"],
    "Soins",
    "Après piqûre ou coupure : ne pas faire saigner, laver immédiatement à l’eau et au savon, rincer, puis antisepsie par contact d’au moins 5 minutes (Dakin, eau de Javel diluée à 2,6 % de chlore actif au 1/5e, ou à défaut alcool à 70°), puis contacter le médecin référent ou les urgences dans l’heure pour évaluer le risque. Déclaration en accident du travail dans les 24 heures.",
    PILLY, saisie=ordre("Nettoyer à l’eau et au savon", "Rincer", "Antiseptique pendant 5 minutes", "Contacter le médecin référent", "Déclarer l’accident du travail")))
C(Carte("aes-projection", "366-04", "prises-en-charge", "Projection oculaire", "single", 1,
    "Projection de sang dans l’œil : premier geste ?",
    ["Rinçage abondant pendant 5 minutes"],
    ["Sérum physiologique ou eau", "Puis évaluation"],
    "Œil",
    "Projection sur une muqueuse (œil, bouche) : rinçage abondant au sérum physiologique ou à l’eau pendant au moins 5 minutes, puis évaluation du risque par le médecin référent comme pour une piqûre.",
    PILLY, saisie=unique("+Rinçage abondant pendant 5 minutes", "Collyre antibiotique", "Frotter l’œil", "Attendre l’avis du médecin du travail")))
C(Carte("aes-pieges", "366-04", "prises-en-charge", "Gestes à éviter", "truefalse", 2,
    "Soins après un AES : vrai ou faux ?",
    ["Ne pas faire saigner ; antiseptique 5 minutes ; pas de délai pour consulter"],
    ["Traumatisme local", "Urgence"],
    "Pièges",
    "Il ne faut ni faire saigner ni presser la plaie (lésions tissulaires favorisant la pénétration), ni utiliser de solution hydroalcoolique comme antiseptique principal. Le temps de contact antiseptique est d’au moins 5 minutes. La consultation est urgente car un éventuel traitement post-exposition doit débuter au plus tôt.",
    PILLY, saisie=vrai_faux("F Il faut faire saigner la plaie | Il ne faut pas faire saigner la plaie", "V Le temps de contact antiseptique est d’au moins 5 minutes | Un contact antiseptique de 30 secondes suffit", "V La consultation est urgente | La consultation peut attendre une semaine", "F Le lavage est inutile si on utilise du Dakin | Le lavage précède l’antisepsie au Dakin")))
C(Carte("aes-source", "366-05", "biologie", "Sérologies de la personne source", "multi", 1,
    "Examens à prescrire chez la personne source d’un AES ?",
    ["VIH en urgence, VHC (Ac et ARN si besoin), AgHBs si la victime n’est pas immunisée"],
    ["Consentement", "Test rapide"],
    "Source",
    "Chez la personne source, avec son accord après information : sérologie VIH en urgence (test rapide ou ELISA combiné avec résultat rapide), sérologie VHC (et ARN du VHC si elle est positive ou si la source est à risque), AgHBs si la victime n’est pas immunisée contre le VHB. Si la source est connue infectée : charge virale et traitement en cours. Chez la victime : sérologies initiales VIH, VHC, anti-HBs.",
    CNS, saisie=multiple("+Sérologie VIH en urgence", "+Sérologie VHC", "+AgHBs si victime non immunisée", "+Charge virale si source connue infectée", "Sérologie de la toxoplasmose", "Sérologie de la rubéole")))
C(Carte("aes-ppe", "366-06", "medicaments", "Indications du traitement post-exposition VIH", "sort", 2,
    "Traitement post-exposition au VIH recommandé ou non ?",
    ["Recommandé : source VIH+ avec charge virale détectable, exposition significative ; non : source indétectable"],
    ["48 heures", "28 jours"],
    "PPE",
    "Le traitement post-exposition (trithérapie, 28 jours, débuté au mieux dans les 4 heures et au plus tard 48 heures) est recommandé après une exposition significative à une source infectée par le VIH avec charge virale détectable, ou de statut inconnu appartenant à un groupe à forte prévalence. Il n’est pas recommandé si la source a une charge virale durablement indétectable, ni après une exposition sur peau saine ou par une aiguille abandonnée sans contexte.",
    CNS, saisie=tri("Traitement recommandé", "Traitement non recommandé", a=["Piqûre profonde, source VIH avec charge virale détectable", "Rapport anal non protégé avec un partenaire de statut inconnu à forte prévalence"], b=["Source VIH avec charge virale indétectable", "Sang sur peau saine", "Délai de 4 jours après l’exposition"])))
C(Carte("aes-ppe-delai", "366-06", "medicaments", "Délai et durée du TPE", "match", 2,
    "Associe chaque paramètre du traitement post-exposition à sa valeur.",
    ["Idéal : 4 h ; maximum : 48 h ; durée : 28 jours"],
    ["Trithérapie", "Suivi sérologique"],
    "Délai",
    "Traitement post-exposition au VIH : début idéalement dans les 4 heures, au plus tard 48 heures ; durée 28 jours ; trithérapie antirétrovirale ; réévaluation à 48-96 heures par un référent ; suivi sérologique ensuite. Rapports protégés jusqu’à la sérologie finale.",
    CNS, saisie=appariement(("Délai idéal", "4 heures"), ("Délai maximal", "48 heures"), ("Durée du traitement", "28 jours"))))
C(Carte("aes-viol", "366-07", "prises-en-charge", "Prise en charge d’une victime de viol", "multi", 2,
    "Prise en charge infectieuse et médicale après un viol ?",
    ["TPE VIH, prévention VHB, IST, contraception d’urgence, constatations médicolégales, soutien"],
    ["Urgence", "Certificat"],
    "Viol",
    "Après un viol : accueil et soutien psychologique, examen et prélèvements médicolégaux, certificat, traitement post-exposition au VIH (souvent indiqué, source inconnue), sérovaccination contre le VHB si non immunisée, prévention ou dépistage des IST (gonocoque, chlamydia, syphilis), contraception d’urgence, test de grossesse, sérologies initiales et suivi, signalement si mineur.",
    PILLY, saisie=multiple("+Traitement post-exposition au VIH", "+Contraception d’urgence", "+Prévention de l’hépatite B", "+Constatations médicolégales", "Toilette complète avant l’examen", "Attendre la plainte pour soigner")))
C(Carte("aes-vhb", "366-08", "medicaments", "Prévention de l’hépatite B après AES", "sort", 2,
    "Victime d’AES : sérovaccination VHB nécessaire ou non ?",
    ["Nécessaire si victime non immunisée et source AgHBs+ ou inconnue"],
    ["Anti-HBs ≥ 10 UI/L", "Immunoglobulines"],
    "VHB",
    "Si la victime est vaccinée et répondeuse (anti-HBs supérieurs ou égaux à 10 UI/L au moins une fois), aucune mesure. Si elle n’est pas immunisée (non vaccinée ou non répondeuse) et que la source est AgHBs positive ou de statut inconnu : immunoglobulines anti-HBs (dans les 72 heures) et vaccination (première dose) au même moment, en deux sites différents.",
    CNS, saisie=tri("Sérovaccination", "Aucune mesure", a=["Victime non vaccinée, source AgHBs positive", "Victime non répondeuse, source inconnue"], b=["Victime avec anti-HBs à 150 UI/L", "Victime vaccinée répondeuse, source AgHBs positive", "Source AgHBs négative"])))
C(Carte("aes-vhb-delai", "366-08", "medicaments", "Délai des immunoglobulines", "single", 3,
    "Délai pour injecter les immunoglobulines anti-HBs après un AES ?",
    ["Dans les 72 heures"],
    ["Avec la vaccination", "Victime non immunisée"],
    "Délai",
    "Les immunoglobulines spécifiques anti-HBs sont injectées le plus tôt possible, dans les 72 heures (jusqu’à 7 jours au maximum), en même temps que la première dose de vaccin dans un autre site, chez une victime non immunisée exposée à une source AgHBs positive ou inconnue.",
    CNS, saisie=unique("+Dans les 72 heures", "Dans les 30 jours", "Après la sérologie à 3 mois", "Si la victime devient AgHBs positive")))
C(Carte("aes-prevention", "366-09", "prises-en-charge", "Prévention des AES", "multi", 1,
    "Mesures de prévention des AES en milieu de soins ?",
    ["Précautions standard, gants, pas de recapuchonnage, collecteur, matériel sécurisé, vaccination VHB"],
    ["Formation", "Déclaration"],
    "Prévention",
    "Précautions standard : port de gants pour tout contact avec du sang, lunettes et masque si risque de projection, ne jamais recapuchonner les aiguilles, élimination immédiate dans un collecteur adapté placé à portée de main, matériel de sécurité, organisation du travail. Vaccination obligatoire contre l’hépatite B des soignants, formation, déclaration et analyse des accidents.",
    INRS, saisie=multiple("+Ne jamais recapuchonner les aiguilles", "+Collecteur à portée de main", "+Port de gants", "+Vaccination contre l’hépatite B", "Recapuchonnage à deux mains", "Désinfection des aiguilles pour réutilisation")))
C(Carte("aes-suivi", "366-09", "prises-en-charge", "Organisation après un AES", "truefalse", 2,
    "Suivi d’un AES chez un soignant : vrai ou faux ?",
    ["Déclaration en accident du travail, suivi sérologique, protection des rapports"],
    ["Médecine du travail", "Traçabilité"],
    "Suivi",
    "L’AES d’un soignant est déclaré en accident du travail (dans les 24 heures) pour garantir la prise en charge et l’indemnisation éventuelle d’une contamination. Un suivi clinique et sérologique est organisé avec la médecine du travail ; en attendant, rapports protégés et pas de don du sang. L’accident est analysé pour prévenir les récidives.",
    INRS, saisie=vrai_faux("V L’AES est déclaré en accident du travail | L’AES n’a pas à être déclaré", "V Un suivi sérologique est organisé | Un suivi sérologique est inutile", "F Un suivi n’est pas nécessaire si la source est inconnue | Un suivi est nécessaire même si la source est inconnue", "V Les rapports sont protégés pendant le suivi | Les rapports non protégés sont autorisés pendant le suivi")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "aes-def": "edn-366-01-v58",
    "aes-agents": "lot-366-02",
    "aes-facteurs": "lot-366-03",
    "aes-soins": "lot-366-04",
    "aes-source": "lot-366-05",
    "aes-ppe": "lot-366-06",
    "aes-viol": "lot-366-07",
    "aes-vhb": "lot-366-08",
    "aes-prevention": "lot-366-09"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("aes-v-source", "366-05", "biologie", "Examens chez la personne source", "single", 6,
    "AES, personne source de statut VIH inconnu et joignable. Conduite ?",
    ["Test VIH rapide de la source"],
    ["Accord", "Résultat en une heure", "Décision"],
    "Statut de la source",
    "Chez la personne source (avec son accord) : sérologie VIH en urgence (test rapide), sérologie VHC (± ARN si usager de drogues ou à risque), AgHBs si la victime n’est pas immunisée. Le statut de la source oriente la prophylaxie antirétrovirale, à débuter idéalement dans les 4 heures.",
    CNS, saisie=unique("+Test VIH rapide de la source", "Prophylaxie sans tester la source", "Attente du résultat à J15", "Sérologie de la victime à 3 mois")))
C(Carte("aes-v-def", "366-01", "maladies", "Définition d’un AES", "truefalse", 5,
    "Accident d’exposition aux liquides biologiques : vrai ou faux ?",
    ["Piqûre, coupure, projection muqueuse"],
    ["Aiguille", "Œil", "Peau"],
    "Définition",
    "EALB : contact avec du sang ou un liquide biologique potentiellement contaminant lors d’une effraction cutanée (piqûre, coupure), d’une projection sur muqueuse (œil, bouche) ou sur peau lésée, ou d’une morsure. Exposition sexuelle : prise en charge comparable.",
    PILLY, saisie=vrai_faux("V Une projection sur muqueuse est un AES | Une projection sur muqueuse n’est pas un AES",
                            "V Une morsure peut constituer une exposition | Une morsure ne relève pas des expositions",
                            "F Une projection sur peau saine est un AES | Une projection sur peau lésée est un AES")))
C(Carte("aes-v-vhb", "366-02", "germes", "Agents transmis lors d’un AES", "single", 6,
    "Après piqûre, virus au risque de transmission le plus élevé ?",
    ["Virus de l’hépatite B"],
    ["Charge virale", "Vaccin", "30 %"],
    "Non vacciné",
    "Risque de transmission après piqûre contaminante : VHB jusqu’à 30 % (si la victime n’est pas immunisée), VHC environ 0,5-1 %, VIH environ 0,3 %. La vaccination contre l’hépatite B des soignants est obligatoire.",
    PILLY, saisie=unique("+Virus de l’hépatite B", "VIH", "Virus de l’hépatite C", "Cytomégalovirus")))
C(Carte("aes-v-fdr", "366-03", "etiologies", "Risque de transmission après AES", "single", 6,
    "Facteur de risque majeur de transmission après un AES ?",
    ["Aiguille creuse intravasculaire"],
    ["Profondeur", "Sang visible", "Charge virale"],
    "Inoculum",
    "Facteurs augmentant le risque : blessure profonde, aiguille creuse ayant servi à un geste intravasculaire, sang visible sur le matériel, charge virale élevée de la source, absence de gants, délai avant lavage. Une aiguille pleine (suture) traversant des gants est moins à risque.",
    INRS, saisie=unique("+Aiguille creuse intravasculaire", "Aiguille pleine sous-cutanée de suture", "Port de gants", "Lavage immédiat")))
C(Carte("aes-w-src-ser", "366-05", "biologie", "Sérologies de la personne source", "single", 6,
    "Personne source d’un AES : test VIH à privilégier ?",
    ["Test rapide d’orientation diagnostique"],
    ["Délai court", "Consentement", "Résultat en minutes"],
    "Décision du TPE",
    "Personne source : avec son accord, sérologies VIH (test rapide si possible, pour décider vite du traitement post-exposition), VHC (± ARN), VHB (AgHBs). Si statut inconnu ou source non joignable : évaluation du risque au cas par cas.",
    CNS, saisie=unique("+Test rapide d’orientation diagnostique", "Western blot", "Charge virale VHC", "Sérologie VIH par ELISA à rendu différé de 48 h")))
C(Carte("aes-w-src-cons", "366-05", "methodologie", "Sérologies de la personne source", "single", 6,
    "Dépistage VIH de la personne source d’un AES : condition requise ?",
    ["Son consentement"],
    ["Éthique", "Information", "Accord"],
    "Respect du patient",
    "Le dépistage chez la personne source se fait avec son consentement éclairé (sauf impossibilité de l’exprimer, où il peut être réalisé dans son intérêt). Statut sérologique et charge virale connus (VIH contrôlé, indétectable) orientent la décision.",
    CNS, saisie=unique("+Son consentement", "Un ordre du médecin du travail", "Une réquisition judiciaire", "L’accord de la direction de l’établissement")))
C(Carte("aes-w-def", "366-01", "maladies", "Définition de l’AES", "single", 6,
    "Situation qui constitue un AES ?",
    ["Projection de sang sur une muqueuse"],
    ["Liquide biologique", "Œil", "Bouche"],
    "Contact avec du sang",
    "AES : tout contact avec du sang ou un liquide biologique contenant du sang, par effraction cutanée (piqûre, coupure) ou par projection sur muqueuse (œil, bouche) ou sur peau lésée. Les expositions sexuelles relèvent de la même prise en charge.",
    CNS, saisie=unique("+Projection de sang sur une muqueuse", "Contact de sang sur peau saine", "Contact d’urine non sanglante sur peau saine", "Contact de salive non sanglante sur une peau intacte")))
C(Carte("aes-w-agents", "366-02", "germes", "Agents transmissibles", "single", 6,
    "Après piqûre avec source virémique, risque de transmission du VHC ?",
    ["≈ 0,5 à 3 %"],
    ["Hépatite C", "Piqûre", "Pourcentage"],
    "Risque intermédiaire",
    "Risque après piqûre : VHB 6 à 30 % (non vacciné, source AgHBe+), VHC ≈ 0,5-3 %, VIH ≈ 0,3 %. La vaccination VHB des soignants rend ce risque négligeable.",
    PILLY, saisie=unique("+≈ 0,5 à 3 %", "≈ 30 %", "≈ 0,003 %", "≈ 60 % comme pour la grippe")))
C(Carte("aes-w-fdr", "366-03", "etiologies", "Facteurs de risque de transmission", "single", 6,
    "Matériel exposant au plus fort risque de transmission du VIH ?",
    ["Aiguille creuse intravasculaire"],
    ["Profondeur", "Calibre", "Sang visible"],
    "Inoculum",
    "Facteurs de risque : blessure profonde, aiguille creuse de gros calibre, geste intravasculaire, sang visible sur le matériel, source à charge virale élevée, absence de gants. Aiguille pleine (suture) : risque moindre.",
    CNS, saisie=unique("+Aiguille creuse intravasculaire", "Aiguille de suture", "Lame de bistouri", "Projection sur une peau intacte du bras")))
C(Carte("aes-w-hbv1", "366-08", "prises-en-charge", "Séro-vaccination VHB", "single", 6,
    "AES, victime vaccinée répondeuse (anti-HBs > 10 UI/L) : conduite vis-à-vis du VHB ?",
    ["Rien"],
    ["Immunisé", "Anticorps protecteurs", "Répondeur"],
    "Victime protégée",
    "Victime vaccinée avec anti-HBs ≥ 10 UI/L documenté : aucune mesure. Victime non vaccinée ou non répondeuse, source AgHBs+ ou inconnue : immunoglobulines anti-HBs (dans les 72 h) et vaccination.",
    CNS, saisie=unique("+Rien", "Immunoglobulines seules", "Rappel vaccinal", "Immunoglobulines anti-HBs et vaccination dans les 72 h")))
C(Carte("aes-w-hbv2", "366-08", "seuils", "Séro-vaccination VHB", "single", 6,
    "Taux d’anti-HBs définissant un soignant répondeur à la vaccination ?",
    ["> 10 UI/L"],
    ["Anticorps", "Protection", "Sérologie"],
    "Seuil de protection",
    "Un soignant est considéré immunisé contre le VHB s’il a un anti-HBs > 10 UI/L (une fois documenté, même s’il baisse ensuite) ; seuil > 100 UI/L dispensant de contrôle de l’AgHBs.",
    CNS, saisie=unique("+> 10 UI/L", "> 1 UI/L", "> 1 000 UI/L", "Présence d’anticorps anti-HBc isolés")))
C(Carte("aes-w-prev1", "366-09", "sante-publique", "Prévention des AES", "single", 6,
    "Geste à proscrire pour prévenir les piqûres ?",
    ["Recapuchonner les aiguilles"],
    ["Conteneur", "Après le soin", "Main"],
    "Erreur classique",
    "Prévention : précautions standard (gants, lunettes si risque de projection), ne pas recapuchonner, éliminer immédiatement les objets piquants dans un conteneur adapté à proximité, matériel sécurisé, vaccination VHB obligatoire des soignants, formation.",
    INRS, saisie=unique("+Recapuchonner les aiguilles", "Porter des gants", "Utiliser du matériel sécurisé", "Jeter l’aiguille dans un collecteur au lit du patient")))
C(Carte("aes-w-prev2", "366-09", "sante-publique", "Prévention des AES", "single", 6,
    "Vaccination obligatoire des soignants qui prévient la transmission par AES ?",
    ["Hépatite B"],
    ["Obligation légale", "Code de santé publique", "Professionnels"],
    "Seule protection vaccinale",
    "Vaccination VHB obligatoire pour les professionnels de santé exposés (article L.3111-4 du Code de la santé publique), avec contrôle de l’immunisation. Il n’existe pas de vaccin contre le VIH ou le VHC.",
    INRS, saisie=unique("+Hépatite B", "Hépatite C", "VIH", "Hépatite A pour les soignants de chirurgie")))
C(Carte("aes-w-soins", "366-04", "prises-en-charge", "Soins immédiats", "single", 6,
    "Piqûre : durée minimale de trempage dans l’antiseptique ?",
    ["5 minutes"],
    ["Dakin", "Après lavage", "Eau de Javel diluée"],
    "Antisepsie",
    "Après piqûre ou coupure : ne pas faire saigner, nettoyer à l’eau et au savon, rincer, puis tremper ou appliquer un antiseptique (Dakin, eau de Javel diluée, alcool à 70°) au moins 5 minutes. Projection muqueuse : rincer abondamment 5 minutes au sérum physiologique.",
    CNS, saisie=unique("+5 minutes", "30 secondes", "1 heure", "Une heure entière dans l’alcool à 90°")))
C(Carte("aes-w-viol", "366-07", "prises-en-charge", "Exposition sexuelle lors de violences", "single", 6,
    "Victime de viol vue à 24 h : contraception d’urgence possible ?",
    ["Lévonorgestrel ou ulipristal"],
    ["Grossesse", "Pilule du lendemain", "Délai"],
    "Prévention de la grossesse",
    "Après un viol : évaluation du TPE VIH (dans les 48 h), sérovaccination VHB, dépistage et traitement présomptif des IST, contraception d’urgence (lévonorgestrel jusqu’à 72 h, ulipristal jusqu’à 120 h, DIU au cuivre jusqu’à 5 jours), prélèvements médico-légaux, soutien psychologique.",
    CNS, saisie=unique("+Lévonorgestrel ou ulipristal", "Mifépristone", "Œstrogènes à forte dose", "Pas de contraception d’urgence après 12 heures")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("aes-z-hb1", "366-08", "prises-en-charge", "Modalités de la sérovaccination", "truefalse", 5,
    "Sérovaccination VHB après AES : vrai ou faux ?",
    ["Vrai"],
    ["Sites", "Délai", "Rappel"],
    "Modalités",
    "Les immunoglobulines spécifiques anti-HBs sont injectées le plus tôt possible (au plus tard 72 h), en même temps que la première dose de vaccin, en deux sites différents.",
    PILLY, saisie=vrai_faux("V Immunoglobulines et vaccin sont injectés en deux sites différents | Immunoglobulines et vaccin sont mélangés dans la même seringue",
                            "V Les immunoglobulines sont injectées le plus tôt possible | Les immunoglobulines sont injectées après un mois",
                            "V Une dose de vaccin est faite en même temps | Le vaccin est contre-indiqué après un AES")))
C(Carte("aes-z-hb2", "366-08", "seuils", "Répondeur", "single", 5,
    "Soignant vacciné dont l’anti-HBs a dépassé 10 UI/L une fois, puis a baissé : statut ?",
    ["Protégé"],
    ["Mémoire", "Immunité", "Une fois"],
    "Immunité",
    "Un soignant dont les anti-HBs ont été au moins une fois ≥ 10 UI/L est considéré comme répondeur et protégé, même s’il baisse ensuite ; un titre > 100 UI/L dispense du contrôle de l’AgHBs.",
    CNS, saisie=unique("+Protégé", "Non répondeur à revacciner", "Porteur chronique du VHB", "À traiter par immunoglobulines")))
C(Carte("aes-z-so1", "366-05", "biologie", "Sérologies de la source", "match", 5,
    "Personne source d’un AES : associez le virus au test à demander.",
    ["VIH : test rapide ou ELISA combiné", "VHC : anticorps, ARN si besoin", "VHB : AgHBs si victime non immune"],
    ["Rétrovirus", "Hépatite C", "Hépatite B"],
    "Source",
    "Chez la source (avec son accord après information, sauf impossibilité de l’exprimer) : sérologie VIH par test rapide ou ELISA combiné avec résultat rapide pour décider vite du traitement post-exposition (idéalement débuté dans les 4 heures) ; anticorps anti-VHC (ARN si besoin) ; AgHBs si la victime n’est pas immunisée.",
    PILLY, saisie=appariement(("VIH", "Test rapide ou ELISA combiné"), ("VHC", "Anticorps puis ARN si besoin"), ("VHB", "AgHBs si victime non immune"))))
C(Carte("aes-z-so2", "366-05", "prises-en-charge", "Délai du TPE", "single", 5,
    "AES à risque VIH : délai idéal pour débuter le traitement post-exposition ?",
    ["Dans les 4 heures"],
    ["Rapidité", "Source", "Antirétroviraux"],
    "Délai",
    "Le statut de la source oriente la prophylaxie antirétrovirale, à débuter idéalement dans les 4 heures (au plus tard 48 h) ; d’où l’intérêt d’un résultat rapide chez la source.",
    CNS, saisie=unique("+Dans les 4 heures", "Après 7 jours", "Après 1 mois", "Après le résultat de la victime à 3 mois")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("aes-j-ag1", "366-02", "seuils", "VIH : piqûre", "single", 4,
    "Piqûre avec source VIH virémique : risque de transmission ?",
    ["Environ 0,3 %"],
    ["Percutané", "Source", "Virémie"],
    "Risque",
    "Risque après exposition percutanée à une source infectée : VHB jusqu’à 30 % (sujet non immunisé), VHC environ 0,5 à 3 %, VIH environ 0,3 % (0,03 % après projection muqueuse) ; le risque dépend du type d’exposition et de la charge virale de la source.",
    PILLY, saisie=unique("+Environ 0,3 %", "Environ 30 %", "Environ 10 %", "Environ 50 % en cas de virémie")))
C(Carte("aes-j-ag2", "366-02", "methodologie", "VHB : protection", "single", 4,
    "Soignant piqué : protection la plus efficace contre le VHB ?",
    ["Vaccination avec anticorps"],
    ["Prévention", "Anti-HBs", "Obligation"],
    "Prévention",
    "La vaccination contre l’hépatite B (avec anti-HBs ≥ 10 UI/L) protège le soignant ; à défaut, immunoglobulines et vaccination après exposition.",
    CNS, saisie=unique("+Vaccination avec anticorps", "Trithérapie antirétrovirale", "Lavage à l’eau du robinet", "Antibiothérapie")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("aes-g-fdr1", "366-03", "seuils", "AES : risque VIH", "single", 6,
    "Piqûre percutanée avec sang d’un patient VIH non traité : risque moyen de transmission ?",
    ["0,3 %"],
    ["Percutané", "Charge virale"],
    "Ordre de grandeur",
    "Risque moyen après exposition percutanée : VIH ≈ 0,3 %, VHC ≈ 0,5-3 %, VHB jusqu’à 30 % si non vacciné ; facteurs majorants : blessure profonde, aiguille creuse intravasculaire, sang visible, charge virale élevée, absence de gants.",
    PILLY, saisie=unique("+0,3 %", "3 %", "30 %", "0,03 %")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("aes-f-prev1", "366-09", "methodologie", "AES : collecteur", "single", 5,
    "Prévention des piqûres : emplacement du collecteur à objets piquants ?",
    ["À portée de main"],
    ["Élimination", "Immédiat"],
    "Précautions standard",
    "Prévention des AES : précautions standard (gants, protection oculaire), ne pas recapuchonner, élimination immédiate dans un collecteur adapté placé à portée de main, matériel sécurisé, vaccination obligatoire contre l’hépatite B des soignants (article L.3111-4 du CSP).",
    INRS, saisie=unique("+À portée de main", "Dans la salle de soins", "Au poste infirmier", "Dans le couloir")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("aes-e-vhb1", "366-07", "medicaments", "Viol : VHB", "single", 5,
    "Victime de viol non immunisée contre l’hépatite B : prévention ?",
    ["Sérovaccination"],
    ["Immunoglobulines", "Vaccin", "72 heures"],
    "Prévention",
    "Après un viol : TPE VIH si indiqué, sérovaccination contre le VHB si non immunisée, dépistage et traitement présomptif des IST, contraception d’urgence, prélèvements médico-légaux et certificat.",
    PILLY, saisie=unique("+Sérovaccination", "Lamivudine", "Ténofovir", "Surveillance clinique")))
C(Carte("aes-e-ml1", "366-07", "prises-en-charge", "Viol : prélèvements", "single", 4,
    "Viol récent : prélèvements à réaliser en plus du bilan infectieux ?",
    ["Prélèvements médico-légaux"],
    ["ADN", "Plainte", "Unité"],
    "Prélèvements",
    "Les prélèvements médico-légaux (recherche d’ADN, toxiques) sont réalisés idéalement en unité médico-judiciaire, avec ou sans plainte.",
    PILLY, saisie=unique("+Prélèvements médico-légaux", "Biopsie cervicale", "Hémocultures", "Ponction lombaire")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("aes-b-def1", "366-01", "sante-publique", "Définition de l’AES", "single", 4,
    "AES : définition ?",
    ["Contact avec du sang"],
    ["Piqûre", "Muqueuse"],
    "Définition",
    "Accident d’exposition au sang ou aux liquides biologiques : contact avec du sang ou un liquide biologique contenant du sang par effraction cutanée (piqûre, coupure) ou projection sur une muqueuse ou une peau lésée. Les expositions sexuelles non protégées relèvent de la même démarche (prise en charge comparable : évaluation du risque, TPE).",
    CNS, saisie=unique("+Contact avec du sang", "Contact avec la sueur", "Contact avec de la salive", "Contact avec des larmes")))
C(Carte("aes-b-def2", "366-01", "sante-publique", "Exposition sexuelle", "single", 5,
    "Rapport sexuel non protégé à risque : démarche ?",
    ["Comme un AES"],
    ["TPE", "48 heures"],
    "Démarche",
    "Les expositions sexuelles non protégées relèvent de la même démarche que les AES : évaluation du risque, traitement post-exposition si indiqué dans les 48 heures (idéalement < 4 h), suivi sérologique.",
    CNS, saisie=unique("+Comme un AES", "Sérologie à 6 mois seulement", "Pas de prise en charge", "Antibiotique")))
C(Carte("aes-b-def3", "366-01", "sante-publique", "Mécanismes d’AES", "multiple", 4,
    "Situations constituant un AES ?",
    ["Piqûre par aiguille souillée", "Projection oculaire de sang", "Coupure par bistouri"],
    ["Effraction", "Muqueuse"],
    "Situations",
    "Effraction cutanée (piqûre, coupure) ou projection sur muqueuse (œil, bouche) ou peau lésée.",
    INRS, saisie=multiple("+Piqûre par aiguille souillée", "+Projection oculaire de sang", "+Coupure par bistouri", "Contact d’urine sur peau saine", "Poignée de main")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("aes-n-ppe1", "366-06", "prises-en-charge", "PPE VIH", "multiple", 5,
    "AES : modalités de la prophylaxie post-exposition VIH ?",
    ["Trithérapie", "Dans les 48 h", "Réévaluation par un référent"],
    ["Antirétroviral", "Délai"],
    "Modalités",
    "PPE : trithérapie antirétrovirale débutée au mieux dans les 4 h et au plus tard 48 h, pendant 28 jours, réévaluation à 48-96 heures par un référent, suivi sérologique ensuite ; non indiquée en cas de piqûre par une aiguille abandonnée sans contexte ou si la personne source a une charge virale indétectable.",
    PILLY, saisie=multiple("+Trithérapie", "+Dans les 48 h", "+Réévaluation par un référent", "Monothérapie de 7 jours", "Vaccination")))
C(Carte("aes-n-ppe2", "366-06", "prises-en-charge", "Aiguille abandonnée", "single", 5,
    "Piqûre par aiguille trouvée dans un parc : PPE VIH ?",
    ["Non indiquée"],
    ["Abandonnée", "Risque"],
    "Décision",
    "La PPE VIH n’est pas recommandée pour une piqûre par une aiguille abandonnée sans contexte (risque extrêmement faible) ; vaccination VHB à vérifier.",
    CNS, saisie=unique("+Non indiquée", "Trithérapie 28 jours", "Bithérapie 7 jours", "Immunoglobulines")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("aes-m-loc1", "366-04", "prises-en-charge", "AES : soins locaux", "order", 4,
    "Piqûre souillée : ordonner les soins immédiats",
    ["Ordonner"],
    ["Javel", "Urgences"],
    "Soins",
    "Ne pas faire saigner ; nettoyer à l’eau et au savon, rincer ; antisepsie au moins 5 min par Dakin ou eau de Javel diluée à 2,6 % de chlore actif au 1/5e, ou à défaut alcool à 70° (ni solution hydroalcoolique comme antiseptique principal) ; consulter les urgences dans l’heure pour évaluer le risque et un éventuel traitement post-exposition.",
    PILLY, saisie=ordre("Laver à l’eau et au savon", "Rincer", "Antisepsie au Dakin 5 min", "Consulter dans l’heure")))
C(Carte("aes-m-loc2", "366-04", "prises-en-charge", "AES : ce qu’il ne faut pas faire", "multiple", 5,
    "AES par piqûre : gestes à éviter ?",
    ["Faire saigner", "Solution hydroalcoolique comme antiseptique"],
    ["Pénétration", "Lésions tissulaires"],
    "Erreurs",
    "Ne pas faire saigner ni presser (lésions tissulaires favorisant la pénétration), ni utiliser de solution hydroalcoolique comme antiseptique principal ; Dakin ou Javel diluée, à défaut alcool à 70°.",
    PILLY, saisie=multiple("+Faire saigner", "+Solution hydroalcoolique comme antiseptique", "Laver au savon", "Dakin pendant 5 min", "Consulter dans l’heure")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("aes-p-ris1", "366-02", "germes", "Risque de transmission après AES", "match", 3,
    "Virus et risque après piqûre contaminante : appariez.",
    ["Appariement"],
    ["Soignant", "Sang"],
    "Risques",
    "Risque après exposition percutanée à une source infectée : VHB jusqu’à 30 % (source AgHBe positive, chez un non-vacciné), VHC ≈ 1-3 %, VIH ≈ 0,3 % (0,03 % après projection muqueuse). La vaccination VHB des soignants rend ce risque négligeable.",
    PILLY, saisie=appariement(("VHB, source AgHBe positive", "Jusqu’à 30 %"), ("VHC", "Environ 1 à 3 %"), ("VIH", "Environ 0,3 %"))))
C(Carte("aes-p-ris2", "366-02", "germes", "Virus des AES", "multiple", 3,
    "Accident d’exposition au sang : trois virus principaux ?",
    ["VHB", "VHC", "VIH"],
    ["Soignant", "Sang"],
    "Agents",
    "Les trois virus principaux sont le VHB, le VHC et le VIH ; le risque dépend du type d’exposition (percutanée > muqueuse) et de la charge virale de la source.",
    CNS, saisie=multiple("+VHB", "+VHC", "+VIH", "Virus de la rougeole", "Rotavirus")))

# --- couverture 2026-12 (vague 24) ---

# --- couverture 2026-12 (vague 25) ---
C(Carte("aes-q2-src1", "366-05", "sante-publique", "Sérologies de la personne source", "truefalse", 3,
    "Sérologies chez la personne source d’un AES : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sang", "Source"],
    "Source",
    "Sérologies VIH (ELISA combiné avec résultat rapide pour décider vite du traitement post-exposition), VHB, VHC chez la personne source, avec son accord après information, sauf impossibilité de l’exprimer où il peut être réalisé dans son intérêt. Le statut de la source (charge virale, traitement en cours) oriente la prophylaxie antirétrovirale.",
    PILLY, saisie=vrai_faux("V Accord de la source requis | Sérologie de la source sans information", "V Test VIH à résultat rapide | Test VIH rendu en 2 semaines", "V Statut de la source oriente la prophylaxie | Statut de la source sans effet sur la prophylaxie")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("aes-s2-vio1", "366-07", "prises-en-charge", "Exposition sexuelle après viol", "multiple", 3,
    "Après un viol : mesures à proposer ?",
    ["Prophylaxie VIH selon l’évaluation", "Contraception d’urgence", "Sérologies initiales", "Test de grossesse"],
    ["Violence", "Agression"],
    "Prise en charge",
    "Après un viol : accueil, examen et prélèvements médico-légaux idéalement en unité médico-judiciaire ; test de grossesse et contraception d’urgence ; sérologies initiales (VIH, VHB, VHC, syphilis) ; prophylaxie VIH selon l’évaluation (souvent si source inconnue), vaccination VHB, traitement présomptif des IST selon le cas ; suivi psychologique ; signalement si mineur.",
    CNS, saisie=multiple("+Prophylaxie VIH selon l’évaluation", "+Contraception d’urgence", "+Sérologies initiales", "+Test de grossesse", "Toilette vaginale avant l’examen", "Report de l’examen à 1 mois")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("aes-w2-tpe1", "366-01", "seuils", "Délai du traitement post-exposition", "unique", 2,
    "Exposition au VIH : délai maximal pour débuter le traitement ?",
    ["48 heures"],
    ["Accident", "Prophylaxie"],
    "Fenêtre",
    "Traitement post-exposition débuté le plus tôt possible, idéalement dans les 4 heures, au plus tard dans les 48 heures. Au-delà, il n’est plus indiqué.",
    PILLY, saisie=unique("+48 heures", "6 heures", "7 jours", "1 mois")))
C(Carte("aes-w2-def1", "366-01", "prises-en-charge", "Accident d’exposition au sang", "truefalse", 2,
    "AES, définition et premiers gestes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Accident", "Soignant"],
    "Premiers gestes",
    "AES : contact avec un liquide biologique contenant du sang par effraction cutanée (piqûre, coupure) ou projection sur muqueuse ou peau lésée. Ne pas faire saigner ; lavage à l’eau et au savon puis antiseptique (5 min). Les expositions sexuelles relèvent de la même démarche d’évaluation du risque.",
    PILLY, saisie=vrai_faux("V Projection sur muqueuse : AES | Projection sur peau saine : AES", "V Lavage puis antiseptique | Faire saigner la plaie", "V Exposition sexuelle : même démarche | Exposition sexuelle : démarche à part")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("aes-z2-fdr1", "366-03", "seuils", "Risque de transmission après AES", "match", 2,
    "Associer chaque virus à son risque après piqûre percutanée.",
    ["Appariement"],
    ["Piqûre", "Sang"],
    "Risque",
    "Risque moyen après exposition percutanée : VHB ≈ 30 % (en l’absence d’immunité contre le VHB), VHC ≈ 1 à 3 %, VIH ≈ 0,3 %. Facteurs augmentant le risque : blessure profonde, aiguille creuse intravasculaire ou intra-artérielle, sang visible, charge virale élevée, délai court entre le geste et l’accident.",
    PILLY, saisie=appariement(("VHB sans immunité", "Environ 30 %"), ("VHC", "Environ 2 %"), ("VIH non traité", "Environ 0,3 %"))))

# --- couverture 2026-12 (vague 34) ---
C(Carte("aes-b3-hbs1", "366-08", "seuils", "AES : anti-HBs > 100", "unique", 3,
    "AES chez un soignant vacciné : taux d’anti-HBs dispensant de contrôler l’AgHBs ?",
    ["> 100 UI/L"],
    ["VHB", "Soignant"],
    "Seuil",
    "AES et VHB : rien à faire si la victime est répondeuse (anti-HBs ≥ 10 UI/L au moins une fois, une fois documenté, même s’il baisse ensuite) ; seuil > 100 UI/L dispensant de contrôle de l’AgHBs ; sinon immunoglobulines anti-HBs et vaccination dans les 72 heures (jusqu’à 7 jours au maximum) si la source est AgHBs positive ou inconnue à risque.",
    CNS, saisie=unique("+> 100 UI/L", "> 10 UI/L", "> 1 000 UI/L", "> 50 UI/L")))
C(Carte("aes-b3-viol1", "366-07", "prises-en-charge", "Après un viol : contraception", "unique", 2,
    "Victime de viol vue à J4 : contraception d’urgence la plus efficace ?",
    ["DIU au cuivre"],
    ["Viol", "Contraception"],
    "Urgence",
    "Après un viol : TPE VIH selon l’évaluation (source inconnue), prévention VHB, dépistage et traitement présomptif des IST, contraception d’urgence (lévonorgestrel jusqu’à 72 h, ulipristal jusqu’à 5 jours, DIU au cuivre jusqu’à 5 jours, le plus efficace), prélèvements médico-légaux, suivi psychologique, signalement si mineur.",
    PILLY, saisie=unique("+DIU au cuivre", "Lévonorgestrel", "Œstroprogestatif", "Progestatif injectable")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("aes-d3-ppe1", "366-06", "prises-en-charge", "PPE VIH : modalités", "match", 2,
    "Paramètre de la prophylaxie post-exposition VIH et valeur : appariez.",
    ["Appariement"],
    ["Exposition", "VIH"],
    "Paramètres",
    "Prophylaxie post-exposition au VIH : décision par le référent ou les urgences selon le type d’exposition et le statut de la personne source (non indiquée si source VIH+ avec charge virale indétectable durablement, ou piqûre par une aiguille abandonnée) ; trithérapie débutée idéalement dans les 4 h, au plus tard 48 h, pendant 28 jours ; suivi sérologique (6 semaines, 3 mois).",
    PILLY, saisie=appariement(("Délai idéal de début", "4 heures"), ("Délai maximal", "48 heures"), ("Durée du traitement", "28 jours"))))

# --- couverture 2026-12 (vague 38) ---
C(Carte("aes-f3-prev1", "366-09", "sante-publique", "AES : prévention", "multiple", 2,
    "Prévention des accidents d’exposition au sang : mesures efficaces ?",
    ["Ne pas recapuchonner", "Collecteur à proximité", "Matériel sécurisé"],
    ["AES", "Prévention"],
    "Prévention",
    "Prévention des AES : précautions standard (gants, port de lunettes), ne pas recapuchonner les aiguilles, collecteur à proximité, matériel sécurisé, vaccination obligatoire contre l’hépatite B des soignants, déclaration en accident du travail ; formation.",
    INRS, saisie=multiple("+Ne pas recapuchonner", "+Collecteur à proximité", "+Matériel sécurisé", "Double gant pour tout examen clinique", "Recapuchonner à deux mains")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("aes-g3-vio1", "366-07", "prises-en-charge", "Après un viol : délai du TPE VIH", "unique", 2,
    "Exposition sexuelle à risque de VIH : délai maximal pour débuter le TPE ?",
    ["48 heures"],
    ["Viol", "VIH"],
    "Délai",
    "Exposition sexuelle (viol) : prise en charge en urgence : traitement post-exposition VIH le plus tôt possible (idéalement < 4 h, au plus tard 48 h), sérovaccination VHB si non immunisé, contraception d’urgence (lévonorgestrel < 72 h, ulipristal < 5 jours, DIU au cuivre < 5 jours), dépistage et traitement des IST, prélèvements médico-légaux, soutien psychologique.",
    CNS, saisie=unique("+48 heures", "7 jours", "15 jours", "1 mois après l’exposition")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("aes-h3-fdr1", "366-03", "sante-publique", "AES : facteurs de risque", "multiple", 2,
    "AES : facteurs augmentant le risque de transmission ?",
    ["Sang visible sur le matériel", "Charge virale élevée de la source", "Aiguille creuse de prélèvement"],
    ["Soignant", "Virus"],
    "Risque",
    "Facteurs augmentant le risque de transmission : profondeur de la blessure, aiguille creuse, sang visible sur le matériel, geste intra-artériel ou intraveineux, délai court entre le geste et l’accident ; source : charge virale élevée, AgHBe positif.",
    PILLY, saisie=multiple("+Sang visible sur le matériel", "+Charge virale élevée de la source", "+Aiguille creuse de prélèvement", "Port de gants", "Aiguille pleine de suture")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("aes-m3-ris1", "366-02", "seuils", "AES : risques de transmission", "match", 2,
    "Associer chaque virus à son risque après piqûre contaminante",
    ["Appariement"],
    ["Piqûre", "Virus"],
    "Risque",
    "Les trois virus principaux sont le VHB, le VHC et le VIH ; risque de transmission après exposition percutanée à une source infectée : VHB ≈ 30 % (si non vacciné, source Ag HBe+), VHC ≈ 1-3 %, VIH ≈ 0,3 % ; VIH après projection muqueuse ≈ 0,03 % ; le risque dépend du type d’exposition et de la charge virale de la source ; la vaccination VHB des soignants (obligatoire) rend ce risque négligeable.",
    INRS, saisie=appariement(("VHB, soignant non vacciné", "≈ 30 %"), ("VHC", "≈ 1-3 %"), ("VIH, piqûre", "≈ 0,3 %"), ("VIH, projection muqueuse", "≈ 0,03 %"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("aes-n3-viol1", "366-07", "prises-en-charge", "Exposition sexuelle après viol", "multiple", 2,
    "Après un viol : mesures de prise en charge en urgence ?",
    ["Traitement post-exposition VIH", "Contraception d’urgence", "Certificat médical descriptif", "Suivi psychologique"],
    ["Agression", "Urgence"],
    "Viol",
    "Après un viol : prélèvements médico-légaux idéalement en unité médico-judiciaire, traitement post-exposition VIH le plus tôt possible (idéalement < 4 h, au plus tard 48 h), sérovaccination VHB si non immunisé, contraception d’urgence, prévention des IST bactériennes, bilan sérologique initial, certificat médical descriptif, suivi psychologique ; signalement si victime mineure.",
    PILLY, saisie=multiple("+Traitement post-exposition VIH", "+Contraception d’urgence", "+Certificat médical descriptif", "+Suivi psychologique", "Toilette vaginale avant prélèvements", "Douche de la victime avant examen")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("aes-o3-vir1", "366-02", "seuils", "AES : prévention selon le virus", "match", 2,
    "Associer chaque virus de l’AES à la mesure de prévention",
    ["Appariement"],
    ["Accident", "Virus"],
    "Prévention",
    "Les trois virus principaux sont le VHB, le VHC et le VIH ; le risque dépend du type d’exposition et de la charge virale de la source ; VIH : traitement post-exposition dans les 4 h (au plus tard 48 h) ; VHB : rien si soignant vacciné répondeur avec anti-HBs ≥ 10 UI/L, sinon sérovaccination (immunoglobulines + vaccin) ; VHC : pas de prophylaxie, surveillance et traitement précoce si séroconversion.",
    INRS, saisie=appariement(("VIH", "Traitement post-exposition"), ("VHB chez un non-vacciné", "Immunoglobulines et vaccin"), ("VHC", "Surveillance sérologique"), ("Soignant avec anti-HBs ≥ 10 UI/L", "Pas de mesure VHB"))))

# --- couverture 2026-12 (vague 51) ---
C(Carte("aes-s3-pre1", "366-09", "sante-publique", "Prévention des AES : mesures", "multiple", 2,
    "Prévention des AES : précautions standard efficaces ?",
    ["Gants si contact avec du sang", "Collecteur à portée de main", "Matériel sécurisé"],
    ["Soignant", "Exposition"],
    "Prévention",
    "Prévention des AES : précautions standard (gants si contact avec du sang, lunettes), matériel sécurisé, ne jamais recapuchonner, élimination immédiate dans un collecteur adapté placé à portée de main ; vaccination VHB obligatoire pour les professionnels de santé exposés (article L.3111-4 du Code de la santé publique).",
    PILLY, saisie=multiple("+Gants si contact avec du sang", "+Collecteur à portée de main", "+Matériel sécurisé", "Recapuchonnage des aiguilles", "Désinfection des aiguilles pour réutilisation")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("aes-t3-pea1", "366-01", "maladies", "AES : peau saine", "unique", 2,
    "Projection de sang sur une peau saine, intacte : accident d’exposition au sang ?",
    ["Non, pas d’effraction ni de lésion"],
    ["Peau", "Sang"],
    "Définition",
    "AES : contact avec un liquide biologique contenant du sang par effraction cutanée (piqûre, coupure) ou par projection sur une muqueuse ou une peau lésée ; une projection sur peau saine n’est pas un AES (lavage simple) ; traitement post-exposition débuté le plus tôt possible ; exposition sexuelle : prise en charge comparable.",
    INRS, saisie=unique("+Non, pas d’effraction ni de lésion", "Oui, à haut risque", "Oui, traitement post-exposition systématique", "Non, sauf si la source est VIH+")))
C(Carte("aes-t3-vhc1", "366-03", "seuils", "AES : risque VHC", "unique", 2,
    "Piqûre percutanée avec du sang VHC positif : risque moyen de transmission ?",
    ["Environ 1 à 2 %"],
    ["Piqûre", "Hépatite"],
    "Risque",
    "Risque moyen après exposition percutanée : VHB ≈ 30 % (sujet non vacciné, AgHBe+), VHC ≈ 1 à 2 %, VIH ≈ 0,3 % ; facteurs augmentant le risque de transmission : facteurs liés à l’exposition (aiguille creuse, profondeur, sang visible, délai court entre le geste et la piqûre) et au patient source (charge virale).",
    PILLY, saisie=unique("+Environ 1 à 2 %", "Environ 30 %", "Environ 90 %", "Nul en l’absence de sang visible")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-366-01", "366-04", "prises-en-charge", "Accident d’exposition au sang", "unique", 4,
    "Piqûre par une aiguille souillée : que ne faut-il pas faire ?",
    ["Presser la plaie"],
    ["Microlésions", "Dakin 5 minutes"],
    "Prise en charge",
    "Ne pas faire saigner : lavage au savon, rinçage, antiseptique ≥ 5 min.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+Presser la plaie", "Laver au savon", "Rincer", "Tremper dans l’antiseptique")))
C(Carte("v70-366-02", "366-04", "prises-en-charge", "Accident d’exposition au sang", "unique", 4,
    "Accident d’exposition au sang : quel antiseptique de référence ?",
    ["Dakin"],
    ["Dérivé chloré", "Cinq minutes"],
    "Prise en charge",
    "Dakin ou Bétadine dermique, au moins 5 minutes.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+Dakin", "Eau oxygénée", "Éosine", "Alcool à 95°")))
C(Carte("v70-366-03", "366-04", "sante-publique", "Accident d’exposition au sang", "unique", 5,
    "Risque de transmission après piqûre : quel virus est le plus transmissible ?",
    ["Hépatite B"],
    ["30 %", "Victime non immunisée"],
    "Microbiologie",
    "VHB 6-30 %, VHC 0,5-3 %, VIH 0,3 %.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+Hépatite B", "VIH", "Hépatite C", "CMV")))
C(Carte("v70-366-04", "366-05", "biologie", "Accident d’exposition au sang", "unique", 4,
    "Personne source d’un AES : quels trois virus tester ?",
    ["VIH, VHB, VHC"],
    ["Avec accord", "En urgence"],
    "Microbiologie",
    "Sérologies VIH (rapide), VHC et AgHBs si victime non immunisée.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+VIH, VHB, VHC", "CMV, EBV, HSV", "VHA, VHE, VHD", "Grippe, rougeole, zona")))
C(Carte("v70-366-05", "366-05", "biologie", "Accident d’exposition au sang", "unique", 5,
    "Source traitée pour le VIH et indétectable : traitement postexposition de la victime ?",
    ["Aucun médicament nécessaire"],
    ["Charge virale < 50 copies", "Suivi"],
    "Biologie",
    "Charge virale indétectable documentée : pas de TPE.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+Aucun médicament nécessaire", "Trithérapie pendant un an", "Bithérapie à vie", "Vaccin en urgence")))
C(Carte("v70-366-06", "366-08", "prises-en-charge", "AES et VHB", "unique", 4,
    "Soignant non vacciné piqué, patient AgHBs positif : que faire ?",
    ["Vaccin et immunoglobulines"],
    ["Deux sites", "Moins de 72 h"],
    "Prise en charge",
    "Sérovaccination : immunoglobulines + première dose.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+Vaccin et immunoglobulines", "Lamivudine pendant 1 mois", "Surveillance biologique seule", "Vaccin seul")))
C(Carte("v70-366-07", "366-09", "sante-publique", "AES", "unique", 4,
    "Accident d’exposition au sang : quel matériel transmet le plus ?",
    ["Aiguille creuse"],
    ["Contient du sang", "Profondeur de la plaie"],
    "Santé publique",
    "Risque accru : aiguille creuse, plaie profonde, intravasculaire, virémie.",
    ("INRS · Accidents d’exposition au sang, prévention", "https://www.inrs.fr"), saisie=unique("+Aiguille creuse", "Aiguille pleine à suture", "Lame de bistouri", "Pince à dissection")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-366-08", "366-04", "germes", "Accident d’exposition au sang", "unique", 7,
    "Sang séché : combien de temps survit le virus de l’hépatite B ?",
    ["7 jours"],
    ["Surfaces inertes", "Très résistant"],
    "Durée",
    "Le VIH, lui, perd vite son pouvoir infectant.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+7 jours", "1 heure", "1 minute", "6 mois")))
C(Carte("v70-366-09", "366-05", "biologie", "Accident d’exposition au sang", "unique", 6,
    "Patient source avec anticorps anti-VHC : quel examen ajouter ?",
    ["ARN viral"],
    ["Anticorps persistants après guérison", "Charge virale"],
    "Biologie",
    "Un ARN négatif écarte le risque de transmission.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+ARN viral", "IgM anti-VHC", "Génotype", "Biopsie hépatique")))
C(Carte("v70-366-10", "366-08", "prises-en-charge", "Accident d’exposition au sang", "unique", 7,
    "Soignant non répondeur au vaccin, source AgHBs positif : que donner ?",
    ["Immunoglobulines anti-HBs"],
    ["Avant 72 heures", "Deux injections à un mois"],
    "Vaccination",
    "Six doses sans réponse : seules les immunoglobulines protègent.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+Immunoglobulines anti-HBs", "Rien", "Entécavir", "Ténofovir à vie")))
C(Carte("v70-366-11", "366-08", "prises-en-charge", "Accident d’exposition au sang", "unique", 6,
    "Exposition à une hépatite C : quelle prophylaxie immédiate ?",
    ["Aucune"],
    ["ARN à 6 semaines", "Traitement si infection"],
    "Prise en charge",
    "Les antiviraux directs guérissent une infection récente.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+Aucune", "Sofosbuvir 3 jours", "Vaccin", "Ribavirine")))
C(Carte("v70-366-12", "366-09", "prises-en-charge", "Accident d’exposition au sang", "unique", 5,
    "Collecteur à aiguilles : jusqu’où le remplir ?",
    ["Trois quarts"],
    ["Limite tracée", "Fermeture définitive"],
    "Prise en charge",
    "Une aiguille qui dépasse blesse au dépôt suivant.",
    ("INRS · Accidents d’exposition au sang, prévention", "https://www.inrs.fr"), saisie=unique("+Trois quarts", "À ras bord", "Un quart", "Au-dessus du couvercle")))
C(Carte("v70-366-13", "366-09", "mecanismes", "Accident d’exposition au sang", "unique", 6,
    "Quel liquide, sans sang visible, ne transmet pas le VIH ?",
    ["Urine"],
    ["Risque nul", "Sueur, salive aussi"],
    "Mécanisme",
    "Selles, larmes et salive non sanglantes non plus.",
    ("INRS · Accidents d’exposition au sang, prévention", "https://www.inrs.fr"), saisie=unique("+Urine", "Sperme", "Liquide pleural", "Liquide cérébrospinal")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-366-14", "366-03", "etiologies", "Accident d’exposition au sang", "unique", 7,
    "AES : hors du sang, quelle sécrétion expose au VIH ?",
    ["LCR"],
    ["Secteur normalement stérile", "Liquide amniotique également"],
    "Étiologie",
    "Pas les vomissures ni la salive sans sang.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+LCR", "Salive", "Larmes", "Sueur")))
C(Carte("v70-366-15", "366-04", "prises-en-charge", "Accident d’exposition au sang", "unique", 6,
    "AES cutané : par quoi commencer avant l’antiseptique ?",
    ["Laver à l’eau et au savon"],
    ["Immédiatement", "Puis rinçage"],
    "Prise en charge",
    "Le Dakin ou la Bétadine viennent ensuite.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+Laver à l’eau et au savon", "Faire saigner", "Mettre un pansement sec", "Appliquer de la glace")))
C(Carte("v70-366-16", "366-05", "biologie", "Accident d’exposition au sang", "unique", 7,
    "Soignant exposé au VIH traité 28 jours : quand faire le dernier contrôle sérologique ?",
    ["3 mois après l’exposition"],
    ["Sérologie de 4e génération", "Préservatif pendant ce temps"],
    "Délai",
    "Si pas de traitement : dernier contrôle à 6 semaines.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+3 mois après l’exposition", "1 an", "À 5 jours", "À 2 ans")))
C(Carte("v70-366-17", "366-08", "biologie", "Accident d’exposition au sang", "unique", 7,
    "Vaccination VHB : quand doser les anti-HBs après la dernière dose ?",
    ["1 à 2 mois"],
    ["Soignant", "Contrôle de l’immunité"],
    "Délai",
    "Sous 10 UI/L, on peut refaire jusqu’à six doses.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+1 à 2 mois", "24 heures", "1 an", "5 ans")))
C(Carte("v70-366-18", "366-09", "sante-publique", "Accident d’exposition au sang", "unique", 6,
    "AES : quel service assure le suivi du soignant dans l’établissement ?",
    ["Santé au travail"],
    ["Sérologies de contrôle", "Registre"],
    "Acteur",
    "L’accident se déclare à l’employeur dans les 24 heures.",
    ("INRS · Accidents d’exposition au sang, prévention", "https://www.inrs.fr"), saisie=unique("+Santé au travail", "Direction générale", "Pharmacie", "Archives")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-366-19", "366-08", "medicaments", "AES", "unique", 7,
    "AES à l’hépatite B, soignant non vacciné : où injecter les immunoglobulines ?",
    ["Site différent du vaccin"],
    ["Intramusculaire", "Deux bras distincts"],
    "Traitement",
    "Sinon le vaccin est neutralisé.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+Site différent du vaccin", "Même seringue que le vaccin", "Dans la plaie", "Dans le même muscle")))
C(Carte("v70-366-20", "366-09", "sante-publique", "AES", "unique", 7,
    "Quel matériel sécurisé réduit le plus les piqûres lors des prélèvements ?",
    ["Aiguille à gaine activable"],
    ["Verrouillage à une main", "Marquage CE"],
    "Santé publique",
    "Formation indispensable.",
    ("INRS · Accidents d’exposition au sang, prévention", "https://www.inrs.fr"), saisie=unique("+Aiguille à gaine activable", "Aiguille plus longue", "Gants doublés de laine", "Seringue en verre")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-366-21", "366-04", "sante-publique", "AES", "unique", 7,
    "AES par projection muqueuse : quelle solution pour l’œil ?",
    ["Sérum physiologique"],
    ["À défaut l’eau", "Cinq minutes au moins"],
    "Santé publique",
    "Retirer les lentilles après.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+Sérum physiologique", "Chlorhexidine alcoolique", "Alcool", "Bétadine dermique")))
C(Carte("v70-366-22", "366-05", "biologie", "AES", "unique", 7,
    "AES : quelle sérologie faire chez la victime avant la 1re semaine ?",
    ["VIH, VHB, VHC initiales"],
    ["Point de départ médico-légal", "Anti-HBs quantitatifs"],
    "Biologie",
    "Contrôles à 6 semaines et 3 mois.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+VIH, VHB, VHC initiales", "Aucune avant 6 mois", "Hépatite A seule", "CMV et toxoplasmose")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-366-23", "366-06", "sante-publique", "Exposition au sang", "unique", 7,
    "Piqûre, patient source inconnu : quand contrôler la sérologie VIH ?",
    ["À 6 semaines"],
    ["Puis à 3 mois si traitement", "Sérologie de départ"],
    "Délai",
    "Test ELISA combiné.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+À 6 semaines", "À 24 heures", "À 3 jours", "À 10 ans")))
C(Carte("v70-366-24", "366-06", "sante-publique", "Exposition au sang", "unique", 7,
    "Piqûre avec aiguille creuse : quel virus se transmet le plus ?",
    ["VHB"],
    ["Non vacciné : jusqu’à 30 %", "VHC 3 %, VIH 0,3 %"],
    "Microbiologie",
    "Règle des trois.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+VHB", "VIH", "VHC", "CMV")))
C(Carte("v71-366-01", "366-02", "seuils", "Trente, trois, zéro virgule trois", "unique", 2,
    "Soignant non immunisé, aiguille creuse : quel virus se transmet le plus facilement ?",
    ["Virus de l’hépatite B"],
    ["Jusqu’à 30 %", "Vaccin"],
    "Virus",
    "Le risque atteint 30 % sans immunité.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+Virus de l’hépatite B", "Virus de l’hépatite C", "VIH", "Cytomégalovirus")))
C(Carte("v71-366-02", "366-02", "prises-en-charge", "Protégé avant l’accident", "unique", 1,
    "Avant tout stage infirmier : quelle protection contre l’hépatite B exiger ?",
    ["Vaccination avec anticorps"],
    ["Anti-HBs au-dessus de 10 UI/L", "Obligatoire"],
    "Protection",
    "Le taux d’anti-HBs est contrôlé une fois.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+Vaccination avec anticorps", "Port de deux paires de gants", "Immunoglobulines chaque année", "Antiviral préventif")))
C(Carte("v71-366-03", "366-09", "prises-en-charge", "Avant de prendre son poste", "unique", 2,
    "Étudiante infirmière avant son premier stage : quelle immunisation contrôle-t-on par un dosage d’anticorps ?",
    ["Hépatite B"],
    ["Anti-HBs", "Obligation légale"],
    "Vaccin",
    "Le vaccin protège à vie si les anti-HBs dépassent 100.",
    ("INRS · Accidents d’exposition au sang, prévention", "https://www.inrs.fr"), saisie=unique("+Hépatite B", "Hépatite C", "VIH", "Hépatite E")))
C(Carte("v71-366-04", "366-09", "etiologies", "Elle garde du sang en elle", "unique", 3,
    "Piqûre après une ponction veineuse : quel type d’aiguille est le plus dangereux ?",
    ["Aiguille creuse"],
    ["Volume de sang résiduel", "Veine ou artère"],
    "Matériel",
    "Elle contient du sang résiduel.",
    ("INRS · Accidents d’exposition au sang, prévention", "https://www.inrs.fr"), saisie=unique("+Aiguille creuse", "Aiguille pleine de suture", "Lancette de glycémie", "Lame de bistouri")))
C(Carte("v71-366-05", "366-09", "prises-en-charge", "La ligne à ne pas dépasser", "unique", 3,
    "Boîte jaune du chariot de soins : à quel niveau la fermer ?",
    ["Trois quarts"],
    ["Repère sur la paroi", "Fermeture définitive"],
    "Niveau",
    "Au-delà, on se pique en forçant.",
    ("INRS · Accidents d’exposition au sang, prévention", "https://www.inrs.fr"), saisie=unique("+Trois quarts", "À ras bord", "Au quart", "Après une semaine pleine")))
C(Carte("v71-366-06", "366-09", "prises-en-charge", "Le suivi après la piqûre", "unique", 3,
    "Sérologies de contrôle d’une aide-soignante piquée : quel service les organise ?",
    ["Santé au travail"],
    ["Déclaration dans les 24 à 48 heures", "Confidentialité"],
    "Service",
    "Il assure aussi la prévention collective.",
    ("INRS · Accidents d’exposition au sang, prévention", "https://www.inrs.fr"), saisie=unique("+Santé au travail", "Service de réanimation", "Pharmacie hospitalière", "Direction des finances")))
C(Carte("v71-366-07", "366-09", "germes", "Un liquide innocent", "unique", 3,
    "Projection dans l’œil d’un liquide biologique clair : lequel est sans risque de VIH ?",
    ["Urine"],
    ["Sauf si sang visible", "Comme la salive"],
    "Liquide",
    "Salive, sueur et larmes ne transmettent pas non plus.",
    ("INRS · Accidents d’exposition au sang, prévention", "https://www.inrs.fr"), saisie=unique("+Urine", "Liquide pleural", "Liquide amniotique", "Liquide céphalorachidien")))
C(Carte("v71-366-08", "366-09", "prises-en-charge", "Elle se recouvre toute seule", "unique", 4,
    "Prise de sang : quel dispositif recouvre la pointe juste après usage ?",
    ["Aiguille à gaine activable"],
    ["Matériel de sécurité", "Un seul geste du pouce"],
    "Dispositif",
    "On ne recapuchonne jamais une aiguille.",
    ("INRS · Accidents d’exposition au sang, prévention", "https://www.inrs.fr"), saisie=unique("+Aiguille à gaine activable", "Aiguille recapuchonnée à deux mains", "Double paire de gants", "Lunettes de protection")))
C(Carte("v71-366-09", "366-04", "prises-en-charge", "Dans la bouche aussi", "unique", 1,
    "Postillons de sang dans la bouche d’un soignant : quel geste immédiat ?",
    ["Rinçage abondant pendant 5 minutes"],
    ["Eau ou solution saline", "Puis déclaration"],
    "Geste",
    "On évalue ensuite le patient source.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+Rinçage abondant pendant 5 minutes", "Brossage des dents énergique", "Bain de bouche au chlore pur", "Pansement gastrique")))
C(Carte("v71-366-10", "366-04", "seuils", "Montre en main", "unique", 2,
    "Projection dans l’œil : quelle durée minimale de lavage ?",
    ["5 minutes"],
    ["Lentilles retirées", "Eau ou solution saline"],
    "Durée",
    "La même durée vaut pour l’antisepsie d’une piqûre.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+5 minutes", "30 secondes", "1 heure", "10 secondes")))
C(Carte("v71-366-11", "366-04", "prises-en-charge", "Le mauvais réflexe", "unique", 1,
    "Coupure par un scalpel souillé : quel geste aggrave le risque ?",
    ["Presser la plaie"],
    ["Microlésions", "Réflexe à perdre"],
    "Geste",
    "Faire saigner crée des microlésions.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+Presser la plaie", "Laver au savon", "Rincer à l’eau courante", "Tremper dans un antiseptique")))
C(Carte("v71-366-12", "366-04", "medicaments", "Eau, savon, puis…", "unique", 2,
    "Après lavage d’une piqûre souillée : quel dérivé chloré utiliser ?",
    ["Dakin"],
    ["Au moins cinq minutes", "Flacon à date d’ouverture"],
    "Antiseptique",
    "À défaut, alcool à 70° ou povidone iodée.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+Dakin", "Éosine", "Eau oxygénée", "Mercurochrome")))
C(Carte("v71-366-13", "366-04", "sante-publique", "Vacciner avant le stage", "unique", 1,
    "Soignant non vacciné piqué par une aiguille : quelle infection se transmet le plus ?",
    ["Hépatite B"],
    ["Vaccin obligatoire", "Jusqu’à 30 % de transmission"],
    "Infection",
    "D’où l’obligation vaccinale des soignants.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+Hépatite B", "Paludisme", "Tuberculose", "Syphilis tertiaire")))
C(Carte("v71-366-14", "366-04", "medicaments", "Pas d’antiseptique dans l’œil", "unique", 1,
    "Lentilles retirées après une projection de sang : avec quoi rincer ?",
    ["Sérum physiologique"],
    ["Ou eau du robinet", "Lavage prolongé"],
    "Solution",
    "L’eau du robinet convient aussi.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+Sérum physiologique", "Alcool dilué", "Povidone iodée pure", "Eau de Javel diluée")))
C(Carte("v71-366-15", "366-01", "sante-publique", "Une aiguille dans le sac jaune", "unique", 1,
    "Piqûre, coupure ou projection sur muqueuse : quel point commun définit l’AES ?",
    ["Contact avec du sang"],
    ["Ou liquide biologique contaminant", "Soignants surtout"],
    "Définition",
    "Un liquide contenant du sang compte aussi.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+Contact avec du sang", "Contact avec une peau saine", "Inhalation d’aérosol", "Morsure d’insecte")))
C(Carte("v71-366-16", "366-01", "prises-en-charge", "La nuit d’avant", "unique", 1,
    "Préservatif rompu avec un partenaire séropositif non traité : quelle démarche ?",
    ["Comme un AES"],
    ["Consultation en urgence", "TPE"],
    "Démarche",
    "On évalue le risque puis on discute un traitement post-exposition.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+Comme un AES", "Attendre les premiers symptômes", "Test unique à six mois", "Vaccination contre le VIH")))
C(Carte("v71-366-17", "366-01", "seuils", "Passé ce délai, inutile", "unique", 1,
    "Traitement post-exposition du VIH : jusqu’à quand peut-il encore débuter ?",
    ["48 heures"],
    ["Idéalement avant quatre heures", "28 jours de prise"],
    "Délai",
    "Il est idéal dans les quatre premières heures.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+48 heures", "10 jours", "1 mois", "7 jours")))
C(Carte("v71-366-18", "366-01", "sante-publique", "Une goutte sur la main", "unique", 1,
    "Sang sur une main sans plaie, lavée aussitôt : faut-il déclarer un AES ?",
    ["Non, pas d’effraction ni de lésion"],
    ["Lavage simple", "Barrière efficace"],
    "Réponse",
    "La peau intacte est une barrière suffisante.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+Non, pas d’effraction ni de lésion", "Oui, quel que soit l’état de la peau", "Oui, si le sang est frais", "Oui, chez l’infirmier")))
C(Carte("v71-366-19", "366-07", "medicaments", "Un comprimé sans attendre", "unique", 1,
    "Agression sexuelle la nuit dernière, sans contraception : quels comprimés proposer ?",
    ["Lévonorgestrel ou ulipristal"],
    ["Jusqu’à 3 ou 5 jours", "hCG avant"],
    "Médicaments",
    "L’un agit jusqu’à 3 jours, l’autre jusqu’à 5.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+Lévonorgestrel ou ulipristal", "Clomifène ou létrozole", "Mifépristone seule", "Pilule microdosée au long cours")))
C(Carte("v71-366-20", "366-07", "prises-en-charge", "Deux injections, deux sites", "unique", 2,
    "Rapport imposé, agresseur AgHBs positif, victime jamais vaccinée : que faire ?",
    ["Sérovaccination"],
    ["Immunoglobulines et vaccin", "Dans les 72 heures"],
    "Prévention",
    "Elle associe immunoglobulines et vaccin en deux sites.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+Sérovaccination", "Vaccin contre l’hépatite A", "Lamivudine un an", "Contrôle à six mois seul")))
C(Carte("v71-366-21", "366-07", "prises-en-charge", "Jusqu’au cinquième jour", "unique", 3,
    "Rapport imposé il y a quatre jours : quelle méthode évite le mieux une grossesse ?",
    ["DIU au cuivre"],
    ["Antibioprophylaxie avant la pose", "Moins de 1 % d’échec"],
    "Méthode",
    "Il laisse moins de 1 % d’échecs.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+DIU au cuivre", "Lévonorgestrel", "Diaphragme", "Préservatif interne")))
C(Carte("v71-366-22", "366-07", "seuils", "Deux jours, pas un de plus", "unique", 1,
    "Rapport à risque avec une source inconnue : jusqu’à quand commencer les antirétroviraux préventifs ?",
    ["48 heures"],
    ["Idéalement avant 4 heures", "28 jours"],
    "Délai",
    "L’efficacité est meilleure avant la quatrième heure.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+48 heures", "12 heures", "5 jours", "10 jours")))
C(Carte("v71-366-23", "366-07", "prises-en-charge", "Pour l’enquête", "unique", 1,
    "Viol datant de 36 heures : quels gestes conservent des preuves d’ADN ?",
    ["Prélèvements médico-légaux"],
    ["Écouvillons secs", "Avant toute toilette"],
    "Gestes",
    "On les réalise idéalement avant toute toilette.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+Prélèvements médico-légaux", "Coproculture, ECBU et hémocultures", "Biopsies cutanées larges", "Photographies seules")))
C(Carte("v71-366-24", "366-05", "medicaments", "Rien à prendre", "unique", 2,
    "Source séropositive sous traitement, charge virale contrôlée depuis un an : que prescrire à la victime ?",
    ["Aucun médicament nécessaire"],
    ["Indétectable, donc intransmissible", "Suivi sérologique"],
    "Conduite",
    "Indétectable signifie intransmissible.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+Aucun médicament nécessaire", "Trithérapie de 28 jours", "Monothérapie un mois", "Vaccin anti-VIH")))
C(Carte("v71-366-25", "366-05", "biologie", "Trace ou virus vivant", "unique", 2,
    "Source positive en anticorps anti-VHC : que demander pour savoir s’il est contagieux ?",
    ["ARN viral"],
    ["Guérison possible, anticorps à vie", "PCR"],
    "Examen",
    "Des anticorps persistent après guérison.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+ARN viral", "Transaminases seules", "Biopsie du foie", "IgM anti-VHC")))
C(Carte("v71-366-26", "366-05", "seuils", "Quand tourner la page", "unique", 3,
    "TPE de vingt-huit jours terminé : quand réaliser la dernière sérologie VIH ?",
    ["3 mois après l’exposition"],
    ["Préservatif jusque-là", "Test combiné"],
    "Échéance",
    "Le préservatif est conseillé jusque-là.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+3 mois après l’exposition", "3 jours après l’exposition", "3 semaines après l’exposition", "3 ans après l’exposition")))
C(Carte("v71-366-27", "366-05", "biologie", "Photographier l’état de départ", "unique", 2,
    "Piqûre accidentelle : quels virus chercher chez la victime dès les premiers jours ?",
    ["VIH, VHB, VHC initiales"],
    ["Preuve d’absence d’infection ancienne", "Déclaration d’accident"],
    "Sérologies",
    "Elles prouvent l’absence d’infection antérieure.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+VIH, VHB, VHC initiales", "Grippe, rougeole, VZV", "EBV, CMV, HHV-8", "HTLV, dengue, Zika")))
C(Carte("v71-366-28", "366-05", "sante-publique", "Demander avant de tester", "unique", 1,
    "Aiguille souillée, patient source conscient : qu’obtenir avant de tester son sang pour le VIH ?",
    ["Son consentement"],
    ["Tracé dans le dossier", "Impossible si inconscient, sauf décision médicale"],
    "Condition",
    "On le trace dans le dossier.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+Son consentement", "L’accord du préfet", "L’avis de sa famille", "Une ordonnance du juge")))
C(Carte("v71-366-29", "366-05", "seuils", "Vite, avant le dîner", "unique", 1,
    "Exposition sanguine à haut risque VIH : quel délai viser pour la première prise de trithérapie ?",
    ["Dans les 4 heures"],
    ["Au plus tard 48 heures", "Puis 28 jours"],
    "Délai",
    "Au-delà de 48 heures, il n’a plus d’intérêt.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+Dans les 4 heures", "Dans les 5 jours", "Dans la semaine", "Dans le mois")))
C(Carte("v71-366-30", "366-08", "prises-en-charge", "Déjà protégée", "unique", 2,
    "AES, source AgHBs positive : qui n’a pas besoin de sérovaccination VHB ?",
    ["La victime vaccinée répondeuse"],
    ["Anti-HBs > 10 UI/L", "Protection durable"],
    "Situation",
    "Le risque VIH et VHC reste à évaluer.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+La victime vaccinée répondeuse", "La victime jamais vaccinée", "La victime non répondeuse", "La victime au statut inconnu")))
C(Carte("v71-366-31", "366-04", "mecanismes", "Une goutte oubliée", "unique", 7,
    "VHB hors de l’organisme : combien de temps reste-t-il infectant ?",
    ["7 jours"],
    ["Surface tachée", "Virus très résistant"],
    "Durée",
    "Le VIH y survit beaucoup moins bien.",
    ("CMIT · E. Pilly, ECN Pilly, item 366", "https://www.infectiologie.com"), saisie=unique("+7 jours", "7 minutes", "7 heures", "7 mois")))
C(Carte("v71-366-32", "366-08", "seuils", "Un contrôle après le vaccin", "unique", 7,
    "Élève infirmier, troisième dose faite : quand contrôler les anti-HBs ?",
    ["1 à 2 mois"],
    ["Seuil de 10 UI/L", "Une seule fois"],
    "Délai",
    "Un taux protecteur dispense de tout rappel.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+1 à 2 mois", "1 à 2 jours", "1 à 2 ans", "5 à 10 ans")))
C(Carte("v71-366-33", "366-08", "prises-en-charge", "Une victime déjà protégée", "unique", 6,
    "Répondeur vacciné, patient source AgHBs positif : quel geste contre le VHB ?",
    ["Rien"],
    ["Anti-HBs à 150 UI/L", "Mémoire immunitaire"],
    "Conduite",
    "Le VIH et le VHC restent à évaluer.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+Rien", "Rappel vaccinal", "Immunoglobulines", "Ténofovir pendant un mois")))
C(Carte("v71-366-34", "366-08", "seuils", "Le chiffre qui protège", "unique", 6,
    "Vaccin contre l’hépatite B : quel taux d’anticorps prouve la protection ?",
    ["> 10 UI/L"],
    ["Une fois dans la vie", "Dix doses au plus"],
    "Taux",
    "En dessous, on propose des doses supplémentaires.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+> 10 UI/L", "> 1 UI/L", "> 500 UI/L", "> 1 000 UI/L")))
C(Carte("v71-366-35", "366-08", "medicaments", "Pas de pilule du lendemain", "unique", 6,
    "Piqûre, source à ARN VHC positif : quel traitement préventif ?",
    ["Aucun"],
    ["PCR à six semaines", "Guérison sous antiviraux directs"],
    "Prévention",
    "On traite l’infection si elle survient.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+Aucun", "Ribavirine un mois", "Interféron trois mois", "Sofosbuvir sept jours")))
C(Carte("v71-366-36", "366-06", "seuils", "Deux dates à retenir", "unique", 7,
    "AES sans traitement prophylactique : quand faire le dernier test VIH ?",
    ["À 6 semaines"],
    ["Test Ag/Ac combiné", "Sérologie initiale négative"],
    "Date",
    "Sous traitement post-exposition, on compte après son arrêt.",
    ("CNS et ANRS-MIE · Prise en charge des accidents d’exposition au VIH, VHB et VHC, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+À 6 semaines", "À 6 jours", "À 6 mois", "À 2 ans")))
