valor_casa = float(input('Digite o valor da casa: '))
salario = float(input('Digite o salario do comprador: '))
pagamento_anos = int(input('Digite em quantos anos vai ser pago: '))

pagamento_mensal = valor_casa / (pagamento_anos * 12)
print('{:.2f}'.format(pagamento_mensal))

if pagamento_mensal > salario * (30 / 100):
    print('EMPRESTIMO NEGADO')
    print('Não é possivel comprar o imovel.')
elif pagamento_mensal < salario * (30 / 100):
    print('EMPRESTIMO APROVADO')
    print('É possivel comprar o imovel.')
    print('Em {} anos, e com o pagamento mensal no valor de R${:.2f}.'.format(pagamento_anos, pagamento_mensal))
else:
    print('EMPRESTIMO APROVADO')