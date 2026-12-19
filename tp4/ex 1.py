q=int(input("saiser un nomber:"))
g=0
d=q//2
if q>0 :
  for i in range(1,d+1):
    if q%i==0:
      g=g+i
  if q==g :
      print("nomber parfait")
  else:
      print("non parfait")
else: 
  print("saiser un nomber positif")
    