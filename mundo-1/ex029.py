velocidade = float(input('Digite a velocidade do carro[Km/h]: '))
if velocidade > 80:
    print('Você foi multado.Você excedeu o limite permitido de 80Km/h!')
    multa_km = (velocidade - 80) * 7
    print('A multa ficou no valor R${:.2f}'.format(multa_km))
else:
    print('Parabéns, você está na velocidade permitida!')