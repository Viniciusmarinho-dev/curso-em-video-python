total_gasto = prod_1000 = contador = menor_preco = 0
produto_barato = ''
print('-' * 30)
print(' ' * 7, 'LOJA VN SAGAZ')
print('-' * 30)
while True:
    nome_produto = input('Digite o nome do produto: ')
    preco = float(input('Digite o preço do produto:R$'))
    contador = contador + 1
    if contador == 1 or preco < menor_preco:
        produto_barato = nome_produto
        menor_preco = preco

    if preco > 1000:
        prod_1000 = prod_1000 + 1

    total_gasto = total_gasto + preco

    saida = input('Deseja continuar? [S/N] ').upper().strip()[0]
    while saida != 'S' and saida != 'N':
        saida = input('Deseja sair do programa? [S/N] ').upper().strip()[0]
    if saida == 'N':
        break

print('=' * 5, 'COMPRAS DO MES', '=' * 5)
print(f'O total de gasto nesse mês no mercado foi de R${total_gasto:.2f}')
print(f'foram {prod_1000} produtos que custam mais de R$1000.00')
print(f'O produto mais barato custou R${menor_preco:.2f} e foi  {produto_barato}')
