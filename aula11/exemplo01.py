# EXCEÇÕES

# print(nome)  # NameError: name 'nome' is not defined

# idade = int(input('Informe a idade: '))  # ValueError: invalid literal for int() with base 10: 'abc'
# print(idade)

# salario = input('Informe o salário: ')  # TypeError: unsupported operand type(s) for *: 'str' and 'float'
# vt = 0.06
# desconto_vt = salario * vt
# print(f'\nDesconto do vale transporte: R$ {desconto_vt:.2f}')

# distancia = float(input('Informe a distância (Km): '))  # ZeroDivisionError: float division by zero
# volume = float(input('Volume abastecido (em litros): '))
# consumo = distancia / volume
# print(f'\nConsumo médio: {consumo:.2f} km/l')

lista = ['Limão', 'Laranja', 'Maçã', 'Banana']    # IndexError: list index out of range
print(f'Fruta escolhida: {lista[4]}')
