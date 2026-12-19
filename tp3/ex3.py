n = int(input("Entrez un nombre : "))
if n == 0:
    print("Nombre de chiffres = 1")
else:
    compteur = 0
    while n != 0:
        compteur = compteur + 1
        n = n // 10
    print("Nombre de chiffres =", compteur)