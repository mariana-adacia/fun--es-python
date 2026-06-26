def converter(pol):
    cm = pol * 2.54
    return cm


# Programa principal
pol = float(input("Digite o valor em polegadas: "))

print("Centímetros:", converter(pol))