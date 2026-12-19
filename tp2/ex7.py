p1=input("premier personne saiser votre nom :")
a1=int(input("saiser votre age:"))
p2=input("deuxieme personne saiser voter nom:")
a2=int(input("saiser votre age:"))
p3=input("troisieme personne saiser votre nom:")
a3=int(input("saiser votre age:"))
if a1>a2 :
    if a2>a3:
        print(f"le plus agèe est: {p1}")
    else:
        if a1>a3 :
            print(f"le plus agèe est: {p1}")
        else:
            print(f"le plus agèe est: {p3}")
else:
    if a1>a3:
        print(f"le plus agèe est: {p2}")
    else:
        if a2>a3:
            print(f"le plus agèe est: {p2}")
        else:
            print(f"le plus agèe est: {p3}")