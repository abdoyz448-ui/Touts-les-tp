n = int(input("Entrez un nombre : "))
copie = n
somme = 0
while copie > 0:
    chiffre = copie % 10
    fact = 1
    for i in range(1, chiffre + 1):
        fact = fact * i
    somme = somme + fact
    copie = copie // 10
if somme == n:
    print(n, "est un nombre fort")
else:
    print(n, "n'est pas un nombre fort")