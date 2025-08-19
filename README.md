# Hand Tracking Project

## 📌 Description
# 🖐️ Hand Tracking en Webcam

Ce projet utilise **OpenCV** et **MediaPipe** pour détecter et suivre les mains en temps réel via la webcam.  
Il affiche les **21 points clés de la main** connectés entre eux afin de former le squelette de la main.

---
s

## 🚀 Installation
1. Cloner ce dépôt :
```bash
git clone https://github.com/ton-compte/hand-tracking-project.git
```
2. Installer les dépendances :
```bash
pip install -r requirements.txt
```

## ▶️ Utilisation
Mettre une vidéo dans le dossier `data/` et modifier le chemin dans `src/hand_tracking.py`.

Lancer :
```bash
python src/hand_tracking.py
```

Appuyer sur **X** pour fermer la fenêtre.

## 📸 Démo
![Hand Tracking Demo](demo/demo_image.jpg)
