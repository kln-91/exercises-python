# Liste des temperatures de la semaine
temperatures = [12.5, 14, 9.5, 17, 21, 19.5, 11]


# Calcul de la moyenne
moyenne = sum(temperatures) / len(temperatures)
print(f"Moyenne : {moyenne:.2f} °C")


# Recherche du minimum et du maximum
minimum = min(temperatures)
maximum = max(temperatures)

print(f"Minimum : {minimum} °C")
print(f"Maximum : {maximum} °C")


# Compter les jours au-dessus de 15 °C
jours_au_dessus_15 = 0

for temperature in temperatures:
    if temperature > 15:
        jours_au_dessus_15 += 1

print(f"Jours au-dessus de 15 °C : {jours_au_dessus_15}")


# Conversion des temperatures en Fahrenheit
fahrenheit = []

for temperature in temperatures:
    conversion = temperature * 9 / 5 + 32
    fahrenheit.append(round(conversion, 1))

print("Temperatures en Fahrenheit :", fahrenheit)


# Afficher chaque jour avec son numero
for numero, temperature in enumerate(temperatures, start=1):
    print(f"Jour {numero} : {temperature} °C")
