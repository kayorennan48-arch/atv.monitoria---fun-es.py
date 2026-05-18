# 05° - Desenvolva uma função que receba dois valores numéricos e retorne apenas o
#       maior entre eles.

def maior_numero(numero_1, numero_2):
    if numero_1 > numero_2:
        return numero_1
        
    
    elif numero_2 > numero_1:
        return numero_2
        
    
    else:
        return 'Os números são iguais' 

num1 = float(input('Digite o primeiro número: '))
num2 = float(input('Digite o segundo número: '))

resultado = maior_numero(num1, num2) 
print(f'resultado:{resultado}')