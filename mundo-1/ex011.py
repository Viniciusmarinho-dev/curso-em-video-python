preço = float(input('Qual é o preço desse produto? R$'))
desconto = preço - preço * 5 / 100
print('O novo valor desse produto com 5% de desconto: R${:.2f}'.format(desconto))