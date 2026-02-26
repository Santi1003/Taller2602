import os
os.system ("cls")

c=float(input("Cual fue el precio de su compra?"))
print(c*0.8 if c>300.000 else "No obtienes descuento")