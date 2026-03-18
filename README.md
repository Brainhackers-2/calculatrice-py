# 🧮 Calculatrice Desktop (Python)

Une calculatrice desktop avec interface graphique moderne, développée en Python avec la bibliothèque **tkinter** — incluse nativement dans Python, aucune installation supplémentaire requise.

## Aperçu

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat-square&logo=python)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)

## Fonctionnalités

- Opérations de base : addition, soustraction, multiplication, division
- Touche `±` pour inverser le signe
- Touche `%` pour convertir en pourcentage
- Touche `⌫` pour supprimer le dernier caractère
- Touche `C` pour effacer tout
- Interface sombre style iOS
- Aucune dépendance externe

## Prérequis

- Python 3.x installé sur votre machine

Vérifier votre version Python :

```bash
python --version
```

## Installation & Lancement

**1. Cloner ou télécharger le projet**

```bash
git clone https://github.com/votre-utilisateur/calculatrice.git
cd calculatrice
```

**2. Lancer l'application**

```bash
python calculatrice.py
```

## Structure du code

```
calculatrice.py
│
├── class Calculatrice        # Classe principale
│   ├── __init__()            # Initialisation de la fenêtre et de l'affichage
│   ├── creer_bouton()        # Génération dynamique des boutons
│   └── action()              # Gestion des actions (calcul, effacement, etc.)
│
└── main                      # Point d'entrée — lance la fenêtre tkinter
```

## Boutons disponibles

| Bouton | Action |
|--------|--------|
| `0–9` | Saisir un chiffre |
| `+` `−` `×` `÷` | Opérateurs arithmétiques |
| `=` | Calculer le résultat |
| `C` | Effacer toute la saisie |
| `⌫` | Supprimer le dernier caractère |
| `±` | Inverser le signe du nombre |
| `%` | Diviser le nombre par 100 |

## Technologies

- **Python 3**
- **Tkinter** — bibliothèque GUI standard de Python

## Limitations

> Cette application est une application **desktop** uniquement.
> Elle ne peut pas être déployée sur des plateformes web comme Vercel, Netlify ou Heroku.
> Pour une version web, voir [`index.html`](index.html).
