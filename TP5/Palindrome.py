mot = input("Entrez un mot ou une phrase : ")
mot_clean = ""
palindrome = True

mot = mot.lower()
for i in range(len(mot)):
    if mot[i].isalpha():
        mot_clean += mot[i]

for i in range(len(mot_clean)//2):
    if mot_clean[i] != mot_clean[-1-i]:
        palindrome = False

if palindrome:
    print(f"la phrase : {mot} est un palindrome !")
else:
    print(f"la phrase : {mot} n'est pas un palindrome !")
