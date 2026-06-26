def soma_intervalo(n1, n2):
    soma = 0

    for i in range(n1, n2 + 1):
        soma += i

    return soma


# Programa principal
n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))

print("Soma =", soma_intervalo(n1, n2))