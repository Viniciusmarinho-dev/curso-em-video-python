n1 = int(input('Digite um número: '))
r = n1
fatorial = 1

if n1 == 1 or n1 == 0:
    fatorial = 1
else:
    while r >= 1:
        fatorial = fatorial * r
        if r == 1:
            print('{}'.format(r), end=' ')
        else:
            print('{} x'.format(r), end=' ')
        r = r - 1
if n1 == 1 or n1 == 0:
    print('fatorial = {}'.format(fatorial))
else:
    print('= {}'.format(fatorial), end=' ')
