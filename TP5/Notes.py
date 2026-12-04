somme = 0
total_coef = 0
admis = True

for i in range(5):
    question = input(f"Veuillez entrer la note du module {i} et le coefficient correspondant : ")
    note_coef = question.split(" ")
    note = int(note_coef[0])
    coef = int(note_coef[1])
    somme += note*coef
    total_coef += coef
    if note < 8:
        admis = False

moyenne = somme/total_coef

if moyenne >= 10 and admis:
    print(f"Admis : moyenne = {moyenne}")
else:
    print(f"Non admis : moyenne = {moyenne}")