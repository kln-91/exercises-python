# Cellule 1 : Chargement des donnees
import seaborn as sns

titanic = sns.load_dataset("titanic")


# Cellule 2 : Passagers de moins de 18 ans
mineurs = titanic[titanic["age"] < 18]
nb_mineurs = len(mineurs)
print(f"Moins de 18 ans : {nb_mineurs}")


# Cellule 3 : 5 billets les plus chers avec classe et port
top_5_billets = titanic.sort_values("fare", ascending=False)[["fare", "class", "embark_town"]].head(5)
billet_max = top_5_billets["fare"].max()
print(top_5_billets)
print(f"Billet le plus cher : {billet_max:.2f}")


# Cellule 4 : Part des femmes en 1re classe
passagers_1re = titanic[titanic["pclass"] == 1]
femmes_1re = passagers_1re[passagers_1re["sex"] == "female"]
part_femmes_1re = (len(femmes_1re) / len(passagers_1re)) * 100
print(f"Femmes en 1re classe : {part_femmes_1re:.1f}%")


# Cellule 5 : Taux de survie (femmes 1re classe vs hommes 3e classe)
taux_survie_femmes_1re = femmes_1re["survived"].mean() * 100

hommes_3e = titanic[(titanic["pclass"] == 3) & (titanic["sex"] == "male")]
taux_survie_hommes_3e = hommes_3e["survived"].mean() * 100

print(f"Survie femmes 1re : {taux_survie_femmes_1re:.1f}%")
print(f"Survie hommes 3e : {taux_survie_hommes_3e:.1f}%")