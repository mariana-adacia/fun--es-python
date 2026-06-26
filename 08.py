def dia_semana(numero):
    if numero == 1:
        print("DOM")
    elif numero == 2:
        print("SEG")
    elif numero == 3:
        print("TER")
    elif numero == 4:
        print("QUA")
    elif numero == 5:
        print("QUI")
    elif numero == 6:
        print("SEX")
    elif numero == 7:
        print("SAB")
    else:
        print("Número inválido!")


# Programa principal
num = int(input("Digite um número: "))
dia_semana(num)