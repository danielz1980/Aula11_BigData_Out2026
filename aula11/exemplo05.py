print('\nMédia de produção por funcionário')
print(40*'=')

try:
    total_producao = float(input(f'\nQuantidade total produzida: '))
    vendedores = int(input('Funcionários: '))
    media = total_producao / vendedores

except Exception as e:
    print(f'\nErro inesperado: {e}')

else:
    print(40*'=')
    print(f'\nMédia de produção por funcionário: {media:.2f}')

finally:  # bloco executado sempre, independente de erro ou não
    print(f'\nOperação finalizada com sucesso !')

print('\nPrograma encerrado.')