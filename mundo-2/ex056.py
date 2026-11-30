somador = 0
maior = 0
contador_F = 0
contador_M = 0
media = 0
homem_velho = ''
for c in range(1, 5):
    nome = (str(input('Digite o nome: '))).strip()
    idade = int(input('Digite sua idade: '))
    sexo = str(input('Digite o sexo: [M/F] ')).upper().strip()
    somador = somador + idade
    if sexo == 'M':
        contador_M = contador_M + 1
        if idade > maior:
            homem_velho = nome
            maior = idade
            maioridade_homem = idade
    if sexo == 'F' and  idade < 20:
        contador_F = contador_F + 1

media = somador / 4
print('A media de idade do grupo: {:.1f}'.format(media))
if contador_M > 0:
    print('O nome do homem mais velho: {} e a sua idade é {} anos'.format(homem_velho, maioridade_homem))
print('Quantidade de mulheres com menos de 20 anos: {}'.format(contador_F))
