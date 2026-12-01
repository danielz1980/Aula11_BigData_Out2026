print('\nMédia de produção por funcionário')
print(40*'=')

for i in range(3):
    try:
        total_producao = float(input(f'\nQuantidade total produzida: '))
        vendedores = int(input('Funcionários: '))
        media = total_producao / vendedores
        print(f'\nMédia de produção por funcionário: {media:.2f}')

    except (ValueError, ZeroDivisionError):
        print(f'\nErro: Não informe letras e nem zero para nº de funcionários.')

    except KeyboardInterrupt:
        print(f'\nPrograma interrompido pelo usuário.')

