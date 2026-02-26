import os
os.system ("cls")

a,b,c=int(input("Escribe el primer numero")),int(input("Escribe el segundo numero")),int(input("Escribe el tercer numero"))
print(*sorted([a,b,c],reverse=True))