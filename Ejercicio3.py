import os
os.system ("cls")

a,b=int(input("Escribe el primer numero")),int(input("Escribe el segundo numero"))
print("Son multiplos" if a%b==0 or b%a==0 else "No son multiplos")