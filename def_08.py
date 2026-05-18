# 08° --- Crie uma função que receba uma lista de três notas, calcule a média aritmética e
#         retorne se o aluno foi aprovado (média >= 7) ou não.

def calcular_media(notas):
    media = notas[0] + notas[1] + notas[2] / 3
    if media >= 7:
        return 'Aluno aprovado'
    
    else:
        return 'Aluno reprovado'
    
nota1 = float(input('Nota 1: '))    
nota2 = float(input('Nota 2: '))    
nota3 = float(input('Nota 3: '))    
notas = [nota1, nota2, nota3]
print(calcular_media(notas))
