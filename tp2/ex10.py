a=input("saiser une seul caractère:")[0]
if "A"<=a<="Z" or "a"<=a<="z" :
    if a=="y" or a=="e" or a=="i" or a=="u" or a=="a" or a=="o" or a=="Y" or a=="E" or a=="A" or a=="I"or a=="O"or a=="U":
        print("votre caractère est voyelle")
    else:
        print("votre caractère est consonne")
else:
    print("autre caractère")