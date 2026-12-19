print("cette programme est pour resolue un equation de 2eme degre ax²+bx+c=0 : ")
a=float(input("saiser la valeur de a :"))
b=float(input("saiser la valeur de b :"))
c=float(input("saiser la valeur de c:"))
if a==0 and b==0 and c==0 :
    print("la solution de cette equation est l'ensemble R")
else:
    if a==0 and b==0 and c != 0:
        print("la solution de cette equation est l'ensemble vide")
    if a==0 and b != 0 and c != 0 :
        print(f"la solution de l'equation est : {-c/b}")
    if a != 0 and b==0 and c != 0 :
        d=-4*a*c
        import cmath
        z=(cmath.sqrt(d))/(2*a)
        print("l'equation n'admet pas a solution dans R")
        print(f"mais dans C l'equation il admet deux solution imaginire: Z1={z:.2f} et Z2={-z:.2f} ")
    if a != 0 and b != 0 and c != 0 :
        D=(b*b)-4*a*c
        if D<0  :
            import cmath
            print(f"l'equation n'admet pas a solution dans R")
            print(f"mais dans C il admet deux solution imaginire: Z1={(-b-cmath.sqrt(D))/(2*a):.2f} et Z2={(-b+cmath.sqrt(D))/(2*a):.2f} ")

        if D==0 :
            print(f"la solution de l'equation est : {-b/(2*a)}")
        if D>0 :
            print(f"puisque D positif donc l'equation admet 2 solution : X1={(-b-D**0.5)/(2*a):.2f}et X2={(-b+D**0.5)/(2*a):.2f}")
    if a != 0 and b !=0 and c==0 :
        de=(b*b)
        print(f"la solution de l'equation est : z1={(-b-de**0.5)/(2*a):.2f} et Z2={(-b+de**0.5)/(2*a)}")
        