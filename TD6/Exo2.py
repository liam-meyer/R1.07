equipement = "SW_01"
debit = 987.654321
nb_paquets = 123456789
taux_perte = 0.0369852

print(f"L'equipement est : {equipement}")
print(f"debit : {debit:.2f} Mbits")
print(f"taux : {taux_perte:.2%}")
print(f"nb paquets : {nb_paquets}")
print(f"nb paquets : {nb_paquets:,}")
print(f"nb paquets : {nb_paquets:_}")
print(f"nb paquets : *{nb_paquets:>16}*")
print(f"nb paquets : *{nb_paquets:^16}*")
print(f"nb paquets : *{nb_paquets:<16}*")

