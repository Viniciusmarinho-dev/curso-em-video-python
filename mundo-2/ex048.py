soma = 0

for c in range(1, 501):
    if c % 2 == 1 and c % 3 == 0:
        soma = soma + c
print('A soma de todos os números multiplos de 3 e impares é {}'.format(soma))
