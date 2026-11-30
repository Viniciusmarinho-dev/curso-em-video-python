from urllib.error import URLError
from urllib.request import urlopen

try:
    site = urlopen('http://pudim.com.br')
except URLError:
    print('\033[0;31mO site pudim não está acessivel no momento.')
else:
    print('\033[0;33mConsegui acessar o site Pudim com sucesso!')