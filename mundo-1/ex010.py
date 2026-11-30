largura = float(input('Digite a largura em metros: '))
altura = float(input('Digite a altura em metros: '))
area = altura * largura
tinta = area / 2
print('Com a altura de {:.1f} metros e a largura de {:.1f} metros'
      '\nA area da parede é de {:.1f}m²'
      '\nE são necessarios {:.1f} litros de tinta'.format(altura, largura, area, tinta))