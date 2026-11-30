escola = []
aluno = []
nota = []

while True:
    escola.append(str(input('Nome: '))) # escola é uma lista que guarda nome
    nota.append(float(input('Nota 1: '))) # nota é uma lista que guarda as DUAS notas.
    nota.append(float(input('Nota 2: ')))
    escola.append(nota[:]) # aqui escola vira uma lista composta com o nome e a sublista guardando as notas
    aluno.append(escola[:]) # aqui é uma lista composta, guardando a sublista escola(nome) e a sublista(nota)
    nota.clear() # limpa a lista nota
    escola.clear() # limpa a lista escola
    saida = input('Deseja continuar? [S/N] ')
    while saida not in 'SsNn':
        saida = input('Deseja continuar? [S/N] ')
    if saida in 'Nn':
        break

for pessoa in aluno: # pessoa vai passar por cada lista da lista composta aluno
    pessoa.append((pessoa[1][0] + pessoa[1][1]) / 2) # aqui adiciona a média no final de cada sublista com nome
                                                    # e com a sublista com as notas
print('-=' * 30)
print('No.       NOME       MÉDIA')
print('-' * 30)
for n, p in enumerate(aluno):
    print(f' {n:<5} {p[0]:^15} {p[2]:>5.1f}') # n mostra em qual lista ta mexendo, começando por 0
print('-' * 30)                           #p[0] é o nome e p[2] é a média, as notas estao no p[1]
                                            #podendo ser p[1][0] nota1 e p[1][1] nota 2
while True:
    aluno_notas = int(input('Mostrar notas de qual aluno?(999 interrompe) '))
    if aluno_notas == 999:
        break
    else:
        print(f'Notas de {aluno[aluno_notas][0]} são {aluno[aluno_notas][1]}') #aqui aluno é a lista composta
                                                        #[aluno_notas] é o número da sublista que o usuario digitou
                                                        # e [0] é o nome e [1] é a sublista que ta com as notas