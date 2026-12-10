# Cellule 1 : Imports et preparation du dossier figures
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

current_dir = Path.cwd()
exercise_dirs = [
    current_dir,
    current_dir / "projet-python" / "Exercice-12",
    current_dir / "Exercice-12",
    current_dir.parent / "Exercice-12",
]
exercise_dir = next(
    (path for path in exercise_dirs if path.name.lower() == "exercice-12"),
    None,
)
if exercise_dir is None:
    raise FileNotFoundError("Lancez l'exercice depuis le depot ou son dossier.")

figures_dir = exercise_dir / "figures"
figures_dir.mkdir(exist_ok=True)

titanic = sns.load_dataset("titanic")
titanic["classe_fr"] = titanic["class"].map(
    {"First": "1re", "Second": "2e", "Third": "3e"}
)
titanic["sexe_fr"] = titanic["sex"].map({"female": "Femme", "male": "Homme"})
taxis = sns.load_dataset("taxis")
taxis["pickup"] = pd.to_datetime(taxis["pickup"])


# Graphique 1 : Quel age avaient les passagers ? (Histogramme -> 1 variable quantitative)
fig, ax = plt.subplots(figsize=(9, 4.5))
sns.histplot(data=titanic, x="age", bins=30, ax=ax)
ax.set_title("La majorité des passagers avaient entre 20 et 40 ans")
ax.set_xlabel("Âge (années)")
ax.set_ylabel("Nombre de passagers")
fig.savefig(figures_dir / "01_age_passagers.png", dpi=150, bbox_inches="tight")
plt.show()
# Conclusion : La distribution est concentrée autour des jeunes adultes, avec une présence notable d'enfants.


# Graphique 2 : La survie selon la classe et le sexe (Barplot -> categorie, mesure et hue)
fig, ax = plt.subplots(figsize=(9, 4.5))
sns.barplot(
    data=titanic,
    x="classe_fr",
    y="survived",
    hue="sexe_fr",
    order=["1re", "2e", "3e"],
    errorbar=None,
    ax=ax,
)
ax.set_ylim(0, 1)
ax.set_title("Les femmes et les passagers de 1re classe ont eu un taux de survie plus élevé")
ax.set_xlabel("Classe du billet")
ax.set_ylabel("Taux de survie")
fig.savefig(figures_dir / "02_survie_classe_sexe.png", dpi=150, bbox_inches="tight")
plt.show()
# Conclusion : Le taux de survie diminue en descendant de classe et reste nettement plus fort chez les femmes.


# Graphique 3 : Le prix du billet selon la classe (Boxplot -> distribution d'une mesure par categorie)
ordre_classes = ["1re", "2e", "3e"]
fig, ax = plt.subplots(figsize=(9, 4.5))
sns.boxplot(data=titanic, x="classe_fr", y="fare", order=ordre_classes, ax=ax)
ax.set_title("Les billets de 1re classe sont nettement plus chers et plus dispersés")
ax.set_xlabel("Classe")
ax.set_ylabel("Prix du billet (fare)")
fig.savefig(figures_dir / "03_prix_par_classe.png", dpi=150, bbox_inches="tight")
plt.show()
# Conclusion : La médiane et l'amplitude des prix chutent fortement entre la 1re, la 2e et la 3e classe.


# Graphique 4 : Taxis - le chiffre d'affaires jour apres jour (Lineplot -> evolution temporelle)
ca_jour = taxis.set_index("pickup")["total"].resample("D").sum().reset_index()
fig, ax = plt.subplots(figsize=(9, 4.5))
sns.lineplot(data=ca_jour, x="pickup", y="total", ax=ax)
ax.set_ylim(bottom=0)
ax.set_title("Évolution quotidienne du chiffre d'affaires des taxis")
ax.set_xlabel("Date")
ax.set_ylabel("Chiffre d'affaires total ($)")
fig.savefig(figures_dir / "04_ca_quotidien_taxis.png", dpi=150, bbox_inches="tight")
plt.show()
# Conclusion : Le chiffre d'affaires journalier suit une dynamique régulière avec des variations marquées selon les jours.


# Graphique 5 : Taxis - le lien entre distance et prix (Scatterplot -> 2 variables quantitatives)
fig, ax = plt.subplots(figsize=(9, 4.5))
sns.scatterplot(data=taxis, x="distance", y="total", alpha=0.5, ax=ax)
ax.set_xlim(left=0)
ax.set_ylim(bottom=0)
ax.set_title("Le montant total de la course augmente globalement avec la distance")
ax.set_xlabel("Distance parcourue (miles)")
ax.set_ylabel("Montant total ($)")
fig.savefig(figures_dir / "05_distance_vs_prix_taxis.png", dpi=150, bbox_inches="tight")
plt.show()
# Conclusion : Une forte tendance croissante relie la distance et le prix, avec quelques écarts liés aux péages, pourboires ou attentes.