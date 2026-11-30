dinheiro = float(input('Quantos reais deseja converter? R$'))
dolar = dinheiro / 5.08
euro = dinheiro / 5.86
print('US${:.2f}'.format(dolar))
print('€{:.2f}'.format(euro))