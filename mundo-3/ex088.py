from random import randint
from time import sleep
sorteio = int(input('Quantos jogos você vai jogar? '))
palpite = []
jogos = []
for c in range(0, sorteio): # vai do 0 ate o número digitado pelo usuario.
    for n in range(0, 6): # quantidade de números dentro de cada jogo digitado pelo usuario.
        numero = randint(1, 60) # aqui é o sorteio aleatorio
        while numero in palpite: # aqui verifica se o numero ja esta dentro do jogo, se estiver repete o sorteio do numero
            numero = randint(1, 60)
        palpite.append(numero) # aqui é a lista de UM jogo, que foi colocado os 6 números aleatorios.
    jogos.append(palpite[:]) # jogos é uma lista composta com CADA jogo com 6 números.
    palpite.clear() # palpite é uma lista simples de UM jogo, dps de sortear 6, precisa limpar para guardar outros 6

print('-' * 20)
print('JOGO DA MEGA SENA')
print('-' * 20)
print('-=' * 3, f'SORTEANDO {sorteio} JOGOS', '-=' * 3)
for n, j in enumerate(jogos):
    sleep(1)
    print(f'Jogo {n + 1}: {j}')

