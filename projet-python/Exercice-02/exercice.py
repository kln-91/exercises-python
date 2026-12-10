# PARTIE A : CLASSER LES TEMPERATURES

def classer_temperature(temperature):
    if temperature < 0:
        return "gel"
    elif temperature < 15:
        return "froid"
    elif temperature < 25:
        return "doux"
    else:
        return "chaud"


# Tests avec les temperatures demandees
temperatures = [-3, 0, 15, 31]

for temperature in temperatures:
    categorie = classer_temperature(temperature)
    print(f"{temperature} °C : {categorie}")


# PARTIE B : VERIFIER LES ANNEES BISSEXTILES

def est_bissextile(annee):
    return (
        (annee % 4 == 0 and annee % 100 != 0)
        or annee % 400 == 0
    )


# Tests avec les annees demandees
annees = [2024, 1900, 2000]

for annee in annees:
    if est_bissextile(annee):
        print(f"{annee} : bissextile")
    else:
        print(f"{annee} : non bissextile")