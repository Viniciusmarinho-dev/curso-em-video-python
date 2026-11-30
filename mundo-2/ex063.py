n = int(input('Digite quantos termos você quer mostrar: '))
c = 2
termo_anterior = 0
termo_atual = 1

print('{}, {}'.format(termo_anterior, termo_atual), end='')
while c < n:
    fibonacci = termo_anterior + termo_atual
    print(',{} '.format(fibonacci), end='')
    termo_anterior = termo_atual
    termo_atual = fibonacci
    c = c + 1