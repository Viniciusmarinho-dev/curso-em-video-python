from random import choice
computador = choice(['pedra', 'papel', 'tesoura'])
usuario = input('escolha entre: pedra, papel ou tesoura: ').lower()

print('-='* 15)
print('computador: {}'.format(computador))
print('usuario: {}'.format(usuario))
print('-=' * 15)

print('='*4, 'JOKENPO', '='*4)
if usuario == 'pedra' and computador == 'tesoura':
    print('JOGADOR VENCEU! PARABÉNS')
elif usuario == 'papel' and computador == 'pedra':
    print('JOGADOR VENCEU! PARABÉNS')
elif usuario == 'tesoura' and computador == 'papel':
    print('JOGADOR VENCEU! PARABÉNS')
elif computador == 'pedra' and usuario == 'tesoura':
    print('COMPUTADOR VENCEU!')
elif computador == 'papel' and usuario == 'pedra':
    print('COMPUTADOR VENCEU!')
elif computador == 'tesoura' and usuario == 'papel':
    print('COMPUTADOR VENCEU!')
elif computador == 'pedra' and usuario == 'pedra':
    print('EMPATE!')
elif computador == 'tesoura' and usuario == 'tesoura':
    print('EMPATE!')
elif computador == 'papel' and usuario == 'papel':
    print('EMPATE!')
else:
    print('JOGADA INVALIDA!')
print('='*4, 'JOKENPO', '='*4)