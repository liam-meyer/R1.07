chaine = "Le train avance avec ses wagons."
chaine = chaine.lower()
count = 0
nb_voyelles = 0
for e in chaine:
    count += 1

for char in chaine:
    if char in "aeiouy":
        nb_voyelles += 1

pourcentage = round(nb_voyelles / count * 100, 1)
subchaine = 'wagon'

pos = 0
for i in range(len(chaine)):
    if chaine[i:i + len(subchaine)] == subchaine:
        pos = i
        break


nb_occ = 0
for i in range(len(chaine)):
    if chaine[i:i + len(subchaine)] == subchaine:
        nb_occ += 1

print(count, pourcentage, pos, nb_occ)
