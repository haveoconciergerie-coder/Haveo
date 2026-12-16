# -*- coding: utf-8 -*-
"""Chiffres affichés sous l'intro de chaque page, avec leur source.
Recherchés sur le web (décembre 2026). Les populations sont arrondies (INSEE, recensement ; les sites relais
donnent parfois quelques unités d'écart selon l'année de référence) : à recontrôler sur insee.fr avant mise en ligne.
Format : clé "<zone>/<ville>" ou "<zone>" -> dict(items=[(valeur, libellé)], src=[(nom, url)]).
"""
from urllib.parse import quote

def banatic(code, name):
    return (f"INSEE, recensement de la population (via BANATIC, ministère de l'Intérieur) : {name}",
            "https://www.banatic.interieur.gouv.fr/commune/" + quote(f"{code}-{name}"))

IPR = ("Institut Paris Région (données AirDNA), relayées par L'Écho touristique",
       "https://www.lechotouristique.com/france/le-nombre-de-locations-airbnb-a-l-annee-augmente-en-ile-de-france-selon-une-etude")
VPR = ("Visit Paris Region, fréquentation touristique 2024", None)
CULT = ("Ministère de la Culture, fréquentation des monuments en 2024",
        "https://www.culture.gouv.fr/actualites/patrimoine-la-frequentation-consolidee-en-2024")

PARIS_FIGS = dict(
    items=[("71 700", "annonces de location courte durée actives à Paris en 2025"),
           ("> 8,9 M", "de nuitées réservées à Paris en 2025"),
           ("48,7 M", "de visiteurs en Île-de-France en 2024")],
    src=[IPR, VPR])

FIGS = {
    # ---------- Paris : mêmes chiffres pour tous les quartiers ----------
    "paris": PARIS_FIGS,
    "paris/tour-eiffel": PARIS_FIGS, "paris/ile-de-la-cite": PARIS_FIGS, "paris/montmartre": PARIS_FIGS,

    # ---------- Seine-et-Marne ----------
    "seine-et-marne": dict(items=[("≈ 10 M", "de visiteurs par an dans les parcs Disney")],
        src=[("Disneyland Paris, fréquentation des parcs (≈ 9,9 M en 2022)", None)]),
    "seine-et-marne/val-d-europe": dict(
        items=[("7 242", "habitants à Chessy"), ("≈ 10 M", "de visiteurs par an dans les parcs Disney voisins")],
        src=[banatic("77111", "Chessy"), ("Disneyland Paris, fréquentation des parcs (≈ 9,9 M en 2022)", None)]),
    "seine-et-marne/fontainebleau": dict(
        items=[("≈ 15 800", "habitants à Fontainebleau"), ("583 127", "visites du château en 2024 (jardins exclus)"), ("1,85 M", "de visites pour le domaine, jardins compris")],
        src=[banatic("77186", "Fontainebleau"), ("Tourisme Seine-et-Marne, bilan de l'activité touristique 2024", "https://pro.tourisme-seine-et-marne.fr/wp-content/uploads/bilan-activite-touristique-2024-seine-et-marne.pdf")]),
    "seine-et-marne/provins": dict(
        items=[("≈ 11 600", "habitants à Provins"), ("2001", "année d'inscription de la cité médiévale à l'UNESCO")],
        src=[banatic("77379", "Provins"), ("UNESCO, Provins, ville de foire médiévale", "https://whc.unesco.org/fr/list/873")]),
    "seine-et-marne/barbizon": dict(
        items=[("1 261", "habitants à Barbizon")],
        src=[banatic("77022", "Barbizon")]),
    "seine-et-marne/meaux": dict(
        items=[("≈ 56 900", "habitants à Meaux"), ("≈ 105 000", "visiteurs au musée de la Grande Guerre en 2025")],
        src=[banatic("77284", "Meaux"), ("Musée de la Grande Guerre, communiqué des chiffres 2025", "https://www.museedelagrandeguerre.com/wp-content/uploads/2026/01/CP_CHIFFRES_2025-V6janvier.pdf")]),

    # ---------- Yvelines ----------
    "yvelines": dict(items=[("8,4 M", "de visiteurs au château et domaine de Versailles en 2024")], src=[CULT]),
    "yvelines/versailles": dict(
        items=[("83 918", "habitants à Versailles"), ("8,4 M", "de visiteurs au château et domaine en 2024"), ("16", "hôtels dans la ville")],
        src=[banatic("78646", "Versailles"), CULT, ("INSEE, base permanente des équipements 2024", None)]),
    "yvelines/saint-germain-en-laye": dict(
        items=[("45 931", "habitants à Saint-Germain-en-Laye")], src=[banatic("78551", "Saint-Germain-en-Laye")]),
    "yvelines/maisons-laffitte": dict(
        items=[("≈ 22 900", "habitants à Maisons-Laffitte")], src=[banatic("78358", "Maisons-Laffitte")]),
    "yvelines/rambouillet": dict(
        items=[("≈ 27 000", "habitants à Rambouillet"), ("65 000", "visiteurs au château en 2022")],
        src=[banatic("78517", "Rambouillet"), ("Ville de Rambouillet, plaquette commerce 2024", "https://rambouillet.fr/app/uploads/2024/06/Plaquette-commerce-Rambouillet.pdf")]),
    "yvelines/chatou": dict(
        items=[("≈ 30 000", "habitants à Chatou")], src=[banatic("78146", "Chatou")]),

    # ---------- Essonne ----------
    "essonne/massy": dict(items=[("≈ 50 600", "habitants à Massy")], src=[banatic("91377", "Massy")]),
    "essonne/saclay": dict(
        items=[("≈ 65 000", "étudiants sur le territoire Paris-Saclay"), ("16 000", "chercheurs et enseignants-chercheurs")],
        src=[("EPA Paris-Saclay, chiffres clés 2025", "https://epa-paris-saclay.fr/wp-content/uploads/2026/01/Chiffres-cles-2025-FR.pdf")]),
    "essonne/milly-la-foret": dict(items=[("≈ 4 560", "habitants à Milly-la-Forêt")], src=[banatic("91405", "Milly-la-Forêt")]),
    "essonne/etampes": dict(items=[("≈ 26 900", "habitants à Étampes")], src=[banatic("91223", "Étampes")]),
    "essonne/dourdan": dict(items=[("≈ 11 400", "habitants à Dourdan")], src=[banatic("91200", "Dourdan")]),

    # ---------- Hauts-de-Seine ----------
    "hauts-de-seine": dict(
        items=[("≈ 200 000", "salariés chaque jour à La Défense"), ("≈ 2 800", "entreprises à La Défense")],
        src=[("Paris La Défense, guide des entreprises 2026", None)]),
    "hauts-de-seine/courbevoie-puteaux": dict(
        items=[("≈ 126 000", "habitants à Courbevoie et Puteaux réunies"), ("≈ 200 000", "salariés chaque jour à La Défense"), ("≈ 2 800", "entreprises installées")],
        src=[banatic("92026", "Courbevoie"), banatic("92062", "Puteaux"), ("Paris La Défense, guide des entreprises 2026", None)]),
    "hauts-de-seine/boulogne-billancourt": dict(
        items=[("≈ 120 000", "habitants à Boulogne-Billancourt")], src=[banatic("92012", "Boulogne-Billancourt")]),
    "hauts-de-seine/neuilly-sur-seine": dict(
        items=[("≈ 59 500", "habitants à Neuilly-sur-Seine"), ("≈ 16 000", "habitants au km², l'une des villes les plus denses de France")],
        src=[banatic("92051", "Neuilly-sur-Seine")]),
    "hauts-de-seine/issy-les-moulineaux": dict(
        items=[("≈ 67 700", "habitants à Issy-les-Moulineaux")], src=[banatic("92040", "Issy-les-Moulineaux")]),

    # ---------- Seine-Saint-Denis ----------
    "seine-saint-denis": dict(items=[("80 000+", "places au Stade de France")], src=[("Stade de France", None)]),
    "seine-saint-denis/saint-denis": dict(
        items=[("≈ 149 000", "habitants à Saint-Denis"), ("80 000+", "places au Stade de France")],
        src=[banatic("93066", "Saint-Denis"), ("Stade de France", None)]),
    "seine-saint-denis/saint-ouen": dict(items=[("≈ 53 600", "habitants à Saint-Ouen-sur-Seine")], src=[banatic("93070", "Saint-Ouen-sur-Seine")]),
    "seine-saint-denis/pantin": dict(items=[("≈ 61 000", "habitants à Pantin")], src=[banatic("93055", "Pantin")]),
    "seine-saint-denis/montreuil": dict(items=[("≈ 110 800", "habitants à Montreuil")], src=[banatic("93048", "Montreuil")]),
    "seine-saint-denis/aubervilliers": dict(items=[("≈ 88 400", "habitants à Aubervilliers")], src=[banatic("93001", "Aubervilliers")]),

    # ---------- Val-de-Marne ----------
    "val-de-marne/vincennes": dict(
        items=[("≈ 48 200", "habitants à Vincennes"), ("≈ 25 200", "habitants au km², l'une des villes les plus denses de France")],
        src=[banatic("94080", "Vincennes")]),
    "val-de-marne/nogent-sur-marne": dict(items=[("≈ 32 500", "habitants à Nogent-sur-Marne")], src=[banatic("94052", "Nogent-sur-Marne")]),
    "val-de-marne/saint-mande": dict(items=[("≈ 21 100", "habitants à Saint-Mandé")], src=[banatic("94067", "Saint-Mandé")]),
    "val-de-marne/charenton-le-pont": dict(items=[("≈ 28 800", "habitants à Charenton-le-Pont")], src=[banatic("94018", "Charenton-le-Pont")]),
    "val-de-marne/villejuif": dict(
        items=[("≈ 7 200", "emplois salariés autour de la station Villejuif–Gustave Roussy")],
        src=[("Apur, quartier de gare Villejuif–Gustave Roussy", "https://www.apur.org/en/urban-planning/station-neighbourhood/station-neighbourhood-villejuif-gustave-roussy")]),

    # ---------- Val-d'Oise ----------
    "val-d-oise/enghien-les-bains": dict(items=[("≈ 11 400", "habitants à Enghien-les-Bains")], src=[banatic("95210", "Enghien-les-Bains")]),
    "val-d-oise/l-isle-adam": dict(items=[("≈ 12 500", "habitants à L'Isle-Adam")], src=[banatic("95313", "L'Isle-Adam")]),
    "val-d-oise/auvers-sur-oise": dict(items=[("≈ 6 900", "habitants à Auvers-sur-Oise")], src=[banatic("95039", "Auvers-sur-Oise")]),
    "val-d-oise/montmorency": dict(items=[("≈ 21 800", "habitants à Montmorency")], src=[banatic("95428", "Montmorency")]),
    "val-d-oise/cergy-pontoise": dict(items=[("≈ 101 000", "habitants à Cergy et Pontoise réunies"), ("≈ 69 600", "à Cergy"), ("≈ 32 000", "à Pontoise")],
        src=[("INSEE, populations de référence 2022 du Val-d'Oise : Cergy", "https://insee.fr/fr/statistiques/fichier/8290080/PopRef2022_dep95_VAL-D'OISE.pdf"), banatic("95500", "Pontoise")]),
}

# Bloc « marché » du hub (toute l'Île-de-France)
MARKET_IDF = dict(
    items=[("139 400", "annonces de location courte durée actives en Île-de-France en 2025"),
           ("16,7 M", "de nuitées réservées en Île-de-France en 2025"),
           ("+ 36 %", "de nuitées réservées entre 2023 et 2025"),
           ("48,7 M", "de visiteurs en Île-de-France en 2024")],
    src=[IPR, VPR])


# =====================================================================
# Chiffres de MARCHÉ par ville (location courte durée), recherchés sur le web en décembre 2026.
# Ce sont des estimations de plateformes d'analyse : méthodes, périmètres et périodes différents d'un site à l'autre.
# On affiche donc la source ET la période, et la mention « ordres de grandeur » est ajoutée sur la page.
# =====================================================================
def gf(slug, period):
    return (f"GuestFavorites, marché de la location courte durée, {period}", f"https://www.guestfavorites.com/airbnb-occupancy-rates-in-{slug}")

def airdna(slug, period="2026"):
    return (f"AirDNA, données de marché de la commune ({period})", f"https://www.airdna.co/vacation-rental-data/app/fr/ile-de-france/{slug}/overview")

OCC, ADR, NB, REV = "d'occupation moyenne des logements", "la nuit en moyenne", "annonces actives", "de revenu annuel par logement"

CITY = {
 "seine-et-marne/val-d-europe": dict(
    items=[("67 %", OCC), ("147 €", ADR), ("306", NB), ("35 875 €", "de revenu annuel médian par logement")],
    src=[gf("chessy-seine-et-marne-france", "septembre 2026")]),
 "seine-et-marne/fontainebleau": dict(
    items=[("61 %", OCC), ("84 €", ADR), ("352", NB), ("583 127", "visites du château en 2024, jardins exclus")],
    src=[gf("fontainebleau-france", "septembre 2026"),
         ("Tourisme Seine-et-Marne, bilan de l'activité touristique 2024", "https://pro.tourisme-seine-et-marne.fr/wp-content/uploads/bilan-activite-touristique-2024-seine-et-marne.pdf")]),
 "seine-et-marne/provins": dict(
    items=[("45 %", OCC), ("71", NB), ("2001", "année d'inscription de la cité médiévale à l'UNESCO")],
    src=[airdna("provins"), ("GuestFavorites, Seine-et-Marne, juin 2026", "https://www.guestfavorites.com/airbnb-occupancy-rates-in-seine-et-marne-ile-de-france-france"),
         ("UNESCO, Provins, ville de foire médiévale", "https://whc.unesco.org/fr/list/873")]),
 "seine-et-marne/barbizon": dict(
    items=[("43 %", OCC), ("≈ 70", "logements en location courte durée dans le village")],
    src=[airdna("barbizon")]),
 "seine-et-marne/meaux": dict(
    items=[("61 %", OCC), ("71 €", ADR), ("143", NB), ("≈ 105 000", "visiteurs au musée de la Grande Guerre en 2025")],
    src=[gf("meaux-france", "septembre 2026"),
         ("Musée de la Grande Guerre, chiffres 2025", "https://www.museedelagrandeguerre.com/wp-content/uploads/2026/01/CP_CHIFFRES_2025-V6janvier.pdf")]),

 "yvelines/versailles": dict(
    items=[("69 %", OCC + " (médiane)"), ("113 €", "la nuit, tarif médian"), ("511", NB), ("29 425 €", "de revenu annuel médian par logement")],
    src=[("Airbtics, revenus Airbnb à Versailles (septembre 2025 – août 2026)", "https://airbtics.com/annual-airbnb-revenue-in-versailles-france")]),
 "yvelines/saint-germain-en-laye": dict(
    items=[("48 %", OCC), ("≈ 400", "annonces recensées")],
    src=[airdna("saint-germain-en-laye")]),
 "yvelines/maisons-laffitte": dict(
    items=[("60 %", OCC), ("85 €", ADR), ("102", NB), ("18 510 €", "de revenu annuel médian par logement")],
    src=[gf("maisons-laffitte-france", "juin 2026")]),
 "yvelines/rambouillet": dict(
    items=[("47 %", OCC), ("193", "annonces recensées"), ("65 000", "visiteurs au château en 2022")],
    src=[airdna("rambouillet"), ("Ville de Rambouillet, plaquette commerce 2024", "https://rambouillet.fr/app/uploads/2024/06/Plaquette-commerce-Rambouillet.pdf")]),
 "yvelines/chatou": dict(
    items=[("56 %", OCC), ("138", "logements recensés"), ("≈ 84 €", "payés par nuit par les voyageurs, hors frais")],
    src=[airdna("chatou"), ("Airbtics, statistiques touristiques de Chatou (octobre 2023 – septembre 2024)", "https://airbtics.com/tourism-statistics-chatou-fr/")]),

 "essonne/massy": dict(
    items=[("63 %", OCC), ("212", NB), ("≈ 78 €", "payés par nuit par les voyageurs, hors frais")],
    src=[airdna("massy", "octobre 2026"), ("Airbtics, statistiques touristiques de Massy (octobre 2023 – septembre 2024)", "https://airbtics.com/tourism-statistics-massy-fr/")]),
 "essonne/saclay": dict(
    items=[("66 %", "d'occupation moyenne à Palaiseau, commune voisine"), ("≈ 65 000", "étudiants sur le territoire Paris-Saclay"), ("16 000", "chercheurs et enseignants-chercheurs")],
    src=[("AirDNA, Palaiseau", "https://www.airdna.co/vacation-rental-data/app/fr/ile-de-france/palaiseau/overview"),
         ("EPA Paris-Saclay, chiffres clés 2025", "https://epa-paris-saclay.fr/wp-content/uploads/2026/01/Chiffres-cles-2025-FR.pdf")]),
 "essonne/milly-la-foret": dict(
    items=[("≈ 41 %", OCC), ("67", NB), ("≈ 50 jours", "de délai moyen de réservation à l'avance")],
    src=[("AirROI, marché de Milly-la-Forêt (2026)", "https://airroi.com/airbnb-data/france/ile-de-france/milly-la-for%C3%AAt"),
         ("GuestFavorites, Essonne, mars 2026", "https://www.guestfavorites.com/airbnb-auslastung-in-savigny-sur-orge-france")]),
 "essonne/etampes": dict(
    items=[("50", NB + " seulement"), ("≈ 26 900", "habitants")],
    src=[("GuestFavorites, Essonne, mars 2026", "https://www.guestfavorites.com/airbnb-auslastung-in-savigny-sur-orge-france"), banatic("91223", "Étampes")]),
 "essonne/dourdan": dict(
    items=[("22", NB + " seulement"), ("≈ 11 400", "habitants")],
    src=[("GuestFavorites, Essonne, mars 2026", "https://www.guestfavorites.com/airbnb-auslastung-in-savigny-sur-orge-france"), banatic("91200", "Dourdan")]),

 "hauts-de-seine/courbevoie-puteaux": dict(
    items=[("64 %", "d'occupation moyenne à Courbevoie, pour 586 annonces actives"), ("63 %", "d'occupation moyenne à Puteaux, pour 435 annonces"),
           ("128 €", "la nuit en moyenne à Puteaux"), ("≈ 200 000", "salariés chaque jour à La Défense")],
    src=[airdna("courbevoie"), gf("puteaux-france", "avril 2026"), ("Paris La Défense, guide des entreprises 2026", None)]),
 "hauts-de-seine/boulogne-billancourt": dict(
    items=[("65 %", OCC), ("≈ 870", NB)],
    src=[airdna("boulogne-billancourt")]),
 "hauts-de-seine/neuilly-sur-seine": dict(
    items=[("66 %", OCC), ("170 €", ADR), ("406", NB), ("40 903 €", "de revenu annuel médian par logement")],
    src=[gf("neuilly-sur-seine-france", "avril 2026")]),
 "hauts-de-seine/issy-les-moulineaux": dict(
    items=[("64 %", OCC), ("123 €", ADR), ("469", NB), ("28 405 €", "de revenu annuel médian par logement")],
    src=[gf("issy-les-moulineaux-france", "janvier 2026")]),

 "seine-saint-denis/saint-denis": dict(
    items=[("57 %", OCC), ("105 €", ADR), ("1 238", NB), ("80 000+", "places au Stade de France")],
    src=[gf("saint-denis-seine-saint-denis-france", "février 2026"), ("Stade de France", None)]),
 "seine-saint-denis/saint-ouen": dict(
    items=[("67 %", OCC), ("105 €", ADR), ("≈ 1 000", NB), ("25 377 €", "de revenu annuel par logement")],
    src=[gf("saint-ouen-sur-seine-france", "janvier 2026")]),
 "seine-saint-denis/pantin": dict(
    items=[("67 %", OCC), ("88 €", ADR), ("446", NB), ("21 431 €", "de revenu annuel par logement")],
    src=[gf("pantin-france", "juin 2026")]),
 "seine-saint-denis/montreuil": dict(
    items=[("49 %", OCC + " (médiane)"), ("140 €", "la nuit, tarif médian"), ("1 485", NB), ("26 000 €", "de revenu annuel médian par logement")],
    src=[("Airbtics, revenus Airbnb à Montreuil (septembre 2025 – août 2026)", "https://airbtics.com/annual-airbnb-revenue-in-montreuil-ile-de-france-france/-fr")]),
 "seine-saint-denis/aubervilliers": dict(
    items=[("62 %", OCC), ("609", NB)],
    src=[("AirDNA, Île-de-France, tableau des communes (2026)", "https://www.airdna.co/vacation-rental-data/app/fr/ile-de-france")]),

 "val-de-marne/vincennes": dict(
    items=[("71 %", OCC), ("112 €", ADR), ("310", NB), ("29 131 €", "de revenu annuel médian par logement")],
    src=[gf("vincennes-france", "juillet 2026")]),
 "val-de-marne/nogent-sur-marne": dict(
    items=[("43 %", OCC), ("336", "annonces recensées")],
    src=[airdna("nogent-sur-marne")]),
 "val-de-marne/saint-mande": dict(
    items=[("64 %", OCC), ("113 €", ADR), ("174", NB), ("26 422 €", "de revenu annuel médian par logement")],
    src=[gf("saint-mande-france", "mai 2026")]),
 "val-de-marne/charenton-le-pont": dict(
    items=[("65 %", OCC), ("249", NB), ("− 36,5 %", "d'annonces actives en un an")],
    src=[("AirDNA, offre de logements à Charenton-le-Pont (juillet 2026)", "https://www.airdna.co/vacation-rental-data/app/fr/ile-de-france/charenton-le-pont/supply")]),
 "val-de-marne/villejuif": dict(
    items=[("66 %", OCC), ("108 €", ADR), ("286", NB), ("25 936 €", "de revenu annuel médian par logement")],
    src=[gf("villejuif-france", "mars 2026")]),

 "val-d-oise/enghien-les-bains": dict(
    items=[("62 %", OCC), ("83 €", ADR), ("≈ 100", NB), ("18 582 €", "de revenu annuel par logement")],
    src=[gf("enghien-les-bains-france", "novembre 2025")]),
 "val-d-oise/l-isle-adam": dict(
    items=[("44 %", OCC), ("≈ 70", "annonces recensées")],
    src=[airdna("l-isle-adam")]),
 "val-d-oise/auvers-sur-oise": dict(
    items=[("≈ 37 %", OCC), ("≈ 48 jours", "de délai moyen de réservation à l'avance")],
    src=[("AirROI, marché d'Auvers-sur-Oise (2026)", "https://airroi.com/airbnb-data/france/ile-de-france/auvers-sur-oise")]),
 "val-d-oise/montmorency": dict(
    items=[("54 %", OCC), ("86 €", ADR), ("69", NB)],
    src=[("Airbtics, revenus Airbnb à Montmorency (septembre 2024 – août 2025)", "https://airbtics.com/annual-airbnb-revenue-in-montmorency-ile-de-france-france")]),
 "val-d-oise/cergy-pontoise": dict(
    items=[("≈ 33 %", "d'occupation moyenne à Cergy (estimation)"), ("≈ 107 €", "la nuit en moyenne à Cergy"),
           ("≈ 67 €", "payés par nuit à Pontoise, hors frais"), ("≈ 70", "annonces actives à Pontoise")],
    src=[("BnbCalc, marché de Cergy (juin 2026)", "https://www.bnbcalc.com/fr/markets/fr/cergy"),
         ("Airbtics, statistiques touristiques de Pontoise (octobre 2023 – septembre 2024)", "https://airbtics.com/tourism-statistics-pontoise-fr/"),
         gf("enghien-les-bains-france", "avril 2026")]),
}
FIGS.update(CITY)
