"""Comparaison du comptage automatique avec le comptage manuel."""

import csv
from config import RACINE

FICHIER_MANUEL = RACINE / "data" / "comptage_manuel.csv"
CATEGORIES = ["voiture", "moto", "bus", "pieton"]


def lire_manuel(chemin=FICHIER_MANUEL):
    """Lit le comptage manuel : renvoie (debut_s, fin_s, totaux par catégorie)."""
    with open(chemin, encoding="utf-8") as f:
        ligne = next(csv.DictReader(f))   # la première ligne de valeurs
    debut = float(ligne["debut_s"])
    fin = float(ligne["fin_s"])
    manuel = {cat: int(ligne[cat]) for cat in CATEGORIES}
    return debut, fin, manuel