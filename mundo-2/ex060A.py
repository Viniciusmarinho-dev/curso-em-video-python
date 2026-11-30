n1 = int(input('Digite um número: '))
fatorial = 1

if n1 == 1 or n1 == 0:
    fatorial = 1
else:
    for c in range(n1, 0, -1):
        if c == 1:
            print('{}'.format(c), end='')
        else:
            print('{} x '.format(c), end='')
        fatorial = fatorial * c
if n1 == 1 or n1 == 0:
    print('Fatorial = {}'.format(fatorial))
else:
    print(' = {}'.format(fatorial))