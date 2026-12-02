# Executar por 3 vezes
for i in range(3):
    print('\nMédia de Produção por Funcionários')
    print(40*"=")

    try:
        total_produtos = float(input('Vendidos: '))    
        vendedores = int(input('Qtd de Vendedores: '))
        media = total_produtos / vendedores
        print(f'Média: {media}')

    except Exception as e:
        print(f'Erro inesperado!!! {e}')