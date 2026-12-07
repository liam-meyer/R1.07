liste = ["Alice", "Bob", "Charlie"]

def dictionnaire(list):
    d = {}
    newlist  = ""
    for i in list:
        newlist += i

    newlist = newlist.lower()

    for i in newlist:
        if i not in d.keys():
            d[i] = 1
        else:
            d[i] += 1

    dtri = {}

    for i in sorted(d):
        dtri[i] = d[i]
    return dtri

print(dictionnaire(liste))
