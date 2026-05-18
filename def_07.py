# 07° -   Crie uma função que receba uma string. Se a string tiver 8 ou mais caracteres,
#         retorne "Senha Segura". Caso contrário, retorne "Senha Curta".

def verificar_senha(senha):
    if len(senha) >= 8:
        return 'senha segura'
    
    else:
        return 'senha curta'
    
senha = input('digite uma senha: ')

resultado = verificar_senha(senha)
print(resultado)    
