"""Dessine le schéma du pipeline et l'enregistre dans docs/schema_pipeline.png."""

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# (titre, détail, fichier) pour chaque étape, de gauche à droite
ETAPES = [
    ("Vidéo de rue", "caméra fixe\n3 min, 30 img/s", "data/videos/"),
    ("Détection", "YOLO11s, 1280 px\nvoiture, moto, bus, piéton", "detection.py"),
    ("Suivi", "ByteTrack\nun numéro par objet", "detection.py"),
    ("Franchissement", "le centre change de côté\nde la ligne verticale", "comptage.py"),
    ("Comptage", "1 fois par numéro\ntotaux par catégorie", "comptage.py"),
]
SORTIES = [
    ("Graphique par minute", "visualisation.py"),
    ("Vidéo annotée", "visualisation.py"),
    ("Erreur % vs manuel", "evaluation.py"),
    ("Démo Gradio", "app.py"),
]

fig, ax = plt.subplots(figsize=(14, 5.5))
ax.set_xlim(0, 14)
ax.set_ylim(0, 5.5)
ax.axis("off")

def boite(x, y, l, h, texte, couleur, taille=10):
    ax.add_patch(FancyBboxPatch((x, y), l, h, boxstyle="round,pad=0.05",
                                facecolor=couleur, edgecolor="#333333"))
    ax.text(x + l / 2, y + h / 2, texte, ha="center", va="center", fontsize=taille)

def fleche(x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="->", lw=1.8, color="#333333"))

# Ligne du haut : les 5 étapes
largeur, hauteur, y = 2.3, 1.6, 3.2
for i, (titre, detail, fichier) in enumerate(ETAPES):
    x = 0.2 + i * 2.75
    boite(x, y, largeur, hauteur, f"{titre}\n\n{detail}", "#dbe9f6")
    ax.text(x + largeur / 2, y - 0.25, fichier, ha="center", fontsize=8, style="italic")
    if i > 0:
        fleche(x - 0.45, y + hauteur / 2, x - 0.02, y + hauteur / 2)

# Ligne du bas : les 4 sorties, toutes issues du comptage
x_comptage = 0.2 + 4 * 2.75 + largeur / 2
for i, (titre, fichier) in enumerate(SORTIES):
    x = 0.6 + i * 3.4
    boite(x, 0.6, 2.6, 0.9, titre, "#fde3c8")
    ax.text(x + 1.3, 0.35, fichier, ha="center", fontsize=8, style="italic")
    fleche(x_comptage, y - 0.45, x + 1.3, 1.55)

ax.set_title("P5 · Compteur de trafic : pipeline", fontsize=14, fontweight="bold")
fig.tight_layout()
fig.savefig("docs/schema_pipeline.png", dpi=150)
print("Schéma enregistré : docs/schema_pipeline.png")
