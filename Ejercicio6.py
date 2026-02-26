import os
os.system ("cls")

d,m,a=int(input("Escribe el dia")),int(input("Escribe el mes")),int(input("Escribe el año"))
print("Esa fecha es correcta" if 1<=m<=12 and 1<=d<=30 else "Esa fecha es incorrecta")
