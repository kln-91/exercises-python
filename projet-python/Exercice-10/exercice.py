# Cellule 1 : Chargement et creation de la table ports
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

ports = pd.DataFrame({
    "embark_town": ["Southampton", "Cherbourg", "Queenstown"],
    "pays": ["Angleterre", "France", "Irlande"],
})


# Cellule 2 : Jointure en left et controle du nombre de lignes
nb_avant = len(df)
df_joint = df.merge(ports, on="embark_town", how="left", validate="many_to_one")
nb_apres = len(df_joint)

assert nb_apres == nb_avant, "Le nombre de lignes a changé !"
print(f"Lignes avant : {nb_avant} | Lignes apres : {nb_apres}")


# Cellule 3 : Effectifs et taux de survie par pays
stats_pays = df_joint.groupby("pays", observed=False).agg(
    passagers=("survived", "size"),
    taux_survie=("survived", "mean")
)
stats_pays["taux_survie_pct"] = (stats_pays["taux_survie"] * 100).round(1)
print(stats_pays)


# Cellule 4 : Retrait de Queenstown et comparaison inner vs left
ports_sans_qt = ports[ports["embark_town"] != "Queenstown"]

df_inner = df.merge(ports_sans_qt, on="embark_town", how="inner", validate="many_to_one")
df_left = df.merge(ports_sans_qt, on="embark_town", how="left", validate="many_to_one")

print("Lignes en inner :", len(df_inner))
print("Lignes en left :", len(df_left))
print("Manquants sur 'pays' en left :", df_left["pays"].isna().sum())
# Markdown : En "inner", les passagers embarqués à Queenstown sont exclus ; en "left", ils sont conservés avec la valeur NaN pour 'pays'.