# Cellule 1 : Chargement des donnees nettoyees
from pathlib import Path
import pandas as pd

chemins = [
    Path("data/titanic_propre.csv"),
    Path("../Exercice-8/data/titanic_propre.csv"),
    Path("projet-python/Exercice-8/data/titanic_propre.csv"),
]
chemin_csv = next((chemin for chemin in chemins if chemin.exists()), None)
if chemin_csv is None:
    raise FileNotFoundError("Lancez l'exercice depuis le depot ou son dossier.")
df = pd.read_csv(chemin_csv)


# Cellule 2 : Survie par classe et par sexe
survie_classe_sexe = df.groupby(["pclass", "sex"], observed=False)["survived"].mean() * 100
print(survie_classe_sexe.round(1))
# Markdown : Dans chaque classe, les femmes ont un taux de survie nettement supérieur à celui des hommes.


# Cellule 3 : Survie par tranche d'age
df["tranche_age"] = pd.cut(
    df["age"],
    bins=[0, 12, 18, 60, 100],
    labels=["enfant", "ado", "adulte", "senior"]
)
survie_age = df.groupby("tranche_age", observed=False)["survived"].mean() * 100
print(survie_age.round(1))
# Markdown : Les enfants présentent un taux de survie élevé, confirmant la priorité accordée aux plus jeunes.


# Cellule 4 : Prix moyen par port et repartition des classes
prix_par_port = df.groupby("embark_town", observed=False)["fare"].mean().round(2)
repartition_classes_port = pd.crosstab(df["embark_town"], df["pclass"], normalize="index").round(2)
print(prix_par_port)
print(repartition_classes_port)
# Markdown : Le port avec le tarif moyen le plus élevé s'explique en partie par une plus forte proportion de passagers de 1re classe.


# Cellule 5 : Impact du fait de voyager seul sur la survie
# Si la colonne 'alone' n'est pas presente, on peut la reconstruire via sibsp et parch
if "alone" not in df.columns and {"sibsp", "parch"}.issubset(df.columns):
    df["alone"] = (df["sibsp"] + df["parch"]) == 0

if "alone" in df.columns:
    survie_seul = df.groupby("alone", observed=False)["survived"].mean() * 100
    print(survie_seul.round(1))
# Markdown : Comparer les taux selon 'alone' permet d'observer si voyager seul réduisait ou augmentait les chances de survie.