def fatorial(numero, show=False):
    """
    -> Calcula o fatorial de um número.
    :param numero: O número a ser calculado.
    :param show: (opcional) Mostra ou não a conta.
    :return: O valor do fatorial do número n.

    """
    f = 1
    for c in range(numero, 0, -1):
        f *= c
        if show:
            if c == 1:
                print(c, end=' ')
            else:
                print(f'{c} x ', end='')
    if show:
        print('=', end=' ')
    return f

#Programa Principal
print(fatorial(5,show=True))
