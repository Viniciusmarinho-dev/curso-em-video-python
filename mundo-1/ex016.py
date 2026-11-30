from math import trunc
num = float(input('Digite um número real: '))
num2 = trunc(num)
print('O número digitado foi {}, e sua porção inteira é {}!'.format(num, num2))

print('O número digitado foi {}, e a sua parte inteira é {}'.format(num, trunc(num)))

print('O número digitado foi {}, e a sua parte inteira é {}'.format(num, int(num)))