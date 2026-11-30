while True:
    tabuada = int(input('Quer ver a tabuada de qual valor? '))
    print('-'* 30)
    if tabuada <= 0:
        break
    else:
        for contador in range(1, 11):
            print(f'{tabuada} x {contador} = {tabuada * contador}')
    print('-' * 30)
print('PROGRAMA TABUADA ENCERRADO. Volte sempre!')