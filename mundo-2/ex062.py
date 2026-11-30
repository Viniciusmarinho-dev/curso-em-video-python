primeiro_termo = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razão: '))
c = 0

while c < 10:
    print('{}'.format(primeiro_termo + (razao * c)), end=' ')
    c = c + 1

print()
usuario = int(input('Digite quantos termos a mais você quer: '))
totalC = c + usuario
while usuario != 0:
    while c < totalC:
        print('{}'.format(primeiro_termo + (razao * c)), end=' ')
        c = c + 1
    print()
    usuario = int(input('Digite quantos termos a mais voce quer: '))
    totalC = c + usuario