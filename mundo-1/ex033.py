n1 = int(input('Digite o primeiro número: '))
n2 = int(input('Digite o segundo número: '))
n3 = int(input('Digite o terceiro número: '))
#Faz a alteração para que o maior fique no n1 e o menor no n3
if n1 < n2:
    troca = n1
    n1 = n2
    n2 = troca
if n1 < n3:
    troca = n1
    n1 = n3
    n3 = troca
if n2 < n3:
    troca = n2
    n2 = n3
    n3 = troca
print('O maior número é {} e o menor número é {}'.format(n1, n3))
