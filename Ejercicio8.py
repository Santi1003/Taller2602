import os
os.system ("cls")

d,m,a=int(input("Escribe el dia")),int(input("Escribe el mes")),int(input("Escribe el año"))
d+=1
if d>30: d,m=1,m+1
if m>12: m,a=1,a+1
print(d,m,a)