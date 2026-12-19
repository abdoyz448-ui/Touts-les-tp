N = int(input("Entrez N : "))
for n in range(1, N + 1):
    texte = str(n)
    nb = len(texte)
    somme = 0
    for lettre in texte:
        chiffre = int(lettre)
        puissance = 1
        for i in range(nb):
            puissance = puissance * chiffre
        somme = somme + puissance
    if somme == n:
        print(n)