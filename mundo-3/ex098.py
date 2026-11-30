from time import sleep
def contador(inicio, fim, passo):
    if passo == 0:
        passo = 1

    passo = abs(passo)

    print('-=' * 30)
    print(f'Contagem de {inicio} ate {fim} de {passo} em {passo}')

    if inicio < fim:
        for c in range(inicio, fim + 1, passo):
            print(c, end= ' ')
            sleep(0.3)
    else:
        for c in range(inicio, fim - passo, - passo):
            if c < fim:
                break
            print(c, end= ' ')
            sleep(0.3)
    print('FIM!')


contador(1, 10, 1)

contador(10, 0, 2)

print('Agora é sua vez de personalizar a contagem!')
inicio = int(input('Início: '))
fim = int(input('Fim: '))
passo = int(input('Passo: '))
contador(inicio, fim, passo)