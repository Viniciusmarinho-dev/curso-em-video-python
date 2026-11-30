from random import randint
contador_vitoria = 0
print('=-' * 15)
print('VAMOS JOGAR PAR OU IMPAR')
print('=-' * 15)
while True:
    usuario = int(input(('Diga um valor: ')))
    parOUimpar = input('Par ou Impar? [P/I] ').strip().upper()
    computador = randint(0, 10)
    resultado = computador + usuario
    if parOUimpar != 'P' and parOUimpar != 'I':
        parOUimpar = input('Par ou Impar? [P/I] ').strip().upper()
    if resultado % 2 == 0:
        print('-' * 30)
        print(f'Você jogou {usuario} e o computador {computador}. Total de {resultado} DEU PAR')
        print('-' * 30)
        if parOUimpar == 'P':
            print('Você VENCEU!')
            print('Vamos jogar novamente')
            print('=-' * 15)
            contador_vitoria = contador_vitoria + 1
        else:
            break
    else:
        print('-' * 30)
        print(f'Você jogou {usuario} e o computador {computador}. Total de {resultado} DEU IMPAR')
        print('-' * 30)
        if parOUimpar == 'I':
            print('Você VENCEU!')
            print('Vamos jogar novamente')
            print('=-' * 15)
            contador_vitoria = contador_vitoria + 1
        else:
            break
print(f'GAME OVER! Você venceu {contador_vitoria} vez(es).')
