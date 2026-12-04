n = float(input("Vous cherchez la table de multiplication de quel nombre ?"))
liste = []
for i in range(0,10):
    liste.append(round(n*i, 1))

for val in liste:
    print(f"{n} * {liste.index(val)} = {val}")