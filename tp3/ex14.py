ch = input("Entrez une chaine : ")
resultat = ""
for l in ch:
    if l not in resultat:
        resultat = resultat + l
print(resultat)