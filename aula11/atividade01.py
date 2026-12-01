print("""
======================================
          Caixa Eletrônico
======================================
""")

saldo = 1000.00

while True:
    try:
        valor_saque = float(input(f'\nInforme o valor do saque: '))
        
    except ValueError:
        print(f'\nErro: Informe apenas valores numéricos.')

    except KeyboardInterrupt:
        print(f'\nOperação cancelada pelo usuário.')

    else:
        if valor_saque > saldo:
            print(f'\nErro: Saldo insuficiente para saque de {valor_saque:.2f}.')
        elif valor_saque < 10:
            print(f'\nO valor mínimo para saque é de R$ 10,00.')
        else:
            saldo = saldo - valor_saque
            # saldo -= valor_saque
            print(f'\nSaque autorizado de {valor_saque:.2f}')
            print(f'\nSaldo atual: {saldo:.2f}')

    # finally:
    # print(f'\nOperação finalizada com sucesso !')

    continua = input("\nDeseja efetuar outro saque [S/N] ? ").upper()[0]
    if continua == "N":
        print(f'\nPrograma encerrado.')
        break