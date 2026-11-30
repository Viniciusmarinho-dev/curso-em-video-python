viagem = float(input('Digite a distancia da viagem[KM]: '))
if viagem <= 200:
    passagem = viagem * 0.50
    print('O valor da passagem: R${:.2f}'.format(passagem))
else:
    passagem = viagem * 0.45
    print('O valor da passagem: R${:.2f}'.format(passagem))