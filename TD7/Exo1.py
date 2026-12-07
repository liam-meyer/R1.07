ventes={"Dupont":14, "Hervy":19, "Geoffroy":15, "Layec":21}

def nb_ventes(d):
    somme = 0
    for i in d.values():
        somme += i

    return somme

print(nb_ventes(ventes))
