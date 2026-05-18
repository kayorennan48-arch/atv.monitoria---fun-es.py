# 06° - Escreva uma função que receba peso e altura, calcule o IMC e retorne a
#      classificação (Ex: "Normal", "Sobrepeso", etc) baseada no valor calculado.
#      Dica: Lembre-se que a altura deve ser elevada ao quadrado: imc = peso / (altura ** 2).

def IMC(peso, altura):
    IMC = peso/ (altura ** 2)
    if 18.5 <= IMC < 25:
        return 'normal'
    
    elif 25 <= IMC <30:
        return 'sobrepeso'

peso = float(input('Digite seu peso em kg: '))
altura = float(input('Digite sua altura em metros: '))
print(f'Seu IMC é {IMC(peso, altura)}')