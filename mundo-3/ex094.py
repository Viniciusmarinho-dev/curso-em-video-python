pessoas = {}
dados = []
somador = 0
while True:
    pessoas['nome'] = str(input('Nome: '))
    pessoas['sexo'] = str(input('Sexo [M/F]: ')).upper().strip()
    while pessoas['sexo'] not in 'MF':
        pessoas['sexo'] = str(input('ERRO!Por favor, digite somente M ou F.'))
    pessoas['idade'] = int(input('Idade: '))
    somador = pessoas['idade'] + somador
    dados.append(pessoas.copy())
    saida = input('Quer continuar? [S/N] ').upper().strip()[0]
    while saida not in 'SN':
        saida = input('Quer continuar? [S/N] ').upper().strip()[0]
    if saida == 'N':
        break

media = somador/len(dados)

print('-=' * 30)
print(f'- O grupo tem {len(dados)} pessoas.')
print(f'- A média de idade é de {media} anos.')

nome = []
for pessoa in dados:
    if pessoa['sexo'] == 'F':
        nome.append(pessoa['nome'])

print(f'- As mulheres cadastradas foram: {", ".join(nome)}')

print('Lista de pessoas acima da média: ')
for pessoa in dados:
    if pessoa['idade'] > media:
        print(pessoa)
