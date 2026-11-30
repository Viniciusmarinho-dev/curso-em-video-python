from datetime import date #modulo para pegar o ano atual
ano = int(input('Digite um ano qualquer, digite 0 caso queira testar o ano atual: '))
if ano == 0:
    ano = date.today().year #função para colocar a data de hoje, porem somente o ano

if (ano % 4 == 0 and not ano % 100 == 0) or ano % 400 == 0:
    print('O ano {} é um ano bissexto'.format(ano))
else:
    print('O ano {} não é um ano bissexto'.format(ano))
