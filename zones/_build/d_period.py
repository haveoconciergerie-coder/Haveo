# -*- coding: utf-8 -*-
"""Réponse à « Quelle période rapporte le plus … ? », par ville ou quartier.
Pas de chiffres inventés : on décrit ce qui fait venir les voyageurs (événements, saisons, public) tels qu'ils figurent
sur la page de la ville. Les calendriers précis changent chaque année."""

PERIOD = {
 # Paris
 "tour-eiffel": "La demande est forte presque toute l'année : le printemps, le début de l'été, l'automne, les vacances scolaires et les fêtes de fin d'année sont les périodes les plus recherchées. Les mois d'hiver, en janvier et février, sont souvent plus calmes.",
 "ile-de-la-cite": "Les voyageurs culturels et les couples viennent surtout du printemps à l'automne, pendant les vacances scolaires et autour des fêtes de fin d'année. Les week-ends d'hiver restent possibles, mais la demande y est en général plus faible.",
 "montmartre": "La butte est surtout demandée au printemps, en début d'été et à l'automne, quand les terrasses et les escaliers sont agréables, ainsi que pendant les vacances scolaires et les fêtes de fin d'année. L'hiver est souvent plus calme.",
 # Seine-et-Marne
 "val-d-europe": "La demande suit les vacances scolaires, les week-ends prolongés et les périodes d'animations de Disneyland Paris, comme Halloween et Noël. Les séjours de famille se réservent souvent longtemps à l'avance, et les salariés en déplacement donnent une base de demande en semaine.",
 "fontainebleau": "Les week-ends et les ponts du printemps, de l'été et de l'automne sont les plus demandés (château, forêt, escalade de bloc, qui se pratique surtout au printemps et à l'automne). En semaine, les formations et les séminaires apportent une demande plus régulière.",
 "provins": "Le temps fort est la période des Médiévales, en juin, qui remplit les hébergements du secteur. Le reste de l'année, les week-ends et les ponts du printemps et de l'été sont les plus demandés, et l'hiver est plus calme.",
 "barbizon": "Les week-ends et les ponts du printemps et de l'automne sont les plus recherchés, pour les balades en forêt, l'escalade et les galeries, ainsi que les beaux jours de l'été. L'hiver est en général plus calme.",
 "meaux": "La demande est moins saisonnière qu'ailleurs : les professionnels en déplacement la font vivre en semaine, et les visiteurs du musée de la Grande Guerre viennent surtout les week-ends du printemps et de l'automne.",
 # Yvelines
 "versailles": "La demande est la plus forte du printemps au début de l'automne, quand le château est très visité et que les Grandes Eaux musicales, les spectacles équestres et les événements des jardins attirent du monde. Les professionnels en déplacement donnent aussi une base de demande en semaine.",
 "saint-germain-en-laye": "Les week-ends des beaux jours, d'avril à octobre, sont les plus demandés (château, grande terrasse, forêt). En semaine, les professionnels en déplacement assurent une demande plus régulière.",
 "maisons-laffitte": "La demande suit le calendrier des courses de l'hippodrome et les beaux jours, quand le parc, le château et les bords de Seine attirent les visiteurs de week-end. En semaine, les professionnels en déplacement complètent l'occupation.",
 "rambouillet": "Les week-ends et les ponts du printemps, de l'été et de l'automne sont les plus recherchés, pour la forêt, les étangs et le château. En semaine, les professionnels en déplacement apportent une demande plus régulière.",
 "chatou": "Les deux foires à la brocante, au printemps et à l'automne, sont les temps forts. Le reste de l'année, la demande vient surtout des salariés de La Défense en semaine et des visiteurs de l'île des Impressionnistes aux beaux jours.",
 # Essonne
 "massy": "La demande est surtout professionnelle et plutôt régulière : elle est plus forte de septembre à juin, quand les entreprises, les écoles et le plateau de Saclay sont en activité. Juillet et août sont généralement plus calmes.",
 "saclay": "La demande suit l'année universitaire et scientifique, de septembre à juillet, avec des pics lors des conférences, des soutenances et des remises de diplômes. Août est généralement plus calme, et les séjours sont souvent plus longs.",
 "milly-la-foret": "Les week-ends et les ponts du printemps et de l'été sont les plus demandés, ainsi que les jours de marché et d'événements dans le village. L'hiver est plus calme.",
 "etampes": "La demande est plutôt calme et régulière : les week-ends de printemps et d'automne, les Journées du patrimoine en septembre et les professionnels en déplacement en semaine sont les principales sources de réservations.",
 "dourdan": "Les week-ends et les ponts du printemps, de l'été et de l'automne sont les plus demandés, pour la forêt, le château et le marché. En semaine, les professionnels en déplacement apportent une demande plus régulière.",
 # Hauts-de-Seine
 "courbevoie-puteaux": "La demande est surtout professionnelle, en semaine, de septembre à juin, avec des pics pendant les salons et les séminaires. Les concerts et événements de la Paris La Défense Arena et le marché de Noël, en décembre, créent aussi des pics. Août est généralement plus calme.",
 "boulogne-billancourt": "Roland-Garros, de fin mai à début juin, est le temps fort, avec une forte demande de logements proches. Le reste de l'année, les professionnels en déplacement et les spectacles de La Seine Musicale ou du Parc des Princes font vivre la demande.",
 "neuilly-sur-seine": "La demande est peu saisonnière : les familles de patients de l'Hôpital américain et les voyageurs d'affaires la rendent régulière toute l'année. Les beaux jours attirent en plus les visiteurs du bois de Boulogne et de la Fondation Louis Vuitton.",
 "issy-les-moulineaux": "La demande suit le calendrier des salons de Paris Expo Porte de Versailles, souvent concentrés au printemps et à l'automne. Entre deux salons, les professionnels du numérique et des médias assurent une demande plus régulière en semaine.",
 # Seine-Saint-Denis
 "saint-denis": "Les dates de concerts et de matchs au Stade de France sont les pics les plus nets : on les consulte à l'avance pour ajuster les prix. Le reste de l'année, la basilique et les professionnels de la Plaine Saint-Denis apportent une demande plus régulière.",
 "saint-ouen": "Les week-ends, quand les puces sont ouvertes (samedi, dimanche et lundi), sont les plus demandés, surtout aux beaux jours. En semaine, les professionnels en déplacement dans le quartier des Docks complètent la demande.",
 "pantin": "La demande suit la programmation de la Philharmonie, du Zénith et de la Villette, avec des pics les soirs de concerts. Les week-ends des beaux jours, les balades au bord du canal attirent aussi des visiteurs, et les professionnels de la création viennent en semaine.",
 "montreuil": "Les week-ends sont les plus demandés, surtout aux beaux jours, pour les puces, les marchés et les Murs à pêches. En semaine, les professionnels de l'image et de la création apportent une demande plus régulière.",
 "aubervilliers": "La demande suit l'année universitaire et professionnelle, surtout de septembre à juin, avec des pics lors des événements du campus Condorcet et des salons au nord de Paris. Août est généralement plus calme.",
 # Val-de-Marne
 "vincennes": "La demande est la plus forte aux beaux jours, d'avril à octobre, pour le bois, le zoo, le parc floral et le château. Les courses de l'hippodrome, dont le Prix d'Amérique en janvier, et les événements de la Cartoucherie créent d'autres pics.",
 "nogent-sur-marne": "La belle saison, de mai à septembre, est la plus demandée : mariages et événements au pavillon Baltard, guinguettes et balades sur les bords de Marne. En semaine, les professionnels en déplacement assurent une demande plus régulière.",
 "saint-mande": "La demande est assez régulière : les voyageurs d'affaires en semaine et les familles qui rendent visite à leurs proches le font vivre toute l'année. Les beaux jours attirent en plus les visiteurs du bois et du château de Vincennes.",
 "charenton-le-pont": "La demande suit le calendrier des concerts et des événements sportifs de l'Accor Arena, qu'on consulte à l'avance pour ajuster les prix. En semaine, les voyageurs d'affaires apportent une demande plus régulière.",
 "villejuif": "La demande est peu saisonnière : elle vient surtout des familles de patients, des soignants et des professionnels en déplacement, avec des séjours souvent plus longs. Elle reste donc plutôt régulière toute l'année, sans pic touristique marqué.",
 # Val-d'Oise
 "enghien-les-bains": "Les week-ends d'avril à octobre sont les plus demandés, pour le lac, les terrasses, le spa et le casino. Les cures thermales et les clients du casino apportent en plus une demande présente toute l'année.",
 "l-isle-adam": "Les beaux jours, de mai à septembre, sont les plus demandés, pour la plage, les balades et les restaurants au bord de l'Oise. Au printemps et à l'automne, les cyclistes et les marcheurs de la forêt complètent la demande.",
 "auvers-sur-oise": "La belle saison, du printemps à l'automne, est la plus demandée : visites de la maison de Van Gogh, balades dans le Vexin et escapades à deux. L'hiver est en général plus calme.",
 "montmorency": "La demande est la plus forte du printemps à l'automne, pour la forêt, le centre ancien et la collégiale. Elle profite aussi des périodes très demandées à Enghien-les-Bains, toute proche.",
 "cergy-pontoise": "La demande suit l'année universitaire : la rentrée, les concours, les remises de diplômes et les conférences créent les pics, de septembre à juillet. Les professionnels en déplacement assurent le reste en semaine, et août est généralement plus calme.",
}

# Réponse à « Quelle période est la plus calme … ? » (complément de la question précédente)
CALM = {
 "tour-eiffel": "Janvier et février sont souvent les mois les plus calmes, hors vacances scolaires. Les week-ends et les séjours de plusieurs nuits restent possibles : c'est le moment d'ajuster les prix et de soigner l'annonce.",
 "ile-de-la-cite": "L'hiver, hors fêtes de fin d'année et vacances scolaires, est généralement la période la plus calme. La demande reste présente en week-end, avec des tarifs ajustés.",
 "montmartre": "L'hiver, hors fêtes de fin d'année et vacances scolaires, est souvent la période la plus calme. Les week-ends de couples restent possibles avec des tarifs adaptés.",
 "val-d-europe": "Les semaines hors vacances scolaires et hors week-ends prolongés sont les plus calmes pour les familles. Les salariés en déplacement et les voyageurs en correspondance gardent une base de demande en semaine.",
 "fontainebleau": "L'hiver est généralement le plus calme, surtout en semaine. Les formations et les séminaires, ainsi que quelques week-ends nature, gardent une base de demande.",
 "provins": "L'hiver et les semaines sans événement sont les plus calmes. C'est une période pour proposer des séjours plus longs ou des tarifs ajustés.",
 "barbizon": "L'hiver est généralement la période la plus calme, surtout en semaine. Quelques week-ends d'escapade restent possibles avec des tarifs adaptés.",
 "meaux": "Les week-ends d'hiver et le mois d'août sont plus calmes, côté visiteurs. La clientèle professionnelle donne une base de demande en semaine.",
 "versailles": "L'hiver, hors vacances scolaires, est généralement plus calme, avec moins de visiteurs au château. La demande professionnelle et familiale garde une base en semaine.",
 "saint-germain-en-laye": "L'hiver est généralement plus calme pour les visiteurs de week-end, et août pour la demande professionnelle. Les familles qui rendent visite à leurs proches donnent une base de demande.",
 "maisons-laffitte": "Les semaines sans réunion de courses et l'hiver sont plus calmes. Les professionnels en déplacement donnent une base de demande en semaine.",
 "rambouillet": "L'hiver est généralement plus calme pour les marcheurs et les familles. Les professionnels en déplacement donnent une base de demande en semaine.",
 "chatou": "Les semaines sans foire à la brocante et l'hiver sont plus calmes. Les salariés de La Défense donnent une base de demande en semaine.",
 "massy": "Juillet et août sont généralement les plus calmes, quand les entreprises et les écoles ralentissent. Le TGV et Orly gardent une base de voyageurs en correspondance.",
 "saclay": "Août est généralement le plus calme, quand le plateau ralentit. Les séjours de chercheurs, souvent plus longs, lissent la demande le reste de l'année.",
 "milly-la-foret": "L'hiver est généralement la période la plus calme, surtout en semaine. Quelques week-ends d'escapade restent possibles avec des tarifs adaptés.",
 "etampes": "Les semaines sans événement et l'hiver sont plus calmes. Les professionnels en déplacement donnent une base de demande en semaine.",
 "dourdan": "L'hiver est généralement plus calme, surtout en semaine. Les professionnels en déplacement et quelques week-ends nature donnent une base de demande.",
 "courbevoie-puteaux": "Août et les semaines de fin d'année sont généralement les plus calmes côté affaires. Les week-ends, les concerts et le marché de Noël prennent alors le relais.",
 "boulogne-billancourt": "Les semaines sans grand événement, et août, sont généralement plus calmes. Les professionnels et les familles en visite donnent une base de demande.",
 "neuilly-sur-seine": "La demande reste assez stable ; août est généralement un peu plus calme côté affaires. Les familles de patients donnent une base de demande régulière.",
 "issy-les-moulineaux": "Les semaines sans salon à Paris Expo, et août, sont généralement plus calmes. Les professionnels du numérique et des médias donnent une base de demande en semaine.",
 "saint-denis": "Les semaines sans concert ni match au Stade de France sont plus calmes. La basilique et les professionnels de la Plaine Saint-Denis donnent une base de demande.",
 "saint-ouen": "Les semaines d'hiver et août sont généralement plus calmes, hors week-ends des puces. Les professionnels des Docks donnent une base de demande en semaine.",
 "pantin": "Les soirs sans concert à la Philharmonie, au Zénith ou à la Villette, et l'hiver, sont plus calmes. Les professionnels de la création donnent une base de demande en semaine.",
 "montreuil": "L'hiver est généralement plus calme, surtout en semaine. Les professionnels de l'image et de la création donnent une base de demande.",
 "aubervilliers": "Août et les vacances universitaires sont généralement les plus calmes. Les professionnels et les salons du nord de Paris donnent une base de demande.",
 "vincennes": "L'hiver, hors courses de l'hippodrome, est généralement plus calme pour les visiteurs du bois. Les voyageurs d'affaires donnent une base de demande en semaine.",
 "nogent-sur-marne": "L'hiver, hors événements, est généralement plus calme sur les bords de Marne. Les professionnels en déplacement donnent une base de demande en semaine.",
 "saint-mande": "La demande reste assez régulière ; l'hiver et août sont un peu plus calmes côté visiteurs. Les voyageurs d'affaires donnent une base de demande en semaine.",
 "charenton-le-pont": "Les semaines sans concert ni événement à l'Accor Arena sont plus calmes. Les voyageurs d'affaires donnent une base de demande en semaine.",
 "villejuif": "Il n'y a pas de vraie basse saison : la demande liée aux soins reste régulière toute l'année. Seules quelques semaines de vacances sont parfois plus calmes.",
 "enghien-les-bains": "L'hiver est généralement plus calme pour les week-ends au bord du lac. Les cures thermales et le casino gardent une base de demande.",
 "l-isle-adam": "L'automne tardif et l'hiver sont généralement les plus calmes, quand la plage et les terrasses ferment. Les cyclistes et les marcheurs gardent quelques réservations.",
 "auvers-sur-oise": "L'hiver est généralement la période la plus calme pour les visiteurs. Quelques escapades à deux restent possibles avec des tarifs adaptés.",
 "montmorency": "L'hiver est généralement plus calme pour les promeneurs. La demande liée à Enghien-les-Bains garde une base de réservations.",
 "cergy-pontoise": "Juillet et août sont généralement les plus calmes, hors université. Les professionnels en déplacement donnent une base de demande en semaine.",
}
