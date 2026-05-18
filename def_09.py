# 09° --- Crie um programa que tenha duas funções separadas:
#    1. aplicar_desconto(valor, taxa): Retorna o valor com o desconto aplicado.
#    2. exibir_etiqueta(nome, preco_original, preco_final): Exibe uma mensagem formatada com os detalhes.
#   O programa deve solicitar o nome do produto e o preço ao usuário, calcular 10% de desconto e exibir o resultado final.


def aplicar_desconto(valor,  taxa):
    desconto = valor * (taxa / 100)
    valor_com_desconto = valor - desconto
    return valor_com_desconto

def exibir_etiqueta(nome, preco_original, preco_final):
    print(f'produto: {nome}')
    print(f'preço: R${preco_original:.2f}')
    print(f'preço com desconto: R${preco_final:.2f}')

nome = input('digite o nome do produto:')

preco_original = float(input('digite o preço do produto: R$'))

preco_final = aplicar_desconto(preco_original, 10)

exibir_etiqueta(nome, preco_original, preco_final)

    
    