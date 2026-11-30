import math
angulo = float(input('Qual é o angulo? '))
angulo = math.radians(angulo)
print('O seno {:.2f}, o cosseno {:.2f} e a tangente {:.2f}.'.format(
    math.sin(angulo),
    math.cos(angulo),
    math.tan(angulo)))