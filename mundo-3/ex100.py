from random import randint
from time import sleep
def sorteio():
    numeros = []
    print('Sorteando 5 valores da lista: ', end='')
    for c in range(0, 5):
        numeros.append(randint(0, 10))
        print(numeros[c], end=' ')
        sleep(0.3)
    print()
    return numeros
def somaPar(num):
    soma = 0
    print(f'Somando os valores pares de {num} temos ', end='')
    for valor in num:
        if valor % 2 == 0:
            soma += valor
    print(soma)


#Programa Principal
numeros = sorteio()

somaPar(numeros)
