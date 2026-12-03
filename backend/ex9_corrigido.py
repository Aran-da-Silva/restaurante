print('Olá, seja bem-vindo ao caixa.')
nome = input(f'Qual o seu nome?')
n = int(input('Quantos produtos você deseja passar?'))


preco_total = 0


for i in range(n):
    preco = float(input(f'\nQual o preço do produto {i+1}?'))
    qtd = int(input('Qual a quantidade do produto {i+1}'))

    preco_total += preco * qtd

desc = 0

if preco_total >= 200:
    desc = 0.1


elif preco_total >= 100:
    desc = 0.05


valor_final = preco_total - (preco_total * desc)

print('---------------------------------------')
print(f'cliente: {nome}')
print(f'Preço total: {preco_total}')
print(f'Valor do desconto: {desc}')
print(f'valor final: {valor_final}')
print('---------------------------------------')