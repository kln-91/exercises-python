from outils import convertir_note, moyenne, mention


notes_brutes = ["12,5", "15", "abc", "9", "18,25"]

notes_valides = []
notes_ignorees = 0

for note_texte in notes_brutes:
    note_convertie = convertir_note(note_texte)
    if note_convertie is not None:
        notes_valides.append(note_convertie)
    else:
        notes_ignorees += 1

moyenne_notes = moyenne(notes_valides)
mention_obtenue = mention(moyenne_notes)

print(f"Notes ignorées : {notes_ignorees}")
print(f"Moyenne : {moyenne_notes:.2f}")
print(f"Mention : {mention_obtenue}")
