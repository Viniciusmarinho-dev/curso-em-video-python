def cadastrar():
    nome = input('Nome: ')
    while True:
        try:
            idade = int(input('Idade: '))
        except ValueError:
            print('ERRO! Digite um número inteiro válido.')
        else:
            break
    arquivo = open('cadastro.txt', 'a')
    arquivo.write(f'{nome},{idade}\n')
    arquivo.close()
    return nome