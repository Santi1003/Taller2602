import os
os.system ("cls")

n=int(input("Escribe una nota entre 0 y 10"))
pal=["cero","uno","dos","tres","cuatro","cinco","seis","siete","ocho","nueve","diez"]
print(pal[n] if 0<=n<=10 else "El maximo es 10")