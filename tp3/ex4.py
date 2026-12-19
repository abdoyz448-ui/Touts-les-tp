n = int(input("Entrez un nombre : "))
somme = 0
for i in range(1, n):
    if n % i == 0:
        somme = somme + i
if somme == n:
    print(n, "est parfait")
else:
    print(n, "n'est pas parfait")