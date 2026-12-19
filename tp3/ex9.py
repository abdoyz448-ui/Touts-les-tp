chaine = input("Entrez une chaine : ")
chaine = chaine.lower()
chaine = chaine.replace(" ", "")
inverse = ""
for lettre in chaine:
    inverse = lettre + inverse
if chaine == inverse:
    print("C'est un palindrome")
else:
    print("Ce n'est pas un palindrome")