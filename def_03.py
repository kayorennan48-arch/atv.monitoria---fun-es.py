# 03° - Crie uma função c_para_f que converta uma temperatura em Celsius para
#       Fahrenheit. A fórmula é: F = (C * 1.8) + 32.

def c_para_f(celsius):
    f = (celsius * 1.8) + 32
    return f

celsius_usuario = float(input('digite a temperatura em Celsius: '))
print(f'{celsius_usuario}°C é igual a {c_para_f(celsius_usuario)}°F')