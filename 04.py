def pesoIdeal(sexo, altura):
    if sexo == 1:
        return (62.1 * altura) - 44.7
    if sexo == 2:
        return (72.7 * altura) - 58

altura = float(input("Digite a altura: "))
sexo = int(input("Digite o sexo (1-Feminino / 2-Masculino): "))

peso = pesoIdeal(sexo, altura)

print(f"Peso ideal: {peso:.2f} kg")
