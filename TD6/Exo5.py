etudiants = [
{
"numero": "e26145",
"nom": "WEBER",
"prenom": "Sophie",
"groupe": "RT13",
"notes": [13.0, 15.4, 12.7],
"adresse": {"commune": "Thann", "CP": 68800}
},
{
"numero": "e26218",
"nom": "BENALI",
"prenom": "Yanis",
"groupe": "RT12",
"notes": [11.4, 9.3, 14.5],
"adresse": {"commune": "Mulhouse", "CP": 68100}
},
{
"numero": "e26308",
"nom": "KOLENKO",
"prenom": "Anna",
"groupe": "RT11",
"notes": [18.3, 17.2, 19.2, 16.4],
"adresse": {"commune": "Colmar", "CP": 68000}
}
]

print(etudiants)
print(type(etudiants))
print(etudiants[1])
print(type(etudiants[1]))

dico_2 = etudiants[1]
print(type(dico_2))
print(dico_2['nom'])

print(etudiants[1]['nom'])

for note in etudiants[2]['notes']:
    print(note)