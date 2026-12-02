# print('\nMédia de Produção por Funcionários')
# print(40*"=")

# try:
#     total_produtos = float(input('Vendidos: '))
#     vendedores = int(input('Qtd de Vendedores: '))

#     media = total_produtos / vendedores
#     print(f'Média: {media}')

# except ValueError:
#     print('\nErro!!! Informe apenas número...')
# -----------------------------------------------


# print('\nMédia de Produção por Funcionários')
# print(40*"=")

# try:
#     total_produtos = float(input('Vendidos: '))    
#     vendedores = int(input('Qtd de Vendedores: '))
#     media = total_produtos / vendedores
#     print(f'Média: {media}')

# except ValueError:
#     print('\nErro!!! Informe apenas número...')

# except ZeroDivisionError:
#     print('\nErro!!! Qtd de Vendedores não pode ser Zero')
# -------------------------------------------------------



# print('\nMédia de Produção por Funcionários')
# print(40*"=")

# try:
#     total_produtos = float(input('Vendidos: '))    
#     vendedores = int(input('Qtd de Vendedores: '))
#     media = total_produtos / vendedores
#     print(f'Média: {media}')

# except (ValueError, ZeroDivisionError):
#     print('Erro: Não digite letras e nem Zero para Vendedores')
# ---------------------------------------------------------------


print('\nMédia de Produção por Funcionários')
print(40*"=")

try:
    total_produtos = float(input('Vendidos: '))    
    vendedores = int(input('Qtd de Vendedores: '))
    media = total_produtos / vendedores
    print(f'Média: {media}')

except (ValueError, ZeroDivisionError):
    print('Erro: Não digite letras e nem Zero para Vendedores')

except KeyboardInterrupt:
    print('\nPrograma encerrado pelo usuário')
