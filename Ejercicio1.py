import os
os.system("cls")

n=int(input("Pon un numero cualquiera"))
print("Este numero es positivo" if n>0 else "Este numero es negativo" if n<0 else "Cero")