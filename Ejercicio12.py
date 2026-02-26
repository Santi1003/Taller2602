import os
os.system ("cls")

n=int(input("Cuantas llantas compraste"))
p=30000 if n<5 else 25000 if n<=10 else 20000
print("Precio c/u:",p,"Total:",p*n)