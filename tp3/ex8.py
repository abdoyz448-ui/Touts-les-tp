ch = input("Entrez une chaine : ")
ca = input("Entrez un caractere : ")
c = 0
for l in ch:
    if l == ca:
        c = c + 1
print("Nombre de fois =", c)