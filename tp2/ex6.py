a=int(input("donner un nomber entier positif:"))
b=int(input("saiser un nomber entier positif:"))
if a<=0 or b<=0 :
    print("erreur votre nomber doivent etre strictement positif ")
else:
 if a%b==0 :
    print("a est divisible par b")
 else:
    print("a n'est pas divisible par b")