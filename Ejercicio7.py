import os
os.system ("cls")

d,m,a=int(input("Escribe el dia")),int(input("Escribe el mes")),int(input("Escribe el año"))
dias=[31,28,31,30,31,30,31,31,30,31,30,31]
print("Esa fecha es correcta" if 1<=m<=12 and 1<=d<=dias[m-1] else "Esa fecha es incorrecta")