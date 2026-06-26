def divisivel(x, y):
    if x % y == 0:
        return 1
    else:
        return 0


# Programa principal
x = int(input("Digite o primeiro número: "))
y = int(input("Digite o segundo número: "))

print(divisivel(x, y))