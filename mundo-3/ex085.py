Totnumeros = [[], []]
for c in range(0,7):
    numeros = int(input('Digite um número: '))
    if numeros % 2 == 0:
        Totnumeros[0].append(numeros)
    else:
        Totnumeros[1].append(numeros)
Totnumeros[0].sort()
Totnumeros[1].sort()
print('-=' * 30)
print(f'Os valores pares digitados foram {Totnumeros[0]}')
print(f'Os valores impares digitados foram {Totnumeros[1]}')
