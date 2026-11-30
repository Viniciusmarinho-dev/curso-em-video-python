from time import sleep
def interactive(cod):
    while True:
        print('~' * len(' SISTEMA DE AJUDA PyHELP '))
        print(' SISTEMA DE AJUDA PyHELP ')
        print('~' * len(' SISTEMA DE AJUDA PyHELP '))
        ajuda = input(cod)
        if ajuda.upper() == 'FIM':
            sleep(0.2)
            print('~' * len('ATE LOGO'))
            print('ATE LOGO')
            print('~' * len('ATE LOGO'))
            break
        else:
            sleep(0.2)
            print('~' * len(f'Acessando o manual do comando {ajuda}'))
            print(f'Acessando o manual do comando {ajuda}')
            print('~' * len(f'Acessando o manual do comando {ajuda}'))
            help(ajuda)




cod = interactive('Função ou Biblioteca > ')