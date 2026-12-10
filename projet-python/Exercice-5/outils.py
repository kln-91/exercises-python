# Conversion d'une note texte en float (avec virgule geree)
def convertir_note(texte):
    try:
        texte_propre = str(texte).replace(",", ".").strip()
        return float(texte_propre)
    except (ValueError, TypeError):
        return None


# Calcul de la moyenne d'une liste de notes valides
def moyenne(valeurs):
    if not valeurs:
        return 0.0
    return sum(valeurs) / len(valeurs)


# Attribution de la mention selon la note
def mention(note):
    if note < 0:
        return "Aucune"
    if note < 12:
        return "Passable"
    if note < 14:
        return "Assez bien"
    if note < 16:
        return "Bien"
    return "Très bien"
