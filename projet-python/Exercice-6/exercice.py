# Cellule 1 : Chargement des donnees
import seaborn as sns
import pandas as pd

titanic = sns.load_dataset("titanic")


# Cellule 2 : Dimensions du jeu de donnees
print("Dimensions (lignes, colonnes) :", titanic.shape)


# Cellule 3 : Types des colonnes et inspection
print(titanic.dtypes)
titanic.info()


# Cellule 4 : Valeurs manquantes par colonne
print(titanic.isna().sum())


# Cellule 5 : Repartition par classe et par port
print("Répartition par classe :")
print(titanic["class"].value_counts())

print("\nRépartition par port :")
print(titanic["embark_town"].value_counts())