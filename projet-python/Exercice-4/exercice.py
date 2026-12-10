# Liste des ventes du cafe
ventes = [
    {"produit": "café", "prix": 2.5, "quantite": 120},
    {"produit": "thé", "prix": 2.0, "quantite": 80},
    {"produit": "jus", "prix": 3.5, "quantite": 45},
]


# Construction du dictionnaire du chiffre d'affaires par produit
ca_par_produit = {}

for vente in ventes:
    nom_produit = vente["produit"]
    ca_produit = vente["prix"] * vente["quantite"]
    ca_par_produit[nom_produit] = ca_produit

print(ca_par_produit)


# Calcul du chiffre d'affaires total
ca_total = sum(ca_par_produit.values())
print(f"Total : {ca_total:.2f} euros")


# Recherche du produit qui rapporte le plus
meilleur_produit = max(ca_par_produit, key=ca_par_produit.get)
print(f"Meilleur produit : {meilleur_produit}")