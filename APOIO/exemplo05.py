print('\nMédia de Produção por Funcionários')
print(40*"=")

try:
    total_produtos = float(input('Vendidos: '))    
    vendedores = int(input('Qtd de Vendedores: '))
    media = total_produtos / vendedores

except Exception as e:
    print(f'Erro inesperado!!! {e}')

else:
    print(40*"=")
    print(f'Média: {media}')

finally:
    print(f'Operação finalizada!')

print('\nPrograma encerrado')