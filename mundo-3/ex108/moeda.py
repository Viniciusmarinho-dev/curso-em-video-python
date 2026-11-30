def aumentar(preco,porcentagem):
    p = preco + (preco * porcentagem/100)
    return p


def diminuir(preco, porcentagem):
    p = preco - (preco * porcentagem/100)
    return p


def dobro(preco):
    d = preco * 2
    return d

def metade(preco):
    m = preco / 2
    return m


def moeda(preco = 0, moeda='R$'):
    return f'{moeda}{preco:.2f}'.replace('.', ',')