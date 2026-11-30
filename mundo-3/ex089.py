escola = []
aluno = []
while True:
        escola.append(str(input('Nome do aluno: ')))
        escola.append(float(input('Nota da AV1: ')))
        escola.append(float(input('Nota da AV2: ')))
        aluno.append(escola[:])
        escola.clear()
        saida = input('Deseja continuar? [S/N] ')
        while saida not in 'SsNn':
            saida = input('Deseja continuar? [S/N] ')
        if saida in 'Nn':
            break


for pessoa in aluno:
    pessoa.append((pessoa[1] + pessoa[2]) / 2)

print('-=' * 30)
print('No.       NOME       MÉDIA')
print('-' * 30)
for n, p in enumerate(aluno):
    print(f'{n:<5} {p[0]:^15} {p[3]:>5.1f}')
print('-' * 30)

while True:
    aluno_notas = int(input('Mostrar nota de qual aluno? (999 interrompe): '))
    if aluno_notas == 999:
        break
    else:
        for n, p in enumerate(aluno):
            if n == aluno_notas:
                print(f'Notas de {p[0]} são [{p[1]}, {p[2]}]')
                print('-' * 30)
