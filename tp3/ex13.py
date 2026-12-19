N = int(input("Entrez N : "))
for nombre in range(2, N + 1):
    est_premier = True
    for i in range(2, nombre):
        if nombre % i == 0:
            est_premier = False
    if est_premier == True:
        print(nombre)