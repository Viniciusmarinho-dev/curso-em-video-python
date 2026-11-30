tupla = ()
for cont in range(1, 5):
    num = int(input('Digite um valor: '))
    tupla = tupla + (num,)

print(f'Apareceram {tupla.count(9)} vez(es) o número 9')

if 3 in tupla:
    print(f'A posição do numero 3 é a {tupla.index(3) + 1} posição')
else:
    print('O valor 3 não foi digitado em nenhuma posição')

print('Os valores pares digitados foram: ', end='')
for c in tupla:
    if c % 2 == 0:
        print(c, end=' ')

#Eu posso fazer assim em uma tupla para ler 4 números: num = (int(input('Digite um número: '))),
# (int(input('Digite um número: '))), (int(input('Digite um número: '))), (int(input('Digite um número: '))).