jogador = {}
jogadores = []

while True:
    print('-' * 30)
    jogador['nome'] = str(input('Nome do jogador: '))
    partidas = int(input(f'Quantas partidas {jogador['nome']} jogou? '))
    gols = []
    for c in range(0, partidas):
        gols.append(int(input(f'Quantos gols na partida {c + 1}? ')))
    jogador['gols'] = gols
    jogador['total'] = sum(gols)
    jogadores.append(jogador.copy())
    saida = input('Quer continuar? [S/N] ').upper().strip()[0]
    while saida not in 'SN':
        saida = input('Quer continuar? [S/N] ').upper().strip()[0]
    if saida == 'N':
        break
print('-=' * 30)
print(f'{"cod":<4}  {"nome":<15}   {"gols":<15}   {"total":>5}')
print('-' * 50)
for i, jogador in enumerate(jogadores):
    print(f'{i:<4} {jogador["nome"]:<15}  {str(jogador["gols"]):<15}   {jogador["total"]:>5}')

while True:
    print('-' * 30)
    jogador_dados = int(input('Mostrar dados de qual jogador?(999 para parar) '))
    if jogador_dados == 999:
        break
    elif jogador_dados >= len(jogadores):
        print(f'ERRO! Não existe jogador com código {jogador_dados}! Tente novamente.')
    else:
        print(f'-- LEVANTAMENTO DO JOGADOR {jogadores[jogador_dados]["nome"]}')
        for i, g in enumerate(jogadores[jogador_dados]["gols"]):
            print(f'No jogo {i+1} fez {g} gols.') #I vai ser o indice da sublista gols
print('<< VOLTE SEMPRE >> ')
