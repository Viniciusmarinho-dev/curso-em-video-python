numeros = []
num_par = []
num_impar = []
saida = ''
while True:
    numero = int(input('Digite um número: '))
    numeros.append(numero)
    if numero % 2 == 0:
        num_par.append(numero)
    else:
        num_impar.append(numero)
    saida = input('Deseja sair? [S/N] ').upper().strip()[0]
    while saida not in 'SN':
        saida = input('Deseja sair? [S/N] ').strip().upper()[0]
    if saida == 'S':
        break
print('-=' * 30)
print(f'LISTA COMPLETA: {numeros}')
print(f'LISTA DE PARES: {num_par}')
print(f'LISTA DE IMPARES: {num_impar}')