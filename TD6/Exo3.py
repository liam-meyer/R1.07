liste = ['a', 450, 3.14, True, "Hello"]

print(liste)
print(liste[2])
print(liste[-2])

liste[3] = False
print(liste)
ind = liste.index(3.14)
print(ind)

print(len(liste))

if 450 in liste:
    print(liste.index(450))
else:
    print("Pas dans la liste")

liste2 = [1, 4, 6, 3, 1, 9, 4, 3, 1]
print(f'Nb de 1 : {liste2.count(1)}')
print(f'Nb de 4 : {liste2.count(4)}')
print(f'Nb de 2 : {liste2.count(2)}')

liste3 = [10, 20, 30]
print(liste3)
liste3.append(40)
print(liste3)
liste3.append([50, 60])
liste3.extend(([50, 60]))
print(liste3)
liste3.insert(2, 25)
print(liste3)

liste4 = [10, 20, 25, 30, 40, 50, 60]
print(liste4)
liste4.remove(25)
print(liste4)
el_sup = liste4.pop(3)
print(liste4)
print(el_sup)

#liste4.clear()
print(liste4)

for e in liste4:
    print(e, end='-')
    
print()

for i in range(len(liste4)):
    print(liste4[i])