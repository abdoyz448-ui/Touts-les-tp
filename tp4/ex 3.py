chaine = input("Entrez une chaine : ")
resultat = ""
compteur = 1
for i in range(1, len(chaine)):
    if chaine[i] == chaine[i - 1]:
        compteur = compteur + 1
    else:
        resultat = resultat + chaine[i - 1] + str(compteur)
        compteur = 1
resultat = resultat + chaine[-1] + str(compteur)
print(resultat)
