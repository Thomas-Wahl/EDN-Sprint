"""Item 168 · Infections à herpèsvirus du sujet immunocompétent."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

PILLY = ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com")
HAS = ("HAS · Recommandation vaccinale contre le zona, place du vaccin Shingrix, 2024", "https://www.has-sante.fr")
VAC = ("Ministère de la santé · Calendrier des vaccinations et recommandations vaccinales 2025", "https://sante.gouv.fr")
SFO = ("Société française d’ophtalmologie · Kératites herpétiques et zona ophtalmique", "https://www.sfo-online.fr")

LOT = Lot(items=[168], theme={168: "infectio"}, icone={168: "skin"}, etiquette={168: "Herpès et varicelle-zona"})
C = LOT.cartes.append

C(Carte("herp-transmission", "168-01", "germes", "Transmission de l’HSV et du VZV", "match", 1,
    "Associe chaque situation au mode de transmission.",
    ["HSV : contact cutanéomuqueux ; varicelle : aérienne et vésicules ; zona : contact avec les vésicules"],
    ["Excrétion asymptomatique", "Très contagieux"],
    "Transmission",
    "HSV : contact direct cutanéomuqueux avec des lésions ou une excrétion virale asymptomatique (HSV1 surtout oral, de plus en plus génital ; HSV2 sexuel) ; transmission de la mère à l’enfant lors de l’accouchement. Varicelle : très contagieuse, transmission aérienne (gouttelettes, aérosols) et par contact avec les vésicules, de 1 à 2 jours avant l’éruption jusqu’aux croûtes. Zona : contagieux par contact avec les vésicules, il peut donner une varicelle à un sujet non immunisé.",
    PILLY, saisie=appariement(("Herpès génital", "Contact sexuel, même sans lésion visible"), ("Varicelle", "Voie aérienne et contact avec les vésicules"), ("Zona", "Contact avec les vésicules"), ("Herpès néonatal", "Passage dans la filière génitale"))))
C(Carte("herp-epid", "168-02", "sante-publique", "Épidémiologie de l’HSV et du VZV", "truefalse", 3,
    "Épidémiologie des herpèsvirus : vrai ou faux ?",
    ["HSV1 très répandu, HSV2 moins, varicelle de l’enfance, zona surtout après 50 ans"],
    ["Séroprévalence", "Âge"],
    "Épidémiologie",
    "En France, la séroprévalence de l’HSV1 atteint environ deux tiers des adultes, celle de l’HSV2 environ 15 %. Plus de 90 % des adultes sont immunisés contre le VZV, la varicelle survenant surtout avant 10 ans. Le zona touche environ une personne sur quatre au cours de la vie, avec une incidence croissante après 50 ans.",
    PILLY, saisie=vrai_faux("V La majorité des adultes est infectée par l’HSV1 | Une minorité des adultes est infectée par l’HSV1", "V Plus de 90 % des adultes sont immunisés contre le VZV | Moins de 30 % des adultes sont immunisés contre le VZV", "F Le zona est plus fréquent chez l’enfant que chez le sujet âgé | Le zona est plus fréquent chez le sujet âgé", "V L’HSV2 est moins répandu que l’HSV1 | L’HSV2 est plus répandu que l’HSV1")))
C(Carte("herp-virologie", "168-03", "mecanismes", "Caractéristiques des herpèsvirus", "multi", 2,
    "Caractéristiques communes des herpèsvirus ?",
    ["Virus à ADN enveloppés, latence ganglionnaire, réactivation, contrôle par l’immunité cellulaire"],
    ["Réservoir nerveux", "Immunodépression"],
    "Persistance à vie",
    "Les herpèsvirus sont des virus à ADN enveloppés, fragiles dans le milieu extérieur. Après la primo-infection, ils persistent à vie en latence (HSV et VZV dans les ganglions sensitifs : trijumeau, ganglions sacrés, ganglions rachidiens) et peuvent se réactiver. L’immunité cellulaire (lymphocytes T) contrôle la latence, d’où la gravité chez l’immunodéprimé ; les anticorps ne protègent pas des récurrences.",
    PILLY, saisie=multiple("+Virus à ADN enveloppé", "Latence dans les hépatocytes", "+Réactivations possibles", "+Contrôle par l’immunité cellulaire", "Virus à ARN nu", "Élimination définitive après la primo-infection")))
C(Carte("herp-phases", "168-04", "mecanismes", "Phases de l’infection herpétique", "order", 1,
    "Classe les phases de l’infection à herpèsvirus.",
    ["Primo-infection, latence, réactivation"],
    ["Varicelle puis zona", "Récurrence"],
    "Phases",
    "Primo-infection (souvent asymptomatique pour l’HSV ; varicelle pour le VZV), puis latence ganglionnaire à vie, puis réactivations : récurrences symptomatiques (herpès labial ou génital) ou excrétion asymptomatique pour l’HSV ; zona pour le VZV.",
    PILLY, saisie=ordre("Primo-infection", "Latence ganglionnaire", "Réactivation")))
C(Carte("herp-varicelle-zona", "168-04", "maladies", "Varicelle et zona", "sort", 1,
    "Primo-infection ou réactivation ?",
    ["Primo-infection : varicelle, gingivostomatite ; réactivation : zona, herpès labial récurrent"],
    ["VZV", "HSV"],
    "Phase",
    "Primo-infections : varicelle (VZV), gingivostomatite herpétique de l’enfant ou primo-infection génitale (HSV). Réactivations : zona (VZV), herpès labial ou génital récurrent (HSV). Une méningo-encéphalite herpétique de l’adulte relève le plus souvent d’une réactivation.",
    PILLY, saisie=tri("Primo-infection", "Réactivation", a=["Varicelle", "Gingivostomatite herpétique de l’enfant", "Premier épisode d’herpès génital"], b=["Zona", "Herpès labial récurrent", "Herpès génital récurrent"])))
C(Carte("herp-hsv-diag", "168-05", "signes", "Primo-infection et récurrence HSV", "match", 2,
    "Associe chaque tableau herpétique à sa forme.",
    ["Gingivostomatite fébrile : primo-infection orale ; vulvovaginite érosive : primo génitale ; bouquet avec prodromes : récurrence"],
    ["Diagnostic clinique", "Prodromes"],
    "Forme",
    "Primo-infection orale : gingivostomatite aiguë du jeune enfant (fièvre, érosions buccales, dysphagie, adénopathies). Primo-infection génitale : vulvovaginite ou balanite érosive très douloureuse, fièvre, adénopathies inguinales, dysurie. Récurrence : prodromes (brûlure, picotements) puis bouquet de vésicules sur une base érythémateuse, toujours au même endroit, croûtes, guérison sans cicatrice en 7 à 10 jours. Le diagnostic est clinique dans les formes typiques.",
    PILLY, saisie=appariement(("Enfant de 2 ans, fièvre, érosions gingivales", "Primo-infection orale"), ("Érosions vulvaires multiples, fièvre, dysurie", "Primo-infection génitale"), ("Picotements puis vésicules au même endroit", "Récurrence"))))
C(Carte("herp-recurrence", "168-06", "etiologies", "Facteurs de récurrence herpétique", "multi", 1,
    "Facteurs favorisant les récurrences herpétiques ?",
    ["Fièvre, soleil, stress, règles, fatigue, immunodépression"],
    ["Réactivation", "Prophylaxie"],
    "Récurrence",
    "Les récurrences sont favorisées par la fièvre (bouton de fièvre), l’exposition aux UV, le stress, les règles, la fatigue, une infection intercurrente, un traumatisme local (soins dentaires, laser) et l’immunodépression. Un traitement prophylactique se discute à partir d’environ 6 récurrences par an.",
    PILLY, saisie=multiple("+Fièvre", "+Exposition solaire", "+Stress", "+Règles", "+Immunodépression", "Vaccination antigrippale", "Hypertension artérielle")))
C(Carte("herp-varicelle", "168-07", "signes", "Diagnostic de la varicelle", "multi", 1,
    "Caractéristiques cliniques de la varicelle ?",
    ["Vésicules prurigineuses en poussées, d’âges différents, cuir chevelu, muqueuses"],
    ["Incubation 14 jours", "Fièvre modérée"],
    "Varicelle",
    "Varicelle : incubation d’environ 14 jours, fièvre modérée, éruption prurigineuse de macules puis vésicules en gouttes de rosée qui s’ombiliquent et croûtent, en plusieurs poussées (éléments d’âges différents), débutant au cuir chevelu et au visage, touchant le tronc et les muqueuses (buccales). Diagnostic clinique.",
    PILLY, saisie=multiple("+Éléments d’âges différents", "+Atteinte du cuir chevelu", "+Prurit", "Respect des muqueuses buccales", "Éruption en une poussée", "Topographie unilatérale en bande")))
C(Carte("herp-varicelle-complic", "168-07", "complications", "Complications de la varicelle", "match", 2,
    "Associe chaque complication de la varicelle à son terrain ou contexte.",
    ["Surinfection : enfant, AINS ; pneumopathie : adulte, grossesse ; cérébellite : enfant ; Reye : aspirine"],
    ["Pas d’AINS", "Pas d’aspirine"],
    "Complication",
    "Surinfection cutanée à staphylocoque ou streptocoque A (jusqu’à la dermohypodermite nécrosante, favorisée par les AINS) : complication la plus fréquente chez l’enfant. Pneumopathie varicelleuse : adulte, fumeur, femme enceinte. Cérébellite (ataxie) : enfant, bénigne. Syndrome de Reye (encéphalopathie et atteinte hépatique) : prise d’aspirine. Varicelle néonatale grave si la mère fait une varicelle juste avant ou après l’accouchement.",
    PILLY, saisie=appariement(("Surinfection cutanée grave", "Prise d’AINS"), ("Pneumopathie varicelleuse", "Adulte fumeur ou femme enceinte"), ("Ataxie aiguë", "Cérébellite de l’enfant"), ("Syndrome de Reye", "Prise d’aspirine"))))
C(Carte("herp-zona", "168-08", "signes", "Diagnostic du zona", "multi", 1,
    "Caractéristiques cliniques d’un zona ?",
    ["Douleur puis vésicules en bouquets, unilatérales, dans un dermatome"],
    ["Ne franchit pas la ligne médiane", "Thoracique"],
    "Zona",
    "Zona : douleurs radiculaires à type de brûlure précédant l’éruption de quelques jours, puis vésicules groupées en bouquets sur une base érythémateuse, unilatérales, dans le territoire d’un dermatome (thoracique le plus souvent), ne franchissant pas la ligne médiane, évoluant vers des croûtes en une dizaine de jours. Diagnostic clinique.",
    PILLY, saisie=multiple("+Douleur précédant l’éruption", "+Topographie unilatérale", "+Territoire d’un dermatome", "Vésicules isolées disséminées", "Éruption bilatérale symétrique", "Atteinte des paumes et des plantes")))
C(Carte("herp-ophtalmique", "168-09", "complications", "Zona ophtalmique", "multi", 2,
    "Zona ophtalmique : éléments à connaître ?",
    ["Territoire V1, signe de Hutchinson, kératite et uvéite, avis ophtalmologique"],
    ["Pointe du nez", "Traitement systématique"],
    "Ophtalmique",
    "Le zona ophtalmique touche le territoire du nerf ophtalmique (V1). Des vésicules sur la pointe du nez (signe de Hutchinson, nerf nasociliaire) annoncent une atteinte oculaire : kératite, uvéite, rarement nécrose rétinienne ou paralysies oculomotrices. Examen ophtalmologique et antiviral oral quel que soit l’âge.",
    SFO, saisie=multiple("+Territoire du nerf ophtalmique", "Signe de Babinski", "+Risque de kératite", "+Antiviral quel que soit l’âge", "Corticoïdes locaux d’emblée", "Atteinte bilatérale habituelle")))
C(Carte("herp-dpz", "168-09", "complications", "Complications du zona", "match", 2,
    "Associe chaque complication du zona à sa présentation.",
    ["Douleurs post-zostériennes : persistantes, sujet âgé ; Ramsay Hunt : paralysie faciale, conque ; neurologiques : myélite, méningite"],
    ["Sujet âgé", "Zone de Ramsay Hunt"],
    "Complication",
    "Douleurs post-zostériennes : douleurs neuropathiques persistant plus de 3 mois après l’éruption, surtout après 50 ans ; traitement : amitriptyline, gabapentinoïdes, emplâtres de lidocaïne. Zona auriculaire (syndrome de Ramsay Hunt) : vésicules de la conque, otalgie, paralysie faciale périphérique, troubles cochléovestibulaires. Complications neurologiques : méningite, myélite, paralysie motrice, vascularite cérébrale.",
    PILLY, saisie=appariement(("Douleurs persistantes au-delà de 3 mois", "Douleurs post-zostériennes"), ("Vésicules de la conque et paralysie faciale", "Syndrome de Ramsay Hunt"), ("Vésicules de la pointe du nez", "Atteinte oculaire probable"))))
C(Carte("herp-photo-varicelle", "168-10", "signes", "Photographie de varicelle", "single", 1,
    "Photographie : vésicules, croûtes et macules mêlées sur tronc et cuir chevelu. Diagnostic ?",
    ["Varicelle"],
    ["Éléments d’âges différents", "Enfant"],
    "Photographie",
    "La coexistence de macules, vésicules ombiliquées et croûtes (éléments d’âges différents) sur le tronc, le visage et le cuir chevelu est typique de la varicelle. Le zona est localisé à un dermatome ; l’impétigo donne des croûtes mélicériques ; la variole (éradiquée) et le mpox donnent des lésions de même âge.",
    PILLY, saisie=unique("+Varicelle", "Zona", "Impétigo", "Gale")))
C(Carte("herp-photo-genital", "168-11", "signes", "Photographie de primo-infection génitale", "single", 2,
    "Photographie : érosions vulvaires multiples, polycycliques, très douloureuses, œdème. Diagnostic ?",
    ["Primo-infection herpétique génitale"],
    ["Fièvre, adénopathies", "PCR si doute"],
    "Photographie",
    "Des érosions multiples, arrondies ou polycycliques, à fond propre, très douloureuses, sur une vulve œdématiée, avec fièvre et adénopathies inguinales, évoquent une primo-infection herpétique génitale. Le chancre syphilitique est unique, induré et indolore.",
    PILLY, saisie=unique("+Primo-infection herpétique", "Chancre syphilitique", "Infection candidosique vulvaire", "Lichen scléreux")))
C(Carte("herp-photo-labial", "168-12", "signes", "Photographie d’herpès labial", "single", 1,
    "Photographie : bouquet de vésicules sur la lèvre, à la jonction cutanéomuqueuse. Diagnostic ?",
    ["Herpès labial récurrent"],
    ["Bouton de fièvre", "Même localisation"],
    "Photographie",
    "Un bouquet de vésicules sur base érythémateuse au bord de la lèvre, à la jonction cutanéomuqueuse, précédé de picotements, est un herpès labial récurrent (bouton de fièvre). Il guérit sans cicatrice en 7 à 10 jours.",
    PILLY, saisie=unique("+Herpès labial récurrent", "Impétigo", "Aphte", "Zona du trijumeau")))
C(Carte("herp-photo-zona", "168-13", "signes", "Photographie de zona", "single", 1,
    "Photographie : vésicules en bande unilatérale sur l’hémithorax droit. Diagnostic ?",
    ["Zona thoracique"],
    ["Dermatome", "Douleur"],
    "Photographie",
    "Une éruption vésiculeuse en bouquets, disposée en bande unilatérale sur un dermatome thoracique et s’arrêtant à la ligne médiane, est un zona thoracique. Au visage, l’atteinte d’une branche du trijumeau (V1 surtout) donne le zona ophtalmique.",
    PILLY, saisie=unique("+Zona thoracique", "Varicelle", "Eczéma de contact", "Dermatite herpétiforme")))
C(Carte("herp-pcr", "168-14", "biologie", "Indications de la PCR", "multi", 2,
    "Indications de la PCR HSV ou VZV ?",
    ["Formes atypiques ou graves, atteinte neurologique, nouveau-né, grossesse, immunodéprimé, œil"],
    ["Diagnostic clinique sinon", "Sérologie inutile"],
    "PCR",
    "Les formes typiques se diagnostiquent cliniquement. La PCR (écouvillonnage d’une vésicule, LCS, humeur aqueuse) est indiquée en cas de forme atypique ou grave, d’atteinte du système nerveux central (méningo-encéphalite : PCR dans le LCS), chez le nouveau-né, la femme enceinte, l’immunodéprimé, et en cas d’atteinte oculaire. La sérologie n’a pas d’intérêt pour diagnostiquer une récurrence.",
    PILLY, saisie=multiple("+Méningo-encéphalite", "+Herpès du nouveau-né", "+Lésion génitale atypique en fin de grossesse", "Patient sans immunodépression", "Herpès labial récurrent typique", "Zona thoracique typique de l’adulte")))
C(Carte("herp-ttt", "168-15", "medicaments", "Traitement des infections à HSV et VZV", "match", 2,
    "Associe chaque situation à son traitement.",
    ["Primo génitale : valaciclovir 10 j ; zona après 50 ans : valaciclovir 7 j ; encéphalite : aciclovir IV ; varicelle de l’enfant : symptomatique"],
    ["Dans les 72 heures", "Pas d’AINS"],
    "Traitement",
    "Primo-infection génitale : valaciclovir oral pendant 10 jours. Récurrence génitale : traitement court ou prophylaxie si récurrences fréquentes. Zona de plus de 50 ans ou ophtalmique : valaciclovir 1 g trois fois par jour pendant 7 jours, débuté dans les 72 heures. Méningo-encéphalite herpétique : aciclovir IV en urgence. Varicelle de l’enfant sain : traitement symptomatique (paracétamol, antihistaminique, ongles courts, toilette), sans aspirine ni AINS.",
    PILLY, saisie=appariement(("Primo-infection herpétique génitale", "Valaciclovir pendant 10 jours"), ("Zona thoracique à 65 ans", "Valaciclovir pendant 7 jours"), ("Méningo-encéphalite herpétique", "Aciclovir intraveineux en urgence"), ("Varicelle simple de l’enfant", "Traitement symptomatique"))))
C(Carte("herp-varicelle-ttt", "168-15", "medicaments", "Varicelle : à éviter", "multi", 1,
    "Médicaments à éviter dans la varicelle ?",
    ["Aspirine, AINS, talc"],
    ["Syndrome de Reye", "Surinfection grave"],
    "Contre-indications",
    "Dans la varicelle : pas d’aspirine (syndrome de Reye), pas d’AINS (surinfections graves à streptocoque A, fasciite nécrosante), pas de talc ni de crème (macération). Paracétamol pour la fièvre, antihistaminique sédatif pour le prurit, douche quotidienne, ongles courts, antiseptique local si besoin.",
    PILLY, saisie=multiple("+Aspirine", "+Ibuprofène", "+Talc", "Paracétamol", "Antihistaminique", "Chlorhexidine locale")))
C(Carte("herp-keratite", "168-16", "complications", "Kératite herpétique", "multi", 2,
    "Prise en charge d’une kératite herpétique épithéliale ?",
    ["Avis ophtalmologique urgent, antiviral local ou oral, pas de corticoïdes locaux"],
    ["Aspect ramifié", "Colorant vital"],
    "Kératite",
    "Œil rouge douloureux avec photophobie et baisse visuelle ; à la fluorescéine, ulcère dendritique ou géographique. Prise en charge : avis ophtalmologique urgent, antiviral local (ganciclovir gel) et/ou oral (valaciclovir), arrêt des lentilles. Les corticoïdes locaux sont contre-indiqués dans la kératite épithéliale (aggravation, perforation) ; ils ne s’utilisent dans les formes stromales que sous couvert antiviral et surveillance spécialisée. Prophylaxie orale en cas de récurrences.",
    SFO, saisie=multiple("+Avis ophtalmologique urgent", "+Antiviral local ou oral", "+Ulcère dendritique à la fluorescéine", "Collyre corticoïde en première intention", "Antibiotique local", "Surveillance simple")))
C(Carte("herp-toxicite", "168-17", "medicaments", "Toxicité des antiviraux", "match", 3,
    "Associe chaque antiviral à sa toxicité principale.",
    ["Aciclovir : rein, neurotoxicité ; ganciclovir : hématotoxicité ; foscarnet : rein, électrolytes"],
    ["Hydratation", "Adaptation rénale"],
    "Toxicité",
    "Aciclovir et valaciclovir : néphropathie par cristaux (hydratation, adaptation à la fonction rénale) et neurotoxicité (confusion, encéphalopathie), surtout chez le sujet âgé ou insuffisant rénal. Ganciclovir et valganciclovir : neutropénie et thrombopénie. Foscarnet : néphrotoxicité, troubles électrolytiques (hypocalcémie, hypomagnésémie), ulcérations génitales.",
    PILLY, saisie=appariement(("Aciclovir", "Néphropathie et confusion"), ("Ganciclovir", "Neutropénie"), ("Foscarnet", "Néphrotoxicité et hypocalcémie"))))
C(Carte("herp-vaccins", "168-18", "medicaments", "Vaccins varicelle et zona", "sort", 2,
    "Indication du vaccin varicelle ou du vaccin zona ?",
    ["Varicelle : non immuns exposés ; zona (Shingrix) : à partir de 65 ans et immunodéprimés"],
    ["Vaccin vivant", "Vaccin recombinant"],
    "Vaccin",
    "Vaccin varicelle (vivant atténué, contre-indiqué pendant la grossesse et chez l’immunodéprimé) : adolescents de 12 à 18 ans et femmes en âge de procréer sans antécédent de varicelle, professionnels de santé et de la petite enfance non immuns, entourage d’immunodéprimés, dans les 3 jours après un contact. Vaccin zona recombinant adjuvé (Shingrix, 2 doses) : tous les adultes à partir de 65 ans et les immunodéprimés dès 18 ans (HAS 2024).",
    HAS, saisie=tri("Vaccin varicelle", "Vaccin zona", a=["Adolescente de 14 ans sans antécédent de varicelle", "Infirmière de crèche non immunisée", "Contact récent sans antécédent"], b=["Adulte de 70 ans", "Patient de 40 ans greffé rénal", "Adulte de 66 ans diabétique"])))
C(Carte("herp-ancien", "168-18", "medicaments", "Ancienne règle ou règle actuelle", "sort", 3,
    "Vaccination contre le zona : ancienne règle ou règle actuelle ?",
    ["Ancienne : vaccin vivant de 65 à 74 ans ; actuelle : vaccin recombinant dès 65 ans et immunodéprimés"],
    ["HAS 2024", "Shingrix"],
    "Époque",
    "Le vaccin vivant atténué (Zostavax), recommandé de 65 à 74 ans et contre-indiqué chez l’immunodéprimé, a été remplacé : depuis 2024, la HAS recommande le vaccin recombinant adjuvé Shingrix (2 doses à 2 mois d’intervalle) chez tous les adultes de 65 ans et plus, sans limite d’âge supérieure, et chez les immunodéprimés dès 18 ans.",
    HAS, saisie=tri("Ancienne règle", "Règle actuelle", a=["Vaccin vivant atténué en dose unique", "Vaccination limitée de 65 à 74 ans", "Vaccin contre-indiqué chez l’immunodéprimé"], b=["Vaccin recombinant en deux doses", "Vaccination dès 65 ans sans limite d’âge", "Vaccination des immunodéprimés dès 18 ans"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "herp-ttt": "edn-168-15-v58",
    "herp-keratite": "edn-168-16-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("herp-v-primo", "168-05", "maladies", "Primo-infection ou récurrence herpétique", "sort", 4,
    "Herpès : évoque une primo-infection ou une récurrence ?",
    ["Primo-infection : fièvre, lésions étendues ; récurrence : prodromes, bouquet localisé"],
    ["Antécédent", "Chronologie", "Contexte"],
    "Histoire",
    "Primo-infection HSV : souvent asymptomatique ; si symptomatique, gingivostomatite ou vulvovaginite fébrile, érosions étendues, adénopathies. Récurrence : prodromes (brûlure, picotement), bouquet de vésicules au même site, pas de fièvre. Diagnostic clinique ; PCR sur écouvillon en cas de doute (grossesse, forme atypique).",
    PILLY, saisie=tri("Primo-infection", "Récurrence", a=["Gingivostomatite fébrile", "Érosions étendues bilatérales", "Adénopathies sensibles et fièvre"], b=["Brûlure avant l’éruption", "Bouquet au même site", "Absence de fièvre"])))
C(Carte("herp-v-zona-diag", "168-08", "signes", "Diagnostic d’un zona", "single", 5,
    "Zona thoracique typique chez un adulte : examen nécessaire ?",
    ["Clinique suffisante"],
    ["Métamère", "Latéralité", "Diagnostic"],
    "Tableau typique",
    "Le diagnostic de zona est clinique : douleurs radiculaires puis vésicules en bouquets, unilatérales, limitées à un dermatome. PCR VZV seulement si forme atypique, immunodépression ou atteinte grave. Rechercher une immunodépression si zona multimétamérique ou récidivant.",
    PILLY, saisie=unique("+Clinique suffisante", "Sérologie VZV en urgence", "Biopsie cutanée de la lésion", "Ponction lombaire diagnostique")))
C(Carte("herp-w-hsv", "168-05", "biologie", "Diagnostic HSV", "single", 6,
    "Herpès génital atypique : examen diagnostique de référence ?",
    ["PCR sur écouvillon de lésion"],
    ["Vésicule", "Prélèvement", "Biologie moléculaire"],
    "Confirmation",
    "Le diagnostic d’herpès est clinique dans les formes typiques ; en cas de doute (forme atypique, grossesse, immunodéprimé, nouveau-né) : PCR HSV sur prélèvement de lésion récente. La sérologie n’a pas d’intérêt pour une récurrence.",
    PILLY, saisie=unique("+PCR sur écouvillon de lésion", "Sérologie HSV", "Hémoculture", "Biopsie cutanée de principe avec histologie")))
C(Carte("herp-w-zona", "168-08", "signes", "Diagnostic du zona", "single", 6,
    "Zona typique : topographie de l’éruption ?",
    ["Unilatérale, dans un dermatome"],
    ["Métamère", "Ligne médiane", "Bande"],
    "Topographie",
    "Zona : douleurs à type de brûlure précédant l’éruption, puis vésicules en bouquets sur fond érythémateux, unilatérales, dans un dermatome (ne franchissant pas la ligne médiane). Diagnostic clinique ; PCR VZV si forme atypique.",
    PILLY, saisie=unique("+Unilatérale, dans un dermatome", "Bilatérale symétrique", "Généralisée", "Limitée aux paumes et aux plantes")))
C(Carte("herp-w-varic", "168-10", "signes", "Varicelle", "single", 6,
    "Photographie : varicelle. Caractéristique de l’éruption ?",
    ["Éléments d’âges différents"],
    ["Poussées", "Croûtes", "Vésicules"],
    "Polymorphisme",
    "Varicelle : éruption prurigineuse en plusieurs poussées, débutant au cuir chevelu et au tronc, avec éléments d’âges différents (macules, vésicules en goutte de rosée, croûtes), atteinte des muqueuses, fébricule.",
    PILLY, saisie=unique("+Éléments d’âges différents", "Éléments au même stade", "Paumes et plantes isolées", "Plaques squameuses bien limitées")))
C(Carte("herp-w-gen", "168-11", "signes", "Primo-infection génitale HSV", "single", 6,
    "Photographie : primo-infection herpétique génitale. Aspect ?",
    ["Érosions multiples douloureuses"],
    ["Vulve", "Polycyclique", "Adénopathies"],
    "Aspect clinique",
    "Primo-infection génitale HSV : vésicules rapidement érodées, érosions multiples, polycycliques, très douloureuses, œdème, adénopathies inguinales sensibles, fièvre, parfois rétention urinaire ; plus intense que les récurrences.",
    PILLY, saisie=unique("+Érosions multiples douloureuses", "Chancre unique indolore", "Verrues", "Plaque blanche non détachable au grattage")))
C(Carte("herp-w-lab", "168-12", "signes", "Herpès labial", "single", 6,
    "Herpès labial récurrent : symptôme prodromique ?",
    ["Brûlure ou picotement local"],
    ["Prodromes", "Heures avant", "Même site"],
    "Annonce de la récurrence",
    "Récurrence herpétique labiale : prodromes (brûlure, picotement, prurit) quelques heures avant l’apparition d’un bouquet de vésicules à la jonction cutanéomuqueuse, au même site, évoluant en croûtes en 7-10 jours ; facteurs : fièvre, soleil, stress, règles.",
    PILLY, saisie=unique("+Brûlure ou picotement local", "Fièvre élevée", "Adénopathies cervicales", "Douleur dentaire controlatérale intense")))
C(Carte("herp-w-zfac", "168-13", "signes", "Zona du visage", "single", 6,
    "Zona ophtalmique : signe de Hutchinson, signification ?",
    ["Risque d’atteinte oculaire"],
    ["Pointe du nez", "Nasociliaire", "Ophtalmologiste"],
    "Signe d’alerte",
    "Zona ophtalmique (V1) : vésicules de la pointe du nez (signe de Hutchinson, branche nasociliaire) = risque élevé d’atteinte oculaire (kératite, uvéite) ; avis ophtalmologique et valaciclovir oral 7 jours.",
    SFO, saisie=unique("+Risque d’atteinte oculaire", "Surinfection bactérienne", "Méningite", "Atteinte isolée du conduit auditif externe")))
C(Carte("herp-w-ttt", "168-15", "medicaments", "Traitement HSV et VZV", "single", 6,
    "Zona après 50 ans : délai pour débuter le valaciclovir ?",
    ["72 heures après l’éruption"],
    ["Antiviral", "Douleurs post-zostériennes", "Début"],
    "Fenêtre",
    "Zona : valaciclovir 7 jours si > 50 ans (prévention des douleurs post-zostériennes), zona ophtalmique ou immunodépression, débuté dans les 72 h suivant l’éruption. Herpès génital : primo-infection valaciclovir 10 jours. Varicelle grave ou immunodéprimé : aciclovir IV.",
    PILLY, saisie=unique("+72 heures après l’éruption", "2 semaines", "Après cicatrisation", "1 mois après les premières vésicules")))
C(Carte("herp-w-vcomp", "168-07", "complications", "Complications de la varicelle", "single", 6,
    "Varicelle de l’enfant : quelle complication voit-on le plus ?",
    ["Surinfection bactérienne cutanée"],
    ["Grattage", "Streptocoque", "Staphylocoque"],
    "Complication",
    "Complications de la varicelle : surinfection cutanée (staphylocoque, streptocoque, risque de dermohypodermite nécrosante favorisée par les AINS), pneumopathie varicelleuse (adulte, femme enceinte), cérébellite, encéphalite ; formes graves chez l’immunodéprimé et le nouveau-né.",
    PILLY, saisie=unique("+Surinfection bactérienne cutanée", "Pneumopathie varicelleuse", "Encéphalite", "Cérébellite aiguë avec ataxie transitoire")))
C(Carte("herp-w-dpz", "168-09", "complications", "Complications du zona", "single", 6,
    "Douleurs post-zostériennes : définition ?",
    ["Douleur persistant plus de 3 mois"],
    ["Neuropathique", "Sujet âgé", "Après cicatrisation"],
    "Durée",
    "Douleurs post-zostériennes : douleurs neuropathiques persistant au-delà de 3 mois après le zona, surtout chez le sujet âgé ; traitement : antiépileptiques (gabapentine, prégabaline), antidépresseurs tricycliques, lidocaïne topique. Prévention : vaccination, antiviral précoce.",
    PILLY, saisie=unique("+Douleur persistant plus de 3 mois", "Douleur précédant l’éruption", "Prurit des vésicules", "Fièvre persistante après la cicatrisation")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("herp-s-ttt1", "168-15", "medicaments", "Herpès récurrent", "single", 5,
    "Herpès génital récurrent plus de 6 fois par an : traitement ?",
    ["Prophylaxie par valaciclovir"],
    ["Fréquence", "Récurrences", "Long cours"],
    "Traitement",
    "Herpès : primo-infection génitale traitée par valaciclovir 10 jours ; récurrences fréquentes (≥ 6 par an) : traitement prophylactique continu ; zona après 50 ans : valaciclovir dans les 72 h pour prévenir les douleurs post-zostériennes ; varicelle : antihistaminique sédatif, pas d’AINS (surinfections graves à streptocoque A).",
    PILLY, saisie=unique("+Prophylaxie par valaciclovir", "Aciclovir crème", "Antibiothérapie", "Corticothérapie orale prolongée")))
C(Carte("herp-s-ttt2", "168-15", "medicaments", "Prurit de la varicelle", "single", 5,
    "Varicelle de l’enfant : traitement du prurit ?",
    ["Antihistaminique sédatif"],
    ["Grattage", "Sommeil", "Surinfection"],
    "Symptomatique",
    "Varicelle de l’enfant immunocompétent : soins locaux (douches, ongles courts), antihistaminique sédatif pour le prurit, paracétamol ; aspirine et AINS sont contre-indiqués (Reye, fasciites à streptocoque A).",
    PILLY, saisie=unique("+Antihistaminique sédatif", "Corticoïde local de classe forte", "Talc", "AINS")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("herp-q-z1", "168-08", "signes", "Zona : immunodépression", "single", 5,
    "Zona multimétamérique ou bilatéral : recherche à effectuer ?",
    ["Immunodépression"],
    ["VIH", "Hémopathie", "Terrain"],
    "Terrain",
    "Zona : douleur puis vésicules en bouquets, unilatérales, dans un dermatome, ne franchissant pas la ligne médiane, évoluant vers des croûtes en une dizaine de jours ; diagnostic clinique ; un zona multimétamérique, bilatéral ou nécrotique fait rechercher une immunodépression.",
    PILLY, saisie=unique("+Immunodépression", "Allergie médicamenteuse", "Carence martiale", "Hypothyroïdie")))
C(Carte("herp-q-z2", "168-08", "signes", "Zona : ligne médiane", "truefalse", 4,
    "Éruption du zona : vrai ou faux ?",
    ["Topographie radiculaire"],
    ["Dermatome", "Évolution"],
    "Éruption",
    "Le zona est unilatéral, ne franchit pas la ligne médiane, précédé de douleurs et évolue vers des croûtes en une dizaine de jours.",
    PILLY, saisie=vrai_faux("V Elle ne franchit pas la ligne médiane | Elle franchit la ligne médiane",
                            "V Des douleurs précèdent souvent l’éruption | Les douleurs apparaissent après les croûtes",
                            "F Les croûtes apparaissent en 48 heures | Les croûtes apparaissent en une dizaine de jours")))
C(Carte("herp-q-c1", "168-09", "complications", "Ramsay Hunt", "single", 5,
    "Zona du ganglion géniculé : complication motrice ?",
    ["Paralysie faciale périphérique"],
    ["Ramsay Hunt", "Conque", "VII"],
    "Complication",
    "Complications du zona : douleurs post-zostériennes (> 3 mois, surtout après 50 ans ; emplâtres de lidocaïne, antiépileptiques), zona ophtalmique (kératite, uvéite, rarement nécrose rétinienne), syndrome de Ramsay Hunt (paralysie faciale, éruption de la conque).",
    PILLY, saisie=unique("+Paralysie faciale périphérique", "Ophtalmoplégie", "Paraplégie", "Dysphagie haute avec fausses routes")))
C(Carte("herp-q-c2", "168-09", "medicaments", "Douleurs post-zostériennes : topique", "single", 5,
    "Douleurs post-zostériennes localisées : traitement local ?",
    ["Emplâtre de lidocaïne"],
    ["Anesthésique", "Topique", "Neuropathique"],
    "Traitement",
    "Les douleurs post-zostériennes localisées relèvent d’un emplâtre de lidocaïne 5 % ou des antiépileptiques (gabapentine, prégabaline) et antidépresseurs tricycliques.",
    SFO, saisie=unique("+Emplâtre de lidocaïne", "Crème d’aciclovir", "Dermocorticoïde de classe forte", "Antibiotique local")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("herp-j-vz1", "168-07", "complications", "Varicelle : complications", "truefalse", 5,
    "Varicelle : vrai ou faux ?",
    ["Les AINS favorisent la dermohypodermite"],
    ["Streptocoque", "Surinfection"],
    "Complications",
    "Complications : surinfection cutanée (enfant), dermohypodermite nécrosante favorisée par les AINS, pneumopathie (adulte, femme enceinte), atteinte neurologique (ataxie cérébelleuse), varicelle néonatale grave si la mère la contracte entre J-5 et J+2 de l’accouchement.",
    PILLY, saisie=vrai_faux("V La pneumopathie varicelleuse est plus fréquente chez l’adulte | La pneumopathie varicelleuse est plus fréquente chez le nourrisson",
                          "V Une ataxie cérébelleuse peut compliquer la varicelle | Une ataxie cérébelleuse oriente vers un autre diagnostic",
                          "F Les AINS sont recommandés contre la fièvre | Les AINS sont déconseillés dans la varicelle")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("herp-g-gen1", "168-11", "signes", "Herpès génital : signes associés", "single", 6,
    "Primo-infection herpétique génitale : signe général ou locorégional associé ?",
    ["Adénopathies inguinales sensibles"],
    ["Ganglions", "Bilatéral"],
    "Signes associés",
    "Primo-infection génitale à HSV : vésicules rapidement érodées, érosions multiples polycycliques très douloureuses, œdème, adénopathies inguinales sensibles, fièvre, dysurie ; chancre syphilitique unique et indolore.",
    PILLY, saisie=unique("+Adénopathies inguinales sensibles", "Chancre unique indolore et induré", "Éruption palmo-plantaire squameuse", "Écoulement urétral purulent abondant")))
C(Carte("herp-g-zon1", "168-13", "signes", "Zona : topographie", "single", 5,
    "Éruption vésiculeuse unilatérale en bande, s’arrêtant à la ligne médiane : diagnostic ?",
    ["Zona"],
    ["Dermatome", "Métamérique"],
    "Diagnostic",
    "Zona : éruption vésiculeuse en bouquets, unilatérale, métamérique, s’arrêtant à la ligne médiane, précédée de douleurs ; zona ophtalmique : signe de Hutchinson (atteinte de l’aile du nez) = risque oculaire, avis ophtalmologique.",
    PILLY, saisie=unique("+Zona", "Herpès récurrent", "Eczéma de contact", "Impétigo")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("herp-e-imp1", "168-10", "maladies", "Croûtes mélicériques", "single", 4,
    "Photographie : croûtes jaunâtres mélicériques péri-orificielles chez un enfant. Diagnostic ?",
    ["Impétigo"],
    ["Staphylocoque", "Contagieux", "Visage"],
    "Diagnostic",
    "Varicelle : éruption prurigineuse en plusieurs poussées, éléments d’âges différents ; variole et mpox : lésions de même âge ; impétigo : croûtes mélicériques.",
    PILLY, saisie=unique("+Impétigo", "Varicelle", "Herpès", "Eczéma")))
C(Carte("herp-e-mpox1", "168-10", "maladies", "Lésions de même âge", "single", 6,
    "Éruption vésiculo-pustuleuse dont toutes les lésions ont le même âge : diagnostic à évoquer ?",
    ["Mpox"],
    ["Orthopoxvirus", "Ombiliquée", "Adénopathies"],
    "Diagnostic",
    "La varicelle donne des éléments d’âges différents (poussées successives) ; la variole et le mpox donnent des lésions de même âge.",
    PILLY, saisie=unique("+Mpox", "Varicelle", "Zona", "Herpès récurrent")))
C(Carte("herp-e-lab1", "168-12", "signes", "Herpès labial : évolution", "single", 3,
    "Herpès labial récurrent : durée de guérison ?",
    ["7 à 10 jours"],
    ["Croûte", "Cicatrice", "Spontanée"],
    "Durée",
    "Herpès labial : brûlure ou picotement quelques heures avant l’apparition d’un bouquet de vésicules à la jonction cutanéomuqueuse ; guérison sans cicatrice en 7 à 10 jours.",
    PILLY, saisie=unique("+7 à 10 jours", "24 heures", "6 semaines", "3 mois")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("herp-n-rec1", "168-06", "etiologies", "Récurrences herpétiques", "multiple", 4,
    "Herpès : facteurs de récurrence ?",
    ["Fièvre", "Soleil", "Règles", "Soins dentaires"],
    ["Réactivation", "Ganglion"],
    "Déclencheurs",
    "Facteurs de récurrence : fièvre, infection intercurrente, exposition solaire (UV), règles, stress, fatigue, traumatisme local, soins dentaires, immunodépression. Prophylaxie à partir d’environ 6 récurrences par an.",
    PILLY, saisie=multiple("+Fièvre", "+Soleil", "+Règles", "+Soins dentaires", "Contraception orale", "Vaccination antigrippale")))
C(Carte("herp-n-rec2", "168-06", "seuils", "Prophylaxie de l’herpès récurrent", "single", 5,
    "Herpès récurrent : prophylaxie à partir de combien de récurrences par an ?",
    ["Environ 6"],
    ["Valaciclovir", "Continu"],
    "Seuil",
    "Un traitement antiviral prophylactique continu (valaciclovir) se discute à partir d’environ 6 récurrences par an.",
    PILLY, saisie=unique("+Environ 6", "Une par an", "Plus de 20", "Deux par an")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("herp-m-oph2", "168-16", "medicaments", "Corticoïdes et herpès oculaire", "single", 5,
    "Kératite herpétique stromale : corticoïdes ?",
    ["Sous couvert antiviral"],
    ["Stroma", "Inflammation"],
    "Usage",
    "Dans les formes stromales, les corticoïdes ne s’utilisent que sous couvert antiviral ; seuls, ils aggravent la kératite épithéliale.",
    SFO, saisie=unique("+Sous couvert antiviral", "En monothérapie d’emblée", "Contre-indiqués à vie", "En injection intraveineuse")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("herp-r-tox1", "168-17", "medicaments", "Toxicité des antiherpétiques", "match", 5,
    "Associer antiviral et toxicité",
    ["Associer"],
    ["Rein", "Hydratation"],
    "Toxicités",
    "Aciclovir et valaciclovir : néphrotoxicité par cristallurie (hydratation, adaptation à la fonction rénale), encéphalopathie chez l’insuffisant rénal ; foscarnet : néphrotoxicité, troubles phosphocalciques, ulcérations génitales ; ganciclovir : hématotoxicité.",
    PILLY, saisie=appariement(("Aciclovir IV", "Cristallurie"), ("Foscarnet", "Ulcérations génitales"), ("Ganciclovir", "Neutropénie"), ("Valaciclovir et insuffisance rénale", "Encéphalopathie"))))
C(Carte("herp-r-pcr1", "168-14", "biologie", "PCR des herpèsvirus", "multiple", 5,
    "Infections à HSV/VZV : indications de la PCR ?",
    ["Atteinte neurologique", "Forme atypique", "Femme enceinte", "Nouveau-né"],
    ["LCS", "Vésicule"],
    "Diagnostic",
    "Les formes typiques se diagnostiquent cliniquement ; PCR (écouvillonnage d’une vésicule, LCS, humeur aqueuse) si atteinte du système nerveux central, forme atypique ou grave, immunodéprimé, femme enceinte, nouveau-né, atteinte oculaire ; la sérologie n’a pas d’intérêt pour diagnostiquer une récurrence.",
    PILLY, saisie=multiple("+Atteinte neurologique", "+Forme atypique", "+Femme enceinte", "+Nouveau-né", "Herpès labial récidivant", "Zona thoracique de l’adulte")))
C(Carte("herp-r-tr1", "168-01", "mecanismes", "Transmission HSV et VZV", "truefalse", 4,
    "Transmission des herpèsvirus : vrai ou faux ?",
    ["Évaluer"],
    ["Contagiosité", "Croûtes"],
    "Transmission",
    "HSV : contact cutanéo-muqueux (HSV1 surtout oral, HSV2 surtout génital), excrétion virale asymptomatique possible, transmission de la mère à l’enfant lors de l’accouchement. VZV : varicelle très contagieuse (voie aérienne), de 1 à 2 jours avant l’éruption jusqu’aux croûtes ; le zona, contagieux par contact avec les vésicules, peut donner une varicelle à un sujet non immunisé.",
    PILLY, saisie=vrai_faux("V Excrétion asymptomatique d’HSV possible | Excrétion d’HSV réservée aux poussées visibles", "V Varicelle contagieuse 1 à 2 jours avant l’éruption | Varicelle contagieuse après les croûtes", "V Zona : varicelle possible chez un non-immunisé | Zona : zona chez le contact non immunisé")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("herp-t-pha1", "168-04", "mecanismes", "Phases des infections herpétiques", "order", 3,
    "Infection à HSV : séquence ?",
    ["Primo-infection", "Latence ganglionnaire", "Réactivation"],
    ["Récurrence", "Excrétion"],
    "Physiopathologie",
    "Herpèsvirus : primo-infection (souvent asymptomatique), latence ganglionnaire, puis réactivation (récurrence clinique ou excrétion asymptomatique pour l’HSV). Une méningo-encéphalite herpétique de l’adulte relève le plus souvent d’une réactivation.",
    PILLY, saisie=ordre("Primo-infection", "Latence ganglionnaire", "Réactivation")))
C(Carte("herp-t-dia1", "168-05", "biologie", "Diagnostic de l’herpès", "truefalse", 4,
    "Herpès cutanéomuqueux : vrai ou faux ?",
    ["Évaluer"],
    ["Clinique", "Lésion récente"],
    "Diagnostic",
    "Le diagnostic d’herpès est clinique dans les formes typiques ; en cas de doute, PCR HSV sur prélèvement de lésion récente. La sérologie n’a pas d’intérêt pour une récurrence. Primo-infection génitale : vulvovaginite ou balanite érosive très douloureuse ; récurrence : guérison sans cicatrice en 7 à 10 jours.",
    PILLY, saisie=vrai_faux("V PCR sur lésion récente | PCR sur croûte ancienne", "V Sérologie inutile pour une récurrence | Sérologie indispensable pour une récurrence", "V Guérison sans cicatrice | Cicatrice atrophique habituelle")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("herp-a-vir1", "168-03", "mecanismes", "Herpesvirus : caractéristiques", "truefalse", 3,
    "Herpèsvirus : vrai ou faux ?",
    ["Évaluer"],
    ["Latence", "Ganglion"],
    "Virologie",
    "Les herpèsvirus sont enveloppés, fragiles dans le milieu extérieur. Après la primo-infection, ils persistent à l’état latent dans les ganglions sensitifs (trijumeau pour HSV1, sacrés pour HSV2, rachidiens pour VZV) ; les anticorps ne protègent pas des récurrences, contrôlées par les lymphocytes T, d’où la gravité chez l’immunodéprimé.",
    PILLY, saisie=vrai_faux("V Anticorps non protecteurs des récurrences | Anticorps empêchant les récurrences", "V Contrôle par les lymphocytes T | Contrôle par les polynucléaires", "V Fragiles dans le milieu extérieur | Très résistants dans le milieu extérieur")))
C(Carte("herp-a-vir2", "168-03", "mecanismes", "Site de latence", "match", 3,
    "Virus et site de latence : appariez.",
    ["Appariement"],
    ["Latence", "Réactivation"],
    "Latence",
    "HSV1 : ganglion du trijumeau. HSV2 : ganglions sacrés. VZV : ganglions rachidiens et des nerfs crâniens. EBV : lymphocytes B.",
    PILLY, saisie=appariement(("HSV1", "Ganglion du trijumeau"), ("HSV2", "Ganglions sacrés"), ("VZV", "Ganglions rachidiens"), ("EBV", "Lymphocytes B"))))
C(Carte("herp-a-epi1", "168-02", "sante-publique", "Épidémiologie HSV et VZV", "truefalse", 3,
    "HSV et VZV : vrai ou faux ?",
    ["Évaluer"],
    ["Séroprévalence", "Âge"],
    "Épidémiologie",
    "La séroprévalence de l’HSV1 atteint environ deux tiers des adultes ; la varicelle survient surtout avant 10 ans ; le zona touche environ une personne sur quatre au cours de la vie, surtout après 50 ans.",
    PILLY, saisie=vrai_faux("V HSV1 chez environ deux tiers des adultes | HSV1 chez moins de 5 % des adultes", "V Zona chez une personne sur quatre | Zona chez une personne sur mille", "V Varicelle surtout avant 10 ans | Varicelle surtout après 60 ans")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("herp-c-zon1", "168-15", "medicaments", "Zona du sujet âgé", "unique", 3,
    "Zona après 50 ans : antiviral et délai ?",
    ["Valaciclovir dans les 72 h"],
    ["Douleurs post-zostériennes", "Âgé"],
    "Traitement",
    "Après 50 ans ou en cas de zona ophtalmique : valaciclovir dans les 72 h pour prévenir les douleurs post-zostériennes.",
    PILLY, saisie=unique("+Valaciclovir dans les 72 h", "Aciclovir topique", "Antibiotique local", "Corticoïdes oraux à forte dose")))
C(Carte("herp-c-var1", "168-15", "prises-en-charge", "Varicelle de l’enfant", "truefalse", 3,
    "Varicelle de l’enfant sain : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Éruption", "Surinfection"],
    "Traitement",
    "Traitement symptomatique : paracétamol, ongles courts, douche, antiseptique local si besoin ; AINS contre-indiqués (surinfections graves à streptocoque A) ; pas d’antiviral chez l’enfant sain.",
    PILLY, saisie=vrai_faux("V AINS contre-indiqués | AINS recommandés", "V Ongles courts | Ongles longs sans risque", "V Pas d’antiviral chez l’enfant sain | Antiviral pour chaque enfant")))
C(Carte("herp-c-var2", "168-15", "complications", "AINS et varicelle", "unique", 3,
    "Varicelle traitée par AINS : risque principal ?",
    ["Fasciite à streptocoque A"],
    ["Peau", "Iatrogénie"],
    "Risque",
    "Les AINS sont contre-indiqués dans la varicelle : risque de surinfections graves à streptocoque A (dermohypodermite nécrosante, fasciite).",
    PILLY, saisie=unique("+Fasciite à streptocoque A", "Encéphalite herpétique", "Hépatite fulminante", "Syndrome de Reye")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("herp-q2-gen1", "168-11", "signes", "Primo-infection herpétique génitale", "match", 3,
    "Ulcération génitale et cause : appariez.",
    ["Appariement"],
    ["Vulve", "Ulcération"],
    "Différencier",
    "Primo-infection HSV : vésicules rapidement érodées, multiples, douloureuses, sur une vulve œdématiée, adénopathies, fièvre, parfois rétention urinaire ; plus intense que les récurrences. Chancre syphilitique : unique, indolore, induré, à fond propre. Chancre mou : douloureux, à fond sale.",
    PILLY, saisie=appariement(("Érosions multiples douloureuses", "Herpès"), ("Ulcération unique indolore", "Syphilis"), ("Ulcération à fond sale douloureuse", "Chancre mou"))))

# --- couverture 2026-12 (vague 26) ---
C(Carte("herp-r2-var1", "168-10", "signes", "Varicelle : aspect", "multiple", 2,
    "Aspect typique d’une varicelle ?",
    ["Vésicules en goutte de rosée", "Éléments d’âges différents", "Début au cuir chevelu", "Prurit"],
    ["Enfant", "Éruption"],
    "Photographie",
    "Varicelle : éruption prurigineuse en plusieurs poussées, débutant au cuir chevelu et au tronc, vésicules en goutte de rosée puis ombiliquées et croûteuses ; la coexistence de macules, vésicules et croûtes (éléments d’âges différents) est caractéristique. Le zona est localisé à un dermatome.",
    PILLY, saisie=multiple("+Vésicules en goutte de rosée", "+Éléments d’âges différents", "+Début au cuir chevelu", "+Prurit", "Topographie limitée à un dermatome", "Bulles tendues sur peau saine")))
C(Carte("herp-r2-lab1", "168-12", "signes", "Herpès labial : aspect", "truefalse", 2,
    "Récidive d’herpès labial : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Lèvre", "Récurrence"],
    "Bouton de fièvre",
    "Herpès labial récurrent (« bouton de fièvre ») : prodromes (picotement, brûlure) quelques heures avant l’apparition d’un bouquet de vésicules sur base érythémateuse à la jonction cutanéomuqueuse, récidivant au même site ; facteurs déclenchants : fièvre, soleil, règles, stress.",
    PILLY, saisie=vrai_faux("V Vésicules en bouquet | Vésicules dispersées sur tout le corps", "V Récidive au même site | Récidive à un site différent", "V Picotement avant l’éruption | Éruption sans prodrome")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("herp-s2-zon1", "168-13", "signes", "Zona : aspect", "truefalse", 2,
    "Zona thoracique et ophtalmique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Éruption", "Dermatome"],
    "Photographie",
    "Zona : éruption vésiculeuse en bouquets, unilatérale, en bande sur un dermatome, s’arrêtant à la ligne médiane, précédée de douleurs. L’atteinte de la branche ophtalmique du trijumeau donne le zona ophtalmique ; des vésicules de la pointe du nez (signe de Hutchinson) font craindre une atteinte oculaire. Valaciclovir oral 7 jours dans les formes ophtalmiques ou après 50 ans.",
    PILLY, saisie=vrai_faux("V S’arrête à la ligne médiane | Traverse la ligne médiane", "V Pointe du nez : risque oculaire | Pointe du nez : sans signification", "V Ophtalmique : valaciclovir | Ophtalmique : abstention")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("herp-u2-vac1", "168-18", "medicaments", "Vaccins varicelle et zona", "truefalse", 3,
    "Vaccins contre la varicelle et le zona : vrai ou faux ?",
    ["Vrai/Faux"],
    ["VZV", "Recommandations"],
    "Indications",
    "Varicelle : 2 doses à 1 mois d’intervalle chez les adolescents de 12 à 18 ans, les femmes en âge de procréer et les professionnels de la petite enfance non immuns, les professionnels de santé, l’entourage d’immunodéprimés ; possible dans les 3 jours après un contact. Zona : vaccin recombinant (Shingrix) en 2 doses à 2 mois d’intervalle, recommandé depuis 2024 dès 65 ans et chez les immunodéprimés dès 18 ans ; il a remplacé le Zostavax (vivant).",
    HAS, saisie=vrai_faux("V Varicelle possible dans les 3 jours après contact | Varicelle contre-indiquée après un contact", "V Shingrix en 2 doses | Shingrix en dose unique", "V Shingrix possible chez l’immunodéprimé | Shingrix contre-indiqué chez l’immunodéprimé")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("herp-w2-oph1", "168-16", "medicaments", "Kératite herpétique", "truefalse", 3,
    "Kératite herpétique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil rouge", "Photophobie"],
    "Traitement",
    "Œil rouge douloureux avec photophobie et baisse visuelle : kératite herpétique (ulcère dendritique à la fluorescéine). Prise en charge : avis ophtalmologique, antiviral (aciclovir ou valaciclovir per os, ganciclovir gel), arrêt des lentilles. Corticoïdes locaux contre-indiqués sans avis spécialisé : ils aggravent la kératite épithéliale. Prophylaxie orale en cas de récurrences.",
    PILLY, saisie=vrai_faux("V Ulcère dendritique | Ulcère en carte de géographie sans dendrite", "V Corticoïdes locaux aggravants | Corticoïdes locaux en première ligne", "V Prophylaxie orale si récurrences | Prophylaxie orale dès le premier épisode")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("herp-x2-rec1", "168-06", "etiologies", "Facteurs de récurrence herpétique", "multiple", 2,
    "Facteurs déclenchant une récurrence herpétique ?",
    ["Exposition solaire", "Règles", "Infection intercurrente"],
    ["Virus", "Lèvre"],
    "Récurrence",
    "Facteurs de récurrence : exposition solaire (UV), fièvre et infection intercurrente, règles, stress, fatigue, traumatisme local, immunodépression. Un traitement antiviral prophylactique continu est proposé si au moins 6 récurrences par an.",
    PILLY, saisie=multiple("+Exposition solaire", "+Règles", "+Infection intercurrente", "Vaccination antigrippale", "Prise de vitamine D")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("herp-b3-ram1", "168-09", "complications", "Zona auriculaire", "multiple", 2,
    "Zona du ganglion géniculé (Ramsay-Hunt) : manifestations ?",
    ["Paralysie faciale périphérique", "Vésicules de la conque", "Surdité ou vertiges"],
    ["Zona", "Oreille"],
    "Géniculé",
    "Complications du zona : douleurs post-zostériennes (surtout après 50 ans), zona ophtalmique (kératite, uvéite, rarement nécrose rétinienne), zona auriculaire du ganglion géniculé avec éruption de la zone de Ramsay-Hunt, paralysie faciale périphérique et troubles cochléovestibulaires ; vascularite cérébrale ; formes disséminées de l’immunodéprimé.",
    PILLY, saisie=multiple("+Paralysie faciale périphérique", "+Vésicules de la conque", "+Surdité ou vertiges", "Ptosis", "Mydriase")))
C(Carte("herp-b3-dpz1", "168-09", "medicaments", "Douleurs post-zostériennes : traitement", "unique", 2,
    "Douleurs post-zostériennes : classe médicamenteuse de fond ?",
    ["Antidépresseur tricyclique"],
    ["Zona", "Neuropathie"],
    "Fond",
    "Douleurs post-zostériennes : douleur neuropathique persistant plus de 3 mois après l’éruption, surtout après 50 ans ; traitement par antidépresseurs tricycliques (amitriptyline), gabapentinoïdes, emplâtre de lidocaïne si douleur localisée ; les AINS sont peu efficaces.",
    HAS, saisie=unique("+Antidépresseur tricyclique", "AINS au long cours", "Corticoïde oral", "Antiviral oral prolongé pendant 3 mois")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("herp-c3-prim1", "168-11", "signes", "Primo-infection herpétique : signes", "multiple", 2,
    "Primo-infection herpétique génitale chez la femme : signes ?",
    ["Érosions polycycliques", "Œdème vulvaire", "Rétention urinaire"],
    ["Vulve", "Vésicule"],
    "Signes",
    "Primo-infection herpétique génitale symptomatique : vésicules rapidement érodées en ulcérations multiples, polycycliques, très douloureuses, sur une vulve œdématiée ; adénopathies inguinales sensibles, fièvre, parfois rétention urinaire (radiculomyélite sacrée) ; plus intense et plus longue que les récurrences.",
    PILLY, saisie=multiple("+Érosions polycycliques", "+Œdème vulvaire", "+Rétention urinaire", "Chancre unique indolore", "Bulles tendues")))
C(Carte("herp-c3-zpcr1", "168-08", "biologie", "Zona : PCR", "unique", 2,
    "Zona : indication de la PCR VZV ?",
    ["Forme atypique"],
    ["Zona", "Vésicule"],
    "Indication",
    "Le diagnostic de zona est clinique : douleurs radiculaires puis vésicules en bouquets unilatérales dans un dermatome (thoracique le plus souvent) ; PCR VZV sur liquide de vésicule seulement si forme atypique, atteinte grave ou immunodépression ; zona multimétamérique ou bilatéral : chercher une immunodépression.",
    PILLY, saisie=unique("+Forme atypique", "Zona thoracique typique", "Zona chez un sujet de plus de 50 ans", "Douleurs post-zostériennes")))
C(Carte("herp-c3-zop1", "168-08", "complications", "Zona ophtalmique : surveillance", "unique", 2,
    "Zona du front et de la paupière : avis à demander ?",
    ["Ophtalmologique"],
    ["Zona", "Visage"],
    "Avis",
    "Zona ophtalmique : atteinte du nerf ophtalmique (V1) ; vésicules sur l’aile du nez (signe de Hutchinson) prédisant une atteinte oculaire ; risque de kératite, uvéite, paralysies oculomotrices ; avis ophtalmologique systématique et valaciclovir.",
    PILLY, saisie=unique("+Ophtalmologique", "Dermatologique avant le traitement", "Neurochirurgical", "ORL urgent et biopsie")))
C(Carte("herp-c3-dpz1", "168-15", "medicaments", "Zona : antiviral et âge", "unique", 2,
    "Zona du sujet de plus de 50 ans : but du valaciclovir ?",
    ["Prévenir les douleurs post-zostériennes"],
    ["Zona", "Antiviral"],
    "But",
    "Zona : valaciclovir dans les 72 h après l’éruption chez le sujet de plus de 50 ans (prévention des douleurs post-zostériennes), en cas de zona ophtalmique ou d’immunodépression ; soins locaux (antiseptique local si besoin, douche quotidienne) ; varicelle de l’enfant sain : paracétamol, pas d’antiviral, pas d’AINS ni d’aspirine.",
    PILLY, saisie=unique("+Prévenir les douleurs post-zostériennes", "Éviter la contagion à l’entourage", "Éradiquer le virus latent des ganglions sensitifs", "Raccourcir de moitié la fièvre")))
C(Carte("herp-c3-soin1", "168-15", "prises-en-charge", "Varicelle : soins locaux", "multiple", 1,
    "Varicelle de l’enfant sain : soins recommandés ?",
    ["Douche quotidienne", "Ongles courts", "Paracétamol"],
    ["Varicelle", "Peau"],
    "Soins",
    "Varicelle de l’enfant sain : douche quotidienne à l’eau tiède et savon doux, ongles coupés courts, antiseptique local (chlorhexidine) si besoin, paracétamol pour la fièvre, antihistaminique sédatif si prurit ; pas de talc, de crème ou de pommade ; pas d’antiviral, pas d’AINS ni d’aspirine.",
    PILLY, saisie=multiple("+Douche quotidienne", "+Ongles courts", "+Paracétamol", "Talc sur les lésions", "Aspirine")))
C(Carte("herp-c3-muq1", "168-10", "signes", "Varicelle : atteinte des muqueuses", "vrai_faux", 2,
    "Éruption de varicelle : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Varicelle", "Photographie"],
    "Éruption",
    "Varicelle : éruption prurigineuse en plusieurs poussées successives, coexistence de macules, vésicules en goutte de rosée et croûtes (éléments d’âges différents), atteinte du cuir chevelu et des muqueuses (énanthème buccal) ; le zona est localisé à un dermatome ; l’impétigo donne des croûtes mélicériques.",
    PILLY, saisie=vrai_faux("V Atteinte des muqueuses possible | Muqueuses respectées", "V Cuir chevelu atteint | Cuir chevelu respecté", "F Lésions de même âge | Lésions d’âges différents")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("herp-d3-lab1", "168-12", "prises-en-charge", "Herpès labial récurrent : traitement", "unique", 2,
    "Herpès labial récurrent occasionnel : traitement ?",
    ["Symptomatique"],
    ["Lèvre", "Vésicules"],
    "Traitement",
    "Herpès labial récurrent (bouton de fièvre) : prodromes (brûlure, picotement) quelques heures avant l’apparition d’un bouquet de vésicules sur base érythémateuse à la jonction cutanéomuqueuse, croûtes, guérison en 7 à 10 jours ; facteurs déclenchants (fièvre, soleil, stress, règles) ; traitement symptomatique ; antiviral oral préventif si récurrences fréquentes (≥ 6 par an).",
    PILLY, saisie=unique("+Symptomatique", "Valaciclovir oral pendant 6 mois dès la première récurrence", "Aciclovir IV", "Antibiotique local")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("herp-e3-prev1", "168-06", "prises-en-charge", "Herpès récurrent : prévention", "multiple", 2,
    "Récurrences herpétiques fréquentes : mesures préventives ?",
    ["Photoprotection", "Valaciclovir au long cours", "Réévaluation après 6 à 12 mois"],
    ["Vésicules", "Récidive"],
    "Prévention",
    "Récurrences herpétiques : déclenchées par fièvre, soleil (UV), stress, règles, fatigue, traumatisme, immunodépression ; prévention : photoprotection, traitement antiviral suppressif (valaciclovir au long cours) si ≥ 6 récurrences par an, réévalué après 6-12 mois.",
    PILLY, saisie=multiple("+Photoprotection", "+Valaciclovir au long cours", "+Réévaluation après 6 à 12 mois", "Vaccin anti-HSV", "Antibiothérapie au long cours")))
C(Carte("herp-e3-pcr1", "168-14", "biologie", "PCR HSV : prélèvement", "unique", 2,
    "Suspicion d’encéphalite herpétique : prélèvement pour PCR ?",
    ["Liquide cérébrospinal"],
    ["Cerveau", "Virus"],
    "Prélèvement",
    "PCR HSV/VZV : indiquée dans les formes graves ou atypiques, chez l’immunodéprimé, la femme enceinte et le nouveau-né, et en cas d’atteinte neurologique (PCR dans le LCR en cas de méningo-encéphalite) ou oculaire ; diagnostic clinique suffisant dans les formes typiques (herpès labial, zona).",
    HAS, saisie=unique("+Liquide cérébrospinal", "Urines", "Selles", "Biopsie cutanée de la zone éruptive")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("herp-g3-trt1", "168-11", "medicaments", "Primo-infection herpétique génitale : traitement", "unique", 2,
    "Primo-infection herpétique génitale : traitement de référence ?",
    ["Valaciclovir 10 jours"],
    ["Herpès", "Antiviral"],
    "Traitement",
    "Primo-infection herpétique génitale : valaciclovir 500 mg × 2/j (ou aciclovir) pendant 10 jours, débuté le plus tôt possible ; antalgiques, soins locaux ; récurrences : traitement court ou préventif si ≥ 6 récurrences/an ; dépistage des autres IST.",
    PILLY, saisie=unique("+Valaciclovir 10 jours", "Valaciclovir dose unique", "Aciclovir en crème", "Abstention thérapeutique")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("herp-h3-lab1", "168-12", "maladies", "Herpès labial : aspect", "truefalse", 1,
    "Herpès labial récurrent : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Lèvre", "Virus"],
    "Récurrence",
    "Herpès labial (bouton de fièvre) : brûlure quelques heures avant l’apparition d’un bouquet de vésicules sur base érythémateuse à la jonction cutanéomuqueuse, évoluant en croûtes et guérissant sans cicatrice en 7 à 10 jours ; facteurs déclenchants (soleil, fièvre, stress, règles) ; antiviral oral préventif si récurrences fréquentes (≥ 6 par an).",
    PILLY, saisie=vrai_faux("V Guérit sans cicatrice | Guérit avec cicatrice", "V Prévention si ≥ 6 récurrences par an | Prévention dès la première récurrence", "F Vésicules dispersées sur le visage | Bouquet de vésicules à la jonction cutanéomuqueuse")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("herp-i3-zona1", "168-15", "medicaments", "Zona : antiviral", "multiple", 2,
    "Zona : indications du valaciclovir ?",
    ["Sujet de plus de 50 ans", "Zona ophtalmique", "Immunodépression"],
    ["Virus", "Douleur"],
    "Antiviral",
    "Zona : valaciclovir 1 g trois fois par jour pendant 7 jours, dans les 72 h, chez le sujet de plus de 50 ans pour prévenir les douleurs post-zostériennes, en cas de zona ophtalmique ou d’immunodépression ; soins locaux (toilette au savon doux, antiseptique local si besoin) ; pas d’aspirine chez l’enfant (syndrome de Reye) ; AINS déconseillés (dermohypodermite nécrosante).",
    PILLY, saisie=multiple("+Sujet de plus de 50 ans", "+Zona ophtalmique", "+Immunodépression", "Zona intercostal de l’enfant sain", "Zona de l’adulte jeune au 7e jour")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("herp-l3-pi1", "168-11", "signes", "Primo-infection herpétique génitale", "truefalse", 2,
    "Primo-infection herpétique génitale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Herpès", "Vulve"],
    "Primo-infection",
    "Primo-infection génitale HSV : vésicules rapidement érodées en ulcérations multiples, douloureuses, sur une vulve œdématiée, fièvre, adénopathies inguinales, plus intense que les récurrences ; complications : rétention urinaire, radiculomyélite sacrée ; traitement : valaciclovir 500 mg × 2/j pendant 10 jours ; préventif si ≥ 6 récurrences/an ; le chancre syphilitique est unique, indolore, induré.",
    PILLY, saisie=vrai_faux("V Ulcérations multiples douloureuses | Ulcération unique indolore", "V Plus intense que les récurrences | Moins intense que les récurrences", "F Préventif dès 2 récurrences par an | Préventif si au moins 6 récurrences par an")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("herp-o3-gen1", "168-11", "maladies", "Primo-infection herpétique génitale", "truefalse", 2,
    "Herpès génital, premier épisode : clinique et complications, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Herpès", "Génital"],
    "Primo-infection",
    "Primo-infection génitale à HSV (HSV-2 ou HSV-1) : vésicules rapidement érodées en ulcérations multiples, douloureuses, sur une vulve œdématiée, adénopathies inguinales, fièvre, dysurie ; complications : rétention d’urine, méningite, radiculomyélite sacrée ; traitement débuté le plus tôt possible par valaciclovir 500 mg × 2/j pendant 10 jours (aciclovir) ; récurrences : traitement court.",
    PILLY, saisie=vrai_faux("V Ulcérations multiples douloureuses | Ulcération unique indolore", "V Valaciclovir 10 jours | Valaciclovir 1 jour", "F Rétention d’urine impossible | Rétention d’urine possible")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-168-01", "168-01", "sante-publique", "Herpès et varicelle", "unique", 5,
    "Varicelle : jusqu’à quand le malade est-il contagieux ?",
    ["Croûtes sur tous les éléments"],
    ["Environ 7 jours", "Isolement air"],
    "Santé publique",
    "De 1-2 jours avant l’éruption jusqu’à l’assèchement de toutes les vésicules.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Croûtes sur tous les éléments", "Fin de la fièvre", "24 heures", "Chute des cheveux")))
C(Carte("v70-168-02", "168-05", "signes", "Herpès", "unique", 5,
    "Primo-infection herpétique orale de l’enfant : tableau ?",
    ["Gingivostomatite fébrile"],
    ["Refus de manger", "Haleine fétide"],
    "Sémiologie",
    "Fièvre, érosions buccales diffuses, dysphagie, adénopathies, 10-15 jours.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Gingivostomatite fébrile", "Bouquet labial", "Vésicules ombiliquées du tronc", "Aphte unique")))
C(Carte("v70-168-03", "168-07", "medicaments", "Varicelle", "unique", 5,
    "Varicelle de l’adulte avec dyspnée : traitement ?",
    ["Aciclovir IV"],
    ["Pneumopathie", "Fumeur, femme enceinte"],
    "Repère",
    "La pneumopathie varicelleuse impose l’aciclovir IV 10 mg/kg/8 h.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Aciclovir IV", "Valaciclovir 1 dose", "Corticoïde", "Amoxicilline")))
C(Carte("v70-168-04", "168-13", "signes", "Zona", "unique", 5,
    "Zona qui dépasse la ligne médiane ou plusieurs dermatomes : que chercher ?",
    ["Immunodépression"],
    ["VIH", "Aciclovir IV"],
    "Sémiologie",
    "Un zona étendu, multimétamérique ou récidivant impose la recherche d’un déficit immunitaire.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Immunodépression", "Hypertension", "Diabète insipide", "Grossesse")))
C(Carte("v70-168-05", "168-17", "medicaments", "Aciclovir", "unique", 5,
    "Aciclovir IV : comment prévenir la néphrotoxicité ?",
    ["Hydratation et perfusion lente"],
    ["Cristaux", "Une heure"],
    "Traitement",
    "Perfusion sur 1 h, hydratation, adaptation à la clairance préviennent la cristallurie.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Hydratation et perfusion lente", "Bolus rapide", "Injection IM", "Alcalinisation et restriction hydrique")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-168-06", "168-05", "signes", "Herpès", "unique", 4,
    "Récurrence herpétique : quelle sensation la précède de quelques heures ?",
    ["Picotements"],
    ["Même endroit", "Soleil, règles"],
    "Sémiologie",
    "Prodromes : brûlure, picotement au site habituel.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Picotements", "Fièvre à 40 °C", "Adénopathie géante", "Hypoesthésie du bras")))
C(Carte("v70-168-07", "168-07", "medicaments", "Varicelle", "unique", 4,
    "Varicelle de l’enfant : quel médicament favorise la surinfection grave ?",
    ["Ibuprofène"],
    ["Fasciite", "AINS"],
    "Traitement",
    "AINS contre-indiqués : surinfections à streptocoque A.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Ibuprofène", "Paracétamol", "Aciclovir", "Antihistaminique")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-168-08", "168-04", "mecanismes", "Herpès virus", "unique", 4,
    "HSV et VZV : où persistent-ils entre deux poussées ?",
    ["Ganglions sensitifs"],
    ["Latence", "Trajet nerveux"],
    "Mécanisme",
    "EBV persiste dans les lymphocytes B, CMV dans les cellules myéloïdes.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Ganglions sensitifs", "Foie", "Lymphocytes B", "Rate")))
C(Carte("v70-168-09", "168-04", "mecanismes", "Herpès virus", "unique", 5,
    "EBV : dans quelle cellule reste-t-il latent ?",
    ["Lymphocyte B"],
    ["Récepteur CD21", "Lymphomes associés"],
    "Mécanisme",
    "D’où les lymphomes liés à l’EBV en cas d’immunodépression.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Lymphocyte B", "Lymphocyte T CD4", "Neurone sensitif", "Hépatocyte")))
C(Carte("v70-168-10", "168-07", "seuils", "Varicelle", "unique", 3,
    "Varicelle : à partir de quand le malade est-il contagieux ?",
    ["2 jours avant l’éruption"],
    ["Voie aérienne", "Jusqu’aux croûtes"],
    "Délai",
    "La contagion dure de 48 heures avant l’éruption à la chute des dernières vésicules.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+2 jours avant l’éruption", "Au stade de croûtes", "1 semaine après l’éruption", "Dès le contage")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-168-11", "168-05", "signes", "Herpès", "unique", 6,
    "Herpès : quel facteur courant déclenche une récurrence labiale ?",
    ["Soleil"],
    ["Fièvre, règles, stress aussi", "Même endroit"],
    "Risque",
    "D’où le stick protecteur au ski.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Soleil", "Vitamine C", "Sommeil", "Eau froide")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-168-12", "168-05", "mecanismes", "Herpès", "unique", 7,
    "Herpès labial : où le virus reste-t-il latent ?",
    ["Ganglion trigéminé"],
    ["Neurone sensitif", "HSV-1"],
    "Microbiologie",
    "HSV-2 génital réside surtout dans les ganglions sacrés.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Ganglion trigéminé", "Foie", "Ganglion sacré", "Glande parotide")))
C(Carte("v70-168-13", "168-07", "complications", "Varicelle", "unique", 7,
    "Varicelle de la femme enceinte : quel organe maternel est menacé ?",
    ["Poumon"],
    ["Troisième trimestre", "Aciclovir IV si signes"],
    "Anatomie",
    "Tabac et immunodépression aggravent aussi le risque.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Poumon", "Rein", "Pancréas", "Cœur")))
C(Carte("v70-168-14", "168-08", "signes", "Zona", "unique", 6,
    "Zona : de combien la douleur précède-t-elle l’éruption ?",
    ["Quelques jours"],
    ["Fourmillements", "Errance diagnostique"],
    "Sémiologie",
    "Elle peut mimer une colique ou un angor.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Quelques jours", "Quelques minutes", "Plusieurs mois", "Un an")))
C(Carte("v70-168-15", "168-09", "complications", "Zona", "unique", 8,
    "Zona ophtalmique puis hémiplégie controlatérale : quelle complication ?",
    ["Vascularite cérébrale"],
    ["Semaines après", "Territoire sylvien"],
    "Repère",
    "PCR et anticorps VZV du LCS, aciclovir IV.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Vascularite cérébrale", "Méningiome", "Syndrome de Guillain-Barré", "Myélite")))
C(Carte("v70-168-16", "168-13", "signes", "Zona", "unique", 6,
    "Vésicules du front, de la paupière et du nez : quel territoire ?",
    ["Nerf ophtalmique"],
    ["Branche V1", "Ne dépasse pas le milieu"],
    "Sémiologie",
    "Examen ophtalmologique le jour même.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Nerf ophtalmique", "Nerf maxillaire", "Nerf mandibulaire", "Nerf facial")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-168-17", "168-01", "mecanismes", "Herpès et varicelle", "unique", 7,
    "Varicelle : quel taux d’attaque dans une fratrie non immunisée ?",
    ["≈ 90 %"],
    ["Transmission aérienne", "Contage familial"],
    "Mécanisme",
    "R0 autour de 10.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+≈ 90 %", "≈ 5 %", "≈ 20 %", "≈ 10 %")))
C(Carte("v70-168-18", "168-01", "mecanismes", "Herpès et varicelle", "unique", 7,
    "HSV : dans quel tissu le virus reste-t-il latent ?",
    ["Ganglion sensitif"],
    ["Trijumeau, racines sacrées", "Réactivations"],
    "Microbiologie",
    "Même principe pour le VZV.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Ganglion sensitif", "Muscle", "Foie", "Glande salivaire")))
C(Carte("v70-168-19", "168-01", "etiologies", "Herpès et varicelle", "unique", 7,
    "Herpès du nouveau-né : quel moment de contamination domine ?",
    ["L’accouchement"],
    ["Filière génitale", "Primo-infection maternelle récente"],
    "Étiologie",
    "Césarienne si lésions en travail.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+L’accouchement", "Le premier trimestre", "L’allaitement", "La crèche")))
C(Carte("v70-168-20", "168-10", "signes", "Varicelle", "unique", 7,
    "Varicelle : par quoi débute chaque élément ?",
    ["Macule rose"],
    ["Vésicule en 24 heures", "Puis dessiccation"],
    "Sémiologie",
    "Poussées successives en 3 à 4 jours.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Macule rose", "Bulle hémorragique", "Pustule", "Nodule")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-168-21", "168-04", "signes", "Herpèsvirus", "unique", 7,
    "Quel herpèsvirus cause la maladie de Kaposi ?",
    ["HHV-8"],
    ["Plaques violines", "VIH, greffé"],
    "Sémiologie",
    "Lymphome des séreuses aussi.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+HHV-8", "HHV-6", "EBV", "CMV")))
C(Carte("v70-168-22", "168-14", "medicaments", "Herpès", "unique", 7,
    "Encéphalite herpétique : quel traitement avant le résultat de la PCR ?",
    ["Aciclovir IV"],
    ["10 mg/kg toutes les 8 h", "14 à 21 jours"],
    "Repère",
    "Hydratation : néphrotoxique.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Aciclovir IV", "Valaciclovir oral", "Ganciclovir", "Corticoïde seul")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-168-23", "168-02", "sante-publique", "Herpèsvirus", "unique", 7,
    "Zona : quelle proportion d’entre nous en fera un ?",
    ["≈ 1 sur 4"],
    ["Âge > 50 ans", "Déficit cellulaire"],
    "Santé publique",
    "Douleurs post-zostériennes : ≈ 10-20 %.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+≈ 1 sur 4", "≈ 1 sur 2", "3 sur 4", "≈ 1 sur 1 000")))
C(Carte("v71-168-01", "168-15", "medicaments", "Valaciclovir du zona", "unique", 6,
    "Zona après 50 ans : quelle posologie de valaciclovir ?",
    ["1 g trois fois par jour"],
    ["7 jours", "Dans les 72 heures"],
    "Dose",
    "1 g × 3 par jour pendant 7 jours, à débuter dans les 72 h, pour prévenir les douleurs post-zostériennes. Adapter à la fonction rénale.",
    ("SPILF, 1998", "https://www.infectiologie.com/"), saisie=unique("+1 g trois fois par jour", "500 mg par jour", "200 mg cinq fois par jour", "3 g en une prise")))
C(Carte("v71-168-02", "168-18", "seuils", "Vaccin varicelle après contact", "unique", 7,
    "Adulte non immunisé exposé à la varicelle : sous combien de jours le vacciner ?",
    ["3 jours"],
    ["Vaccin vivant atténué", "Contre-indiqué pendant la grossesse"],
    "Délai",
    "La vaccination dans les trois jours qui suivent l’exposition évite ou atténue la maladie. Femme enceinte ou immunodéprimé : immunoglobulines spécifiques.",
    ("HAS · Recommandation vaccinale contre le zona, place du vaccin Shingrix, 2024", "https://www.has-sante.fr"), saisie=unique("+3 jours", "10 jours", "21 jours", "30 jours")))
C(Carte("v71-168-03", "168-16", "signes", "Kératite herpétique", "unique", 7,
    "Kératite herpétique : que devient la sensibilité de la cornée ?",
    ["Elle diminue"],
    ["Coton ou esthésiomètre", "Récidives"],
    "Sensibilité",
    "Le virus abîme les terminaisons du trijumeau. L’œil peut être peu douloureux malgré un ulcère.",
    ("Société française d’ophtalmologie · Kératites herpétiques et zona ophtalmique", "https://www.sfo-online.fr"), saisie=unique("+Elle diminue", "Elle augmente", "Elle reste normale", "Elle alterne")))
C(Carte("v71-168-04", "168-16", "medicaments", "Nécrose rétinienne aiguë", "unique", 9,
    "Nécrose rétinienne aiguë à HSV : par quelle voie donner l’aciclovir ?",
    ["Intraveineuse"],
    ["Urgence visuelle", "Hospitalisation"],
    "Voie",
    "La rétine est détruite en quelques jours, avec un risque de décollement. Une injection intravitréenne peut s’ajouter.",
    ("Société française d’ophtalmologie · Kératites herpétiques et zona ophtalmique", "https://www.sfo-online.fr"), saisie=unique("+Intraveineuse", "Pommade ophtalmique", "Collyre", "Inhalée")))
C(Carte("v71-168-05", "168-16", "biologie", "Kératite herpétique", "unique", 4,
    "Kératite herpétique : quel colorant révèle l’ulcère à la lampe à fente ?",
    ["Fluorescéine"],
    ["Lumière bleue", "Aspect en branche"],
    "Colorant",
    "L’ulcère se colore en vert, avec un dessin en feuille de fougère.",
    ("Société française d’ophtalmologie · Kératites herpétiques et zona ophtalmique", "https://www.sfo-online.fr"), saisie=unique("+Fluorescéine", "Bleu de méthylène", "Lugol", "Vert d’indocyanine")))
C(Carte("v71-168-06", "168-12", "maladies", "Vésicules récidivantes", "unique", 3,
    "Picotements de la lèvre, puis vésicules groupées au même endroit chaque hiver : diagnostic ?",
    ["Herpès labial récurrent"],
    ["HSV-1", "Bord de la lèvre"],
    "Diagnostic",
    "Le virus reste latent dans le ganglion de Gasser. Le soleil, la fièvre et la fatigue le réveillent.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Herpès labial récurrent", "Impétigo", "Perlèche", "Aphtose")))
C(Carte("v71-168-07", "168-12", "signes", "Durée d’une poussée", "unique", 3,
    "Bouton de fièvre : au bout de combien de temps la croûte tombe-t-elle ?",
    ["7 à 10 jours"],
    ["Sans cicatrice", "Contagieux au début"],
    "Durée",
    "Les vésicules se rompent, une croûte se forme, la peau guérit sans marque.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+7 à 10 jours", "24 heures", "3 semaines", "2 mois")))
C(Carte("v71-168-08", "168-18", "prises-en-charge", "Vacciner après contact", "unique", 6,
    "Après contact avec une varicelle, quel délai laisse le vaccin utile ?",
    ["3 jours, au plus 5"],
    ["Adulte sans antécédent", "Hors grossesse"],
    "Délai",
    "Femme enceinte non immunisée : ce sont les immunoglobulines, car le vaccin est vivant.",
    ("HAS · Recommandation vaccinale contre le zona, place du vaccin Shingrix, 2024", "https://www.has-sante.fr"), saisie=unique("+3 jours, au plus 5", "24 heures au plus", "3 semaines", "2 mois")))
C(Carte("v71-168-09", "168-16", "signes", "Cornée endormie", "unique", 6,
    "Quelle fonction de la cornée l’herpès fait-il baisser ?",
    ["Sensibilité"],
    ["Test au coton", "Récidives"],
    "Fonction",
    "Une cornée peu sensible cicatrise mal : ulcère neurotrophique.",
    ("Société française d’ophtalmologie · Kératites herpétiques et zona ophtalmique", "https://www.sfo-online.fr"), saisie=unique("+Sensibilité", "Courbure", "Couleur", "Épaisseur")))
C(Carte("v71-168-10", "168-16", "medicaments", "Colorant jaune", "unique", 4,
    "Quel colorant montre l’ulcère en feuille de fougère ?",
    ["Fluorescéine"],
    ["Lumière bleue", "Lampe à fente"],
    "Colorant",
    "Ne pas prescrire de corticoïde avant ce test devant un œil rouge.",
    ("Société française d’ophtalmologie · Kératites herpétiques et zona ophtalmique", "https://www.sfo-online.fr"), saisie=unique("+Fluorescéine", "Bleu de méthylène", "Lugol", "Carmin")))
C(Carte("v71-168-11", "168-16", "medicaments", "Rétine qui meurt", "unique", 6,
    "Comment administrer l’antiviral quand l’herpès détruit la rétine ?",
    ["Intraveineuse"],
    ["Hospitalisation", "Deuxième œil menacé"],
    "Voie",
    "Des injections dans le vitré s’y ajoutent souvent.",
    ("Société française d’ophtalmologie · Kératites herpétiques et zona ophtalmique", "https://www.sfo-online.fr"), saisie=unique("+Intraveineuse", "Collyre", "Inhalée", "Cutanée")))
C(Carte("v71-168-12", "168-16", "medicaments", "Corticoïde, jamais seul", "unique", 4,
    "Kératite à HSV avec atteinte profonde : à quelle condition un corticoïde local ?",
    ["Sous couvert antiviral"],
    ["Avis ophtalmologique", "Épithélium cicatrisé"],
    "Condition",
    "Prescrit seul, il aggrave une ulcération dendritique.",
    ("Société française d’ophtalmologie · Kératites herpétiques et zona ophtalmique", "https://www.sfo-online.fr"), saisie=unique("+Sous couvert antiviral", "Après un antibiotique local", "Avec un anesthésique", "Une fois la cornée ulcérée")))
C(Carte("v71-168-13", "168-16", "signes", "Le coton ne le gêne pas", "unique", 4,
    "Que teste-t-on avec une mèche de coton sur un œil herpétique ?",
    ["Sensibilité"],
    ["Hypoesthésie", "Ulcère neurotrophique"],
    "Fonction",
    "Une cornée insensible cicatrise mal.",
    ("Société française d’ophtalmologie · Kératites herpétiques et zona ophtalmique", "https://www.sfo-online.fr"), saisie=unique("+Sensibilité", "Transparence", "Pression", "Sécrétion lacrymale")))
C(Carte("v71-168-14", "168-07", "complications", "Croûtes jaunes", "unique", 2,
    "Vésicules grattées, croûtes mielleuses, fièvre qui remonte à J5 : quelle complication ?",
    ["Surinfection bactérienne cutanée"],
    ["Staphylocoque et streptocoque", "Ongles courts"],
    "Complication",
    "Ongles courts et savon doux la préviennent.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Surinfection bactérienne cutanée", "Zona précoce", "Encéphalite postérieure", "Pneumopathie virale")))
C(Carte("v71-168-15", "168-07", "medicaments", "Poumon et vésicules", "unique", 3,
    "Fumeur de 40 ans, vésicules et toux, micronodules au scanner : quel traitement ?",
    ["Aciclovir IV"],
    ["Hospitalisation", "Isolement air et contact"],
    "Traitement",
    "La voie intraveineuse s’impose à l’hôpital.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Aciclovir IV", "Amoxicilline orale", "Corticoïde inhalé", "Valaciclovir en ambulatoire")))
C(Carte("v71-168-16", "168-07", "medicaments", "Fièvre et vésicules", "unique", 2,
    "Enfant fébrile couvert de vésicules : quel antalgique proscrire ?",
    ["Ibuprofène"],
    ["Fasciite nécrosante", "Paracétamol permis"],
    "Médicament",
    "Les AINS favorisent les infections graves des tissus mous.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Ibuprofène", "Paracétamol en sirop", "Antihistaminique oral", "Chlorhexidine")))
C(Carte("v71-168-17", "168-07", "sante-publique", "Contagieux trop tôt", "unique", 3,
    "Contage de varicelle à l’école : à partir de quel moment l’enfant transmettait-il ?",
    ["2 jours avant l’éruption"],
    ["Jusqu’aux croûtes", "Voie aérienne"],
    "Moment",
    "Il le reste jusqu’à la chute en croûtes.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+2 jours avant l’éruption", "Le jour des premières croûtes", "10 jours avant l’éruption", "3 jours après la fièvre")))
C(Carte("v71-168-18", "168-07", "complications", "Mère non immunisée", "unique", 3,
    "Varicelle au 3e trimestre : quelle atteinte maternelle met la vie en jeu ?",
    ["Poumon"],
    ["Dyspnée", "Aciclovir intraveineux"],
    "Organe",
    "La pneumopathie varicelleuse est grave chez elle.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Poumon", "Foie, avec hépatite", "Rein", "Rate")))
C(Carte("v71-168-19", "168-09", "medicaments", "Un pansement qui endort", "unique", 2,
    "Allodynie séquellaire localisée du thorax chez un âgé fragile : quel traitement local ?",
    ["Emplâtre de lidocaïne"],
    ["Douze heures sur vingt-quatre", "Peau intacte"],
    "Traitement",
    "Il est posé sur une peau saine.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Emplâtre de lidocaïne", "Capsaïcine à 8 % en première ligne", "Gel anti-inflammatoire", "Morphine cutanée")))
C(Carte("v71-168-20", "168-09", "medicaments", "Pas pour la déprime", "unique", 2,
    "Brûlures et décharges après zona : quelle classe à faible dose ?",
    ["Antidépresseur tricyclique"],
    ["Amitriptyline", "Prudence si glaucome"],
    "Classe",
    "Gabapentine et duloxétine sont d’autres options.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Antidépresseur tricyclique", "Opioïde fort à libération rapide", "Paracétamol codéiné", "Benzodiazépine")))
C(Carte("v71-168-21", "168-09", "complications", "Le virus dans l’artère", "unique", 3,
    "AVC quelques semaines après un zona du V1 : quel mécanisme ?",
    ["Vascularite cérébrale"],
    ["PCR VZV dans le LCR", "Aciclovir IV"],
    "Complication",
    "Elle se traite par aciclovir IV et corticoïdes.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Vascularite cérébrale", "Embolie d’origine cardiaque", "Thrombophlébite", "Hypertension maligne")))
C(Carte("v71-168-22", "168-10", "maladies", "Un ciel étoilé", "unique", 1,
    "Vésicules d’âges différents, cuir chevelu compris : quelle maladie ?",
    ["Varicelle"],
    ["Prurit", "Poussées successives"],
    "Maladie",
    "L’éviction scolaire n’est pas obligatoire.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Varicelle", "Mpox", "Syndrome pieds-mains-bouche", "Gale")))
C(Carte("v71-168-23", "168-10", "maladies", "Couleur de miel", "unique", 1,
    "Croûtes jaunes autour de la bouche, contagieuses : quel diagnostic ?",
    ["Impétigo"],
    ["Staphylocoque ou streptocoque", "Mupirocine"],
    "Diagnostic",
    "Une forme peu étendue se traite localement.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Impétigo", "Herpès labial récidivant", "Eczéma atopique", "Perlèche")))
C(Carte("v71-168-24", "168-10", "maladies", "Tous au même stade", "unique", 2,
    "Pustules ombiliquées toutes au même stade, ganglions de l’aine : quelle maladie ?",
    ["Mpox"],
    ["Contact intime", "Isolement"],
    "Maladie",
    "C’est une maladie à déclaration obligatoire.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Mpox", "Varicelle de l’adulte", "Syphilis secondaire", "Acné")))
C(Carte("v71-168-25", "168-10", "signes", "Avant la vésicule", "unique", 2,
    "Varicelle : quelle est la toute première forme d’un bouton ?",
    ["Macule rose"],
    ["Vésicule en quelques heures", "Goutte de rosée"],
    "Lésion",
    "La vésicule apparaît en moins d’un jour.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Macule rose", "Croûte brune", "Nodule ferme", "Pustule jaune")))
C(Carte("v71-168-26", "168-01", "signes", "Le feu vert du retour", "unique", 2,
    "Boutons de varicelle : quel aspect autorise à revoir une femme enceinte ?",
    ["Croûtes sur tous les éléments"],
    ["Environ sept jours", "Éviction des sujets fragiles"],
    "Aspect",
    "Il est atteint vers le septième jour.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Croûtes sur tous les éléments", "Vésicules encore claires", "Fièvre tombée depuis la veille", "Disparition totale des cicatrices")))
C(Carte("v71-168-27", "168-01", "seuils", "Toute la fratrie y passe", "unique", 2,
    "Varicelle introduite dans un foyer : quelle part des non-immuns tombera malade ?",
    ["≈ 90 %"],
    ["Transmission par l’air", "Dès deux jours avant l’éruption"],
    "Proportion",
    "La contagion commence deux jours avant l’éruption.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+≈ 90 %", "≈ 10 %", "≈ 30 %", "≈ 50 %")))
C(Carte("v71-168-28", "168-01", "mecanismes", "Là où il se cache", "unique", 1,
    "Bouton de fièvre : où le virus se réfugie-t-il entre deux crises ?",
    ["Ganglion sensitif"],
    ["Neurone", "Antiviraux sans effet"],
    "Site",
    "Aucun antiviral ne l’en déloge.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Ganglion sensitif", "Moelle osseuse", "Foie", "Muqueuse de la lèvre")))
C(Carte("v71-168-29", "168-01", "sante-publique", "Le passage à risque", "unique", 2,
    "Herpès génital maternel : quel moment menace le plus l’enfant ?",
    ["L’accouchement"],
    ["Primo-infection du dernier mois", "Césarienne discutée"],
    "Moment",
    "Une primo-infection du dernier mois fait discuter la césarienne.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+L’accouchement", "Le premier trimestre", "L’allaitement", "La conception")))
C(Carte("v71-168-30", "168-04", "mecanismes", "Le point de départ du zona", "unique", 1,
    "D’où repart le virus quand survient un zona ?",
    ["Ganglions sensitifs"],
    ["Trajet d’une racine", "Douleur avant l’éruption"],
    "Site",
    "Il descend ensuite le long du nerf jusqu’à la peau.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Ganglions sensitifs", "Lymphocytes circulants", "Bulbes pileux", "Muqueuse nasale")))
C(Carte("v71-168-31", "168-04", "mecanismes", "Immortalisée par l’EBV", "unique", 2,
    "Quelle cellule immortalisée par l’EBV peut donner un lymphome de Burkitt ?",
    ["Lymphocyte B"],
    ["Récepteur CD21", "Réservoir à vie"],
    "Cellule",
    "Le virus y entre par le récepteur CD21.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Lymphocyte B", "Lymphocyte T", "Plaquette", "Hépatocyte")))
C(Carte("v71-168-32", "168-04", "germes", "Un virus, deux proliférations", "unique", 2,
    "Quel virus cause à la fois Kaposi et maladie de Castleman multicentrique ?",
    ["HHV-8"],
    ["Greffés, sida", "Transmission salivaire et sexuelle"],
    "Virus",
    "Il profite d’une immunodépression pour proliférer.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+HHV-8", "HHV-6", "EBV", "CMV")))
C(Carte("v71-168-33", "168-16", "signes", "Le coton qui ne fait rien", "unique", 2,
    "Test au coton après des kératites herpétiques : comment évolue la sensibilité cornéenne ?",
    ["Elle diminue"],
    ["Atteinte du V1", "Kératite neurotrophique"],
    "Évolution",
    "D’où le risque d’ulcère neurotrophique indolore.",
    ("Société française d’ophtalmologie · Kératites herpétiques et zona ophtalmique", "https://www.sfo-online.fr"), saisie=unique("+Elle diminue", "Elle augmente", "Elle reste intacte", "Elle devient douloureuse")))
C(Carte("v71-168-34", "168-05", "signes", "Annoncé par la peau", "unique", 1,
    "Avant chaque bouton de fièvre : quelle sensation prévient le malade ?",
    ["Picotements"],
    ["Prodrome de quelques heures", "Moment idéal pour traiter"],
    "Sensation",
    "Le traitement agit mieux dès ce moment.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Picotements", "Anesthésie complète", "Froid glacial", "Crampe")))
C(Carte("v71-168-35", "168-05", "etiologies", "Le bouton des vacances", "unique", 1,
    "Récidive d’herpès labial après une journée de ski : quel déclencheur ?",
    ["Soleil"],
    ["Stick protecteur", "Fièvre, règles, stress aussi"],
    "Déclencheur",
    "La fièvre, les règles et le stress jouent aussi.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Soleil", "Altitude seule", "Déshydratation", "Effort musculaire")))
C(Carte("v71-168-36", "168-05", "mecanismes", "Endormi dans un nerf", "unique", 1,
    "Entre deux boutons de fièvre : où se cache le virus herpès simplex 1 ?",
    ["Ganglion trigéminé"],
    ["Neurone sensitif", "Hors d’atteinte de l’aciclovir"],
    "Siège",
    "L’aciclovir ne l’y atteint pas.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Ganglion trigéminé", "Ganglion cervical", "Moelle osseuse", "Rate")))
C(Carte("v71-168-37", "168-05", "biologie", "Écouvillonner l’ulcération", "unique", 2,
    "Prélèvement du plancher de la lésion, typage 1 ou 2 : quel examen ?",
    ["PCR sur écouvillon"],
    ["Prélèvement du plancher", "Typage 1 ou 2"],
    "Examen",
    "Elle précise aussi le type 1 ou 2.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+PCR sur écouvillon", "Sérologie HSV", "Biopsie systématique", "Coloration de Gram")))
C(Carte("v71-168-38", "168-05", "signes", "Une bouche en feu à 3 ans", "unique", 1,
    "Enfant de 3 ans, fièvre élevée, refus de boire, gencives rouges, vésicules : quel tableau ?",
    ["Gingivostomatite herpétique"],
    ["Primo-infection HSV-1", "Déshydratation à prévenir"],
    "Tableau",
    "La déshydratation en est le risque immédiat.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Gingivostomatite herpétique", "Syndrome pieds-mains-bouche", "Muguet", "Angine streptococcique")))
C(Carte("v71-168-39", "168-11", "signes", "Une première fois très douloureuse", "unique", 1,
    "Premiers rapports, fièvre, vulve à vif : quel diagnostic devant des érosions en bouquet ?",
    ["Primo-infection herpétique"],
    ["Contours polycycliques", "Dysurie"],
    "Diagnostic",
    "Le traitement par valaciclovir dure 10 jours.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Primo-infection herpétique", "Candidose vulvaire", "Lichen scléreux", "Condylomes acuminés")))
C(Carte("v71-168-40", "168-11", "signes", "Palper les aines", "unique", 1,
    "Vésicules génitales inaugurales : que trouve la palpation des aines ?",
    ["Adénopathies inguinales sensibles"],
    ["Bilatérales", "Fièvre et céphalées"],
    "Constat",
    "Elles sont souvent discrètes lors des récurrences.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Adénopathies inguinales sensibles", "Hernie réductible", "Masse pulsatile", "Fluctuation")))
C(Carte("v71-168-41", "168-12", "signes", "La lèvre qui pique", "unique", 1,
    "Herpès labial récurrent : quel est l’aspect des lésions débutantes ?",
    ["Des vésicules en bouquet"],
    ["Base érythémateuse", "Croûtes ensuite"],
    "Aspect",
    "Elles guérissent sans cicatrice en une dizaine de jours.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Des vésicules en bouquet", "Des bulles tendues isolées", "Des pustules folliculaires", "Des papules ombiliquées")))
C(Carte("v71-168-42", "168-12", "signes", "Toujours au même endroit", "unique", 1,
    "Herpès labial : où siègent les poussées successives ?",
    ["Récidive au même site"],
    ["Ganglion trigéminal", "Latence"],
    "Caractéristique",
    "Un picotement les précède souvent de quelques heures.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Récidive au même site", "Elle change de lèvre à chaque fois", "Elle s’étend aux deux joues", "Elle respecte les lèvres")))
C(Carte("v71-168-43", "168-12", "signes", "Un mois sur deux", "unique", 2,
    "Herpès labial récurrent : à partir de quelle fréquence proposer un traitement préventif ?",
    ["≥ 6 récurrences par an"],
    ["Valaciclovir", "Six à douze mois"],
    "Fréquence",
    "Le stress, le soleil et la fièvre sont des facteurs déclenchants.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+≥ 6 récurrences par an", "≥ 2 récurrences par an", "≥ 24 récurrences par an", "≥ 1 récurrence par mois")))
C(Carte("v71-168-44", "168-18", "prises-en-charge", "Le vaccin pour les fragiles", "unique", 2,
    "Quel vaccin contre le zona peut recevoir un immunodéprimé ?",
    ["Shingrix"],
    ["Recombinant", "Deux doses"],
    "Vaccin",
    "Il est recommandé dès 18 ans dans cette situation.",
    ("HAS · Recommandation vaccinale contre le zona, place du vaccin Shingrix, 2024", "https://www.has-sante.fr"), saisie=unique("+Shingrix", "Zostavax", "Varivax", "Varilrix")))
C(Carte("v71-168-45", "168-18", "prises-en-charge", "Travailler avec des tout-petits", "unique", 2,
    "Vaccin varicelle : quelle professionnelle non immune est prioritaire ?",
    ["L’infirmière de crèche"],
    ["Petite enfance", "Sérologie négative"],
    "Professionnelle",
    "L’adolescent sans antécédent de varicelle est aussi concerné.",
    ("HAS · Recommandation vaccinale contre le zona, place du vaccin Shingrix, 2024", "https://www.has-sante.fr"), saisie=unique("+L’infirmière de crèche", "La comptable", "La secrétaire médicale", "La jardinière municipale")))
C(Carte("v71-168-46", "168-18", "prises-en-charge", "Deux piqûres après soixante-cinq ans", "unique", 2,
    "Zona : quelle est la règle actuelle de prévention après 65 ans ?",
    ["Vaccin recombinant en deux doses"],
    ["Adjuvanté", "Sans limite supérieure d’âge"],
    "Règle",
    "L’ancien vaccin vivant est abandonné.",
    ("HAS · Recommandation vaccinale contre le zona, place du vaccin Shingrix, 2024", "https://www.has-sante.fr"), saisie=unique("+Vaccin recombinant en deux doses", "Vaccin vivant atténué en dose unique", "Aciclovir au long cours", "Immunoglobulines annuelles")))
C(Carte("v71-168-47", "168-08", "seuils", "La douleur en avance", "unique", 6,
    "Douleur en bande sans lésion visible : quand les vésicules du zona suivent-elles ?",
    ["Quelques jours après"],
    ["Prodrome", "Diagnostic trompeur"],
    "Délai",
    "On évoque alors à tort une colique ou un infarctus.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Quelques jours après", "Quelques minutes après", "Quelques mois après", "Quelques années après")))
C(Carte("v71-168-48", "168-13", "complications", "Le nez prévient l’œil", "unique", 6,
    "Nerf nasociliaire touché par le zona : que faut-il craindre ?",
    ["Risque d’atteinte oculaire"],
    ["Aile du nez", "Kératite"],
    "Risque",
    "L’avis ophtalmologique est alors urgent.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Risque d’atteinte oculaire", "Risque de surdité", "Risque de paralysie linguale", "Risque d’anosmie")))
C(Carte("v71-168-49", "168-13", "mecanismes", "Première division", "unique", 6,
    "Quelle branche du trijumeau innerve le front et la cornée ?",
    ["Nerf ophtalmique"],
    ["Fissure orbitaire supérieure", "Réflexe cornéen"],
    "Branche",
    "C’est la plus souvent atteinte par le zona de la face.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Nerf ophtalmique", "Nerf mandibulaire", "Nerf maxillaire", "Nerf massétérin")))
C(Carte("v71-168-50", "168-14", "medicaments", "Avant le résultat du laboratoire", "unique", 7,
    "Méningo-encéphalite de l’adulte : quel antiviral associer d’emblée à l’amoxicilline ?",
    ["Aciclovir IV"],
    ["10 mg/kg toutes les 8 h", "Hydratation"],
    "Antiviral",
    "Le retard de traitement aggrave les séquelles.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Aciclovir IV", "Ganciclovir IV", "Oseltamivir", "Ribavirine")))
C(Carte("v71-168-51", "168-09", "signes", "Le calendrier d’une séquelle", "unique", 6,
    "Zona cicatrisé : quand parler d’algie post-zostérienne ?",
    ["Douleur persistant plus de 3 mois"],
    ["Âge élevé", "Allodynie"],
    "Critère",
    "Amitriptyline, gabapentine et lidocaïne locale sont utiles.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Douleur persistant plus de 3 mois", "Douleur présente avant l’éruption", "Douleur finissant avec les croûtes", "Douleur réveillée au froid seul")))
C(Carte("v71-168-52", "168-17", "medicaments", "Des cristaux à éviter", "unique", 5,
    "Encéphalite herpétique : quelles précautions rénales avec l’antiviral intraveineux ?",
    ["Hydratation et perfusion lente"],
    ["Une heure par dose", "Créatinine suivie"],
    "Précautions",
    "La posologie s’adapte à la clairance.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Hydratation et perfusion lente", "Furosémide et bolus rapide", "Restriction hydrique et bolus", "Alcalinisation et dose doublée")))
C(Carte("v71-168-53", "168-08", "signes", "Une frontière nette", "unique", 4,
    "Zona : quelle limite anatomique l’éruption respecte-t-elle ?",
    ["La ligne médiane"],
    ["Un dermatome", "Un seul côté"],
    "Limite",
    "Une atteinte des deux côtés fait chercher une cause.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+La ligne médiane", "La ligne mamelonnaire", "Le pli de l’aine", "Le rebord costal")))
C(Carte("v71-168-54", "168-08", "etiologies", "Un zona qui déborde", "unique", 5,
    "Zona nécrotique et disséminé à 35 ans : quel terrain rechercher ?",
    ["Immunodépression"],
    ["Sérologie VIH", "Hémopathie"],
    "Terrain",
    "Le traitement est alors intraveineux.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Immunodépression", "Atopie", "Obésité", "Dyslipidémie")))
C(Carte("v71-168-55", "168-08", "biologie", "Un diagnostic d’œil", "unique", 5,
    "Vésicules en bande sur un hémithorax : quel prélèvement demander ?",
    ["Aucun examen"],
    ["Clinique suffisante", "Adulte sain"],
    "Bilan",
    "La PCR se réserve aux formes atypiques.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+Aucun examen", "Une PCR cutanée", "Une sérologie VZV", "Une biopsie de peau")))
C(Carte("v71-168-56", "168-15", "medicaments", "Une semaine d’antiviral", "unique", 6,
    "Valaciclovir dans le zona : quelle prise quotidienne pendant sept jours ?",
    ["1 g trois fois par jour"],
    ["Avant 72 heures", "Adapter au rein"],
    "Posologie",
    "L’herpès demande des doses plus faibles.",
    ("CMIT · E. Pilly, ECN Pilly, item 168", "https://www.infectiologie.com"), saisie=unique("+1 g trois fois par jour", "1 g une fois par jour", "500 mg une fois par jour", "200 mg cinq fois par jour")))
