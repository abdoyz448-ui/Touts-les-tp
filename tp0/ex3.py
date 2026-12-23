a = int(input("Donner le nombre de A : "))
t = int(input("Donner le nombre de T : "))
g = int(input("Donner le nombre de G : "))
c = int(input("Donner le nombre de C : "))

total = a + t + g + c
gc = ((g + c) / total) * 100

print("Le pourcentage de GC est :", gc, "%")