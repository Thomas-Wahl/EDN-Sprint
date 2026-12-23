"""Item 160 · Tétanos."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

PILLY = ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com")
HCSP = ("HCSP · Prévention du tétanos après une plaie, conduite à tenir, 2013 ; calendrier vaccinal 2026", "https://www.hcsp.fr")
SPF = ("Santé publique France · Tétanos, données de surveillance", "https://www.santepubliquefrance.fr")

LOT = Lot(items=[160], theme={160: "infectio"}, icone={160: "microbe"}, etiquette={160: "Tétanos"})
C = LOT.cartes.append

C(Carte("teta-meca", "160-01", "mecanismes", "Mécanisme du tétanos", "order", 2,
    "Classe les étapes physiopathologiques du tétanos.",
    ["Spores dans la plaie, germination, tétanospasmine, migration nerveuse, blocage des inhibitions"],
    ["Toxi-infection", "Clostridium tetani"],
    "Mécanisme",
    "Les spores de Clostridium tetani (bacille à Gram positif anaérobie strict, tellurique) germent dans une plaie anaérobie ; la bactérie reste locale et produit la tétanospasmine, qui migre par voie axonale rétrograde jusqu’à la moelle et au tronc cérébral, où elle bloque la libération des neurotransmetteurs inhibiteurs (GABA, glycine) : contractures permanentes et spasmes paroxystiques.",
    PILLY, saisie=ordre("Spores introduites dans une plaie", "Germination en anaérobiose", "Production de tétanospasmine", "Migration axonale rétrograde", "Blocage des interneurones inhibiteurs")))
C(Carte("teta-immunite", "160-01", "mecanismes", "Tétanos non immunisant", "truefalse", 2,
    "Tétanos et immunité : vrai ou faux ?",
    ["Maladie non immunisante, vacciner après guérison ; protection par anticorps antitoxine"],
    ["Anatoxine", "Pas de contagion"],
    "Immunité",
    "La quantité de toxine nécessaire pour être pathogène est trop faible pour immuniser : le tétanos n’est pas immunisant et le malade doit être vacciné après la guérison. La protection repose sur les anticorps antitoxine induits par l’anatoxine tétanique (vaccin). Le tétanos n’est pas contagieux d’une personne à l’autre.",
    PILLY, saisie=vrai_faux("V Le tétanos n’est pas immunisant | Le tétanos guéri immunise à vie", "V Le malade est vacciné après la guérison | Le malade n’a pas besoin d’être vacciné après la guérison", "F Le tétanos se transmet d’homme à homme | Le tétanos ne se transmet pas d’homme à homme", "V Le vaccin est une anatoxine | Le vaccin est un virus vivant atténué")))
C(Carte("teta-contamination", "160-02", "etiologies", "Portes d’entrée du tétanos", "multi", 1,
    "Portes d’entrée du tétanos ?",
    ["Plaie souillée de terre, piqûre végétale, morsure, ulcère chronique, injection"],
    ["Souvent banale", "Tellurique"],
    "Porte d’entrée",
    "Contamination par souillure tellurique d’une effraction cutanée, souvent minime et négligée : plaie de jardinage, piqûre d’épine ou de rosier, écharde, morsure, ulcère de jambe chronique, gangrène, injection (toxicomanie) ; dans les pays à faible couverture vaccinale : tétanos néonatal (cordon) et post-abortum. Une porte d’entrée n’est pas retrouvée dans environ 20 % des cas.",
    PILLY, saisie=multiple("+Piqûre de rosier en jardinant", "+Ulcère de jambe chronique", "+Morsure animale", "Plaie propre de cuisine", "Transmission aérienne", "Contact avec un malade")))
C(Carte("teta-epid", "160-02", "sante-publique", "Tétanos en France", "single", 2,
    "Profil typique d’un cas de tétanos en France ?",
    ["Femme âgée mal vaccinée, plaie de jardinage"],
    ["Une dizaine de cas par an", "Rappels oubliés"],
    "Terrain",
    "Une dizaine de cas par an en France, surtout chez des personnes âgées (souvent des femmes de plus de 70 ans, qui n’ont pas bénéficié des rappels militaires) non ou mal vaccinées, après une plaie minime (jardinage). La létalité reste d’environ 30 %. Maladie à déclaration obligatoire.",
    SPF, saisie=unique("+Femme âgée mal vaccinée, plaie de jardinage", "Nourrisson vacciné", "Adulte jeune vacciné, plaie chirurgicale", "Soignant après une piqûre d’aiguille")))
C(Carte("teta-calendrier", "160-03", "sante-publique", "Calendrier vaccinal antitétanique", "match", 1,
    "Associe chaque âge à la vaccination antitétanique prévue.",
    ["Primovaccination 2 et 4 mois, rappel 11 mois ; 6 ans, 11-13 ans ; 25, 45, 65 ans puis tous les 10 ans"],
    ["Calendrier 2025", "Après 65 ans"],
    "Calendrier",
    "Vaccination antitétanique (associée à diphtérie, poliomyélite, coqueluche) : primovaccination à 2 et 4 mois, rappel à 11 mois ; rappels à 6 ans, entre 11 et 13 ans, puis à 25, 45 et 65 ans, et tous les 10 ans après 65 ans.",
    HCSP, saisie=appariement(("Nourrisson", "2 et 4 mois, rappel à 11 mois"), ("Enfant et adolescent", "6 ans puis 11 à 13 ans"), ("Adulte", "25, 45 et 65 ans"), ("Après 65 ans", "Tous les 10 ans"))))
C(Carte("teta-plaie", "160-03", "prises-en-charge", "Prophylaxie après une plaie", "match", 2,
    "Associe chaque situation à la prophylaxie antitétanique.",
    ["À jour : rien ; plaie mineure non à jour : rappel ; plaie majeure non à jour : rappel + immunoglobulines"],
    ["Statut vaccinal", "Type de plaie"],
    "Prophylaxie",
    "Après une plaie, outre les soins locaux (lavage, parage) : vaccination à jour selon le calendrier, aucune injection. Plaie mineure propre chez une personne non à jour : rappel vaccinal. Plaie majeure ou souillée de terre chez une personne non à jour : rappel et immunoglobulines humaines antitétaniques (250 UI) en un autre site. Personne non vaccinée ou statut inconnu : immunoglobulines pour une plaie à risque et mise à jour complète de la vaccination.",
    HCSP, saisie=appariement(("Plaie souillée, vaccination à jour", "Aucune injection"), ("Plaie mineure propre, non à jour", "Rappel vaccinal"), ("Plaie souillée, non à jour", "Rappel et immunoglobulines"))))
C(Carte("teta-plaie-cas", "160-03", "prises-en-charge", "Cas clinique de plaie", "single", 2,
    "Sujet âgé, plaie souillée, dernier rappel il y a {25-40} ans : conduite ?",
    ["Rappel vaccinal et immunoglobulines antitétaniques"],
    ["Non à jour", "Deux sites"],
    "Conduite",
    "Plaie à risque tétanigène chez une personne non à jour : soins locaux, rappel du vaccin (dTcaP) et immunoglobulines humaines antitétaniques 250 UI dans un autre site, puis compléter le calendrier selon l’âge. Les antibiotiques ne remplacent pas cette prophylaxie.",
    HCSP, saisie=unique("+Rappel et immunoglobulines", "Antibiothérapie", "Simple désinfection", "Sérologie antitétanique")))
C(Carte("teta-prevention", "160-03", "prises-en-charge", "Prévention du tétanos", "truefalse", 1,
    "Prévention du tétanos : vrai ou faux ?",
    ["Vaccination à vie, soins de plaie, immunoglobulines selon le risque ; pas de sérologie"],
    ["Seule prévention efficace", "Profession à risque"],
    "Prévention",
    "La vaccination est la seule prévention efficace ; elle doit être entretenue toute la vie. Toute plaie impose de vérifier le statut vaccinal (carnet), de nettoyer et parer la plaie, et d’administrer rappel et immunoglobulines selon la situation. La sérologie n’a pas sa place en urgence.",
    HCSP, saisie=vrai_faux("V Toute plaie impose de vérifier le statut vaccinal | Seules les plaies profondes imposent de vérifier le statut vaccinal", "F Une sérologie guide la conduite en urgence", "V Le parage de la plaie fait partie de la prévention | Le parage de la plaie est inutile", "F Un tétanos guéri dispense de vaccination | Un tétanos guéri impose une vaccination")))
C(Carte("teta-trismus", "160-04", "signes", "Premier signe du tétanos", "single", 1,
    "Premier signe habituel du tétanos ?",
    ["Trismus"],
    ["Mâchoire serrée", "Indolore, permanent"],
    "Signe inaugural",
    "Le trismus (contracture permanente et bilatérale des masséters, empêchant l’ouverture de la bouche) est le premier signe dans la grande majorité des cas, après une incubation d’environ 7 à 21 jours. Signe de l’abaisse-langue captif : le patient mord l’abaisse-langue au lieu de le recracher.",
    PILLY, saisie=unique("+Trismus", "Fièvre élevée", "Paralysie flasque", "Éruption cutanée")))
C(Carte("teta-signes", "160-04", "signes", "Signes du tétanos généralisé", "multi", 1,
    "Signes devant faire suspecter un tétanos ?",
    ["Trismus, rire sardonique, contractures, opisthotonos, spasmes, conscience normale"],
    ["Sans fièvre au début", "Diagnostic clinique"],
    "Tétanos",
    "Tétanos généralisé : trismus, faciès sardonique, contractures permanentes et douloureuses s’étendant au cou, au tronc (opisthotonos), à l’abdomen et aux membres, paroxysmes de spasmes déclenchés par les stimuli (bruit, lumière, toucher), avec conscience conservée et sans fièvre au début. Complications : spasme laryngé, détresse respiratoire, dysautonomie. Diagnostic clinique.",
    PILLY, saisie=multiple("+Trismus", "+Rire sardonique", "+Opisthotonos", "+Spasmes déclenchés par le bruit", "+Conscience conservée", "Coma inaugural", "Paralysie flasque ascendante")))
C(Carte("teta-diag", "160-04", "signes", "Diagnostic du tétanos", "truefalse", 2,
    "Diagnostic du tétanos : vrai ou faux ?",
    ["Clinique ; porte d’entrée parfois minime ; pas d’examen de confirmation"],
    ["Abaisse-langue captif", "Statut vaccinal"],
    "Diagnostic",
    "Le diagnostic est clinique : trismus et contractures chez un patient non ou mal vacciné, avec une porte d’entrée souvent minime ou absente. Aucun examen ne le confirme (culture de la plaie rarement positive, sérologie inutile). Diagnostics différentiels du trismus : cause dentaire ou amygdalienne (phlegmon), syndrome malin des neuroleptiques, hypocalcémie, intoxication à la strychnine.",
    PILLY, saisie=vrai_faux("V Le diagnostic est clinique | Le diagnostic repose sur la sérologie", "F Une hémoculture positive est nécessaire | Aucun examen biologique n’est nécessaire au diagnostic", "V La porte d’entrée peut être minime | La porte d’entrée est évidente", "V Un phlegmon péri-amygdalien donne aussi un trismus | Le trismus est spécifique du tétanos")))
C(Carte("teta-ttt", "160-04", "prises-en-charge", "Prise en charge du tétanos déclaré", "multi", 2,
    "Prise en charge d’un tétanos généralisé ?",
    ["Réanimation, parage de la porte d’entrée, métronidazole, immunoglobulines, benzodiazépines, vaccination"],
    ["Isolement sensoriel", "Ventilation"],
    "Traitement",
    "Hospitalisation en réanimation, au calme : parage de la porte d’entrée, métronidazole, immunoglobulines antitétaniques, benzodiazépines contre les contractures, curarisation et ventilation mécanique si besoin, prise en charge de la dysautonomie, nutrition, prévention des complications de décubitus ; vaccination à la sortie (maladie non immunisante). Déclaration obligatoire.",
    PILLY, saisie=multiple("+Réanimation", "+Parage de la porte d’entrée", "+Immunoglobulines antitétaniques", "+Benzodiazépines", "+Vaccination à la guérison", "Corticothérapie", "Antiviral")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "teta-trismus": "edn-160-04-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("teta-v-plaie", "160-03", "prises-en-charge", "Prévention du tétanos après plaie", "single", 6,
    "Adulte, plaie souillée profonde, dernier rappel antitétanique il y a 25 ans. Conduite ?",
    ["Rappel et immunoglobulines"],
    ["Vaccin", "Sérothérapie", "Risque majeur"],
    "Non à jour",
    "Prévention du tétanos : vaccination (calendrier : primovaccination, rappels à 25, 45, 65 ans puis tous les 10 ans), soins de la plaie. Plaie à risque majeur chez un sujet non à jour : vaccin et immunoglobulines antitétaniques en des sites différents ; la maladie n’est pas immunisante.",
    HCSP, saisie=unique("+Rappel et immunoglobulines", "Vaccination différée d’un mois", "Antibiothérapie préventive par pénicilline", "Rien à faire")))
C(Carte("teta-v-opist", "160-04", "signes", "Signes du tétanos", "single", 6,
    "Trismus, rire sardonique, contractures douloureuses, conscience normale ?",
    ["Tétanos"],
    ["Toxine", "Plaie", "Mâchoire"],
    "Contractures",
    "Tétanos : trismus (premier signe), rire sardonique, contractures douloureuses généralisées (opisthotonos), paroxysmes déclenchés par les stimuli, conscience normale, apyrexie fréquente, dysautonomie. Porte d’entrée parfois minime. Diagnostic clinique.",
    PILLY, saisie=unique("+Tétanos", "Méningite", "Rage", "Hypocalcémie")))
C(Carte("teta-w-prev1", "160-03", "prises-en-charge", "Prévention", "single", 6,
    "Plaie mineure propre, dernier rappel il y a 8 ans chez un adulte : conduite ?",
    ["Rien de plus"],
    ["Rappel récent", "Calendrier", "Protection"],
    "Statut à jour",
    "Prévention du tétanos après plaie : selon le type de plaie (mineure propre, majeure ou souillée) et le statut vaccinal. À jour = dernière dose depuis moins de 20 ans avant 65 ans, moins de 10 ans à partir de 65 ans : aucune injection, même pour une plaie majeure ou souillée. Non à jour : vaccin seul si plaie mineure, vaccin et immunoglobulines si plaie majeure ou souillée (HCSP 2013).",
    HCSP, saisie=unique("+Rien de plus", "Immunoglobulines", "Rappel et immunoglobulines", "Antibiothérapie préventive par pénicilline")))
C(Carte("teta-w-prev2", "160-03", "prises-en-charge", "Prévention", "single", 6,
    "Plaie souillée, vaccination incomplète ou inconnue : conduite ?",
    ["Vaccin et immunoglobulines"],
    ["Sérovaccination", "Deux sites", "Mise à jour"],
    "Statut non à jour",
    "Plaie majeure ou souillée chez un sujet non à jour (ou statut inconnu) : immunoglobulines antitétaniques humaines (250 UI) et vaccination en deux sites différents, puis mise à jour du schéma vaccinal ; parage soigneux de la plaie.",
    HCSP, saisie=unique("+Vaccin et immunoglobulines", "Rappel vaccinal isolé", "Immunoglobulines sans vaccin", "Surveillance de la plaie à 48 heures")))
C(Carte("teta-w-prev3", "160-03", "sante-publique", "Prévention", "single", 6,
    "Tétanos guéri : immunité acquise ?",
    ["Non, vacciner"],
    ["Toxine", "Doses infimes", "Pas d’anticorps"],
    "Piège",
    "Le tétanos ne confère pas d’immunité (doses de toxine trop faibles pour être immunogènes) : tout patient guéri doit être vacciné. Seule la vaccination protège ; l’immunité collective n’existe pas (pas de transmission interhumaine).",
    PILLY, saisie=unique("+Non, vacciner", "Oui, à vie", "Oui, pendant 10 ans", "Non, isoler le patient")))
C(Carte("teta-w-prev4", "160-03", "seuils", "Prévention", "single", 6,
    "Adulte de plus de 65 ans : intervalle des rappels dTcaP ?",
    ["10 ans"],
    ["Calendrier", "Sujet âgé", "Rappel"],
    "Rythme",
    "Rappels dTcaP de l’adulte : 25, 45, 65 ans, puis tous les 10 ans à partir de 65 ans (immunosénescence). En France, le tétanos touche surtout des personnes âgées mal vaccinées, souvent des femmes, après une plaie de jardinage.",
    HCSP, saisie=unique("+10 ans", "20 ans", "15 ans (dès 65 ans)", "Un rappel unique à 65 ans")))
C(Carte("teta-w-sig1", "160-04", "signes", "Signes cliniques", "single", 6,
    "Tétanos généralisé : contracture faciale donnant un rictus permanent ?",
    ["Rire sardonique"],
    ["Faciès", "Commissures", "Phase d’état"],
    "Signe facial",
    "Tétanos généralisé : trismus (contracture des masséters) inaugural, puis rire sardonique, contractures généralisées douloureuses (opisthotonos), paroxysmes déclenchés par les stimuli, conscience normale, apyrexie initiale ; dysautonomie et spasmes laryngés graves.",
    PILLY, saisie=unique("+Rire sardonique", "Paralysie faciale", "Ptosis", "Strabisme convergent par atteinte du VI")))
C(Carte("teta-w-sig2", "160-04", "signes", "Signes cliniques", "single", 6,
    "Tétanos : état de conscience pendant les contractures ?",
    ["Conservée"],
    ["Lucidité", "Douleur", "Spasmes"],
    "Piège",
    "Au cours du tétanos, la conscience est conservée : les contractures et les paroxysmes sont donc très douloureux et angoissants (sédation nécessaire en réanimation).",
    PILLY, saisie=unique("+Conservée", "Coma profond", "Confusion fébrile", "Crises convulsives généralisées avec perte de connaissance")))
C(Carte("teta-w-sig3", "160-04", "signes", "Signes cliniques", "single", 6,
    "Tétanos : test de l’abaisse-langue captif, signification ?",
    ["Contracture réflexe des masséters"],
    ["Morsure", "Pharynx", "Réflexe"],
    "Signe clinique",
    "Signe de l’abaisse-langue captif : l’abaisse-langue introduit dans la bouche est mordu par contracture réflexe des masséters (au lieu d’un réflexe nauséeux) ; très évocateur de tétanos débutant.",
    PILLY, saisie=unique("+Contracture réflexe des masséters", "Réflexe nauséeux normal", "Paralysie faciale", "Abolition du cornéen")))
C(Carte("teta-w-cont1", "160-02", "germes", "Contamination", "single", 6,
    "Tétanos : réservoir de Clostridium tetani ?",
    ["Sol"],
    ["Spores", "Tellurique", "Ubiquitaire"],
    "Origine",
    "Clostridium tetani : bacille anaérobie strict sporulé, tellurique (sol, déjections animales), ubiquitaire. Contamination par une plaie souillée (jardinage, piqûre, morsure), plaie chronique, chirurgie ; la toxine tétanospasmine bloque l’inhibition des motoneurones.",
    PILLY, saisie=unique("+Sol", "Eau de mer", "Air", "Contact entre humains")))
C(Carte("teta-w-cont2", "160-02", "etiologies", "Contamination", "single", 6,
    "Tétanos : porte d’entrée souvent négligée chez le sujet âgé ?",
    ["Ulcère de jambe"],
    ["Plaie chronique", "Anaérobiose", "Souillure"],
    "Porte d’entrée chronique",
    "Portes d’entrée : plaies minimes (épine, écharde), plaies souillées, morsures, ulcères de jambe et plaies chroniques, injections (usagers de drogue), ombilic (tétanos néonatal dans les pays sans vaccination). Pas de transmission interhumaine.",
    PILLY, saisie=unique("+Ulcère de jambe", "Contact avec un malade", "Toux", "Repas contaminé par la terre")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("teta-x-sg1", "160-04", "signes", "Tétanos", "truefalse", 5,
    "Tétanos : vrai ou faux ?",
    ["Vrai"],
    ["Incubation", "Culture", "Premier signe"],
    "Diagnostic",
    "Le tétanos survient après une incubation d’environ 7 à 21 jours ; le trismus, contracture des masséters empêchant l’ouverture de la bouche, est le premier signe dans la grande majorité des cas. Le diagnostic est clinique, la culture de la plaie est rarement positive.",
    PILLY, saisie=vrai_faux("V L’incubation est d’environ 7 à 21 jours | L’incubation est de quelques heures",
                         "V La culture de la plaie est rarement positive | La culture de la plaie confirme le diagnostic",
                         "V Le trismus est le premier signe habituel | L’opisthotonos est le premier signe habituel")))
C(Carte("teta-x-sg2", "160-04", "signes", "Signe de l’abaisse-langue captif", "single", 5,
    "Signe de l’abaisse-langue captif positif : réaction observée ?",
    ["Le patient mord l’abaisse-langue"],
    ["Pharynx", "Réflexe", "Masséters"],
    "Sémiologie",
    "Signe de l’abaisse-langue captif : au contact de la paroi pharyngée, le patient mord l’abaisse-langue au lieu de le recracher (contracture réflexe des masséters) ; très évocateur de tétanos débutant.",
    PILLY, saisie=unique("+Le patient mord l’abaisse-langue", "Nausée réflexe", "Toux réflexe", "Ouverture de la bouche")))
C(Carte("teta-x-sg3", "160-04", "maladies", "Diagnostic différentiel du tétanos", "single", 5,
    "Contractures généralisées et hyperthermie sous halopéridol : diagnostic différentiel ?",
    ["Syndrome malin des neuroleptiques"],
    ["Antipsychotique", "Rigidité", "CPK"],
    "Différentiel",
    "Diagnostics différentiels du tétanos : syndrome malin des neuroleptiques (rigidité, hyperthermie, troubles de conscience), dystonie aiguë aux neuroleptiques, hypocalcémie (tétanie), rage, méningite, cause dentaire du trismus.",
    PILLY, saisie=unique("+Syndrome malin des neuroleptiques", "Tétanie hypocalcémique", "Myasthénie", "Guillain-Barré")))
C(Carte("teta-x-pc1", "160-04", "prises-en-charge", "Tétanos généralisé", "multi", 5,
    "Tétanos généralisé : mesures de réanimation ?",
    ["Ventilation mécanique si besoin", "Prise en charge de la dysautonomie", "Prévention des complications de décubitus", "Benzodiazépines"],
    ["Respiration", "Instabilité", "Alitement"],
    "Réanimation",
    "Tétanos généralisé : réanimation, ventilation mécanique si besoin, benzodiazépines et curares contre les contractures, prise en charge de la dysautonomie, prévention des complications de décubitus, parage de la porte d’entrée, métronidazole, immunoglobulines, vaccination.",
    PILLY, saisie=multiple("+Ventilation mécanique si besoin", "+Prise en charge de la dysautonomie", "+Prévention des complications de décubitus", "Curares en bolus répétés sans sédation", "Corticoïdes à forte dose", "Saignée")))
C(Carte("teta-x-ct1", "160-02", "mecanismes", "Physiopathologie du tétanos", "truefalse", 5,
    "Clostridium tetani : vrai ou faux ?",
    ["Vrai"],
    ["Spores", "Toxine", "Neurone"],
    "Physiopathologie",
    "Clostridium tetani est un bacille anaérobie strict sporulé du sol ; la contamination se fait par souillure tellurique d’une effraction cutanée, même minime. La toxine tétanospasmine bloque l’inhibition des motoneurones (contractures).",
    PILLY, saisie=vrai_faux("V C’est un bacille anaérobie strict sporulé | C’est un coque aérobie non sporulé",
                         "V La tétanospasmine bloque l’inhibition des motoneurones | La tétanospasmine bloque la jonction neuromusculaire",
                         "V Une plaie minime peut suffire | Une plaie profonde est nécessaire")))
C(Carte("teta-x-ct2", "160-02", "sante-publique", "Épidémiologie du tétanos", "multi", 5,
    "Tétanos en France : caractéristiques épidémiologiques ?",
    ["Une dizaine de cas par an", "Personnes âgées", "Maladie à déclaration obligatoire", "Létalité d’environ 30 %"],
    ["Incidence", "Âge", "Signalement", "Mortalité"],
    "Épidémiologie",
    "Tétanos en France : une dizaine de cas par an, surtout chez des personnes âgées mal vaccinées (souvent des femmes, qui n’ont pas bénéficié des rappels militaires), maladie à déclaration obligatoire ; la létalité reste d’environ 30 %. Une porte d’entrée n’est pas retrouvée dans environ 20 % des cas.",
    SPF, saisie=multiple("+Une dizaine de cas par an", "+Personnes âgées", "Maladie sans déclaration", "+Létalité d’environ 30 %", "Transmission interhumaine", "Épidémies hivernales")))
C(Carte("teta-x-ct3", "160-02", "etiologies", "Contamination tétanique", "single", 5,
    "Tétanos néonatal : contexte de survenue ?",
    ["Faible couverture vaccinale"],
    ["Mère", "Cordon", "Pays"],
    "Formes",
    "Le tétanos néonatal (infection du cordon chez un nouveau-né de mère non vaccinée) et le tétanos post-abortum surviennent surtout dans les pays à faible couverture vaccinale.",
    SPF, saisie=unique("+Faible couverture vaccinale", "Allaitement maternel", "Césarienne programmée", "Grande prématurité")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("teta-d-mec1", "160-01", "maladies", "Toxine tétanique", "single", 4,
    "Toxine tétanique : neurotransmetteurs dont elle bloque la libération ?",
    ["Inhibiteurs (glycine, GABA)"],
    ["Moelle", "Interneurones"],
    "Cible",
    "Tétanos : les spores de Clostridium tetani (bacille à Gram positif anaérobie strict, tellurique) germent dans une plaie ; la bactérie reste locale et produit la tétanospasmine, qui migre par voie axonale rétrograde jusqu’à la moelle, où elle bloque la libération des neurotransmetteurs inhibiteurs (glycine, GABA) : contractures, spasmes. La quantité de toxine nécessaire pour être pathogène est trop faible pour immuniser : vacciner après un tétanos.",
    PILLY, saisie=unique("+Inhibiteurs (glycine, GABA)", "Acétylcholine à la jonction", "Dopamine du striatum", "Noradrénaline sympathique")))
C(Carte("teta-d-mec2", "160-01", "maladies", "Immunité après tétanos", "single", 5,
    "Après guérison d’un tétanos : immunité ?",
    ["Non, vacciner"],
    ["Toxine", "Quantité infime"],
    "Protection",
    "La dose de toxine pathogène est trop faible pour induire des anticorps : la maladie n’immunise pas, il faut vacciner.",
    PILLY, saisie=unique("+Non, vacciner", "Oui, pour dix ans", "Oui, à vie", "Non, sérum chaque année")))
C(Carte("teta-d-mec3", "160-01", "maladies", "Clostridium tetani", "single", 5,
    "Clostridium tetani : type de bactérie ?",
    ["Bacille Gram positif anaérobie strict"],
    ["Sporulé", "Tellurique"],
    "Respiration",
    "Bacille Gram positif anaérobie strict, sporulé, vivant dans le sol ; la bactérie reste locale, seule la toxine diffuse.",
    PILLY, saisie=unique("+Bacille Gram positif anaérobie strict", "Cocci Gram positif en chaînettes aérobie", "Bacille Gram négatif aérobie", "Spirochète microaérophile")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("teta-r3-tri1", "160-04", "signes", "Tétanos : premier signe", "unique", 2,
    "Tétanos : premier signe dans la grande majorité des cas ?",
    ["Trismus"],
    ["Toxine", "Muscle"],
    "Premier signe",
    "Tétanos : le trismus (contracture des masséters empêchant l’ouverture de la bouche) est le premier signe dans la grande majorité des cas ; puis contractures douloureuses généralisées (opisthotonos, faciès sardonique) avec paroxysmes déclenchés par les stimuli ; test de l’abaisse-langue captif très évocateur de tétanos débutant.",
    PILLY, saisie=unique("+Trismus", "Opisthotonos", "Dysphagie", "Spasme laryngé")))

# --- questions nouvelles v69 ---
C(Carte("v69-160-01", "160-03", "seuils", "Dose d’immunoglobulines", "unique", 6,
    "Immunoglobulines antitétaniques après une plaie : quelle dose ?",
    ["250 UI"],
    ["Voie intramusculaire", "Adulte et enfant"],
    "Même dose à tout âge",
    "Les immunoglobulines humaines antitétaniques se donnent en IM à 250 UI, quel que soit l’âge, dans un site différent du vaccin.",
    ("HCSP · Prévention du tétanos après une plaie, conduite à tenir, 2013 ; calendrier vaccinal 2026", "https://www.hcsp.fr"), saisie=unique("+250 UI", "25 UI", "2 500 UI", "10 000 UI")))
C(Carte("v69-160-02", "160-03", "prises-en-charge", "Vaccin et immunoglobulines ensemble", "unique", 4,
    "Vaccin et immunoglobulines antitétaniques le même jour : comment les injecter ?",
    ["En deux sites différents"],
    ["Plaie à haut risque", "Protection immédiate et durable"],
    "Éviter la neutralisation",
    "Le vaccin et les immunoglobulines sont faits le même jour, avec deux seringues et deux sites : sinon les anticorps neutralisent l’antigène.",
    ("HCSP · Prévention du tétanos après une plaie, conduite à tenir, 2013 ; calendrier vaccinal 2026", "https://www.hcsp.fr"), saisie=unique("+En deux sites différents", "Dans la même seringue", "À un mois d’écart", "Au même point")))
C(Carte("v69-160-03", "160-03", "sante-publique", "Pas de protection de groupe", "unique", 6,
    "Pourquoi le vaccin antitétanique ne protège-t-il que la personne vaccinée ?",
    ["Aucune contagion entre humains"],
    ["Spores du sol", "Vaccination individuelle"],
    "Pas d’effet collectif",
    "Le tétanos vient des spores du sol et ne se transmet pas d’une personne à l’autre : il n’existe pas d’immunité de groupe, chacun doit être à jour.",
    ("HCSP · Prévention du tétanos après une plaie, conduite à tenir, 2013 ; calendrier vaccinal 2026", "https://www.hcsp.fr"), saisie=unique("+Aucune contagion entre humains", "Virus trop variable", "Vaccin peu efficace", "Immunité de quelques jours")))
C(Carte("v69-160-04", "160-03", "medicaments", "Contenu du vaccin", "unique", 3,
    "Vaccin antitétanique : que contient-il ?",
    ["Anatoxine"],
    ["Toxine rendue inoffensive", "Grossesse possible"],
    "Poison désarmé",
    "La toxine est inactivée mais garde son pouvoir vaccinal : aucun risque de maladie, vaccination possible chez l’immunodéprimé et la femme enceinte.",
    ("HCSP · Prévention du tétanos après une plaie, conduite à tenir, 2013 ; calendrier vaccinal 2026", "https://www.hcsp.fr"), saisie=unique("+Anatoxine", "Bactérie vivante", "Anticorps", "ARN messager")))
C(Carte("v69-160-05", "160-03", "sante-publique", "Tétanos néonatal", "unique", 5,
    "Tétanos du nouveau-né : quelle mesure le prévient ?",
    ["Vaccination de la mère"],
    ["Pays à faibles ressources", "Section du cordon"],
    "Anticorps transplacentaires",
    "Les anticorps maternels passent le placenta : vacciner la femme enceinte et couper le cordon proprement évitent le tétanos ombilical.",
    ("HCSP · Prévention du tétanos après une plaie, conduite à tenir, 2013 ; calendrier vaccinal 2026", "https://www.hcsp.fr"), saisie=unique("+Vaccination de la mère", "Vaccination à la naissance", "Allaitement prolongé", "Vitamine K")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-160-01", "160-02", "mecanismes", "Tétanos", "unique", 5,
    "Forme de Clostridium tetani qui résiste des années dans la terre ?",
    ["Spore"],
    ["Anaérobie", "Ébullition insuffisante"],
    "Mécanisme",
    "Les spores survivent dans le sol et les fèces animales, germent en anaérobiose.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Spore", "Toxine", "Forme végétative", "Kyste")))
C(Carte("v70-160-02", "160-02", "etiologies", "Tétanos", "unique", 5,
    "Plaie à haut risque tétanique ?",
    ["Écrasement souillé de terre"],
    ["Tissu dévitalisé", "Corps étranger"],
    "Étiologie",
    "Plaies pénétrantes, souillées, écrasées, avec corps étranger ou soins tardifs.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Écrasement souillé de terre", "Coupure nette lavée", "Brûlure solaire", "Égratignure propre")))
C(Carte("v70-160-03", "160-02", "sante-publique", "Tétanos", "unique", 5,
    "Tétanos en France : à déclarer ?",
    ["Oui, obligatoire"],
    ["Moins de 10 cas par an", "Santé publique France"],
    "Principe",
    "Maladie à déclaration obligatoire, malgré l’absence de contagion.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Oui, obligatoire", "Oui, si décès", "Non, maladie rare", "Non, maladie non contagieuse")))
C(Carte("v70-160-04", "160-03", "medicaments", "Tétanos", "unique", 5,
    "Immunoglobulines antitétaniques : voie ?",
    ["Intramusculaire"],
    ["Site différent du vaccin", "250 UI"],
    "Traitement",
    "250 UI en IM, dans un membre différent de celui du vaccin.",
    ("HCSP · Prévention du tétanos après une plaie, conduite à tenir, 2013 ; calendrier vaccinal 2026", "https://www.hcsp.fr"), saisie=unique("+Intramusculaire", "Intra-articulaire", "Intradermique", "Inhalée")))
C(Carte("v70-160-05", "160-03", "seuils", "Tétanos", "unique", 5,
    "Sujet de 70 ans, plaie souillée : revacciner si le dernier rappel dépasse ?",
    ["10 ans"],
    ["Âge avancé", "Rappel anticipé"],
    "Durée",
    "À jour si la dernière dose date de moins de 10 ans dès 65 ans, de moins de 20 ans avant. Au-delà : vaccin et immunoglobulines (HCSP 2013).",
    ("HCSP · Prévention du tétanos après une plaie, conduite à tenir, 2013 ; calendrier vaccinal 2026", "https://www.hcsp.fr"), saisie=unique("+10 ans", "1 an", "5 ans", "20 ans")))
C(Carte("v70-160-06", "160-03", "seuils", "Tétanos", "unique", 5,
    "Plaie à haut risque à 40 ans : revacciner si le dernier rappel dépasse ?",
    ["20 ans"],
    ["Moins de 65 ans", "Sans immunoglobulines si à jour"],
    "Durée",
    "Avant 65 ans : à jour si la dernière dose date de moins de 20 ans, aucune injection. Au-delà : vaccin et immunoglobulines (HCSP 2013).",
    ("HCSP · Prévention du tétanos après une plaie, conduite à tenir, 2013 ; calendrier vaccinal 2026", "https://www.hcsp.fr"), saisie=unique("+20 ans", "1 an", "5 ans", "10 ans")))
C(Carte("v70-160-07", "160-03", "prises-en-charge", "Tétanos", "unique", 4,
    "Plaie souillée : premier geste avant tout vaccin ?",
    ["Lavage et parage"],
    ["Corps étrangers", "Eau et savon"],
    "Vaccination",
    "Éliminer tissus dévitalisés et corps étrangers réduit l’anaérobiose.",
    ("HCSP · Prévention du tétanos après une plaie, conduite à tenir, 2013 ; calendrier vaccinal 2026", "https://www.hcsp.fr"), saisie=unique("+Lavage et parage", "Suture immédiate", "Colle biologique", "Pansement occlusif")))
C(Carte("v70-160-08", "160-03", "biologie", "Tétanos", "unique", 5,
    "Statut vaccinal inconnu aux urgences : quel test rapide ?",
    ["Tétanos Quick Stick"],
    ["Sang capillaire", "Anticorps protecteurs"],
    "Vaccination",
    "Il détecte les anticorps antitétaniques protecteurs et évite des immunoglobulines inutiles.",
    ("HCSP · Prévention du tétanos après une plaie, conduite à tenir, 2013 ; calendrier vaccinal 2026", "https://www.hcsp.fr"), saisie=unique("+Tétanos Quick Stick", "TDR streptocoque", "IDR", "QuantiFERON")))
C(Carte("v70-160-09", "160-03", "medicaments", "Tétanos", "unique", 5,
    "Personne jamais vaccinée, plaie traitée : suite du schéma ?",
    ["Compléter la primovaccination"],
    ["Deux doses à 2 mois, puis 8-12 mois", "Rendez-vous"],
    "Traitement",
    "Une dose isolée ne suffit pas : 3 doses (M0, M2, M8-12).",
    ("HCSP · Prévention du tétanos après une plaie, conduite à tenir, 2013 ; calendrier vaccinal 2026", "https://www.hcsp.fr"), saisie=unique("+Compléter la primovaccination", "Rien de plus", "Un rappel à 10 ans", "Immunoglobulines mensuelles")))
C(Carte("v70-160-10", "160-03", "medicaments", "Tétanos", "unique", 5,
    "Antibiotique prophylactique devant une plaie à risque : remplace-t-il le vaccin ?",
    ["Non, sans action sur la toxine"],
    ["Rappel nécessaire", "Seule l’immunité protège"],
    "Principe",
    "L’antibiotique n’agit pas sur la toxine : seule l’immunité protège.",
    ("HCSP · Prévention du tétanos après une plaie, conduite à tenir, 2013 ; calendrier vaccinal 2026", "https://www.hcsp.fr"), saisie=unique("+Non, sans action sur la toxine", "Non, sauf en intraveineux", "Oui, pendant 7 jours", "Oui, si plaie lavée")))
C(Carte("v70-160-11", "160-03", "mecanismes", "Tétanos", "unique", 5,
    "Plaie à risque, vaccin et sérothérapie faits : lequel protège tout de suite ?",
    ["La sérothérapie"],
    ["Immunité passive", "Durée brève"],
    "Vaccination",
    "Immunité passive immédiate mais brève ; le vaccin assure le relais durable.",
    ("HCSP · Prévention du tétanos après une plaie, conduite à tenir, 2013 ; calendrier vaccinal 2026", "https://www.hcsp.fr"), saisie=unique("+La sérothérapie", "Le vaccin", "L’antibiotique", "Aucun")))
C(Carte("v70-160-12", "160-04", "signes", "Tétanos", "unique", 5,
    "Corps arqué en arrière pendant un spasme : nom ?",
    ["Opisthotonos"],
    ["Muscles paravertébraux", "Paroxysme"],
    "Sémiologie",
    "Contracture dominant sur les extenseurs du tronc : corps en arc.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Opisthotonos", "Emprosthotonos", "Torticolis", "Camptocormie")))
C(Carte("v70-160-13", "160-04", "signes", "Tétanos", "unique", 5,
    "Quel stimulus déclenche les paroxysmes du tétanos ?",
    ["Bruit ou lumière"],
    ["Chambre calme et sombre", "Contact aussi"],
    "Sémiologie",
    "Bruit, lumière, contact déclenchent les spasmes : isolement sensoriel.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Bruit ou lumière", "Sommeil", "Repas chaud", "Sucre")))
C(Carte("v70-160-14", "160-04", "signes", "Tétanos", "unique", 5,
    "Tétanos : fièvre au début ?",
    ["Absente"],
    ["Conscience claire", "Tardive si complication"],
    "Sémiologie",
    "La fièvre manque au début ; élevée, elle fait penser au syndrome malin ou à une complication.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Absente", "Très élevée", "Récurrente", "Ondulante")))
C(Carte("v70-160-15", "160-04", "maladies", "Tétanos", "unique", 5,
    "Trismus fébrile unilatéral avec mal de gorge : diagnostic plutôt que tétanos ?",
    ["Phlegmon périamygdalien"],
    ["Voûtement du voile", "Luette déviée"],
    "Repère",
    "Un trismus fébrile est ORL ou dentaire jusqu’à preuve du contraire.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Phlegmon périamygdalien", "Tétanie", "Névralgie du trijumeau", "Botulisme")))
C(Carte("v70-160-16", "160-04", "etiologies", "Tétanos", "unique", 5,
    "Trismus d’un tétanos ou d’un médicament : lequel donne des contractures ?",
    ["Neuroleptique"],
    ["Métoclopramide aussi", "Dyskinésie aiguë"],
    "Étiologie",
    "La dyskinésie aiguë des neuroleptiques régresse sous anticholinergique.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Neuroleptique", "Antihistaminique H2", "Paracétamol", "Digoxine")))
C(Carte("v70-160-17", "160-04", "complications", "Tétanos", "unique", 5,
    "Tétanos : première cause de décès ?",
    ["Insuffisance respiratoire"],
    ["Laryngospasme", "Dysautonomie"],
    "Complication",
    "Laryngospasme, blocage thoracique, puis complications de réanimation et dysautonomie.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Insuffisance respiratoire", "Déshydratation", "Insuffisance rénale", "AVC")))
C(Carte("v70-160-18", "160-04", "maladies", "Tétanos", "unique", 5,
    "Contractures limitées au membre blessé : quelle forme de tétanos ?",
    ["Localisée"],
    ["Bon pronostic", "Peut s’étendre"],
    "Diagnostic",
    "Forme localisée, souvent d’évolution favorable, parfois inaugurale d’une forme généralisée.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Localisée", "Généralisée", "Céphalique", "Néonatale")))
C(Carte("v70-160-19", "160-04", "maladies", "Tétanos", "unique", 5,
    "Tétanos céphalique : quel nerf est paralysé ?",
    ["Facial"],
    ["Plaie de la tête", "Forme de Rose"],
    "Anatomie",
    "La plaie céphalique donne trismus et paralysie faciale périphérique (tétanos de Rose).",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Facial", "Trijumeau", "Vague", "Optique")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-160-20", "160-02", "mecanismes", "Tétanos", "unique", 4,
    "Tétanos : la maladie se transmet-elle d’une personne à l’autre ?",
    ["Non, jamais"],
    ["Pas d’isolement", "Germe tellurique"],
    "Principe",
    "Aucune transmission interhumaine : protection seulement individuelle.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Non, jamais", "Non, sauf par la toux", "Oui, par le sang", "Oui, par contact")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-160-21", "160-02", "sante-publique", "Tétanos", "unique", 7,
    "Homme de 45 ans : à quel rythme sont ses rappels antitétaniques ?",
    ["Tous les 20 ans"],
    ["Âges fixes", "25, 45, 65 ans"],
    "Durée",
    "Après 65 ans : tous les dix ans.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Tous les 20 ans", "Tous les 2 ans", "Tous les 3 ans", "Tous les 50 ans")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-160-22", "160-02", "sante-publique", "Tétanos", "unique", 7,
    "Tétanos guéri : quelle immunité laisse la maladie ?",
    ["Aucune"],
    ["Dose de toxine trop faible", "Vacciner le convalescent"],
    "Santé publique",
    "Première injection dès l’hospitalisation.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Aucune", "Définitive", "De 10 ans", "De 20 ans")))
C(Carte("v70-160-23", "160-02", "etiologies", "Tétanos", "unique", 7,
    "Tétanos : pourquoi les femmes âgées sont-elles les plus touchées en France ?",
    ["Moins de rappels que les hommes"],
    ["Service militaire", "Jardinage"],
    "Étiologie",
    "Vérifier le statut vaccinal à chaque plaie.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Moins de rappels que les hommes", "Peau plus fine que les hommes", "Déficit hormonal", "Vaccin moins efficace")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-160-24", "160-03", "mecanismes", "Tétanos", "unique", 7,
    "Spores de Clostridium tetani : quel milieu les héberge surtout ?",
    ["La terre"],
    ["Jardinage à risque", "Résistance de plusieurs années"],
    "Mécanisme",
    "Fumier et rouille souillée aussi.",
    ("HCSP · Prévention du tétanos après une plaie, conduite à tenir, 2013 ; calendrier vaccinal 2026", "https://www.hcsp.fr"), saisie=unique("+La terre", "L’eau de mer", "L’air climatisé", "Le lait cru")))
C(Carte("v70-160-25", "160-03", "sante-publique", "Tétanos", "unique", 7,
    "Tétanos en France : quel profil est le plus touché ?",
    ["Femme âgée"],
    ["Pas de rappel lié au service militaire", "Jardinage"],
    "Santé publique",
    "Moins de dix cas par an.",
    ("HCSP · Prévention du tétanos après une plaie, conduite à tenir, 2013 ; calendrier vaccinal 2026", "https://www.hcsp.fr"), saisie=unique("+Femme âgée", "Homme de 20 ans", "Adolescent sportif", "Militaire")))
C(Carte("v70-160-26", "160-03", "mecanismes", "Tétanos", "unique", 7,
    "Gammaglobulines antitétaniques : combien de temps protègent-elles ?",
    ["Environ un mois"],
    ["Protection passive", "D’où le vaccin associé"],
    "Durée",
    "Demi-vie de trois semaines.",
    ("HCSP · Prévention du tétanos après une plaie, conduite à tenir, 2013 ; calendrier vaccinal 2026", "https://www.hcsp.fr"), saisie=unique("+Environ un mois", "Un jour", "Un an", "Toute la vie")))
C(Carte("v70-160-27", "160-04", "signes", "Tétanos", "unique", 7,
    "Tétanos : quelle est la durée habituelle d’incubation ?",
    ["Environ 8 jours"],
    ["De 3 à 21 jours", "Courte : forme grave"],
    "Repère",
    "La plaie est parfois déjà cicatrisée.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Environ 8 jours", "Quelques heures", "Deux mois", "Un an")))
C(Carte("v70-160-28", "160-04", "signes", "Tétanos", "unique", 7,
    "Trismus du tétanos : comment évolue-t-il dans la journée ?",
    ["Permanent et invincible"],
    ["Indolore au départ", "Aucune cause dentaire"],
    "Sémiologie",
    "Gêne à l’élocution et à la mastication.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Permanent et invincible", "Présent aux repas seulement", "Calmé par la chaleur", "Alternant à bascule")))
C(Carte("v70-160-29", "160-04", "complications", "Tétanos", "unique", 7,
    "Tétanos grave : quelle complication cardiovasculaire tue après la première semaine ?",
    ["Dysautonomie"],
    ["Poussées tensionnelles", "Bradycardies brutales"],
    "Repère",
    "Sulfate de magnésium parfois utile.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Dysautonomie", "Hyperkaliémie", "Endocardite", "Tamponnade")))
C(Carte("v70-160-30", "160-04", "signes", "Tétanos", "unique", 7,
    "Tétanos du nouveau-né : quel est le premier signe ?",
    ["Refus de téter"],
    ["Cordon coupé sans asepsie", "Vers J7"],
    "Sémiologie",
    "Puis spasmes et opisthotonos.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Refus de téter", "Pleurs incessants", "Fièvre isolée", "Diarrhée")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-160-31", "160-01", "mecanismes", "Tétanos", "unique", 7,
    "Tétanos : comment la toxine atteint-elle la moelle ?",
    ["Transport axonal rétrograde"],
    ["Nerfs moteurs", "Fixation irréversible"],
    "Mécanisme",
    "Muscles à nerfs courts d’abord : mâchoire.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Transport axonal rétrograde", "Diffusion par le LCS", "Voie lymphatique", "Barrière placentaire")))
C(Carte("v71-160-01", "160-01", "mecanismes", "Le frein disparaît", "unique", 4,
    "Contracture du tétanos : quels neurotransmetteurs ne sont plus libérés ?",
    ["Inhibiteurs (glycine, GABA)"],
    ["Interneurones de la moelle", "Spasmes au bruit"],
    "Médiateurs",
    "La toxine botulique bloque, elle, l’acétylcholine.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Inhibiteurs (glycine, GABA)", "Excitateurs (glutamate, aspartate)", "Moteurs (acétylcholine)", "Adrénergiques (noradrénaline)")))
C(Carte("v71-160-02", "160-01", "prises-en-charge", "Guéri mais pas protégé", "unique", 3,
    "Avoir eu le tétanos dispense-t-il de rappels ?",
    ["Non, vacciner"],
    ["Dose de toxine trop faible pour immuniser", "Dès la convalescence"],
    "Réponse",
    "C’est l’une des rares infections sans immunité.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Non, vacciner", "Oui, protection à vie", "Oui, pendant dix ans", "Oui, sauf immunodépression")))
C(Carte("v71-160-03", "160-01", "germes", "Baguette de tambour", "unique", 4,
    "Comment classer au Gram et selon l’oxygène l’agent du tétanos ?",
    ["Bacille Gram positif anaérobie strict"],
    ["Spore terminale", "Terre et poussières"],
    "Classe",
    "La spore résiste des années.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Bacille Gram positif anaérobie strict", "Cocci Gram positif aérobie", "Bacille Gram négatif aérobie strict", "Coccobacille Gram négatif anaérobie facultatif")))
C(Carte("v71-160-04", "160-01", "mecanismes", "En remontant le nerf", "unique", 4,
    "De la plaie à la corne antérieure : quel trajet suit la tétanospasmine ?",
    ["Transport axonal rétrograde"],
    ["Incubation plus courte si plaie proche", "Nerf moteur"],
    "Trajet",
    "Plus le nerf est court, plus l’incubation est brève.",
    ("CMIT · E. Pilly, ECN Pilly, item 160", "https://www.infectiologie.com"), saisie=unique("+Transport axonal rétrograde", "Diffusion par le liquide céphalorachidien", "Transport axonal antérograde", "Passage par la barrière hématoencéphalique")))
