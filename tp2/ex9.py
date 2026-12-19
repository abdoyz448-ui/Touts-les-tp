g=input("saiser un caractère:")
g= g[0]
if "A"<=g<="Z":
    print(f"{g} est une lettre majuscul.")
elif "a"<=g<="z":
    print(f"{g} est une lettre miniscule")
else:
    print(" autre caractère")