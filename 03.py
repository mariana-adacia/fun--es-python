

def notas(a, b):
    media = (a + b) / 2

    if media >= 6.0:
        print(media)
        print('Aprovado!')
    else:
        print(media)
        print('Reprovado!')


a = float(input('1° nota: '))
b = float(input('2° nota: '))

notas(a, b)