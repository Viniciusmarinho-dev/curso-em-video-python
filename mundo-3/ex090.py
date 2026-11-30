aluno = {}
aluno['nome'] = str(input('Nome: ')).strip() #ler o nome e coloca no dicionario[nome]
aluno['media'] = float(input(f'Média de {aluno["nome"]}: ')) #ler a media e coloca no dicionario[media]
if aluno['media'] >= 7: #verifica se a media ta maior ou igual a 7
    aluno['situaçao'] = 'Aprovado' # se estiver
elif aluno['media'] >= 5:
    aluno['situaçao'] = 'Recuperação'
else:
    aluno['situaçao'] = 'Reprovado' # se nao estiver

for k, v in aluno.items(): #K guarda os elementos [nome, media, situaçao] v guarda os itens dentro
    print(f'{k} é igual a {v}')