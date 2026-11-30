dias_alugados = int(input('Quantos dias alugados? '))
km_rodados = float(input('Quantos km rodados? '))
aluguel = (dias_alugados * 60) + (km_rodados * 0.15)
print('O total a pagar é R${:.2f}'.format(aluguel))