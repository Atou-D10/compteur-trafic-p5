# Fiche technique · P5 Compteur de trafic

**Objectif** : compter automatiquement les voitures, motos, bus et piétons qui franchissent une ligne virtuelle dans une vidéo de rue, puis comparer avec un comptage manuel.

**Pipeline** : vidéo → détection YOLO → suivi ByteTrack → franchissement de la ligne → comptage par catégorie → graphique par minute.

## Choix des outils

- **Détection : YOLO11s (Ultralytics), images en 1280 px.** Modèle pré-entraîné sur COCO, qui connaît déjà les 4 catégories (personne, voiture, moto, bus) : pas d'entraînement nécessaire. Rapide sur le GPU T4 gratuit de Colab. Le passage de yolo11n en 640 px à yolo11s en 1280 px a doublé le nombre de motos détectées (43 → 85 sur la vidéo complète).
- **Suivi : ByteTrack.** Intégré à Ultralytics, il donne un numéro stable à chaque objet d'une image à l'autre. C'est indispensable pour ne compter chaque objet qu'une fois.
- **Comptage : en code**, sur le passage du centre de la boîte d'un côté à l'autre d'une ligne verticale. Chaque numéro n'est compté qu'une seule fois. Les motards sont retirés des piétons.
- **Démo : Gradio.** Une page web en quelques lignes de Python, avec un lien public partageable, qui accepte n'importe quelle vidéo.
- **Environnement : Google Colab, GPU T4 gratuit**, comme l'exige le sujet.

## Mesures obtenues

Minute 1:00–2:00 de `rue.mp4` (Dakar), comptée à la main et non utilisée pour régler le système.

| Catégorie | Manuel | Auto | Écart | Erreur |
| --------- | ------ | ---- | ----- | ------ |
| Voitures  | 65     | 65   | 0 %   | 0 %    |
| Motos     | 20     | 18   | −10 % | 10 %   |
| Bus       | 2      | 3    | +50 % | 50 %   |
| Piétons   | 4      | 6    | +50 % | 50 %   |

Les 50 % correspondent à 1 bus et 2 piétons de trop : sur de petits nombres, chaque erreur pèse lourd. Temps de calcul : environ 8 à 15 minutes pour 3 minutes de vidéo sur le T4.

## Limites constatées

- Motos rapides détectées trop tard, après la ligne : jamais comptées.
- Objets comptés deux fois quand le suivi les perd, surtout dans un trafic dense (test sur un carrefour de Bangkok).
- La position de la ligne est réglée pour notre vidéo : elle doit être adaptée à chaque rue.
- Les cars rapides sont classés « bus » (catégorie absente de COCO).
- Pas de temps réel.

## Données et éthique

Vidéo filmée par le groupe depuis un étage (aucune personne identifiable en gros plan). Vidéo de test : Pexels (licence libre). Sources dans `data/README.md`.
