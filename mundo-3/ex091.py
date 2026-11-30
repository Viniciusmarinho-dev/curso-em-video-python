from random import randint
from time import sleep
from operator import itemgetter

jogadores = {}

print('Valores sorteados: ')
for c in range(1, 5):
    jogadores[f'jogador{c}'] = randint(1, 6)

for k, v in jogadores.items():
    print(f'O {k} tirou {v}')
    sleep(1)

print('Ranking dos jogadores:')
ranking = []
ranking = sorted(jogadores.items(), key=itemgetter(1), reverse=True)
for i, v in enumerate(ranking):
    print(f'{i + 1} lugar: {v[0]} com {v[1]}')
    sleep(1)