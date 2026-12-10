# Cellule 1 : Chargement et conversion des dates
import seaborn as sns
import pandas as pd

taxis = sns.load_dataset("taxis")
taxis["pickup"] = pd.to_datetime(taxis["pickup"])
taxis["dropoff"] = pd.to_datetime(taxis["dropoff"])

print("Dimensions :", taxis.shape)
print("Periode :", taxis["pickup"].min(), "->", taxis["pickup"].max())


# Cellule 2 : Nombre de courses et chiffre d'affaires par jour
taxis_index = taxis.set_index("pickup")

resume_journalier = pd.DataFrame({
    "nb_courses": taxis_index["total"].resample("D").count(),
    "ca_total": taxis_index["total"].resample("D").sum()
})
print(resume_journalier.head())


# Cellule 3 : Heure de la journee la plus chargee
taxis["heure"] = taxis["pickup"].dt.hour
courses_par_heure = taxis["heure"].value_counts().sort_index()
heure_plus_chargee = courses_par_heure.idxmax()
print(f"Heure la plus chargee : {heure_plus_chargee}h ({courses_par_heure.max()} courses)")


# Cellule 4 : Jour de la semaine avec le pourboire moyen le plus eleve
taxis["jour_semaine"] = taxis["pickup"].dt.day_name()
pourboire_par_jour = taxis.groupby("jour_semaine")["tip"].mean().sort_values(ascending=False)
print(pourboire_par_jour.round(2))
print("Meilleur jour (pourboire moyen) :", pourboire_par_jour.index[0])


# Cellule 5 : Duree des courses en minutes et detection des aberrantes
taxis["duree_min"] = (taxis["dropoff"] - taxis["pickup"]).dt.total_seconds() / 60

durees_aberrantes = taxis[(taxis["duree_min"] <= 0) | (taxis["duree_min"] > 180)]
print("Nombre de durees aberrantes (<= 0 ou > 180 min) :", len(durees_aberrantes))

# Filtrage des durees coherentes
taxis_propre = taxis[(taxis["duree_min"] > 0) & (taxis["duree_min"] <= 180)].copy()
print("Duree moyenne (courses valides) :", round(taxis_propre["duree_min"].mean(), 2), "min")