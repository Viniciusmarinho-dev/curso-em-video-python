av1 = float(input('Qual é a primeira nota do aluno? '))
av2 = float(input('Qual é a segunda nota do aluno? '))

media = (av1 + av2) / 2

if media < 5.0:
    print('REPROVADO')
elif media >= 5.0 and media <= 6.9:
    print('RECUPERAÇÃO')
else:
    print('APROVADO')