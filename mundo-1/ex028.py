from random import randint
from time import sleep
computador = randint(0, 5) #Faz o computador escolher um número
numero_usuario = int(input('Digite um número entre 0 e 5: ')) #jogador tenta adivinhar o número
print('PROCESSANDO...')
sleep(2)
if numero_usuario == computador:
    print('PARABÉNS! Você venceu!')
else:
    print('Infelizmente, você perdeu!')
print('O número escolhido pelo computador foi {}'.format(computador))
