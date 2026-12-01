# print('\nMédia de produção por funcionário')
# print(40*'=')

# while True:
#     try:
#         total_producao = float(input(f'\nQuantidade total produzida: '))
#         vendedores = int(input('Funcionários: '))
#         media = total_producao / vendedores
#         print(f'\nMédia de produção por funcionário: {media:.2f}')

#     except ValueError:
#         print(f'\nErro: Por favor, informe valores numéricos válidos.')

#     except ZeroDivisionError:
#         print(f'\nErro: O número de vendedores deve ser maior que zero.')

#     continua = input("\nDeseja continuar [S/N] ? ").upper()[0]
#     if continua == "N":
#         print(f'\nPrograma encerrado.')
#         break
#
########################################################################
#
# print('\nMédia de produção por funcionário')
# print(40*'=')

# while True:
#     try:
#         total_producao = float(input(f'\nQuantidade total produzida: '))
#         vendedores = int(input('Funcionários: '))
#         media = total_producao / vendedores
#         print(f'\nMédia de produção por funcionário: {media:.2f}')

#     except (ValueError, ZeroDivisionError):
#         print(f'\nErro: Não informe letras e nem zero para nº de funcionários.')

#     continua = input("\nDeseja continuar [S/N] ? ").upper()[0]
#     if continua == "N":
#         print(f'\nPrograma encerrado.')
#         break
#
########################################################################
#
print('\nMédia de produção por funcionário')
print(40*'=')

while True:
    try:
        total_producao = float(input(f'\nQuantidade total produzida: '))
        vendedores = int(input('Funcionários: '))
        media = total_producao / vendedores
        print(f'\nMédia de produção por funcionário: {media:.2f}')

    except (ValueError, ZeroDivisionError):
        print(f'\nErro: Não informe letras e nem zero para nº de funcionários.')

    except KeyboardInterrupt:
        print(f'\nPrograma interrompido pelo usuário.')

    continua = input("\nDeseja continuar [S/N] ? ").upper()[0]
    if continua == "N":
        print(f'\nPrograma encerrado.')
        break