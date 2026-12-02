"""Démo Gradio : on dépose une vidéo de rue, on obtient la vidéo annotée, les totaux et le graphique."""

import subprocess
import gradio as gr
from src.visualisation import video_comptage, graphique_par_minute


def analyser(chemin_video):
    # 1. Détection + suivi + comptage, et vidéo annotée (code de Fallou et Atou)
    compteur = video_comptage(chemin_video, "outputs/demo.mp4")

    # 2. Le navigateur ne sait pas lire ce format vidéo : on le convertit en H.264
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "outputs/demo.mp4",
                    "-vcodec", "libx264", "outputs/demo_web.mp4"], check=True)

    # 3. Graphique par minute
    graphique_par_minute(compteur.passages, "outputs/demo_graphique.png")

    # 4. Totaux sous forme de tableau
    totaux = [[cat, n] for cat, n in compteur.totaux.items()]
    return "outputs/demo_web.mp4", totaux, "outputs/demo_graphique.png"


demo = gr.Interface(
    fn=analyser,
    inputs=gr.Video(label="Vidéo de rue (caméra fixe, de préférence moins d'une minute)"),
    outputs=[
        gr.Video(label="Vidéo annotée"),
        gr.Dataframe(headers=["Catégorie", "Passages"], label="Totaux"),
        gr.Image(label="Passages par minute"),
    ],
    title="P5 · Compteur de trafic",
    description="Compte les voitures, motos, bus et piétons qui traversent la ligne rouge verticale au milieu de l'image.",
)

if __name__ == "__main__":
    demo.launch(share=True)