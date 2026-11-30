def voto(ano_nasc):
    from datetime import date
    atual = date.today().year
    idade = atual - ano_nasc
    if idade < 16:
        resp = 'NAO VOTA.'
    elif 16 <= idade < 18 or idade >= 65:
        resp = 'VOTO OPCIONAL.'
    else:
        resp = 'VOTO OBRIGATORIO. '
    print(f'Com {idade} anos: ', end='')
    return resp



print('-' * 30)
ano = int(input('Em que ano você nasceu? '))

print(f' {voto(ano)}')