preco_normal = float(input('Digite o preço do produto: R$ '))
pagamento = input('Digite a forma de pagamento:[dinheiro, cheque, cartao] ').lower()

if pagamento == 'dinheiro' or pagamento == 'cheque':
    preco_normal = preco_normal - (preco_normal * (10 / 100))
    print('Com 10% de desconto, o produto fica no valor R${:.2f}'.format(preco_normal))
elif pagamento == 'cartao':
    parcela = int(input('Digite o valor da parcela: '))
    if parcela == 1:
        preco_normal = preco_normal - (preco_normal * (5 / 100))
        print('Com 5% de desconto, o produto fica no valor R${:.2f}'.format(preco_normal))
    elif parcela == 2:
        valor_parcela = preco_normal / parcela
        print('O produto sai no valor de R${:.2f}, e a parcela fica R${:.2f}'.format(preco_normal, valor_parcela))
    else:
        preco_normal = preco_normal + (preco_normal * (20 / 100))
        valor_parcela = preco_normal / parcela
        print('Em {} parcelas no cartão recebe 20% de juros, saindo o produto no valor R${:.2f}'.format(parcela, preco_normal))
        print('Cada parcela ficará no valor de R${:.2f}'.format(valor_parcela))
