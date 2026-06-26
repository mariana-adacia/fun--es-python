def fahrenheit_para_celsius(f):
    c = (f - 32) * 5/9
    return c

temperatura_f = float(input("Digite a temperatura em Fahrenheit: "))
temperatura_c = fahrenheit_para_celsius(temperatura_f)

print(f"Temperatura em Celsius: {temperatura_c}")

