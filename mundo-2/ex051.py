primeiro_termo = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razão: '))

print(primeiro_termo, end= ' ')

for c in range(1, 10):
    print(primeiro_termo +(c * razao), end= ' ')
