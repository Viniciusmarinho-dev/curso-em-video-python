valores = []
valor_par = []
valor_impar = []
saida = ''

while True:
    valores.append(int(input('Digite um valor: ')))
    saida = input('Deseja continuar? [S/N] ').upper().strip()[0]
    while saida not in 'SN':
        saida = input('Deseja continuar? [S/N] ').upper().strip()[0]
    if saida == 'N':
        break

for v in valores:
    if v % 2 == 0:
        valor_par.append(v)
    else:
        valor_impar.append(v)

print('-=' * 30)
print(f'A lista completa é {valores}')
print(f'A lista de pares é {valor_par}')
print(f'A lista de impares é {valor_impar}')