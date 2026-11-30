numero = int(input('Digite um número: '))
contador = 0
for c in range(1, numero + 1):
    if numero % c == 0:
        contador = contador + 1

if contador == 2:
    print('O número {}, é primo'.format(numero))
else:
    print('O número {}, não é primo'.format(numero))
