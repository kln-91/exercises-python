# Cellule 1 : Chargement et copie de travail
import seaborn as sns
import pandas as pd

titanic = sns.load_dataset("titanic").copy()


# Cellule 2 : Traitement des valeurs manquantes
# Imputation de l'age par la mediane de (pclass, sex)
titanic["age"] = titanic["age"].fillna(
    titanic.groupby(["pclass", "sex"])["age"].transform("median")
)

# Suppression des 2 lignes sans port d'embarquement
titanic = titanic.dropna(subset=["embark_town"])

# Suppression de la colonne deck (trop de manquants)
titanic = titanic.drop(columns=["deck"])


# Cellule 3 : Examen des doublons
nb_doublons = titanic.duplicated().sum()
print("Nombre de lignes dupliquees detectees :", nb_doublons)
# Choix : on conserve ou on supprime selon la justification documentee en Markdown
# Exemple si suppression des doublons exacts :
titanic = titanic.drop_duplicates()


# Cellule 4 : Suppression des colonnes redondantes et correction des types
colonnes_a_supprimer = [col for col in ["alive", "who", "adult_male", "class", "embarked"] if col in titanic.columns]
titanic = titanic.drop(columns=colonnes_a_supprimer)

titanic["survived"] = titanic["survived"].astype(int)
titanic["pclass"] = titanic["pclass"].astype("category")
titanic["sex"] = titanic["sex"].astype("category")
titanic["embark_town"] = titanic["embark_town"].astype("category")


# Cellule 5 : Detection des valeurs aberrantes sur le tarif (fare)
q1 = titanic["fare"].quantile(0.25)
q3 = titanic["fare"].quantile(0.75)
iqr = q3 - q1
borne_haute = q3 + 1.5 * iqr

billets_hors_bornes = titanic[titanic["fare"] > borne_haute]
print("Nombre de billets au-dessus de la borne haute :", len(billets_hors_bornes))
# On conserve les tarifs eleves car ils correspondent a des billets reels (information metier)


# Cellule 6 : Sauvegarde du jeu nettoye
from pathlib import Path

data_dir = Path("data")
data_dir.mkdir(parents=True, exist_ok=True)
titanic.to_csv(data_dir / "titanic_propre.csv", index=False)
print("Fichier data/titanic_propre.csv enregistré :", titanic.shape)