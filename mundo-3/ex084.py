galera = []
dado = []
pessoa_pesada = []
pessoa_leve = []
TotalPessoas = 0
while True:
    dado.append(str(input('Nome: ')))
    dado.append(float(input('Peso: ')))
    galera.append(dado[:])
    TotalPessoas += 1
    dado.clear()
    saida = input('Deseja continuar? [S/N] ')
    while saida not in 'SsNn':
        saida = input('Deseja continuar? [S/N] ')
    if saida in 'Nn':
        break
maior_peso = menor_peso = galera[0][1]
pessoa_leve.append(galera[0][0])

for p in galera:
    if p[1] > maior_peso:
        maior_peso = p[1]
        pessoa_pesada.clear()
        pessoa_pesada.append(p[0])
    elif p[1] < menor_peso:
        menor_peso = p[1]
        pessoa_leve.clear()
        pessoa_leve.append(p[0])
    elif p[1] == maior_peso:
        pessoa_pesada.append(p[0])
    elif p[1] == menor_peso:
        pessoa_leve.append(p[0])

print('-=' * 30)
print(f'Foram cadastradas {TotalPessoas} pessoas.')
print(f'O maior peso foi de {maior_peso}Kg. Peso de {pessoa_pesada}')
print(f'O menor peso foi de {menor_peso}Kg. Peso de {pessoa_leve}')

