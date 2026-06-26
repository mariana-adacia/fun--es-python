def maior(a, b):
    if a > b:
        return a
    else:
        return b


# Programa principal
a = int(input("Digite o primeiro valor: "))
b = int(input("Digite o segundo valor: "))

print("Maior valor:", maior(a, b))