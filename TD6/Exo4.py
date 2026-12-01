"""dico = {'cle1': 10, 'cle2': 20}
val = dico['cle2']
dico['cle1'] = 99
val = dico['cle3'] # Erreur
dico['cle3'] = 30

del dico['cle2']
val_sup = dico.pop('cle1')"""

dico = {'a':10, 'b':20, 'c':30}

#par clés
for cle in dico.keys():
    print(cle)

for val in dico.values():
    print(val)

for cle, val in dico.items():
    print(f'la cle : {cle} a pour valeur : {val}')

for i, (cle, val) in enumerate(dico.items()):
    print(f'la cle {i} : {cle} a pour valeur : {val}')