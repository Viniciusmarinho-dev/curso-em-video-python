Tot18 = homem = mulher20 = 0
while True:
    print('-' * 30)
    print('CADASTRE UMA PESSOA')
    print('-' * 30)
    idade = int(input('Digite sua idade: '))
    if idade > 18:
        Tot18 = Tot18 + 1
    sexo = input('Digite seu sexo: [M/F] ').upper().strip()[0]
    print('-' * 30)
    while sexo not in 'MF':
        sexo = input('Digite seu sexo: [M/F] ').upper().strip()[0]
    if sexo == 'M':
        homem = homem + 1
    if sexo == 'F' and idade < 20:
        mulher20 = mulher20 + 1
    saida = input('Quer continuar? [S/N] ').upper().strip()[0]
    while saida not in 'SN':
        saida = input('Quer continuar? [S/N] ').upper().strip()[0]
    if saida == 'N':
        break
print('=' * 4, ' FIM DO PROGRAMA ', '=' * 4)
print(f'Total de pessoas com mais de 18 anos: {Tot18}')
print(f'Ao todo temos {homem} homem(s) cadastrados')
print(f'E temos {mulher20} mulher(es) com menos de 20 anos')