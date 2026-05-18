# 04° - Crie uma função que receba um número e retorne True se for par e False se for
#       ímpar. Utilize o operador de resto %.

def par_ou_impar(numero):
    if numero % 2 == 0:
        return True
    
    else:
        return False
    
print(par_ou_impar(4))  # True
print(par_ou_impar(7))  # False