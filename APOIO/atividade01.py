print("""
========================
    CAIXA ELETRÔNICO
========================
""")

try:
    saldo = 1000
    saque = float(input('Informe o valor do saque: '))

except ValueError:
    print(f'Erro: Informe apenas números')

except KeyboardInterrupt:
    print(f'Operação Cancelada pelo usuário')

else:
    if saque > saldo:
        print('\nSaldo Insuficiente')

    elif saque < 10:
        print('\nO valor precisa ser a partir de R$ 10,00')

    else:
        # saldo = saldo - saque
        saldo -= saque
        print('Saque realizado')
        print(f'Saldo restante: {saldo}')

finally:
    print('Operação encerrada')
