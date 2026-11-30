n = 0
somador = 0
contador = 0

while n != 999:
    n = int(input('Digite um número:[Digite 999 para parar] '))
    if n != 999:
        somador = somador + n
        contador = contador + 1

print('Quantidade de números digitados: {}'.format(contador))
print('Soma total entre todos os números digitados, com exceçao do flag: {} '.format(somador))