# Exercices Python - Analyse de données

Ce dépôt rassemble une série d'exercices pratiques réalisés avec Python dans des notebooks Jupyter. Les exercices couvrent l'exploration de données, le nettoyage, les requêtes avec Pandas, les jointures et la visualisation avec Matplotlib et Seaborn.

## Exercices

| Exercice | Thème principal |
| --- | --- |
| [Exercice 6](projet-python/Exercice-6/exercice.ipynb) | Découverte du jeu de données Titanic |
| [Exercice 7](projet-python/Exercice-7/exercice.ipynb) | Filtrage et interrogation des passagers |
| [Exercice 8](projet-python/Exercice-8/exercice.ipynb) | Nettoyage, doublons, types et valeurs aberrantes |
| [Exercice 9](projet-python/Exercice-9/exercice.ipynb) | Agrégations et analyse de la survie |
| [Exercice 10](projet-python/Exercice-10/exercice.ipynb) | Jointures et enrichissement des données |
| [Exercice 11](projet-python/Exercice-11/exercice.ipynb) | Analyse des courses de taxis à New York |
| [Exercice 12](projet-python/Exercice-12/exercice.ipynb) | Synthèse sous forme de graphiques |

## Technologies utilisées

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Installation

Depuis la racine du dépôt, créer puis activer un environnement virtuel :

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

Installer les dépendances :

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install jupyter
```

## Lancement

Lancer Jupyter Notebook :

```powershell
jupyter notebook
```

Puis ouvrir le dossier `projet-python` et sélectionner un exercice.

## Jeux de données

- Le jeu Titanic est chargé depuis une source publique dans les exercices concernés.
- Une copie nettoyée est enregistrée dans `projet-python/Exercice-8/data/titanic_propre.csv`.
- Les données de taxis utilisées dans les exercices 11 et 12 sont chargées depuis une source publique.
- Les graphiques générés par l'exercice 12 sont disponibles dans `projet-python/Exercice-12/figures`.

## Compétences travaillées

- Chargement et inspection de jeux de données
- Gestion des valeurs manquantes
- Correction de types et suppression de doublons
- Filtrage, agrégation et jointures
- Création de graphiques adaptés aux données
- Présentation de conclusions à partir de résultats calculés
