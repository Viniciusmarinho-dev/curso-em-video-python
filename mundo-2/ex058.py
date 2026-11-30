from random import randint
computador = randint(0, 10)
print(''''Sou seu computador...
Pensei em um número de 0 a 10
TENTE ADIVINHAR!!!''')
usuario = int(input('Digite um número de 0 a 10: '))
palpite = 1
while usuario != computador:
    if usuario < computador:
        print('MAIS...')
    elif usuario > computador:
        print('MENOS...')
    usuario = int(input('Digite um número de 0 a 10: '))
    palpite = palpite + 1
print('Foram necessarios {} palpites para acertar'.format(palpite))
