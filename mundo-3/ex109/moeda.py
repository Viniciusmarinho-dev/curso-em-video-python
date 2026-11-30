def aumentar(preco=0,porcentagem=0,formato=False):
    p = preco + (preco * porcentagem/100)
    return p if formato == False else moeda(p)


def diminuir(preco=0, porcentagem=0, formato=False):
    p = preco - (preco * porcentagem/100)
    return p if formato == False else moeda(p)


def dobro(preco=0, formato=False):
    d = preco * 2
    return d if formato == False else moeda(d)

def metade(preco=0, formato=False):
    m = preco / 2
    return m if formato == False else moeda(m)


def moeda(preco = 0, moeda='R$'):
    return f'{moeda}{preco:.2f}'.replace('.', ',')