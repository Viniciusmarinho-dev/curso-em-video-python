def aumentar(preco=0,porcentagem=0,formato=False):
    """
    -> Calcula o aumento de um determinado preço,
    retornando o resultado com ou sem formatação.
    :param preco: o preço que se quer reajustar
    :param porcentagem: qual é a porcentagem do aumento
    :param formato: quer a saida formatada ou não?
    :return: o valor reajustado, com ou sem formatação.
    """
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


def resumo(preco=0, porcentagem=0, taxa=0):
    print('-' * 30)
    print(f'{"RESUMO DO VALOR":^30}')
    print('-' * 30)
    print(f'{"Preço analisado:":<20} {moeda(preco):>10}')
    print(f'{"Dobro do preço:":<20} {dobro(preco, formato=True):>10}')
    print(f'{"Metade do preço:":<20} {metade(preco, formato=True):>10}')
    print(f'{f"{porcentagem}% de aumento:":<20} {aumentar(preco, porcentagem, formato=True):>10}')
    print(f'{f"{taxa}% de redução:":<20} {diminuir(preco, taxa, formato=True):>10}')
    print('-' * 30)