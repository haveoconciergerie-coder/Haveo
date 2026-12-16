# -*- coding: utf-8 -*-
"""Contenu « Quels logements fonctionnent bien ? » par ville ou quartier.
types : 3 formats de logement (titre, pourquoi ça marche ici).
plus  : 3 détails qui font la différence (accroche en gras, suite).
Contenu rédactionnel (pas de chiffre) : à relire par James, qui connaît le terrain."""

BIENS = {
 # ---------- Paris ----------
 "paris/tour-eiffel": dict(
  types=[("Studio ou deux-pièces avec vue", "Pour les couples et les séjours courts : une vue sur la tour, même partielle, est l'argument qui déclenche la réservation."),
         ("Trois-pièces familial", "Les familles cherchent deux vraies chambres, une cuisine équipée et des couchages confortables pour rester plusieurs nuits."),
         ("Appartement haussmannien lumineux", "Hauts plafonds, parquet, moulures : c'est l'image de Paris que les voyageurs étrangers viennent chercher.")],
  plus=[("Accès clair.", "Code, étage, ascenseur ou non : un message d'arrivée précis évite les mauvaises surprises avec des valises."),
        ("Calme.", "Le quartier est animé : un double vitrage soigné se voit directement dans les avis."),
        ("Équipements pour les familles.", "Lit bébé, chaise haute, linge de lit en nombre : un petit plus qui compte beaucoup pour ce public.")]),
 "paris/ile-de-la-cite": dict(
  types=[("Studio de charme", "Poutres, pierre apparente, ruelle calme : le format le plus demandé par les couples en séjour culturel."),
         ("Deux-pièces proche de la Seine", "Une vraie chambre séparée et une cuisine fonctionnelle conviennent aux séjours de quelques jours à une semaine."),
         ("Petit trois-pièces", "Pour les familles ou deux couples : à condition d'un bon couchage et d'un accès simple malgré les immeubles anciens.")],
  plus=[("Honnêteté sur l'immeuble.", "Escalier, étage, insonorisation : les décrire protège les avis dans des bâtiments anciens."),
        ("Rangements pour les valises.", "Un espace dédié change le confort dans un petit logement."),
        ("Livret de quartier.", "Quelques adresses (cafés, librairies, marchés) donnent envie de rester plus longtemps.")]),
 "paris/montmartre": dict(
  types=[("Studio avec balcon ou vue dégagée", "La lumière et la vue sur les toits sont le principal atout de la butte pour les séjours romantiques."),
         ("Deux-pièces en rez-de-chaussée ou avec ascenseur", "Les pentes et escaliers pèsent sur le confort : un accès simple se voit dans les notes."),
         ("Trois-pièces pour famille ou amis", "Plus rare sur la butte, il est très recherché pour les petits groupes qui veulent rester ensemble.")],
  plus=[("Indications d'arrivée.", "Itinéraire depuis le métro, avec les marches à prévoir, rassure dès la réservation."),
        ("Décoration chaleureuse.", "Touches d'artistes, affiches, lumière douce : l'ambiance du quartier se prolonge dans le logement."),
        ("Isolation phonique.", "Les soirées animées se font entendre : un bon vitrage fait la différence dans les avis.")]),

 # ---------- Seine-et-Marne ----------
 "seine-et-marne/val-d-europe": dict(
  types=[("Trois ou quatre-pièces familial", "Plusieurs couchages, une cuisine équipée et un stationnement : le format idéal pour les familles qui viennent aux parcs."),
         ("Studio ou deux-pièces près de la gare", "Pratique pour les salariés en mission et les voyageurs qui veulent rejoindre Paris rapidement."),
         ("Maison avec petit extérieur", "Séduisante pour les groupes et les familles nombreuses qui veulent un point de chute à plusieurs.")],
  plus=[("Couchages malins.", "Lits superposés, canapé-lit de qualité, lit parapluie : plus de places, c'est plus de familles possibles."),
        ("Stationnement.", "Une place privée ou une adresse sûre pour la voiture est souvent décisive."),
        ("Autonomie du séjour.", "Poussette, mini-cuisine pour les repas d'enfants, machine à laver : de quoi alléger la vie des parents.")]),
 "seine-et-marne/fontainebleau": dict(
  types=[("Appartement de centre-ville", "À pied du château et des commerces : parfait pour les week-ends culturels et les séjours de formation."),
         ("Maison avec jardin", "Les familles et les groupes d'amis apprécient la place, le calme et un coin barbecue en été."),
         ("Studio ou deux-pièces pour grimpeurs et randonneurs", "Un espace pour sécher le matériel et ranger les sacs est très apprécié des sportifs.")],
  plus=[("Local à vélos ou garage.", "Les cyclistes et grimpeurs cherchent un endroit sûr pour leur équipement."),
        ("Règles de la maison.", "Dans une maison, les afficher clairement (bruit, fêtes) protège le voisinage et l'annonce."),
        ("Guide de la forêt.", "Quelques itinéraires de balade ou de bloc à proposer aux voyageurs donnent un vrai plus.")]),
 "seine-et-marne/provins": dict(
  types=[("Logement de caractère", "Pierre, poutres, cheminée : un décor qui correspond à l'imaginaire de la cité médiévale."),
         ("Petit appartement bien équipé", "Pour les couples en week-end : confort moderne dans un cadre ancien."),
         ("Maison ou duplex pour familles", "Quand il y a de la place, les familles réservent volontiers pour les Médiévales ou les vacances.")],
  plus=[("Réservations anticipées.", "Les week-ends d'événements se remplissent tôt : un calendrier ouvert à l'avance est un atout."),
        ("Stationnement indiqué.", "Les rues de la ville haute sont étroites : préciser où se garer rassure."),
        ("Ambiance médiévale.", "Une touche de décoration locale et un livret de visite donnent une vraie identité au séjour.")]),
 "seine-et-marne/barbizon": dict(
  types=[("Petite maison de charme", "Un jardin ou une terrasse se démarque nettement d'une offre hôtelière limitée."),
         ("Studio avec extérieur", "Idéal pour un couple en escapade ou pour des marcheurs et cyclistes de passage."),
         ("Maison pour groupes", "Peu nombreuse dans le village, elle intéresse les amis ou les familles qui veulent rester ensemble.")],
  plus=[("Décoration inspirée des peintres.", "Un clin d'œil à l'école de Barbizon donne envie de réserver."),
        ("Voiture ou pas.", "Préciser l'accès (train à Fontainebleau puis bus ou taxi) évite des questions."),
        ("Accueil personnalisé.", "Dans un petit village, un mot d'accueil et quelques adresses locales comptent beaucoup.")]),
 "seine-et-marne/meaux": dict(
  types=[("Studio ou deux-pièces fonctionnel", "Proche de la gare ou du centre, c'est le format le plus naturel pour un séjour court ou professionnel."),
         ("Appartement pour visiter la région", "Les visiteurs du musée de la Grande Guerre et des champs de bataille y cherchent deux nuits au calme."),
         ("Petite maison avec stationnement", "Utile pour les voyageurs en voiture et les petits groupes.")],
  plus=[("Accès à la gare.", "Le trajet vers Paris-Est étant court, l'indiquer clairement séduit les voyageurs en correspondance."),
        ("Espace de travail.", "Un bureau et un wifi fiable font gagner des réservations professionnelles."),
        ("Stationnement.", "Préciser où se garer est souvent la question numéro un avant de réserver.")]),

 # ---------- Yvelines ----------
 "yvelines/versailles": dict(
  types=[("Appartement ancien lumineux", "Proche du château ou du marché Notre-Dame : l'image de Versailles que cherchent les voyageurs internationaux."),
         ("Deux ou trois-pièces pour familles", "Le château se visite en famille : deux chambres et une cuisine équipée font la différence."),
         ("Studio soigné près des gares", "Pour les professionnels et les visiteurs d'un jour qui veulent dormir sur place.")],
  plus=[("Photos de qualité.", "La présentation du logement et du quartier pèse beaucoup quand la concurrence est élevée."),
        ("Billets et calendrier.", "Un mot sur les horaires du château et les jours des Grandes Eaux aide les voyageurs à préparer leur séjour."),
        ("Stationnement.", "Le centre est contraint : une place ou une indication de parking public est un vrai plus.")]),
 "yvelines/saint-germain-en-laye": dict(
  types=[("Deux-pièces proche du RER A", "À pied de la gare et du centre : le format le plus simple à positionner, pour couples et professionnels."),
         ("Maison avec jardin", "Plaît aux familles et aux séjours de week-end, avec la forêt à proximité."),
         ("Studio de centre-ville", "Pour les visiteurs du château et du musée d'Archéologie nationale, ou un séjour court.")],
  plus=[("Trajet vers Paris.", "Indiquer la durée du RER A jusqu'à l'Étoile ou La Défense rassure les voyageurs."),
        ("Calme du quartier.", "L'ambiance résidentielle est un argument à valoriser."),
        ("Équipements familles.", "Lit bébé, jeux, balcon ou jardin : ce sont des critères fréquents ici.")]),
 "yvelines/maisons-laffitte": dict(
  types=[("Maison ou appartement avec extérieur", "Terrasse ou jardin, proche du parc ou de la gare : un très bon atout pour les week-ends."),
         ("Deux-pièces au calme", "Pour les couples et les professionnels qui veulent un séjour reposant à 20 minutes de Paris."),
         ("Trois-pièces pour familles ou amis", "Les logements spacieux conviennent aux petits groupes, notamment les jours de courses.")],
  plus=[("Calendrier des courses.", "Les journées d'hippodrome créent des pics de demande : on peut ajuster les tarifs."),
        ("Accès à pied.", "Parc, château, gare : le dire dans l'annonce rassure."),
        ("Ambiance villégiature.", "Mettre en avant le cadre vert et les balades est plus efficace qu'une simple liste d'équipements.")]),
 "yvelines/rambouillet": dict(
  types=[("Petit appartement de centre-ville", "Pour les visiteurs du château et les couples en week-end, à pied des commerces."),
         ("Maison avec jardin ou terrasse", "Les familles aiment la place et la proximité de la forêt."),
         ("Studio pour randonneurs et cyclistes", "Un espace pour ranger vélos et affaires séduit les sportifs.")],
  plus=[("Balades dès la porte.", "Indiquer les sentiers et pistes cyclables proches est un argument fort."),
        ("Garage ou local à vélos.", "Utile pour une clientèle nature."),
        ("Chauffage soigné.", "Les séjours d'automne et d'hiver comptent : un logement bien chauffé génère de bons avis.")]),
 "yvelines/chatou": dict(
  types=[("Deux-pièces bien équipé", "Près de la gare ou des bords de Seine : un bon format pour professionnels comme visiteurs de week-end."),
         ("Logement avec extérieur", "Balcon, terrasse ou jardin : très apprécié, surtout aux beaux jours."),
         ("Trois-pièces pour familles", "Les visiteurs de la foire à la brocante et leurs proches y trouvent de la place.")],
  plus=[("Proximité de La Défense.", "Les salariés en mission regardent d'abord le temps de trajet en RER A."),
        ("Dates de la foire.", "Les deux grands rendez-vous de brocante sont des pics de demande à anticiper."),
        ("Espace de travail.", "Un bureau confortable accroche la clientèle professionnelle.")]),

 # ---------- Essonne ----------
 "essonne/massy": dict(
  types=[("Studio ou deux-pièces fonctionnel", "Proche de la gare, avec un bureau : répond à la majorité des demandes professionnelles."),
         ("Appartement pour séjours longs", "Salariés en mission ou stagiaires restent souvent plusieurs semaines : cuisine et rangements complets."),
         ("Trois-pièces pour familles ou collègues", "Pratique quand plusieurs personnes voyagent ensemble.")],
  plus=[("Gare TGV et RER.", "Massy est un nœud de transport : le préciser aide les voyageurs qui enchaînent les correspondances."),
        ("Wifi fiable.", "Un critère de réservation de base pour une clientèle professionnelle."),
        ("Facture sur demande.", "Pour les entreprises, la possibilité d'une facture simple est un vrai plus.")]),
 "essonne/saclay": dict(
  types=[("Studio équipé pour travailler", "Bureau, bon éclairage, wifi : le format le plus recherché sur le plateau."),
         ("Deux-pièces pour séjours longs", "Chercheurs et doctorants invités restent souvent plusieurs semaines : il faut pouvoir y vivre."),
         ("Maison ou trois-pièces", "Pour les familles de nouveaux arrivants ou des équipes en mission.")],
  plus=[("Mensualité claire.", "Pour les longs séjours, un tarif dégressif est apprécié."),
        ("Transport.", "Détailler le trajet en bus et RER jusqu'au campus rassure beaucoup de voyageurs étrangers."),
        ("Calme.", "Après une journée de travail, la tranquillité compte plus que le centre-ville.")]),
 "essonne/milly-la-foret": dict(
  types=[("Maison de charme", "Un jardin ou une cour se démarque de l'offre hôtelière, pour des escapades en couple ou entre amis."),
         ("Petit logement avec jardin", "Convient aux randonneurs et aux amateurs d'art qui viennent pour une ou deux nuits."),
         ("Gîte ou maison pour groupes", "Les familles élargies cherchent de la place pour se retrouver.")],
  plus=[("Parking.", "La voiture reste le moyen le plus simple d'accès : l'indiquer dans l'annonce."),
        ("Marchés et événements.", "Mentionner la halle, le marché et les fêtes locales fait vivre la destination."),
        ("Équipements nature.", "Barbecue, salon de jardin, abri pour les vélos sont très appréciés.")]),
 "essonne/etampes": dict(
  types=[("Logement de charme du centre ancien", "Pour les visiteurs du patrimoine et les couples en week-end."),
         ("Studio fonctionnel près de la gare", "Utile aux voyageurs en transit et aux professionnels."),
         ("Maison familiale", "Pour les séjours de plusieurs jours avec enfants.")],
  plus=[("Accès en RER C.", "Un temps de trajet précis vers Paris aide à convaincre."),
        ("Offre peu fournie.", "Un logement bien présenté trouve facilement sa place."),
        ("Patrimoine.", "Quelques lignes sur les églises et la tour Guinette enrichissent l'annonce.")]),
 "essonne/dourdan": dict(
  types=[("Logement avec jardin ou terrasse", "Les familles et les randonneurs aiment la proximité de la forêt."),
         ("Appartement de centre-ville", "À pied du château et du marché, il convient aux couples en week-end."),
         ("Maison pour famille élargie", "Rares dans la ville, elles trouvent vite leur public.")],
  plus=[("Accès à la forêt.", "Indiquer les sentiers à proximité est un vrai atout."),
        ("Calme.", "Les voyageurs viennent pour le contraste avec la ville : un logement paisible est valorisé."),
        ("RER C.", "Préciser le trajet vers Paris rassure ceux qui voyagent sans voiture.")]),

 # ---------- Hauts-de-Seine ----------
 "hauts-de-seine/courbevoie-puteaux": dict(
  types=[("Studio moderne", "Pour les professionnels en mission : un bureau, un bon couchage et un wifi fiable."),
         ("Deux-pièces dans une résidence récente", "Bien insonorisé, avec cuisine équipée : très recherché pour les séjours d'une à plusieurs semaines."),
         ("Trois-pièces pour séjours en famille ou en équipe", "Moins nombreux, ils répondent à la demande des groupes et des salons.")],
  plus=[("Accès à La Défense.", "Indiquer le temps de trajet à pied ou en métro est l'information numéro un."),
        ("Autonomie.", "Boîte à clés, enregistrement simple : les arrivées tardives après un salon sont fréquentes."),
        ("Calendrier des événements.", "Concerts à Paris La Défense Arena et salons créent des pics de demande.")]),
 "hauts-de-seine/boulogne-billancourt": dict(
  types=[("Deux-pièces bien équipé", "Près de la ligne 9 ou du tramway : un bon format pour couples et professionnels."),
         ("Trois-pièces familial", "Les familles apprécient l'ambiance résidentielle et les parcs."),
         ("Studio pour séjours courts", "Utile pour les visiteurs de Roland-Garros ou de rendez-vous professionnels.")],
  plus=[("Dates de Roland-Garros.", "Fin mai et juin, la demande monte nettement : un tarif qui s'adapte est important."),
        ("Transport.", "Métro, tramway, bus : les lister rassure les voyageurs qui ne connaissent pas la ville."),
        ("Calme.", "Beaucoup d'immeubles sont résidentiels : une bonne isolation phonique est un plus.")]),
 "hauts-de-seine/neuilly-sur-seine": dict(
  types=[("Appartement soigné et calme", "Une belle décoration, une literie premium : c'est ce qu'attend une clientèle exigeante."),
         ("Deux ou trois-pièces pour séjours longs", "Les familles de patients et les expatriés restent souvent plusieurs semaines."),
         ("Studio élégant", "Pour les professionnels et les visiteurs de la Fondation Louis Vuitton.")],
  plus=[("Qualité du linge.", "Draps, serviettes, produits : les détails se remarquent dans les avis."),
        ("Cuisine équipée.", "Indispensable pour les séjours longs."),
        ("Discrétion.", "Arrivée autonome, communication claire et réactive : la clientèle y est sensible.")]),
 "hauts-de-seine/issy-les-moulineaux": dict(
  types=[("Studio ou deux-pièces moderne", "Avec espace de travail et wifi fiable : le format le plus demandé pour les séjours pro."),
         ("Appartement près du tramway ou du métro", "Pour les visiteurs de Paris Expo et de la Porte de Versailles."),
         ("Trois-pièces pour familles", "Plus rare mais apprécié des familles en visite à Paris.")],
  plus=[("Calendrier des salons.", "Un tarif qui suit les grands salons optimise les revenus."),
        ("Résidence récente.", "Ascenseur, double vitrage, parking : des critères appréciés."),
        ("Proche de Paris.", "Quelques stations de métro jusqu'au centre : à mettre en avant.")]),

 # ---------- Seine-Saint-Denis ----------
 "seine-saint-denis/saint-denis": dict(
  types=[("Deux-pièces fonctionnel", "Proche du métro ou du RER : le format qui répond à la majorité des demandes."),
         ("Logement à pied du Stade de France", "Très recherché les soirs de match ou de concert."),
         ("Studio simple près de la basilique", "Pour les visiteurs du patrimoine et les voyageurs de passage.")],
  plus=[("Accès aux transports.", "Métro 13, RER B et D, tramway : un trajet précis vers Paris est clé."),
        ("Soirs d'événements.", "Pour les concerts et matchs, la demande monte vite : un calendrier ouvert aide."),
        ("Entrée sécurisée.", "Digicode, boîte à clés : la clarté sur l'accès rassure.")]),
 "seine-saint-denis/saint-ouen": dict(
  types=[("Deux-pièces proche du métro 13 ou 14", "Avec une décoration chaleureuse : un format très recherché."),
         ("Logement de caractère", "Brique, verrière, ancien atelier : un style qui séduit les amateurs de design."),
         ("Studio pour chineurs", "Pour un week-end autour des puces ou un court séjour.")],
  plus=[("Week-ends de puces.", "Samedi, dimanche et lundi sont les jours les plus demandés."),
        ("Proximité de Montmartre.", "Quelques stations de métro suffisent : à mentionner."),
        ("Insonorisation.", "Le quartier est vivant : une bonne isolation est un atout.")]),
 "seine-saint-denis/pantin": dict(
  types=[("Deux-pièces bien décoré", "Dans un immeuble récent ou une ancienne usine reconvertie : séduit un public créatif."),
         ("Loft ou grand studio", "Les volumes originaux sont appréciés des professionnels de la création."),
         ("Appartement pour week-end", "Pour les spectateurs de la Philharmonie, du Zénith ou de la Villette.")],
  plus=[("Espace de travail.", "Un bureau confortable convainc les séjours pro."),
        ("Proche de la Villette.", "Les spectacles et festivals créent des pics de demande."),
        ("Liaison avec Paris.", "Ligne 5, RER E, canal : tout est à portée de main.")]),
 "seine-saint-denis/montreuil": dict(
  types=[("Loft, atelier ou maison de ville", "Un logement avec du caractère se démarque nettement."),
         ("Deux-pièces proche des lignes 9 et 11", "Un format simple pour les visiteurs de week-end."),
         ("Maison avec jardin", "Plus rare, elle intéresse les familles et les petits groupes.")],
  plus=[("Quartier vivant.", "Marché, cafés, ateliers : un petit guide du quartier donne envie."),
        ("Public créatif.", "Production, tournages, studios : des séjours professionnels réguliers."),
        ("Aménagement original.", "Plantes, mobilier de chineur, matériaux bruts : une ambiance qui fait la différence.")]),
 "seine-saint-denis/aubervilliers": dict(
  types=[("Studio ou deux-pièces fonctionnel", "Proche du métro ligne 12, avec un espace de travail."),
         ("Appartement pour séjours longs", "Chercheurs et universitaires restent souvent plusieurs semaines."),
         ("Trois-pièces pour équipes", "Pour des collègues qui voyagent ensemble, par exemple pour un salon professionnel.")],
  plus=[("Campus Condorcet.", "Mentionner la proximité du campus attire les universitaires."),
        ("Mensualités.", "Des tarifs dégressifs pour les longs séjours."),
        ("Transport vers Paris.", "Indiquer le trajet en métro vers le centre de Paris.")]),

 # ---------- Val-de-Marne ----------
 "val-de-marne/vincennes": dict(
  types=[("Deux ou trois-pièces confortable", "Proche du métro ou du RER A : convient aux familles comme aux professionnels."),
         ("Appartement avec balcon", "Très apprécié, surtout au printemps et en été."),
         ("Studio près du bois", "Pour les séjours courts, les visiteurs du château et du bois.")],
  plus=[("Calme résidentiel.", "Les voyageurs viennent chercher la tranquillité à 15 minutes de Paris."),
        ("Cuisine équipée.", "Un critère important pour les familles."),
        ("Événements.", "Les concerts et les journées de course au bois peuvent créer des pics de demande.")]),
 "val-de-marne/nogent-sur-marne": dict(
  types=[("Deux-pièces avec balcon ou vue dégagée", "Au calme, proche du RER A : très recherché."),
         ("Maison avec jardin", "Idéale pour les invités de mariages et d'événements au bord de la Marne."),
         ("Trois-pièces familial", "Pour les familles et les groupes d'amis.")],
  plus=[("Week-ends d'événements.", "Mariages, réceptions et soirées au Pavillon Baltard : les week-ends se remplissent."),
        ("Bords de Marne.", "Un petit mot sur les guinguettes et balades donne envie."),
        ("Stationnement.", "Utile pour les invités qui viennent en voiture.")]),
 "val-de-marne/saint-mande": dict(
  types=[("Deux-pièces calme", "Bien équipé, proche du métro ligne 1 : répond à l'essentiel de la demande."),
         ("Trois-pièces pour familles en visite", "Les familles venues voir des proches y trouvent de la place."),
         ("Studio pour déplacement professionnel", "Un format simple pour les séjours courts.")],
  plus=[("Ambiance résidentielle.", "Un argument à valoriser auprès des voyageurs qui veulent du calme."),
        ("Proximité du bois.", "Pour les joggeurs et les promeneurs."),
        ("Ligne 1.", "Directe vers le centre de Paris : à mettre en avant.")]),
 "val-de-marne/charenton-le-pont": dict(
  types=[("Deux-pièces fonctionnel", "Proche de la ligne 8, avec des indications claires pour rejoindre Bercy."),
         ("Studio pour séjours courts", "Pour les spectateurs de concerts et les professionnels."),
         ("Trois-pièces", "Utile aux petits groupes qui viennent pour un événement.")],
  plus=[("Concerts à l'Accor Arena.", "Une demande qui monte les soirs d'événement."),
        ("Accès à Paris.", "Quelques stations de métro jusqu'aux Grands Boulevards."),
        ("Arrivée autonome.", "Pratique pour les retours tardifs.")]),
 "val-de-marne/villejuif": dict(
  types=[("Studio ou deux-pièces calme", "Avec une cuisine équipée et un bon couchage : le format le plus demandé."),
         ("Appartement pour séjours longs", "Les familles de patients et les équipes médicales restent plusieurs semaines."),
         ("Trois-pièces", "Quand plusieurs proches accompagnent un patient.")],
  plus=[("Proximité de l'hôpital.", "Un trajet à pied ou en métro bien décrit est important."),
        ("Confort durable.", "Pour un long séjour, la literie, la cuisine et le rangement comptent beaucoup."),
        ("Orly.", "Pour les voyageurs qui passent par l'aéroport, l'indiquer rassure.")]),

 # ---------- Val-d'Oise ----------
 "val-d-oise/enghien-les-bains": dict(
  types=[("Appartement avec balcon ou vue sur le lac", "Très demandé pour les week-ends et les séjours en couple."),
         ("Studio ou deux-pièces proche de la gare", "Pour les curistes, clients du casino et professionnels."),
         ("Trois-pièces", "Pour les familles ou deux couples qui viennent profiter du lac et des thermes.")],
  plus=[("Saison.", "Printemps et été sont plus forts, avec des pics lors des beaux week-ends."),
        ("Proximité de Paris.", "Une vingtaine de minutes jusqu'à Paris-Nord : un argument de poids."),
        ("Ambiance villégiature.", "Mettre en avant le lac et le casino plutôt que de simples équipements.")]),
 "val-d-oise/l-isle-adam": dict(
  types=[("Maison avec jardin", "Très recherchée par les familles et les groupes pour un week-end au bord de l'Oise."),
         ("Appartement avec vue sur l'eau", "Prisé des couples pour une escapade."),
         ("Studio ou deux-pièces", "Pour les cyclistes et les marcheurs de passage.")],
  plus=[("Beaux jours.", "La saison est plus forte au printemps et en été."),
        ("Plage de l'Oise.", "Une vraie particularité à mettre en avant."),
        ("Local à vélos.", "Utile pour les cyclotouristes.")]),
 "val-d-oise/auvers-sur-oise": dict(
  types=[("Maison ou studio de charme", "Proche du village, il séduit les amateurs d'art et les couples en escapade."),
         ("Logement avec jardin", "Pour prolonger l'ambiance des peintres impressionnistes."),
         ("Petit gîte pour randonneurs", "Les balades le long de l'Oise sont un attrait.")],
  plus=[("Petite offre.", "Une annonce soignée a toutes ses chances."),
        ("Parcours Van Gogh.", "Un petit guide du village et de ses lieux liés au peintre est un vrai plus."),
        ("Accès.", "Préciser le trajet en train depuis Paris et les taxis ou bus à l'arrivée.")]),
 "val-d-oise/montmorency": dict(
  types=[("Maison ou appartement avec terrasse", "Dans le centre, avec une vue sur la vallée si possible."),
         ("Deux-pièces proche de la gare ou des bus", "Pour les visiteurs d'Enghien-les-Bains et les promeneurs."),
         ("Maison familiale", "Pour des séjours en famille dans un cadre vert.")],
  plus=[("Accès sans voiture.", "Bus, train, à pied : des indications précises sont très utiles."),
        ("Forêt de Montmorency.", "Une promenade à partager dans l'annonce."),
        ("Calme.", "Idéal pour les voyageurs qui veulent se reposer près de Paris.")]),
 "val-d-oise/cergy-pontoise": dict(
  types=[("Studio ou deux-pièces fonctionnel", "Proche d'une gare (Cergy-Préfecture, Cergy-le-Haut, Pontoise) ou du centre : le format le plus naturel."),
         ("Appartement pour séjour universitaire", "Étudiants et familles viennent pour des rentrées, des remises de diplômes et des concours."),
         ("Trois-pièces", "Pour les familles ou deux collègues en mission.")],
  plus=[("Espace de travail.", "Un bureau fiable est très apprécié des professionnels et des formateurs."),
        ("Liaison avec Paris.", "RER A à Cergy, RER C à Pontoise, plus le Transilien : à indiquer dans l'annonce."),
        ("Cadre de vie.", "Axe majeur, base de loisirs, cathédrale Saint-Maclou : de quoi remplir un week-end.")]),
}
