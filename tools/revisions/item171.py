"""Item 171 · Gale et pédiculose."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEDEF = ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 171 Gale et pédiculose", "https://www.sfdermato.org")
HCSP = ("HCSP · Recommandations relatives à la conduite à tenir devant un cas de gale (2012)", "https://www.hcsp.fr")

LOT = Lot(items=[171], theme={171: "derm"}, icone={171: "skin"}, etiquette={171: "Gale et poux"})
C = LOT.cartes.append

C(Carte("gale-transmission", "171-01", "germes", "Transmission et épidémiologie", "match", 2,
    "Associez chaque ectoparasitose à son mode de transmission principal.",
    ["Phtiriase pubienne → rapports sexuels"],
    ["Contact", "Vêtements"],
    "Transmission",
    "Gale : transmission interhumaine surtout directe par contact cutané prolongé (foyer, rapports sexuels : IST), plus rarement indirecte par le linge et la literie (surtout gale profuse), en collectivité (EHPAD) ; incubation ≈ 3 semaines lors d’une première infestation. Pédiculose du cuir chevelu : contact direct tête à tête, enfants scolarisés, tous milieux sociaux. Pédiculose corporelle : vêtements, précarité, vectrice du typhus exanthématique, de la fièvre des tranchées (Bartonella quintana) et de la fièvre récurrente. Phtiriase : transmission sexuelle (IST).",
    CEDEF, saisie=appariement(("Phtiriase pubienne", "Rapports sexuels"), ("Pédiculose corporelle", "Vêtements chez les sans-abri"), ("Pédiculose du cuir chevelu", "Contact tête à tête entre enfants"), ("Gale commune", "Contact cutané prolongé"))))
C(Carte("gale-physiopath", "171-02", "mecanismes", "Physiopathologie de la gale", "truefalse", 3,
    "Physiopathologie de la gale : vrai ou faux ?",
    ["Prurit par hypersensibilité au sarcopte"],
    ["Sillon", "Incubation"],
    "Physiopathologie",
    "Sarcoptes scabiei var. hominis : la femelle fécondée creuse un sillon dans la couche cornée où elle pond ; cycle d’environ 2 à 3 semaines ; une dizaine de femelles seulement dans la gale commune. Le prurit est dû à une réaction d’hypersensibilité retardée aux sarcoptes et à leurs déjections, d’où l’incubation d’environ 3 semaines et le prurit post-scabieux après traitement. Dans la gale profuse ou hyperkératosique (immunodéprimé, sujet âgé), des milliers à des millions de parasites, très contagieuse.",
    CEDEF, saisie=vrai_faux("V La femelle creuse un sillon dans la couche cornée | Le mâle creuse un sillon dans le derme", "V Le prurit est immunologique | Le prurit n’est pas immunologique", "V La gale hyperkératosique contient d’innombrables sarcoptes | La gale hyperkératosique contient peu de sarcoptes", "F Des centaines de sarcoptes sont présents dans la gale commune | Une dizaine de sarcoptes sont présents dans la gale commune", "F Le prurit apparaît dès le contact | Le prurit apparaît après plusieurs semaines")))
C(Carte("gale-agents-poux", "171-03", "germes", "Agents des pédiculoses", "match", 2,
    "Associez chaque pédiculose à son agent.",
    ["Phtiriase → Phthirus pubis"],
    ["Pou", "Morpion"],
    "Agents",
    "Pédiculose du cuir chevelu : Pediculus humanus capitis. Pédiculose corporelle : Pediculus humanus corporis (vit dans les coutures des vêtements). Phtiriase pubienne : Phthirus pubis (« morpion »), qui peut aussi atteindre les poils axillaires, la barbe et les cils.",
    CEDEF, saisie=appariement(("Pédiculose du cuir chevelu", "Pediculus humanus capitis"), ("Pédiculose corporelle", "Pediculus humanus corporis"), ("Phtiriase pubienne", "Phthirus pubis"))))
C(Carte("gale-signes", "171-04", "signes", "Signes évocateurs de gale", "multi", 1,
    "Signes évocateurs d’une gale commune de l’adulte ?",
    ["Prurit nocturne familial, sillons interdigitaux"],
    ["Topographie", "Entourage"],
    "Gale",
    "Gale commune : prurit diffus à recrudescence nocturne, souvent familial ou conjugal, épargnant le visage et le dos chez l’adulte. Topographie : espaces interdigitaux, faces antérieures des poignets, coudes, aisselles, ombilic, fesses, face interne des cuisses, organes génitaux, aréoles mammaires chez la femme. Lésions spécifiques : sillons, vésicules perlées, nodules scabieux (organes génitaux masculins : quasi pathognomoniques). Pédiculose du cuir chevelu : prurit de la nuque et derrière les oreilles, lentes et poux.",
    CEDEF, saisie=multiple("+Prurit à recrudescence nocturne", "+Prurit chez le conjoint", "+Sillons des espaces interdigitaux", "Nodules du visage", "Atteinte du visage chez l’adulte", "Lésions limitées au dos")))
C(Carte("gale-atypiques", "171-05", "maladies", "Formes atypiques", "match", 3,
    "Associez chaque forme atypique à sa présentation.",
    ["Gale hyperkératosique → croûtes épaisses, prurit modéré"],
    ["Nourrisson", "Cils"],
    "Formes atypiques",
    "Gale du nourrisson : vésiculo-pustules palmoplantaires, nodules axillaires, atteinte possible du visage. Gale hyperkératosique (ex-norvégienne) : croûtes épaisses, érythrodermie, prurit parfois absent, chez l’immunodéprimé ou le sujet âgé, très contagieuse. Gale « des gens propres » : peu de lésions, diagnostic difficile. Complications : impétiginisation, eczématisation. Pédiculoses : impétiginisation de la nuque avec adénopathies, phtiriase des cils (blépharite), taches bleu ardoisé de la phtiriase.",
    CEDEF, saisie=appariement(("Gale hyperkératosique", "Croûtes épaisses chez un immunodéprimé"), ("Gale du nourrisson", "Vésiculo-pustules palmoplantaires"), ("Phtiriase ciliaire", "Lentes sur les cils"), ("Pédiculose impétiginisée", "Croûtes de la nuque et adénopathies"))))
C(Carte("gale-photo", "171-06", "signes", "Lésions de gale", "single", 1,
    "Fins trajets sinueux de quelques millimètres entre les doigts ?",
    ["Sillons scabieux"],
    ["Interdigital", "Vésicule perlée"],
    "Photographie",
    "Le sillon scabieux est un fin trajet grisâtre, sinueux, de quelques millimètres, surtout dans les espaces interdigitaux et sur les faces antérieures des poignets, parfois terminé par une vésicule perlée (éminence acarienne où se trouve la femelle). Les nodules scabieux sont des papulonodules rouge cuivré, prurigineux, des organes génitaux et des aisselles.",
    CEDEF, saisie=unique("+Sillons scabieux", "Lésions de prurigo", "Dermatophytie interdigitale", "Eczéma dyshidrosique", "Lichen plan")))
C(Carte("gale-photo-poux", "171-07", "signes", "Pédiculose du cuir chevelu", "single", 1,
    "Petits œufs blanchâtres collés à la base des cheveux, non mobilisables ?",
    ["Lentes de pédiculose"],
    ["Adhérence", "Pellicules"],
    "Photographie",
    "Les lentes sont les œufs des poux, petites (≈ 1 mm), blanc grisâtre, fermement collées à la tige des cheveux près du cuir chevelu (lentes vivantes à moins d’un centimètre de la racine), surtout derrière les oreilles et sur la nuque. À la différence des pellicules, elles ne se détachent pas facilement. Les poux adultes, mobiles, sont plus difficiles à voir.",
    CEDEF, saisie=unique("+Lentes de pédiculose", "Pellicules de dermite séborrhéique", "Teigne microsporique", "Psoriasis du cuir chevelu", "Pelade")))
C(Carte("gale-ist", "171-08", "biologie", "Bilan d’IST associé", "multi", 1,
    "Gale de l’adulte ou phtiriase pubienne : bilan à proposer ?",
    ["Dépistage des IST et traitement des partenaires"],
    ["VIH", "Syphilis"],
    "IST",
    "La gale de l’adulte et la phtiriase pubienne sont des infections sexuellement transmissibles : proposer un dépistage des autres IST (VIH, syphilis, hépatite B, ± hépatite C, PCR Chlamydia et gonocoque), traiter le ou les partenaires et rappeler les mesures de prévention.",
    CEDEF, saisie=multiple("+Sérologie VIH", "+Sérologie syphilitique", "Sérologie de la rougeole", "+Traitement des partenaires", "Scanner thoracique", "Biopsie cutanée")))
C(Carte("gale-parasito", "171-09", "biologie", "Diagnostic parasitologique", "multi", 3,
    "Indications de l’examen parasitologique dans la gale ?",
    ["Doute diagnostique, gale profuse, épidémie, échec"],
    ["Grattage", "EHPAD"],
    "Parasitologie",
    "Le diagnostic de gale est surtout clinique. L’examen parasitologique (grattage d’un sillon ou d’une vésicule, recherche au microscope de sarcoptes, d’œufs ou de déjections) est indiqué en cas de doute diagnostique, de gale hyperkératosique, d’épidémie en collectivité (confirmation du cas index) ou d’échec thérapeutique. Un examen négatif n’élimine pas le diagnostic. Le diagnostic des pédiculoses est visuel.",
    HCSP, saisie=multiple("+Doute diagnostique", "+Gale hyperkératosique", "Cas isolé typique", "+Échec du traitement", "Gale typique familiale évidente", "Pédiculose du cuir chevelu visible")))
C(Carte("gale-dermoscopie", "171-10", "imagerie", "Dermatoscope et gale", "single", 2,
    "Intérêt du dermatoscope dans la gale ?",
    ["Visualiser le sarcopte au bout du sillon"],
    ["Deltaplane", "Non invasif"],
    "Dermoscopie",
    "Le dermatoscope permet de visualiser rapidement et sans prélèvement le sarcopte à l’extrémité du sillon (image triangulaire sombre « en deltaplane » suivie du sillon), avec une bonne sensibilité entre des mains entraînées. Il aide aussi à repérer les sillons et à cibler un grattage.",
    CEDEF, saisie=unique("+Voir le sarcopte au bout du sillon", "Mesurer la profondeur du sillon", "Doser les IgE", "Cultiver le parasite")))
C(Carte("gale-traitement", "171-11", "medicaments", "Traitement de la gale et des pédiculoses", "match", 1,
    "Associez chaque situation à son traitement.",
    ["Gale commune de l’adulte → ivermectine J1 et J7"],
    ["Ivermectine", "Diméticone"],
    "Traitement",
    "Gale : ivermectine orale (200 µg/kg, à J1 et J7), ou perméthrine 5 % en crème sur tout le corps du cou aux orteils, laissée 8 à 12 h, renouvelée à J7 ; benzoate de benzyle en alternative ; chez la femme enceinte et l’enfant de moins de 15 kg, perméthrine. Toujours associer la décontamination du linge et de la literie (lavage à 60 °C, ou sac fermé pendant au moins 72 h, ou acaricide). Pédiculose du cuir chevelu : produit à action physique (diméticone) ou pédiculicide, renouvelé à J7-J10, peigne fin, sans éviction scolaire. Pédiculose corporelle : hygiène et décontamination des vêtements. Phtiriase : traitement local, partenaires, dépistage des IST.",
    CEDEF, saisie=appariement(("Gale commune de l’adulte", "Ivermectine à J1 et J7"), ("Gale chez la femme enceinte", "Perméthrine en crème"), ("Pédiculose du cuir chevelu", "Diméticone renouvelée à J7"), ("Pédiculose corporelle", "Décontamination des vêtements"))))
C(Carte("gale-contacts", "171-12", "prises-en-charge", "Traitement des sujets contacts", "multi", 1,
    "Traitement des sujets contacts d’une gale ?",
    ["Traiter simultanément les contacts proches, même asymptomatiques"],
    ["Même jour", "Foyer"],
    "Contacts",
    "Les sujets contacts proches (personnes vivant sous le même toit, partenaires sexuels) sont traités en même temps que le cas, le même jour, même s’ils n’ont aucun symptôme, avec décontamination simultanée du linge et de la literie. En cas de gale profuse, le cercle des contacts à traiter est élargi (visiteurs, soignants). Les contacts éloignés sont informés et surveillés.",
    HCSP, saisie=multiple("+Traiter les contacts le même jour", "+Traiter même sans symptôme", "+Inclure le partenaire sexuel", "Décontaminer le linge un mois après", "Attendre l’apparition du prurit chez les contacts", "Traiter les contacts un mois après le cas")))
C(Carte("gale-echec", "171-13", "complications", "Causes d’échec", "multi", 2,
    "Causes d’échec apparent du traitement d’une gale ?",
    ["Contacts non traités, linge non traité, mauvaise application"],
    ["Post-scabieux", "Entourage"],
    "Échecs",
    "Causes d’échec : application incomplète ou non renouvelée, absence de traitement simultané des contacts (réinfestation), absence de décontamination du linge et de la literie, forme hyperkératosique sous-traitée, résistance (perméthrine). Un prurit post-scabieux persistant 2 à 4 semaines après un traitement bien conduit n’est pas un échec (émollients) ; une eczématisation due au traitement local est possible. Pédiculoses : résistance aux insecticides, application incorrecte, non-renouvellement, réinfestation.",
    CEDEF, saisie=multiple("+Contacts non traités", "+Linge non décontaminé", "Seconde prise réalisée", "+Réinfestation", "Prurit persistant une semaine après un traitement correct", "Utilisation d’émollients")))
C(Carte("gale-epidemie", "171-14", "prises-en-charge", "Épidémie de gale en établissement", "order", 3,
    "Ordonnez la gestion d’une épidémie de gale en EHPAD.",
    ["Signalement, recensement, traitement simultané, surveillance"],
    ["ARS", "Simultané"],
    "Épidémie",
    "1) Confirmer le diagnostic (examen parasitologique du cas index) et signaler (ARS, CPias), constituer une cellule de crise. 2) Recenser les cas et les contacts (résidents, personnels, familles, intervenants). 3) Mesures de précautions complémentaires de type contact (gants, surblouse à manches longues), limiter les transferts et les visites, informer. 4) Traiter le même jour tous les cas et les contacts, avec décontamination du linge et de l’environnement. 5) Surveiller pendant au moins 6 semaines.",
    HCSP, saisie=ordre("Confirmer le diagnostic et signaler", "Recenser les cas et les contacts", "Mettre en place les précautions contact", "Traiter tous les cas et contacts le même jour", "Surveiller pendant six semaines")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "gale-physiopath": "edn-171-02-v58",
    "gale-traitement": "edn-171-11-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("gale-w-trt", "171-11", "medicaments", "Traitement de la gale", "single", 6,
    "Gale commune de l’adulte : traitement oral ?",
    ["Ivermectine"],
    ["Deux prises", "J1 et J8", "Antiparasitaire"],
    "Voie orale",
    "Gale commune : ivermectine orale (2 prises à 7-14 jours d’intervalle) ou perméthrine crème ; traitement du linge (lavage à 60 °C ou sac fermé) ; pédiculose : diméticone, peigne fin.",
    CEDEF, saisie=unique("+Ivermectine", "Albendazole", "Métronidazole", "Terbinafine prise pendant six semaines")))
C(Carte("gale-w-cont", "171-12", "prises-en-charge", "Sujets contacts de la gale", "single", 6,
    "Gale commune : sujets contacts asymptomatiques du foyer ?",
    ["Traités en même temps"],
    ["Foyer", "Simultané", "Contacts proches"],
    "Synchronisation",
    "Sujets contacts proches (même foyer, partenaires) : traiter simultanément, même sans symptôme, avec traitement du linge et de la literie, pour éviter les réinfestations.",
    HCSP, saisie=unique("+Traités en même temps", "Surveillés sans traitement", "Isolés 15 jours", "Traités seulement s’ils développent un prurit")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("gale-e-loc1", "171-04", "signes", "Gale : topographie", "single", 3,
    "Gale : localisation typique des lésions au membre supérieur ?",
    ["Faces antérieures des poignets"],
    ["Sillons", "Espaces interdigitaux", "Coudes"],
    "Localisation",
    "Gale : prurit nocturne familial ; lésions des espaces interdigitaux, faces antérieures des poignets, coudes, aisselles, ombilic, face interne des cuisses, organes génitaux (chancre scabieux), aréoles mammaires chez la femme. Dos et visage épargnés chez l’adulte.",
    CEDEF, saisie=unique("+Faces antérieures des poignets", "Paumes", "Faces postérieures des avant-bras", "Bords des ongles")))
C(Carte("gale-e-are1", "171-04", "signes", "Gale de la femme", "single", 4,
    "Gale chez la femme : localisation évocatrice au tronc ?",
    ["Aréoles mammaires"],
    ["Prurit", "Nocturne", "Sein"],
    "Localisation",
    "Chez la femme, l’atteinte des aréoles mammaires est évocatrice ; chez l’homme, le chancre scabieux génital.",
    CEDEF, saisie=unique("+Aréoles mammaires", "Dos", "Cuir chevelu", "Visage")))
C(Carte("gale-e-ped1", "171-04", "signes", "Pédiculose du cuir chevelu", "single", 3,
    "Prurit du cuir chevelu, enfant scolarisé, lésions de grattage rétro-auriculaires : diagnostic ?",
    ["Pédiculose"],
    ["Lentes", "Collectivité", "Nuque"],
    "Diagnostic",
    "Pédiculose du cuir chevelu : prurit, lésions de grattage de la nuque et rétro-auriculaires, poux et lentes vivantes près de la racine des cheveux.",
    CEDEF, saisie=unique("+Pédiculose", "Teigne", "Psoriasis", "Gale")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("gale-b-trt1", "171-11", "prises-en-charge", "Perméthrine", "single", 4,
    "Gale : application de la perméthrine 5 % ?",
    ["Du cou aux orteils, 8 à 12 h"],
    ["Crème", "Deux applications"],
    "Modalités",
    "Gale : ivermectine orale (2 prises à 7-14 jours d’intervalle) ou perméthrine 5 % en crème sur tout le corps du cou aux orteils, laissée 8 à 12 h, renouvelée ; benzoate de benzyle en alternative. Linge lavé à 60 °C ou sac fermé pendant au moins 72 h. Pédiculose : produit à action physique (diméticone).",
    CEDEF, saisie=unique("+Du cou aux orteils, 8 à 12 h", "Sur les lésions, 1 h", "Visage compris, 30 minutes", "Mains, 24 h")))
C(Carte("gale-b-trt2", "171-11", "prises-en-charge", "Linge et gale", "single", 4,
    "Gale : linge non lavable à 60 °C ?",
    ["Sac fermé 72 h"],
    ["Acaricide", "Isolement"],
    "Environnement",
    "Le linge est lavé à 60 °C ; sinon il est placé en sac fermé pendant au moins 72 h (ou avec un acaricide).",
    HCSP, saisie=unique("+Sac fermé 72 h", "Lavage à 30 °C", "Jeter le linge", "Repassage à froid")))
C(Carte("gale-b-trt3", "171-11", "prises-en-charge", "Pédiculose du cuir chevelu", "single", 5,
    "Poux de tête : traitement de première intention ?",
    ["Produit à action physique"],
    ["Diméticone", "Résistance"],
    "Pédiculose",
    "Pédiculose : produit à action physique (diméticone), moins sujet aux résistances que les insecticides, peigne fin, 2e application à 7-10 jours.",
    CEDEF, saisie=unique("+Produit à action physique", "Produit insecticide neurotoxique", "Rasage du crâne", "Antibiotique local")))

# --- couverture 2026-12 (vague 15) ---

# --- couverture 2026-12 (vague 16) ---
C(Carte("gale-r-les1", "171-06", "signes", "Gale : lésions spécifiques", "multiple", 4,
    "Gale : lésions spécifiques ?",
    ["Sillons", "Vésicules perlées", "Nodules scabieux"],
    ["Interdigital", "Prurit nocturne"],
    "Aspect",
    "Sillons de quelques millimètres, surtout dans les espaces interdigitaux et sur les faces antérieures des poignets, terminés par une éminence acarienne où se trouve la femelle, parfois par une vésicule perlée ; nodules scabieux : papulonodules rouge cuivré (organes génitaux, aisselles).",
    CEDEF, saisie=multiple("+Sillons", "+Vésicules perlées", "+Nodules scabieux", "Bulles tendues", "Plaques érythémato-squameuses")))
C(Carte("gale-r-ped1", "171-07", "signes", "Pédiculose du cuir chevelu", "truefalse", 4,
    "Lentes : vrai ou faux ?",
    ["Évaluer"],
    ["Pellicules", "Oreilles"],
    "Pédiculose",
    "Lentes blanc grisâtre fermement collées à la tige des cheveux près du cuir chevelu, surtout derrière les oreilles ; à la différence des pellicules, elles ne se détachent pas facilement ; lentes vivantes à moins d’un centimètre de la racine.",
    CEDEF, saisie=vrai_faux("V Fermement collées au cheveu | Se détachent facilement", "V Lente vivante à moins d’1 cm de la racine | Lente vivante à plus de 5 cm de la racine", "V Surtout derrière les oreilles | Surtout sur le vertex")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("gale-o-der1", "171-10", "signes", "Dermoscopie de la gale", "unique", 3,
    "Gale en dermoscopie : signe caractéristique ?",
    ["Aspect en deltaplane"],
    ["Sarcopte", "Sillon"],
    "Dermoscopie",
    "Le dermatoscope montre l’acarien sous forme d’une image triangulaire sombre « en deltaplane » (rostre et pattes antérieures) suivie du sillon ; bonne sensibilité entre des mains entraînées ; il aide à repérer les sillons et à cibler un grattage pour examen parasitologique.",
    CEDEF, saisie=unique("+Aspect en deltaplane", "Réseau pigmentaire atypique", "Vaisseaux en virgule", "Points jaunes folliculaires")))
C(Carte("gale-o-der2", "171-10", "methodologie", "Intérêt du dermatoscope dans la gale", "multiple", 3,
    "Dermatoscope et gale : intérêts ?",
    ["Repérer les sillons", "Cibler un grattage", "Visualiser l’acarien"],
    ["Diagnostic", "Peau"],
    "Intérêts",
    "Le dermatoscope permet de visualiser l’acarien (image en deltaplane), de repérer les sillons et de cibler un grattage pour examen parasitologique ; sensibilité bonne entre des mains entraînées.",
    CEDEF, saisie=multiple("+Repérer les sillons", "+Cibler un grattage", "+Visualiser l’acarien", "Mesurer l’éosinophilie", "Remplacer l’interrogatoire")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("gale-i-cont1", "171-12", "prises-en-charge", "Gale : sujets contacts", "multiple", 4,
    "Cas de gale dans une famille : qui traiter et comment ?",
    ["Personnes vivant sous le même toit", "Traitement simultané", "Décontamination du linge", "Information des contacts éloignés"],
    ["Réinfestation", "Foyer"],
    "Contacts",
    "Contacts proches (personnes vivant sous le même toit, partenaires sexuels) traités en même temps que le cas, même asymptomatiques, avec décontamination simultanée du linge, pour éviter les réinfestations ; les contacts éloignés sont informés. Gale profuse : élargir aux visiteurs, soignants, collectivité.",
    HCSP, saisie=multiple("+Personnes vivant sous le même toit", "+Traitement simultané", "+Décontamination du linge", "+Information des contacts éloignés", "Traitement limité aux contacts symptomatiques", "Attente du prurit chez les proches")))
C(Carte("gale-i-cont2", "171-12", "prises-en-charge", "Gale profuse : contacts", "unique", 5,
    "Gale profuse en EHPAD : cercle des contacts traités ?",
    ["Résidents, soignants et visiteurs"],
    ["Hyperkératosique", "Collectivité"],
    "Profuse",
    "En cas de gale profuse (hyperkératosique), très contagieuse, le traitement s’étend aux premier, deuxième et troisième cercles : résidents, soignants, visiteurs, famille, avec signalement et cellule de crise.",
    HCSP, saisie=unique("+Résidents, soignants et visiteurs", "Le malade isolé", "Le voisin de chambre", "Les soignants symptomatiques")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("gale-l-ech2", "171-13", "prises-en-charge", "Prurit post-scabieux", "unique", 3,
    "Prurit 3 semaines après un traitement de gale bien conduit : interprétation ?",
    ["Réaction post-scabieuse attendue"],
    ["Sarcopte", "Démangeaisons"],
    "Interprétation",
    "Un prurit post-scabieux persistant 2 à 4 semaines après un traitement bien conduit n’est pas un échec ; une eczématisation due au traitement local est possible. Réévaluer au-delà ou en cas de nouvelles lésions.",
    CEDEF, saisie=unique("+Réaction post-scabieuse attendue", "Échec certain du traitement par ivermectine", "Résistance à l’ivermectine", "Gale croûteuse débutante")))
C(Carte("gale-l-epi1", "171-14", "prises-en-charge", "Épidémie de gale en établissement", "order", 3,
    "Épidémie de gale en EHPAD : étapes ?",
    ["Confirmer le cas index", "Constituer une cellule de crise", "Précautions contact", "Traitement simultané avec décontamination du linge"],
    ["Collectivité", "Sarcopte"],
    "Gestion",
    "1) Confirmer le diagnostic (examen parasitologique du cas index) ; 2) constituer une cellule de crise et signaler ; 3) mesures de précautions complémentaires de type contact (surblouse à manches longues, gants), limiter les transferts ; 4) traitement simultané des cas et des contacts avec décontamination du linge et de l’environnement.",
    HCSP, saisie=ordre("Confirmer le cas index", "Constituer une cellule de crise", "Précautions contact", "Traitement simultané avec décontamination du linge")))
C(Carte("gale-l-par1", "171-09", "biologie", "Diagnostic parasitologique de gale", "truefalse", 3,
    "Examen parasitologique de la gale : vrai ou faux ?",
    ["Évaluer"],
    ["Sarcopte", "Microscope"],
    "Indications",
    "L’examen parasitologique (grattage d’un sillon ou d’une vésicule, recherche au microscope de sarcoptes et d’œufs) sert à la confirmation du cas index en collectivité et dans les formes atypiques ; la dermoscopie aide. Le diagnostic des pédiculoses est visuel.",
    CEDEF, saisie=vrai_faux("V Confirmation du cas index en collectivité | Inutile en collectivité", "V Pédiculose : diagnostic visuel | Pédiculose : examen parasitologique requis", "V Grattage d’un sillon | Prélèvement sanguin")))
C(Carte("gale-l-aty1", "171-05", "signes", "Formes atypiques de gale", "match", 3,
    "Forme et caractéristique : appariez.",
    ["Appariement"],
    ["Sarcopte", "Atypique"],
    "Formes",
    "Gale « des gens propres » : peu de lésions, diagnostic difficile. Gale nodulaire : nodules axillaires et génitaux. Gale profuse ou hyperkératosique (croûteuse) : sujet immunodéprimé ou âgé, très contagieuse, atteinte possible du visage. Phtiriase : taches bleu ardoisé.",
    CEDEF, saisie=appariement(("Gens propres", "Peu de lésions"), ("Nodulaire", "Nodules axillaires"), ("Hyperkératosique", "Très contagieuse"), ("Phtiriase", "Taches bleu ardoisé"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("gale-a-pou1", "171-03", "germes", "Agents des pédiculoses", "match", 3,
    "Pou et localisation : appariez.",
    ["Appariement"],
    ["Pédiculose", "Parasite"],
    "Agents",
    "Pediculus humanus capitis : cuir chevelu. Pediculus humanus corporis : vit dans les coutures des vêtements (sujets précaires), vecteur de rickettsioses. Phthirus pubis (morpion) : pubis, qui peut aussi atteindre les poils axillaires et les cils.",
    CEDEF, saisie=appariement(("Pou de tête", "Cuir chevelu"), ("Pou de corps", "Coutures des vêtements"), ("Phthirus pubis", "Poils pubiens et axillaires"))))
C(Carte("gale-a-pou2", "171-03", "germes", "Pou de corps", "unique", 3,
    "Pou de corps : où vit-il ?",
    ["Coutures des vêtements"],
    ["Précarité", "Vecteur"],
    "Agents",
    "Pediculus humanus corporis vit et pond dans les coutures des vêtements ; il touche les personnes en grande précarité et transmet des rickettsioses et Bartonella quintana.",
    CEDEF, saisie=unique("+Coutures des vêtements", "Cuir chevelu", "Cils", "Plis inguinaux")))
C(Carte("gale-a-pou3", "171-03", "germes", "Phthiriose", "truefalse", 3,
    "Phthirus pubis : vrai ou faux ?",
    ["Évaluer"],
    ["IST", "Poils"],
    "Agents",
    "Phthirus pubis (morpion) atteint les poils pubiens et peut aussi atteindre les poils axillaires et les cils ; c’est une IST, imposant un dépistage des autres IST.",
    CEDEF, saisie=vrai_faux("V Peut atteindre les cils | Épargne les cils", "V Transmission sexuelle | Transmission par l’eau", "V Dépister les autres IST | Dépistage des IST inutile")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("gale-c-tr1", "171-01", "germes", "Transmission de la gale et des poux", "match", 3,
    "Ectoparasite et donnée épidémiologique : appariez.",
    ["Appariement"],
    ["Parasite", "Collectivité"],
    "Épidémiologie",
    "Gale : transmission par contact cutané direct prolongé, plus rarement indirecte par le linge ; incubation ≈ 3 semaines lors d’une première infestation ; tous milieux sociaux. Pou de corps : vecteur du typhus exanthématique et de la fièvre des tranchées (Bartonella quintana). Pou de tête : contacts tête à tête, enfants.",
    CEDEF, saisie=appariement(("Gale", "Contact cutané prolongé"), ("Pou de corps", "Fièvre des tranchées"), ("Pou de tête", "Contact tête à tête"))))
C(Carte("gale-c-tr2", "171-01", "seuils", "Incubation de la gale", "unique", 3,
    "Gale, première infestation : durée d’incubation ?",
    ["≈ 3 semaines"],
    ["Sarcopte", "Délai"],
    "Incubation",
    "Incubation ≈ 3 semaines lors d’une première infestation, quelques jours lors d’une réinfestation.",
    CEDEF, saisie=unique("+≈ 3 semaines", "≈ 24 heures", "≈ 6 mois", "≈ 3 jours")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("gale-u2-sig1", "171-04", "signes", "Gale et pédiculose", "match", 3,
    "Associer chaque signe à la parasitose cutanée évoquée.",
    ["Appariement"],
    ["Prurit", "Ectoparasite"],
    "Sémiologie",
    "Gale : prurit nocturne familial, sillons des espaces interdigitaux et des poignets, nodules et chancre scabieux génital (organes génitaux masculins), face interne des cuisses ; dos et visage épargnés chez l’adulte. Pédiculose du cuir chevelu : lentes vivantes près de la racine des cheveux, lésions de grattage de la nuque. Phtiriase : pubis.",
    CEDEF, saisie=appariement(("Chancre scabieux", "Gale"), ("Lésions de grattage de la nuque", "Pédiculose du cuir chevelu"), ("Poux du pubis", "Phtiriase"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("gale-w2-trt1", "171-11", "medicaments", "Traitement de la gale et des poux", "truefalse", 3,
    "Traitement de la gale et de la pédiculose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Prurit", "Ectoparasite"],
    "Traitement",
    "Gale : ivermectine per os ou perméthrine locale, 2 prises à 7-14 jours d’intervalle ; benzoate de benzyle en alternative ; traitement simultané des contacts. Linge lavé à 60 °C, sinon il est placé en sac fermé pendant au moins 72 h. Pédiculose : diméticone (agent physique, moins sujet aux résistances que les insecticides), 2e application à 7-10 jours.",
    CEDEF, saisie=vrai_faux("V Deux prises à 7-14 jours | Une prise unique suffit", "V Contacts traités en même temps | Contacts traités s’ils démangent", "V Linge lavé à 60 °C | Linge lavé à 30 °C")))
C(Carte("gale-w2-ist1", "171-08", "biologie", "Gale, phtiriase et dépistage des IST", "multiple", 2,
    "Phtiriase pubienne chez un adulte : bilan associé ?",
    ["Sérologie VIH", "Sérologie syphilis", "Sérologie hépatite B", "PCR Chlamydia et gonocoque"],
    ["Pubis", "Sexualité"],
    "Bilan",
    "La gale de l’adulte et la phtiriase pubienne sont des infections sexuellement transmissibles : bilan d’IST (VIH, syphilis, hépatite B, PCR Chlamydia et gonocoque), dépistage et traitement des partenaires ; rappeler les mesures de prévention.",
    HCSP, saisie=multiple("+Sérologie VIH", "+Sérologie syphilis", "+Sérologie hépatite B", "+PCR Chlamydia et gonocoque", "Recherche de sang dans les selles", "Fibroscopie gastrique")))

# --- couverture 2026-12 (vague 30) ---

# --- couverture 2026-12 (vague 31) ---
C(Carte("gale-y2-der1", "171-10", "signes", "Dermatoscopie de la gale", "unique", 2,
    "Gale en dermatoscopie : aspect de l’acarien ?",
    ["Triangle sombre en deltaplane"],
    ["Prurit", "Sillon"],
    "Image",
    "Le dermatoscope montre l’acarien sous forme d’une image triangulaire sombre « en deltaplane » (tête et pattes antérieures) suivie du sillon ; bonne sensibilité entre des mains entraînées, examen non invasif.",
    CEDEF, saisie=unique("+Triangle sombre en deltaplane", "Réseau pigmentaire régulier et fin", "Vaisseaux en virgule", "Points rouges en couronne")))
C(Carte("gale-y2-epi1", "171-14", "prises-en-charge", "Épidémie de gale en établissement", "multiple", 2,
    "Épidémie de gale en EHPAD : mesures ?",
    ["Précautions contact", "Traitement simultané des contacts", "Limiter les transferts"],
    ["Collectivité", "Acarien"],
    "Gestion",
    "Gestion : confirmation par examen parasitologique du cas index, signalement, cellule de crise, précautions complémentaires contact (surblouse à manches longues, gants), traitement simultané des cas et des contacts, traitement de l’environnement, limiter les transferts et les visites.",
    HCSP, saisie=multiple("+Précautions contact", "+Traitement simultané des contacts", "+Limiter les transferts", "Isolement respiratoire", "Traitement du seul cas index")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("gale-d3-ped1", "171-04", "signes", "Pédiculose du cuir chevelu", "multiple", 1,
    "Pédiculose du cuir chevelu : signes ?",
    ["Lentes près de la racine des cheveux", "Lésions de grattage de la nuque", "Adénopathies cervicales"],
    ["Parasite", "Enfant"],
    "Signes",
    "Pédiculose du cuir chevelu : prurit du cuir chevelu, lésions de grattage rétro-auriculaires et de la nuque, impétiginisation, adénopathies cervicales ; diagnostic par la découverte de poux vivants ou de lentes vivantes près de la racine ; gale : prurit nocturne familial, sillons interdigitaux.",
    CEDEF, saisie=multiple("+Lentes près de la racine des cheveux", "+Lésions de grattage de la nuque", "+Adénopathies cervicales", "Sillons interdigitaux", "Prurit généralisé épargnant la tête")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("gale-e3-ech1", "171-13", "prises-en-charge", "Pédiculose : échec", "multiple", 2,
    "Pédiculose du cuir chevelu : causes d’échec du traitement ?",
    ["Absence de 2e application", "Fratrie non traitée", "Résistance aux pyréthrinoïdes"],
    ["Cheveux", "Poux"],
    "Échec",
    "Causes d’échec des traitements de la gale et des pédiculoses : mauvaise observance ou application, absence de 2e application (lentes), contacts et fratrie non traités, linge non traité, résistance aux insecticides (pyréthrinoïdes), recontamination ; prurit post-scabieux possible jusqu’à 4 semaines.",
    CEDEF, saisie=multiple("+Absence de 2e application", "+Fratrie non traitée", "+Résistance aux pyréthrinoïdes", "Lavage des cheveux quotidien", "Produit laissé trop longtemps")))
C(Carte("gale-e3-derm1", "171-10", "signes", "Dermoscopie de la gale : localisation", "unique", 2,
    "Gale en dermoscopie : où se trouve le sarcopte ?",
    ["À l’extrémité du sillon"],
    ["Peau", "Acarien"],
    "Localisation",
    "Dermatoscope dans la gale : visualise les sillons et le sarcopte à leur extrémité (image triangulaire sombre en deltaplane) ; permet un diagnostic rapide au lit du malade, sans prélèvement ; le prélèvement parasitologique (examen direct) reste possible.",
    CEDEF, saisie=unique("+À l’extrémité du sillon", "Dans la vésicule perlée isolée", "Dans le follicule pileux", "Au centre d’une papule ombiliquée")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("gale-h3-ist1", "171-08", "prises-en-charge", "Gale et phtiriase : IST", "multiple", 2,
    "Gale de l’adulte ou phtiriase pubienne : conduite associée ?",
    ["Dépistage des autres IST", "Traitement des partenaires", "Rappel des mesures de prévention"],
    ["Peau", "Sexualité"],
    "IST",
    "La gale de l’adulte et la phtiriase pubienne sont des infections sexuellement transmissibles : proposer un dépistage des autres IST (VIH, syphilis, VHB, Chlamydia, gonocoque), traitement des partenaires, rappeler les mesures de prévention.",
    CEDEF, saisie=multiple("+Dépistage des autres IST", "+Traitement des partenaires", "+Rappel des mesures de prévention", "Isolement respiratoire du patient", "Antibiothérapie au long cours")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("gale-i3-pho1", "171-06", "signes", "Gale : lésions spécifiques", "multiple", 2,
    "Prurit familial : où et comment chercher les sillons et nodules ?",
    ["Sillons interdigitaux", "Vésicule perlée", "Nodules scabieux génitaux"],
    ["Peau", "Acarien"],
    "Lésions",
    "Lésions spécifiques de la gale : sillons de quelques millimètres, surtout dans les espaces interdigitaux et sur les faces antérieures des poignets, terminés par une éminence acarienne où se trouve la femelle, parfois par une vésicule perlée ; nodules scabieux : papulonodules rouge cuivré prurigineux des organes génitaux.",
    CEDEF, saisie=multiple("+Sillons interdigitaux", "+Vésicule perlée", "+Nodules scabieux génitaux", "Bulles tendues du tronc", "Plaques squameuses des coudes")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("gale-n3-les1", "171-06", "signes", "Gale : lésions spécifiques", "match", 2,
    "Associer chaque lésion spécifique de gale à sa topographie typique",
    ["Appariement"],
    ["Acarien", "Peau"],
    "Lésions",
    "Lésions spécifiques de la gale : sillons de quelques millimètres surtout dans les espaces interdigitaux et sur les faces antérieures des poignets, terminés par une éminence acarienne où se trouve la femelle ; vésicules perlées ; nodules scabieux (papulonodules rouge cuivré prurigineux des organes génitaux masculins, aisselles) ; prurit à recrudescence nocturne, familial.",
    CEDEF, saisie=appariement(("Sillons", "Espaces interdigitaux"), ("Nodules scabieux", "Organes génitaux masculins"), ("Éminence acarienne", "Extrémité du sillon"), ("Lésions de grattage", "Aisselles, ombilic"))))
C(Carte("gale-n3-ist1", "171-08", "prises-en-charge", "Gale et phtiriase : IST", "truefalse", 2,
    "Gale de l’adulte et phtiriase pubienne : bilan IST, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sexualité", "Dépistage"],
    "IST",
    "La gale de l’adulte et la phtiriase pubienne sont des infections sexuellement transmissibles : proposer un bilan d’IST (VIH, VHB, syphilis, Chlamydia, gonocoque), traiter les partenaires et rappeler les mesures de prévention.",
    CEDEF, saisie=vrai_faux("V Bilan IST chez l’adulte | Bilan IST sans intérêt", "V Traiter les partenaires | Traiter le patient sans les partenaires", "F Phtiriase sans lien avec la sexualité | Phtiriase transmise sexuellement")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("gale-u3-inc1", "171-02", "mecanismes", "Gale : incubation", "unique", 2,
    "Gale commune : délai d’apparition du prurit après une première contamination ?",
    ["Environ 3 semaines"],
    ["Acarien", "Prurit"],
    "Incubation",
    "Physiopathologie de la gale : Sarcoptes scabiei var. hominis, la femelle creuse un sillon dans la couche cornée et y pond ; transmission par contact cutané direct prolongé ; prurit d’origine immunologique, d’où une incubation d’environ 3 semaines lors d’une première infestation (quelques jours en cas de réinfestation) ; gale hyperkératosique : très riche en parasites, très contagieuse.",
    CEDEF, saisie=unique("+Environ 3 semaines", "Quelques heures", "Environ 6 mois", "Immédiat au contact")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-171-01", "171-07", "medicaments", "Pédiculose", "unique", 3,
    "Poux de tête : quel traitement en première intention ?",
    ["Diméticone"],
    ["Action mécanique", "Deux applications"],
    "Repère",
    "Elle étouffe le pou sans résistance ; répéter à J7-J10.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 171 Gale et pédiculose", "https://www.sfdermato.org"), saisie=unique("+Diméticone", "Perméthrine", "Ivermectine", "Vinaigre")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-171-02", "171-06", "signes", "Gale", "unique", 7,
    "Gale du nourrisson : quelle région, épargnée chez l’adulte, est atteinte ?",
    ["Paumes, plantes et visage"],
    ["Vésiculopustules", "Agitation, sommeil troublé"],
    "Anatomie",
    "Traiter aussi le cuir chevelu.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 171 Gale et pédiculose", "https://www.sfdermato.org"), saisie=unique("+Paumes, plantes et visage", "Poignets", "Aisselles", "Fesses")))
C(Carte("v70-171-03", "171-07", "medicaments", "Pédiculose", "unique", 7,
    "Pédiculose : quand renouveler le traitement ?",
    ["7 à 10 jours"],
    ["Lentes survivantes", "Éclosion"],
    "Délai",
    "Peigne fin entre-temps.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 171 Gale et pédiculose", "https://www.sfdermato.org"), saisie=unique("+7 à 10 jours", "1 heure", "24 heures", "2 mois")))
C(Carte("v70-171-04", "171-08", "sante-publique", "Gale", "unique", 7,
    "Gale : par quel contact se transmet-elle surtout ?",
    ["Peau à peau prolongé"],
    ["Relations sexuelles", "Linge si gale profuse"],
    "Santé publique",
    "Survie du sarcopte : 2 à 3 jours.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 171 Gale et pédiculose", "https://www.sfdermato.org"), saisie=unique("+Peau à peau prolongé", "Poignée de main brève", "Air", "Eau de piscine")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-171-05", "171-03", "etiologies", "Pédiculoses", "unique", 7,
    "Pou de corps : quelle infection à Bartonella, avec endocardite possible ?",
    ["Fièvre des tranchées"],
    ["Bartonella quintana", "Sans-abri"],
    "Étiologie",
    "Aussi typhus.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 171 Gale et pédiculose", "https://www.sfdermato.org"), saisie=unique("+Fièvre des tranchées", "Lyme", "Peste", "Gale")))
C(Carte("v70-171-06", "171-13", "prises-en-charge", "Gale", "unique", 7,
    "Gale : quand refaire la seconde cure d’ivermectine ?",
    ["Entre J7 et J14"],
    ["Œufs non détruits par la 1re", "Tous les sujets contacts"],
    "Prise en charge",
    "Linge à 60 °C.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 171 Gale et pédiculose", "https://www.sfdermato.org"), saisie=unique("+Entre J7 et J14", "Le lendemain", "À 3 mois", "Au bout de 2 jours")))
C(Carte("v70-171-07", "171-14", "sante-publique", "Gale", "unique", 7,
    "Gale en EHPAD : combien de cas font parler d’épidémie ?",
    ["2"],
    ["Survenue rapprochée", "Équipe opérationnelle d’hygiène"],
    "Nombre",
    "Signaler à l’ARS.",
    ("HCSP · Recommandations relatives à la conduite à tenir devant un cas de gale (2012)", "https://www.hcsp.fr"), saisie=unique("+2", "1", "10", "25")))
C(Carte("v71-171-01", "171-11", "medicaments", "Ivermectine", "unique", 5,
    "Gale commune : quelle dose d’ivermectine par prise ?",
    ["200 µg/kg"],
    ["À jeun", "Deuxième prise à J7-J14"],
    "Dose",
    "200 µg/kg en une prise, à répéter 7 à 14 jours après. Traiter les contacts le même jour, et le linge à 60 °C.",
    ("HCSP, 2012", "https://www.hcsp.fr/"), saisie=unique("+200 µg/kg", "20 mg/kg", "5 µg/kg", "2 mg/kg")))
C(Carte("v71-171-02", "171-04", "signes", "Un indice sur la poitrine", "unique", 2,
    "Femme au prurit nocturne : quelle zone du tronc grattée évoque Sarcoptes scabiei ?",
    ["Aréoles mammaires"],
    ["Équivalent masculin : organes génitaux", "Respect du visage"],
    "Localisation",
    "Chez l’homme, ce sont les organes génitaux.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 171 Gale et pédiculose", "https://www.sfdermato.org"), saisie=unique("+Aréoles mammaires", "Creux sus-claviculaires", "Milieu du dos", "Nuque")))
C(Carte("v71-171-03", "171-04", "signes", "Où regarder d’abord ?", "unique", 1,
    "Prurit nocturne familial : quelle zone de l’avant-bras inspecter à la loupe ?",
    ["Faces antérieures des poignets"],
    ["Sillons", "Espaces interdigitaux aussi"],
    "Localisation",
    "Les espaces interdigitaux sont aussi touchés.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 171 Gale et pédiculose", "https://www.sfdermato.org"), saisie=unique("+Faces antérieures des poignets", "Coudes, face d’extension", "Dos des mains", "Pli du coude")))
C(Carte("v71-171-04", "171-04", "maladies", "Des hôtes de cour d’école", "unique", 1,
    "Lentes collées aux cheveux d’une élève de CP : quelle infestation ?",
    ["Pédiculose"],
    ["Nuque et derrière les oreilles", "Diméticone"],
    "Diagnostic",
    "On applique de la diméticone, à renouveler.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 171 Gale et pédiculose", "https://www.sfdermato.org"), saisie=unique("+Pédiculose", "Gale", "Teigne", "Impétigo")))
C(Carte("v71-171-05", "171-13", "seuils", "Le second passage", "unique", 2,
    "Ivermectine prise ce jour contre la gale : quand la seconde prise ?",
    ["Entre J7 et J14"],
    ["Œufs épargnés par la première", "Décontaminer à nouveau"],
    "Moment",
    "La première prise épargne les œufs.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 171 Gale et pédiculose", "https://www.sfdermato.org"), saisie=unique("+Entre J7 et J14", "Entre J1 et J2", "Entre J30 et J40", "Entre J60 et J90")))
C(Carte("v71-171-06", "171-13", "signes", "Gratte encore, mais guéri", "unique", 2,
    "Gale traitée il y a trois semaines, sans nouveau sillon, démangeaisons tenaces : quelle explication ?",
    ["Prurit post-scabieux"],
    ["Quelques semaines", "Émollients et dermocorticoïdes"],
    "Explication",
    "Des émollients et dermocorticoïdes suffisent.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 171 Gale et pédiculose", "https://www.sfdermato.org"), saisie=unique("+Prurit post-scabieux", "Résistance à l’ivermectine", "Réinfestation certaine", "Allergie au savon")))
C(Carte("v71-171-07", "171-07", "seuils", "Le temps que les œufs éclosent", "unique", 7,
    "Poux : quel intervalle correspond à l’éclosion des lentes ?",
    ["7 à 10 jours"],
    ["Seconde application", "Cheveux secs"],
    "Intervalle",
    "La seconde application tue les poux nouvellement éclos.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 171 Gale et pédiculose", "https://www.sfdermato.org"), saisie=unique("+7 à 10 jours", "1 à 2 jours", "21 à 28 jours", "40 à 60 jours")))
C(Carte("v71-171-08", "171-12", "prises-en-charge", "Tous le même soir", "unique", 6,
    "Conjoint et enfants d’un galeux : que prévoir sans démangeaison ?",
    ["Traités en même temps"],
    ["Même jour", "Linge à 60 °C"],
    "Conduite",
    "L’incubation silencieuse dure environ trois semaines.",
    ("HCSP · Recommandations relatives à la conduite à tenir devant un cas de gale (2012)", "https://www.hcsp.fr"), saisie=unique("+Traités en même temps", "Surveillés un mois", "Traités si prurit", "Isolés à domicile")))
C(Carte("v71-171-09", "171-08", "mecanismes", "Pourquoi une IST", "unique", 7,
    "Pourquoi la gale est-elle classée parmi les infections sexuellement transmissibles ?",
    ["Contact peau à peau prolongé"],
    ["Nuit partagée", "Dépistage associé"],
    "Raison",
    "On propose donc un dépistage des autres IST.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 171 Gale et pédiculose", "https://www.sfdermato.org"), saisie=unique("+Contact peau à peau prolongé", "Passage par le sperme", "Passage par le sang", "Gouttelettes de salive")))
C(Carte("v71-171-10", "171-06", "signes", "Des endroits inattendus", "unique", 7,
    "Scabiose avant l’âge de la marche : quelles localisations traiter en plus ?",
    ["Paumes, plantes et visage"],
    ["Vésiculopustules", "Agitation nocturne"],
    "Localisations",
    "Le cuir chevelu peut aussi être atteint.",
    ("CEDEF · Dermatologie, référentiel du Collège des enseignants en dermatologie de France, item 171 Gale et pédiculose", "https://www.sfdermato.org"), saisie=unique("+Paumes, plantes et visage", "Ongles, cils et conjonctives", "Coudes, genoux et sacrum", "Lèvres, langue et palais")))
C(Carte("v71-171-11", "171-12", "prises-en-charge", "Tous le même soir", "unique", 4,
    "Gale commune : à quel moment traiter les personnes du foyer ?",
    ["Traitement simultané"],
    ["Même sans démangeaison", "À refaire vers J8"],
    "Moment",
    "Le linge des trois derniers jours est traité en même temps.",
    ("HCSP · Recommandations relatives à la conduite à tenir devant un cas de gale (2012)", "https://www.hcsp.fr"), saisie=unique("+Traitement simultané", "Traitement l’un après l’autre", "Traitement des seuls malades", "Traitement après prurigo")))
C(Carte("v71-171-12", "171-12", "prises-en-charge", "Une épidémie en maison de retraite", "unique", 5,
    "Gale hyperkératosique en EHPAD : jusqu’où étendre le traitement ?",
    ["Résidents, soignants et visiteurs"],
    ["Très contagieuse", "Isolement contact"],
    "Étendue",
    "Des milliers d’acariens rendent un contact bref suffisant.",
    ("HCSP · Recommandations relatives à la conduite à tenir devant un cas de gale (2012)", "https://www.hcsp.fr"), saisie=unique("+Résidents, soignants et visiteurs", "Le seul voisin de chambre", "La famille proche seulement", "Le médecin traitant seul")))
