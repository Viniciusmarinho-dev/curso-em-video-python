resp = ''
Total_n = contador = 0

while resp != 'N':
    n = int(input('Digite um número: '))
    contador = contador + 1
    Total_n = Total_n + n
    if contador == 1:
        menor = n
        maior = n
    else:
        if n > maior:
            maior = n
        elif n < menor:
            menor = n
    resp = str(input('Quer continuar? [S/N] ')).upper().strip()

media = Total_n / contador

print('A média de TODOS os números digitados foi {}'.format(media))
print('O maior número digitado {} e o menor número digitado {}'.format(maior, menor))