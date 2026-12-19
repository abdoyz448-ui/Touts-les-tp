N = int(input("Entrez N : "))
somme = 0
for i in range(1, N + 1):
    somme = somme + 1 / i
print("Somme =", somme)