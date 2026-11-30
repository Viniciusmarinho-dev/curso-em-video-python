cedula50 = cedula20 = cedula10 = cedula1 = resto = 0
print('=' * 20)
print(' ' * 4, 'BANCO VN')
print('=' * 20)
while True:
    saque = int(input('Qual o valor do saque? R$'))
    if saque > 0:
        cedula50 = saque // 50
        resto = saque % 50
        cedula20 = resto // 20
        resto = resto % 20
        cedula10 = resto // 10
        resto = resto % 10
        cedula1 = resto // 1
        break
    else:
        print('ERRO! Valor invalido')

if cedula50 > 0:
    print(f'Total de {cedula50} de R$50')
if cedula20 > 0:
    print(f'Total de {cedula20} de R$20')
if cedula10 > 0:
    print(f'Total de {cedula10} de R$10')
if cedula1 > 0:
    print(f'Total de {cedula1} de R$1')
print('=' * 20)

