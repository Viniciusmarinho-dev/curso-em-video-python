l1 = float(input('Digite o primeiro lado: '))
l2 = float(input('Digite o segundo lado: '))
l3 = float(input('Digite o terceiro lado: '))

if l1  + l2 > l3 and l1 + l3 > l2 and  l3 + l2 > l1:
    if l1 == l2 and l2 == l3:
        print('EQUILATERO')
    elif l1 == l2 or l2 == l3 or l3 == l1:
        print('ISÓSCELES')
    elif l1 != l2 and l2 != l3 and l3 != l1:
        print('ESCALENO')
else:
    print('NÃO É UM TRIANGULO')