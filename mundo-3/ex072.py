extenso = ('zero', 'um', 'dois', 'três', 'quatro',
           'cinco', 'seis', 'sete', 'oito', 'nove',
           'dez', 'onze', 'doze', 'treze', 'quatorze',
           'quinze', 'dezesseis', 'dezessete', 'dezoito',
           'dezenove', 'vinte')

while True:
    usuario_numero = int(input('Digite um número entre 0 e 20: '))
    if usuario_numero < 0 or usuario_numero > 20:
        usuario_numero = int(input('Tente novamente. Digite um número entre 0 e 20: '))
    print(f'você digitou o número {usuario_numero}({extenso[usuario_numero]})')
    saida = input('Deseja continuar? [S/N] ').upper().strip()[0]
    while saida not in 'SN':
        saida = input('Tente novamente! Deseja continuar ? [S/N] ').upper().strip()[0]
    if saida == 'N':
        break
