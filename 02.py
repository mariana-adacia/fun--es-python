import math

def hipotenusa(a, b):
    return math.sqrt(a**2 + b**2)

a = float(input("Digite o cateto A: "))
b = float(input("Digite o cateto B: "))

h = hipotenusa(a, b)

print(f"Hipotenusa = {h}")