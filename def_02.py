# 02° - Escreva uma função que receba um número inteiro e retorne o seu dobro. No
#     programa principal, peça o número ao usuário e exiba o resultado retornado pela função.


def dobro(numero):
    return numero * 2

numero_usuario = int(input('digite um número: '))
print(f'o dobro de {numero_usuario} é {dobro(numero_usuario)}')