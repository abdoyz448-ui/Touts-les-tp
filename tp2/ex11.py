h=int(input("saiser un nomber entre 0 et 6:"))
if 0<=h<=6 :
    if h==0:
     print("dimanche")
    elif h==1:
        print("lundi")
    elif h==2:
        print("mardi")
    elif h==3:
        print("mercredi")
    elif h==4:
        print("jeudi")
    elif h==5:
        print("vendredi")
    elif h==6:
        print("samedi")

else:
    print("erreur votre nombre il doint compris entre 0 et 6")