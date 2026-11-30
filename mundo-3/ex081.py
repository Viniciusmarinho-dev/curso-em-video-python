valores = []
saida = ''
while True:
    valores.append(int(input('Digite um valor: ')))
    saida = input('Você quer continuar? [S/N] ').upper().strip()[0]
    while saida != 'N' and saida != 'S':
        saida = input('Você quer continuar? [S/N] ').upper().strip()[0]
    if saida == 'N':
        break

print(f'Total de valores digitados: {len(valores)}')
valores.sort(reverse=True)
print(f'A lista ordenada de forma decrescente: {valores}')
if 5 in valores:
    print(f'O valor 5 faz parte da lista e está na posição {valores.index(5) + 1}') #AQUI MOSTRA A POSIÇÃO JA ALTERADA DO SORT
else:
    print('O valor 5 não foi encontrado na lista')