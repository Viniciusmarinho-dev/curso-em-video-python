numero = int(input('Escolha um número para ve sua tabuada: '))

for c in range(1, 11):
    print('{} X {:2} = {}'.format(numero, c, numero * c))
