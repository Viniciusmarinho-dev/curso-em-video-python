numero = int(input('Digite um número inteiro: '))
usuario = int(input('Escolha 1 para binário, 2 para octal ou 3 para hexadecimal: '))

if usuario == 1:
    print(bin(numero)[2:])
elif usuario == 2:
    print(oct(numero)[2:])
elif usuario == 3:
    print(hex(numero)[2:])
else:
    print('ERRO')
