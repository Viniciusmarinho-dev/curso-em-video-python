contador = 0
cont_maioridade = 0
maioridade = 2026 - 21
for c in range(1,8):
    ano_nascimento = int(input('Qual é o ano de nascimento da {} pessoa? '.format(c)))
    if ano_nascimento > maioridade:
        contador = contador + 1
    else:
        cont_maioridade = cont_maioridade + 1
print('São {} pessoas que ainda não atingiram a maioridade!'.format(contador))
print('São {} pessoas maiores de idade.'.format(cont_maioridade))