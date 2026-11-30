from ex115 import funcoes
from time import sleep
while True:
    print('-' * 30)
    print('MENU PRINCIPAL'.center(30))
    print('-' * 30)
    print('''1- Ver pessoas cadastradas
2- Cadastrar nova pessoa
3- Sair do sistema''')
    print('-' * 30)
    try:
        opcao = int(input('Sua opção: '))
        if opcao == 1:
            try:
                arquivo = open('cadastro.txt', 'r')
            except FileNotFoundError:
                print('Arquivo não encontrado!,Favor cadastrar alguma pessoa')
            else:
                cadastro = arquivo.readlines()
                print('-' * 30)
                print('PESSOAS CADASTRADAS'.center(30))
                print('-' * 30)
                for c in cadastro:
                    dado = c.strip().split(',')
                    print(f'{dado[0]:<20} {dado[1]:>3} anos')
                arquivo.close()
                sleep(0.5)
        elif opcao == 2:
            sleep(0.5)
            print('-' * 30)
            print('NOVO CADASTRO'.center(30))
            print('-' * 30)
            nome = funcoes.cadastrar()
            print(f'{nome} Cadastrado com sucesso!')
            sleep(0.5)
        elif opcao == 3:
            print('-' * 30)
            print('Saindo do sistema... Até logo!'.center(30))
            print('-' * 30)
            sleep(0.5)
            break
        else:
            print('ERRO! Digite uma opção válida!')

    except ValueError:
        print('ERRO! Digite uma opção válida!')
