from time import sleep
n1 = int(input('Digite um número: '))
n2 = int(input('Digite segundo número: '))
r = 0
while r != 5:
    print('''[1] Somar
[2] Multiplicar
[3] Maior
[4] Novos números
[5] Sair do programa''')
    r = int(input('Digite a opção: '))
    if r == 1:
        print('A soma de {} e {} = {}'.format(n1, n2, n1 + n2))
        print('=-'*10)
    elif r == 2:
        print('O resultado da multiplicação entre {} e {} = {}'.format(n1, n2, n1 * n2))
        print('=-'*10)
    elif r == 3:
        if n1 > n2:
            print('O maior número é o {}'.format(n1))
            print('=-'*10)
        else:
            print('O maior número é o {}'.format(n2))
            print('=-'*10)
    elif r == 4:
        n1 = int(input('Digite outro número: '))
        n2 = int(input('Digite outro número: '))
        print('=-'*10)
    elif r == 5:
        print('SAINDO')
    else:
        print('OPÇÃO INVALIDA, DIGITE OUTRO NÚMERO')
    sleep(3)
print('Programa FINALIZADO!')
