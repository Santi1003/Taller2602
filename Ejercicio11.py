import os
os.system ("cls")

n=input("Escribe un numero con 3 cifras")
print("Es capicúa" if n==n[::-1] else "No es capicúa")