chaine = input("Entrez la grande chaine : ")
motif = input("Entrez le petit mot : ")
trouve = False
position = -1

for i in range(len(chaine) - len(motif) + 1):
    ok = True
    for j in range(len(motif)):
        if chaine[i + j] != motif[j]:
            ok = False
    if ok == True:
        trouve = True
        position = i
        break

if trouve == True:
    print("Motif trouve a la position", position)
else:
    print("Motif non trouve")