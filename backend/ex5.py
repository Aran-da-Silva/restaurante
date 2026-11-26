
for i in range(3):
    entrada = input('numero: ')

    if entrada.isdigit():
        num1 = entrada
        break
    print('\nTente novamente!')


print(f'\n\nNúmero: {num1}')
