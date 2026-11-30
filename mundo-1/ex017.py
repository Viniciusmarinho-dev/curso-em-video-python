import math
cateto_oposto = float(input('Digite o cateto oposto: '))
cateto_adjacente = float(input('Digite o cateto adjacente: '))
hipotenusa = math.sqrt(pow(cateto_oposto, 2) + pow(cateto_adjacente, 2))
print('O cumprimento da hipotenusa é {:.2f}!'
      '\nO cateto oposto: {},'
      '\nE o cateto adjacente: {}'.format(hipotenusa,
                                          cateto_oposto,
                                          cateto_adjacente))