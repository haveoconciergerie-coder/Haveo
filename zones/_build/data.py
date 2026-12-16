# -*- coding: utf-8 -*-
"""Contenus des zones d'intervention Haveo (assemblage).
Règles : textes rédigés pour Haveo (structure inspirée seulement), aucun chiffre de clientèle Haveo (zéro client à ce jour),
vocabulaire conciergerie/accompagnement. Les chiffres cités sont des repères publics (Visit Paris Region, Paris La Défense,
domaine de Versailles, etc.) et les faits locaux sont de notoriété publique : tout est à relire avant mise en ligne."""
from d_paris import PARIS
from d_77_78 import SEINE_ET_MARNE, YVELINES
from d_91_92 import ESSONNE, HAUTS_DE_SEINE
from d_93_94_95 import SEINE_SAINT_DENIS, VAL_DE_MARNE, VAL_D_OISE

DEPS = [PARIS, SEINE_ET_MARNE, YVELINES, ESSONNE, HAUTS_DE_SEINE, SEINE_SAINT_DENIS, VAL_DE_MARNE, VAL_D_OISE]
ORDER = [d["slug"] for d in DEPS]

# Cadre légal : une seule mention sobre, dans la FAQ. À revérifier avant publication.
LEGAL_DATE = "15 décembre 2026"
LEGAL_SOURCES = [
  ("Ministère de la Transition écologique : location touristique meublée","https://www.ecologie.gouv.fr/politiques-publiques/location-touristique-meublee"),
  ("Service-public.fr : meublés de tourisme","https://www.service-public.gouv.fr/particuliers/actualites/A18880?lang=fr"),
  ("Entreprises.gouv.fr : les meublés de tourisme","https://www.entreprises.gouv.fr/fr/tourisme/conseils-strategie/meubles-de-tourisme"),
]

SERVICES = [
  "Création et optimisation de votre annonce",
  "Tarification ajustée selon la demande et les événements",
  "Communication avec les voyageurs",
  "Ménage et linge",
  "Suivi régulier des performances",
  "Mise en relation avec des artisans partenaires si des travaux sont utiles",
]
