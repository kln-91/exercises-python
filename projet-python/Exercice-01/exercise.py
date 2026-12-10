#EXERCICE 1 — Variables et calculs

# Creation des variables
produit = "Clavier"
prix_ht = 19.90
quantite = 3
taux_tva = 0.2

# Calcul du total hors taxes
total_ht = prix_ht * quantite

# Calcul du total toutes taxes comprises
total_ttc = total_ht * (1 + taux_tva)

# Affichage du resultat
print(f"{quantite} x {produit} : {total_ttc:.2f} euros TTC")

# Le prix est maintenant stocke sous forme de texte
prix_texte = "19.90"

# Conversion du texte en nombre decimal
prix_ht = float(prix_texte)

# Nouveau calcul du total
total_ht = prix_ht * quantite
total_ttc = total_ht * (1 + taux_tva)

# Affichage apres conversion
print(
    f"Apres conversion : {quantite} x {produit} : "
    f"{total_ttc:.2f} euros TTC"
)